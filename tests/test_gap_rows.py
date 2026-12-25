"""
tests/test_gap_rows.py
======================
December 2026 mod audit (reports/mod_audit_2026_12.md, sections 85 to 88):
real products for the bikes the audit left without a quickshifter, a lowering
kit or one named part (seed_catalogs/gap_rows.py).

* each row fits exactly the catalog bikes its maker or dealer lists, and the
  evidence names the same bikes and pages;
* what nobody prints (shift time, centre-of-gravity change, Pingel's weights)
  is marked unsourced;
* no bike is offered two of Soupy's rear links;
* the bikes no list names keep their gap;
* the patch runs last, changes nothing on the shipped catalog and rebuilds the
  rows from an older one; a fresh seed carries them.
"""

from __future__ import annotations

import importlib.util
import json
import logging
import re
import shutil
import sqlite3
from pathlib import Path

import pytest

from motoquant.database.parts_repo import enrich_bike_row_for_fitment
from motoquant.database.seed_catalogs.battery_fit import BATTERY_FIT
from motoquant.database.seed_catalogs.gap_rows import (
    GAP_ROWS,
    GENERIC_BAR_MM,
    LOWERING_KITS,
    apply_gap_rows,
    cog_drop_mm,
    fitment_rules,
    row_values,
)
from motoquant.database.seed_catalogs.withdrawn_values import WITHDRAWALS
from motoquant.parts import is_compatible

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"
_NAME = "patch_2026_12_26_gap_rows"
_JSON = (
    "fitment_rules",
    "specifications",
    "param_overrides",
    "param_deltas",
    "param_multipliers",
)
_COG = "chassis.cog_height_mm"


def _j(v):
    return json.loads(v) if v else {}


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
    return json.loads(_EVIDENCE.read_text(encoding="utf-8"))["gap_rows"]


def _fits(row, bikes) -> set[str]:
    return {b["model_name"] for b in bikes if is_compatible(row, b)[0]}


@pytest.mark.parametrize("pn", sorted(GAP_ROWS))
def test_shipped_row_fits_the_listed_bikes(shipped, pn):
    rows, bikes = shipped
    row, e = rows[pn], GAP_ROWS[pn]
    assert row["category_name"] == e["category"]
    assert _j(row["fitment_rules"]) == fitment_rules(pn)
    assert _fits(row, bikes) == set(e["bikes"])
    want = row_values(pn)
    for col in _JSON:
        assert _j(row[col]) == _j(want[col]), col
    assert row["price_inr"] == want["price_inr"]


def test_the_evidence_names_the_same_bikes(evidence):
    single = {pn for pn, e in GAP_ROWS.items() if e["section"] == 85}
    assert set(evidence["rows"]) == single
    for pn in single:
        ev = evidence["rows"][pn]
        assert ev["bikes"] == sorted(GAP_ROWS[pn]["bikes"]), pn
        assert ev["urls"] == list(GAP_ROWS[pn]["urls"]), pn
        assert ev["read_1"] and ev["read_2"], pn
    kits = evidence["lowering"]["kits"]
    assert set(kits) == {pn for pn, _, _ in LOWERING_KITS}
    for (pn, _, drop), bikes in LOWERING_KITS.items():
        assert kits[pn]["drop_in"] == drop
        assert kits[pn]["bikes"] == {
            b: {"title": title, "usd": usd} for b, (title, usd) in bikes.items()
        }


def test_what_nobody_prints_is_marked_unsourced(shipped):
    rows, _ = shipped
    want = {
        "HT-IQSE1-SMALL": ["drivetrain.total_shift_time_ms"],
        "DJ-4-133": ["drivetrain.total_shift_time_ms"],
        "STM-FKT-S100": [],
        "RCC-0708BFR": [],
        "PIN-WB-ZX14": ["chassis.dry_mass_kg"],
        "PIN-WB-ZX10R": ["chassis.dry_mass_kg"],
        **{pn: [_COG] for pn, _, _ in LOWERING_KITS},
    }
    for pn, paths in want.items():
        assert _j(rows[pn]["specifications"]).get("unsourced", []) == paths, pn


def test_a_kit_title_covers_the_years_of_the_bike():
    """A catalog row is fitted where its years meet the years in the title."""
    for bikes in LOWERING_KITS.values():
        for bike, (title, _) in bikes.items():
            span = re.search(r"\((\d{4})(?:-(\d{4}))?\)", bike)
            years = [int(y) for y in re.findall(r"\b(?:19|20)\d\d\b", title)]
            if not span or not years:
                continue
            first, last = int(span[1]), int(span[2] or span[1])
            assert last >= years[0], (bike, title)
            if "And Up" not in title:
                assert first <= years[-1], (bike, title)


def test_lowering_rows_follow_the_catalog_convention(shipped):
    """The same printed drop moves the centre of gravity as it does on the
    Soupy's rows the catalog already had, and more drop never moves it less."""
    rows, _ = shipped
    for pn, drop in (("SOUPY-LL-BUSA", 4.0), ("SOUPY-LL-ZX4RR", 1.5)):
        assert _j(rows[pn]["param_deltas"])[_COG] == cog_drop_mm(drop)
    drops = sorted({drop for _, _, drop in LOWERING_KITS})
    changes = [cog_drop_mm(d) for d in drops]
    assert changes == sorted(changes, reverse=True)


def test_a_bike_has_one_of_soupys_rear_links(shipped):
    rows, bikes = shipped
    links = [r for pn, r in rows.items() if pn.startswith("SOUPY-LL-")]
    for b in bikes:
        fits = [r["part_number"] for r in links if is_compatible(r, b)[0]]
        assert len(fits) <= 1, (b["model_name"], fits)


def test_bikes_no_list_names_keep_their_gap(shipped):
    rows, bikes = shipped

    def without(category):
        parts = [r for r in rows.values() if r["category_name"] == category]
        return {
            b["model_name"]
            for b in bikes
            if not any(is_compatible(r, b)[0] for r in parts)
        }

    # HealTech lists the YZF-R15 to 2020 and no small Bajaj, Hero or TVS
    gap = without("quickshifter")
    assert {"YZF-R15 V4 (2021-2024)", "Splendor Plus (2020-2026)"} <= gap
    assert len(gap) == 78  # was 92
    gap = without("lowering_kit")
    assert {"1299 Panigale (2015-2017)", "RC 390 (2022-2024)"} <= gap
    assert len(gap) == 411  # was 527


def test_generic_wheelie_bars_run_at_their_own_length(shipped):
    """All three ran at the default 450 mm, so only their weight differed."""
    rows, _ = shipped
    for pn, length in GENERIC_BAR_MM.items():
        overrides = _j(rows[pn]["param_overrides"])
        assert overrides["wheelie.bar_length_mm"] == length, pn
        assert _j(rows[pn]["specifications"])["extension_mm"] == pytest.approx(length)
        assert length == round(int(pn[3:-2]) * 25.4, 1)


def test_range_batteries_save_nothing_and_size_rows_do(shipped):
    """One saving for a whole range exceeded some bikes' own battery; the rows
    stay on sale without it, and a row per stock size carries the saving."""
    rows, _ = shipped
    for pn in WITHDRAWALS["battery_range_saving"].parts:
        assert not _j(rows[pn]["param_deltas"]), pn
        assert _j(rows[pn]["specifications"])["withdrawn"], pn
    sized = [pn for pn, e in BATTERY_FIT.items() if e.get("section") == 87]
    assert len(sized) == 14
    assert all(_j(rows[pn]["param_deltas"])["chassis.dry_mass_kg"] < 0 for pn in sized)


def _patch():
    spec = importlib.util.spec_from_file_location(
        _NAME, _REPO / "scripts" / f"{_NAME}.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_patch_is_last_and_rebuilds_the_rows(tmp_path, shipped):
    chain = re.search(
        r"^RESEED_CHAIN := (.*?)\n\n", (_REPO / "Makefile").read_text(), re.S | re.M
    )[1]
    assert chain.replace("\\\n", " ").split()[-1] == _NAME
    db = tmp_path / "motoquant.db"
    shutil.copyfile(_SHIPPED_DB, db)
    mod = _patch()
    assert all(v == [] for v in mod.apply(str(db)).values())
    conn = sqlite3.connect(db)
    conn.execute("DELETE FROM parts WHERE part_number IN ('DJ-4-133', 'AG-ATZ7-YTZ7S')")
    conn.execute(
        "UPDATE parts SET fitment_rules = '{}' WHERE part_number = 'SOUPY-LL-TRI-4'"
    )
    conn.execute(
        "UPDATE parts SET param_overrides = '{\"wheelie.wheelie_bar\": true}' "
        "WHERE part_number = 'WB-8IN'"
    )
    conn.commit()
    conn.close()
    res = mod.apply(str(db))
    assert res["rows_added"] == ["DJ-4-133"]
    assert res["rows_changed"] == ["SOUPY-LL-TRI-4"]
    assert res["batteries_added"] == ["AG-ATZ7-YTZ7S"]
    assert res["bar_lengths"] == ["WB-8IN"]
    assert res["values_withdrawn"] == []
    conn = sqlite3.connect(db)
    got = _rows(conn)
    for pn in ("DJ-4-133", "SOUPY-LL-TRI-4", "AG-ATZ7-YTZ7S", "WB-8IN"):
        for col in _JSON:
            assert _j(got[pn][col]) == _j(shipped[0][pn][col]), (pn, col)
    assert apply_gap_rows(conn)["changed"] == []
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
    for pn in (*GAP_ROWS, *GENERIC_BAR_MM, *WITHDRAWALS["battery_range_saving"].parts):
        for col in _JSON:
            assert _j(rows[pn][col]) == _j(shipped[0][pn][col]), (pn, col)
