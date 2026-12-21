#!/usr/bin/env python3
"""patch_2026_12_15_market_splits.py -- split two catalog bikes by power rating.

The 2026-12-15 market/year audit (reports/market_mismatch_2026_12.md) found
two catalog entries whose rating belonged to a later model year than the
test scored on them:

* "Bonneville T100" 2017-2026 carried the 2021 Euro 5 rating (65 PS at
  7,400 rpm); the 2017-2020 bike is rated 55 PS at 5,900 rpm, and inSella's
  2018 test bike is that one. Now 2017-2020 and 2021-2026.
* "CB650F" 2014-2018 carried 67 kW, which no Honda document prints; the
  2014-2016 bike is rated 64 kW and the 2017-2018 bike 66 kW. Otomotif's
  2015 test bike is a 64 kW one. Now 2014-2016 and 2017-2018.
* "V-Strom 1050" 2020-2026 (added 2026-12-16, reports/adventure_audit_2026_12.md):
  Suzuki changed the gearbox (1st and 6th) and the final drive (17/41 to
  17/45) for 2023, and inSella's test bike is a 2023 one. Now 2020-2022 and
  2023-2026, each on its own gearbox, the 2023 bike at Suzuki's 242 kg.
* "Speed Twin 1200" 2019-2026 (added 2026-12-21, reports/rated_power_2026_12.md
  section 11): Triumph rated the 2019-2020 bike 97 PS at 6,750 rpm, the 2021
  Euro 5 bike 100 PS at 7,250 and the 2025 bike 105 PS at 7,750; the row
  carried 100 PS at 6,750. inSella tested a 2020 and a 2023 bike. Now
  2019-2020, 2021-2024 and 2025-2026.
* "Versys 650" 2015-2024 and "V-Strom 650 (DL650)" 2012-2023 (added
  2026-12-21, reports/rated_power_2026_12.md section 12): Kawasaki rated the
  Versys 51 kW to 2020 and 49 kW from the 2021 Euro 5 bike; Suzuki rated the
  V-Strom 49 kW to 2016 and 52 kW (Europe) from 2017. Every test scored on
  either is of the earlier bike. Now 2015-2020 and 2021-2024, 2012-2016 and
  2017-2023.
* "Monster 1200" 2014-2021 (added 2026-12-21, reports/rated_power_2026_12.md
  section 13): Ducati rated the 2014-2016 base bike 135 PS (99 kW) and the
  2017 update 150 hp (110.3 kW); the row carried the 2017 figure, and
  MotoStatz's test bike is a 2017-on 1200 S. Now 2014-2016 and 2017-2021.
* "XSR700" 2018-2024 (added 2026-12-21, reports/rated_power_2026_12.md
  section 14): Yamaha rated the 2018-2020 bike 55.0 kW at 9,000 rpm and the
  2021 Euro 5 bike 54.0 kW at 8,750; the row carried the earlier figure (as
  PS-as-hp), and MotoStatz's test bike is a 2022. Now 2018-2020 and 2021-2024.

This patch:

1. narrows each existing database row to its first generation (renaming
   "Bonneville T100 (2017-2026)" to "(2017-2020)" and "CB650F (2014-2018)"
   to "(2014-2016)"), keeping its id so links to the bike's page keep
   working;
2. imports the later generation of each through the validator-gated
   importer (``import_batch``) and links its OEM tyre fitments with the
   picker ``patch_2026_12_01_new_models`` uses.

Chain position: FIRST in ``RESEED_CHAIN``, before
``reseed_configs_from_specs``. The reseed matches a row to the spec with the
widest year overlap, and the old 2017-2026 T100 row overlaps the 2021-2026
spec more than the 2017-2020 one, so the rows must be narrowed before the
reseed runs. Running first also gives the two new rows the reseed and every
later patch, like any other catalog bike.

Idempotent: a rename only touches a row that still carries the old name,
``import_batch`` reuses a row with the same name and years, and a fitment
is linked only for an empty (bike, position) slot.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_15_market_splits.py [--dry-run]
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
    DUCATI_MONSTER_1200_2017,
    KAWASAKI_VERSYS_650_2021,
    SUZUKI_VSTROM_650_2017,
    SUZUKI_VSTROM_1050_2023,
    TRIUMPH_SPEED_TWIN_1200_2021,
    TRIUMPH_SPEED_TWIN_1200_2025,
)
from motoquant.scraper.known_bikes_extended import (  # noqa: E402
    HONDA_CB650F_2017,
    TRIUMPH_BONNEVILLE_T100_2021,
    YAMAHA_XSR700_2021,
)

#: (manufacturer, old row name, new row name, new year_to)
RENAMES = (
    ("Triumph", "Bonneville T100 (2017-2026)", "Bonneville T100 (2017-2020)", 2020),
    ("Honda", "CB650F (2014-2018)", "CB650F (2014-2016)", 2016),
    ("Suzuki", "V-Strom 1050 (2020-2026)", "V-Strom 1050 (2020-2022)", 2022),
    ("Triumph", "Speed Twin 1200 (2019-2026)", "Speed Twin 1200 (2019-2020)", 2020),
    ("Kawasaki", "Versys 650 (2015-2024)", "Versys 650 (2015-2020)", 2020),
    (
        "Suzuki",
        "V-Strom 650 (DL650) (2012-2023)",
        "V-Strom 650 (DL650) (2012-2016)",
        2016,
    ),
    ("Ducati", "Monster 1200 (2014-2021)", "Monster 1200 (2014-2016)", 2016),
    ("Yamaha", "XSR700 (2018-2024)", "XSR700 (2018-2020)", 2020),
)

NEW_SPECS = (
    TRIUMPH_BONNEVILLE_T100_2021,
    HONDA_CB650F_2017,
    SUZUKI_VSTROM_1050_2023,
    TRIUMPH_SPEED_TWIN_1200_2021,
    TRIUMPH_SPEED_TWIN_1200_2025,
    KAWASAKI_VERSYS_650_2021,
    SUZUKI_VSTROM_650_2017,
    DUCATI_MONSTER_1200_2017,
    YAMAHA_XSR700_2021,
)

#: The importer writes "Scraped at <spec.scraped_at>" into each provenance
#: row; a fixed date keeps a re-run from adding fresh copies.
SCRAPED_AT = "2026-12-15T00:00:00"


def _maker_id(db: MotoQuantDB, name: str) -> int | None:
    row = db._conn.execute(
        "SELECT id FROM manufacturers WHERE name = ?", (name,)
    ).fetchone()
    return None if row is None else row[0]


def narrow_rows(db: MotoQuantDB, dry_run: bool) -> int:
    """Narrow each old row to the first generation it now holds."""
    count = 0
    for maker, old, new, year_to in RENAMES:
        mid = _maker_id(db, maker)
        if mid is None:
            continue
        row = db._conn.execute(
            "SELECT id FROM bike_models WHERE manufacturer_id = ? AND model_name = ?",
            (mid, old),
        ).fetchone()
        if row is None:
            continue
        count += 1
        if not dry_run:
            db._conn.execute(
                "UPDATE bike_models SET model_name = ?, year_to = ?, "
                "updated_at = CURRENT_TIMESTAMP WHERE id = ?",
                (new, year_to, row[0]),
            )
    if not dry_run:
        db._conn.commit()
    return count


def new_rows(db: MotoQuantDB) -> list[tuple[int, object]]:
    """(bike id, spec) of each row the import created."""
    rows = []
    for spec in NEW_SPECS:
        mid = _maker_id(db, spec.manufacturer)
        if mid is None:
            continue
        row = db._conn.execute(
            """SELECT id FROM bike_models
               WHERE manufacturer_id = ? AND model_name LIKE ?
                 AND year_from = ? AND year_to = ?""",
            (mid, f"{spec.model_name}%", spec.year_from, spec.year_to),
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
        narrowed = narrow_rows(db, dry_run)
        print(f"rows narrowed to their first generation: {narrowed}")
        for spec in NEW_SPECS:
            spec.scraped_at = SCRAPED_AT
        before = db.bikes.count_models()
        summary = import_batch(db, list(NEW_SPECS), dry_run=dry_run)
        after = db.bikes.count_models()
        print(
            f"later generations: {len(NEW_SPECS)} specs, imported {summary['imported']}, "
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
            rows = new_rows(db)
            print(f"tire fitments filled: {fill_fitments(db, [r[0] for r in rows])}")
    finally:
        db.close()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
