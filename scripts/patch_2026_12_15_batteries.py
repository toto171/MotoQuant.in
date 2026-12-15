#!/usr/bin/env python3
"""patch_2026_12_15_batteries.py -- three battery rows fixed from published data.

Part of the December 2026 mod audit (reports/mod_audit_2026_12.md, section
12). A battery cannot take off more weight than the battery it replaces
weighs:

* the Antigravity RE-START "BMW M1000RR" row (-2.2 kg) fits only the M 1000
  RR entries it is named for; their own lithium-ion battery weighs 1,288 g;
* the Yuasa YTZ10S row is named and typed as the 3.2 kg AGM battery it is
  (-1.85 kg; Yuasa's GSX-R1000 batteries weigh 3.2-4.2 kg);
* the Motobatt MBTX20UHD (-2.0 kg on every bike from 300 cc) fits the
  catalog bikes Yuasa lists with the 20 Ah batteries it replaces, which
  weigh about what it does.

Fitment and type go through seed_catalogs/battery_rows.py; the three weight
savings are withdrawn (seed_catalogs/withdrawn_values.py, rule
``battery_saving``; ``restore_withdrawn`` puts them back), then the unsourced
marks are written again. The seed applies the same (seed-source fold rule).

Idempotent: a second run changes nothing. Chain position: last.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_15_batteries.py [--dry-run]
"""

from __future__ import annotations

import os
import sqlite3
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from motoquant.database.seed_catalogs.battery_rows import (  # noqa: E402
    apply_battery_rows,
)
from motoquant.database.seed_catalogs.value_sources import (  # noqa: E402
    apply_unsourced_marks,
)
from motoquant.database.seed_catalogs.withdrawn_values import (  # noqa: E402
    apply_withdrawals,
)

RULES = ("battery_saving",)


def apply(db_path: str, dry_run: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    try:
        rows = apply_battery_rows(conn, dry_run=dry_run)
        withdrawn = apply_withdrawals(conn, RULES, dry_run=dry_run)
        marks = apply_unsourced_marks(conn, dry_run=dry_run)
    finally:
        conn.close()
    return {
        "rows_changed": len(rows["changed"]),
        "withdrawn": len(withdrawn["changed"]),
        "missing": sorted(set(rows["missing"]) | set(withdrawn["missing"])),
        "marks_changed": len(marks["changed"]),
    }


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"battery patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
