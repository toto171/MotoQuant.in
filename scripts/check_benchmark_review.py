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
    far from the corpus), so a new one is seen when it arrives;
  * and to the engine-family outliers (``scripts/outlier_review.py``):
    measured tests that sit far from the other measured tests of the same
    engine. That part simulates the bikes of each engine group with three or
    more tests: a few seconds on the Rust core, minutes without it, so
    without the core it runs only with ``--write``, ``--outliers`` or
    ``--require-native`` (the accuracy workflow, which builds the core).

Held rows are skipped by ``sweep_lib.bind_benchmark_for_record``, so a
change to the file changes the accuracy figures: run ``make accuracy``
afterwards and record the result.

The estimate review needs no simulation; the outlier review runs the
engine on about a hundred bikes.

Usage:
    python scripts/check_benchmark_review.py                  # compare to the file
    python scripts/check_benchmark_review.py --write          # rewrite the file
    python scripts/check_benchmark_review.py --report FILE.md # also write the worklist
    python scripts/check_benchmark_review.py --require-native # fail without the Rust core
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
from scripts.outlier_review import (  # noqa: E402
    K as OUTLIER_K,
    review as review_outliers,
)
from scripts.sweep_lib import HOLDS_PATH  # noqa: E402

ABOUT = (
    "Benchmark bindings flagged by scripts/benchmark_review.py. 'held': "
    "estimates and owner runs that contradict the measured corpus; "
    "sweep_lib.bind_benchmark_for_record skips them, so the bike has no "
    "benchmark until a measured test replaces the row. 'advisory': measured "
    "rows that sit far from the corpus; they still score, and the catalog "
    "entry is the thing to check. Keys are manufacturer|model|year_from in "
    "lower case. 'outliers': measured tests far from the other measured tests "
    "of the same engine (scripts/outlier_review.py); keyed by row "
    "(manufacturer|model|year[|test id] @ time), each is left out of binding "
    "and scoring, and the bike keeps its other tests. Regenerate with "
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


def _outliers_now(argv: list[str]):
    """The outlier review, or ``None`` when it is skipped: it simulates, so
    without the Rust core it runs only when asked (``--write``,
    ``--require-native`` or ``--outliers``). CI checks it in the accuracy
    workflow, which builds the core."""
    from motoquant.engine_select import native_active

    if "--require-native" in argv and not native_active():
        raise SystemExit(
            "--require-native: the Rust core is not in use; build it with `make native`"
        )
    if native_active() or {"--write", "--require-native", "--outliers"} & set(argv):
        return review_outliers()
    return None


def main(argv: list[str]) -> int:
    result = review()
    held, advisory = result["held"], result["advisory"]
    orev = _outliers_now(argv)
    outliers = orev["held"] if orev is not None else None

    if "--report" in argv:
        path = Path(argv[argv.index("--report") + 1])
        write_report(path, result)
        print(f"wrote {path}")

    if "--write" in argv:
        model = result["model"] or {}
        data = {
            "about": ABOUT,
            "z_limit": Z_LIMIT,
            "n_reference": model.get("n_reference", 0),
            "held": dict(sorted(held.items())),
            "advisory": dict(sorted(advisory.items())),
            "outlier_k": OUTLIER_K,
            "outlier_spread_s": round(orev["spread_s"] or 0.0, 3),
            "outliers": outliers,
        }
        HOLDS_PATH.write_text(
            json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        print(
            f"wrote {HOLDS_PATH}: {len(held)} held, {len(advisory)} advisory, "
            f"{len(outliers)} outlier tests"
        )
        return 0

    try:
        base = json.loads(HOLDS_PATH.read_text(encoding="utf-8"))
    except FileNotFoundError:
        base = {}
    checks = [("held", held), ("advisory", advisory)]
    if outliers is not None:
        checks.append(("outliers", outliers))
    bad = 0
    for name, now in checks:
        then = base.get(name, {})
        for key in sorted(set(now) - set(then)):
            print(f"NEW {name.upper()}: {key}: {now[key]}")
            bad += 1
        for key in sorted(set(then) - set(now)):
            print(f"NO LONGER {name.upper()} (re-run with --write): {key}")
            bad += 1
    if orev is None:
        tail = (
            "outlier review skipped (the Rust core is not in use; "
            "`make native`, or pass --outliers)"
        )
    else:
        tail = (
            f"{len(orev['deviations'])} tests in engine groups: "
            f"{len(outliers)} outliers"
        )
    print(
        f"{len(result['results'])} bound rows reviewed: {len(held)} held, "
        f"{len(advisory)} advisory; {tail}; {bad} different from {HOLDS_PATH.name}"
    )
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
