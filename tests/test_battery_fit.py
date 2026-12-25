"""
tests/test_battery_fit.py
=========================
December 2026 mod audit (reports/mod_audit_2026_12.md, sections 81 and 87): a
battery sold by case size fits the bikes that carry the battery it replaces
and saves that battery's weight less its own (seed_catalogs/battery_fit.py).

* both weights and every fit were read twice and are in the evidence;
* the shipped row fits exactly those bikes, writes that change and says where
  it comes from, and no bike is offered a battery named for another size;
* the patch changes nothing on the shipped catalog, mends an older one, and a
  fresh seed carries the same rows.
"""

from __future__ import annotations

import importlib.util
import json
import logging
import shutil
import sqlite3
from pathlib import Path

import pytest

from motoquant.database.parts_repo import enrich_bike_row_for_fitment
from motoquant.database.seed_catalogs.battery_fit import (
    BATTERY_FIT,
    STOCK_KG,
    apply_battery_fit,
    fitment_rules,
    mass_change_kg,
    source_text,
)
from motoquant.database.seed_catalogs.value_sources import unsourced_paths
from motoquant.parts import is_compatible

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_PATCH = _REPO / "scripts" / "patch_2026_12_24_sourced_values.py"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"
_MASS = "chassis.dry_mass_kg"
_JSON = ("fitment_rules", "specifications", "param_deltas")


def _rows(conn) -> dict[str, dict]:
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        "SELECT p.*, pc.name AS category_name FROM parts p "
        "JOIN parts_categories pc ON pc.id = p.category_id"
    )
    return {r["part_number"]: dict(r) for r in rows}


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
    return json.loads(_EVIDENCE.read_text(encoding="utf-8"))["battery_fit"]


def test_both_reads_print_the_module_weights(evidence):
    assert evidence["stock_kg"]["read_1"] == evidence["stock_kg"]["read_2"] == STOCK_KG
    assert set(evidence["rows"]) == set(BATTERY_FIT)
    for pn, e in BATTERY_FIT.items():
        ev = evidence["rows"][pn]
        assert ev["kg_read_1"] == ev["kg_read_2"] == e["kg"], pn
        assert (ev["code"], ev["case"]) == (e["code"], e["case"]), pn
        assert ev["bikes"] == sorted(e["bikes"]), pn
        assert ev["mass_is"] == mass_change_kg(pn), pn
        assert ev["urls"] and all(u.startswith("https://") for u in ev["urls"]), pn


def test_the_saving_is_the_difference_of_the_two_batteries():
    assert mass_change_kg("SH-LFX21A6") == -4.7  # 1.4 kg for a 6.1 kg YTX20CH
    assert mass_change_kg("AGV-R1-RESTART") == -2.0
    # Exide's is a lead-acid battery, heavier than the Yuasa it replaces
    assert mass_change_kg("EXD-RE650-IND") == 0.4
    for pn, e in BATTERY_FIT.items():
        # a battery cannot save more than the stock one weighs
        assert -STOCK_KG[e["case"]] < mass_change_kg(pn), pn


@pytest.mark.parametrize("pn", sorted(BATTERY_FIT))
def test_shipped_row_fits_the_listed_bikes_and_says_its_source(shipped, pn):
    rows, bikes = shipped
    row, e = rows[pn], BATTERY_FIT[pn]
    fits = {b["model_name"] for b in bikes if is_compatible(row, b)[0]}
    assert fits == set(e["bikes"])
    assert json.loads(row["fitment_rules"]) == fitment_rules(pn)
    assert json.loads(row["param_deltas"])[_MASS] == mass_change_kg(pn)
    specs = json.loads(row["specifications"])
    assert specs["weight_source"] == source_text(pn)
    assert _MASS not in unsourced_paths(row)
    assert "unsourced" not in specs


def test_a_bike_is_given_one_stock_size(shipped):
    """No bike is listed under two case sizes."""
    size: dict[str, str] = {}
    for e in BATTERY_FIT.values():
        for bike in e["bikes"]:
            assert size.setdefault(bike, e["case"]) == e["case"], bike


def test_no_bike_is_left_without_a_battery_option(shipped):
    rows, bikes = shipped
    batteries = [r for r in rows.values() if r["category_name"] == "battery"]
    for b in bikes:
        assert any(is_compatible(r, b)[0] for r in batteries), b["model_name"]


def test_patch_changes_nothing_on_the_shipped_catalog_and_mends_an_older(tmp_path):
    db = tmp_path / "motoquant.db"
    shutil.copyfile(_SHIPPED_DB, db)
    spec = importlib.util.spec_from_file_location("patch_sourced_values", _PATCH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert all(v == [] for v in mod.apply(str(db)).values())
    conn = sqlite3.connect(db)
    want = _rows(conn)
    conn.execute("DELETE FROM parts WHERE part_number = 'AGV-R1-ATZ7'")
    conn.execute(
        "UPDATE parts SET fitment_rules = ?, param_deltas = ? "
        "WHERE part_number = 'SH-LFX21A6'",
        (
            json.dumps({"tier": "category", "match": {"displacement_min_cc": 1000}}),
            json.dumps({_MASS: -3.2}),
        ),
    )
    conn.commit()
    res = apply_battery_fit(conn)
    assert (res["added"], res["changed"]) == (["AGV-R1-ATZ7"], ["SH-LFX21A6"])
    got = _rows(conn)
    for pn in ("AGV-R1-ATZ7", "SH-LFX21A6"):
        for col in ("fitment_rules", "param_deltas"):
            assert json.loads(got[pn][col]) == json.loads(want[pn][col]), (pn, col)
    assert apply_battery_fit(conn)["changed"] == []
    conn.close()


def test_fresh_seed_carries_the_same_rows(shipped):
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
    for pn in BATTERY_FIT:
        # names and prices follow later patches, which
        # tests/test_fresh_build_reproduces_catalog.py replays
        for col in _JSON:
            a, b = json.loads(rows[pn][col]), json.loads(shipped[0][pn][col])
            a.pop("model_name_was", None), b.pop("model_name_was", None)
            assert a == b, (pn, col)
