"""
Generic exhaust phantoms out, real slip-ons for three small twins in (Dec 2026)
==============================================================================

Mod audit section 41 (``reports/mod_audit_2026_12.md``). Five generic exhaust
rows name a maker that does not exist, or one that sells that kind of exhaust
for none or almost none of the bikes they fit; they are removed
(``seed_catalogs/phantom_parts.py``). Austin's 250 cc slip-on was the only
exhaust of the Ninja 300, Versys-X 300 and GT250R, so each gets the slip-on
its maker or a dealer lists for it by name
(``seed_catalogs/small_twin_exhausts.py``).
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
    LARGE_SLIP_ONS,
    SMALL_EXHAUST_GAIN,
    SMALL_EXHAUSTS,
)
from motoquant.database.seed_catalogs.full_systems import FULL_I4_SYSTEMS
from motoquant.database.seed_catalogs.phantom_parts import REMOVED_PARTS
from motoquant.database.seed_catalogs.small_twin_exhausts import (
    SMALL_TWIN_EXHAUSTS,
    apply_small_twin_exhausts,
    price_inr,
)
from motoquant.database.seed_catalogs.stroke_fitment import FOUR_STROKE_ONLY
from motoquant.parts import is_compatible
from motoquant.parts.power_bands import SMALL_MAX_HP

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_PATCH = _REPO / "scripts" / "patch_2026_12_15_small_twin_exhausts.py"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"
_MAKEFILE = _REPO / "Makefile"
_HP = "engine.peak_power_hp"
_TQ = "engine.peak_torque_nm"
_MASS = "chassis.dry_mass_kg"
_REMOVED = ["ASH-RACE-1K", "MIV-600-FS", "YOSH-R77-600", "AU-250-RACE", "FMF-300-FULL"]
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


def _load_patch():
    spec = importlib.util.spec_from_file_location("patch_small_twin_exhausts", _PATCH)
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
                f"({','.join('?' * len(SMALL_TWIN_EXHAUSTS))})",
                list(SMALL_TWIN_EXHAUSTS),
            )
        }
    finally:
        c.close()


@pytest.fixture(scope="module")
def db_path():
    tmp = tempfile.mkdtemp(prefix="mq_small_twin_exhausts_")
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
            for b in c.execute("SELECT * FROM bike_models ORDER BY id")
        ]
    finally:
        c.close()
    rows = _rows(db_path)
    fits = {pn: [b for b in bikes if is_compatible(r, b)[0]] for pn, r in rows.items()}
    return rows, fits, bikes


@pytest.fixture(scope="module")
def evidence():
    return json.loads(_EVIDENCE.read_text())


class TestRemoved:
    def test_each_removal_was_searched_twice(self, evidence):
        rows = evidence["phantom_parts"]["rows"]
        for pn in _REMOVED:
            assert pn in REMOVED_PARTS, pn
            e = rows[pn]
            assert e["search_1"] and e["search_2"].startswith("not found"), pn
            assert e["quarter_mile_gain_s"]["bikes"] > 0, pn

    def test_removed_rows_are_gone_and_out_of_the_class_lists(self, db_path):
        c = sqlite3.connect(db_path)
        try:
            for pn in _REMOVED:
                assert not c.execute(
                    "SELECT 1 FROM parts WHERE part_number = ?", (pn,)
                ).fetchone(), pn
                assert pn not in SMALL_EXHAUSTS | LARGE_SLIP_ONS, pn
                assert pn not in FULL_I4_SYSTEMS | FOUR_STROKE_ONLY.keys(), pn
        finally:
            c.close()


class TestRows:
    def test_each_row_fits_its_named_bike_only(self, shipped):
        rows, fits, _ = shipped
        assert sorted(rows) == sorted(SMALL_TWIN_EXHAUSTS)
        for pn, e in SMALL_TWIN_EXHAUSTS.items():
            assert sorted(b["model_name"] for b in fits[pn]) == sorted(e["models"]), pn

    def test_each_row_carries_the_small_class_gain(self, shipped):
        rows, fits, _ = shipped
        for pn, row in rows.items():
            assert pn in SMALL_EXHAUSTS, pn
            assert all(b["peak_power_hp"] <= SMALL_MAX_HP for b in fits[pn]), pn
            mult = _j(row["param_multipliers"])
            assert mult == {_HP: SMALL_EXHAUST_GAIN, _TQ: SMALL_EXHAUST_GAIN}, pn
            deltas = _j(row["param_deltas"])
            assert _HP not in deltas and _TQ not in deltas, pn

    def test_only_a_printed_weight_writes_a_mass_change(self, shipped):
        rows, _, _ = shipped
        for pn, row in rows.items():
            e = SMALL_TWIN_EXHAUSTS[pn]
            deltas = _j(row["param_deltas"])
            specs = _j(row["specifications"])
            if e["weight_source"]:
                assert deltas == {_MASS: e["mass_delta_kg"]}, pn
                assert specs["weight_source"] == e["weight_source"], pn
            else:
                assert not deltas and "weight_source" not in specs, pn
            assert "unsourced" not in specs, pn

    def test_price_is_the_page_price(self, shipped):
        rows, _, _ = shipped
        for pn, row in rows.items():
            e = SMALL_TWIN_EXHAUSTS[pn]
            assert row["price_inr"] == pytest.approx(price_inr(e)), pn
            assert _j(row["specifications"])["maker_part_number"] == e["code"], pn
            assert row["retailer_url"].startswith("https://"), pn

    def test_every_bike_keeps_an_exhaust(self, shipped):
        rows, fits, bikes = shipped
        covered = {b["model_name"] for pn in rows for b in fits[pn]}
        assert covered == {
            "Ninja 300 (2013-2024)",
            "Versys-X 300 (2017-2024)",
            "GT250R (2008-2016)",
        }


class TestPatch:
    def test_runs_last_after_the_passes_it_reruns(self):
        text = _MAKEFILE.read_text()
        chain = text.split("RESEED_CHAIN :=", 1)[1].split("\n\n", 1)[0]
        names = chain.replace("\\", " ").split()
        at = names.index("patch_2026_12_15_small_twin_exhausts")
        for earlier in (
            "patch_2026_12_15_exhaust_class",
            "patch_2026_12_15_remove_phantom_parts",
            "patch_2026_12_15_value_sources",
            "patch_2026_12_15_universal_exhausts",
        ):
            assert names.index(earlier) < at, earlier

    def test_adds_the_rows_to_an_older_catalog(self, shipped):
        rows, _, _ = shipped
        tmp = tempfile.mkdtemp(prefix="mq_small_twin_old_")
        try:
            old_db = os.path.join(tmp, "motoquant.db")
            shutil.copyfile(_SHIPPED_DB, old_db)
            c = sqlite3.connect(old_db)
            for pn in SMALL_TWIN_EXHAUSTS:
                c.execute("DELETE FROM parts WHERE part_number = ?", (pn,))
            c.commit()
            c.close()
            patch = _load_patch()
            res = patch.apply(old_db)
            assert sorted(res["added"]) == sorted(SMALL_TWIN_EXHAUSTS)
            assert res["class_rows_changed"] == [] and res["marks_changed"] == []
            after = _rows(old_db)
            for pn, row in rows.items():
                assert _cmp(after[pn]) == _cmp(row), pn
            again = patch.apply(old_db)
            assert again["added"] == again["rewritten"] == again["removed"] == []
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_protected_rows_are_left_alone(self, db_path):
        c = sqlite3.connect(db_path)
        try:
            top = c.execute("SELECT MAX(id) FROM parts").fetchone()[0]
            res = apply_small_twin_exhausts(c, min_id=top, dry_run=True)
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
        rows, _, _ = shipped
        for pn in _REMOVED:
            assert pn not in seeded, pn
        for pn, row in rows.items():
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
