#!/usr/bin/env python3
"""patch_2026_12_16_small_single_exhausts.py -- real exhausts for the small singles Daytona's row left without one.

Part of the December 2026 mod audit (reports/mod_audit_2026_12.md, section
48). Section 46 narrowed Daytona's "TPS Full System SE Asia 150", a product
Daytona does not sell, to the Yamahas its GP Taper exhausts are listed for;
32 bikes were left with no exhaust row. Each bike gets the exhaust its maker
or a dealer lists for it by name, one row per real product
(seed_catalogs/small_single_exhausts.py). The class pass and the unsourced
marks are applied again for the rows this adds. The seed applies the same.

Idempotent: a second run changes nothing. Chain position: last.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_16_small_single_exhausts.py [--dry-run]
"""

from __future__ import annotations

import os
import sqlite3
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from motoquant.database.seed_catalogs.exhaust_class import (  # noqa: E402
    apply_exhaust_class_gain,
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
        singles = apply_small_single_exhausts(conn, dry_run=dry_run)
        classes = apply_exhaust_class_gain(conn, dry_run=dry_run)
        marks = apply_unsourced_marks(conn, dry_run=dry_run)
    finally:
        conn.close()
    return {
        "added": singles["added"],
        "rewritten": singles["changed"],
        "class_rows_changed": classes["small"]["changed"]
        + classes["large_slip_on"]["changed"],
        "marks_changed": marks["changed"],
    }


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"small single exhausts patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
