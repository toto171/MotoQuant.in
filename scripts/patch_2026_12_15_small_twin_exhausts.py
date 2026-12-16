#!/usr/bin/env python3
"""patch_2026_12_15_small_twin_exhausts.py -- generic exhaust phantoms out, real slip-ons for three small twins in.

Part of the December 2026 mod audit (reports/mod_audit_2026_12.md, section
41). Five generic exhaust rows name a maker that does not exist or one that
sells that kind of exhaust for none or almost none of the bikes they fit
(Asheville, MivaCorp, the 'Yosh' R-77 600 replica, Austin's 250 cc slip-on,
FMF's 300 cc full system); they are removed with the other phantom parts
(seed_catalogs/phantom_parts.py). Austin's row was the only exhaust of the
Kawasaki Ninja 300, Versys-X 300 and Hyosung GT250R, so each gets the
slip-on its maker or a dealer lists for it by name (seed_catalogs/
small_twin_exhausts.py). The class passes and the unsourced marks are
applied again for the rows this adds. The seed applies the same.

Idempotent: a second run changes nothing. Chain position: last.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_15_small_twin_exhausts.py [--dry-run]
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
from motoquant.database.seed_catalogs.small_twin_exhausts import (  # noqa: E402
    apply_small_twin_exhausts,
)
from motoquant.database.seed_catalogs.value_sources import (  # noqa: E402
    apply_unsourced_marks,
)


def apply(db_path: str, dry_run: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    try:
        removed = remove_phantom_parts(conn, dry_run=dry_run)
        twins = apply_small_twin_exhausts(conn, dry_run=dry_run)
        classes = apply_exhaust_class_gain(conn, dry_run=dry_run)
        marks = apply_unsourced_marks(conn, dry_run=dry_run)
    finally:
        conn.close()
    return {
        "removed": removed["removed"],
        "added": twins["added"],
        "rewritten": twins["changed"],
        "class_rows_changed": classes["small"]["changed"]
        + classes["large_slip_on"]["changed"],
        "marks_changed": marks["changed"],
    }


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"small twin exhausts patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
