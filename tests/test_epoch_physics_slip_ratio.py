"""
test_epoch_physics_slip_ratio.py
================================
2026-10 physics epoch, item 4: slip_ratio is continuous at the traction limit.

History: below the limit slip was 0.05·F/F_max (→ 0.05 at the limit), and
the traction-limited branch used to restart at 0 (0.1·excess/F_max), so a
spinning tyre read less slip, and generated less friction heat in the tyre
thermal model, than a gripping one (K5: median slip 0.009 while clipped).

2026-12 physics core: the sub-limit slip follows the tyre's own Magic
Formula rising branch (TireModel.slip_at), which reaches the curve's peak
slip (TireModel.slip_peak, 0.123 for the default B/C/E) exactly at the
limit; the traction-limited branch starts from that same peak. The property
pinned here is unchanged: no drop, no hole, one value at the limit.
"""

from __future__ import annotations

import numpy as np
import pytest

import motoquant
from motoquant.defaults import gsxr1000_k5


def _traction_limited_k5(mu_peak: float):
    """The K5 on rubber that leaves it traction-limited for part of the run.

    Epoch round 2: the stock reference is WHEELIE-limited off the line (the
    composed bike + rider CoG) and not traction-limited above 2nd gear, so the
    continuity property is exercised on a deliberately low-grip twin. The
    legacy 'unknown' profile carries neutral grip knobs (its defaults are a
    back-compat anchor), so mu_peak here is the tyre's actual peak.
    """
    cfg = gsxr1000_k5()
    cfg.category_tag = "unknown"
    cfg.tires.mu_peak = mu_peak
    return motoquant.MotoQuantEngine(cfg).run()


def _crossing_run():
    """A run that is traction-limited AND has samples just below the limit."""
    for mu in (1.10, 1.20, 1.05, 1.15, 1.25):
        r = _traction_limited_k5(mu)
        clipped = r.traction_pct >= 100.0 - 1e-9
        below = (~clipped) & (r.traction_pct > 99.0)
        if clipped.sum() > 500 and below.any():
            return r
    raise AssertionError("no grip level crosses the traction limit both ways")


def _peak_slip() -> float:
    return motoquant.MotoQuantEngine(gsxr1000_k5())._tire.slip_peak


def test_slip_never_drops_when_traction_limited():
    r = _crossing_run()
    peak = _peak_slip()
    assert 0.05 < peak < 0.3
    clipped = r.traction_pct >= 100.0 - 1e-9
    assert clipped.sum() > 500
    assert r.slip[clipped].min() >= peak - 1e-12
    assert r.slip.max() <= 0.3 + 1e-12
    gripping = ~clipped & (r.F_drive > 0)
    assert r.slip[gripping].max() <= peak + 1e-12


def test_slip_is_continuous_across_the_limit():
    """Approaching the limit from either side gives the same slip."""
    r = _crossing_run()
    peak = _peak_slip()
    clipped = r.traction_pct >= 100.0 - 1e-9
    below = (~clipped) & (r.traction_pct > 99.0)
    assert below.any()
    # Just above the limit slip starts at the peak. Just below it the Magic
    # Formula curve is flat-topped, so slip climbs steeply over the last
    # percent of utilisation: at 99 % it is ~0.106, and it reaches the peak
    # itself at 100 % (checked on the closed form, where utilisation can be
    # taken as close to 1 as we like).
    assert 0.0 <= r.slip[clipped].min() - peak < 1e-4
    assert 0.8 * peak < r.slip[below].max() <= peak + 1e-12
    eng = motoquant.MotoQuantEngine(gsxr1000_k5())
    assert eng.tire_slip(1.0) == peak
    assert abs(eng.tire_slip(1.0 - 1e-9) - peak) < 1e-5
    # and the published channel has no zero-slip hole during wheelspin
    assert not np.any(r.slip[clipped] < 0.8 * peak)


def test_sub_limit_slip_rises_monotonically_with_utilisation():
    """More of the tyre's grip in use never means less slip, from zero at no
    load to the peak at the limit; the first few percent follow the linear
    slip stiffness 1 / (B * C)."""
    eng = motoquant.MotoQuantEngine(gsxr1000_k5())
    t = eng.cfg.tires
    us = np.linspace(0.0, 1.0, 2001)
    ks = np.array([eng.tire_slip(float(u)) for u in us])
    assert ks[0] == 0.0
    assert ks[-1] == eng._tire.slip_peak
    assert np.all(np.diff(ks) > 0.0)
    assert ks[20] == pytest.approx(
        us[20] / (t.pacejka_B * t.pacejka_C), rel=1e-3
    )
