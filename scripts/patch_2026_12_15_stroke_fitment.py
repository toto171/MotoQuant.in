#!/usr/bin/env python3
"""patch_2026_12_15_stroke_fitment.py -- four-stroke parts stop fitting two-strokes.

Part of the December 2026 mod audit (reports/mod_audit_2026_12.md). Twelve
parts built for four-stroke engines (eight exhausts, an ECU flash kit, an
injector piggyback, a turbo kit and a supercharger kit) had no stroke rule in
their family fitment, so they reached two-stroke bikes in the same
displacement window. Each gets ``stroke_type: 4``; only two-strokes drop out.
The rows live in motoquant/database/seed_catalogs/stroke_fitment.py, which
the seed also applies (seed-source fold rule).

One exhaust, Austin's "Racing 250cc Slip-On", then fits only bikes up to
50.4 hp and joins the small-bike exhaust class
(seed_catalogs/exhaust_class.py); this patch writes that class gain too.

Idempotent: a second run changes nothing. Chain position: last.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_15_stroke_fitment.py [--dry-run]
"""

from __future__ import annotations

import os
import sqlite3
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from motoquant.database.seed_catalogs.exhaust_class import (  # noqa: E402
    apply_exhaust_class_gain,
)
from motoquant.database.seed_catalogs.stroke_fitment import (  # noqa: E402
    apply_four_stroke_fitment,
)


def apply(db_path: str, dry_run: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    try:
        fit = apply_four_stroke_fitment(conn, dry_run=dry_run)
        gain = apply_exhaust_class_gain(conn, dry_run=dry_run)
    finally:
        conn.close()
    return {
        "stroke_rule_added": len(fit["changed"]),
        "unchanged": len(fit["unchanged"]),
        "missing": fit["missing"],
        "exhaust_class_rows_changed": len(gain["small"]["changed"])
        + len(gain["large_slip_on"]["changed"]),
    }


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"stroke fitment patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
