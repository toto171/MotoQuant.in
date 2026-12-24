"""
MotoQuant — superchargers their maker lists for a catalog bike (Dec 2026)
=========================================================================

The December 2026 mod audit (``reports/mod_audit_2026_12.md``, section 61)
removed three generic turbo and supercharger rows (HKS, Vortech, The Blower
Shop) whose makers sell no motorcycle kit. Section 62 adds the real kits
their place points to, where the maker's own page names a catalog bike and
prints the boost:

* Harley-Davidson Road Glide (2024-on FLTRX, 117 cu in): ProCharger's High
  Output Intercooled Tuner Kit 1BL600-XX for the 2023.5-2026 M8 Touring
  models with the 117 and 121 cu in engines (2024+ Road Glide and Street
  Glide, 2023+ CVO Road Glide and Street Glide, 2024+ CVO Road Glide ST).
  B-1 centrifugal supercharger with a dry belt drive and an air-to-air
  intercooler, 10 psi, "up to 75% more horsepower"; kits from USD 7,395,
  without injectors, tuning or fuel components. The catalog's "Road Glide
  (2023-2026)" row is the 117 (1923 cc) bike and fits by year overlap.

The row writes the printed boost (``forced_induction.target_boost_bar``,
10 psi = 0.689 bar), marked sourced by ``boost_source``; the boost type and
intercooler are the product. ProCharger prints no kit weight, so the row
writes no mass change. The 75 % claim is kept in the specifications and the
report, not in the row: the gain comes from the boost model.

Not added: ProCharger's earlier M8 Touring kit (1BL500 / 1BL512, 2017-2023,
10 psi), which fits no catalog bike (the catalog's only M8 Touring row is
the 2023-on 117), and the DAS Stage I Hayabusa kit built on a ProCharger
C-1, whose page prints no boost, years, part number or price.
``tests/test_maker_boost_kits.py`` holds the row.

``REPLACED_BOOST_KITS`` rewrites a row that names a kit its maker does not
sell as the kit the maker (or another maker) does sell for the same bike:
the ZX-14R turbo row as RCC's Stage 1 (section 64), and three nitrous rows
as NOS's 1- and 2-cylinder Fogger kits and ZEX's 82080 Dry Sport kit
(section 70). An entry may narrow the fit to the engines the maker names
(``match``) and may leave the shipped price where no USD price was read.

Section 71 rewrites the "Velocity Turbo" Hayabusa row as Velocity Racing's
Stage I kit for the 1999-2007 Hayabusa (Garrett T-28; 6 psi on pump gas
and 8 psi on race gas, printed by its Dutch reseller; no intercooler in
the kit contents). Its fit narrows to the first-generation Hayabusa, and
its boost and intercooler take the printed values (``overrides``, where
None drops a key so the model reads "none"). Section 72 rewrites the ZEX
"Motorcycle 50 HP Kit" as ZEX's 82239 EFI Sportbike Direct Port system
("tunable from 50-200 additional HP", "all 4 cyl. EFI-equipped
sportbikes"), narrowed to the fuel-injected four-cylinder sport rows it
fitted. Section 74 rewrites the Nitrous Express "40 HP Dry Kit" as NX's
62000 four-cylinder dry kit, and section 75 the NOS "Litre+" row as NOS's
03008NOS four-cylinder Fogger kit and the two DynoTune rows as its 602.71
and 602.72 dry kits for Harley-Davidson (and Victory) EFI bikes.

Section 64 replaces a row that named a kit no maker sells with the kit a
maker does sell for the same bike (the rule of ``chamber_makers.py``):

* Kawasaki ZX-14R: the "Turbo By Garrett" "Garrett ZX-14R Turbo System".
  Garrett sells turbochargers to kit makers and no motorcycle kit (its own
  performance catalogue, section 63). RCC Turbos sells the Kawasaki ZX14
  Stage 1 Turbo System RCC-ZX14-S1, USD 6,100, for the 2006-2026 ZX14, on a
  Garrett-based turbo. RCC's page prints no boost and no weight, so the row
  keeps the boost and mass change it was written with, marked unsourced
  (``value_sources.py``). Its catalog id and fit stay; its part number, maker,
  name, price and retailer change, and what it was written as is kept in
  ``specifications["replaced_from"]``.

Section 65 adds RCC's kit for the third-generation Hayabusa, the one
Hayabusa kit read whose page prints its boost:

* Suzuki Hayabusa (2022-on; the catalog's 2021-2024 and 25th Anniversary
  rows by year overlap): RCC Turbos' Stage 1 turbo kit GEN3-BUSA-TURBO,
  USD 5,879 on turbokits.com. Custom Garrett 50 trim turbo, 38 mm Tial
  external wastegate, no intercooler in the kit contents, "we recommend
  only running 4 psi of boost as a bolt on kit", "230 Hp on pump fuel
  without any engine work"; a standalone ECU is required and sold
  separately. The row writes the 4 psi (0.276 bar) as a turbo with no
  intercooler, marked sourced; the spool time is the model's default, and
  no mass change is written (the page's "Weight 95" has no unit).
"""

from __future__ import annotations

import json

from .chamber_makers import FX_TO_INR
from .value_sources import marked_specs

PRICE_CHECKED = "2026-12-21"
CATEGORY = "boost_kit"
PSI_TO_BAR = 0.0689476

MAKER_BOOST_KITS: dict[str, dict] = {
    "PCH-1BL600-M8T": {
        "section": 62,
        "brand": "ProCharger",
        "model_name": (
            "High Output Intercooled Tuner Kit (B-1, 10 psi) Harley-Davidson "
            "M8 Touring 117 / 121"
        ),
        "code": "1BL600-XX",
        "manufacturer": "Harley-Davidson",
        "models": ("Road Glide (2023-2026)",),
        "fits": (
            "ProCharger 1BL600-XX, 2023.5-2026 Harley-Davidson M8 Touring with "
            "the 117 / 121 cu in engine (2024+ Road Glide FLTRX and Street "
            "Glide FLHX, 2023+ CVO Road Glide / Street Glide, 2024+ CVO Road "
            "Glide ST)"
        ),
        "boost_psi": 10.0,
        "specs": {
            "type": "supercharger",
            "compressor": "ProCharger B-1, dry belt drive",
            "intercooler": "air_to_air",
            "claimed_gain": "up to 75% more horsepower",
            "kit_contents": "no injectors, tuning or fuel components included",
        },
        "price_usd": 7395.0,
        "price_where": "kits starting at, procharger.com",
        "retailer": "ProCharger (USA)",
        "retailer_url": "https://www.procharger.com/?p=34853",
        "urls": (
            "https://www.procharger.com/?p=34853",
            "https://www.procharger.com/?p=34995",
        ),
        "availability": "import_only",
    },
    "RCC-GEN3-BUSA-S1": {
        "section": 65,
        "brand": "RCC Turbos",
        "model_name": "Stage 1 Turbo Kit Hayabusa (2022-on)",
        "code": "GEN3-BUSA-TURBO",
        "manufacturer": "Suzuki",
        "models": (
            "Hayabusa (2021-2024)",
            "Hayabusa 25th Anniversary (2024)",
        ),
        "fits": (
            "RCC Turbos Stage 1 turbo kit GEN3-BUSA-TURBO for the 2022-on "
            "(third-generation) Suzuki Hayabusa"
        ),
        "boost_psi": 4.0,
        "boost_type": "turbo",
        "intercooler": None,
        "specs": {
            "type": "turbocharger",
            "compressor": (
                "custom Garrett 50 trim turbo with TD Racing compressor cover"
            ),
            "intercooler": "none in the kit contents",
            "claimed_gain": (
                "230 hp on pump fuel without engine work; 240 hp maximum on a "
                "stock motor"
            ),
            "kit_contents": (
                "38 mm Tial external wastegate, stainless header, in-line fuel "
                "pump, 1:1 fuel pressure regulator; blow-off valve and exhaust "
                "pipes are options; a standalone ECU is required and sold "
                "separately (Maxx ECU, USD 3,295)"
            ),
        },
        "price_usd": 5879.0,
        "price_where": "kit only, turbokits.com; USD 5,950 struck through",
        "retailer": "RCC Turbos / TurboKits.com (USA)",
        "retailer_url": "https://turbokits.com/2022-rcc-hayabusa-stage-1-turbo-kit.html",
        "urls": ("https://turbokits.com/2022-rcc-hayabusa-stage-1-turbo-kit.html",),
        "availability": "import_only",
        "reason": (
            "the maker's own kit for the third-generation Hayabusa, the boost "
            "it prints for the bolt-on kit"
        ),
    },
}

# old part number -> the kit a maker sells for the same bike (section 64;
# the rows of sections 70-75 keep their part numbers)
REPLACED_BOOST_KITS: dict[str, dict] = {
    "GAR-ZX14R-TURBO": {
        "section": 64,
        "was": {
            "brand": "Turbo By Garrett",
            "model_name": "Garrett ZX-14R Turbo System",
            "reason": (
                "Garrett sells turbochargers to kit makers and no motorcycle "
                "turbo kit; no 'Turbo By Garrett' ZX-14R kit found"
            ),
        },
        "part_number": "RCC-ZX14-S1",
        "brand": "RCC Turbos",
        "model_name": "Kawasaki ZX14 Stage 1 Turbo System",
        "fits": (
            "RCC Turbos Kawasaki ZX14 Stage 1 Turbo System RCC-ZX14-S1, for the "
            "2006-2026 Kawasaki ZX14 / ZX-14R"
        ),
        # section 82: RCC's product page prints the boost by generation; the
        # row fits the 2012-on bike. No intercooler in the kit's contents.
        "overrides": {
            "forced_induction.target_boost_bar": round(4 * PSI_TO_BAR, 3),
            "forced_induction.intercooler_type": None,
            "forced_induction.intercooler_effectiveness": None,
        },
        "specs": {
            "boost_psi": 4.0,
            "boost_source": (
                "RCC prints 4 psi for the 2012-2025 ZX-14R and 6 psi for the "
                "2006-2011 bike, 260 hp at the wheel on the stock engine"
            ),
            "intercooler": "none in the kit contents",
        },
        "sourced": ["forced_induction.target_boost_bar"],
        "price_usd": 6100.0,
        "retailer": "RCC Turbos (USA)",
        "retailer_url": (
            "https://rccturbos.com/products/current-turbo-kits/kawasaki-zx14"
        ),
        "availability": "import_only",
    },
    # section 70: nitrous rows named as kits their maker does not sell, for
    # bikes the maker's real kit fits. The row keeps its part number (the
    # maker's number goes in the specifications), its shot and its mass; a
    # "match" entry narrows the fit to the engines the maker names.
    "NOS-WET-20-COMMUTER": {
        "section": 70,
        "was": {
            "brand": "NOS",
            "model_name": "NOS Wet System 20-Shot Commuter Kit",
            "reason": (
                "NOS sells no 'commuter kit'; its motorcycle kits are 4-stroke "
                "Fogger wet kits sold by cylinder count"
            ),
        },
        "part_number": "NOS-WET-20-COMMUTER",
        "maker_part_number": "03001NOS",
        "brand": "NOS",
        "model_name": "Motorcycle/ATV 4-Stroke Fogger Wet Nitrous System, 1 cylinder",
        "fits": (
            "NOS 03001NOS Motorcycle/ATV 4-Stroke Fogger wet kit for single-"
            "cylinder four-strokes over 250 cc (jets 9/12/15/17 hp, max 40 hp, "
            "2 lb bottle)"
        ),
        "match": {
            "engine_configs": ["I1"],
            "stroke_type": 4,
            "displacement_min_cc": 250,
        },
        "price_usd": None,
        "price_text": "CAD 1,276.08 (jbspowercentre.com); no USD price read",
        "retailer": "NOS / Holley (USA)",
        "retailer_url": "https://jbspowercentre.com/products/bhhv-03001nos",
        "availability": "import_only",
    },
    "NOS-WET-40-MID": {
        "section": 70,
        "was": {
            "brand": "NOS",
            "model_name": "NOS Wet System 40-Shot Mid-Size Kit",
            "reason": (
                "NOS sells no 'mid-size kit'; its motorcycle kits are 4-stroke "
                "Fogger wet kits sold by cylinder count"
            ),
        },
        "part_number": "NOS-WET-40-MID",
        "maker_part_number": "03003NOS",
        "brand": "NOS",
        "model_name": "Motorcycle/ATV 4-Stroke Fogger Wet Nitrous System, 2 cylinder",
        "fits": (
            "NOS 03003NOS Motorcycle/ATV 4-Stroke Fogger wet kit for two-"
            "cylinder four-strokes over 500 cc (jets 18/24/30/34 hp, max 50 hp)"
        ),
        "match": {
            "engine_configs": ["I2"],
            "stroke_type": 4,
            "displacement_min_cc": 500,
        },
        "price_usd": 631.65,
        "retailer": "NOS / Holley (USA)",
        "retailer_url": (
            "https://www.etektuning.com/i-30698384-nos-nitrous-oxide-system-"
            "motorcycle-atv-4-stroke-nitrous-system.html"
        ),
        "availability": "import_only",
    },
    "ZEX-DRY-30-SPORT": {
        "section": 70,
        "was": {
            "brand": "ZEX",
            "model_name": "ZEX Dry System 30-Shot Sport 400-600",
            "reason": (
                "ZEX sells no 400-600 cc kit; its dry sportbike kit is the "
                "82080 for all EFI sportbikes"
            ),
        },
        "part_number": "ZEX-DRY-30-SPORT",
        "maker_part_number": "82080",
        "brand": "ZEX",
        "model_name": "ZEX Dry Sport EFI Sportbike Nitrous System",
        "fits": (
            "ZEX 82080 EFI Sportbike Dry Nitrous System for all EFI-equipped "
            "sportbikes, adjustable from 30 to 60 hp, 2 lb bottle"
        ),
        "price_usd": 497.47,
        "retailer": "ZEX / COMP Performance Group (USA)",
        "retailer_url": "https://frsport.com/products/zex-nitrous-system-zex-dry-sport-82080",
        "availability": "import_only",
    },
    # section 71: no maker "Velocity Turbo"; Velocity Racing's Stage I kit
    # fits the 1999-2007 Hayabusa only. Boost is the printed pump-gas figure;
    # the kit contents list no intercooler.
    "VT-STAGE1-GSXR": {
        "section": 71,
        "was": {
            "brand": "Velocity Turbo",
            "model_name": "Velocity Turbo Stage 1 Hayabusa Kit",
            "reason": (
                "no maker 'Velocity Turbo' found; Velocity Racing's Stage I "
                "Hayabusa kit is for the 1999-2007 bike, on a Garrett T-28 at "
                "6 psi (pump gas), with no intercooler in its contents"
            ),
        },
        "part_number": "VT-STAGE1-GSXR",
        "maker_part_number": "not printed",
        "brand": "Velocity Racing",
        "model_name": "Suzuki GSXR 1300 Hayabusa (99-07) Stage I Turbo Kit",
        "fits": (
            "Velocity Racing Stage I turbo kit for the 1999-2007 Suzuki "
            "Hayabusa: custom Garrett T-28, 6 psi on pump gas (8 psi on race "
            "gas), no intercooler in the kit contents; made to order"
        ),
        "match": {"models": ["Hayabusa GSX1300R Gen1"]},
        "overrides": {
            "forced_induction.target_boost_bar": round(6 * PSI_TO_BAR, 3),
            "forced_induction.intercooler_type": None,
        },
        "specs": {
            "boost_psi": 6.0,
            "boost_source": "6 psi on pump gas printed by the reseller (8 psi on race gas)",
            "compressor_size": "Garrett T-28 (custom)",
            "intercooler": "none in the kit contents",
        },
        "sourced": ["forced_induction.target_boost_bar"],
        "price_usd": None,
        "price_text": (
            "no price printed (G3 Turbo lists the kit made to order; Velocity "
            "Racing's GSX-R1000 kit was reported at about USD 4,000 in 2009)"
        ),
        "retailer": "G3 Turbo (Netherlands), made to order",
        "retailer_url": "https://www.g3turbo.nl/vr-hayabusa-99-07-stage1",
        "availability": "import_only",
    },
    # section 72: ZEX sells no "50 HP" 1000 cc kit; its 50 hp-and-up
    # sportbike kit is the 82239 direct-port system for four-cylinder EFI
    # sportbikes. The 50 hp shot is the bottom of its range.
    "ZEX-50-MOTO": {
        "section": 72,
        "was": {
            "brand": "ZEX",
            "model_name": "ZEX Motorcycle 50 HP Kit",
            "reason": (
                "ZEX sells no '50 HP' 1000 cc kit; its sportbike kit from 50 hp "
                "is the 82239 direct-port system for 4-cylinder EFI sportbikes"
            ),
        },
        "part_number": "ZEX-50-MOTO",
        "maker_part_number": "82239",
        "brand": "ZEX",
        "model_name": "ZEX EFI Sportbike Direct Port Nitrous System",
        "fits": (
            "ZEX 82239 EFI Sportbike Direct Port Nitrous System, tunable from "
            "50-200 hp, for all 4-cylinder EFI-equipped sportbikes, 2 lb bottle"
        ),
        # the catalog's four-cylinder sport rows from 1000 cc that are fuel
        # injected (the carburetted FZR1000 EXUP and 1997-98 CBR1100XX are not)
        "match": {
            "engine_configs": ["I4"],
            "models": [
                "Hayabusa GSX1300R Gen1",
                "Hayabusa (2008-2012)",
                "Hayabusa (2021-2024)",
                "Hayabusa 25th Anniversary (2024)",
                "K1300S (2008-2016)",
                "Ninja 1000 (Z1000SX) (2011-2019)",
                "Ninja 1000SX (2020-2026)",
                "Ninja 1100SX (2025-2026)",
                "Ninja ZX-12R (2000-2006)",
                "Ninja ZX-14R (2012-2023)",
            ],
        },
        "price_usd": 1112.29,
        "retailer": "ZEX / COMP Performance Group (USA)",
        "retailer_url": "https://frsport.com/products/zex-nitrous-system-sport-bike-efi-82239",
        "availability": "import_only",
    },
    # section 74: Nitrous Express's 4-cylinder dry kit for any sportbike air
    # lid; the row's 40 hp lies between its 25 and 50 hp jets.
    "NX-40-DRY": {
        "section": 74,
        "was": {
            "brand": "Nitrous Express",
            "model_name": "NX Motorcycle 40 HP Dry Kit",
            "reason": (
                "Nitrous Express sells no '40 HP dry kit'; its dry sportbike kit "
                "is the 62000 for four-cylinder engines, jetted 15-200 hp"
            ),
        },
        "part_number": "NX-40-DRY",
        "maker_part_number": "62000-1.0P",
        "brand": "Nitrous Express",
        "model_name": "Motorcycle 4-Cylinder Dry System-1.0Lb Bottle",
        "fits": (
            "Nitrous Express 62000-1.0P dry direct-port kit for four-cylinder "
            "engines, 'any Sportbike air lid'; jetting for 15, 20, 25, 50, 75, "
            "100, 150 and 200 hp; 1.0 lb bottle"
        ),
        "match": {"engine_configs": ["I4"]},
        "price_usd": 457.41,
        "retailer": "Nitrous Express (USA)",
        "retailer_url": (
            "https://nitrousexpress.com/4-cyl-nitrous-systems/"
            "motorcycle-4-cylinder-dry-system-1-0lb-bottle"
        ),
        "availability": "import_only",
    },
    # section 75: NOS's Fogger kit for four-cylinder four-strokes over 700 cc
    # (section 68 found it; the row stood for it without its name).
    "NOS-WET-60-LITRE": {
        "section": 75,
        "was": {
            "brand": "NOS",
            "model_name": "Wet System 60-Shot Litre+ Kit",
            "reason": (
                "NOS sells no 'Litre+ kit'; its motorcycle kit for big fours is "
                "the 03008NOS 4-stroke Fogger for four-cylinder engines over "
                "700 cc"
            ),
        },
        "part_number": "NOS-WET-60-LITRE",
        "maker_part_number": "03008NOS",
        "brand": "NOS",
        "model_name": "Motorcycle/ATV 4-Stroke Fogger Wet Nitrous System, 4 cylinder",
        "fits": (
            "NOS 03008NOS Motorcycle/ATV 4-Stroke Fogger wet kit for four-"
            "cylinder four-strokes over 700 cc (jets 36/48/60/68 hp, max 125 "
            "hp, 2 lb bottle)"
        ),
        "match": {"engine_configs": ["I4"], "stroke_type": 4},
        "price_usd": 1699.95,
        "retailer": "NOS / Holley (USA)",
        "retailer_url": (
            "https://etektuning.com/i-30698424-nos-nitrous-oxide-system-"
            "motorcycle-atv-4-stroke-nitrous-system.html"
        ),
        "availability": "import_only",
    },
    # section 75: DynoTune's dry kits name Harley-Davidson and Victory EFI
    # bikes, not Indian; jets 15/30/40 hp, "up to an additional 80HP".
    "DT-HD-EFI-1B": {
        "section": 75,
        "was": {
            "brand": "DynoTune",
            "model_name": "Harley/Victory EFI Nitrous System — Single Bottle",
            "reason": (
                "DynoTune's kit is a dry kit for Harley-Davidson and Victory EFI "
                "motorcycles, not a wet kit, and names no Indian"
            ),
        },
        "part_number": "DT-HD-EFI-1B",
        "maker_part_number": "602.71",
        "brand": "DynoTune",
        "model_name": "Harley & Victory EFI Motorcycles-Single Bottle",
        "fits": (
            "DynoTune 602.71 dry nitrous kit 'for Harley and Victory efi "
            "motorcycles', jets 15/30/40 hp ('up to an additional 80HP'), one "
            "12 oz bottle"
        ),
        "match": {"manufacturers": ["Harley-Davidson"]},
        "specs": {"type": "dry_efi"},
        "price_usd": 349.0,
        "retailer": "DynoTune Nitrous (USA)",
        "retailer_url": (
            "https://www.dynotunenitrous.com/store/scripts/prodView.asp?idproduct=289"
        ),
        "availability": "import_only",
    },
    "DT-HD-EFI-2B": {
        "section": 75,
        "was": {
            "brand": "DynoTune",
            "model_name": "Harley EFI Nitrous System — Twin Bottle",
            "reason": (
                "DynoTune's kit is a dry kit for Harley-Davidson and Victory EFI "
                "motorcycles, not a wet kit, and names no Indian"
            ),
        },
        "part_number": "DT-HD-EFI-2B",
        "maker_part_number": "602.72",
        "brand": "DynoTune",
        "model_name": "Harley & Victory EFI Motorcycles-Twin Bottles",
        "fits": (
            "DynoTune 602.72 dry nitrous kit 'for Harley and Victory efi "
            "motorcycles', jets 15/30/40 hp ('up to an additional 80HP'), two "
            "12 oz bottles"
        ),
        "match": {"manufacturers": ["Harley-Davidson"]},
        "specs": {"type": "dry_efi"},
        "price_usd": 549.0,
        "retailer": "DynoTune Nitrous (USA)",
        "retailer_url": (
            "http://www.dynotunenitrous.com/store/scripts/prodView.asp?idproduct=290"
        ),
        "availability": "import_only",
    },
    # section 84: the Hayabusa kit Schnitz Racing sells is RCC's
    "SCH-TURBO-HAYA": {
        "section": 84,
        "was": {
            "brand": "Schnitzer",
            "model_name": "Turbo Kit Hayabusa",
            "reason": (
                "AC Schnitzer makes BMW accessories and no turbo kit; the "
                "Hayabusa turbo kits Schnitz Racing sells are RCC Turbos'"
            ),
        },
        "part_number": "RCC-BUSA08-S1",
        "brand": "RCC Turbos",
        "model_name": "Stage 1 Turbo Kit Hayabusa (2008-2020)",
        "fits": (
            "RCC Turbos Stage 1 turbo kit RCC-BUSA08-S1 for the 2008-2020 "
            "Suzuki Hayabusa, sold by Schnitz Racing"
        ),
        "match": {"models": ["Hayabusa (2008-2012)"]},
        "overrides": {
            "forced_induction.target_boost_bar": round(4 * PSI_TO_BAR, 3),
            "forced_induction.intercooler_type": None,
            "forced_induction.intercooler_effectiveness": None,
        },
        "specs": {
            "boost_psi": 4.0,
            "boost_source": (
                "'we recommend only running 4 psi of boost as a bolt on kit' "
                "(Schnitz Racing's page)"
            ),
            "claimed_gain": "230 hp on pump fuel without engine work",
            "intercooler": "none in the kit contents",
        },
        "drop_specs": ["product_check"],
        "sourced": ["forced_induction.target_boost_bar"],
        "price_usd": 5300.0,
        "retailer": "Schnitz Racing (USA)",
        "retailer_url": (
            "https://store.schnitzracing.com/turbo-kit-stage-1-suzuki-hayabusa-08-20/"
        ),
        "availability": "import_only",
    },
}

_PARAMS = ("param_overrides", "param_deltas", "param_multipliers")


def _loads(v):
    if not v:
        return {}
    return json.loads(v) if isinstance(v, str) else dict(v)


def boost_bar(pn: str) -> float:
    return round(MAKER_BOOST_KITS[pn]["boost_psi"] * PSI_TO_BAR, 3)


def fitment_rules(pn: str) -> dict:
    e = MAKER_BOOST_KITS[pn]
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
    e = MAKER_BOOST_KITS[pn]
    overrides = {
        "forced_induction.boost_type": e.get("boost_type", "sc_centrifugal"),
        "forced_induction.target_boost_bar": boost_bar(pn),
    }
    # an intercooler the kit has; none written (the model's "none") otherwise
    intercooler = e.get("intercooler", "a2a")
    if intercooler:
        overrides["forced_induction.intercooler_type"] = intercooler
    return {
        "param_overrides": overrides,
        "param_deltas": None,
        "param_multipliers": None,
    }


def specifications(pn: str) -> dict:
    e = MAKER_BOOST_KITS[pn]
    specs = {
        **e["specs"],
        "boost_psi": e["boost_psi"],
        "boost_source": f"{e['boost_psi']:g} psi printed by the maker",
        "maker_part_number": e["code"],
        "price_printed": f"USD {e['price_usd']:.2f} ({e['price_where']})",
        "weight": "not printed; no mass change written",
        "fitment_pages": list(e["urls"]),
        "added": {
            "audit": f"mod audit section {e['section']}",
            "reason": e.get(
                "reason",
                "the maker's own kit for the bike, in place of the generic "
                "boost rows removed in section 61",
            ),
        },
    }
    return marked_specs({"specifications": specs, **params(pn)})


def row_values(pn: str) -> dict:
    e = MAKER_BOOST_KITS[pn]
    p = params(pn)
    inr = round(e["price_usd"] * FX_TO_INR["USD"], 2)
    return {
        "brand": e["brand"],
        "model_name": e["model_name"],
        "fitment_rules": json.dumps(fitment_rules(pn)),
        "fitment_notes": e["fits"],
        "specifications": json.dumps(specifications(pn)),
        **{k: (json.dumps(p[k]) if p[k] else None) for k in _PARAMS},
        "price_inr": inr,
        "mrp_inr": inr,
        "price_usd": e["price_usd"],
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


def apply_maker_boost_kits(conn, *, min_id: int = 0, dry_run: bool = False) -> dict:
    """Add each row of ``MAKER_BOOST_KITS`` that is missing, and rewrite one
    that differs. Rows with ``id <= min_id`` are left alone. Idempotent.
    Returns ``{"added", "changed", "unchanged"}`` (part numbers).
    """
    added, changed, unchanged = [], [], []
    (cat_id,) = conn.execute(
        "SELECT id FROM parts_categories WHERE name = ?", (CATEGORY,)
    ).fetchone()
    for pn in MAKER_BOOST_KITS:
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


def replaced_from(old_pn: str) -> dict:
    e = REPLACED_BOOST_KITS[old_pn]
    return {
        "part_number": old_pn,
        "brand": e["was"]["brand"],
        "model_name": e["was"]["model_name"],
        "reason": e["was"]["reason"],
        "audit": f"mod audit section {e['section']}",
    }


def replaced_values(
    old_pn: str, specs: dict, rules: dict, current: dict | None = None
) -> dict:
    """The row's identity, price and fit text as the maker's kit. Its boost,
    shot, mass and fit rule stay as shipped (the makers print no weight),
    except the keys an entry's ``match`` names and the printed values in its
    ``overrides`` (None drops a key). An entry without a USD price keeps the
    row's shipped price (``current``)."""
    e = REPLACED_BOOST_KITS[old_pn]
    current = current or {}
    specs = dict(specs)
    specs["maker_part_number"] = e.get("maker_part_number", e["part_number"])
    if e["price_usd"] is None:
        specs["price_printed"] = f"{e['price_text']}; the shipped price stays"
    else:
        specs["price_printed"] = f"USD {e['price_usd']:.2f} ({e['retailer_url']})"
    specs["weight"] = "not printed; the shipped mass change stays, unsourced"
    specs["replaced_from"] = replaced_from(old_pn)
    specs.update(e.get("specs", {}))
    for key in e.get("drop_specs", ()):
        specs.pop(key, None)
    if e.get("sourced") and specs.get("unsourced"):
        specs["unsourced"] = [k for k in specs["unsourced"] if k not in e["sourced"]]
    overrides = _loads(current.get("param_overrides"))
    for k, v in e.get("overrides", {}).items():
        if v is None:
            overrides.pop(k, None)
        else:
            overrides[k] = v
    rules = json.loads(json.dumps(rules or {}))
    rules["description"] = e["fits"]
    if e.get("match"):
        rules["match"] = {**rules.get("match", {}), **e["match"]}
    if e["price_usd"] is None:
        inr = current.get("price_inr")
        prices = {
            "price_inr": inr,
            "mrp_inr": current.get("mrp_inr", inr),
            "price_usd": current.get("price_usd"),
        }
    else:
        inr = round(e["price_usd"] * FX_TO_INR["USD"], 2)
        prices = {"price_inr": inr, "mrp_inr": inr, "price_usd": e["price_usd"]}
    return {
        "part_number": e["part_number"],
        "brand": e["brand"],
        "model_name": e["model_name"],
        "fitment_rules": json.dumps(rules),
        "fitment_notes": e["fits"],
        "specifications": json.dumps(specs),
        "param_overrides": json.dumps(overrides) if overrides else None,
        **prices,
        "retailer": e["retailer"],
        "retailer_url": e["retailer_url"],
        "availability": e["availability"],
        "last_price_check": PRICE_CHECKED,
    }


def replaced_seed_entry(part: dict) -> dict:
    """The seed's dict for a row written as ``part``: the kit its maker sells
    (part number, maker, name, price), with the figures ``part`` was written
    with. ``apply_replaced_boost_kits`` then writes the rest."""
    old_pn = part["part_number"]
    e = REPLACED_BOOST_KITS[old_pn]
    values = replaced_values(
        old_pn,
        part.get("specs") or {},
        part["fitment_rules"],
        {
            "price_inr": part.get("price_inr"),
            "param_overrides": part.get("param_overrides"),
        },
    )
    out = dict(part)
    out.update(
        part_number=e["part_number"],
        brand=e["brand"],
        model_name=e["model_name"],
        specs=json.loads(values["specifications"]),
        fitment_rules=json.loads(values["fitment_rules"]),
        param_overrides=_loads(values["param_overrides"]) or None,
        price_inr=values["price_inr"],
        availability=e["availability"],
        retailer=e["retailer"],
    )
    return out


_REPLACED_KEYS: tuple[str, ...] = (
    "part_number",
    "brand",
    "model_name",
    "fitment_rules",
    "fitment_notes",
    "specifications",
    "param_overrides",
    "price_inr",
    "mrp_inr",
    "price_usd",
    "retailer",
    "retailer_url",
    "availability",
    "last_price_check",
)


def apply_replaced_boost_kits(conn, *, min_id: int = 0, dry_run: bool = False) -> dict:
    """Rewrite each row of ``REPLACED_BOOST_KITS`` (found by its old or new
    part number) as the maker's kit. Rows with ``id <= min_id`` are left
    alone. Idempotent. Returns ``{"changed", "unchanged", "missing"}`` (old
    part numbers).
    """
    changed, unchanged, missing = [], [], []
    for old_pn, e in REPLACED_BOOST_KITS.items():
        row = conn.execute(
            f"SELECT id, {', '.join(_REPLACED_KEYS)} FROM parts "
            "WHERE part_number IN (?, ?)",
            (old_pn, e["part_number"]),
        ).fetchone()
        if row is None:
            missing.append(old_pn)
            continue
        if row[0] <= min_id:
            continue
        current = dict(zip(_REPLACED_KEYS, row[1:]))
        values = replaced_values(
            old_pn,
            _loads(current["specifications"]),
            _loads(current["fitment_rules"]),
            current,
        )
        if all(_same(k, current[k], values[k]) for k in _REPLACED_KEYS):
            unchanged.append(old_pn)
            continue
        changed.append(old_pn)
        if dry_run:
            continue
        conn.execute(
            "UPDATE parts SET "
            + ", ".join(f"{k}=?" for k in _REPLACED_KEYS)
            + ", updated_at=CURRENT_TIMESTAMP WHERE id=?",
            (*(values[k] for k in _REPLACED_KEYS), row[0]),
        )
    if not dry_run:
        conn.commit()
    return {"changed": changed, "unchanged": unchanged, "missing": missing}
