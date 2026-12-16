#!/usr/bin/env python3
"""Catalog cylinder layouts checked against maker documents, names and siblings.

The importer infers each row's layout (``cylinder_config``: I4, V4, V2 ...)
from its cylinder count and tokens in the model name
(``importer._infer_cylinder_config``); anything it does not recognise is
inline. Parts fitment keys on the layout, so a V4 stored as I4 is offered
inline-four parts. Three rules:

* ``differs-from-maker-document``: a row in ``scripts/engine_layouts.json``
  (each layout read in two documents) whose inferred layout is another.
* ``name-says-layout``: the model name says the layout and the row does not
  have it: ``V4`` in a four's name and not V4, ``V2`` or ``V-twin`` in a
  twin's name and not V2, ``Boxer`` and not a flat twin.
* ``same-engine-layout-conflict``: two rows of one maker's engine (same
  cylinder count and stroke type, bore and stroke within 0.6 mm, as
  ``check_engine_ratings``'s family rule) with different layouts. The Suzuki
  V-Strom 650 carries the SV650's 81 x 62.6 mm V-twin and was stored I2
  while the SV650 was V2.

``tests/data/engine_layouts_baseline.json`` lists the findings still open,
each with why; ``tests/test_engine_layouts.py`` fails on any other finding
and on a baseline entry that no longer fires
(reports/engine_layouts_2026_12.md).

Usage::

    python scripts/check_engine_layouts.py                    # list findings
    python scripts/check_engine_layouts.py --write-baseline   # rewrite baseline
"""

from __future__ import annotations

import argparse
import itertools
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

REGISTRY = ROOT / "scripts" / "engine_layouts.json"
BASELINE = ROOT / "tests" / "data" / "engine_layouts_baseline.json"

#: bore and stroke within this many mm count as one engine (as intake_review)
SAME_ENGINE_MM = 0.6

#: (cylinder count, pattern in the model name, layouts it allows). The count
#: keeps version marks out: Yamaha's YZF-R15 V4 is a single.
NAME_RULES: tuple[tuple[int, re.Pattern, frozenset[str]], ...] = (
    (4, re.compile(r"V4"), frozenset({"V4"})),
    (2, re.compile(r"\bV2\b|V-?twin", re.IGNORECASE), frozenset({"V2"})),
    (2, re.compile(r"\bboxer\b", re.IGNORECASE), frozenset({"flat_2"})),
)


def bike_key(spec) -> tuple[str, str, int]:
    return (spec.manufacturer, spec.model_name, spec.year_from)


def layout(spec) -> str | None:
    from motoquant.scraper.importer import _infer_cylinder_config

    return _infer_cylinder_config(spec)


def load_registry(path: Path = REGISTRY) -> list[dict]:
    return json.loads(path.read_text())["rows"]


def _label(spec) -> str:
    return f"{spec.manufacturer} {spec.model_name} {spec.year_from}"


def _same_engine(a, b) -> bool:
    if a.manufacturer != b.manufacturer or a.cylinders != b.cylinders:
        return False
    if (getattr(a, "stroke_type", None) or 4) != (getattr(b, "stroke_type", None) or 4):
        return False
    if not (a.bore_mm and a.stroke_mm and b.bore_mm and b.stroke_mm):
        return False
    return (
        abs(a.bore_mm - b.bore_mm) <= SAME_ENGINE_MM
        and abs(a.stroke_mm - b.stroke_mm) <= SAME_ENGINE_MM
    )


def scan(specs=None, registry=None, infer=layout) -> list[dict]:
    """Every finding: {"bike": key, "code": ..., "detail": ...}."""
    if specs is None:
        from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES

        specs = list(ALL_KNOWN_BIKES)
    if registry is None:
        registry = load_registry()
    out: list[dict] = []
    lay = {bike_key(s): infer(s) for s in specs}

    def add(spec, code, detail):
        out.append({"bike": bike_key(spec), "code": code, "detail": detail})

    by_key = {bike_key(s): s for s in specs}
    for row in registry:
        key = (row["manufacturer"], row["model_name"], row["year_from"])
        s = by_key.get(key)
        if s is None:
            continue
        if lay[key] != row["layout"]:
            add(
                s,
                "differs-from-maker-document",
                f"{lay[key]} vs {row['layout']} ({row['source']})",
            )

    for s in specs:
        got = lay[bike_key(s)]
        for cyls, pat, allowed in NAME_RULES:
            if (
                s.cylinders == cyls
                and pat.search(s.model_name or "")
                and got not in allowed
            ):
                add(
                    s,
                    "name-says-layout",
                    f"name matches /{pat.pattern}/ but layout is {got}",
                )

    for a, b in itertools.combinations(specs, 2):
        la, lb = lay[bike_key(a)], lay[bike_key(b)]
        if la != lb and _same_engine(a, b):
            for s, other, ls, lo in ((a, b, la, lb), (b, a, lb, la)):
                add(
                    s,
                    "same-engine-layout-conflict",
                    f"{ls}, but {_label(other)} on the same "
                    f"{s.bore_mm:g} x {s.stroke_mm:g} mm engine is {lo}",
                )
    return out


def finding_key(f: dict) -> str:
    m, model, year = f["bike"]
    return f"{m}|{model}|{year}|{f['code']}"


def load_baseline(path: Path = BASELINE) -> dict[str, str]:
    if not path.exists():
        return {}
    return {e["key"]: e["why"] for e in json.loads(path.read_text())["findings"]}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument(
        "--write-baseline",
        action="store_true",
        help="rewrite the baseline with every current finding (keeps existing reasons)",
    )
    args = ap.parse_args(argv)
    findings = scan()
    base = load_baseline()
    keys = {finding_key(f) for f in findings}
    if args.write_baseline:
        entries = []
        for f in sorted(findings, key=finding_key):
            k = finding_key(f)
            if any(e["key"] == k for e in entries):
                continue
            entries.append(
                {
                    "key": k,
                    "why": base.get(k, "Not settled yet."),
                    "detail": f["detail"],
                }
            )
        about = (
            "Findings of scripts/check_engine_layouts.py still open, each with why. "
            "tests/test_engine_layouts.py fails on a finding not listed here and on "
            "an entry that no longer fires. Correct the layout from its documents "
            "(scripts/engine_layouts.json), then remove the entry "
            "(reports/engine_layouts_2026_12.md)."
        )
        BASELINE.write_text(
            json.dumps(
                {"about": about, "findings": entries}, indent=1, ensure_ascii=False
            )
            + "\n"
        )
        print(f"wrote {len(entries)} entries to {BASELINE.relative_to(ROOT)}")
        return 0
    new = []
    for f in sorted(findings, key=finding_key):
        k = finding_key(f)
        tag = "known" if k in base else "NEW"
        if k not in base:
            new.append(k)
        print(f"{tag:5} {k}: {f['detail']}")
    stale = sorted(set(base) - keys)
    for k in stale:
        print(f"STALE baseline entry no longer flagged: {k}")
    print(f"{len(keys)} flagged, {len(new)} new, {len(stale)} stale baseline entries")
    return 1 if new or stale else 0


if __name__ == "__main__":
    sys.exit(main())
