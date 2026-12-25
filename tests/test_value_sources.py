"""
tests/test_value_sources.py
===========================
December 2026 mod audit (reports/mod_audit_2026_12.md, section 11): every
part value says whether it is sourced. A row's ``specifications["unsourced"]``
lists the paths it writes that are neither the product itself (a tooth count,
a fitted switch, a labelled nitrous shot) nor covered by a source mark
(``power_source`` from a measured class gain, ``dyno_source`` from a maker's
dyno table).

* every path a part writes is classified (product or estimate), the two sets
  do not overlap and every classified path is a real config field, so a part
  added later with a new kind of value fails here until it is classified;
* every shipped row's mark is exactly what it writes less product and sourced
  paths, and the counts match the report;
* the Hero Xtreme 160R full system, which asked for a 428 chain and fitted no
  bike, now fits its bike and carries the small-bike exhaust gain; no part in
  the catalog fits no bike;
* the patch is idempotent and fixes an unpatched copy; a fresh seed carries
  the marks and the fitment fix (seed-source fold).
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
from motoquant.database.seed_catalogs.exhaust_class import (
    SMALL_EXHAUST_GAIN,
    SMALL_EXHAUSTS,
)
from motoquant.database.seed_catalogs.value_sources import (
    ESTIMATE_PATHS,
    MARK_KEY,
    PRODUCT_PATHS,
    SOURCE_MARKS,
    apply_unsourced_marks,
    unsourced_paths,
    written_paths,
)
from motoquant.defaults import gsxr1000_k5
from motoquant.parts import is_compatible

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_PATCH = _REPO / "scripts" / "patch_2026_12_15_value_sources.py"
_HP = "engine.peak_power_hp"
_TQ = "engine.peak_torque_nm"
_XTREME = "DYS-XTREME160-FULL"


def _load_patch():
    spec = importlib.util.spec_from_file_location("patch_value_sources", _PATCH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def db_path():
    tmp = tempfile.mkdtemp(prefix="mq_value_sources_")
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
    return [dict(r) for r in conn.execute("SELECT * FROM parts ORDER BY id")]


def _mark(row) -> list[str]:
    return json.loads(row["specifications"] or "{}").get(MARK_KEY, [])


def _bikes(conn) -> list[dict]:
    return [
        enrich_bike_row_for_fitment(conn, dict(r))
        for r in conn.execute(
            "SELECT b.*, m.name AS make FROM bike_models b "
            "JOIN manufacturers m ON m.id = b.manufacturer_id ORDER BY b.id"
        )
    ]


class TestClassification:
    def test_product_and_estimate_paths_do_not_overlap(self):
        assert not PRODUCT_PATHS & ESTIMATE_PATHS

    def test_source_marks_cover_only_estimate_paths(self):
        for paths in SOURCE_MARKS.values():
            assert paths <= ESTIMATE_PATHS

    def test_every_classified_path_is_a_config_field(self):
        cfg = gsxr1000_k5()
        for path in PRODUCT_PATHS | ESTIMATE_PATHS:
            obj = cfg
            for name in path.split("."):
                assert hasattr(obj, name), path
                obj = getattr(obj, name)

    def test_every_path_a_part_writes_is_classified(self, conn):
        """The reviewer: a new kind of value must be classified before it lands."""
        unclassified = {
            (r["part_number"], p)
            for r in _rows(conn)
            for p in written_paths(r)
            if p not in PRODUCT_PATHS | ESTIMATE_PATHS
        }
        assert not unclassified


class TestShippedMarks:
    def test_every_mark_is_what_the_row_writes_less_product_and_sourced(self, conn):
        for row in _rows(conn):
            assert _mark(row) == unsourced_paths(row), row["part_number"]

    def test_counts_match_the_report(self, conn):
        rows = _rows(conn)
        writing = [r for r in rows if written_paths(r)]
        marked = [r for r in writing if _mark(r)]
        power = [r for r in marked if _HP in _mark(r)]
        # 508 since five rows with no real product were removed (section 27);
        # 507 after section 28 removed the H'ness CB350 row; 497 after
        # section 29 removed ten ADV / cruiser exhaust rows; 494 after
        # section 31 removed three SC-Project rows; 479 after section 33 removed
        # fifteen two-stroke rows; 478 after section 34 removed the Yezdi chamber;
        # 476 after section 36 removed two carburettor rows; 477 after section
        # 37 split the Arrow chamber row into three Tyga rows and removed the
        # NS400R row; 476 after section 38 removed the KOSO cone filter row;
        # 477 after section 39 removed the Austin and Arrow rows and split FMF's
        # and SuperTrapp's universal slip-ons into five power-band rows; 475
        # after section 41 removed five generic exhaust rows and added three
        # slip-ons; 480 with section 48's five exhausts for 125 cc singles; 482
        # after section 49 removed Red Baron's row and added three slip-ons;
        # 477 after section 50 removed five Indian small-bike exhausts; 482
        # after section 51 restored Red Baron's and four of the five, unverified;
        # 488 after section 52 restored six rows of sections 29 and 33; 489
        # since section 53 removed HP Corse's Royal Enfield 350 row and added
        # Zard's Meteor 350 and HNTR 350 slip-ons; 485 after section 61 removed
        # four turbo and supercharger kits (HKS's two, Vortech's, The Blower
        # Shop's); 486 since section 62 added ProCharger's M8 Touring kit (its
        # printed boost is sourced); 484 after section 63 removed ORP's
        # Hayabusa and Garrett's Panigale V4 turbo kits; 485 since section 65
        # added RCC's third-generation Hayabusa kit (its printed boost is
        # sourced); 484 after section 67 removed the TTS S 1000 RR row; 483
        # after section 68 removed Holley's Hayabusa nitrous row; 481 after
        # section 69 removed the Nitrous Express R1 and Schnitz rows; 477
        # after section 74 removed four Nitrous Express rows; 475 after section
        # 76 removed the Rapid Bike EVO's two duplicate rows; 473 after
        # section 77 removed the PCVI Stage 1/2 rows; 471 after section 78
        # removed K&N's Cruiser and Indian 150-400 filter rows; 472 after
        # sections 81 and 82 (two Amaron rows out, two R1 batteries and
        # Yoshimura's AT2 system for the Hayabusa in); 434 after
        # sections 83 and 84 (35 rows removed; Puig's two aero rows and
        # Yoyodyne's clutch write nothing now); 466 after sections 85
        # to 87 (23 products and 14 batteries added, of which RCC's fuel rail
        # writes nothing; the four battery range rows write nothing now)
        assert len(writing) == 466
        # 320 since BMC's two race filters, Sprint's P08 for the Panigale V4
        # and MWR's KTM 390 filter joined the drop-in class and DNA's Stage 2
        # lid kit left it (report section 25); 315 after section 27's removals;
        # 314 after section 28's (the CB350 row's mass delta was unsourced);
        # 311 after section 29's (three of its ten rows were marked); 308
        # since section 30's KTM 1290 Super Adventure, R 1200 GS and V85 TT
        # slip-ons took the big slip-on class gain; 306 after section 31
        # removed two marked SC-Project rows (KTM 390, generic 1000 cc); 303
        # since three SC-Project slip-ons carry their printed weights (section 32);
        # 288 after section 33 removed fifteen marked two-stroke rows; 287
        # after section 34 removed the Yezdi chamber row; 285 after section 36
        # removed two carburettor rows; 286 after section 37 (two Tyga chamber
        # rows added with the Arrow row's unsourced figures, the NS400R row out);
        # 285 after section 38 removed the KOSO cone filter row; 284 after
        # section 39 (four marked generic exhausts out; FMF's two band rows keep
        # the unsourced mass change, the between-band SuperTrapp row its
        # stand-in gain); 283 since the SC1-R carbon carries its printed
        # weight change (section 40); 282 after section 49 removed Red Baron's
        # row (its mass change was unsourced); 277 after section 50 removed five
        # Indian small-bike exhausts; 282 after section 51 restored five of the
        # six (Red Rooster's R15 row stays out), each with that mark; 288
        # after section 52 restored six rows of sections 29 and 33, each with
        # its unsourced power figure; 287 after section 53 removed HP Corse's
        # Royal Enfield 350 row (Zard's two slip-ons carry printed figures);
        # 286 since S&S's Royal Enfield 650 slip-ons carry S&S's printed
        # weights (section 54); 282 after section 61 removed four boost kits,
        # each with an unsourced mass change; 280 after section 63 removed
        # ORP's and Garrett's turbo kits (unsourced boost and mass); 279 after
        # section 67 removed the TTS S 1000 RR supercharger (unsourced mass);
        # 278 after section 68 removed Holley's Hayabusa nitrous row; 276
        # after section 69 removed two more nitrous rows (unsourced mass); 275
        # after section 74 removed NX's 60022P row (unsourced mass); 255
        # after sections 81-82: eleven batteries and six exhausts have their
        # weight change printed, the V-Strom 650 silencer its gain, and
        # Amaron's two rows are gone; 216 after sections 83 and 84; 233
        # after sections 85 to 87 (17 lowering-link rows, two quickshifters and
        # two wheelie bars in, the four battery range rows out)
        assert len(marked) == 233
        # 73 since the two V4 superbike systems joined a measured class
        # (report section 17); 71 since the Termignoni Ducati and SC-Project
        # V-Strom 650 systems took measured gains (section 20); 70 since
        # section 25: 68 (four drop-in rows sourced, DNA's Stage 2 kit not);
        # 65 after section 27 removed three rows with unsourced power; 62
        # after section 29 removed three more; 59 after section 30; 44 after
        # section 33 removed fifteen two-stroke rows with unsourced power; 43
        # after section 34 removed the Yezdi chamber row; 41 after section 36
        # removed two carburettor rows; 42 after section 37; 41 after section 38;
        # 39 after section 39 (four flat-hp generic exhausts out, the two
        # between-band rows carry the unsourced stand-in); 45 after section 52
        # restored Two Brothers' VMAX row and five two-stroke rows; 44 since
        # Arrow's V-Strom 650 silencer has a printed gain (section 82); 41 after
        # section 83 removed two reed rows and DNA's Stage 2 row for fours
        assert len(power) == 41

    def test_class_gains_and_maker_tables_are_not_marked_for_power(self, conn):
        for row in _rows(conn):
            specs = json.loads(row["specifications"] or "{}")
            if specs.get("power_source") or specs.get("dyno_source"):
                assert _HP not in _mark(row), row["part_number"]
                assert _TQ not in _mark(row), row["part_number"]
            if specs.get("dyno_source"):
                assert "chassis.dry_mass_kg" not in _mark(row), row["part_number"]

    def test_product_values_are_never_marked(self, conn):
        for row in _rows(conn):
            assert not set(_mark(row)) & PRODUCT_PATHS, row["part_number"]


class TestXtreme160RSystem:
    def test_fits_its_bike_and_carries_the_small_bike_gain(self, conn):
        bikes = _bikes(conn)
        row = next(r for r in _rows(conn) if r["part_number"] == _XTREME)
        assert "chain_pitch" not in json.loads(row["fitment_rules"])["match"]
        fits = [b["model_name"] for b in bikes if is_compatible(row, b)[0]]
        assert fits == ["Xtreme 160R (2020-2024)"]
        assert _XTREME in SMALL_EXHAUSTS
        mult = json.loads(row["param_multipliers"])
        assert mult == {_HP: SMALL_EXHAUST_GAIN, _TQ: SMALL_EXHAUST_GAIN}
        assert json.loads(row["param_deltas"]) == {"chassis.dry_mass_kg": -1.9}

    def test_no_part_fits_no_bike(self, conn):
        bikes = _bikes(conn)
        orphans = [
            r["part_number"]
            for r in _rows(conn)
            if not any(is_compatible(r, b)[0] for b in bikes)
        ]
        assert not orphans


class TestPatchAndSeed:
    def test_patch_is_idempotent_and_fixes_an_unpatched_copy(self, db_path, conn):
        patch = _load_patch()
        res = patch.apply(db_path)
        assert res["xtreme_160r_fitment_fixed"] is False
        assert res["small_exhaust_changed"] == 0
        assert res["marks_changed"] == 0
        shipped = {r["id"]: r["specifications"] for r in _rows(conn)}
        tmp = tempfile.mkdtemp(prefix="mq_value_sources_old_")
        try:
            old = os.path.join(tmp, "old.db")
            shutil.copyfile(db_path, old)
            c = sqlite3.connect(old)
            c.row_factory = sqlite3.Row
            # the catalog before this change: no marks, the 428 rule, +1.8 hp
            for r in _rows(c):
                specs = json.loads(r["specifications"] or "{}")
                specs.pop(MARK_KEY, None)
                c.execute(
                    "UPDATE parts SET specifications=? WHERE id=?",
                    (json.dumps(specs) if specs else None, r["id"]),
                )
            x = next(r for r in _rows(c) if r["part_number"] == _XTREME)
            rules = json.loads(x["fitment_rules"])
            rules["match"]["chain_pitch"] = "428"
            specs = json.loads(x["specifications"])
            specs.pop("power_source")
            c.execute(
                "UPDATE parts SET fitment_rules=?, specifications=?, "
                "param_deltas=?, param_multipliers=NULL WHERE id=?",
                (
                    json.dumps(rules),
                    json.dumps(specs),
                    json.dumps({_HP: 1.8, "chassis.dry_mass_kg": -1.9}),
                    x["id"],
                ),
            )
            c.commit()
            c.close()
            res = patch.apply(old)
            assert res["xtreme_160r_fitment_fixed"] is True
            assert res["small_exhaust_changed"] == 1
            assert res["marks_changed"] == 233
            c = sqlite3.connect(old)
            c.row_factory = sqlite3.Row
            for r in _rows(c):
                assert json.loads(r["specifications"] or "null") == json.loads(
                    shipped[r["id"]] or "null"
                ), r["part_number"]
            c.close()
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_protected_rows_are_left_alone(self, db_path):
        c = sqlite3.connect(db_path)
        try:
            top = c.execute("SELECT MAX(id) FROM parts").fetchone()[0]
            res = apply_unsourced_marks(c, min_id=top, dry_run=True)
            assert res == {"changed": [], "unchanged": []}
        finally:
            c.close()

    def test_fresh_seed_carries_the_marks_and_the_fitment_fix(self):
        """Seed-source fold rule: the patch is never the only carrier."""
        from motoquant.database.connection import MotoQuantDB
        from motoquant.database.seed import seed_all

        logging.disable(logging.CRITICAL)
        try:
            fresh = MotoQuantDB(":memory:")
            fresh.initialize()
            seed_all(fresh)
            fresh.conn.row_factory = sqlite3.Row
            rows = _rows(fresh.conn)
            fresh.close()
        finally:
            logging.disable(logging.NOTSET)
        for row in rows:
            assert _mark(row) == unsourced_paths(row), row["part_number"]
        assert sum(1 for r in rows if _mark(r)) >= 216
        # the fresh seed holds only the reference bikes, so check the rule
        x = next(r for r in rows if r["part_number"] == _XTREME)
        assert "chain_pitch" not in json.loads(x["fitment_rules"])["match"]
        assert json.loads(x["param_multipliers"])[_HP] == SMALL_EXHAUST_GAIN
        assert _HP not in _mark(x)
