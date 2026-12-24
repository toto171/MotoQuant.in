"""
MotoQuant — parts rows renamed to the product their maker sells (Dec 2026)
==========================================================================

Section 84 of the December 2026 mod audit (``reports/mod_audit_2026_12.md``).
The Duet reads found 81 rows naming a product nobody could find under that
name; each was searched a second time (``scripts/mod_evidence_2026_12.json``,
"product_names"). Where the maker, or the maker the row meant, sells a real
product of the same kind for the same bikes, the row is that product now.
Rows with no real product behind them are removed (``phantom_parts.py``) or
marked unverified (``unverified_parts.py``); exhausts whose type changes are
in ``exhaust_identity.py`` and the Hayabusa turbo kit in
``maker_boost_kits.py``.

* **Quickshifters.** Translogic sells one, the Intellishift, for the bikes on
  its own list, so the row fits those. Bazzaz makes the QS4 USB, not Rapid
  Bike. HM's middle model is the Quickshifter Plus.
* **Clutches.** EBC's heavy-duty sportbike kit is the SRK (its CK is plates
  only). Yoyodyne's drag clutch is the DR1 for the Hayabusa and B-King; its
  page describes extra plates and a spring, no slipper, so the slipper ratio
  goes (a drag pass never uses it).
* **Aero.** Puig's side spoilers and racing screens: Puig prints downforce for
  the first and "Without losing Cx" for the second, so neither may cut drag.
  The spoilers also took weight off and shrank the frontal area, which adding
  a part cannot do.
* **Wheelie bars.** The bars of three makers who sell none are Pingel's, whose
  own pages name the Hayabusa, the GSX-R1000 and the R1. No page read prints a
  weight, so the mass stays unsourced.
* **Chain, brakes, suspension, controls.** D.I.D's 530VX3 (X-ring); Brembo's
  15 RCS; EBC's FA organic pads; Galfer's solid-mount DF rotors; K-Tech's
  35DDS Pro; Sato Racing's per-bike rear sets.

A renamed row keeps its part number, category and every value the new name
does not contradict. ``specifications["product_name"]`` holds the old maker
and name, why it changed, and the values taken out.
``scripts/patch_2026_12_25_product_names.py`` writes an existing database.
Idempotent.
"""

from __future__ import annotations

import json

from .chamber_makers import FX_TO_INR

SECTION = "mod audit section 84"
KEY = "product_name"
_PARAMS = ("param_overrides", "param_deltas", "param_multipliers")

_BUSA_ALL = [
    "Hayabusa GSX1300R Gen1",
    "Hayabusa (2008-2012)",
    "Hayabusa (2021-2024)",
    "Hayabusa 25th Anniversary (2024)",
]
_R1_TO_2008 = [
    "YZF-R1 (2002-2003)",
    "YZF-R1 (2004-2006)",
    "YZF-R1 (2007-2008)",
    "YZF-R1 4C8",
]

# Translogic's own fitment list (translogicuk.com/quickshifters.php): the
# catalog bikes whose model it names and whose years overlap the listed ones.
TRANSLOGIC_BIKES: list[str] = [
    # Aprilia, BMW, Ducati
    "RSV Mille (2001-2004)",
    "R nineT (2014-2023)",
    "S 1000 RR (2015-2018)",
    "996 Biposto (1999-2001)",
    "999 (2003-2004)",
    "999 (2005-2006)",
    "848 (2008-2010)",
    "848 EVO (2011-2013)",
    "1098 (2007-2008)",
    "Monster 1200 (2014-2016)",
    "Monster 1200 (2017-2021)",
    "Monster 821 (2017-2020)",
    "Scrambler Icon 800 (2015-2022)",
    # Honda
    "CB1000R (2021-2024)",
    "CB500F (2019-2026)",
    "CB500X (2019-2024)",
    "CB650F (2014-2016)",
    "CB650F (2017-2018)",
    "CBR650R (2019-2024)",
    "CBR650R E-Clutch (2024-2026)",
    "CBR900RR Fireblade (1992-1995)",
    "CBR900RR (1998-1999)",
    "CBR954RR Fireblade (2002-2003)",
    "CBR 1000RR Fireblade (2004-2007)",
    "CBR1000RR (2008-2012)",
    "CBR 1000RR Fireblade SP (2017-2019)",
    "CBR 600RR (2007-2012)",
    "CBR 600RR (2013-2020)",
    "CBR600RR (2024-2026)",
    "CBR 250R (2011-2019)",
    "CBR250RR (Indonesia) (2017-2019)",
    "CBR250RR SP (Indonesia) (2020-2022)",
    "CBR250RR SP (Indonesia) (2023-2026)",
    "CBR300R (2014-2018)",
    "CBR500R (2022-2026)",
    "VTR1000 SP2 (RC51) (2002-2006)",
    # Indian, KTM
    "FTR 1200 S (2019-2024)",
    "125 Duke (2017-2026)",
    "Duke 200 (2017-2023)",
    "Duke 250 (2017-2023)",
    "Duke 390 (2013-2016)",
    "Duke 390 (2017-2023)",
    "390 Duke Gen 3 (2024-2026)",
    "RC 125 (2017-2026)",
    "RC 200 (2022-2024)",
    "RC 390 (2022-2024)",
    "RC 390 Gen 3 (2024-2026)",
    "1190 RC8 R (2009-2010)",
    "1190 RC8 R (2011-2013)",
    # Kawasaki
    "Ninja 300 (2013-2024)",
    "Ninja 400 (2018-2024)",
    "Ninja 500 (2024-2026)",
    "Ninja 650 (2020-2024)",
    "Ninja 1000 (Z1000SX) (2011-2019)",
    "Ninja 1000SX (2020-2026)",
    "Ninja H2 SX (2018-2023)",
    "Ninja H2 SX SE+ (2024-2026)",
    "Versys 650 (2015-2020)",
    "Versys 650 (2021-2024)",
    "Z 650 (2017-2024)",
    "Z650RS (2022-2026)",
    "Z750 (2007-2012)",
    "Z800 (2013-2016)",
    "Z900 (2020-2024)",
    "Z900 (2025-2026)",
    "Z900RS (2018-2026)",
    "Z1000 (2014-2021)",
    "Ninja ZX-6R (2003-2004)",
    "Ninja ZX-6R (2009-2012)",
    "Ninja ZX-6R (2019-2024)",
    "ZX-6R (2024-2025)",
    "Ninja ZX-7R (2000-2003)",
    "ZX-9R Ninja (1994-1997)",
    "Ninja ZX-9R (2000-2003)",
    "Ninja ZX-10R (2004-2005)",
    "Ninja ZX-10R (2006-2007)",
    "Ninja ZX-10R (2008-2010)",
    "Ninja ZX-10R (2011-2015)",
    "Ninja ZX-12R (2000-2006)",
    # Suzuki
    "GSF1250 Bandit (2007-2016)",
    "B-King (2008-2012)",
    "GSX-R 600 (2006-2007)",
    "GSX-R 600 (2008-2010)",
    "GSX-R 600 (2011-2024)",
    "GSX-R750 K5 (2005)",
    "GSX-R750 K6 (2006-2007)",
    "GSX-R 750 (2008-2010)",
    "GSX-R 750 (2011-2024)",
    "GSX-R 1000 (2001-2002)",
    "GSX-R 1000 (2003-2004)",
    "GSX-R 1000 K5/K6",
    "GSX-R 1000 (2007-2008)",
    "GSX-R 1000 (2009-2011)",
    "GSX-R 1000 (2017-2023)",
    "GSX-R1000R (2026)",
    "GSX-S750 (2015-2016)",
    "GSX-S750 (2017-2021)",
    "GSX-S950 (2022-2026)",
    "GSX-S1000 (2021-2024)",
    "GSX1400 (2001-2008)",
    "Hayabusa GSX1300R Gen1",
    "Hayabusa (2008-2012)",
    "Hayabusa (2021-2024)",
    "Katana (2019-2024)",
    "SV650 (2016-2026)",
    "SV650X (2018-2020)",
    "SV650X (2021-2024)",
    # Triumph
    "Bonneville Bobber (2017-2024)",
    "Daytona 675 (2013-2017)",
    "Street Triple 675 (2007-2012)",
    "Speed Triple 1050 (2005-2010)",
    "Speed Triple 1050 (2011-2015)",
    "Thruxton 1200 R (2016-2022)",
    # Yamaha
    "FJR1300 (2013-2015)",
    "FJR1300 (2016-2022)",
    "FZ1 Fazer (2006-2015)",
    "FZR1000 EXUP (1989-1995)",
    "MT-03 (2020-2025)",
    "MT-07 (2018-2024)",
    "MT-10 (2016-2021)",
    *_R1_TO_2008,
    "YZF-R1 (2009-2014)",
    "YZF-R1 (2015-2019)",
    "YZF-R1M (2015-2023)",
    "YZF-R3 (2015-2022)",
    "YZF-R6 (2006-2007)",
    "YZF-R6 (13S) (2008-2016)",
    "YZF-R6 (2017-2022)",
    "YZF-R7 (2022-2026)",
    "Tenere 700 (2019-2026)",
    "XSR700 (2018-2020)",
    "XSR700 (2021-2024)",
    "XSR900 (2022-2026)",
    "Super Tenere XT1200Z (2014-2021)",
]

# part number -> the product. "was" is the maker and name the catalog
# carried; "models" replaces the family match with catalog names; "match"
# replaces single keys; "drop" lists the (column, path, value) taken out;
# "specs" None drops a key.
PRODUCT_NAMES: dict[str, dict] = {
    # quickshifters
    "TL-INTELLI-I4": {
        "was": ("Translogic", "IntelliShift Sport I4"),
        "brand": "Translogic",
        "model_name": "Intellishift Quickshifter (QSXi, by bike)",
        "models": TRANSLOGIC_BIKES,
        "fits": (
            "Translogic Intellishift QSXi quickshifter, sold per bike: the "
            "bikes on Translogic's own fitment list"
        ),
        "why": (
            "Translogic's one current quickshifter; its list names bikes of "
            "every layout, not inline fours only"
        ),
        "specs": {
            "price_printed": "GBP 374.99 or 399.99 before VAT, by bike; the shipped price stays"
        },
        "urls": ["https://translogicuk.com/quickshifters.php"],
    },
    "RB-QS4-USB": {
        "was": ("RapidBike", "QS4 USB Quickshifter"),
        "brand": "Bazzaz",
        "model_name": "QS4 USB Stand-Alone Quickshifter (by bike)",
        "models": [
            "GSX-R 1000 K5/K6",
            "GSX-R 1000 (2007-2008)",
            "GSX-R 1000 (2009-2011)",
            "GSX-R 1000 (2017-2023)",
            "GSX-S750 (2015-2016)",
            "GSX-S750 (2017-2021)",
            "Hayabusa GSX1300R Gen1",
            "Hayabusa (2008-2012)",
            "Ninja ZX-14R (2012-2023)",
            "CBR 600RR (2007-2012)",
            "CBR 600RR (2013-2020)",
            "YZF-R1 (2009-2014)",
            "YZF-R1 (2015-2019)",
            "RSV4 1000 (2009-2014)",
            "Duke 390 (2013-2016)",
            "1190 RC8 R (2009-2010)",
            "1190 RC8 R (2011-2013)",
        ],
        "fits": (
            "Bazzaz QS4 USB stand-alone quickshifter, sold per bike: the "
            "catalog bikes a dealer's Bazzaz QS4 pages name (the GSX-R1000 and "
            "Hayabusa page prints no years)"
        ),
        "why": "the QS4 USB is Bazzaz's; Rapid Bike's quickshifter is another product",
        "specs": {
            "type": "stand_alone",
            "cut_time_ms": None,
            "wireless": None,
            "bidirectional": None,
            "kill_time_range_ms": [0, 125],
            "price_printed": (
                "USD 490 for the GSX-R1000 / Hayabusa kit at RevZilla; the "
                "shipped price stays"
            ),
        },
        "retailer": "RevZilla (USA)",
        "urls": [
            "https://www.oemcycle.com/product/4459/bazzaz-qs4-usb-stand-alone-"
            "plug-and-play-quick-shifter?variantid=36722",
            "https://www.revzilla.com/motorcycle/bazzaz-qs4-quick-shifter",
            "https://www.revzilla.com/motorcycle/bazzaz-qs4-quick-shifter-"
            "suzuki-gsxr1000gsx1300r-hayabusa",
        ],
    },
    "QS-HM-4": {
        "was": ("HM", "QS Mid-Range"),
        "brand": "HM Quickshifter",
        "model_name": "Quickshifter Plus",
        "fits": "HM Quickshifter Plus for bikes from 300 cc",
        "why": (
            "HM's line is the Super Lite (row HM-QS-SLT), the Plus and the Plus "
            "SS; no 'Mid-Range'"
        ),
        "specs": {
            "engine_kill_ms": 60,
            "engine_kill_source": (
                "60 ms out of the box (Bennetts BikeSocial), adjustable 30-150 "
                f"ms (HM's guide); the least the shift can last ({SECTION})"
            ),
        },
        "urls": [
            "https://spearsenterprises.com/wp-content/uploads/2020/09/"
            "HM-Plus-SS-User-Guide.pdf",
            "https://bennetts.co.uk/bikesocial/reviews/products/motorcycle-"
            "technology/motorcycle-quickshifters-are-they-safe-how-work",
        ],
    },
    # clutches
    "EBC-GSXR1K-CK-HD": {
        "was": ("EBC", "CK Heavy-Duty Clutch Kit Suzuki GSX-R1000 (999cc)"),
        "brand": "EBC",
        "model_name": "SRK Race / Sport Clutch Kit Suzuki GSX-R1000",
        "models": [
            "GSX-R 1000 K5/K6",
            "GSX-R 1000 (2007-2008)",
            "GSX-R 1000 (2009-2011)",
        ],
        "fits": (
            "EBC SRK clutch kit for the Suzuki GSX-R1000: SRK85 for 2005-2008, "
            "its sibling for 2009-2011"
        ),
        "why": (
            "EBC sells no 'CK Heavy-Duty' kit: CK is friction plates only; the "
            "heavy-duty sportbike kit with springs is the SRK"
        ),
        "urls": [
            "https://www.revzilla.com/motorcycle/ebc-srk-race-sport-series-"
            "clutch-kit-kawasaki-suzuki-2000-2006",
        ],
    },
    "EBC-R1-CK-HD": {
        "was": ("EBC", "CK Heavy-Duty Clutch Kit Yamaha YZF-R1 (998cc)"),
        "brand": "EBC",
        "model_name": "SRK Race / Sport Clutch Kit Yamaha YZF-R1",
        "models": [*_R1_TO_2008, "YZF-R1 (2009-2014)"],
        "fits": (
            "EBC SRK clutch kit for the Yamaha YZF-R1, by year: 1998-2003, "
            "2004-2006 (SRK77), 2007-2008 and 2009-2014"
        ),
        "why": (
            "EBC sells no 'CK Heavy-Duty' kit: CK is friction plates only; the "
            "heavy-duty sportbike kit with springs is the SRK"
        ),
        "price_usd": 308.14,
        "specs": {"price_printed": "USD 308.14, SRK77 (cyclegear.com)"},
        "urls": [
            "https://www.cyclegear.com/parts/ebc-srk-racesport-series-clutch-"
            "kit-yamaha-2004-2015",
        ],
    },
    "YY-DRAG-SLP": {
        "was": ("Yoyodyne", "Drag Slipper Kit"),
        "brand": "Yoyodyne",
        "model_name": "DR1 Drag Race Clutch Suzuki Hayabusa / B-King (T14911C)",
        "models": [*_BUSA_ALL, "B-King (2008-2012)"],
        "fits": (
            "Yoyodyne DR1 drag race clutch T14911C for the Suzuki Hayabusa "
            "(1999 on) and B-King (2008)"
        ),
        "why": (
            "Yoyodyne's drag clutch is the DR1: extra plates and a spring for "
            "more torque capacity, no figure printed; its Hayabusa slipper is "
            "'Not a drag race type slipper'"
        ),
        "drop": [("param_overrides", "clutch.slipper_ratio", 0.25)],
        "specs": {
            "type": "drag_clutch",
            "product_code": "T14911C",
            "price_printed": "USD 1,614.00 (accessoryinternational.com)",
        },
        "urls": [
            "https://www.accessoryinternational.com/product/yoyodyne-t14911c-"
            "dr1-clutch.html",
            "https://www.yoyodyneti.com/product-p/t14903.htm",
        ],
    },
    # aero
    "PG-WING-CARBON": {
        "was": ("Puig", "Carbon Winglets"),
        "brand": "Puig",
        "model_name": "Downforce Side Spoilers (by bike)",
        "fits": "Puig Downforce side spoilers, sold per bike, for sport bikes",
        "why": (
            "Puig's spoilers are ABS or acrylic with a carbon look; it prints "
            "downforce (1.7 to 7.8 kg at top speed, by bike) and no drag or "
            "weight saving"
        ),
        "drop": [
            ("param_multipliers", "aero.cd", 1.01),
            ("param_multipliers", "aero.frontal_area_m2", 0.97),
            ("param_deltas", "chassis.dry_mass_kg", -0.4),
        ],
        "specs": {"material": "ABS / acrylic", "position": "fairing_sides"},
        "urls": [
            "https://puighitechparts.de/en/noticias/news/productswingletspuig-d12",
            "https://puigusa.com/en/tuning-motos/spoilers/frontal-spoiler-gp",
        ],
    },
    "PUIG-RACE-IN-SPT": {
        "was": ("Puig", "Race Windscreen Indian 200-400 Sport"),
        "brand": "Puig",
        "model_name": "Z-Racing Windscreen 200-400 cc (by bike)",
        "match": {"categories": ["sport"]},
        "fits": "Puig Z-Racing windscreen, sold per bike, for 195-410 cc sport bikes",
        "why": (
            "Puig sells racing screens per bike, none for a class; its test "
            "sheets print less wind pressure on the rider 'Without losing Cx', "
            "an unchanged drag coefficient"
        ),
        "drop": [("param_deltas", "aero.cd", -0.015)],
        "urls": [
            "https://puig.tv/uploads/2024/11/07/9af610123fd0a5be937bdb3545a0e814.pdf",
            "https://www.revzilla.com/assets/0001/7409/puig_racing_windscreen_"
            "yamaha_r320152017.pdf",
        ],
    },
    # wheelie bars
    "MPS-HBUSA-WB": {
        "was": ("MPS Racing", "Hayabusa Wheelie Bar"),
        "brand": "Pingel",
        "model_name": "Wheelie Bar Suzuki Hayabusa",
        "fits": "Pingel bolt-on wheelie bar for the Suzuki Hayabusa",
        "why": (
            "MPS lists wheelie-bar wheels only; Pingel sells the Hayabusa bar "
            "(pages for the first and the 2008-on bike)"
        ),
        "retailer": "Pingel Enterprise (USA)",
        "urls": [
            "https://www.pingelonline.com/wheelie-bars/GSX13R.asp",
            "https://www.pingelonline.com/wheelie-bars/gsx13r08.asp",
        ],
    },
    "SCH-RS3-GSX": {
        "was": ("Schnitz", "RS-3 Wheelie Bar (GSX-R 1000)"),
        "brand": "Pingel",
        "model_name": "Wheelie Bar Suzuki GSX-R1000",
        "fits": "Pingel bolt-on wheelie bar for the Suzuki GSX-R1000",
        "why": (
            "Schnitz Racing's store has no wheelie bar and no 'RS-3' was found; "
            "Pingel sells GSX-R1000 bars by year"
        ),
        "retailer": "Pingel Enterprise (USA)",
        "urls": [
            "https://pingelonline.com/wheelie-bars/gsxr1007.asp",
            "http://www.pingelonline.com/wheelie-bars/gsxr1009.asp",
        ],
    },
    "OE-WHEELIE-RV": {
        "was": ("Orient Express", "Wheelie Bar (R1/V-Max)"),
        "brand": "Pingel",
        "model_name": "Wheelie Bar Yamaha YZF-R1",
        "models": [
            *_R1_TO_2008,
            "YZF-R1 (2009-2014)",
            "YZF-R1 (2015-2019)",
            "YZF-R1M (2015-2023)",
        ],
        "fits": "Pingel bolt-on wheelie bar for the Yamaha YZF-R1",
        "why": (
            "Orient Express's eighteen product categories have no wheelie bar; "
            "Pingel sells the R1's (its page names the 2002 bike)"
        ),
        "retailer": "Pingel Enterprise (USA)",
        "urls": ["http://www.pingelonline.com/wheelie-bars/yzfr.asp"],
    },
    # chain, brakes, suspension, controls
    "DAI-530-120-VX2": {
        "was": ("Daido Kogyo", "530 Chain VX2 O-Ring 120L"),
        "brand": "D.I.D",
        "model_name": "530VX3 X-Ring Chain 120L",
        "fits": "D.I.D 530VX3 X-ring chain, 120 links",
        "why": (
            "D.I.D's catalogue has no 530VX2; its VX chains are X-ring, and the "
            "current one is the 530VX3 (4.29 lb per 100 links)"
        ),
        "specs": {"type": "x_ring"},
        "urls": ["https://www.didchain.com/products/530vx3"],
    },
    "BR-RCS-1516": {
        "was": ("Brembo", "RCS 15x16 Master Cylinder"),
        "brand": "Brembo",
        "model_name": "15 RCS Radial Brake Master Cylinder (110.A263.30)",
        "fits": "Brembo 15 RCS radial brake master cylinder 110.A263.30, universal",
        "why": ("no 15x16 RCS is sold: the 15 mm RCS has an 18-20 mm adjustable ratio"),
        "specs": {
            "travel_mm": None,
            "lever_ratio_mm": "18-20",
            "product_code": "110.A263.30",
            "weight_kg": 0.351,
        },
        "urls": [
            "https://www.motostorm.it/en/accessories/lights/brembo-front-radial-"
            "brake-master-cylinder-15rcs-110a26330.html",
        ],
    },
    "EBC-GG-PAD": {
        "was": ("EBC", "GG Organic Pads"),
        "brand": "EBC",
        "model_name": "FA Series Organic Pads",
        "fits": "EBC FA series organic street pads, sold per caliper",
        "why": (
            "GG is the friction rating EBC gives its organic compound, not a "
            "pad range; the organic street range is the FA series"
        ),
        "urls": ["https://ebcbrakes.com/products/organic-motorcycle-brakes/"],
    },
    "GF-SD-SOLID": {
        "was": ("Galfer", "SD Solid Rotor"),
        "brand": "Galfer",
        "model_name": "Standard Solid Mount Front Rotor (DF series, by bike)",
        "fits": "Galfer standard solid-mount front rotor, sold per bike",
        "why": "Galfer has no SD series; its solid-mount rotors carry DF numbers",
        "urls": ["https://www.motosport.com/galfer-solid-mount-brake-rotor-front"],
    },
    "KT-DDS-RAZOR": {
        "was": ("K-Tech", "DDS Razor Rear Shock"),
        "brand": "K-Tech",
        "model_name": "35DDS Pro Rear Shock",
        "fits": "K-Tech 35DDS Pro rear shock, sold per bike",
        "why": (
            "DDS and Razor are two K-Tech shock families; no 'DDS Razor' is on "
            "its range page"
        ),
        "urls": ["https://ktechsuspension.com/road-rear-suspension"],
    },
    "SR-REARSETS-UNI": {
        "was": ("Sato Racing", "Rearsets (Universal)"),
        "brand": "Sato Racing",
        "model_name": "Rear Sets (by bike)",
        "fits": "Sato Racing rear sets, sold per bike",
        "why": "Sato Racing sells no universal rear set; every kit names a model",
        "urls": [],
    },
}


def _loads(v):
    if not v:
        return {}
    return json.loads(v) if isinstance(v, str) else dict(v)


def mark(pn: str) -> dict:
    """``specifications["product_name"]``: the old identity and what went."""
    e = PRODUCT_NAMES[pn]
    m = {
        "audit": SECTION,
        "brand_was": e["was"][0],
        "model_name_was": e["was"][1],
        "why": e["why"],
    }
    if e.get("drop"):
        m["values_dropped"] = {path: value for _c, path, value in e["drop"]}
    if e.get("urls"):
        m["urls"] = list(e["urls"])
    return m


def renamed_row(pn: str, rules: dict, specs: dict, params: list[dict]):
    """The row's fitment rules, specifications and params after renaming."""
    e = PRODUCT_NAMES[pn]
    rules = json.loads(json.dumps(rules))
    rules["description"] = e["fits"]
    if "models" in e:
        rules["match"] = {"models": list(e["models"])}
    if "match" in e:
        rules["match"] = {**rules["match"], **e["match"]}
    specs = dict(specs)
    for k, v in e.get("specs", {}).items():
        if v is None:
            specs.pop(k, None)
        else:
            specs[k] = v
    specs[KEY] = mark(pn)
    params = [dict(p) for p in params]
    for column, path, _value in e.get("drop", ()):
        params[_PARAMS.index(column)].pop(path, None)
    return rules, specs, params


def apply_product_names(conn, *, min_id: int = 0, dry_run: bool = False) -> dict:
    """Rename the rows in ``PRODUCT_NAMES``.

    Only rows with ``id > min_id`` are touched. Idempotent. Returns
    ``{"changed", "unchanged", "missing"}`` (part numbers). Run before the
    unsourced marks, which follow from the values left.
    """
    changed, unchanged, missing = [], [], []
    for pn, e in PRODUCT_NAMES.items():
        row = conn.execute(
            "SELECT id, brand, model_name, fitment_notes, price_usd, price_inr, "
            f"mrp_inr, retailer, fitment_rules, specifications, {', '.join(_PARAMS)} "
            "FROM parts WHERE part_number = ?",
            (pn,),
        ).fetchone()
        if row is None:
            missing.append(pn)
            continue
        if row[0] <= min_id:
            continue
        rules, specs = _loads(row[8]), _loads(row[9])
        params = [_loads(v) for v in row[10:]]
        usd, inr, mrp = row[4:7]
        if "price_usd" in e:
            usd = e["price_usd"]
            inr = mrp = round(usd * FX_TO_INR["USD"], 2)
        head = (
            e["brand"],
            e["model_name"],
            e["fits"],
            usd,
            inr,
            mrp,
            e.get("retailer", row[7]),
        )
        new = renamed_row(pn, rules, specs, params)
        if head == tuple(row[1:8]) and new == (rules, specs, params):
            unchanged.append(pn)
            continue
        changed.append(pn)
        if not dry_run:
            conn.execute(
                "UPDATE parts SET brand=?, model_name=?, fitment_notes=?, "
                "price_usd=?, price_inr=?, mrp_inr=?, retailer=?, "
                "fitment_rules=?, specifications=?, "
                + ", ".join(f"{c}=?" for c in _PARAMS)
                + ", updated_at=CURRENT_TIMESTAMP WHERE id=?",
                (
                    *head,
                    json.dumps(new[0]),
                    json.dumps(new[1]),
                    *(json.dumps(p) if p else None for p in new[2]),
                    row[0],
                ),
            )
    if not dry_run:
        conn.commit()
    return {"changed": changed, "unchanged": unchanged, "missing": missing}
