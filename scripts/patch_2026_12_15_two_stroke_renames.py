#!/usr/bin/env python3
"""patch_2026_12_15_two_stroke_renames.py -- two-stroke rows name what the maker sells.

Part of the December 2026 mod audit (reports/mod_audit_2026_12.md, section
35). Five two-stroke rows (three Zeeltronic power-valve controllers, the Vape
RD ignition and the Boyesen RD reeds) named a product their maker does not
sell under that name, while the maker sells a product of the same kind for
the bike. Each becomes that product (seed_catalogs/two_stroke_renames.py),
fitting only the catalog bikes its page names and keeping the factors it
shipped with. Section 36 adds two universal carburettor rows named for the
part they are, and removes two carburettor rows no bike could take
(seed_catalogs/phantom_parts.py). The seed applies the same.

Idempotent: a second run changes nothing. Chain position: last.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_15_two_stroke_renames.py [--dry-run]
"""

from __future__ import annotations

import os
import sqlite3
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from motoquant.database.seed_catalogs.phantom_parts import (  # noqa: E402
    remove_phantom_parts,
)
from motoquant.database.seed_catalogs.two_stroke_renames import (  # noqa: E402
    apply_two_stroke_renames,
)


def apply(db_path: str, dry_run: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    try:
        renames = apply_two_stroke_renames(conn, dry_run=dry_run)
        removed = remove_phantom_parts(conn, dry_run=dry_run)
    finally:
        conn.close()
    return {
        "renamed": renames["changed"],
        "missing": renames["missing"],
        "removed": removed["removed"],
    }


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"two-stroke renames patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
