#!/usr/bin/env python3
"""patch_2026_12_15_exhaust_identity.py -- rename rows to the product sold.

Section 28 of the December 2026 mod audit (reports/mod_audit_2026_12.md).
The catalog's "Akrapovic Racing Full System Tiger 1200" names a product
Akrapovic does not sell; Akrapovic's product for the 2022-on Tiger 1200 is
the Slip-On Line (Titanium) S-T12SO6-HJA. The row is renamed to it
(motoquant/database/seed_catalogs/exhaust_identity.py) and carries that
product's dyno table (maker_dyno.py: 99.3 -> 99.6 kW, -1.4 kg, read twice),
in place of the twin and triple full-system class gain it had as a full
system. The seed applies the same rename, so the patch is not the only
carrier (seed-source fold rule).

Steps: rename, write the maker tables (only the new row changes), refresh
the unsourced marks. Idempotent: a second run changes nothing.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_15_exhaust_identity.py [--dry-run]
"""

from __future__ import annotations

import os
import sqlite3
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from motoquant.database.seed_catalogs.exhaust_identity import (  # noqa: E402
    apply_exhaust_identity,
)
from motoquant.database.seed_catalogs.maker_dyno import apply_maker_dyno  # noqa: E402
from motoquant.database.seed_catalogs.value_sources import (  # noqa: E402
    apply_unsourced_marks,
)


def apply(db_path: str, dry_run: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    try:
        renamed = apply_exhaust_identity(conn, dry_run=dry_run)
        tables = apply_maker_dyno(conn, dry_run=dry_run)
        marks = apply_unsourced_marks(conn, dry_run=dry_run)
    finally:
        conn.close()
    return {
        "renamed": renamed["changed"],
        "missing": renamed["missing"] + tables["missing"],
        "tables_changed": tables["changed"],
        "marks_changed": len(marks["changed"]),
    }


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"exhaust identity patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
