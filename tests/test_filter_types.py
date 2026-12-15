"""
tests/test_filter_types.py
==========================
December 2026 mod audit (reports/mod_audit_2026_12.md, section 25): air
filter rows are typed as the product their maker sells, and the drop-in
filter class follows the type.

* BMC's two race rows, Sprint's P08 for the Panigale V4 and MWR's KTM 390
  filter are drop-in elements and carry the drop-in class gain;
* DNA's Stage 2 rows are airbox-lid kits outside the class: ``DNA-S2`` keeps
  the class factor as a stand-in, marked unsourced, and ``DNA-STAGE2-I4``
  keeps its labelled value;
* the old type is kept, and the evidence was read twice and names the type;
* only those six rows differ from the catalog before the change; the patch is
  idempotent and fixes an unpatched copy; a fresh seed carries the same rows.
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

from motoquant.database.seed_catalogs.drop_in_filters import (
    DROP_IN_FILTER_GAIN,
    POWER_SOURCE,
    is_drop_in_filter,
)
from motoquant.database.seed_catalogs.filter_types import (
    AIRBOX_KIT,
    DROP_IN,
    FILTER_IDENTITY,
    FILTER_TYPES,
    STAND_IN_GAIN,
    STAND_IN_NOTE,
    apply_filter_types,
)

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_PATCH = _REPO / "scripts" / "patch_2026_12_15_filter_types.py"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"
_HP = "engine.peak_power_hp"
_TQ = "engine.peak_torque_nm"
_COLS = (
    "model_name",
    "fitment_notes",
    "specifications",
    "param_overrides",
    "param_deltas",
    "param_multipliers",
)


def _j(v) -> dict:
    return json.loads(v) if v else {}


def _load_patch():
    spec = importlib.util.spec_from_file_location("patch_filter_types", _PATCH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _rows(conn) -> dict[str, dict]:
    conn.row_factory = sqlite3.Row
    return {
        r["part_number"]: dict(r)
        for r in conn.execute(
            "SELECT p.*, pc.name AS category_name FROM parts p "
            "JOIN parts_categories pc ON pc.id = p.category_id ORDER BY p.id"
        )
    }


@pytest.fixture(scope="module")
def evidence():
    return json.loads(_EVIDENCE.read_text())["filter_types"]


@pytest.fixture(scope="module")
def db_path():
    tmp = tempfile.mkdtemp(prefix="mq_filter_types_")
    path = os.path.join(tmp, "motoquant.db")
    shutil.copyfile(_SHIPPED_DB, path)
    yield path
    shutil.rmtree(tmp, ignore_errors=True)


@pytest.fixture(scope="module")
def shipped(db_path):
    c = sqlite3.connect(db_path)
    try:
        return _rows(c)
    finally:
        c.close()


# The six rows as the catalog carried them before this change:
# (model_name, fitment_notes, specifications, param_deltas, param_multipliers)
_BEFORE: dict[str, tuple] = {
    "BMC-RACE": (
        "Race Air Filter",
        None,
        {"type": "race_kit", "material": "cotton", "unsourced": [_HP, _TQ]},
        {_HP: 2.2, _TQ: 1.2},
        None,
    ),
    "BMC-RFD180-GSXR": (
        "Race Hi-Flow RFD-180 Hayabusa",
        "BMC Hi-Flow cone filter for Hayabusa; +2.8% peak power, drag-legal",
        {
            "type": "race_cone",
            "material": "cotton_paper",
            "diameter_mm": 180,
            "flow_improvement": 0.028,
            "unsourced": [_HP],
        },
        None,
        {_HP: 1.028},
    ),
    "DNA-S2": (
        "Stage 2 Filter",
        None,
        {"type": "drop_in", "material": "multi_layer", "power_source": POWER_SOURCE},
        None,
        {_HP: DROP_IN_FILTER_GAIN, _TQ: DROP_IN_FILTER_GAIN},
    ),
    "DNA-STAGE2-I4": (
        "Stage 2 Sport Cone Filter I4 600+",
        "DNA Stage 2 foam cone for sport I4 600cc+; +3.2% peak power, "
        "oil service every 3k km",
        {
            "type": "cone",
            "material": "foam",
            "diameter_mm": 165,
            "flow_improvement": 0.032,
            "unsourced": [_HP],
        },
        None,
        {_HP: 1.032},
    ),
    "SPRINT-P08-PANI": (
        "P08 Ducati V4 Panigale",
        "Sprint Filter P08 for Ducati Panigale V4; +3.0% power, drag-track compatible",
        {
            "type": "race_cone",
            "material": "polyurethane",
            "diameter_mm": 145,
            "flow_improvement": 0.03,
            "unsourced": [_HP],
        },
        None,
        {_HP: 1.03},
    ),
    "MWR-PRO-KTM390": (
        "KTM 390 / Husqvarna 401",
        "MWR Pro cone for KTM 390 / Husqvarna 401; +2.0% peak power, "
        "small-cc drag legal",
        {
            "type": "cone",
            "material": "cotton_paper",
            "diameter_mm": 120,
            "flow_improvement": 0.02,
            "unsourced": [_HP],
        },
        None,
        {_HP: 1.02},
    ),
}

_DROP_IN_ROWS = ("BMC-RACE", "BMC-RFD180-GSXR", "SPRINT-P08-PANI", "MWR-PRO-KTM390")


def _unpatch(conn) -> None:
    """Put the six rows back as they were before this change."""
    for pn, (name, notes, specs, deltas, mults) in _BEFORE.items():
        conn.execute(
            "UPDATE parts SET model_name=?, fitment_notes=?, specifications=?, "
            "param_deltas=?, param_multipliers=? WHERE part_number=?",
            (
                name,
                notes,
                json.dumps(specs),
                json.dumps(deltas) if deltas else None,
                json.dumps(mults) if mults else None,
                pn,
            ),
        )
    conn.commit()


class TestShippedRows:
    def test_drop_in_elements_carry_the_class_gain(self, shipped):
        for pn in _DROP_IN_ROWS:
            row = shipped[pn]
            specs = _j(row["specifications"])
            assert specs["type"] == DROP_IN, pn
            assert is_drop_in_filter(row), pn
            assert specs["power_source"] == POWER_SOURCE, pn
            assert _j(row["param_multipliers"]) == {
                _HP: DROP_IN_FILTER_GAIN,
                _TQ: DROP_IN_FILTER_GAIN,
            }, pn
            assert _HP not in _j(row["param_deltas"]), pn
            assert "unsourced" not in specs, pn

    def test_dna_stage_2_is_a_lid_kit_outside_the_class(self, shipped):
        for pn in ("DNA-S2", "DNA-STAGE2-I4"):
            row = shipped[pn]
            specs = _j(row["specifications"])
            assert specs["type"] == AIRBOX_KIT, pn
            assert not is_drop_in_filter(row), pn
            assert "power_source" not in specs, pn
            assert _HP in specs["unsourced"], pn
        s2 = shipped["DNA-S2"]
        gain = STAND_IN_GAIN["DNA-S2"]
        assert gain == DROP_IN_FILTER_GAIN
        assert _j(s2["param_multipliers"]) == {_HP: gain, _TQ: gain}
        assert not _j(s2["param_deltas"])
        specs = _j(s2["specifications"])
        assert specs["power_note"] == STAND_IN_NOTE
        assert _TQ in specs["unsourced"]
        assert _j(shipped["DNA-STAGE2-I4"]["param_multipliers"]) == {_HP: 1.032}

    def test_old_type_is_kept_and_names_follow_the_product(self, shipped):
        for pn, (was, now) in FILTER_TYPES.items():
            specs = _j(shipped[pn]["specifications"])
            assert specs["type_was"] == was and specs["type"] == now, pn
        for pn, (name, notes, drops) in FILTER_IDENTITY.items():
            row = shipped[pn]
            assert row["model_name"] == name, pn
            assert row["fitment_notes"] == notes, pn
            assert not set(drops) & set(_j(row["specifications"])), pn

    def test_evidence_was_read_twice_and_names_each_type(self, evidence):
        assert sorted(evidence["rows"]) == sorted(FILTER_TYPES)
        for pn, ev in evidence["rows"].items():
            assert ev["type_was"] == FILTER_TYPES[pn][0], pn
            assert ev["type"] == FILTER_TYPES[pn][1], pn
            assert ev["source"] in evidence["sources"], pn
        for key, src in evidence["sources"].items():
            assert src["url"].startswith("https://"), key
            assert src["read_1"] and src["read_2"], key


class TestPatchAndSeed:
    def test_patch_is_idempotent_and_fixes_an_unpatched_copy(self, db_path, shipped):
        patch = _load_patch()
        res = patch.apply(db_path)
        assert res == {
            "types_changed": [],
            "missing": [],
            "drop_in_changed": 0,
            "marks_changed": 0,
        }
        tmp = tempfile.mkdtemp(prefix="mq_filter_types_old_")
        try:
            old = os.path.join(tmp, "old.db")
            shutil.copyfile(db_path, old)
            c = sqlite3.connect(old)
            _unpatch(c)
            c.close()
            res = patch.apply(old)
            assert sorted(res["types_changed"]) == sorted(FILTER_TYPES)
            # the four drop-in rows take the class gain; the marks change on
            # those four (sourced now) and DNA-S2 (unsourced now)
            assert res["drop_in_changed"] == 4
            assert res["marks_changed"] == 5
            c = sqlite3.connect(old)
            fixed = _rows(c)
            c.close()
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        for pn in FILTER_TYPES:
            for col in _COLS:
                got, want = fixed[pn][col], shipped[pn][col]
                if col not in ("model_name", "fitment_notes"):
                    got, want = _j(got), _j(want)
                assert got == want, (pn, col)

    def test_protected_rows_are_left_alone(self, db_path):
        c = sqlite3.connect(db_path)
        try:
            top = c.execute("SELECT MAX(id) FROM parts").fetchone()[0]
            res = apply_filter_types(c, min_id=top, dry_run=True)
            assert res["changed"] == [] and res["unchanged"] == []
        finally:
            c.close()

    def test_fresh_seed_carries_the_types(self, shipped):
        """Seed-source fold rule: the patch is never the only carrier."""
        from motoquant.database.connection import MotoQuantDB
        from motoquant.database.seed import seed_all

        logging.disable(logging.CRITICAL)
        try:
            fresh = MotoQuantDB(":memory:")
            fresh.initialize()
            seed_all(fresh)
            rows = _rows(fresh.conn)
            fresh.close()
        finally:
            logging.disable(logging.NOTSET)
        for pn in FILTER_TYPES:
            for col in ("specifications", "param_deltas", "param_multipliers"):
                assert _j(rows[pn][col]) == _j(shipped[pn][col]), (pn, col)
