"""
MotoQuant — engine-map devices carry the measured gain of a map (Dec 2026)
==========================================================================

The catalog's engine-map devices (the parts that hold the engine-map slot,
``analysis.roi.exclusive_slot(part) == 'ecu'``: ECU flashes, replacement
ECUs, piggyback fuel controllers, fuel-management units) were written with
hand-picked power figures: a fixed +1.5 to +14 hp, or a factor of 1.01 to
1.05. A fixed figure meant +10 hp from a "Power Commander Stage 2" on a 25 hp
single (+40 %) and on a 200 hp superbike (+5 %) alike, and the optimizer
chose that part for almost every bike.

Published back-to-back dyno tests that change only the map device (same
bike, same exhaust and intake, the device the one difference, peak figures
printed, a bike not sold with a restricted map) give a whole-curve factor of
-0.7 % to +5.4 %, median +3.8 % (seven tests, ``MAP_DEVICE_TESTS``; each read
twice, the second time by a reader that had only the url:
``scripts/mod_evidence_2026_12.json``, "map_devices"). Every engine-map
device now carries that median as its peak-power factor, the same way an
exhaust carries its maker's ratio: the simulator scales the bike's whole
torque curve by it (``bridge.apply_part_to_config``).

What the tests do not cover, and the catalog does not model, is a flash that
lifts a restriction the maker built into one market's map (US ZX-4RR, 2025
CBR1000RR-R, Tiger 1200: +9 to +20 % in four further tests). The catalog's
bikes carry their unrestricted claimed power, so that gain is not theirs.

Other values a device row carries (a rev limit, launch control) are kept.
The rewrite itself is shared with the other measured classes
(``class_gain.py``).
"""

from __future__ import annotations

import statistics

from .class_gain import apply_class_gain, sourced_params as _class_params

# Back-to-back dyno tests that isolate a map device: (label, before, after)
# peak power in the unit the page prints (scripts/mod_evidence_2026_12.json).
# Every test is a different bike.
MAP_DEVICE_TESTS: tuple[tuple[str, float, float], ...] = (
    ("Yamaha YZF-R25, Daytona Pro ECU", 29.6, 31.2),
    ("Honda CBR250R 2011, Vortex ECU", 23.94, 24.47),
    ("Yamaha New V-Ixion 2013, aRacer RC Mini", 14.07, 14.83),
    ("Honda CB150R (cam, coil, pipe), aRacer SpeedTek", 17.77, 18.47),
    ("Ducati Streetfighter V4, flash", 182.0, 189.0),
    ("Kawasaki ZX-10R 2006 (slip-on, filter), race-kit ECU", 165.0, 163.8),
    ("Harley-Davidson Low Rider S 2016 (Bassani), Power Vision", 93.5, 93.5),
)

MAP_DEVICE_GAIN: float = round(
    statistics.median(after / before for _l, before, after in MAP_DEVICE_TESTS), 3
)

POWER_SOURCE = "median of 7 back-to-back map-device dyno tests (mod audit Dec 2026)"


def is_map_device(part: dict) -> bool:
    """True for a part that holds the engine-map slot (needs category_name)."""
    from ...analysis.roi import exclusive_slot

    return exclusive_slot(part) == "ecu"


def sourced_params(params: dict[str, dict | None]) -> dict[str, dict | None]:
    """The three param dicts of a map device (None for an empty one).

    Any hp / torque delta, multiplier or override goes; the power and the
    display-only torque factor become ``MAP_DEVICE_GAIN``. Every other path
    (a rev limit, launch control) is kept.
    """
    return _class_params(params, MAP_DEVICE_GAIN)


def sourced_specs(specs: dict | None) -> dict:
    return {**(specs or {}), "power_source": POWER_SOURCE}


def apply_map_device_gain(conn, *, min_id: int = 0, dry_run: bool = False) -> dict:
    """Write ``MAP_DEVICE_GAIN`` to every engine-map device row.

    Only rows with ``id > min_id`` are touched (a seed on a populated catalog
    passes its protected-id ceiling). Idempotent. Returns ``{"changed",
    "unchanged"}`` (part ids).
    """
    return apply_class_gain(
        conn,
        is_member=is_map_device,
        gain=MAP_DEVICE_GAIN,
        power_source=POWER_SOURCE,
        min_id=min_id,
        dry_run=dry_run,
    )
