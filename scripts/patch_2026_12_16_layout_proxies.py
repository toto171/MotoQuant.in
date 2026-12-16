#!/usr/bin/env python3
"""patch_2026_12_16_layout_proxies.py -- fits that must not hang on a wrong engine layout.

Part of the December 2026 mod audit (reports/mod_audit_2026_12.md, section
47). Thirteen catalog bikes carry the wrong engine layout (the RC30 and
RG500 as inline fours, three 250 cc two-stroke V-twins and eight BMW boxers
as parallel twins). Many family rules use the layout as a stand-in for a
kind of bike, so correcting it would drop parts the makers list for these
bikes. Each moved fit was read against the maker's listings; the rows whose
maker lists the bike now name it in ``also_models``, and five rows named for
one bike stop naming a layout (seed_catalogs/layout_proxies.py). No fit
changes while the layouts stand as stored. The seed applies the same.

Idempotent: a second run changes nothing. Chain position: last.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_16_layout_proxies.py [--dry-run]
"""

from __future__ import annotations

import os
import sqlite3
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from motoquant.database.seed_catalogs.layout_proxies import (  # noqa: E402
    apply_layout_proxies,
)


def apply(db_path: str, dry_run: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    try:
        return apply_layout_proxies(conn, dry_run=dry_run)
    finally:
        conn.close()


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"layout proxies patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
