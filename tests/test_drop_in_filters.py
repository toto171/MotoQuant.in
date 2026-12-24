"""
tests/test_drop_in_filters.py
=============================
December 2026 mod audit, part 3 (reports/mod_audit_2026_12.md, section 5):
the replacement air filter elements carried a fixed +0.5 to +3.8 hp, up to
+16 % on a small single. Each now carries the median over bikes of published
back-to-back dyno tests that change only the filter element.

* ``DROP_IN_FILTER_TESTS`` matches the evidence file, where every test carries
  two reads (the second blind) that both print the figures used;
* ``DROP_IN_FILTER_GAIN`` is their median over bikes (a bike tested with two
  filters counts once);
* every drop-in element in the shipped catalog carries that factor and no
  fixed hp figure, keeps its mass change, and pods, cones, full intakes and
  reed valves are left alone;
* through the simulator a drop-in raises peak power by that factor on small
  and large bikes;
* the patch is idempotent and fixes an unpatched copy; a fresh seed carries
  the same values (seed-source fold).
"""

from __future__ import annotations

import importlib.util
import json
import logging
import os
import re
import shutil
import sqlite3
import statistics
import tempfile
import warnings
from pathlib import Path

import numpy as np
import pytest

from motoquant.analysis.roi import exclusive_slot
from motoquant.database.bridge import apply_part_to_config, db_row_to_config
from motoquant.database.parts_repo import enrich_bike_row_for_fitment
from motoquant.database.seed_catalogs.class_gain import median_by_bike
from motoquant.database.seed_catalogs.drop_in_filters import (
    DROP_IN_FILTER_GAIN,
    DROP_IN_FILTER_TESTS,
    apply_drop_in_filter_gain,
    is_drop_in_filter,
)
from motoquant.parts import is_compatible

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_PATCH = _REPO / "scripts" / "patch_2026_12_15_drop_in_filters.py"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"
_HP = "engine.peak_power_hp"
_TQ = "engine.peak_torque_nm"
_MASS = "chassis.dry_mass_kg"
_PARAMS = ("param_overrides", "param_deltas", "param_multipliers")


def _load_patch():
    spec = importlib.util.spec_from_file_location("patch_drop_in_filters", _PATCH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def evidence():
    return json.loads(_EVIDENCE.read_text())["drop_in_filters"]


@pytest.fixture(scope="module")
def db_path():
    tmp = tempfile.mkdtemp(prefix="mq_drop_in_filters_")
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


def _rows(conn) -> list[dict]:
    rows = conn.execute(
        "SELECT p.*, pc.name AS category_name FROM parts p "
        "JOIN parts_categories pc ON pc.id = p.category_id ORDER BY p.id"
    )
    return [dict(r) for r in rows]


def _filters(conn) -> list[dict]:
    return [r for r in _rows(conn) if is_drop_in_filter(r)]


def _params(row) -> dict:
    return {k: json.loads(row[k]) if row[k] else None for k in _PARAMS}


def _figure_in(x: float, text: str) -> bool:
    """The figure as a whole number in the text (102.6 is not in 102.68)."""
    s = f"{x:g}"
    return any(
        re.search(rf"(?<!\d){re.escape(v)}(?!\d)", text)
        for v in (s, s.replace(".", ","))
    )


class TestEvidence:
    def test_the_tests_are_the_evidence_file(self, evidence):
        used = [
            (u["label"], u["bike"], u["before"], u["after"]) for u in evidence["used"]
        ]
        assert used == list(DROP_IN_FILTER_TESTS)

    def test_every_test_was_read_twice_with_its_figures(self, evidence):
        for u in evidence["used"]:
            assert u["url"].startswith("https://"), u["label"]
            # a page that prints one peak and the difference: both reads
            # carry the printed peak and the difference
            printed = [u["before"], u["after"]]
            if "derived" in u:
                diff = round(u["after"] - u["before"], 2)
                printed = [p for p in printed if _figure_in(p, u["read_1"])] + [diff]
                assert len(printed) == 2, u["label"]
            for read in ("read_1", "read_2_blind"):
                for x in printed:
                    assert _figure_in(x, u[read]), (u["label"], read, x)
            assert u["ratio"] == round(u["after"] / u["before"], 4)

    def test_gain_is_the_median_over_bikes(self, evidence):
        assert median_by_bike(DROP_IN_FILTER_TESTS) == DROP_IN_FILTER_GAIN == 1.015
        assert evidence["median_by_bike"] == DROP_IN_FILTER_GAIN
        bikes = {b for _l, b, _x, _y in DROP_IN_FILTER_TESTS}
        assert len(bikes) == 6
        # one dyno day with two filters counts once, not twice
        per_test = round(
            statistics.median(a / b for _l, _k, b, a in DROP_IN_FILTER_TESTS), 3
        )
        assert per_test != DROP_IN_FILTER_GAIN

    def test_tests_left_out_say_why(self, evidence):
        assert len(evidence["not_used"]) >= 10
        for n in evidence["not_used"]:
            assert n["url"].startswith("https://") and n["reason"], n["label"]


class TestShippedRows:
    def test_every_drop_in_carries_the_measured_gain(self, conn):
        filters = _filters(conn)
        # 19, then 22: BMC's two race filters, Sprint's Panigale V4 P08 and
        # MWR's KTM 390 filter in, DNA's Stage 2 kit out (section 25); 20 after
        # section 78 removed K&N's Cruiser and Indian 150-400 copies
        assert len(filters) >= 20
        for row in filters:
            p = _params(row)
            for key in ("param_overrides", "param_deltas"):
                assert _HP not in (p[key] or {}), (row["id"], key)
                assert _TQ not in (p[key] or {}), (row["id"], key)
            assert p["param_multipliers"] == {
                _HP: DROP_IN_FILTER_GAIN,
                _TQ: DROP_IN_FILTER_GAIN,
            }
            specs = json.loads(row["specifications"])
            assert "drop-in filter dyno tests" in specs["power_source"], row["id"]

    def test_mass_changes_are_kept(self, conn):
        with_mass = [
            r for r in _filters(conn) if _MASS in (_params(r)["param_deltas"] or {})
        ]
        assert len(with_mass) == 10
        for r in with_mass:
            assert -0.5 < _params(r)["param_deltas"][_MASS] < 0

    def test_pods_cones_intakes_and_reeds_are_left_alone(self, conn):
        others = [
            r
            for r in _rows(conn)
            if exclusive_slot(r) == "air_filter" and not is_drop_in_filter(r)
        ]
        # 12, then 9: three intake rows naming no real product removed (section 27);
        # 7 after section 33 removed two reed rows; 6 after section 38 removed
        # the KOSO cone row; 5 after section 83 removed DNA's Stage 2 cone for
        # fours
        assert len(others) >= 5
        for r in others:
            assert "power_source" not in json.loads(r["specifications"] or "{}"), r[
                "id"
            ]


class TestThroughTheSimulator:
    def test_peak_power_rises_by_the_gain_on_small_and_large_bikes(self, conn):
        bikes = [
            enrich_bike_row_for_fitment(conn, dict(r))
            for r in conn.execute("SELECT * FROM bike_models ORDER BY id")
        ]
        sizes = []
        for part in _filters(conn):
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
                    pytest.approx(DROP_IN_FILTER_GAIN, rel=1e-9)
                ), (part["id"], b["model_name"])
                dc0, dc1 = cfg.engine.dyno_curve, new.engine.dyno_curve
                if dc0 is not None:
                    p0 = float(np.max(dc0.torque_nm * dc0.rpm))
                    p1 = float(np.max(dc1.torque_nm * dc1.rpm))
                    assert p1 / p0 == pytest.approx(DROP_IN_FILTER_GAIN, rel=1e-9)
                sizes.append(cfg.engine.peak_power_hp)
        assert min(sizes) < 20 and max(sizes) > 150


class TestPatchAndSeed:
    def test_patch_is_idempotent_and_fixes_an_unpatched_copy(self, db_path, conn):
        patch = _load_patch()
        assert patch.apply(db_path)["changed"] == 0
        shipped = {r["id"]: _params(r) for r in _filters(conn)}
        tmp = tempfile.mkdtemp(prefix="mq_drop_in_filters_old_")
        try:
            old = os.path.join(tmp, "old.db")
            shutil.copyfile(db_path, old)
            c = sqlite3.connect(old)
            # the values two rows were written with before the audit
            c.execute(
                "UPDATE parts SET param_deltas=?, param_multipliers=NULL WHERE id=231",
                (json.dumps({_HP: 1.5}),),
            )
            c.execute(
                "UPDATE parts SET param_deltas=?, param_multipliers=NULL WHERE id=486",
                (json.dumps({_HP: 3.5, _MASS: -0.32}),),
            )
            c.commit()
            c.close()
            res = patch.apply(old)
            assert res["changed"] == 2
            c = sqlite3.connect(old)
            c.row_factory = sqlite3.Row
            for row in _filters(c):
                assert _params(row) == shipped[row["id"]], row["id"]
            c.close()
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_protected_rows_are_left_alone(self, db_path):
        c = sqlite3.connect(db_path)
        try:
            top = c.execute("SELECT MAX(id) FROM parts").fetchone()[0]
            res = apply_drop_in_filter_gain(c, min_id=top, dry_run=True)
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
            seeded = {(r["brand"], r["part_number"]): r for r in _filters(fresh.conn)}
            fresh.close()
        finally:
            logging.disable(logging.NOTSET)
        shipped = {(r["brand"], r["part_number"]): r for r in _filters(conn)}
        assert set(seeded) == set(shipped)
        for key, row in shipped.items():
            assert _params(seeded[key]) == _params(row), key
