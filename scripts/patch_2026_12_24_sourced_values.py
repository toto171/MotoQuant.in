#!/usr/bin/env python3
"""patch_2026_12_24_sourced_values.py -- part values from the Duet reads.

Part of the December 2026 mod audit (reports/mod_audit_2026_12.md, sections
81 and 82).

Section 81: Eleven battery rows fitted a whole engine class and took off a round
number. Each now fits the catalog bikes Yuasa's application guide lists with
the lead-acid size it replaces, and saves that battery's printed weight less
its own (seed_catalogs/battery_fit.py). The Antigravity R1 row becomes three,
one per battery size Yamaha used. Two Amaron lithium rows are removed: Amaron
sells no such battery (seed_catalogs/phantom_parts.py).

Section 82: seven exhausts take the weight their maker prints
(printed_weights.py), Arrow's V-Strom silencer its power, RCC's and Trask's
turbo kits their boost, and MPS's air shifters its engine cut
(maker_boost_kits.py, sourced_rows.py). Yoshimura's AT2 system for the
2021-on Hayabusa becomes a row, and the row for the older bikes loses them
(maker_lines_big_fours.py). Zard's Rocket 3 kit leaves the Storm R
(named_fitment.py). The unsourced marks are applied again. The seed carries
the same rows.

Idempotent: a second run changes nothing. Chain position: last.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_24_battery_fit.py [--dry-run]
"""

from __future__ import annotations

import os
import sqlite3
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from motoquant.database.seed_catalogs.battery_fit import (  # noqa: E402
    apply_battery_fit,
)
from motoquant.database.seed_catalogs.fit_checks import (  # noqa: E402
    apply_fit_checks,
)
from motoquant.database.seed_catalogs.maker_boost_kits import (  # noqa: E402
    apply_replaced_boost_kits,
)
from motoquant.database.seed_catalogs.maker_lines import (  # noqa: E402
    apply_maker_lines,
)
from motoquant.database.seed_catalogs.named_fitment import (  # noqa: E402
    apply_named_fitment,
)
from motoquant.database.seed_catalogs.phantom_parts import (  # noqa: E402
    remove_phantom_parts,
)
from motoquant.database.seed_catalogs.printed_weights import (  # noqa: E402
    apply_printed_weights,
)
from motoquant.database.seed_catalogs.sourced_rows import (  # noqa: E402
    apply_sourced_rows,
)
from motoquant.database.seed_catalogs.value_sources import (  # noqa: E402
    apply_unsourced_marks,
)


def apply(db_path: str, dry_run: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    try:
        removed = remove_phantom_parts(conn, dry_run=dry_run)
        boost = apply_replaced_boost_kits(conn, dry_run=dry_run)
        named = apply_named_fitment(conn, dry_run=dry_run)
        lines = apply_maker_lines(conn, dry_run=dry_run)
        rows = apply_sourced_rows(conn, dry_run=dry_run)
        weights = apply_printed_weights(conn, dry_run=dry_run)
        checks = apply_fit_checks(conn, dry_run=dry_run)
        fit = apply_battery_fit(conn, dry_run=dry_run)
        marks = apply_unsourced_marks(conn, dry_run=dry_run)
    finally:
        conn.close()
    return {
        "removed": removed["removed"],
        "added": rows["added"] + fit["added"],
        "boost_kits_changed": boost["changed"],
        "named_rows_changed": named["changed"],
        "maker_lines_changed": lines["changed"],
        "rows_changed": rows["changed"],
        "printed_weights_changed": weights["changed"],
        "fit_checks_changed": checks["changed"],
        "batteries_changed": fit["changed"],
        "missing": rows["missing"] + fit["missing"],
        "marks_changed": marks["changed"],
    }


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"Sourced values patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
