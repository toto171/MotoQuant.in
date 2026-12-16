#!/usr/bin/env python3
"""patch_2026_12_16_red_baron_phantom.py -- Red Baron's shorty slip-on out, real slip-ons for the three bikes it was the only exhaust of.

Part of the December 2026 mod audit (reports/mod_audit_2026_12.md, section
49). Red Baron's "Shorty Slip-On Indian 150-250" fitted every 150-250 cc
four-stroke of seven makers (61 bikes); no maker called Red Baron sells a
motorcycle exhaust, so the row is removed with the other phantom parts
(seed_catalogs/phantom_parts.py). It was the only exhaust of the YZF-R25,
MT-25 and Aerox 155, which get the slip-on their maker lists for them
(seed_catalogs/small_single_exhausts.py). The class pass and the unsourced
marks are applied again. The seed applies the same.

Idempotent: a second run changes nothing. Chain position: last.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_16_red_baron_phantom.py [--dry-run]
"""

from __future__ import annotations

import os
import sqlite3
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from motoquant.database.seed_catalogs.exhaust_class import (  # noqa: E402
    apply_exhaust_class_gain,
)
from motoquant.database.seed_catalogs.phantom_parts import (  # noqa: E402
    remove_phantom_parts,
)
from motoquant.database.seed_catalogs.small_single_exhausts import (  # noqa: E402
    apply_small_single_exhausts,
)
from motoquant.database.seed_catalogs.value_sources import (  # noqa: E402
    apply_unsourced_marks,
)


def apply(db_path: str, dry_run: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    try:
        removed = remove_phantom_parts(conn, dry_run=dry_run)
        singles = apply_small_single_exhausts(conn, dry_run=dry_run)
        classes = apply_exhaust_class_gain(conn, dry_run=dry_run)
        marks = apply_unsourced_marks(conn, dry_run=dry_run)
    finally:
        conn.close()
    return {
        "removed": removed["removed"],
        "added": singles["added"],
        "rewritten": singles["changed"],
        "class_rows_changed": classes["small"]["changed"]
        + classes["large_slip_on"]["changed"],
        "marks_changed": marks["changed"],
    }


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"Red Baron phantom patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
