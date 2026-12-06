"""The launch clutch heats by the torque it passes.

While the launch clutch slips, the wheelie cap (and on a poor surface the
traction cap) holds the drive force below what the engine offers: the rider
is feeding less through the clutch. Until December 2026 the clutch heat was
still charged at full engine torque. A stock GSX-R 1000 K5 reached 514 C in
one launch, its clutch faded to the 0.3 floor (112 N-m against 121 N-m of
engine torque), and the engine out-pulled it and ran away from the gearbox
input. The clutch then locked 0.3 s later, so the bike spent longer at the
launch margin the MORE power it had: the K5 was quicker to 330 ft at Aamby
Valley, with 6 % less power, than at sea level.

These tests pin:

* more power is never slower to any split;
* the engine holds its launch speed while a stock clutch slips;
* the heat the clutch takes equals the torque passed times the slip speed;
* thin air does not make the K5 quicker to 330 ft.
"""

from __future__ import annotations

import copy

import numpy as np
import pytest

from motoquant.constants import RPM_TO_RADS
from motoquant.defaults import (
    aamby_valley_winter,
    gsxr1000_k5,
    hayabusa_gen1,
    yzfr1_4c8,
)
from motoquant.physics import MotoQuantEngine

REFERENCES = [gsxr1000_k5, yzfr1_4c8, hayabusa_gen1]


def _scaled(factory, scale: float):
    cfg = factory()
    curve = copy.deepcopy(cfg.engine.dyno_curve)
    curve.torque_nm = np.asarray(curve.torque_nm, dtype=float) * scale
    cfg.engine.dyno_curve = curve
    return cfg


def _splits(result) -> tuple[float, ...]:
    return (
        float(result.time_60ft),
        float(result.time_330ft),
        float(result.time_eighth),
        float(result.time_1000ft),
        float(result.time_quarter),
    )


@pytest.mark.parametrize("factory", REFERENCES)
def test_more_power_is_never_slower_to_any_split(factory):
    runs = [
        _splits(MotoQuantEngine(_scaled(factory, s)).run())
        for s in (0.90, 0.94, 0.97, 1.00, 1.03)
    ]
    for weaker, stronger in zip(runs, runs[1:], strict=False):
        for t_weak, t_strong in zip(weaker, stronger, strict=True):
            assert t_strong <= t_weak + 1e-9, (weaker, stronger)


def _slip_steps(result, cfg) -> np.ndarray:
    """Indices of the steps on which the launch clutch is still slipping."""
    i_first = cfg.drivetrain.overall_ratio(0)
    omega_e = np.asarray(result.rpm) * RPM_TO_RADS
    omega_in = np.asarray(result.v) / np.asarray(result.r_eff) * i_first
    slipping = omega_e - omega_in * (1.0 + np.asarray(result.slip)) > 10.0 * RPM_TO_RADS
    # the launch only: up to the first step the input has caught the engine
    stop = int(np.argmin(slipping)) if not slipping.all() else len(slipping)
    return np.arange(stop)


@pytest.mark.parametrize("factory", REFERENCES)
def test_engine_holds_its_launch_speed_while_a_stock_clutch_slips(factory):
    cfg = factory()
    result = MotoQuantEngine(cfg).run()
    idx = _slip_steps(result, cfg)
    assert len(idx) > 500  # a litre bike slips its clutch for seconds
    rpm = np.asarray(result.rpm)[idx]
    assert rpm.max() <= rpm[0] + 1.0, (
        f"engine ran from {rpm[0]:.0f} to {rpm.max():.0f} rpm against a stock clutch"
    )


@pytest.mark.parametrize("factory", REFERENCES)
def test_clutch_heat_is_the_torque_passed_times_the_slip_speed(factory):
    cfg = factory()
    eng = MotoQuantEngine(cfg)
    result = eng.run()
    idx = _slip_steps(result, cfg)
    i_first = cfg.drivetrain.overall_ratio(0)
    r_eff = np.asarray(result.r_eff)[idx]
    passed = np.asarray(result.F_drive)[idx] * r_eff / (i_first * eng.eta_dt)
    omega_e = np.asarray(result.rpm)[idx] * RPM_TO_RADS
    omega_in = np.asarray(result.v)[idx] / r_eff * i_first
    slip_speed = omega_e - omega_in * (1.0 + np.asarray(result.slip)[idx])
    t = np.asarray(result.t)
    dt = np.diff(t)[idx[:-1]]
    heat_j = float(np.sum(passed[:-1] * slip_speed[:-1] * dt))
    rise_c = float(result.T_clutch[idx[-1]] - result.T_clutch[0])
    expected_c = heat_j / cfg.clutch.thermal_mass_jk
    # Rebuilt from sampled channels (one step behind, no chain modifier), so
    # allow a few per cent. Charged at full engine torque the rise is 40 to
    # 60 % larger.
    assert rise_c == pytest.approx(expected_c, rel=0.05)
    offered_j = float(
        np.sum(
            np.array([eng._engine.torque(float(r), 5.0) for r in result.rpm[idx[:-1]]])
            * slip_speed[:-1]
            * dt
        )
    )
    assert offered_j > 1.25 * heat_j


def test_thin_air_does_not_make_the_k5_quicker_to_330_ft():
    sea_level = MotoQuantEngine(gsxr1000_k5()).run()
    cfg = gsxr1000_k5()
    aamby_valley_winter(cfg)
    aamby = MotoQuantEngine(cfg).run()
    assert sea_level.time_330ft <= aamby.time_330ft
    assert 0.05 < aamby.time_quarter - sea_level.time_quarter < 0.25
