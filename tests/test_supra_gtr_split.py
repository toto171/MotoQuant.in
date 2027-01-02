"""Guards for the Supra GTR 150 split by Astra Honda's two ratings (16 December 2026).

Astra Honda rated the launch bike (24 May 2016) 11.6 kW at 9,000 rpm and
13.5 Nm at 6,500 rpm, and the September 2019 refresh 12.0 kW and 14.2 Nm.
The catalog carries one entry per rating, 2016-2018 and 2019-2024. Otomotif's
June 2016 test scores the first in range (the same-platform fallback is
gone) and GridOto's February 2020 Racelogic test the second. Every page was
read twice, the second time blind (reports/supra_gtr_split_2026_12_16.md).
"""

from __future__ import annotations

import os
import sqlite3
import sys
from pathlib import Path

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from motoquant.scraper.known_bikes import (  # noqa: E402
    ALL_KNOWN_BIKES,
    HONDA_SUPRA_GTR150_2016,
    HONDA_SUPRA_GTR150_2019,
)
from motoquant.scraper.rated_power import hp_from_rated  # noqa: E402
from motoquant.scraper.sourced_rev_limits import SOURCED_REV_LIMITS  # noqa: E402
from scripts.check_rated_power import catalog_entries  # noqa: E402
from scripts.phys_weighted_sweep import (  # noqa: E402
    HEADLINE_RULES,
    _bench_map,
    tests_for,
)
from scripts.sweep_lib import (  # noqa: E402
    SAME_PLATFORM_FALLBACKS,
    source_family,
    source_weight,
    timing_convention,
)
from scripts.validation_sweep import BENCHMARKS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DB = ROOT / "motoquant.db"
MODEL = "Supra GTR 150 (Indonesia)"


def _supras():
    return sorted(
        (s for s in ALL_KNOWN_BIKES if s.model_name == MODEL),
        key=lambda s: s.year_from,
    )


def _tests(spec):
    rec = {
        "manufacturer": spec.manufacturer,
        "model": spec.model_name,
        "year_from": spec.year_from,
        "year_to": spec.year_to,
    }
    return sorted((t[0], t[1]) for t in tests_for(rec, _bench_map(), HEADLINE_RULES))


def test_one_entry_per_rating():
    assert [(s.year_from, s.year_to) for s in _supras()] == [(2016, 2018), (2019, 2024)]
    old, new = HONDA_SUPRA_GTR150_2016, HONDA_SUPRA_GTR150_2019
    entries = catalog_entries()
    rated_old = entries[("Honda", MODEL, 2016)]["rated"]
    rated_new = entries[("Honda", MODEL, 2019)]["rated"]
    assert rated_old["kw"] == 11.6
    assert rated_new["kw"] == 12.0
    assert (old.peak_power_hp, old.peak_power_rpm) == (15.6, 9000)
    assert (new.peak_power_hp, new.peak_power_rpm) == (16.1, 9000)
    assert old.peak_power_hp == hp_from_rated(rated_old)
    assert new.peak_power_hp == hp_from_rated(rated_new)
    assert (old.peak_torque_nm, old.peak_torque_rpm) == (13.5, 6500)
    assert (new.peak_torque_nm, new.peak_torque_rpm) == (14.2, 6500)
    for rated in (rated_old, rated_new):
        assert len(rated["reads"]) >= 2


def test_nothing_but_the_rating_differs():
    old, new = HONDA_SUPRA_GTR150_2016, HONDA_SUPRA_GTR150_2019
    for field in (
        "gear_ratios",
        "primary_ratio",
        "front_sprocket",
        "rear_sprocket",
        "wet_mass_kg",
        "front_tire_size",
        "rear_tire_size",
        "cd",
        "frontal_area_m2",
    ):
        assert getattr(old, field) == getattr(new, field), field


def test_each_entry_is_scored_on_its_own_test():
    old, new = _supras()
    assert _tests(old) == [(18.20, 111.5)]
    # Otomotif's test, and (January 2027) OtoRider's test of the 2020 bike
    assert _tests(new) == [(18.30, 107.5), (19.20, 108.4)]
    assert not any("supra" in key[1] for key in SAME_PLATFORM_FALLBACKS)


def test_the_gridoto_test_is_a_first_motion_instrumented_row():
    rows = [b for b in BENCHMARKS if tuple(b[:3]) == ("Honda", "Supra GTR 150", 2020)]
    assert len(rows) == 1
    row = rows[0]
    assert (row[3], row[4]) == (18.30, 107.5)
    assert row[5] == "GridOto Racelogic instrumented 402m test (Indonesia, 2/2020)"
    assert source_weight(row[5]) == 1.0
    assert source_family(row[5]) == "Indonesian press"
    assert timing_convention(row[5]) == "first_motion"


def test_the_measured_limiter_stays_on_the_bike_it_was_read_on():
    keys = [b for e in SOURCED_REV_LIMITS for b in e["bikes"] if b[1] == MODEL]
    assert keys == [("Honda", MODEL, 2016)]


def test_the_patch_runs_before_the_reseed():
    text = (ROOT / "Makefile").read_text(encoding="utf-8")
    chain = text.split("RESEED_CHAIN :=", 1)[1].split("\n\n", 1)[0].split()
    chain = [c for c in chain if c != "\\"]
    assert chain.index("patch_2026_12_16_supra_gtr_split") < chain.index(
        "reseed_configs_from_specs"
    )


def test_the_shipped_database_carries_both_entries():
    if not DB.exists():
        pytest.skip("no motoquant.db")
    conn = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    try:
        rows = conn.execute(
            "SELECT id, model_name, year_from, year_to, peak_power_hp, "
            "peak_torque_nm FROM bike_models WHERE model_name LIKE ? "
            "ORDER BY year_from",
            (f"{MODEL}%",),
        ).fetchall()
    finally:
        conn.close()
    assert [r[1:] for r in rows] == [
        (f"{MODEL} (2016-2018)", 2016, 2018, 15.6, 13.5),
        (f"{MODEL} (2019-2024)", 2019, 2024, 16.1, 14.2),
    ]
    # The old row keeps its id, so links to the bike's page keep working.
    assert rows[1][0] == 258
