"""Guards for the Pulsar NS200 row traced to its own test (16 December 2026).

The 2012 Pulsar NS200 is scored on 402 m in 17.3 s. The row was cited from
Otomotif's 17 March 2016 comparison with the Apache RTR 200 4V, but that page
reprints the eight timed figures of Otomotif's 28 June 2013 Racelogic test
(the 14 August 2013 comparison with the Duke 200 prints them again beside the
dyno run). The 57 kg rider in the 2016 text rode the 2016 session, which
timed only the Apache, so the NS200 row carries no rider weight; its dyno
power stays. Each page was read twice, the second time blind
(reports/ns200_2013_test_2026_12_16.md).
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scripts.benchmark_conditions import conditions_for  # noqa: E402
from scripts.sweep_lib import source_weight, timing_convention  # noqa: E402
from scripts.validation_sweep import BENCHMARKS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
TEST_RIDE = "231043366"
DUKE_COMPARISON = "231043357"


def _conditions_row(manufacturer, model, year):
    data = json.loads(
        (ROOT / "scripts" / "benchmark_conditions.json").read_text(encoding="utf-8")
    )
    rows = [
        r
        for r in data["rows"]
        if (r["manufacturer"], r["model"], r["year"]) == (manufacturer, model, year)
    ]
    assert len(rows) == 1
    return rows[0]


def test_the_row_is_the_2013_test():
    rows = [b for b in BENCHMARKS if tuple(b[:3]) == ("Bajaj", "Pulsar NS200", 2012)]
    assert len(rows) == 1
    row = rows[0]
    assert (row[3], row[4]) == (17.30, 0.0)
    assert "6/2013" in row[5]
    assert source_weight(row[5]) == 1.0
    assert timing_convention(row[5]) == "first_motion"


def test_the_row_has_no_rider_weight_and_keeps_its_dyno_power():
    cond = conditions_for("Bajaj", "Pulsar NS200", 2012)
    assert cond is not None
    assert cond.settings == {"wheel_power_hp": 19.99}
    row = _conditions_row("Bajaj", "Pulsar NS200", 2012)
    urls = [e["url"] for e in row["evidence"]]
    assert any(TEST_RIDE in u for u in urls)
    assert any(DUKE_COMPARISON in u for u in urls)
    assert all("231124191" not in u for u in urls)
    assert any("19,99 dk" in q for e in row["evidence"] for q in e["quotes"])


def test_the_apache_keeps_its_own_session():
    cond = conditions_for("TVS", "Apache RTR 200 4V", 2016)
    assert cond is not None
    assert cond.settings == {"rider_body_mass_kg": 57.0, "wheel_power_hp": 17.55}
