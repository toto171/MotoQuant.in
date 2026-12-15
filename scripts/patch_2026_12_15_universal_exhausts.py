#!/usr/bin/env python3
"""patch_2026_12_15_universal_exhausts.py -- generic exhaust rows: real universal parts, gain by power band.

Part of the December 2026 mod audit (reports/mod_audit_2026_12.md, section
39). Four generic exhaust rows gave every bike they fit the same fixed
horsepower. Austin Racing's "Racing Slip-On 300cc+" and Arrow's "Indian
400cc Street Full System" are not sold and are removed
(seed_catalogs/phantom_parts.py). FMF's PowerCore 4 and SuperTrapp's 4 in
aluminium silencer are real universal slip-ons: each row is renamed as that
part and split into one row per power band (seed_catalogs/
universal_exhausts.py, fitment key power_band), so a bike gets the measured
exhaust gain of its own class, or a bounded stand-in between the classes.
The class passes and the unsourced marks are applied again for the rows
this adds. The seed applies the same.

Idempotent: a second run changes nothing. Chain position: last.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_15_universal_exhausts.py [--dry-run]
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
from motoquant.database.seed_catalogs.universal_exhausts import (  # noqa: E402
    apply_universal_exhausts,
)
from motoquant.database.seed_catalogs.value_sources import (  # noqa: E402
    apply_unsourced_marks,
)


def apply(db_path: str, dry_run: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    try:
        removed = remove_phantom_parts(conn, dry_run=dry_run)
        universal = apply_universal_exhausts(conn, dry_run=dry_run)
        classes = apply_exhaust_class_gain(conn, dry_run=dry_run)
        marks = apply_unsourced_marks(conn, dry_run=dry_run)
    finally:
        conn.close()
    return {
        "removed": removed["removed"],
        "renamed_or_rewritten": universal["changed"],
        "added": universal["added"],
        "missing": universal["missing"],
        "class_rows_changed": classes["small"]["changed"]
        + classes["large_slip_on"]["changed"],
        "marks_changed": marks["changed"],
    }


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"universal exhausts patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
