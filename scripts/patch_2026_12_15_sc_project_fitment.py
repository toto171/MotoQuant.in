#!/usr/bin/env python3
"""patch_2026_12_15_sc_project_fitment.py -- SC-Project rows fit what SC-Project lists.

Part of the December 2026 mod audit (reports/mod_audit_2026_12.md, section
40). Three SC-Project exhaust rows were read against SC-Project's own shop,
twice:

* the "SC1-R Carbon — F3 800 / Brutale 800" is the SC1-R carbon M08B-91C,
  listed for the F3 800 (2017-2024) only: it no longer fits the two
  Dragsters (named_fitment.py), keeps the F3 RR that the year range covers
  (marked unverified, fit_checks.py), and takes the printed weight change
  (7.1 -> 4.0 kg; printed_weights.py);
* the generic "Slip-On Africa Twin" is the Rally Raid titanium slip-on
  (H36A-101T / H49A-101T), renamed (exhaust_identity.py), with its printed
  weight change (5.5 -> 2.8 kg);
* the Dragster CR-T M08D-LT36T names its two Dragsters in its rule and
  marks the Dragster 800 RR unverified (the page prints no years).

The unsourced marks are refreshed. The seed applies the same.

Idempotent: a second run changes nothing. Chain position: last.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_15_sc_project_fitment.py [--dry-run]
"""

from __future__ import annotations

import os
import sqlite3
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from motoquant.database.seed_catalogs.exhaust_identity import (  # noqa: E402
    apply_exhaust_identity,
)
from motoquant.database.seed_catalogs.fit_checks import (  # noqa: E402
    apply_fit_checks,
)
from motoquant.database.seed_catalogs.named_fitment import (  # noqa: E402
    apply_named_fitment,
)
from motoquant.database.seed_catalogs.printed_weights import (  # noqa: E402
    apply_printed_weights,
)
from motoquant.database.seed_catalogs.value_sources import (  # noqa: E402
    apply_unsourced_marks,
)


def apply(db_path: str, dry_run: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    try:
        renamed = apply_exhaust_identity(conn, dry_run=dry_run)
        fitment = apply_named_fitment(conn, dry_run=dry_run)
        weights = apply_printed_weights(conn, dry_run=dry_run)
        checks = apply_fit_checks(conn, dry_run=dry_run)
        marks = apply_unsourced_marks(conn, dry_run=dry_run)
    finally:
        conn.close()
    return {
        "renamed": renamed["changed"],
        "fitment_changed": fitment["changed"],
        "weights_changed": weights["changed"],
        "fit_checks_changed": checks["changed"],
        "missing": sorted(
            set(renamed["missing"])
            | set(fitment["missing"])
            | set(weights["missing"])
            | set(checks["missing"])
        ),
        "marks_changed": len(marks["changed"]),
    }


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"SC-Project fitment patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
