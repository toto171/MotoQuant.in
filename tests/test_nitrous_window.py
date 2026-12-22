"""
tests/test_nitrous_window.py
============================
December 2026 mod audit (reports/mod_audit_2026_12.md, section 14): a nitrous
shot is armed only where the kit makers' instructions allow it.

* never below 3,000 rpm (Nitrous Express power-sports sheet, NOS) and never
  with the rev limiter engaged (ZEX 82080, NX 62110), i.e. not above redline,
  where the simulator's soft cut begins; a shift already cuts it;
* no catalog kit includes a progressive controller (Nitrous Express sells its
  controllers as separate parts), so the shot is fully on as soon as it is
  armed; a controller, when a config sets one, still ramps it in;
* every figure behind the rule was read twice (evidence file,
  "nitrous_window");
* stored catalog configs no longer carry the old 1.5 s default ramp, which is
  what a nitrous part met on a catalog bike; the patch that removed it is
  idempotent and fixes an unpatched copy;
* the traction check: on the three wheelie- and grip-limited reference bikes a
  shot of 25 to 100 hp leaves the 60 ft time where it was and buys little in
  first gear; the gain comes from the later gears. The physics core shows that
  on its own: nothing here is fitted.
"""

from __future__ import annotations

import copy
import importlib.util
import json
import shutil
import sqlite3
from pathlib import Path

import numpy as np
import pytest

from motoquant.constants import N2O_MIN_RPM, RPM_TO_RADS
from motoquant.defaults import gsxr1000_k5, hayabusa_gen1, yzfr1_4c8
from motoquant.engine_select import run_quarter
from motoquant.models import ForcedInductionParams
from motoquant.submodels.forced_induction import ForcedInductionModel

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"
_PATCH = _REPO / "scripts" / "patch_2026_12_15_nitrous_ramp.py"

# Every source the rule rests on; each must carry two reads in the evidence.
SOURCES = (
    "https://www.nitrousexpress.com/images/mcistructions20099.pdf",
    "https://cdn.vividracing.com/file/vr/37/2023/60002-00P-install-manual.pdf",
    "https://nitrousexpress.com/images/62110-instrr.pdf",
    "https://nitrousexpress.com/images/efi_power_boosted1.pdf",
    "https://jegs.com/InstallationInstructions/700/741/741-05000_i.pdf",
    "https://www.andysautosport.com/additional_info/zex166.pdf",
    "https://images.carid.com/zex/items/pdf/82065-installation-instructions.pdf",
    "https://frsport.com/products/zex-nitrous-system-sport-bike-efi-82239",
)
REFS = {"K5": gsxr1000_k5, "R1 4C8": yzfr1_4c8, "Hayabusa": hayabusa_gen1}


def _with_shot(cfg, hp: float, ramp_s: float | None = None):
    cfg = copy.deepcopy(cfg)
    fi = cfg.forced_induction
    fi.boost_type = "n2o"
    fi.n2o_hp_per_stage = float(hp)
    fi.n2o_stages = 1
    if ramp_s is not None:
        fi.n2o_ramp_duration_s = ramp_s
    return cfg


def _mult(cfg, rpm: float, t: float = 0.0) -> float:
    return ForcedInductionModel(cfg, 1.2).torque_mult(rpm, t, 0.0)


def _added_hp(cfg, rpm: float, t: float = 0.0) -> float:
    t_base = cfg.engine.get_torque(rpm)
    return (_mult(cfg, rpm, t) - 1.0) * t_base * rpm * RPM_TO_RADS / 745.7


class TestArmingWindow:
    def test_floor_is_the_makers_figure(self):
        assert N2O_MIN_RPM == 3000.0
        reads = json.loads(_EVIDENCE.read_text())["nitrous_window"]["reads"]
        quoted = " ".join(r["figures"] for r in reads)
        assert "Never engage the system below 3,000 RPM's." in quoted
        assert "engine speeds above 3000 RPM" in quoted

    def test_no_shot_below_the_floor_or_on_the_limiter(self):
        cfg = _with_shot(gsxr1000_k5(), 50)
        redline = cfg.engine.redline_rpm
        assert _mult(cfg, 2999.0) == 1.0
        assert _mult(cfg, 1500.0) == 1.0
        assert _mult(cfg, 3000.0) > 1.0
        assert _mult(cfg, redline) > 1.0
        assert _mult(cfg, redline + 1.0) == 1.0
        assert _mult(cfg, redline * 1.02) == 1.0

    def test_full_shot_from_the_first_step_without_a_controller(self):
        assert ForcedInductionParams().n2o_ramp_duration_s == 0.0
        cfg = _with_shot(gsxr1000_k5(), 50)
        assert _mult(cfg, 8000.0, t=0.0) == _mult(cfg, 8000.0, t=5.0)
        assert _added_hp(cfg, 8000.0) == pytest.approx(50.0, rel=1e-12)

    def test_a_progressive_controller_still_ramps_the_shot(self):
        cfg = _with_shot(gsxr1000_k5(), 50, ramp_s=2.0)
        assert _added_hp(cfg, 8000.0, t=1.0) == pytest.approx(25.0, rel=1e-12)
        assert _added_hp(cfg, 8000.0, t=2.5) == pytest.approx(50.0, rel=1e-12)

    def test_every_source_was_read_twice(self):
        reads = json.loads(_EVIDENCE.read_text())["nitrous_window"]["reads"]
        by_url = {r["source"]: r for r in reads}
        for url in SOURCES:
            assert url in by_url, url
            assert by_url[url]["read_1"] and by_url[url]["read_2"], url


@pytest.fixture(scope="module")
def kits():
    conn = sqlite3.connect(f"file:{_SHIPPED_DB}?mode=ro", uri=True)
    try:
        rows = conn.execute(
            "SELECT part_number, param_overrides, specifications FROM parts "
            "WHERE param_overrides LIKE '%n2o%'"
        ).fetchall()
    finally:
        conn.close()
    return [(pn, json.loads(ov), json.loads(sp or "{}")) for pn, ov, sp in rows]


class TestCatalogKits:
    def test_no_kit_carries_a_progressive_controller(self, kits):
        # 16 since mod audit section 68 removed Holley's Hayabusa row; 14
        # since section 69 removed the Nitrous Express R1 and Schnitz rows; 10
        # since section 74 removed four Nitrous Express rows
        assert len(kits) == 10
        for pn, ov, _ in kits:
            assert ov["forced_induction.boost_type"] == "n2o", pn
            assert "forced_induction.n2o_ramp_duration_s" not in ov, pn

    def test_every_kit_says_wet_or_dry(self, kits):
        for pn, _, sp in kits:
            assert sp.get("type"), pn


def _load_patch():
    spec = importlib.util.spec_from_file_location("nitrous_ramp_patch", _PATCH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _stored_ramps(path) -> list:
    conn = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    try:
        blobs = conn.execute("SELECT forced_induction_params FROM bike_configs")
        return [json.loads(b)["n2o_ramp_duration_s"] for (b,) in blobs]
    finally:
        conn.close()


class TestStoredConfigs:
    def test_shipped_configs_carry_no_controller_ramp(self):
        ramps = _stored_ramps(_SHIPPED_DB)
        assert ramps and set(ramps) == {0.0}

    def test_patch_is_idempotent_and_fixes_an_unpatched_copy(self, tmp_path):
        path = tmp_path / "mq.db"
        shutil.copyfile(_SHIPPED_DB, path)
        conn = sqlite3.connect(path)
        before = conn.execute(
            "SELECT id, forced_induction_params FROM bike_configs ORDER BY id"
        ).fetchall()
        conn.executemany(
            "UPDATE bike_configs SET forced_induction_params = ? WHERE id = ?",
            [
                (
                    b.replace(
                        '"n2o_ramp_duration_s": 0.0', '"n2o_ramp_duration_s": 1.5'
                    ),
                    i,
                )
                for i, b in before[:3]
            ]
            + [
                (
                    before[3][1].replace(
                        '"n2o_ramp_duration_s": 0.0', '"n2o_ramp_duration_s": 2.0'
                    ),
                    before[3][0],
                )
            ],
        )
        conn.commit()
        conn.close()
        patch = _load_patch()
        assert patch.apply(str(path)) == {
            "rows_changed": 3,
            "rows_kept": len(before) - 3,
        }
        assert patch.apply(str(path))["rows_changed"] == 0
        conn = sqlite3.connect(path)
        after = conn.execute(
            "SELECT id, forced_induction_params FROM bike_configs ORDER BY id"
        ).fetchall()
        conn.close()
        assert after[:3] == before[:3]  # the old default became 0.0, nothing else
        assert json.loads(after[3][1])["n2o_ramp_duration_s"] == 2.0  # a set ramp stays
        assert after[4:] == before[4:]


def _first_gear_end(r):
    g = np.asarray(r.gear)
    i = int(np.argmax(g >= 2))
    return float(np.asarray(r.t)[i]), float(np.asarray(r.v)[i])


def _time_to(r, v_target: float) -> float:
    v = np.asarray(r.v)
    return float(np.asarray(r.t)[int(np.argmax(v >= v_target))])


@pytest.mark.parametrize("name", sorted(REFS))
def test_a_shot_in_first_gear_is_held_by_grip_and_wheelie(name):
    """Traction check: the launch of each reference bike is wheelie- or
    grip-limited, so a shot cannot shorten its 60 ft, and first gear gains
    only where it stops being limited near the shift."""
    stock = run_quarter(REFS[name]())
    t12, v12 = _first_gear_end(stock)
    gains = {}
    for hp in (25.0, 50.0, 100.0):
        r = run_quarter(_with_shot(REFS[name](), hp))
        assert r.time_60ft == pytest.approx(stock.time_60ft, abs=1e-3), hp
        gains[hp] = (stock.time_quarter - r.time_quarter, t12 - _time_to(r, v12))
    # the shot is live once the bike is no longer limited ...
    assert gains[25.0][0] > 0.1
    assert gains[100.0][0] > gains[50.0][0] > gains[25.0][0]
    # ... and first gear takes under a fifth of a 100 hp shot's gain
    assert 0.0 <= gains[100.0][1] < 0.2 * gains[100.0][0]
