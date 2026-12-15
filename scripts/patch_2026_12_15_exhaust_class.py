#!/usr/bin/env python3
"""patch_2026_12_15_exhaust_class.py -- exhausts carry a measured class gain.

Part 3 of the December 2026 mod audit (reports/mod_audit_2026_12.md). The
aftermarket exhausts that have no maker dyno table of their own carried a
fixed +1.2 to +13 hp. Two classes now carry the median of published
back-to-back exhaust dyno tests on bikes of their size, as a whole-curve
factor:

* the exhausts (any type) whose fitting bikes are all at or under 50.4 hp:
  +5.3 % (8 bikes, +1.2 to +11.4 %); 23 rows, a 24th once
  patch_2026_12_15_stroke_fitment.py stops four-stroke parts fitting
  two-strokes, and a 25th once patch_2026_12_15_value_sources.py lets the
  Hero Xtreme 160R full system fit its bike;
* the 30 slip-ons whose fitting bikes are all at or over 80 hp: +0.7 %
  (7 bikes, -2.0 to +2.6 %).

Each test was read twice, the second time by a reader with only the url
(scripts/mod_evidence_2026_12.json, "exhaust_classes"). Rows that fit a bike
between 50.4 and 80 hp, and full systems for bigger bikes, keep their values.
A mass change a row carries is kept. The values live in
motoquant/database/seed_catalogs/exhaust_class.py, which the seed also applies
(seed-source fold rule).

Idempotent: a second run changes nothing. Chain position: last.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_15_exhaust_class.py [--dry-run]
"""

from __future__ import annotations

import os
import sqlite3
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from motoquant.database.seed_catalogs.exhaust_class import (  # noqa: E402
    LARGE_SLIP_ON_GAIN,
    SMALL_EXHAUST_GAIN,
    apply_exhaust_class_gain,
)


def apply(db_path: str, dry_run: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    try:
        res = apply_exhaust_class_gain(conn, dry_run=dry_run)
    finally:
        conn.close()
    return {
        "small": {
            "changed": len(res["small"]["changed"]),
            "unchanged": len(res["small"]["unchanged"]),
            "gain": SMALL_EXHAUST_GAIN,
        },
        "large_slip_on": {
            "changed": len(res["large_slip_on"]["changed"]),
            "unchanged": len(res["large_slip_on"]["unchanged"]),
            "gain": LARGE_SLIP_ON_GAIN,
        },
    }


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"exhaust class patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
