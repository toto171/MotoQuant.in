#!/usr/bin/env python3
"""patch_2026_12_15_map_devices.py -- engine-map devices carry a measured gain.

Part 3 of the December 2026 mod audit (reports/mod_audit_2026_12.md). The 46
parts that hold the engine-map slot (ECU flashes, replacement ECUs, piggyback
fuel controllers) carried hand-picked power figures, mostly a fixed +1.5 to
+14 hp, which gave a 150 cc single up to +41 % from a fuel controller. Each now
carries the median of seven published back-to-back dyno tests that change
only the map device (+3.8 %, range -0.7 to +5.4 %), as a whole-curve factor.
Each test was read twice, the second time by a reader with only the url
(scripts/mod_evidence_2026_12.json, "map_devices"). Rev limits and launch
control the rows carry are kept. The values live in
motoquant/database/seed_catalogs/map_devices.py, which the seed also applies
(seed-source fold rule).

Idempotent: a second run changes nothing. Chain position: last.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_15_map_devices.py [--dry-run]
"""

from __future__ import annotations

import os
import sqlite3
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from motoquant.database.seed_catalogs.map_devices import (  # noqa: E402
    MAP_DEVICE_GAIN,
    apply_map_device_gain,
)


def apply(db_path: str, dry_run: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    try:
        res = apply_map_device_gain(conn, dry_run=dry_run)
    finally:
        conn.close()
    return {
        "changed": len(res["changed"]),
        "unchanged": len(res["unchanged"]),
        "gain": MAP_DEVICE_GAIN,
    }


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"map device patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
