"""Guards for the Indonesian test rides of bigger bikes added on 15 December 2026.

Nine Racelogic tests from Otomotif and GridOto, each read twice with the
second read blind (reports/otomotif_test_rides_2026_12.md):

- second tests of the Z800, CMX500 Rebel, Interceptor 650 and Himalayan 411,
  which were scored against inSella's 0-400 m test alone;
- the Z650's first measured test (its bound row is an aggregator figure);
- first tests of the G 310 GS, CB650F, Gixxer SF 250 and Meteor 350.

The rows must keep the printed figures and score the catalog bike the
write-up names, the testers' stated weights must stay row conditions, and the
three tests the write-up leaves out must stay out.
"""

from __future__ import annotations

import os
import sys

import pytest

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

# (manufacturer, model, year): (0-402 m s, speed at 402 m km/h or 0.0)
SECOND = {
    ("Honda", "CMX500 Rebel", 2017): (14.80, 142.7),
    ("Kawasaki", "Z800", 2013): (11.80, 0.0),
    ("Royal Enfield", "Interceptor 650", 2020): (14.70, 144.7),
    ("Royal Enfield", "Himalayan 411", 2020): (17.70, 121.0),
    ("Kawasaki", "Z 650", 2017): (13.10, 165.6),
}
FIRST = {
    ("BMW", "G310GS", 2020): (16.30, 125.7),
    ("Honda", "CB650F", 2015): (12.50, 177.5),
    ("Suzuki", "Gixxer SF 250", 2022): (16.70, 124.6),
    ("Royal Enfield", "Meteor 350", 2021): (19.10, 110.1),
}


def _check_label(src):
    assert src.startswith(
        (
            "Otomotif Racelogic instrumented 402m",
            "Otomotif instrumented 402m test, Racelogic method",
            "GridOto Racelogic instrumented 402m",
        )
    )
    assert source_weight(src) == 1.0
    assert source_family(src) == "Indonesian press"
    assert timing_convention(src) == "first_motion"


@pytest.mark.parametrize("key", sorted(SECOND))
def test_the_second_test_keeps_the_printed_figures(key):
    hits = [r for r in SECOND_TESTS if tuple(r[:3]) == key and r[6] == "otomotif"]
    assert len(hits) == 1, (key, len(hits))
    row = hits[0]
    assert (row[3], row[4]) == SECOND[key]
    _check_label(row[5])


@pytest.mark.parametrize("key", sorted(FIRST))
def test_the_first_test_keeps_the_printed_figures(key):
    hits = [b for b in BENCHMARKS if tuple(b[:3]) == key]
    assert len(hits) == 1
    assert (hits[0][3], hits[0][4]) == FIRST[key]
    _check_label(hits[0][5])


def _tests(manufacturer, model):
    spec = next(
        s
        for s in ALL_KNOWN_BIKES
        if s.manufacturer == manufacturer and s.model_name == model
    )
    rec = {
        "manufacturer": spec.manufacturer,
        "model": spec.model_name,
        "year_from": spec.year_from,
        "year_to": spec.year_to,
    }
    return sorted((t[0], t[1]) for t in tests_for(rec, _bench_map(), HEADLINE_RULES))


def test_each_catalog_bike_is_scored_on_both_tests():
    # inSella's 0-400 m test (no speed printed) and Otomotif's test
    assert _tests("Honda", "CMX500 Rebel") == [(14.80, 142.7), (15.20, 0.0)]
    assert _tests("Kawasaki", "Z800") == [(11.80, 0.0), (12.20, 0.0)]
    assert _tests("Royal Enfield", "Interceptor 650") == [(14.70, 0.0), (14.70, 144.7)]
    assert _tests("Royal Enfield", "Himalayan 411") == [(17.70, 121.0), (18.10, 0.0)]
    assert _tests("BMW", "G310GS") == [(16.30, 125.7)]
    # MotoStatz's 2017 Z650 row is an aggregator figure (weight 0.5), so the
    # measured tests are the ones the bike is scored against: Otomotif's,
    # and since January 2027 Cycle World's 5/17 and inSella's 2023 tests
    assert _tests("Kawasaki", "Z 650") == [(12.20, 0.0), (12.41, 165.7), (13.10, 165.6)]
    assert _tests("Honda", "CB650F") == [(12.50, 177.5)]
    # GridOto's test and (January 2027) OtoRider's
    assert _tests("Suzuki", "Gixxer SF 250") == [(16.70, 124.6), (17.70, 0.0)]
    # the naked Gixxer 250 keeps its own row (BikeDekho's test of it since
    # 2026-12-24, a derived figure before)
    assert _tests("Suzuki", "Gixxer 250") == [(16.98, 119.9)]
    assert _tests("Royal Enfield", "Meteor 350") == [(19.10, 110.1)]
    # the Meteor 350 test does not reach the 650 twin of the same name
    assert (19.10, 110.1) not in _tests("Royal Enfield", "Super Meteor 650")


def test_the_tester_weights_are_row_conditions():
    from scripts.benchmark_conditions import load_conditions, row_key

    conds = load_conditions()
    z650 = conds[row_key("Kawasaki", "Z 650", 2017, "otomotif")]
    cb650f = conds[row_key("Honda", "CB650F", 2015)]
    assert z650.settings == {"rider_body_mass_kg": 63.0}
    assert cb650f.settings == {"rider_body_mass_kg": 65.0}


def test_the_tests_left_out_stay_out():
    rows = list(BENCHMARKS) + list(SECOND_TESTS)
    # Otomotif's 390 Adventure table prints 0-402 m 11.7 s after 0-201 m
    # 9.3 s at 123.8 km/h, which cannot be.
    assert not [r for r in rows if r[1] == "390 Adventure" and r[3] == 11.70]
    # its Continental GT 650 test notes a slipping clutch
    assert not [r for r in rows if r[1] == "Continental GT 650" and "Otomotif" in r[5]]
    # its 2016 W800 is the earlier generation the catalog does not carry
    assert not [r for r in rows if r[1] == "W800" and "Otomotif" in r[5]]
