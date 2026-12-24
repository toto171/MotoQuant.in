#!/usr/bin/env python3
"""patch_2026_12_24_catalog_labels.py -- the 990 RC R is filed as a sport bike.

``bike_models.category`` decides which category-wide parts a bike is offered.
The database called KTM's 990 RC R, a fully faired supersport, a naked; its
catalog spec already says "sport" (codebase audit of 22 December 2026, item
D10). The bike is found by maker and name, never by row id.

Of the audit's other three category differences, the Apache RTR 310 and the
GSX-S1000GT were corrected in their specs instead (a naked and a sport tourer,
as the database already said). The V-Rod Muscle keeps "muscle" in the database
and "cruiser" in its spec: the two route to the same physics class, and which
parts a muscle cruiser should be offered is a fitment question.

A row that already carries the label is left alone, so a second run changes
nothing.

Chain position: last in ``RESEED_CHAIN``.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_24_catalog_labels.py [--dry-run]
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from motoquant.database import MotoQuantDB  # noqa: E402

#: (manufacturer, model name without its years, old category, new category)
CATEGORIES: tuple[tuple[str, str, str, str], ...] = (
    ("KTM", "990 RC R", "naked", "sport"),
)


def apply(db: MotoQuantDB, dry_run: bool = False) -> list[str]:
    changed = []
    for maker, model, old, new in CATEGORIES:
        rows = db._conn.execute(
            "SELECT bm.id, bm.model_name FROM bike_models bm"
            " JOIN manufacturers m ON m.id = bm.manufacturer_id"
            " WHERE m.name = ? AND (bm.model_name = ? OR bm.model_name LIKE ? || ' (%')"
            " AND bm.category = ?",
            (maker, model, model, old),
        ).fetchall()
        for bike_id, name in rows:
            changed.append(f"{maker} {name}: {old} -> {new}")
            if not dry_run:
                db._conn.execute(
                    "UPDATE bike_models SET category = ? WHERE id = ?", (new, bike_id)
                )
    if not dry_run:
        db._conn.commit()
    return changed


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    db_path = os.environ.get("MOTOQUANT_DB", str(ROOT / "motoquant.db"))
    db = MotoQuantDB(db_path=db_path)
    db.connect()
    try:
        changed = apply(db, dry_run="--dry-run" in argv)
    finally:
        db.close()
    print(f"catalog labels patch on {db_path}:\n  {changed}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
