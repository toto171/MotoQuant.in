#!/usr/bin/env python3
"""Automated intake-review gate over every bike in ALL_KNOWN_BIKES.

Runs ``motoquant.scraper.intake_review.review_spec`` on each curated spec
(mass labels, kerb-only manufacturers, dry/kerb pairs, power-to-weight,
same-class peers, gearing) and compares the findings with the checked-in
baseline ``tests/data/intake_review_baseline.json``:

  * any ``reject`` finding fails (a curated bike the importer would refuse);
  * a (bike, finding) pair that is not in the baseline fails: a new or
    edited entry introduced a defect the reviewer can see. Fix the data
    (put a kerb figure in ``wet_mass_kg``, or record a primary source's
    "dry" label in ``raw_data={"dry_mass_label": ...}``), or, when the
    finding is a known false positive, re-run with --write-baseline and
    say why in the pull request;
  * a baselined pair that no longer fires also fails, so the baseline only
    shrinks on purpose (re-run with --write-baseline).

No simulation: the whole catalog reviews in about a second.

Usage:
    python scripts/check_intake_review.py                   # compare to baseline
    python scripts/check_intake_review.py --write-baseline  # rewrite the baseline
    python scripts/check_intake_review.py --report FILE.md  # also write the worklist
"""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

BASELINE_PATH = ROOT / "tests" / "data" / "intake_review_baseline.json"


def current_findings() -> tuple[dict[str, list[str]], dict, list[str]]:
    """({key: [codes]}, {key: review}, [reject lines]) for the catalog."""
    from motoquant.scraper.intake_review import REJECT, review_catalog
    from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES

    reviews = review_catalog(list(ALL_KNOWN_BIKES))
    flagged = {k: r.codes for k, r in reviews.items() if r.findings}
    rejects = [
        f"{k}: {f.code}: {f.message}"
        for k, r in reviews.items()
        for f in r.findings
        if f.severity == REJECT
    ]
    return flagged, reviews, rejects


def write_report(path: Path, reviews: dict) -> None:
    """Markdown worklist of every finding, grouped by code."""
    by_code: dict[str, list[str]] = {}
    for key, review in reviews.items():
        for f in review.findings:
            by_code.setdefault(f.code, []).append(f"- `{key}`: {f.message}")
    lines = ["# Intake review of the curated catalog", ""]
    for code in sorted(by_code, key=lambda c: -len(by_code[c])):
        lines += [f"## `{code}` ({len(by_code[code])})", "", *by_code[code], ""]
    path.write_text("\n".join(lines), encoding="utf-8")


def main(argv: list[str]) -> int:
    flagged, reviews, rejects = current_findings()
    counts = Counter(c for codes in flagged.values() for c in codes)

    if "--report" in argv:
        out = Path(argv[argv.index("--report") + 1])
        write_report(out, reviews)
        print(f"wrote {out}")

    if "--write-baseline" in argv:
        if rejects:
            print("refusing to baseline reject findings:")
            for line in rejects:
                print(f"  {line}")
            return 1
        data = {
            "about": (
                "Intake-review findings on the curated catalog, pinned so a "
                "new one fails CI. Regenerate with "
                "`python scripts/check_intake_review.py --write-baseline`."
            ),
            "counts": dict(sorted(counts.items())),
            "flagged": dict(sorted(flagged.items())),
        }
        BASELINE_PATH.write_text(json.dumps(data, indent=1) + "\n", encoding="utf-8")
        print(
            f"wrote {BASELINE_PATH}: {len(flagged)}/{len(reviews)} bikes flagged "
            f"{dict(sorted(counts.items()))}"
        )
        return 0

    base = json.loads(BASELINE_PATH.read_text(encoding="utf-8"))["flagged"]
    now = {(k, c) for k, codes in flagged.items() for c in codes}
    then = {(k, c) for k, codes in base.items() for c in codes}
    new = sorted(now - then)
    fixed = sorted(then - now)
    for line in rejects:
        print(f"REJECTED: {line}")
    for key, code in new:
        msgs = [f.message for f in reviews[key].findings if f.code == code]
        print(f"NEW FINDING: {key} [{code}] {msgs[0] if msgs else ''}")
    for key, code in fixed:
        print(f"NO LONGER FLAGGED (shrink the baseline): {key} [{code}]")
    print(
        f"{len(flagged)}/{len(reviews)} bikes flagged, {len(rejects)} rejected, "
        f"{len(new)} new, {len(fixed)} fixed"
    )
    return 1 if (rejects or new or fixed) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
