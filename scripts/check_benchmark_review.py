#!/usr/bin/env python3
"""Gate for the automated benchmark review (scripts/benchmark_review.py).

Recomputes the review of every bound benchmark row and compares it with
the checked-in ``scripts/benchmark_holds.json``:

  * a row the review holds that is not in the file fails: a new or edited
    estimate or owner run contradicts the measured corpus. Replace it with
    a measured test, correct it, or re-run with ``--write`` and say why in
    the pull request;
  * a held row that no longer fails also fails, so a hold never outlives
    its reason (re-run with ``--write``);
  * the same two rules apply to the advisory list (measured rows that sit
    far from the corpus), so a new one is seen when it arrives.

Held rows are skipped by ``sweep_lib.bind_benchmark_for_record``, so a
change to the file changes the accuracy figures: run ``make accuracy``
afterwards and record the result.

No simulation: the whole corpus reviews in about a second.

Usage:
    python scripts/check_benchmark_review.py                  # compare to the file
    python scripts/check_benchmark_review.py --write          # rewrite the file
    python scripts/check_benchmark_review.py --report FILE.md # also write the worklist
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from scripts.benchmark_review import (  # noqa: E402
    REFERENCE_MIN_WEIGHT,
    Z_LIMIT,
    review,
)
from scripts.sweep_lib import HOLDS_PATH  # noqa: E402

ABOUT = (
    "Benchmark bindings flagged by scripts/benchmark_review.py. 'held': "
    "estimates and owner runs that contradict the measured corpus; "
    "sweep_lib.bind_benchmark_for_record skips them, so the bike has no "
    "benchmark until a measured test replaces the row. 'advisory': measured "
    "rows that sit far from the corpus; they still score, and the catalog "
    "entry is the thing to check. Keys are manufacturer|model|year_from in "
    "lower case. Regenerate with "
    "`python scripts/check_benchmark_review.py --write`."
)


def _fmt_z(z) -> str:
    return "" if z is None else f"{z:+.1f}"


def write_report(path: Path, result: dict) -> None:
    """Markdown worklist: the held rows, then the advisory rows."""
    model = result["model"]
    lines = ["# Benchmark review worklist", ""]
    if model is None:
        lines += ["Too few measured rows to review the corpus.", ""]
        path.write_text("\n".join(lines), encoding="utf-8")
        return
    lines += [
        f"Reference: {model['n_reference']} measured rows "
        f"(source weight {REFERENCE_MIN_WEIGHT} or more). "
        f"A row is flagged beyond {Z_LIMIT} spreads.",
        "",
    ]
    for title, status in (("Held", "held"), ("Advisory", "advisory")):
        rows = [r for r in result["results"].values() if r["status"] == status]
        lines += [f"## {title} ({len(rows)})", ""]
        if not rows:
            lines += ["None.", ""]
            continue
        lines += [
            "| Bike | Power (hp) | Mass (kg) | Published | Source | ET | Trap | Ratio |",
            "|---|---|---|---|---|---|---|---|",
        ]
        for r in sorted(rows, key=lambda r: r["key"]):
            trap = f" @ {r['trap_kmh']:.0f} km/h" if r["trap_kmh"] else ""
            z = r["z"]
            lines.append(
                f"| {r['manufacturer']} {r['model']} ({r['year_from']}) "
                f"| {r['power_hp']:.0f} | {r['mass_kg']:.0f} "
                f"| {r['et_s']:.2f} s{trap} | {r['src']} "
                f"| {_fmt_z(z['et'])} | {_fmt_z(z['trap'])} | {_fmt_z(z['ratio'])} |"
            )
        lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")


def main(argv: list[str]) -> int:
    result = review()
    held, advisory = result["held"], result["advisory"]

    if "--report" in argv:
        out = Path(argv[argv.index("--report") + 1])
        write_report(out, result)
        print(f"wrote {out}")

    if "--write" in argv:
        model = result["model"] or {}
        data = {
            "about": ABOUT,
            "z_limit": Z_LIMIT,
            "n_reference": model.get("n_reference", 0),
            "held": dict(sorted(held.items())),
            "advisory": dict(sorted(advisory.items())),
        }
        HOLDS_PATH.write_text(
            json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        print(f"wrote {HOLDS_PATH}: {len(held)} held, {len(advisory)} advisory")
        return 0

    try:
        base = json.loads(HOLDS_PATH.read_text(encoding="utf-8"))
    except FileNotFoundError:
        base = {}
    bad = 0
    for name, now in (("held", held), ("advisory", advisory)):
        then = base.get(name, {})
        for key in sorted(set(now) - set(then)):
            print(f"NEW {name.upper()}: {key}: {now[key]}")
            bad += 1
        for key in sorted(set(then) - set(now)):
            print(f"NO LONGER {name.upper()} (re-run with --write): {key}")
            bad += 1
    print(
        f"{len(result['results'])} bound rows reviewed: {len(held)} held, "
        f"{len(advisory)} advisory, {bad} different from {HOLDS_PATH.name}"
    )
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
