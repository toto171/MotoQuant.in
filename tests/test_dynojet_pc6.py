"""Dynojet Power Commander 6 row (mod audit section 77,
reports/mod_audit_2026_12.md).

* the PC6 is one row: the made-up "PCVI Stage 1/2" copies are removed
  (``phantom_parts.py``);
* it fits the bikes Dynojet's own pages or a dealer's PC6 page names
  (``named_fitment.py``, section 80), and a few unverified ones, each with
  its reason (``fit_checks.py``);
* it carries no launch control, which no Dynojet listing read names
  (``map_devices.UNLISTED_FEATURES``), in the shipped catalog and a fresh
  seed;
* the evidence holds both reads and a page per checked bike.
"""

from __future__ import annotations

import json
import logging
import sqlite3
from pathlib import Path

import pytest

from motoquant.database.seed_catalogs.fit_checks import FIT_CHECKS
from motoquant.database.seed_catalogs.map_devices import UNLISTED_FEATURES
from motoquant.database.seed_catalogs.named_fitment import NAMED_FITMENT
from motoquant.database.seed_catalogs.phantom_parts import REMOVED_PARTS

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"
_READS = _REPO / "scripts" / "mod_fitment_reads_2026_12.json"
_PN = "DJ-PC6"
_REMOVED = ("DJ-PCVI-S1", "DJ-PCVI-S2")
_NOT_DYNOJET = ("QJ Motor", "Norton", "Benda", "Hero", "BSA", "Zontes")
_CARBURETTED = (
    "GSX-R 750 (1985-1987)",
    "FZR1000 EXUP (1989-1995)",
    "VMAX 1200 (1985-2007)",
    "CBR900RR Fireblade (1992-1995)",
    "CBR900RR (1998-1999)",
    "RC30 (VFR750R) (1988-1992)",
    "CBR1100XX Super Blackbird (1997-1998)",
    "Ninja ZX-9R (2000-2003)",
    "Ninja ZX-7R (2000-2003)",
    "ZX-9R Ninja (1994-1997)",
    "ZRX1200R (2001-2008)",
)


def _row(conn, pn):
    conn.row_factory = sqlite3.Row
    r = conn.execute("SELECT * FROM parts WHERE part_number = ?", (pn,)).fetchone()
    return dict(r) if r else None


def _j(v):
    return json.loads(v) if v else {}


@pytest.fixture(scope="module")
def shipped():
    c = sqlite3.connect(f"file:{_SHIPPED_DB}?mode=ro", uri=True)
    c.row_factory = sqlite3.Row
    try:
        rows = {pn: _row(c, pn) for pn in (_PN, *_REMOVED)}
        makes = {
            r["model_name"]: r["make"]
            for r in c.execute(
                "SELECT bm.model_name, m.name AS make FROM bike_models bm "
                "JOIN manufacturers m ON m.id = bm.manufacturer_id"
            )
        }
        return rows, makes
    finally:
        c.close()


@pytest.fixture(scope="module")
def fresh():
    from motoquant.database.connection import MotoQuantDB
    from motoquant.database.seed import seed_all

    logging.disable(logging.CRITICAL)
    try:
        db = MotoQuantDB(":memory:")
        db.initialize()
        seed_all(db)
        rows = {pn: _row(db.conn, pn) for pn in (_PN, *_REMOVED)}
        db.close()
    finally:
        logging.disable(logging.NOTSET)
    return rows


def test_the_pc6_is_one_row(shipped, fresh):
    rows, _ = shipped
    for got in (rows, fresh):
        assert got[_PN] is not None
        assert all(got[pn] is None for pn in _REMOVED)
    assert set(_REMOVED) <= set(REMOVED_PARTS)


def test_the_pc6_fits_dynojets_makes_and_no_carburetted_bike(shipped, fresh):
    rows, makes = shipped
    models = NAMED_FITMENT[_PN]["add"]["models"]
    assert len(models) == len(set(models)) == 225
    for row in (rows[_PN], fresh[_PN]):
        match = _j(row["fitment_rules"])["match"]
        assert match["models"] == models
        for key in NAMED_FITMENT[_PN]["drop"]:
            assert key not in match
        mark = _j(row["specifications"])["fit_check"]
        assert set(mark["checked"]) | set(mark["unverified"]) == set(models)
    assert not {makes[m] for m in models} & set(_NOT_DYNOJET)
    assert not set(_CARBURETTED) & set(models)
    checks = FIT_CHECKS[_PN]
    assert (len(checks["checked"]), len(checks["unverified"])) == (207, 18)
    # Dynojet's V-Strom 1050 page stops at 2022; a dealer alone runs it to 2025
    assert "V-Strom 1050 (2020-2022)" in checks["checked"]
    assert "V-Strom 1050 (2023-2026)" in checks["unverified"]


def test_the_pc6_has_no_launch_control(shipped, fresh):
    rows, _ = shipped
    paths, features = UNLISTED_FEATURES[_PN]
    assert paths == () and features == ("launch_control",)
    for row in (rows[_PN], fresh[_PN]):
        specs = _j(row["specifications"])
        assert "launch_control" not in specs["features"]
        assert {"fuel_map", "ignition_map"} <= set(specs["features"])
        assert _j(row["param_multipliers"]) == _j(rows[_PN]["param_multipliers"])


def test_evidence_holds_both_reads_and_a_page_per_checked_bike():
    d = json.loads(_EVIDENCE.read_text(encoding="utf-8"))
    ev = d["dynojet_pc6"]
    checked = set(FIT_CHECKS[_PN]["checked"])
    reads = json.loads(_READS.read_text(encoding="utf-8"))["rows"]
    read = {
        r["bike"]
        for r in reads
        if r["part_number"] == _PN and r["decision"] == "checked"
    }
    assert not read & set(ev["dealer_pages"])
    assert set(ev["dealer_pages"]) | read == checked
    for bike, url in ev["dealer_pages"].items():
        assert "dynojet-power-commander-6-" in url, bike
    assert ev["dropped"] == {
        _PN: {"param_overrides": [], "features": ["launch_control"]}
    }
    assert ev["fit_checks"][_PN]["checked"] == sorted(checked)
    row = next(r for r in d["named_fitment"]["rows"] if r["part_number"] == _PN)
    for s in row["sources"]:
        assert s["read_1"] and s["read_2"] and s["read_2_by"], s["url"]
    for pn in _REMOVED:
        p = d["phantom_parts"]["rows"][pn]
        assert p["search_2"].startswith("not found")
        assert p["quarter_mile_gain_s"]["bikes"] == 357
