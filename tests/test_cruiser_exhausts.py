"""
tests/test_cruiser_exhausts.py
==============================
December 2026 mod audit (reports/mod_audit_2026_12.md, section 24): the
Harley-Davidson and Indian cruiser exhausts were checked against published
dyno tests. No exhaust-only test exists on the catalog's engines, so no value
changes; this guard keeps the write-up true.

* the evidence file's rows match the shipped catalog (value, bikes fitted,
  smallest and largest power ratio);
* the rows with a flat horsepower delta stay marked unsourced for power;
* every test used was read twice, and every test not used says why.
"""

from __future__ import annotations

import json
import os
import shutil
import sqlite3
import tempfile
from pathlib import Path

import pytest

from motoquant.database.parts_repo import enrich_bike_row_for_fitment
from motoquant.parts import is_compatible

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"
_HP = "engine.peak_power_hp"


def _j(v) -> dict:
    return json.loads(v) if v else {}


@pytest.fixture(scope="module")
def evidence():
    return json.loads(_EVIDENCE.read_text())["cruiser_v_twin_exhausts"]


@pytest.fixture(scope="module")
def shipped(evidence):
    tmp = tempfile.mkdtemp(prefix="mq_cruiser_exhausts_")
    path = os.path.join(tmp, "motoquant.db")
    shutil.copyfile(_SHIPPED_DB, path)
    c = sqlite3.connect(path)
    c.row_factory = sqlite3.Row
    try:
        numbers = [r["part_number"] for r in evidence["rows"]]
        marks = ",".join("?" * len(numbers))
        rows = {
            r["part_number"]: dict(r)
            for r in c.execute(
                f"SELECT * FROM parts WHERE part_number IN ({marks})", numbers
            )
        }
        bikes = [
            enrich_bike_row_for_fitment(c, dict(r))
            for r in c.execute("SELECT * FROM bike_models ORDER BY id")
        ]
    finally:
        c.close()
        shutil.rmtree(tmp, ignore_errors=True)
    fits = {pn: [b for b in bikes if is_compatible(r, b)[0]] for pn, r in rows.items()}
    return rows, fits


def _ratios(row: dict, bikes: list[dict]) -> list[tuple[float, str]]:
    deltas = _j(row["param_deltas"])
    mults = _j(row["param_multipliers"])
    return sorted(
        (
            round(
                mults.get(_HP, 1.0) * (1 + deltas.get(_HP, 0.0) / b["peak_power_hp"]),
                3,
            ),
            b["model_name"],
        )
        for b in bikes
    )


def test_every_evidence_row_is_in_the_catalog(evidence, shipped):
    rows, _ = shipped
    assert sorted(rows) == sorted(r["part_number"] for r in evidence["rows"])


def test_evidence_rows_match_the_catalog(evidence, shipped):
    rows, fits = shipped
    for ev in evidence["rows"]:
        pn = ev["part_number"]
        row = rows[pn]
        if "power_delta_hp" in ev:
            assert _j(row["param_deltas"])[_HP] == ev["power_delta_hp"], pn
        else:
            assert _j(row["param_multipliers"])[_HP] == ev["power_multiplier"], pn
        assert len(fits[pn]) == ev["bikes_fitted"], pn
        ratios = _ratios(row, fits[pn])
        assert list(ratios[0]) == ev["power_ratio_min"], pn
        assert list(ratios[-1]) == ev["power_ratio_max"], pn


def test_flat_delta_rows_stay_unsourced(evidence, shipped):
    rows, _ = shipped
    for ev in evidence["rows"]:
        if "power_delta_hp" not in ev:
            continue
        marks = _j(rows[ev["part_number"]]["specifications"]).get("unsourced", [])
        assert any(m.endswith(_HP) for m in marks), ev["part_number"]
        assert ev["power_unsourced"] is True


def test_used_tests_were_read_twice(evidence):
    assert len(evidence["usable"]) == 2
    for t in evidence["usable"]:
        assert t["read_1"] and t["read_2"], t["id"]
        assert "slip-on" in t["exhaust"], t["id"]
        assert "stock" in t["fuel"] or "no change" in t["fuel"], t["id"]


def test_tests_not_used_say_why(evidence):
    for t in evidence["not_used"]:
        assert t["url"].startswith("https://"), t["label"]
        assert len(t["reason"]) > 20, t["label"]
