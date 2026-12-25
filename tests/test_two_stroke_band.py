"""The two-stroke torque curve (2026-12-25, reports/two_stroke_band_2026_12.md).

* The curve passes through both points of a consistent maker rating: the
  rated torque at its rpm and the rated power at its rpm. Until then the
  band was centred on the power peak and the rated torque point was not
  used (the RD500LC held 58 % of Yamaha's 67 Nm at its own 8,500 rpm).
* A rating whose torque is below what its own power needs keeps the single
  band.
* The powervalve band is wider and higher off the pipe than the piston-port
  twin's. It is set from what InMoto measured on its Aprilia RS250 test
  bike besides the standing start: a sixth-gear roll-on from 50 km/h over
  400 m and the top speed. Both are checked here on the catalog bike under
  the test's own conditions, so a change to the band has to keep them.
* The crank curve carries no factor above the claim.
"""

from __future__ import annotations

import dataclasses
import logging
import warnings

import numpy as np
import pytest

from motoquant import defaults
from motoquant.physics import MotoQuantEngine
from motoquant.scraper.importer import spec_to_bike_config
from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES
from scripts import benchmark_conditions as bc

HP_W = 745.7

#: Yamaha RD500LC: 88 PS (65 kW) at 9,500 rpm, 67 Nm at 8,500 rpm.
RD500 = {
    "peak_torque_nm": 67.0,
    "tuned_rpm": 9500.0,
    "redline_rpm": 11970.0,
    "idle_rpm": 1500.0,
    "peak_power_hp": 87.2,
    "peak_power_rpm": 9500.0,
    "cylinders": 4,
    "displacement_cc": 499.0,
    "powervalve": True,
}


def _at(curve, rpm: float) -> float:
    return float(np.interp(rpm, curve.rpm, curve.torque_nm))


def _curve(**kw):
    return defaults._synthetic_2stroke_torque_curve(is_at_wheel=True, **kw)


def test_the_curve_passes_through_both_rated_points():
    c = _curve(**RD500, peak_torque_rpm=8500.0)
    needed = 87.2 * HP_W / (9500.0 * 2.0 * np.pi / 60.0)
    assert _at(c, 8500.0) == pytest.approx(67.0, rel=0.005)
    assert _at(c, 9500.0) == pytest.approx(needed, rel=0.005)
    # between them the torque falls and the power rises to the rating
    rpm = np.linspace(8500.0, 9500.0, 21)
    tq = np.array([_at(c, r) for r in rpm])
    assert np.all(np.diff(tq) <= 1e-9)
    power = tq * rpm * 2.0 * np.pi / 60.0 / HP_W
    assert power.max() <= 87.2 * 1.001


def test_without_the_torque_rpm_the_rated_torque_point_is_missed():
    # what the builder did until 2026-12-25, and still does for a caller
    # that does not pass the torque rpm: 81 % of the rated torque at its rpm
    # on today's band (58 % on the band of that day)
    c = _curve(**RD500)
    assert _at(c, 8500.0) < 0.85 * 67.0


def test_an_inconsistent_rating_keeps_the_single_band():
    # 60 Nm cannot make 87.2 hp at 9,500 rpm (65.4 Nm needed)
    kw = {**RD500, "peak_torque_nm": 60.0}
    with_rpm = _curve(**kw, peak_torque_rpm=8500.0)
    without = _curve(**kw)
    assert np.array_equal(with_rpm.torque_nm, without.torque_nm)
    # and so does a torque peak at or above the power peak
    at_peak = _curve(**RD500, peak_torque_rpm=9500.0)
    assert np.array_equal(at_peak.torque_nm, _curve(**RD500).torque_nm)


def test_a_rating_within_rounding_counts_as_consistent():
    # RD350: 37.5 Nm at 7,000 rpm and 38.2 hp at 7,500 rpm (36.3 Nm there)
    assert defaults._RATED_TORQUE_TOLERANCE_2T == 0.98
    kw = {
        "peak_torque_nm": 36.0,  # 0.992 of the 36.3 Nm the power needs
        "tuned_rpm": 7500.0,
        "redline_rpm": 8850.0,
        "idle_rpm": 1500.0,
        "peak_power_hp": 38.2,
        "peak_power_rpm": 7500.0,
        "cylinders": 2,
        "displacement_cc": 347.0,
    }
    c = _curve(**kw, peak_torque_rpm=7000.0)
    assert _at(c, 7000.0) == pytest.approx(36.0, rel=0.005)


def test_the_powervalve_band_is_wider_than_the_piston_port_twins():
    kw = {
        "peak_torque_nm": 39.2,
        "tuned_rpm": 11000.0,
        "redline_rpm": 12000.0,
        "idle_rpm": 1500.0,
        "peak_power_hp": 60.7,
        "peak_power_rpm": 11000.0,
        "cylinders": 2,
        "displacement_cc": 249.0,
    }
    valve = _curve(**kw, powervalve=True)
    plain = _curve(**kw, powervalve=False)
    peak_v = float(np.max(valve.torque_nm))
    peak_p = float(np.max(plain.torque_nm))
    for rpm in (6000.0, 8000.0, 9500.0, 11800.0):
        assert _at(valve, rpm) / peak_v >= _at(plain, rpm) / peak_p - 1e-9, rpm
    # off the pipe the valve engine holds 0.55 of its peak
    assert _at(valve, 6000.0) / peak_v == pytest.approx(0.55, abs=0.01)


def _rs250_as_inmoto_tested_it():
    """The catalog RS250 with InMoto's measured wheel power and weight."""
    (spec,) = [
        s
        for s in ALL_KNOWN_BIKES
        if s.manufacturer == "Aprilia" and s.model_name == "RS250"
    ]
    logging.disable(logging.WARNING)
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            cfg = spec_to_bike_config(spec)
    finally:
        logging.disable(logging.NOTSET)
    # "Potenza massima alla ruota 65,57 CV a 11.100 giri/min."
    bc.scale_to_wheel_power(cfg, 65.57 * 0.98632)
    # "Peso effettivo con 5 kg carburante: 155,3 kg."
    cfg.chassis = dataclasses.replace(
        cfg.chassis,
        dry_mass_kg=155.3
        - 5.0
        - (cfg.chassis.fluid_mass_kg - cfg.chassis.fuel_mass_kg),
        fuel_mass_kg=5.0,
        fluid_mass_kg=cfg.chassis.fluid_mass_kg - cfg.chassis.fuel_mass_kg + 5.0,
    )
    return cfg


def _top_gear_roll_on(cfg, from_kmh: float, distance_m: float):
    """Time and exit speed of a full-throttle top-gear roll-on, no shifting."""
    eng = MotoQuantEngine(cfg)
    gear = cfg.drivetrain.num_gears - 1
    radius = cfg.tires.rear_rolling_radius_m
    m_eff = eng.effective_mass(gear)
    at_wheel = cfg.engine.dyno_curve.is_at_wheel
    v, x, t, dt = from_kmh / 3.6, 0.0, 0.0, 0.005
    while x < distance_m and t < 60.0:
        rpm = float(eng.engine_rpm_from_speed(v, gear, radius))
        torque = eng.engine_torque(rpm, 5.0)
        omega = rpm * 2.0 * np.pi / 60.0
        if not at_wheel and omega > 10.0:
            torque -= eng.parasitic_power_loss(rpm) / omega
        force = (
            eng.wheel_torque(torque, gear) / radius
            - eng.aero_drag(v)
            - eng.rolling_resistance(v, 60.0)
        )
        v += force / m_eff * dt
        x += v * dt
        t += dt
    return t, v * 3.6


def test_the_rs250_repeats_the_roll_on_inmoto_measured():
    # "Ripresa da 50 km/h in 6° marcia 0-400 metri: 17"66 - 118,1 km/h".
    # The band this replaced took 29.7 s and lost speed on the way.
    t, v = _top_gear_roll_on(_rs250_as_inmoto_tested_it(), 50.0, 400.0)
    assert t == pytest.approx(17.66, abs=1.0)
    assert v == pytest.approx(118.1, abs=5.0)


def test_the_rs250_reaches_the_top_speed_inmoto_measured():
    # "Velocità effettiva 209,3 km/h": 12,000 rpm in sixth on this gearing,
    # the redline Cycle World gives (sourced_rev_limits). The old band fell
    # away too fast above the power peak to get there (204.7 km/h).
    from motoquant.engine_select import make_engine

    top = make_engine(_rs250_as_inmoto_tested_it()).run_top_speed()
    kmh = getattr(top, "terminal_velocity_kmh", top)
    assert float(kmh) == pytest.approx(209.3, abs=3.0)


def test_no_two_stroke_curve_is_above_its_claim_at_the_crank():
    assert defaults._CRANK_MODE_RECAL_2T == 1.00
