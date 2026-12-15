"""An exhaust whose figure already includes an ECU map holds the engine-map slot.

Akrapovič measures four of its full systems (Fireblade, RSV4, Africa Twin,
Panigale) with an ECU map it calls mandatory or ships in the kit
(``seed_catalogs/maker_dyno.REMAP_INCLUDED`` ->
``specifications.includes_ecu_map``), and the litre-superbike full systems
carry the median of such tables (``seed_catalogs/full_systems.
LITRE_SUPERBIKE_FULL_SYSTEMS``, mod audit section 17). Their power multiplier
already contains a map, and a bike runs one map, so an ECU flash, piggyback or
fuel controller must not add its own gain on top (December 2026 mod audit).
These tests pin the rule on every surface:

* ``roi.exclusive_slot`` gives such an exhaust ``'exhaust+ecu'``;
  ``slot_atoms`` and ``groups_overlap`` read it as two slots;
* the optimizer's knapsack never picks it with an engine-map part or a second
  exhaust, still picks a plain exhaust together with an ECU flash, and reaches
  the brute-force optimum on random instances;
* ``recommendations._find_next_upgrade`` does not offer an ECU flash to a
  build that carries it;
* ``parts.build.plan_build`` fits the first of the pair and skips the second,
  in either order, saying why;
* ``GET /api/parts`` carries the slot and ``POST /api/simulate`` refuses the
  pair.
"""

from __future__ import annotations

import itertools
import json
import os
import random
import shutil
import sqlite3
import tempfile
from pathlib import Path

import pytest

from motoquant.analysis.recommendations import _find_next_upgrade
from motoquant.analysis.roi import (
    MAP_EXHAUST_SLOT,
    PartROIResult,
    _bucket_weight,
    _grouped_knapsack,
    _knapsack_group_key,
    exclusive_slot,
    groups_overlap,
    includes_ecu_map,
    part_slots,
    slot_atoms,
)
from motoquant.database.parts_repo import enrich_bike_row_for_fitment
from motoquant.database.seed_catalogs.full_systems import (
    DUCATI_FULL_SYSTEMS,
    LITRE_SUPERBIKE_FULL_SYSTEMS,
)
from motoquant.database.seed_catalogs.maker_dyno import MAKER_DYNO, REMAP_INCLUDED
from motoquant.parts import is_compatible
from motoquant.parts.build import SKIP_SLOT_TAKEN, plan_build

_SHIPPED_DB = Path(__file__).resolve().parents[1] / "motoquant.db"
# every exhaust whose figure already includes a map
MAPPED = frozenset(REMAP_INCLUDED) | LITRE_SUPERBIKE_FULL_SYSTEMS | DUCATI_FULL_SYSTEMS


# ─────────────────────────────────────────────────────────────────────────────
# Fixtures and helpers
# ─────────────────────────────────────────────────────────────────────────────


@pytest.fixture(scope="module")
def db_path():
    tmp = tempfile.mkdtemp(prefix="mq_map_exhaust_")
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


def _parts(conn) -> list[dict]:
    return [
        dict(r)
        for r in conn.execute(
            "SELECT p.*, pc.name AS category_name FROM parts p "
            "JOIN parts_categories pc ON pc.id = p.category_id ORDER BY p.id"
        )
    ]


@pytest.fixture(scope="module")
def cases(conn):
    """Per map exhaust: a bike it fits, a plain exhaust and two engine-map
    parts (one an ECU flash or piggyback, one any) that fit the same bike."""
    parts = _parts(conn)
    bikes = [dict(r) for r in conn.execute("SELECT * FROM bike_models ORDER BY id")]
    out = []
    for m in (p for p in parts if includes_ecu_map(p)):
        for b in bikes:
            fit = enrich_bike_row_for_fitment(conn, dict(b))
            if not is_compatible(m, fit)[0]:
                continue
            fits = [p for p in parts if is_compatible(p, fit)[0]]
            plain = [p for p in fits if exclusive_slot(p) == "exhaust"]
            maps = [p for p in fits if exclusive_slot(p) == "ecu"]
            if plain and maps:
                out.append(
                    {
                        "map_exhaust": m,
                        "bike": b,
                        "fit": fit,
                        "plain": plain[0],
                        "ecu": maps[0],
                        "fuel": next(
                            (p for p in maps if p["category_name"] != "ecu"), maps[-1]
                        ),
                    }
                )
                break
    return out


def _mk(pid, cat, price, det):
    return PartROIResult(
        part_id=pid,
        part_name=f"P{pid}",
        brand="B",
        category=cat,
        category_display=cat,
        price_inr=float(price),
        price_usd=None,
        base_et_s=10.0,
        modified_et_s=10.0 - det,
        delta_et_s=float(det),
        delta_trap_ms=0.0,
        roi_score=float(det) / max(float(price), 1.0) * 1e5,
        cost_per_tenth_inr=float("inf"),
        is_compatible=True,
        availability="in_stock",
    )


def _gain(r):
    return r.delta_et_s


def _ids(parts):
    return sorted(r.part_id for r in parts)


# An instance's slots: map exhausts, plain exhausts, ECU flashes, fuel
# controllers (the 'ecu' slot through their alias) and a free air filter.
_KINDS = {
    "map": ("exhaust", MAP_EXHAUST_SLOT),
    "exhaust": ("exhaust", None),
    "ecu": ("ecu", None),
    "fuel": ("fuel_system", "fuel_system:controller"),
    "filter": ("air_filter", None),
    "solo": ("x", None),
}


def _instance(spec):
    """spec: [(pid, kind, price, gain)] -> (candidates, group_key)."""
    slot_of = {}
    cands = []
    for pid, kind, price, det in spec:
        cat, slot = _KINDS[kind]
        if slot:
            slot_of[pid] = slot
        cands.append(_mk(pid, cat, price, det))

    def key(r):
        return _knapsack_group_key(r, None, slot_of)

    return cands, key


def _atoms(r, key):
    k = key(r)
    return {("solo", r.part_id)} if isinstance(k, tuple) else set(slot_atoms(k))


def _legal(picks, key) -> bool:
    seen: set = set()
    for r in picks:
        a = _atoms(r, key)
        if a & seen:
            return False
        seen |= a
    return True


def _value(picks) -> int:
    return sum(int(round(_gain(r) * 1_000)) for r in picks)


# ─────────────────────────────────────────────────────────────────────────────
# Slot keys
# ─────────────────────────────────────────────────────────────────────────────


class TestSlotKeys:
    def test_slot_atoms(self):
        assert slot_atoms(None) == frozenset()
        assert slot_atoms("ecu") == frozenset({"ecu"})
        assert slot_atoms("sprocket:rear") == frozenset({"sprocket:rear"})
        assert slot_atoms(MAP_EXHAUST_SLOT) == frozenset({"exhaust", "ecu"})
        assert slot_atoms(frozenset({"a", "b"})) == frozenset({"a", "b"})

    def test_groups_overlap(self):
        both = frozenset({"exhaust", "ecu"})
        assert groups_overlap(both, "ecu") and groups_overlap("exhaust", both)
        assert groups_overlap(both, both)
        assert not groups_overlap(both, "air_filter")
        assert groups_overlap("ecu", "ecu") and not groups_overlap("ecu", "exhaust")
        assert groups_overlap(("__solo__", 7), ("__solo__", 7))
        assert not groups_overlap(("__solo__", 7), ("__solo__", 8))
        assert not groups_overlap(("__solo__", 7), both)

    def test_includes_ecu_map_never_raises(self):
        assert includes_ecu_map({"specifications": '{"includes_ecu_map": true}'})
        assert not includes_ecu_map({"specifications": "not json"})
        assert not includes_ecu_map({"specifications": None})
        assert not includes_ecu_map({})

    def test_catalog_rows_carry_the_two_slot_key(self, conn):
        parts = _parts(conn)
        mapped = {p["part_number"] for p in parts if includes_ecu_map(p)}
        assert mapped == MAPPED
        for p in parts:
            if p["part_number"] in MAPPED:
                assert p["category_name"] == "exhaust"
                assert exclusive_slot(p) == MAP_EXHAUST_SLOT, p["part_number"]
            elif p["part_number"] in MAKER_DYNO:
                assert exclusive_slot(p) == "exhaust", p["part_number"]
        slots = part_slots(parts)
        assert sum(1 for s in slots.values() if s == MAP_EXHAUST_SLOT) == len(MAPPED)

    def test_every_map_exhaust_has_a_test_bike(self, cases):
        assert {c["map_exhaust"]["part_number"] for c in cases} == MAPPED


# ─────────────────────────────────────────────────────────────────────────────
# Optimizer
# ─────────────────────────────────────────────────────────────────────────────


class TestKnapsack:
    def test_map_exhaust_alone_beats_a_weaker_pair(self):
        cands, key = _instance(
            [
                (1, "map", 100_000, 0.20),
                (2, "exhaust", 50_000, 0.08),
                (3, "ecu", 30_000, 0.10),
                (4, "filter", 5_000, 0.02),
            ]
        )
        assert _ids(_grouped_knapsack(cands, 10_000_000, _gain, key)) == [1, 4]

    def test_plain_exhaust_with_a_flash_beats_a_weaker_map_exhaust(self):
        cands, key = _instance(
            [
                (1, "map", 100_000, 0.20),
                (2, "exhaust", 50_000, 0.08),
                (3, "ecu", 30_000, 0.15),
                (4, "filter", 5_000, 0.02),
            ]
        )
        for budget in (10_000_000, 85_000, 200_000):
            assert _ids(_grouped_knapsack(cands, budget, _gain, key)) == [2, 3, 4]

    def test_binding_budget_picks_what_fits(self):
        cands, key = _instance(
            [
                (1, "map", 100_000, 0.30),
                (2, "exhaust", 50_000, 0.08),
                (3, "fuel", 30_000, 0.10),
            ]
        )
        assert _ids(_grouped_knapsack(cands, 99_000, _gain, key)) == [2, 3]
        assert _ids(_grouped_knapsack(cands, 100_000, _gain, key)) == [1]
        assert _ids(_grouped_knapsack(cands, 40_000, _gain, key)) == [3]

    def test_never_stacks_and_reaches_the_brute_force_optimum(self):
        rng = random.Random(2026_12_15)
        kinds = ["map", "map", "exhaust", "exhaust", "ecu", "fuel", "filter", "solo"]
        for trial in range(300):
            n = rng.randint(2, 9)
            spec = [
                (
                    i + 1,
                    rng.choice(kinds),
                    rng.choice([0, 99, 4_000, 15_000, 40_000, 90_000]),
                    round(rng.uniform(-0.03, 0.25), 3),
                )
                for i in range(n)
            ]
            cands, key = _instance(spec)
            budget = rng.choice([0, 20_000, 60_000, 130_000, 10_000_000])
            picks = _grouped_knapsack(cands, budget, _gain, key)
            assert _legal(picks, key), (trial, spec, budget)
            W = int(budget // 100)
            assert sum(_bucket_weight(r.price_inr, 100) for r in picks) <= W
            pool = [
                r
                for r in cands
                if int(round(_gain(r) * 1_000)) > 0
                and _bucket_weight(r.price_inr, 100) <= W
            ]
            best = 0
            for k in range(len(pool) + 1):
                for combo in itertools.combinations(pool, k):
                    if sum(
                        _bucket_weight(r.price_inr, 100) for r in combo
                    ) <= W and _legal(combo, key):
                        best = max(best, _value(combo))
            assert _value(picks) == best, (trial, spec, budget)

    def test_next_upgrade_skips_a_flash_for_a_build_with_a_map_exhaust(self):
        cands, key = _instance(
            [
                (1, "map", 100_000, 0.20),
                (3, "ecu", 30_000, 0.15),
                (5, "fuel", 20_000, 0.12),
                (4, "filter", 5_000, 0.02),
            ]
        )
        occupied = {key(cands[0])}
        nxt = _find_next_upgrade({1}, cands, group_key=key, occupied_groups=occupied)
        assert nxt is not None and nxt.part.part_id == 4
        # a plain exhaust leaves the engine-map slot open
        cands2, key2 = _instance(
            [(2, "exhaust", 50_000, 0.08), (3, "ecu", 30_000, 0.15)]
        )
        nxt2 = _find_next_upgrade(
            {2}, cands2, group_key=key2, occupied_groups={key2(cands2[0])}
        )
        assert nxt2 is not None and nxt2.part.part_id == 3


# ─────────────────────────────────────────────────────────────────────────────
# Simulation routes
# ─────────────────────────────────────────────────────────────────────────────


class TestPlanBuild:
    def test_engine_map_after_a_map_exhaust_is_skipped(self, conn, cases):
        for c in cases:
            m, f = c["map_exhaust"], c["ecu"]
            plan = plan_build(conn, [m["id"], f["id"]], c["fit"])
            assert [p["id"] for p in plan.parts] == [m["id"]]
            (skip,) = plan.skipped
            assert skip["id"] == f["id"] and skip["reason"] == SKIP_SLOT_TAKEN
            assert (
                "already includes an ECU map" in skip["detail"]
                and "engine map" in skip["detail"]
            )

    def test_map_exhaust_after_an_engine_map_is_skipped(self, conn, cases):
        for c in cases:
            m, f = c["map_exhaust"], c["fuel"]
            plan = plan_build(conn, [f["id"], m["id"]], c["fit"])
            assert [p["id"] for p in plan.parts] == [f["id"]]
            (skip,) = plan.skipped
            assert skip["id"] == m["id"] and skip["reason"] == SKIP_SLOT_TAKEN
            assert "already includes an ECU map" in skip["detail"]

    def test_second_exhaust_is_skipped_either_way(self, conn, cases):
        for c in cases:
            m, e = c["map_exhaust"], c["plain"]
            a = plan_build(conn, [m["id"], e["id"]], c["fit"])
            assert [p["id"] for p in a.parts] == [m["id"]]
            assert "exhaust slot" in a.skipped[0]["detail"]
            b = plan_build(conn, [e["id"], m["id"]], c["fit"])
            assert [p["id"] for p in b.parts] == [e["id"]]

    def test_plain_exhaust_and_a_flash_are_both_fitted(self, conn, cases):
        for c in cases:
            e, f = c["plain"], c["ecu"]
            plan = plan_build(conn, [e["id"], f["id"]], c["fit"])
            assert {p["id"] for p in plan.parts} == {e["id"], f["id"]}
            assert plan.skipped == []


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


@pytest.fixture
def _no_limits():
    from motoquant import ratelimit

    ratelimit.reset()


class TestRoutes:
    def test_parts_list_carries_the_two_slot_key(self, client, _no_limits):
        rows = client.get("/api/parts", params={"limit": 5000}).json()["parts"]
        got = {r["part_number"]: r["slot"] for r in rows if r.get("part_number")}
        for pn in MAPPED:
            assert got[pn] == MAP_EXHAUST_SLOT, pn

    def test_simulate_refuses_a_flash_on_a_map_exhaust(self, client, cases, _no_limits):
        c = cases[0]
        bike, m, f = c["bike"]["id"], c["map_exhaust"]["id"], c["ecu"]["id"]
        out = client.post(
            "/api/simulate", json={"bike_id": bike, "part_ids": [m, f]}
        ).json()
        assert [p["id"] for p in out["parts_applied"]] == [m]
        assert [(d["id"], d["reason"]) for d in out["parts_skipped_detail"]] == [
            (f, SKIP_SLOT_TAKEN)
        ]
        alone = client.post(
            "/api/simulate", json={"bike_id": bike, "part_ids": [m]}
        ).json()
        assert out["et_quarter_s"] == alone["et_quarter_s"]


def test_specs_json_shape(conn):
    """includes_ecu_map is a JSON boolean, set only on exhaust rows."""
    for p in _parts(conn):
        specs = json.loads(p["specifications"] or "{}")
        if "includes_ecu_map" in specs:
            assert specs["includes_ecu_map"] is True
            assert p["category_name"] == "exhaust"
