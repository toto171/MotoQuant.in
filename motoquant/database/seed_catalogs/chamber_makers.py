"""
MotoQuant — two-stroke chamber rows that name the maker who sells them
=======================================================================

The December 2026 mod audit (``reports/mod_audit_2026_12.md``, sections 33
and 34) searched every row of the two-stroke catalog (``two_stroke.py``) for
the product it names. Eight expansion-chamber rows named a product that two
independent searches did not find. The maker's own site was then read for
each, since small chamber makers are thinly indexed:

* Higgspeed (Blackpool, UK) does sell chambers for the Kawasaki H2 of
  1972-1975, so ``HIG-KAW-H2-750`` names a real product and stays as it is.
* Six rows named a maker that sells no chamber for the bike. Each is now the
  chamber a maker or dealer page lists for that bike, read once by the audit
  and again by a reader given only the url (``scripts/mod_evidence_2026_12.json``,
  "chamber_makers"). A row fits only the catalog bikes its page names.
* The Yezdi 250 Classic row names JollyMoto, which sells no Jawa or Yezdi
  exhaust, and no maker was found for the bike. It is removed
  (``phantom_parts.py``).

Four catalog bikes are left with no exhaust row because no chamber was found
for them on any maker's or dealer's page: the RZV500R (JL's RZ/RD500 page
does not name it), the RX100, the RX135 (Tyga's chamber is listed for the
RX-Z 135 only) and the Yezdi 250 Classic.

A replacement keeps the row's power, torque and mass figures as shipped.
They were never measured, so they stay marked unsourced (``value_sources.py``)
and inside the largest measured chamber gain on every bike the row now fits
(``chamber_bound.py``). Two rows were capped there on a bike they no longer
fit (the RZV500R, the RX100). Capped again on their new smallest bike they
would gain more than they did, with nothing measured behind it, so they keep
the capped figures and leave the cap list; the figures they were written with
are kept in ``replaced_from["kept_cap"]``. The row's catalog id stays; its
part number, maker, name, fitment, price and retailer change, and what it was
written as is kept in ``specifications["replaced_from"]``.

Section 37 read the last two chamber rows. The Arrow row named one set of
chambers for three 250 twins (RS250, RGV250 VJ22, NSR250 MC21); Arrow sells
only silencers for them. Tyga's own shop sells a GP-style chamber set for
each, so the Arrow row is now Tyga's RS250 set and two rows are added for the
VJ22 and MC21 sets (``SPLIT_CHAMBERS``), each with the Arrow row's figures,
unsourced, and fitting its one bike. The Tyga NS400R row is removed: Tyga
sells only silencers for that bike and no maker's chamber was found, so the
NS400R joins the bikes with no exhaust row.

Prices are the page's printed price converted at the exchange-rates.org rates
of 15 December 2026 and passed through the landed-cost helper as imports
(``pricing_refresh.estimate_landing_cost_inr``).
"""

from __future__ import annotations

import json

from ..pricing_refresh import estimate_landing_cost_inr

# exchange-rates.org converter pages, read 15 December 2026
FX_TO_INR: dict[str, float] = {"USD": 91.984, "EUR": 98.881, "MYR": 22.013}
PRICE_CHECKED = "2026-12-15"
AVAILABILITY = "import_only"
REPLACED_KEY = "replaced_from"
SPLIT_KEY = "split_from"
BOUND_KEY = "bounded"  # chamber_bound.BOUND_KEY
SECTION = "mod audit section 34"
SECTION_37 = "mod audit section 37"

# old part number -> the product the row is now
CHAMBER_MAKERS: dict[str, dict] = {
    "TYG-RD500-QUAD": {
        "was": {
            "brand": "Tyga Performance",
            "model_name": "Tyga Expansion Chambers RD500LC / RZV500R",
            "reason": "Tyga lists no product for the RD500LC, RZV500R or RZ500",
        },
        "part_number": "JL-CY180GP",
        "brand": "JL Exhausts",
        "model_name": "Mild Steel GP Style Exhausts RZ/RD500",
        "fits_text": "Will fit all Yamaha RZ/RD500 1984-1986",
        "models": ["RD500LC (1984-1986)"],
        "price": (1141.00, "EUR", "ex VAT"),
        "retailer": "JL Exhausts (Czech Republic)",
        "retailer_url": (
            "https://www.jl-exhausts.com/"
            "yamaha-rz500-mild-steel-gp-style-exhausts-1534-p.asp"
        ),
        "specs": {"material": "mild_steel", "product_code": "CY180GP"},
        # section 23's cap on the RZV500R (64 hp); x1.163 on the RD500LC
        "param_deltas": {
            "engine.peak_power_hp": 14.16,
            "engine.peak_torque_nm": 6.44,
        },
        "kept_cap": {
            "smallest_bike_was": "RZV500R (Japan) (1984-1986)",
            "written": {"engine.peak_power_hp": 22, "engine.peak_torque_nm": 10},
        },
        "description": (
            "Jim Lomas GP-style chambers (CY180GP) for the Yamaha RZ/RD500 "
            "1984-1986 V4 two-stroke"
        ),
    },
    "JM-YAM-RX-100-135": {
        "was": {
            "brand": "Jolly Moto",
            "model_name": "Chambers RX100 / RX135 / RXZ",
            "reason": "JollyMoto lists no Yamaha RX exhaust",
        },
        "part_number": "TYGA-EXCS-0050",
        "brand": "Tyga Performance",
        "model_name": "Stainless Steel Exhaust Chamber Kit RX-Z 135",
        "fits_text": "YAMAHA RX-Z 135",
        "models": ["RXZ135 (Malaysia) (1985-2000)"],
        "price": (2464.83, "MYR", "as listed"),
        "retailer": "Webike Malaysia",
        "retailer_url": "https://www.webike.my/products/25945310.html",
        "specs": {"material": "stainless_steel", "product_code": "EXCS-0050"},
        # section 23's cap on the RX100 (11 hp); x1.162 on the RX-Z 135
        "param_deltas": {
            "engine.peak_power_hp": 2.43,
            "engine.peak_torque_nm": 1.22,
        },
        "kept_cap": {
            "smallest_bike_was": "RX100 (1985-1996)",
            "written": {"engine.peak_power_hp": 4, "engine.peak_torque_nm": 2},
        },
        "description": (
            "Tyga stainless chamber kit (EXCS-0050) for the Yamaha RX-Z 135 "
            "single-cylinder two-stroke"
        ),
    },
    "DEP-S7-RS125": {
        "was": {
            "brand": "DEP Pipes",
            "model_name": "DEP S7 Expansion Chamber Aprilia RS125",
            "reason": "DEP sells off-road pipes; no RS125 chamber and no 'S7'",
        },
        "part_number": "GIA-PACK00938",
        "brand": "Giannelli",
        "model_name": "Exhaust Line Aprilia RS 125 (1995-2011), aluminium",
        "fits_text": (
            "RS 125 2T (1995 to 1998), (1999 to 2005), (2006 to 2008), (2009 to 2011)"
        ),
        "models": None,
        "price": (321.50, "EUR", "as listed"),
        "retailer": "50factory (France)",
        "retailer_url": (
            "https://en.50factory.com/parts%20news/"
            "81819-exhaust-aprilia-rs-125-1995-a-2011-giannelli-aluminium.html"
        ),
        "specs": {
            "material": None,
            "silencer": "aluminium",
            "product_code": "PACK00938",
        },
        "description": (
            "Giannelli chamber and aluminium silencer (PACK00938) for the "
            "Aprilia RS 125 two-stroke, 1995-2011"
        ),
    },
    "TYG-KAW-KR1S": {
        "was": {
            "brand": "Tyga Performance",
            "model_name": "Tyga Expansion Chambers KR-1S",
            "reason": "Tyga's Kawasaki range has no KR-1S",
        },
        "part_number": "JOLLY-JK0950SS",
        "brand": "Jollymoto",
        "model_name": "KR1S 250 1991-92 Exhausts",
        "fits_text": "Will fit all Kawasaki KR1S 250cc",
        "models": None,
        "price": (748.00, "EUR", "ex VAT"),
        "retailer": "JL Exhausts (Czech Republic)",
        "retailer_url": (
            "https://www.jl-exhausts.com/"
            "kawasaki-kr1s-250-1991-92-jollymoto-exhausts-8905-p.asp"
        ),
        "specs": {"material": "mild_steel", "product_code": "JK0950SS"},
        "description": (
            "Jollymoto chambers (JK0950SS) for the Kawasaki KR-1S 250 "
            "parallel-twin two-stroke"
        ),
    },
    "MC-SUZ-RG500": {
        "was": {
            "brand": "Moto Carrera",
            "model_name": "Quad Pipes RG500 Gamma",
            "reason": "no exhaust maker 'Moto Carrera' found",
        },
        "part_number": "JOLLY-JS0600SS",
        "brand": "Jollymoto",
        "model_name": "RG500 Gamma STD Exhausts",
        "fits_text": "Will fit all models of Suzuki RG500/400 1985-87",
        "models": None,
        "price": (1233.00, "EUR", "ex VAT"),
        "retailer": "JL Exhausts (Czech Republic)",
        "retailer_url": (
            "https://www.jl-exhausts.com/"
            "suzuki-rg500-gamma-std-jollymoto-exhausts-8900-p.asp"
        ),
        "specs": {"material": "mild_steel", "product_code": "JS0600SS"},
        "description": (
            "Jollymoto chambers (JS0600SS) for the Suzuki RG500 Gamma "
            "square-four two-stroke, 1985-87"
        ),
    },
    "MAC-GT750-TRIPLE": {
        "was": {
            "brand": "MAC Exhaust",
            "model_name": "MAC 3-into-3 Expansion Chambers GT750",
            "reason": "MAC sells no GT750 chambers",
        },
        "part_number": "DLK-PR2809",
        "brand": "Delkevic",
        "model_name": "GT750 74-77 Full 3-3 Chrome Expansion Chambers",
        "fits_text": "Suzuki GT750L, GT750M, GT750A, GT750B (1974-1977)",
        "models": None,
        "price": (869.99, "USD", "as listed"),
        "retailer": "Delkevic US",
        "retailer_url": (
            "https://delkevic.com/"
            "full-chrome-expansion-chamber-exhaust-system-to-fit-gt750-1974-1977"
        ),
        "specs": {"material": "chrome_plated_steel", "product_code": "PR2809"},
        "description": (
            "Delkevic 3-into-3 chrome chambers (PR2809) for the Suzuki GT750 "
            "water-cooled triple, 1974-77 (L, M, A, B)"
        ),
    },
    "ARR-GP250-PIPE": {
        "section": SECTION_37,
        "was": {
            "brand": "Arrow",
            "model_name": "Arrow Expansion Chambers RS250 / RGV250 / NSR250",
            "reason": (
                "Arrow sells silencers, no chambers, for the RS250, RGV250 and NSR250"
            ),
        },
        "part_number": "TYGA-EXCS-0008",
        "brand": "Tyga Performance",
        "model_name": "Set Exhausts GP Style Stainless Steel, Aprilia RS250",
        "fits_text": "Set exhausts GP style stainless steel, Aprilia RS250",
        "models": ["RS250 (1995-2002)"],
        "price": (723.57, "EUR", "ex VAT"),
        "retailer": "Tyga Performance web shop",
        "retailer_url": (
            "https://tygaeurope.com/product/"
            "set-exhausts-gp-style-stainless-steel-aprilia-rs250/"
        ),
        "specs": {
            "material": "stainless_steel",
            "product_code": "EXCS-0008",
            "silencers": "not included: two sold separately",
        },
        "description": (
            "Tyga GP-style stainless chamber set (EXCS-0008) for the Aprilia "
            "RS250 two-stroke V-twin; silencers sold separately"
        ),
    },
}

# Catalog bikes no maker's or dealer's page lists a chamber for (manufacturer
# and model name, as the coverage tests print them). They have no exhaust row.
NO_CHAMBER_BIKES: frozenset[str] = frozenset(
    {
        "Yamaha RZV500R (Japan) (1984-1986)",
        "Yamaha RX100 (1985-1996)",
        "Yamaha RX135 (5-speed India) (1997-2005)",
        "Yezdi 250 Classic (1978-1996)",
        "Honda NS400R (1985-1987)",
    }
)

# Section 37: chambers added where the Arrow row's other bikes each have a
# real set. new part number -> the product, with the row whose figures it
# takes (``SPLIT_KEY``). Each fits the one bike its page names.
SPLIT_CHAMBERS: dict[str, dict] = {
    "TYGA-EXCS-0010": {
        "from": "ARR-GP250-PIPE",
        "part_number": "TYGA-EXCS-0010",
        "brand": "Tyga Performance",
        "model_name": "Set Exhausts GP Style Stainless Steel, Suzuki RGV 250 VJ22",
        "fits_text": "Set exhausts GP style stainless steel, Suzuki RGV 250 VJ22",
        "models": ["RGV250 Gamma (1991-1996)"],
        "price": (723.57, "EUR", "ex VAT"),
        "retailer": "Tyga Performance web shop",
        "retailer_url": (
            "https://tygaeurope.com/product/"
            "set-exhausts-gp-style-stainless-steel-suzuki-rgv-250-vj22/"
        ),
        "specs": {
            "material": "stainless_steel",
            "product_code": "EXCS-0010",
            "silencers": "not included: two sold separately",
        },
        "description": (
            "Tyga GP-style stainless chamber set (EXCS-0010) for the Suzuki "
            "RGV250 VJ22 two-stroke V-twin; silencers sold separately"
        ),
    },
    "TYGA-EXCS-0006A": {
        "from": "ARR-GP250-PIPE",
        "part_number": "TYGA-EXCS-0006A",
        "brand": "Tyga Performance",
        "model_name": "Set Exhaust GP Style Stainless Steel, Honda NSR250 MC21",
        "fits_text": "Set exhaust Gp style stainless steel, Honda NSR250 MC21",
        "models": ["NSR250R SP (1990-1993)"],
        "price": (793.04, "EUR", "ex VAT"),
        "retailer": "Tyga Performance web shop",
        "retailer_url": (
            "https://tygaeurope.com/product/"
            "set-exhaust-gp-style-stainless-steel-honda-nsr250-mc21/"
        ),
        "specs": {
            "material": "stainless_steel",
            "product_code": "EXCS-0006A",
            "silencers": "not included: two sold separately",
        },
        "description": (
            "Tyga GP-style stainless chamber set (EXCS-0006A) for the Honda "
            "NSR250 MC21 two-stroke V-twin; silencers sold separately"
        ),
    },
}

# new part number -> the part number the row was written with
NEW_PART_NUMBERS: dict[str, str] = {
    e["part_number"]: old for old, e in CHAMBER_MAKERS.items()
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
    e = CHAMBER_MAKERS[old_pn]
    out = {
        "part_number": old_pn,
        "brand": e["was"]["brand"],
        "model_name": e["was"]["model_name"],
        "reason": e["was"]["reason"],
        "audit": e.get("section", SECTION),
    }
    if e.get("kept_cap"):
        # the figures the row was written with, and the bike it was capped on
        out["kept_cap"] = json.loads(json.dumps(e["kept_cap"]))
    return out


def param_deltas(old_deltas: dict, old_pn: str) -> dict:
    """The row's figures: as shipped, with a kept cap written in."""
    deltas = dict(old_deltas or {})
    deltas.update(CHAMBER_MAKERS[old_pn].get("param_deltas") or {})
    return deltas


def fitment_rules(old_rules: dict, entry: dict) -> dict:
    """The row's rule, narrowed to the models its page names."""
    rules = json.loads(json.dumps(old_rules or {}))
    match = rules.setdefault("match", {})
    if entry["models"]:
        match["models"] = list(entry["models"])
    rules["description"] = entry["description"]
    return rules


def split_from(new_pn: str) -> dict:
    """What a chamber added in section 37 takes its figures from."""
    e = SPLIT_CHAMBERS[new_pn]
    src = CHAMBER_MAKERS[e["from"]]
    return {
        "part_number": e["from"],
        "brand": src["was"]["brand"],
        "model_name": src["was"]["model_name"],
        "reason": (
            "the row named one chamber set for three bikes; each bike's real "
            "set is its own row"
        ),
        "renamed_to": src["part_number"],
        "audit": SECTION_37,
    }


def _product_specs(specs: dict, e: dict) -> dict:
    # a kept cap is recorded in replaced_from, not held as a cap to redo
    specs.pop(BOUND_KEY, None)
    # a printed weight is not given for every product, and the pages that
    # print one disagree with themselves: no catalogued guess is kept
    specs.pop("weight_kg", None)
    for key, value in e["specs"].items():
        # None drops a catalogued guess the page does not print
        if value is None:
            specs.pop(key, None)
        else:
            specs[key] = value
    specs["price_printed"] = "{} {:.2f} ({})".format(
        e["price"][1], e["price"][0], e["price"][2]
    )
    return specs


def specifications(old_specs: dict, old_pn: str) -> dict:
    specs = _product_specs(dict(old_specs or {}), CHAMBER_MAKERS[old_pn])
    specs[REPLACED_KEY] = replaced_from(old_pn)
    return specs


def split_specifications(source_specs: dict, new_pn: str) -> dict:
    """The added row's specs: the source row's, as its own product."""
    specs = dict(source_specs or {})
    specs.pop(REPLACED_KEY, None)
    specs = _product_specs(specs, SPLIT_CHAMBERS[new_pn])
    specs[SPLIT_KEY] = split_from(new_pn)
    return specs


def seed_entry(part: dict) -> dict:
    """The seed's dict for a row written as ``part``: the product its maker
    sells, with the figures ``part`` was written with (``two_stroke.py``)."""
    old_pn = part["part_number"]
    e = CHAMBER_MAKERS[old_pn]
    out = dict(part)
    out.update(
        part_number=e["part_number"],
        brand=e["brand"],
        model_name=e["model_name"],
        specs=specifications(part.get("specs"), old_pn),
        param_deltas=param_deltas(part.get("param_deltas"), old_pn),
        fitment_rules=fitment_rules(part.get("fitment_rules"), e),
        price_inr=price_inr(e),
        mrp_inr=price_inr(e),
        availability=AVAILABILITY,
        retailer=e["retailer"],
    )
    return out


def split_entry(part: dict, new_pn: str) -> dict:
    """The seed's dict for a chamber added in section 37: the product its
    page names, with the figures of ``part``, the row it was split from."""
    e = SPLIT_CHAMBERS[new_pn]
    if part["part_number"] != e["from"]:
        raise ValueError(f"{new_pn} is split from {e['from']}")
    out = dict(part)
    out.update(
        part_number=e["part_number"],
        brand=e["brand"],
        model_name=e["model_name"],
        specs=split_specifications(part.get("specs"), new_pn),
        param_deltas=param_deltas(part.get("param_deltas"), e["from"]),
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


def apply_chamber_makers(conn, *, dry_run: bool = False) -> dict:
    """Turn each row in ``CHAMBER_MAKERS`` into the product its maker sells.

    Matches by the old part number, so a second run changes nothing. Then
    adds each row of ``SPLIT_CHAMBERS`` that is not there yet, as a copy of
    the row it was split from. Returns ``{"changed", "added", "unchanged",
    "missing"}``.
    """
    changed, added, unchanged, missing = [], [], [], []
    for old_pn, e in CHAMBER_MAKERS.items():
        rows = conn.execute(
            "SELECT id, fitment_rules, specifications, param_deltas FROM parts "
            "WHERE part_number = ?",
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
        for row_id, rules_json, specs_json, deltas_json in rows:
            rules = fitment_rules(_loads(rules_json), e)
            inr = price_inr(e)
            conn.execute(
                "UPDATE parts SET part_number=?, brand=?, model_name=?, "
                "fitment_rules=?, fitment_notes=?, specifications=?, "
                "param_deltas=?, "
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
                    json.dumps(param_deltas(_loads(deltas_json), old_pn)),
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
    for new_pn, e in SPLIT_CHAMBERS.items():
        if conn.execute(
            "SELECT 1 FROM parts WHERE part_number = ?", (new_pn,)
        ).fetchone():
            unchanged.append(new_pn)
            continue
        src = None
        for pn in (CHAMBER_MAKERS[e["from"]]["part_number"], e["from"]):
            src = conn.execute(
                "SELECT category_id, fitment_rules, fitment_universal, "
                "specifications, param_overrides, param_deltas, "
                "param_multipliers, estimated_delivery_days "
                "FROM parts WHERE part_number = ?",
                (pn,),
            ).fetchone()
            if src:
                break
        if src is None:
            missing.append(new_pn)
            continue
        added.append(new_pn)
        if dry_run:
            continue
        (cat, rules_json, universal, specs_json, overrides, deltas_json,
         multipliers, days) = src  # fmt: skip
        inr = price_inr(e)
        conn.execute(
            "INSERT INTO parts (category_id, brand, model_name, part_number, "
            "fitment_rules, compatible_bikes, fitment_universal, fitment_notes, "
            "specifications, param_overrides, param_deltas, param_multipliers, "
            "price_inr, price_usd, mrp_inr, retailer, retailer_url, "
            "availability, estimated_delivery_days, last_price_check) "
            "VALUES (?, ?, ?, ?, ?, NULL, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                cat,
                e["brand"],
                e["model_name"],
                new_pn,
                json.dumps(fitment_rules(_loads(rules_json), e)),
                universal,
                e["description"],
                json.dumps(split_specifications(_loads(specs_json), new_pn)),
                overrides,
                json.dumps(param_deltas(_loads(deltas_json), e["from"])),
                multipliers,
                inr,
                price_usd(e),
                inr,
                e["retailer"],
                e["retailer_url"],
                AVAILABILITY,
                days,
                PRICE_CHECKED,
            ),
        )
    if not dry_run:
        conn.commit()
    return {
        "changed": changed,
        "added": added,
        "unchanged": unchanged,
        "missing": missing,
    }
