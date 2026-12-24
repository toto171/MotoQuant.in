"""
test_ftr1200_drag_area.py
=========================
Guard for the Indian FTR 1200 S entry's tyres and drag area (December 2026,
reports/top_end_leads_2026_12.md section 8).

* The entry carries the 2019 bike's 19/18-inch tyres, the bike both of its
  tests ran, and the production path uses the 18-inch rear's radius.
* Its drag area is the one fitted to the MotoStatz Dragy trap (193 km/h):
  the simulated pass, as the sweep scores it, still traps within 1 km/h of
  the test with that drag area. A change to the tyres, gearing, power or
  drag of this bike that moves the trap shows here.
"""

from __future__ import annotations

import logging
import warnings

import pytest

from motoquant.engine_select import make_engine
from motoquant.scraper.importer import spec_to_bike_config
from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES
from scripts.sweep_lib import (
    TRAP_STRIP_66FT,
    rollout_m_for_source,
    timed_split,
    trap_66ft_kmh,
    trap_convention,
)

warnings.filterwarnings("ignore")
logging.getLogger("motoquant").setLevel(logging.ERROR)

MOTOSTATZ_SOURCE = "MotoStatz (Dragy, stock instrumented FTR 1200 S)"
MOTOSTATZ_TRAP_KMH = 193.0
# 0.532 until 24 December 2026, refitted when the rating went from 123 to 120 hp
FITTED_CDA_M2 = 0.502


@pytest.fixture(scope="module")
def spec():
    hits = [
        s
        for s in ALL_KNOWN_BIKES
        if (s.manufacturer, s.model_name) == ("Indian", "FTR 1200 S")
    ]
    assert len(hits) == 1
    return hits[0]


def test_entry_carries_the_2019_tyres(spec):
    assert spec.front_tire_size == "120/70R19"
    assert spec.rear_tire_size == "150/80R18"
    cfg = spec_to_bike_config(spec)
    # 150/80R18: 9 in rim radius + 80 % of 150 mm sidewall = 0.3486 m
    assert cfg.tires.rear_rolling_radius_m == pytest.approx(0.3486, abs=0.002)


def test_drag_area_is_the_fitted_value(spec):
    cfg = spec_to_bike_config(spec)
    assert cfg.aero.cd * cfg.aero.frontal_area_m2 == pytest.approx(
        FITTED_CDA_M2, abs=0.001
    )


def test_fitted_drag_area_reproduces_the_motostatz_trap(spec):
    cfg = spec_to_bike_config(spec)
    r = make_engine(cfg).run(
        use_adaptive_dt=False,
        max_time=26.0,
        rollout_m=rollout_m_for_source(MOTOSTATZ_SOURCE),
    )
    split = timed_split(r, MOTOSTATZ_SOURCE)
    assert split is not None
    trap = split[1]
    if trap_convention(MOTOSTATZ_SOURCE) == TRAP_STRIP_66FT:
        trap = trap_66ft_kmh(r) or trap
    assert trap == pytest.approx(MOTOSTATZ_TRAP_KMH, abs=1.0)
