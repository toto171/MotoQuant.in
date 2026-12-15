"""
MotoQuant — two-stroke electronics and reed rows that name what the maker sells
================================================================================

The December 2026 mod audit (``reports/mod_audit_2026_12.md``, sections 33
and 35) searched every row of the two-stroke catalog (``two_stroke.py``) for
the product it names. Five rows named a product their maker does not sell
under that name, while the maker does sell a product of the same kind for the
bike:

* Zeeltronic sells no stand-alone RAVE, KIPS or YPVS controller for the
  Aprilia RS 125, the Kawasaki KR-1S or the Yamaha RD500. Its units for those
  bikes are programmable ignitions that also drive the power valve (PDCI-12,
  PCDI-10VT KR1S, PCDI-24VT).
* Vape has no "digital" CDI for the air-cooled Yamaha RD. It sells an
  ignition and charging system for the RD250/350/400, R5 and DS7, and a
  race-only total-loss ignition. The catalog bikes are road bikes, so the row
  is the road unit.
* Boyesen sells no Super Stock reed for the air-cooled RD. Its Power Reeds
  757 are listed for the RD250/350/400 and the RD250/350LC.

Each row was read once by the audit and again by a reader given only the
maker and the bikes (``scripts/mod_evidence_2026_12.json``,
"two_stroke_renames"). A row fits only the catalog bikes its page names. The
Yamaha row was written for the RD500LC, the RZV500R and the TZR250: the
PCDI-24VT is listed for the RD 500 and RZ 500 of 1984-86 only, no page names
the RZV500R, and Zeeltronic's TZR250 3MA unit is another product
(PDCI-11VT), so the row now fits the RD500LC alone.

Section 36 adds two carburettor rows. Each named a "kit" for one bike, but
its maker sells only a universal carb that no page lists for that bike. The
coordinator's rule for these (its call, reversible): a universal part stays
when it is physically installable on the bike's induction and of a sensible
size for the engine, named honestly as the universal part, marked
"universal, adapted fit" and fitting that bike only; otherwise it is a
phantom (``phantom_parts.py``). The Keihin PWK 28 (listed for off-road
two-stroke singles of 80-200 cc) stays for the RS 125, whose stock carb is a
28 mm Dell'Orto; the Mikuni TMX 38 stays for the CR500R, whose stock carb is
a 38 mm Keihin.

A renamed row keeps the power and torque factors it shipped with. They were
never measured, so they stay marked unsourced (``value_sources.py``). The
row's catalog id stays; its part number, name, fitment, price and retailer
change, and what it was written as is kept in
``specifications["replaced_from"]``.

Prices are the page's regular printed price (not a sale price), converted at
the exchange-rates.org rates of 15 December 2026 and passed through the
landed-cost helper as imports (``pricing_refresh.estimate_landing_cost_inr``).
"""

from __future__ import annotations

import json

from ..pricing_refresh import estimate_landing_cost_inr
from .chamber_makers import FX_TO_INR, PRICE_CHECKED

AVAILABILITY = "import_only"
REPLACED_KEY = "replaced_from"
SECTION = "mod audit section 35"

_MRS = "Moto Racing Shop (Italy)"
_MRS_URL = "https://www.motoracingshop.com/en/"

# old part number -> the product the row is now
TWO_STROKE_RENAMES: dict[str, dict] = {
    "ZT-PPV-RAVE": {
        "was": {
            "brand": "Zeeltronic",
            "model_name": "RAVE Controller Aprilia RS125 / RS250",
            "reason": (
                "Zeeltronic sells no stand-alone RAVE controller for the "
                "RS 125; its unit is the PDCI-12 ignition with a RAVE output"
            ),
        },
        "part_number": "ZT-PDCI-12-RS125",
        "brand": "Zeeltronic",
        "model_name": (
            "PDCI-12 Programmable Ignition + Power Valve Controller Aprilia RS 125"
        ),
        "fits_text": (
            "Aprilia RS 125 95-05 (PDCI-12 RS125 95-05 con.); "
            "RS 125 06-10 (PDCI-12 RS125 euro 3 con.)"
        ),
        "models": None,
        "price": (457.32, "EUR", "regular price, 95-05 unit"),
        "retailer": _MRS,
        "retailer_url": (
            _MRS_URL + "zeeltronic-programmable-ignition-controller-aprilia-"
            "rs125-pdci-12-with-connector-plug-and-play-for-model-95-05.html"
        ),
        "specs": {
            "compatible": ["RS125"],
            "controls": ["ignition", "power_valve"],
            "product_code": "PDCI-12",
        },
        "description": (
            "Zeeltronic PDCI-12 programmable ignition with RAVE power-valve "
            "output for the Aprilia RS 125 two-stroke (1995-2005 and Euro 3 "
            "2006-2010 versions)"
        ),
    },
    "ZT-PPV-KIPS": {
        "was": {
            "brand": "Zeeltronic",
            "model_name": "KIPS Controller KR-1S",
            "reason": (
                "Zeeltronic sells no stand-alone KIPS controller; its KR1S "
                "unit is the PCDI-10VT ignition with power-valve actuation"
            ),
        },
        "part_number": "ZT-PCDI-10VT-KR1S",
        "brand": "Zeeltronic",
        "model_name": (
            "PCDI-10VT Programmable Ignition + Power Valve Controller Kawasaki KR1S"
        ),
        "fits_text": "Kawasaki KR1S 1990, 1991, 1992",
        "models": None,
        "price": (391.99, "EUR", "regular price"),
        "retailer": _MRS,
        "retailer_url": (
            _MRS_URL + "zeeltronic-programmable-ignition-power-valve-cdi-"
            "kawasaki-kr1s-pcdi-10k.html"
        ),
        "specs": {
            "controls": ["ignition", "power_valve"],
            "product_code": "PCDI-10VT KR1S",
        },
        "description": (
            "Zeeltronic PCDI-10VT programmable ignition with power-valve "
            "actuation for the Kawasaki KR-1S 250, 1990-92"
        ),
    },
    "ZT-PPV-YPVS": {
        "was": {
            "brand": "Zeeltronic",
            "model_name": "PPV-YZR YPVS Controller RD500LC / TZR250",
            "reason": (
                "Zeeltronic has no PPV-YZR; its RD/RZ500 unit is the "
                "PCDI-24VT and its TZR250 3MA unit the PDCI-11VT"
            ),
        },
        "part_number": "ZT-PCDI-24VT-RD500",
        "brand": "Zeeltronic",
        "model_name": (
            "PCDI-24VT Programmable Ignition + Power Valve Controller Yamaha RD/RZ 500"
        ),
        "fits_text": "Yamaha RD 500 84-86; RZ 500 84-86",
        "models": ["RD500LC (1984-1986)"],
        "price": (450.79, "EUR", "regular price"),
        "retailer": _MRS,
        "retailer_url": (
            _MRS_URL + "zeeltronic-programmable-ignition-power-valve-cdi-"
            "yamaha-rd500-rz500-pcdi-24v.html"
        ),
        "specs": {
            "compatible": ["RD500", "RZ500"],
            "controls": ["ignition", "power_valve"],
            "product_code": "PCDI-24VT",
        },
        "description": (
            "Zeeltronic PCDI-24VT programmable ignition with power-valve "
            "actuation for the Yamaha RD500LC V4 two-stroke, 1984-86"
        ),
    },
    "VAPE-RD-CDI": {
        "was": {
            "brand": "Vape",
            "model_name": "Digital CDI Ignition RD350 / RD400",
            "reason": (
                "Vape sells no digital or programmable RD ignition; its RD "
                "units are an ignition and charging system (71 05 799 00) "
                "and a race-only total-loss ignition (71 02 599)"
            ),
        },
        "part_number": "VAPE-7105799-RD",
        "brand": "Vape",
        "model_name": (
            "CDI Electronic Ignition and Charging System Yamaha RD250/350/400, R5, DS7"
        ),
        "fits_text": "Yamaha RD250/350/400, R5, and DS7",
        "models": None,
        "price": (899.95, "USD", "regular price"),
        "retailer": "Economy Cycle",
        "retailer_url": (
            "https://www.economycycle.com/product/"
            "mzb-cdi-electronic-igntion-for-yamaha-rd250350400r5ds7-street-version/"
        ),
        "specs": {
            "programmable": None,
            "charging_output": "150W/12V",
            "replaces": ["generator", "points", "condenser", "coils", "regulator"],
            "product_code": "71 05 799 00",
        },
        "description": (
            "Vape CDI ignition and 150 W charging system for the air-cooled "
            "Yamaha RD350 and RD400; replaces the generator, points, "
            "condenser, coils and regulator"
        ),
    },
    "KEI-PWK-28-RS125": {
        "section": "mod audit section 36",
        "was": {
            "brand": "Keihin",
            "model_name": "PWK 28 Carb Kit RS125",
            "reason": (
                "Keihin sells no RS 125 kit; the PWK 28 is a universal carb "
                "listed for off-road two-stroke singles of 80-200 cc"
            ),
        },
        "part_number": "KEI-PWK28-UNIV-RS125",
        "brand": "Keihin",
        "model_name": "PWK 28 Flat-Slide Carburettor (universal, adapted fit)",
        "fits_text": "Offroad 2-Stroke Single 80-200cc (motorcycle fitment: N/A)",
        "models": ["RS125 (1995-2012)"],
        "price": (337.00, "USD", "as listed"),
        "retailer": "Dime City Cycles",
        "retailer_url": "https://www.dimecitycycles.com/carburetor-keihin-pwk-28mm.html",
        "specs": {
            "fit": "universal, adapted fit",
            "product_code": "1000-29S-B000",
        },
        "description": (
            "Keihin PWK 28 universal flat-slide carburettor, adapted to the "
            "Aprilia RS 125 two-stroke in place of its 28 mm Dell'Orto"
        ),
    },
    "MIK-TMX-38-CR500": {
        "section": "mod audit section 36",
        "was": {
            "brand": "Mikuni",
            "model_name": "TMX 38 Flat-Slide Carb CR500R",
            "reason": (
                "Mikuni lists no TMX 38 for the CR500R; its 38 mm TMX carbs "
                "are sold for 250 cc race engines and fit no named bike"
            ),
        },
        "part_number": "MIK-TMX38-UNIV-CR500",
        "brand": "Mikuni",
        "model_name": "TMX 38 Flat Slide Carburetor Kit (universal, adapted fit)",
        "fits_text": "no bike named (Mikuni: TM38-27 '38mm TMX Carburetor for 250cc race engines (44mm Spigot)')",
        "models": ["CR500R (1989-2001)"],
        "price": (299.22, "USD", "regular price"),
        "retailer": "Happy Trail",
        "retailer_url": "https://www.happy-trail.com/tmx-flat-slide-carburetor-kit-38mm.html",
        "specs": {
            "fit": "universal, adapted fit",
            "product_code": "TMX38-27-K",
            "spigot_mm": 44,
        },
        "description": (
            "Mikuni TMX 38 flat-slide carburettor kit, adapted to the Honda "
            "CR500R two-stroke in place of its 38 mm Keihin"
        ),
    },
    "BOY-SS-RD-400": {
        "was": {
            "brand": "Boyesen",
            "model_name": "Super Stock Reeds RD350 / RD400",
            "reason": (
                "Boyesen sells no Super Stock reed for the air-cooled RD; "
                "its RD reeds are Power Reeds 757"
            ),
        },
        "part_number": "BOY-PR-757-RD",
        "brand": "Boyesen",
        "model_name": "Power Reeds 757 Yamaha RD250/350/400, RD250/350LC",
        "fits_text": "Yamaha RD250/350/400, RD250/350LC",
        "models": None,
        "price": (69.99, "USD", "as listed, two sets"),
        "retailer": "Economy Cycle",
        "retailer_url": "https://www.economycycle.com/?p=899",
        "specs": {
            "material": None,
            "cage": None,
            "product_code": "757",
        },
        "description": (
            "Boyesen Power Reeds 757 (reed petals for the stock cages) for "
            "the Yamaha RD250/350/400 and RD250/350LC two-strokes"
        ),
    },
}

# new part number -> the part number the row was written with
NEW_PART_NUMBERS: dict[str, str] = {
    e["part_number"]: old for old, e in TWO_STROKE_RENAMES.items()
}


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


def replaced_from(old_pn: str) -> dict:
    e = TWO_STROKE_RENAMES[old_pn]
    return {
        "part_number": old_pn,
        "brand": e["was"]["brand"],
        "model_name": e["was"]["model_name"],
        "reason": e["was"]["reason"],
        "audit": e.get("section", SECTION),
    }


def fitment_rules(old_rules: dict, entry: dict) -> dict:
    """The row's rule, narrowed to the models its page names."""
    rules = json.loads(json.dumps(old_rules or {}))
    match = rules.setdefault("match", {})
    if entry["models"]:
        match["models"] = list(entry["models"])
    rules["description"] = entry["description"]
    return rules


def specifications(old_specs: dict, old_pn: str) -> dict:
    e = TWO_STROKE_RENAMES[old_pn]
    specs = dict(old_specs or {})
    for key, value in e["specs"].items():
        # None drops a catalogued guess the page does not print
        if value is None:
            specs.pop(key, None)
        else:
            specs[key] = json.loads(json.dumps(value))
    specs["price_printed"] = "{} {:.2f} ({})".format(
        e["price"][1], e["price"][0], e["price"][2]
    )
    specs[REPLACED_KEY] = replaced_from(old_pn)
    return specs


def renamed_entry(part: dict) -> dict:
    """The seed's dict for a row written as ``part``: the product its maker
    sells, with the factors ``part`` was written with (``two_stroke.py``)."""
    old_pn = part["part_number"]
    e = TWO_STROKE_RENAMES[old_pn]
    out = dict(part)
    out.update(
        part_number=e["part_number"],
        brand=e["brand"],
        model_name=e["model_name"],
        specs=specifications(part.get("specs"), old_pn),
        fitment_rules=fitment_rules(part.get("fitment_rules"), e),
        price_inr=price_inr(e),
        mrp_inr=price_inr(e),
        availability=AVAILABILITY,
        retailer=e["retailer"],
    )
    return out


def _loads(v):
    if not v:
        return {}
    return json.loads(v) if isinstance(v, str) else dict(v)


def apply_two_stroke_renames(conn, *, dry_run: bool = False) -> dict:
    """Turn each row in ``TWO_STROKE_RENAMES`` into the product its maker sells.

    Matches by the old part number, so a second run changes nothing. Returns
    ``{"changed", "unchanged", "missing"}``.
    """
    changed, unchanged, missing = [], [], []
    for old_pn, e in TWO_STROKE_RENAMES.items():
        rows = conn.execute(
            "SELECT id, fitment_rules, specifications FROM parts WHERE part_number = ?",
            (old_pn,),
        ).fetchall()
        if not rows:
            done = conn.execute(
                "SELECT 1 FROM parts WHERE part_number = ?", (e["part_number"],)
            ).fetchone()
            (unchanged if done else missing).append(old_pn)
            continue
        changed.append(old_pn)
        if dry_run:
            continue
        for row_id, rules_json, specs_json in rows:
            rules = fitment_rules(_loads(rules_json), e)
            inr = price_inr(e)
            conn.execute(
                "UPDATE parts SET part_number=?, brand=?, model_name=?, "
                "fitment_rules=?, fitment_notes=?, specifications=?, "
                "price_inr=?, mrp_inr=?, price_usd=?, retailer=?, "
                "retailer_url=?, availability=?, last_price_check=?, "
                "updated_at=CURRENT_TIMESTAMP WHERE id=?",
                (
                    e["part_number"],
                    e["brand"],
                    e["model_name"],
                    json.dumps(rules),
                    e["description"],
                    json.dumps(specifications(_loads(specs_json), old_pn)),
                    inr,
                    inr,
                    price_usd(e),
                    e["retailer"],
                    e["retailer_url"],
                    AVAILABILITY,
                    PRICE_CHECKED,
                    row_id,
                ),
            )
    if not dry_run:
        conn.commit()
    return {"changed": changed, "unchanged": unchanged, "missing": missing}
