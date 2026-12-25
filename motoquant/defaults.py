"""
MotoQuant — Default Bike Configurations
=======================================
Real-world specifications for the three reference platforms.
All data from manufacturer service manuals and published dyno results.
"""

import numpy as np

from .category_profiles import CATEGORY_REFERENCE_LITRE_195P, LITRE_SPORT_MIN_HP
from .models import (
    BOOST_NA,
    CLUTCH_LOCKUP,
    DRIVE_CHAIN,
    FUEL_GASOLINE,
    RIDER_TUCK,
    STAGING_SHALLOW,
    TRACK_NONE,
    TRACK_VHT,
    AeroParams,
    BikeConfig,
    BrakingParams,
    ChassisParams,
    ClutchParams,
    DrivetrainParams,
    DynoCurve,
    EngineParams,
    EnvironmentParams,
    ForcedInductionParams,
    ParasiticParams,
    RiderParams,
    StagingParams,
    SuspensionParams,
    TireParams,
    WheelieParams,
)

# Crank-mode recalibration for synthetic CRANK curves (2026-08-08 epoch).
# See the comment above its application inside _synthetic_torque_curve.
# Module-level so tuning scripts can sweep it.
#
# 2026-10 physics epoch: 4-stroke 1.08 -> 1.00. The 8 % uplift had absorbed
# effects the model did not carry — the magazine 1-ft rollout timing
# convention (now physics.run(rollout_m=constants.ROLLOUT_M)) and launch
# fudges — while inflating the top end: trap speed ran +13.8 km/h high across
# the weighted corpus (+18.4 on sport bikes) and top speed +24 km/h. A
# synthetic curve built from the manufacturer's crank claim now delivers
# exactly that claim (x the small-cc ladder rungs below) at the crank.
_CRANK_MODE_RECAL = 1.00
# 2-strokes carried a calibrated 1.08 until 2026-12-25, a SEPARATE constant
# kept in October 2026 because the corpus-tuned 2T curves degraded at 1.00
# (RZV500R trap -29 -> -62 km/h, NSR250R -16 -> -26.5; accuracy brief
# 2026-10-23). That was the band shape, not the power: with the powervalve
# band set from measured roll-on and top-speed figures and the curve passing
# through the rated torque point (_synthetic_2stroke_torque_curve), every
# measured two-stroke row runs quick and traps high at 1.08 (class bias
# -0.37 s, +10 km/h), and a crank curve above its own claim puts the claim
# itself on the rear wheel. 1.00: a two-stroke curve delivers its rated
# power at the crank, as the four-stroke one does
# (reports/two_stroke_band_2026_12.md).
_CRANK_MODE_RECAL_2T = 1.00
# A two-stroke rating is taken as consistent, and both of its points are put
# on the curve, when the rated torque is at least this share of the torque
# the rated power needs at the power peak (_synthetic_2stroke_torque_curve).
_RATED_TORQUE_TOLERANCE_2T = 0.98

# The small-cc claim-to-truth ladder rungs (see the Apr-27-2026 comment block
# inside _synthetic_torque_curve). Promoted to module constants 2026-08-08 so
# tuning passes sweep them like _CRANK_MODE_RECAL instead of editing literals.
#
# 2026-12-10: LT22 1.13 -> 1.05 and LT30 1.10 -> 1.05, the same uplift as the
# 30-60 hp multis. The higher rungs were set while bikes with no gearing
# document ran a litre-bike primary (importer._SOURCED_PRIMARY_BANDS), which
# made small bikes slow and hid the extra power. With band primaries, the
# measured rows of synthetic-curve bikes under 30 hp (Indonesian Racelogic
# tests and MotoStatz) put the optimum at 1.03-1.06 on both time and trap
# speed (1.13/1.10 ran these bikes 0.35-0.49 s fast and 2.5-7.8 % high on
# trap). Bikes with a measured wheel curve (R15 V3/V4, MT-15) never used it.
_CLAIM_LADDER_LT22 = 1.05  # <22 hp
_CLAIM_LADDER_LT30 = 1.05  # 22-30 hp
_CLAIM_LADDER_LT60_MULTI = 1.05  # 30-60 hp twins/multis (singles stay 1.00)


def _synthetic_torque_curve(
    peak_torque_nm: float,
    peak_rpm: float,
    redline_rpm: float,
    idle_rpm: float = 2000,
    peak_power_hp: float = None,
    peak_power_rpm: float = None,
    points: int = 100,
    cylinders: int = None,
    is_at_wheel: bool = True,
) -> DynoCurve:
    """
    Generate a realistic inline-4 sportbike torque curve.

    The curve is constrained by:
      - Peak torque (Nm) at peak_rpm
      - Peak power (HP) at peak_power_rpm (if provided)
      - Smooth ramp from idle and decay to redline

    Uses an asymmetric bell: gentle Gaussian below peak, shaped falloff
    above peak calibrated so torque at peak_power_rpm produces the rated HP.

    ``is_at_wheel`` semantics (2026-08-08 epoch):
      The curve is built to reproduce the spec's rated figures, which are
      manufacturer CRANK claims — so a synthetic curve is physically a crank
      estimate. The catalog importer passes ``is_at_wheel=False`` so the
      engine applies drivetrain efficiency + parasitic losses on the way to
      the wheel (this is what makes chain/parasitic parts and the
      ``parasitic_mult`` cluster knob live for catalog bikes).
      The three hand-curated reference bikes in THIS file deliberately keep
      the default ``True``: their curves were hand-calibrated end-to-end
      against instrumented runs as effective at-wheel curves, and their
      pinned baselines are the bit-identical drift guard (ADR-0002).
    """
    rpms = np.linspace(idle_rpm, redline_rpm, points)
    torque = np.zeros_like(rpms)

    # Torque required at peak power RPM to match rated HP
    peak_power_rpm_given = peak_power_hp is not None and peak_power_rpm is not None
    if peak_power_rpm_given:
        T_at_peak_power = peak_power_hp * 745.7 / (peak_power_rpm * 2.0 * np.pi / 60.0)
    else:
        # Fallback: assume peak power at 90% of redline, ~85% of peak torque
        peak_power_rpm = redline_rpm * 0.9
        T_at_peak_power = peak_torque_nm * 0.85

    for i, rpm in enumerate(rpms):
        if rpm <= peak_rpm:
            # Below peak torque: Gaussian rise from low RPM
            x = (rpm - peak_rpm) / (peak_rpm - idle_rpm)
            # Gate the Gaussian sigma by peak torque magnitude and power:
            # - Mid-range mid-torque 500-700cc: broader curve (sigma < 1.8)
            # - Modern litre bikes (>= LITRE_SPORT_MIN_HP, the litre-sport
            #   class line): narrower curves (sigma=2.2)
            # - Small/older bikes: standard curve (sigma=1.8)
            if peak_power_hp and peak_power_hp >= LITRE_SPORT_MIN_HP:
                sigma = 2.2  # modern litre superbikes: narrow band
            elif peak_torque_nm < 70.0 and peak_torque_nm >= 50.0:
                sigma = 1.40  # mid-range 500-700cc naked: very flat torque
            elif peak_power_hp and peak_power_hp < 60.0 and peak_torque_nm < 50.0:
                # Apr 27, 2026: small-cc 4T entry / commuter (R15, NS200, Apache RTR,
                # FZ-25, Pulsar 220, Hornet, Karizma, Duke 250, Ninja 300/400, MT-03,
                # CB350RS class). Modern small singles + parallel-twins have flatter
                # torque curves than the 1.8 default assumes — real R15 V4 dyno shows
                # >85% of peak from 5500-9500 rpm, sim's sigma=1.8 collapsed it to
                # ~70%. This was the dominant lever in the +1.84 s small-cc cluster
                # bias documented in CLAUDE.md April 24 PM.
                sigma = 1.20  # broad band for small-cc entry singles + twins
            else:
                sigma = 1.8  # default for everything else
            T = peak_torque_nm * np.exp(-sigma * x**2)
            # Low-RPM ramp: torque builds progressively from idle
            if rpm < peak_rpm * 0.6:
                ramp = max(0.25, (rpm - idle_rpm) / max(1.0, peak_rpm * 0.6 - idle_rpm))
                T *= ramp
        else:
            # Above peak torque: smooth interpolation between peak and redline
            # At peak_rpm: T = peak_torque_nm
            # At peak_power_rpm: T = T_at_peak_power (constrained by rated power)
            # At redline: T drops (gated by peak torque)
            if rpm <= peak_power_rpm:
                # Interpolate peak_torque → T_at_peak_power (gentle decline)
                frac_pp = (rpm - peak_rpm) / max(1.0, peak_power_rpm - peak_rpm)
                T = peak_torque_nm + (T_at_peak_power - peak_torque_nm) * frac_pp
            else:
                # Beyond peak power RPM: steeper decline toward redline
                frac_rl = (rpm - peak_power_rpm) / max(
                    1.0, redline_rpm - peak_power_rpm
                )
                # Modern litre bikes (>= LITRE_SPORT_MIN_HP) have steeper high-RPM decay (0.48);
                # mid-range mid-torque 500-700cc 4-cyl have PLATEAU-LIKE falloff (0.88) to maintain shifts;
                # mid-range 2-cyl: moderate falloff (0.58);
                # older/smaller bikes have gentler falloff (0.55)
                # April 22, 2026 fix: CB650R and similar 4-cyl 500-800cc bikes have flat real-world
                # torque curves per dyno testing. CB650R dyno shows 87.5% of peak at 4000 rpm, staying
                # >75% all the way to redline. Using 0.88 creates a plateau-like curve that enables
                # gear shifts at 11000+ rpm instead of forcing them at redline.
                if peak_power_hp and peak_power_hp >= LITRE_SPORT_MIN_HP:
                    T_at_redline_factor = 0.48  # modern litre: steep decay
                elif peak_torque_nm < 70.0 and peak_torque_nm >= 50.0:
                    T_at_redline_factor = 0.88  # mid-range 4-cyl 500-800cc: plateau-like (was 0.58→0.72→0.82)
                elif peak_power_hp and peak_power_hp < 60.0 and peak_torque_nm < 50.0:
                    # Apr 27, 2026: small-cc 4T entry — modern singles + parallel
                    # twins hold torque well above peak power RPM (R15 stays
                    # >12 Nm at 11500 rpm vs ~10 Nm in old curve). Widen falloff
                    # 0.55 → 0.75 to better match real-world dyno tail.
                    T_at_redline_factor = 0.75
                else:
                    T_at_redline_factor = 0.55  # default: gentle falloff
                T_at_redline = T_at_peak_power * T_at_redline_factor
                T = T_at_peak_power + (T_at_redline - T_at_peak_power) * frac_rl**1.5
            T = max(0.0, T)
        torque[i] = T

    # 2026-10 epoch: rated-power cap. The post-peak-power falloff starts with
    # zero slope (frac_rl**1.5), so power kept RISING past peak_power_rpm on
    # 405 of 485 catalog synthetic curves — by 16 % on the 33 bikes in the
    # 50-70 Nm plateau band (MT-07 74 hp rated -> 92.8 hp at redline;
    # Interceptor 650 47.2 -> 62.2), 3-5 % on ~200 more (audit 2026-10-23).
    # The rated figure is by definition the curve's maximum: clamp
    # T(rpm) <= P_rated / omega everywhere (same expression as
    # T_at_peak_power, so the clamp is exact at peak_power_rpm). Applied
    # BEFORE the ladder / recal multipliers, so the final curve never exceeds
    # rated_power x ladder x recal. Only when a rated power is given.
    if peak_power_hp is not None and peak_power_rpm_given:
        P_cap_T = peak_power_hp * 745.7 / (rpms * 2.0 * np.pi / 60.0)
        torque = np.minimum(torque, P_cap_T)

    torque = np.clip(torque, 0.0, peak_torque_nm * 1.05)

    # Apr 27, 2026: small-cc 4T calibration factor.
    # Stock OEM-claimed power figures for small Indian/SE-Asia commuters
    # (R15 18 hp, Pulsar 24 hp, Apache RTR 200 20 hp, FZ-25 21 hp, CB350RS
    # 21 hp class) are "marketing" peaks. Independent dyno tests by Indian
    # Autos Mag and motorcycle.com show typical small-cc bikes produce
    # 8-12% MORE measurable wheel power than the spec sheet because:
    #  (a) OEMs round DOWN for emissions homologation
    #  (b) real fuel maps run slightly richer than EPA test conditions
    #  (c) drag-strip benchmarks use motivated runs with skilled riders
    # The simulator was treating the conservative claim as the actual cap,
    # systematically slow on this cluster by 1.8-2.5 s. Calibration factor
    # of 1.10 (low-power) and 1.05 (mid-power) was empirically derived from
    # the 5-bike entry-150-200 cluster vs published Indian benchmarks.
    # Reference baselines K5 (180 hp) / R1 / Hayabusa are unaffected because
    # they're hand-built in defaults.py with measured curves, not synthesized.
    if peak_power_hp is not None:
        if peak_power_hp < 22.0:
            # Very low power (R15 18 hp, FZ25 21 hp, RTR 200 20 hp, CB350RS 21 hp,
            # Pulsar N250 24 hp class). These bikes' published power figures are
            # the most conservative — Indian Autos Mag wheel-dyno on R15 V4
            # measured 17.4 hp WHEEL vs 18.4 hp claimed crank. The bike makes
            # ~95 % of crank claim at the wheel, but the synthetic curve was
            # treating the crank claim as 100 % wheel power AND in-curve shape
            # was peaky. Calibration factor of 1.13 reconciles to drag-strip
            # benchmarks within ~0.5 s.
            # 2026-08-08 sweep note: under crank semantics this rung is
            # nearly INERT for ET (rung 1.13 -> 0.96 moved the entry-150-200
            # bias only -0.37 -> -0.33 — these bikes are launch-limited in
            # the sim), so the July-17 honest-data recentering was done on
            # the cluster's launch knob (category_profiles.py entry_150_200
            # max_engine_decel_rads2 900 -> 150), and 1.13 keeps its
            # original documented meaning.
            torque *= _CLAIM_LADDER_LT22
        elif peak_power_hp < 30.0:
            torque *= _CLAIM_LADDER_LT30
        elif peak_power_hp < 60.0:
            # July 6, 2026 (full-corpus recalibration): the flat 1.05 was
            # derived on a mixed singles+twins population. The 246-row
            # weighted residual table split by cylinder count showed the
            # 30-60 hp SINGLES (Duke/RC 390, Apache 310, Speed 400, G310)
            # simming FAST (w_bias -0.33) while same-band TWINS (Ninja 400,
            # R3, MT-03) simmed slow (+0.20) — a single multiplier cannot
            # serve both. Physically, big singles breathe worse at the top
            # end than twins (one large valve pair, more reciprocating mass
            # per cylinder), so the "OEMs understate power" uplift is
            # smaller for them. Singles keep 1.00 (spec-honest); twins and
            # multis retain the empirically-derived 1.05.
            if cylinders != 1:
                torque *= _CLAIM_LADDER_LT60_MULTI

    # 2026-08-08 epoch: crank-mode recalibration, applied to EVERY synthetic
    # crank curve (the catalog path) UNDER the class ladder above. When the
    # curve is honestly declared a crank estimate, drivetrain efficiency
    # (~0.926-0.946 chain, ~0.83 shaft) + parasitics are subtracted on the
    # way to the wheel — physically right, but it re-based every synthetic
    # bike's wheel power ~8 % below the level the class ladder was calibrated
    # to deliver against the 277-match corpus. This factor (~1/eta_chain,
    # corpus-tuned: {1.00..1.08} swept, 1.08 optimal, overall w|d|
    # 0.3332→0.2960 with every >=60 hp cluster bias inside ±0.065) restores
    # that calibrated level, so the ladder rungs KEEP their documented
    # meanings and per-cluster honesty moves stay deliberate knob/rung
    # decisions. What stays structurally honest regardless: chain/parasitic
    # parts are live, per-bike eta differences are real (a shaft bike now
    # pays ~8 % more loss than a chain bike instead of zero), and
    # parasitic_mult reaches the whole catalog. 2026-10 epoch: staging
    # rollout is now wired, and this was re-tuned DOWN to 1.00 in the same
    # pass (see _CRANK_MODE_RECAL).
    # References are untouched by construction: they build at-wheel curves,
    # so this branch cannot reach them.
    if not is_at_wheel:
        torque *= _CRANK_MODE_RECAL

    return DynoCurve(rpm=rpms, torque_nm=torque, is_at_wheel=is_at_wheel)


def _synthetic_2stroke_torque_curve(
    peak_torque_nm: float,
    tuned_rpm: float,
    redline_rpm: float,
    idle_rpm: float = 2000,
    powervalve: bool = False,
    peak_power_hp: float | None = None,
    peak_power_rpm: float | None = None,
    cylinders: int = 1,
    displacement_cc: float | None = None,
    points: int = 100,
    is_at_wheel: bool = True,
    peak_torque_rpm: float | None = None,
) -> DynoCurve:
    """
    Generate a 2-stroke expansion-chamber torque curve.

    Characteristics:
      • Strong narrow peak centred on tuned_rpm (where the expansion
        chamber's pressure wave returns in phase with the exhaust port
        closing).
      • Below tuned_rpm: bike "has no pipe" — much flatter, ~15–25 % of peak.
      • Above tuned_rpm: sharp drop as the resonance goes out of phase.
      • Powervalve (YPVS / RC Valve / HPP / ATAC) widens the band on both
        sides, giving the bike much more usable RPM range and a less
        "hit-in-the-arse" character.
      • Multi-cylinder piston-port (vintage triples like Suzuki GT750,
        Kawasaki 750 H2 Mach IV) have overlapping firing pulses and
        individual-per-cylinder pipes that significantly smooth the
        resonance, yielding a much wider, more 4-stroke-like curve than
        a single with one big pipe.

    When peak_power_hp + peak_power_rpm are provided we enforce that
    T(peak_power_rpm) produces exactly the rated HP — same constraint the
    4-stroke helper uses — so synthetic curves match published dyno sheets.

    When ``peak_torque_rpm`` is given as well, lies below the power peak and
    the rated torque is at least the torque the rated power needs there, the
    curve passes through BOTH rated points (2026-12-25): the rated torque at
    its rpm, a straight line to the torque of the rated power at the power
    peak, the low-side band below the torque peak and the high-side band
    above the power peak, and never more than the rated power below the
    power peak ("at least" allows the 2 % of
    ``_RATED_TORQUE_TOLERANCE_2T``). Until then
    the band was centred on the power peak alone and the rated torque point
    was not used: the RD500LC curve held 58 % of Yamaha's 67 Nm at its own
    8,500 rpm. A rating whose torque is below what its own power needs is
    inconsistent, and keeps the single band
    (reports/two_stroke_band_2026_12.md).
    """
    rpms = np.linspace(idle_rpm, redline_rpm, points)
    torque = np.zeros_like(rpms)

    # Widths as fractions of tuned_rpm.  Calibrated April 21, 2026 to narrow
    # the expansion band: published dyno sheets for RD350 (37 Nm @ 7500), RGV250
    # (42 Nm @ 10500), RS125 (22 Nm @ 11000), NSR250 (38 Nm @ 9500), KTM 300 EXC
    # (44 Nm @ 8000) show much sharper peaks than April 20 band widths. Updated
    # April 21 to match real dyno traces more accurately.
    # April 22, 2026: added vintage multi-cylinder branch for triples (GT750,
    # H2 Mach IV) — three-cylinder piston-port 2T with individual pipes have
    # ~120° overlap that smooths the pressure-wave resonance into a much
    # wider curve than a single-cylinder race 2T. Published GT750 dyno sheets
    # show ~50 % of peak from 3 500 rpm and >75 % from 4 500 rpm — nothing
    # like a YZ125's hit-in-the-arse pipe.
    if powervalve:
        # 2026-12-25: 0.18 / 0.12 / 0.20 -> 0.30 / 0.20 / 0.55. The old
        # powervalve band was narrower and lower off the pipe than the
        # piston-port twin's below, the opposite of what an exhaust valve
        # does, and it failed every measurement InMoto printed for its
        # Aprilia RS250 test bike (65,57 CV at the wheel, 155,3 kg): the
        # roll-on from 50 km/h in sixth over 400 m took 29.7 s and LOST
        # speed in the sim (17,66 s to 118,1 km/h measured), and the bike
        # could not reach its measured 209,3 km/h, which is 12,000 rpm in
        # sixth. Off-pipe level 0.55 gives 17.9 s / 119 km/h; the high side
        # 0.20 gives 209.8 km/h (RGV250, same engine: 204.7 against 205,4).
        # The low side takes the piston-port twin's 0.30: the curve comes
        # down to the off-pipe level at about 8,700 rpm on that engine,
        # between Cycle World 2/95 ("Above 9000 rpm, the motor is responsive
        # and very lively. Drop to 8000 rpm and the resultant waiting period
        # seems never-ending") and InMoto 8/91 on the RGV ("entrati in
        # coppia verso i 7500-8000 giri"). No quarter-mile or 400 m time
        # was used (reports/two_stroke_band_2026_12.md).
        band_lo = 0.30
        band_hi = 0.20
        baseline = 0.55
    elif cylinders >= 3:
        # Vintage multi-cylinder piston-port triple (GT750, H2 Mach IV):
        # overlapping pipes smooth the resonance, so the curve is much
        # wider and looks more like a 4-stroke. Without this branch the
        # sim delivers 9 Nm flat from 3 000-5 000 rpm on these bikes, which
        # makes them unable to complete the quarter in 26 s.
        band_lo = 0.55  # very wide below-peak shoulder
        band_hi = 0.30  # moderate above-peak fall
        baseline = 0.50  # strong off-pipe, multi-cyl smoothing
    elif cylinders == 2:
        # Two-cylinder piston-port (RD350, RD400, RGV250 non-RAVE, NSR250
        # non-RC-valve, H1 Mach III, etc.). TWO independent expansion
        # chambers fired 180° apart produce noticeably better cycle-to-
        # cycle smoothing than a single-cyl race pipe — published dyno
        # sheets (Cycle World RD350 test 1973, Yamaha service manual)
        # show ~35–45 % of peak across the 3 500–6 000 rpm range and
        # ~40 % at 2 500 rpm, not the 12 % baseline the single-pipe
        # branch delivers. Keeps the sharp hit AT tuned_rpm (resonance
        # is still per-pipe) but stops the "engine barely runs below
        # powerband" bug that made RD350/RD400 sim at 22 s ET.
        band_lo = 0.30
        band_hi = 0.15
        baseline = 0.25
    elif (
        cylinders == 1
        and not powervalve
        and displacement_cc is not None
        and displacement_cc < 200.0
    ):
        # Apr-24-PM kaizen: small commuter / cub piston-port singles
        # (RX100 98 cc, RX135 132 cc, RXZ135 133 cc, AX100, XL125 class).
        # Mild OEM pipe -- NOT a race expansion chamber. Real RX100 dyno
        # shows ~70 % of peak at 5 000 rpm, ~50 % at 8 500 rpm. Without
        # this branch the race-single widths (0.12/0.08/0.12) collapsed
        # torque to baseline outside a narrow 7-8 krpm window, so these
        # bikes never reached top-of-gear-1 speed (DNF at 26 s).
        band_lo = 0.35  # wide below-peak shoulder (mild pipe)
        band_hi = 0.25  # gentle above-peak fall
        baseline = 0.35  # strong off-pipe torque (street-tuned)
    else:
        band_lo = 0.25  # was 0.12 (too peaky); now like Yezdi commuter band
        band_hi = 0.15  # was 0.08
        baseline = (
            0.25  # was 0.12 — widen to deliver usable torque in drag-run RPM range
        )

    # Required torque at peak_power_rpm to match rated HP (when given)
    required_pp_T = None
    if peak_power_hp is not None and peak_power_rpm is not None:
        required_pp_T = peak_power_hp * 745.7 / (peak_power_rpm * 2.0 * np.pi / 60.0)

    # Both rated points on the curve (see the docstring): only where the
    # rating is consistent, i.e. the torque peak sits below the power peak
    # and is at least the torque the rated power needs at its own rpm
    # (within the 2 % that rounded ratings in mixed units leave: the RD350's
    # 37.5 Nm and 39 PS, the CR500R's 66 Nm and 65 hp).
    two_point = (
        required_pp_T is not None
        and peak_power_rpm is not None
        and peak_torque_rpm is not None
        and 0.0 < peak_torque_rpm < peak_power_rpm
        and peak_torque_nm >= _RATED_TORQUE_TOLERANCE_2T * required_pp_T
    )

    for i, rpm in enumerate(rpms):
        if two_point:
            if rpm < peak_torque_rpm:
                x = (peak_torque_rpm - rpm) / max(1.0, tuned_rpm * band_lo)
                level = peak_torque_nm * max(baseline, np.exp(-1.5 * x * x))
            elif rpm <= peak_power_rpm:
                share = (rpm - peak_torque_rpm) / (peak_power_rpm - peak_torque_rpm)
                level = peak_torque_nm + (required_pp_T - peak_torque_nm) * share
            else:
                x = (rpm - peak_power_rpm) / max(1.0, tuned_rpm * band_hi)
                level = required_pp_T * max(baseline, np.exp(-1.5 * x * x))
            if rpm <= peak_power_rpm:
                # Never more power than the rating on the way up. A rating
                # whose torque peak alone is worth more than its power (the
                # Yezdi 250 Classic: 20 Nm at 4,750 rpm is 13.3 hp against
                # 13 hp rated) keeps its power.
                level = min(level, required_pp_T * peak_power_rpm / rpm)
        else:
            if rpm <= tuned_rpm:
                x = (tuned_rpm - rpm) / max(1.0, tuned_rpm * band_lo)
            else:
                x = (rpm - tuned_rpm) / max(1.0, tuned_rpm * band_hi)
            level = peak_torque_nm * max(baseline, np.exp(-1.5 * x * x))
        # Smooth low-rev ramp (below 40 % of tuned, 2T engines aren't running
        # usefully — simulate a soft stumble)
        if rpm < tuned_rpm * 0.40:
            ramp = max(0.0, (rpm - idle_rpm) / max(1.0, tuned_rpm * 0.40 - idle_rpm))
            level *= ramp
        torque[i] = level

    if not two_point:
        # Scale so that T(peak_power_rpm) delivers the rated HP (if provided)
        if required_pp_T is not None and peak_power_rpm is not None:
            T_at_pp = float(np.interp(peak_power_rpm, rpms, torque))
            if T_at_pp > 1.0:
                scale = required_pp_T / T_at_pp
                # Guard runaway: cap scale in ±40 % (prevents weird specs from
                # blowing up the curve)
                scale = max(0.70, min(1.40, scale))
                torque = torque * scale

        torque = np.clip(torque, 0.0, peak_torque_nm * 1.10)

    # 2026-12-15: the Apr-27 calibration that multiplied this curve by 1.10
    # (under 50 hp) or 1.07 (50-80 hp) is gone. It was set when mid-cc 2Ts ran
    # 2-3.5 s slow, and it paid for the band shape with peak power: with it
    # the RD350 made 43 hp at the wheel from a 39 hp crank claim and trapped
    # 156 km/h against Cycle World's 144.6. Without it the measured two-stroke
    # rows trap 5.8 km/h off instead of 8.6 (time error 0.308 s instead of
    # 0.290, the RD400 and NS400R now slow with their traps matched), and
    # Cycle World's 1978 RD350 test, which nothing was fitted to, is 0.20 s
    # off instead of 0.63 (reports/two_stroke_power_2026_12.md).

    # 2026-08-08 epoch: same crank-mode recalibration as the 4T builder.
    # 2026-10 epoch: the 2T value became its own constant
    # (_CRANK_MODE_RECAL_2T) when the 4T recal dropped to 1.00; it followed
    # on 2026-12-25 (see the constant).
    if not is_at_wheel:
        torque *= _CRANK_MODE_RECAL_2T

    return DynoCurve(rpm=rpms, torque_nm=torque, is_at_wheel=is_at_wheel)


def gsxr1000_k5() -> BikeConfig:
    """
    Suzuki GSX-R 1000 K5/K6 (2005-2006)
    Published quarter-mile: 9.79 s @ 148.4 mph (238.8 km/h), Sport Rider 5/05
    """
    # Realistic torque curve for the K5 (measured ~160 HP at wheel)
    dyno = _synthetic_torque_curve(
        peak_torque_nm=115.0,  # ~115 Nm at wheel
        peak_rpm=9500,
        redline_rpm=13000,
        idle_rpm=1200,
        peak_power_hp=160.0,  # 160 HP at wheel
        peak_power_rpm=11500,
    )

    return BikeConfig(
        name="Suzuki GSX-R 1000 K5/K6",
        category_tag=CATEGORY_REFERENCE_LITRE_195P,
        chassis=ChassisParams(
            dry_mass_kg=166.0,  # Dry weight
            rider_mass_kg=75.0,
            fluid_mass_kg=17.0,  # Full fuel + fluids
            fuel_mass_kg=18.0,  # 17.5L tank
            wheelbase_mm=1405.0,
            cog_height_mm=540.0,  # Estimated bike+rider
            front_weight_pct=0.52,
            rake_deg=23.4,
            trail_mm=97.0,
            seat_height_mm=810.0,
        ),
        engine=EngineParams(
            dyno_curve=dyno,
            peak_power_hp=160.0,  # At wheel (chassis dyno)
            peak_torque_nm=115.0,  # At wheel
            peak_power_rpm=11500,
            peak_torque_rpm=9500,
            redline_rpm=13000,
            launch_rpm=8000,
            idle_rpm=1200,
            displacement_cc=999,
            bore_mm=73.4,
            stroke_mm=59.0,
            compression_ratio=12.5,
            engine_inertia_kgm2=0.04,
            crank_rotation_cw=True,
            counter_rotating=False,
            fuel_type=FUEL_GASOLINE,
            afr_wot=12.5,
            coolant_temp_c=85.0,
            motoring_torque_nm=40.0,
            cylinder_count=4,
            cylinder_config="I4",
        ),
        forced_induction=ForcedInductionParams(boost_type=BOOST_NA),
        drivetrain=DrivetrainParams(
            primary_ratio=1.553,  # 73/47
            gear_ratios=[2.562, 1.947, 1.565, 1.350, 1.208, 1.064],
            final_drive_ratio=2.471,  # 42/17
            front_sprocket=17,
            rear_sprocket=42,
            chain_pitch_mm=15.875,  # 530 chain
            chain_pitch="530",
            chain_links=110,
            chain_slack_mm=25.0,
            drive_type=DRIVE_CHAIN,
            primary_efficiency=0.99,
            trans_efficiency_per_mesh=0.985,
            chain_efficiency=0.97,
            clutch_type=CLUTCH_LOCKUP,
            clutch_engage_rpm=6000,
            air_shifter=False,
            shift_cut_type="ignition",
            shift_cut_duration_ms=65,
            total_shift_time_ms=120,
        ),
        clutch=ClutchParams(
            clutch_type=CLUTCH_LOCKUP,
            plate_count=8,
            plate_od_mm=120,
            plate_id_mm=85,
            mu_static=0.38,
            spring_preload_n=1200,
            engage_rpm=6000,
            basket_inertia_kgm2=0.01,
            thermal_mass_jk=500,
            fade_temp_c=250,
            slipper_ratio=0.0,  # No slipper on K5
        ),
        tires=TireParams(
            rear_model="Stock Bridgestone BT014R",
            rear_size="190/50-17",
            rear_rolling_radius_m=0.302,
            rear_pressure_psi=28.0,
            rear_mass_kg=6.0,
            rear_inertia_kgm2=0.55,
            front_size="120/70-17",
            front_rolling_radius_m=0.305,
            front_pressure_psi=33.0,
            front_mass_kg=4.0,
            front_inertia_kgm2=0.35,
            mu_peak=1.40,  # Sport radial on prepped surface
            mu_slide=1.05,
            load_sensitivity_k=0.00003,  # Low for modern radial sport compound
            pacejka_B=10.0,
            pacejka_C=1.65,
            pacejka_D=1.4,
            pacejka_E=-0.5,
            optimal_temp_c=65.0,
            reversion_temp_c=105.0,
            growth_coeff=2e-9,
            crr_base=0.012,
            crr_speed_coeff=5e-6,
            burnout_end_temp_c=80.0,  # Proper burnout heats tire significantly
            time_burnout_to_launch_s=8.0,  # Quick staging after burnout
            track_prep_type=TRACK_VHT,  # Prepped drag strip surface
        ),
        aero=AeroParams(
            cd=0.70,
            frontal_area_m2=0.45,
            cl=0.08,
            rider_position=RIDER_TUCK,
            belly_pan=False,
            ram_air_efficiency=0.6,
            ram_air_area_cm2=20.0,
        ),
        suspension=SuspensionParams(
            front_spring_rate_nmm=10.0,
            rear_spring_rate_nmm=85.0,
            swingarm_length_mm=590.0,
            swingarm_extension_mm=0.0,
            anti_squat_pct=85.0,
            static_sag_mm=30.0,
        ),
        braking=BrakingParams(
            front_disc_dia_mm=310.0,
            front_caliper_pistons=4,
            rear_disc_dia_mm=220.0,
            abs_equipped=False,  # No ABS on K5
        ),
        wheelie=WheelieParams(wheelie_bar=False),
        rider=RiderParams(
            mass_kg=75.0,
            height_cm=175,
            launch_forward_shift_mm=80,
            tuck_transition_time_s=2.0,
        ),
        parasitic=ParasiticParams(alternator_present=True),
        staging=StagingParams(
            staging_type=STAGING_SHALLOW,
            launch_rpm=8000,
            two_step=False,
        ),
        environment=EnvironmentParams(
            venue_name="Sea Level Reference",
            altitude_m=0,
            ambient_temp_c=25.0,
            relative_humidity_pct=50.0,
            barometric_pressure_hpa=1013.25,
            track_temp_c=30.0,
        ),
    )


def yzfr1_4c8() -> BikeConfig:
    """
    Yamaha YZF-R1 4C8 (2007-2008) — Crossplane crank
    Published quarter-mile: 9.86 s @ 147.0 mph (236.6 km/h), Sport Rider 3/07
    """
    dyno = _synthetic_torque_curve(
        peak_torque_nm=110.0,
        peak_rpm=9000,
        redline_rpm=12500,
        idle_rpm=1100,
        peak_power_hp=155.0,  # 155 HP at wheel
        peak_power_rpm=11000,
    )

    return BikeConfig(
        name="Yamaha YZF-R1 4C8",
        category_tag=CATEGORY_REFERENCE_LITRE_195P,
        chassis=ChassisParams(
            dry_mass_kg=177.0,
            rider_mass_kg=75.0,
            fluid_mass_kg=17.0,
            fuel_mass_kg=18.0,
            wheelbase_mm=1415.0,
            cog_height_mm=545.0,
            front_weight_pct=0.53,
            rake_deg=24.0,
            trail_mm=102.0,
            seat_height_mm=835.0,
        ),
        engine=EngineParams(
            dyno_curve=dyno,
            peak_power_hp=155.0,
            peak_torque_nm=110.0,
            peak_power_rpm=11500,
            peak_torque_rpm=9000,
            redline_rpm=12500,
            launch_rpm=7500,
            idle_rpm=1100,
            displacement_cc=998,
            bore_mm=77.0,
            stroke_mm=53.6,
            compression_ratio=12.7,
            engine_inertia_kgm2=0.04,
            crank_rotation_cw=True,
            counter_rotating=True,  # Crossplane crank!
            fuel_type=FUEL_GASOLINE,
            afr_wot=12.5,
            motoring_torque_nm=38.0,
            cylinder_count=4,
            cylinder_config="I4",
        ),
        forced_induction=ForcedInductionParams(boost_type=BOOST_NA),
        drivetrain=DrivetrainParams(
            primary_ratio=1.512,  # 65/43
            gear_ratios=[2.533, 2.063, 1.762, 1.522, 1.348, 1.208],
            final_drive_ratio=2.529,  # 43/17
            front_sprocket=17,
            rear_sprocket=43,
            chain_pitch_mm=15.875,
            chain_pitch="530",
            chain_links=114,
            chain_slack_mm=28.0,
            drive_type=DRIVE_CHAIN,
            primary_efficiency=0.99,
            trans_efficiency_per_mesh=0.985,
            chain_efficiency=0.97,
            clutch_type=CLUTCH_LOCKUP,
            clutch_engage_rpm=5500,
            shift_cut_type="ignition",
            total_shift_time_ms=130,
        ),
        clutch=ClutchParams(
            clutch_type=CLUTCH_LOCKUP,
            plate_count=9,
            plate_od_mm=125,
            plate_id_mm=88,
            mu_static=0.38,
            spring_preload_n=1100,
            engage_rpm=5500,
            basket_inertia_kgm2=0.012,
            thermal_mass_jk=550,
            fade_temp_c=250,
            slipper_ratio=0.4,  # Has slipper clutch
        ),
        tires=TireParams(
            rear_model="Stock Dunlop Sportmax",
            rear_size="190/50-17",
            rear_rolling_radius_m=0.302,
            rear_pressure_psi=28.0,
            rear_mass_kg=6.0,
            rear_inertia_kgm2=0.55,
            mu_peak=1.40,
            load_sensitivity_k=0.00003,
            crr_base=0.012,
            growth_coeff=2e-9,
            burnout_end_temp_c=80.0,
            time_burnout_to_launch_s=8.0,
            track_prep_type=TRACK_VHT,
        ),
        aero=AeroParams(
            cd=0.72,
            frontal_area_m2=0.44,
            cl=0.08,
            rider_position=RIDER_TUCK,
            ram_air_efficiency=0.65,
            ram_air_area_cm2=25.0,
        ),
        wheelie=WheelieParams(wheelie_bar=False),
        rider=RiderParams(mass_kg=75.0, launch_forward_shift_mm=80),
        staging=StagingParams(launch_rpm=7500, two_step=False),
        environment=EnvironmentParams(
            venue_name="Sea Level Reference",
            altitude_m=0,
            ambient_temp_c=25.0,
            relative_humidity_pct=50.0,
        ),
    )


def hayabusa_gen1() -> BikeConfig:
    """
    Suzuki Hayabusa GSX1300R Gen1 (1999-2007)
    Published quarter-mile: 9.86 s @ 145.80 mph (234.6 km/h), Cycle World 6/99
    Heavier but more powerful, geared for top speed.
    """
    dyno = _synthetic_torque_curve(
        peak_torque_nm=130.0,  # More torque than the 1000s
        peak_rpm=8500,
        redline_rpm=11000,
        idle_rpm=1100,
        peak_power_hp=170.0,  # 170 HP at wheel (Gen1 with ram air)
        peak_power_rpm=10000,
    )

    return BikeConfig(
        name="Suzuki Hayabusa GSX1300R Gen1",
        category_tag=CATEGORY_REFERENCE_LITRE_195P,
        chassis=ChassisParams(
            dry_mass_kg=215.0,  # Heavier than litre bikes
            rider_mass_kg=75.0,
            fluid_mass_kg=22.0,  # Bigger tank
            fuel_mass_kg=21.0,
            wheelbase_mm=1485.0,  # Longer wheelbase
            cog_height_mm=530.0,  # Lower CoG (touring geometry)
            front_weight_pct=0.51,
            rake_deg=25.0,
            trail_mm=107.0,
            seat_height_mm=805.0,
        ),
        engine=EngineParams(
            dyno_curve=dyno,
            peak_power_hp=170.0,  # Stock at wheel
            peak_torque_nm=130.0,
            peak_power_rpm=10000,
            peak_torque_rpm=8500,
            redline_rpm=11000,
            launch_rpm=7000,
            idle_rpm=1100,
            displacement_cc=1299,
            bore_mm=81.0,
            stroke_mm=63.0,
            compression_ratio=11.0,
            engine_inertia_kgm2=0.055,  # Bigger engine
            crank_rotation_cw=True,
            counter_rotating=False,
            fuel_type=FUEL_GASOLINE,
            afr_wot=12.5,
            motoring_torque_nm=50.0,  # More engine braking
            cylinder_count=4,
            cylinder_config="I4",
        ),
        forced_induction=ForcedInductionParams(boost_type=BOOST_NA),
        drivetrain=DrivetrainParams(
            primary_ratio=1.596,  # 83/52 (actually varies by source)
            gear_ratios=[2.615, 1.937, 1.526, 1.285, 1.136, 1.043],
            final_drive_ratio=2.353,  # 40/17
            front_sprocket=17,
            rear_sprocket=40,
            chain_pitch_mm=15.875,  # 530 chain
            chain_pitch="530",
            chain_links=114,
            chain_slack_mm=30.0,
            drive_type=DRIVE_CHAIN,
            primary_efficiency=0.99,
            trans_efficiency_per_mesh=0.985,
            chain_efficiency=0.97,
            clutch_type=CLUTCH_LOCKUP,
            clutch_engage_rpm=5500,
            total_shift_time_ms=140,
        ),
        clutch=ClutchParams(
            clutch_type=CLUTCH_LOCKUP,
            plate_count=9,
            plate_od_mm=130,
            plate_id_mm=90,
            mu_static=0.38,
            spring_preload_n=1400,
            engage_rpm=5500,
            basket_inertia_kgm2=0.015,
            thermal_mass_jk=600,
            fade_temp_c=250,
            slipper_ratio=0.0,
        ),
        tires=TireParams(
            rear_model="Stock Bridgestone BT56R",
            rear_size="190/50-17",
            rear_rolling_radius_m=0.302,
            rear_pressure_psi=28.0,
            rear_mass_kg=6.5,
            rear_inertia_kgm2=0.58,
            mu_peak=1.40,
            load_sensitivity_k=0.00003,
            crr_base=0.012,
            growth_coeff=2e-9,
            burnout_end_temp_c=80.0,
            time_burnout_to_launch_s=8.0,
            track_prep_type=TRACK_VHT,
        ),
        aero=AeroParams(
            cd=0.62,  # More aerodynamic (full fairing)
            frontal_area_m2=0.50,  # Wider
            cl=0.06,
            rider_position=RIDER_TUCK,
            ram_air_efficiency=0.70,  # Good ram air system
            ram_air_area_cm2=30.0,
        ),
        wheelie=WheelieParams(wheelie_bar=False),
        rider=RiderParams(mass_kg=75.0, launch_forward_shift_mm=80),
        staging=StagingParams(launch_rpm=7000, two_step=False),
        environment=EnvironmentParams(
            venue_name="Sea Level Reference",
            altitude_m=0,
            ambient_temp_c=25.0,
            relative_humidity_pct=50.0,
        ),
    )


def aamby_valley_winter(config: BikeConfig) -> BikeConfig:
    """Apply Aamby Valley TVR Winter Edition conditions to any bike config."""
    config.environment = EnvironmentParams(
        venue_name="Aamby Valley (TVR Winter)",
        altitude_m=679.0,
        ambient_temp_c=20.0,
        relative_humidity_pct=35.0,
        barometric_pressure_hpa=1013.25,
        track_temp_c=25.0,
        track_surface="asphalt",
        track_prep=TRACK_NONE,
    )
    return config


def aamby_valley_summer(config: BikeConfig) -> BikeConfig:
    """Apply Aamby Valley TVR Summer Edition conditions to any bike config."""
    config.environment = EnvironmentParams(
        venue_name="Aamby Valley (TVR Summer)",
        altitude_m=679.0,
        ambient_temp_c=30.0,
        relative_humidity_pct=70.0,
        barometric_pressure_hpa=1013.25,
        track_temp_c=42.0,
        track_surface="asphalt",
        track_prep=TRACK_NONE,
    )
    return config
