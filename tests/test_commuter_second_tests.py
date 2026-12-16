"""Guards for the 16 December 2026 commuter and 150-200 cc second-test pass.

- GridOto's 12 January 2018 Racelogic test of the Honda All New CB150R
  (402 m in 18.6 s at 111.2 km/h) is a second test of the catalog CB150R
  StreetFire (Indonesia), beside Otomotif's May 2021 test.
- The Satria F150 FI row repeats the figures of Otomotif's own 11 March 2016
  test, which prints the speed at 402 m and the tester's weight (64 kg).
- Autofun Indonesia times its tests with a Racebox and states no rollout, so
  its tests of the R15M, CBR150R, Supra GTR 150 and MX King 150 are recorded
  unscored in scripts/racebox_tests.json.

Each page was read twice, the second time blind
(reports/commuter_second_tests_2026_12_16.md).
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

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
from scripts.validation_sweep import BENCHMARKS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def _tests(model):
    spec = next(s for s in ALL_KNOWN_BIKES if s.model_name == model)
    rec = {
        "manufacturer": spec.manufacturer,
        "model": spec.model_name,
        "year_from": spec.year_from,
        "year_to": spec.year_to,
    }
    return sorted((t[0], t[1]) for t in tests_for(rec, _bench_map(), HEADLINE_RULES))


def test_the_gridoto_cb150r_test_is_a_first_motion_instrumented_row():
    rows = [
        b for b in BENCHMARKS if tuple(b[:3]) == ("Honda", "CB150R StreetFire", 2018)
    ]
    assert len(rows) == 1
    row = rows[0]
    assert (row[3], row[4]) == (18.60, 111.2)
    assert source_weight(row[5]) == 1.0
    assert source_family(row[5]) == "Indonesian press"
    assert timing_convention(row[5]) == "first_motion"


def test_the_cb150r_is_scored_on_both_tests():
    assert _tests("CB150R StreetFire (Indonesia)") == [(18.50, 107.2), (18.60, 111.2)]


def test_the_satria_test_carries_its_tester():
    conditions = json.loads(
        (ROOT / "scripts" / "benchmark_conditions.json").read_text(encoding="utf-8")
    )
    rows = [
        r
        for r in conditions["rows"]
        if (r["manufacturer"], r["model"], r["year"])
        == ("Suzuki", "Raider R150 Fi", 2016)
    ]
    assert len(rows) == 1
    assert rows[0]["set"] == {"rider_body_mass_kg": 64.0}
    assert any("64 kg" in q for e in rows[0]["evidence"] for q in e["quotes"])


def test_autofun_racebox_tests_are_recorded_and_not_scored():
    registry = json.loads(
        (ROOT / "scripts" / "racebox_tests.json").read_text(encoding="utf-8")
    )
    autofun = [r for r in registry["rows"] if r["outlet"] == "Autofun"]
    assert {(r["model"], r["reads"]["first_read"]["t402_s"]) for r in autofun} == {
        ("YZF-R15M", 18.43),
        ("CBR150R", 18.41),
        ("Supra GTR 150", 17.88),
        ("Y15ZR", 17.97),
    }
    assert all(r["decision"] == "excluded" for r in autofun)
