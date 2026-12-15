#!/usr/bin/env python3
"""patch_2026_12_15_nitrous_ramp.py -- stored configs drop the old 1.5 s nitrous ramp.

Part of the December 2026 mod audit (reports/mod_audit_2026_12.md, section
14). ``ForcedInductionParams.n2o_ramp_duration_s`` now defaults to 0 s (no
progressive controller: no catalog kit includes one) instead of an unsourced
1.5 s. Every ``bike_configs`` row stores its forced-induction section in full,
so a database built before the change still holds 1.5 on every bike. That
stored value is what a nitrous part meets when it goes on a catalog bike, and
``db seed`` would mint a new config version for every bike because the fresh
default no longer matches.

This rewrites that one key, 1.5 -> 0.0, in every row (current and earlier
versions alike, so the seed's match-any-version check finds them), and
touches nothing else in the blob. A config whose ramp is anything other than
the old default keeps it. The rows are naturally aspirated, so no stock time
moves. A fresh seed already writes 0.0 (seed-source fold rule).

Idempotent: a second run changes nothing. Chain position: last.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_15_nitrous_ramp.py [--dry-run]
"""

from __future__ import annotations

import json
import os
import sqlite3
import sys

OLD_DEFAULT = 1.5
NEW_DEFAULT = 0.0
KEY = "n2o_ramp_duration_s"


def _rewrite(blob: str) -> str | None:
    """The blob with the old default ramp replaced, or None if it has none."""
    data = json.loads(blob)
    if data.get(KEY) != OLD_DEFAULT:
        return None
    old = f'"{KEY}": {json.dumps(OLD_DEFAULT)}'
    if blob.count(old) != 1:
        raise ValueError(f"unexpected {KEY} layout in a stored blob")
    new_blob = blob.replace(old, f'"{KEY}": {json.dumps(NEW_DEFAULT)}')
    assert json.loads(new_blob) == {**data, KEY: NEW_DEFAULT}
    return new_blob


def apply(db_path: str, dry_run: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    try:
        rows = conn.execute(
            "SELECT id, forced_induction_params FROM bike_configs ORDER BY id"
        ).fetchall()
        changed, kept = [], 0
        for row_id, blob in rows:
            new_blob = _rewrite(blob) if blob else None
            if new_blob is None:
                kept += 1
                continue
            changed.append(row_id)
            if not dry_run:
                conn.execute(
                    "UPDATE bike_configs SET forced_induction_params = ? WHERE id = ?",
                    (new_blob, row_id),
                )
        if not dry_run:
            conn.commit()
    finally:
        conn.close()
    return {"rows_changed": len(changed), "rows_kept": kept}


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"nitrous-ramp patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
