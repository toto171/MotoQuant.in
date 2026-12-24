"""Guards for the Duke 250's two Otomotif tests (16 December 2026).

Otomotif's 2016 Sentul test (15.5 s at 132.4 km/h) is of the first-generation
Duke 250 (31.1 PS, 139 kg dry, built like the Duke 200). It had been filed as
2017 and so scored the 2017-2023 catalog bike, a different generation. It is
now filed under 2016, and the 2017-2023 bike is scored on Otomotif's own test
of the New Duke 250 in 2017 (16.1 s at 128.7 km/h), with the test bike's
25.6 hp Dynojet reading as a row condition. Both articles were read twice,
the second read blind (reports/second_tests_2026_12_16.md).

Since 24 December 2026 the 2017-2023 bike has a second test, ZigWheels' VBox
road test of January 2018 (16.45 s at 125.0 km/h, the quarter mile as
BikeDekho's 2020 table prints it; reports/duet_measured_tests_2026_12.md).
"""

from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES  # noqa: E402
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
from scripts.validation_sweep import BENCHMARKS, SECOND_TESTS  # noqa: E402


def _rows():
    return [
        r for r in list(BENCHMARKS) + list(SECOND_TESTS) if r[:2] == ("KTM", "Duke 250")
    ]


def test_each_generation_keeps_its_printed_test():
    rows = sorted((r[2], r[3], r[4]) for r in _rows())
    assert rows == [(2016, 15.50, 132.4), (2017, 16.10, 128.7), (2018, 16.45, 125.0)]
    for r in _rows():
        assert source_weight(r[5]) == 1.0
        assert source_family(r[5]) == (
            "ZigWheels and BikeDekho" if r[2] == 2018 else "Indonesian press"
        )
        assert timing_convention(r[5]) == "first_motion"
    first_gen = next(r for r in _rows() if r[2] == 2016)
    assert "first-generation" in first_gen[5]


def test_the_catalog_bike_is_scored_on_its_own_generation():
    spec = next(
        s
        for s in ALL_KNOWN_BIKES
        if s.manufacturer == "KTM"
        and s.model_name == "Duke 250"
        and s.year_from == 2017
    )
    rec = {
        "manufacturer": spec.manufacturer,
        "model": spec.model_name,
        "year_from": spec.year_from,
        "year_to": spec.year_to,
    }
    tests = [(t[0], t[1]) for t in tests_for(rec, _bench_map(), HEADLINE_RULES)]
    # Otomotif's test of the new bike and ZigWheels' of 2018, never the
    # first-generation bike's 15.5 s
    assert tests == [(16.10, 128.7), (16.45, 125.0)]


def test_the_new_bike_test_runs_on_its_dyno_reading():
    from scripts.benchmark_conditions import load_conditions, row_key

    conds = load_conditions()
    assert conds[row_key("KTM", "Duke 250", 2017)].settings == {"wheel_power_hp": 25.6}
    # the first-generation test is not scored, so it carries no condition
    assert row_key("KTM", "Duke 250", 2016) not in conds
