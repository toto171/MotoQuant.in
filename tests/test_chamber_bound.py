"""
tests/test_chamber_bound.py
===========================
December 2026 mod audit (reports/mod_audit_2026_12.md, section 23): two-stroke
expansion chambers gain no more than the largest measured chamber gain.

* the bound is Cycle World's RD350 figures (as read twice in
  scripts/build_tests.json) through Hale's relations, and every other
  measured chamber test sits inside it;
* on the shipped catalog every chamber row keeps every bike it fits inside
  the bound; a capped row's listed smallest bike is its smallest fitted bike,
  and it keeps its old figure for ``restore_bounded``; rows inside the bound
  keep the figures they were seeded with;
* the evidence file's rows match the shipped catalog;
* the patch is idempotent and fixes an unpatched copy; a fresh seed carries
  the caps (seed-source fold).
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

from motoquant.database.parts_repo import enrich_bike_row_for_fitment
from motoquant.database.seed_catalogs.chamber_bound import (
    BOUND_KEY,
    CAPS,
    CHAMBER_GAIN_BOUND,
    ET_POWER_RATIO,
    RD350_CHAMBERS,
    RD350_STOCK,
    RD350_TEST_ID,
    TRAP_POWER_RATIO,
    apply_chamber_bound,
    capped_deltas,
    restore_bounded,
)
from motoquant.parts import is_compatible

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_PATCH = _REPO / "scripts" / "patch_2026_12_15_chamber_bound.py"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"
_BUILD_TESTS = _REPO / "scripts" / "build_tests.json"
_HP = "engine.peak_power_hp"
_TQ = "engine.peak_torque_nm"


def _j(v) -> dict:
    return json.loads(v) if v else {}


def _load_patch():
    spec = importlib.util.spec_from_file_location("patch_chamber_bound", _PATCH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _chamber_rows(conn) -> list[dict]:
    conn.row_factory = sqlite3.Row
    return [
        dict(r)
        for r in conn.execute(
            "SELECT * FROM parts WHERE param_overrides LIKE '%expansion_chamber%' "
            "ORDER BY id"
        )
    ]


@pytest.fixture(scope="module")
def evidence():
    return json.loads(_EVIDENCE.read_text())["chamber_bound"]


@pytest.fixture(scope="module")
def db_path():
    tmp = tempfile.mkdtemp(prefix="mq_chamber_bound_")
    path = os.path.join(tmp, "motoquant.db")
    shutil.copyfile(_SHIPPED_DB, path)
    yield path
    shutil.rmtree(tmp, ignore_errors=True)


@pytest.fixture(scope="module")
def shipped(db_path):
    c = sqlite3.connect(db_path)
    try:
        rows = _chamber_rows(c)
        c.row_factory = sqlite3.Row
        bikes = [
            enrich_bike_row_for_fitment(c, dict(r))
            for r in c.execute("SELECT * FROM bike_models ORDER BY id")
        ]
    finally:
        c.close()
    fits = {
        r["part_number"]: [b for b in bikes if is_compatible(r, b)[0]] for r in rows
    }
    return {r["part_number"]: r for r in rows}, fits


class TestBound:
    def test_bound_is_the_cycle_world_figures(self):
        tests = {t["id"]: t for t in json.loads(_BUILD_TESTS.read_text())["tests"]}
        reads = tests[RD350_TEST_ID]["reads"]
        for key in ("read_1", "read_2"):
            r = reads[key]
            assert (r["stock_et_s"], r["stock_trap_mph"]) == RD350_STOCK
            assert (r["build_et_s"], r["build_trap_mph"]) == pytest.approx(
                RD350_CHAMBERS
            )
        assert TRAP_POWER_RATIO == pytest.approx((92.30 / 86.35) ** 3)
        assert ET_POWER_RATIO == pytest.approx((14.82 / 13.91) ** 3)
        assert CHAMBER_GAIN_BOUND == TRAP_POWER_RATIO == pytest.approx(1.2213, abs=1e-4)

    def test_the_two_estimates_agree(self):
        assert abs(TRAP_POWER_RATIO - ET_POWER_RATIO) < 0.015

    def test_other_measured_chambers_sit_inside_the_bound(self, evidence):
        (ninja, mxa) = evidence["other_tests"]
        assert ninja["read_1"] and ninja["read_2"] and ninja["read_2_by"]
        for name, dk in ninja["chambers_dk"].items():
            printed = f"{dk:.2f}".replace(".", ",")
            assert printed in ninja["read_1"] and printed in ninja["read_2"], name
            assert dk / ninja["stock_dk"] < CHAMBER_GAIN_BOUND, name
        assert ninja["power_ratios"] == [
            round(dk / ninja["stock_dk"], 4) for dk in ninja["chambers_dk"].values()
        ]
        pipes = json.loads(_EVIDENCE.read_text())["two_stroke_pipes"]
        assert pipes, "the MXA figures live in section 21's evidence"
        for ratio in mxa["power_ratios"].values():
            assert ratio < CHAMBER_GAIN_BOUND

    def test_cap_rule(self):
        d = {_HP: 4, _TQ: 2, "chassis.dry_mass_kg": -1.5}
        out = capped_deltas(d, 11.0)
        assert out[_HP] == 2.43 and out[_TQ] == pytest.approx(1.22, abs=0.01)
        assert out["chassis.dry_mass_kg"] == -1.5
        assert 1 + out[_HP] / 11.0 <= CHAMBER_GAIN_BOUND
        inside = {_HP: 2, _TQ: 1}
        assert capped_deltas(inside, 11.0) is inside


class TestShippedRows:
    def test_every_chamber_keeps_every_bike_inside_the_bound(self, shipped):
        rows, fits = shipped
        # fourteen, thirteen since mod audit section 34 removed the Yezdi row,
        # fourteen again since section 37 split the Arrow 250 row into three
        # Tyga rows and removed the NS400R row
        assert len(rows) == 14
        for pn, row in rows.items():
            hp = _j(row["param_deltas"])[_HP]
            for bike in fits[pn]:
                ratio = 1 + hp / bike["peak_power_hp"]
                assert ratio <= CHAMBER_GAIN_BOUND + 1e-9, (pn, bike["model_name"])

    def test_capped_rows_name_their_smallest_bike(self, shipped):
        rows, fits = shipped
        for pn, (bike, hp) in CAPS.items():
            smallest = min(fits[pn], key=lambda b: b["peak_power_hp"])
            assert smallest["model_name"] == bike, pn
            assert smallest["peak_power_hp"] == hp, pn
            held = _j(rows[pn]["specifications"])[BOUND_KEY]
            assert held["smallest_bike"] == bike
            assert held["bound"] == round(CHAMBER_GAIN_BOUND, 4)
            # the cap sits on the bound on that bike (rounded down to 0.01 hp)
            new = _j(rows[pn]["param_deltas"])[_HP]
            assert CHAMBER_GAIN_BOUND - 0.01 / hp <= 1 + new / hp <= CHAMBER_GAIN_BOUND

    def test_only_rows_above_the_bound_are_capped(self, shipped):
        rows, fits = shipped
        for pn, row in rows.items():
            specs = _j(row["specifications"])
            if pn in CAPS:
                was = specs[BOUND_KEY]["param_deltas"][_HP]
                smallest = min(b["peak_power_hp"] for b in fits[pn])
                assert 1 + was / smallest > CHAMBER_GAIN_BOUND, pn
            else:
                assert BOUND_KEY not in specs, pn

    def test_capped_values_stay_marked_unsourced(self, shipped):
        rows, _ = shipped
        for pn in CAPS:
            marks = _j(rows[pn]["specifications"])["unsourced"]
            assert _HP in marks and _TQ in marks, pn

    def test_evidence_matches_the_catalog(self, shipped, evidence):
        rows, fits = shipped
        by_pn = {r["part_number"]: r for r in evidence["rows"]}
        assert set(by_pn) == set(rows)
        for pn, row in rows.items():
            e = by_pn[pn]
            d = _j(row["param_deltas"])
            assert e["power_delta_hp"][1] == d[_HP], pn
            assert e["torque_delta_nm"][1] == d[_TQ], pn
            assert e["capped"] == (pn in CAPS), pn
            assert [b["bike"] for b in e["bikes"]] == [
                b["model_name"] for b in fits[pn]
            ], pn
        assert evidence["rd350"]["bound"] == round(CHAMBER_GAIN_BOUND, 4)


class TestPatchAndSeed:
    def test_restore_then_patch_round_trips(self, db_path):
        patch = _load_patch()
        assert patch.apply(db_path) == {"changed": 0, "missing": []}
        tmp = tempfile.mkdtemp(prefix="mq_chamber_bound_old_")
        try:
            old = os.path.join(tmp, "old.db")
            shutil.copyfile(db_path, old)
            c = sqlite3.connect(old)
            shipped = _chamber_rows(c)
            assert sorted(restore_bounded(c)) == sorted(CAPS)
            restored = {r["part_number"]: r for r in _chamber_rows(c)}
            for pn in CAPS:
                was = _j(
                    next(r for r in shipped if r["part_number"] == pn)["specifications"]
                )[BOUND_KEY]["param_deltas"]
                d = _j(restored[pn]["param_deltas"])
                assert {k: d[k] for k in was} == was, pn
                assert BOUND_KEY not in _j(restored[pn]["specifications"]), pn
            c.close()
            assert patch.apply(old) == {"changed": len(CAPS), "missing": []}
            c = sqlite3.connect(old)
            for a, b in zip(shipped, _chamber_rows(c)):
                assert _j(a["param_deltas"]) == _j(b["param_deltas"]), a["part_number"]
                assert _j(a["specifications"]) == _j(b["specifications"]), a[
                    "part_number"
                ]
            c.close()
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_a_capped_row_recaps_from_its_original_figure(self, db_path):
        tmp = tempfile.mkdtemp(prefix="mq_chamber_bound_recap_")
        try:
            path = os.path.join(tmp, "recap.db")
            shutil.copyfile(db_path, path)
            c = sqlite3.connect(path)
            pn = "JL-RD-350-400"
            (deltas_json,) = c.execute(
                "SELECT param_deltas FROM parts WHERE part_number=?", (pn,)
            ).fetchone()
            shipped = _j(deltas_json)
            stale = dict(shipped, **{_HP: 8.8, _TQ: 4.9})
            c.execute(
                "UPDATE parts SET param_deltas=? WHERE part_number=?",
                (json.dumps(stale), pn),
            )
            c.commit()
            assert apply_chamber_bound(c)["changed"] == [pn]
            (after,) = c.execute(
                "SELECT param_deltas FROM parts WHERE part_number=?", (pn,)
            ).fetchone()
            assert _j(after) == shipped
            c.close()
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_protected_rows_are_left_alone(self, db_path):
        c = sqlite3.connect(db_path)
        try:
            top = c.execute("SELECT MAX(id) FROM parts").fetchone()[0]
            res = apply_chamber_bound(c, min_id=top, dry_run=True)
            assert res["changed"] == [] and res["unchanged"] == []
        finally:
            c.close()

    def test_fresh_seed_carries_the_caps(self, shipped):
        """Seed-source fold rule: the patch is never the only carrier."""
        from motoquant.database.connection import MotoQuantDB
        from motoquant.database.seed import seed_all

        logging.disable(logging.CRITICAL)
        try:
            fresh = MotoQuantDB(":memory:")
            fresh.initialize()
            seed_all(fresh)
            rows = {r["part_number"]: r for r in _chamber_rows(fresh.conn)}
            fresh.close()
        finally:
            logging.disable(logging.NOTSET)
        shipped_rows, _ = shipped
        for pn, row in shipped_rows.items():
            assert _j(rows[pn]["param_deltas"]) == _j(row["param_deltas"]), pn
            assert _j(rows[pn]["specifications"]).get(BOUND_KEY) == _j(
                row["specifications"]
            ).get(BOUND_KEY), pn
