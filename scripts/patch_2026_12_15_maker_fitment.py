#!/usr/bin/env python3
"""patch_2026_12_15_maker_fitment.py -- Akrapovič exhausts fit their own generation.

Part 2 of the December 2026 mod audit (reports/mod_audit_2026_12.md). Six of
the Akrapovič exhausts that carry the maker's dyno table had a family fitment
rule (maker, engine, displacement) that also reached generations the product
was never made for: the third-generation Hayabusa system and slip-on fitted
the 1999 and 2008 Hayabusas, the CBR1000RR-R system every CBR1000RR since
2004, the RSV4 1100 system the 2009 RSV4 1000, the 1299 Panigale system the
1199, and the R 1250 GS slip-on the R 1200 GS. Each now fits the model years
two dealer pages list for its maker code, each read twice (the second time by
a reader with only the urls; scripts/mod_evidence_2026_12.json, "fitment").
The values live in motoquant/database/seed_catalogs/maker_dyno.py
(MAKER_FITMENT), which the seed also applies (seed-source fold rule).

Idempotent: a second run changes nothing. Chain position: last.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_15_maker_fitment.py [--dry-run]
"""

from __future__ import annotations

import os
import sqlite3
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from motoquant.database.seed_catalogs.maker_dyno import (  # noqa: E402
    MAKER_FITMENT,
    apply_maker_fitment,
)


def apply(db_path: str, dry_run: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    try:
        res = apply_maker_fitment(conn, dry_run=dry_run)
    finally:
        conn.close()
    return {
        "changed": len(res["changed"]),
        "unchanged": len(res["unchanged"]),
        "missing": res["missing"],
        "expected": len(MAKER_FITMENT),
    }


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"maker fitment patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
