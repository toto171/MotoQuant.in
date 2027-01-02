"""Guards for the Honda CBR250RR (Indonesia) split by model year (15 December 2026).

One 2017-2026 catalog entry carried the later SP's 42 hp and a CBR250R
gearbox on the 2017 bike. It is now three entries, each with Astra Honda's
stated power for its years and Honda Motor Co.'s Japanese gearing for the
same MC51 (sourced_gearing.py, evidence "other_market"), and Otomotif's
September 2020 test of the SP Quick Shifter scores the 2020-2022 SP only
(reports/gearing_sourcing_2026_12.md, batch 19).
"""

from __future__ import annotations

import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from motoquant.scraper.importer import spec_to_bike_config  # noqa: E402
from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES  # noqa: E402
from motoquant.scraper.sourced_gearing import sourced_gearing_for  # noqa: E402
from scripts.phys_weighted_sweep import (  # noqa: E402
    HEADLINE_RULES,
    _bench_map,
    tests_for,
)
from scripts.sweep_lib import (  # noqa: E402
    source_family,
    source_weight,
    timing_convention,
)
from scripts.validation_sweep import BENCHMARKS  # noqa: E402

# (model_name, year_from): (year_to, catalog hp, first gear, second gear,
# rear sprocket). The 2017 and 2020 entries carry Honda's rated kW x 1.341
# since January 2027 (28.5 kW and 30 kW; they were Astra Honda's 36.8 and
# 41.0 PS x 0.98632); the 2023 SP keeps 42.0 PS x 0.98632.
ENTRIES = {
    ("CBR250RR (Indonesia)", 2017): (2019, 38.2, 3.272, 2.187, 41),
    ("CBR250RR SP (Indonesia)", 2020): (2022, 40.2, 3.181, 2.187, 41),
    ("CBR250RR SP (Indonesia)", 2023): (2026, 41.4, 3.272, 2.285, 42),
}


def _spec(model, year_from):
    hits = [
        s
        for s in ALL_KNOWN_BIKES
        if s.manufacturer == "Honda"
        and s.model_name == model
        and s.year_from == year_from
    ]
    assert len(hits) == 1, (model, year_from, len(hits))
    return hits[0]


def test_the_catalog_carries_three_entries_and_no_more():
    names = sorted(
        (s.model_name, s.year_from, s.year_to)
        for s in ALL_KNOWN_BIKES
        if s.manufacturer == "Honda" and s.model_name.startswith("CBR250RR")
    )
    assert names == sorted((m, y, v[0]) for (m, y), v in ENTRIES.items())


@pytest.mark.parametrize("key", sorted(ENTRIES))
def test_each_year_runs_its_own_power_and_gearbox(key):
    year_to, hp, first, second, rear = ENTRIES[key]
    spec = _spec(*key)
    assert spec.year_to == year_to
    assert spec.peak_power_hp == pytest.approx(hp, abs=0.05)
    entry = sourced_gearing_for("Honda", *key)
    assert entry is not None and entry["evidence"] == "other_market"
    assert entry["primary"] == 2.781
    assert entry["ratios"][:2] == [first, second]
    dt = spec_to_bike_config(spec).drivetrain
    assert dt.primary_ratio == pytest.approx(2.781)
    assert dt.gear_ratios[0] == pytest.approx(first)
    assert (dt.front_sprocket, dt.rear_sprocket) == (14, rear)


def test_the_sp_quick_shifter_row_keeps_the_printed_figures():
    hits = [b for b in BENCHMARKS if tuple(b[:3]) == ("Honda", "CBR250RR SP", 2020)]
    assert len(hits) == 1
    _, _, _, et, trap, src = hits[0]
    assert (et, trap) == (14.50, 145.6)
    assert src.startswith("Otomotif Racelogic instrumented 402m")
    assert source_weight(src) == 1.0
    assert source_family(src) == "Indonesian press"
    assert timing_convention(src) == "first_motion"


def _tests(model, year_from):
    spec = _spec(model, year_from)
    rec = {
        "manufacturer": spec.manufacturer,
        "model": spec.model_name,
        "year_from": spec.year_from,
        "year_to": spec.year_to,
    }
    return sorted((t[0], t[1]) for t in tests_for(rec, _bench_map(), HEADLINE_RULES))


def test_each_test_scores_only_its_own_years():
    # December 2016 test of the launch bike, and MotoStatz's Dragy run of a
    # 2017 bike (a second test, 2026-12-15)
    assert _tests("CBR250RR (Indonesia)", 2017) == [(14.55, 148.1), (14.70, 144)]
    # September 2020 test of the SP Quick Shifter
    assert _tests("CBR250RR SP (Indonesia)", 2020) == [(14.50, 145.6)]
    # the 2023 SP has another gearbox and no test of its own
    assert _tests("CBR250RR SP (Indonesia)", 2023) == []


def test_the_tester_and_the_test_unit_are_row_conditions():
    from scripts.benchmark_conditions import load_conditions, row_key

    conds = load_conditions()
    # 59 kg tester; the test unit's Sportisi Dynojet 250i reading (Sport+)
    assert conds[row_key("Honda", "CBR250RR SP", 2020)].settings == {
        "rider_body_mass_kg": 59.0,
        "wheel_power_hp": 32.93,
    }
    # the 2016 test keeps no conditions (reports/noise_floor_2026_12.md)
    assert row_key("Honda", "CBR250RR", 2017) not in conds
