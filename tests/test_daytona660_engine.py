"""
test_daytona660_engine.py
=========================
Guard for the Triumph Daytona 660 entry's engine data (December 2026,
reports/platform_errors_2026_12.md).

The Daytona 660 and the Trident 660 share one engine (Triumph's
specification pages print the same 74.04 x 51.1 mm triple for both). The
entry carried another engine's bore and stroke, so the engine-family
grouping (``scripts/outlier_review.engine_signature``) put the Daytona in a
group of its own, and its peak power sat at the Trident's 10,250 rpm
instead of the Daytona's 11,250.
"""

from __future__ import annotations

import pytest

from motoquant.scraper.importer import spec_to_bike_config
from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES
from scripts.outlier_review import engine_signature


def _one(model):
    hits = [
        s
        for s in ALL_KNOWN_BIKES
        if (s.manufacturer, s.model_name) == ("Triumph", model)
    ]
    assert len(hits) == 1, model
    return hits[0]


def test_daytona_carries_triumphs_published_engine_figures():
    s = _one("Daytona 660")
    assert (s.bore_mm, s.stroke_mm) == (74.04, 51.1)
    assert s.compression_ratio == 12.05
    # 70 kW (95 PS) at 11,250 rpm, 69 Nm at 8,250 rpm; 70 kW x 1.341 since
    # the rated_power field (December 2026), 93.7 (95 PS as hp) before
    assert s.peak_power_hp == pytest.approx(93.9, abs=0.05)
    assert (s.peak_power_rpm, s.peak_torque_rpm) == (11250, 8250)
    assert s.wheelbase_mm == 1425.6


def test_daytona_and_trident_share_an_engine_group():
    assert engine_signature(_one("Daytona 660")) == engine_signature(
        _one("Trident 660")
    )


def test_simulated_curve_peaks_where_triumph_says():
    cfg = spec_to_bike_config(_one("Daytona 660"))
    curve = cfg.engine.dyno_curve
    power = [t * r for t, r in zip(curve.torque_nm, curve.rpm)]
    rpm_at_peak = curve.rpm[power.index(max(power))]
    # Cycle World's Dynojet run peaks at 11,330 rpm; Triumph says 11,250
    assert 11000 <= rpm_at_peak <= 11800
