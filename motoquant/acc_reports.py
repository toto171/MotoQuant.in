"""
Which ``reports/acc_final_*.json`` is the newest accuracy report.

Every public accuracy figure is taken from the newest report, and the audit
and the report tests have to agree on which one that is. File-name order
alone breaks once two work streams publish on the same day
(``acc_final_2026_12_01_gearing_b4`` sorts before ``..._weights_b1`` even
when it was measured later), so reports carry ``generated_at``, the UTC time
``scripts/phys_weighted_sweep.py report`` wrote them. Reports without it
(everything before December 2026) rank before any report that has it, and
among themselves by name, as before.
"""

from __future__ import annotations

import json
from pathlib import Path

ACC_REPORT_GLOB = "acc_final_*.json"


def _rank(path: Path) -> tuple[str, str]:
    try:
        stamp = json.loads(path.read_text(encoding="utf-8")).get("generated_at") or ""
    except (OSError, ValueError, AttributeError):
        stamp = ""
    return (stamp, path.name)


def newest_acc_report(reports_dir: Path) -> Path | None:
    """The newest accuracy report in ``reports_dir``, or None if there is none."""
    files = list(Path(reports_dir).glob(ACC_REPORT_GLOB))
    return max(files, key=_rank) if files else None
