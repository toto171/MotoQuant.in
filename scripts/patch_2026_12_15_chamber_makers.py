#!/usr/bin/env python3
"""patch_2026_12_15_chamber_makers.py -- chamber rows name the maker who sells them.

Part of the December 2026 mod audit (reports/mod_audit_2026_12.md, section
34). Six two-stroke expansion-chamber rows named a maker that sells no
chamber for the bike. Each becomes the chamber a maker or dealer page lists
for it (seed_catalogs/chamber_makers.py), fitting only the catalog bikes the
page names and keeping the figures it shipped with. The Yezdi row, for which
no chamber was found, is removed (seed_catalogs/phantom_parts.py), and the
chamber cap list, which no longer names the two re-fitted rows, is applied
again (seed_catalogs/chamber_bound.py). The seed applies the same.

Idempotent: a second run changes nothing. Chain position: last.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_15_chamber_makers.py [--dry-run]
"""

from __future__ import annotations

import os
import sqlite3
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from motoquant.database.seed_catalogs.chamber_bound import (  # noqa: E402
    apply_chamber_bound,
)
from motoquant.database.seed_catalogs.chamber_makers import (  # noqa: E402
    apply_chamber_makers,
)
from motoquant.database.seed_catalogs.phantom_parts import (  # noqa: E402
    remove_phantom_parts,
)


def apply(db_path: str, dry_run: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    try:
        makers = apply_chamber_makers(conn, dry_run=dry_run)
        removed = remove_phantom_parts(conn, dry_run=dry_run)
        bound = apply_chamber_bound(conn, dry_run=dry_run)
    finally:
        conn.close()
    return {
        "renamed": makers["changed"],
        "missing": makers["missing"],
        "removed": removed["removed"],
        "capped": bound["changed"],
    }


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"chamber makers patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
