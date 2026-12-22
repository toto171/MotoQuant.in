"""
December 2026 codebase audit, calibration rows C1-C4.

Each test failed on the code before the fix:

* C1 Dragy: an unlabelled speed column was assumed to be mph (a km/h log of
  an 11.28 s run read 8.32 s / 280 km/h); a ``Time (ms)`` column or a 1 Hz
  log returned no run without saying why; a JSON key ending ``_ms``
  ("lap_ms") was read as the speed in m/s; binary, UTF-16 and broken JSON
  files escaped as raw decode errors.
* C2 dyno: an unlabelled power column was read as kW (+34 % for hp); a
  ``TPS`` throttle column was matched as power in PS; an empty file raised
  IndexError; NaN and all-zero sheets came back as curves.
* C3 ECU: milliseconds vs seconds was decided from the first time step
  alone (a 1 Hz log in seconds became 1000 Hz; a 20 Hz log with an early
  first sample was divided by 1000).
* C4 calibrator: a fit pinned to a search bound was reported converged, and
  a bike whose own value lay outside the preset bounds was started (and its
  initial cost scored) at the clipped value.
"""

from __future__ import annotations

import copy
import json
import warnings

import numpy as np
import pytest

from motoquant import engine_select
from motoquant.calibration import calibrator
from motoquant.calibration.calibrator import PRESET_AERO_ONLY, calibrate
from motoquant.calibration.dragy import (
    DragParseError,
    DragRunData,
    _compute_acceleration,
    _integrate_distance,
    parse_dragy_file,
)
from motoquant.calibration.dyno import DynoParseError, parse_dyno_file
from motoquant.calibration.ecu import parse_ecu_file
from motoquant.defaults import gsxr1000_k5

# ─── A known run: v(t) = 62 (1 - exp(-t / 5.5)) m/s after 3 s staged ───────

TRUE_ET = 11.282  # s, from rest
TRUE_TRAP_KMH = 194.5


def _run(hz: float = 10.0, idle: float = 3.0, span: float = 16.0):
    t = np.arange(0, idle + span, 1.0 / hz)
    v = 62.0 * (1 - np.exp(-np.clip(t - idle, 0, None) / 5.5))
    d = np.concatenate([[0.0], np.cumsum(np.diff(t) * (v[:-1] + v[1:]) / 2)])
    return t, v, d


def _csv(path, header, cols):
    with open(path, "w") as fh:
        fh.write(",".join(header) + "\n")
        for row in zip(*cols):
            fh.write(",".join(f"{x:.4f}" for x in row) + "\n")
    return path


def _one_run(path):
    runs = parse_dragy_file(path)
    assert len(runs) == 1
    return runs[0]


# ─── C1: Dragy ─────────────────────────────────────────────────────────────


def test_dragy_unlabelled_kmh_speed_is_read_from_the_distance_column(tmp_path):
    t, v, d = _run()
    p = _csv(tmp_path / "c.csv", ["Time", "Speed", "Distance"], [t, v * 3.6, d])
    r = _one_run(p)  # old: 8.321 s / 280.1 km/h (km/h read as mph)
    assert r.et_quarter == pytest.approx(TRUE_ET, abs=0.01)
    assert r.trap_speed_kmh == pytest.approx(TRUE_TRAP_KMH, abs=0.5)


def test_dragy_unlabelled_mph_speed_with_feet_still_reads_as_mph(tmp_path):
    t, v, d = _run()
    p = _csv(
        tmp_path / "a.csv", ["Time", "Speed", "Distance"], [t, v / 0.44704, d / 0.3048]
    )
    assert _one_run(p).et_quarter == pytest.approx(TRUE_ET, abs=0.01)


def test_dragy_unlabelled_speed_without_distance_is_refused(tmp_path):
    t, v, _ = _run()
    p = _csv(tmp_path / "n.csv", ["Time", "Speed"], [t, v * 3.6])
    with pytest.raises(DragParseError, match="names no unit"):
        parse_dragy_file(p)  # old: 8.32 s run, silently


def test_dragy_time_in_milliseconds(tmp_path):
    t, v, _ = _run()
    p = _csv(tmp_path / "ms.csv", ["Time (ms)", "Speed (km/h)"], [t * 1000, v * 3.6])
    assert _one_run(p).et_quarter == pytest.approx(TRUE_ET, abs=0.01)  # old: 0 runs


def test_dragy_knots_are_converted(tmp_path):
    t, v, _ = _run()
    p = _csv(tmp_path / "kn.csv", ["Time (s)", "Speed (knots)"], [t, v * 1.943844])
    assert _one_run(p).et_quarter == pytest.approx(TRUE_ET, abs=0.01)  # old: 12.39


def test_dragy_low_rate_log_says_why_it_has_no_run(tmp_path):
    t, v, _ = _run(hz=1)
    p = _csv(tmp_path / "1hz.csv", ["Time (s)", "Speed (km/h)"], [t, v * 3.6])
    with pytest.raises(DragParseError, match="1.0 Hz"):
        parse_dragy_file(p)  # old: [] with no reason


def _json(path, samples):
    path.write_text(json.dumps({"runs": [{"samples": samples}]}))
    return path


def test_dragy_json_lap_ms_is_not_a_speed(tmp_path):
    t, v, _ = _run()
    samples = [
        {"t": float(a), "speed_kmh": float(b), "lap_ms": 0.0}
        for a, b in zip(t, v * 3.6)
    ]
    r = _one_run(_json(tmp_path / "lap.json", samples))  # old: 0 runs
    assert r.et_quarter == pytest.approx(TRUE_ET, abs=0.01)


def test_dragy_json_time_in_milliseconds(tmp_path):
    t, v, _ = _run()
    samples = [
        {"time": float(a) * 1000, "speed_kmh": float(b)} for a, b in zip(t, v * 3.6)
    ]
    r = _one_run(_json(tmp_path / "tms.json", samples))  # old: 0 runs
    assert r.et_quarter == pytest.approx(TRUE_ET, abs=0.01)


def test_dragy_json_unlabelled_speed_is_refused(tmp_path):
    t, v, _ = _run()
    samples = [{"t": float(a), "speed": float(b)} for a, b in zip(t, v * 3.6)]
    with pytest.raises(DragParseError, match="names no unit"):
        parse_dragy_file(_json(tmp_path / "s.json", samples))  # old: 8.32 s


def test_dragy_utf16_export_is_read(tmp_path):
    t, v, _ = _run()
    body = "Time (s),Speed (km/h)\n" + "\n".join(
        f"{a:.3f},{b:.3f}" for a, b in zip(t, v * 3.6)
    )
    p = tmp_path / "u16.csv"
    p.write_text(body, encoding="utf-16")
    assert _one_run(p).et_quarter == pytest.approx(TRUE_ET, abs=0.01)


@pytest.mark.parametrize(
    "name,payload",
    [("bin.csv", bytes(range(256)) * 40), ("bad.json", b"{not json")],
)
def test_dragy_undecodable_files_raise_parse_errors(tmp_path, name, payload):
    p = tmp_path / name
    p.write_bytes(payload)
    with pytest.raises(DragParseError):
        parse_dragy_file(p)  # old: UnicodeDecodeError / JSONDecodeError


# ─── C2: dyno ──────────────────────────────────────────────────────────────

RPM = np.arange(3000, 13001, 500.0)
TQ_NM = 110 - 35 * ((RPM - 9000) / 6000) ** 2
P_KW = TQ_NM * RPM * 2 * np.pi / 60 / 1000
HP, LBFT = P_KW / 0.745699872, TQ_NM / 1.3558179483


def test_dyno_unlabelled_hp_and_lbft_are_inferred(tmp_path):
    p = _csv(tmp_path / "c.csv", ["RPM", "Power", "Torque"], [RPM, HP, LBFT])
    r = parse_dyno_file(p)
    assert r.peak_power_kw == pytest.approx(P_KW.max(), rel=0.01)  # old: +34 %
    assert r.peak_torque_nm == pytest.approx(TQ_NM.max(), rel=0.01)
    assert r.raw_metadata["power_unit_inferred"] == "hp"


def test_dyno_unlabelled_power_with_nm_torque_is_inferred(tmp_path):
    p = _csv(tmp_path / "k.csv", ["RPM", "Power", "Torque (Nm)"], [RPM, P_KW, TQ_NM])
    assert parse_dyno_file(p).peak_power_kw == pytest.approx(P_KW.max(), rel=0.01)


def test_dyno_unlabelled_power_alone_is_refused(tmp_path):
    p = _csv(tmp_path / "d.csv", ["RPM", "Power"], [RPM, HP])
    with pytest.raises(DynoParseError, match="names no unit"):
        parse_dyno_file(p)  # old: hp read as kW


def test_dyno_tps_column_is_not_power(tmp_path):
    p = _csv(
        tmp_path / "e.csv",
        ["RPM", "TPS", "Torque (Nm)"],
        [RPM, np.full(len(RPM), 100.0), TQ_NM],
    )
    r = parse_dyno_file(p)
    assert r.peak_power_kw == pytest.approx(P_KW.max(), rel=0.02)  # old: 73.5 kW
    assert r.rpm_at_peak_power > 10000


@pytest.mark.parametrize(
    "name,body",
    [
        ("empty.csv", ""),
        ("blank.csv", "\n\n\n"),
        ("zeros.csv", "RPM,Power (kW),Torque (Nm)\n" + "".join(
            f"{r:.0f},0,0\n" for r in RPM)),
        ("nan.csv", "RPM,Power (kW),Torque (Nm)\n" + "".join(
            f"{r:.0f},nan,nan\n" for r in RPM)),
    ],
)  # fmt: skip
def test_dyno_empty_or_valueless_files_raise_parse_errors(tmp_path, name, body):
    p = tmp_path / name
    p.write_text(body)
    with pytest.raises(DynoParseError):
        parse_dyno_file(p)  # old: IndexError / a 0 kW or NaN curve


# ─── C3: ECU time unit ─────────────────────────────────────────────────────


def _ecu(path, t_col, t, v):
    rpm = 1500 + 10000 * (v / 62.0)
    return _csv(path, [t_col, "RPM", "Speed (km/h)"], [t, rpm, v * 3.6])


def _ecu_run(path):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        log = parse_ecu_file(path)
    assert len(log.runs) == 1
    return log, log.runs[0]


def test_ecu_early_first_sample_does_not_flip_seconds_to_ms(tmp_path):
    tg = np.concatenate([[0.0], 0.8 + np.arange(0, 19, 0.05)])
    v = 62.0 * (1 - np.exp(-np.clip(tg - 3.0, 0, None) / 5.5))
    log, run = _ecu_run(_ecu(tmp_path / "g.csv", "Time", tg, v))
    assert log.sample_rate_hz == pytest.approx(20.0)  # old: 2000 Hz, ET nan
    assert run.et_quarter == pytest.approx(TRUE_ET, abs=0.01)


def test_ecu_one_hz_log_in_seconds_stays_in_seconds(tmp_path):
    t, v, _ = _run(hz=1)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        log = parse_ecu_file(_ecu(tmp_path / "e.csv", "Time", t, v))
    assert log.sample_rate_hz == pytest.approx(1.0)  # old: 1000 Hz
    assert log.time_s[-1] == pytest.approx(t[-1])


def test_ecu_labelled_ms_and_unlabelled_ms_steps(tmp_path):
    t, v, _ = _run(hz=20)
    for name, col in (("lab.csv", "Time (ms)"), ("bare.csv", "Time")):
        log, run = _ecu_run(_ecu(tmp_path / name, col, t * 1000, v))
        assert log.sample_rate_hz == pytest.approx(20.0)
        assert run.et_quarter == pytest.approx(TRUE_ET, abs=0.01)


# ─── C4: calibrator bounds ─────────────────────────────────────────────────


def _sim_as_gps_run(cfg) -> DragRunData:
    r = engine_select.make_engine(cfg).run(rollout_m=0.0)
    t = np.arange(0, r.time_quarter + 1.0, 0.1)
    v = np.interp(t, r.t, r.v)
    return DragRunData(
        timestamps=t,
        velocity_ms=v,
        distance_m=_integrate_distance(t, v),
        acceleration_ms2=_compute_acceleration(t, v),
        et_quarter=float(r.time_quarter),
        trap_speed_ms=float(r.speed_quarter),
        sample_rate_hz=10.0,
        source_file="synthetic",
    )


def test_own_value_outside_bounds_is_the_start_and_a_valid_answer():
    cfg = gsxr1000_k5()
    cfg.aero.cd = 0.36  # below PRESET_AERO_ONLY's 0.45
    real = _sim_as_gps_run(cfg)  # the run IS this config
    res = calibrate(cfg, real, PRESET_AERO_ONLY, global_search=False, local_maxiter=8)
    assert res.initial_cost == pytest.approx(0.0, abs=1e-9)  # old: scored at 0.45
    assert res.fitted_params["aero.cd"] == pytest.approx(0.36, abs=1e-3)  # old: 0.45
    assert res.converged and res.params_at_bounds == []


def test_fit_pinned_to_a_declared_bound_is_not_converged():
    cfg = gsxr1000_k5()
    truth = copy.deepcopy(cfg)
    truth.aero.cd = 0.30  # wants a cd below the 0.45 bound
    real = _sim_as_gps_run(truth)
    res = calibrate(cfg, real, PRESET_AERO_ONLY, global_search=False, local_maxiter=60)
    assert res.fitted_params["aero.cd"] == pytest.approx(0.45, abs=0.01)
    assert res.params_at_bounds == ["aero.cd"]
    assert res.converged is False  # old: True
    assert res.to_dict()["params_at_bounds"] == ["aero.cd"]


def test_params_at_bounds_ignores_an_edge_widened_to_the_bike():
    specs = [{"path": "aero.cd", "bounds": (0.45, 0.95)}]
    assert calibrator._params_at_bounds(np.array([0.36]), [(0.36, 0.95)], specs) == []
    assert calibrator._params_at_bounds(np.array([0.95]), [(0.36, 0.95)], specs) == [
        "aero.cd"
    ]
    assert calibrator._params_at_bounds(np.array([0.70]), [(0.45, 0.95)], specs) == []
