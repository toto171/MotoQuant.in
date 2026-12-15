#!/usr/bin/env python3
"""patch_2026_12_15_remove_phantom_parts.py -- remove parts rows with no real product.

Part of the December 2026 mod audit (reports/mod_audit_2026_12.md, section
27). Five parts rows name a product its maker does not sell: an Akrapovic
slip-on for the Royal Enfield 650 twins, an Akrapovic slip-on for the Yamaha
Aerox 155, a K&N "Power Kit RC-2910" for the YZF-R1, a "ProRam" Hayabusa
intake and an S&S Stealth air cleaner for the Harley-Davidson X440. Two
searches each found none of them. Following the owner's rule for phantom
bikes (scripts/patch_2026_12_01_remove_phantoms.py), the seed sources carry
tombstones and this script deletes the rows and their price records. The
list lives in motoquant/database/seed_catalogs/phantom_parts.py.

Idempotent: a second run changes nothing. Chain position: last.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_15_remove_phantom_parts.py [--dry-run]
"""

from __future__ import annotations

import os
import sqlite3
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from motoquant.database.seed_catalogs.phantom_parts import (  # noqa: E402
    remove_phantom_parts,
)


def apply(db_path: str, dry_run: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    try:
        return remove_phantom_parts(conn, dry_run=dry_run)
    finally:
        conn.close()


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"phantom parts patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
