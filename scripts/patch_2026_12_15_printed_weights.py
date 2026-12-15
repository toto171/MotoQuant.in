#!/usr/bin/env python3
"""patch_2026_12_15_printed_weights.py -- exhaust weights their makers print.

Section 32 of the December 2026 mod audit (reports/mod_audit_2026_12.md).
Six exhaust rows take the weight change their maker's page prints (stock
silencer against the product, read twice) in place of a catalogued guess or
no mass change, and carry a weight_source mark that covers the mass path
(motoquant/database/seed_catalogs/printed_weights.py). The seed applies the
same values, so the patch is not the only carrier (seed-source fold rule).

Steps: write the weight changes, refresh the unsourced marks. Idempotent: a
second run changes nothing.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_15_printed_weights.py [--dry-run]
"""

from __future__ import annotations

import os
import sqlite3
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from motoquant.database.seed_catalogs.printed_weights import (  # noqa: E402
    apply_printed_weights,
)
from motoquant.database.seed_catalogs.value_sources import (  # noqa: E402
    apply_unsourced_marks,
)


def apply(db_path: str, dry_run: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    try:
        weights = apply_printed_weights(conn, dry_run=dry_run)
        marks = apply_unsourced_marks(conn, dry_run=dry_run)
    finally:
        conn.close()
    return {
        "changed": weights["changed"],
        "missing": weights["missing"],
        "marks_changed": len(marks["changed"]),
    }


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"printed weights patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
