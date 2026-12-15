#!/usr/bin/env python3
"""patch_2026_12_15_named_fitment.py -- bike-named parts fit the bikes they are sold for.

Part of the December 2026 mod audit (reports/mod_audit_2026_12.md, section
19). Nine rows named for one bike fitted other models of the same maker and
engine size through their family rule (cruiser systems on the Diavel 1260 S
and the V100 Mandello, the R1 system on the FZ1 Fazer, the R 1250 GS
slip-on on the R 1250 RT, the M 1000 RR filter and the S 1000 RR system on
other BMW fours, Pulsar NS200 parts on the RS 200 and the 2007-12 Pulsar
200, the Himalayan slip-on on the Scrams). Section 22 adds three: the BMC
Hayabusa filter on the other Hayabusa generations and the B-King, and the
Power Commander and K&N filter for the Interceptor 650 on the other Royal
Enfield 650s. Section 26 widens one: the MWR KTM 390 / Husqvarna 401
filter, whose 375 cc floor missed every 373 cc KTM 390 and both 401s. Each
now fits the bikes it is named for and the bikes its maker's list names
(seed_catalogs/named_fitment.py). The seed applies the
same (seed-source fold rule).

Idempotent: a second run changes nothing. Chain position: last.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_15_named_fitment.py [--dry-run]
"""

from __future__ import annotations

import os
import sqlite3
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from motoquant.database.seed_catalogs.named_fitment import (  # noqa: E402
    apply_named_fitment,
)


def apply(db_path: str, dry_run: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    try:
        rows = apply_named_fitment(conn, dry_run=dry_run)
    finally:
        conn.close()
    return {"changed": len(rows["changed"]), "missing": rows["missing"]}


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"named fitment patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
