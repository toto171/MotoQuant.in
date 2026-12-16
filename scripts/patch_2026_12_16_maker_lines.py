#!/usr/bin/env python3
"""patch_2026_12_16_maker_lines.py -- maker-line exhaust rows fit what their makers list.

Part of the December 2026 mod audit (reports/mod_audit_2026_12.md, sections
42 to 46). Exhaust rows that stand for a maker's line of bike-specific parts
fitted every sport inline four of a window: five 600 cc rows (550-750 or
550-650 cc; Yoshimura and Two Brothers full systems, Akrapovič's Racing and
Evolution full systems, LeoVince slip-ons), seven litre rows (990-1050 cc;
Yoshimura, M4, Two Brothers and Akrapovič full systems, Arrow, Two Brothers
and LeoVince slip-ons), three sport slip-on rows (600-1050 cc sport and
naked fours; Akrapovič, Two Brothers and LeoVince), Yoshimura's two
full-system rows for the big fours (1,150-1,350 cc, and the Hayabusa) and
Daytona's exhaust row for four-strokes up to 165 cc.
Each now fits the bikes the maker's or a dealer's listings name, and records
which of them no page names exactly (seed_catalogs/maker_lines.py,
seed_catalogs/maker_lines_litre.py, seed_catalogs/maker_lines_slipons.py,
seed_catalogs/maker_lines_big_fours.py, seed_catalogs/maker_lines_daytona.py,
seed_catalogs/fit_checks.py). Rows
are renamed for the kind they stand for.
The unsourced marks are applied again. The seed applies the same.

Idempotent: a second run changes nothing. Chain position: last.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_16_maker_lines.py [--dry-run]
"""

from __future__ import annotations

import os
import sqlite3
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from motoquant.database.seed_catalogs.fit_checks import (  # noqa: E402
    apply_fit_checks,
)
from motoquant.database.seed_catalogs.maker_lines import (  # noqa: E402
    apply_maker_lines,
)
from motoquant.database.seed_catalogs.value_sources import (  # noqa: E402
    apply_unsourced_marks,
)


def apply(db_path: str, dry_run: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    try:
        lines = apply_maker_lines(conn, dry_run=dry_run)
        checks = apply_fit_checks(conn, dry_run=dry_run)
        marks = apply_unsourced_marks(conn, dry_run=dry_run)
    finally:
        conn.close()
    return {
        "narrowed": lines["changed"],
        "fit_checks_changed": checks["changed"],
        "missing": lines["missing"] + checks["missing"],
        "marks_changed": marks["changed"],
    }


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"maker lines patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
