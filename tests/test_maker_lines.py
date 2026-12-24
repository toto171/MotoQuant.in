"""
tests/test_maker_lines.py
=========================
December 2026 mod audit (reports/mod_audit_2026_12.md, sections 42 to 46):
exhaust rows that stand for a maker's line of bike-specific parts fit the
bikes the maker's or a dealer's listings name (seed_catalogs/maker_lines.py,
seed_catalogs/maker_lines_litre.py, seed_catalogs/maker_lines_slipons.py,
seed_catalogs/maker_lines_big_fours.py, seed_catalogs/maker_lines_daytona.py).

* every fitted bike of the old window is listed, unverified or removed, once,
  and every kept bike says which listing names it or why it is unverified;
  a bike removed because another row stands for the same maker's part is
  kept by that row;
* on the shipped catalog each row fits exactly its kept bikes, carries the
  mark, the new name and the fit-check mark, and a fresh seed writes the same;
* the rows keep their power class and the kept bikes are in it; every bike
  that loses a fit keeps an exhaust row, but for the documented gap the
  Daytona row leaves;
* the evidence file holds the same lists and the gain each removed fit gave;
* the patch is idempotent, rebuilds the rows as main had them, leaves
  protected rows alone and runs after the passes it reruns.
"""

from __future__ import annotations

import importlib.util
import json
import logging
import os
import re
import shutil
import sqlite3
import tempfile
from pathlib import Path

import pytest

from motoquant.database.parts_repo import enrich_bike_row_for_fitment
from motoquant.database.seed_catalogs.exhaust_class import (
    LARGE_SLIP_ONS,
    SMALL_EXHAUSTS,
)
from motoquant.database.seed_catalogs.fit_checks import FIT_CHECKS, fit_check
from motoquant.database.seed_catalogs.full_systems import (
    FULL_I4_SYSTEMS,
    LITRE_SUPERBIKE_FULL_SYSTEMS,
)
from motoquant.database.seed_catalogs.maker_lines import (
    KEY,
    MAKER_LINES,
    apply_maker_lines,
    description,
    kept,
    section,
)
from motoquant.database.seed_catalogs.maker_lines_big_fours import (
    BIG_FOUR_BIKES,
    HAYABUSAS,
)
from motoquant.database.seed_catalogs.maker_lines_daytona import (
    DAYTONA_BIKES,
    NO_EXHAUST_BIKES,
)
from motoquant.database.seed_catalogs.maker_lines_litre import LITRE_BIKES
from motoquant.database.seed_catalogs.maker_lines_slipons import SLIPON_BIKES
from motoquant.database.seed_catalogs.small_single_exhausts import COVERED_BIKES
from motoquant.parts import is_compatible

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_PATCH = _REPO / "scripts" / "patch_2026_12_16_maker_lines.py"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"
_MAKEFILE = _REPO / "Makefile"
_HP = "engine.peak_power_hp"
_SLIPS = {
    "LV-R6-SLIP",
    "AR-SLIP-1K-TI",
    "TBR-M2-1K-SO",
    "LV-1K-SLIP",
    "AK-SLIP-TI-S",
    "TBR-M1-SS",
    "LV-10-TI-S",
}
_FULLS = sorted(set(MAKER_LINES) - _SLIPS)
# the evidence file's key for each section
_SECTIONS = {
    "mod audit section 42": "maker_lines",
    "mod audit section 43": "litre_maker_lines",
    "mod audit section 44": "slipon_maker_lines",
    "mod audit section 45": "big_four_maker_lines",
    "mod audit section 46": "daytona_maker_lines",
}

# the rows' family rules before the audit: the top of the window and the
# rule's description
_I4_1000 = "Fits inline-4 1000cc sportbikes (R1, GSX-R, CBR1000RR, etc.)"
_GENERIC_1000 = "Generic 1000cc I4 sportbike exhausts"
_SUPERSPORT = "600cc supersport I4 exhausts"
_SPORT_SLIP = "Generic sport slip-on for 600-1050cc inline-4 sport/naked bikes"
_HAYABUSA = "Fits Suzuki Hayabusa (Gen1/Gen2/Gen3) \u2014 1299-1341cc I4 hyperbike"
_BIG_FOURS = "1200cc+ large-displacement I4 exhausts"
_DAYTONA = "Daytona full system for SE Asia 150cc underbones"
_WINDOWS = {
    "YO-R77-600-SS": (750, _SUPERSPORT),
    "AK-600-FS-TI": (750, _SUPERSPORT),
    "AK-600-EVO-FS": (650, _SUPERSPORT),
    "TBR-M2-CBR600": (650, _SUPERSPORT),
    "LV-R6-SLIP": (650, _SUPERSPORT),
    "YO-R77-1K-SS": (1050, _I4_1000),
    "M4-GP-1K-TI": (1050, _I4_1000),
    "TBR-M2-1K-FS": (1050, _I4_1000),
    "AK-1K-FS-TI": (1050, _GENERIC_1000),
    "AR-SLIP-1K-TI": (1050, _GENERIC_1000),
    "TBR-M2-1K-SO": (1050, _GENERIC_1000),
    "LV-1K-SLIP": (1050, _GENERIC_1000),
    "AK-SLIP-TI-S": (1050, _SPORT_SLIP),
    "TBR-M1-SS": (1050, _SPORT_SLIP),
    "LV-10-TI-S": (1050, _SPORT_SLIP),
    "YO-HAYA-R77-TI": (1341, _HAYABUSA),
    "YO-1200-ALPHA": (1350, _BIG_FOURS),
    "DAY-TPS-150": (165, _DAYTONA),
}
_WAS = {
    "YO-R77-600-SS": "R-77 600cc Full Stainless",
    "AK-600-FS-TI": "Racing 600cc Full Titanium",
    "AK-600-EVO-FS": "600cc Evolution Full System",
    "TBR-M2-CBR600": "M-2 Full System 600 Supersport",
    "LV-R6-SLIP": "LV-10 Slip-On 600 Supersport",
    "YO-R77-1K-SS": "R-77 1000cc Full Stainless",
    "M4-GP-1K-TI": "GP-M4 Full Titanium 1000cc",
    "TBR-M2-1K-FS": "M-2 Full System 1000cc",
    "AK-1K-FS-TI": "1000cc Full System Titanium",
    "AR-SLIP-1K-TI": "Slip-On 1000cc Ti",
    "TBR-M2-1K-SO": "M-2 1000cc Slip-On",
    "LV-1K-SLIP": "LV-10 1000cc Slip-On",
    "AK-SLIP-TI-S": "Slip-On Sport Titanium",
    "TBR-M1-SS": "M-1 Slip-On Stainless",
    "LV-10-TI-S": "LV-10 Slip-On Titanium",
    "YO-HAYA-R77-TI": "R-77 Hayabusa Full Titanium",
    "YO-1200-ALPHA": "1200cc Alpha Full Ti",
    "DAY-TPS-150": "TPS Full System SE Asia 150",
}


def _load_patch():
    spec = importlib.util.spec_from_file_location("patch_maker_lines", _PATCH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _row(conn, pn):
    conn.row_factory = sqlite3.Row
    r = conn.execute("SELECT * FROM parts WHERE part_number=?", (pn,)).fetchone()
    return dict(r) if r else None


def _j(v):
    return json.loads(v) if v else {}


def _bikes(conn):
    conn.row_factory = sqlite3.Row
    return [
        enrich_bike_row_for_fitment(conn, dict(r))
        for r in conn.execute("SELECT * FROM bike_models ORDER BY id")
    ]


#: Bikes the old I4 windows (section 45's 1,150-1,350 cc; the 600 and litre
#: sport windows for the RC30) held only because they were stored as inline
#: fours. The layout audit of 16 Dec 2026 stores them as the V4s they are
#: (reports/engine_layouts_2026_12.md), so the old windows no longer reach
#: them; the module still records their removal.
RELABELLED = frozenset(
    {"V4SV (2022-2026)", "VMAX 1200 (1985-2007)", "RC30 (VFR750R) (1988-1992)"}
)

#: Rows split off a settled bike after the audit. The old window reaches them,
#: and the module records the machine under its original row: the Supra GTR
#: 150's 2016-2018 entry (16 Dec 2026, reports/supra_gtr_split_2026_12_16.md)
#: is the bike of the 2019-2024 row, which section 46 removes.
SPLIT_AFTER = frozenset({"Supra GTR 150 (Indonesia) (2016-2018)"})


def _fitted(bikes, part: dict) -> list[str]:
    return sorted({b["model_name"] for b in bikes if is_compatible(part, b)[0]})


def _old_rules(pn: str, rules: dict) -> dict:
    """The row's family rule as main had it before the audit."""
    old = json.loads(json.dumps(rules))
    old["match"].pop("models")
    old["match"]["displacement_max_cc"], old["description"] = _WINDOWS[pn]
    return old


@pytest.fixture(scope="module")
def evidence():
    data = json.loads(_EVIDENCE.read_text(encoding="utf-8"))
    return {sec: data[key] for sec, key in _SECTIONS.items()}


@pytest.fixture(scope="module")
def db_path():
    tmp = tempfile.mkdtemp(prefix="mq_maker_lines_")
    path = os.path.join(tmp, "motoquant.db")
    shutil.copyfile(_SHIPPED_DB, path)
    yield path
    shutil.rmtree(tmp, ignore_errors=True)


@pytest.fixture(scope="module")
def shipped(db_path):
    c = sqlite3.connect(db_path)
    try:
        bikes = _bikes(c)
        rows = {pn: _row(c, pn) for pn in MAKER_LINES}
        fits = {pn: _fitted(bikes, rows[pn]) for pn in MAKER_LINES}
        old_fits = {
            pn: _fitted(
                bikes,
                {
                    **rows[pn],
                    "fitment_rules": json.dumps(
                        _old_rules(pn, _j(rows[pn]["fitment_rules"]))
                    ),
                },
            )
            for pn in MAKER_LINES
        }
        exhausts = [
            dict(r)
            for r in c.execute(
                "SELECT p.* FROM parts p JOIN parts_categories pc "
                "ON pc.id = p.category_id WHERE pc.name = 'exhaust'"
            )
        ]
        removed = set()
        for e in MAKER_LINES.values():
            removed |= set(e["removed"])
        no_exhaust = sorted(
            b["model_name"]
            for b in bikes
            if b["model_name"] in removed
            and not any(is_compatible(p, b)[0] for p in exhausts)
        )
    finally:
        c.close()
    return rows, fits, old_fits, no_exhaust


@pytest.fixture(scope="module")
def fresh():
    from motoquant.database.connection import MotoQuantDB
    from motoquant.database.seed import seed_all

    logging.disable(logging.CRITICAL)
    try:
        db = MotoQuantDB(":memory:")
        db.initialize()
        seed_all(db)
        rows = {pn: _row(db.conn, pn) for pn in MAKER_LINES}
        db.close()
    finally:
        logging.disable(logging.NOTSET)
    return rows


class TestModule:
    def test_each_bike_is_settled_once(self):
        for pn, e in MAKER_LINES.items():
            sets = [set(e["listed"]), set(e["unverified"]), set(e["removed"])]
            for i, a in enumerate(sets):
                for b in sets[i + 1 :]:
                    assert not a & b, pn
            assert e["listed"], pn
            assert all(e["listed"].values()), pn
            assert all(e["unverified"].values()), pn
            assert all(e["removed"].values()), pn
            assert kept(pn) == sorted(set(e["listed"]) | set(e["unverified"]))

    def test_every_row_cites_pages(self):
        for pn, e in MAKER_LINES.items():
            assert len(e["urls"]) >= 5, pn
            assert all(u.startswith("https://") for u in e["urls"]), pn
            assert len(set(e["urls"])) == len(e["urls"]), pn

    def test_fit_checks_come_from_the_module(self):
        for pn, e in MAKER_LINES.items():
            assert set(FIT_CHECKS[pn]["checked"]) == set(e["listed"])
            assert set(FIT_CHECKS[pn]["unverified"]) == set(e["unverified"])
            assert section(pn) in FIT_CHECKS[pn]["basis"]
            for bike in e["unverified"]:
                assert bike in FIT_CHECKS[pn]["unverified_why"], (pn, bike)

    def test_rows_renamed_for_the_kind_name_its_lines(self):
        assert "R55" in MAKER_LINES["YO-R77-600-SS"]["model_name"]
        assert "S1R" in MAKER_LINES["TBR-M2-CBR600"]["model_name"]
        assert "LV Corsa" in MAKER_LINES["LV-R6-SLIP"]["model_name"]
        # Akrapovic's 600 cc names already say Racing / Evolution
        assert MAKER_LINES["AK-600-FS-TI"]["model_name"] is None
        assert MAKER_LINES["AK-600-EVO-FS"]["model_name"] is None
        # the litre rows name the kind, not one product
        assert "Alpha" in MAKER_LINES["YO-R77-1K-SS"]["model_name"]
        assert "Evolution" in MAKER_LINES["AK-1K-FS-TI"]["model_name"]
        assert "V.A.L.E." in MAKER_LINES["TBR-M2-1K-FS"]["model_name"]
        assert "Pro-Race" in MAKER_LINES["AR-SLIP-1K-TI"]["model_name"]
        assert "S1R" in MAKER_LINES["TBR-M2-1K-SO"]["model_name"]
        assert "LV Corsa" in MAKER_LINES["LV-1K-SLIP"]["model_name"]
        # the sport slip-on rows: Akrapovic sells no "Slip-On Sport" and Two
        # Brothers has no "M-1" line
        assert "Slip-On Line" in MAKER_LINES["AK-SLIP-TI-S"]["model_name"]
        assert "Hurricane" in MAKER_LINES["TBR-M1-SS"]["model_name"]
        assert "M-1" not in MAKER_LINES["TBR-M1-SS"]["model_name"]
        assert "LV One" in MAKER_LINES["LV-10-TI-S"]["model_name"]
        # the big-four rows: Yoshimura's Alpha T Works system is for litre
        # bikes; the Hayabusa row stands for every generation's system
        assert "Cyclone" in MAKER_LINES["YO-1200-ALPHA"]["model_name"]
        assert "Alpha" not in MAKER_LINES["YO-1200-ALPHA"]["model_name"]
        assert "R55" in MAKER_LINES["YO-HAYA-R77-TI"]["model_name"]
        # Daytona's only "TPS" is a throttle sensor; its exhausts are GP Taper
        assert "TPS" not in MAKER_LINES["DAY-TPS-150"]["model_name"]
        assert "GP Taper" in MAKER_LINES["DAY-TPS-150"]["model_name"]
        for pn in _WAS:
            assert MAKER_LINES[pn]["model_name"] != _WAS[pn], pn

    def test_every_row_has_a_known_section(self):
        assert {section(pn) for pn in MAKER_LINES} == set(_SECTIONS)
        assert set(_WAS) == set(_WINDOWS) == set(MAKER_LINES)

    def test_litre_rows_settle_the_44_bikes(self):
        litre = [pn for pn in MAKER_LINES if section(pn) == "mod audit section 43"]
        assert len(litre) == 7 and len(set(LITRE_BIKES)) == 44
        for pn in litre:
            e = MAKER_LINES[pn]
            settled = set(e["listed"]) | set(e["unverified"]) | set(e["removed"])
            assert settled == set(LITRE_BIKES), pn

    def test_slipon_rows_settle_the_91_bikes(self):
        rows = [pn for pn in MAKER_LINES if section(pn) == "mod audit section 44"]
        assert sorted(rows) == ["AK-SLIP-TI-S", "LV-10-TI-S", "TBR-M1-SS"]
        assert len(SLIPON_BIKES) == len(set(SLIPON_BIKES)) == 91
        # the 42 litre bikes are among them
        assert set(LITRE_BIKES) <= set(SLIPON_BIKES)
        for pn in rows:
            e = MAKER_LINES[pn]
            settled = set(e["listed"]) | set(e["unverified"]) | set(e["removed"])
            assert settled == set(SLIPON_BIKES), pn

    def test_big_four_rows_settle_the_13_bikes(self):
        rows = [pn for pn in MAKER_LINES if section(pn) == "mod audit section 45"]
        assert sorted(rows) == ["YO-1200-ALPHA", "YO-HAYA-R77-TI"]
        assert len(BIG_FOUR_BIKES) == len(set(BIG_FOUR_BIKES)) == 13
        alpha, busa = MAKER_LINES["YO-1200-ALPHA"], MAKER_LINES["YO-HAYA-R77-TI"]
        settled = set(alpha["listed"]) | set(alpha["unverified"])
        assert settled | set(alpha["removed"]) == set(BIG_FOUR_BIKES)
        # Yoshimura's Hayabusa systems stay on the Hayabusa row only
        settled_busa = set(busa["listed"]) | set(busa["unverified"])
        assert settled_busa | set(busa["removed"]) == set(HAYABUSAS)
        # the 2021-on two are on the AT2 system's row (section 82)
        assert set(busa["removed"]) == {
            "Hayabusa (2021-2024)",
            "Hayabusa 25th Anniversary (2024)",
        }
        assert not settled & set(HAYABUSAS)
        assert kept("YO-1200-ALPHA") == ["ZRX1200R (2001-2008)"]

    def test_daytona_row_settles_the_55_bikes(self):
        rows = [pn for pn in MAKER_LINES if section(pn) == "mod audit section 46"]
        assert rows == ["DAY-TPS-150"]
        assert len(DAYTONA_BIKES) == len(set(DAYTONA_BIKES)) == 55
        e = MAKER_LINES["DAY-TPS-150"]
        settled = set(e["listed"]) | set(e["unverified"]) | set(e["removed"])
        assert settled == set(DAYTONA_BIKES)
        assert len(kept("DAY-TPS-150")) == 8
        # every kept bike is a Yamaha 150 Daytona lists (or its market twin)
        assert not {m for _, m in NO_EXHAUST_BIKES} - set(e["removed"])

    def test_a_bike_covered_by_another_row_is_kept_there(self):
        # "LeoVince's slip-on for it is row LV-1K-SLIP" (listed there),
        # "row LV-1K-SLIP holds it as unverified" (unverified there)
        n = 0
        for pn, e in MAKER_LINES.items():
            for bike, why in e["removed"].items():
                m = re.search(r"\brow ([A-Z0-9-]+) ", why)
                if not m:
                    continue
                o = MAKER_LINES[m.group(1)]
                other = m.group(1)
                assert o["kind"] == e["kind"], (pn, bike)
                held = o["unverified"] if "unverified" in why else o["listed"]
                assert bike in held, (pn, bike, other)
                n += 1
        assert n == 52

    def test_litre_fits_the_magazine_builds_need_are_kept(self):
        # scripts/build_tests.json: Cycle World's ZX-10R builds on LeoVince
        # slip-ons (2006 and 2011) and the GSX-R1000 Graves build (2009)
        assert "Ninja ZX-10R (2006-2007)" in MAKER_LINES["LV-1K-SLIP"]["listed"]
        assert "Ninja ZX-10R (2011-2015)" in MAKER_LINES["LV-1K-SLIP"]["listed"]
        assert "GSX-R 1000 (2009-2011)" in MAKER_LINES["YO-R77-1K-SS"]["listed"]


class TestShipped:
    @pytest.mark.parametrize("pn", sorted(MAKER_LINES))
    def test_row_fits_exactly_the_kept_bikes(self, shipped, pn):
        rows, fits, old_fits, _ = shipped
        e = MAKER_LINES[pn]
        assert fits[pn] == kept(pn)
        # the old window held exactly the bikes the module settles, less the
        # ones that sat in it only through a wrong layout (RELABELLED); rows
        # split off a settled bike since (SPLIT_AFTER) are left out
        settled = set(e["listed"]) | set(e["unverified"]) | set(e["removed"])
        assert set(old_fits[pn]) - SPLIT_AFTER == settled - RELABELLED, pn
        rules = _j(rows[pn]["fitment_rules"])
        assert rules["match"]["models"] == kept(pn)
        assert rules["description"] == description(pn)
        assert rows[pn]["fitment_notes"] == description(pn)

    @pytest.mark.parametrize("pn", sorted(MAKER_LINES))
    def test_row_carries_the_marks_and_name(self, shipped, pn):
        rows, _, _, _ = shipped
        e = MAKER_LINES[pn]
        specs = _j(rows[pn]["specifications"])
        assert specs["fit_check"] == fit_check(pn)
        mark = specs[KEY]
        assert mark["kind"] == e["kind"] and mark["audit"] == section(pn)
        assert mark["not_listed"] == sorted(e["removed"])
        if e["model_name"]:
            assert rows[pn]["model_name"] == e["model_name"]
            assert mark["model_name_was"] == _WAS[pn]
        else:
            assert rows[pn]["model_name"] == _WAS[pn]
            assert "model_name_was" not in mark

    @pytest.mark.parametrize("pn", sorted(MAKER_LINES))
    def test_fresh_seed_writes_the_same(self, shipped, fresh, pn):
        rows = shipped[0]
        assert fresh[pn] is not None, pn
        for k in ("model_name", "fitment_notes"):
            assert fresh[pn][k] == rows[pn][k], (pn, k)
        # (the June 2026 mass deltas of some rows differ between a fresh seed
        # and the shipped catalog already; the audit writes no parameter)
        for k in ("fitment_rules", "param_multipliers"):
            assert _j(fresh[pn][k]) == _j(rows[pn][k]), (pn, k)
        fs, ss = _j(fresh[pn]["specifications"]), _j(rows[pn]["specifications"])
        assert fs[KEY] == ss[KEY] and fs["fit_check"] == ss["fit_check"]

    def test_power_class_is_kept(self, shipped):
        rows = shipped[0]
        # 600 cc full systems sit in the I4 class (x1.066), litre ones in the
        # litre-superbike class (x1.034, measured with the maker's map)
        # (Daytona's row is in the small-bike exhaust class, x1.053)
        for pn in _FULLS:
            cls = {
                "mod audit section 43": LITRE_SUPERBIKE_FULL_SYSTEMS,
                "mod audit section 46": SMALL_EXHAUSTS,
            }.get(section(pn), FULL_I4_SYSTEMS)
            assert pn in cls, pn
        for pn in _SLIPS:
            assert pn in LARGE_SLIP_ONS, pn
            assert _j(rows[pn]["param_multipliers"])[_HP] == 1.007, pn
        for pn in MAKER_LINES:
            assert _HP not in _j(rows[pn]["param_deltas"]), pn

    def test_no_bike_that_loses_a_fit_is_left_without_an_exhaust(self, shipped):
        # but for the 32 bikes the Daytona row was the only exhaust of: a
        # documented gap (tests/test_catalog_integration.py), less those that
        # have since got the exhaust their maker or a dealer lists for them
        # (section 48, small_single_exhausts.py)
        assert shipped[3] == sorted(
            m for mk, m in NO_EXHAUST_BIKES if (mk, m) not in COVERED_BIKES
        )


class TestEvidence:
    def test_evidence_holds_the_module(self, evidence):
        for sec, ev_sec in evidence.items():
            rows = {pn for pn in MAKER_LINES if section(pn) == sec}
            assert set(ev_sec["rows"]) == rows, sec
        for pn, e in MAKER_LINES.items():
            ev = evidence[section(pn)]["rows"][pn]
            assert ev["listed"] == e["listed"], pn
            assert ev["unverified"] == e["unverified"], pn
            assert ev["removed"] == e["removed"], pn
            assert ev["urls"] == e["urls"], pn
            assert ev["model_name_was"] == _WAS[pn]
            assert set(ev["removed_fit_gain_s"]) == set(e["removed"]), pn
            assert ev["removed_fit_gain_summary_s"]["bikes"] == len(e["removed"])

    def test_evidence_fit_checks_match(self, evidence):
        for pn in MAKER_LINES:
            assert evidence[section(pn)]["fit_checks"][pn] == {
                "checked": sorted(MAKER_LINES[pn]["listed"]),
                "unverified": sorted(MAKER_LINES[pn]["unverified"]),
            }


class TestPatch:
    def test_patch_runs_after_the_passes_it_reruns(self):
        text = _MAKEFILE.read_text()
        chain = text.split("RESEED_CHAIN", 1)[1].split("\n\n", 1)[0]
        names = [w.strip(" \\=:") for w in chain.split() if w.startswith("patch_")]
        at = names.index("patch_2026_12_16_maker_lines")
        for earlier in (
            "patch_2026_07_06_catalog_integrity",
            "patch_2026_12_15_named_fitment",
            "patch_2026_12_15_full_systems",
            "patch_2026_12_15_exhaust_class",
            "patch_2026_12_15_value_sources",
            "patch_2026_12_15_sc_project_fitment",
            "patch_2026_12_15_small_twin_exhausts",
        ):
            assert names.index(earlier) < at, earlier

    def test_patch_is_idempotent_and_rebuilds_main_rows(self, db_path):
        patch = _load_patch()
        assert patch.apply(db_path) == {
            "narrowed": [],
            "fit_checks_changed": [],
            "missing": [],
            "marks_changed": [],
        }
        tmp = tempfile.mkdtemp(prefix="mq_maker_lines_old_")
        try:
            old = os.path.join(tmp, "old.db")
            shutil.copyfile(db_path, old)
            c = sqlite3.connect(old)
            for pn in MAKER_LINES:
                r = _row(c, pn)
                specs = _j(r["specifications"])
                specs.pop(KEY)
                specs.pop("fit_check")
                c.execute(
                    "UPDATE parts SET model_name=?, fitment_notes=NULL, "
                    "fitment_rules=?, specifications=? WHERE id=?",
                    (
                        _WAS[pn],
                        json.dumps(_old_rules(pn, _j(r["fitment_rules"]))),
                        json.dumps(specs),
                        r["id"],
                    ),
                )
            c.commit()
            c.close()
            res = patch.apply(old)
            assert res["narrowed"] == list(MAKER_LINES)
            assert res["fit_checks_changed"] == list(MAKER_LINES)
            assert res["missing"] == []
            a, b = sqlite3.connect(db_path), sqlite3.connect(old)
            for pn in MAKER_LINES:
                ra, rb = _row(a, pn), _row(b, pn)
                for k in ("model_name", "fitment_notes"):
                    assert ra[k] == rb[k], (pn, k)
                for k in ("fitment_rules", "specifications", "param_multipliers"):
                    assert _j(ra[k]) == _j(rb[k]), (pn, k)
            a.close()
            b.close()
            assert patch.apply(old)["narrowed"] == []
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_protected_rows_are_left_alone(self, db_path):
        c = sqlite3.connect(db_path)
        try:
            top = c.execute("SELECT MAX(id) FROM parts").fetchone()[0]
            res = apply_maker_lines(c, min_id=top, dry_run=True)
            assert res["changed"] == [] and res["unchanged"] == []
        finally:
            c.close()

    def test_dry_run_changes_nothing(self, db_path):
        c = sqlite3.connect(db_path)
        before = {pn: _row(c, pn) for pn in MAKER_LINES}
        c.close()
        _load_patch().apply(db_path, dry_run=True)
        c = sqlite3.connect(db_path)
        assert {pn: _row(c, pn) for pn in MAKER_LINES} == before
        c.close()
