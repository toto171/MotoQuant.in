"""
tests/test_map_devices.py
=========================
December 2026 mod audit, part 3 (reports/mod_audit_2026_12.md, section 5):
the parts that hold the engine-map slot (ECU flashes, replacement ECUs,
piggyback fuel controllers) carried hand-picked power figures, mostly a fixed
+1.5 to +14 hp, which gave a 150 cc single up to +41 % from a fuel controller.
Each now carries the median of seven published back-to-back dyno tests that
change only the map device, as a whole-curve factor.

* ``MAP_DEVICE_TESTS`` matches the evidence file, where every test carries two
  reads (the second blind) that both print the figures used;
* ``MAP_DEVICE_GAIN`` is the median of those tests;
* every engine-map row in the shipped catalog carries that factor and no
  fixed hp figure, and keeps its other values (rev limit, launch control);
* through the simulator the peak power of every bike a device fits rises by
  that factor, whatever its size;
* the patch is idempotent and fixes an unpatched copy; a fresh seed carries
  the same values (seed-source fold).
"""

from __future__ import annotations

import importlib.util
import json
import logging
import os
import shutil
import sqlite3
import statistics
import tempfile
import warnings
from pathlib import Path

import numpy as np
import pytest

from motoquant.database.bridge import apply_part_to_config, db_row_to_config
from motoquant.database.parts_repo import enrich_bike_row_for_fitment
from motoquant.database.seed_catalogs.map_devices import (
    MAP_DEVICE_GAIN,
    MAP_DEVICE_TESTS,
    UNLISTED_FEATURES,
    apply_map_device_gain,
    is_map_device,
    sourced_params,
)
from motoquant.parts import is_compatible

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_PATCH = _REPO / "scripts" / "patch_2026_12_15_map_devices.py"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"
_HP = "engine.peak_power_hp"
_TQ = "engine.peak_torque_nm"
_PARAMS = ("param_overrides", "param_deltas", "param_multipliers")


def _load_patch():
    spec = importlib.util.spec_from_file_location("patch_map_devices", _PATCH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def evidence():
    return json.loads(_EVIDENCE.read_text())["map_devices"]


@pytest.fixture(scope="module")
def db_path():
    tmp = tempfile.mkdtemp(prefix="mq_map_devices_")
    path = os.path.join(tmp, "motoquant.db")
    shutil.copyfile(_SHIPPED_DB, path)
    yield path
    shutil.rmtree(tmp, ignore_errors=True)


@pytest.fixture(scope="module")
def conn(db_path):
    c = sqlite3.connect(db_path)
    c.row_factory = sqlite3.Row
    yield c
    c.close()


def _devices(conn) -> list[dict]:
    rows = conn.execute(
        "SELECT p.*, pc.name AS category_name FROM parts p "
        "JOIN parts_categories pc ON pc.id = p.category_id ORDER BY p.id"
    )
    return [dict(r) for r in rows if is_map_device(dict(r))]


def _params(row) -> dict:
    return {k: json.loads(row[k]) if row[k] else None for k in _PARAMS}


def _figure_in(x: float, text: str) -> bool:
    s = f"{x:g}"
    return s in text or s.replace(".", ",") in text


class TestEvidence:
    def test_the_tests_are_the_evidence_file(self, evidence):
        used = [(u["label"], u["before"], u["after"]) for u in evidence["used"]]
        assert used == list(MAP_DEVICE_TESTS)

    def test_every_test_was_read_twice_with_its_figures(self, evidence):
        for u in evidence["used"]:
            assert u["url"].startswith("https://"), u["label"]
            for read in ("read_1", "read_2_blind"):
                text = u[read]
                assert _figure_in(u["before"], text), (u["label"], read)
                assert _figure_in(u["after"], text), (u["label"], read)
            assert u["ratio"] == round(u["after"] / u["before"], 4)

    def test_gain_is_the_median_of_the_tests(self, evidence):
        ratios = [after / before for _l, before, after in MAP_DEVICE_TESTS]
        assert len(ratios) == 7
        assert MAP_DEVICE_GAIN == round(statistics.median(ratios), 3) == 1.038
        assert evidence["median_ratio"] == MAP_DEVICE_GAIN
        assert min(ratios) < 1.0 < max(ratios) < 1.06

    def test_tests_left_out_say_why(self, evidence):
        assert len(evidence["not_used"]) >= 8
        for n in evidence["not_used"]:
            assert n["url"].startswith("https://") and n["reason"], n["label"]
            assert n["label"] not in {lab for lab, _b, _a in MAP_DEVICE_TESTS}


class TestShippedRows:
    def test_every_engine_map_row_carries_the_measured_gain(self, conn):
        devices = _devices(conn)
        # 44 since section 76 removed the Rapid Bike EVO's two duplicate rows
        assert len(devices) >= 42
        for row in devices:
            p = _params(row)
            for key in ("param_overrides", "param_deltas"):
                assert _HP not in (p[key] or {}), (row["id"], key)
                assert _TQ not in (p[key] or {}), (row["id"], key)
            assert p["param_multipliers"][_HP] == MAP_DEVICE_GAIN, row["id"]
            assert p["param_multipliers"][_TQ] == MAP_DEVICE_GAIN, row["id"]
            specs = json.loads(row["specifications"])
            assert "map-device dyno tests" in specs["power_source"], row["id"]

    def test_other_values_are_kept(self, conn):
        woolich = [
            r
            for r in _devices(conn)
            if r["part_number"].startswith("WR-") and _params(r)["param_overrides"]
        ]
        assert len(woolich) == 5
        for r in woolich:
            o = _params(r)["param_overrides"]
            if r["part_number"] in UNLISTED_FEATURES:
                # section 84: Woolich lists no launch control for these years
                assert "staging.two_step" not in o and "staging.launch_rpm" not in o
            else:
                assert o["staging.two_step"] is True
                assert o["staging.launch_rpm"] == 8500
            assert o["engine.redline_rpm"] >= 11200

    def test_sourced_params_only_touches_power(self):
        before = {
            "param_overrides": {"engine.redline_rpm": 14000, _HP: 200},
            "param_deltas": {_HP: 10.0, _TQ: 5.0, "chassis.dry_mass_kg": -1.0},
            "param_multipliers": None,
        }
        after = sourced_params(before)
        assert after == {
            "param_overrides": {"engine.redline_rpm": 14000},
            "param_deltas": {"chassis.dry_mass_kg": -1.0},
            "param_multipliers": {_HP: MAP_DEVICE_GAIN, _TQ: MAP_DEVICE_GAIN},
        }


class TestThroughTheSimulator:
    def test_peak_power_rises_by_the_gain_on_small_and_large_bikes(self, conn):
        bikes = [
            enrich_bike_row_for_fitment(conn, dict(r))
            for r in conn.execute("SELECT * FROM bike_models ORDER BY id")
        ]
        sizes = []
        for part in _devices(conn):
            fits = [b for b in bikes if is_compatible(part, b)[0]]
            assert fits, f"part {part['id']} fits no bike"
            for b in (fits[0], fits[-1]):
                cfg_row = conn.execute(
                    "SELECT * FROM bike_configs WHERE bike_model_id=? "
                    "AND is_current=1 ORDER BY id DESC LIMIT 1",
                    (b["id"],),
                ).fetchone()
                if cfg_row is None:
                    continue
                cfg = db_row_to_config(dict(cfg_row))
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore")
                    new = apply_part_to_config(cfg, part)
                assert new.engine.peak_power_hp / cfg.engine.peak_power_hp == (
                    pytest.approx(MAP_DEVICE_GAIN, rel=1e-9)
                ), (part["id"], b["model_name"])
                dc0, dc1 = cfg.engine.dyno_curve, new.engine.dyno_curve
                if dc0 is not None:
                    p0 = float(np.max(dc0.torque_nm * dc0.rpm))
                    p1 = float(np.max(dc1.torque_nm * dc1.rpm))
                    assert p1 / p0 == pytest.approx(MAP_DEVICE_GAIN, rel=1e-9)
                sizes.append(cfg.engine.peak_power_hp)
        # the same factor on a 15 hp single and on a 200 hp four
        assert min(sizes) < 25 and max(sizes) > 150


class TestPatchAndSeed:
    def test_patch_is_idempotent_and_fixes_an_unpatched_copy(self, db_path, conn):
        patch = _load_patch()
        assert patch.apply(db_path)["changed"] == 0
        shipped = {r["id"]: _params(r) for r in _devices(conn)}
        tmp = tempfile.mkdtemp(prefix="mq_map_devices_old_")
        try:
            old = os.path.join(tmp, "old.db")
            shutil.copyfile(db_path, old)
            c = sqlite3.connect(old)
            # the values two rows were written with before the audit
            c.execute(
                "UPDATE parts SET param_deltas=?, param_multipliers=NULL WHERE id=228",
                (json.dumps({_HP: 10.0}),),
            )
            c.execute(
                "UPDATE parts SET param_multipliers=? WHERE id=408",
                (json.dumps({_HP: 1.04}),),
            )
            c.commit()
            c.close()
            res = patch.apply(old)
            assert res["changed"] == 2
            c = sqlite3.connect(old)
            c.row_factory = sqlite3.Row
            for row in _devices(c):
                assert _params(row) == shipped[row["id"]], row["id"]
            c.close()
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_protected_rows_are_left_alone(self, db_path):
        c = sqlite3.connect(db_path)
        try:
            top = c.execute("SELECT MAX(id) FROM parts").fetchone()[0]
            res = apply_map_device_gain(c, min_id=top, dry_run=True)
            assert res == {"changed": [], "unchanged": []}
        finally:
            c.close()

    def test_fresh_seed_carries_the_same_values(self, conn):
        """Seed-source fold rule: the patch is never the only carrier."""
        from motoquant.database.connection import MotoQuantDB
        from motoquant.database.seed import seed_all

        logging.disable(logging.CRITICAL)
        try:
            fresh = MotoQuantDB(":memory:")
            fresh.initialize()
            seed_all(fresh)
            fresh.conn.row_factory = sqlite3.Row
            seeded = {(r["brand"], r["part_number"]): r for r in _devices(fresh.conn)}
            fresh.close()
        finally:
            logging.disable(logging.NOTSET)
        shipped = {(r["brand"], r["part_number"]): r for r in _devices(conn)}
        assert set(seeded) == set(shipped)
        for key, row in shipped.items():
            assert _params(seeded[key]) == _params(row), key
