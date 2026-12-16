#!/usr/bin/env python3
"""patch_2026_12_16_indian_phantom_exhausts.py -- five small-bike exhausts no maker sells, out.

Part of the December 2026 mod audit (reports/mod_audit_2026_12.md, section
50). Five exhaust rows of the Indian retailer catalog
(seed_catalogs/indian_retailer_depth.py) name a product no maker sells: Red
Rooster Performance's "R15 V4" slip-on (Red Rooster lists nothing for any
R15), and the KustomHub Pulsar NS200, TFC Apache RR 310, "Daytona Sports"
Xtreme 160R and Trishul CB300R systems (no exhaust maker of those names).
They are removed with the other phantom parts (seed_catalogs/phantom_parts.py).
Every bike they fitted keeps another exhaust row. The class pass and the
unsourced marks are applied again. The seed applies the same.

Idempotent: a second run changes nothing. Chain position: last.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_16_indian_phantom_exhausts.py [--dry-run]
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
from motoquant.database.seed_catalogs.value_sources import (  # noqa: E402
    apply_unsourced_marks,
)


def apply(db_path: str, dry_run: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    try:
        removed = remove_phantom_parts(conn, dry_run=dry_run)
        classes = apply_exhaust_class_gain(conn, dry_run=dry_run)
        marks = apply_unsourced_marks(conn, dry_run=dry_run)
    finally:
        conn.close()
    return {
        "removed": removed["removed"],
        "class_rows_changed": classes["small"]["changed"]
        + classes["large_slip_on"]["changed"],
        "marks_changed": marks["changed"],
    }


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"Indian phantom exhaust patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
