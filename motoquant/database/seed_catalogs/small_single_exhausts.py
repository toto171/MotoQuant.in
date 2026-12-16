"""
MotoQuant — real exhausts for the small singles Daytona's row left without one (Dec 2026)
=========================================================================================

The December 2026 mod audit (``reports/mod_audit_2026_12.md``, section 46)
narrowed Daytona's "TPS Full System SE Asia 150", a product Daytona does not
sell, to the Indonesian Yamaha 150s its GP Taper exhausts are listed for.
Thirty-two bikes were left with no exhaust row
(``maker_lines_daytona.NO_EXHAUST_BIKES``). Section 48 gives each of them the
exhaust its maker or a dealer lists for it by name, one row per real product.
Batch 48a covers the seven European 125s:

* Yamaha YZF-R125 and MT-125: Mivv GP Pro black stainless full system
  Y.067.LXBP, EUR 462.18 incl. VAT at WRS, which lists it for the YZF-R125
  2019-2024 and the MT-125 2020-2024. Mivv's own page names the YZF-R125
  2019-2024 and prints a 2.80 kg saving (stock 5.10 kg, Mivv 2.30 kg).
* Yamaha XSR125: Mivv GP carbon full system Y.075.L2SC, EUR 551.00 before VAT
  on Mivv's page for the XSR 125 2022-2024. No weight printed.
* Suzuki GSX-R125 and GSX-S125: Mivv GP Pro black stainless full system
  S.055.LXBP, EUR 401.54 incl. VAT at WRS, which lists it for both 2017-2020.
  Mivv's own page names the GSX-S 125 and prints a 1.60 kg saving (stock
  4.70 kg, Mivv 3.10 kg).
* Honda CB125R: Mivv GP Pro carbon full system H.077.L2P, EUR 451.20 incl.
  VAT at WRS. Mivv's page names the CB 125 R 2021-2024 (the catalog row's
  14.7 hp is the 2021 engine) and prints a 1.00 kg saving (stock 4.00 kg,
  Mivv 3.00 kg).
* Husqvarna Svartpilen 125: GPR M3 Inox slip-on HU.59.M3.INOX, USD 445.00 at
  GPR Exhausts Direct, listed for the Svartpilen 125 2024-2025. GPR prints
  the part's own weight (1.5 kg) but no stock weight, so no mass change.

Section 49 removed Red Baron's "Shorty Slip-On Indian 150-250", a product
neither search found (section 51 restored it, marked unverified, as the
channels such a seller would use could not be read: ``unverified_parts.py``).
It was the only exhaust row of three bikes, which get the slip-on their maker
lists for them:

* Yamaha YZF-R25 (2014-2018): LeoVince LV Pro slip-on 14124E, USD 522.45
  (549.95 less 5 %) on LeoVince's US shop, listed for the YZF-R25 2014-2018.
  LeoVince prints the part's weight (4.19 lb) but no saving.
* Yamaha MT-25: LeoVince LV-10 slip-on 15212U, USD 302.05 (317.95 less 5 %),
  listed for the MT-25 2015-2018; LeoVince prints "-3.33 lb vs the OEM"
  (1.51 kg).
* Yamaha Aerox 155: Red Rooster Performance "Luna" (matte), Rs 13,500 on its
  own shop, made for the Aerox 155; a bolt-on silencer for the stock pipe.

Mivv calls each of its three systems both a "full system" and a slip-on;
each replaces the header and sells the catalyst separately, so they are full
systems here. Every bike makes about 15 hp, so each row carries the measured
small-bike exhaust gain (``exhaust_class.SMALL_EXHAUST_GAIN``, x1.053), as
every other exhaust on a bike up to 50.4 hp does; Mivv's own bench figures
(+0.5 hp on the YZF-R125, +1.9 hp on the GSX-S 125, +1.8 hp on the CB 125 R)
are kept in the report, not in the rows. Section 53 adds Zard's own racing
slip-ons for the Royal Enfield Meteor 350 (ZRE010S10SSR-B) and HNTR 350
(ZRE004S10SSR-B), EUR 342 each on Zard's shop, which prints a 1.5 kg saving
for each (+0.4 hp claimed, kept in the report). Zard's "Conical" row, which
fitted every Royal Enfield 350, now fits the Bullet 500 its page names
(``named_fitment.py``). A row writes a mass change only
where its maker prints one. Each row fits the bikes named (fitment key
``models``). ``tests/test_small_single_exhausts.py`` holds the rows.
"""

from __future__ import annotations

import json

from .class_gain import sourced_params
from .exhaust_class import SMALL_EXHAUST_GAIN, SMALL_POWER_SOURCE
from .maker_lines_daytona import NO_EXHAUST_BIKES
from .small_twin_exhausts import price_inr, price_usd
from .value_sources import marked_specs

PRICE_CHECKED = "2026-12-16"
CATEGORY = "exhaust"
# section -> why its rows were added
ADDED_REASONS: dict[int, str] = {
    48: (
        "the bike's only exhaust row was Daytona's 'TPS Full System SE Asia "
        "150', a product Daytona does not sell (section 46)"
    ),
    49: (
        "the bike's only exhaust row was Red Baron's 'Shorty Slip-On Indian "
        "150-250', a product neither search found (section 49; restored as "
        "unverified in section 51)"
    ),
    53: (
        "Zard's 'Conical' slip-on row fitted every Royal Enfield 350 by a "
        "displacement window; the Conical is Zard's 2006-09 Bullet slip-on, and "
        "Zard sells this bike its own (section 53)"
    ),
}

_MASS = "chassis.dry_mass_kg"
_PARAMS = ("param_overrides", "param_deltas", "param_multipliers")

_WRS = "https://www.wrs.it/en/complete-exhaust-system/"

# part number -> the product, the bikes it is listed for and the pages read
SMALL_SINGLE_EXHAUSTS: dict[str, dict] = {
    "MIVV-Y067LXBP": {
        "brand": "Mivv",
        "section": 48,
        "model_name": "GP Pro Black Stainless Full System — YZF-R125 / MT-125",
        "code": "Y.067.LXBP",
        "type": "full_system",
        "manufacturer": "Yamaha",
        "models": ("YZF-R125 (2019-2024)", "MT-125 (2020-2026)"),
        "fits": (
            "Mivv GP Pro black stainless full system Y.067.LXBP: Yamaha "
            "YZF-R125 2019-2024 (Mivv's page and WRS) and MT-125 2020-2024 "
            "(WRS lists the same code)"
        ),
        "price": (462.18, "EUR", "WRS, incl. VAT, 16 Dec 2026"),
        "availability": "import_only",
        "retailer": "Mivv via WRS (EU)",
        "retailer_url": (
            _WRS + "377944-mivv-gp-pro-black-stainless-steel-standard-full-"
            "system-yamaha-yzf-r-125-2019-2024-8051012035735.html"
        ),
        "urls": (
            "https://mivv.com/en/?p=125948",
            _WRS + "340168-mivv-gp-pro-black-stainless-steel-standard-full-"
            "system-yamaha-mt-125-2020-2021.html",
        ),
        "specs": {
            "material": "stainless_steel",
            "catalyst": "sold separately (Mivv ACC.076.A1)",
        },
        "mass_delta_kg": -2.8,
        "weight_source": (
            "Mivv prints a 2.80 kg saving (stock 5.10 kg, Mivv 2.30 kg) on its "
            "Y.067.LXBP page for the YZF-R125 2019-2024; WRS prints the same "
            "saving for the MT-125 (mod audit Dec 2026)"
        ),
    },
    "MIVV-Y075L2SC": {
        "brand": "Mivv",
        "section": 48,
        "model_name": "GP Carbon Full System — XSR125",
        "code": "Y.075.L2SC",
        "type": "full_system",
        "manufacturer": "Yamaha",
        "models": ("XSR125 (2021-2026)",),
        "fits": (
            "Mivv GP carbon full system Y.075.L2SC: Yamaha XSR 125 2022-2024 "
            "(Mivv's page)"
        ),
        "price": (551.00, "EUR", "Mivv list price, VAT excluded, 16 Dec 2026"),
        "availability": "import_only",
        "retailer": "Mivv (EU maker list price)",
        "retailer_url": "https://mivv.com/en/product/y-075-l2sc-yamaha-xsr-125-2022-2024/",
        "urls": (),
        "specs": {
            "material": "carbon",
            "catalyst": "sold separately (Mivv ACC.076.A1)",
        },
        "mass_delta_kg": None,
        "weight_source": None,
    },
    "MIVV-S055LXBP": {
        "brand": "Mivv",
        "section": 48,
        "model_name": "GP Pro Black Stainless Full System — GSX-R125 / GSX-S125",
        "code": "S.055.LXBP",
        "type": "full_system",
        "manufacturer": "Suzuki",
        "models": ("GSX-R125 (2017-2026)", "GSX-S125 (2017-2026)"),
        "fits": (
            "Mivv GP Pro black stainless full system S.055.LXBP: Suzuki "
            "GSX-R125 2017-2020 and GSX-S125 2017-2020 (WRS lists the same "
            "code for both; Mivv's page names the GSX-S 125)"
        ),
        "price": (401.54, "EUR", "WRS, incl. VAT, 16 Dec 2026"),
        "availability": "import_only",
        "retailer": "Mivv via WRS (EU)",
        "retailer_url": (
            _WRS + "244227-complete-exhaust-1x1-mivv-sport-gp-pro-steel-black-"
            "suzuki-gsx-r-125-2017-2020-8051012032697.html"
        ),
        "urls": (
            "https://mivv.com/en/exhaust/s-055-lxbp-suzuki-gsx-s-125-2017/",
            _WRS + "378016-complete-exhaust-1x1-mivv-sport-gp-pro-steel-black-"
            "suzuki-gsx-s-125-2017-2020-8051012032697.html",
        ),
        "specs": {
            "material": "stainless_steel",
            "catalyst": "sold separately (Mivv ACC.044.A1, WRS)",
        },
        "mass_delta_kg": -1.6,
        "weight_source": (
            "Mivv prints a 1.60 kg saving (stock 4.70 kg, Mivv 3.10 kg) on its "
            "S.055.LXBP page for the GSX-S 125; the GSX-R125 takes the same "
            "part (mod audit Dec 2026)"
        ),
    },
    "MIVV-H077L2P": {
        "brand": "Mivv",
        "section": 48,
        "model_name": "GP Pro Carbon Full System — CB125R",
        "code": "H.077.L2P",
        "type": "full_system",
        "manufacturer": "Honda",
        "models": ("CB125R (2018-2026)",),
        "fits": (
            "Mivv GP Pro carbon full system H.077.L2P: Honda CB 125 R "
            "2021-2024 (Mivv's page and WRS; the catalog row's 14.7 hp is "
            "the 2021 engine)"
        ),
        "price": (451.20, "EUR", "WRS, incl. VAT, 16 Dec 2026"),
        "availability": "import_only",
        "retailer": "Mivv via WRS (EU)",
        "retailer_url": (
            _WRS + "340130-mivv-gp-pro-carbon-high-up-full-system-1x1-honda-cb-"
            "125-r-2021-2023-8051012035667.html"
        ),
        "urls": ("https://mivv.com/en/exhaust/h-077-l2p-honda-cb-125-r-2021/",),
        "specs": {
            "material": "carbon",
            "catalyst": "sold separately (Mivv ACC.073.A1)",
        },
        "mass_delta_kg": -1.0,
        "weight_source": (
            "Mivv prints a 1.00 kg saving (stock 4.00 kg, Mivv 3.00 kg) on its "
            "H.077.L2P page for the CB 125 R 2021-2024 (mod audit Dec 2026)"
        ),
    },
    "GPR-HU59M3INOX": {
        "brand": "GPR",
        "section": 48,
        "model_name": "M3 Inox Slip-On — Svartpilen 125",
        "code": "HU.59.M3.INOX",
        "type": "slip_on",
        "manufacturer": "Husqvarna",
        "models": ("Svartpilen 125 (2024-2026)",),
        "fits": (
            "GPR M3 Inox slip-on HU.59.M3.INOX: Husqvarna Svartpilen 125 "
            "2024-2025 (GPR Exhausts Direct)"
        ),
        "price": (445.00, "USD", "GPR Exhausts Direct, 16 Dec 2026"),
        "availability": "import_only",
        "retailer": "GPR via GPR Exhausts Direct (USA)",
        "retailer_url": (
            "https://gprexhaustsdirect.com/products/"
            "husqvarna-svartpilen-125-2024-2025-exhaust-gpr-m3-inox-slip-on"
        ),
        "urls": (),
        "specs": {"material": "stainless_steel", "mount": "slip-on with link pipe"},
        # GPR prints the part's weight (1.5 kg) but not the stock exhaust's
        "mass_delta_kg": None,
        "weight_source": None,
    },
    "LV-14124E": {
        "brand": "LeoVince",
        "section": 49,
        "model_name": "LV Pro Slip-On — YZF-R25",
        "code": "14124E",
        "type": "slip_on",
        "manufacturer": "Yamaha",
        "models": ("YZF-R25 (Indonesia) (2014-2018)",),
        "fits": (
            "LeoVince LV Pro slip-on 14124E: Yamaha YZF-R25 2014-2018 "
            "(LeoVince's US shop)"
        ),
        "price": (
            522.45,
            "USD",
            "LeoVince US shop, 549.95 less 5 %, out of stock, 16 Dec 2026",
        ),
        "availability": "import_only",
        "retailer": "LeoVince (USA web shop)",
        "retailer_url": (
            "https://www.leovince.com/en-us/product/"
            "1811-3263-lv-pro-yamaha-yzf-r25-2014-2018"
        ),
        "urls": (),
        "specs": {"material": "stainless_steel"},
        # LeoVince prints the part's weight (4.19 lb) but no saving
        "mass_delta_kg": None,
        "weight_source": None,
    },
    "LV-15212U": {
        "brand": "LeoVince",
        "section": 49,
        "model_name": "LV-10 Slip-On — MT-25",
        "code": "15212U",
        "type": "slip_on",
        "manufacturer": "Yamaha",
        "models": ("MT-25 (2014-2026)",),
        "fits": (
            "LeoVince LV-10 slip-on 15212U: Yamaha MT-25 2015-2018 (LeoVince's US shop)"
        ),
        "price": (
            302.05,
            "USD",
            "LeoVince US shop, 317.95 less 5 %, ships in 5-7 days, 16 Dec 2026",
        ),
        "availability": "import_only",
        "retailer": "LeoVince (USA web shop)",
        "retailer_url": (
            "https://www.leovince.com/en-us/product/"
            "1811-3499-lv-10-yamaha-mt-25-2015-2018-2"
        ),
        "urls": (),
        "specs": {"material": "stainless_steel"},
        # "-3.33 lb vs the OEM" (maker page)
        "mass_delta_kg": -1.51,
        "weight_source": (
            "LeoVince prints '-3.33 lb vs the OEM' (2.98 lb part) on its 15212U "
            "page for the MT-25 2015-2018 (mod audit Dec 2026)"
        ),
    },
    "RRP-LUNA-AEROX155": {
        "brand": "Red Rooster Performance",
        "section": 49,
        "model_name": "Luna Slip-On (Matte) — Aerox 155",
        "code": "Luna - Matte",
        "type": "slip_on",
        "manufacturer": "Yamaha",
        "models": ("Aerox 155 (SE Asia) (2020-2026)",),
        "fits": (
            "Red Rooster Performance Luna (matte): Yamaha Aerox 155 (the maker's "
            "own shop; India's Aerox 155 is the SE Asian scooter)"
        ),
        "price": (
            13500.00,
            "INR",
            "Red Rooster Performance shop, in stock, 16 Dec 2026",
        ),
        "availability": "in_stock",
        "retailer": "Red Rooster Performance",
        "retailer_url": "https://redroosterperformance.com/products/luna",
        "urls": ("https://redroosterperformance.com/collections/aerox-155",),
        "specs": {"material": "stainless_steel", "mount": "bolt-on silencer"},
        "mass_delta_kg": None,
        "weight_source": None,
    },
    "ZRD-ZRE010S10SSRB": {
        "brand": "Zard",
        "section": 53,
        "model_name": "Racing Slip-On — Meteor 350",
        "code": "ZRE010S10SSR-B",
        "type": "slip_on",
        "manufacturer": "Royal Enfield",
        "models": ("Meteor 350 (2020-2026)",),
        "fits": (
            "Zard racing slip-on ZRE010S10SSR-B: Royal Enfield Meteor 350 "
            "2021-2024 (Zard's own page)"
        ),
        "price": (342.00, "EUR", "Zard's own shop, VAT not stated, 16 Dec 2026"),
        "availability": "import_only",
        "retailer": "Zard (Officine Italiane Zard)",
        "retailer_url": (
            "https://officineitalianezard.it/en/meteor-350/"
            "1340-meteor-350-exhaust-slip-on-21-24.html"
        ),
        "urls": ("https://officineitalianezard.it/en/99-royal-enfield",),
        "specs": {"material": "stainless_steel", "homologated": False},
        "mass_delta_kg": -1.5,
        "weight_source": (
            "Zard prints a 1.5 kg saving for the racing version (Zard 1.2 kg) on "
            "its ZRE010S10SSR-B page for the Meteor 350 2021-2024 (mod audit "
            "Dec 2026)"
        ),
    },
    "ZRD-ZRE004S10SSRB": {
        "brand": "Zard",
        "section": 53,
        "model_name": "Racing Slip-On — HNTR 350",
        "code": "ZRE004S10SSR-B",
        "type": "slip_on",
        "manufacturer": "Royal Enfield",
        "models": ("Hunter 350 (2022-2026)",),
        "fits": (
            "Zard racing slip-on ZRE004S10SSR-B: Royal Enfield HNTR (Hunter) 350 "
            "2022-2024 (Zard's own page)"
        ),
        "price": (342.00, "EUR", "Zard's own shop, VAT not stated, 16 Dec 2026"),
        "availability": "import_only",
        "retailer": "Zard (Officine Italiane Zard)",
        "retailer_url": (
            "https://officineitalianezard.it/en/hntr-350/"
            "146-2587-hntr-350-exhaust-slip-on-22-24.html"
        ),
        "urls": (
            "https://officineitalianezard.it/en/99-royal-enfield",
            "https://normanhyde.co.uk/product/slip-on-for-royal-enfield-hntr-350-"
            "2022-2024/",
        ),
        "specs": {"material": "stainless_steel", "homologated": False},
        "mass_delta_kg": -1.5,
        "weight_source": (
            "Zard prints a 1.5 kg saving for the racing version (Zard 1.2 kg) on "
            "its ZRE004S10SSR-B page for the HNTR 350 2022-2024 (mod audit "
            "Dec 2026)"
        ),
    },
}

# (maker, catalog model) of every bike a row above fits
FITTED_BIKES: frozenset[tuple[str, str]] = frozenset(
    (e["manufacturer"], m) for e in SMALL_SINGLE_EXHAUSTS.values() for m in e["models"]
)
# the bikes Daytona's row left without an exhaust that a row above now fits
COVERED_BIKES: frozenset[tuple[str, str]] = FITTED_BIKES & frozenset(NO_EXHAUST_BIKES)


def _loads(v):
    if not v:
        return {}
    return json.loads(v) if isinstance(v, str) else dict(v)


def fitment_rules(pn: str) -> dict:
    e = SMALL_SINGLE_EXHAUSTS[pn]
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
    e = SMALL_SINGLE_EXHAUSTS[pn]
    base = {"param_deltas": None, "param_overrides": None, "param_multipliers": None}
    if e["mass_delta_kg"] is not None:
        base["param_deltas"] = {_MASS: e["mass_delta_kg"]}
    return sourced_params(base, SMALL_EXHAUST_GAIN)


def specifications(pn: str) -> dict:
    e = SMALL_SINGLE_EXHAUSTS[pn]
    amount, currency, where = e["price"]
    specs = {
        "type": e["type"],
        **e["specs"],
        "maker_part_number": e["code"],
        "price_printed": f"{currency} {amount:.2f} ({where})",
        "power_source": SMALL_POWER_SOURCE,
        "added": {
            "audit": f"mod audit section {e['section']}",
            "reason": ADDED_REASONS[e["section"]],
        },
    }
    if e["urls"]:
        specs["fitment_pages"] = list(e["urls"])
    if e["weight_source"]:
        specs["weight_source"] = e["weight_source"]
    return marked_specs({"specifications": specs, **params(pn)})


def row_values(pn: str) -> dict:
    e = SMALL_SINGLE_EXHAUSTS[pn]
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


def apply_small_single_exhausts(
    conn, *, min_id: int = 0, dry_run: bool = False
) -> dict:
    """Add each row of ``SMALL_SINGLE_EXHAUSTS`` that is missing, and rewrite
    one that differs. Rows with ``id <= min_id`` are left alone (a seed on a
    populated catalog passes its protected-id ceiling). Idempotent. Returns
    ``{"added", "changed", "unchanged"}`` (part numbers).
    """
    added, changed, unchanged = [], [], []
    (cat_id,) = conn.execute(
        "SELECT id FROM parts_categories WHERE name = ?", (CATEGORY,)
    ).fetchone()
    for pn in SMALL_SINGLE_EXHAUSTS:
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
