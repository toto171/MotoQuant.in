"""
tests/test_phantom_parts.py
===========================
December 2026 mod audit (reports/mod_audit_2026_12.md, sections 27-28): parts rows
that name a product its maker does not sell are removed, as catalog bikes with
no real bike behind them are.

* the rows are gone from the shipped database and from a fresh seed;
* the patch deletes them and their price records from a copy that still has
  them, and a second run changes nothing; no reseed-chain script puts them
  back;
* each removal was searched for twice;
* no code outside the removal list names a removed row except tombstone
  comments.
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
from pathlib import Path

import pytest

from motoquant.database.seed_catalogs.phantom_parts import (
    REMOVED_PARTS,
    remove_phantom_parts,
)

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_PATCH = _REPO / "scripts" / "patch_2026_12_15_remove_phantom_parts.py"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"
_MAKEFILE = _REPO / "Makefile"


def _load_patch():
    spec = importlib.util.spec_from_file_location("patch_phantom_parts", _PATCH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _present(conn) -> set[str]:
    q = ",".join("?" * len(REMOVED_PARTS))
    return {
        r[0]
        for r in conn.execute(
            f"SELECT part_number FROM parts WHERE part_number IN ({q})",
            list(REMOVED_PARTS),
        )
    }


@pytest.fixture(scope="module")
def db_path():
    tmp = tempfile.mkdtemp(prefix="mq_phantom_parts_")
    path = os.path.join(tmp, "motoquant.db")
    shutil.copyfile(_SHIPPED_DB, path)
    yield path
    shutil.rmtree(tmp, ignore_errors=True)


class TestRemoved:
    def test_rows_are_gone_from_the_shipped_database(self, db_path):
        c = sqlite3.connect(db_path)
        try:
            assert _present(c) == set()
        finally:
            c.close()

    def test_a_fresh_seed_does_not_carry_them(self):
        from motoquant.database.connection import MotoQuantDB
        from motoquant.database.seed import seed_all

        logging.disable(logging.CRITICAL)
        try:
            fresh = MotoQuantDB(":memory:")
            fresh.initialize()
            seed_all(fresh)
            present = _present(fresh.conn)
            fresh.close()
        finally:
            logging.disable(logging.NOTSET)
        assert present == set()

    def test_each_removal_was_searched_for_twice(self):
        ev = json.loads(_EVIDENCE.read_text())["phantom_parts"]
        assert set(ev["rows"]) == set(REMOVED_PARTS)
        for pn, row in ev["rows"].items():
            assert row["claimed"] and row["search_1"] and row["search_2"], pn
            assert row["search_2"].startswith("not found"), pn

    def test_no_code_names_a_removed_row(self):
        """Class lists, fitment rules and seeds must not name a removed row;
        only the removal list and tombstone comments may."""
        allowed = (
            _REPO / "motoquant" / "database" / "seed_catalogs" / "phantom_parts.py"
        )
        for path in (_REPO / "motoquant").rglob("*.py"):
            if path == allowed:
                continue
            for n, line in enumerate(path.read_text().splitlines(), 1):
                code = line.split("#", 1)[0]
                for pn in REMOVED_PARTS:
                    # whole part numbers only: RB-EVO is gone, RB-EVO-UNIV stays
                    hit = re.search(rf"(?<![\w-]){re.escape(pn)}(?![\w-])", code)
                    assert not hit, f"{path.name}:{n} names {pn}"


class TestPatch:
    def test_patch_is_in_the_reseed_chain_and_nothing_reinserts_rows(self):
        """The removal may sit anywhere after the phantom-bike removal, as no
        chain script inserts parts rows (the seed is the only source)."""
        text = _MAKEFILE.read_text()
        chain = text.split("RESEED_CHAIN", 1)[1].split("\n\n", 1)[0]
        names = [w.strip(" \\=:") for w in chain.split() if w.startswith("patch_")]
        assert "patch_2026_12_15_remove_phantom_parts" in names
        assert names.index("patch_2026_12_15_remove_phantom_parts") > names.index(
            "patch_2026_12_01_remove_phantoms"
        )
        for name in names:
            src = (_REPO / "scripts" / f"{name}.py").read_text()
            assert "INSERT INTO parts" not in src, name
            assert "INSERT OR IGNORE INTO parts" not in src, name

    def test_patch_removes_rows_and_prices_and_is_idempotent(self, db_path):
        patch = _load_patch()
        assert patch.apply(db_path) == {
            "removed": [],
            "absent": list(REMOVED_PARTS),
            "prices_deleted": 0,
        }
        tmp = tempfile.mkdtemp(prefix="mq_phantom_parts_old_")
        try:
            old = os.path.join(tmp, "old.db")
            shutil.copyfile(db_path, old)
            c = sqlite3.connect(old)
            cols = [r[1] for r in c.execute("PRAGMA table_info(parts)") if r[1] != "id"]
            template = c.execute(
                f"SELECT {','.join(cols)} FROM parts ORDER BY id LIMIT 1"
            ).fetchone()
            n_before = c.execute("SELECT COUNT(*) FROM parts").fetchone()[0]
            for pn in REMOVED_PARTS:
                values = list(template)
                values[cols.index("part_number")] = pn
                cur = c.execute(
                    f"INSERT INTO parts ({','.join(cols)}) "
                    f"VALUES ({','.join('?' * len(cols))})",
                    values,
                )
                c.execute(
                    "INSERT INTO part_prices (part_id, retailer, source_url) "
                    "VALUES (?, 'test', 'https://example.invalid')",
                    (cur.lastrowid,),
                )
            c.commit()
            c.close()
            res = patch.apply(old)
            assert res["removed"] == list(REMOVED_PARTS)
            assert res["prices_deleted"] == len(REMOVED_PARTS)
            c = sqlite3.connect(old)
            assert _present(c) == set()
            assert c.execute("SELECT COUNT(*) FROM parts").fetchone()[0] == n_before
            assert (
                c.execute(
                    "SELECT COUNT(*) FROM part_prices WHERE retailer='test'"
                ).fetchone()[0]
                == 0
            )
            c.close()
            assert patch.apply(old)["removed"] == []
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_dry_run_changes_nothing(self, db_path):
        c = sqlite3.connect(db_path)
        try:
            n = c.execute("SELECT COUNT(*) FROM parts").fetchone()[0]
            remove_phantom_parts(c, dry_run=True)
            assert c.execute("SELECT COUNT(*) FROM parts").fetchone()[0] == n
        finally:
            c.close()
