"""
tests/test_exhaust_class.py
===========================
December 2026 mod audit, part 3 (reports/mod_audit_2026_12.md, section 7):
the aftermarket exhausts without a maker table of their own carried a fixed
+1.2 to +10 hp. Exhausts for bikes up to 50.4 hp, and slip-ons for bikes from
80 hp, now carry the median over bikes of published back-to-back exhaust dyno
tests on bikes of that size.

* the module's tests match the evidence file, where every page carries two
  reads (the second blind) that both print the figures used, and every maker
  table it borrows was read twice for PR 219;
* each class gain is the median over bikes;
* the part numbers each class lists are exactly the rows the catalog's fitment
  puts in it, and the class bounds are the catalog power of the test bikes;
* every class row carries its factor and no fixed hp figure and keeps its
  mass change; rows in the untested 50.4-80 hp gap and full systems for big
  bikes keep their values;
* through the simulator a class exhaust raises peak power by its factor;
* the patch is idempotent and fixes an unpatched copy; a fresh seed carries
  the same values (seed-source fold).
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
import warnings
from pathlib import Path

import pytest

from motoquant.analysis.roi import exclusive_slot
from motoquant.database.bridge import apply_part_to_config, db_row_to_config
from motoquant.database.parts_repo import enrich_bike_row_for_fitment
from motoquant.database.seed_catalogs.class_gain import median_by_bike
from motoquant.database.seed_catalogs.exhaust_class import (
    LARGE_MIN_HP,
    LARGE_SLIP_ON_GAIN,
    LARGE_SLIP_ON_TESTS,
    LARGE_SLIP_ONS,
    MOTORRAD_R1200GS_PCT,
    MOTORRAD_R1200GS_STOCK_KW,
    SLIP_ON_TYPES,
    SMALL_EXHAUST_GAIN,
    SMALL_EXHAUST_TESTS,
    SMALL_EXHAUSTS,
    SMALL_MAX_HP,
    apply_exhaust_class_gain,
)
from motoquant.database.seed_catalogs.maker_dyno import MAKER_DYNO
from motoquant.database.seed_catalogs.sourced_rows import ADDED_ROWS
from motoquant.parts import is_compatible

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_PATCH = _REPO / "scripts" / "patch_2026_12_15_exhaust_class.py"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"
_HP = "engine.peak_power_hp"
_TQ = "engine.peak_torque_nm"
_MASS = "chassis.dry_mass_kg"
_PARAMS = ("param_overrides", "param_deltas", "param_multipliers")


def _load_patch():
    spec = importlib.util.spec_from_file_location("patch_exhaust_class", _PATCH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def evidence_file():
    return json.loads(_EVIDENCE.read_text())


@pytest.fixture(scope="module")
def evidence(evidence_file):
    return evidence_file["exhaust_classes"]


@pytest.fixture(scope="module")
def db_path():
    tmp = tempfile.mkdtemp(prefix="mq_exhaust_class_")
    path = os.path.join(tmp, "motoquant.db")
    shutil.copyfile(_SHIPPED_DB, path)
    yield path
    shutil.rmtree(tmp, ignore_errors=True)


@pytest.fixture(scope="module")
def conn(db_path):
    c = sqlite3.connect(db_path)
    c.row_factory = sqlite3.Row
    yield c
    c.close()


@pytest.fixture(scope="module")
def bikes(conn):
    return [
        enrich_bike_row_for_fitment(conn, dict(r))
        for r in conn.execute("SELECT * FROM bike_models ORDER BY id")
    ]


def _rows(conn) -> list[dict]:
    rows = conn.execute(
        "SELECT p.*, pc.name AS category_name FROM parts p "
        "JOIN parts_categories pc ON pc.id = p.category_id ORDER BY p.id"
    )
    return [dict(r) for r in rows]


def _members(conn, part_numbers) -> list[dict]:
    return [
        r
        for r in _rows(conn)
        if r["part_number"] in part_numbers and exclusive_slot(r) == "exhaust"
    ]


def _params(row) -> dict:
    return {k: json.loads(row[k]) if row[k] else None for k in _PARAMS}


def _type(row) -> str | None:
    return json.loads(row["specifications"] or "{}").get("type")


def _figure_in(x: float, text: str) -> bool:
    """The figure as a whole number in the text (102.6 is not in 102.68;
    26.2 is in 26,20)."""
    s = f"{x:g}"
    tail = "0*" if "." in s else ""
    return any(
        re.search(rf"(?<!\d){re.escape(v)}{tail}(?!\d)", text)
        for v in (s, s.replace(".", ","))
    )


def _pages(evidence, cls):
    return [u for u in evidence["used"] if u["class"] == cls and "url" in u]


def _makers(evidence, cls):
    return [
        u["maker_table"]
        for u in evidence["used"]
        if u["class"] == cls and "maker_table" in u
    ]


class TestEvidence:
    def test_small_tests_are_the_evidence_file(self, evidence):
        pages = [
            (t["label"], u["bike"], t["before"], t["after"])
            for u in _pages(evidence, "small")
            for t in u["tests"]
        ]
        makers = [t for t in SMALL_EXHAUST_TESTS if "maker table" in t[0]]
        assert [t for t in SMALL_EXHAUST_TESTS if "maker table" not in t[0]] == pages
        assert len(makers) == len(_makers(evidence, "small")) == 2
        for pn in _makers(evidence, "small"):
            e = MAKER_DYNO[pn]
            assert (e["stock_kw"], e["system_kw"]) in {(t[2], t[3]) for t in makers}

    def test_large_tests_are_the_evidence_file(self, evidence):
        makers = _makers(evidence, "large_slip_on")
        assert len(makers) == 6
        maker_tests = [t for t in LARGE_SLIP_ON_TESTS if "maker table" in t[0]]
        assert [(t[2], t[3]) for t in maker_tests] == [
            (MAKER_DYNO[pn]["stock_kw"], MAKER_DYNO[pn]["system_kw"]) for pn in makers
        ]
        (page,) = _pages(evidence, "large_slip_on")
        assert page["stock_kw"] == MOTORRAD_R1200GS_STOCK_KW
        assert [(t["label"], t["pct"]) for t in page["tests"]] == [
            (f"BMW R 1200 GS (2010 on), {n}", p) for n, p in MOTORRAD_R1200GS_PCT
        ]

    def test_maker_tables_are_unmapped_and_were_read_twice(
        self, evidence, evidence_file
    ):
        sourced = {s["part_number"]: s for s in evidence_file["sourced"]}
        for cls in ("small", "large_slip_on"):
            for pn in _makers(evidence, cls):
                e, s = MAKER_DYNO[pn], sourced[pn]
                assert e["remap"] is None or "no remap" in e["remap"], pn
                for read in ("read_1", "read_2_blind"):
                    assert s[read]["stock_kw"] == e["stock_kw"], (pn, read)
                    assert s[read]["system_kw"] == e["system_kw"], (pn, read)

    def test_every_page_was_read_twice_with_its_figures(self, evidence):
        for u in [*_pages(evidence, "small"), *_pages(evidence, "large_slip_on")]:
            assert u["url"].startswith("https://"), u["bike"]
            for read in ("read_1", "read_2_blind"):
                if "stock_kw" in u:
                    assert _figure_in(u["stock_kw"], u[read]), (u["bike"], read)
                    for t in u["tests"]:
                        assert _figure_in(abs(t["pct"]), u[read]), (t["label"], read)
                    continue
                for t in u["tests"]:
                    for x in (t["before"], t["after"]):
                        assert _figure_in(x, u[read]), (t["label"], read, x)
            for t in u["tests"]:
                if "ratio" in t:
                    assert t["ratio"] == round(t["after"] / t["before"], 4)

    def test_gains_are_the_median_over_bikes(self, evidence):
        assert median_by_bike(SMALL_EXHAUST_TESTS) == SMALL_EXHAUST_GAIN == 1.053
        assert median_by_bike(LARGE_SLIP_ON_TESTS) == LARGE_SLIP_ON_GAIN == 1.007
        assert evidence["median_by_bike"] == {
            "small": SMALL_EXHAUST_GAIN,
            "large_slip_on": LARGE_SLIP_ON_GAIN,
        }
        assert len({b for _l, b, _x, _y in SMALL_EXHAUST_TESTS}) == 8
        assert len({b for _l, b, _x, _y in LARGE_SLIP_ON_TESTS}) == 7
        # MOTORRAD's 13 silencers on one bike count once
        gs = [t for t in LARGE_SLIP_ON_TESTS if "R 1200 GS" in t[1]]
        assert len(gs) == 13
        assert round(sum(a / b for _l, _k, b, a in gs) / 13, 3) == 0.98

    def test_tests_left_out_say_why(self, evidence):
        assert len(evidence["not_used"]) >= 8
        for n in evidence["not_used"]:
            assert n["reason"], n["label"]
            assert n.get("url", "").startswith("https://") or n.get("see"), n["label"]


# Later years of the smallest big bike tested. Moto Guzzi rates them 0.2 and
# 4.0 hp under the 2019 bike that was on the dyno (56 and 58.8 kW against 59);
# a slip-on made for the V85 TT keeps the gain measured on one.
TESTED_BIKE_LATER_YEARS = ("V85 TT (2021-2023)", "V85 TT (2024-2026)")


def _class_hp(bike):
    """Peak power as the class bounds see it."""
    hp = bike.get("peak_power_hp")
    return LARGE_MIN_HP if bike["model_name"] in TESTED_BIKE_LATER_YEARS else hp


class TestClasses:
    def test_bounds_are_the_catalog_power_of_the_test_bikes(self, bikes):
        hp = {b["model_name"]: b["peak_power_hp"] for b in bikes}
        assert hp["450SR (2022-2026)"] == SMALL_MAX_HP
        assert hp["V85 TT (2019-2020)"] == LARGE_MIN_HP

    def test_class_lists_are_what_the_catalog_fitment_gives(self, conn, bikes):
        small, large_slip = set(), set()
        for r in _rows(conn):
            if exclusive_slot(r) != "exhaust" or r["part_number"] in MAKER_DYNO:
                continue
            if _type(r) == "expansion_chamber":
                continue
            hps = [
                _class_hp(b)
                for b in bikes
                if b.get("peak_power_hp") and is_compatible(r, b)[0]
            ]
            if not hps:
                continue
            if max(hps) <= SMALL_MAX_HP:
                small.add(r["part_number"])
            elif min(hps) >= LARGE_MIN_HP and _type(r) in SLIP_ON_TYPES:
                large_slip.add(r["part_number"])
        assert small == SMALL_EXHAUSTS
        assert large_slip == LARGE_SLIP_ONS


class TestShippedRows:
    @pytest.mark.parametrize(
        ("part_numbers", "gain", "phrase", "n"),
        [
            # 25, then 23: two Akrapovic rows with no real product removed
            # (section 27)
            # 22 after section 28 removed the H'ness CB350 row; 21 after
            # section 29 removed FMF's Benelli 502C slip-on
            # 20 since the KTM 390 SC1-R row was removed (section 31); 22 since
            # the FMF and SuperTrapp universal slip-ons' small-band rows joined
            # (section 39); 23 since section 41 removed Austin's 250 cc and
            # FMF's 300 cc rows and added the Ninja 300, Versys-X 300 and
            # GT250R slip-ons; 28 with the Mivv and GPR exhausts for five
            # 125 cc singles Daytona's row left without one (section 48); 30
            # since section 49 removed Red Baron's phantom and added three
            # slip-ons for the bikes it left without one; 25 after section 50
            # removed five Indian small-bike exhausts; 30 since section 51
            # restored Red Baron's and four of the five, marked unverified; 31
            # since section 53 removed HP Corse's Royal Enfield 350 row and
            # added Zard's Meteor 350 and HNTR 350 slip-ons; 29 since section
            # 83 removed Vance & Hines's X440 and Arrow's RE 650 rows
            (SMALL_EXHAUSTS, SMALL_EXHAUST_GAIN, "up to 50 hp", 29),
            # 28 since section 29 removed the Toce Rocket 3 and Cobra Scout
            # slip-ons; 33 since five rows catalogued as full systems are
            # their makers' slip-ons (section 30)
            # 34 since the R1 row became SC-Project's Oval slip-on pair
            # (section 31); 35 with SuperTrapp's large-band row (section 39);
            # 33 since section 41 removed the Asheville and 'Yosh' rows; still
            # 33 after sections 83-84 (HP Corse's M 1000 RR row out, LeoVince's
            # RSV4 row in as the Factory S slip-on)
            (LARGE_SLIP_ONS, LARGE_SLIP_ON_GAIN, "from 80 hp", 33),
        ],
    )
    def test_every_class_row_carries_its_gain(
        self, conn, part_numbers, gain, phrase, n
    ):
        rows = _members(conn, part_numbers)
        assert len(rows) == n
        for row in rows:
            p = _params(row)
            for key in ("param_overrides", "param_deltas"):
                assert _HP not in (p[key] or {}), (row["id"], key)
                assert _TQ not in (p[key] or {}), (row["id"], key)
            assert p["param_multipliers"] == {_HP: gain, _TQ: gain}, row["id"]
            specs = json.loads(row["specifications"])
            assert phrase in specs["power_source"], row["id"]

    def test_mass_changes_are_kept(self, conn):
        rows = _members(conn, SMALL_EXHAUSTS | LARGE_SLIP_ONS)
        with_mass = [r for r in rows if _MASS in (_params(r)["param_deltas"] or {})]
        # 36, then 34: the two removed Akrapovic rows had mass deltas (section 27);
        # 33 after the CB350 row went too (section 28); 35 since the KTM 1290
        # Super Adventure and Norden 901 slip-ons carry their printed weight
        # change (section 32)
        # 36 with FMF's small-band universal slip-on (section 39); 37 since
        # the Africa Twin's Rally Raid slip-on carries its printed weight
        # change (section 40); 38 with Yoshimura's Versys-X 300 slip-on and
        # its printed saving (section 41); 41 with Mivv's printed savings on
        # the YZF-R125/MT-125, GSX-R125/GSX-S125 and CB125R systems (section 48);
        # still 41 after section 49 (Red Baron's unsourced -1.8 kg out,
        # LeoVince's printed MT-25 saving in); 36 after section 50 removed five
        # Indian small-bike exhausts, each with an unsourced mass change; 41
        # since section 51 restored five of the six removed rows; 42 since
        # section 53 removed HP Corse's Royal Enfield 350 row (unsourced mass
        # change) and added Zard's two slip-ons with their printed savings; 41 since
        # sections 83-84 (three rows out, LeoVince's Factory S in)
        assert len(with_mass) == 41
        for r in with_mass:
            assert -8.5 < _params(r)["param_deltas"][_MASS] < 0

    def test_other_exhausts_keep_their_values(self, conn):
        others = [
            r
            for r in _rows(conn)
            if exclusive_slot(r) == "exhaust"
            and r["part_number"] not in SMALL_EXHAUSTS | LARGE_SLIP_ONS
            and r["part_number"] not in MAKER_DYNO
        ]
        # 44 since section 29 removed seven full systems from this group; 39
        # since five joined the big slip-on class as slip-ons (section 30)
        assert len(others) >= 35
        for r in others:
            specs = json.loads(r["specifications"] or "{}")
            assert "exhaust dyno tests" not in specs.get("power_source", ""), r["id"]
        # full systems outside these classes carry their fixed hp figure or the
        # layout factor of seed_catalogs/full_systems.py
        fulls = [r for r in others if _type(r) in ("full", "full_system")]
        fixed = [r for r in fulls if _HP in (_params(r)["param_deltas"] or {})]
        by_layout = [
            r
            for r in fulls
            if "full-system dyno table"
            in json.loads(r["specifications"]).get("power_source", "")
        ]
        # 18: the litre-superbike and Ducati systems hold the 'exhaust+ecu'
        # slot and are pinned in tests/test_full_systems.py (report sections
        # 17 and 20); the R1 system joined the litre class once its FZ1 Fazer
        # fit went (section 19); the V-Strom 650 system carries its own
        # bike's table (section 20); 17 since the Tiger 1200 row was renamed
        # to Akrapovic's slip-on and carries its table (section 28); 13 since
        # section 29 removed the V-Strom 650, Versys 1000, F 850 GS and
        # Rocket 3 systems, and 11 fixed since it removed the two VMAX
        # systems and V&H's FTR 1200 2-into-1; 11 and 7 since section 30
        # found six of them to be slip-ons (Norden 901, Rebel 1100; KTM 1290
        # Super Adventure, R 1200 GS, V85 TT, Chief); 6 fixed since section 39
        # removed Arrow's "Indian 400cc" system; 10 by layout since section
        # 41 removed the "MivaCorp" 600 system; Yoshimura's AT2 system for
        # the 2021 Hayabusa carries the gain its page prints (section 82)
        printed = [r for r in fulls if r["part_number"] in ADDED_ROWS]
        assert [r["part_number"] for r in printed] == ["YOSH-11211AP520"]
        assert len(fixed) >= 6 and len(by_layout) == 10
        assert len(fixed) + len(by_layout) + len(printed) == len(fulls)


class TestThroughTheSimulator:
    @pytest.mark.parametrize(
        ("part_numbers", "gain", "lo", "hi"),
        [
            (SMALL_EXHAUSTS, SMALL_EXHAUST_GAIN, 0, SMALL_MAX_HP),
            (LARGE_SLIP_ONS, LARGE_SLIP_ON_GAIN, LARGE_MIN_HP, 400),
        ],
    )
    def test_peak_power_rises_by_the_gain(
        self, conn, bikes, part_numbers, gain, lo, hi
    ):
        checked = 0
        for part in _members(conn, part_numbers):
            fits = [b for b in bikes if is_compatible(part, b)[0]]
            assert fits, f"part {part['id']} fits no bike"
            for b in (fits[0], fits[-1]):
                assert lo <= _class_hp(b) <= hi, (part["id"], b["model_name"])
                cfg_row = conn.execute(
                    "SELECT * FROM bike_configs WHERE bike_model_id=? "
                    "AND is_current=1 ORDER BY id DESC LIMIT 1",
                    (b["id"],),
                ).fetchone()
                if cfg_row is None:
                    continue
                cfg = db_row_to_config(dict(cfg_row))
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore")
                    new = apply_part_to_config(cfg, part)
                assert new.engine.peak_power_hp / cfg.engine.peak_power_hp == (
                    pytest.approx(gain, rel=1e-9)
                ), (part["id"], b["model_name"])
                checked += 1
        assert checked >= len(part_numbers)


class TestPatchAndSeed:
    def test_patch_is_idempotent_and_fixes_an_unpatched_copy(self, db_path, conn):
        patch = _load_patch()
        res = patch.apply(db_path)
        assert res["small"]["changed"] == res["large_slip_on"]["changed"] == 0
        members = SMALL_EXHAUSTS | LARGE_SLIP_ONS
        shipped = {r["id"]: _params(r) for r in _members(conn, members)}
        tmp = tempfile.mkdtemp(prefix="mq_exhaust_class_old_")
        try:
            old = os.path.join(tmp, "old.db")
            shutil.copyfile(db_path, old)
            c = sqlite3.connect(old)
            # the values two rows were written with before the audit
            c.execute(
                "UPDATE parts SET param_deltas=?, param_multipliers=NULL "
                "WHERE part_number='FMF-PC4-SM'",
                (json.dumps({_HP: 1.5, _MASS: -1.8}),),
            )
            c.execute(
                "UPDATE parts SET param_deltas=?, param_multipliers=NULL "
                "WHERE part_number='AR-GSXR-PR'",
                (json.dumps({_HP: 8.5, _TQ: 5.5}),),
            )
            c.commit()
            c.close()
            res = patch.apply(old)
            assert res["small"]["changed"] == res["large_slip_on"]["changed"] == 1
            c = sqlite3.connect(old)
            c.row_factory = sqlite3.Row
            for row in _members(c, members):
                assert _params(row) == shipped[row["id"]], row["id"]
            c.close()
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_protected_rows_are_left_alone(self, db_path):
        c = sqlite3.connect(db_path)
        try:
            top = c.execute("SELECT MAX(id) FROM parts").fetchone()[0]
            res = apply_exhaust_class_gain(c, min_id=top, dry_run=True)
            empty = {"changed": [], "unchanged": []}
            assert res == {"small": empty, "large_slip_on": empty}
        finally:
            c.close()

    def test_fresh_seed_carries_the_same_values(self, conn):
        """Seed-source fold rule: the patch is never the only carrier."""
        from motoquant.database.connection import MotoQuantDB
        from motoquant.database.seed import seed_all

        members = SMALL_EXHAUSTS | LARGE_SLIP_ONS
        logging.disable(logging.CRITICAL)
        try:
            fresh = MotoQuantDB(":memory:")
            fresh.initialize()
            seed_all(fresh)
            fresh.conn.row_factory = sqlite3.Row
            seeded = {
                (r["brand"], r["part_number"]): r for r in _members(fresh.conn, members)
            }
            fresh.close()
        finally:
            logging.disable(logging.NOTSET)
        shipped = {(r["brand"], r["part_number"]): r for r in _members(conn, members)}
        assert set(seeded) == set(shipped)
        for key, row in shipped.items():
            assert _params(seeded[key]) == _params(row), key
