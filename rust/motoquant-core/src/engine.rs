//! The run loop — a float-op-for-float-op transliteration of
//! `MotoQuantEngine.run()` (motoquant/physics.py) and the sub-model methods it
//! calls (motoquant/submodels/*.py, models.py helpers).
//!
//! Rules that keep it bit-identical with Python:
//! * every binary expression is evaluated in Python's left-to-right order
//!   (`a * b * c` is `(a * b) * c`), never re-associated or fused;
//! * every `**` goes through [`fmath::pow`] (C `pow`, see fmath.rs);
//! * Python `max(a, b)` / `min(a, b)` keep their argument-order semantics
//!   ([`py_max`] / [`py_min`]: the first argument wins ties and NaN-vs-number
//!   comparisons that are false);
//! * loop invariants come pre-resolved from Python (config.rs), so no Python
//!   property is re-derived here.

use crate::config::{BoostType, Curve, ResolvedConfig};
use crate::error::{py_float_repr, SimError};
use crate::fmath::{self, ExpImpl};

/// Hard ceiling on stored samples per run (~70 simulated minutes at 1 ms;
/// 4.2 M samples × 18 channels × 8 B ≈ 604 MB). Python sizes its output with
/// `np.zeros(int(max_time / dt) + 1)` and raises `MemoryError` when that
/// cannot be allocated; the native engine instead grows its buffers on demand
/// and returns a `MemoryError`-kind error once a run would store more than
/// this many samples — never an allocator abort that kills the host process.
/// The longest legitimate request (API top speed: 120 s adaptive, ≤ 240 k
/// samples) is ~17× below it. Also keeps the wasm result's u32 length field
/// from overflowing.
pub const MAX_SAMPLES: usize = 1 << 22;

/// Library-level ceilings on a single run, mirroring `physics.py`
/// (`MAX_RUN_DISTANCE_M` / `MAX_RUN_TIME_S`). `run()` rejects a non-finite,
/// non-positive or larger `distance` / `max_time` with a `ValueError`-kind
/// error and the same message as Python, before anything is allocated. At the
/// default 1 ms step the time ceiling is 600 k samples, 7x under
/// `MAX_SAMPLES`; the sample cap still guards a tiny `dt`.
pub const MAX_RUN_DISTANCE_M: f64 = 1.0e6;
pub const MAX_RUN_TIME_S: f64 = 600.0;

/// Samples reserved up front (a 26 s quarter-mile needs 26,001). Beyond this
/// the buffers double on demand via `try_reserve`.
const PREALLOC_SAMPLES: usize = 1 << 18;

const _: () = assert!(MAX_SAMPLES * 18 * 8 < u32::MAX as usize - (1 << 20));

/// Python `max(a, b)`: returns `a` unless `b > a`.
#[inline(always)]
pub fn py_max(a: f64, b: f64) -> f64 {
    if b > a {
        b
    } else {
        a
    }
}

/// Python `min(a, b)`: returns `a` unless `b < a`.
#[inline(always)]
pub fn py_min(a: f64, b: f64) -> f64 {
    if b < a {
        b
    } else {
        a
    }
}

/// All per-step output channels of `SimResult` (struct of arrays).
#[derive(Debug, Clone, Default)]
pub struct Channels {
    pub t: Vec<f64>,
    pub x: Vec<f64>,
    pub v: Vec<f64>,
    pub a: Vec<f64>,
    pub rpm: Vec<f64>,
    pub gear: Vec<i64>,
    pub slip: Vec<f64>,
    pub traction_pct: Vec<f64>,
    pub n_front: Vec<f64>,
    pub n_rear: Vec<f64>,
    pub f_drive: Vec<f64>,
    pub f_drag: Vec<f64>,
    pub f_rr: Vec<f64>,
    pub t_tire: Vec<f64>,
    pub t_clutch: Vec<f64>,
    pub p_boost: Vec<f64>,
    pub power_kw: Vec<f64>,
    pub r_eff: Vec<f64>,
}

/// Float channel names in output order (gear is reported separately as i64).
pub const FLOAT_CHANNELS: [&str; 17] = [
    "t", "x", "v", "a", "rpm", "slip", "traction_pct", "N_front", "N_rear", "F_drive",
    "F_drag", "F_rr", "T_tire", "T_clutch", "P_boost", "power_kw", "r_eff",
];

fn try_grow<T>(v: &mut Vec<T>, additional: usize) -> Result<(), SimError> {
    v.try_reserve(additional).map_err(|e| {
        SimError::memory(format!(
            "native engine could not allocate output buffers ({e}); \
             lower max_time"
        ))
    })
}

impl Channels {
    /// Reserve room for `additional` more samples in every channel without
    /// ever aborting on allocation failure. Returns the new common capacity.
    fn try_reserve(&mut self, additional: usize) -> Result<usize, SimError> {
        try_grow(&mut self.t, additional)?;
        try_grow(&mut self.x, additional)?;
        try_grow(&mut self.v, additional)?;
        try_grow(&mut self.a, additional)?;
        try_grow(&mut self.rpm, additional)?;
        try_grow(&mut self.gear, additional)?;
        try_grow(&mut self.slip, additional)?;
        try_grow(&mut self.traction_pct, additional)?;
        try_grow(&mut self.n_front, additional)?;
        try_grow(&mut self.n_rear, additional)?;
        try_grow(&mut self.f_drive, additional)?;
        try_grow(&mut self.f_drag, additional)?;
        try_grow(&mut self.f_rr, additional)?;
        try_grow(&mut self.t_tire, additional)?;
        try_grow(&mut self.t_clutch, additional)?;
        try_grow(&mut self.p_boost, additional)?;
        try_grow(&mut self.power_kw, additional)?;
        try_grow(&mut self.r_eff, additional)?;
        Ok(self.min_capacity())
    }

    fn min_capacity(&self) -> usize {
        let caps = [
            self.t.capacity(),
            self.x.capacity(),
            self.v.capacity(),
            self.a.capacity(),
            self.rpm.capacity(),
            self.gear.capacity(),
            self.slip.capacity(),
            self.traction_pct.capacity(),
            self.n_front.capacity(),
            self.n_rear.capacity(),
            self.f_drive.capacity(),
            self.f_drag.capacity(),
            self.f_rr.capacity(),
            self.t_tire.capacity(),
            self.t_clutch.capacity(),
            self.p_boost.capacity(),
            self.power_kw.capacity(),
            self.r_eff.capacity(),
        ];
        caps.into_iter().min().unwrap_or(0)
    }

    pub fn len(&self) -> usize {
        self.t.len()
    }

    pub fn is_empty(&self) -> bool {
        self.t.is_empty()
    }

    fn pop(&mut self) {
        self.t.pop();
        self.x.pop();
        self.v.pop();
        self.a.pop();
        self.rpm.pop();
        self.gear.pop();
        self.slip.pop();
        self.traction_pct.pop();
        self.n_front.pop();
        self.n_rear.pop();
        self.f_drive.pop();
        self.f_drag.pop();
        self.f_rr.pop();
        self.t_tire.pop();
        self.t_clutch.pop();
        self.p_boost.pop();
        self.power_kw.pop();
        self.r_eff.pop();
    }

    /// Float channels in [`FLOAT_CHANNELS`] order.
    pub fn float_channels(&self) -> [&Vec<f64>; 17] {
        [
            &self.t,
            &self.x,
            &self.v,
            &self.a,
            &self.rpm,
            &self.slip,
            &self.traction_pct,
            &self.n_front,
            &self.n_rear,
            &self.f_drive,
            &self.f_drag,
            &self.f_rr,
            &self.t_tire,
            &self.t_clutch,
            &self.p_boost,
            &self.power_kw,
            &self.r_eff,
        ]
    }
}

/// Result of [`Engine::run`]: channels + the loop's final `dt`.
#[derive(Debug, Clone, Default)]
pub struct RunOutput {
    pub dt: f64,
    pub ch: Channels,
    /// True when the NaN/inf guard broke the loop (Python logs an error).
    pub nan_break: bool,
    /// Integration steps executed (diagnostics / benchmarks).
    pub steps: u64,
}

/// Engine bound to one resolved config.
pub struct Engine<'a> {
    c: &'a ResolvedConfig,
    exp_impl: ExpImpl,
    g: f64,
    rpm_to_rads: f64,
    rads_to_rpm: f64,
    half_rho: f64,
    idle_half: f64,
    /// `eng.redline_rpm * REV_LIMITER_CUT_FACTOR` (constants.py, 1.04).
    redline_cut: f64,
    /// `rpm_cut - eng.redline_rpm` (the soft-cut taper width).
    taper_width: f64,
}

/// constants.REV_LIMITER_CUT_FACTOR — full ignition cut at this × redline.
pub const REV_LIMITER_CUT_FACTOR: f64 = 1.04;
/// constants.N2O_MIN_RPM — the lowest rpm at which a nitrous shot is armed
/// (the makers' "never below 3,000 rpm", 2026-12-15 mod audit).
pub const N2O_MIN_RPM: f64 = 3000.0;

// constants.py TYRE HEAT BALANCE — McAdams forced convection
// h = max(5.7, 7.2 |v|^0.78) W/(m² K) (2026-10 epoch round 2).
pub const CONV_H_STILL_AIR: f64 = 5.7;
pub const CONV_H_COEFF: f64 = 7.2;
pub const CONV_H_EXP: f64 = 0.78;

impl<'a> Engine<'a> {
    pub fn new(c: &'a ResolvedConfig) -> Result<Engine<'a>, SimError> {
        c.validate()?;
        let exp_impl = ExpImpl::parse(&c.exp_impl).ok_or("bad exp_impl")?;
        Ok(Engine {
            c,
            exp_impl,
            g: c.constants.g,
            rpm_to_rads: c.constants.rpm_to_rads,
            rads_to_rpm: c.constants.rads_to_rpm,
            // `_half_rho = 0.5 * self.rho`
            half_rho: 0.5 * c.env.rho,
            // EngineModel.torque: `eng.idle_rpm * 0.5`,
            // `rpm_cut = eng.redline_rpm * REV_LIMITER_CUT_FACTOR`,
            // `(rpm_cut - eng.redline_rpm)`.
            idle_half: c.engine.idle_rpm * 0.5,
            redline_cut: c.engine.redline_rpm * REV_LIMITER_CUT_FACTOR,
            taper_width: c.engine.redline_rpm * REV_LIMITER_CUT_FACTOR - c.engine.redline_rpm,
        })
    }

    // ── models.py: EngineParams.get_torque ────────────────────────────────
    pub fn get_torque(&self, rpm: f64) -> f64 {
        match &self.c.engine.curve {
            Curve::Dyno { rpm: xp, torque_nm } => crate::interp::np_interp(rpm, xp, torque_nm),
            Curve::Parabolic {
                idle_rpm,
                redline_rpm,
                peak_torque_rpm,
                peak_torque_nm,
            } => {
                let rpm_range = redline_rpm - idle_rpm;
                if rpm_range <= 0.0 {
                    return 0.0;
                }
                let x = (rpm - peak_torque_rpm) / (rpm_range * 0.6);
                py_max(0.0, peak_torque_nm * (1.0 - x * x))
            }
            Curve::TwoStroke {
                idle_rpm,
                // 2026-10 epoch: unused — the 2T rev-limiter cliff moved out
                // of the curve into engine_torque's soft cut.
                redline_rpm: _,
                tuned_rpm,
                cylinders,
                displacement_cc,
                powervalve,
                peak_torque_nm,
            } => {
                if rpm < idle_rpm * 1.05 {
                    return 0.0;
                }
                let tuned = *tuned_rpm;
                let cyls = *cylinders;
                let (band_lo, band_hi, baseline) = if *powervalve {
                    (0.18, 0.12, 0.20)
                } else if cyls >= 3 {
                    (0.55, 0.30, 0.50)
                } else if cyls == 2 {
                    (0.30, 0.15, 0.25)
                } else if cyls == 1 && matches!(displacement_cc, Some(d) if *d < 200.0) {
                    (0.35, 0.25, 0.35)
                } else {
                    (0.25, 0.15, 0.25)
                };
                let x = if rpm <= tuned {
                    (tuned - rpm) / py_max(1.0, tuned * band_lo)
                } else {
                    (rpm - tuned) / py_max(1.0, tuned * band_hi)
                };
                // math.exp(-1.5 * x * x)
                let mut factor = fmath::exp_libm(-1.5 * x * x);
                factor = py_max(baseline, factor);
                // 2026-10 epoch: no rev-limiter cliff here any more — the
                // limiter lives only in engine_torque (soft cut).
                peak_torque_nm * factor
            }
        }
    }

    // ── submodels/engine.py: EngineModel.torque ───────────────────────────
    #[inline]
    pub fn engine_torque(&self, rpm: f64) -> f64 {
        let e = &self.c.engine;
        if rpm < self.idle_half {
            return 0.0;
        }
        // Soft-cut rev limiter (2026-10 epoch): full cut at/above rpm_cut,
        // linear taper between redline and rpm_cut.
        if rpm >= self.redline_cut {
            return 0.0;
        }
        let mut t_base = self.get_torque(rpm);
        if e.at_wheel {
            t_base /= e.eta_dt;
        }
        let mut t_corr = t_base * e.power_correction;
        let temp = e.coolant_temp_c;
        if temp < 70.0 {
            t_corr *= 0.97;
        } else if temp > 100.0 {
            t_corr *= 0.99;
        }
        if rpm > e.redline_rpm {
            t_corr *= (self.redline_cut - rpm) / self.taper_width;
        }
        t_corr
    }

    // ── submodels/aero.py ─────────────────────────────────────────────────
    #[inline]
    pub fn ram_air_power_mult(&self, v: f64) -> f64 {
        let eta = self.c.aero.ram_air_efficiency;
        let v_rel = v + self.c.env.v_wind;
        if eta <= 0.0 || v_rel < 20.0 {
            return 1.0;
        }
        let rho = self.c.env.rho;
        let p_ram = 0.5 * rho * fmath::sq(v_rel) * eta;
        let mut p_atm = rho * 287.058 * (self.c.env.ambient_temp_c + 273.15);
        if p_atm <= 0.0 {
            p_atm = 101325.0;
        }
        let k_ram = 0.5;
        1.0 + k_ram * p_ram / p_atm
    }

    #[inline]
    pub fn aero_lift(&self, v: f64) -> f64 {
        let v_rel = v + self.c.env.v_wind;
        if v_rel <= 0.0 {
            return 0.0;
        }
        0.5 * self.c.env.rho * fmath::sq(v_rel) * self.c.aero.cl * self.c.aero.frontal_area_m2
    }

    // ── submodels/forced_induction.py ─────────────────────────────────────
    #[inline]
    pub fn fi_torque_mult(&self, rpm: f64, t: f64, p_boost: f64) -> f64 {
        let fi = &self.c.fi;
        match fi.boost_type {
            BoostType::Na => 1.0,
            BoostType::Turbo => {
                let mut p_atm = self.c.env.rho * 287.058 * (self.c.env.ambient_temp_c + 273.15);
                if p_atm <= 0.0 {
                    p_atm = 101325.0;
                }
                let mut boost_ratio = 1.0 + p_boost / p_atm;
                // 2026-10 epoch: charge-temp penalty always applies; no
                // intercooler == eta_ic 0 (the full penalty).
                let eta_ic = if fi.intercooler { fi.intercooler_effectiveness } else { 0.0 };
                let temp_penalty = 1.0 - 0.02 * (1.0 - eta_ic) * (p_boost / 100000.0);
                boost_ratio *= py_max(0.90, temp_penalty);
                boost_ratio
            }
            BoostType::ScRoots | BoostType::ScCentrifugal => {
                let p_atm = 101325.0;
                1.0 + p_boost / p_atm
            }
            BoostType::N2o => {
                // Armed only inside the makers' window (constants.N2O_MIN_RPM,
                // 2026-12-15): from 3,000 rpm up to redline, never on the
                // limiter; 0 s ramp = no progressive controller (instant on).
                if rpm < N2O_MIN_RPM || rpm > self.c.engine.redline_rpm {
                    return 1.0;
                }
                let ramp = if fi.n2o_ramp_duration_s > 0.0 {
                    py_min(1.0, t / py_max(0.1, fi.n2o_ramp_duration_s))
                } else {
                    1.0
                };
                let hp_add = fi.n2o_hp_per_stage * fi.n2o_stages * ramp;
                let t_base = self.get_torque(rpm);
                if t_base > 0.0 {
                    let t_add = hp_add * 745.7 / (rpm * self.rpm_to_rads);
                    return 1.0 + t_add / t_base;
                }
                1.0
            }
        }
    }

    #[inline]
    pub fn boost_rate(&self, p_boost: f64, rpm: f64) -> f64 {
        let fi = &self.c.fi;
        match fi.boost_type {
            BoostType::Turbo => {
                let p_target = fi.target_boost_bar * 1e5;
                let tau = fi.turbo_spool_time_s;
                (p_target - p_boost) / py_max(tau, 0.05)
            }
            BoostType::ScCentrifugal => {
                let rpm_frac = rpm / py_max(1.0, self.c.engine.redline_rpm);
                let p_target = fi.target_boost_bar * 1e5 * fmath::sq(rpm_frac);
                (p_target - p_boost) / 0.1
            }
            BoostType::ScRoots => {
                let p_target = fi.target_boost_bar * 1e5;
                (p_target - p_boost) / 0.05
            }
            _ => 0.0,
        }
    }

    // ── submodels/parasitic.py + models.py ParasiticParams ────────────────
    #[inline]
    pub fn parasitic_power_loss(&self, rpm: f64) -> f64 {
        let p = &self.c.parasitic;
        let rpm_frac = rpm / py_max(1.0, self.c.engine.redline_rpm);
        let mut total = 0.0;
        if p.alternator_present {
            total += p.alternator_power_w;
        }
        if !p.water_pump_electric {
            total += 350.0 * rpm_frac;
        }
        total += p.oil_pump_power_w * rpm_frac;
        total += p.valve_train_power_w * rpm_frac;
        total -= p.parasitic_delta_hp * 745.7;
        py_max(0.0, total) * p.mult
    }

    // ── submodels/tire.py ─────────────────────────────────────────────────
    #[inline]
    pub fn tire_effective_radius(&self, omega_w: f64) -> f64 {
        let tr = &self.c.tire;
        let delta_r = tr.growth_coeff * fmath::sq(omega_w) * tr.rear_rolling_radius_m;
        tr.rear_rolling_radius_m + delta_r
    }

    #[inline]
    pub fn tire_friction_coeff(&self, n_rear: f64, t_tire: f64) -> f64 {
        let tr = &self.c.tire;
        let mu_base = tr.mu_peak;
        let mut mu_load = mu_base * (1.0 - tr.load_sensitivity_k * n_rear);
        mu_load = py_max(0.3, mu_load);
        let sigma_t = 25.0;
        let t_opt = tr.optimal_temp_c;
        // np.exp(-(((T_tire - T_opt) / sigma_T) ** 2))
        let mut thermal_factor = self.exp_impl.exp(-fmath::sq((t_tire - t_opt) / sigma_t));
        if t_tire > tr.reversion_temp_c {
            let reversion_penalty = 1.0 - 0.01 * (t_tire - tr.reversion_temp_c);
            thermal_factor *= py_max(0.3, reversion_penalty);
        }
        let mu_thermal = mu_load * (0.85 + 0.15 * thermal_factor);
        let t_tire_k = t_tire + 273.15;
        let p_ratio = t_tire_k / py_max(tr.t_ref_k, 250.0);
        let pressure_grip_factor = py_min(1.0, fmath::pow(1.0 / py_max(p_ratio, 1.0), 0.3));
        let mu_pressure = mu_thermal * pressure_grip_factor;
        mu_pressure * tr.mu_prep
    }

    #[inline]
    pub fn tire_max_force(&self, n_rear: f64, t_tire: f64) -> f64 {
        self.tire_friction_coeff(n_rear, t_tire) * n_rear
    }

    #[inline]
    pub fn tire_thermal_rate(
        &self,
        f_x: f64,
        v: f64,
        slip_ratio: f64,
        t_tire: f64,
        q_rolling: f64,
    ) -> f64 {
        let tr = &self.c.tire;
        let t_ambient = self.c.env.ambient_temp_c;
        let v_slip = (v * slip_ratio).abs();
        // 2026-10 epoch round 2: Blok partition of the slip heat into the
        // tread; McAdams convection over the tread band.
        let q_friction = tr.heat_partition * (f_x.abs() * v_slip);
        let h_conv = py_max(CONV_H_STILL_AIR, CONV_H_COEFF * fmath::pow(v.abs(), CONV_H_EXP));
        let q_conv = h_conv * tr.conv_area_m2 * (t_tire - t_ambient);
        let t_road = match self.c.env.t_road {
            Some(tr_) => tr_,
            None => t_ambient + 5.0,
        };
        let q_cond =
            tr.thermal_conductivity * (tr.contact_patch_cm2 * 1e-4) * (t_tire - t_road) / 0.005;
        (q_friction + q_rolling - q_conv - q_cond)
            / py_max(1.0, tr.tread_mass_kg * tr.specific_heat_rubber)
    }

    // ── submodels/rolling_resistance.py ───────────────────────────────────
    #[inline]
    pub fn rolling_resistance(&self, v: f64, t_tire: f64, m_total: f64) -> f64 {
        let tr = &self.c.tire;
        let mut crr = tr.crr_base + tr.crr_speed_coeff * fmath::sq(v);
        if t_tire > 30.0 {
            crr *= py_max(0.75, 1.0 + tr.crr_temp_coeff * (t_tire - 30.0));
        }
        crr * m_total * self.g * self.c.env.rr_multiplier
    }

    // ── models.py RiderParams.cog_offset ──────────────────────────────────
    #[inline]
    pub fn rider_cog_offset(&self, t: f64) -> f64 {
        let r = &self.c.rider;
        if t < 0.0 {
            return r.launch_forward_shift_mm / 1000.0;
        }
        if t < r.tuck_transition_time_s {
            let frac = t / r.tuck_transition_time_s;
            let forward = r.launch_forward_shift_mm / 1000.0;
            return forward * (1.0 - frac);
        }
        -0.03
    }

    // ── submodels/rider_dynamics.py ───────────────────────────────────────
    #[inline]
    pub fn rider_cd_a(&self, t: f64) -> f64 {
        let a = &self.c.aero;
        let frac = if t <= 0.0 {
            0.0
        } else if t >= a.transition_s {
            1.0
        } else {
            // math.sin((t / self._transition_s) * math.pi / 2.0) ** 2
            fmath::sq(fmath::sin((t / a.transition_s) * self.c.constants.pi / 2.0))
        };
        a.cd_a_upright * (1.0 - frac) + a.cd_a_full * frac
    }

    // ── submodels/weight_transfer.py ──────────────────────────────────────
    // Schema 4: system (bike + rider) CoG; the rider's body shift is scaled
    // by its mass share; drag adds its pitch moment F_aero·h.
    #[inline]
    pub fn weight_transfer(&self, accel: f64, v: f64, t: f64, m_total: f64, f_aero: f64) -> (f64, f64) {
        let ch = &self.c.chassis;
        let h = ch.cog_height_m;
        let l = ch.wheelbase_m;
        let rider_offset = self.rider_cog_offset(t) * ch.rider_shift_frac;
        let l_f_eff = ch.l_f - rider_offset;
        let l_r_eff = l - l_f_eff;
        let n_f_static = m_total * self.g * l_r_eff / l;
        let n_r_static = m_total * self.g * l_f_eff / l;
        let mut delta_n = (m_total * accel * h + f_aero * h) / l;
        let anti_squat_boost = 1.0 + (ch.anti_squat_frac - 1.0) * 0.15;
        delta_n *= anti_squat_boost;
        let f_lift = self.aero_lift(v);
        let n_f = n_f_static - delta_n - f_lift * 0.4;
        let n_r = n_r_static + delta_n - f_lift * 0.6;
        (py_max(0.0, n_f), py_max(0.0, n_r))
    }

    // ── submodels/wheelie.py ──────────────────────────────────────────────
    #[inline]
    pub fn max_accel_before_wheelie(&self, v: f64, t: f64, m_total: f64, f_aero: f64) -> f64 {
        let ch = &self.c.chassis;
        let l = ch.wheelbase_m;
        let h = ch.cog_height_m;
        let rider_offset = self.rider_cog_offset(t) * ch.rider_shift_frac;
        let l_f_eff = ch.l_f - rider_offset;
        let l_r_eff = l - l_f_eff;
        let mut a_wheelie = self.g * l_r_eff / h;
        let f_lift = self.aero_lift(v);
        if m_total > 0.0 {
            a_wheelie -= f_lift * 0.4 / (m_total * h / l);
            // Drag pitch moment (centre of pressure at the CoG height).
            a_wheelie -= f_aero / m_total;
        }
        if !self.c.wheelie.counter_rotating {
            a_wheelie *= 0.985;
        } else {
            a_wheelie *= 1.01;
        }
        if self.c.wheelie.wheelie_bar {
            let bar_ext = self.c.wheelie.bar_length_mm / 1000.0;
            let a_wheelie_bar = self.g * (l_r_eff + bar_ext) / h;
            a_wheelie = py_max(a_wheelie, a_wheelie_bar);
        }
        a_wheelie
    }

    // ── submodels/drivetrain.py ───────────────────────────────────────────
    #[inline]
    fn engine_rpm_from_speed(&self, v: f64, gear: usize, r_eff: f64) -> f64 {
        if r_eff <= 0.0 {
            return 0.0;
        }
        let omega_w = v / r_eff;
        let i_total = self.c.drivetrain.overall_ratios[gear];
        let omega_e = omega_w * i_total;
        omega_e * self.rads_to_rpm
    }

    #[inline]
    fn effective_mass(&self, gear: usize, m_total: f64) -> f64 {
        let m = &self.c.mass;
        m_total + m.m_rot_engine[gear] + m.m_rot_rear + m.m_rot_front
    }

    /// `DrivetrainModel.effective_mass_slipping` (2026-10 epoch): wheels only
    /// while the clutch slips — the engine + basket are integrated separately.
    #[inline]
    fn effective_mass_slipping(&self, m_total: f64) -> f64 {
        let m = &self.c.mass;
        m_total + m.m_rot_rear + m.m_rot_front
    }

    #[inline]
    fn chain_torque_modifier(&self, t_wheel: f64, v: f64, t: f64) -> f64 {
        if !self.c.drivetrain.chain {
            return t_wheel;
        }
        if v < 1.0 && t < 0.1 {
            let slack_factor = py_min(1.0, t / 0.05);
            return t_wheel * slack_factor;
        }
        t_wheel
    }

    /// `MotoQuantEngine.run(distance, max_time, use_adaptive_dt, rollout_m=...)`.
    ///
    /// The run integrates from rest at the start line to the finish line at
    /// `x = distance` (> `rollout_m`); splits are timed from the start beam
    /// at `x = rollout_m` by [`crate::splits`] (constants.ROLLOUT_M).
    pub fn run(
        &self,
        distance: f64,
        max_time: f64,
        use_adaptive_dt: bool,
        rollout_m: f64,
    ) -> Result<RunOutput, SimError> {
        // Python: `if not (rollout_m >= 0.0) or rollout_m == float("inf")`.
        if !(rollout_m >= 0.0) || rollout_m == f64::INFINITY {
            return Err(SimError::value(format!(
                "rollout_m must be finite and >= 0 (got {})",
                py_float_repr(rollout_m)
            )));
        }
        // Python: `if not (distance > rollout_m)` (also rejects NaN).
        if !(distance > rollout_m) {
            return Err(SimError::value(format!(
                "distance must be > rollout_m (got distance={}, rollout_m={})",
                py_float_repr(distance),
                py_float_repr(rollout_m)
            )));
        }
        // Python: `if not (distance <= MAX_RUN_DISTANCE_M)` (+inf, absurd).
        if !(distance <= MAX_RUN_DISTANCE_M) {
            return Err(SimError::value(format!(
                "distance must be finite and <= {} m (got distance={})",
                py_float_repr(MAX_RUN_DISTANCE_M),
                py_float_repr(distance)
            )));
        }
        // Python: `if not (0.0 < max_time <= MAX_RUN_TIME_S)` (also NaN).
        if !(0.0 < max_time && max_time <= MAX_RUN_TIME_S) {
            return Err(SimError::value(format!(
                "max_time must be finite and in (0, {}] s (got max_time={})",
                py_float_repr(MAX_RUN_TIME_S),
                py_float_repr(max_time)
            )));
        }
        let c = self.c;
        let g_const = self.g;
        let rpm_to_rads = self.rpm_to_rads;
        let rads_to_rpm = self.rads_to_rpm;
        let mut dt = c.dt;

        let dt_min = 0.0005;
        let dt_max = 0.005;
        // Schema 4 (epoch round 2): the finish line is `distance` from rest.
        let x_end = distance;

        let shift_rpms = &c.drivetrain.shift_rpms;
        let overall = &c.drivetrain.overall_ratios;

        let mut v: f64 = 0.001;
        let mut x: f64 = 0.0;
        let mut gear: usize = 0;
        let mut t_tire = c.tire.t_tire_launch;
        let mut t_clutch = c.clutch.t_clutch0;
        let mut p_boost = c.fi.p_boost0;
        let mut omega_e = c.launch.omega_e0;
        let mut r_eff = c.tire.rear_rolling_radius_m;
        let mut clutch_locked = false;
        let mut shifting = false;
        let mut shift_timer = 0.0;
        let mut shift_target_gear: usize = 0;
        let mut fuel_burned = 0.0;
        let mut m_total = c.mass.m_total0;

        let half_rho = self.half_rho;
        let v_wind = c.env.v_wind;
        let f_gradient = c.mass.f_gradient;
        let lock_thresh = c.launch.lock_thresh;
        let idle_omega = c.launch.idle_omega;
        let redline_omega_clip = c.launch.redline_omega_clip;
        let t_clutch_cap = c.clutch.t_cap;
        let top_gear_idx = overall.len() - 1;
        // Schema 6: share of the wheelie ceiling held while the launch
        // clutch slips.
        let launch_margin = c.wheelie.margin;
        let shift_time_s = c.drivetrain.shift_time_s;
        let cd_a_floor = c.aero.cd_a_floor;
        let v_limiter = c.drivetrain.v_limiter;
        let at_wheel = c.engine.at_wheel;
        let boosted = c.fi.boost_type != BoostType::Na;
        let mut t_e_curve = 0.0;
        // Schema 6: rear-tyre longitudinal slip, carried from one step to the
        // next. The driven wheel turns (1 + kappa) faster than the road speed.
        let mut kappa: f64 = 0.0;
        // Share of the torque the clutch could pass that the rear wheel took
        // on the previous step: 1.0 unless the wheelie or traction cap cut
        // the drive force. The clutch heats by the torque it passes
        // (physics.py, slip branch).
        let mut clutch_pass: f64 = 1.0;
        let slip_peak = c.tire.slip_peak;
        let slip_lin = c.tire.slip_lin;
        let slip_span = c.tire.slip_span;

        // n_max = int(max_time / dt) + 1, then np.zeros(n_max) — mirrored
        // exception-for-exception: int(nan) -> ValueError, int(±inf) ->
        // OverflowError, a negative n_max -> np.zeros' ValueError. (dt == 0
        // is refused by ResolvedConfig::validate as ZeroDivisionError.)
        // max_time is already validated above (0 < max_time <= 600) and dt by
        // ResolvedConfig::validate (> 0), so only a dt small enough to
        // overflow the quotient can still reach these branches.
        let q = max_time / dt;
        if q.is_nan() {
            return Err(SimError::value(format!(
                "cannot convert float NaN to integer (max_time={max_time}, dt={dt})"
            )));
        }
        if q.is_infinite() {
            return Err(SimError::overflow(format!(
                "cannot convert float infinity to integer (max_time={max_time}, dt={dt})"
            )));
        }
        // `as i64` truncates toward 0 like int() and saturates past ±2^63.
        let mut n_max: i64 = (q as i64).saturating_add(1);
        if n_max < 0 {
            return Err(SimError::value(format!(
                "negative dimensions are not allowed (max_time={max_time}, dt={dt})"
            )));
        }
        let mut ch = Channels::default();
        let mut room = ch
            .try_reserve((n_max as u64).min(PREALLOC_SAMPLES as u64) as usize)?
            .min(MAX_SAMPLES);
        let dt0 = dt;
        let over_cap = move || {
            SimError::memory(format!(
                "native engine refuses to store more than {MAX_SAMPLES} samples \
                 (max_time={max_time}, dt={dt0}, distance={distance}); lower max_time"
            ))
        };

        let mut step: i64 = 0;
        let mut t: f64 = 0.0;
        let mut nan_break = false;

        // Values carried out of the last iteration for the final-step store.
        let mut a_net = 0.0;
        let mut rpm = 0.0;
        let mut slip_ratio = 0.0;
        let mut f_drive = 0.0;
        let mut f_max_tire = 0.0;
        let mut n_f = 0.0;
        let mut n_r = 0.0;
        let mut f_aero = 0.0;
        let mut f_rr = 0.0;
        let mut ran_once = false;

        while x < x_end && t < max_time && step < n_max - 1 {
            ran_once = true;
            // Step-budget growth (adaptive mode only).
            if use_adaptive_dt && step >= n_max - 2 {
                n_max = n_max.saturating_mul(2);
            }

            // ── Current RPM and wheel speed ──
            let mut omega_w = v / py_max(r_eff, 0.15);
            r_eff = self.tire_effective_radius(omega_w);
            omega_w = v / py_max(r_eff, 0.15);

            // Driven-wheel surface speed: road speed plus the tyre's slip.
            let v_drv = v * (1.0 + kappa);
            if clutch_locked {
                rpm = self.engine_rpm_from_speed(v_drv, gear, r_eff);
                omega_e = rpm * rpm_to_rads;
            } else {
                rpm = omega_e * rads_to_rpm;
            }

            // ── Shift logic ──
            if shifting {
                shift_timer -= dt;
                if shift_timer <= 0.0 {
                    gear = shift_target_gear;
                    shifting = false;
                    rpm = self.engine_rpm_from_speed(v_drv, gear, r_eff);
                    omega_e = rpm * rpm_to_rads;
                }
            }
            if !shifting && clutch_locked && rpm >= shift_rpms[gear] && gear < top_gear_idx {
                shifting = true;
                shift_timer = shift_time_s;
                shift_target_gear = gear + 1;
            }

            // ── Engine torque ──
            let mut t_e;
            if shifting {
                t_e = 0.0;
            } else {
                t_e_curve = self.engine_torque(rpm);
                t_e = t_e_curve;
                t_e *= self.ram_air_power_mult(v);
                t_e *= self.fi_torque_mult(rpm, t, p_boost);
                if !at_wheel && omega_e > 10.0 {
                    let p_parasitic = self.parasitic_power_loss(rpm);
                    t_e -= p_parasitic / omega_e;
                }
            }

            // ── Clutch engagement (launch phase) ──
            if !clutch_locked && !shifting {
                let i_total = overall[gear];
                let omega_input = omega_w * i_total * (1.0 + kappa);
                let slip_speed = omega_e - omega_input;
                let q_clutch;

                // One-sided: locks once the gearbox input has caught the
                // engine (physics.py).
                if slip_speed < lock_thresh && v > 1.0 {
                    clutch_locked = true;
                    omega_e = omega_input;
                    let rpm_lock = omega_e * rads_to_rpm;
                    let mut t_e_crank = self.engine_torque(rpm_lock)
                        * self.ram_air_power_mult(v)
                        * self.fi_torque_mult(rpm_lock, t, p_boost);
                    if !at_wheel && omega_e > 10.0 {
                        t_e_crank -= self.parasitic_power_loss(rpm_lock) / omega_e;
                    }
                    t_e = t_e_crank;
                    q_clutch = 0.0;
                } else {
                    let mut t_clutch_max = t_clutch_cap;
                    if t_clutch > c.clutch.fade_temp_c {
                        let fade = py_max(0.3, 1.0 - 0.003 * (t_clutch - c.clutch.fade_temp_c));
                        t_clutch_max *= fade;
                    }
                    if c.clutch.slider {
                        let rpm_e = omega_e * rads_to_rpm;
                        if rpm_e < c.clutch.engage_rpm {
                            t_clutch_max = 0.0;
                        } else {
                            let ramp = py_min(
                                1.0,
                                fmath::sq(
                                    (rpm_e - c.clutch.engage_rpm)
                                        / py_max(1.0, c.engine.redline_rpm - c.clutch.engage_rpm),
                                ),
                            );
                            t_clutch_max *= ramp;
                        }
                    }

                    let mut t_e_crank = t_e_curve
                        * self.ram_air_power_mult(v)
                        * self.fi_torque_mult(rpm, t, p_boost);
                    if !at_wheel && omega_e > 10.0 {
                        t_e_crank -= self.parasitic_power_loss(rpm) / omega_e;
                    }

                    let i_e_local = c.clutch.engine_inertia_kgm2 + c.clutch.basket_inertia_kgm2;
                    let t_transmitted = if c.launch.over_clutch_factor > 0.0 && slip_speed > 0.0 {
                        let max_back_torque =
                            c.launch.max_engine_decel_rads2 * py_max(i_e_local, 0.001);
                        let headroom = py_max(0.0, t_clutch_max - t_e_crank.abs());
                        let over_clutch_extra =
                            py_min(headroom * c.launch.over_clutch_factor, max_back_torque);
                        py_min(t_e_crank.abs() + over_clutch_extra, t_clutch_max)
                    } else {
                        py_min(t_e_crank.abs(), t_clutch_max)
                    };
                    t_e = t_transmitted;

                    let i_e = i_e_local;
                    let t_net_engine = t_e_crank - t_transmitted;
                    let d_omega_e = t_net_engine / py_max(i_e, 0.001);
                    let omega_prev = omega_e;
                    omega_e += d_omega_e * dt;
                    let mut t_transmitted = t_transmitted;
                    if let Some(floor_omega) = c.launch.floor_omega {
                        if omega_e < floor_omega {
                            // 2026-10 epoch: energy-consistent floor (physics.py).
                            let t_floor =
                                t_e_crank + (omega_prev - floor_omega) * py_max(i_e, 0.001) / dt;
                            if t_floor >= 0.0 {
                                t_transmitted = t_floor;
                                omega_e = floor_omega;
                            } else {
                                t_transmitted = 0.0;
                                omega_e = omega_prev + t_e_crank / py_max(i_e, 0.001) * dt;
                            }
                            t_e = t_transmitted;
                        }
                    }
                    omega_e = py_min(py_max(omega_e, idle_omega), redline_omega_clip);
                    q_clutch = t_transmitted * clutch_pass * slip_speed.abs();
                }

                let d_t_clutch = q_clutch / py_max(1.0, c.clutch.thermal_mass_jk);
                t_clutch += d_t_clutch * dt;
            }

            // ── Wheel torque and drive force ──
            let mut t_w = t_e * overall[gear] * c.engine.eta_dt;
            t_w = self.chain_torque_modifier(t_w, v, t);
            f_drive = t_w / py_max(r_eff, 0.01);
            let f_drive_offered = f_drive;

            // ── Time-varying Cd*A ──
            let mut cd_a_t = self.rider_cd_a(t);
            if cd_a_t < cd_a_floor {
                cd_a_t = cd_a_floor;
            }

            // ── Weight transfer ──
            // 2026-10 epoch: engine + basket inertia only once the clutch locks.
            let m_eff = if clutch_locked {
                self.effective_mass(gear, m_total)
            } else {
                self.effective_mass_slipping(m_total)
            };
            let v_rel = v + v_wind;
            f_aero = half_rho * fmath::sq(py_max(0.0, v_rel)) * cd_a_t;
            f_rr = self.rolling_resistance(v, t_tire, m_total);

            // ── Wheelie limit (schema 4: before the load transfer) ──
            let mut a_wheelie = self.max_accel_before_wheelie(v, t, m_total, f_aero);
            // schema 6: the rider holds `wheelie.margin` of the ceiling while
            // the launch clutch slips.
            if !clutch_locked {
                a_wheelie *= launch_margin;
            }
            if (f_drive - f_aero - f_rr) / m_eff > a_wheelie {
                f_drive = a_wheelie * m_eff + f_aero + f_rr;
            }

            let a_est = (f_drive - f_aero - f_rr) / m_eff;
            let (nf0, nr0) = self.weight_transfer(a_est, v, t, m_total, f_aero);
            n_f = nf0;
            n_r = nr0;

            // ── Traction limit ──
            let kappa_ss;
            f_max_tire = self.tire_max_force(n_r, t_tire);
            if f_drive > f_max_tire {
                let f_demand = f_drive;
                let mut f_cap = f_max_tire;
                for _ in 0..2 {
                    let a_cap = (f_cap - f_aero - f_rr) / m_eff;
                    let (a, b) = self.weight_transfer(a_cap, v, t, m_total, f_aero);
                    n_f = a;
                    n_r = b;
                    f_max_tire = self.tire_max_force(n_r, t_tire);
                    f_cap = py_min(f_demand, f_max_tire);
                }
                // Continuous at the traction limit: the tyre sits at its
                // peak slip; the reported / heating slip grows with the
                // excess demand from there.
                kappa_ss = slip_peak;
                slip_ratio = py_min(
                    0.3,
                    slip_peak + (f_demand - f_max_tire) / py_max(f_max_tire, 1.0) * 0.1,
                );
                f_drive = f_cap;
            } else {
                // Rising branch of the Magic Formula (TireModel.slip_at).
                let util = f_drive.abs() / py_max(f_max_tire, 1.0);
                if util >= 1.0 {
                    slip_ratio = slip_peak;
                } else {
                    let s = 1.0 - (1.0 - util).sqrt();
                    slip_ratio = slip_lin * util + slip_span * (s * s * s);
                }
                kappa_ss = if f_drive >= 0.0 { slip_ratio } else { -slip_ratio };
            }
            // Tyre relaxation: implicit-Euler step of
            // d(kappa)/dx = (kappa_ss - kappa) / sigma (physics.py).
            let relax = v * dt / c.tire.relaxation_length_m;
            kappa = (kappa + relax * kappa_ss) / (1.0 + relax);
            // Share of the offered drive force the caps let through (feeds
            // the clutch heat on the next step).
            clutch_pass = if f_drive_offered > f_drive && f_drive_offered > 0.0 {
                py_max(0.0, f_drive) / f_drive_offered
            } else {
                1.0
            };

            // ── Net acceleration ──
            a_net = (f_drive - f_aero - f_rr - f_gradient) / m_eff;
            if !clutch_locked {
                a_net = py_max(0.0, a_net);
            }
            if let Some(vl) = v_limiter {
                if v >= vl {
                    a_net = py_min(0.0, a_net);
                }
            }

            // ── Tire thermal update ──
            // Schema 4: + the rear tyre's load share of the rolling-loss work.
            let n_sum = n_f + n_r;
            let q_roll = if n_sum > 0.0 { f_rr * v * (n_r / n_sum) } else { 0.0 };
            let d_t_tire = self.tire_thermal_rate(f_drive, v, slip_ratio, t_tire, q_roll);
            t_tire += d_t_tire * dt;

            // ── Boost dynamics ──
            if boosted {
                let d_p = self.boost_rate(p_boost, rpm);
                p_boost += d_p * dt;
                p_boost = py_max(0.0, p_boost);
            }

            // ── Fuel mass decrease ──
            fuel_burned += c.mass.fuel_consumption_gs * dt / 1000.0;
            // Python: `self.m_total = cfg.chassis.total_mass_kg - fuel_burned`
            // — the LIVE config mass (step 0 used the engine's m_total).
            m_total = c.mass.m_total_cfg - fuel_burned;

            // ── Adaptive step size ──
            if use_adaptive_dt && clutch_locked && !shifting {
                dt = py_min(dt_max, dt * 1.25);
            } else if use_adaptive_dt {
                dt = py_max(dt_min, dt * 0.5);
            }

            // ── RK4 ──
            let k1 = a_net;
            let v_q1 = v + 0.5 * dt * k1;
            let mut vr_q = v_q1 + v_wind;
            let mut k2 = (f_drive - half_rho * fmath::sq(py_max(0.0, vr_q)) * cd_a_t - f_rr - f_gradient) / m_eff;
            if !clutch_locked {
                k2 = py_max(0.0, k2);
            }
            if let Some(vl) = v_limiter {
                if v_q1 >= vl {
                    k2 = py_min(0.0, k2);
                }
            }
            let v_q2 = v + 0.5 * dt * k2;
            vr_q = v_q2 + v_wind;
            let mut k3 = (f_drive - half_rho * fmath::sq(py_max(0.0, vr_q)) * cd_a_t - f_rr - f_gradient) / m_eff;
            if !clutch_locked {
                k3 = py_max(0.0, k3);
            }
            if let Some(vl) = v_limiter {
                if v_q2 >= vl {
                    k3 = py_min(0.0, k3);
                }
            }
            let v_q3 = v + dt * k3;
            vr_q = v_q3 + v_wind;
            let mut k4 = (f_drive - half_rho * fmath::sq(py_max(0.0, vr_q)) * cd_a_t - f_rr - f_gradient) / m_eff;
            if !clutch_locked {
                k4 = py_max(0.0, k4);
            }
            if let Some(vl) = v_limiter {
                if v_q3 >= vl {
                    k4 = py_min(0.0, k4);
                }
            }
            let v_new = v + (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4);
            let x_new = x + (dt / 6.0) * (v + 2.0 * v_q1 + 2.0 * v_q2 + v_q3);

            // ── Store outputs ──
            if ch.len() == room {
                if room >= MAX_SAMPLES {
                    return Err(over_cap());
                }
                // try_reserve may over-allocate (amortized growth); `room`
                // is clamped so the cap check above fires exactly at MAX_SAMPLES.
                room = ch
                    .try_reserve(room.max(1024).min(MAX_SAMPLES - room))?
                    .min(MAX_SAMPLES);
            }
            ch.t.push(t);
            ch.x.push(x);
            ch.v.push(v);
            ch.a.push(a_net / g_const);
            ch.rpm.push(rpm);
            ch.gear.push(gear as i64 + 1);
            ch.slip.push(slip_ratio);
            ch.traction_pct.push(py_min(1.0, f_drive / py_max(f_max_tire, 1.0)) * 100.0);
            ch.n_front.push(n_f);
            ch.n_rear.push(n_r);
            ch.f_drive.push(f_drive);
            ch.f_drag.push(f_aero);
            ch.f_rr.push(f_rr);
            ch.t_tire.push(t_tire);
            ch.t_clutch.push(t_clutch);
            ch.p_boost.push(p_boost / 1e5);
            ch.power_kw.push(f_drive * v / 1000.0);
            ch.r_eff.push(r_eff);

            if !(v_new.is_finite() && x_new.is_finite()) {
                // Python logs + breaks; the record at index `step` is trimmed.
                ch.pop();
                nan_break = true;
                break;
            }
            v = py_max(0.05, v_new);
            x = x_new;
            t += dt;
            step += 1;
        }

        // Final state (the step that crossed the finish line). x_end =
        // distance > rollout_m >= 0 = x at step 0, so this only follows a
        // loop that ran.
        if step < n_max && x >= x_end {
            debug_assert!(ran_once);
            if ch.len() == room {
                if room >= MAX_SAMPLES {
                    return Err(over_cap());
                }
                ch.try_reserve(1)?;
            }
            ch.t.push(t);
            ch.x.push(x);
            ch.v.push(v);
            ch.a.push(a_net / g_const);
            ch.rpm.push(rpm);
            ch.gear.push(gear as i64 + 1);
            ch.slip.push(slip_ratio);
            ch.traction_pct.push(py_min(1.0, f_drive / py_max(f_max_tire, 1.0)) * 100.0);
            ch.n_front.push(n_f);
            ch.n_rear.push(n_r);
            ch.f_drive.push(f_drive);
            ch.f_drag.push(f_aero);
            ch.f_rr.push(f_rr);
            ch.t_tire.push(t_tire);
            ch.t_clutch.push(t_clutch);
            ch.p_boost.push(p_boost / 1e5);
            ch.power_kw.push(f_drive * v / 1000.0);
            ch.r_eff.push(r_eff);
        }

        Ok(RunOutput {
            dt,
            ch,
            nan_break,
            steps: step as u64,
        })
    }
}
