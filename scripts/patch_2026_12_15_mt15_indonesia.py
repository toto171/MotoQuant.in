#!/usr/bin/env python3
"""patch_2026_12_15_mt15_indonesia.py -- add the Indonesian/Malaysian Yamaha MT-15.

The catalog carried two MT-15 entries, both Indian: the 2019-2020 "MT-15 V1"
and the 2021-2024 "MT-15 V2" (18.1 hp at 10,000 rpm, 141 kg kerb). The two
Indonesian tests of the bike (Otomotif 2021, OtoRider 2019) were scored on
them. The bike sold in Indonesia and Malaysia is rated 14.2 kW (19.0 hp) and
weighs 133 kg; it is now its own entry, "MT-15 (Indonesia)" 2019-2024
(``motoquant/scraper/known_bikes.py``,
reports/entry_150_200_diagnosis_2026_12.md), and the two tests bind it.

This patch imports that entry through the validator-gated importer
(``import_batch``), links its OEM tyre fitments with the picker
``patch_2026_12_01_new_models`` uses, and writes its published kerb mass into
the headline column the reseed would fill.

Idempotent: ``import_batch`` reuses a row with the same name and years, and a
fitment is linked only for an empty (bike, position) slot.

Chain position: last in ``RESEED_CHAIN``.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_15_mt15_indonesia.py [--dry-run]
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
from patch_2026_12_15_cbr250rr_split import sync_kerb_mass  # noqa: E402

from motoquant.database import MotoQuantDB  # noqa: E402
from motoquant.scraper.importer import import_batch  # noqa: E402
from motoquant.scraper.known_bikes import YAMAHA_MT15_INDONESIA_2019  # noqa: E402

NEW_SPECS = (YAMAHA_MT15_INDONESIA_2019,)

#: The importer writes "Scraped at <spec.scraped_at>" into each provenance
#: row; a fixed date keeps a re-run from adding fresh copies.
SCRAPED_AT = "2026-12-15T00:00:00"


def _new_rows(db: MotoQuantDB) -> list[tuple[int, object]]:
    """(bike id, spec) of each row the import created."""
    yamaha = db._conn.execute(
        "SELECT id FROM manufacturers WHERE name = 'Yamaha'"
    ).fetchone()
    if yamaha is None:
        return []
    rows = []
    for spec in NEW_SPECS:
        row = db._conn.execute(
            """SELECT id FROM bike_models
               WHERE manufacturer_id = ? AND model_name LIKE ?
                 AND year_from = ? AND year_to = ?""",
            (yamaha[0], f"{spec.model_name}%", spec.year_from, spec.year_to),
        ).fetchone()
        if row is not None:
            rows.append((row[0], spec))
    return rows


def main(argv: list[str]) -> int:
    logging.getLogger("motoquant").setLevel(logging.ERROR)
    dry_run = "--dry-run" in argv
    db_path = os.environ.get("MOTOQUANT_DB", str(ROOT / "motoquant.db"))
    db = MotoQuantDB(db_path)
    db.initialize()
    try:
        for spec in NEW_SPECS:
            spec.scraped_at = SCRAPED_AT
        before = db.bikes.count_models()
        summary = import_batch(db, list(NEW_SPECS), dry_run=dry_run)
        after = db.bikes.count_models()
        print(
            f"MT-15 (Indonesia): {len(NEW_SPECS)} spec, imported {summary['imported']}, "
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
            rows = _new_rows(db)
            print(f"tire fitments filled: {fill_fitments(db, [r[0] for r in rows])}")
            print(f"kerb masses written: {sync_kerb_mass(db, rows)}")
    finally:
        db.close()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
