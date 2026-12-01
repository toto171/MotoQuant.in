"""Catalog entries with no real bike behind them (removed 2026-12-01).

The December 2026 kerb-weight work found six entries that describe no
production bike (or a duplicate, or a bike not on sale) and one whose year
band was wrong. The owner decided to remove the six and move the TVS Apache
RTR 165 RP to its real 2021-2022 band. These tests pin that:

  * the specs are gone from the curated catalog and stay gone;
  * scripts/patch_2026_12_01_remove_phantoms.py removes a phantom row and
    everything hanging off it, moves the RTR 165 RP band, and is idempotent;
  * the shipped database already carries the patch.

See reports/kerb_weights_2026_12.md ("Where it stands").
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


def _strip_year(name):
    return _YEAR_SUFFIX.sub("", name or "").strip()


@pytest.fixture(scope="module")
def patch_module():
    path = ROOT / "scripts" / "patch_2026_12_01_remove_phantoms.py"
    spec = importlib.util.spec_from_file_location("patch_remove_phantoms", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_removed_entries_are_not_in_the_catalog(patch_module):
    removed = {(m, model) for m, model, _code, _year in patch_module.REMOVED}
    assert len(removed) == 6
    present = {
        (s.manufacturer, _strip_year(s.model_name))
        for s in ALL_KNOWN_BIKES
        if (s.manufacturer, _strip_year(s.model_name)) in removed
    }
    assert present == set(), "re-added a removed phantom entry"


def test_rtr_165_rp_carries_its_2021_band_and_kerb_weight():
    hits = [
        s
        for s in ALL_KNOWN_BIKES
        if s.manufacturer == "TVS" and _strip_year(s.model_name) == "Apache RTR 165 RP"
    ]
    assert len(hits) == 1
    rp = hits[0]
    assert (rp.year_from, rp.year_to) == (2021, 2022)
    assert rp.wet_mass_kg == 148.0
    assert rp.dry_mass_kg is None


# ── The patch, on a copy of the shipped DB with the phantoms put back ───────


def _clone_bike(conn, src_id, manufacturer, model_name, model_code, year_from):
    """Copy bike `src_id` (and its config, curves and fitments) under a new key."""
    mfr_id = conn.execute(
        "SELECT id FROM manufacturers WHERE name = ?", (manufacturer,)
    ).fetchone()[0]
    cols = [
        r[1]
        for r in conn.execute("PRAGMA table_info(bike_models)")
        if r[1]
        not in ("id", "manufacturer_id", "model_name", "model_code", "year_from")
    ]
    conn.execute(
        f"INSERT INTO bike_models (manufacturer_id, model_name, model_code, "
        f"year_from, {', '.join(cols)}) SELECT ?, ?, ?, ?, {', '.join(cols)} "
        "FROM bike_models WHERE id = ?",
        (mfr_id, model_name, model_code, year_from, src_id),
    )
    new_id = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
    new_cfgs = []
    cfg_cols = [
        r[1]
        for r in conn.execute("PRAGMA table_info(bike_configs)")
        if r[1] not in ("id", "bike_model_id")
    ]
    for (cfg_id,) in conn.execute(
        "SELECT id FROM bike_configs WHERE bike_model_id = ?", (src_id,)
    ).fetchall():
        conn.execute(
            f"INSERT INTO bike_configs (bike_model_id, {', '.join(cfg_cols)}) "
            f"SELECT ?, {', '.join(cfg_cols)} FROM bike_configs WHERE id = ?",
            (new_id, cfg_id),
        )
        new_cfg = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
        new_cfgs.append(new_cfg)
        dc_cols = [
            r[1]
            for r in conn.execute("PRAGMA table_info(dyno_curves)")
            if r[1] not in ("id", "bike_config_id")
        ]
        conn.execute(
            f"INSERT INTO dyno_curves (bike_config_id, {', '.join(dc_cols)}) "
            f"SELECT ?, {', '.join(dc_cols)} FROM dyno_curves WHERE bike_config_id = ?",
            (new_cfg, cfg_id),
        )
        conn.execute(
            "INSERT INTO sim_runs (bike_config_id, notes) VALUES (?, 'phantom')",
            (new_cfg,),
        )
        conn.execute(
            "INSERT INTO data_provenance (entity_type, entity_id, field_path, "
            "source_type) VALUES ('bike_config', ?, 'x', 'spec_sheet')",
            (new_cfg,),
        )
    fit_cols = [
        r[1]
        for r in conn.execute("PRAGMA table_info(bike_tire_fitments)")
        if r[1] not in ("id", "bike_model_id")
    ]
    conn.execute(
        f"INSERT INTO bike_tire_fitments (bike_model_id, {', '.join(fit_cols)}) "
        f"SELECT ?, {', '.join(fit_cols)} FROM bike_tire_fitments "
        "WHERE bike_model_id = ?",
        (new_id, src_id),
    )
    conn.execute(
        "INSERT INTO data_provenance (entity_type, entity_id, field_path, "
        "source_type) VALUES ('bike_model', ?, 'x', 'spec_sheet')",
        (new_id,),
    )
    return new_id, new_cfgs


@pytest.fixture(scope="module")
def phantom_db(patch_module):
    src = ROOT / "motoquant.db"
    if not src.exists():
        pytest.skip("no motoquant.db")
    tmp = Path(tempfile.mkdtemp()) / "t.db"
    shutil.copy(src, tmp)
    conn = sqlite3.connect(tmp)
    conn.row_factory = sqlite3.Row
    donor = conn.execute(
        "SELECT bm.id FROM bike_models bm JOIN manufacturers m ON "
        "m.id = bm.manufacturer_id WHERE m.name = 'Bajaj' "
        "AND bm.model_name LIKE 'Pulsar N125%'"
    ).fetchone()[0]
    clones = [
        _clone_bike(conn, donor, mfr, f"{model} ({year}-{year + 2})", code, year)
        for mfr, model, code, year in patch_module.REMOVED
    ]
    phantom_ids = [bike for bike, _cfgs in clones]
    phantom_cfgs = [c for _bike, cfgs in clones for c in cfgs]
    # Put the RTR 165 RP back on its old 2024-2026 band.
    conn.execute(
        "UPDATE bike_models SET model_name = 'Apache RTR 165 RP (2024-2026)', "
        "year_from = 2024, year_to = 2026, wet_mass_kg = NULL, dry_mass_kg = 137.0 "
        "WHERE model_code = 'RTR165_RP'"
    )
    conn.commit()
    conn.close()
    first = patch_module.apply(str(tmp), verbose=False)
    second = patch_module.apply(str(tmp), verbose=False)
    conn = sqlite3.connect(tmp)
    conn.row_factory = sqlite3.Row
    yield conn, (phantom_ids, phantom_cfgs), first, second
    conn.close()
    shutil.rmtree(tmp.parent, ignore_errors=True)


def test_patch_removes_every_phantom_and_its_dependents(phantom_db, patch_module):
    conn, (ids, cfgs), first, _second = phantom_db
    n = len(patch_module.REMOVED)
    assert first["bikes_removed"] == n
    assert first["runs_deleted"] == n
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
    assert conn.execute("PRAGMA foreign_key_check").fetchall() == []
    cmarks = ",".join("?" * len(cfgs))
    for table in ("dyno_curves", "sim_runs"):
        left = conn.execute(
            f"SELECT COUNT(*) FROM {table} WHERE bike_config_id IN ({cmarks})", cfgs
        ).fetchone()[0]
        assert left == 0, table
    for entity, keys in (("bike_config", cfgs), ("bike_model", ids)):
        left = conn.execute(
            "SELECT COUNT(*) FROM data_provenance WHERE entity_type = ? "
            f"AND entity_id IN ({','.join('?' * len(keys))})",
            (entity, *keys),
        ).fetchone()[0]
        assert left == 0, entity


def test_patch_moves_the_rtr_165_rp_band(phantom_db):
    conn, _ids, first, _second = phantom_db
    assert first["bikes_updated"] == 1
    row = conn.execute(
        "SELECT * FROM bike_models WHERE model_code = 'RTR165_RP'"
    ).fetchone()
    assert row["model_name"] == "Apache RTR 165 RP (2021-2022)"
    assert (row["year_from"], row["year_to"]) == (2021, 2022)
    assert row["wet_mass_kg"] == 148.0


def test_patch_is_idempotent(phantom_db, patch_module):
    _conn, _ids, _first, second = phantom_db
    assert patch_module.total_changes(second) == 0


# ── The shipped database ─────────────────────────────────────────────────────


def test_shipped_db_already_carries_the_patch(patch_module):
    src = ROOT / "motoquant.db"
    if not src.exists():
        pytest.skip("no motoquant.db")
    tmp = Path(tempfile.mkdtemp()) / "t.db"
    try:
        shutil.copy(src, tmp)
        assert (
            patch_module.total_changes(patch_module.apply(str(tmp), verbose=False)) == 0
        )
    finally:
        shutil.rmtree(tmp.parent, ignore_errors=True)
