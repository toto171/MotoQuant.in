#!/usr/bin/env python3
"""patch_2026_12_16_r15_v3_band.py -- the YZF-R15 V3 entry starts in 2017.

The third-generation YZF-R15 went on sale in Indonesia in April 2017 (Yamaha
Motor news release, 31 March 2017) and in India in February 2018. The
catalog entry ran from 2018, so Otomotif's June 2017 test of the Indonesian
bike could not score it. The spec now starts in 2017
(motoquant/scraper/known_bikes.py, reports/r15_v3_band_2026_12_16.md); this
patch renames the row in place, "YZF-R15 V3 (2018-2021)" to
"YZF-R15 V3 (2017-2021)", with the same id so links to the bike's page keep
working, and rewrites the name where a parts row lists it (Daytona's GP Taper
row, mod audit section 46; seed_catalogs/maker_lines_daytona.py carries the
new name for later runs).

Chain position: in ``RESEED_CHAIN`` after ``patch_2026_12_16_duplicate_rows``,
before ``reseed_configs_from_specs``. The reseed matches a row to the spec
with the widest year overlap, so the row must carry its new years first.

Idempotent: it only touches a row that still carries the old name, and text
that still holds it.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_16_r15_v3_band.py [--dry-run]
"""

from __future__ import annotations

import os
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

#: (manufacturer, model code, old row name, new row name, new year_from)
RENAMES = (
    ("Yamaha", "R15-V3", "YZF-R15 V3 (2018-2021)", "YZF-R15 V3 (2017-2021)", 2017),
)

#: parts columns that can name a catalog row in text
_PART_TEXT_COLUMNS = (
    "fitment_rules",
    "compatible_bikes",
    "fitment_notes",
    "specifications",
)


def rename_rows(conn, log) -> int:
    """Rename each old row in place and move its first year; returns how many."""
    count = 0
    for maker, code, old, new, year_from in RENAMES:
        row = conn.execute(
            "SELECT bm.id FROM bike_models bm JOIN manufacturers m "
            "ON m.id = bm.manufacturer_id WHERE m.name = ? AND bm.model_name = ? "
            "AND bm.model_code IS ?",
            (maker, old, code),
        ).fetchone()
        if row is None:
            continue
        conn.execute(
            "UPDATE bike_models SET model_name = ?, year_from = ?, "
            "updated_at = CURRENT_TIMESTAMP WHERE id = ?",
            (new, year_from, row[0]),
        )
        log(f"renamed bike {row[0]} {old!r} -> {new!r}, from {year_from}")
        count += 1
    return count


def rename_in_parts(conn, log) -> int:
    """Replace the old row names where parts rows list them; returns rows changed."""
    changed = 0
    for _maker, _code, old, new, _year in RENAMES:
        for col in _PART_TEXT_COLUMNS:
            rows = conn.execute(
                f"SELECT id, {col} FROM parts WHERE instr({col}, ?) > 0",  # noqa: S608
                (old,),
            ).fetchall()
            for pid, text in rows:
                conn.execute(
                    f"UPDATE parts SET {col} = ? WHERE id = ?",  # noqa: S608
                    (text.replace(old, new), pid),
                )
                log(f"part {pid} {col}: {old!r} -> {new!r}")
                changed += 1
    return changed


def apply(db_path: str, dry_run: bool = False, verbose: bool = True) -> dict:
    conn = sqlite3.connect(db_path)

    def log(msg):
        if verbose:
            print("  " + msg)

    result = {
        "bikes_renamed": rename_rows(conn, log),
        "part_fields_renamed": rename_in_parts(conn, log),
    }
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
        f"patch_2026_12_16_r15_v3_band on {db_path}" + (" (dry run)" if dry_run else "")
    )
    result = apply(db_path, dry_run=dry_run)
    print(result)
    print(f"total changes: {result['bikes_renamed'] + result['part_fields_renamed']}")


if __name__ == "__main__":
    main()
