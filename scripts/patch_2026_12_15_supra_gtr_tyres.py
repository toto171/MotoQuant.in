#!/usr/bin/env python3
"""patch_2026_12_15_supra_gtr_tyres.py -- the Supra GTR 150's OEM tyres follow its parts catalogue.

The Honda Supra GTR 150 (Indonesia) catalog entry carried 70/90-17 and
80/90-17 tyres, the Sonic 150R's. Astra Honda's SUPRA GTR 150 parts
catalogue (FS150FG, first issue 1 March 2016) prints "TIRE, FR. (90/80-17M/C
46P)" and "TIRE, RR. (120/70-17M/C 58P)", and the spec now says so
(reports/gearing_sourcing_2026_12.md, batch 21). The reseed at the head of
the chain rewrites the bike's physics config from the spec, but the OEM tyre
fitments that the tyre pages and the tyre-swap mods read were linked from the
old sizes, so this patch re-picks them with the seeder's picker, through
``patch_2026_12_15_y15zr_rear_tyre.refit``.

A slot whose default OEM tyre already matches the config's size is left
alone, so a second run changes nothing.

Chain position: in ``RESEED_CHAIN`` after ``patch_2026_12_15_chamber_bound``.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_15_supra_gtr_tyres.py [--dry-run]
"""

from __future__ import annotations

import logging
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from patch_2026_12_15_y15zr_rear_tyre import refit  # noqa: E402

from motoquant.database import MotoQuantDB  # noqa: E402

#: (manufacturer, model name prefix, position) of each slot to bring in line.
SLOTS = (
    ("Honda", "Supra GTR 150 (Indonesia) (", "front"),
    ("Honda", "Supra GTR 150 (Indonesia) (", "rear"),
)


def main(argv: list[str]) -> int:
    logging.getLogger("motoquant").setLevel(logging.ERROR)
    dry_run = "--dry-run" in argv
    db_path = os.environ.get("MOTOQUANT_DB", str(ROOT / "motoquant.db"))
    db = MotoQuantDB(db_path)
    db.initialize()
    try:
        n = refit(db, dry_run, SLOTS)
        print(f"OEM tyre slots re-picked: {n}" + (" [dry run]" if dry_run else ""))
    finally:
        db.close()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
