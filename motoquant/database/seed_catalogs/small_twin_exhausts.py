"""
MotoQuant — real slip-ons for three small twins (Dec 2026)
==========================================================

The December 2026 mod audit (``reports/mod_audit_2026_12.md``, section 41)
removed Austin Racing's "Racing 250cc Slip-On", a row that fitted every
four-stroke of 240-320 cc: Austin Racing sells a 250 cc exhaust for one of
those 42 bikes (``phantom_parts.py``). Three small twins had no other exhaust
row, and the catalog keeps at least one exhaust for every bike
(``tests/test_catalog_integration.py``). Each gets the slip-on its maker or a
dealer lists for it by name:

* Kawasaki Ninja 300: LeoVince LV-10 black stainless slip-on 15205BU, USD
  339.95 at Cycle Gear (in stock), listed for the Ninja 300 2013-2017.
* Kawasaki Versys-X 300: Yoshimura R-77 stainless slip-on 14360BJ520, USD 519
  on Yoshimura's own shop, listed for the Versys-X 300 2017-2022; Yoshimura
  prints a 4 lb (1.8 kg) saving over the stock exhaust.
* Hyosung GT250R: Two Brothers Racing M-2 flange-on 005-2160405V-S, Rs 38,000
  at Moto Central (sold out), listed for the GT250R 2007-2015. It bolts to
  the stock flange and replaces the canister, so it is a slip-on here.

All three bikes make 28-39 hp, so each row carries the measured small-bike
exhaust gain (``exhaust_class.SMALL_EXHAUST_GAIN``, x1.053), as every other
exhaust on a bike up to 50.4 hp does. Only the Yoshimura row writes a mass
change, the one its maker prints. Each row fits its named bike only
(fitment key ``models``). ``tests/test_small_twin_exhausts.py`` holds the
rows.
"""

from __future__ import annotations

import json

from ..pricing_refresh import estimate_landing_cost_inr
from .chamber_makers import FX_TO_INR
from .class_gain import sourced_params
from .exhaust_class import SMALL_EXHAUST_GAIN, SMALL_POWER_SOURCE
from .value_sources import marked_specs

SECTION = "mod audit section 41"
PRICE_CHECKED = "2026-12-16"
CATEGORY = "exhaust"

_MASS = "chassis.dry_mass_kg"
_PARAMS = ("param_overrides", "param_deltas", "param_multipliers")

# part number -> the product, the bike it is listed for and the page read
SMALL_TWIN_EXHAUSTS: dict[str, dict] = {
    "LV-15205BU": {
        "brand": "LeoVince",
        "model_name": "LV-10 Black Stainless Slip-On — Ninja 300",
        "code": "15205BU",
        "manufacturer": "Kawasaki",
        "models": ("Ninja 300 (2013-2024)",),
        "fits": (
            "LeoVince LV-10 black stainless slip-on 15205BU: Kawasaki Ninja "
            "300 2013-2017 (Cycle Gear's fitment list; the catalog row's later "
            "years are the same bike sold on in India)"
        ),
        "price": (339.95, "USD", "Cycle Gear, in stock, 16 Dec 2026"),
        "availability": "import_only",
        "retailer": "LeoVince via Cycle Gear",
        "retailer_url": (
            "https://www.cyclegear.com/parts/"
            "leovince-lv-10-slip-on-exhaust-kawasaki-ninja-300-2013-2017"
        ),
        "specs": {"material": "stainless_steel"},
        "mass_delta_kg": None,
        "weight_source": None,
    },
    "YOSH-14360BJ520": {
        "brand": "Yoshimura",
        "model_name": "R-77 Stainless Slip-On — Versys-X 300",
        "code": "14360BJ520",
        "manufacturer": "Kawasaki",
        "models": ("Versys-X 300 (2017-2024)",),
        "fits": (
            "Yoshimura R-77 stainless slip-on 14360BJ520: Kawasaki Versys-X "
            "300 2017-2022 (Yoshimura's fitment list; its title says 17-23)"
        ),
        "price": (519.00, "USD", "yoshimura-rd.com, 16 Dec 2026"),
        "availability": "import_only",
        "retailer": "Yoshimura R&D web shop",
        "retailer_url": (
            "https://www.yoshimura-rd.com/products/"
            "kawasaki-versys-x-300-exhaust-system-14360bj520"
        ),
        "specs": {"material": "stainless_steel"},
        # "knocked 4lbs off from the stock unit" (maker page)
        "mass_delta_kg": -1.8,
        "weight_source": (
            "Yoshimura prints a 4 lb saving over the stock exhaust "
            "(14360BJ520 page, mod audit Dec 2026)"
        ),
    },
    "TBR-005-2160405V-S": {
        "brand": "Two Brothers Racing",
        "model_name": "M-2 Flange-On Slip-On — GT250R",
        "code": "005-2160405V-S",
        "manufacturer": "Hyosung",
        "models": ("GT250R (2008-2016)",),
        "fits": (
            "Two Brothers Racing M-2 flange-on 005-2160405V-S: Hyosung GT250R "
            "2007-2015 (Moto Central's listing; Two Brothers' fitting sheet "
            "names the GT250R without years)"
        ),
        "price": (38000.00, "INR", "Moto Central, sold out, 16 Dec 2026"),
        "availability": "order",
        "retailer": "Moto Central (Two Brothers dealer)",
        "retailer_url": (
            "https://motocentral.in/products/"
            "two-brothers-racing-hyosung-gt250r-m2-flange-on-system-07-15-"
            "005-2160405v-s"
        ),
        "specs": {"material": "aluminium", "mount": "flange-on"},
        "mass_delta_kg": None,
        "weight_source": None,
    },
}


def _loads(v):
    if not v:
        return {}
    return json.loads(v) if isinstance(v, str) else dict(v)


def price_inr(entry: dict) -> float:
    """The page's price in rupees: an Indian shop's price as printed, a US
    price landed in India."""
    amount, currency, _ = entry["price"]
    if currency == "INR":
        return round(amount, 2)
    return estimate_landing_cost_inr(
        amount * FX_TO_INR[currency],
        retailer=entry["retailer"],
        availability=entry["availability"],
    )


def price_usd(entry: dict) -> float | None:
    amount, currency, _ = entry["price"]
    return round(amount, 2) if currency == "USD" else None


def fitment_rules(pn: str) -> dict:
    e = SMALL_TWIN_EXHAUSTS[pn]
    return {
        "tier": "family",
        "match": {
            "manufacturers": [e["manufacturer"]],
            "stroke_type": 4,
            "models": list(e["models"]),
        },
        "description": e["fits"],
    }


def params(pn: str) -> dict[str, dict | None]:
    """The row's three param dicts: the small-bike class gain, and the mass
    change its maker prints, if any."""
    e = SMALL_TWIN_EXHAUSTS[pn]
    base = {"param_deltas": None, "param_overrides": None, "param_multipliers": None}
    if e["mass_delta_kg"] is not None:
        base["param_deltas"] = {_MASS: e["mass_delta_kg"]}
    return sourced_params(base, SMALL_EXHAUST_GAIN)


def specifications(pn: str) -> dict:
    e = SMALL_TWIN_EXHAUSTS[pn]
    amount, currency, where = e["price"]
    specs = {
        "type": "slip_on",
        **e["specs"],
        "maker_part_number": e["code"],
        "price_printed": f"{currency} {amount:.2f} ({where})",
        "power_source": SMALL_POWER_SOURCE,
        "added": {
            "audit": SECTION,
            "reason": (
                "the bike's only exhaust row was Austin Racing's 250 cc "
                "slip-on, removed as a phantom"
            ),
        },
    }
    if e["weight_source"]:
        specs["weight_source"] = e["weight_source"]
    return marked_specs({"specifications": specs, **params(pn)})


def row_values(pn: str) -> dict:
    e = SMALL_TWIN_EXHAUSTS[pn]
    p = params(pn)
    inr = price_inr(e)
    return {
        "brand": e["brand"],
        "model_name": e["model_name"],
        "fitment_rules": json.dumps(fitment_rules(pn)),
        "fitment_notes": e["fits"],
        "specifications": json.dumps(specifications(pn)),
        **{k: (json.dumps(p[k]) if p[k] else None) for k in _PARAMS},
        "price_inr": inr,
        "mrp_inr": inr,
        "price_usd": price_usd(e),
        "retailer": e["retailer"],
        "retailer_url": e["retailer_url"],
        "availability": e["availability"],
        "last_price_check": PRICE_CHECKED,
    }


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


def apply_small_twin_exhausts(conn, *, min_id: int = 0, dry_run: bool = False) -> dict:
    """Add each row of ``SMALL_TWIN_EXHAUSTS`` that is missing, and rewrite
    one that differs. Rows with ``id <= min_id`` are left alone (a seed on a
    populated catalog passes its protected-id ceiling). Idempotent. Returns
    ``{"added", "changed", "unchanged"}`` (part numbers).
    """
    added, changed, unchanged = [], [], []
    (cat_id,) = conn.execute(
        "SELECT id FROM parts_categories WHERE name = ?", (CATEGORY,)
    ).fetchone()
    for pn in SMALL_TWIN_EXHAUSTS:
        values = row_values(pn)
        row = conn.execute(
            f"SELECT id, {', '.join(_KEYS)} FROM parts WHERE part_number = ?",
            (pn,),
        ).fetchone()
        if row is None:
            added.append(pn)
            if dry_run:
                continue
            cols = ("category_id", "part_number", "fitment_universal", *_KEYS)
            conn.execute(
                f"INSERT INTO parts ({', '.join(cols)}) "
                f"VALUES ({', '.join('?' for _ in cols)})",
                (cat_id, pn, 0, *(values[k] for k in _KEYS)),
            )
            continue
        if row[0] <= min_id:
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
    return {"added": added, "changed": changed, "unchanged": unchanged}
