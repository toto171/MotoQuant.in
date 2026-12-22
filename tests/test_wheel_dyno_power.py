"""A chassis-dyno curve delivers its own power at the wheel.

Rated power is a manufacturer's crank figure, and the sim puts about 0.91 of
it at the wheel on the reference day: the driveline efficiency times the
rated-power factor K_ref (``reference_day_factor``, about 0.961). A curve
marked ``is_at_wheel`` is a different kind of number. It is what the wheel
delivered on a chassis dyno, corrected to the dyno's standard day, which is
the reference day.

Until December 2026 a wheel curve took K_ref as well, so every bike on one
(the three reference bikes, the catalog bikes with a library curve, and any
dyno run a user imports) ran with 3.9 % less power than its curve shows.
Against the published tests those bikes were 0.14 s slow and 1.5 km/h low at
the finish line while the rest of the catalog was unbiased
(reports/wheel_dyno_power_2026_12.md).

These tests pin:

* on the reference day a wheel curve is corrected by exactly 1.0 and a crank
  curve by K_ref;
* the wheel torque the engine model delivers equals the wheel curve;
* away from the reference day both kinds of curve scale by the same ratio;
* the boosted floor still applies;
* the Rust core receives the same resolved value.
"""

from __future__ import annotations

import copy

import numpy as np
import pytest

from motoquant.defaults import gsxr1000_k5, hayabusa_gen1, yzfr1_4c8
from motoquant.models import BOOST_TURBO, EnvironmentParams
from motoquant.physics import MotoQuantEngine
from motoquant.scraper.importer import spec_to_bike_config
from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES
from motoquant.submodels.environmental import (
    EnvironmentalModel,
    reference_day_factor,
    sae_power_correction,
)


def _reference_day() -> EnvironmentParams:
    return EnvironmentParams(
        altitude_m=0.0,
        ambient_temp_c=25.0,
        relative_humidity_pct=50.0,
        barometric_pressure_hpa=1013.25,
    )


def _hot_high_day() -> EnvironmentParams:
    return EnvironmentParams(
        altitude_m=650.0,
        ambient_temp_c=35.0,
        relative_humidity_pct=40.0,
    )


def _as_crank(cfg):
    """The same bike with its curve relabelled as a crank curve."""
    twin = copy.deepcopy(cfg)
    twin.engine.dyno_curve.is_at_wheel = False
    return twin


def test_reference_day_factor_is_the_reference_day_correction():
    k_ref = reference_day_factor()
    assert k_ref == sae_power_correction(_reference_day())
    assert 0.955 < k_ref < 0.965


@pytest.mark.parametrize("factory", [gsxr1000_k5, yzfr1_4c8, hayabusa_gen1])
def test_wheel_curve_is_uncorrected_on_the_reference_day(factory):
    cfg = factory()
    assert cfg.engine.dyno_curve.is_at_wheel
    cfg.environment = _reference_day()
    assert EnvironmentalModel(cfg).power_correction == 1.0
    assert EnvironmentalModel(_as_crank(cfg)).power_correction == (
        reference_day_factor()
    )


def test_a_bike_without_a_dyno_curve_takes_the_rated_power_factor():
    cfg = gsxr1000_k5()
    cfg.engine.dyno_curve = None
    cfg.environment = _reference_day()
    assert EnvironmentalModel(cfg).power_correction == reference_day_factor()


@pytest.mark.parametrize("factory", [gsxr1000_k5, yzfr1_4c8, hayabusa_gen1])
def test_the_wheel_gets_the_wheel_curve(factory):
    """Engine torque times driveline efficiency is the curve, rpm by rpm."""
    cfg = factory()
    cfg.environment = _reference_day()
    eng = MotoQuantEngine(cfg)
    curve = cfg.engine.dyno_curve
    rpm = np.asarray(curve.rpm, dtype=float)
    keep = (rpm > cfg.engine.idle_rpm) & (rpm < cfg.engine.redline_rpm)
    for r in rpm[keep]:
        wheel = eng._engine.torque(float(r), 5.0) * eng.eta_dt
        assert wheel == pytest.approx(cfg.engine.get_torque(float(r)), rel=1e-12)


def test_away_from_the_reference_day_both_curves_scale_alike():
    cfg = gsxr1000_k5()
    cfg.environment = _hot_high_day()
    wheel = EnvironmentalModel(cfg).power_correction
    crank = EnvironmentalModel(_as_crank(cfg)).power_correction
    assert crank == sae_power_correction(cfg.environment)
    assert wheel == pytest.approx(crank / reference_day_factor(), rel=1e-15)
    # A hot day at altitude costs a wheel curve power too.
    assert wheel < 0.95


def test_boosted_floor_still_applies_to_a_wheel_curve():
    cfg = gsxr1000_k5()
    cfg.forced_induction.boost_type = BOOST_TURBO
    cfg.forced_induction.target_boost_bar = 0.5
    cfg.environment = EnvironmentParams(altitude_m=2500.0, ambient_temp_c=35.0)
    assert EnvironmentalModel(cfg).power_correction == 0.97
    cfg.environment = _reference_day()
    assert EnvironmentalModel(cfg).power_correction == 1.0


def test_the_rust_core_receives_the_resolved_value():
    native = pytest.importorskip("motoquant.native")
    cfg = gsxr1000_k5()
    resolved = native.resolve_engine(MotoQuantEngine(cfg))
    assert resolved["engine"]["at_wheel"] is True
    assert resolved["engine"]["power_correction"] == 1.0


def test_catalog_wheel_curves_deliver_more_than_their_crank_twins():
    """Every library curve gains exactly 1 / K_ref in delivered torque."""
    seen = 0
    for spec in ALL_KNOWN_BIKES:
        cfg = spec_to_bike_config(spec)
        curve = cfg.engine.dyno_curve
        if curve is None or not curve.is_at_wheel:
            continue
        seen += 1
        wheel = EnvironmentalModel(cfg).power_correction
        crank = EnvironmentalModel(_as_crank(cfg)).power_correction
        assert wheel == pytest.approx(crank / reference_day_factor(), rel=1e-15)
    # 16 since 22 December 2026, when library curves stopped binding the next
    # generation of a bike (reports/library_curve_generations_2026_12.md).
    assert seen >= 15
