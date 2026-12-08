"""Catalog kerb weights taken from Sport Rider's scale stay as printed.

``scripts/measured_kerb_weights.json`` lists the catalog bikes whose kerb
weight is the full-tank weight Sport Rider measured on its own scale, and the
row of ``scripts/sport_rider_tables.json`` each figure comes from. Before
2026-12 these entries stored a manufacturer's claimed dry weight and the
importer added a fluid allowance; that sum was 13 kg lighter than the scale
on average. These tests keep the three places (table, list, catalog) in
step and keep the reference bikes' catalog twins out of the list.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from motoquant.scraper.importer import _fluid_mass_from_spec, spec_to_bike_config
from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES

ROOT = Path(__file__).resolve().parent.parent
DOC = json.loads(
    (ROOT / "scripts" / "measured_kerb_weights.json").read_text(encoding="utf-8")
)
ROWS = DOC["rows"]
SCALE = {
    (r["manufacturer"], r["printed"], r["issue"]): r
    for r in json.loads(
        (ROOT / "scripts" / "sport_rider_tables.json").read_text(encoding="utf-8")
    )["dyno_and_weight"]
}
CATALOG = {(s.manufacturer, s.model_name, s.year_from): s for s in ALL_KNOWN_BIKES}
LB_TO_KG = 0.45359237

#: Catalog twins of the pinned reference bikes (tests/test_sourced_gearing.py
#: keeps the same four out of the gearing table). They change with the pins.
REFERENCE_TWINS = {
    ("Suzuki", "GSX-R 1000", 2005),
    ("Suzuki", "GSX-R 1000", 2006),
    ("Yamaha", "YZF-R1", 2007),
    ("Suzuki", "Hayabusa", 1999),
}


def _key(row):
    return (row["manufacturer"], row["model"], row["year_from"])


def test_the_list_is_the_size_it_was_reviewed_at():
    assert len(ROWS) == 62
    assert len({_key(r) for r in ROWS}) == len(ROWS)


@pytest.mark.parametrize(
    "row", ROWS, ids=lambda r: "{manufacturer} {model} {year_from}".format(**r)
)
def test_each_weight_is_the_scale_row_it_names(row):
    scale = SCALE[(row["manufacturer"], row["printed"], row["issue"])]
    assert row["wet_lb"] == scale["wet_lb"]
    assert row["kerb_kg"] == round(row["wet_lb"] * LB_TO_KG, 1)
    # A full tank weighs 8 to 18 kg on these bikes. A pair outside that is a
    # misprint in one of the two columns and must not be used.
    if scale["tank_empty_lb"] is not None:
        fuel_kg = (scale["wet_lb"] - scale["tank_empty_lb"]) * LB_TO_KG
        assert 8.0 <= fuel_kg <= 18.0, (row, fuel_kg)


@pytest.mark.parametrize(
    "row", ROWS, ids=lambda r: "{manufacturer} {model} {year_from}".format(**r)
)
def test_the_catalog_carries_the_measured_weight(row):
    spec = CATALOG[_key(row)]
    assert spec.wet_mass_kg == row["kerb_kg"]
    assert spec.dry_mass_kg is None
    chassis = spec_to_bike_config(spec).chassis
    assert chassis.dry_mass_kg + chassis.fluid_mass_kg == pytest.approx(
        row["kerb_kg"], abs=1e-6
    )
    # The figure it replaced was lighter than the scale (less the fluids the
    # importer adds) on all but two bikes; neither was ever heavier by 10 kg.
    assert row["kerb_kg"] - row["replaced_dry_kg"] - _fluid_mass_from_spec(spec) > -10.0


def test_the_weighed_bike_is_inside_the_entrys_year_band():
    for row in ROWS:
        spec = CATALOG[_key(row)]
        yy = int(row["printed"].split("('")[1][:2])
        model_year = 1900 + yy if yy > 50 else 2000 + yy
        if row.get("same_generation_year") is not None:
            # An earlier year of the same generation, used only where the
            # table weighed no bike inside the band (the note says why).
            assert model_year == row["same_generation_year"] < spec.year_from, row
            assert "generation" in row["note"], row
            continue
        assert spec.year_from <= model_year <= (spec.year_to or spec.year_from + 3), row


def test_reference_twins_are_not_in_the_list():
    assert not REFERENCE_TWINS & {_key(r) for r in ROWS}


def test_rows_left_out_say_why():
    for row in DOC["not_used"]:
        assert row["why"]
        assert (row["manufacturer"], row["model"], row["year_from"]) not in {
            _key(r) for r in ROWS
        }
    zx14 = SCALE[("Kawasaki", "ZX-14R ('12)", "6/12")]
    fuel_kg = (zx14["wet_lb"] - zx14["tank_empty_lb"]) * LB_TO_KG
    assert fuel_kg < 8.0
