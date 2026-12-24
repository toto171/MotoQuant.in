"""The launch wheelie margin (2026-11 epoch round 3; 2026-12 physics core).

Round 3 introduced ``CategoryProfile.wheelie_margin`` as the share of the
combined bike + rider wheelie ceiling held from rest to the 60-ft line, fitted
per class. The 2026-12 physics core (reports/physics_core_2026_12.md) replaced
those fits with ONE constant, ``constants.LAUNCH_WHEELIE_CONTROL``, held while
the launch clutch slips; the profile field survives as a multiplier on it and
is 1.0 in every shipped profile (Rust core resolved-config schema 6). These
tests drive the production engine (MotoQuantEngine, and the native core when
it is built) and pin:

* the legacy knob sets of round 2 still run through the engine to pinned
  values (goldens re-recorded on the 2026-12 physics; the round-2 tree they
  were first captured from had no tyre slip, so bit-identity with it ended
  with that change by design);
* a smaller share slows wheelie-limited (high-power) launches, roughly
  uniformly, and leaves a power-limited bike untouched;
* the held share binds only while the launch clutch slips, in 1st gear, and
  the full ceiling applies once it has locked;
* a heavier bike is still never quicker (dry mass +-10 kg) at the shipped
  share;
* the native core reproduces the margin exactly.
"""

from __future__ import annotations

import dataclasses
import statistics
from unittest import mock

import pytest

from motoquant import category_profiles as cp
from motoquant.constants import LAUNCH_WHEELIE_CONTROL, G
from motoquant.defaults import gsxr1000_k5, hayabusa_gen1, yzfr1_4c8
from motoquant.physics import MotoQuantEngine
from motoquant.scraper import importer
from motoquant.scraper.importer import spec_to_bike_config
from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES

#: Golden (ET s, finish speed m/s, 60 ft s) for the round-2 knob sets below at
#: profile margin 1.0, recorded on the 2026-12 physics core. (First captured
#: from a worktree of the round-2 commit 1c487f0; that engine had no tyre
#: slip and no launch control, so its values are history: K5 9.8309, R1
#: 10.1592, Hayabusa 10.4461 s.) Re-recorded 2026-12-02 for the five bikes
#: the wheel-dyno power change moves: the three references and the 2017 R6
#: run on a wheel curve that now delivers its own power, and the 2012
#: 1199 Panigale's library curve is rejected (it peaks above the rated crank
#: power). Before that change: K5 10.0621, R1 10.2455, Hayabusa 10.5258,
#: R6 11.0992, Panigale 9.8003 s. Re-recorded 2026-12-15 for all eight: the
#: clutch basket now counts as I_b / primary² at the crank
#: (reports/clutch_basket_inertia_2026_12.md). Before that change: K5
#: 9.9921, R1 10.1098, Hayabusa 10.3831, R6 11.0207, ZX-10R 10.7004,
#: Panigale 9.9356, Duke 390 13.8224, Classic 350 18.4051 s.
R2_GOLDEN = {
    "gsxr1000_k5": (9.946882861306886, 66.38415071304449, 1.7990033897199078),
    "yzfr1_4c8": (10.06206179922121, 64.51472897954835, 1.7624599390454168),
    "hayabusa_gen1": (10.32171034558754, 64.48459475109452, 1.8386217791422548),
    "Yamaha|YZF-R6|2017": (10.949807084344489, 58.305665169035215, 1.806991591224616),
    "Kawasaki|Ninja ZX-10R|2021": (
        10.66907116584331,
        66.40584297653207,
        2.0300964300053814,
    ),
    "Ducati|1199 Panigale|2012": (
        9.879930641137339,
        68.38360287141161,
        1.7789734675409883,
    ),
    "KTM|Duke 390|2017": (13.74726430746784, 41.92407641160427, 1.8987672134433136),
    "Royal Enfield|Classic 350|2021": (
        18.363029425738155,
        30.959835744067803,
        2.6437136941790325,
    ),
}

#: The round-2 checked-in knob values (category_profiles.py at 1c487f0).
R2_PROFILE_KNOBS = {
    cp.CATEGORY_LITRE_SPORT_195P: {"mu_peak_scale": 1.05, "launch_rpm_factor": 0.475},
    cp.CATEGORY_LITRE_SPORT_600_1000: {
        "mu_peak_scale": 0.95,
        "launch_rpm_factor": 0.50,
    },
    cp.CATEGORY_SPORT_TWIN_600_1300: {
        "mu_peak_scale": 0.95,
        "launch_rpm_factor": 0.475,
    },
    cp.CATEGORY_OTHER: {"mu_peak_scale": 0.95, "launch_rpm_factor": None},
    cp.CATEGORY_SINGLE_300_500: {"mu_peak_scale": 1.0, "launch_rpm_factor": None},
    cp.CATEGORY_ENTRY_200_300: {"mu_peak_scale": 1.0, "launch_rpm_factor": None},
    cp.CATEGORY_ENTRY_150_200: {"mu_peak_scale": 1.0, "launch_rpm_factor": None},
    cp.CATEGORY_REFERENCE_LITRE_195P: {
        "mu_peak_scale": 0.95,
        "launch_rpm_factor": 0.45,
    },
}

_COMMON_NEUTRAL = {
    "over_clutch_factor": 0.0,
    "max_engine_decel_rads2": 0.0,
    "launch_floor_factor": 0.0,
    "mu_peak_override": None,
    "parasitic_mult": 1.0,
}


def _spec(key: str):
    mfr, model, year = key.split("|")
    for s in ALL_KNOWN_BIKES:
        if s.manufacturer == mfr and s.model_name == model and s.year_from == int(year):
            return s
    raise LookupError(key)


#: Catalog data the round-2 goldens were recorded with, where a later
#: sourced data fix changed it. The 2026-12 data audit moved the 2017 R6's
#: 190 kg from dry_mass_kg (where it double-counted fluids) to wet_mass_kg.
#: The 2026-12 kerb-weight fix replaced the 2021 ZX-10R's unsourced dry
#: 201 kg with Kawasaki's published curb weight, and moved the 2021 Classic
#: 350's 195 kg (Royal Enfield's kerb figure) to wet_mass_kg. The golden is
#: a physics code-path check, so it keeps the round-2 input.
R2_SPEC_DATA = {
    "Yamaha|YZF-R6|2017": {"dry_mass_kg": 190.0, "wet_mass_kg": None},
    # 2026-12-16: its rating moved from 213 hp (the ram-air figure) to
    # Kawasaki's static 149.3 kW = 200.2 hp (reports/litre195_audit_2026_12.md).
    "Kawasaki|Ninja ZX-10R|2021": {
        "dry_mass_kg": 201.0,
        "wet_mass_kg": None,
        "peak_power_hp": 213.0,
    },
    # 2026-12-24: its rating moved from 20.2 hp to Royal Enfield's 14.87 kW =
    # 19.9 hp (reports/rated_power_2026_12.md section 15).
    "Royal Enfield|Classic 350|2021": {
        "dry_mass_kg": 195.0,
        "wet_mass_kg": None,
        "peak_power_hp": 20.2,
    },
    # 2026-12 measured kerb weights: the 1199 Panigale took Sport Rider's
    # 191.9 kg scale figure in place of 164 kg stored as dry.
    # 2026-12-24: its rating moved from 195 hp at 11,000 rpm to Ducati's 143 kW
    # = 191.8 hp at 10,750 (reports/rated_power_2026_12.md section 15).
    "Ducati|1199 Panigale|2012": {
        "dry_mass_kg": 164.0,
        "wet_mass_kg": None,
        "peak_power_hp": 195.0,
        "peak_power_rpm": 11000,
    },
    # 2026-12 published kerb weights: the Duke 390 took KTM's kerb figure in
    # place of 149 kg stored as dry (scripts/published_kerb_weights.json).
    # 2026-12-15: its rating moved from 43.5 hp at 8,000 rpm / 37 Nm at
    # 6,500 rpm to KTM's 42.9 hp at 9,000 / 37 Nm at 7,000
    # (reports/ktm_373_ratings_2026_12.md).
    "KTM|Duke 390|2017": {
        "dry_mass_kg": 149.0,
        "wet_mass_kg": None,
        "peak_power_hp": 43.5,
        "peak_power_rpm": 8000,
        "peak_torque_rpm": 6500,
    },
}


def _cfg(key: str, round2_data: bool = False):
    refs = {
        "gsxr1000_k5": gsxr1000_k5,
        "yzfr1_4c8": yzfr1_4c8,
        "hayabusa_gen1": hayabusa_gen1,
    }
    if key in refs:
        return refs[key]()
    spec = _spec(key)
    if round2_data:
        if key in R2_SPEC_DATA:
            spec = dataclasses.replace(spec, **R2_SPEC_DATA[key])
        # Round 2 ran on the gearing the catalog carried then. Sourced
        # gearing (December 2026) overrides it for some of these bikes, so
        # the pinned runs build them without it, and without the band-median
        # primary and the 1.05 small-cc claim rungs that replaced the Tier-2
        # primary and the 1.13 / 1.10 rungs (2026-12-10). The derived rev
        # limit of singles and twins under 500 cc was 1.30 x peak-power rpm
        # until it was calibrated on sourced limits (1.15, 2026-12-15).
        import motoquant.defaults as _defaults

        with (
            mock.patch.object(importer, "sourced_gearing_for", lambda *a: None),
            mock.patch.object(importer, "band_primary", lambda spec: None),
            mock.patch.object(importer, "SMALL_4T_REDLINE_FACTOR", 1.30),
            mock.patch.object(_defaults, "_CLAIM_LADDER_LT22", 1.13),
            mock.patch.object(_defaults, "_CLAIM_LADDER_LT30", 1.10),
        ):
            return spec_to_bike_config(spec)
    return spec_to_bike_config(spec)


def _engine(cfg, cls=MotoQuantEngine, **knobs):
    """Engine built while the bike's profile carries ``knobs`` (the tyre
    model bakes the profile grip scale in at construction, so the swap must
    happen before the engine exists; the knobs stay on the engine)."""
    if not knobs:
        return cls(cfg)
    tag = cfg.category_tag or cp.CATEGORY_UNKNOWN
    key = tag if tag in cp._PROFILES else cp.CATEGORY_UNKNOWN
    saved = cp._PROFILES[key]
    cp._PROFILES[key] = dataclasses.replace(saved, **knobs)
    try:
        eng = cls(cfg)
        eng._profile = cp._PROFILES[key]
    finally:
        cp._PROFILES[key] = saved
    return eng


# ── the round-2 knob sets at margin 1.0, pinned ───────────────────────────


@pytest.mark.parametrize("key", sorted(R2_GOLDEN))
def test_round2_knob_sets_are_pinned(key):
    cfg = _cfg(key, round2_data=True)
    knobs = R2_PROFILE_KNOBS.get(MotoQuantEngine(cfg)._profile.name)
    assert knobs is not None, key
    r = _engine(cfg, **_COMMON_NEUTRAL, **knobs, wheelie_margin=1.0).run()
    et, v, t60 = R2_GOLDEN[key]
    assert float(r.time_quarter) == et
    assert float(r.speed_quarter) == v
    assert float(r.time_60ft) == t60


def test_default_margin_is_the_no_op():
    assert cp.CategoryProfile().wheelie_margin == 1.0


@pytest.mark.parametrize("tag", sorted(cp._PROFILES))
def test_shipped_margins_are_the_universal_launch_control(tag):
    """No class carries its own launch share any more: every profile's
    multiplier is the neutral 1.0 and the held share is the one constant."""
    assert cp._PROFILES[tag].wheelie_margin == 1.0, tag


def test_launch_control_constant_inside_physical_range():
    assert 0.65 <= LAUNCH_WHEELIE_CONTROL <= 1.0
    eng = MotoQuantEngine(gsxr1000_k5())
    assert eng.launch_wheelie_margin == LAUNCH_WHEELIE_CONTROL
    scaled = _engine(gsxr1000_k5(), wheelie_margin=0.9)
    assert scaled.launch_wheelie_margin == LAUNCH_WHEELIE_CONTROL * 0.9


# ── margin < 1: slows wheelie-limited launches, roughly uniformly ──────────

LITRE_SAMPLE = (
    "gsxr1000_k5",
    "yzfr1_4c8",
    "hayabusa_gen1",
    "Kawasaki|Ninja ZX-10R|2021",
    "Ducati|1199 Panigale|2012",
    "Yamaha|YZF-R6|2017",
)


def _neutral_knobs(**extra):
    return {
        **_COMMON_NEUTRAL,
        "mu_peak_scale": 1.0,
        "launch_rpm_factor": None,
        **extra,
    }


def test_margin_slows_wheelie_limited_launches_roughly_uniformly():
    deltas = []
    for key in LITRE_SAMPLE:
        cfg = _cfg(key)
        base = _engine(cfg, **_neutral_knobs(wheelie_margin=1.0)).run()
        cap = _engine(cfg, **_neutral_knobs(wheelie_margin=0.8)).run()
        d = float(cap.time_quarter) - float(base.time_quarter)
        assert d > 0.1, (key, d)  # every high-power launch is slowed
        assert float(cap.time_60ft) > float(base.time_60ft), key
        deltas.append(d)
    # roughly uniform: the spread is small next to the shift itself
    assert statistics.pstdev(deltas) < 0.5 * statistics.mean(deltas), deltas


def test_power_limited_bike_is_untouched():
    """A 350 cc single never reaches the held share of its wheelie ceiling,
    at the shipped share or at 0.8 of it: identical."""
    cfg = _cfg("Royal Enfield|Classic 350|2021")
    a = _engine(cfg, **_neutral_knobs(wheelie_margin=1.0)).run()
    b = _engine(cfg, **_neutral_knobs(wheelie_margin=0.8)).run()
    assert float(a.time_quarter) == float(b.time_quarter)
    assert float(a.speed_quarter) == float(b.speed_quarter)


def _ceiling_hits(eng, r):
    """(steps on the held share, steps on the full ceiling), as boolean
    arrays; traction-limited steps count as neither."""
    import numpy as np

    aw = np.array(
        [
            eng.max_accel_before_wheelie(
                float(r.v[i]), float(r.t[i]), float(r.F_drag[i])
            )
            for i in range(len(r.t))
        ]
    )
    free = r.traction_pct < 100.0 - 1e-9
    a = r.a * G
    held = free & (np.abs(a - eng.launch_wheelie_margin * aw) < 1e-3)
    full = free & (np.abs(a - aw) < 1e-3)
    return held, full


def test_held_share_binds_only_while_the_launch_clutch_slips():
    import numpy as np

    cfg = _cfg("Kawasaki|Ninja ZX-10R|2021")
    eng = _engine(cfg, **_neutral_knobs(wheelie_margin=0.8))
    assert eng.launch_wheelie_margin == pytest.approx(LAUNCH_WHEELIE_CONTROL * 0.8)
    r = eng.run()
    held, _ = _ceiling_hits(eng, r)
    gear = np.asarray(r.gear)
    # the launch rides the held share for well over a second, in 1st gear ...
    assert int((held & (gear == 1)).sum()) > 1000
    # ... and past 1st gear nothing is held there: the few matching steps are
    # the falling acceleration curve crossing that value, not a plateau.
    assert int((held & (gear > 1)).sum()) < 30


def test_once_the_clutch_locks_the_full_ceiling_applies():
    """The share is the rider's margin while feeding the clutch in. With the
    clutch home the bike is ridden to its own (full) ceiling: steps sit on
    the uncapped ceiling, all of them after the held block has ended."""
    import numpy as np

    eng = MotoQuantEngine(gsxr1000_k5())
    r = eng.run()
    held, full = _ceiling_hits(eng, r)
    gear = np.asarray(r.gear)
    assert int(full.sum()) > 100
    last_held_launch = int(np.flatnonzero(held & (gear == 1))[-1])
    assert int(np.flatnonzero(full)[0]) > last_held_launch


@pytest.mark.parametrize("key", LITRE_SAMPLE)
def test_mass_monotone_at_the_shipped_share(key):
    """Dry mass -10 / 0 / +10 kg at neutral grip and the shipped launch
    share. (Round 3 ran this at margin 0.8 and excluded the 1199 Panigale,
    which was dry-mass inverted at neutral knobs; on the 2026-12 physics it
    is monotone here. At a share far below the shipped one, 0.64, the 2021
    ZX-10R inverts by 1 to 3 ms: the wheelie-ballast effect behind the
    accepted catalog inversions, tests/test_epoch2_tune_profiles.py.)"""
    ets = []
    for dm in (-10.0, 0.0, 10.0):
        cfg = _cfg(key)
        cfg.chassis.dry_mass_kg += dm
        ets.append(
            float(_engine(cfg, **_neutral_knobs(wheelie_margin=1.0)).run().time_quarter)
        )
    assert ets[0] < ets[1] < ets[2], (key, ets)


# ── native mirror ──────────────────────────────────────────────────────────


@pytest.mark.parametrize("wm", (0.65, 0.8, 0.95))
def test_native_reproduces_the_margin(wm):
    native = pytest.importorskip("motoquant.native")
    if not native.available():
        pytest.skip("native core not built")
    for key in ("hayabusa_gen1", "Kawasaki|Ninja ZX-10R|2021"):
        cfg = _cfg(key)
        a = _engine(cfg, **_neutral_knobs(wheelie_margin=wm)).run()
        b = _engine(
            cfg, cls=native.NativeEngine, **_neutral_knobs(wheelie_margin=wm)
        ).run()
        assert float(a.time_quarter) == float(b.time_quarter)
        assert float(a.speed_quarter) == float(b.speed_quarter)


def test_resolved_config_carries_the_margin():
    native = pytest.importorskip("motoquant.native")
    eng = _engine(hayabusa_gen1(), wheelie_margin=0.77)
    d = native.resolve_engine(eng)
    assert d["schema"] == native.SCHEMA_VERSION == 6
    # the resolved value is the held share itself: constant x multiplier
    assert d["wheelie"]["margin"] == LAUNCH_WHEELIE_CONTROL * 0.77
    assert "margin_window_m" not in d["wheelie"]
