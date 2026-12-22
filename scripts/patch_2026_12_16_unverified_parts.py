#!/usr/bin/env python3
"""patch_2026_12_16_unverified_parts.py -- five removed exhausts back, marked unverified.

Part of the December 2026 mod audit (reports/mod_audit_2026_12.md, section
51). Sections 49 and 50 removed six exhaust rows after two searches found no
such product. For five of them (Red Baron's shorty slip-on and the KustomHub,
TFC, "Daytona Sports" and Trishul systems) the channels such a seller would
use (its own site, marketplaces, Instagram) could not be read, so absence was
not shown. They come back with their old ids, fit and values, marked
unverified (seed_catalogs/unverified_parts.py). Red Rooster's "R15 V4"
slip-on stays removed: its own catalogue and three dealers' lists were read.
Section 49's three slip-ons keep their rows; their "added" note now says the
Red Baron row was not found rather than nonexistent. The stroke, class,
named-fitment and unsourced-mark passes are applied again.
The seed carries the same rows.

Section 54 (Royal Enfield 650 exhausts) runs here too: the exhaust identity
pass renames S&S's row to its tapered cone slip-ons, named fitment narrows it
to the Interceptor 650 and Continental GT 650, the printed-weights pass
writes S&S's weight, and Arrow's "RE 650 Full System" is marked unverified
(``UNSETTLED_PARTS``).

Section 56 (S&S's Grand National full system): named fitment narrows it to
three M8 Softails, and the fit-check pass marks the two named only by
dealers unverified.

Section 61 removes four turbo and supercharger kits whose makers sell no
motorcycle kit and marks Kraftwerks' row unverified; section 62 adds
ProCharger's M8 Touring kit for the Road Glide (maker_boost_kits.py).
Section 64 rewrites the "Turbo By Garrett" ZX-14R row as RCC's ZX14 Stage 1
kit and marks Schnitzer's Hayabusa row unverified.

Section 76 (Rapid Bike): the phantom pass removes the EVO's two duplicate
rows, named fitment narrows ``RB-EVO-UNIV`` to Dimsport's application list,
the fit-check pass marks its sibling names unverified, and the EVO loses the
launch control its maker does not list (``map_devices.UNLISTED_FEATURES``).

Section 77 (Dynojet): the phantom pass removes the PCVI Stage 1/2 rows,
named fitment gives ``DJ-PC6`` their bikes less the makes Dynojet does not
list and carburetted bikes, the fit-check pass marks the bikes no sampled
dealer page names unverified, and the PC6 loses its launch-control feature.

Section 78 (K&N): the phantom pass removes the Cruiser and Indian 150-400
filter rows, named fitment gives ``KN-DROP`` the bikes of all three less the
makes K&N does not list and bikes with a bike-named K&N row, and the
fit-check pass marks the models not found by both readers of K&N's make
pages unverified.

Idempotent: a second run changes nothing. Chain position: last.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_16_unverified_parts.py [--dry-run]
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
from motoquant.database.seed_catalogs.maker_boost_kits import (  # noqa: E402
    apply_maker_boost_kits,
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
from motoquant.database.seed_catalogs.small_single_exhausts import (  # noqa: E402
    apply_small_single_exhausts,
)
from motoquant.database.seed_catalogs.stroke_fitment import (  # noqa: E402
    apply_four_stroke_fitment,
)
from motoquant.database.seed_catalogs.unverified_parts import (  # noqa: E402
    apply_unverified_parts,
)
from motoquant.database.seed_catalogs.value_sources import (  # noqa: E402
    apply_unsourced_marks,
)


def apply(db_path: str, dry_run: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    try:
        removed = remove_phantom_parts(conn, dry_run=dry_run)
        identity = apply_exhaust_identity(conn, dry_run=dry_run)
        restored = apply_unverified_parts(conn, dry_run=dry_run)
        singles = apply_small_single_exhausts(conn, dry_run=dry_run)
        boost_kits = apply_maker_boost_kits(conn, dry_run=dry_run)
        replaced = apply_replaced_boost_kits(conn, dry_run=dry_run)
        stroke = apply_four_stroke_fitment(conn, dry_run=dry_run)
        classes = apply_exhaust_class_gain(conn, dry_run=dry_run)
        named = apply_named_fitment(conn, dry_run=dry_run)
        features = apply_unlisted_features(conn, dry_run=dry_run)
        weights = apply_printed_weights(conn, dry_run=dry_run)
        checks = apply_fit_checks(conn, dry_run=dry_run)
        marks = apply_unsourced_marks(conn, dry_run=dry_run)
    finally:
        conn.close()
    return {
        "removed": removed["removed"],
        "renamed": identity["changed"],
        "restored": restored["restored"],
        "marked": restored["marked"],
        "singles_rewritten": singles["changed"],
        "boost_kits_added": boost_kits["added"],
        "boost_kits_rewritten": boost_kits["changed"],
        "boost_kits_replaced": replaced["changed"],
        "stroke_rows_changed": stroke["changed"],
        "class_rows_changed": classes["small"]["changed"]
        + classes["large_slip_on"]["changed"],
        "named_rows_changed": named["changed"],
        "unlisted_features_changed": features["changed"],
        "printed_weights_changed": weights["changed"],
        "fit_checks_changed": checks["changed"],
        "marks_changed": marks["changed"],
    }


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"Unverified parts patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry)}")
