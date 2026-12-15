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
and keep their values, as do rows for the Yamaha VMAX and the BMW boxers,
which the catalog codes as inline (``LAYOUT_CODED_WRONG``). Each table was
read twice, the second time by a reader that had only the url
(``scripts/mod_evidence_2026_12.json``, "full_systems"). A mass change a row
carries is kept.
"""

from __future__ import annotations

from .class_gain import apply_class_gain, median_by_bike
from .maker_dyno import MAKER_DYNO

_2WH = "https://2wheelshero.com/products/"
_AI = "https://www.accessoryinternational.com/product/"

# Catalog peak power (hp) of the smallest bike tested in each class: Honda
# CB650R (2021-2025), and Kawasaki Ninja 650 (2020-2024) and Versys 650
# (2015-2024).
FULL_I4_MIN_HP: float = 94.0
TWIN_TRIPLE_FULL_MIN_HP: float = 68.0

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

# Rows whose bikes the catalog codes with the wrong layout: the VMAX is a V4,
# the BMW R-series GS a boxer twin and the V-Strom 650 a 90-degree V-twin.
# None of those layouts was tested.
LAYOUT_CODED_WRONG: dict[str, str] = {
    "TBR-VMAX1700-M1FS": "Yamaha VMAX 1700: a V4 (catalog: I4)",
    "LCE-VMAX1700-DRAG": "Yamaha VMAX 1700: a V4 (catalog: I4)",
    "REM-R1200GS-FS": "BMW R 1200 GS: a boxer twin (catalog: I2)",
    "SCP-CRM-VS650-FS": "Suzuki V-Strom 650: a V-twin (catalog: I2)",
}

# Full systems (exclusive slot 'exhaust', no maker table) whose fitting bikes
# are all inline fours of at least FULL_I4_MIN_HP.
FULL_I4_SYSTEMS: frozenset[str] = frozenset(
    {
        "YO-HAYA-R77-TI",
        "AR-HAYA-PR-TI",
        "YO-R77-1K-SS",
        "M4-GP-1K-TI",
        "TBR-M2-1K-FS",
        "SCP-CRM-1K",
        "YO-R77-600-SS",
        "AK-600-FS-TI",
        "AK-1K-FS-TI",
        "YO-1200-ALPHA",
        "SCP-1K-GP-C",
        "AK-600-EVO-FS",
        "YO-RS400-BMW",
        "MIV-600-FS",
        "YO-R1-R77",
        "TBR-M2-CBR600",
        "AR-S1KRR-PR",
        "SCP-CRT-VER1K-FS",
        "SCP-R1-FULL",
        "YSM-GSXR1K-RACE",
        "TRM-ZX10R-FULL",
    }
)

# ... and those whose fitting bikes are all parallel twins or inline triples
# of at least TWIN_TRIPLE_FULL_MIN_HP.
TWIN_TRIPLE_FULL_SYSTEMS: frozenset[str] = frozenset(
    {
        "SCP-CRM-F850GS-FS",
        "AK-TIGER1200-FS-TI",
        "SCP-CRM-NORDEN-FS",
        "VH-REBEL1100-HO",
        "AP-ROCKET3-FS",
        "ARROW-71001VAN",
        "LV-VER650-FS",
    }
)


def _in_class(part_numbers: frozenset[str]):
    def is_member(part: dict) -> bool:
        from ...analysis.roi import exclusive_slot

        return (
            part.get("part_number") in part_numbers
            and exclusive_slot(part) == "exhaust"
        )

    return is_member


def apply_full_system_gain(conn, *, min_id: int = 0, dry_run: bool = False) -> dict:
    """Write the layout gains to the full systems of both classes.

    Only rows with ``id > min_id`` are touched. Idempotent. Returns
    ``{"i4": {"changed", "unchanged"}, "twin_triple": {...}}`` (part ids).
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
    }
