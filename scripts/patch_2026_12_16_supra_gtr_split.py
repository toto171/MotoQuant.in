#!/usr/bin/env python3
"""patch_2026_12_16_supra_gtr_split.py -- the Supra GTR 150 split by rating.

Astra Honda launched the Supra GTR 150 on 24 May 2016 rated 11.6 kW at
9,000 rpm and 13.5 Nm at 6,500 rpm, and rated the September 2019 refresh
12.0 kW and 14.2 Nm. The catalog had one entry, 2018-2024, carrying
neither rating (15.8 hp, 13.8 Nm), so Otomotif's June 2016 test could only
score it through a same-platform fallback. The spec is now two entries,
2016-2018 and 2019-2024, each at its own rating
(motoquant/scraper/known_bikes.py, reports/supra_gtr_split_2026_12_16.md).

This patch:

1. renames the old row in place, "Supra GTR 150 (Indonesia) (2018-2024)" to
   "Supra GTR 150 (Indonesia) (2019-2024)", first year 2019, with the same id
   so links to the bike's page keep working, and rewrites the name where a
   parts row lists it (Daytona's GP Taper row, mod audit section 46;
   seed_catalogs/maker_lines_daytona.py carries the new name for later runs);
2. imports the 2016-2018 entry through the validator-gated importer
   (``import_batch``) and links its OEM tyre fitments with the picker
   ``patch_2026_12_01_new_models`` uses.

Chain position: in ``RESEED_CHAIN`` after ``patch_2026_12_16_r15_v3_band``,
before ``reseed_configs_from_specs``. The reseed matches a row to the spec
with the widest year overlap, so the old row must carry its new years first;
running before it also gives the new row the reseed and every later patch.

Idempotent: the rename only touches a row that still carries the old name,
``import_batch`` reuses a row with the same name and years, and a fitment is
linked only for an empty (bike, position) slot.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_16_supra_gtr_split.py [--dry-run]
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
from motoquant.scraper.known_bikes import HONDA_SUPRA_GTR150_2016  # noqa: E402

#: (manufacturer, model code, old row name, new row name, new year_from)
RENAMES = (
    (
        "Honda",
        "SupraGTR150",
        "Supra GTR 150 (Indonesia) (2018-2024)",
        "Supra GTR 150 (Indonesia) (2019-2024)",
        2019,
    ),
)

NEW_SPECS = (HONDA_SUPRA_GTR150_2016,)

#: parts columns that can name a catalog row in text
_PART_TEXT_COLUMNS = (
    "fitment_rules",
    "compatible_bikes",
    "fitment_notes",
    "specifications",
)

#: The importer writes "Scraped at <spec.scraped_at>" into each provenance
#: row; a fixed date keeps a re-run from adding fresh copies.
SCRAPED_AT = "2026-12-16T00:00:00"


def rename_rows(conn, dry_run: bool) -> int:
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
        count += 1
        if not dry_run:
            conn.execute(
                "UPDATE bike_models SET model_name = ?, year_from = ?, "
                "updated_at = CURRENT_TIMESTAMP WHERE id = ?",
                (new, year_from, row[0]),
            )
        print(f"  renamed bike {row[0]} {old!r} -> {new!r}, from {year_from}")
    return count


def rename_in_parts(conn, dry_run: bool) -> int:
    """Replace the old row names where parts rows list them; returns rows changed."""
    changed = 0
    for _maker, _code, old, new, _year in RENAMES:
        for col in _PART_TEXT_COLUMNS:
            rows = conn.execute(
                f"SELECT id, {col} FROM parts WHERE instr({col}, ?) > 0",  # noqa: S608
                (old,),
            ).fetchall()
            for pid, text in rows:
                if not dry_run:
                    conn.execute(
                        f"UPDATE parts SET {col} = ? WHERE id = ?",  # noqa: S608
                        (text.replace(old, new), pid),
                    )
                print(f"  part {pid} {col}: {old!r} -> {new!r}")
                changed += 1
    return changed


def new_rows(db: MotoQuantDB) -> list[int]:
    """Ids of the rows the import created."""
    ids = []
    for spec in NEW_SPECS:
        row = db._conn.execute(
            """SELECT bm.id FROM bike_models bm JOIN manufacturers m
                 ON m.id = bm.manufacturer_id
               WHERE m.name = ? AND bm.model_name LIKE ?
                 AND bm.year_from = ? AND bm.year_to = ?""",
            (
                spec.manufacturer,
                f"{spec.model_name}%",
                spec.year_from,
                spec.year_to,
            ),
        ).fetchone()
        if row is not None:
            ids.append(row[0])
    return ids


def main(argv: list[str]) -> int:
    logging.getLogger("motoquant").setLevel(logging.ERROR)
    dry_run = "--dry-run" in argv
    db_path = os.environ.get("MOTOQUANT_DB", str(ROOT / "motoquant.db"))
    print(
        f"patch_2026_12_16_supra_gtr_split on {db_path}"
        + (" (dry run)" if dry_run else "")
    )
    db = MotoQuantDB(db_path)
    db.initialize()
    try:
        renamed = rename_rows(db._conn, dry_run)
        parts = rename_in_parts(db._conn, dry_run)
        if not dry_run:
            db._conn.commit()
        print(f"rows renamed: {renamed}, part fields renamed: {parts}")
        for spec in NEW_SPECS:
            spec.scraped_at = SCRAPED_AT
        before = db.bikes.count_models()
        summary = import_batch(db, list(NEW_SPECS), dry_run=dry_run)
        after = db.bikes.count_models()
        print(
            f"2016-2018 entry: {len(NEW_SPECS)} spec, imported {summary['imported']}, "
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
            print(f"tire fitments filled: {fill_fitments(db, new_rows(db))}")
    finally:
        db.close()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
