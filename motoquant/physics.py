"""
MotoQuant — Physics Engine
==========================
Thin orchestrator that composes 12 sub-model classes into a single
simulation loop. RK4 fixed-step integration at 1 ms timestep.

State vector: [x, v, omega_e, T_tire, T_clutch, P_boost]
  x        = position along track (m)
  v        = vehicle velocity (m/s)
  omega_e  = engine angular velocity (rad/s)  [only during clutch slip]
  T_tire   = rear tire surface temperature (C)
  T_clutch = clutch plate temperature (C)
  P_boost  = boost pressure, gauge (Pa)       [only for FI builds]

After clutch locks, omega_e is derived from v and gear ratio.
"""

import copy
import math
from dataclasses import dataclass, field

import numpy as np

from .constants import (
    EIGHTH_MILE_M,
    LAUNCH_WHEELIE_CONTROL,
    ONE_KM_M,
    ONE_MILE_M,
    QUARTER_MILE_M,
    RADS_TO_RPM,
    ROLLOUT_M,
    RPM_TO_RADS,
    SIXTY_FOOT_M,
    THOUSAND_FT_M,
    THREE30_FT_M,
    TOPSPEED_MAX_DISTANCE_M,
    TOPSPEED_MAX_TIME_S,
    TOPSPEED_PLATEAU_ACCEL,
    TOPSPEED_PLATEAU_WINDOW_S,
    G,
)
from .models import (
    CLUTCH_SLIDER,
    BikeConfig,
)
from .submodels import (
    AeroModel,
    BrakingModel,
    ChainModel,
    ClutchModel,
    DrivetrainModel,
    EngineModel,
    EnvironmentalModel,
    ForcedInductionModel,
    ParasiticModel,
    RiderDynamicsModel,
    RollingResistanceModel,
    StagingModel,
    TireModel,
    WeightTransferModel,
    WheelieModel,
)
from .submodels.cog import system_cog

# Library-level ceilings on a single run(), checked before anything is
# allocated (the output arrays are sized from max_time). The API's request
# models are tighter (max_time_s <= 300, distance <= 20 km). Mirrored in
# rust/motoquant-core/src/engine.rs (MAX_RUN_DISTANCE_M / MAX_RUN_TIME_S): both
# engines refuse the same arguments with the same ValueError message.
MAX_RUN_DISTANCE_M = 1.0e6
MAX_RUN_TIME_S = 600.0


# ═══════════════════════════════════════════
# SIMULATION STATE
# ═══════════════════════════════════════════


@dataclass
class SimState:
    """Instantaneous simulation state."""

    t: float = 0.0
    x: float = 0.0
    v: float = 0.0
    omega_e: float = 0.0
    T_tire: float = 40.0
    T_clutch: float = 80.0
    P_boost: float = 0.0
    gear: int = 0
    clutch_locked: bool = False
    accel_g: float = 0.0
    rpm: float = 0.0
    slip_ratio: float = 0.0
    traction_pct: float = 0.0
    N_front: float = 0.0
    N_rear: float = 0.0
    F_drive: float = 0.0
    F_drag: float = 0.0
    F_rr: float = 0.0
    wheel_torque: float = 0.0
    power_kw: float = 0.0
    r_eff: float = 0.302
    omega_w: float = 0.0


@dataclass
class SimResult:
    """Complete simulation output — all channels at every timestep."""

    dt: float = 0.001
    t: np.ndarray = field(default_factory=lambda: np.array([]))
    x: np.ndarray = field(default_factory=lambda: np.array([]))
    v: np.ndarray = field(default_factory=lambda: np.array([]))
    a: np.ndarray = field(default_factory=lambda: np.array([]))
    rpm: np.ndarray = field(default_factory=lambda: np.array([]))
    gear: np.ndarray = field(default_factory=lambda: np.array([]))
    slip: np.ndarray = field(default_factory=lambda: np.array([]))
    traction_pct: np.ndarray = field(default_factory=lambda: np.array([]))
    N_front: np.ndarray = field(default_factory=lambda: np.array([]))
    N_rear: np.ndarray = field(default_factory=lambda: np.array([]))
    F_drive: np.ndarray = field(default_factory=lambda: np.array([]))
    F_drag: np.ndarray = field(default_factory=lambda: np.array([]))
    F_rr: np.ndarray = field(default_factory=lambda: np.array([]))
    T_tire: np.ndarray = field(default_factory=lambda: np.array([]))
    T_clutch: np.ndarray = field(default_factory=lambda: np.array([]))
    P_boost: np.ndarray = field(default_factory=lambda: np.array([]))
    power_kw: np.ndarray = field(default_factory=lambda: np.array([]))
    r_eff: np.ndarray = field(default_factory=lambda: np.array([]))

    # Split times
    time_60ft: float = 0.0
    speed_60ft: float = 0.0
    time_330ft: float = 0.0
    speed_330ft: float = 0.0
    time_eighth: float = 0.0
    speed_eighth: float = 0.0
    time_1000ft: float = 0.0
    speed_1000ft: float = 0.0
    time_quarter: float = 0.0
    speed_quarter: float = 0.0

    # Completion tracking
    finished_quarter: bool = (
        False  # True if bike reached QUARTER_MILE_M within simulation
    )
    # Distance covered from the start position (m) — x[-1]. Track distance
    # is measured from where the bike sits at rest (the start line).
    max_distance_m: float = 0.0
    # Raw simulation clock at the last sample (s since launch from rest) —
    # NOT rollout-adjusted; it is the sim-time budget the run consumed.
    elapsed_time_s: float = 0.0

    # Drag-strip timing convention (2026-10 epoch round 2, constants.
    # ROLLOUT_M). The channels (t, x, v, …) are integrated from REST at the
    # start line (t=0, x=0). Every distance D is measured from that rest
    # position — the finish line is at x = D — but the clock starts only
    # when the bike has rolled out of the stage beam (x = rollout_m):
    #   time_D = t(x = D) - t(x = rollout_m),  speed_D = v(x = D),  D > rollout_m.
    # That is the strip convention (beam-to-beam) and the GPS 1-ft rule
    # ("subtract the time to cover the first foot"). 0.0 reproduces the "from
    # first motion" convention (and the pre-epoch splits) exactly.
    rollout_m: float = 0.0

    def time_speed_at(self, dist: float):
        """(t, v) at ABSOLUTE position ``dist`` (m from rest) by linear
        interpolation on the position channel (NumPy ``searchsorted`` left
        semantics, mirrored in rust/motoquant-core/src/splits.rs), or None
        when the run never reached it."""
        idx = np.searchsorted(self.x, dist)
        if idx < len(self.t):
            if idx > 0 and self.x[idx] != self.x[idx - 1]:
                frac = (dist - self.x[idx - 1]) / (self.x[idx] - self.x[idx - 1])
                return (
                    self.t[idx - 1] + frac * (self.t[idx] - self.t[idx - 1]),
                    self.v[idx - 1] + frac * (self.v[idx] - self.v[idx - 1]),
                )
            return self.t[idx], self.v[idx]
        return None

    def split_at(self, dist: float):
        """(elapsed time from the start beam, speed) at ``dist`` metres from
        the start position (absolute x = dist): ``(t(dist) - t(rollout_m),
        v(dist))``. None when the run never got there, or when ``dist`` is
        not beyond the rollout (the clock has not started there yet). The
        timing convention every split uses."""
        r = self.rollout_m
        if not (dist > r):
            return None
        t0 = 0.0
        if r > 0.0:
            beam = self.time_speed_at(r)
            if beam is None:
                return None
            t0 = beam[0]
        hit = self.time_speed_at(dist)
        if hit is None:
            return None
        return hit[0] - t0, hit[1]

    def extract_splits(self):
        """Extract split times from position array. Track completion status."""
        # Record max distance (from the start position) and elapsed sim time
        if len(self.x) > 0:
            self.max_distance_m = float(self.x[-1])
        if len(self.t) > 0:
            self.elapsed_time_s = float(self.t[-1])

        splits = [
            (SIXTY_FOOT_M, "time_60ft", "speed_60ft"),
            (THREE30_FT_M, "time_330ft", "speed_330ft"),
            (EIGHTH_MILE_M, "time_eighth", "speed_eighth"),
            (THOUSAND_FT_M, "time_1000ft", "speed_1000ft"),
            (QUARTER_MILE_M, "time_quarter", "speed_quarter"),
        ]
        for dist, t_attr, s_attr in splits:
            hit = self.split_at(dist)
            if hit is not None:
                setattr(self, t_attr, hit[0])
                setattr(self, s_attr, hit[1])

        # Mark as finished if quarter-mile ET was actually set (not left at default 0.0)
        self.finished_quarter = self.time_quarter > 0.0


# Sentinel ET (s) for a run that never reached the finish line. A DNF leaves
# time_quarter at its 0.0 default, and a raw min()/sort over that makes a
# did-not-finish read as the fastest possible ET. Ranking/argmin consumers use
# effective_et() so a DNF sorts slowest. 999 s is far above any max_time and
# finite (inf breaks a - b arithmetic).
DNF_ET_SENTINEL_S = 999.0


def effective_et(sim: SimResult) -> float:
    """ET in seconds for ranking/argmin; a DNF maps to DNF_ET_SENTINEL_S."""
    if getattr(sim, "finished_quarter", True):
        return float(sim.time_quarter)
    return DNF_ET_SENTINEL_S


# ═══════════════════════════════════════════
# PHYSICS ENGINE (orchestrator)
# ═══════════════════════════════════════════


class MotoQuantEngine:
    """
    The complete motorcycle drag racing physics engine.
    Composes 12 sub-model classes; RK4 integration; 1 ms timestep.
    """

    def __init__(self, config: BikeConfig, dt: float = 0.001):
        self.cfg = config
        self.dt = dt
        self._precompute()
        self._init_submodels()

    def _precompute(self):
        """Pre-compute derived quantities that don't change during the run."""
        c = self.cfg
        self.m_total = c.chassis.total_mass_kg
        # Combined bike + rider centre of mass (2026-10 epoch round 2,
        # submodels/cog.py) — the geometry the wheelie limit and the load
        # transfer use.
        self.system_cog = system_cog(c)
        self.L = self.system_cog.wheelbase_m
        self.h = self.system_cog.height_m
        self.L_f = self.system_cog.l_f_m
        self.L_r = self.L - self.L_f
        self.N_f_static = self.m_total * G * c.chassis.front_weight_pct
        self.N_r_static = self.m_total * G * (1.0 - c.chassis.front_weight_pct)
        self.eta_dt = c.drivetrain.drivetrain_efficiency()
        self.T_tire_launch = c.tires.tire_temp_at_launch(c.environment.ambient_temp_c)
        # Tyre-level prep wins; the venue-level setting (environment.track_prep)
        # applies when the tyre's is "none" (it used to be accepted and ignored).
        self.mu_prep = c.tires.track_prep_multiplier(
            c.environment.track_temp_c,
            c.environment.track_prep,
            c.environment.track_prep_passes,
        )
        self.anti_squat_frac = c.suspension.anti_squat_pct / 100.0
        self.T_tire_ref_K = self.T_tire_launch + 273.15
        self.F_gradient = self.m_total * G * c.environment.track_gradient_pct / 100.0

        # ── EnvironmentalModel: single source for ambient corrections ────────
        self._env_model = EnvironmentalModel(c)
        # Fold the track-surface grip factor into the effective rear-tire prep
        # multiplier so wet / salt / dry-lake-bed / prepped-concrete venues
        # actually change launch traction (previously a dead knob). Uses the
        # surface-only grip_multiplier (NOT total_grip_multiplier — the ambient
        # temperature delta is already handled by TireModel's thermal path, so
        # folding it here would double-count it). Asphalt = 1.00, so the three
        # reference baselines and every asphalt sweep config are unchanged.
        self.mu_prep *= self._env_model.grip_multiplier
        self.rho = self._env_model.rho
        self.cd_a = c.aero.cd_a_effective  # static reference Cd*A
        self.v_wind = self._env_model.v_headwind
        self.power_correction = self._env_model.power_correction

        # Category-flavoured physics dispatch (April 30, 2026).
        # Look up per-cluster profile. If category_tag is unset, auto-
        # derive one from engine spec so legacy saved configs still get
        # category-aware behaviour (keeps the over-clutching tier alive
        # for old DB rows that pre-date the category_tag field).
        from .category_profiles import derive_category_tag, get_profile

        tag = c.category_tag
        if not tag:
            tag = derive_category_tag(
                manufacturer="",
                model_name="",
                displacement_cc=c.engine.displacement_cc,
                peak_power_hp=c.engine.peak_power_hp,
                stroke_type=c.engine.stroke_type,
                category=None,
                cylinders=c.engine.cylinder_count,
            )
        self._profile = get_profile(tag)

        # Share of the wheelie ceiling held while the launch clutch slips:
        # the universal rider constant times the profile's multiplier
        # (neutral 1.0 in every shipped profile). Serialised for the Rust
        # core by native.resolve_engine.
        self.launch_wheelie_margin = (
            LAUNCH_WHEELIE_CONTROL * self._profile.wheelie_margin
        )

        # ── Profile knob wiring (July 3, 2026 — track_surface pattern) ─────
        # cd_floor: minimum permissible effective Cd, applied to the rider-
        # dynamic Cd*A each step as cd_floor × frontal_area. Every profile
        # ships 0.25 today, below the catalog's lowest effective Cd (min
        # config Cd ≈ 0.31 × the rider model's 0.92 race-crouch factor
        # ≈ 0.285) → structural no-op until a profile raises it.
        # tests/test_profile_knobs.py pins both the no-op and the liveness.
        self._cd_a_floor = self._profile.cd_floor * c.aero.frontal_area_m2

    def _init_submodels(self):
        """Instantiate all sub-model classes with precomputed values."""
        self._engine = EngineModel(self.cfg, self.eta_dt, self.power_correction)
        self._fi = ForcedInductionModel(self.cfg, self.rho)
        self._drivetrain = DrivetrainModel(self.cfg, self.eta_dt)
        self._clutch = ClutchModel(self.cfg, self._engine.torque)
        self._chain = ChainModel(self.cfg)
        # Profile-level mu_peak override (wired July 3, 2026): honoured by
        # giving TireModel a shallow config copy whose tires block carries
        # the override — the caller's config is never mutated. Every profile
        # ships None today → TireModel sees the exact same cfg object and
        # behaviour is bit-identical until a profile sets a value.
        tire_cfg = self.cfg
        _mu_over = self._profile.mu_peak_override
        _mu_scale = self._profile.mu_peak_scale
        if _mu_over is not None or _mu_scale != 1.0:
            tire_cfg = copy.copy(self.cfg)
            tire_cfg.tires = copy.copy(self.cfg.tires)
            if _mu_over is not None:
                tire_cfg.tires.mu_peak = float(_mu_over)
            # July 13, 2026 epoch knob: multiplicative recalibration that
            # preserves per-bike rubber ordering (see CategoryProfile).
            tire_cfg.tires.mu_peak = tire_cfg.tires.mu_peak * _mu_scale
        self._tire = TireModel(tire_cfg, self.mu_prep, self.T_tire_ref_K)
        self._aero = AeroModel(self.cfg, self.rho, self.cd_a, self.v_wind)
        self._wt = WeightTransferModel(self.cfg, self.anti_squat_frac, self._aero)
        self._braking = BrakingModel(self.cfg, self.N_f_static, self.N_r_static)
        self._wheelie = WheelieModel(self.cfg, self._aero)
        self._parasitic = ParasiticModel(self.cfg)
        self._rr = RollingResistanceModel(self.cfg, self._env_model.rr_multiplier)
        # Phase-1 Remaining: three extracted inline sub-models
        self._rider = RiderDynamicsModel(self.cfg)
        self._staging = StagingModel(self.cfg)
        # _env_model already built in _precompute; alias for symmetry
        self._env = self._env_model

    # ─────────────────────────────────────────
    # PUBLIC DELEGATION METHODS
    # (backward-compatible API — tests call these)
    # ─────────────────────────────────────────

    def engine_torque(self, rpm: float, t: float) -> float:
        return self._engine.torque(rpm, t)

    def forced_induction_torque_mult(
        self, rpm: float, t: float, P_boost: float
    ) -> float:
        return self._fi.torque_mult(rpm, t, P_boost)

    def boost_dynamics(self, P_boost: float, rpm: float, t: float) -> float:
        return self._fi.boost_rate(P_boost, rpm, t)

    def wheel_torque(self, T_engine: float, gear: int) -> float:
        return self._drivetrain.wheel_torque(T_engine, gear)

    def effective_mass(self, gear: int) -> float:
        return self._drivetrain.effective_mass(gear, self.m_total)

    def engine_rpm_from_speed(self, v: float, gear: int, r_eff: float) -> float:
        return self._drivetrain.engine_rpm_from_speed(v, gear, r_eff)

    def optimal_shift_rpm(self, gear_from: int, gear_to: int) -> float:
        return self._drivetrain.optimal_shift_rpm(gear_from, gear_to)

    def clutch_torque(
        self, omega_e: float, omega_input: float, T_clutch_temp: float, t: float
    ) -> tuple[float, float]:
        return self._clutch.torque(omega_e, omega_input, T_clutch_temp, t)

    def chain_torque_modifier(self, T_wheel: float, v: float, t: float) -> float:
        return self._chain.torque_modifier(T_wheel, v, t)

    def tire_friction_coeff(self, N_rear: float, T_tire: float, v: float) -> float:
        return self._tire.friction_coeff(N_rear, T_tire, v)

    def tire_max_force(self, N_rear: float, T_tire: float, v: float) -> float:
        return self._tire.max_force(N_rear, T_tire, v)

    def pacejka_force(self, slip_ratio: float, N_rear: float, T_tire: float) -> float:
        return self._tire.pacejka_force(slip_ratio, N_rear, T_tire)

    def tire_slip(self, utilisation: float) -> float:
        """Rear-tyre slip ratio at ``utilisation`` (0..1) of its peak force."""
        return self._tire.slip_at(utilisation)

    def tire_thermal_rate(
        self,
        F_x: float,
        v: float,
        slip_ratio: float,
        T_tire: float,
        T_ambient: float,
        Q_rolling: float = 0.0,
    ) -> float:
        return self._tire.thermal_rate(F_x, v, slip_ratio, T_tire, T_ambient, Q_rolling)

    def tire_effective_radius(self, omega_w: float) -> float:
        return self._tire.effective_radius(omega_w)

    def aero_drag(self, v: float) -> float:
        return self._aero.drag(v)

    def aero_lift(self, v: float) -> float:
        return self._aero.lift(v)

    def ram_air_power_mult(self, v: float) -> float:
        return self._aero.ram_air_power_mult(v)

    def weight_transfer(
        self, accel: float, v: float, t: float, F_aero: float = 0.0
    ) -> tuple[float, float]:
        return self._wt.compute(accel, v, t, self.m_total, F_aero)

    def braking_decel(self, v: float) -> float:
        return self._braking.max_decel(v, self.m_total)

    def max_accel_before_wheelie(
        self, v: float, t: float, F_aero: float = 0.0
    ) -> float:
        return self._wheelie.max_accel(v, t, self.m_total, F_aero)

    def parasitic_power_loss(self, rpm: float) -> float:
        return self._parasitic.power_loss(rpm)

    def rolling_resistance(self, v: float, T_tire: float) -> float:
        return self._rr.force(v, T_tire, self.m_total)

    def should_shift(self, rpm: float, gear: int) -> bool:
        return self._drivetrain.should_shift(rpm, gear)

    # ── Phase-1 Remaining: new sub-model delegations ─────────────────────────

    def rider_cd_a(self, t: float) -> float:
        """Time-varying Cd*A accounting for rider position transition."""
        return self._rider.cd_a(t)

    def staging_initial_omega_e(self) -> float:
        """Initial engine angular velocity (rad/s) from StagingModel."""
        return self._staging.initial_omega_e()

    def staging_dead_time(self) -> float:
        """Total dead time (s) before drive torque is delivered."""
        return self._staging.total_dead_time_s()

    def environmental_summary(self) -> dict:
        """Key ambient conditions as a plain dict (DA, rho, grip, etc.)."""
        return self._env.summary()

    # ═══════════════════════════════════════════
    # MAIN SIMULATION LOOP
    # ═══════════════════════════════════════════

    def run(
        self,
        distance: float = QUARTER_MILE_M,
        max_time: float = 26.0,
        use_adaptive_dt: bool = False,
        progress_cb=None,
        progress_every_steps: int = 250,
        rollout_m: float = ROLLOUT_M,
    ) -> SimResult:
        """
        Run the quarter-mile simulation.

        Parameters
        ----------
        distance : float
            Distance to simulate (m). Default = QUARTER_MILE_M.
        max_time : float
            Abort after this many seconds even if distance not reached.
            Default 26.0 s to accommodate small-cc bikes (under 200cc).
        use_adaptive_dt : bool
            When True, use variable-step-size integration (dt_min=0.5 ms,
            dt_max=5 ms) for a 3–5× speed-up during the locked-clutch phase.
            Results are within ±0.002 s of fixed 1 ms results.
            Default False preserves the deterministic fixed-step behaviour.
        progress_cb : callable, optional
            Called every ``progress_every_steps`` integration steps with a
            float in [0, 1] (fraction of distance/time covered). Powers the
            website's real progress bars. Has no effect on the physics.
        progress_every_steps : int
            Step interval between ``progress_cb`` calls (default 250, ~4 Hz
            of simulated time at the fixed 1 ms timestep).
        rollout_m : float
            Drag-strip rollout (m) — distance travelled from rest before the
            start beam starts the clock (default ``constants.ROLLOUT_M`` =
            1 ft, the convention behind every published ET). The integration
            starts at rest at the start line; the finish line is at x =
            distance and every split is t(x = D) - t(x = rollout_m) (the
            strip's beam-to-beam timing and the GPS 1-ft rule). Requires
            distance > rollout_m. 0.0 = timed from first motion (pre-epoch
            behaviour).

        Returns
        -------
        SimResult with all time-domain channels (from rest) and split times
        (from the start beam).

        Raises
        ------
        ValueError
            If ``rollout_m`` is negative or not finite; if ``distance`` is
            NaN, not beyond the rollout or above ``MAX_RUN_DISTANCE_M``; or
            if ``max_time`` is NaN, not positive or above ``MAX_RUN_TIME_S``.
            Raised before anything is allocated, with the same message on the
            Python and Rust engines.
        """
        if not (rollout_m >= 0.0) or rollout_m == float("inf"):
            raise ValueError(
                f"rollout_m must be finite and >= 0 (got {float(rollout_m)!r})"
            )
        if not (distance > rollout_m):
            # Also rejects NaN. A finish line at or before the start beam has
            # no timed distance (and distance <= 0 would never run the loop).
            # Same check and message as the Rust core.
            raise ValueError(
                f"distance must be > rollout_m (got distance={float(distance)!r}, "
                f"rollout_m={float(rollout_m)!r})"
            )
        if not (distance <= MAX_RUN_DISTANCE_M):
            # +inf and absurd distances. (They used to run silently until
            # max_time expired.)
            raise ValueError(
                f"distance must be finite and <= {MAX_RUN_DISTANCE_M!r} m "
                f"(got distance={float(distance)!r})"
            )
        if not (0.0 < max_time <= MAX_RUN_TIME_S):
            # Also rejects NaN. Before this check max_time=0 returned an empty
            # "run" with ET 0.0, inf raised OverflowError from the array
            # sizing and a huge value raised MemoryError (or, natively, ran).
            raise ValueError(
                f"max_time must be finite and in (0, {MAX_RUN_TIME_S!r}] s "
                f"(got max_time={float(max_time)!r})"
            )
        dt = self.dt
        cfg = self.cfg
        # 2026-10 epoch round 2: the finish line is `distance` from the rest
        # position (the start line), NOT rollout_m + distance — the rollout is
        # the first foot of the timed track, not extra track in front of it.
        x_end = distance

        # Adaptive step-size bounds
        _dt_min = 0.0005  # 0.5 ms — used during clutch slip / shifting
        _dt_max = 0.005  # 5 ms  — used during stable locked-clutch cruise
        _v_atol = 0.005  # m/s absolute tolerance for adaptive error estimate

        # Pre-compute shift points for all gears
        shift_rpms = []
        for g in range(cfg.drivetrain.num_gears - 1):
            shift_rpms.append(self.optimal_shift_rpm(g, g + 1))
        shift_rpms.append(cfg.engine.redline_rpm)

        # Initialize state — use StagingModel for initial omega_e
        v = 0.001
        x = 0.0
        gear = 0
        T_tire = self.T_tire_launch
        T_clutch = cfg.engine.coolant_temp_c
        P_boost = (
            cfg.forced_induction.prespool_boost_bar * 1e5
            if cfg.forced_induction.is_boosted
            else 0.0
        )
        omega_e = self._staging.initial_omega_e()  # uses two-step / peak-torque logic
        # Profile launch-RPM override (wired July 3, 2026): launch RPM
        # expressed as a fraction of redline (per the CategoryProfile
        # docstring: 0.55 ≈ K5-style, 0.70 = small-cc revvy launch),
        # clamped to [idle, redline]. Every profile ships None today →
        # no-op; tests/test_profile_knobs.py pins liveness so the knob
        # can never silently go dead again.
        if self._profile.launch_rpm_factor is not None:
            _launch_rpm = max(
                cfg.engine.idle_rpm,
                min(
                    cfg.engine.redline_rpm * self._profile.launch_rpm_factor,
                    cfg.engine.redline_rpm,
                ),
            )
            omega_e = _launch_rpm * RPM_TO_RADS
        r_eff = cfg.tires.rear_rolling_radius_m
        clutch_locked = False
        shifting = False
        shift_timer = 0.0
        shift_target_gear = 0
        fuel_burned = 0.0

        # ── Loop-invariant hoists (July 3, 2026 — bit-identical) ──────────
        # Pure, config-derived constants pulled out of the hot loop. Every
        # hoisted expression preserves the original left-to-right float
        # evaluation order, so results stay bit-identical with the pre-hoist
        # code (gated on the pinned K5/R1/Hayabusa baselines +
        # tests/test_regression_snapshot.py).
        _half_rho = 0.5 * self.rho
        _v_wind = self.v_wind
        _F_gradient = self.F_gradient
        _lock_thresh = 10.0 * RPM_TO_RADS
        _idle_omega = cfg.engine.idle_rpm * RPM_TO_RADS
        _redline_omega_clip = cfg.engine.redline_rpm * 1.02 * RPM_TO_RADS
        # ClutchParams.max_torque() is pure (config fields only) — hoisted.
        _T_clutch_cap = cfg.clutch.max_torque()
        _top_gear_idx = cfg.drivetrain.num_gears - 1
        _shift_time_s = cfg.drivetrain.total_shift_time_ms / 1000.0
        _cd_a_floor = self._cd_a_floor
        # 2026-12 physics core: the share of the wheelie ceiling held while
        # the launch clutch slips — the universal rider constant times the
        # profile's multiplier (CategoryProfile.wheelie_margin, 1.0 in every
        # shipped profile). See constants.LAUNCH_WHEELIE_CONTROL.
        _launch_margin = self.launch_wheelie_margin
        # Factory speed limiter (July 17, 2026): converted to m/s once, out of
        # the hot loop. None (and a defensive 0/negative) = unrestricted — the
        # unlimited path pays only an `is not None` check per clamp site and
        # stays BIT-IDENTICAL (gated by scripts/check_baselines.py +
        # tests/test_speed_limiter.py).
        _limiter_raw = cfg.drivetrain.speed_limiter_kmh
        _v_limiter = (
            _limiter_raw / 3.6
            if _limiter_raw is not None and _limiter_raw > 0
            else None
        )
        # Raw torque-curve cache: in the slip branch, engine_torque was
        # recomputed with byte-identical args (rpm == omega_e*RADS_TO_RPM
        # while the clutch is unlocked); reuse the value instead.
        T_e_curve = 0.0
        # 2026-12 physics core: rear-tyre longitudinal slip (TireModel.slip_at),
        # a state carried from one step to the next (it relaxes towards the
        # slip the current force needs). The driven wheel — and with it the
        # gearbox input — turns (1 + kappa) faster than the road speed alone
        # would have it.
        kappa = 0.0
        # Share of the torque the clutch could pass that the rear wheel took
        # on the previous step (1.0 unless the wheelie or traction cap cut
        # the drive force). The clutch heats by the torque it passes; see
        # the slip branch.
        _clutch_pass = 1.0
        _slip_peak = self._tire.slip_peak
        _slip_lin = self._tire.slip_lin
        _slip_span = self._tire.slip_span
        _slip_relax_m = self._tire.relaxation_length_m

        # Collect output arrays
        n_max = int(max_time / dt) + 1
        out_t = np.zeros(n_max)
        out_x = np.zeros(n_max)
        out_v = np.zeros(n_max)
        out_a = np.zeros(n_max)
        out_rpm = np.zeros(n_max)
        out_gear = np.zeros(n_max, dtype=int)
        out_slip = np.zeros(n_max)
        out_trac = np.zeros(n_max)
        out_Nf = np.zeros(n_max)
        out_Nr = np.zeros(n_max)
        out_Fd = np.zeros(n_max)
        out_Fdrag = np.zeros(n_max)
        out_Frr = np.zeros(n_max)
        out_Ttire = np.zeros(n_max)
        out_Tclutch = np.zeros(n_max)
        out_Pboost = np.zeros(n_max)
        out_power = np.zeros(n_max)
        out_reff = np.zeros(n_max)

        step = 0
        t = 0.0

        while x < x_end and t < max_time and step < n_max - 1:
            # ── Step-budget growth (adaptive mode only) ──────────────────
            # n_max was sized from the constructor dt, but adaptive mode can
            # halve dt to _dt_min — a run dominated by clutch slip/shifting
            # (e.g. a clutch that never locks) exhausts the budget and would
            # silently truncate before max_time/distance (verified: such a
            # run stopped at exactly max_time/2). Extend the output arrays
            # when the budget is nearly spent. Growth is bounded: dt never
            # drops below _dt_min, so total steps ≤ max_time/_dt_min + 1.
            # Fixed-dt runs advance t by exactly dt per step and can never
            # enter this branch, so the baseline path is untouched.
            if use_adaptive_dt and step >= n_max - 2:
                _z = np.zeros(n_max)
                out_t = np.concatenate((out_t, _z))
                out_x = np.concatenate((out_x, _z))
                out_v = np.concatenate((out_v, _z))
                out_a = np.concatenate((out_a, _z))
                out_rpm = np.concatenate((out_rpm, _z))
                out_gear = np.concatenate((out_gear, np.zeros(n_max, dtype=int)))
                out_slip = np.concatenate((out_slip, _z))
                out_trac = np.concatenate((out_trac, _z))
                out_Nf = np.concatenate((out_Nf, _z))
                out_Nr = np.concatenate((out_Nr, _z))
                out_Fd = np.concatenate((out_Fd, _z))
                out_Fdrag = np.concatenate((out_Fdrag, _z))
                out_Frr = np.concatenate((out_Frr, _z))
                out_Ttire = np.concatenate((out_Ttire, _z))
                out_Tclutch = np.concatenate((out_Tclutch, _z))
                out_Pboost = np.concatenate((out_Pboost, _z))
                out_power = np.concatenate((out_power, _z))
                out_reff = np.concatenate((out_reff, _z))
                n_max *= 2

            # ── Progress reporting (UI only — no effect on the physics) ──
            if progress_cb is not None and step % progress_every_steps == 0:
                progress_cb(min(1.0, max(x / x_end, t / max_time)))

            # ── Current RPM and wheel speed ──
            omega_w = v / max(
                r_eff, 0.15
            )  # 0.15m = min realistic motorcycle tire radius
            r_eff = self.tire_effective_radius(omega_w)
            omega_w = v / max(r_eff, 0.15)

            # Driven-wheel surface speed: the road speed plus the tyre's slip
            # (kappa from the previous step's force).
            v_drv = v * (1.0 + kappa)
            if clutch_locked:
                rpm = self.engine_rpm_from_speed(v_drv, gear, r_eff)
                omega_e = rpm * RPM_TO_RADS
            else:
                rpm = omega_e * RADS_TO_RPM

            # ── Shift logic ──
            if shifting:
                shift_timer -= dt
                if shift_timer <= 0:
                    gear = shift_target_gear
                    shifting = False
                    rpm = self.engine_rpm_from_speed(v_drv, gear, r_eff)
                    omega_e = rpm * RPM_TO_RADS

            if not shifting and clutch_locked:
                if rpm >= shift_rpms[gear] and gear < _top_gear_idx:
                    shifting = True
                    shift_timer = _shift_time_s
                    shift_target_gear = gear + 1

            # ── Engine torque ──
            if shifting:
                T_e = 0.0
            else:
                T_e_curve = self.engine_torque(rpm, t)
                T_e = T_e_curve
                T_e *= self.ram_air_power_mult(v)
                T_e *= self.forced_induction_torque_mult(rpm, t, P_boost)
                if (
                    cfg.engine.dyno_curve is None
                    or not cfg.engine.dyno_curve.is_at_wheel
                ):
                    P_parasitic = self.parasitic_power_loss(rpm)
                    if omega_e > 10:
                        T_e -= P_parasitic / omega_e

            # ── Clutch engagement (launch phase) ──
            if not clutch_locked and not shifting:
                i_total = cfg.drivetrain.overall_ratio(gear)
                omega_input = omega_w * i_total * (1.0 + kappa)
                slip_speed = omega_e - omega_input

                # One-sided: the clutch locks once the gearbox input has
                # caught the engine. The old two-sided window
                # (|slip_speed| < 10 rpm) could be stepped over when the input
                # speed jumped by more than its width in one step, leaving
                # the clutch "slipping" for the rest of the run with the
                # engine pinned at the redline clip.
                if slip_speed < _lock_thresh and v > 1.0:
                    clutch_locked = True
                    omega_e = omega_input
                    # Lock-transition step: this IS the first locked step, so
                    # it now mirrors the locked branch exactly — ram-air +
                    # forced induction + parasitic (July 13, 2026 epoch;
                    # previously FI-only for baseline safety).
                    _rpm_lock = omega_e * RADS_TO_RPM
                    T_e_crank = (
                        self.engine_torque(_rpm_lock, t)
                        * self.ram_air_power_mult(v)
                        * self.forced_induction_torque_mult(_rpm_lock, t, P_boost)
                    )
                    if (
                        cfg.engine.dyno_curve is None
                        or not cfg.engine.dyno_curve.is_at_wheel
                    ) and omega_e > 10:
                        T_e_crank -= self.parasitic_power_loss(_rpm_lock) / omega_e
                    T_e = T_e_crank
                    Q_clutch = 0.0
                else:
                    T_clutch_max = _T_clutch_cap
                    if T_clutch > cfg.clutch.fade_temp_c:
                        fade = max(
                            0.3, 1.0 - 0.003 * (T_clutch - cfg.clutch.fade_temp_c)
                        )
                        T_clutch_max *= fade

                    if cfg.clutch.clutch_type == CLUTCH_SLIDER:
                        rpm_e = omega_e * RADS_TO_RPM
                        if rpm_e < cfg.clutch.engage_rpm:
                            T_clutch_max = 0.0
                        else:
                            ramp = min(
                                1.0,
                                (
                                    (rpm_e - cfg.clutch.engage_rpm)
                                    / max(
                                        1.0,
                                        cfg.engine.redline_rpm - cfg.clutch.engage_rpm,
                                    )
                                )
                                ** 2,
                            )
                            T_clutch_max *= ramp

                    # July 3, 2026: reuse the raw curve torque computed at
                    # the top of this iteration — while the clutch is
                    # unlocked and not shifting, rpm was set to
                    # omega_e * RADS_TO_RPM and omega_e has not changed
                    # since, so engine_torque(omega_e * RADS_TO_RPM, t)
                    # returns the identical value (engine_torque is pure in
                    # (rpm, t)). Saves ~1 np.interp round-trip per slip step.
                    #
                    # July 10, 2026: apply the forced-induction multiplier to
                    # the crank torque driving the clutch (the slip branch
                    # previously used the RAW curve — turbo/SC/N2O were dead
                    # for the whole launch; a 1-bar turbo Hayabusa simmed
                    # 0.37 s slow vs its baked-curve twin).
                    #
                    # July 13, 2026 (epoch): ram-air + parasitic now applied
                    # here too, mirroring the locked branch — during clutch
                    # slip NA bikes previously got no ram-air recovery and
                    # paid no parasitic drag on the transmitted torque
                    # (July-10 review, epoch-gated item 3). This moves the
                    # pinned baselines; new pins + full weighted sweep ship
                    # with this epoch.
                    T_e_crank = (
                        T_e_curve
                        * self.ram_air_power_mult(v)
                        * self.forced_induction_torque_mult(rpm, t, P_boost)
                    )
                    if (
                        cfg.engine.dyno_curve is None
                        or not cfg.engine.dyno_curve.is_at_wheel
                    ) and omega_e > 10:
                        T_e_crank -= self.parasitic_power_loss(rpm) / omega_e

                    # Apr 27, 2026: rate-limited over-clutching for low-power
                    # bikes. Real launches: rider can pull clutch in beyond
                    # pure friction-matching, briefly drawing energy from
                    # engine inertia to accelerate the bike faster than
                    # steady-state engine torque allows. This was the missing
                    # mechanism causing the +1.84 s small-cc cluster bias.
                    # GATED on peak_power_hp < 60 so K5/R1/Hayabusa baselines
                    # (178/180/197 hp) are unaffected — they keep the legacy
                    # min(T_e_crank, T_clutch_max) behaviour.
                    # Dec 2026: the basket is on the engine side of the
                    # slipping plates but turns at crank speed / primary,
                    # so it counts as I_b / primary² here too.
                    I_e_local = (
                        cfg.engine.engine_inertia_kgm2 + cfg.basket_inertia_at_crank()
                    )
                    # Category-flavoured over-clutching dispatch.
                    # Reads tier knobs from self._profile (set in _precompute).
                    # Profile.over_clutch_factor==0 reproduces the pre-April-30
                    # legacy min(T_e_crank, T_clutch_max) behaviour for the
                    # litre-sport / cruiser clusters that don't need slip-launch.
                    prof = self._profile
                    if prof.over_clutch_factor > 0.0 and slip_speed > 0:
                        max_back_torque = prof.max_engine_decel_rads2 * max(
                            I_e_local, 0.001
                        )
                        headroom = max(0.0, T_clutch_max - abs(T_e_crank))
                        over_clutch_extra = min(
                            headroom * prof.over_clutch_factor, max_back_torque
                        )
                        T_transmitted = min(
                            abs(T_e_crank) + over_clutch_extra, T_clutch_max
                        )
                    else:
                        T_transmitted = min(abs(T_e_crank), T_clutch_max)
                    T_e = T_transmitted

                    I_e = I_e_local
                    T_net_engine = T_e_crank - T_transmitted
                    d_omega_e = T_net_engine / max(I_e, 0.001)
                    omega_prev = omega_e
                    omega_e += d_omega_e * dt
                    # Apr 27, 2026: during launch slip on low-power bikes, prevent
                    # engine RPM from dropping below peak_torque_rpm. Without this,
                    # over-clutching pulls engine into weak-power region and the
                    # ET goes UP not DOWN. Real riders modulate clutch to hold
                    # engine at peak_torque_rpm; this clamp models that. K5/R1/Busa
                    # bypass via peak_hp >= 60 gate above (their else branch keeps
                    # legacy min behaviour, no force on omega_e drop).
                    if prof.launch_floor_factor > 0.0:
                        # Cluster-aware launch RPM floor. 2-strokes pin at
                        # tuned_rpm (expansion-chamber resonance, above
                        # peak_torque_rpm); 4T pins at peak_torque_rpm.
                        if cfg.engine.stroke_type == 2 and cfg.engine.tuned_rpm:
                            floor_rpm = cfg.engine.tuned_rpm * prof.launch_floor_factor
                        else:
                            floor_rpm = (
                                cfg.engine.peak_torque_rpm * prof.launch_floor_factor
                            )
                        floor_omega = floor_rpm * RPM_TO_RADS
                        if omega_e < floor_omega:
                            # 2026-10 epoch: ENERGY-CONSISTENT floor. The old
                            # clamp reset omega_e to the floor after the
                            # over-clutch extra had already pulled it below,
                            # so that extra torque was delivered every step
                            # from nothing (no flywheel energy was ever
                            # spent — up to +100% "free" launch torque;
                            # audit 2026-10-23). A rider holding the engine
                            # at the floor can only pass on what the engine
                            # makes there plus the flywheel energy it gives
                            # up on the way down: the transmitted torque is
                            # the value that lands omega_e exactly on the
                            # floor (angular-momentum balance over the step).
                            # Below the floor (e.g. a launch that starts
                            # under it) the clutch opens and the engine revs
                            # up on its own torque.
                            T_floor = (
                                T_e_crank
                                + (omega_prev - floor_omega) * max(I_e, 0.001) / dt
                            )
                            if T_floor >= 0.0:
                                T_transmitted = T_floor
                                omega_e = floor_omega
                            else:
                                T_transmitted = 0.0
                                omega_e = omega_prev + T_e_crank / max(I_e, 0.001) * dt
                            T_e = T_transmitted
                    # min/max is value-identical to the former np.clip here
                    # (np.clip == minimum(hi, maximum(x, lo)); no arithmetic,
                    # so no float divergence) and skips the numpy scalar
                    # dispatch overhead on every slip step.
                    omega_e = min(max(omega_e, _idle_omega), _redline_omega_clip)
                    # The clutch heats by the torque it actually passes. When
                    # the wheelie or traction cap holds the drive force below
                    # what the engine offers, the rider is feeding less
                    # through the clutch, and only that share turns to heat.
                    # Until 2026-12 the heat was charged at full engine
                    # torque through the whole launch: a stock litre bike's
                    # clutch reached 500 C, faded to the 0.3 floor, and the
                    # engine then out-pulled it and ran away from the gearbox
                    # input, so the clutch locked later the MORE power the
                    # bike had (the K5 was quicker to 330 ft at Aamby Valley
                    # than at sea level). `_clutch_pass` is last step's
                    # delivered / offered drive force; 1.0 leaves the product
                    # bit-identical.
                    Q_clutch = T_transmitted * _clutch_pass * abs(slip_speed)

                dT_clutch = Q_clutch / max(1.0, cfg.clutch.thermal_mass_jk)
                T_clutch += dT_clutch * dt
            else:
                Q_clutch = 0.0

            # ── Wheel torque and drive force ──
            T_w = self.wheel_torque(T_e, gear)
            T_w = self.chain_torque_modifier(T_w, v, t)
            F_drive = T_w / max(r_eff, 0.01)
            F_drive_offered = F_drive
            # The wheel turns (1 + kappa) faster than the road passes under
            # it, so of the wheel power T_w * omega_wheel only 1 / (1 + kappa)
            # reaches the road as F_drive * v: the tyre's slip loss. It is
            # charged in full to chassis-dyno curves too, exactly as rolling
            # resistance is. Refunding the road slip to a dyno curve was
            # tried and rejected: thrust then FALLS as grip rises (less slip,
            # smaller refund), so track prep could slow a bike down.

            # ── Time-varying Cd*A from RiderDynamicsModel ──
            # Rider transitions from upright staging stance to tuck over
            # tuck_transition_time_s.  This replaces the fixed self.cd_a.
            cd_a_t = self._rider.cd_a(t)
            # Profile cd_floor (wired July 3, 2026): clamp malformed /
            # too-slippery effective Cd*A from below. 0.25 in every profile
            # today — below every catalog Cd — so this is a no-op guard
            # until a profile raises it (pinned by test_profile_knobs).
            if cd_a_t < _cd_a_floor:
                cd_a_t = _cd_a_floor

            # ── Weight transfer (iterative) ──
            # 2026-10 epoch: while the clutch slips the engine + basket are
            # integrated separately (omega_e above), so they are NOT part of
            # the vehicle's effective mass — counting them here as well was a
            # phantom ~53-74 kg in first gear on the references for the whole
            # launch (audit 2026-10-23). They rejoin once the clutch locks.
            if clutch_locked:
                m_eff = self.effective_mass(gear)
            else:
                m_eff = self._drivetrain.effective_mass_slipping(self.m_total)
            # Rider-dynamic Cd*A drag for this timestep. (A dead
            # `F_aero = self.aero_drag(v)` call sat here until July 3, 2026 —
            # its result was immediately overwritten by the line below, so
            # removing it is provably bit-identical; ~10k wasted pure-function
            # calls per run.)
            v_rel = v + _v_wind
            F_aero = _half_rho * max(0.0, v_rel) ** 2 * cd_a_t
            F_rr = self.rolling_resistance(v, T_tire)

            # ── Wheelie limit ──
            # 2026-10 epoch round 2: applied BEFORE the load transfer and the
            # traction check. The rider holds the front down by modulating
            # throttle / clutch, so the drive force the tyre has to carry is
            # the wheelie-capped one — and the rear load must be the one at
            # the acceleration the bike actually makes. (Applied after, the
            # traction cap was evaluated at the UNcapped demand's load
            # transfer: a rear load above the whole bike's weight.)
            a_wheelie = self.max_accel_before_wheelie(v, t, F_aero)
            # 2026-12 physics core: while the launch clutch is still
            # slipping the rider holds only `_launch_margin` of the ceiling
            # (clutch and throttle fed together from rest); once it has
            # locked, the bike is ridden to its own ceiling. A step already
            # below the capped ceiling (power-limited) is untouched. This
            # replaces the 2026-11 per-class margin over the first 60 ft.
            if not clutch_locked:
                a_wheelie = a_wheelie * _launch_margin
            if (F_drive - F_aero - F_rr) / m_eff > a_wheelie:
                F_drive = a_wheelie * m_eff + F_aero + F_rr

            a_est = (F_drive - F_aero - F_rr) / m_eff
            N_f, N_r = self.weight_transfer(a_est, v, t, F_aero)

            # ── Traction limit ──
            F_max_tire = self.tire_max_force(N_r, T_tire, v)
            if F_drive > F_max_tire:
                # July 13, 2026 (epoch): fixed-point refinement. The single
                # pass fed the cap a rear load computed from the UNCLAMPED
                # accel estimate — when traction-limited, weight transfer
                # (and therefore the cap itself) was overstated (wet K5:
                # +488 N mean rear load over the first 2 s ≈ 46% of static;
                # dry K5 clipped on 41% of steps — July-10 review item 2).
                # Two extra passes of (capped accel → weight transfer → cap)
                # converge the pair; the demand F_drive stays the slip-ratio
                # reference. Unclipped steps never enter this branch, so
                # their float stream is untouched.
                F_demand = F_drive
                F_cap = F_max_tire
                for _ in range(2):
                    a_cap = (F_cap - F_aero - F_rr) / m_eff
                    N_f, N_r = self.weight_transfer(a_cap, v, t, F_aero)
                    F_max_tire = self.tire_max_force(N_r, T_tire, v)
                    F_cap = min(F_demand, F_max_tire)
                # Continuous at the traction limit (2026-10 epoch): the slip
                # the tyre reports — and heats by — starts at its peak-force
                # slip and grows with the excess demand, capped at 0.3.
                # 2026-12 physics core: that peak is the Magic Formula's own
                # (it was a flat 0.05), and the wheel-speed slip `kappa` sits
                # AT the peak — the rider holds the tyre there; wheelspin past
                # it is not integrated.
                _kappa_ss = _slip_peak
                slip_ratio = min(
                    0.3,
                    _slip_peak + (F_demand - F_max_tire) / max(F_max_tire, 1.0) * 0.1,
                )
                F_drive = F_cap
            else:
                # Below the limit the slip follows the rising branch of the
                # tyre's Magic Formula curve (TireModel.slip_at, inlined).
                _util = abs(F_drive) / max(F_max_tire, 1.0)
                if _util >= 1.0:
                    slip_ratio = _slip_peak
                else:
                    _s = 1.0 - math.sqrt(1.0 - _util)
                    slip_ratio = _slip_lin * _util + _slip_span * (_s * _s * _s)
                _kappa_ss = slip_ratio if F_drive >= 0.0 else -slip_ratio
            # The wheel-speed slip follows the force over a relaxation length
            # of travel (TireModel.relaxation_length_m): a tyre has to
            # roll that far before its carcass has wound up to a new slip.
            # Implicit-Euler step of d(kappa)/dx = (kappa_ss - kappa) / sigma
            # — stable for any step size, plain arithmetic for the Rust core.
            _relax = v * dt / _slip_relax_m
            kappa = (kappa + _relax * _kappa_ss) / (1.0 + _relax)
            # Share of the offered drive force the caps let through (feeds
            # the clutch heat on the next step).
            if F_drive_offered > F_drive and F_drive_offered > 0.0:
                _clutch_pass = max(0.0, F_drive) / F_drive_offered
            else:
                _clutch_pass = 1.0

            # ── Net acceleration (including track gradient) ──
            a_net = (F_drive - F_aero - F_rr - self.F_gradient) / m_eff
            # July 13, 2026 (epoch): deceleration is allowed once the clutch
            # is locked — drag/RR genuinely slow the bike during gearshift
            # torque cuts (0.755 m/s of previously-unapplied drag loss across
            # the K5's own shifts) and let a top-speed overshoot decay
            # instead of holding inflated speed forever (July-10 review,
            # epoch-gated item 1). The max(0,·) clamp is kept while the
            # clutch slips: it is the launch anti-rollback guard (staging on
            # a gradient, pre-lock float noise), and the same condition
            # gates the RK4 stage clamps below.
            if not clutch_locked:
                a_net = max(0.0, a_net)
            # ── Factory speed limiter ──
            # At/above the limiter speed the ECU cuts drive: net acceleration
            # is clamped to <= 0 so v holds at the limiter (raw a_net > 0 →
            # exactly 0), while genuine deceleration above it (drag, shifts,
            # downhill overshoot decay) stays untouched. The same gate is
            # applied to the RK4 stages below at their stage velocities.
            if _v_limiter is not None and v >= _v_limiter:
                a_net = min(0.0, a_net)

            # ── Tire thermal update ──
            # 2026-10 epoch round 2: the rear tyre also heats from its share
            # (by normal load) of the rolling-resistance work F_rr·v — that
            # energy leaves the bike as tyre hysteresis heat.
            _N_sum = N_f + N_r
            Q_roll = F_rr * v * (N_r / _N_sum) if _N_sum > 0.0 else 0.0
            dT_tire = self.tire_thermal_rate(
                F_drive, v, slip_ratio, T_tire, cfg.environment.ambient_temp_c, Q_roll
            )
            T_tire += dT_tire * dt

            # ── Boost dynamics ──
            if cfg.forced_induction.is_boosted:
                dP = self.boost_dynamics(P_boost, rpm, t)
                P_boost += dP * dt
                P_boost = max(0.0, P_boost)

            # ── Fuel mass decrease ──
            fuel_burned += cfg.chassis.fuel_consumption_gs * dt / 1000.0
            self.m_total = cfg.chassis.total_mass_kg - fuel_burned

            # ── Adaptive step size (RK45 spirit) ──────────────────────────
            # During clutch-slip or shifting, dynamics are fast: keep dt_min.
            # Once locked and cruising, dynamics are smooth: allow dt_max.
            # Error is estimated by comparing the full RK4 step to the
            # first-order Euler step; if error is tiny, widen the step.
            if use_adaptive_dt and clutch_locked and not shifting:
                # Allow growth
                dt = min(_dt_max, dt * 1.25)
            elif use_adaptive_dt:
                dt = max(_dt_min, dt * 0.5)

            # ── Proper RK4 for position and velocity ──────────────────────
            # Forces are dominated by aerodynamic drag (∝ v²); we re-evaluate
            # F_aero at the RK4 midpoint/endpoint velocities to get correct
            # 4th-order accuracy.  Drive force and gradient are held constant
            # within the step (they change slowly relative to dt).
            #
            # July 3, 2026 micro-opt: the former _aero_at/_a_at closures were
            # ALLOCATED FRESH EVERY ITERATION (~10k function objects + 40k
            # dispatched calls per run). The stage evaluations are now
            # inlined with the exact same float expression order, so the
            # trajectory is bit-identical. k1 reuses a_net: a_net above is
            # literally max(0.0, (F_drive - F_aero(v) - F_rr - F_grad)/m_eff)
            # with the same post-clip F_drive — the identical expression the
            # old _a_at(v) recomputed.
            k1 = a_net
            v_q1 = v + 0.5 * dt * k1
            vr_q = v_q1 + _v_wind
            k2 = (
                F_drive - _half_rho * max(0.0, vr_q) ** 2 * cd_a_t - F_rr - _F_gradient
            ) / m_eff
            if not clutch_locked:
                k2 = max(0.0, k2)
            if _v_limiter is not None and v_q1 >= _v_limiter:
                k2 = min(0.0, k2)
            v_q2 = v + 0.5 * dt * k2
            vr_q = v_q2 + _v_wind
            k3 = (
                F_drive - _half_rho * max(0.0, vr_q) ** 2 * cd_a_t - F_rr - _F_gradient
            ) / m_eff
            if not clutch_locked:
                k3 = max(0.0, k3)
            if _v_limiter is not None and v_q2 >= _v_limiter:
                k3 = min(0.0, k3)
            v_q3 = v + dt * k3
            vr_q = v_q3 + _v_wind
            k4 = (
                F_drive - _half_rho * max(0.0, vr_q) ** 2 * cd_a_t - F_rr - _F_gradient
            ) / m_eff
            if not clutch_locked:
                k4 = max(0.0, k4)
            if _v_limiter is not None and v_q3 >= _v_limiter:
                k4 = min(0.0, k4)
            v_new = v + (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
            # Position uses the velocity Simpsons-rule estimate
            x_new = x + (dt / 6.0) * (v + 2.0 * v_q1 + 2.0 * v_q2 + v_q3)

            # ── Store outputs ──
            out_t[step] = t
            out_x[step] = x
            out_v[step] = v
            out_a[step] = a_net / G
            out_rpm[step] = rpm
            out_gear[step] = gear + 1
            out_slip[step] = slip_ratio
            out_trac[step] = min(1.0, F_drive / max(F_max_tire, 1.0)) * 100.0
            out_Nf[step] = N_f
            out_Nr[step] = N_r
            out_Fd[step] = F_drive
            out_Fdrag[step] = F_aero
            out_Frr[step] = F_rr
            out_Ttire[step] = T_tire
            out_Tclutch[step] = T_clutch
            out_Pboost[step] = P_boost / 1e5
            out_power[step] = F_drive * v / 1000.0
            out_reff[step] = r_eff

            # Advance state — guard against NaN/inf from numerical issues
            if not (np.isfinite(v_new) and np.isfinite(x_new)):
                import logging

                logging.getLogger(__name__).error(
                    "NaN/inf in physics state at t=%.4fs, step=%d. "
                    "v_new=%.6f, x_new=%.6f, F_drive=%.2f, F_aero=%.2f. "
                    "Breaking simulation early.",
                    t,
                    step,
                    v_new,
                    x_new,
                    F_drive,
                    F_aero,
                )
                break
            v = max(0.05, v_new)  # 0.05 m/s = 0.18 km/h minimum (avoids RPM divergence)
            x = x_new
            t += dt
            step += 1

        # Store final state (the step that crossed the finish line)
        if step < n_max and x >= x_end:
            out_t[step] = t
            out_x[step] = x
            out_v[step] = v
            out_a[step] = a_net / G
            out_rpm[step] = rpm
            out_gear[step] = gear + 1
            out_slip[step] = slip_ratio
            out_trac[step] = min(1.0, F_drive / max(F_max_tire, 1.0)) * 100.0
            out_Nf[step] = N_f
            out_Nr[step] = N_r
            out_Fd[step] = F_drive
            out_Fdrag[step] = F_aero
            out_Frr[step] = F_rr
            out_Ttire[step] = T_tire
            out_Tclutch[step] = T_clutch
            out_Pboost[step] = P_boost / 1e5
            out_power[step] = F_drive * v / 1000.0
            out_reff[step] = r_eff
            step += 1

        # Trim arrays
        out_t = out_t[:step]
        out_x = out_x[:step]
        out_v = out_v[:step]
        out_a = out_a[:step]

        result = SimResult(
            dt=dt,
            t=out_t,
            x=out_x,
            v=out_v,
            a=out_a,
            rpm=out_rpm[:step],
            gear=out_gear[:step],
            slip=out_slip[:step],
            traction_pct=out_trac[:step],
            N_front=out_Nf[:step],
            N_rear=out_Nr[:step],
            F_drive=out_Fd[:step],
            F_drag=out_Fdrag[:step],
            F_rr=out_Frr[:step],
            T_tire=out_Ttire[:step],
            T_clutch=out_Tclutch[:step],
            P_boost=out_Pboost[:step],
            power_kw=out_power[:step],
            r_eff=out_reff[:step],
            rollout_m=rollout_m,
        )
        result.extract_splits()
        # Restore original mass for engine reuse
        self.m_total = self.cfg.chassis.total_mass_kg
        return result

    # ═══════════════════════════════════════════
    # TOP SPEED / LAND SPEED RECORD MODE
    # ═══════════════════════════════════════════

    def run_top_speed(
        self,
        max_time: float = TOPSPEED_MAX_TIME_S,
        max_distance: float = TOPSPEED_MAX_DISTANCE_M,
        plateau_accel: float = TOPSPEED_PLATEAU_ACCEL,
        plateau_window_s: float = TOPSPEED_PLATEAU_WINDOW_S,
        progress_cb=None,
        rollout_m: float = ROLLOUT_M,
    ) -> "TopSpeedResult":
        """
        Run simulation until terminal velocity is reached.

        Terminal = longitudinal acceleration stays below ``plateau_accel``
        (m/s^2) for at least ``plateau_window_s`` seconds. Hard-bounded by
        ``max_time`` and ``max_distance`` to catch degenerate cases.

        Returns a TopSpeedResult with terminal velocity, time/distance to
        reach it, and the full trajectory for plotting. Time / distance to
        terminal are measured from REST; the standing-distance ``lsr_splits``
        use the same start-beam timing convention as run()'s splits
        (``rollout_m``; see SimResult.split_at).
        """
        sim = self.run(
            distance=max_distance,
            max_time=max_time,
            use_adaptive_dt=True,
            progress_cb=progress_cb,
            rollout_m=rollout_m,
        )

        # Convert |a| (in g) back to m/s^2
        a_ms2 = np.abs(sim.a) * G

        # Find the first stretch of samples that stays below plateau_accel
        # for plateau_window_s of SIMULATED TIME.  The window must be
        # measured on sim.t, not in sample counts: run() uses adaptive dt
        # here, so samples are non-uniformly spaced (0.5–5 ms) and SimResult
        # .dt only records the final step size.  The old count-based window
        # (plateau_window_s / sim.dt samples) shrank to ~0.15 s of real time
        # wherever dt had adapted down — a single 160 ms gearshift (~300
        # fine-grained samples of zero net accel while torque is cut)
        # satisfied it, so /api/simulate/topspeed reported "terminal
        # velocity reached" at the first shift (e.g. 84 m into a 300 km/h
        # run) instead of at the actual aero plateau.
        terminal_idx = len(sim.v) - 1  # fallback: last sample
        found_plateau = False
        if len(a_ms2) > 1:
            below = a_ms2 < plateau_accel
            padded = np.concatenate(([False], below, [False])).astype(np.int8)
            edges = np.diff(padded)
            run_starts = np.flatnonzero(edges == 1)
            run_ends = np.flatnonzero(edges == -1) - 1  # inclusive
            for s, e in zip(run_starts, run_ends):
                if sim.t[e] - sim.t[s] >= plateau_window_s:
                    terminal_idx = int(s)
                    found_plateau = True
                    break

        # Peak velocity across the entire run (the number we quote as "top speed")
        peak_idx = int(np.argmax(sim.v))
        terminal_v = float(sim.v[peak_idx])

        # Time / distance to *first enter* the plateau (when acceleration
        # first falls below the threshold and stays there). Falls back to
        # peak-V time if no plateau was detected.
        reached = found_plateau
        reach_idx = terminal_idx if reached else peak_idx
        terminal_t = float(sim.t[reach_idx])
        terminal_x = float(sim.x[reach_idx])
        terminal_power_kw = (
            float(sim.power_kw[peak_idx]) if len(sim.power_kw) > peak_idx else 0.0
        )
        terminal_gear = int(sim.gear[peak_idx]) if len(sim.gear) > peak_idx else 0
        terminal_rpm = float(sim.rpm[peak_idx]) if len(sim.rpm) > peak_idx else 0.0

        # Split times at standard LSR distances (1/4, 1/2, 1 km, 1 mile, 2 mile)
        lsr_splits = {}
        for label, d in [
            ("quarter_mile", QUARTER_MILE_M),
            ("half_mile", 804.672),
            ("one_km", ONE_KM_M),
            ("one_mile", ONE_MILE_M),
            ("two_mile", 3218.688),
        ]:
            # Same start-beam convention (and interpolation) as run()'s splits,
            # so lsr_splits["quarter_mile"] agrees with SimResult.time_quarter.
            hit = sim.split_at(d)
            if hit is not None:
                lsr_splits[label] = {"time_s": float(hit[0]), "speed_ms": float(hit[1])}

        return TopSpeedResult(
            terminal_velocity_ms=terminal_v,
            time_to_terminal_s=terminal_t,
            distance_to_terminal_m=terminal_x,
            terminal_power_kw=terminal_power_kw,
            terminal_gear=terminal_gear,
            terminal_rpm=terminal_rpm,
            lsr_splits=lsr_splits,
            reached_plateau=reached,
            full_sim=sim,
        )

    def run_distance(
        self,
        distance_m: float,
        max_time: float = TOPSPEED_MAX_TIME_S,
        rollout_m: float = ROLLOUT_M,
    ) -> SimResult:
        """
        Run simulation to an arbitrary target distance — used for LSR
        events: standing mile (1609 m), standing km (1000 m), 1/2 mile (804 m),
        Bonneville short course (3218 m), etc. The run ends at the finish
        line x = distance_m; read the timed result (from the start beam) with
        ``SimResult.split_at(distance_m)``.
        """
        return self.run(
            distance=distance_m,
            max_time=max_time,
            use_adaptive_dt=True,
            rollout_m=rollout_m,
        )


@dataclass
class TopSpeedResult:
    """
    Output of MotoQuantEngine.run_top_speed().

    All velocities in m/s; multiply by 3.6 for km/h, 2.23694 for mph.
    """

    terminal_velocity_ms: float
    time_to_terminal_s: float
    distance_to_terminal_m: float
    terminal_power_kw: float
    terminal_gear: int
    terminal_rpm: float
    lsr_splits: dict  # {"one_mile": {"time_s":..., "speed_ms":...}, ...}
    reached_plateau: bool  # False = hit max_time/distance before terminaling
    full_sim: SimResult  # for plotting v(t), RPM(t), etc.

    @property
    def terminal_velocity_kmh(self) -> float:
        return self.terminal_velocity_ms * 3.6

    @property
    def terminal_velocity_mph(self) -> float:
        return self.terminal_velocity_ms * 2.23694
