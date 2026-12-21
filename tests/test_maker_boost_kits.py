"""Superchargers their maker lists for a catalog bike (mod audit section 62).

ProCharger's M8 Touring kit 1BL600-XX fits the 117 cu in Road Glide, writes
the 10 psi ProCharger prints (marked sourced), and no mass change (ProCharger
prints no kit weight). See seed_catalogs/maker_boost_kits.py.
"""

from __future__ import annotations

import json
import logging
import os
import shutil
import sqlite3
import tempfile
from pathlib import Path

import pytest

from motoquant.database.parts_repo import enrich_bike_row_for_fitment
from motoquant.database.seed_catalogs.maker_boost_kits import (
    MAKER_BOOST_KITS,
    apply_maker_boost_kits,
    boost_bar,
    row_values,
)
from motoquant.database.seed_catalogs.value_sources import MARK_KEY
from motoquant.parts import is_compatible

_REPO = Path(__file__).resolve().parents[1]
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"

# part -> catalog bikes it fits
FITTED = {"PCH-1BL600-M8T": {"Road Glide (2023-2026)"}}


@pytest.fixture(scope="module")
def db_path():
    return str(_REPO / "motoquant.db")


@pytest.fixture(scope="module")
def bikes(db_path):
    c = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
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


def _row(db_path, pn):
    c = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    c.row_factory = sqlite3.Row
    try:
        r = c.execute("SELECT * FROM parts WHERE part_number = ?", (pn,)).fetchone()
        return dict(r) if r else None
    finally:
        c.close()


class TestRows:
    def test_boost_is_the_printed_psi(self):
        assert boost_bar("PCH-1BL600-M8T") == pytest.approx(10.0 * 0.0689476, abs=1e-3)

    def test_shipped_row_matches_the_module_and_fits_the_named_bike(
        self, db_path, bikes
    ):
        for pn, names in FITTED.items():
            row = _row(db_path, pn)
            assert row is not None, pn
            want = row_values(pn)
            for key in ("fitment_rules", "specifications", "param_overrides"):
                assert json.loads(row[key]) == json.loads(want[key]), (pn, key)
            assert row["param_deltas"] is None, pn
            specs = json.loads(row["specifications"])
            assert MARK_KEY not in specs, pn
            assert specs["boost_source"] and specs["maker_part_number"], pn
            fits = {b["model_name"] for b in bikes if is_compatible(row, b)[0]}
            assert fits == names, (pn, fits)

    def test_evidence_records_the_pages(self):
        ev = json.loads(_EVIDENCE.read_text())["maker_boost_kits"]["rows"]
        assert set(ev) == set(MAKER_BOOST_KITS)
        for pn, e in ev.items():
            assert e["read_1"] and e["read_2"], pn
            assert set(e["urls"]) == set(MAKER_BOOST_KITS[pn]["urls"]), pn


class TestApply:
    def test_idempotent_and_restores_a_missing_row(self, db_path):
        tmp = tempfile.mkdtemp(prefix="mq_boost_kits_")
        try:
            path = os.path.join(tmp, "motoquant.db")
            shutil.copyfile(db_path, path)
            c = sqlite3.connect(path)
            assert apply_maker_boost_kits(c, dry_run=True)["added"] == []
            c.execute("DELETE FROM parts WHERE part_number IN ('PCH-1BL600-M8T')")
            c.commit()
            assert apply_maker_boost_kits(c)["added"] == ["PCH-1BL600-M8T"]
            assert apply_maker_boost_kits(c)["unchanged"] == ["PCH-1BL600-M8T"]
            c.close()
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_fresh_seed_carries_the_row(self):
        from motoquant.database.connection import MotoQuantDB
        from motoquant.database.seed import seed_all

        tmp = tempfile.mkdtemp(prefix="mq_boost_seed_")
        logging.disable(logging.WARNING)
        try:
            db = MotoQuantDB(os.path.join(tmp, "fresh.db"))
            db.initialize()
            seed_all(db)
            row = db._conn.execute(
                "SELECT specifications, param_overrides FROM parts "
                "WHERE part_number = 'PCH-1BL600-M8T'"
            ).fetchone()
            db.close()
            want = row_values("PCH-1BL600-M8T")
            assert json.loads(row[0]) == json.loads(want["specifications"])
            assert json.loads(row[1]) == json.loads(want["param_overrides"])
        finally:
            logging.disable(logging.NOTSET)
            shutil.rmtree(tmp, ignore_errors=True)
