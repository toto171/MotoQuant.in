#!/usr/bin/env python3
"""patch_2026_12_15_chamber_bound.py -- two-stroke chambers inside the measured gain.

Part of the December 2026 mod audit (reports/mod_audit_2026_12.md, section
23). Four expansion-chamber rows raised the smallest bike they fit by more
than the largest measured chamber gain, Cycle World's RD350 with DG chambers
(1978: power ratio 1.221 from the trap speeds, 1.209 from the times). Each
now takes the largest delta that stays inside it on that bike, with its
torque delta scaled to match; the old figures are kept in
specifications["bounded"] (seed_catalogs/chamber_bound.py). The seed applies
the same (seed-source fold rule).

Idempotent: a second run changes nothing. Chain position: last.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_15_chamber_bound.py [--dry-run]
"""

from __future__ import annotations

import os
import sqlite3
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from motoquant.database.seed_catalogs.chamber_bound import (  # noqa: E402
    apply_chamber_bound,
)


def apply(db_path: str, dry_run: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    try:
        rows = apply_chamber_bound(conn, dry_run=dry_run)
    finally:
        conn.close()
    return {"changed": len(rows["changed"]), "missing": rows["missing"]}


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"chamber bound patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
