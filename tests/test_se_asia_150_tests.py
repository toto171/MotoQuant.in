"""Guards for the Indonesian 150 cc tests added on 15 December 2026.

Six Otomotif rows, each read twice (reports/se_asia_150_tests_2026_12.md):
the third measured MT-15 test and five tests of four 150 cc commuters. The
rows must keep the printed figures, and each must score the catalog bike
the write-up names: the MT-15 test the 2021-24 MT-15 only, both MX King 150
tests the Y15ZR, and the 2016 Satria F150 FI test its later catalog entry
through the same-platform fallback list. The 2016 Supra GTR 150 test scores
the 2016-2018 Supra entry in range since that entry was split off on 16
December 2026 (tests/test_supra_gtr_split.py).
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
    row_holds_suspended,
    source_family,
    source_weight,
    timing_convention,
)
from scripts.validation_sweep import BENCHMARKS  # noqa: E402

# (manufacturer, model, year): (0-402 m s, speed at 402 m km/h or 0.0)
ROWS = {
    ("Yamaha", "MT-15 (Indonesia)", 2021): (17.30, 114.3),
    ("Yamaha", "Y15ZR", 2015): (19.30, 0.0),
    ("Yamaha", "Y15ZR", 2016): (18.60, 0.0),
    # 2026-12-16: the speed from Otomotif's own March 2016 test, whose
    # figures the list repeats (reports/commuter_second_tests_2026_12_16.md).
    ("Suzuki", "Raider R150 Fi", 2016): (17.50, 115.5),
    ("Honda", "Sonic 150R", 2016): (18.40, 0.0),
    ("Honda", "Supra GTR 150", 2016): (18.20, 111.5),
}


def _row(key):
    hits = [b for b in BENCHMARKS if tuple(b[:3]) == key]
    assert len(hits) == 1, (key, len(hits))
    return hits[0]


@pytest.mark.parametrize("key", sorted(ROWS))
def test_the_row_keeps_the_printed_figures(key):
    row = _row(key)
    assert (row[3], row[4]) == ROWS[key]
    src = row[5]
    assert src.startswith("Otomotif Racelogic instrumented 402m")
    assert source_weight(src) == 1.0
    assert source_family(src) == "Indonesian press"
    assert timing_convention(src) == "first_motion"


def _tests(model):
    spec = next(s for s in ALL_KNOWN_BIKES if s.model_name == model)
    rec = {
        "manufacturer": spec.manufacturer,
        "model": spec.model_name,
        "year_from": spec.year_from,
        "year_to": spec.year_to,
    }
    return sorted((t[0], t[1]) for t in tests_for(rec, _bench_map(), HEADLINE_RULES))


def test_each_catalog_bike_is_scored_on_its_tests():
    # Both MT-15 tests are of the Indonesian bike, so they bind the
    # Indonesian/Malaysian catalog MT-15, not the Indian V1 and V2 (since
    # 2026-12-15). OtoRider's 2019 row is held as an engine-family outlier
    # (scripts/outlier_review.py); without the hold the bike carries both.
    assert _tests("MT-15 (Indonesia)") == [(17.30, 114.3)]
    with row_holds_suspended():
        assert _tests("MT-15 (Indonesia)") == [(17.30, 114.3), (19.60, 0.0)]
    assert _tests("MT-15 V2") == []
    assert _tests("MT-15 V1") == []
    assert _tests("Y15ZR (Malaysia)") == [(18.60, 0.0), (19.30, 0.0)]
    assert _tests("Raider R150 Fi (2017-2026)") == [(17.50, 115.5)]
    assert _tests("Sonic 150R (Indonesia)") == [(18.40, 0.0)]
    assert _tests("Supra GTR 150 (Indonesia)") == [(18.20, 111.5)]


def test_the_same_machine_under_another_name_is_not_bound_twice():
    """The Exciter 150 (Vietnam) is the MX King's machine too, but one
    publisher's time for two catalog bikes is held by the benchmark review,
    so only the Y15ZR carries the MX King tests."""
    assert _tests("Exciter 150 (Vietnam)") == []
    assert _tests("Y15ZR V2 (Malaysia)") == []


def test_the_raider_runs_on_its_own_gearbox():
    """The Satria F150 FI row scores the Raider R150 Fi, which until
    December 2026 ran on a 600-class supersport cassette with a 1.9 primary
    (1.07 s slow by 100 m). Suzuki PH's Raider R150 Fi owner's manual prints
    its gearing; the carburetted Raider's 43/14 final drive is a different
    gearbox (reports/gearing_sourcing_2026_12.md, batch 19)."""
    from motoquant.scraper.importer import spec_to_bike_config

    spec = next(
        s for s in ALL_KNOWN_BIKES if s.model_name == "Raider R150 Fi (2017-2026)"
    )
    d = spec_to_bike_config(spec).drivetrain
    assert d.primary_ratio == pytest.approx(69 / 21, abs=1e-4)
    teeth = [(38, 13), (29, 15), (31, 21), (28, 23), (23, 22), (25, 27)]
    assert d.gear_ratios == pytest.approx([a / b for a, b in teeth], abs=1e-4)
    assert (d.front_sprocket, d.rear_sprocket) == (14, 38)
