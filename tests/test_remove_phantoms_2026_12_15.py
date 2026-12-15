"""Catalog entries with no real bike behind them (removed 2026-12-15).

The December 2026 platform pass found two more entries of the kind the
owner's rule of 2026-12-01 removes: the Yamaha MT-07 SP (Yamaha sold none)
and the Royal Enfield Scram 450 (not on sale; reported for 2027). These
tests pin that:

  * the specs are gone from the curated catalog and stay gone;
  * scripts/patch_2026_12_15_remove_phantoms.py removes a phantom row and
    everything hanging off it, and is idempotent;
  * the shipped database already carries the patch.

See reports/platform_errors_2026_12.md, section 12.
"""

from __future__ import annotations

import importlib.util
import re
import shutil
import sqlite3
import tempfile
from pathlib import Path

import pytest

from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES

ROOT = Path(__file__).resolve().parent.parent
_YEAR_SUFFIX = re.compile(r"\s*\(\d{4}(?:-\d{4})?\)\s*$")


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def patch_module():
    return _load(
        ROOT / "scripts" / "patch_2026_12_15_remove_phantoms.py",
        "patch_remove_phantoms_2026_12_15",
    )


def test_removed_entries_are_not_in_the_catalog(patch_module):
    removed = {(m, model) for m, model, _code, _year in patch_module.REMOVED}
    assert removed == {("Yamaha", "MT-07 SP"), ("Royal Enfield", "Scram 450")}
    present = {
        (s.manufacturer, _YEAR_SUFFIX.sub("", s.model_name).strip())
        for s in ALL_KNOWN_BIKES
    } & removed
    assert present == set(), "re-added a removed phantom entry"


@pytest.fixture(scope="module")
def phantom_db(patch_module):
    src = ROOT / "motoquant.db"
    if not src.exists():
        pytest.skip("no motoquant.db")
    clone = _load(
        ROOT / "tests" / "test_remove_phantoms_2026_12_01.py",
        "phantoms_2026_12_01_helpers",
    )._clone_bike
    tmp = Path(tempfile.mkdtemp()) / "t.db"
    shutil.copy(src, tmp)
    patch_module.apply(str(tmp), verbose=False)  # whatever the shipped DB holds
    conn = sqlite3.connect(tmp)
    conn.row_factory = sqlite3.Row
    donor = conn.execute(
        "SELECT bm.id FROM bike_models bm JOIN manufacturers m ON "
        "m.id = bm.manufacturer_id WHERE m.name = 'Royal Enfield' "
        "AND bm.model_name LIKE 'Scram 440%'"
    ).fetchone()[0]
    clones = [
        clone(conn, donor, mfr, f"{model} ({year}-2026)", code, year)
        for mfr, model, code, year in patch_module.REMOVED
    ]
    conn.commit()
    conn.close()
    first = patch_module.apply(str(tmp), verbose=False)
    second = patch_module.apply(str(tmp), verbose=False)
    conn = sqlite3.connect(tmp)
    yield conn, clones, first, second
    conn.close()
    shutil.rmtree(tmp.parent, ignore_errors=True)


def test_patch_removes_every_phantom_and_its_dependents(phantom_db, patch_module):
    conn, clones, first, second = phantom_db
    n = len(patch_module.REMOVED)
    assert first["bikes_removed"] == n
    assert first["runs_deleted"] == n
    ids = [bike for bike, _cfgs in clones]
    cfgs = [c for _bike, cs in clones for c in cs]
    marks = ",".join("?" * len(ids))
    for table, col in (
        ("bike_models", "id"),
        ("bike_configs", "bike_model_id"),
        ("bike_tire_fitments", "bike_model_id"),
    ):
        left = conn.execute(
            f"SELECT COUNT(*) FROM {table} WHERE {col} IN ({marks})", ids
        ).fetchone()[0]
        assert left == 0, table
    cmarks = ",".join("?" * len(cfgs))
    for table in ("dyno_curves", "sim_runs"):
        left = conn.execute(
            f"SELECT COUNT(*) FROM {table} WHERE bike_config_id IN ({cmarks})", cfgs
        ).fetchone()[0]
        assert left == 0, table
    assert conn.execute("PRAGMA foreign_key_check").fetchall() == []
    assert second["bikes_removed"] == 0


def test_shipped_db_carries_the_patch(patch_module):
    src = ROOT / "motoquant.db"
    if not src.exists():
        pytest.skip("no motoquant.db")
    with tempfile.TemporaryDirectory() as tmp:
        db = Path(tmp) / "mq.db"
        shutil.copy(src, db)
        result = patch_module.apply(str(db), dry_run=True, verbose=False)
    assert result["bikes_removed"] == 0
