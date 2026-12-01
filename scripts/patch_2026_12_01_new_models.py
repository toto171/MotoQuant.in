#!/usr/bin/env python3
"""patch_2026_12_01_new_models.py -- add the December 2026 model expansion.

Imports the nine 2025-2026 bikes in
``motoquant/scraper/known_bikes_2026_dec.py`` (``DEC2026_EXPANSION_BIKES``)
into the catalog database through the normal validator-gated importer
(``import_batch``), then links OEM tire fitments for those nine bikes only.
(``seed_bike_tire_fitments`` would also fill six older bikes whose empty
fitment slot was left empty on purpose by the fitment-integrity patch.)
Finally it re-picks the OEM front tyre of the Hayabusa 25th Anniversary,
whose front size the data audit corrected from 18 to 17 inches.

Idempotent: ``import_batch`` upserts on (manufacturer, model, years), so a
second run writes the same rows and adds nothing; a fitment is linked only
for a (bike, position) slot with no OEM fitment yet.

Chain position: in ``RESEED_CHAIN`` after
``patch_2026_11_10_remove_accounts`` and before
``patch_2026_12_01_remove_phantoms``. The reseed at the head of the chain
refreshes the configs of bikes already in the database; this patch is the
step that inserts the new ones.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_01_new_models.py [--dry-run]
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
from motoquant.database.seed import _has_oem_fitment, pick_oem_tire  # noqa: E402
from motoquant.scraper.importer import import_batch  # noqa: E402
from motoquant.scraper.known_bikes_2026_dec import (  # noqa: E402
    DEC2026_EXPANSION_BIKES,
)


def _new_bike_ids(db: MotoQuantDB) -> list[int]:
    ids = []
    for spec in DEC2026_EXPANSION_BIKES:
        row = db._conn.execute(
            """SELECT bm.id FROM bike_models bm
               JOIN manufacturers m ON m.id = bm.manufacturer_id
               WHERE m.name = ? AND bm.model_name = ?""",
            (spec.manufacturer, spec.model_name),
        ).fetchone()
        if row is not None:
            ids.append(row[0])
    return ids


def fill_fitments(db: MotoQuantDB, bike_ids: list[int]) -> int:
    """Link an OEM tire to each empty (bike, position) slot of ``bike_ids``,
    with the same picker ``seed_bike_tire_fitments`` uses."""
    count = 0
    for bike_id in bike_ids:
        row = db._conn.execute(
            """SELECT tire_params FROM bike_configs
               WHERE bike_model_id = ? AND is_current = 1 AND config_name = 'stock'""",
            (bike_id,),
        ).fetchone()
        if row is None or not row[0]:
            continue
        tp = json.loads(row[0])
        for position in ("rear", "front"):
            size = tp.get(f"{position}_size")
            if not size or _has_oem_fitment(db, bike_id, position):
                continue
            tire = pick_oem_tire(db, position, size)
            if tire:
                db.tires.link_bike_fitment(
                    bike_model_id=bike_id,
                    tire_model_id=tire["id"],
                    position=position,
                    fitment_type="oem",
                    is_default=True,
                )
                count += 1
    return count


#: The importer writes "Scraped at <spec.scraped_at>" into each provenance
#: row, and a spec built at import time stamps the current time, so a re-run
#: would add a fresh copy of every row. A fixed date keeps the patch
#: idempotent (add_provenance skips identical rows).
SCRAPED_AT = "2026-12-01T00:00:00"


def refit_stale_fronts(db: MotoQuantDB) -> int:
    """Re-pick the OEM front tyre where the data audit changed the front size.

    The Hayabusa 25th Anniversary spec had a 120/70ZR18 front (corrected to
    the Gen3's 120/70ZR17), so its OEM front fitment was an 18-inch GP-110.
    A slot whose default OEM tyre no longer matches the config's front size
    is re-picked (link_bike_fitment supersedes the old default); a matching
    slot is left alone, so a second run changes nothing.
    """
    count = 0
    for manufacturer, model_name in (("Suzuki", "Hayabusa 25th Anniversary (2024)"),):
        row = db._conn.execute(
            """SELECT bm.id, bc.tire_params FROM bike_models bm
               JOIN manufacturers m ON m.id = bm.manufacturer_id
               JOIN bike_configs bc ON bc.bike_model_id = bm.id
                    AND bc.is_current = 1 AND bc.config_name = 'stock'
               WHERE m.name = ? AND bm.model_name = ?""",
            (manufacturer, model_name),
        ).fetchone()
        if row is None:
            continue
        bike_id, size = row[0], json.loads(row[1]).get("front_size")
        current = db._conn.execute(
            """SELECT t.size_designation FROM bike_tire_fitments f
               JOIN tire_models t ON t.id = f.tire_model_id
               WHERE f.bike_model_id = ? AND f.position = 'front'
                 AND f.fitment_type = 'oem' AND f.is_default = 1""",
            (bike_id,),
        ).fetchone()
        if not size or (current is not None and current[0] == size):
            continue
        tire = pick_oem_tire(db, "front", size)
        if tire:
            db.tires.link_bike_fitment(
                bike_model_id=bike_id,
                tire_model_id=tire["id"],
                position="front",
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
        for spec in DEC2026_EXPANSION_BIKES:
            spec.scraped_at = SCRAPED_AT
        before = db.bikes.count_models()
        summary = import_batch(db, DEC2026_EXPANSION_BIKES, dry_run=dry_run)
        after = db.bikes.count_models()
        print(
            f"new models: {len(DEC2026_EXPANSION_BIKES)} specs, "
            f"imported {summary['imported']}, invalid {summary['skipped_invalid']}, "
            f"held back {summary['held_back_review']}, "
            f"errors {summary['errors']}; bike models {before} -> {after}"
            + (" [dry run]" if dry_run else "")
        )
        if (
            summary["skipped_invalid"]
            or summary["errors"]
            or summary.get("held_back_review")
        ):
            return 1
        if not dry_run:
            n = fill_fitments(db, _new_bike_ids(db))
            print(f"tire fitments filled: {n}")
            print(f"stale front fitments re-picked: {refit_stale_fronts(db)}")
    finally:
        db.close()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
