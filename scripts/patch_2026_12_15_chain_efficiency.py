#!/usr/bin/env python3
"""patch_2026_12_15_chain_efficiency.py -- chains lose their efficiency gain.

Part of the December 2026 mod audit (reports/mod_audit_2026_12.md, section
12). 21 aftermarket chains multiplied the drivetrain's chain efficiency by
1.01 to 1.03, a gain over the OEM sealed chain of the same pitch that no
measured test supports (x1.03 on 0.97 is a lossless chain). The multiplier
is taken out of each row's parameters and kept in
``specifications["withdrawn"]``, so
``withdrawn_values.restore_withdrawn(conn, ["chain_efficiency"])`` puts it
back exactly. The rows keep their link counts. The unsourced marks are then
written again, since the chains no longer write an estimate. See
motoquant/database/seed_catalogs/withdrawn_values.py, which the seed also
applies (seed-source fold rule).

Idempotent: a second run changes nothing. Chain position: last.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_15_chain_efficiency.py [--dry-run]
"""

from __future__ import annotations

import os
import sqlite3
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from motoquant.database.seed_catalogs.value_sources import (  # noqa: E402
    apply_unsourced_marks,
)
from motoquant.database.seed_catalogs.withdrawn_values import (  # noqa: E402
    apply_withdrawals,
)

RULES = ("chain_efficiency",)


def apply(db_path: str, dry_run: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    try:
        withdrawn = apply_withdrawals(conn, RULES, dry_run=dry_run)
        marks = apply_unsourced_marks(conn, dry_run=dry_run)
    finally:
        conn.close()
    return {
        "withdrawn": len(withdrawn["changed"]),
        "already_withdrawn": len(withdrawn["unchanged"]),
        "missing": withdrawn["missing"],
        "marks_changed": len(marks["changed"]),
    }


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"chain-efficiency patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
