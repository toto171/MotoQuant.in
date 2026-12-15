#!/usr/bin/env python3
"""patch_2026_12_15_engine_geometry.py -- part rules that named a wrong engine layout.

Part of the December 2026 bore, stroke and displacement pass
(reports/platform_errors_2026_12.md, section 11). The Yezdi 250 Classic is a
single-cylinder two-stroke; the catalog gave it two cylinders, and the one
part named for it (Jolly Moto JM-YEZDI-250 chambers) fitted through an I2
rule. With the bike corrected to one cylinder the rule matched nothing. The
seed (seed_catalogs/two_stroke.py) now carries the I1 rule; this script brings
existing databases in line.

Idempotent: a second run changes nothing. Chain position: last.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_15_engine_geometry.py [--dry-run]
"""

from __future__ import annotations

import json
import os
import sqlite3
import sys

# part_number -> (engine_configs, description) the rule should carry.
RULES = {
    "JM-YEZDI-250": (
        ["I1"],
        "Jolly Moto pipes for the Yezdi 250 Classic single-cylinder 2T — "
        "Indian classic drag",
    ),
}


def apply(db_path: str, dry_run: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    changed, missing = [], []
    try:
        for pn, (configs, description) in RULES.items():
            rows = conn.execute(
                "SELECT id, fitment_rules FROM parts WHERE part_number = ?", (pn,)
            ).fetchall()
            if not rows:
                missing.append(pn)
                continue
            for row_id, rules_json in rows:
                rules = json.loads(rules_json or "{}")
                match = rules.setdefault("match", {})
                if (
                    match.get("engine_configs") == configs
                    and rules.get("description") == description
                ):
                    continue
                match["engine_configs"] = configs
                rules["description"] = description
                changed.append(pn)
                if not dry_run:
                    conn.execute(
                        "UPDATE parts SET fitment_rules=?, "
                        "updated_at=CURRENT_TIMESTAMP WHERE id=?",
                        (json.dumps(rules), row_id),
                    )
        if not dry_run:
            conn.commit()
    finally:
        conn.close()
    return {"changed": changed, "missing": missing}


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"engine geometry parts patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
