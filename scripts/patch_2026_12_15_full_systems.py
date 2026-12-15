#!/usr/bin/env python3
"""patch_2026_12_15_full_systems.py -- full systems carry a measured gain by layout.

Part of the December 2026 mod audit (reports/mod_audit_2026_12.md). The full
exhaust systems for bigger bikes that have no maker table of their own carried
a fixed +4.5 to +13 hp. Akrapovic's stock-against-system tables for twelve full
systems sold without a remap (each read twice, the second time by a reader
with only the url; scripts/mod_evidence_2026_12.json, "full_systems") split by
engine layout:

* the 21 full systems that fit only inline fours from 94 hp: +6.6 %
  (5 bikes, +4.3 to +8.2 %);
* the 7 that fit only parallel twins or inline triples from 68 hp: +3.3 %
  (9 bikes, +1.4 to +6.4 %; 6 rows from 72.4 hp at +1.8 % over 7 bikes until
  two Kawasaki 650 tables were added, report section 16).

* the 12 that fit only litre superbikes (sport-category inline fours and
  V4s of 990 to 1,110 cc): +3.4 % with the engine-map slot (6 bikes, Akrapovič
  tables measured with the ECU map the maker requires, +2.1 to +6.3 %; report
  section 17). Ten of them were in the inline-four list before.

* the one that fits only Ducatis outside those classes (the Termignoni
  system, +10 hp): +4.6 % with the engine-map slot (7 Ducatis, the gain at
  maximum power Ducati Performance and Termignoni print with the map supplied;
  report section 20);
* the SC-Project V-Strom 650 system: the bike's own Akrapovič table, +6.9 %
  (section 20).

Other V-twins, V-fours and boxers were not tested and keep their values. A
mass change a row carries is kept. The values live in
motoquant/database/seed_catalogs/full_systems.py, which the seed also applies
(seed-source fold rule).

Idempotent: a second run changes nothing. Chain position: last.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_15_full_systems.py [--dry-run]
"""

from __future__ import annotations

import os
import sqlite3
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from motoquant.database.seed_catalogs.full_systems import (  # noqa: E402
    DUCATI_FULL_GAIN,
    FULL_I4_GAIN,
    LITRE_SUPERBIKE_FULL_GAIN,
    TWIN_TRIPLE_FULL_GAIN,
    VSTROM_650_FULL_GAIN,
    apply_full_system_gain,
)


def apply(db_path: str, dry_run: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    try:
        res = apply_full_system_gain(conn, dry_run=dry_run)
    finally:
        conn.close()
    return {
        "i4": {
            "changed": len(res["i4"]["changed"]),
            "unchanged": len(res["i4"]["unchanged"]),
            "gain": FULL_I4_GAIN,
        },
        "twin_triple": {
            "changed": len(res["twin_triple"]["changed"]),
            "unchanged": len(res["twin_triple"]["unchanged"]),
            "gain": TWIN_TRIPLE_FULL_GAIN,
        },
        "litre_superbike": {
            "changed": len(res["litre_superbike"]["changed"]),
            "unchanged": len(res["litre_superbike"]["unchanged"]),
            "gain": LITRE_SUPERBIKE_FULL_GAIN,
        },
        "ducati": {
            "changed": len(res["ducati"]["changed"]),
            "unchanged": len(res["ducati"]["unchanged"]),
            "gain": DUCATI_FULL_GAIN,
        },
        "same_bike": {
            "changed": len(res["same_bike"]["changed"]),
            "unchanged": len(res["same_bike"]["unchanged"]),
            "gain": VSTROM_650_FULL_GAIN,
        },
    }


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"full-system patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
