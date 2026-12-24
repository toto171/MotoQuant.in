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

Litre superbikes (section 17): full systems that fit only sport-category
inline fours and V4s of 990 to 1,110 cc carry the median of Akrapovic's
tables for such bikes measured with the map the page requires, and hold the
engine-map slot, so a map device next to one is skipped:

* the tables match the evidence file, each read twice, every page calls the
  map required or mandatory, and the tables left out only recommend one;
* the class list is what fitment gives, the tested bikes lie inside the
  bounds, and every class row carries the factor and ``includes_ecu_map``;
* the factor sits well under the inline-four factor times a map device.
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
    DUCATI_FULL_CLAIMS,
    DUCATI_FULL_GAIN,
    DUCATI_FULL_SYSTEMS,
    DUCATI_FULL_TESTS,
    FULL_I4_GAIN,
    FULL_I4_MIN_HP,
    FULL_I4_SYSTEMS,
    FULL_I4_TESTS,
    FULL_TYPES,
    LAYOUT_CODED_WRONG,
    LITRE_SUPERBIKE_CC,
    LITRE_SUPERBIKE_FULL_GAIN,
    LITRE_SUPERBIKE_FULL_SYSTEMS,
    LITRE_SUPERBIKE_MAKER_ROWS,
    LITRE_SUPERBIKE_TABLES,
    LITRE_SUPERBIKE_TESTS,
    SAME_BIKE_FULL_SYSTEMS,
    TWIN_TRIPLE_FULL_GAIN,
    TWIN_TRIPLE_FULL_MIN_HP,
    TWIN_TRIPLE_FULL_SYSTEMS,
    TWIN_TRIPLE_FULL_TESTS,
    VSTROM_650_FULL_GAIN,
    VSTROM_650_TABLE,
    apply_full_system_gain,
    is_litre_superbike,
)
from motoquant.database.seed_catalogs.maker_dyno import MAKER_DYNO
from motoquant.database.seed_catalogs.map_devices import MAP_DEVICE_GAIN
from motoquant.database.seed_catalogs.sourced_rows import ADDED_ROWS
from motoquant.parts import is_compatible
from motoquant.parts.build import SKIP_SLOT_TAKEN, plan_build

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


_SLOTS = ("exhaust", "exhaust+ecu")
_ALL = FULL_I4_SYSTEMS | TWIN_TRIPLE_FULL_SYSTEMS | LITRE_SUPERBIKE_FULL_SYSTEMS


def _members(conn, part_numbers) -> list[dict]:
    return [
        r
        for r in _rows(conn)
        if r["part_number"] in part_numbers and exclusive_slot(r) in _SLOTS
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
        # Akrapovic's "Versys 650 (2020 on)" table takes in both Versys rows
        # since the split by year (reports/rated_power_2026_12.md, section 12)
        assert hp["Versys 650 (2021-2024)"] == TWIN_TRIPLE_FULL_MIN_HP
        assert hp["Versys 650 (2015-2020)"] >= TWIN_TRIPLE_FULL_MIN_HP
        assert hp["Ninja 650 (2020-2024)"] >= TWIN_TRIPLE_FULL_MIN_HP
        # the smallest of the twins / triples whose tables are used
        tested = (
            "Ninja 650 (2020-2024)",
            "Versys 650 (2015-2020)",
            "Versys 650 (2021-2024)",
            "YZF-R7 (2022-2026)",
        )
        assert min(hp[m] for m in tested) == TWIN_TRIPLE_FULL_MIN_HP

    def test_class_lists_are_what_fitment_and_layout_give(self, conn, bikes):
        i4, twin_triple, litre = set(), set(), set()
        for r in _rows(conn):
            if exclusive_slot(r) not in _SLOTS or r["part_number"] in MAKER_DYNO:
                continue
            if r["part_number"] in ADDED_ROWS:  # its page prints its own gain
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
            if all(is_litre_superbike(b) for b in fits):
                litre.add(r["part_number"])
            elif layouts == {"I4"} and low >= FULL_I4_MIN_HP:
                i4.add(r["part_number"])
            elif layouts <= {"I2", "I3"} and low >= TWIN_TRIPLE_FULL_MIN_HP:
                twin_triple.add(r["part_number"])
        assert litre == LITRE_SUPERBIKE_FULL_SYSTEMS
        assert i4 == FULL_I4_SYSTEMS
        assert twin_triple == TWIN_TRIPLE_FULL_SYSTEMS

    def test_rows_coded_with_the_wrong_layout_are_left_out(self, conn, bikes):
        # out of the layout classes; the V-Strom 650 system takes its own
        # bike's table instead (report section 20), the others keep theirs
        for pn in LAYOUT_CODED_WRONG:
            (row,) = [r for r in _rows(conn) if r["part_number"] == pn]
            assert pn not in _ALL
            if pn in SAME_BIKE_FULL_SYSTEMS:
                assert _params(row)["param_multipliers"][_HP] == VSTROM_650_FULL_GAIN
            else:
                assert _HP in (_params(row)["param_deltas"] or {}), pn


class TestShippedRows:
    @pytest.mark.parametrize(
        ("part_numbers", "gain", "phrase", "n"),
        [
            # 9 since SC-Project's Versys 1000 row was removed: SC-Project
            # sells no full system for it (report section 29); 8 since the
            # "MivaCorp" 600 row was removed: no such maker (section 41)
            (FULL_I4_SYSTEMS, FULL_I4_GAIN, "inline-four", 8),
            # 6 since the Tiger 1200 row became Akrapovic's slip-on, which
            # carries its own table (seed_catalogs/exhaust_identity.py); 4
            # since the F 850 GS and Rocket 3 rows were removed (section 29);
            # 2 since the Norden 901 and Rebel 1100 rows are slip-ons
            # (section 30)
            (TWIN_TRIPLE_FULL_SYSTEMS, TWIN_TRIPLE_FULL_GAIN, "twin and triple", 2),
            (
                LITRE_SUPERBIKE_FULL_SYSTEMS,
                LITRE_SUPERBIKE_FULL_GAIN,
                "litre superbikes",
                # 13: the R1 system joined once its FZ1 Fazer fit went
                # (seed_catalogs/named_fitment.py, report section 19); 10
                # since SC-Project's two generic 1000 cc rows were removed
                # and the R1 row became its Oval slip-on pair (section 31); 9
                # since LeoVince's RSV4 row is its Factory S slip-on (section 84)
                9,
            ),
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

    def test_only_litre_superbike_rows_hold_the_engine_map_slot(self, conn):
        for row in _members(conn, _ALL):
            specs = json.loads(row["specifications"])
            litre = row["part_number"] in LITRE_SUPERBIKE_FULL_SYSTEMS
            assert bool(specs.get("includes_ecu_map")) is litre, row["part_number"]
            assert exclusive_slot(row) == ("exhaust+ecu" if litre else "exhaust")

    def test_mass_changes_are_kept(self, conn):
        rows = _members(conn, _ALL)
        with_mass = [r for r in rows if _MASS in (_params(r)["param_deltas"] or {})]
        assert len(with_mass) >= 10
        for r in with_mass:
            assert _params(r)["param_deltas"][_MASS] < 0

    def test_untested_layouts_keep_their_values(self, conn, bikes):
        for r in _rows(conn):
            if exclusive_slot(r) != "exhaust" or _type(r) not in FULL_TYPES:
                continue
            fits = [b for b in bikes if is_compatible(r, b)[0]]
            if r["part_number"] in LITRE_SUPERBIKE_FULL_SYSTEMS:
                # V4 superbikes are in a tested class of their own
                assert fits and all(is_litre_superbike(b) for b in fits)
                continue
            if any(b.get("cylinder_config") in ("V2", "V4") for b in fits):
                assert (
                    r["part_number"] not in FULL_I4_SYSTEMS | TWIN_TRIPLE_FULL_SYSTEMS
                )
                specs = json.loads(r["specifications"] or "{}")
                assert "full-system dyno tables" not in specs.get("power_source", "")


class TestThroughTheSimulator:
    @pytest.mark.parametrize(
        ("part_numbers", "gain"),
        [
            (FULL_I4_SYSTEMS, FULL_I4_GAIN),
            (TWIN_TRIPLE_FULL_SYSTEMS, TWIN_TRIPLE_FULL_GAIN),
            (LITRE_SUPERBIKE_FULL_SYSTEMS, LITRE_SUPERBIKE_FULL_GAIN),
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
        assert res["litre_superbike"]["changed"] == 0
        members = _ALL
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
            # a litre-superbike row as it was before section 17
            c.execute(
                "UPDATE parts SET param_deltas=?, param_multipliers=NULL, "
                "specifications=json_remove(specifications, '$.includes_ecu_map') "
                "WHERE part_number='AR-S1KRR-PR'",
                (json.dumps({_HP: 8.8, _TQ: 4.1, _MASS: -3.9}),),
            )
            c.commit()
            c.close()
            res = patch.apply(old)
            assert res["i4"]["changed"] == res["twin_triple"]["changed"] == 1
            assert res["litre_superbike"]["changed"] == 1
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
            assert res == {
                "i4": empty,
                "twin_triple": empty,
                "litre_superbike": empty,
                "ducati": empty,
                "same_bike": empty,
            }
        finally:
            c.close()

    def test_fresh_seed_carries_the_same_values(self, conn):
        """Seed-source fold rule: the patch is never the only carrier."""
        from motoquant.database.connection import MotoQuantDB
        from motoquant.database.seed import seed_all

        members = _ALL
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
            assert json.loads(seeded[key]["specifications"]).get(
                "includes_ecu_map"
            ) == json.loads(row["specifications"]).get("includes_ecu_map"), key


@pytest.fixture(scope="module")
def lsb(evidence_file):
    return evidence_file["breathing_packages"]["litre_superbike"]


class TestLitreSuperbikes:
    def test_tables_are_the_evidence_file(self, lsb):
        pages = {u["code"]: u for u in lsb["used"] if "url" in u}
        assert set(pages) == set(LITRE_SUPERBIKE_TABLES)
        for code, t in LITRE_SUPERBIKE_TABLES.items():
            u = pages[code]
            for key in ("stock_kw", "system_kw", "url", "layout", "remap"):
                assert u[key] == t[key], (code, key)
            assert u["ratio"] == round(t["system_kw"] / t["stock_kw"], 4)
        makers = {u["maker_row"]: u for u in lsb["used"] if "maker_row" in u}
        assert set(makers) == set(LITRE_SUPERBIKE_MAKER_ROWS)
        for pn, u in makers.items():
            e = MAKER_DYNO[pn]
            assert (u["code"], u["stock_kw"], u["system_kw"]) == (
                e["code"],
                e["stock_kw"],
                e["system_kw"],
            )

    def test_every_table_was_read_twice_with_its_figures(self, lsb):
        for u in lsb["used"]:
            if "url" not in u:
                assert "two reads" in u["see"], u["code"]
                continue
            for read in ("read_1", "read_2_blind"):
                for x in (u["stock_kw"], u["system_kw"]):
                    assert _figure_in(x, u[read]), (u["code"], read, x)

    def test_every_used_table_is_measured_with_a_required_map(self, lsb):
        for t in LITRE_SUPERBIKE_TABLES.values():
            assert re.search(r"required|must be remapped|has to be used", t["remap"])
        for pn in LITRE_SUPERBIKE_MAKER_ROWS:
            assert "mandatory" in MAKER_DYNO[pn]["remap"], pn
        for n in lsb["not_used"]:
            assert "recommend" in n["reason"], n["label"]

    def test_gain_is_the_median_over_bikes(self, lsb):
        assert len(LITRE_SUPERBIKE_TESTS) == 6
        assert median_by_bike(LITRE_SUPERBIKE_TESTS) == LITRE_SUPERBIKE_FULL_GAIN
        assert LITRE_SUPERBIKE_FULL_GAIN == lsb["median_by_bike"] == 1.034
        # with the map, the system gains about a third of what the
        # inline-four factor times a map device gave
        product = FULL_I4_GAIN * MAP_DEVICE_GAIN
        assert LITRE_SUPERBIKE_FULL_GAIN - 1 < (product - 1) / 2
        assert max(a / b for _l, _k, b, a in LITRE_SUPERBIKE_TESTS) < product

    def test_tested_bikes_lie_inside_the_bounds(self, bikes):
        by_name = {b["model_name"]: b for b in bikes}
        tested = (
            "CBR1000RR-R Fireblade SP (2024-2025)",
            "Ninja ZX-10R (2021-2024)",
            "Ninja ZX-10RR (2021-2024)",
            "GSX-R1000R (2026)",
            "RSV4 Factory (2021-2024)",
        )
        for name in tested:
            assert is_litre_superbike(by_name[name]), name
        lo, hi = LITRE_SUPERBIKE_CC
        cc = [by_name[n]["displacement_cc"] for n in tested]
        assert lo <= min(cc) and max(cc) <= hi
        # the Hayabusa keeps its own no-remap table; 600s are outside
        assert not is_litre_superbike(by_name["Hayabusa (2021-2024)"])

    def test_a_map_device_next_to_a_class_system_is_skipped(self, conn, bikes):
        by_name = {b["model_name"]: b for b in bikes}
        bike = by_name["GSX-R 1000 (2009-2011)"]
        (exhaust,) = [r for r in _rows(conn) if r["part_number"] == "YO-R77-1K-SS"]
        (device,) = [r for r in _rows(conn) if r["part_number"] == "DJ-AUTOTUNE"]
        plan = plan_build(conn, [exhaust["id"], device["id"]], bike)
        assert [p["id"] for p in plan.parts] == [exhaust["id"]]
        (skip,) = plan.skipped
        assert skip["id"] == device["id"] and skip["reason"] == SKIP_SLOT_TAKEN
        assert "already includes an ECU map" in skip["detail"]


@pytest.fixture(scope="module")
def vtwin(evidence_file):
    return evidence_file["v_twin_full_systems"]


class TestDucatiAndVStrom:
    """Report section 20: V-twin and V4 full systems."""

    def test_ducati_claims_are_the_evidence_file(self, vtwin):
        pages = {u["code"]: u for u in vtwin["ducati"]["used"] if "url" in u}
        assert set(pages) == set(DUCATI_FULL_CLAIMS)
        for code, c in DUCATI_FULL_CLAIMS.items():
            u = pages[code]
            for key in ("bike", "url", "printed", "map"):
                assert u[key] == c[key], (code, key)
            for key in ("gain_pct", "gain_hp", "catalog_hp"):
                assert u.get(key) == c.get(key), (code, key)
        (see,) = [u for u in vtwin["ducati"]["used"] if "see" in u]
        assert "AK-PANIGALE-FS" in see["see"]

    def test_every_claim_was_read_twice_with_its_figure_and_map(self, vtwin):
        for u in vtwin["ducati"]["used"]:
            if "see" in u:
                continue
            gain = u.get("gain_pct", u.get("gain_hp"))
            for read in ("read_1", "read_2"):
                assert _figure_in(gain, u[read]), (u["code"], read)
                assert re.search(r"map", u[read], re.I), (u["code"], read)
            assert u["read_2_by"] == "fresh agent given only the urls"

    def test_ducati_gain_is_the_median_over_bikes(self, vtwin):
        assert len(DUCATI_FULL_TESTS) == 8
        assert len({t[1] for t in DUCATI_FULL_TESTS}) == 7
        assert median_by_bike(DUCATI_FULL_TESTS) == DUCATI_FULL_GAIN
        assert DUCATI_FULL_GAIN == vtwin["ducati"]["median_by_bike"] == 1.046
        lo, hi = vtwin["ducati"]["sensitivity"]["leave_one_bike_out"]
        bikes = {t[1] for t in DUCATI_FULL_TESTS}
        held_out = [
            median_by_bike([t for t in DUCATI_FULL_TESTS if t[1] != b]) for b in bikes
        ]
        assert (min(held_out), max(held_out)) == (lo, hi)

    def test_ducati_class_is_what_fitment_gives(self, conn, bikes):
        ducati = set()
        for r in _rows(conn):
            if exclusive_slot(r) not in _SLOTS or r["part_number"] in MAKER_DYNO:
                continue
            if _type(r) not in FULL_TYPES or r["part_number"] in _ALL:
                continue
            fits = [b for b in bikes if is_compatible(r, b)[0]]
            makers = {b.get("manufacturer") for b in fits}
            if fits and makers == {"Ducati"}:
                ducati.add(r["part_number"])
        assert ducati == DUCATI_FULL_SYSTEMS

    def test_ducati_rows_carry_the_gain_and_the_map_slot(self, conn):
        rows = _members(conn, DUCATI_FULL_SYSTEMS)
        assert len(rows) == len(DUCATI_FULL_SYSTEMS) == 1
        for row in rows:
            p = _params(row)
            assert p["param_multipliers"] == {
                _HP: DUCATI_FULL_GAIN,
                _TQ: DUCATI_FULL_GAIN,
            }
            assert _HP not in (p["param_deltas"] or {})
            specs = json.loads(row["specifications"])
            assert specs["includes_ecu_map"] is True
            assert "Ducati Performance" in specs["power_source"]
            assert exclusive_slot(row) == "exhaust+ecu"

    def test_v_strom_system_takes_its_own_bike_table(self, conn, bikes, vtwin):
        v = vtwin["v_strom_650"]
        assert (v["stock_kw"], v["system_kw"]) == (
            VSTROM_650_TABLE["stock_kw"],
            VSTROM_650_TABLE["system_kw"],
        )
        assert VSTROM_650_FULL_GAIN == v["ratio"] == 1.069
        assert [s["url"] for s in v["sources"]] == list(VSTROM_650_TABLE["urls"])
        for s in v["sources"]:
            for read in ("read_1", "read_2"):
                for x in (v["stock_kw"], v["system_kw"]):
                    assert _figure_in(x, s[read]), (s["url"], read, x)
        for pn in SAME_BIKE_FULL_SYSTEMS:
            (row,) = _members(conn, {pn})
            fits = [b["model_name"] for b in bikes if is_compatible(row, b)[0]]
            assert fits == ["V-Strom 650 (DL650) (2012-2023)"], pn
            assert _params(row)["param_multipliers"][_HP] == VSTROM_650_FULL_GAIN
