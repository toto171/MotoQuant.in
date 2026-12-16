"""
tests/test_stroke_fitment.py
============================
December 2026 mod audit (reports/mod_audit_2026_12.md, section 8): twelve
parts built for four-stroke engines reached two-stroke bikes through family
fitment rules with no stroke rule. Each now carries ``stroke_type: 4``.

* every listed row carries the rule, fits no two-stroke, and lost only
  two-strokes (each lost at least one);
* no exhaust, engine-map or turbo / supercharger row reaches a two-stroke
  unless its rule says it is a two-stroke part;
* the slip-on that then fits only small bikes carries the small-bike exhaust
  gain;
* the patch is idempotent and fixes an unpatched copy; a fresh seed carries
  the same rules (seed-source fold).
"""

from __future__ import annotations

import importlib.util
import json
import logging
import os
import shutil
import sqlite3
import tempfile
from pathlib import Path

import pytest

from motoquant.analysis.roi import exclusive_slot
from motoquant.database.parts_repo import enrich_bike_row_for_fitment
from motoquant.database.seed_catalogs.exhaust_class import (
    SMALL_EXHAUST_GAIN,
    SMALL_EXHAUSTS,
)
from motoquant.database.seed_catalogs.stroke_fitment import (
    FOUR_STROKE_ONLY,
    apply_four_stroke_fitment,
    four_stroke_fitment,
)
from motoquant.parts import is_compatible

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_PATCH = _REPO / "scripts" / "patch_2026_12_15_stroke_fitment.py"
_HP = "engine.peak_power_hp"
_FI_TYPES = {"turbo", "sc_centrifugal", "sc_roots", "sc_twin_screw"}


def _load_patch():
    spec = importlib.util.spec_from_file_location("patch_stroke_fitment", _PATCH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def db_path():
    tmp = tempfile.mkdtemp(prefix="mq_stroke_fitment_")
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


@pytest.fixture(scope="module")
def bikes(conn):
    return [
        enrich_bike_row_for_fitment(conn, dict(r))
        for r in conn.execute("SELECT * FROM bike_models ORDER BY id")
    ]


@pytest.fixture(scope="module")
def two_strokes(bikes):
    out = [b for b in bikes if b.get("stroke_type") == 2]
    assert len(out) >= 20
    return out


def _rows(conn) -> list[dict]:
    rows = conn.execute(
        "SELECT p.*, pc.name AS category_name FROM parts p "
        "JOIN parts_categories pc ON pc.id = p.category_id ORDER BY p.id"
    )
    return [dict(r) for r in rows]


def _listed(conn) -> list[dict]:
    return [r for r in _rows(conn) if r["part_number"] in FOUR_STROKE_ONLY]


def _rules(row) -> dict:
    return json.loads(row["fitment_rules"])


def _stroke(row) -> int | None:
    return (_rules(row).get("match") or {}).get("stroke_type")


class TestListedRows:
    def test_every_listed_row_is_four_stroke_only(self, conn, two_strokes):
        rows = _listed(conn)
        assert {r["part_number"] for r in rows} == set(FOUR_STROKE_ONLY)
        for row in rows:
            assert _stroke(row) == 4, row["part_number"]
            assert not [b for b in two_strokes if is_compatible(row, b)[0]]

    def test_the_rule_drops_only_two_strokes(self, conn, bikes):
        for row in _listed(conn):
            rules = _rules(row)
            del rules["match"]["stroke_type"]
            without = {**row, "fitment_rules": json.dumps(rules)}
            assert four_stroke_fitment(rules) == _rules(row)
            before = {b["id"] for b in bikes if is_compatible(without, b)[0]}
            after = {b["id"] for b in bikes if is_compatible(row, b)[0]}
            lost = before - after
            assert after <= before, row["part_number"]
            # A row narrowed to the bikes its maker lists (mod audit section
            # 46, seed_catalogs/maker_lines_daytona.py) names no two-stroke,
            # so its stroke rule is a guard that drops nothing.
            assert lost or rules["match"].get("models"), row["part_number"]
            by_id = {b["id"]: b for b in bikes}
            assert all(by_id[i].get("stroke_type") == 2 for i in lost)


class TestNoFourStrokePartOnATwoStroke:
    def test_engine_and_boost_parts(self, conn, two_strokes):
        checked = 0
        for row in _rows(conn):
            params = {}
            for key in ("param_overrides", "param_deltas", "param_multipliers"):
                params.update(json.loads(row[key] or "{}"))
            engine = exclusive_slot(row) in ("exhaust", "exhaust+ecu", "ecu")
            boost = params.get("forced_induction.boost_type") in _FI_TYPES
            if not (engine or boost):
                continue
            checked += 1
            if row["fitment_rules"] and _stroke(row) == 2:
                continue
            fits = [b["model_name"] for b in two_strokes if is_compatible(row, b)[0]]
            assert not fits, (row["part_number"], fits[:3])
        assert checked >= 150


class TestSmallExhaustClass:
    def test_small_band_slip_on_is_in_the_small_class(self, conn, bikes):
        # (Red Baron's shorty slip-on, the example here before, was removed in
        # mod audit section 49 and restored as unverified in section 51)
        (row,) = [r for r in _rows(conn) if r["part_number"] == "FMF-PC4-SM"]
        assert "FMF-PC4-SM" in SMALL_EXHAUSTS
        hps = [b["peak_power_hp"] for b in bikes if is_compatible(row, b)[0]]
        assert max(hps) <= 50.4
        mult = json.loads(row["param_multipliers"])
        assert mult[_HP] == SMALL_EXHAUST_GAIN
        assert _HP not in json.loads(row["param_deltas"] or "{}")


class TestPatchAndSeed:
    def test_patch_is_idempotent_and_fixes_an_unpatched_copy(self, db_path, conn):
        patch = _load_patch()
        res = patch.apply(db_path)
        assert res["stroke_rule_added"] == res["exhaust_class_rows_changed"] == 0
        shipped = {r["id"]: r["fitment_rules"] for r in _listed(conn)}
        tmp = tempfile.mkdtemp(prefix="mq_stroke_fitment_old_")
        try:
            old = os.path.join(tmp, "old.db")
            shutil.copyfile(db_path, old)
            c = sqlite3.connect(old)
            c.row_factory = sqlite3.Row
            for row in _listed(c):
                rules = _rules(row)
                del rules["match"]["stroke_type"]
                c.execute(
                    "UPDATE parts SET fitment_rules=? WHERE id=?",
                    (json.dumps(rules), row["id"]),
                )
            c.execute(
                "UPDATE parts SET param_deltas=?, param_multipliers=NULL "
                "WHERE part_number='FMF-PC4-SM'",
                (json.dumps({_HP: 2.0, "engine.peak_torque_nm": 1.2}),),
            )
            c.commit()
            c.close()
            res = patch.apply(old)
            assert res["stroke_rule_added"] == len(FOUR_STROKE_ONLY)
            assert res["exhaust_class_rows_changed"] == 1
            c = sqlite3.connect(old)
            c.row_factory = sqlite3.Row
            for row in _listed(c):
                assert json.loads(row["fitment_rules"]) == json.loads(
                    shipped[row["id"]]
                ), row["part_number"]
            c.close()
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_protected_rows_are_left_alone(self, db_path):
        c = sqlite3.connect(db_path)
        try:
            top = c.execute("SELECT MAX(id) FROM parts").fetchone()[0]
            res = apply_four_stroke_fitment(c, min_id=top, dry_run=True)
            assert res == {"changed": [], "unchanged": [], "missing": []}
        finally:
            c.close()

    def test_fresh_seed_carries_the_same_rules(self, conn):
        """Seed-source fold rule: the patch is never the only carrier."""
        from motoquant.database.connection import MotoQuantDB
        from motoquant.database.seed import seed_all

        logging.disable(logging.CRITICAL)
        try:
            fresh = MotoQuantDB(":memory:")
            fresh.initialize()
            seed_all(fresh)
            fresh.conn.row_factory = sqlite3.Row
            seeded = {
                (r["brand"], r["part_number"]): _stroke(r) for r in _listed(fresh.conn)
            }
            fresh.close()
        finally:
            logging.disable(logging.NOTSET)
        # (other parts of a rule can differ: older patches refined some
        # descriptions and categories in the shipped catalog only)
        shipped = {(r["brand"], r["part_number"]): _stroke(r) for r in _listed(conn)}
        assert seeded == shipped
        assert set(seeded.values()) == {4}
