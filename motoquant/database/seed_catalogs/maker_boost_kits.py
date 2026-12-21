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
    return {
        "param_overrides": {
            "forced_induction.boost_type": "sc_centrifugal",
            "forced_induction.target_boost_bar": boost_bar(pn),
            "forced_induction.intercooler_type": "a2a",
        },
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
            "reason": (
                "the maker's own kit for the bike, in place of the generic "
                "boost rows removed in section 61"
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
