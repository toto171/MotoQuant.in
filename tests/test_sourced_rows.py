"""
tests/test_sourced_rows.py
==========================
December 2026 mod audit (reports/mod_audit_2026_12.md, section 82): part
values set to what their maker prints (seed_catalogs/sourced_rows.py).
"""

from __future__ import annotations

import json
import logging
import shutil
import sqlite3
from pathlib import Path

import pytest

from motoquant.database.parts_repo import enrich_bike_row_for_fitment
from motoquant.database.seed_catalogs.maker_lines import MAKER_LINES
from motoquant.database.seed_catalogs.sourced_rows import (
    ADDED_ROWS,
    SOURCED_ROWS,
    apply_sourced_rows,
)
from motoquant.database.seed_catalogs.value_sources import unsourced_paths
from motoquant.parts import is_compatible

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"
_PSI_BAR = 0.0689476
_HP = "engine.peak_power_hp"
_TQ = "engine.peak_torque_nm"
_BOOST = "forced_induction.target_boost_bar"
_SHIFT = "drivetrain.total_shift_time_ms"
_PARAMS = ("param_overrides", "param_deltas", "param_multipliers")


def _rows(conn) -> dict[str, dict]:
    conn.row_factory = sqlite3.Row
    return {
        r["part_number"]: dict(r)
        for r in conn.execute(
            "SELECT p.*, pc.name AS category_name FROM parts p "
            "JOIN parts_categories pc ON pc.id = p.category_id"
        )
    }


def _j(v):
    return json.loads(v) if v else {}


@pytest.fixture(scope="module")
def shipped():
    conn = sqlite3.connect(f"file:{_SHIPPED_DB}?mode=ro", uri=True)
    rows = _rows(conn)
    bikes = [
        enrich_bike_row_for_fitment(conn, dict(r))
        for r in conn.execute("SELECT * FROM bike_models")
    ]
    conn.close()
    return rows, bikes


@pytest.fixture(scope="module")
def evidence():
    return json.loads(_EVIDENCE.read_text(encoding="utf-8"))["sourced_rows"]


def test_rows_write_what_both_reads_print(shipped, evidence):
    rows, _ = shipped
    for pn in [*SOURCED_ROWS, *ADDED_ROWS, "RCC-ZX14-S1"]:
        ev = evidence[pn]
        assert ev["read_1"] == ev["read_2"], pn
        assert ev["urls"], pn
        r = ev["read_1"]
        over, delta, mult = (_j(rows[pn][c]) for c in _PARAMS)
        if "hp" in r:
            assert (delta[_HP], delta[_TQ]) == (r["hp"], r["nm"]), pn
        elif "psi" in r:
            assert over[_BOOST] == pytest.approx(r["psi"] * _PSI_BAR, abs=0.001), pn
        elif "kill_ms" in r:
            assert over[_SHIFT] == r["kill_ms"], pn
            lo, hi = r["range_ms"]
            assert lo <= r["kill_ms"] <= hi, pn
        else:
            assert mult[_HP] == 1 + r["hp_pct"] / 100, pn
            assert mult[_TQ] == 1 + r["torque_pct"] / 100, pn


def test_a_printed_value_is_sourced_and_a_shift_time_is_not(shipped):
    rows, _ = shipped
    for pn in ("AR-VS650-SLIP", "YOSH-11211AP520"):
        assert not {_HP, _TQ} & set(unsourced_paths(rows[pn])), pn
    for pn in ("TRASK-ASSAULT-M8", "TRASK-VT-TURBO", "RCC-ZX14-S1"):
        assert _BOOST not in unsourced_paths(rows[pn]), pn
    # MPS prints the engine cut, not the whole shift
    for pn in ("MPS-AS-KILL", "MPS-AS-AUTO"):
        assert _SHIFT in unsourced_paths(rows[pn]), pn


def test_each_hayabusa_has_one_yoshimura_full_system(shipped):
    rows, bikes = shipped
    fits = {
        pn: {b["model_name"] for b in bikes if is_compatible(rows[pn], b)[0]}
        for pn in ("YO-HAYA-R77-TI", "YOSH-11211AP520")
    }
    assert fits["YOSH-11211AP520"] == set(MAKER_LINES["YO-HAYA-R77-TI"]["removed"])
    assert not fits["YOSH-11211AP520"] & fits["YO-HAYA-R77-TI"]
    assert sum(len(f) for f in fits.values()) == 4


def test_rows_are_written_once_and_an_older_catalog_is_mended(tmp_path, shipped):
    db = tmp_path / "motoquant.db"
    shutil.copyfile(_SHIPPED_DB, db)
    conn = sqlite3.connect(db)
    res = apply_sourced_rows(conn)
    assert res["added"] == res["changed"] == res["missing"] == []
    conn.execute("DELETE FROM parts WHERE part_number = 'YOSH-11211AP520'")
    conn.execute(
        "UPDATE parts SET param_deltas = ? WHERE part_number = 'AR-VS650-SLIP'",
        (json.dumps({_HP: 3.2, _TQ: 2.0}),),
    )
    conn.commit()
    res = apply_sourced_rows(conn)
    assert (res["added"], res["changed"]) == (["YOSH-11211AP520"], ["AR-VS650-SLIP"])
    got = _rows(conn)
    conn.close()
    assert _j(got["AR-VS650-SLIP"]["param_deltas"])[_HP] == 3.5
    assert _j(got["YOSH-11211AP520"]["param_multipliers"]) == _j(
        shipped[0]["YOSH-11211AP520"]["param_multipliers"]
    )


def test_fresh_seed_carries_the_same_values(shipped):
    from motoquant.database.connection import MotoQuantDB
    from motoquant.database.seed import seed_all

    logging.disable(logging.CRITICAL)
    try:
        fresh = MotoQuantDB(":memory:")
        fresh.initialize()
        seed_all(fresh)
        rows = _rows(fresh.conn)
        fresh.close()
    finally:
        logging.disable(logging.NOTSET)
    for pn in [*SOURCED_ROWS, *ADDED_ROWS]:
        for col in _PARAMS:
            assert _j(rows[pn][col]) == _j(shipped[0][pn][col]), (pn, col)
