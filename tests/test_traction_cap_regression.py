"""
Revert-sensitive pin for the July-13-2026 epoch's largest physics fix:
the **fixed-point traction cap** (`motoquant/physics.py`, the
``for _ in range(2):`` refinement loop inside the ``F_drive > F_max_tire``
branch).

Background
----------
Before the epoch the traction cap was computed in a single pass:

    a_est  = (F_drive - F_aero - F_rr) / m_eff      # UNCLAMPED demand
    N_f, N_r = weight_transfer(a_est, ...)          # ...so N_r is inflated
    F_max  = tire_max_force(N_r, ...)               # ...so the cap is inflated

On a traction-limited step the bike never actually achieves ``a_est`` — the
tire is the binding constraint — so feeding the *demand* acceleration into
weight transfer overstated rear load, which overstated the cap, which
under-penalised every low-grip surface (July-10 review item 2; wet K5 measured
+488 N mean rear load ≈ 46 % of static). The fix converges the
(capped accel → weight transfer → cap) triple with two extra passes.

Why this file exists
--------------------
`tests/test_physics_epoch_2026_07_13.py::TestSurfaceGripOrdering` only asserts
``wet > dry + 0.5`` — an ordering check that passes with **zero, one, two or
three** refinement passes. Deleting the refinement loop entirely leaves it
green. The audit of 2026-07-25 (§3.4) recorded this fix as having no
revert-sensitive test; these are it.

How the pins were calibrated (measured, not guessed)
----------------------------------------------------
The refinement count was varied in a scratch copy of the package (never in
the repo tree) and the wet K5 re-simulated at each setting. Re-measured
2026-12-15 after the clutch-basket referral (the basket counts as
I_b / primary² at the crank, reports/clutch_basket_inertia_2026_12.md); the
earlier numbers are kept below for history:

    passes | wet K5 ET | wet-minus-dry | mean |ΔN_rear| on clipped steps t<1 s
    -------+-----------+---------------+----------------------------------------
       0   | 11.889697 |    1.809935   |  284.5 N   (no refinement at all)
       1   | 12.700532 |    2.620770   |   92.3 N
    >> 2 <<| 12.993881 |    2.914119   |   30.7 N   <- shipped
       3   | 13.088885 |    3.009123   |   10.6 N
       4   | 13.118724 |    3.038962   |    4.1 N

    (2026-12-02 wheel-dyno power: 11.921677 / 12.740624 / 13.034543 /
    13.129042 / 13.158561 s; penalties 1.828 / 2.647 / 2.940 / 3.035 /
    3.064 s; residuals 284.5 / 92.4 / 30.7 / 10.7 / 4.1 N.)

    The wet K5 is traction-limited on 98 % of its steps, so its time barely
    depends on power (13.036 s at 0.90 of the curve, 13.034 s at 1.04,
    measured 2026-12-02). Until
    2026-12-02 it did: the clutch heat was charged at the engine's full
    torque, the wet launch took the clutch to 715 C, and the faded clutch
    passed less torque to a spinning tyre, which made the run 0.05 s
    quicker. The clutch now peaks at 334 C.

    (2026-12-01 physics core, tyre slip and one launch control: 11.935104 /
    12.707014 / 12.984293 / 13.074166 / 13.102488 s; penalties 1.766 / 2.538 /
    2.816 / 2.905 / 2.934 s; residuals 284 / 92.3 / 30.7 / 10.7 / 4.1 N.)

    (2026-11-05 physics: 11.719726 / 12.535033 / 12.836945 / 12.937315 /
    12.969589 s; penalties 1.676 / 2.491 / 2.793 / 2.894 / 2.926 s; residuals
    215 / 70.2 / 23.5 / 8.3 / 3.3 N.)

    (July 13, 2026 physics: 12.791355 / 14.364537 / 14.836859 / 14.953818 /
    14.981497 s; penalties 2.956 / 4.461 / 4.904 / 5.008 s; residuals 527 /
    125 / 30.5 / 7.4 / 1.8 N.)

Every pin below is a two-sided band that admits **only** the shipped two-pass
value. The nearest neighbour to the ET pin is 0.094 s away, so the ±0.01 s
tolerance carries ~9x margin — tight enough that removing, halving or
doubling the refinement fails, loose enough to survive platform float noise
(the repo's own baselines reproduce to 1e-9, so this is generous).

The dry path is re-checked here too. Pre-epoch the fix was not dry-neutral
(dry K5 read 9.9053 at one pass, 9.9460 at three). Since the 2026-10/11 epoch
the dry K5 launch is wheelie-limited rather than traction-limited, and the
dry ET is identical (10.079762 s) at every pass count 0-4 — the wet pins
carry this fix's evidence alone.
"""

from __future__ import annotations

import unittest

import numpy as np

import motoquant
from motoquant.defaults import gsxr1000_k5, hayabusa_gen1, yzfr1_4c8
from motoquant.physics import G

# ── Measured on the shipped two-pass engine ──────────────────────────────
WET_K5_ET_S = 12.993880842191636  # re-measured 2026-12-15 (was 13.0345432710)
WET_K5_ET_TOL_S = 0.01  # nearest neighbouring pass-count is 0.094 s away

DRY_K5_ET_S = 10.079762065635517  # == scripts/check_baselines.py

# wet-minus-dry penalty band: 0/1/3-pass values are 1.810 / 2.621 / 3.009 s
# (2-pass 2.914; 2026-12-15 — on 2026-12-02 1.828 / 2.647 / 3.035 around 2.940
# in the same band; the 2026-12-01 band was 2.72-2.87 around 2.816,
# the 2026-11-05 band 2.70-2.85 around 2.793, the July-13 band 4.70-4.95)
WET_PENALTY_MIN_S = 2.85
WET_PENALTY_MAX_S = 2.99

# mean |weight_transfer(a_recorded) - N_rear_recorded| over traction-limited
# steps in the first second. 0/1/3/4-pass values are 284 / 92 / 10.7 / 4.1 N
# (2-pass 30.7 N; 2026-12-01 — 2026-11-05: 215 / 70 / 8.3 / 3.3 N around
# 23.5 N; July 13: 527 / 125 / 7.4 / 1.8 N).
RESIDUAL_MIN_N = 15.0
RESIDUAL_MAX_N = 60.0

_TRACTION_LIMITED_PCT = 99.999  # traction_pct saturates at 100 when clipped


def _wet_k5():
    cfg = gsxr1000_k5()
    cfg.environment.track_surface = "wet"
    return cfg


class TestTractionCapConverged(unittest.TestCase):
    """Runs the production engine (`MotoQuantEngine.run`) — no re-implementation
    of the cap, no monkeypatching. Every assertion reads the engine's own
    recorded channels."""

    @classmethod
    def setUpClass(cls):
        cls.eng_wet = motoquant.MotoQuantEngine(_wet_k5())
        cls.wet = cls.eng_wet.run(max_time=26.0)
        cls.dry = motoquant.MotoQuantEngine(gsxr1000_k5()).run(max_time=26.0)

    # ── 1. the headline pin ──────────────────────────────────────────────
    def test_wet_k5_et_pinned_to_converged_cap(self):
        """The wet K5 ET admits only the two-pass cap.

        Reverting the refinement loop to a single pass reads 12.7005 s (29x
        the tolerance low); deleting it entirely reads 11.8897 s (110x low);
        a third pass reads 13.0889 s (9.5x high). (Measured 2026-12-15.)"""
        self.assertAlmostEqual(
            self.wet.time_quarter,
            WET_K5_ET_S,
            delta=WET_K5_ET_TOL_S,
            msg=(
                f"wet K5 ET {self.wet.time_quarter:.6f} s is outside the "
                f"converged-cap pin {WET_K5_ET_S:.6f} +/- {WET_K5_ET_TOL_S} — "
                "the fixed-point traction-cap refinement has changed"
            ),
        )

    # ── 2. comparative band: the low-grip penalty ────────────────────────
    def test_wet_penalty_sits_in_the_converged_band(self):
        """Same bike, same everything but ``track_surface``.

        The single-pass cap under-penalised low grip, so the wet-minus-dry
        penalty is only 2.621 s at one pass (1.810 s with no refinement at
        all); two passes cost 2.914 s (2026-12-15 physics; 2026-12-02: 2.647 /
        1.828 / 2.940 s; 2026-12-01: 2.538 /
        1.766 / 2.816 s; 2026-11-05: 2.491 / 1.676 / 2.793 s; July 13: 4.461 /
        2.956 / 4.904 s). This is the band the audit's '46 % of static
        rear load' finding shows up in, expressed as time."""
        penalty = self.wet.time_quarter - self.dry.time_quarter
        self.assertGreater(
            penalty,
            WET_PENALTY_MIN_S,
            f"wet costs only {penalty:.4f} s vs dry — the traction cap is "
            "under-penalising low grip again (single-pass regression)",
        )
        self.assertLess(
            penalty,
            WET_PENALTY_MAX_S,
            f"wet costs {penalty:.4f} s vs dry — more than the converged "
            "two-pass cap produces (refinement depth increased)",
        )

    # ── 3. the mechanism itself, read off the engine's own channels ──────
    def test_recorded_rear_load_is_consistent_with_the_achieved_accel(self):
        """On a traction-limited step the recorded ``N_rear`` must be the one
        weight transfer produces from the acceleration the bike *achieved*,
        not from the unclamped demand.

        This is the fix stated as an invariant: feed the run's own recorded
        acceleration back through the production ``weight_transfer`` and the
        result must land on the recorded rear load. The single-pass code
        leaves a ~92 N gap here and the no-refinement code a ~284 N gap
        (2026-12-02; 2026-11-05: ~70 / ~215 N; July 13: ~125 / ~527 N),
        because their ``N_rear`` belongs to an acceleration the bike never
        reached. Restricted to the first second so fuel burn (8 g/s ≈ 0.08 N)
        cannot contaminate the comparison."""
        r = self.wet
        sel = (r.traction_pct >= _TRACTION_LIMITED_PCT) & (r.t < 1.0)
        self.assertGreater(
            int(sel.sum()), 100, "expected a traction-limited launch on wet asphalt"
        )

        residuals = np.array(
            [
                abs(
                    self.eng_wet.weight_transfer(
                        float(r.a[i]) * G, float(r.v[i]), float(r.t[i])
                    )[1]
                    - float(r.N_rear[i])
                )
                for i in np.where(sel)[0]
            ]
        )
        mean_residual = float(residuals.mean())

        self.assertLess(
            mean_residual,
            RESIDUAL_MAX_N,
            f"mean |N_rear - weight_transfer(a_achieved)| = {mean_residual:.2f} N "
            "— rear load is being computed from the UNCLAMPED demand "
            "acceleration again (the pre-epoch single-pass cap)",
        )
        self.assertGreater(
            mean_residual,
            RESIDUAL_MIN_N,
            f"mean |N_rear - weight_transfer(a_achieved)| = {mean_residual:.2f} N "
            "— tighter than two refinement passes converge to; the refinement "
            "depth has increased, which moves the pinned baselines",
        )

    def test_low_grip_launch_is_actually_traction_limited(self):
        """Guards the premise of the tests above: if the wet launch stopped
        clipping, none of the assertions would be exercising the cap branch
        at all and they could pass vacuously."""
        clipped = float((self.wet.traction_pct >= _TRACTION_LIMITED_PCT).mean())
        self.assertGreater(
            clipped,
            0.5,
            f"only {clipped:.1%} of wet steps are traction-limited — the cap "
            "branch is barely entered, so these pins prove nothing",
        )

    # ── 4. the dry path must not move ────────────────────────────────────
    def test_dry_baselines_bit_identical(self):
        """`scripts/check_baselines.py` mirrored in-suite. The refinement is
        not dry-neutral (one pass reads 9.9032, three reads 9.9460 on the K5),
        so the pinned dry references are part of this fix's evidence — and no
        change here may move them."""
        for factory, target in (
            (gsxr1000_k5, DRY_K5_ET_S),
            (yzfr1_4c8, 10.115493018501953),
            (hayabusa_gen1, 10.083353231672776),
        ):
            et = motoquant.MotoQuantEngine(factory()).run().time_quarter
            self.assertAlmostEqual(
                et,
                target,
                delta=1e-9,
                msg=f"{factory.__name__} drifted: {et!r} vs {target!r}",
            )


if __name__ == "__main__":
    unittest.main()
