"""
tests/test_mod_physics_2026_12.py
=================================
December 2026 mod audit (reports/mod_audit_2026_12.md): a part changes ET and
trap only through a physical mechanism, and every surface builds the same
bike from the same request.

* ``scripts/patch_2026_12_15_mod_physics.py``: steering dampers set no launch
  rpm, shocks change neither grip nor ride height, lowering parts lower the
  CoG by half their stated drop, every nitrous kit is on the nitrous model,
  quickshifters set an absolute shift time, fuel hardware adds no power; the
  seed sources carry the same values.
* ``parts.build.plan_build``: one part per physical slot (the optimizer's
  rule) in the sim routes, the chat agent and the CLI, applied in one order.
* ``tire_repo.swapped_rear_mu``: a rear-tyre swap scales grip by the ratio of
  the new tyre to the bike's OEM tyre, so fitting the OEM tyre is a no-op.

Every check reads the shipped ``motoquant.db`` through a temp copy.
"""

from __future__ import annotations

import importlib.util
import json
import logging
import os
import shutil
import sqlite3
import tempfile
import warnings
from pathlib import Path

import pytest

from motoquant.analysis.roi import exclusive_slot, slot_atoms
from motoquant.database.bridge import apply_part_to_config, db_row_to_config
from motoquant.database.parts_repo import enrich_bike_row_for_fitment
from motoquant.database.tire_repo import oem_rear_tyre_mu, swapped_rear_mu
from motoquant.engine_select import run_quarter
from motoquant.parts import is_compatible
from motoquant.parts.build import (
    SKIP_DOES_NOT_FIT,
    SKIP_SLOT_TAKEN,
    SKIP_UNKNOWN,
    plan_build,
)

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_PATCH = _REPO / "scripts" / "patch_2026_12_15_mod_physics.py"
_PARAMS = ("param_overrides", "param_deltas", "param_multipliers")


def _load_patch():
    spec = importlib.util.spec_from_file_location("patch_mod_physics", _PATCH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def db_path():
    tmp = tempfile.mkdtemp(prefix="mq_mod_physics_")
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


def _parts(conn, where="1=1", params=()):
    return [
        dict(r)
        for r in conn.execute(
            "SELECT p.*, pc.name AS category_name FROM parts p "
            "JOIN parts_categories pc ON pc.id = p.category_id "
            f"WHERE {where} ORDER BY p.id",
            params,
        )
    ]


def _params(row) -> dict:
    return {k: json.loads(row[k]) if row[k] else None for k in _PARAMS}


def _written(row) -> set[str]:
    out: set[str] = set()
    for v in _params(row).values():
        out |= set(v or {})
    return out


def _fit_row(conn, bike_id):
    row = dict(
        conn.execute("SELECT * FROM bike_models WHERE id=?", (bike_id,)).fetchone()
    )
    return enrich_bike_row_for_fitment(conn, row)


def _cfg(conn, bike_id):
    row = conn.execute(
        "SELECT * FROM bike_configs WHERE bike_model_id=? AND is_current=1 "
        "ORDER BY version DESC LIMIT 1",
        (bike_id,),
    ).fetchone()
    return db_row_to_config(dict(row))


def _apply(cfg, part):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return apply_part_to_config(
            cfg, {k: v for k, v in part.items() if k != "category_name"}
        )


# ─────────────────────────────────────────────────────────────────────────────
# The data patch
# ─────────────────────────────────────────────────────────────────────────────


class TestPatch:
    def test_shipped_catalog_is_patched(self, db_path):
        res = _load_patch().apply(db_path, dry_run=True)
        assert res["missing"] == []
        assert res["changed"] == 0, res

    def test_patch_fixes_an_unpatched_row_and_is_idempotent(self, db_path):
        patch = _load_patch()
        tmp = tempfile.NamedTemporaryFile(suffix=".db", delete=False)
        tmp.close()
        try:
            shutil.copyfile(db_path, tmp.name)
            c = sqlite3.connect(tmp.name)
            ecu = c.execute(
                "SELECT id FROM parts_categories WHERE name='ecu'"
            ).fetchone()[0]
            c.execute(
                "UPDATE parts SET param_overrides=?, category_id=? WHERE part_number=?",
                (json.dumps({"staging.launch_rpm": 3500}), ecu, "GPR-V5-RACE"),
            )
            c.execute(
                "UPDATE parts SET param_deltas=?, param_overrides=NULL WHERE part_number=?",
                (
                    json.dumps(
                        {"engine.peak_power_hp": 20, "chassis.dry_mass_kg": 3.5}
                    ),
                    "NOS-WET-20-COMMUTER",
                ),
            )
            c.commit()
            c.close()
            assert patch.apply(tmp.name)["changed"] == 2
            assert patch.apply(tmp.name)["changed"] == 0
            c = sqlite3.connect(tmp.name)
            c.row_factory = sqlite3.Row
            damper = _parts(c, "p.part_number='GPR-V5-RACE'")[0]
            assert damper["category_name"] == "suspension"
            assert _written(damper) == set()
            nos = _parts(c, "p.part_number='NOS-WET-20-COMMUTER'")[0]
            assert _params(nos)["param_deltas"] == {"chassis.dry_mass_kg": 3.5}
            assert (
                _params(nos)["param_overrides"]["forced_induction.n2o_hp_per_stage"]
                == 20.0
            )
            c.close()
        finally:
            os.unlink(tmp.name)

    def test_fresh_seed_carries_every_fix(self, conn):
        """Seed-source fold rule: the patch is never the only carrier."""
        from motoquant.database.connection import MotoQuantDB
        from motoquant.database.seed import seed_all

        patch = _load_patch()
        logging.disable(logging.CRITICAL)
        try:
            fresh = MotoQuantDB(":memory:")
            fresh.initialize()
            seed_all(fresh)
            seeded = {r["part_number"]: r for r in _parts(fresh.conn)}
            fresh.close()
        finally:
            logging.disable(logging.NOTSET)
        shipped = {r["part_number"]: r for r in _parts(conn)}
        for pn in patch.FIXES:
            assert pn in seeded, f"{pn} is not seeded"
            assert _params(seeded[pn]) == _params(shipped[pn]), pn
            assert seeded[pn]["category_name"] == shipped[pn]["category_name"], pn


class TestEachPartHasAMechanism:
    def test_every_nitrous_kit_is_on_the_nitrous_model(self, conn):
        kits = _parts(conn, "pc.name='nitrous'")
        # 14 after mod audit sections 68-69 removed three phantom kits; 10
        # after section 74 removed four Nitrous Express rows
        assert len(kits) >= 10
        for k in kits:
            p = _params(k)
            o = p["param_overrides"] or {}
            specs = json.loads(k["specifications"] or "{}")
            shot = specs.get("hp_shot", specs.get("shot_hp"))
            label = f"#{k['id']} {k['model_name']}"
            assert o.get("forced_induction.boost_type") == "n2o", label
            total = (
                o["forced_induction.n2o_hp_per_stage"]
                * o["forced_induction.n2o_stages"]
            )
            assert total == pytest.approx(shot), label
            for key in ("param_deltas", "param_multipliers"):
                assert not any(path.startswith("engine.") for path in p[key] or {}), (
                    label
                )

    def test_every_shifter_sets_an_absolute_shift_time(self, conn):
        for k in _parts(conn, "pc.name IN ('quickshifter', 'air_shifter')"):
            p = _params(k)
            label = f"#{k['id']} {k['model_name']}"
            assert "drivetrain.total_shift_time_ms" not in (p["param_deltas"] or {}), (
                label
            )
            assert (p["param_overrides"] or {}).get("drivetrain.total_shift_time_ms"), (
                label
            )

    def test_stated_shift_times_are_used(self, conn):
        for k in _parts(conn, "pc.name='quickshifter'"):
            specs = json.loads(k["specifications"] or "{}")
            stated = specs.get("shift_time_ms", specs.get("cut_time_ms"))
            if stated is None:
                continue
            got = _params(k)["param_overrides"]["drivetrain.total_shift_time_ms"]
            assert got == pytest.approx(stated), f"#{k['id']} {k['model_name']}"

    def test_fuel_delivery_hardware_adds_no_power(self, conn):
        hardware = ("pump", "injector", "rail", "surge_tank", "regulator", "line")
        checked = 0
        for k in _parts(conn, "pc.name='fuel_system'"):
            slot = exclusive_slot(k) or ""
            if slot.split(":")[-1] not in hardware:
                continue
            checked += 1
            assert not any(p.startswith("engine.") for p in _written(k)), (
                f"#{k['id']} {k['model_name']} ({slot})"
            )
        # 9 since mod audit section 83 removed two pumps and a fuel rail
        # their makers do not sell for the bike
        assert checked >= 9

    def test_suspension_changes_no_grip_launch_or_power(self, conn):
        for k in _parts(conn, "pc.name='suspension'"):
            bad = {
                p
                for p in _written(k)
                if p.startswith(("tires.", "staging.", "engine.", "drivetrain."))
            }
            assert not bad, f"#{k['id']} {k['model_name']}: {bad}"

    def test_only_lowering_parts_move_the_cog(self, conn):
        for k in _parts(conn):
            if "chassis.cog_height_mm" in _written(k):
                assert exclusive_slot(k) == "lowering_kit", (
                    f"#{k['id']} {k['model_name']}"
                )

    def test_lowering_parts_drop_the_cog_by_half_their_stated_drop(self, conn):
        # the Galfer kit was removed in mod audit section 83
        k = _parts(conn, "p.part_number=?", ("BR-LOWER-LINK",))[0]
        drop = json.loads(k["specifications"])["drop_mm"]
        assert k["category_name"] == "lowering_kit"
        assert _params(k)["param_deltas"]["chassis.cog_height_mm"] == pytest.approx(
            -0.5 * drop
        )

    def test_steering_damper_does_not_change_the_launch(self, conn):
        """A bike with a stock two-step used to launch at the damper's 3,500 rpm."""
        damper = _parts(conn, "p.part_number='GPR-V5-RACE'")[0]
        for row in conn.execute(
            "SELECT bike_model_id FROM bike_configs WHERE is_current=1 "
            "AND json_extract(staging_params, '$.two_step') = 1"
        ):
            bike = row["bike_model_id"]
            if not is_compatible(damper, _fit_row(conn, bike))[0]:
                continue
            cfg = _cfg(conn, bike)
            assert run_quarter(_apply(cfg, damper)).time_quarter == pytest.approx(
                run_quarter(cfg).time_quarter, abs=1e-9
            )
            return
        pytest.skip("no stock two-step bike the damper fits")


# ─────────────────────────────────────────────────────────────────────────────
# One part per slot, one order
# ─────────────────────────────────────────────────────────────────────────────


class TestSlots:
    def test_ecu_slot_holds_only_the_engine_map(self, conn):
        by_pn = {r["part_number"]: r for r in _parts(conn)}
        assert exclusive_slot(by_pn["HT-IFLASH"]) == "ecu"  # fuel controller
        assert exclusive_slot(by_pn["BAZZAZ-BKN"]) == "ecu"
        for r in _parts(conn, "pc.name='ecu'"):
            t = json.loads(r["specifications"] or "{}").get("type")
            slot = exclusive_slot(r)
            if t in ("cylinder_head", "head_insert", "cylinder_head_big_bore"):
                assert slot == "cylinder_head", r["model_name"]
            elif t in ("cdi_ignition", "programmable_cdi", "race_stator_cdi_combo"):
                assert slot == "ignition", r["model_name"]
            elif t and "powervalve" in t:
                assert slot == "powervalve_controller", r["model_name"]
        dampers = _parts(conn, "p.part_number IN ('GPR-V5-RACE', 'GPR-STV-RE650')")
        assert {exclusive_slot(d) for d in dampers} == {"steering_damper"}

    def test_plan_build_takes_the_first_part_in_each_slot(self, conn):
        fit = _fit_row(conn, 1)  # GSX-R 1000 K5 catalog row
        fits = [p for p in _parts(conn) if is_compatible(p, fit)[0]]
        exhausts = [p["id"] for p in fits if exclusive_slot(p) == "exhaust"][:2]
        boost = [p["id"] for p in fits if exclusive_slot(p) == "boost_kit"]
        nitrous = [p["id"] for p in fits if p["category_name"] == "nitrous"][:1]
        turbo = [p["id"] for p in fits if p["category_name"] == "boost_kit"][:1]
        engine_map = [p["id"] for p in fits if exclusive_slot(p) == "ecu"]
        assert len(exhausts) == 2 and boost and len(engine_map) >= 2
        ids = exhausts + nitrous + turbo + engine_map[:2] + [987654]
        plan = plan_build(conn, ids, fit)
        got = {p["id"] for p in plan.parts}
        assert exhausts[0] in got and exhausts[1] not in got
        assert engine_map[0] in got and engine_map[1] not in got
        if nitrous and turbo:
            assert nitrous[0] in got and turbo[0] not in got
        reasons = {d["id"]: d["reason"] for d in plan.skipped}
        assert reasons[exhausts[1]] == SKIP_SLOT_TAKEN
        assert reasons[engine_map[1]] == SKIP_SLOT_TAKEN
        assert reasons[987654] == SKIP_UNKNOWN
        assert [d["id"] for d in plan.skipped] == [i for i in ids if i in reasons]

    def test_plan_build_order_does_not_depend_on_request_order(self, conn):
        fit = _fit_row(conn, 1)
        fits = [p for p in _parts(conn) if is_compatible(p, fit)[0]]
        # one part per slot: a part whose slot shares an atom with one already
        # picked (an exhaust with a map takes "exhaust" and "ecu") would clash,
        # and a clash goes to whichever part is asked for first
        pick, seen = [], set()
        for p in fits:
            s = exclusive_slot(p)
            atoms = slot_atoms(s)
            if s and s != "boost_kit" and not atoms & seen:
                seen |= atoms
                pick.append(p["id"])
        assert len(pick) >= 5
        a = [p["id"] for p in plan_build(conn, pick, fit).parts]
        b = [p["id"] for p in plan_build(conn, list(reversed(pick)), fit).parts]
        assert a == b

    def test_misfit_is_reported_before_the_slot(self, conn):
        fit = _fit_row(conn, 1)
        misfit = next(
            p for p in _parts(conn, "pc.name='exhaust'") if not is_compatible(p, fit)[0]
        )
        plan = plan_build(conn, [misfit["id"]], fit)
        assert plan.parts == []
        assert plan.skipped[0]["reason"] == SKIP_DOES_NOT_FIT


# ─────────────────────────────────────────────────────────────────────────────
# Tyre swaps
# ─────────────────────────────────────────────────────────────────────────────


class TestTyreSwap:
    def test_ratio_rule(self):
        assert swapped_rear_mu(1.15, 1.32, 1.32) == pytest.approx(1.15)
        assert swapped_rear_mu(1.15, 1.452, 1.32) == pytest.approx(1.15 * 1.1)
        assert swapped_rear_mu(1.15, 1.75, None) == pytest.approx(1.75)

    def test_oem_tyre_lookup(self, conn):
        row = conn.execute(
            "SELECT btf.bike_model_id, tm.mu_peak FROM bike_tire_fitments btf "
            "JOIN tire_models tm ON tm.id = btf.tire_model_id "
            "WHERE btf.position='rear' AND btf.fitment_type='oem' LIMIT 1"
        ).fetchone()
        assert oem_rear_tyre_mu(conn, row["bike_model_id"]) == pytest.approx(
            row["mu_peak"]
        )
        assert oem_rear_tyre_mu(conn, None) is None
        assert oem_rear_tyre_mu(conn, 987654) is None


@pytest.fixture(scope="module")
def client(db_path):
    pytest.importorskip("fastapi")
    from fastapi.testclient import TestClient

    import motoquant.api as api

    prior = os.environ.get("MOTOQUANT_DB")
    os.environ["MOTOQUANT_DB"] = db_path

    def _close():
        if getattr(api, "_db_conn", None) is not None:
            try:
                api._db_conn.close()
            except Exception:
                pass
        api._db_conn = None
        if hasattr(api, "_db_facade"):
            api._db_facade = None

    _close()
    yield TestClient(api.app)
    _close()
    if prior is None:
        os.environ.pop("MOTOQUANT_DB", None)
    else:
        os.environ["MOTOQUANT_DB"] = prior


@pytest.fixture(autouse=False)
def _no_limits():
    from motoquant import ratelimit

    ratelimit.reset()


class TestRoutes:
    def test_fitting_the_oem_rear_tyre_changes_nothing(self, client, conn, _no_limits):
        """The Duke 390's stock grip is 1.15, its OEM rear is listed at 1.32."""
        rows = conn.execute(
            "SELECT btf.bike_model_id AS bike, btf.tire_model_id AS tyre, tm.mu_peak AS mu "
            "FROM bike_tire_fitments btf JOIN tire_models tm ON tm.id = btf.tire_model_id "
            "WHERE btf.position='rear' AND btf.fitment_type='oem' ORDER BY btf.bike_model_id"
        ).fetchall()
        checked = 0
        for r in rows:
            stock_mu = _cfg(conn, r["bike"]).tires.mu_peak
            if abs(stock_mu - r["mu"]) < 0.1:
                continue
            from motoquant import ratelimit

            ratelimit.reset()
            plain = client.post("/api/simulate", json={"bike_id": r["bike"]}).json()
            swap = client.post(
                "/api/simulate", json={"bike_id": r["bike"], "rear_tire_id": r["tyre"]}
            ).json()
            assert swap["et_quarter_s"] == pytest.approx(
                plain["et_quarter_s"], abs=1e-6
            ), r["bike"]
            checked += 1
            if checked == 6:
                break
        assert checked == 6

    def test_second_part_in_a_slot_is_skipped(self, client, _no_limits):
        parts = client.get(
            "/api/parts", params={"bike_id": 1, "category": "exhaust", "limit": 50}
        ).json()["parts"]
        a, b = parts[0]["id"], parts[1]["id"]
        out = client.post(
            "/api/simulate", json={"bike_id": 1, "part_ids": [a, b]}
        ).json()
        assert [p["id"] for p in out["parts_applied"]] == [a]
        assert [(d["id"], d["reason"]) for d in out["parts_skipped_detail"]] == [
            (b, SKIP_SLOT_TAKEN)
        ]
        only_a = client.post(
            "/api/simulate", json={"bike_id": 1, "part_ids": [a]}
        ).json()
        assert out["et_quarter_s"] == only_a["et_quarter_s"]

    def test_parts_list_carries_the_slot(self, client, conn, _no_limits):
        rows = client.get("/api/parts", params={"limit": 5000}).json()["parts"]
        by_id = {r["id"]: r for r in _parts(conn)}
        assert len(rows) == len(by_id)
        for r in rows:
            assert r["slot"] == exclusive_slot(by_id[r["id"]]), r["id"]
