"""
MotoQuant — full exhaust systems on bigger bikes carry Akrapovič's measured gain (Dec 2026)
===========================================================================================

The catalog's full systems (headers, mid pipe and silencer) for bikes over
70 hp that have no maker table of their own were written with a fixed +4.5
to +13 hp. Akrapovič prints a stock-against-system dyno table for many of its
full systems, and for twelve of them the page says no remap is needed or says
nothing about one (``AKRAPOVIC_FULL_TABLES`` and the Hayabusa system already
in ``maker_dyno.py``), and two more for the Kawasaki 650 parallel twin were
added later the same day. They split by engine layout:

* inline fours (Honda CB650R, Kawasaki Z900, ZX-6R and Z1000, Suzuki
  Hayabusa; 94 to 188 hp in the catalog): +4.3 % to +8.2 %, median +6.6 %;
* parallel twins and inline triples (Yamaha YZF-R7, MT-07, MT-09 twice and
  XSR900, Suzuki GSX-8S, Triumph Trident 660, Kawasaki Ninja 650 / Z650 and
  Versys 650; 68 to 119 hp): +1.4 % to +6.4 %, median +3.3 % (leave one bike
  out: +2.5 % to +3.9 %). The three Yamaha triples share one engine; counted
  as one, the median is +4.6 %. Before the two Kawasaki tables it was +1.8 %.

Every inline four gains more than at least five of the nine twins and
triples.
No independent test met the rule (same bike and dyno, nothing else changed,
both peaks printed): the two closest, an MCN YZF-R6 (+6.1 %) and a Bennetts
YZF-R1M (+3.9 %, an air filter possibly changed as well), agree with the
inline-four figure. These are one maker's own figures, and for slip-ons that
maker's tables ran higher than the one independent test (``exhaust_class.py``),
so both factors may be high.

A full system whose fitting bikes are all inline fours from 94 hp carries the
four-cylinder median (``FULL_I4_SYSTEMS``); one whose bikes are all parallel
twins or inline triples from 68 hp carries the twin / triple median
(``TWIN_TRIPLE_FULL_SYSTEMS``). V-twins, V-fours and boxers were not tested
and keep their values, as would a row for a bike the catalog codes with the
wrong layout (``LAYOUT_CODED_WRONG``, empty since sections 29 and 30). Each
table was read twice, the second time by a reader that had only the url
(``scripts/mod_evidence_2026_12.json``, "full_systems"). A mass change a row
carries is kept.

Litre superbikes are the exception (added later the same day, section 17 of
reports/mod_audit_2026_12.md). For sport-category four-cylinder bikes of 990
to 1,110 cc Akrapovič publishes no table without a map: its systems for six
of them (Honda CBR1000RR 2019 and CBR1000RR-R, Kawasaki ZX-10R 2020 and
2021, Suzuki GSX-R1000, Aprilia RSV4) are measured with the ECU map the page
calls required, and gain +2.1 % to +6.3 %, median +3.4 %
(``LITRE_SUPERBIKE_TESTS``). Exhaust and map together on these bikes gain
about a third of the inline-four factor times a map device (+10.7 %), so a
full system that fits only such bikes (``LITRE_SUPERBIKE_FULL_SYSTEMS``)
carries that median and the engine-map slot (``includes_ecu_map``): its
figure already contains the map, and a separate map device would count it a
second time. Package tests on smaller bikes (exhaust, filter and map on one
dyno) match the product of the single-part factors, so they keep it.

V-twins and V4s (added later the same day, section 20 of the report).
Akrapovič publishes one complete-system table without a map for a V-twin,
the Suzuki V-Strom 650 (+6.9 %), and none for a boxer or a cruiser V-twin.
The V-Strom 650 system the catalog carries from another maker takes that
bike's own table (``SAME_BIKE_FULL_SYSTEMS``). Ducati Performance (systems
made by Akrapovič and Termignoni) and Termignoni print, for their Ducati
complete systems, the gain at maximum power with the map that comes with the
kit: eight figures on seven bikes, +1.9 % to +10 %, median +4.6 %
(``DUCATI_FULL_CLAIMS``). They print the gain, not the two peaks, so a figure
in hp is taken against the catalog bike's claimed power; the 1299 Panigale
row in ``maker_dyno.py`` uses the same kind of figure. A full system that
fits only Ducatis, outside the classes above (``DUCATI_FULL_SYSTEMS``),
carries that median and the engine-map slot. Cruiser V-twins, boxers, the
KTM and Moto Guzzi V-twins and the VMAX keep their values.
"""

from __future__ import annotations

from .class_gain import apply_class_gain, median_by_bike
from .maker_dyno import MAKER_DYNO

_2WH = "https://2wheelshero.com/products/"
_AI = "https://www.accessoryinternational.com/product/"

# Catalog peak power (hp) of the smallest bike tested in each class: Honda
# CB650R (2021-2025), and Kawasaki Versys 650 (2021-2024), Ninja 650
# (2020-2024) and the rest. The CB650R is Honda's 70 kW x 1.341 since the
# rated_power field (December 2026; 94.0 before). The twin / triple line was
# the Ninja 650's 50.2 kW x 1.341 (67.3; 68.0, the PS figure, before) until
# the Versys 650 row was split by year (reports/rated_power_2026_12.md,
# section 12): Akrapovic's Versys table is for the "Versys 650 (2020 on)",
# which takes in the 2021-2024 row at Kawasaki's 49 kW x 1.341 = 65.7.
FULL_I4_MIN_HP: float = 93.9
TWIN_TRIPLE_FULL_MIN_HP: float = 65.7

# Litre superbikes: sport-category four-cylinder bikes from 990 to 1,110 cc.
# The tested bikes run from 998 cc (ZX-10R) to 1,099 cc (RSV4 1100); the
# bounds take in the 1,103 cc Panigale V4 and leave out the 600s and the
# 1,340 cc Hayabusa, whose own no-remap table is kept (maker_dyno.py).
LITRE_SUPERBIKE_CC: tuple[float, float] = (990.0, 1110.0)
LITRE_SUPERBIKE_LAYOUTS = frozenset({"I4", "V4"})
LITRE_SUPERBIKE_CATEGORY = "sport"

FULL_TYPES = frozenset({"full", "full_system", "full-system"})

# Akrapovič code -> its table (max power, kW). "remap" quotes the page; None
# where the page says nothing about remapping.
AKRAPOVIC_FULL_TABLES: dict[str, dict] = {
    "S-Y9R15-HAPT/2": {
        "bike": "Yamaha MT-09 (2025 on)",
        "layout": "I3",
        "stock_kw": 85.4,
        "system_kw": 86.8,
        "remap": "The plug-and-play fitting means no remapping is needed.",
        "url": _2WH + "akrapovic-s-y9r15-hapt-2-yamaha-mt-09-fz-09-2025-"
        "exhaust-system-racing-line-titanium",
    },
    "S-Y9R8-HEGEHT": {
        "bike": "Yamaha MT-09 (2020 on)",
        "layout": "I3",
        "stock_kw": 81.5,
        "system_kw": 82.6,
        "remap": None,
        "url": _2WH + "akrapovic-s-y9r8-hegeht-yamaha-mt-09-fz-09-2020-"
        "exhaust-system-racing-line-titanium-1",
    },
    "S-Y9R16-HDT/2": {
        "bike": "Yamaha XSR900 / GP (2022 on)",
        "layout": "I3",
        "stock_kw": 85.6,
        "system_kw": 87.1,
        "remap": "It has plug-and-play installation, with no remapping needed.",
        "url": _2WH + "akrapovic-s-y9r16-hdt-2-yamaha-xsr900-gp-2022-"
        "exhaust-system-racing-line-titanium",
    },
    "S-H6R11-AFT": {
        "bike": "Honda CB650R / CBR650R (2019 on)",
        "layout": "I4",
        "stock_kw": 61.3,
        "system_kw": 64.7,
        "remap": None,
        "url": _AI + "akrapovic-s-h6r11-aft-racing-line-full-exhaust.html",
    },
    "S-S8R1-EEC": {
        "bike": "Suzuki GSX-8S / GSX-8R (2024 on)",
        "layout": "I2",
        "stock_kw": 58.2,
        "system_kw": 61.9,
        "remap": "The plug-and-play installation means no remapping is needed.",
        "url": _2WH + "akrapovic-s-s8r1-eec-suzuki-gsx-8s-gsx-8r-2024-full-"
        "exhaust-system-racing-line-carbon",
    },
    "S-T6R1-CQTBL": {
        "bike": "Triumph Trident 660 (2021 on)",
        "layout": "I3",
        "stock_kw": 56.4,
        "system_kw": 59.0,
        "remap": "Plug-and-play installation with no remapping needed",
        "url": _AI + "akrapovic-s-t6r1-cqtbl-racing-line-full-exhaust.html",
    },
    "S-K10R8-ZC": {
        "bike": "Kawasaki Z1000 (2020 on)",
        "layout": "I4",
        "stock_kw": 94.9,
        "system_kw": 102.7,
        "remap": None,
        "url": _2WH + "akrapovic-s-k10r8-zc-kawasaki-z1000-2020-exhaust-"
        "system-racing-line-carbon",
    },
    "E-K9R2": {
        "bike": "Kawasaki Z900 (2017-2019), header with the Slip-On Line",
        "layout": "I4",
        "stock_kw": 86.0,
        "system_kw": 92.5,
        "remap": None,
        "url": _2WH + "akrapovic-e-k9r2-kawasaki-z900-2019-optional-header-exhaust-ss",
    },
    "S-K6R11-RC/1": {
        "bike": "Kawasaki Ninja ZX-6R (2024 on)",
        "layout": "I4",
        "stock_kw": 86.5,
        "system_kw": 92.2,
        "remap": "requires no mandatory remapping",
        "url": _2WH + "akrapovic-s-k6r11-rc-1-kawasaki-ninja-zx-6r-2024-full-"
        "exhaust-system-racing-line-carbon",
    },
    "S-Y7R2-AFC": {
        "bike": "Yamaha MT-07 (2021 on)",
        "layout": "I2",
        "stock_kw": 52.1,
        "system_kw": 53.8,
        "remap": None,
        "url": _2WH + "akrapovic-s-y7r2-afc-yamaha-mt-07-fz-07-2021-exhaust-"
        "system-racing-line-carbon",
    },
    "S-Y7R11-HAPT": {
        "bike": "Yamaha YZF-R7 (2021 on)",
        "layout": "I2",
        "stock_kw": 51.8,
        "system_kw": 52.7,
        "remap": None,
        "url": _2WH + "akrapovic-s-y7r11-hapt-yamaha-yzf-r7-2021-exhaust-"
        "system-racing-line-titanium",
    },
    "S-K6R10-HEGEHT": {
        "bike": "Kawasaki Versys 650 (2020 on)",
        "layout": "I2",
        "stock_kw": 45.7,
        "system_kw": 48.3,
        "remap": "a simple plug-and-play system that needs no remapping",
        "url": _2WH + "akrapovic-s-k6r10-hegeht-kawasaki-versys-650-2020-"
        "exhaust-system-racing-line-titanium",
    },
    "S-K6R13-AFCRT": {
        "bike": "Kawasaki Ninja 650 / Z650 (2017 on)",
        "layout": "I2",
        "stock_kw": 45.7,
        "system_kw": 48.2,
        "remap": "The simple plug-and-play installation requires no remapping.",
        "url": _AI + "akrapovic-s-k6r13-afcrt-racing-line-full-exhaust.html",
    },
}


def _test(code: str) -> tuple[str, str, float, float]:
    t = AKRAPOVIC_FULL_TABLES[code]
    return (f"{t['bike']}, Akrapovic {code}", t["bike"], t["stock_kw"], t["system_kw"])


_BUSA = MAKER_DYNO["AK-HAYA-FS-TI"]
FULL_I4_TESTS: tuple[tuple[str, str, float, float], ...] = tuple(
    _test(code) for code, t in AKRAPOVIC_FULL_TABLES.items() if t["layout"] == "I4"
) + (
    (
        f"{_BUSA['fits']}, Akrapovic {_BUSA['code']}",
        _BUSA["fits"],
        _BUSA["stock_kw"],
        _BUSA["system_kw"],
    ),
)
TWIN_TRIPLE_FULL_TESTS: tuple[tuple[str, str, float, float], ...] = tuple(
    _test(code)
    for code, t in AKRAPOVIC_FULL_TABLES.items()
    if t["layout"] in ("I2", "I3")
)

FULL_I4_GAIN: float = median_by_bike(FULL_I4_TESTS)
TWIN_TRIPLE_FULL_GAIN: float = median_by_bike(TWIN_TRIPLE_FULL_TESTS)

FULL_I4_POWER_SOURCE = (
    "median over 5 inline-four bikes of Akrapovic full-system dyno tables, "
    "no remap (mod audit Dec 2026)"
)
TWIN_TRIPLE_FULL_POWER_SOURCE = (
    "median over 9 twin and triple bikes of Akrapovic full-system dyno tables, "
    "no remap (mod audit Dec 2026)"
)

# Akrapovič code -> its table for a litre superbike (max power, kW), measured
# with the ECU map the page calls required ("remap" quotes it). The CBR1000RR-R
# and RSV4 tables are the maker_dyno.py rows for those bikes.
LITRE_SUPERBIKE_TABLES: dict[str, dict] = {
    "S-H10R8-APLT": {
        "bike": "Honda CBR1000RR (2019)",
        "layout": "I4",
        "stock_kw": 130.3,
        "system_kw": 133.0,
        "remap": "ECU remapping is required.",
        "url": _2WH + "akrapovic-s-h10r8-aplt-honda-cbr1000rr-2019-exhaust-"
        "system-racing-line-titanium",
    },
    "S-K10R9-ZC": {
        "bike": "Kawasaki Ninja ZX-10R (2020)",
        "layout": "I4",
        "stock_kw": 136.2,
        "system_kw": 143.5,
        "remap": "The bike's ECU must be remapped when the Racing Line system "
        "is installed.",
        "url": _2WH + "akrapovic-s-k10r9-zc-kawasaki-ninja-zx-10r-2020-full-"
        "exhaust-system-racing-line-carbon",
    },
    "S-K10R10-RC": {
        "bike": "Kawasaki Ninja ZX-10R / RR (2021 on)",
        "layout": "I4",
        "stock_kw": 137.8,
        "system_kw": 142.9,
        "remap": "The bike's ECU must be remapped when the Racing Line system "
        "is installed.",
        "url": _AI + "akrapovic-s-k10r10-rc-racing-line-full-exhaust.html",
    },
    "S-S10R11-APLT": {
        "bike": "Suzuki GSX-R1000 (2024 on)",
        "layout": "I4",
        "stock_kw": 134.6,
        "system_kw": 137.4,
        "remap": "special mapping developed by Akrapovič R&D in collaboration "
        "with Rapid Bike by Dimsport has to be used",
        "url": _2WH + "akrapovic-s-s10r11-aplt-suzuki-gsx-r1000-2024-exhaust-"
        "system-racing-line-titanium",
    },
}
LITRE_SUPERBIKE_MAKER_ROWS: tuple[str, ...] = ("AK-CBR1K-FULL", "AK-RSV4-FULL")


def _maker_test(part_number: str) -> tuple[str, str, float, float]:
    e = MAKER_DYNO[part_number]
    return (
        f"{e['fits']}, Akrapovic {e['code']}",
        e["fits"],
        e["stock_kw"],
        e["system_kw"],
    )


LITRE_SUPERBIKE_TESTS: tuple[tuple[str, str, float, float], ...] = tuple(
    (f"{t['bike']}, Akrapovic {code}", t["bike"], t["stock_kw"], t["system_kw"])
    for code, t in LITRE_SUPERBIKE_TABLES.items()
) + tuple(_maker_test(pn) for pn in LITRE_SUPERBIKE_MAKER_ROWS)

LITRE_SUPERBIKE_FULL_GAIN: float = median_by_bike(LITRE_SUPERBIKE_TESTS)

LITRE_SUPERBIKE_POWER_SOURCE = (
    "median over 6 litre superbikes of Akrapovic full-system dyno tables "
    "measured with the ECU map the maker requires (mod audit Dec 2026)"
)

# The one Akrapovič complete-system table found for a V-twin (no remap text).
# A full system from another maker that fits only this bike takes its ratio.
VSTROM_650_TABLE: dict = {
    "code": "S-S6R9-WT",
    "bike": "Suzuki V-Strom 650 / XT (2017 on)",
    "layout": "V2",
    "stock_kw": 49.6,
    "system_kw": 53.0,
    "remap": None,
    "urls": (
        _2WH + "akrapovic-s-s6r9-wt-suzuki-v-strom-650-2024-exhaust-system-"
        "racing-line-titanium",
        _AI + "akrapovic-s-s6r9-wt-racing-line-full-exhaust.html",
    ),
}
# Its one row, SC-Project's "CR-M" V-Strom 650 system, was removed in section
# 29 (SC-Project sells nothing for that bike); the table stays for any row
# that names a full system for it.
SAME_BIKE_FULL_SYSTEMS: dict[str, dict] = {}
VSTROM_650_FULL_GAIN: float = round(
    VSTROM_650_TABLE["system_kw"] / VSTROM_650_TABLE["stock_kw"], 3
)
VSTROM_650_POWER_SOURCE = (
    "Akrapovic S-S6R9-WT full-system dyno table on the same bike, no remap "
    "(mod audit Dec 2026)"
)

_WRS = "https://www.wrs.it/en/"
_MS = "https://www.motostorm.it/en/accessories/exhaust/"
# Ducati complete systems: the gain at maximum power the maker prints, with
# the map that comes with the kit. ``gain_pct`` is printed as a percentage;
# ``gain_hp`` is printed in hp (or cv) and taken against ``catalog_hp``, the
# catalog bike's claimed peak. ``bike`` groups generations of one engine.
DUCATI_FULL_CLAIMS: dict[str, dict] = {
    "96481653AA": {
        "bike": "Ducati Streetfighter V4",
        "years": "2020-2022",
        "maker": "Akrapovic for Ducati Performance",
        "gain_pct": 6.0,
        "printed": "Max Power: +6% cv",
        "map": "possible to have the Ducati mapping specific for your motorcycle model",
        "url": _WRS + "full-exhaust/290648-akrapovic-racing-complete-exhaust-"
        "ducati-streetfighter-v4s-2020-ducati-official.html",
    },
    "96482251AA": {
        "bike": "Ducati Streetfighter V4",
        "years": "2023-2024",
        "maker": "Akrapovic for Ducati Performance",
        "gain_hp": 6.0,
        "catalog_hp": 208.0,
        "printed": "Max. power: +6.0 hp",
        "map": "the supplied engine mapping",
        "url": _WRS + "complete-exhaust-system/373733-akrapovic-complete-"
        "exhaust-ducati-performance-ducati-streetfighter-v4-s-sp2-2023.html",
    },
    "96481722AA": {
        "bike": "Ducati Panigale V2 (955 cc)",
        "years": "2020-2024",
        "maker": "Akrapovic for Ducati Performance",
        "gain_hp": 3.0,
        "catalog_hp": 155.0,
        "printed": "Max Power: +3.0 cv",
        "map": "There is a dedicated racing mapping",
        "url": _WRS + "complete-exhaust-system/327559-akrapovic-titanium-"
        "complete-exhaust-ducati-performance-ducati-panigale-v2-2020.html",
    },
    "96482461BA": {
        "bike": "Ducati Panigale V2 (890 cc)",
        "years": "2025 on",
        "maker": "Ducati Performance",
        "gain_hp": 5.5,
        "catalog_hp": 120.0,
        "printed": "MAX. POWER [HP] : +5.5",
        "map": "MAPPING INSTALL MUST BE PERFORMED AT AN AUTHORIZED DUCATI DEALER",
        "url": "https://ducatiomaha.com/products/96482461aa-complete-exhaust-assembly",
    },
    "96481862AA": {
        "bike": "Ducati Diavel 1260",
        "years": "2020-2022",
        "maker": "Termignoni for Ducati Performance",
        "gain_pct": 10.0,
        "printed": "Max Power: +10% cv",
        "map": "UPMAP KEY INCLUDED",
        "url": _WRS + "full-exhaust/297124-ducati-official-complete-exhaust-"
        "termigoni-ducati-diavel-1260-s-2019-2020.html",
    },
    "96480961A": {
        "bike": "Ducati Hypermotard 939",
        "years": "2016-2018",
        "maker": "Ducati Performance",
        "gain_pct": 5.0,
        "printed": "power and torque increased by 5%",
        "map": "the included up-map key",
        "url": "https://www.ducatiomaha.com/products/96480961a",
    },
    "D23409400IGC": {
        "bike": "Ducati Multistrada V4",
        "years": "2021 on",
        "maker": "Termignoni",
        "gain_hp": 9.8,
        "catalog_hp": 170.0,
        "printed": "Pmax 9.8Hp@10750rpm (delta vs OEM)",
        "map": "Supplied with UpMap T800+ kit and dedicated map.",
        "url": _MS + "termignoni-inox-titanium-grey-racing-kit-multistrada-v4.html",
    },
}


def _ducati_test(code: str, c: dict) -> tuple[str, str, float, float]:
    if "gain_pct" in c:
        before, after = 100.0, 100.0 + c["gain_pct"]
    else:
        before, after = c["catalog_hp"], c["catalog_hp"] + c["gain_hp"]
    return (f"{c['bike']} {c['years']}, {code}", c["bike"], before, after)


_PANIGALE_1299 = MAKER_DYNO["AK-PANIGALE-FS"]
DUCATI_FULL_TESTS: tuple[tuple[str, str, float, float], ...] = tuple(
    _ducati_test(code, c) for code, c in DUCATI_FULL_CLAIMS.items()
) + (
    (
        f"Ducati Panigale 1299, {_PANIGALE_1299['code']}",
        "Ducati Panigale 1299",
        100.0,
        100.0 + _PANIGALE_1299["max_power_gain_pct"],
    ),
)
DUCATI_FULL_GAIN: float = median_by_bike(DUCATI_FULL_TESTS)
DUCATI_FULL_POWER_SOURCE = (
    "median over 7 Ducatis of the gain at maximum power Ducati Performance and "
    "Termignoni print for their complete systems with the map supplied "
    "(mod audit Dec 2026)"
)


def is_litre_superbike(bike: dict) -> bool:
    """A sport-category four-cylinder bike of 990 to 1,110 cc (catalog row)."""
    cc = bike.get("displacement_cc") or 0.0
    return (
        str(bike.get("category") or "").lower() == LITRE_SUPERBIKE_CATEGORY
        and bike.get("cylinder_config") in LITRE_SUPERBIKE_LAYOUTS
        and LITRE_SUPERBIKE_CC[0] <= cc <= LITRE_SUPERBIKE_CC[1]
    )


# Full systems whose bikes the catalog codes with the wrong layout. None is
# left: the two VMAX 1700 rows (a V4 coded I4) and the V-Strom 650 row (a
# V-twin coded I2) were removed in section 29 (no such products), and the
# R 1200 GS row (a boxer coded I2) is Remus's slip-on since section 30.
LAYOUT_CODED_WRONG: dict[str, str] = {}

# Full systems (exclusive slot 'exhaust', no maker table) whose fitting bikes
# are all inline fours of at least FULL_I4_MIN_HP, and not all litre
# superbikes. MIV-600-FS left with its row in section 41 (no such maker).
FULL_I4_SYSTEMS: frozenset[str] = frozenset(
    {
        "YO-HAYA-R77-TI",
        "AR-HAYA-PR-TI",
        "YO-R77-600-SS",
        "AK-600-FS-TI",
        "YO-1200-ALPHA",
        "AK-600-EVO-FS",
        "YO-RS400-BMW",
        "TBR-M2-CBR600",
    }
)

# Full systems (no maker table) whose fitting bikes are all litre superbikes
# (``is_litre_superbike``), inline fours and V4s alike.
LITRE_SUPERBIKE_FULL_SYSTEMS: frozenset[str] = frozenset(
    {
        "YO-R77-1K-SS",
        "M4-GP-1K-TI",
        "TBR-M2-1K-FS",
        "AK-1K-FS-TI",
        "YO-R1-R77",
        "AR-S1KRR-PR",
        "YSM-GSXR1K-RACE",
        "TRM-ZX10R-FULL",
        "ARR-PANI-V4R-FULL",
        "LEO-RSV4-LVONE",
        # (SC-Project's two generic 1000 cc systems were removed and its R1
        # row is a pair of slip-ons since section 31)
    }
)

# ... and those whose fitting bikes are all parallel twins or inline triples
# of at least TWIN_TRIPLE_FULL_MIN_HP.
# (The Norden 901 and Rebel 1100 rows are slip-ons since section 30.)
TWIN_TRIPLE_FULL_SYSTEMS: frozenset[str] = frozenset(
    {
        "ARROW-71001VAN",
        "LV-VER650-FS",
    }
)

# Full systems (no maker table) whose fitting bikes are all Ducatis and that
# are in no class above.
DUCATI_FULL_SYSTEMS: frozenset[str] = frozenset({"TERM-TI-FS"})


def _in_class(part_numbers: frozenset[str], slots=("exhaust",)):
    def is_member(part: dict) -> bool:
        from ...analysis.roi import exclusive_slot

        return part.get("part_number") in part_numbers and exclusive_slot(part) in slots

    return is_member


def apply_full_system_gain(conn, *, min_id: int = 0, dry_run: bool = False) -> dict:
    """Write the layout gains to the full systems of both classes.

    Only rows with ``id > min_id`` are touched. Idempotent. Returns
    ``{"i4": {"changed", "unchanged"}, "twin_triple": {...},
    "litre_superbike": {...}, "ducati": {...}, "same_bike": {...}}`` (part
    ids). A litre-superbike or Ducati row also gets ``includes_ecu_map``, so
    it holds the engine-map slot.
    """
    return {
        "i4": apply_class_gain(
            conn,
            is_member=_in_class(FULL_I4_SYSTEMS),
            gain=FULL_I4_GAIN,
            power_source=FULL_I4_POWER_SOURCE,
            min_id=min_id,
            dry_run=dry_run,
        ),
        "twin_triple": apply_class_gain(
            conn,
            is_member=_in_class(TWIN_TRIPLE_FULL_SYSTEMS),
            gain=TWIN_TRIPLE_FULL_GAIN,
            power_source=TWIN_TRIPLE_FULL_POWER_SOURCE,
            min_id=min_id,
            dry_run=dry_run,
        ),
        "litre_superbike": apply_class_gain(
            conn,
            is_member=_in_class(
                LITRE_SUPERBIKE_FULL_SYSTEMS, slots=("exhaust", "exhaust+ecu")
            ),
            gain=LITRE_SUPERBIKE_FULL_GAIN,
            power_source=LITRE_SUPERBIKE_POWER_SOURCE,
            extra_specs={"includes_ecu_map": True},
            min_id=min_id,
            dry_run=dry_run,
        ),
        "ducati": apply_class_gain(
            conn,
            is_member=_in_class(DUCATI_FULL_SYSTEMS, slots=("exhaust", "exhaust+ecu")),
            gain=DUCATI_FULL_GAIN,
            power_source=DUCATI_FULL_POWER_SOURCE,
            extra_specs={"includes_ecu_map": True},
            min_id=min_id,
            dry_run=dry_run,
        ),
        "same_bike": apply_class_gain(
            conn,
            is_member=_in_class(frozenset(SAME_BIKE_FULL_SYSTEMS)),
            gain=VSTROM_650_FULL_GAIN,
            power_source=VSTROM_650_POWER_SOURCE,
            min_id=min_id,
            dry_run=dry_run,
        ),
    }
