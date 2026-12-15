"""
tests/test_withdrawn_values.py
==============================
December 2026 mod audit (reports/mod_audit_2026_12.md, section 12): a part
value nobody has measured keeps its number with an ``unsourced`` label while
physics allows it, and is withdrawn when physics does not. A withdrawn value
leaves the row's parameters and is kept in ``specifications["withdrawn"]``.

* every rule's rows exist, no longer carry the value, and keep the old value
  (pinned here) with its column, so the owner can reverse the rule;
* a catalog-wide rule holds for every part, so a new part that writes the
  path fails here (no part writes a chain-efficiency multiplier);
* the chains keep their link counts;
* ``restore_withdrawn`` puts every value back exactly and a second withdrawal
  gives the shipped rows again;
* the patch is idempotent and a fresh seed carries the withdrawal
  (seed-source fold).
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

from motoquant.database.seed_catalogs.value_sources import (
    MARK_KEY,
    unsourced_paths,
)
from motoquant.database.seed_catalogs.withdrawn_values import (
    WITHDRAWALS,
    WITHDRAWN_KEY,
    apply_withdrawals,
    restore_withdrawn,
)

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_PATCH = _REPO / "scripts" / "patch_2026_12_15_chain_efficiency.py"
_COLUMNS = ("param_overrides", "param_deltas", "param_multipliers")
_CE = "drivetrain.chain_efficiency"

# The multipliers the chains carried before the withdrawal (seed sources).
CHAIN_GAINS = {
    "RK-520GXW-110": 1.02,
    "RK-520GXW-120": 1.02,
    "DID-520VX3-120": 1.015,
    "EK-520MVXZ2-120": 1.02,
    "REG-EL-520-120": 1.015,
    "RK-525GXW-114": 1.02,
    "DID-525VX3-120": 1.015,
    "RK-530GXW-110": 1.02,
    "RK-530GXW-120": 1.02,
    "DID-530VX3-110": 1.015,
    "EK-530MVXZ2-120": 1.02,
    "REG-EL-530-118": 1.015,
    "CHN-DID-428": 1.01,
    "CHN-RK-428": 1.01,
    "CHN-EK-428": 1.01,
    "CHN-SU-520": 1.02,
    "CHN-AF-525": 1.02,
    "CHN-RK-530": 1.02,
    "EK-428-HD-DRAG-130L": 1.025,
    "DID-525VX3-120L": 1.02,
    "RK-530PRODR-120L": 1.03,
}
# Rows that carried a link-count override next to the multiplier.
CHAIN_LINKS = {
    "RK-520GXW-110": 110,
    "RK-520GXW-120": 120,
    "DID-520VX3-120": 120,
    "EK-520MVXZ2-120": 120,
    "REG-EL-520-120": 120,
    "RK-525GXW-114": 114,
    "DID-525VX3-120": 120,
    "RK-530GXW-110": 110,
    "RK-530GXW-120": 120,
    "DID-530VX3-110": 110,
    "EK-530MVXZ2-120": 120,
    "REG-EL-530-118": 118,
    "EK-428-HD-DRAG-130L": 130,
    "DID-525VX3-120L": 120,
    "RK-530PRODR-120L": 120,
}


def _load_patch():
    spec = importlib.util.spec_from_file_location("patch_chain_efficiency", _PATCH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def db_path():
    tmp = tempfile.mkdtemp(prefix="mq_withdrawn_")
    path = os.path.join(tmp, "motoquant.db")
    shutil.copyfile(_SHIPPED_DB, path)
    yield path
    shutil.rmtree(tmp, ignore_errors=True)


def _rows(conn) -> list[dict]:
    conn.row_factory = sqlite3.Row
    return [dict(r) for r in conn.execute("SELECT * FROM parts ORDER BY id")]


def _j(v) -> dict:
    return json.loads(v) if v else {}


def _by_pn(rows) -> dict[str, dict]:
    return {r["part_number"]: r for r in rows}


@pytest.fixture(scope="module")
def rows(db_path):
    c = sqlite3.connect(db_path)
    try:
        return _rows(c)
    finally:
        c.close()


class TestRules:
    def test_chain_rule_lists_the_pinned_rows(self):
        assert set(WITHDRAWALS["chain_efficiency"].parts) == set(CHAIN_GAINS)
        assert len(WITHDRAWALS["chain_efficiency"].parts) == 21

    def test_every_rule_names_a_param_column(self):
        for w in WITHDRAWALS.values():
            assert w.column in _COLUMNS
            assert len(set(w.parts)) == len(w.parts)


class TestShippedCatalog:
    def test_rows_carry_no_value_and_keep_the_old_one(self, rows):
        pn = _by_pn(rows)
        for rule, w in WITHDRAWALS.items():
            for part in w.parts:
                row = pn[part]
                for col in _COLUMNS:
                    assert w.path not in _j(row[col]), (part, col)
                record = _j(row["specifications"])[WITHDRAWN_KEY][w.path]
                assert record["column"] == w.column
                assert record["rule"] == rule
        for part, gain in CHAIN_GAINS.items():
            record = _j(pn[part]["specifications"])[WITHDRAWN_KEY][_CE]
            assert record["value"] == gain, part

    def test_catalog_wide_rules_hold_for_every_part(self, rows):
        for w in WITHDRAWALS.values():
            if not w.catalog_wide:
                continue
            writers = [
                r["part_number"]
                for r in rows
                if any(w.path in _j(r[c]) for c in _COLUMNS)
            ]
            assert not writers, (w.path, writers)

    def test_chains_keep_their_link_counts(self, rows):
        pn = _by_pn(rows)
        for part, links in CHAIN_LINKS.items():
            assert _j(pn[part]["param_overrides"]) == {
                "drivetrain.chain_links": links
            }, part
        for part in set(CHAIN_GAINS) - set(CHAIN_LINKS):
            row = pn[part]
            assert not any(_j(row[c]) for c in _COLUMNS), part

    def test_chains_are_no_longer_marked_unsourced(self, rows):
        pn = _by_pn(rows)
        for part in CHAIN_GAINS:
            assert _CE not in _j(pn[part]["specifications"]).get(MARK_KEY, [])


class TestRestoreAndPatch:
    def test_restore_puts_every_value_back_and_withdraw_undoes_it(self, db_path):
        tmp = tempfile.mkdtemp(prefix="mq_withdrawn_restore_")
        try:
            path = os.path.join(tmp, "restore.db")
            shutil.copyfile(db_path, path)
            c = sqlite3.connect(path)
            shipped = _rows(c)
            res = restore_withdrawn(c, ["chain_efficiency"])
            assert len(res["changed"]) == 21 and not res["missing"]
            restored = _by_pn(_rows(c))
            for part, gain in CHAIN_GAINS.items():
                row = restored[part]
                assert _j(row["param_multipliers"]) == {_CE: gain}, part
                assert WITHDRAWN_KEY not in _j(row["specifications"])
            assert restore_withdrawn(c, ["chain_efficiency"])["changed"] == []
            res = apply_withdrawals(c, ["chain_efficiency"])
            assert len(res["changed"]) == 21
            again = _rows(c)
            c.close()
            for a, b in zip(shipped, again):
                for key in ("specifications", *_COLUMNS):
                    assert _j(a[key]) == _j(b[key]), (a["part_number"], key)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_patch_is_idempotent_and_fixes_an_unpatched_copy(self, db_path):
        patch = _load_patch()
        res = patch.apply(db_path)
        assert res == {
            "withdrawn": 0,
            "already_withdrawn": 21,
            "missing": [],
            "marks_changed": 0,
        }
        tmp = tempfile.mkdtemp(prefix="mq_withdrawn_old_")
        try:
            old = os.path.join(tmp, "old.db")
            shutil.copyfile(db_path, old)
            c = sqlite3.connect(old)
            shipped = _rows(c)
            # the catalog before this change: the multipliers in place and
            # the chains marked unsourced for them
            restore_withdrawn(c, ["chain_efficiency"])
            for r in _rows(c):
                if r["part_number"] not in CHAIN_GAINS:
                    continue
                specs = _j(r["specifications"])
                specs[MARK_KEY] = [_CE]
                c.execute(
                    "UPDATE parts SET specifications=? WHERE id=?",
                    (json.dumps(specs), r["id"]),
                )
            c.commit()
            c.close()
            res = patch.apply(old)
            assert res["withdrawn"] == 21
            assert res["marks_changed"] == 21
            c = sqlite3.connect(old)
            for a, b in zip(shipped, _rows(c)):
                for key in ("specifications", *_COLUMNS):
                    assert _j(a[key]) == _j(b[key]), (a["part_number"], key)
            c.close()
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_protected_rows_are_left_alone(self, db_path):
        c = sqlite3.connect(db_path)
        try:
            top = c.execute("SELECT MAX(id) FROM parts").fetchone()[0]
            assert apply_withdrawals(c, min_id=top, dry_run=True)["changed"] == []
            assert restore_withdrawn(c, min_id=top, dry_run=True)["changed"] == []
        finally:
            c.close()

    def test_fresh_seed_carries_the_withdrawal(self):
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
        pn = _by_pn(rows)
        for part, gain in CHAIN_GAINS.items():
            row = pn[part]
            assert _CE not in _j(row["param_multipliers"]), part
            record = _j(row["specifications"])[WITHDRAWN_KEY][_CE]
            assert record["value"] == gain, part
        for row in rows:
            assert not any(_CE in _j(row[c]) for c in _COLUMNS), row["part_number"]
            assert _j(row["specifications"]).get(MARK_KEY, []) == unsourced_paths(
                row
            ), row["part_number"]
