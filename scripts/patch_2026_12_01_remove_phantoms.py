#!/usr/bin/env python3
"""patch_2026_12_01_remove_phantoms.py -- remove catalog entries with no real bike.

Runs LAST in the re-seed chain (after patch_2026_12_01_new_models.py).
Idempotent: a second run reports 0 changes.

The December 2026 kerb-weight work (reports/kerb_weights_2026_12.md) could
not find a published weight for seven entries because there was no bike
behind them, or not the bike the entry described:

  * no production model found: Suzuki Intruder 250 (2018-2022), TVS Apache
    RTR 200 (2007-2015), Hero Hunk 160R (2022-2026), Bajaj Pulsar NS250
    (2024-2026);
  * a duplicate: Bajaj Pulsar P125 (2024-2026) carried the Pulsar 125's
    124.4 cc and 11.64 hp under a name Bajaj never used;
  * not on sale: Hero Karizma XMR 250 (shown in 2024, not on sale as of
    October 2026);
  * wrong year band: the TVS Apache RTR 165 RP is a 200-unit limited edition
    launched in December 2021, not a 2024-2026 model.

The owner decided on 2026-12-01 to remove the first six and move the RTR 165
RP to its real band. The spec sources now carry tombstone comments for the
removed entries; this script brings the database in line:

  * a removed row's configs, dyno curves, provenance, tire fitments, spec
    corrections and archetypes are deleted with it, and its saved runs
    (sim_runs) are deleted too: there is no surviving bike to move them to
    (none existed when this patch was written);
  * the RTR 165 RP row's year range, display name and mass headline columns
    are set from its spec.

Rows are identified by their natural key (manufacturer, model, model_code,
year_from), never by database id, so the script also works on a fresh seed
(where it simply finds nothing to remove).

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_01_remove_phantoms.py [--dry-run]
"""

from __future__ import annotations

import os
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from patch_2026_11_10_epoch import (  # noqa: E402
    _find_model,
    _spec_for,
    _sync_survivor,
    _table_exists,
)

# (manufacturer, model, model_code, year_from) of every removed entry.
REMOVED = [
    ("Suzuki", "Intruder 250", "Intruder250", 2018),
    ("TVS", "Apache RTR 200", "RTR200-Gen1", 2007),
    ("Hero", "Hunk 160R", "HM-HUNK160R", 2022),
    ("Bajaj", "Pulsar NS250", "NS250", 2024),
    ("Bajaj", "Pulsar P125", "P125-DTSI", 2024),
    ("Hero", "Karizma XMR 250", None, 2024),
]

# Bikes whose year band moved: (manufacturer, model, model_code, old year_from,
# new year_from). The row is found under either key.
BAND_MOVES = [
    ("TVS", "Apache RTR 165 RP", "RTR165_RP", 2024, 2021),
]


def remove_phantoms(conn, log, removed=None) -> dict:
    """Delete each (manufacturer, model, model_code, year_from) row in
    ``removed`` (default: this patch's REMOVED) and everything hanging off it."""
    counts = {
        "bikes_removed": 0,
        "configs_deleted": 0,
        "runs_deleted": 0,
        "dyno_curves_deleted": 0,
        "provenance_deleted": 0,
        "fitments_deleted": 0,
        "archetypes_deleted": 0,
    }
    for mfr, model, code, year in REMOVED if removed is None else removed:
        row = _find_model(conn, mfr, model, code, year)
        if row is None:
            continue
        cfgs = [
            r["id"]
            for r in conn.execute(
                "SELECT id FROM bike_configs WHERE bike_model_id = ?", (row["id"],)
            )
        ]
        for cid in cfgs:
            counts["runs_deleted"] += conn.execute(
                "DELETE FROM sim_runs WHERE bike_config_id = ?", (cid,)
            ).rowcount
            counts["dyno_curves_deleted"] += conn.execute(
                "DELETE FROM dyno_curves WHERE bike_config_id = ?", (cid,)
            ).rowcount
            counts["provenance_deleted"] += conn.execute(
                "DELETE FROM data_provenance WHERE entity_type = 'bike_config' "
                "AND entity_id = ?",
                (cid,),
            ).rowcount
        counts["configs_deleted"] += conn.execute(
            "DELETE FROM bike_configs WHERE bike_model_id = ?", (row["id"],)
        ).rowcount
        counts["fitments_deleted"] += conn.execute(
            "DELETE FROM bike_tire_fitments WHERE bike_model_id = ?", (row["id"],)
        ).rowcount
        if _table_exists(conn, "bike_archetypes"):
            counts["archetypes_deleted"] += conn.execute(
                "DELETE FROM bike_archetypes WHERE base_bike_model_id = ?",
                (row["id"],),
            ).rowcount
        if _table_exists(conn, "spec_corrections"):
            conn.execute(
                "DELETE FROM spec_corrections WHERE bike_model_id = ?", (row["id"],)
            )
        counts["provenance_deleted"] += conn.execute(
            "DELETE FROM data_provenance WHERE entity_type = 'bike_model' "
            "AND entity_id = ?",
            (row["id"],),
        ).rowcount
        conn.execute("DELETE FROM bike_models WHERE id = ?", (row["id"],))
        counts["bikes_removed"] += 1
        log(f"removed bike {row['id']} {row['model_name']!r}")
    return counts


def move_bands(conn, log) -> int:
    updated = 0
    for mfr, model, code, old_year, new_year in BAND_MOVES:
        row = _find_model(conn, mfr, model, code, old_year) or _find_model(
            conn, mfr, model, code, new_year
        )
        if row is None:
            continue
        updated += _sync_survivor(conn, row, _spec_for(mfr, model, code, new_year), log)
    return updated


def apply(db_path: str, dry_run: bool = False, verbose: bool = True) -> dict:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")

    def log(msg):
        if verbose:
            print("  " + msg)

    result = {**remove_phantoms(conn, log), "bikes_updated": move_bands(conn, log)}
    if dry_run:
        conn.rollback()
    else:
        conn.commit()
    conn.close()
    return result


def total_changes(result: dict) -> int:
    return result["bikes_removed"] + result["bikes_updated"]


def main() -> None:
    dry_run = "--dry-run" in sys.argv
    db_path = os.environ.get("MOTOQUANT_DB", str(ROOT / "motoquant.db"))
    print(
        f"patch_2026_12_01_remove_phantoms on {db_path}"
        + (" (dry run)" if dry_run else "")
    )
    result = apply(db_path, dry_run=dry_run)
    print(result)
    print(f"total changes: {total_changes(result)}")


if __name__ == "__main__":
    main()
