"""Exhaust weights against the weights Akrapovič prints (mod audit Dec 2026).

reports/mod_audit_2026_12.md section 21. Akrapovič's performance tables print
the stock system's weight, its own system's weight and the change. Those reads
(two each) are in scripts/mod_evidence_2026_12.json, "exhaust_weights". No
catalog value was changed from them: the generic rows sit inside the printed
ranges. These tests hold the reads together and keep the catalog's generic
rows inside what was printed, so a later edit that moves a row outside the
range has to come back to the evidence.
"""

from __future__ import annotations

import json
import sqlite3
import statistics
from pathlib import Path

import pytest

_REPO = Path(__file__).resolve().parent.parent
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"
_DB = _REPO / "motoquant.db"


@pytest.fixture(scope="module")
def weights():
    return json.loads(_EVIDENCE.read_text(encoding="utf-8"))["exhaust_weights"]


def _mass_change(part_number: str) -> float:
    conn = sqlite3.connect(f"file:{_DB}?mode=ro", uri=True)
    try:
        (deltas,) = conn.execute(
            "SELECT param_deltas FROM parts WHERE part_number = ?", (part_number,)
        ).fetchone()
    finally:
        conn.close()
    return json.loads(deltas)["chassis.dry_mass_kg"]


def _changes(weights, kind, codes=None):
    return [
        t["read_1"]["change_kg"]
        for t in weights["tables"]
        if t["type"] == kind and (codes is None or t["code"] in codes)
    ]


def test_every_table_is_read_twice_and_adds_up(weights):
    assert len(weights["tables"]) == 23
    for t in weights["tables"]:
        assert t["read_1"] == t["read_2_blind"], t["code"]
        r = t["read_1"]
        # the printed change is the difference of the printed weights, rounded
        assert r["change_kg"] == pytest.approx(
            r["akrapovic_kg"] - r["stock_kg"], abs=0.06
        ), t["code"]
        assert r["change_kg"] < 0 < r["akrapovic_kg"] < r["stock_kg"], t["code"]
        assert t["url"].startswith("https://"), t["code"]


LITRE_SPORT = {"S-H10R8-APLT", "S-K10R9-ZC", "S-K10R10-RC", "S-S10R11-APLT"}
LITRE_SPORT |= {"S-Y10R15-APLT", "S-B10R5-APLT"}
BIG_SLIP_ONS = {"S-K10SO17-ASZ", "S-K10SO7T-HASZ", "SM-S10SO1T"}


def test_generic_full_systems_sit_inside_the_printed_range(weights):
    full = _changes(weights, "full_system")
    # (SC-Project's generic 1000 cc row was removed: section 31)
    for part in ("M4-GP-1K-TI", "TBR-M2-1K-FS", "YO-R77-1K-SS"):
        assert min(full) <= _mass_change(part) <= max(full), part
    for part in ("AK-600-FS-TI", "YO-R77-600-SS"):
        assert min(full) <= _mass_change(part) <= max(full), part


def test_akrapovic_generic_rows_are_near_akrapovic_medians(weights):
    # big I4 slip-ons: the three tables here plus the Hayabusa slip-on
    # (-3.9 kg, maker table of section 4)
    slips = _changes(weights, "slip_on", BIG_SLIP_ONS) + [-3.9]
    assert statistics.median(slips) == pytest.approx(-2.55)
    assert _mass_change("AK-SLIP-TI-S") == pytest.approx(
        statistics.median(slips), abs=0.2
    )
    six = _changes(weights, "full_system", {"S-Y6E9-APT", "S-K6R11-RC/1"})
    six += _changes(weights, "full_system", {"S-H6R11-AFT"})
    assert statistics.median(six) == pytest.approx(-6.1)
    assert _mass_change("AK-600-FS-TI") == pytest.approx(
        statistics.median(six), abs=0.2
    )
    litre = _changes(weights, "full_system", LITRE_SPORT)
    assert min(litre) == -5.1 and max(litre) == -1.5


def test_flags_stay_flags(weights):
    # the generic slip-on saving is larger than the ZX-10R 2015 on's stock
    # silencer (2.2-2.4 kg) but smaller than the GSX-R1000 2011's (6.0 kg):
    # impossible on some fitted bikes, not on all, so the value is kept
    stock = {
        t["code"]: t["read_1"]["stock_kg"]
        for t in weights["tables"]
        if t["code"] in BIG_SLIP_ONS
    }
    saving = -_mass_change("AK-SLIP-TI-S")
    assert saving > stock["S-K10SO17-ASZ"] and saving > stock["S-K10SO7T-HASZ"]
    assert saving < stock["SM-S10SO1T"]
    assert len(weights["findings"]["flags"]) == 3
