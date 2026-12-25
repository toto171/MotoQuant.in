"""
MotoQuant — real products for the bikes the audit left without one (Dec 2026)
=============================================================================

Sections 85 and 86 of the December 2026 mod audit
(``reports/mod_audit_2026_12.md``). Removing phantom parts (sections 77 to 83)
left bikes with no quickshifter or lowering kit to choose, and the searches
found real products the catalog did not carry. Each row here is a product its
maker or a dealer lists for the bikes it fits, by name (fitment key
``models``); a bike no list names keeps its gap.

Section 85, single products:

* HealTech's iQSE-1 for the small bikes its compatibility list names;
* Dynojet's stand-alone quickshifter 4-133 for the Indian Scout;
* STM's FKT-S100 slipper clutch for the KTM 390s;
* RCC's billet fuel rail for the 2007-08 GSX-R1000;
* Pingel's wheelie bars for the Kawasaki ZX-14 and ZX-10R. Pingel's pages
  print the bike and nothing else, so price and weight are estimates, as on
  its other three rows.

Section 86, Soupy's Performance adjustable lowering links (``LOWERING_KITS``):
one row per make and printed drop. The drop is printed; what it does to the
centre of gravity is not, so ``chassis.cog_height_mm`` follows the convention
of the Soupy's rows already in the catalog (``cog_drop_mm``) and stays marked
unsourced. A catalog row is fitted when its years meet the years in the kit's
title.

Section 88: the generic 8, 10 and 12 inch wheelie bars all ran at the
simulator's default length (450 mm), so the shortest was the best of the three
for its weight. Each now writes the length it is sold as
(``GENERIC_BAR_MM``). They name no maker, and nothing was found to rename them
to; they stay labelled Generic with an unsourced weight.

Every fit was read twice (``scripts/mod_evidence_2026_12.json``, "gap_rows").
``scripts/patch_2026_12_26_gap_rows.py`` writes the same rows to an existing
database. Idempotent.
"""

from __future__ import annotations

import json
from statistics import median

from .chamber_makers import FX_TO_INR
from .value_sources import marked_specs

PRICE_CHECKED = "2026-12-25"
_COG = "chassis.cog_height_mm"
_MASS = "chassis.dry_mass_kg"
_QS = "drivetrain.quickshifter"
_SHIFT_MS = "drivetrain.total_shift_time_ms"
_PARAMS = ("param_overrides", "param_deltas", "param_multipliers")

# part number -> the row. ``price`` is (amount, currency, where it is printed)
# or, where no price is printed, an estimate in rupees.
GAP_ROWS: dict[str, dict] = {
    "HT-IQSE1-SMALL": {
        "section": 85,
        "category": "quickshifter",
        "brand": "Healtech",
        "model_name": "iQSE-1 Quickshifter (small bikes, by bike)",
        "makes": ("Honda", "Hyosung", "KTM", "Kawasaki", "Suzuki", "Yamaha"),
        "bikes": (
            "300 EXC TPI (2018-2024)",
            "GSX-R125 (2017-2026)",
            "GSX-S125 (2017-2026)",
            "GT250R (2008-2016)",
            "Grom MSX125 (2022-2026)",
            "KLX 230 (2020-2026)",
            "KLX300 (2021-2026)",
            "MT-125 (2020-2026)",
            "Monkey 125 (2022-2026)",
            "Versys-X 300 (2017-2024)",
            "YZF-R125 (2019-2024)",
            "YZF-R15 V1 (2008-2011)",
            "YZF-R15 V2 (2011-2017)",
            "YZF-R15 V3 (2017-2021)",
        ),
        "fits": "HealTech iQSE-1 for the small bikes on its compatibility list",
        "specs": {"type": "up-only"},
        "param_overrides": {_QS: True, _SHIFT_MS: 60.0},
        "price": (367.99, "USD", "Sportbike Track Gear, for the YZF-R15"),
        "retailer": "Sportbike Track Gear (USA)",
        "availability": "import_only",
        "urls": (
            "https://healtech-east.eu/quickshifter-easy-iqse-compatibility-list/",
        ),
    },
    "DJ-4-133": {
        "section": 85,
        "category": "quickshifter",
        "brand": "Dynojet",
        "model_name": "Stand-Alone Quickshifter Kit Indian Scout",
        "makes": ("Indian",),
        "bikes": ("Scout (2015-2024)",),
        "fits": "Dynojet quickshifter kit 4-133 for the 2015-2023 Indian Scout",
        "specs": {"type": "up-only", "maker_part_number": "4-133"},
        "param_overrides": {_QS: True, _SHIFT_MS: 55.0},
        "price": (469.99, "USD", "Dynojet; list 522.21"),
        "retailer": "Dynojet (USA)",
        "availability": "order",
        "delivery_days": 14,
        "urls": (
            "https://www.dynojet.com/quickshifter-kit-15-18-i-m-scout-1/",
            "https://www.revzilla.com/motorcycle/"
            "dynojet-standalone-quickshifter-kit-for-indian-scout-2015-2019",
        ),
    },
    "STM-FKT-S100": {
        "section": 85,
        "category": "clutch_kit",
        "brand": "STM",
        "model_name": "S100 Wet Slipper Clutch KTM 390",
        "makes": ("KTM",),
        "bikes": ("390 Adventure (2020-2024)", "Duke 390 (2017-2023)"),
        "fits": (
            "STM FKT-S100 slipper clutch for the KTM 390 Duke (2016-2020) and "
            "390 Adventure (2020)"
        ),
        "specs": {"type": "slipper", "maker_part_number": "FKT-S100"},
        "param_overrides": {
            "drivetrain.clutch_type": "slipper",
            "clutch.clutch_type": "slipper",
        },
        "price": (1029.74, "EUR", "Motostorm; list 1,211.46"),
        "retailer": "Motostorm (Italy)",
        "availability": "import_only",
        "urls": (
            "https://www.motostorm.it/en/accessories/motorcycle-parts/"
            "stm-s100-wet-slipper-clutch-ktm-390.html",
        ),
    },
    "RCC-0708BFR": {
        "section": 85,
        "category": "fuel_system",
        "brand": "RCC Turbos",
        "model_name": "Billet Fuel Rail Suzuki GSX-R1000 (2007-2008)",
        "makes": ("Suzuki",),
        "bikes": ("GSX-R 1000 (2007-2008)",),
        "fits": "RCC billet fuel rail for the 2007-2008 Suzuki GSX-R1000",
        "specs": {
            "type": "fuel_rail",
            "material": "billet_aluminum",
            "maker_part_number": "RCC-0708BFROEM (stock injectors) / "
            "RCC-0708BFROS (oversize injectors)",
        },
        "price": (255.0, "USD", "Hard Times Parts"),
        "retailer": "Hard Times Parts (USA)",
        "availability": "import_only",
        "urls": (
            "https://www.hardtimesparts.com/products/"
            "rcc-billet-fuel-rail-07-08-gsxr-1000",
            "https://rccturbos.com/products/turbo-system-parts/"
            "gsxr-1000-billet-fuel-rail-for-oversize-injectors-07-08",
        ),
    },
    "PIN-WB-ZX14": {
        "section": 85,
        "category": "wheelie_bar",
        "brand": "Pingel",
        "model_name": "Wheelie Bar Kawasaki ZX-14",
        "makes": ("Kawasaki",),
        "bikes": ("Ninja ZX-14R (2012-2023)", "ZZR1400 (2006-2011)"),
        "fits": "Pingel wheelie bar for the Kawasaki ZX-14 (its page prints no years)",
        "specs": {"position": "rear"},
        "param_overrides": {"wheelie.wheelie_bar": True},
        "param_deltas": {_MASS: 4.5},
        "price": 65000.0,
        "retailer": "Pingel Enterprise (USA)",
        "availability": "order",
        "urls": ("https://pingelonline.com/wheelie-bars/kzx14.asp",),
    },
    "PIN-WB-ZX10R": {
        "section": 85,
        "category": "wheelie_bar",
        "brand": "Pingel",
        "model_name": "Wheelie Bar Kawasaki ZX-10R",
        "makes": ("Kawasaki",),
        "bikes": (
            "Ninja ZX-10R (2004-2005)",
            "Ninja ZX-10R (2006-2007)",
            "Ninja ZX-10R (2008-2010)",
            "Ninja ZX-10R (2011-2015)",
            "Ninja ZX-10R (2021-2024)",
        ),
        "fits": "Pingel wheelie bar for the Kawasaki ZX-10R (its page prints no years)",
        "specs": {"position": "rear"},
        "param_overrides": {"wheelie.wheelie_bar": True},
        "param_deltas": {_MASS: 4.2},
        "price": 55000.0,
        "retailer": "Pingel Enterprise (USA)",
        "availability": "order",
        "urls": ("https://www.pingelonline.com/wheelie-bars/kzx10r.asp",),
    },
}

# generic wheelie bar -> the length it is sold as, mm
GENERIC_BAR_MM: dict[str, float] = {
    "WB-8IN": 203.2,
    "WB-10IN": 254.0,
    "WB-12IN": 304.8,
}
_BAR_LENGTH = "wheelie.bar_length_mm"

# printed drop, inches -> centre-of-gravity change, mm. 4 and 1.5 in are the
# values of the Soupy's rows written in July 2026, 1 in is Brock's 25 mm link;
# the others lie between them.
_COG_BY_DROP: dict[float, float] = {
    4.0: -40.0,
    3.0: -30.0,
    2.0: -25.0,
    1.5: -20.0,
    1.4: -18.0,
    1.0: -12.5,
}

# (part number, make, printed drop in inches) -> catalog bike: (years in the
# kit's title, price in USD).
LOWERING_KITS: dict[tuple[str, str, float], dict[str, tuple[str, float]]] = {
    ("SOUPY-LL-APR-4", "Aprilia", 4.0): {
        "RSV Mille (2001-2004)": ("RSV1000 Mille R SP 1998-2003", 119),
        "RSV4 1000 (2009-2014)": ("RSV4 Factory 1000 1100 All Years", 213),
        "RSV4 Factory (2021-2024)": ("RSV4 Factory 1000 1100 All Years", 213),
        "RSV4 1100 Factory FW1A (2025-2026)": (
            "RSV4 Factory 1000 1100 All Years",
            213,
        ),
        "Tuono V4 1100 (2021-2024)": ("Tuono & Factory 1000 1100 2011 And Up", 213),
        "Tuono V4 Factory (2025-2026)": (
            "Tuono & Factory 1000 1100 2011 And Up",
            213,
        ),
    },
    ("SOUPY-LL-BMW-4", "BMW", 4.0): {
        "S 1000 RR (2015-2018)": ("S1000RR 2009-2019", 170),
    },
    ("SOUPY-LL-BMW-3", "BMW", 3.0): {
        "K1300S (2008-2016)": ("K1300S", 150),
    },
    ("SOUPY-LL-BMW-1.5", "BMW", 1.5): {
        "G310GS (2017-2026)": ("G310GS All Years", 79),
        "G310R (2017-2026)": ("G310R All Years", 79),
    },
    ("SOUPY-LL-BMW-1", "BMW", 1.0): {
        "M 1000 R (2023-2026)": ("M1000R All Years", 133),
        "S 1000 RR (2019-2024)": ("S1000RR 2020 And Up", 133),
        "S1000R (2021-2024)": ("S1000R 2021 And Up", 133),
    },
    ("SOUPY-LL-DUC-4", "Ducati", 4.0): {
        "1098 (2007-2008)": ("1098 S R All Years", 150),
        "848 (2008-2010)": ("848 Evo All Years", 150),
        "848 EVO (2011-2013)": ("848 Evo All Years", 150),
        "959 Panigale (2016-2019)": ("959 Panigale All Years", 150),
        "996 Biposto (1999-2001)": ("996 S SPS R All Years", 150),
        "Panigale V2 (2020-2024)": ("Panigale V2 V2S Up To 2024", 150),
        "Panigale V4 (2018-2024)": ("Panigale V4 Up To 2024", 157),
        "Panigale V4 (2025)": ("Panigale V4 V4S 2025 And Up", 150),
        "Streetfighter V2 (2022-2025)": ("Streetfighter V2 Up To 2024", 150),
        "Streetfighter V4 (2020-2024)": ("Streetfighter V4 V4S Up To 2024", 157),
        "Streetfighter V4S (2024)": ("Streetfighter V4 V4S Up To 2024", 157),
        "Streetfighter V4S (2025)": ("Streetfighter V4 V4S 2025 And Up", 150),
    },
    ("SOUPY-LL-HON-4", "Honda", 4.0): {
        "CB1000 Hornet SP (2025-2026)": ("CB1000 Hornet SP All Years", 155),
        "CB500F (2019-2026)": ("CB500F 2019 And Up", 155),
        "CB500X (2019-2024)": ("CB500X 2019 And Up", 155),
        "CB750 Hornet (2023-2026)": ("CB750 Hornet All Years", 155),
        "CBR 1000RR Fireblade (2004-2007)": ("CBR1000RR 2004-2007", 170),
        "CBR 1000RR Fireblade SP (2017-2019)": ("CBR1000RR 2008 And Up", 150),
        "CBR 250R (2011-2019)": ("CBR250R All Years", 170),
        "CBR 600RR (2007-2012)": ("CBR600RR 2007 And Up", 150),
        "CBR 600RR (2013-2020)": ("CBR600RR 2007 And Up", 150),
        "CBR1000RR (2008-2012)": ("CBR1000RR 2008 And Up", 150),
        "CBR300R (2014-2018)": ("CBR300R All Years", 170),
        "CBR500R (2022-2026)": ("CBR500R 2019 And Up", 155),
        "CBR600RR (2024-2026)": ("CBR600RR 2007 And Up", 150),
        "CBR954RR Fireblade (2002-2003)": ("CBR954RR All Years", 150),
        "CRF1100L Africa Twin (2020-2026)": ("Africa Twin 1000 1100", 180),
        "CRF1100L Africa Twin Adventure Sports (2020-2026)": (
            "Africa Twin 1000 1100",
            180,
        ),
        "NC750X (2021-2026)": ("NC750X All Years", 145),
        "NT1100 (2022-2026)": ("NT1100", 180),
        "NX500 (2024-2026)": ("NX500 2024 And Up", 155),
        "VFR800F Interceptor (2014-2021)": ("VFR800 Interceptor All Years", 150),
        "X-ADV 750 (2021-2026)": ("X-ADV", 137),
        "XL750 Transalp (2023-2026)": ("Transalp 750 XL750", 180),
    },
    ("SOUPY-LL-KAW-4", "Kawasaki", 4.0): {
        "Ninja 400 (2018-2024)": ("Ninja 400 All Years", 156),
        "Ninja 500 (2024-2026)": ("Ninja 500 2024 And Up", 166),
        "Ninja H2 (2015-2016)": ("H2 H2R H2SX ZH2 All Years", 137),
        "Ninja H2 (2017-2018)": ("H2 H2R H2SX ZH2 All Years", 137),
        "Ninja H2 (2019-2023)": ("H2 H2R H2SX ZH2 All Years", 137),
        "Ninja H2 SX (2018-2023)": ("H2 H2R H2SX ZH2 All Years", 137),
        "Ninja H2 SX SE+ (2024-2026)": ("H2 H2R H2SX ZH2 All Years", 137),
        "Ninja H2R (2015-2026)": ("H2 H2R H2SX ZH2 All Years", 137),
        "Ninja ZX-10R (2004-2005)": ("ZX-10R 2004-2010", 137),
        "Ninja ZX-10R (2006-2007)": ("ZX-10R 2004-2010", 137),
        "Ninja ZX-10R (2008-2010)": ("ZX-10R 2004-2010", 137),
        "Ninja ZX-10R (2021-2024)": ("ZX-10R 2016-2025", 150),
        "Ninja ZX-12R (2000-2006)": ("ZX-12 2000-2005", 137),
        "Ninja ZX-6R (2003-2004)": ("ZX-6R 636 2003-2006", 137),
        "Ninja ZX-6R (2009-2012)": ("ZX-6R 1995-2012", 137),
        "Ninja ZX-6R (2019-2024)": ("ZX-6R 2013-2020", 137),
        "Ninja ZX-7R (2000-2003)": ("ZX-7R All Years", 137),
        "Ninja ZX-9R (2000-2003)": ("ZX-9R 1998-2003", 137),
        "Versys-X 300 (2017-2024)": ("Versys-X 300 2017 And Up", 147),
        "Z H2 (2020-2025)": ("H2 H2R H2SX ZH2 All Years", 137),
        "Z H2 SE (2024-2025)": ("H2 H2R H2SX ZH2 All Years", 137),
        "Z750 (2007-2012)": ("Z750 All Years", 137),
        "Z800 (2013-2016)": ("Z800 2013 And Up", 137),
        "Z900 (2020-2024)": ("Z900 2017 And Up", 155),
        "Z900 (2025-2026)": ("Z900 2017 And Up", 155),
        "ZX-9R Ninja (1994-1997)": ("ZX-9R 1994-1997", 137),
    },
    ("SOUPY-LL-KAW-2", "Kawasaki", 2.0): {
        "Ninja 650 (2020-2024)": ("Ninja 650 2017 And Up", 155),
        "Z 650 (2017-2024)": ("Z650 2017 And Up", 155),
    },
    ("SOUPY-LL-KAW-1.4", "Kawasaki", 1.4): {
        "Versys 650 (2015-2020)": ("Versys 650 2015 And Up", 69),
        "Versys 650 (2021-2024)": ("Versys 650 2015 And Up", 69),
    },
    ("SOUPY-LL-SUZ-4", "Suzuki", 4.0): {
        "GSX-8R (2024-2026)": ("GSX-8R All Years", 180),
        "GSX-8S (2023-2026)": ("GSX-8S All Years", 180),
        "GSX-R 1000 (2001-2002)": ("GSXR1000 2001-2006", 137),
        "GSX-R 1000 (2003-2004)": ("GSXR1000 2001-2006", 137),
        "GSX-R 1000 (2007-2008)": ("GSXR1000 2007-2008", 170),
        "GSX-R 1000 (2009-2011)": ("GSXR1000 2009 And Up", 198),
        "GSX-R 1000 (2017-2023)": ("GSXR1000 2009 And Up", 198),
        "GSX-R 1000 K5/K6": ("GSXR1000 2001-2006", 137),
        "GSX-R 600 (2006-2007)": ("GSXR600 2006-2010", 170),
        "GSX-R 600 (2008-2010)": ("GSXR600 2006-2010", 170),
        "GSX-R 600 (2011-2024)": ("GSXR600 2011 And Up", 198),
        "GSX-R 750 (2008-2010)": ("GSXR750 2006-2010", 170),
        "GSX-R 750 (2011-2024)": ("GSXR750 2011 And Up", 198),
        "GSX-R1000R (2026)": ("GSXR1000 2009 And Up", 198),
        "GSX-R750 K6 (2006-2007)": ("GSXR750 2006-2010", 170),
        "GSX-S1000 (2021-2024)": ("GSX-S1000 2015 And Up", 201),
        "GSX-S750 (2015-2016)": ("GSX-S750 All Years", 158),
        "GSX-S750 (2017-2021)": ("GSX-S750 All Years", 158),
        "SV650 (2016-2026)": ("SV650 2017 And Up", 137),
        "SV650X (2018-2020)": ("SV650X All Years", 137),
        "SV650X (2021-2024)": ("SV650X All Years", 137),
        "V-Strom 650 (DL650) (2012-2016)": ("V-Strom 650 DL650 All Years", 137),
        "V-Strom 650 (DL650) (2017-2023)": ("V-Strom 650 DL650 All Years", 137),
        "V-Strom 800DE (2023-2026)": ("V-Strom 800 DL800 All Years", 170),
    },
    ("SOUPY-LL-SUZ-3", "Suzuki", 3.0): {
        "V-Strom 1050 (2020-2022)": ("V-Strom 1050 DL1050 All Years", 150),
        "V-Strom 1050 (2023-2026)": ("V-Strom 1050 DL1050 All Years", 150),
    },
    ("SOUPY-LL-TRI-4", "Triumph", 4.0): {
        "Daytona 675 (2013-2017)": ("Daytona 675 R 2006-2019", 157),
        "Street Triple 675 (2007-2012)": ("Street Triple 2008-2017", 157),
        "Street Triple 765 R (2023-2026)": (
            "Street Triple 765 S R RS 2018 And Up",
            157,
        ),
        "Street Triple 765 RS (2020-2024)": (
            "Street Triple 765 S R RS 2018 And Up",
            157,
        ),
    },
    ("SOUPY-LL-TRI-3", "Triumph", 3.0): {
        "Tiger 900 GT Pro (2024-2026)": ("Tiger 900 GT & Pro", 157),
        "Tiger 900 Rally (2020-2023)": ("Tiger 900 Rally / Pro All Years", 157),
        "Tiger 900 Rally Pro (2024-2026)": ("Tiger 900 Rally / Pro All Years", 157),
    },
    ("SOUPY-LL-YAM-4", "Yamaha", 4.0): {
        "FJR1300 (2013-2015)": ("FJR1300 2006 And Up", 145),
        "FJR1300 (2016-2022)": ("FJR1300 2006 And Up", 145),
        "FZ1 Fazer (2006-2015)": ("FZ1 2006-2017", 150),
        "MT-07 (2018-2024)": ("MT-07 All Years", 193),
        "MT-07 (2025-2026)": ("MT-07 All Years", 193),
        "MT-09 (2021-2024)": ("MT-09 2021 And Up", 150),
        "MT-09 SP (2021-2024)": ("MT-09 2021 And Up", 150),
        "MT-09 Y-AMT (2024-2026)": ("MT-09 2021 And Up", 150),
        "MT-10 (2016-2021)": ("MT-10 2016 And Up", 137),
        "MT-10 SP (2022-2026)": ("MT-10 2016 And Up", 137),
        "Tenere 700 (2019-2026)": ("Tenere 700 T7 2019-2024 / 2025 And Up", 145),
        "Tracer 9 GT (2021-2026)": ("Tracer 9 GT 2021 And Up", 150),
        "XSR700 (2018-2020)": ("XSR700 All Years", 193),
        "XSR700 (2021-2024)": ("XSR700 All Years", 193),
        "XSR900 (2022-2026)": ("XSR900 2022 And Up", 150),
        "YZF-R1 (2002-2003)": ("R1 2002-2003", 150),
        "YZF-R1 (2004-2006)": ("R1 2004-2006", 150),
        "YZF-R1 (2007-2008)": ("R1 2007-2008", 150),
        "YZF-R1 (2009-2014)": ("R1 2009-2014", 150),
        "YZF-R1 (2015-2019)": ("R1 2015 And Up", 137),
        "YZF-R1 4C8": ("R1 2007-2008", 150),
        "YZF-R1M (2015-2023)": ("R1M 2015 And Up", 137),
        "YZF-R6 (13S) (2008-2016)": ("R6 2006-2020", 137),
        "YZF-R6 (2006-2007)": ("R6 2006-2020", 137),
        "YZF-R6 (2017-2022)": ("R6 2006-2020", 137),
        "YZF-R6 (5SL) (2003-2005)": ("R6 2003-2005", 150),
        "YZF-R9 (2025)": ("R9 YZF-R9 All Years", 150),
    },
    ("SOUPY-LL-YAM-3", "Yamaha", 3.0): {
        "Super Tenere XT1200Z (2014-2021)": ("Super Tenere ES XTZ1200 All Years", 157),
        "YZF-R7 (2022-2026)": ("R7 All Years", 193),
    },
    ("SOUPY-LL-YAM-1.5", "Yamaha", 1.5): {
        "MT-03 (2020-2025)": ("MT-03 All Years", 149),
        "YZF-R3 (2015-2022)": ("R3 YZF-R3 All Years", 149),
    },
}

# make -> the collection page its kits are listed on
LOWERING_PAGES: dict[str, str] = {
    "Aprilia": "https://soupysperformance.com/collections/aprilia",
    "BMW": "https://soupysperformance.com/bmw.html",
    "Ducati": "https://soupysperformance.com/collections/ducati",
    "Honda": "https://soupysperformance.com/collections/honda",
    "Kawasaki": "https://soupysperformance.com/collections/kawasaki",
    "Suzuki": "https://soupysperformance.com/collections/suzuki",
    "Triumph": "https://soupysperformance.com/collections/triumph",
    "Yamaha": "https://soupysperformance.com/collections/yamaha-star",
}


def cog_drop_mm(drop_in: float) -> float:
    """Centre-of-gravity change for a printed rear drop (unsourced)."""
    return _COG_BY_DROP[drop_in]


def _lowering_row(make: str, drop: float, kits: dict[str, tuple[str, float]]) -> dict:
    prices = [usd for _, usd in kits.values()]
    return {
        "section": 86,
        "category": "lowering_kit",
        "brand": "Soupy's Performance",
        "model_name": f"Adjustable Lowering Links — {make}, {drop:g} in (by bike)",
        "makes": (make,),
        "bikes": tuple(kits),
        "fits": (
            f"Soupy's rear lowering links for the {make} models its shop lists; "
            f"up to {drop:g} in lower at the rear"
        ),
        "specs": {
            "type": "adjustable_links",
            "max_drop_inches": drop,
            "kits": {b: f"{title}, USD {usd}" for b, (title, usd) in kits.items()},
            # each bike's kit has its own price; the row carries the middle one
            **({"price_estimated": True} if len(set(prices)) > 1 else {}),
        },
        "param_deltas": {_COG: cog_drop_mm(drop)},
        "price": (float(median(prices)), "USD", "Soupy's shop, by bike"),
        "retailer": "Soupy's Performance (USA)",
        "availability": "import_only",
        "delivery_days": 21,
        "urls": (LOWERING_PAGES[make],),
    }


GAP_ROWS.update(
    {
        pn: _lowering_row(make, drop, kits)
        for (pn, make, drop), kits in LOWERING_KITS.items()
    }
)

_KEYS: tuple[str, ...] = (
    "category_id",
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
    "estimated_delivery_days",
    "last_price_check",
)
_JSON_KEYS = frozenset({"fitment_rules", "specifications", *_PARAMS})


def _loads(v):
    if not v:
        return {}
    return json.loads(v) if isinstance(v, str) else dict(v)


def fitment_rules(pn: str) -> dict:
    e = GAP_ROWS[pn]
    return {
        "tier": "family",
        "match": {"manufacturers": list(e["makes"]), "models": list(e["bikes"])},
        "description": e["fits"],
    }


def row_values(pn: str) -> dict:
    """The row's columns, but for ``category_id``."""
    e = GAP_ROWS[pn]
    params = {k: e.get(k) for k in _PARAMS}
    specs = {**e["specs"], "added": f"mod audit section {e['section']}"}
    if isinstance(e["price"], tuple):
        amount, currency, where = e["price"]
        specs["price_printed"] = f"{currency} {amount:.2f} ({where})"
        inr = round(amount * FX_TO_INR[currency], 2)
        usd = round(inr / FX_TO_INR["USD"], 2)
    else:
        specs["price_estimated"] = True
        inr, usd = e["price"], None
    specs["fitment_pages"] = list(e["urls"])
    specs = marked_specs({"specifications": specs, **params})
    return {
        "brand": e["brand"],
        "model_name": e["model_name"],
        "fitment_rules": json.dumps(fitment_rules(pn)),
        "fitment_notes": e["fits"],
        "specifications": json.dumps(specs),
        **{k: (json.dumps(v) if v else None) for k, v in params.items()},
        "price_inr": inr,
        "mrp_inr": inr,
        "price_usd": usd,
        "retailer": e["retailer"],
        "retailer_url": e["urls"][0],
        "availability": e["availability"],
        "estimated_delivery_days": e.get("delivery_days"),
        "last_price_check": PRICE_CHECKED,
    }


def _same(key: str, a, b) -> bool:
    return _loads(a) == _loads(b) if key in _JSON_KEYS else a == b


def apply_gap_rows(conn, *, min_id: int = 0, dry_run: bool = False) -> dict:
    """Add each row of ``GAP_ROWS`` that is missing and rewrite one that
    differs. Rows with ``id <= min_id`` are left alone (a seed on a populated
    catalog passes its protected-id ceiling). Idempotent. Returns
    ``{"added", "changed", "unchanged"}`` (part numbers).
    """
    added, changed, unchanged = [], [], []
    categories = dict(conn.execute("SELECT name, id FROM parts_categories"))
    for pn, e in GAP_ROWS.items():
        values = {"category_id": categories[e["category"]], **row_values(pn)}
        row = conn.execute(
            f"SELECT id, {', '.join(_KEYS)} FROM parts WHERE part_number = ?", (pn,)
        ).fetchone()
        if row is None:
            added.append(pn)
            if not dry_run:
                cols = ("part_number", "fitment_universal", *_KEYS)
                conn.execute(
                    f"INSERT INTO parts ({', '.join(cols)}) "
                    f"VALUES ({', '.join('?' for _ in cols)})",
                    (pn, 0, *(values[k] for k in _KEYS)),
                )
            continue
        if row[0] <= min_id:
            continue
        current = dict(zip(_KEYS, row[1:]))
        if all(_same(k, current[k], values[k]) for k in _KEYS):
            unchanged.append(pn)
            continue
        changed.append(pn)
        if not dry_run:
            conn.execute(
                "UPDATE parts SET "
                + ", ".join(f"{k}=?" for k in _KEYS)
                + ", updated_at=CURRENT_TIMESTAMP WHERE id=?",
                (*(values[k] for k in _KEYS), row[0]),
            )
    if not dry_run:
        conn.commit()
    return {"added": added, "changed": changed, "unchanged": unchanged}


def apply_bar_lengths(conn, *, min_id: int = 0, dry_run: bool = False) -> dict:
    """Write each generic wheelie bar's own length. Idempotent. Returns
    ``{"changed", "missing"}`` (part numbers)."""
    changed, missing = [], []
    for pn, length in GENERIC_BAR_MM.items():
        row = conn.execute(
            "SELECT id, param_overrides FROM parts WHERE part_number = ?", (pn,)
        ).fetchone()
        if row is None:
            missing.append(pn)
            continue
        overrides = _loads(row[1])
        if row[0] <= min_id or overrides.get(_BAR_LENGTH) == length:
            continue
        changed.append(pn)
        if not dry_run:
            overrides[_BAR_LENGTH] = length
            conn.execute(
                "UPDATE parts SET param_overrides=?, updated_at=CURRENT_TIMESTAMP "
                "WHERE id=?",
                (json.dumps(overrides), row[0]),
            )
    if not dry_run:
        conn.commit()
    return {"changed": changed, "missing": missing}
