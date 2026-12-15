#!/usr/bin/env python3
"""patch_2026_12_15_cbr250rr_split.py -- split the Honda CBR250RR (Indonesia) by year.

The catalog carried one "CBR250RR (Indonesia)" entry for 2017-2026. It is now
three (``motoquant/scraper/known_bikes.py``): the 2017-2019 bike, the
2020-2022 SP and the 2023-2026 SP, each with its own engine rating and
gearbox (reports/gearing_sourcing_2026_12.md, batch 19).

This patch:

1. renames the existing database row "CBR250RR (Indonesia) (2017-2026)" to
   "(2017-2019)" and sets its ``year_to`` to 2019, keeping its id, so links
   to the bike's page keep working and the reseed at the head of the chain
   (which matches rows to specs by year-stripped name and year overlap)
   keeps writing the 2017 spec's config into it;
2. imports the two SP entries through the validator-gated importer
   (``import_batch``);
3. links OEM tyre fitments for the two new rows, with the picker
   ``patch_2026_12_01_new_models`` uses, and writes their published kerb
   mass into the headline column the reseed would fill.

Idempotent: the rename only touches a row that still carries the old name,
``import_batch`` reuses a row with the same name and years, and a fitment is
linked only for an empty (bike, position) slot.

Chain position: in ``RESEED_CHAIN`` after ``patch_2026_12_15_nitrous_ramp``.
On a database where the rename has not run yet, the reseed at the head of
the chain writes the 2017-2019 spec into the old 2017-2026 row (its only
candidate), which this patch then renames.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_15_cbr250rr_split.py [--dry-run]
"""

from __future__ import annotations

import logging
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from patch_2026_12_01_new_models import fill_fitments  # noqa: E402

from motoquant.database import MotoQuantDB  # noqa: E402
from motoquant.scraper.importer import import_batch  # noqa: E402
from motoquant.scraper.known_bikes import (  # noqa: E402
    HONDA_CBR250RR_SP_2020,
    HONDA_CBR250RR_SP_2023,
)

OLD_NAME = "CBR250RR (Indonesia) (2017-2026)"
NEW_NAME = "CBR250RR (Indonesia) (2017-2019)"
NEW_SPECS = (HONDA_CBR250RR_SP_2020, HONDA_CBR250RR_SP_2023)

#: The importer writes "Scraped at <spec.scraped_at>" into each provenance
#: row; a fixed date keeps a re-run from adding fresh copies.
SCRAPED_AT = "2026-12-15T00:00:00"


def _honda_id(db: MotoQuantDB) -> int | None:
    row = db._conn.execute(
        "SELECT id FROM manufacturers WHERE name = 'Honda'"
    ).fetchone()
    return None if row is None else row[0]


def rename_launch_bike(db: MotoQuantDB, dry_run: bool) -> int:
    """Narrow the old 2017-2026 row to the 2017-2019 bike it now holds."""
    honda = _honda_id(db)
    if honda is None:
        return 0
    row = db._conn.execute(
        "SELECT id FROM bike_models WHERE manufacturer_id = ? AND model_name = ?",
        (honda, OLD_NAME),
    ).fetchone()
    if row is None:
        return 0
    if not dry_run:
        db._conn.execute(
            "UPDATE bike_models SET model_name = ?, year_to = 2019, "
            "updated_at = CURRENT_TIMESTAMP WHERE id = ?",
            (NEW_NAME, row[0]),
        )
        db._conn.commit()
    return 1


def _sp_rows(db: MotoQuantDB) -> list[tuple[int, object]]:
    """(bike id, spec) of each SP row the import created."""
    honda = _honda_id(db)
    rows = []
    for spec in NEW_SPECS:
        row = db._conn.execute(
            """SELECT id FROM bike_models
               WHERE manufacturer_id = ? AND model_name LIKE ?
                 AND year_from = ? AND year_to = ?""",
            (honda, f"{spec.model_name}%", spec.year_from, spec.year_to),
        ).fetchone()
        if row is not None:
            rows.append((row[0], spec))
    return rows


def sync_kerb_mass(db: MotoQuantDB, rows: list[tuple[int, object]]) -> int:
    """Write each SP's published kerb mass into its headline column.

    The importer leaves ``wet_mass_kg`` empty; on other rows the reseed at
    the head of the chain fills it, but that step ran before this patch
    created the SP rows. Same update, so the database is whole after one
    pass."""
    count = 0
    for bike_id, spec in rows:
        cur = db._conn.execute(
            "UPDATE bike_models SET wet_mass_kg = ?, updated_at = CURRENT_TIMESTAMP "
            "WHERE id = ? AND (wet_mass_kg IS NULL OR wet_mass_kg != ?)",
            (spec.wet_mass_kg, bike_id, spec.wet_mass_kg),
        )
        count += cur.rowcount
    db._conn.commit()
    return count


def main(argv: list[str]) -> int:
    logging.getLogger("motoquant").setLevel(logging.ERROR)
    dry_run = "--dry-run" in argv
    db_path = os.environ.get("MOTOQUANT_DB", str(ROOT / "motoquant.db"))
    db = MotoQuantDB(db_path)
    db.initialize()
    try:
        renamed = rename_launch_bike(db, dry_run)
        print(f"2017-2026 row narrowed to 2017-2019: {renamed}")
        for spec in NEW_SPECS:
            spec.scraped_at = SCRAPED_AT
        before = db.bikes.count_models()
        summary = import_batch(db, list(NEW_SPECS), dry_run=dry_run)
        after = db.bikes.count_models()
        print(
            f"CBR250RR SP: {len(NEW_SPECS)} specs, imported {summary['imported']}, "
            f"invalid {summary['skipped_invalid']}, "
            f"held back {summary['held_back_review']}, errors {summary['errors']}; "
            f"bike models {before} -> {after}" + (" [dry run]" if dry_run else "")
        )
        if (
            summary["skipped_invalid"]
            or summary["errors"]
            or summary.get("held_back_review")
        ):
            return 1
        if not dry_run:
            rows = _sp_rows(db)
            print(f"tire fitments filled: {fill_fitments(db, [r[0] for r in rows])}")
            print(f"kerb masses written: {sync_kerb_mass(db, rows)}")
    finally:
        db.close()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
