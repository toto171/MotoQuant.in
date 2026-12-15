#!/usr/bin/env python3
"""patch_2026_12_15_filter_types.py -- air filter rows typed as what their makers sell.

Part of the December 2026 mod audit (reports/mod_audit_2026_12.md, section
25). BMC's RACE filters are panel elements for the stock airbox, so the two
BMC race rows join the drop-in filter class (x1.015), as do Sprint's P08 for
the Panigale V4 and MWR's KTM 390 filter, both sold as replacements for the
original element. DNA's Stage 2 kit
replaces the airbox intake cover and snorkel as well as the filter, so the
DNA Stage 2 row leaves the drop-in class: it keeps x1.015 as a stand-in,
marked unsourced like the other lid kits. The values live in
motoquant/database/seed_catalogs/filter_types.py, which the seed also applies
(seed-source fold rule). After the types change, the drop-in filter gain and
the unsourced marks are rewritten.

Idempotent: a second run changes nothing. Chain position: last.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_15_filter_types.py [--dry-run]
"""

from __future__ import annotations

import os
import sqlite3
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from motoquant.database.seed_catalogs.drop_in_filters import (  # noqa: E402
    apply_drop_in_filter_gain,
)
from motoquant.database.seed_catalogs.filter_types import (  # noqa: E402
    apply_filter_types,
)
from motoquant.database.seed_catalogs.value_sources import (  # noqa: E402
    apply_unsourced_marks,
)


def apply(db_path: str, dry_run: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    try:
        types = apply_filter_types(conn, dry_run=dry_run)
        gain = apply_drop_in_filter_gain(conn, dry_run=dry_run)
        marks = apply_unsourced_marks(conn, dry_run=dry_run)
    finally:
        conn.close()
    return {
        "types_changed": types["changed"],
        "missing": types["missing"],
        "drop_in_changed": len(gain["changed"]),
        "marks_changed": len(marks["changed"]),
    }


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"filter types patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
