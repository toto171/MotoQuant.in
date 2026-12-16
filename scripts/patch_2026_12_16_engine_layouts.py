#!/usr/bin/env python3
"""patch_2026_12_16_engine_layouts.py -- bike-named parts follow their bike's layout.

The layout audit (reports/engine_layouts_2026_12.md) corrected the cylinder
layout of 14 catalog rows from maker documents, among them the Suzuki
V-Strom 650 and both V-Strom 1050 rows, which are 90-degree V-twins the
importer stamped I2. Two parts named for those bikes matched them through
that wrong layout: Arrow's V-Strom 650 slip-on and Akrapovic's V-Strom 1050
slip-on. Their rules now name the V-twin, so each keeps fitting the bike it
is sold for. The seed catalog (``seed_catalogs/adv_cruiser_exhausts.py``)
says the same for a fresh database.

A rule that already reads ``["V2"]`` is left alone, so a second run changes
nothing.

Chain position: last in ``RESEED_CHAIN``, after the reseed has written the
corrected layouts to ``bike_models``.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_16_engine_layouts.py [--dry-run]
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from motoquant.database import MotoQuantDB  # noqa: E402

#: part number -> the engine layouts its rule should name
LAYOUTS: dict[str, list[str]] = {
    "AR-VS650-SLIP": ["V2"],
    "AK-VS1050-SLIP-TI": ["V2"],
}


def apply(db: MotoQuantDB, dry_run: bool = False) -> dict[str, list[str]]:
    changed, missing = [], []
    for part_number, layouts in LAYOUTS.items():
        row = db._conn.execute(
            "SELECT id, fitment_rules FROM parts WHERE part_number = ?",
            (part_number,),
        ).fetchone()
        if row is None:
            missing.append(part_number)
            continue
        rules = json.loads(row[1]) if row[1] else {}
        match = rules.setdefault("match", {})
        if match.get("engine_configs") == layouts:
            continue
        match["engine_configs"] = layouts
        changed.append(part_number)
        if not dry_run:
            db._conn.execute(
                "UPDATE parts SET fitment_rules = ? WHERE id = ?",
                (json.dumps(rules), row[0]),
            )
    if not dry_run:
        db._conn.commit()
    return {"changed": changed, "missing": missing}


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    dry_run = "--dry-run" in argv
    db_path = os.environ.get("MOTOQUANT_DB", str(ROOT / "motoquant.db"))
    db = MotoQuantDB(db_path=db_path)
    db.connect()
    try:
        result = apply(db, dry_run=dry_run)
    finally:
        db.close()
    print(f"engine layouts patch on {db_path}:\n  {result}")
    return 1 if result["missing"] else 0


if __name__ == "__main__":
    sys.exit(main())
