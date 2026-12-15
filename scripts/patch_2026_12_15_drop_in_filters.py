#!/usr/bin/env python3
"""patch_2026_12_15_drop_in_filters.py -- drop-in air filters carry a measured gain.

Part 3 of the December 2026 mod audit (reports/mod_audit_2026_12.md). The 19
replacement air filter elements (the ones that go in the stock airbox) carried
a fixed +0.5 to +3.8 hp, up to +16 % on a small single. Each now carries the
median over six bikes of published back-to-back dyno tests that change only
the filter element (+1.5 %, range -0.4 to +4.7 %), as a whole-curve factor.
Each test was read twice, the second time by a reader with only the url
(scripts/mod_evidence_2026_12.json, "drop_in_filters"). A mass change a row
carries is kept. The values live in
motoquant/database/seed_catalogs/drop_in_filters.py, which the seed also
applies (seed-source fold rule).

Idempotent: a second run changes nothing. Chain position: last.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_15_drop_in_filters.py [--dry-run]
"""

from __future__ import annotations

import os
import sqlite3
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from motoquant.database.seed_catalogs.drop_in_filters import (  # noqa: E402
    DROP_IN_FILTER_GAIN,
    apply_drop_in_filter_gain,
)


def apply(db_path: str, dry_run: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    try:
        res = apply_drop_in_filter_gain(conn, dry_run=dry_run)
    finally:
        conn.close()
    return {
        "changed": len(res["changed"]),
        "unchanged": len(res["unchanged"]),
        "gain": DROP_IN_FILTER_GAIN,
    }


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"drop-in filter patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
