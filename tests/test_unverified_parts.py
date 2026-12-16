"""Mod audit section 51: removed rows restored as unverified.

Sections 49 and 50 removed six exhausts after two searches found no such
product. Five of those removals rested on searches alone: the channels such a
seller would use (its own site, marketplaces, Instagram) could not be read.
Those five come back with their old ids, fit and values, marked unverified
(``seed_catalogs/unverified_parts.py``). These tests hold:

* each restored row is off the removal list and has its section 51 re-check
  in the evidence file;
* the shipped rows are the stored rows plus the mark, carry the small-bike
  class gain, and fit the bikes they fitted before removal;
* the patch runs last and restores the rows into a catalog that lacks them;
* a fresh seed carries the rows and the mark.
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
from motoquant.database.seed_catalogs.phantom_parts import REMOVED_PARTS
from motoquant.database.seed_catalogs.unverified_parts import (
    MARK_KEY,
    ROWS,
    UNVERIFIED_PARTS,
    apply_unverified_parts,
    mark,
)
from motoquant.parts import is_compatible

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_MAKEFILE = _REPO / "Makefile"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"
_PATCH = _REPO / "scripts" / "patch_2026_12_16_unverified_parts.py"
_NAME = "patch_2026_12_16_unverified_parts"
_HP = "engine.peak_power_hp"
_TQ = "engine.peak_torque_nm"

# part -> how many catalog bikes it fits (as before its removal)
N_FITTED = {
    "RB-SHORTY-IN": 61,
    "KH-EX-NS200-FULL": 4,
    "TFC-APACHE310-FULL": 1,
    "DYS-XTREME160-FULL": 1,
    "TSL-CB300R-SLP": 1,
}
# values the class and mark passes write, which ROWS leaves out
_DERIVED = {"power_source", "unsourced", MARK_KEY}
_COMPARED = (
    "brand",
    "model_name",
    "fitment_rules",
    "param_overrides",
    "param_deltas",
    "param_multipliers",
    "price_inr",
    "price_usd",
    "mrp_inr",
    "retailer",
    "retailer_url",
    "availability",
)


def _load_patch():
    spec = importlib.util.spec_from_file_location("patch_unverified", _PATCH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_JSON_COLS = {
    "fitment_rules",
    "specifications",
    "param_overrides",
    "param_deltas",
    "param_multipliers",
}


def _val(row: dict, col: str):
    v = row[col]
    return json.loads(v) if col in _JSON_COLS and isinstance(v, str) else v


def _j(v):
    return json.loads(v) if isinstance(v, str) else v


def _rows(path: str) -> dict[str, dict]:
    c = sqlite3.connect(path)
    c.row_factory = sqlite3.Row
    try:
        return {
            r["part_number"]: dict(r)
            for r in c.execute(
                f"SELECT * FROM parts WHERE part_number IN "
                f"({', '.join('?' for _ in UNVERIFIED_PARTS)})",
                list(UNVERIFIED_PARTS),
            )
        }
    finally:
        c.close()


@pytest.fixture(scope="module")
def db_path():
    tmp = tempfile.mkdtemp(prefix="mq_unverified_")
    path = os.path.join(tmp, "motoquant.db")
    shutil.copyfile(_SHIPPED_DB, path)
    yield path
    shutil.rmtree(tmp, ignore_errors=True)


@pytest.fixture(scope="module")
def bikes(db_path):
    c = sqlite3.connect(db_path)
    c.row_factory = sqlite3.Row
    try:
        return [
            enrich_bike_row_for_fitment(c, dict(r))
            for r in c.execute(
                "SELECT bm.*, m.name AS manufacturer FROM bike_models bm "
                "JOIN manufacturers m ON m.id = bm.manufacturer_id"
            )
        ]
    finally:
        c.close()


class TestEvidence:
    def test_restored_rows_are_off_the_removal_list_with_their_recheck(self):
        ev = json.loads(_EVIDENCE.read_text())
        rows = ev["unverified_parts"]["rows"]
        assert set(rows) == set(UNVERIFIED_PARTS) == set(ROWS) == set(N_FITTED)
        assert not set(rows) & set(ev["phantom_parts"]["rows"])
        for pn, row in rows.items():
            assert pn not in REMOVED_PARTS, pn
            assert row["search_2"].startswith("not found"), pn
            rc = row["recheck"]
            assert rc["queries"] and rc["returned"] and rc["not_read"], pn
            assert rc["verdict"].startswith("unverified"), pn

    def test_the_mark_says_what_was_and_was_not_read(self):
        for pn, e in UNVERIFIED_PARTS.items():
            m = mark(pn)
            assert m["status"] == "unverified", pn
            assert m["audit"] == "mod audit section 51", pn
            assert m["searched"] == e["searched"] and m["not_read"] == e["not_read"]


class TestShippedRows:
    def test_rows_are_the_stored_rows_plus_the_mark(self, db_path):
        rows = _rows(db_path)
        assert set(rows) == set(ROWS)
        for pn, row in rows.items():
            stored = ROWS[pn]
            assert row["id"] == stored["id"], pn
            for col in _COMPARED:
                assert _val(row, col) == stored[col], (pn, col)
            specs = _j(row["specifications"])
            assert specs[MARK_KEY] == mark(pn), pn
            kept = {k: v for k, v in specs.items() if k not in _DERIVED}
            assert kept == stored["specifications"], pn

    def test_rows_carry_the_small_class_gain_and_their_old_fit(self, db_path, bikes):
        rows = _rows(db_path)
        for pn, row in rows.items():
            assert pn in SMALL_EXHAUSTS, pn
            mult = _j(row["param_multipliers"])
            assert mult == {_HP: SMALL_EXHAUST_GAIN, _TQ: SMALL_EXHAUST_GAIN}, pn
            fits = [b for b in bikes if is_compatible(row, b)[0]]
            assert len(fits) == N_FITTED[pn], (pn, len(fits))


class TestPatch:
    def test_runs_last_and_is_idempotent(self, db_path):
        text = _MAKEFILE.read_text()
        chain = text.split("RESEED_CHAIN :=", 1)[1].split("\n\n", 1)[0]
        names = chain.replace("\\", " ").split()
        assert names[-1] == _NAME
        res = _load_patch().apply(db_path)
        assert all(v == [] for v in res.values()), res

    def test_restores_the_rows_into_a_catalog_that_lacks_them(self, db_path):
        shipped = _rows(db_path)
        tmp = tempfile.mkdtemp(prefix="mq_unverified_old_")
        try:
            old_db = os.path.join(tmp, "motoquant.db")
            shutil.copyfile(_SHIPPED_DB, old_db)
            c = sqlite3.connect(old_db)
            for pn in UNVERIFIED_PARTS:
                c.execute("DELETE FROM parts WHERE part_number = ?", (pn,))
            c.commit()
            c.close()
            patch = _load_patch()
            res = patch.apply(old_db)
            assert sorted(res["restored"]) == sorted(UNVERIFIED_PARTS)
            after = _rows(old_db)
            for pn, row in shipped.items():
                for col in ("id", "specifications", *_COMPARED):
                    assert _val(after[pn], col) == _val(row, col), (pn, col)
            again = patch.apply(old_db)
            assert all(v == [] for v in again.values()), again
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_protected_rows_are_left_alone(self, db_path):
        c = sqlite3.connect(db_path)
        try:
            top = c.execute("SELECT MAX(id) FROM parts").fetchone()[0]
            res = apply_unverified_parts(c, min_id=top, dry_run=True)
            assert res == {"restored": [], "marked": [], "unchanged": []}
        finally:
            c.close()


def test_fresh_seed_carries_the_rows_and_the_mark():
    from motoquant.database.connection import MotoQuantDB
    from motoquant.database.seed import seed_all

    logging.disable(logging.CRITICAL)
    try:
        fresh = MotoQuantDB(":memory:")
        fresh.initialize()
        seed_all(fresh)
        rows = {
            r[0]: json.loads(r[1])
            for r in fresh.conn.execute(
                "SELECT part_number, specifications FROM parts WHERE part_number IN "
                f"({', '.join('?' for _ in UNVERIFIED_PARTS)})",
                list(UNVERIFIED_PARTS),
            )
        }
        fresh.close()
    finally:
        logging.disable(logging.NOTSET)
    assert set(rows) == set(UNVERIFIED_PARTS)
    for pn, specs in rows.items():
        assert specs[MARK_KEY] == mark(pn), pn
