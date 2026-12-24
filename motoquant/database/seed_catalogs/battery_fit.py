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

Every figure was read twice (``scripts/mod_evidence_2026_12.json``,
"battery_fit"). ``scripts/patch_2026_12_24_sourced_values.py`` writes the same
rows to an existing database. Idempotent.
"""

from __future__ import annotations

import json

from .chamber_makers import FX_TO_INR

SECTION = "mod audit section 81"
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
}

# part number -> the battery it is.
#   case: the lead-acid size it replaces on the bikes it fits
#   kg: the battery's own printed weight; maker: who prints it
#   bikes: catalog bikes Yuasa lists with that size
#   model_name, price_usd: only where the row's name or price was wrong
#   drop: specification keys that described another product
#   like: for a new row, the row its category and retailer are copied from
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


def mass_change_kg(part_number: str) -> float:
    """The battery's weight less the stock battery's, kg, to 0.1 kg."""
    e = BATTERY_FIT[part_number]
    return round(e["kg"] - STOCK_KG[e["case"]], 1)


def source_text(part_number: str) -> str:
    e = BATTERY_FIT[part_number]
    return (
        f"{e['maker']} prints {e['code']} {e['kg']:g} kg; Yuasa prints the "
        f"{e['case']} it replaces {STOCK_KG[e['case']]:g} kg ({SECTION})"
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
        specs = {"type": "lithium", "voltage_v": 12, "added": SECTION}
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
    """Write each battery's fit, saving and name, and add the two R1 rows.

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
