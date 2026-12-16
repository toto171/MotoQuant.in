"""Guards for small-bike wheel sizes and gearing documents (15 December 2026).

The importer read a rolling radius only from three-digit metric tyre sizes,
so 21 catalog bikes on two-digit metric or inch sizes (150 cc underbones,
Indian commuters, 1970s two-strokes, a 12-inch scooter) ran the 0.302 m
default of a superbike tyre, and the Ninja H2R's 190/650R17 slick was read
as a 65 % sidewall. ``tire_rolling_radius_m`` now reads every notation in
the catalog. The Yamaha Y15ZR runs Yamaha's own manual (gearbox, primary,
kerb weight, rear tyre) and the Honda CBR150R Honda's Philippine manual for
the same engine (reports/gearing_sourcing_2026_12.md, batch 20). The Supra GTR
150 and Sonic 150R run Astra Honda's parts catalogues (batch 21).
"""

from __future__ import annotations

import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from motoquant.scraper.importer import (  # noqa: E402
    spec_to_bike_config,
    tire_rolling_radius_m,
)
from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES  # noqa: E402
from motoquant.scraper.sourced_gearing import sourced_gearing_for  # noqa: E402

INCH_MM = 25.4


@pytest.mark.parametrize(
    "size, rim_in, height_mm",
    [
        ("190/50ZR17", 17, 95.0),  # three-digit metric, as before
        ("150/80R16", 16, 120.0),  # single-letter radial code
        ("120/70-17", 17, 84.0),
        ("80/90-17", 17, 72.0),  # two-digit width: was the 0.302 m default
        ("80/100-18", 18, 80.0),  # three-digit aspect
        ("90/90-12", 12, 81.0),  # 12-inch scooter
        ("3.50-18", 18, 3.50 * INCH_MM),  # inch size: height = width
        ("2.75-18", 18, 2.75 * INCH_MM),
        ("4.10-18", 18, 4.10 * INCH_MM),
    ],
)
def test_radius_is_rim_radius_plus_section_height(size, rim_in, height_mm):
    expected = (rim_in * INCH_MM / 2 + height_mm) / 1000.0
    assert tire_rolling_radius_m(size) == pytest.approx(expected, abs=1e-9)


def test_slick_sizes_print_the_overall_diameter():
    assert tire_rolling_radius_m("190/650R17") == pytest.approx(0.325)


@pytest.mark.parametrize("size", [None, "", "tubeless", "R17"])
def test_unreadable_sizes_give_none(size):
    assert tire_rolling_radius_m(size) is None


def test_every_catalog_rear_tyre_is_read():
    """No catalog bike falls back to the default radius any more."""
    unread = [
        (s.manufacturer, s.model_name, s.rear_tire_size)
        for s in ALL_KNOWN_BIKES
        if s.rear_tire_size and tire_rolling_radius_m(s.rear_tire_size) is None
    ]
    assert unread == []


def test_the_sim_config_carries_the_tyre_radius():
    for spec in ALL_KNOWN_BIKES:
        if spec.model_name == "Raider R150 Fi (2017-2026)":
            cfg = spec_to_bike_config(spec)
            assert spec.rear_tire_size == "80/90-17"
            assert cfg.tires.rear_rolling_radius_m == pytest.approx(0.2879)
            return
    pytest.fail("Raider R150 Fi not in the catalog")


def _spec(manufacturer, model_name, year_from):
    for spec in ALL_KNOWN_BIKES:
        if (spec.manufacturer, spec.model_name, spec.year_from) == (
            manufacturer,
            model_name,
            year_from,
        ):
            return spec
    raise AssertionError(f"{model_name} {year_from} not in the catalog")


def test_the_y15zr_runs_yamahas_manual():
    spec = _spec("Yamaha", "Y15ZR (Malaysia)", 2015)
    src = sourced_gearing_for("Yamaha", "Y15ZR (Malaysia)", 2015)
    assert src["evidence"] == "oem_document"
    teeth = [(34, 12), (30, 16), (30, 21), (24, 21), (22, 23)]
    assert src["ratios"] == pytest.approx([a / b for a, b in teeth], abs=5e-5)
    assert src["primary"] == pytest.approx(73 / 24, abs=5e-5)
    assert (src["front"], src["rear"]) == (14, 42)
    # The manual prints 115 kg as curb weight; a launch report called it dry.
    assert spec.wet_mass_kg == 115.0 and spec.dry_mass_kg is None
    assert spec.rear_tire_size == "120/70-17"
    assert spec.gear_ratios == src["ratios"]
    assert spec.primary_ratio == src["primary"]
    cfg = spec_to_bike_config(spec)
    assert cfg.drivetrain.gear_ratios == pytest.approx(src["ratios"])
    assert cfg.drivetrain.primary_ratio == pytest.approx(src["primary"])


def test_the_cbr150r_runs_hondas_philippine_manual():
    spec = _spec("Honda", "CBR150R (Indonesia)", 2021)
    src = sourced_gearing_for("Honda", "CBR150R (Indonesia)", 2021)
    assert src["evidence"] == "other_market"
    assert src["ratios"] == [3.083, 1.941, 1.500, 1.227, 1.041, 0.923]
    assert (src["primary"], src["front"], src["rear"]) == (3.260, 15, 45)
    # The 2021 parts catalogue's readable gears agree: 37/12 and 33/17.
    assert src["ratios"][0] == pytest.approx(37 / 12, abs=5e-4)
    assert src["ratios"][1] == pytest.approx(33 / 17, abs=5e-4)
    assert spec.gear_ratios == src["ratios"]
    assert (spec.front_sprocket, spec.rear_sprocket) == (15, 45)


#: Astra Honda's K56 gearbox, as printed in its Supra GTR 150 (2016) and
#: Sonic 150R (2015) parts catalogues: (countershaft, mainshaft) teeth.
K56_GEARS = [(37, 12), (33, 17), (30, 20), (27, 22), (25, 24), (24, 26)]


@pytest.mark.parametrize(
    "model_name, year_from, rear",
    [
        ("Supra GTR 150 (Indonesia)", 2016, 44),
        ("Supra GTR 150 (Indonesia)", 2019, 44),
        ("Sonic 150R (Indonesia)", 2015, 42),
    ],
)
def test_the_k56_underbones_run_astra_hondas_parts_catalogues(
    model_name, year_from, rear
):
    spec = _spec("Honda", model_name, year_from)
    src = sourced_gearing_for("Honda", model_name, year_from)
    assert src["evidence"] == "oem_document"
    assert "hondamotopub.com/pc/AHJ/" in src["url"]
    assert src["ratios"] == pytest.approx([a / b for a, b in K56_GEARS], abs=5e-5)
    assert src["primary"] == pytest.approx(
        75 / 23, abs=5e-5
    )  # clutch outer / primary drive
    assert (src["front"], src["rear"]) == (15, rear)
    assert spec.gear_ratios == src["ratios"]
    assert spec.primary_ratio == src["primary"]
    assert (spec.front_sprocket, spec.rear_sprocket) == (15, rear)
    cfg = spec_to_bike_config(spec)
    assert cfg.drivetrain.gear_ratios == pytest.approx(src["ratios"])
    assert cfg.drivetrain.primary_ratio == pytest.approx(src["primary"])


@pytest.mark.parametrize("year_from", [2016, 2019])
def test_the_supra_gtr_runs_its_catalogue_tyres(year_from):
    # The row had carried the Sonic's 70/90-17 and 80/90-17.
    spec = _spec("Honda", "Supra GTR 150 (Indonesia)", year_from)
    assert (spec.front_tire_size, spec.rear_tire_size) == ("90/80-17", "120/70-17")
    cfg = spec_to_bike_config(spec)
    assert cfg.tires.rear_rolling_radius_m == pytest.approx(
        tire_rolling_radius_m("120/70-17")
    )


def test_the_k56_gearbox_matches_the_cbr150r_manual():
    # Honda's Philippine CBR150R manual prints the same ratios cut to three
    # decimals (25/24 as 1.041): one gearbox family across the three bikes.
    cbr = sourced_gearing_for("Honda", "CBR150R (Indonesia)", 2021)
    supra = sourced_gearing_for("Honda", "Supra GTR 150 (Indonesia)", 2016)
    assert supra["ratios"] == pytest.approx(cbr["ratios"], abs=1e-3)
    assert supra["primary"] == pytest.approx(cbr["primary"], abs=1e-3)
