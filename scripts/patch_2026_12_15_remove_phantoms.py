#!/usr/bin/env python3
"""patch_2026_12_15_remove_phantoms.py -- remove two catalog entries with no real bike.

Runs LAST in the re-seed chain. Idempotent: a second run reports 0 changes.

The December 2026 platform pass (reports/platform_errors_2026_12.md,
section 12) found two more entries with no bike behind them:

  * Yamaha MT-07 SP (2021-2026): Yamaha sold no MT-07 SP (the SP models are
    the MT-09 SP and MT-10 SP); the entry carried a copy of Motorcycle
    Consumer News' MT-07 test;
  * Royal Enfield Scram 450 (2024-2026): not on sale; reported for an
    early-2027 launch (Autocar India, Rushlane, BikeDekho).

The owner's rule of 2026-12-01 removes such entries
(scripts/patch_2026_12_01_remove_phantoms.py). The spec sources carry
tombstone comments; this script deletes the database rows and everything
hanging off them, with the same function as the 12-01 patch. Rows are found
by natural key (manufacturer, model, model_code, year_from), so a fresh seed
simply finds nothing.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_15_remove_phantoms.py [--dry-run]
"""

from __future__ import annotations

import os
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from patch_2026_12_01_remove_phantoms import remove_phantoms  # noqa: E402

# (manufacturer, model, model_code, year_from) of every removed entry.
REMOVED = [
    ("Yamaha", "MT-07 SP", "RM33", 2021),
    ("Royal Enfield", "Scram 450", "SCRAM450", 2024),
]


def apply(db_path: str, dry_run: bool = False, verbose: bool = True) -> dict:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")

    def log(msg):
        if verbose:
            print("  " + msg)

    result = remove_phantoms(conn, log, removed=REMOVED)
    if dry_run:
        conn.rollback()
    else:
        conn.commit()
    conn.close()
    return result


def main() -> None:
    dry_run = "--dry-run" in sys.argv
    db_path = os.environ.get("MOTOQUANT_DB", str(ROOT / "motoquant.db"))
    print(
        f"patch_2026_12_15_remove_phantoms on {db_path}"
        + (" (dry run)" if dry_run else "")
    )
    result = apply(db_path, dry_run=dry_run)
    print(result)
    print(f"total changes: {result['bikes_removed']}")


if __name__ == "__main__":
    main()
