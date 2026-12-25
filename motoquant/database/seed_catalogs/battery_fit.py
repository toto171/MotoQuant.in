"""
MotoQuant — batteries sold by case size fit the bikes that use it (Dec 2026)
===========================================================================

Section 81 of the December 2026 mod audit (``reports/mod_audit_2026_12.md``).
A lithium battery is sold as the replacement for a lead-acid case size, and
what it saves is the weight of that battery less its own. Eleven rows named a
size (or a bike) and fitted every bike of an engine class: Shorai's LFX21A6
fitted 67 sport fours, none of which carries a battery that size, and saved
3.2 kg on an R1 whose own battery weighs 2.1 kg.

Each row here now

* fits the catalog bikes whose Yuasa application-guide entry is the case the
  battery's maker or dealer says it replaces, over the years the guide
  prints (a 2023 guide, so a bike redesigned after 2022 is left out);
* takes off the stock battery's weight less its own, both printed: the
  maker's page for the lithium battery, Yuasa's catalogue for the lead-acid
  one, rounded to 0.1 kg. Where the bike's size has two Yuasa batteries the
  lighter one counts;
* carries ``specifications["weight_source"]``.

Names that are no product are corrected: Antigravity's ATX30-HD has no
RE-START (the ATX30-RS is another battery), EarthX sells an ETX36C and no
ETX36A, Exide's battery in the Interceptor 650's size is the Xplore XLTX14,
and Shorai's Panigale battery fits the V4, not the lithium-equipped V4 R the
row was named for. Yamaha has given the R1 three battery sizes, so the one
Antigravity row becomes three.

Two rows are gone instead (``phantom_parts.py``): Amaron sells no lithium
two-wheeler battery.

Section 87 adds Antigravity's RE-START batteries for the other sizes
(``RESTART_SIZES``), one row per stock size, for every catalog bike whose size
both reads of the guide agree on. The four range rows (Shorai LFX Sport, SSB
Ultra, Antigravity small-case, Ballistic EVO3) name no size and saved more
than some of their bikes' batteries weigh, so their saving is withdrawn
(``withdrawn_values.py``).

Every figure was read twice (``scripts/mod_evidence_2026_12.json``,
"battery_fit"). ``scripts/patch_2026_12_24_sourced_values.py`` writes the same
rows to an existing database. Idempotent.
"""

from __future__ import annotations

import json

from .chamber_makers import FX_TO_INR

_MASS = "chassis.dry_mass_kg"

# Yuasa's catalogue: weight with acid, kg.
STOCK_KG: dict[str, float] = {
    "YTX7A-BS": 2.6,
    "YTX12-BS": 4.2,
    "YTX14-BS": 4.6,
    "YTX14AH-BS": 4.9,
    "YTX20HL-BS": 6.3,
    "YTX20CH-BS": 6.1,
    "YIX30L": 9.9,
    "YT12A-BS": 3.5,
    "YT12B-BS": 4.1,
    "YT9B-BS": 3.4,
    "YTZ10S": 3.2,
    "YTZ7S": 2.1,
    "YTX9-BS": 3.0,
    "YTX7L-BS": 2.5,
    "YTX14H-BS": 4.8,
    "YT7B-BS": 2.7,
    "YT14B-BS": 4.6,
    "YTZ5S": 1.6,
    "YTZ12S": 3.7,
    "YTZ14S": 3.9,
}

# part number -> the battery it is.
#   case: the lead-acid size it replaces on the bikes it fits
#   kg: the battery's own printed weight; maker: who prints it
#   bikes: catalog bikes Yuasa lists with that size
#   model_name, price_usd: only where the row's name or price was wrong
#   drop: specification keys that described another product
#   like: for a new row, the row its category and retailer are copied from
#   section: the audit section, where it is not 81
BATTERY_FIT: dict[str, dict] = {
    "SH-LFX09A2": {
        "maker": "Shorai",
        "code": "LFX09A2-BS12",
        "case": "YTX7A-BS",
        "kg": 0.62,
        "makes": ("Kawasaki",),
        "bikes": ("KLX 230 (2020-2026)",),
    },
    "SH-LFX14A5": {
        "maker": "Shorai",
        "code": "LFX14A5-BS12",
        "case": "YTX14AH-BS",
        "kg": 1.07,
        "makes": ("Indian",),
        "bikes": ("Scout (2015-2024)",),
    },
    "SH-LFX21A6": {
        "maker": "Shorai",
        "code": "LFX21A6-BS12",
        "case": "YTX20CH-BS",
        "kg": 1.36,
        "makes": ("Triumph",),
        "bikes": ("Rocket 3 R (2020-2026)",),
    },
    "EX-ETX36A": {
        "maker": "EarthX",
        "code": "ETX36C",
        "case": "YTX20CH-BS",
        "kg": 1.8,
        "makes": ("Triumph",),
        "bikes": ("Rocket 3 R (2020-2026)",),
        "model_name": "ETX36C Lithium",
        "price_usd": 369.0,
        "drop": ("capacity_ah", "cca"),
    },
    "AG-ATX12": {
        "maker": "Antigravity",
        "code": "ATX12-RS",
        "case": "YTX12-BS",
        "kg": 1.2,
        "makes": ("Aprilia", "Honda", "Kawasaki", "Suzuki", "Triumph"),
        "bikes": (
            "B-King (2008-2012)",
            "CBR1100XX Super Blackbird (1997-1998)",
            "GSX-R 1000 (2001-2002)",
            "GSX-R 1000 (2003-2004)",
            "Hayabusa (2008-2012)",
            "Ninja ZX-7R (2000-2003)",
            "RSV Mille (2001-2004)",
            "Speed Triple 1050 (2005-2010)",
            "Tuono 1000 R (2006)",
            "Tuono 1000 R (2007-2010)",
            "V-Strom 650 (DL650) (2012-2016)",
            "V-Strom 650 (DL650) (2017-2023)",
            "Versys 650 (2015-2020)",
            "W800 (2019-2026)",
            "ZX-9R Ninja (1994-1997)",
        ),
    },
    "AG-ATX20": {
        "maker": "Antigravity",
        "code": "ATX20-RS",
        "case": "YTX20HL-BS",
        "kg": 1.72,
        "makes": ("Harley-Davidson",),
        "bikes": ("V-Rod Muscle (2009-2017)",),
    },
    "AG-ATX30": {
        "maker": "Antigravity",
        "code": "ATX30-HD",
        "case": "YIX30L",
        "kg": 3.54,
        "makes": ("Harley-Davidson",),
        "bikes": ("Road Glide (2023-2026)",),
        "model_name": "ATX30-HD Lithium",
        "price_usd": 629.99,
        "drop": ("restart_capable",),
    },
    "SHR-HAYABUSA-LFX": {
        "maker": "Shorai",
        "code": "LFX14A1-BS12",
        "case": "YT12A-BS",
        "kg": 0.92,
        "makes": ("Suzuki",),
        "bikes": ("Hayabusa GSX1300R Gen1",),
        "model_name": "LFX14A1-BS12 Lithium Battery Suzuki Hayabusa (1999-2007)",
        "drop": ("ah", "cca"),
    },
    "SHR-PANIV4R-LFX": {
        "maker": "Shorai",
        "code": "LFX14A2-BS12",
        "case": "YT9B-BS",
        "kg": 0.7,
        "makes": ("Ducati",),
        "bikes": ("Panigale V4 (2018-2024)",),
        "model_name": "LFX14A2-BS12 Lithium Battery Ducati Panigale V4 (1103cc)",
        "drop": ("ah", "cca"),
    },
    "AGV-R1-RESTART": {
        "maker": "Antigravity",
        "code": "ATZ10-RS",
        "case": "YTZ10S",
        "kg": 1.17,
        "makes": ("Yamaha",),
        "bikes": (
            "YZF-R1 (2004-2006)",
            "YZF-R1 (2007-2008)",
            "YZF-R1 (2009-2014)",
            "YZF-R1 4C8",
        ),
        "model_name": "ATZ10 RE-START Lithium Battery Yamaha YZF-R1 (2004-2014)",
        "price_usd": 224.99,
        "drop": ("ah", "cca"),
    },
    "AGV-R1-AT12BS": {
        "maker": "Antigravity",
        "code": "AT12BS-RS",
        "case": "YT12B-BS",
        "kg": 1.06,
        "makes": ("Yamaha",),
        "bikes": ("YZF-R1 (2002-2003)",),
        "model_name": "AT12BS RE-START Lithium Battery Yamaha YZF-R1 (1998-2003)",
        "price_usd": 249.99,
        "like": "AGV-R1-RESTART",
    },
    "AGV-R1-ATZ7": {
        "maker": "Antigravity",
        "code": "ATZ7-RS",
        "case": "YTZ7S",
        "kg": 0.6,
        "makes": ("Yamaha",),
        "bikes": ("YZF-R1 (2015-2019)", "YZF-R1M (2015-2023)"),
        "model_name": "ATZ7 RE-START Lithium Battery Yamaha YZF-R1 (2015-2026)",
        "price_usd": 144.99,
        "like": "AGV-R1-RESTART",
    },
    "EXD-RE650-IND": {
        "maker": "Exide",
        "code": "Xplore XLTX14",
        "case": "YTX14-BS",
        "kg": 5.0,
        "makes": ("Royal Enfield",),
        "bikes": (
            "Continental GT 650 (2018-2024)",
            "Interceptor 650 (2018-2024)",
        ),
        "model_name": "Xplore XLTX14 Lead-Acid Battery Royal Enfield 650 Twins",
        "drop": ("ah", "cca"),
    },
}


# Antigravity RE-START battery -> (printed weight in kg, price in USD).
RESTART_BATTERIES: dict[str, tuple[float, float]] = {
    "AT7B-BS-RS": (0.68, 144.99),
    "AT12BS-RS": (1.06, 249.99),
    "ATX12-RS": (1.2, 249.99),
    "ATZ7-RS": (0.6, 144.99),
    "ATZ10-RS": (1.17, 224.99),
}

# (RE-START battery, stock size its page says it replaces) -> make -> bikes
# Yuasa's guide lists with that size. A bike with two sizes over its years, or
# whose two reads differ, is left out; so is one redesigned after the guide.
RESTART_SIZES: dict[tuple[str, str], dict[str, tuple[str, ...]]] = {
    ("AT7B-BS-RS", "YT7B-BS"): {
        "Ducati": ("959 Panigale (2016-2019)", "Panigale V2 (2020-2024)"),
    },
    ("AT7B-BS-RS", "YT9B-BS"): {
        "Ducati": (
            "1199 Panigale (2012-2014)",
            "1299 Panigale (2015-2017)",
            "Panigale V4 (2018-2024)",
        ),
        "Yamaha": ("YZF-R6 (5SL) (2003-2005)",),
    },
    ("AT12BS-RS", "YT12B-BS"): {
        "Ducati": (
            "1098 (2007-2008)",
            "848 (2008-2010)",
            "848 EVO (2011-2013)",
            "999 (2003-2004)",
            "999 (2005-2006)",
            "Diavel 1260 S (2019-2022)",
            "Hypermotard 950 (2019-2026)",
            "Monster 1200 (2014-2016)",
            "Monster 1200 (2017-2021)",
            "Monster 821 (2017-2020)",
            "Scrambler Icon 800 (2015-2022)",
        ),
        "Kawasaki": (
            "Ninja ZX-10R (2004-2005)",
            "Ninja ZX-10R (2006-2007)",
            "Ninja ZX-10R (2008-2010)",
        ),
        "Yamaha": ("FZ6 Fazer (2004-2009)",),
    },
    ("AT12BS-RS", "YT14B-BS"): {
        "Yamaha": ("FJR1300 (2013-2015)", "FJR1300 (2016-2022)"),
    },
    ("ATX12-RS", "YTX14-BS"): {
        "BMW": (
            "K1300S (2008-2016)",
            "R 1250 GS (2019-2025)",
            "R nineT (2014-2023)",
        ),
        "Buell": ("XB12R Firebolt (2004-2010)",),
        "Hyosung": ("GT250R (2008-2016)", "GT650R (2010-2017)"),
        "Kawasaki": ("Ninja ZX-12R (2000-2006)", "ZRX1200R (2001-2008)"),
        "Royal Enfield": (
            "Continental GT 650 (2018-2024)",
            "Interceptor 650 (2018-2024)",
        ),
        "Suzuki": (
            "Hayabusa (2021-2024)",
            "Hayabusa 25th Anniversary (2024)",
        ),
        "Triumph": (
            "Speed Triple 1050 (2011-2015)",
            "Thruxton 1200 R (2016-2022)",
        ),
    },
    ("ATX12-RS", "YTX14H-BS"): {
        "Harley-Davidson": ("VRSCA V-Rod (2002-2006)",),
        "Indian": ("FTR 1200 S (2019-2024)",),
        "Kawasaki": ("Ninja ZX-14R (2012-2023)", "ZZR1400 (2006-2011)"),
    },
    ("ATZ7-RS", "YTZ5S"): {
        "Honda": ("Grom MSX125 (2022-2026)",),
    },
    ("ATZ7-RS", "YTX7L-BS"): {
        "Honda": ("CBR 250R (2011-2019)", "CBR300R (2014-2018)"),
    },
    ("ATZ7-RS", "YTZ7S"): {
        "Honda": ("CBR1000RR (2008-2012)", "RC213V-S (2015-2016)"),
        "Kawasaki": ("Ninja ZX-10R (2011-2015)",),
        "Yamaha": ("YZF-R6 (2017-2022)", "YZF-R7 (2022-2026)"),
    },
    ("ATZ10-RS", "YTX9-BS"): {
        "BMW": ("G310GS (2017-2026)", "G310R (2017-2026)"),
        "Honda": (
            "CBR900RR (1998-1999)",
            "CBR900RR Fireblade (1992-1995)",
            "RC30 (VFR750R) (1988-1992)",
        ),
        "KTM": (
            "690 Duke R (2016-2017)",
            "Duke 390 (2013-2016)",
            "Duke 390 (2017-2023)",
        ),
        "Kawasaki": (
            "KLR 650 (2022-2024)",
            "Ninja 1000SX (2020-2026)",
            "Ninja 300 (2013-2024)",
            "Ninja 400 (2018-2024)",
            "Ninja ZX-6R (2003-2004)",
            "Ninja ZX-6R (2009-2012)",
            "Ninja ZX-6R (2019-2024)",
            "Ninja ZX-9R (2000-2003)",
            "Versys 1000 (2019-2024)",
            "Versys-X 300 (2017-2024)",
            "Z H2 (2020-2025)",
            "Z400 (2019-2026)",
            "Z800 (2013-2016)",
            "Z900 (2020-2024)",
            "Z900RS (2018-2026)",
        ),
        "Royal Enfield": ("Himalayan 411 (2016-2023)",),
        "Suzuki": (
            "GSX-R 600 (2006-2007)",
            "GSX-R 600 (2008-2010)",
            "GSX-R 600 (2011-2024)",
        ),
        "Triumph": (
            "Bonneville T120 (2016-2026)",
            "Street Triple 675 (2007-2012)",
        ),
    },
    ("ATZ10-RS", "YTZ10S"): {
        "Aprilia": ("RSV4 1000 (2009-2014)",),
        "Honda": (
            "CB650F (2017-2018)",
            "CBR 1000RR Fireblade (2004-2007)",
            "CBR 600RR (2007-2012)",
            "CBR 600RR (2013-2020)",
            "CBR929RR Fireblade (2000-2001)",
            "CBR954RR Fireblade (2002-2003)",
        ),
        "Husqvarna": (
            "701 Supermoto (2016)",
            "701 Supermoto (2017-2023)",
            "Vitpilen 701 (2018-2022)",
        ),
        "KTM": (
            "690 SMC R (2019-2024)",
            "790 Adventure (2019-2022)",
            "790 Duke (2018-2022)",
            "890 Adventure R (2021-2024)",
            "890 Duke (2020-2023)",
            "890 Duke R (2020-2024)",
        ),
        "Kawasaki": (
            "Ninja 650 (2020-2024)",
            "Ninja H2 (2015-2016)",
            "Ninja H2 (2017-2018)",
            "Ninja H2 (2019-2023)",
            "Ninja H2 SX (2018-2023)",
            "Ninja H2R (2015-2026)",
            "Ninja ZX-10R (2021-2024)",
            "Vulcan S (2015-2026)",
            "Z 650 (2017-2024)",
        ),
        "MV Agusta": ("F4 1000 R (2010-2018)",),
        "Suzuki": ("GSX-R 1000 (2017-2023)",),
        "Yamaha": (
            "MT-07 (2018-2024)",
            "MT-09 (2021-2024)",
            "MT-09 SP (2021-2024)",
            "MT-10 (2016-2021)",
            "MT-10 SP (2022-2026)",
            "Tenere 700 (2019-2026)",
            "Tracer 9 GT (2021-2026)",
            "XSR700 (2018-2020)",
            "XSR700 (2021-2024)",
            "YZF-R6 (13S) (2008-2016)",
            "YZF-R6 (2006-2007)",
        ),
    },
    ("ATZ10-RS", "YT12A-BS"): {
        "Kawasaki": ("Z1000 (2014-2021)",),
        "Suzuki": (
            "GSF1250 Bandit (2007-2016)",
            "GSX-R 1000 (2007-2008)",
            "GSX-R 1000 (2009-2011)",
            "GSX-R 1000 K5/K6",
            "GSX-R 750 (2008-2010)",
            "GSX-R 750 (2011-2024)",
            "GSX-R750 K5 (2005)",
            "GSX-R750 K6 (2006-2007)",
            "GSX-S750 (2015-2016)",
            "GSX-S750 (2017-2021)",
            "Hayabusa GSX1300R Gen1",
            "SV650 (2016-2026)",
            "TL1000R (1998-2003)",
        ),
    },
    ("ATZ10-RS", "YTZ12S"): {
        "Honda": (
            "VFR800F Interceptor (2014-2021)",
            "VTR1000 SP2 (RC51) (2002-2006)",
        ),
        "Yamaha": ("Super Tenere XT1200Z (2014-2021)",),
    },
    ("ATZ10-RS", "YTZ14S"): {
        "BMW": ("R 1250 RT (2021-2024)", "R1200GS (2013-2018)"),
        "Honda": ("CB1100 (2013-2020)",),
        "KTM": (
            "1190 RC8 R (2009-2010)",
            "1190 RC8 R (2011-2013)",
            "1290 Super Duke R (2022-2024)",
        ),
        "Yamaha": ("FZ1 Fazer (2006-2015)", "VMAX 1700 (2009-2020)"),
    },
}


def restart_part_number(code: str, case: str) -> str:
    """``AG-ATZ10-YTX9`` for Antigravity's ATZ10-RS on a YTX9-BS bike."""
    return f"AG-{_name(code)}-{case.removesuffix('-BS')}"


def _name(code: str) -> str:
    return code.removesuffix("-RS").removesuffix("-BS")


BATTERY_FIT.update(
    {
        restart_part_number(code, case): {
            "maker": "Antigravity",
            "code": code,
            "case": case,
            "kg": RESTART_BATTERIES[code][0],
            "makes": tuple(bikes),
            "bikes": tuple(b for group in bikes.values() for b in group),
            "model_name": f"{_name(code)} RE-START Lithium Battery (for {case})",
            "price_usd": RESTART_BATTERIES[code][1],
            "like": "AGV-R1-RESTART",
            "section": 87,
        }
        for (code, case), bikes in RESTART_SIZES.items()
    }
)


def section(part_number: str) -> str:
    """The audit section that wrote the row."""
    return f"mod audit section {BATTERY_FIT[part_number].get('section', 81)}"


def mass_change_kg(part_number: str) -> float:
    """The battery's weight less the stock battery's, kg, to 0.1 kg."""
    e = BATTERY_FIT[part_number]
    return round(e["kg"] - STOCK_KG[e["case"]], 1)


def source_text(part_number: str) -> str:
    e = BATTERY_FIT[part_number]
    return (
        f"{e['maker']} prints {e['code']} {e['kg']:g} kg; Yuasa prints the "
        f"{e['case']} it replaces {STOCK_KG[e['case']]:g} kg ({section(part_number)})"
    )


def fitment_rules(part_number: str) -> dict:
    e = BATTERY_FIT[part_number]
    return {
        "tier": "family",
        "match": {"manufacturers": list(e["makes"]), "models": list(e["bikes"])},
        "description": (
            f"{e['maker']} {e['code']} for bikes that carry a {e['case']} "
            "battery (Yuasa's application guide)"
        ),
    }


def _loads(v):
    if not v:
        return {}
    return json.loads(v) if isinstance(v, str) else dict(v)


_KEYS = (
    "model_name",
    "fitment_rules",
    "fitment_notes",
    "specifications",
    "param_deltas",
    "price_inr",
    "mrp_inr",
    "price_usd",
)
_JSON = frozenset({"fitment_rules", "specifications", "param_deltas"})


def row_values(part_number: str, current: dict) -> dict:
    """The row's columns as the battery it is, from its ``current`` ones."""
    e = BATTERY_FIT[part_number]
    specs = _loads(current["specifications"])
    deltas = _loads(current["param_deltas"])
    new_mass = mass_change_kg(part_number)
    if "like" in e:
        specs = {"type": "lithium", "voltage_v": 12, "added": section(part_number)}
    elif specs.get("battery_code") != e["code"]:
        # first write: keep what the row said
        specs["mass_was"] = deltas.get(_MASS)
        if e.get("model_name"):
            specs["model_name_was"] = current["model_name"]
    # a layout mark describes the engine-class rule this fit replaces
    for key in ("layout_proxy", *e.get("drop", ())):
        specs.pop(key, None)
    specs["battery_code"] = e["code"]
    specs["replaces"] = e["case"]
    specs["weight_kg"] = e["kg"]
    specs["weight_source"] = source_text(part_number)
    deltas[_MASS] = new_mass
    rules = fitment_rules(part_number)
    out = {k: current[k] for k in _KEYS}
    out.update(
        model_name=e.get("model_name", current["model_name"]),
        fitment_rules=json.dumps(rules),
        fitment_notes=rules["description"],
        specifications=json.dumps(specs),
        param_deltas=json.dumps(deltas),
    )
    if e.get("price_usd"):
        inr = round(e["price_usd"] * FX_TO_INR["USD"], 2)
        out.update(price_usd=e["price_usd"], price_inr=inr, mrp_inr=inr)
    return out


def _same(key: str, a, b) -> bool:
    return _loads(a) == _loads(b) if key in _JSON else a == b


# Columns a new row takes from the row it is split from.
_SHARED = (
    "category_id",
    "brand",
    "fitment_universal",
    "retailer",
    "availability",
    "estimated_delivery_days",
)


def apply_battery_fit(conn, *, min_id: int = 0, dry_run: bool = False) -> dict:
    """Write each battery's fit, saving and name, and add the new rows.

    Only rows with ``id > min_id`` are touched. Idempotent. Returns
    ``{"added", "changed", "unchanged", "missing"}`` (part numbers).
    """
    added, changed, unchanged, missing = [], [], [], []
    for pn, e in BATTERY_FIT.items():
        row = conn.execute(
            f"SELECT id, {', '.join(_KEYS)} FROM parts WHERE part_number = ?", (pn,)
        ).fetchone()
        if row is None:
            like = (
                conn.execute(
                    f"SELECT {', '.join(_SHARED)} FROM parts WHERE part_number = ?",
                    (e["like"],),
                ).fetchone()
                if "like" in e
                else None
            )
            if like is None:
                missing.append(pn)
                continue
            added.append(pn)
            if dry_run:
                continue
            values = row_values(pn, dict.fromkeys(_KEYS))
            cols = ("part_number", *_SHARED, *_KEYS)
            conn.execute(
                f"INSERT INTO parts ({', '.join(cols)}) "
                f"VALUES ({', '.join('?' for _ in cols)})",
                (pn, *like, *(values[k] for k in _KEYS)),
            )
            continue
        if row[0] <= min_id:
            continue
        current = dict(zip(_KEYS, row[1:]))
        values = row_values(pn, current)
        # the unsourced label is value_sources' to write
        mark = _loads(values["specifications"])
        if _MASS in (mark.get("unsourced") or []):
            rest = [p for p in mark.pop("unsourced") if p != _MASS]
            if rest:
                mark["unsourced"] = rest
            values["specifications"] = json.dumps(mark)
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
    return {
        "added": added,
        "changed": changed,
        "unchanged": unchanged,
        "missing": missing,
    }
