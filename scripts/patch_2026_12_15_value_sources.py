#!/usr/bin/env python3
"""patch_2026_12_15_value_sources.py -- every part value says whether it is sourced.

Part of the December 2026 mod audit (reports/mod_audit_2026_12.md). Two
changes to the parts table:

1. The Daytona full system for the Hero Xtreme 160R fitted no bike: its family
   rule asked for a 428 chain, and the catalog's Xtreme 160R runs a 520. An
   exhaust does not depend on the chain, so the chain-pitch key goes. The
   system then fits its bike (15.2 hp) and joins the small-bike exhaust class
   (+5.3 %, seed_catalogs/exhaust_class.py), which this patch applies again.
2. Every row's specifications get an ``unsourced`` list: the paths it writes
   that are neither the product itself (a tooth count, a fitted switch, a
   labelled nitrous shot) nor covered by a source mark (``power_source``,
   ``dyno_source``). See motoquant/database/seed_catalogs/value_sources.py,
   which the seed also applies (seed-source fold rule).

Idempotent: a second run changes nothing. Chain position: last.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_15_value_sources.py [--dry-run]
"""

from __future__ import annotations

import json
import os
import sqlite3
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from motoquant.database.seed_catalogs.exhaust_class import (  # noqa: E402
    apply_exhaust_class_gain,
)
from motoquant.database.seed_catalogs.value_sources import (  # noqa: E402
    apply_unsourced_marks,
)

XTREME_160R_SYSTEM = "DYS-XTREME160-FULL"


def fix_xtreme_fitment(conn, dry_run: bool = False) -> bool:
    """Drop the chain-pitch key from the Xtreme 160R system's rule."""
    row = conn.execute(
        "SELECT id, fitment_rules FROM parts WHERE part_number = ?",
        (XTREME_160R_SYSTEM,),
    ).fetchone()
    if row is None:
        return False
    rules = json.loads(row[1]) if row[1] else None
    if not rules or "chain_pitch" not in (rules.get("match") or {}):
        return False
    rules["match"].pop("chain_pitch")
    if not dry_run:
        conn.execute(
            "UPDATE parts SET fitment_rules=?, updated_at=CURRENT_TIMESTAMP WHERE id=?",
            (json.dumps(rules), row[0]),
        )
        conn.commit()
    return True


def apply(db_path: str, dry_run: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    try:
        fitment = fix_xtreme_fitment(conn, dry_run=dry_run)
        exhaust = apply_exhaust_class_gain(conn, dry_run=dry_run)
        marks = apply_unsourced_marks(conn, dry_run=dry_run)
    finally:
        conn.close()
    return {
        "xtreme_160r_fitment_fixed": fitment,
        "small_exhaust_changed": len(exhaust["small"]["changed"]),
        "marks_changed": len(marks["changed"]),
        "marks_unchanged": len(marks["unchanged"]),
    }


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"value-source patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
