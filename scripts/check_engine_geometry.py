#!/usr/bin/env python3
"""Catalog bikes whose bore, stroke and cylinder count do not make their displacement.

``bore x bore x stroke x pi/4 x cylinders`` is the swept volume, so the four
figures check each other. In December 2026 seventeen entries missed by more
than 2 %. None of the fourteen that documents settled was a rounding slip:
the 2024 ZX-6R carried 74 x 73.2 mm (1,259 cc for its four cylinders), the
Bear 650 88 x 105.8 mm (1,287 cc), the Speed T4 349 cc for a 398 cc engine,
the Superveloce 1000 three cylinders instead of four
(``reports/platform_errors_2026_12.md`` section 11). Displacement and the
cylinder count enter the simulation; bore and stroke decide which bikes
``scripts/outlier_review.py`` and the copied-figures rule treat as one
engine.

Makers print bore and stroke to 0.1 mm and displacement to 1 cc, which
together allow about 0.6 % on a 125 cc single (KTM's 58 x 47.2 mm make
124.7 cc; the Svartpilen 125 entry says 124). This scan flags an entry off by
more than ``TOL``, 1 %. Passing proves little: a wrong pair whose product
lands near the stated displacement passes, and a dozen entries between 0.4 %
and 1 % look like that (leads in the report).

``KNOWN`` lists the entries still flagged, each with what keeps it there.
``tests/test_engine_geometry.py`` fails on any other finding.

Usage::

    python scripts/check_engine_geometry.py        # list findings
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES  # noqa: E402

#: Largest relative gap between swept volume and stated displacement.
TOL = 0.01

#: Still flagged: (manufacturer, model_name, year_from) -> why it stays.
KNOWN: dict[tuple[str, str, int], str] = {
    ("Hero", "Xtreme 160R", 2020): (
        "65 x 61.5 mm gives 204 cc, not 163; Hero, autocarindia, bikedekho "
        "and ultimatespecs print no bore or stroke."
    ),
    ("Yezdi", "250 Classic", 1978): (
        "58 x 65 mm is the Yezdi 350 twin's; no source prints the 250 single's "
        "bore and stroke."
    ),
    ("Royal Enfield", "Scram 450", 2024): (
        "Not on sale: Royal Enfield's Scram 450 is announced for 2027 "
        "(Autocar India, Rushlane); the entry is to be removed, not fixed."
    ),
    # 1-2 % off. A real engine's printed figures agree to 0.6 %, so these are
    # likely not the engine's, but no reads are in yet: next geometry pass.
    ("Triumph", "Speed Twin 900", 2019): "81 x 86 mm, -1.5 %; not read yet.",
    ("Kawasaki", "Z 650", 2017): "68 x 88 mm, -1.5 %; not read yet.",
    ("Bajaj", "Pulsar NS 200", 2017): "66 x 57.3 mm, -1.5 %; not read yet.",
    ("Bajaj", "Pulsar RS 200", 2015): "66 x 57.3 mm, -1.5 %; not read yet.",
    ("Royal Enfield", "Classic 350 Halcyon", 2024): "78 x 72 mm, -1.4 %; not read yet.",
    ("Royal Enfield", "Goan Classic 350", 2024): "78 x 72 mm, -1.4 %; not read yet.",
    ("Yamaha", "YZF-R15 V1", 2008): "57.3 x 58.7 mm, +1.05 %; not read yet.",
    ("Yamaha", "YZF-R15 V2", 2011): "57.3 x 58.7 mm, +1.05 %; not read yet.",
}


def swept_cc(spec) -> float | None:
    """Swept volume from bore, stroke and cylinders, or None if one is missing."""
    if not (spec.bore_mm and spec.stroke_mm and spec.cylinders):
        return None
    return math.pi / 4 * spec.bore_mm**2 * spec.stroke_mm * spec.cylinders / 1000


def _key(spec) -> tuple[str, str, int]:
    return (spec.manufacturer, spec.model_name, spec.year_from)


def scan(bikes=None) -> list[dict]:
    """Every entry whose swept volume misses its displacement by more than TOL."""
    out = []
    for spec in ALL_KNOWN_BIKES if bikes is None else bikes:
        cc = swept_cc(spec)
        if cc is None or not spec.displacement_cc:
            continue
        gap = cc / spec.displacement_cc - 1
        if abs(gap) > TOL:
            out.append(
                {
                    "bike": _key(spec),
                    "gap": gap,
                    "reason": (
                        f"{spec.bore_mm} x {spec.stroke_mm} mm x {spec.cylinders} "
                        f"= {cc:.1f} cc, stated {spec.displacement_cc}"
                    ),
                }
            )
    return out


def main() -> int:
    findings = scan()
    new = [f for f in findings if f["bike"] not in KNOWN]
    for f in sorted(findings, key=lambda f: -abs(f["gap"])):
        tag = "known" if f["bike"] in KNOWN else "NEW"
        print(
            f"[{tag}] {' '.join(map(str, f['bike']))}: {f['gap']:+.1%}  {f['reason']}"
        )
    stale = set(KNOWN) - {f["bike"] for f in findings}
    for bike in sorted(stale):
        print(f"STALE KNOWN entry no longer flagged: {bike}")
    print(f"{len(findings)} flagged, {len(new)} new, {len(stale)} stale")
    return 1 if new or stale else 0


if __name__ == "__main__":
    sys.exit(main())
