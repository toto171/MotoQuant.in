#!/usr/bin/env python3
"""patch_2026_12_15_y15zr_rear_tyre.py -- the Y15ZR's OEM rear tyre follows its manual.

The Yamaha Y15ZR (Malaysia) catalog entry carried an 80/90-17 rear tyre.
Yamaha's T150 owner's manual (B17-F8199-30, July 2015, served by Hong Leong
Yamaha Motor as the Y15ZR manual) prints "120/70-17M/C 58P", and the spec
now says so (reports/gearing_sourcing_2026_12.md, batch 20). The reseed at
the head of the chain rewrites the bike's physics config from the spec, but
the OEM tyre fitment that the tyre pages and the tyre-swap mods read was
linked from the old size, so this patch re-picks it with the same picker
the seeder uses (``pick_oem_tire``).

A slot whose default OEM tyre already matches the config's size is left
alone, so a second run changes nothing.

Chain position: in ``RESEED_CHAIN`` after ``patch_2026_12_15_named_fitment``.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_15_y15zr_rear_tyre.py [--dry-run]
"""

from __future__ import annotations

import json
import logging
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from motoquant.database import MotoQuantDB  # noqa: E402
from motoquant.database.seed import pick_oem_tire  # noqa: E402

#: (manufacturer, model name prefix, position) of each slot to bring in line.
SLOTS = (("Yamaha", "Y15ZR (Malaysia) (", "rear"),)


def refit(
    db: MotoQuantDB,
    dry_run: bool = False,
    slots: tuple[tuple[str, str, str], ...] = SLOTS,
) -> int:
    """Re-pick each listed OEM slot whose tyre differs from the config's size.

    ``slots`` defaults to the Y15ZR's; later tyre patches pass their own.
    """
    count = 0
    for manufacturer, prefix, position in slots:
        row = db._conn.execute(
            """SELECT bm.id, bc.tire_params FROM bike_models bm
               JOIN manufacturers m ON m.id = bm.manufacturer_id
               JOIN bike_configs bc ON bc.bike_model_id = bm.id
                    AND bc.is_current = 1 AND bc.config_name = 'stock'
               WHERE m.name = ? AND bm.model_name LIKE ?""",
            (manufacturer, f"{prefix}%"),
        ).fetchone()
        if row is None:
            continue
        bike_id, size = row[0], json.loads(row[1]).get(f"{position}_size")
        current = db._conn.execute(
            """SELECT t.size_designation FROM bike_tire_fitments f
               JOIN tire_models t ON t.id = f.tire_model_id
               WHERE f.bike_model_id = ? AND f.position = ?
                 AND f.fitment_type = 'oem' AND f.is_default = 1""",
            (bike_id, position),
        ).fetchone()
        if not size or (current is not None and current[0] == size):
            continue
        tire = pick_oem_tire(db, position, size)
        if tire is None:
            continue
        if not dry_run:
            db.tires.link_bike_fitment(
                bike_model_id=bike_id,
                tire_model_id=tire["id"],
                position=position,
                fitment_type="oem",
                is_default=True,
            )
        count += 1
    return count


def main(argv: list[str]) -> int:
    logging.getLogger("motoquant").setLevel(logging.ERROR)
    dry_run = "--dry-run" in argv
    db_path = os.environ.get("MOTOQUANT_DB", str(ROOT / "motoquant.db"))
    db = MotoQuantDB(db_path)
    db.initialize()
    try:
        n = refit(db, dry_run)
        print(f"OEM tyre slots re-picked: {n}" + (" [dry run]" if dry_run else ""))
    finally:
        db.close()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
