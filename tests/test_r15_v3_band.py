"""Guards for the YZF-R15 V3 catalog band (16 December 2026).

Yamaha's news release of 31 March 2017 launches the third-generation YZF-R15
in Indonesia in April 2017, ahead of the other ASEAN markets and India
(February 2018). The catalog entry started in 2018, so Otomotif's 2 June 2017
Racelogic test of the Indonesian All New R15 (402 m in 17.5 s at 120.5 km/h,
Sentul) could not bind to it. The entry now starts in 2017, every key that
named the 2018 entry moved with it, and the bike is scored on both measured
tests. Both documents were read twice, the second read blind
(reports/r15_v3_band_2026_12_16.md).
"""

from __future__ import annotations

import json
import math
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from motoquant.scraper.dyno_curves import get_dyno_curve  # noqa: E402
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
from scripts.validation_sweep import SECOND_TESTS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def _spec():
    specs = [
        s
        for s in ALL_KNOWN_BIKES
        if s.manufacturer == "Yamaha" and s.model_name == "YZF-R15 V3"
    ]
    assert len(specs) == 1
    return specs[0]


def test_the_entry_starts_with_the_indonesian_launch():
    spec = _spec()
    assert (spec.year_from, spec.year_to) == (2017, 2021)


def test_the_otomotif_test_is_a_first_motion_instrumented_row():
    rows = [r for r in SECOND_TESTS if r[:3] == ("Yamaha", "R15 V3", 2017)]
    assert len(rows) == 1
    row = rows[0]
    assert (row[3], row[4]) == (17.50, 120.5)
    assert source_weight(row[5]) == 1.0
    assert source_family(row[5]) == "Indonesian press"
    assert timing_convention(row[5]) == "first_motion"


def test_the_bike_is_scored_on_both_measured_tests():
    spec = _spec()
    rec = {
        "manufacturer": spec.manufacturer,
        "model": spec.model_name,
        "year_from": spec.year_from,
        "year_to": spec.year_to,
    }
    tests = sorted((t[0], t[1]) for t in tests_for(rec, _bench_map(), HEADLINE_RULES))
    assert tests == [(17.50, 120.5), (17.62, 118)]


def test_the_sourced_figures_follow_the_entry():
    spec = _spec()
    assert sourced_gearing_for(spec.manufacturer, spec.model_name, 2017) is not None
    assert sourced_gearing_for(spec.manufacturer, spec.model_name, 2018) is None
    assert get_dyno_curve(spec.manufacturer, spec.model_name, 2017) is not None
    holds = json.loads((ROOT / "scripts" / "benchmark_holds.json").read_text())
    keys = {
        k for section in holds.values() if isinstance(section, dict) for k in section
    }
    # The V3 key appeared there only as the duplicate of the copied R15 V4
    # MotoStatz row, removed on 22 December 2026
    # (reports/audit_data_findings_2026_12.md); no key may name 2018.
    assert "yamaha|yzf-r15 v4|2021" not in keys
    assert "yamaha|yzf-r15 v3|2018" not in keys


def test_the_rating_is_yamahas_kilowatts_in_hp():
    # Yamaha India prints "19.3 PS" and Yamaha Indonesia 14.2 kW; the row
    # carried the PS figure as hp until 16 December 2026
    # (reports/r15_v3_siblings_2026_12_16.md). Since January 2027 the row
    # carries the 14.2 kW in its rated_power field (kW x 1.341, one decimal;
    # it was 14.2 / 0.7457 = 19.04).
    spec = _spec()
    assert spec.peak_power_hp == round(14.2 * 1.341, 1)
    mt15 = [
        s
        for s in ALL_KNOWN_BIKES
        if s.manufacturer == "Yamaha" and s.model_name == "MT-15 (Indonesia)"
    ]
    assert len(mt15) == 1
    # the same 14.2 kW through the rated_power field (kW x 1.341, one decimal)
    assert mt15[0].peak_power_hp == round(14.2 * 1.341, 1)


def test_the_wheel_curve_sits_between_otomotifs_dyno_readings():
    # Otomotif's Dynojet 250i at Sportisi: All New R15 16.33 dk (2017),
    # R15M 15.67 dk (2022). The library curve is at the wheel and peaks
    # between them, so the bike is simulated at its measured power.
    curve = get_dyno_curve("Yamaha", "YZF-R15 V3", 2017)
    assert curve.is_at_wheel
    peak_hp = max(
        t * r * 2 * math.pi / 60 / 745.699872
        for t, r in zip(curve.torque_nm, curve.rpm)
    )
    assert 15.67 <= peak_hp <= 16.33
