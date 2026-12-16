"""
Real exhausts for the small singles Daytona's row left without one (Dec 2026)
============================================================================

Mod audit sections 48 and 49 (``reports/mod_audit_2026_12.md``). Section 46
narrowed Daytona's "TPS Full System SE Asia 150", a product Daytona does not
sell, and left 32 small four-strokes with no exhaust row
(``maker_lines_daytona.NO_EXHAUST_BIKES``); section 49 removed Red Baron's
shorty slip-on, which neither search found, the only exhaust of three more
(section 51 restored it, marked unverified). Each
gets the exhaust its maker or a dealer lists for it by name, one row per real
product (``seed_catalogs/small_single_exhausts.py``). Section 53 adds Zard's
own slip-ons for the Royal Enfield Meteor 350 and HNTR 350, which Zard's
"Conical" row (its 2006-09 Bullet slip-on) had stood in for.
"""

from __future__ import annotations

import importlib.util
import json
import logging
import os
import shutil
import sqlite3
import tempfile
from pathlib import Path

import pytest

from motoquant.database.parts_repo import enrich_bike_row_for_fitment
from motoquant.database.seed_catalogs.exhaust_class import (
    SMALL_EXHAUST_GAIN,
    SMALL_EXHAUSTS,
)
from motoquant.database.seed_catalogs.maker_lines_daytona import NO_EXHAUST_BIKES
from motoquant.database.seed_catalogs.phantom_parts import REMOVED_PARTS
from motoquant.database.seed_catalogs.small_single_exhausts import (
    COVERED_BIKES,
    FITTED_BIKES,
    SMALL_SINGLE_EXHAUSTS,
    apply_small_single_exhausts,
    price_inr,
)
from motoquant.database.seed_catalogs.unverified_parts import UNVERIFIED_PARTS
from motoquant.parts import is_compatible
from motoquant.parts.power_bands import SMALL_MAX_HP
from tests.test_catalog_integration import KNOWN_EXHAUST_GAPS, KNOWN_LOW_PART_COUNT

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_PATCH = _REPO / "scripts" / "patch_2026_12_16_small_single_exhausts.py"
_RB_PATCH = _REPO / "scripts" / "patch_2026_12_16_red_baron_phantom.py"
# the bikes whose only exhaust row was Red Baron's phantom (section 49)
_RED_BARON_ONLY = {
    ("Yamaha", "YZF-R25 (Indonesia) (2014-2018)"),
    ("Yamaha", "MT-25 (2014-2026)"),
    ("Yamaha", "Aerox 155 (SE Asia) (2020-2026)"),
}
# the Royal Enfield 350s Zard sells its own slip-on for (section 53)
_ZARD_RE350 = {
    ("Royal Enfield", "Meteor 350 (2020-2026)"),
    ("Royal Enfield", "Hunter 350 (2022-2026)"),
}
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"
_MAKEFILE = _REPO / "Makefile"
_HP = "engine.peak_power_hp"
_TQ = "engine.peak_torque_nm"
_MASS = "chassis.dry_mass_kg"
_SKIP = {"id", "created_at", "updated_at"}
_JSON = {
    "fitment_rules",
    "specifications",
    "param_overrides",
    "param_deltas",
    "param_multipliers",
}


def _j(v) -> dict:
    return json.loads(v) if v else {}


def _cmp(row: dict) -> dict:
    return {k: (_j(v) if k in _JSON else v) for k, v in row.items() if k not in _SKIP}


def _load_patch(path=_PATCH):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _rows(path) -> dict[str, dict]:
    c = sqlite3.connect(path)
    c.row_factory = sqlite3.Row
    try:
        return {
            r["part_number"]: dict(r)
            for r in c.execute(
                f"SELECT * FROM parts WHERE part_number IN "
                f"({','.join('?' * len(SMALL_SINGLE_EXHAUSTS))})",
                list(SMALL_SINGLE_EXHAUSTS),
            )
        }
    finally:
        c.close()


@pytest.fixture(scope="module")
def db_path():
    tmp = tempfile.mkdtemp(prefix="mq_small_single_exhausts_")
    path = os.path.join(tmp, "motoquant.db")
    shutil.copyfile(_SHIPPED_DB, path)
    yield path
    shutil.rmtree(tmp, ignore_errors=True)


@pytest.fixture(scope="module")
def shipped(db_path):
    c = sqlite3.connect(db_path)
    c.row_factory = sqlite3.Row
    try:
        bikes = [
            enrich_bike_row_for_fitment(c, dict(b))
            for b in c.execute(
                """SELECT bm.*, m.name AS manufacturer FROM bike_models bm
                   JOIN manufacturers m ON m.id = bm.manufacturer_id
                   ORDER BY bm.id"""
            )
        ]
        exhausts = [
            dict(r)
            for r in c.execute(
                """SELECT p.* FROM parts p JOIN parts_categories pc
                   ON pc.id = p.category_id WHERE pc.name = 'exhaust'"""
            )
        ]
    finally:
        c.close()
    rows = _rows(db_path)
    fits = {pn: [b for b in bikes if is_compatible(r, b)[0]] for pn, r in rows.items()}
    return rows, fits, bikes, exhausts


class TestRows:
    def test_each_row_fits_its_named_bikes_only(self, shipped):
        rows, fits, _, _ = shipped
        assert sorted(rows) == sorted(SMALL_SINGLE_EXHAUSTS)
        for pn, e in SMALL_SINGLE_EXHAUSTS.items():
            assert sorted(b["model_name"] for b in fits[pn]) == sorted(e["models"]), pn
            assert {b["manufacturer"] for b in fits[pn]} == {e["manufacturer"]}, pn

    def test_rows_are_for_bikes_a_phantom_row_left_without_an_exhaust(self):
        assert COVERED_BIKES <= set(NO_EXHAUST_BIKES)
        assert FITTED_BIKES == COVERED_BIKES | _RED_BARON_ONLY | _ZARD_RE350
        # section 51 restored Red Baron's row, marked unverified; the three
        # slip-ons stay, as real products for those bikes
        assert "RB-SHORTY-IN" in UNVERIFIED_PARTS
        assert "RB-SHORTY-IN" not in REMOVED_PARTS
        for pn, e in SMALL_SINGLE_EXHAUSTS.items():
            if e["section"] == 49:
                assert {(e["manufacturer"], m) for m in e["models"]} <= _RED_BARON_ONLY
            if e["section"] == 53:
                assert {(e["manufacturer"], m) for m in e["models"]} <= _ZARD_RE350
                assert e["brand"] == "Zard", pn
        for pn, e in SMALL_SINGLE_EXHAUSTS.items():
            assert len(set(e["models"])) == len(e["models"]), pn
        # one row per real product per bike
        bikes = [m for e in SMALL_SINGLE_EXHAUSTS.values() for m in e["models"]]
        assert len(bikes) == len(set(bikes))

    def test_each_row_carries_the_small_class_gain(self, shipped):
        rows, fits, _, _ = shipped
        for pn, row in rows.items():
            assert pn in SMALL_EXHAUSTS, pn
            assert all(b["peak_power_hp"] <= SMALL_MAX_HP for b in fits[pn]), pn
            mult = _j(row["param_multipliers"])
            assert mult == {_HP: SMALL_EXHAUST_GAIN, _TQ: SMALL_EXHAUST_GAIN}, pn
            deltas = _j(row["param_deltas"])
            assert _HP not in deltas and _TQ not in deltas, pn

    def test_only_a_printed_weight_writes_a_mass_change(self, shipped):
        rows, _, _, _ = shipped
        for pn, row in rows.items():
            e = SMALL_SINGLE_EXHAUSTS[pn]
            deltas = _j(row["param_deltas"])
            specs = _j(row["specifications"])
            if e["weight_source"]:
                assert e["mass_delta_kg"] < 0, pn
                assert deltas == {_MASS: e["mass_delta_kg"]}, pn
                assert specs["weight_source"] == e["weight_source"], pn
            else:
                assert e["mass_delta_kg"] is None, pn
                assert not deltas and "weight_source" not in specs, pn
            assert "unsourced" not in specs, pn

    def test_type_and_price_are_the_page_values(self, shipped):
        rows, _, _, _ = shipped
        for pn, row in rows.items():
            e = SMALL_SINGLE_EXHAUSTS[pn]
            specs = _j(row["specifications"])
            assert specs["type"] == e["type"] in ("full_system", "slip_on"), pn
            assert specs["maker_part_number"] == e["code"], pn
            assert row["price_inr"] == pytest.approx(price_inr(e)), pn
            assert row["retailer_url"].startswith("https://"), pn
            assert specs["added"]["audit"] == f"mod audit section {e['section']}", pn

    def test_covered_bikes_have_an_exhaust_and_leave_the_gap_lists(self, shipped):
        rows, fits, _, exhausts = shipped
        covered = {
            (b["manufacturer"], b["model_name"]) for pn in rows for b in fits[pn]
        }
        assert covered == set(FITTED_BIKES)
        for maker, model in COVERED_BIKES:
            assert f"{maker} {model}" not in KNOWN_EXHAUST_GAPS, model
            assert model not in KNOWN_LOW_PART_COUNT, model
        # the bikes still on the gap list have no exhaust row at all
        left = set(NO_EXHAUST_BIKES) - COVERED_BIKES
        for b in shipped[2]:
            if (b["manufacturer"], b["model_name"]) in left:
                assert f"{b['manufacturer']} {b['model_name']}" in KNOWN_EXHAUST_GAPS
                assert not any(is_compatible(p, b)[0] for p in exhausts), b[
                    "model_name"
                ]


class TestPatch:
    def test_runs_last_after_the_passes_it_reruns(self):
        text = _MAKEFILE.read_text()
        chain = text.split("RESEED_CHAIN :=", 1)[1].split("\n\n", 1)[0]
        names = chain.replace("\\", " ").split()
        at = names.index("patch_2026_12_16_small_single_exhausts")
        for earlier in (
            "patch_2026_12_15_exhaust_class",
            "patch_2026_12_15_value_sources",
            "patch_2026_12_15_small_twin_exhausts",
            "patch_2026_12_16_maker_lines",
            "patch_2026_12_16_layout_proxies",
        ):
            assert names.index(earlier) < at, earlier

    def test_patch_is_idempotent_on_the_shipped_catalog(self, db_path):
        res = _load_patch().apply(db_path)
        assert res == {
            "added": [],
            "rewritten": [],
            "class_rows_changed": [],
            "marks_changed": [],
        }

    def test_red_baron_patch_runs_last_and_is_idempotent(self, db_path):
        text = _MAKEFILE.read_text()
        chain = text.split("RESEED_CHAIN :=", 1)[1].split("\n\n", 1)[0]
        names = chain.replace("\\", " ").split()
        at = names.index("patch_2026_12_16_red_baron_phantom")
        assert at > names.index("patch_2026_12_16_small_single_exhausts")
        assert at > names.index("patch_2026_12_15_remove_phantom_parts")
        res = _load_patch(_RB_PATCH).apply(db_path)
        assert res == {
            "removed": [],
            "added": [],
            "rewritten": [],
            "class_rows_changed": [],
            "marks_changed": [],
        }

    def test_adds_the_rows_to_an_older_catalog(self, shipped):
        rows = shipped[0]
        tmp = tempfile.mkdtemp(prefix="mq_small_single_old_")
        try:
            old_db = os.path.join(tmp, "motoquant.db")
            shutil.copyfile(_SHIPPED_DB, old_db)
            c = sqlite3.connect(old_db)
            for pn in SMALL_SINGLE_EXHAUSTS:
                c.execute("DELETE FROM parts WHERE part_number = ?", (pn,))
            c.commit()
            c.close()
            patch = _load_patch()
            res = patch.apply(old_db)
            assert sorted(res["added"]) == sorted(SMALL_SINGLE_EXHAUSTS)
            assert res["class_rows_changed"] == [] and res["marks_changed"] == []
            after = _rows(old_db)
            for pn, row in rows.items():
                assert _cmp(after[pn]) == _cmp(row), pn
            again = patch.apply(old_db)
            assert again["added"] == again["rewritten"] == []
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_protected_rows_are_left_alone(self, db_path):
        c = sqlite3.connect(db_path)
        try:
            top = c.execute("SELECT MAX(id) FROM parts").fetchone()[0]
            res = apply_small_single_exhausts(c, min_id=top, dry_run=True)
            assert res == {"added": [], "changed": [], "unchanged": []}
        finally:
            c.close()

    def test_fresh_seed_carries_the_same_rows(self, shipped):
        """Seed-source fold rule: the patch is never the only carrier."""
        from motoquant.database.connection import MotoQuantDB
        from motoquant.database.seed import seed_all

        logging.disable(logging.CRITICAL)
        try:
            fresh = MotoQuantDB(":memory:")
            fresh.initialize()
            seed_all(fresh)
            fresh.conn.row_factory = sqlite3.Row
            seeded = {
                r["part_number"]: dict(r)
                for r in fresh.conn.execute("SELECT * FROM parts")
            }
            fresh.close()
        finally:
            logging.disable(logging.NOTSET)
        for pn, row in shipped[0].items():
            s = seeded[pn]
            for key in ("brand", "model_name", "retailer", "retailer_url"):
                assert s[key] == row[key], (pn, key)
            assert s["price_inr"] == pytest.approx(row["price_inr"]), pn
            for key in (
                "fitment_rules",
                "specifications",
                "param_deltas",
                "param_multipliers",
            ):
                assert _j(s[key]) == _j(row[key]), (pn, key)


class TestEvidence:
    def test_evidence_holds_each_row_read_twice(self):
        data = json.loads(_EVIDENCE.read_text(encoding="utf-8"))
        block = data["small_single_exhausts"]
        assert set(block["rows"]) == set(SMALL_SINGLE_EXHAUSTS)
        for pn, e in SMALL_SINGLE_EXHAUSTS.items():
            ev = block["rows"][pn]
            assert set(ev["bikes"]) == set(e["models"]), pn
            assert ev["read_1"] and ev["read_2"].startswith("a fresh reader"), pn
            assert ev["mass_change_kg"] == e["mass_delta_kg"], pn
            amount, currency, _ = e["price"]
            assert ev["price"].startswith(f"{currency} {amount:.2f}"), pn
            assert set(ev["quarter_mile_gain_s"]) == set(e["models"]), pn
        batch = {m for ms in block["batches"].values() for m in ms}
        assert batch == {m for _, m in FITTED_BIKES}
