#!/usr/bin/env python3
"""patch_2026_12_16_duplicate_rows.py -- resolve two catalog rows entered twice.

The catalog rating check (scripts/check_engine_ratings.py,
reports/engine_ratings_2026_12.md, section 10) flags rows of one model whose
years overlap and whose ratings disagree. It found two pairs:

* Ducati "848 EVO (2008-2013)", model code "848", is the plain 848
  (2008-2010) under the EVO's name, beside the real 848 EVO (2011-2013).
  It is renamed in place to "848 (2008-2010)" (same id, so links to the
  bike's page keep working) and takes Ducati's 848 rating from its spec.
* KTM "390 Duke (2023-2024)", model code "390D", is the 373 cc Duke 390
  entered twice: the 2023 bike is the last year of "Duke 390" 2017-2023, the
  2024 bike is the 399 cc "390 Duke Gen 3". It carried 46 hp, which no KTM
  figure for that engine prints, and no test scored on it. Its row and
  everything hanging off it are deleted with the phantom-removal function
  (scripts/patch_2026_12_01_remove_phantoms.py).

Chain position: in ``RESEED_CHAIN`` right after
``patch_2026_12_15_market_splits``, before ``reseed_configs_from_specs``.
The reseed matches a row to the spec with the widest year overlap, so the
848 row must carry its new name and years before the reseed runs, or it
would take the 848 EVO's spec.

Idempotent: the rename only touches a row that still carries the old name,
and the removal finds nothing once the row is gone.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_16_duplicate_rows.py [--dry-run]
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

#: (manufacturer, model code, old row name, new row name, new year_to)
RENAMES = (("Ducati", "848", "848 EVO (2008-2013)", "848 (2008-2010)", 2010),)

#: (manufacturer, model, model_code, year_from) of every removed duplicate.
REMOVED = [("KTM", "390 Duke", "390D", 2023)]


def rename_rows(conn, log) -> int:
    """Rename each old row in place; returns how many changed."""
    count = 0
    for maker, code, old, new, year_to in RENAMES:
        row = conn.execute(
            "SELECT bm.id FROM bike_models bm JOIN manufacturers m "
            "ON m.id = bm.manufacturer_id WHERE m.name = ? AND bm.model_name = ? "
            "AND bm.model_code IS ?",
            (maker, old, code),
        ).fetchone()
        if row is None:
            continue
        conn.execute(
            "UPDATE bike_models SET model_name = ?, year_to = ?, "
            "updated_at = CURRENT_TIMESTAMP WHERE id = ?",
            (new, year_to, row[0]),
        )
        log(f"renamed bike {row[0]} {old!r} -> {new!r}")
        count += 1
    return count


def apply(db_path: str, dry_run: bool = False, verbose: bool = True) -> dict:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")

    def log(msg):
        if verbose:
            print("  " + msg)

    result = {"bikes_renamed": rename_rows(conn, log)}
    result.update(remove_phantoms(conn, log, removed=REMOVED))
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
        f"patch_2026_12_16_duplicate_rows on {db_path}"
        + (" (dry run)" if dry_run else "")
    )
    result = apply(db_path, dry_run=dry_run)
    print(result)
    print(f"total changes: {result['bikes_renamed'] + result['bikes_removed']}")


if __name__ == "__main__":
    main()
