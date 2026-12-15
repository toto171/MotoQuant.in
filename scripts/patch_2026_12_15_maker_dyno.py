#!/usr/bin/env python3
"""patch_2026_12_15_maker_dyno.py -- Akrapovič exhausts from Akrapovič's table.

Part 2 of the December 2026 mod audit (reports/mod_audit_2026_12.md). Thirteen
catalog Akrapovič exhausts had hand-written power and weight figures: a fixed
hp gain (+3 to +12 hp) and, on six of them, a guessed mass saving. Akrapovič
publishes a stock-vs-system dyno table and the stock and system weights for
each product; dealer pages reprint it. Each table was read twice (the second
time by a reader with only the url; scripts/mod_evidence_2026_12.json).

Each part now carries the printed ratio of maximum power with the system to
stock maximum power (a whole-curve factor, which is how the simulator applies
a naturally aspirated power part) and the printed weight change. The catalog
had overstated seven of the eight slip-ons (+2.5 to +7.1 % against +0.4 to
+3.4 % in the tables) and three of the five full systems (Hayabusa, Panigale,
RSV4), understated the Fireblade and Africa Twin systems and the CFMoto 450
slip-on, and carried no weight saving on nine of the thirteen (the Hayabusa
system saves 14 kg, the catalog said 6.8). The values live in
motoquant/database/seed_catalogs/maker_dyno.py, which the seed also applies,
so the patch is not the only carrier (seed-source fold rule).

Idempotent: a second run changes nothing. Chain position: last.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_15_maker_dyno.py [--dry-run]
"""

from __future__ import annotations

import os
import sqlite3
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from motoquant.database.seed_catalogs.maker_dyno import (  # noqa: E402
    MAKER_DYNO,
    apply_maker_dyno,
)


def apply(db_path: str, dry_run: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    try:
        res = apply_maker_dyno(conn, dry_run=dry_run)
    finally:
        conn.close()
    return {
        "changed": len(res["changed"]),
        "unchanged": len(res["unchanged"]),
        "missing": res["missing"],
        "expected": len(MAKER_DYNO),
    }


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"maker dyno patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
