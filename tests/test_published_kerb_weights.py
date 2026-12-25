"""Catalog kerb weights taken from a published figure stay as sourced.

``scripts/published_kerb_weights.json`` lists catalog bikes that used to be
built from a claimed dry weight plus the importer's generic fluid allowance
and now carry a published kerb, wet or road-ready figure (or a magazine's
scale reading). Each row quotes the figure twice, from two independent reads
of the page. These tests keep the list, the quotes and the catalog in step.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

from motoquant.scraper.importer import spec_to_bike_config
from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES

ROOT = Path(__file__).resolve().parent.parent
DOC = json.loads(
    (ROOT / "scripts" / "published_kerb_weights.json").read_text(encoding="utf-8")
)
MEASURED = json.loads(
    (ROOT / "scripts" / "measured_kerb_weights.json").read_text(encoding="utf-8")
)
ROWS = DOC["rows"]
CATALOG = {(s.manufacturer, s.model_name, s.year_from): s for s in ALL_KNOWN_BIKES}
LB_TO_KG = 0.45359237
FUEL_KG_PER_L = 0.74

#: Fuel states a row may carry, and whether the figure includes a full tank.
FUEL_STATES = {
    "full": True,
    "measured_full": True,
    "unspecified_wet": True,
    "90pct": False,
    "no_fuel": False,
    "measured_empty": False,
}

REFERENCE_TWINS = {
    ("Suzuki", "GSX-R 1000", 2005),
    ("Suzuki", "GSX-R 1000", 2006),
    ("Yamaha", "YZF-R1", 2007),
    ("Suzuki", "Hayabusa", 1999),
}


def _key(row):
    return (row["manufacturer"], row["model"], row["year_from"])


def _ids(row):
    return "{manufacturer} {model} {year_from}".format(**row)


def _number_in(text: str, number: str) -> bool:
    # A quote stays as printed: an Italian page prints 162,3 for 162.3.
    forms = {number, number.replace(".", ",")}
    return any(
        re.search(r"(?<![\d.,])" + re.escape(form) + r"(?![\d])", text) is not None
        for form in forms
    )


def test_the_list_is_the_size_it_was_reviewed_at():
    # 136 when reviewed; the KTM "390 Duke (2023-2024)" duplicate's row went
    # with the entry on 2026-12-16 (its figure stays on the Duke 390 2017),
    # and the S 1000 XR 2020 joined from the adventure audit the same day.
    # 137 on 2026-12-25: the 1991 RGV250 Gamma, weighed by the test it is
    # scored on (its 128 kg dry figure had no source).
    assert len(ROWS) == 137
    assert len({_key(r) for r in ROWS}) == len(ROWS)


def test_no_bike_is_in_both_lists_or_a_reference_twin():
    measured = {_key(r) for r in MEASURED["rows"]}
    keys = {_key(r) for r in ROWS}
    assert not keys & measured
    assert not keys & REFERENCE_TWINS


@pytest.mark.parametrize("row", ROWS, ids=_ids)
def test_both_reads_print_the_figure(row):
    assert row["reads"] == 2
    assert row["url"].startswith("https://")
    assert row["second_read"]["url"].startswith("https://")
    figures = []
    for read in (row, row["second_read"]):
        value, unit = read["figure"].split()
        assert unit in ("kg", "lb")
        assert _number_in(read["quote"], value), read
        figures.append(float(value) * (LB_TO_KG if unit == "lb" else 1.0))
    # The second read may print the other unit, or another market's rounding.
    assert abs(figures[0] - figures[1]) <= 1.0, figures


@pytest.mark.parametrize("row", ROWS, ids=_ids)
def test_kerb_is_the_figure_with_a_full_tank(row):
    value, unit = row["figure"].split()
    kg = float(value) * (LB_TO_KG if unit == "lb" else 1.0)
    full = FUEL_STATES[row["fuel_state"]]
    added = row["added_fuel_kg"] or 0.0
    if full:
        assert added == 0.0
    else:
        share = 0.1 if row["fuel_state"] == "90pct" else 1.0
        assert added == round(share * row["tank_l"] * FUEL_KG_PER_L, 1)
    assert row["kerb_kg"] == pytest.approx(round(kg, 1) + added, abs=0.051)


@pytest.mark.parametrize("row", ROWS, ids=_ids)
def test_the_catalog_carries_the_published_weight(row):
    spec = CATALOG[_key(row)]
    assert spec.wet_mass_kg == row["kerb_kg"]
    assert spec.dry_mass_kg is None
    chassis = spec_to_bike_config(spec).chassis
    assert chassis.dry_mass_kg + chassis.fluid_mass_kg == pytest.approx(
        row["kerb_kg"], abs=1e-6
    )
    # A kerb weight is never below the dry figure it replaced by more than
    # the misfiled-kerb cases seen in review (a few kg of rounding).
    assert row["kerb_kg"] >= row["replaced_dry_kg"] - 13.0


def test_rows_left_out_say_why_and_keep_their_old_entry():
    keys = {_key(r) for r in ROWS}
    for row in DOC["not_used"]:
        assert row["why"]
        assert _key(row) not in keys


DROPPED = json.loads((ROOT / "scripts" / "dropped_derived_dry.json").read_text())[
    "rows"
]


@pytest.mark.parametrize("row", DROPPED, ids=lambda r: f"{r['model']}-{r['year_from']}")
def test_derived_dry_figure_stays_dropped(row):
    spec = CATALOG[_key(row)]
    assert spec.dry_mass_kg is None
    assert spec.wet_mass_kg == pytest.approx(row["kerb_kg"])
    assert row["kerb_kg"] > row["dropped_dry_kg"]
