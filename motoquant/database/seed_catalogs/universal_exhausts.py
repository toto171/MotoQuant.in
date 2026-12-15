"""
MotoQuant — universal exhausts carry the measured gain of each bike's class (Dec 2026)
=====================================================================================

Four generic exhaust rows fitted every bike in a displacement window and gave
each the same fixed horsepower: +1.5 hp is +11 % on a 13 hp single and +3 %
on a 51 hp one, which no silencer does. The December 2026 mod audit
(``reports/mod_audit_2026_12.md``, section 39) looked for each product twice:

* Austin Racing's "Racing Slip-On 300cc+" and Arrow's "Indian 400cc Street
  Full System" are not sold. Austin Racing sells only bike-specific exhausts
  (none for most fitted bikes) and Arrow no universal full system, only
  bike-specific silencers and mid-pipes. Both rows are removed
  (``phantom_parts.py``).
* FMF's PowerCore 4 universal spark-arrestor slip-on (040633) and
  SuperTrapp's 4 in aluminium universal silencer (412-17500) are real
  universal parts. Each row is renamed as that part, marked "universal,
  adapted fit", and keeps the bikes it can be fitted to: the FMF can on
  four-stroke road singles from 150 cc (FMF sells the same can for the
  149 cc CRF150F; scooters, whose exhaust is one piece, are out), the
  SuperTrapp silencer (inlets 1.5 to 2.5 in) on four-stroke road bikes from
  300 cc.

A universal part's gain follows the bike it is fitted to, and the measured
exhaust classes are split by the bike's power (``exhaust_class.py``): x1.053
on bikes up to 50.4 hp, x1.007 for slip-ons on bikes from 80 hp, nothing
tested in between. Each row is therefore one row per power band
(``parts/power_bands.py``, fitment key ``power_band``), so every bike sees
one row and it carries its own band's gain. In the untested band the row
carries the midpoint of the two measured gains (``BETWEEN_GAIN``), marked as
an unsourced stand-in bounded by both. A mass change a row carries is kept
(unsourced). ``tests/test_universal_exhausts.py`` holds the rows, and
``tests/test_generic_power_rows.py`` checks that no generic power part gives
any bike it fits more than its measured class.
"""

from __future__ import annotations

import json

from ...parts.power_bands import BETWEEN, LARGE, SMALL
from ..pricing_refresh import estimate_landing_cost_inr
from .chamber_makers import FX_TO_INR, PRICE_CHECKED
from .class_gain import sourced_params
from .exhaust_class import (
    LARGE_SLIP_ON_GAIN,
    LARGE_SLIP_ON_POWER_SOURCE,
    SMALL_EXHAUST_GAIN,
    SMALL_POWER_SOURCE,
)
from .value_sources import marked_specs

SECTION = "mod audit section 39"
AVAILABILITY = "import_only"
FIT = "universal, adapted fit"
REPLACED_KEY = "replaced_from"
SPLIT_KEY = "split_from"
BAND_KEY = "power_band"

_HP = "engine.peak_power_hp"
_TQ = "engine.peak_torque_nm"
_MASS = "chassis.dry_mass_kg"
_PARAMS = ("param_overrides", "param_deltas", "param_multipliers")

# No bike between 50.4 and 80 hp has a back-to-back exhaust test: the row for
# that band carries the midpoint of the two measured gains, so it stays inside
# both, and is marked unsourced.
BETWEEN_GAIN: float = round((SMALL_EXHAUST_GAIN + LARGE_SLIP_ON_GAIN) / 2, 3)
BETWEEN_BASIS = (
    "stand-in: no bike between 50.4 and 80 hp has a back-to-back exhaust "
    f"test; midpoint of the measured gains up to 50.4 hp (x{SMALL_EXHAUST_GAIN}) "
    f"and of slip-ons from 80 hp (x{LARGE_SLIP_ON_GAIN}), bounded by both "
    f"({SECTION})"
)

# band -> (gain, power source or None for the stand-in)
BAND_GAIN: dict[str, tuple[float, str | None]] = {
    SMALL: (SMALL_EXHAUST_GAIN, SMALL_POWER_SOURCE),
    BETWEEN: (BETWEEN_GAIN, None),
    LARGE: (LARGE_SLIP_ON_GAIN, LARGE_SLIP_ON_POWER_SOURCE),
}

BAND_LABEL: dict[str, str] = {
    SMALL: "bikes up to 50.4 hp",
    BETWEEN: "bikes 50.4-80 hp",
    LARGE: "bikes from 80 hp",
}

# old part number -> the universal part the row is, and its band rows.
# "bands" maps band -> part number; the row's own part number holds the band
# with the most bikes, the others are added as copies of it.
UNIVERSAL_EXHAUSTS: dict[str, dict] = {
    "FMF-PC4-SM": {
        "was": {
            "brand": "FMF",
            "model_name": "Powercore IV Silencer Small-cc",
            "reason": (
                "FMF sells no 'small-cc' Powercore IV; its PowerCore 4 universal "
                "slip-on (040633) fits 1.5 to 2.0 in tubing"
            ),
        },
        "brand": "FMF",
        "product": "PowerCore 4 universal spark-arrestor slip-on 040633",
        "code": "040633",
        # maker's list price (sold out on fmfracing.com, 15 Dec 2026)
        "price": (359.99, "USD", "fmfracing.com, 15 Dec 2026"),
        "retailer": "FMF Racing web shop",
        "retailer_url": "https://fmfracing.com/products/powercore-4-040633",
        "specs": {
            "inlet_in": "1.5-2.0",
            "weight_kg": 2.13,  # 4.7 lb, maker page
            "use": "closed course (maker page)",
        },
        "drop_specs": ("material",),
        # kept as the row has carried it since June 2026 (unsourced): the can
        # is 2.13 kg, the stock silencers it replaces are not printed
        "mass_delta_kg": -1.8,
        "fits": "four-stroke road singles 150-450 cc",
        "match": {
            "engine_configs": ["I1"],
            "displacement_min_cc": 150,
            "displacement_max_cc": 450,
            "stroke_type": 4,
            "categories": ["naked", "sport", "adventure", "cruiser"],
        },
        "bands": {SMALL: "FMF-PC4-SM", BETWEEN: "FMF-PC4-SM-MID"},
    },
    "ST-SLIP-U": {
        "was": {
            "brand": "SuperTrapp",
            "model_name": "Slip-On Universal",
            "reason": (
                "no figure for any SuperTrapp universal slip-on; the product is "
                "its 4 in aluminium universal silencer (412-17500 and sizes)"
            ),
        },
        "brand": "SuperTrapp",
        "product": "4 in aluminium universal slip-on silencer 412-17500",
        "code": "412-17500",
        "price": (268.95, "USD", "easternperformance.com list price, 15 Dec 2026"),
        "retailer": "Eastern Performance",
        "retailer_url": (
            "https://www.easternperformance.com/supertrapp-4-aluminum-universal-"
            "slip-on-muffler-1-75-inlet-412-17500-4mcu-1750.html"
        ),
        "specs": {
            "inlet_in": "1.75 (also sold in 1.5, 2.0 and 2.5)",
            "material": "aluminium",
        },
        "drop_specs": (),
        "mass_delta_kg": None,
        "fits": "four-stroke road bikes from 300 cc",
        "match": {
            "displacement_min_cc": 300,
            "categories": [
                "sport",
                "naked",
                "sport_touring",
                "adventure",
                "touring",
                "cruiser",
                "muscle",
            ],
            "stroke_type": 4,
        },
        "bands": {LARGE: "ST-SLIP-U", SMALL: "ST-SLIP-U-S", BETWEEN: "ST-SLIP-U-MID"},
    },
}

# every band row's part number -> (old part number, band)
BAND_ROWS: dict[str, tuple[str, str]] = {
    pn: (old, band)
    for old, e in UNIVERSAL_EXHAUSTS.items()
    for band, pn in e["bands"].items()
}


def _loads(v):
    if not v:
        return {}
    return json.loads(v) if isinstance(v, str) else dict(v)


def price_inr(entry: dict) -> float:
    """The page's price landed in India, in rupees."""
    amount, currency, _ = entry["price"]
    return estimate_landing_cost_inr(
        amount * FX_TO_INR[currency],
        retailer=entry["retailer"],
        availability=AVAILABILITY,
    )


def price_usd(entry: dict) -> float | None:
    amount, currency, _ = entry["price"]
    return round(amount, 2) if currency == "USD" else None


def model_name(old_pn: str, band: str) -> str:
    e = UNIVERSAL_EXHAUSTS[old_pn]
    return f"{e['product']} ({FIT}; {BAND_LABEL[band]})"


def description(old_pn: str, band: str) -> str:
    e = UNIVERSAL_EXHAUSTS[old_pn]
    return f"Universal slip-on ({FIT}): {e['fits']}, {BAND_LABEL[band]}"


def fitment_rules(old_pn: str, band: str) -> dict:
    e = UNIVERSAL_EXHAUSTS[old_pn]
    return {
        "tier": "family",
        "match": {**json.loads(json.dumps(e["match"])), BAND_KEY: band},
        "description": description(old_pn, band),
    }


def band_params(
    params: dict[str, dict | None], band: str, mass_delta_kg: float | None = None
) -> dict[str, dict | None]:
    """The row's three param dicts with its band's gain and the entry's mass
    change (any other value kept)."""
    out = sourced_params(params, BAND_GAIN[band][0])
    if mass_delta_kg is not None:
        out["param_deltas"] = {**(out["param_deltas"] or {}), _MASS: mass_delta_kg}
    return out


def specifications(old_specs: dict, old_pn: str, band: str, params: dict) -> dict:
    e = UNIVERSAL_EXHAUSTS[old_pn]
    specs = dict(old_specs or {})
    for key in e["drop_specs"]:
        specs.pop(key, None)
    for key in ("power_source", "gain_basis", REPLACED_KEY, SPLIT_KEY):
        specs.pop(key, None)
    specs.update(e["specs"])
    specs["type"] = "slip_on"
    specs["fit"] = FIT
    specs["maker_part_number"] = e["code"]
    specs[BAND_KEY] = band
    specs["price_printed"] = "{} {:.2f} ({})".format(
        e["price"][1], e["price"][0], e["price"][2]
    )
    source = BAND_GAIN[band][1]
    if source:
        specs["power_source"] = source
    else:
        specs["gain_basis"] = BETWEEN_BASIS
    was = {
        "part_number": old_pn,
        "brand": e["was"]["brand"],
        "model_name": e["was"]["model_name"],
        "reason": e["was"]["reason"],
        "audit": SECTION,
    }
    if e["bands"][band] == old_pn:
        specs[REPLACED_KEY] = was
    else:
        specs[SPLIT_KEY] = {**was, "band": band}
    row = {
        "specifications": specs,
        **{k: params[k] for k in _PARAMS},
    }
    return marked_specs(row)


def _row_values(old_pn: str, band: str, specs_json, params: dict) -> dict:
    e = UNIVERSAL_EXHAUSTS[old_pn]
    out = band_params(params, band, e["mass_delta_kg"])
    inr = price_inr(e)
    return {
        "part_number": e["bands"][band],
        "brand": e["brand"],
        "model_name": model_name(old_pn, band),
        "fitment_rules": json.dumps(fitment_rules(old_pn, band)),
        "fitment_notes": description(old_pn, band),
        "specifications": json.dumps(
            specifications(_loads(specs_json), old_pn, band, out)
        ),
        **{k: (json.dumps(out[k]) if out[k] else None) for k in _PARAMS},
        "price_inr": inr,
        "mrp_inr": inr,
        "price_usd": price_usd(e),
        "retailer": e["retailer"],
        "retailer_url": e["retailer_url"],
        "availability": AVAILABILITY,
        "last_price_check": PRICE_CHECKED,
    }


# columns a band row is written with, and the ones holding JSON
_KEYS: tuple[str, ...] = (
    "brand",
    "model_name",
    "fitment_rules",
    "fitment_notes",
    "specifications",
    *_PARAMS,
    "price_inr",
    "mrp_inr",
    "price_usd",
    "retailer",
    "retailer_url",
    "availability",
    "last_price_check",
)
_JSON_KEYS = frozenset({"fitment_rules", "specifications", *_PARAMS})


def _same(key: str, a, b) -> bool:
    return _loads(a) == _loads(b) if key in _JSON_KEYS else a == b


_COLS = (
    "category_id, brand, model_name, part_number, fitment_rules, "
    "fitment_universal, fitment_notes, specifications, param_overrides, "
    "param_deltas, param_multipliers, price_inr, price_usd, mrp_inr, retailer, "
    "retailer_url, availability, estimated_delivery_days, last_price_check"
)


def apply_universal_exhausts(conn, *, min_id: int = 0, dry_run: bool = False) -> dict:
    """Write each row of ``UNIVERSAL_EXHAUSTS`` as its universal part, one row
    per power band.

    The row with the old part number becomes the band its part number holds;
    every other band row is added as a copy of it when missing and rewritten
    otherwise. Only rows with ``id > min_id`` are touched (a seed on a
    populated catalog passes its protected-id ceiling). Idempotent. Returns
    ``{"changed", "added", "unchanged", "missing"}`` (part numbers).
    """
    changed, added, unchanged, missing = [], [], [], []
    for old_pn, e in UNIVERSAL_EXHAUSTS.items():
        src = conn.execute(
            "SELECT id, category_id, fitment_universal, specifications, "
            "param_overrides, param_deltas, param_multipliers, "
            "estimated_delivery_days FROM parts WHERE part_number = ?",
            (old_pn,),
        ).fetchone()
        if src is None:
            missing.append(old_pn)
            continue
        if src[0] <= min_id:
            continue
        (src_id, cat, universal, specs_json, *param_json, days) = src
        params = dict(zip(_PARAMS, (_loads(v) or None for v in param_json)))
        for band, pn in e["bands"].items():
            values = _row_values(old_pn, band, specs_json, params)
            row = conn.execute(
                f"SELECT id, {', '.join(_KEYS)} FROM parts WHERE part_number = ?",
                (pn,),
            ).fetchone()
            if row is None:
                added.append(pn)
                if dry_run:
                    continue
                conn.execute(
                    f"INSERT INTO parts ({_COLS}) VALUES "
                    "(?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                    (
                        cat,
                        values["brand"],
                        values["model_name"],
                        pn,
                        values["fitment_rules"],
                        universal,
                        values["fitment_notes"],
                        values["specifications"],
                        values["param_overrides"],
                        values["param_deltas"],
                        values["param_multipliers"],
                        values["price_inr"],
                        values["price_usd"],
                        values["mrp_inr"],
                        values["retailer"],
                        values["retailer_url"],
                        AVAILABILITY,
                        days,
                        PRICE_CHECKED,
                    ),
                )
                continue
            current = dict(zip(_KEYS, row[1:]))
            if all(_same(k, current[k], values[k]) for k in _KEYS):
                unchanged.append(pn)
                continue
            changed.append(pn)
            if dry_run:
                continue
            conn.execute(
                "UPDATE parts SET "
                + ", ".join(f"{k}=?" for k in _KEYS)
                + ", updated_at=CURRENT_TIMESTAMP WHERE id=?",
                (*(values[k] for k in _KEYS), row[0]),
            )
    if not dry_run:
        conn.commit()
    return {
        "changed": changed,
        "added": added,
        "unchanged": unchanged,
        "missing": missing,
    }
