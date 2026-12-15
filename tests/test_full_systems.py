"""
tests/test_full_systems.py
==========================
December 2026 mod audit (reports/mod_audit_2026_12.md, section 9): full
exhaust systems for bigger bikes with no maker table of their own carried a
fixed +4.5 to +13 hp. Those that fit only inline fours from 94 hp, or only
parallel twins and inline triples from 68 hp (72.4 hp until two Kawasaki
650 tables joined the class), now carry the median of Akrapovic's no-remap
full-system tables for that layout.

* the module's tables match the evidence file, where each was read twice (the
  second time blind) and both reads print the stock and system figures; no
  used table says the system needs a remap;
* each factor is the median over bikes, and inline fours gain more than
  twins and triples;
* the class lists are exactly the rows the catalog's fitment and layouts give
  at the bounds, less the rows for bikes coded with the wrong layout, and the
  bounds are the catalog power of the smallest bike tested;
* every class row carries its factor and keeps its mass change; V-twin,
  V-four and boxer systems keep their values;
* through the simulator a class system raises peak power by its factor;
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
import tempfile
import warnings
from pathlib import Path

import pytest

from motoquant.analysis.roi import exclusive_slot
from motoquant.database.bridge import apply_part_to_config, db_row_to_config
from motoquant.database.parts_repo import enrich_bike_row_for_fitment
from motoquant.database.seed_catalogs.class_gain import median_by_bike
from motoquant.database.seed_catalogs.full_systems import (
    AKRAPOVIC_FULL_TABLES,
    FULL_I4_GAIN,
    FULL_I4_MIN_HP,
    FULL_I4_SYSTEMS,
    FULL_I4_TESTS,
    FULL_TYPES,
    LAYOUT_CODED_WRONG,
    TWIN_TRIPLE_FULL_GAIN,
    TWIN_TRIPLE_FULL_MIN_HP,
    TWIN_TRIPLE_FULL_SYSTEMS,
    TWIN_TRIPLE_FULL_TESTS,
    apply_full_system_gain,
)
from motoquant.database.seed_catalogs.maker_dyno import MAKER_DYNO
from motoquant.parts import is_compatible

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_PATCH = _REPO / "scripts" / "patch_2026_12_15_full_systems.py"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"
_HP = "engine.peak_power_hp"
_TQ = "engine.peak_torque_nm"
_MASS = "chassis.dry_mass_kg"
_PARAMS = ("param_overrides", "param_deltas", "param_multipliers")


def _load_patch():
    spec = importlib.util.spec_from_file_location("patch_full_systems", _PATCH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def evidence_file():
    return json.loads(_EVIDENCE.read_text())


@pytest.fixture(scope="module")
def evidence(evidence_file):
    return evidence_file["full_systems"]


@pytest.fixture(scope="module")
def db_path():
    tmp = tempfile.mkdtemp(prefix="mq_full_systems_")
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


def _rows(conn) -> list[dict]:
    rows = conn.execute(
        "SELECT p.*, pc.name AS category_name FROM parts p "
        "JOIN parts_categories pc ON pc.id = p.category_id ORDER BY p.id"
    )
    return [dict(r) for r in rows]


def _members(conn, part_numbers) -> list[dict]:
    return [
        r
        for r in _rows(conn)
        if r["part_number"] in part_numbers and exclusive_slot(r) == "exhaust"
    ]


def _params(row) -> dict:
    return {k: json.loads(row[k]) if row[k] else None for k in _PARAMS}


def _type(row) -> str | None:
    return json.loads(row["specifications"] or "{}").get("type")


def _figure_in(x: float, text: str) -> bool:
    s = f"{x:g}"
    tail = "0*" if "." in s else ""
    return any(
        re.search(rf"(?<!\d){re.escape(v)}{tail}(?!\d)", text)
        for v in (s, s.replace(".", ","))
    )


class TestEvidence:
    def test_tables_are_the_evidence_file(self, evidence):
        pages = {u["code"]: u for u in evidence["used"] if "url" in u}
        assert set(pages) == set(AKRAPOVIC_FULL_TABLES)
        for code, t in AKRAPOVIC_FULL_TABLES.items():
            u = pages[code]
            assert (u["stock_kw"], u["system_kw"], u["url"], u["layout"]) == (
                t["stock_kw"],
                t["system_kw"],
                t["url"],
                t["layout"],
            )
            assert u["ratio"] == round(t["system_kw"] / t["stock_kw"], 4)

    def test_every_table_was_read_twice_with_its_figures(self, evidence):
        for u in evidence["used"]:
            if "url" not in u:
                continue
            for read in ("read_1", "read_2_blind"):
                for x in (u["stock_kw"], u["system_kw"]):
                    assert _figure_in(x, u[read]), (u["code"], read, x)

    def test_no_used_table_needs_a_remap(self, evidence_file):
        for code, t in AKRAPOVIC_FULL_TABLES.items():
            assert t["remap"] is None or "no " in t["remap"], code
        busa = MAKER_DYNO["AK-HAYA-FS-TI"]
        assert busa["remap"] is None
        sourced = {s["part_number"]: s for s in evidence_file["sourced"]}
        for read in ("read_1", "read_2_blind"):
            assert sourced["AK-HAYA-FS-TI"][read]["stock_kw"] == busa["stock_kw"]
            assert sourced["AK-HAYA-FS-TI"][read]["system_kw"] == busa["system_kw"]

    def test_gains_are_the_median_over_bikes(self, evidence):
        assert median_by_bike(FULL_I4_TESTS) == FULL_I4_GAIN == 1.066
        assert median_by_bike(TWIN_TRIPLE_FULL_TESTS) == TWIN_TRIPLE_FULL_GAIN == 1.033
        assert evidence["median_by_bike"] == {
            "i4": FULL_I4_GAIN,
            "twin_triple": TWIN_TRIPLE_FULL_GAIN,
        }
        assert len(FULL_I4_TESTS) == 5 and len(TWIN_TRIPLE_FULL_TESTS) == 9
        # every inline four gains more than at least five of the nine twins /
        # triples
        i4 = [a / b for _l, _k, b, a in FULL_I4_TESTS]
        tt = [a / b for _l, _k, b, a in TWIN_TRIPLE_FULL_TESTS]
        assert all(sum(x > y for y in tt) >= 5 for x in i4)

    def test_tests_left_out_say_why(self, evidence):
        assert len(evidence["not_used"]) >= 10
        for n in evidence["not_used"]:
            assert n["reason"] and (n.get("url") or n.get("source")), n["label"]


class TestClasses:
    def test_bounds_are_the_catalog_power_of_the_smallest_bike_tested(self, bikes):
        hp = {b["model_name"]: b["peak_power_hp"] for b in bikes}
        assert hp["CB650R (2021-2025)"] == FULL_I4_MIN_HP
        assert hp["Ninja 650 (2020-2024)"] == TWIN_TRIPLE_FULL_MIN_HP
        assert hp["Versys 650 (2015-2024)"] == TWIN_TRIPLE_FULL_MIN_HP
        # the smallest of the twins / triples whose tables are used
        tested = (
            "Ninja 650 (2020-2024)",
            "Versys 650 (2015-2024)",
            "YZF-R7 (2022-2026)",
        )
        assert min(hp[m] for m in tested) == TWIN_TRIPLE_FULL_MIN_HP

    def test_class_lists_are_what_fitment_and_layout_give(self, conn, bikes):
        i4, twin_triple = set(), set()
        for r in _rows(conn):
            if exclusive_slot(r) != "exhaust" or r["part_number"] in MAKER_DYNO:
                continue
            if _type(r) not in FULL_TYPES or r["part_number"] in LAYOUT_CODED_WRONG:
                continue
            fits = [
                b for b in bikes if b.get("peak_power_hp") and is_compatible(r, b)[0]
            ]
            if not fits:
                continue
            layouts = {b.get("cylinder_config") for b in fits}
            low = min(b["peak_power_hp"] for b in fits)
            if layouts == {"I4"} and low >= FULL_I4_MIN_HP:
                i4.add(r["part_number"])
            elif layouts <= {"I2", "I3"} and low >= TWIN_TRIPLE_FULL_MIN_HP:
                twin_triple.add(r["part_number"])
        assert i4 == FULL_I4_SYSTEMS
        assert twin_triple == TWIN_TRIPLE_FULL_SYSTEMS

    def test_rows_coded_with_the_wrong_layout_are_left_out(self, conn, bikes):
        for pn in LAYOUT_CODED_WRONG:
            (row,) = [r for r in _rows(conn) if r["part_number"] == pn]
            assert pn not in FULL_I4_SYSTEMS | TWIN_TRIPLE_FULL_SYSTEMS
            assert _HP in (_params(row)["param_deltas"] or {}), pn


class TestShippedRows:
    @pytest.mark.parametrize(
        ("part_numbers", "gain", "phrase", "n"),
        [
            (FULL_I4_SYSTEMS, FULL_I4_GAIN, "inline-four", 21),
            (TWIN_TRIPLE_FULL_SYSTEMS, TWIN_TRIPLE_FULL_GAIN, "twin and triple", 7),
        ],
    )
    def test_every_class_row_carries_its_gain(
        self, conn, part_numbers, gain, phrase, n
    ):
        rows = _members(conn, part_numbers)
        assert len(rows) == n
        for row in rows:
            p = _params(row)
            for key in ("param_overrides", "param_deltas"):
                assert _HP not in (p[key] or {}), (row["id"], key)
                assert _TQ not in (p[key] or {}), (row["id"], key)
            assert p["param_multipliers"] == {_HP: gain, _TQ: gain}, row["id"]
            assert phrase in json.loads(row["specifications"])["power_source"]

    def test_mass_changes_are_kept(self, conn):
        rows = _members(conn, FULL_I4_SYSTEMS | TWIN_TRIPLE_FULL_SYSTEMS)
        with_mass = [r for r in rows if _MASS in (_params(r)["param_deltas"] or {})]
        assert len(with_mass) >= 10
        for r in with_mass:
            assert _params(r)["param_deltas"][_MASS] < 0

    def test_untested_layouts_keep_their_values(self, conn, bikes):
        for r in _rows(conn):
            if exclusive_slot(r) != "exhaust" or _type(r) not in FULL_TYPES:
                continue
            fits = [b for b in bikes if is_compatible(r, b)[0]]
            if any(b.get("cylinder_config") in ("V2", "V4") for b in fits):
                assert r["part_number"] not in (
                    FULL_I4_SYSTEMS | TWIN_TRIPLE_FULL_SYSTEMS
                )
                specs = json.loads(r["specifications"] or "{}")
                assert "full-system dyno tables" not in specs.get("power_source", "")


class TestThroughTheSimulator:
    @pytest.mark.parametrize(
        ("part_numbers", "gain"),
        [
            (FULL_I4_SYSTEMS, FULL_I4_GAIN),
            (TWIN_TRIPLE_FULL_SYSTEMS, TWIN_TRIPLE_FULL_GAIN),
        ],
    )
    def test_peak_power_rises_by_the_gain(self, conn, bikes, part_numbers, gain):
        checked = 0
        for part in _members(conn, part_numbers):
            fits = [b for b in bikes if is_compatible(part, b)[0]]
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
                    pytest.approx(gain, rel=1e-9)
                ), (part["id"], b["model_name"])
                checked += 1
        assert checked >= len(part_numbers)


class TestPatchAndSeed:
    def test_patch_is_idempotent_and_fixes_an_unpatched_copy(self, db_path, conn):
        patch = _load_patch()
        res = patch.apply(db_path)
        assert res["i4"]["changed"] == res["twin_triple"]["changed"] == 0
        members = FULL_I4_SYSTEMS | TWIN_TRIPLE_FULL_SYSTEMS
        shipped = {r["id"]: _params(r) for r in _members(conn, members)}
        tmp = tempfile.mkdtemp(prefix="mq_full_systems_old_")
        try:
            old = os.path.join(tmp, "old.db")
            shutil.copyfile(db_path, old)
            c = sqlite3.connect(old)
            # the values two rows were written with before the audit
            c.execute(
                "UPDATE parts SET param_deltas=?, param_multipliers=NULL "
                "WHERE part_number='YO-HAYA-R77-TI'",
                (json.dumps({_HP: 10.0, _TQ: 7.0, _MASS: -8.0}),),
            )
            c.execute(
                "UPDATE parts SET param_deltas=?, param_multipliers=NULL "
                "WHERE part_number='ARROW-71001VAN'",
                (json.dumps({_HP: 6.0}),),
            )
            c.commit()
            c.close()
            res = patch.apply(old)
            assert res["i4"]["changed"] == res["twin_triple"]["changed"] == 1
            c = sqlite3.connect(old)
            c.row_factory = sqlite3.Row
            for row in _members(c, members):
                p = _params(row)
                assert p["param_multipliers"] == shipped[row["id"]]["param_multipliers"]
            c.close()
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_protected_rows_are_left_alone(self, db_path):
        c = sqlite3.connect(db_path)
        try:
            top = c.execute("SELECT MAX(id) FROM parts").fetchone()[0]
            res = apply_full_system_gain(c, min_id=top, dry_run=True)
            empty = {"changed": [], "unchanged": []}
            assert res == {"i4": empty, "twin_triple": empty}
        finally:
            c.close()

    def test_fresh_seed_carries_the_same_values(self, conn):
        """Seed-source fold rule: the patch is never the only carrier."""
        from motoquant.database.connection import MotoQuantDB
        from motoquant.database.seed import seed_all

        members = FULL_I4_SYSTEMS | TWIN_TRIPLE_FULL_SYSTEMS
        logging.disable(logging.CRITICAL)
        try:
            fresh = MotoQuantDB(":memory:")
            fresh.initialize()
            seed_all(fresh)
            fresh.conn.row_factory = sqlite3.Row
            seeded = {
                (r["brand"], r["part_number"]): r for r in _members(fresh.conn, members)
            }
            fresh.close()
        finally:
            logging.disable(logging.NOTSET)
        shipped = {(r["brand"], r["part_number"]): r for r in _members(conn, members)}
        assert set(seeded) == set(shipped)
        # power only: older patches moved some mass deltas in the shipped
        # catalog alone (seed and shipped masses differ before this change)
        for key, row in shipped.items():
            assert (
                _params(seeded[key])["param_multipliers"]
                == _params(row)["param_multipliers"]
            ), key
            for k in ("param_overrides", "param_deltas"):
                assert _HP not in (_params(seeded[key])[k] or {}), key
