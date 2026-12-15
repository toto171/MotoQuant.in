"""
MotoQuant — drop-in air filters carry the measured gain of a filter (Dec 2026)
==============================================================================

The catalog's replacement air filter elements (the ones that go in the stock
airbox: K&N, BMC, DNA, Sprint, Green, Malossi and others; specification type
``drop_in`` or ``reusable_cotton``) were written with a fixed +0.5 to +3.8 hp:
up to +16 % on a small single, under 2 % on a superbike.

Published back-to-back dyno tests that change only the filter element (same
bike, same dyno, same exhaust and map, the stock element against the
aftermarket one, peak figures printed) give -0.4 % to +4.7 % on six bikes,
median +1.5 % (``DROP_IN_FILTER_TESTS``; two K&N elements on one GSX-R600 on
K&N's own dyno count as one bike; without that dyno the median is +1.2 %).
Each test was read twice, the second time by a reader that had only the url
(``scripts/mod_evidence_2026_12.json``, "drop_in_filters"). Every drop-in element now carries that median as its
peak-power factor (``class_gain.py``); a mass change a row carries is kept.

Pods, cones, airbox-lid kits and full intakes are a different change (the
airbox goes) and no isolated test of one was found, so they keep their values
and are listed as unsourced in reports/mod_audit_2026_12.md, as are the
two-stroke reed valves that share the slot.
"""

from __future__ import annotations

import json

from .class_gain import apply_class_gain, median_by_bike

# (label, bike, before, after): peak power as the page prints it; the R6 and
# GSX-S750 pages print one peak and the peak difference.
DROP_IN_FILTER_TESTS: tuple[tuple[str, str, float, float], ...] = (
    ("Suzuki GSX-R600 2014, K&N Hi-Flow", "Suzuki GSX-R600 2014", 102.45, 105.3),
    ("Suzuki GSX-R600 2014, K&N Race-Spec", "Suzuki GSX-R600 2014", 102.45, 105.45),
    ("Yamaha R15 (Pro Speed exhaust), Ferrox", "Yamaha All New R15", 16.83, 16.76),
    ("TVS Ronin, Ferrox", "TVS Ronin", 19.99, 20.93),
    ("Honda Stylo 160, Ferrox", "Honda Stylo 160", 12.31, 12.54),
    ("Yamaha YZF-R6 (velocity stacks), Sprint Filter", "Yamaha YZF-R6", 102.60, 102.68),
    ("Suzuki GSX-S750, K&N", "Suzuki GSX-S750", 104.3, 105.5),
)

DROP_IN_FILTER_GAIN: float = median_by_bike(DROP_IN_FILTER_TESTS)

POWER_SOURCE = (
    "median over 6 bikes of back-to-back drop-in filter dyno tests (mod audit Dec 2026)"
)

DROP_IN_TYPES = frozenset({"drop_in", "reusable_cotton"})


def is_drop_in_filter(part: dict) -> bool:
    """True for a replacement filter element (needs category_name)."""
    from ...analysis.roi import exclusive_slot

    if exclusive_slot(part) != "air_filter":
        return False
    specs = part.get("specifications") or {}
    if isinstance(specs, str):
        specs = json.loads(specs)
    return specs.get("type") in DROP_IN_TYPES


def apply_drop_in_filter_gain(conn, *, min_id: int = 0, dry_run: bool = False) -> dict:
    """Write ``DROP_IN_FILTER_GAIN`` to every drop-in filter row.

    Only rows with ``id > min_id`` are touched. Idempotent. Returns
    ``{"changed", "unchanged"}`` (part ids).
    """
    return apply_class_gain(
        conn,
        is_member=is_drop_in_filter,
        gain=DROP_IN_FILTER_GAIN,
        power_source=POWER_SOURCE,
        min_id=min_id,
        dry_run=dry_run,
    )
