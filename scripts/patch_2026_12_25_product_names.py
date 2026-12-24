#!/usr/bin/env python3
"""patch_2026_12_25_product_names.py -- the Duet reads' product leads.

Part of the December 2026 mod audit (reports/mod_audit_2026_12.md, sections
83 and 84).

Section 83 removes 35 parts rows whose maker does not sell the product, or
which copy a product another row already is (seed_catalogs/phantom_parts.py),
and marks thirteen more unverified, because the source that would settle them
could not be read (unverified_parts.py).

Section 84 renames the rows whose maker, or the maker the row meant, sells a
real product of the same kind for the same bikes: 17 in product_names.py, four
exhausts in exhaust_identity.py (with their printed weights) and the Hayabusa
turbo kit, which is RCC's (maker_boost_kits.py). Woolich's flashes for the
2005-06 GSX-R1000 and the first Hayabusa lose the launch control Woolich does
not list for them (map_devices.py). The class gains and the unsourced marks
are applied again. The seed carries the same rows.

Idempotent: a second run changes nothing. Chain position: last.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_25_product_names.py [--dry-run]
"""

from __future__ import annotations

import os
import sqlite3
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from motoquant.database.seed_catalogs.exhaust_class import (  # noqa: E402
    apply_exhaust_class_gain,
)
from motoquant.database.seed_catalogs.exhaust_identity import (  # noqa: E402
    apply_exhaust_identity,
)
from motoquant.database.seed_catalogs.fit_checks import (  # noqa: E402
    apply_fit_checks,
)
from motoquant.database.seed_catalogs.full_systems import (  # noqa: E402
    apply_full_system_gain,
)
from motoquant.database.seed_catalogs.layout_proxies import (  # noqa: E402
    apply_layout_proxies,
)
from motoquant.database.seed_catalogs.maker_boost_kits import (  # noqa: E402
    apply_replaced_boost_kits,
)
from motoquant.database.seed_catalogs.map_devices import (  # noqa: E402
    apply_unlisted_features,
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
from motoquant.database.seed_catalogs.product_names import (  # noqa: E402
    apply_product_names,
)
from motoquant.database.seed_catalogs.unverified_parts import (  # noqa: E402
    apply_unverified_parts,
)
from motoquant.database.seed_catalogs.value_sources import (  # noqa: E402
    apply_unsourced_marks,
)

# (key in the result, step), in the order the seed applies them
STEPS = (
    ("exhausts_renamed", apply_exhaust_identity),
    ("features_dropped", apply_unlisted_features),
    ("boost_kits_changed", apply_replaced_boost_kits),
    ("exhaust_class_changed", apply_exhaust_class_gain),
    ("full_systems_changed", apply_full_system_gain),
    ("fits_narrowed", apply_named_fitment),
    ("layouts_changed", apply_layout_proxies),
    ("rows_renamed", apply_product_names),
    ("printed_weights_changed", apply_printed_weights),
    ("fit_checks_changed", apply_fit_checks),
)


def apply(db_path: str, dry_run: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    try:
        out = {"removed": remove_phantom_parts(conn, dry_run=dry_run)["removed"]}
        for key, step in STEPS:
            res = step(conn, dry_run=dry_run)
            # the class passes report per class
            out[key] = (
                res["changed"]
                if "changed" in res
                else [i for r in res.values() for i in r["changed"]]
            )
        out["unverified_marked"] = apply_unverified_parts(conn, dry_run=dry_run)[
            "marked"
        ]
        out["marks_changed"] = apply_unsourced_marks(conn, dry_run=dry_run)["changed"]
    finally:
        conn.close()
    return out


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"Product names patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
