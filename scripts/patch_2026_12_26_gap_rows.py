#!/usr/bin/env python3
"""patch_2026_12_26_gap_rows.py -- real products for bikes left without one.

Part of the December 2026 mod audit (reports/mod_audit_2026_12.md, sections 85
to 88).

Sections 85 and 86 add the products makers list for bikes the catalog had no
row for: HealTech's quickshifter for small bikes, Soupy's lowering links by
bike, and five parts for single models (seed_catalogs/gap_rows.py).

Section 87 adds Antigravity's RE-START batteries by stock size
(battery_fit.py) and withdraws the one saving the four battery range rows gave
every bike (withdrawn_values.py). Section 88 gives the generic wheelie bars
their own lengths. The unsourced marks are applied again. The
seed carries the same rows.

Idempotent: a second run changes nothing. Chain position: last.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_26_gap_rows.py [--dry-run]
"""

from __future__ import annotations

import os
import sqlite3
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from motoquant.database.seed_catalogs.battery_fit import (  # noqa: E402
    apply_battery_fit,
)
from motoquant.database.seed_catalogs.gap_rows import (  # noqa: E402
    apply_bar_lengths,
    apply_gap_rows,
)
from motoquant.database.seed_catalogs.value_sources import (  # noqa: E402
    apply_unsourced_marks,
)
from motoquant.database.seed_catalogs.withdrawn_values import (  # noqa: E402
    apply_withdrawals,
)


def apply(db_path: str, dry_run: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    try:
        rows = apply_gap_rows(conn, dry_run=dry_run)
        batteries = apply_battery_fit(conn, dry_run=dry_run)
        return {
            "rows_added": rows["added"],
            "rows_changed": rows["changed"],
            "batteries_added": batteries["added"],
            "batteries_changed": batteries["changed"],
            "bar_lengths": apply_bar_lengths(conn, dry_run=dry_run)["changed"],
            "values_withdrawn": apply_withdrawals(conn, dry_run=dry_run)["changed"],
            "marks_changed": apply_unsourced_marks(conn, dry_run=dry_run)["changed"],
        }
    finally:
        conn.close()


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"Gap rows patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
