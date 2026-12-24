"""
tests/test_exhaust_identity.py
==============================
December 2026 mod audit (reports/mod_audit_2026_12.md, sections 28, 30, 31,
40, 54 and 57):
a parts row that names a product its maker sells under another name is
renamed to that product (seed_catalogs/exhaust_identity.py) and carries its
values.

* the shipped row and a fresh seed carry the product's name, type and table;
* a row with a maker table is in no class list, and a row that is a slip-on
  is in no full-system class list (tests/test_exhaust_class.py recomputes the
  slip-on classes from the rows' types and bikes);
* every renamed row was read twice;
* the patch is idempotent, renames a copy that still has the old rows, and is
  in the reseed chain.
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

from motoquant.database.seed_catalogs.exhaust_class import (
    LARGE_SLIP_ONS,
    SMALL_EXHAUSTS,
)
from motoquant.database.seed_catalogs.exhaust_identity import EXHAUST_IDENTITY
from motoquant.database.seed_catalogs.full_systems import (
    DUCATI_FULL_SYSTEMS,
    FULL_I4_SYSTEMS,
    LITRE_SUPERBIKE_FULL_SYSTEMS,
    TWIN_TRIPLE_FULL_SYSTEMS,
)
from motoquant.database.seed_catalogs.maker_dyno import MAKER_DYNO, power_ratio
from motoquant.database.seed_catalogs.named_fitment import NAMED_FITMENT
from motoquant.database.seed_catalogs.printed_weights import apply_printed_weights
from motoquant.database.seed_catalogs.value_sources import apply_unsourced_marks

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_PATCH = _REPO / "scripts" / "patch_2026_12_15_exhaust_identity.py"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"
_MAKEFILE = _REPO / "Makefile"
_HP = "engine.peak_power_hp"
_TQ = "engine.peak_torque_nm"
_MASS = "chassis.dry_mass_kg"
_TIGER = "AK-TIGER1200-FS-TI"
_KTM = "SCP-CRT-1290SAR-FS"


def _load_patch():
    spec = importlib.util.spec_from_file_location("patch_exhaust_identity", _PATCH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _row(conn, pn):
    conn.row_factory = sqlite3.Row
    r = conn.execute("SELECT * FROM parts WHERE part_number=?", (pn,)).fetchone()
    return dict(r) if r else None


def _j(v):
    return json.loads(v) if v else None


@pytest.fixture(scope="module")
def db_path():
    tmp = tempfile.mkdtemp(prefix="mq_exhaust_identity_")
    path = os.path.join(tmp, "motoquant.db")
    shutil.copyfile(_SHIPPED_DB, path)
    yield path
    shutil.rmtree(tmp, ignore_errors=True)


@pytest.fixture(scope="module")
def fresh_rows():
    from motoquant.database.connection import MotoQuantDB
    from motoquant.database.seed import seed_all

    logging.disable(logging.CRITICAL)
    try:
        fresh = MotoQuantDB(":memory:")
        fresh.initialize()
        seed_all(fresh)
        rows = {pn: _row(fresh.conn, pn) for pn in EXHAUST_IDENTITY}
        fresh.close()
    finally:
        logging.disable(logging.NOTSET)
    return rows


class TestRenamed:
    @pytest.mark.parametrize("pn", sorted(EXHAUST_IDENTITY))
    def test_shipped_row_is_the_product(self, db_path, pn):
        e = EXHAUST_IDENTITY[pn]
        row = _row(sqlite3.connect(db_path), pn)
        assert row is not None, pn
        specs = _j(row["specifications"])
        assert row["model_name"] == e["model_name"]
        assert specs["type"] == e["type"]
        assert specs["renamed_from"] == e["was"]
        assert row["fitment_notes"] == e["notes"]
        description = _j(row["fitment_rules"])["description"]
        if pn in NAMED_FITMENT:
            # the named-fitment rule states the maker's fitment
            assert description.startswith(NAMED_FITMENT[pn]["fits"])
        else:
            assert description == e["notes"]

    @pytest.mark.parametrize("pn", sorted(EXHAUST_IDENTITY))
    def test_fresh_seed_carries_the_same_row(self, db_path, fresh_rows, pn):
        shipped = _row(sqlite3.connect(db_path), pn)
        seeded = fresh_rows[pn]
        assert seeded is not None, f"{pn} is not seeded"
        for k in ("model_name", "fitment_notes"):
            assert seeded[k] == shipped[k], (pn, k)
        for k in (
            "fitment_rules",
            "specifications",
            "param_overrides",
            "param_deltas",
            "param_multipliers",
        ):
            assert _j(seeded[k]) == _j(shipped[k]), (pn, k)

    def test_tiger_carries_akrapovic_slip_on_table(self, db_path):
        row = _row(sqlite3.connect(db_path), _TIGER)
        t = MAKER_DYNO[_TIGER]
        assert t["code"] == "S-T12SO6-HJA"
        assert (t["stock_kw"], t["system_kw"]) == (99.3, 99.6)
        assert t["weight_change_kg"] == -1.4 and t["system_weight_kg"] == 2.35
        assert "no remapping" in t["remap"]
        assert _j(row["param_multipliers"]) == {
            _HP: power_ratio(_TIGER),
            _TQ: power_ratio(_TIGER),
        }
        assert power_ratio(_TIGER) == 1.003
        assert _j(row["param_deltas"]) == {_MASS: -1.4}
        specs = _j(row["specifications"])
        assert specs["maker_code"] == "S-T12SO6-HJA"
        assert "power_source" not in specs and "dyno_source" in specs
        assert "unsourced" not in specs

    def test_table_was_read_twice_from_two_dealer_pages(self):
        ev = json.loads(_EVIDENCE.read_text())
        e = next(x for x in ev["sourced"] if x["part_number"] == _TIGER)
        assert e["url"] == MAKER_DYNO[_TIGER]["url"]
        assert e["read_2_url"] != e["url"]
        for k in ("stock_kw", "system_kw", "system_weight_kg", "weight_change_kg"):
            assert e["read_1"][k] == e["read_2_blind"][k] == MAKER_DYNO[_TIGER][k]

    def test_renamed_rows_sit_in_the_class_their_type_gives(self):
        full = (
            FULL_I4_SYSTEMS
            | TWIN_TRIPLE_FULL_SYSTEMS
            | LITRE_SUPERBIKE_FULL_SYSTEMS
            | DUCATI_FULL_SYSTEMS
        )
        for pn, e in EXHAUST_IDENTITY.items():
            if pn in MAKER_DYNO:
                assert pn not in full | SMALL_EXHAUSTS | LARGE_SLIP_ONS, pn
            elif e["type"].startswith("slip"):
                assert pn not in full, pn
            else:
                # the small class (up to 50 hp) covers full systems too
                assert pn not in LARGE_SLIP_ONS, pn

    def test_section_30_slip_ons_took_the_big_slip_on_gain(self, db_path):
        c = sqlite3.connect(db_path)
        for pn in (
            "SCP-CRM-NORDEN-FS",
            _KTM,
            "REM-R1200GS-FS",
            "AGO-V85TT-FS",
            "VH-REBEL1100-HO",
        ):
            assert pn in LARGE_SLIP_ONS, pn
            row = _row(c, pn)
            assert _j(row["param_multipliers"])[_HP] == 1.007, pn
            assert _HP not in (_j(row["param_deltas"]) or {}), pn
        # the Chief slip-ons also fit the 79 hp Bobber Dark Horse, below the
        # class: the row keeps its value, marked unsourced
        chief = _row(c, "RH-CHIEF-FS")
        assert "RH-CHIEF-FS" not in LARGE_SLIP_ONS
        assert _HP in _j(chief["param_deltas"])
        assert _HP in _j(chief["specifications"])["unsourced"]

    def test_every_rename_was_read_twice(self):
        # the Tiger's table is in "sourced" (section 28); sections 30, 31, 40,
        # 54, 57, 58 and 59 keep each rename's two reads with the sweep that
        # found it
        data = json.loads(_EVIDENCE.read_text())
        ev = dict(data["adv_cruiser_sweep"]["renamed"])
        ev.update(data["sc_project_rows"]["renamed"])
        ev.update(data["sc_project_fitment"]["renamed"])
        ev.update(data["re650_exhausts"]["renamed"])
        ev.update(data["vh_cruiser_exhausts"]["renamed"])
        ev.update(data["vh_scout_rr"]["renamed"])
        ev.update(data["ss_slash_cut"]["renamed"])
        ev.update(data["product_leads"]["exhausts"])  # section 84
        assert set(ev) == {pn for pn in EXHAUST_IDENTITY if pn != _TIGER}
        for pn, e in ev.items():
            assert e["url"].startswith("https://"), pn
            assert e["read_1"] and e["read_2_blind"], pn
            assert e["type"] == EXHAUST_IDENTITY[pn]["type"], pn


class TestPatch:
    def test_patch_is_in_the_reseed_chain(self):
        text = _MAKEFILE.read_text()
        chain = text.split("RESEED_CHAIN", 1)[1].split("\n\n", 1)[0]
        names = [w.strip(" \\=:") for w in chain.split() if w.startswith("patch_")]
        assert "patch_2026_12_15_exhaust_identity" in names
        # after the class patches, so none of them re-adds a class gain
        for earlier in (
            "patch_2026_12_15_maker_dyno",
            "patch_2026_12_15_exhaust_class",
            "patch_2026_12_15_full_systems",
            "patch_2026_12_15_value_sources",
        ):
            assert names.index(earlier) < names.index(
                "patch_2026_12_15_exhaust_identity"
            )

    def test_patch_is_idempotent_and_renames_an_old_copy(self, db_path):
        patch = _load_patch()
        assert patch.apply(db_path) == {
            "renamed": [],
            "missing": [],
            "tables_changed": [],
            "class_rows_changed": 0,
            "marks_changed": 0,
        }
        tmp = tempfile.mkdtemp(prefix="mq_exhaust_identity_old_")
        try:
            old = os.path.join(tmp, "old.db")
            shutil.copyfile(db_path, old)
            c = sqlite3.connect(old)
            row = _row(c, _TIGER)
            # the row as main had it before section 28
            specs = {
                "type": "full_system",
                "material": "titanium",
                "weight_kg": 4.1,
                "power_source": "median over 9 twin and triple bikes of "
                "Akrapovic full-system dyno tables, no remap (mod audit Dec 2026)",
            }
            rules = _j(row["fitment_rules"])
            rules["description"] = (
                "Akrapovic titanium full system for Triumph Tiger 1200 GT I3 litre ADV"
            )
            c.execute(
                "UPDATE parts SET model_name=?, fitment_notes=?, fitment_rules=?, "
                "specifications=?, param_deltas=NULL, param_multipliers=? "
                "WHERE id=?",
                (
                    "Racing Full System Tiger 1200",
                    rules["description"],
                    json.dumps(rules),
                    json.dumps(specs),
                    json.dumps({_HP: 1.033, _TQ: 1.033}),
                    row["id"],
                ),
            )
            # and the KTM 1290 Super Adventure row as main had it before
            # section 30
            row = _row(c, _KTM)
            rules = _j(row["fitment_rules"])
            rules["description"] = (
                "SC-Project titanium full system for KTM 1290 Super Adventure "
                "R V2 litre ADV"
            )
            c.execute(
                "UPDATE parts SET model_name=?, fitment_notes=?, fitment_rules=?, "
                "specifications=?, param_deltas=?, param_multipliers=NULL "
                "WHERE id=?",
                (
                    "CR-T Full System KTM 1290 SAR",
                    rules["description"],
                    json.dumps(rules),
                    json.dumps(
                        {
                            "type": "full_system",
                            "material": "titanium",
                            "weight_kg": 4.5,
                            "unsourced": [_HP, _TQ],
                        }
                    ),
                    json.dumps({_HP: 10.2, _TQ: 7.0}),
                    row["id"],
                ),
            )
            c.commit()
            c.close()
            res = patch.apply(old)
            assert res["renamed"] == [_TIGER, _KTM]
            assert res["tables_changed"] == [_TIGER]
            assert res["class_rows_changed"] == 1
            assert not res["missing"]
            # the chain then writes printed weights (section 32), which the
            # shipped KTM row carries
            c = sqlite3.connect(old)
            apply_printed_weights(c)
            apply_unsourced_marks(c)
            c.close()
            a, b = sqlite3.connect(db_path), sqlite3.connect(old)
            for pn in (_TIGER, _KTM):
                ra, rb = _row(a, pn), _row(b, pn)
                for k in (
                    "model_name",
                    "fitment_notes",
                    "fitment_rules",
                    "param_deltas",
                    "param_multipliers",
                ):
                    assert ra[k] == rb[k] or _j(ra[k]) == _j(rb[k]), (pn, k)
                assert _j(ra["specifications"]) == _j(rb["specifications"]), pn
            assert patch.apply(old)["renamed"] == []
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_dry_run_changes_nothing(self, db_path):
        before = _row(sqlite3.connect(db_path), _TIGER)
        _load_patch().apply(db_path, dry_run=True)
        assert _row(sqlite3.connect(db_path), _TIGER) == before
