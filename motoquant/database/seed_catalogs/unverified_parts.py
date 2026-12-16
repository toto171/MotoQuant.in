"""
MotoQuant — parts rows whose product could not be found or ruled out (Dec 2026)
=============================================================================

Sections 49 and 50 of the mod audit (``reports/mod_audit_2026_12.md``)
removed six exhaust rows after two searches, the second blind, found no such
product. Section 51 re-checked each removal for whether a source that would
show the product could actually be read. Small Indian exhaust makers often
sell only through their own site, marketplaces (Flipkart, Amazon.in,
IndiaMART) and Instagram, and the audit could read none of those for these
makers. A web search that finds nothing does not settle whether such a
seller exists.

* **Red Rooster Performance's "R15 V4" slip-on** stays removed
  (``phantom_parts.py``): its full catalogue and three dealers' Red Rooster
  lists were read, and none has an exhaust for any R15.
* **Red Baron's "Shorty Slip-On Indian 150-250"** and the **KustomHub
  Pulsar NS200**, **TFC Apache RR 310**, **"Daytona Sports" Xtreme 160R** and
  **Trishul CB300R** systems come back, marked unverified: no search found the
  maker or product, but the sites such a seller would use could not be read.

A restored row keeps its fit, class gain and unsourced mass change, as it had
before it was removed, and carries ``specifications["product_check"]``:
status "unverified", the audit section, and what was and was not read.
``apply_unverified_parts`` puts a missing row back into an existing catalog
with its old id where that id is free (``ROWS``: the stored values, without
the class and source marks, which the class and mark passes rewrite), and
writes the mark. The seed carries the rows themselves.
``tests/test_unverified_parts.py`` holds them.
"""

from __future__ import annotations

import json

SECTION = "mod audit section 51"
MARK_KEY = "product_check"
STATUS = "unverified"

# part_number -> what was searched, and what could not be read
UNVERIFIED_PARTS: dict[str, dict[str, str]] = {
    "RB-SHORTY-IN": {
        "removed_in": "mod audit section 49",
        "searched": (
            "no Red Baron exhaust maker, brand or seller found in web searches "
            "(English and Hindi), forum searches, or IndiaMART directory results"
        ),
        "not_read": (
            "Flipkart, Amazon.in and IndiaMART product pages refused automated "
            "reads; the row names no web address"
        ),
    },
    "KH-EX-NS200-FULL": {
        "removed_in": "mod audit section 50",
        "searched": (
            "no KustomHub exhaust maker or seller found in web, Instagram, "
            "Facebook, JustDial or YouTube results; the NS 200 / RS 200 fit "
            "stands on Barrel Exhaust's 'Rogue' page (section 19)"
        ),
        "not_read": "the row's own site (customhub.in) did not answer",
    },
    "TFC-APACHE310-FULL": {
        "removed_in": "mod audit section 50",
        "searched": (
            "no exhaust maker called TFC found in web, Instagram, Facebook, "
            "JustDial or YouTube results; RR 310 results name Akrapovic and "
            "SC-Project"
        ),
        "not_read": "the row's own site (tfcexhausts.in) did not answer",
    },
    "DYS-XTREME160-FULL": {
        "removed_in": "mod audit section 50",
        "searched": (
            "no maker called Daytona Sports found; Daytona (Japan) and India's "
            "'Daytona' style R15 silencers list nothing for the Xtreme 160R"
        ),
        "not_read": "the row's own site (daytonasports.in) did not answer",
    },
    "TSL-CB300R-SLP": {
        "removed_in": "mod audit section 50",
        "searched": (
            "no motorcycle exhaust maker called Trishul found; trishul.in is a "
            "construction machinery dealer, and the Pune Trishul in IndiaMART "
            "results (Trishul Engineers) makes industrial silencers"
        ),
        "not_read": "Trishul Engineers' IndiaMART pages refused automated reads",
    },
}

# The rows as they stood in the catalog before sections 49 and 50 removed
# them, without the class gain's power_source and the unsourced mark (the
# class and mark passes write those).
ROWS: dict[str, dict] = {
    "RB-SHORTY-IN": {
        "id": 238,
        "category": "exhaust",
        "brand": "Red Baron",
        "model_name": "Shorty Slip-On Indian 150-250",
        "fitment_rules": {
            "tier": "family",
            "match": {
                "manufacturers": [
                    "Bajaj",
                    "TVS",
                    "Yamaha",
                    "Honda",
                    "Hero",
                    "KTM",
                    "Husqvarna",
                ],
                "displacement_min_cc": 150,
                "displacement_max_cc": 250,
                "stroke_type": 4,
            },
            "description": "Red Baron shorty slip-on for Indian 150-250cc",
        },
        "compatible_bikes": None,
        "fitment_universal": 0,
        "fitment_notes": None,
        "specifications": {
            "type": "slip-on",
            "material": "SS",
        },
        "param_overrides": None,
        "param_deltas": {"chassis.dry_mass_kg": -1.8},
        "param_multipliers": {
            "engine.peak_power_hp": 1.053,
            "engine.peak_torque_nm": 1.053,
        },
        "price_inr": 8500.0,
        "price_usd": None,
        "mrp_inr": None,
        "retailer": "Red Baron India",
        "retailer_url": None,
        "availability": "in_stock",
        "estimated_delivery_days": None,
        "last_price_check": "2026-04-27",
    },
    "KH-EX-NS200-FULL": {
        "id": 467,
        "category": "exhaust",
        "brand": "KustomHub",
        "model_name": "Full System Bajaj Pulsar NS200 (200cc)",
        "fitment_rules": {
            "tier": "family",
            "match": {
                "manufacturers": ["Bajaj"],
                "displacement_min_cc": 195,
                "displacement_max_cc": 210,
                "engine_configs": ["I1"],
                "chain_pitch": "520",
                "models": [
                    "Pulsar NS200 (2012-2016)",
                    "Pulsar NS 200 (2017-2024)",
                    "Pulsar NS200 BS6 (2020-2026)",
                    "Pulsar RS 200 (2015-2024)",
                ],
            },
            "description": "Pulsar NS 200 full system: Pulsar NS 200 and RS 200 (the maker's fitment)",
        },
        "compatible_bikes": None,
        "fitment_universal": 0,
        "fitment_notes": None,
        "specifications": {
            "type": "full_system",
            "material": "stainless_steel",
            "weight_kg": 3.2,
        },
        "param_overrides": None,
        "param_deltas": {"chassis.dry_mass_kg": -3.1},
        "param_multipliers": {
            "engine.peak_power_hp": 1.053,
            "engine.peak_torque_nm": 1.053,
        },
        "price_inr": 22500.0,
        "price_usd": None,
        "mrp_inr": 26000.0,
        "retailer": "KustomHub",
        "retailer_url": None,
        "availability": "in_stock",
        "estimated_delivery_days": 2,
        "last_price_check": "2026-04-27",
    },
    "TFC-APACHE310-FULL": {
        "id": 480,
        "category": "exhaust",
        "brand": "TFC",
        "model_name": "Full System TVS Apache RR 310",
        "fitment_rules": {
            "tier": "family",
            "match": {
                "manufacturers": ["TVS"],
                "displacement_min_cc": 305,
                "displacement_max_cc": 315,
                "engine_configs": ["I1"],
                "chain_pitch": "520",
                "categories": ["sport"],
            },
        },
        "compatible_bikes": None,
        "fitment_universal": 0,
        "fitment_notes": None,
        "specifications": {
            "type": "full_system",
            "material": "stainless_steel",
            "weight_kg": 2.8,
        },
        "param_overrides": None,
        "param_deltas": {"chassis.dry_mass_kg": -2.5},
        "param_multipliers": {
            "engine.peak_power_hp": 1.053,
            "engine.peak_torque_nm": 1.053,
        },
        "price_inr": 24500.0,
        "price_usd": None,
        "mrp_inr": 28000.0,
        "retailer": "TFC",
        "retailer_url": None,
        "availability": "in_stock",
        "estimated_delivery_days": 5,
        "last_price_check": "2026-04-27",
    },
    "DYS-XTREME160-FULL": {
        "id": 481,
        "category": "exhaust",
        "brand": "Daytona Sports",
        "model_name": "Daytona Full System Hero Xtreme 160R (160cc)",
        "fitment_rules": {
            "tier": "family",
            "match": {
                "manufacturers": ["Hero"],
                "displacement_min_cc": 155,
                "displacement_max_cc": 165,
                "engine_configs": ["I1"],
            },
        },
        "compatible_bikes": None,
        "fitment_universal": 0,
        "fitment_notes": None,
        "specifications": {
            "type": "full_system",
            "material": "mild_steel",
            "weight_kg": 2.5,
        },
        "param_overrides": None,
        "param_deltas": {"chassis.dry_mass_kg": -1.9},
        "param_multipliers": {
            "engine.peak_power_hp": 1.053,
            "engine.peak_torque_nm": 1.053,
        },
        "price_inr": 9500.0,
        "price_usd": None,
        "mrp_inr": 11000.0,
        "retailer": "Daytona Sports (Chennai)",
        "retailer_url": None,
        "availability": "in_stock",
        "estimated_delivery_days": 3,
        "last_price_check": "2026-04-27",
    },
    "TSL-CB300R-SLP": {
        "id": 482,
        "category": "exhaust",
        "brand": "Trishul",
        "model_name": "Slip-On Honda CB300R (286cc)",
        "fitment_rules": {
            "tier": "family",
            "match": {
                "manufacturers": ["Honda"],
                "displacement_min_cc": 280,
                "displacement_max_cc": 290,
                "engine_configs": ["I1"],
                "chain_pitch": "520",
                "categories": ["naked"],
            },
        },
        "compatible_bikes": None,
        "fitment_universal": 0,
        "fitment_notes": None,
        "specifications": {
            "type": "slip_on",
            "material": "stainless_steel",
            "weight_kg": 1.9,
        },
        "param_overrides": None,
        "param_deltas": {"chassis.dry_mass_kg": -2.1},
        "param_multipliers": {
            "engine.peak_power_hp": 1.053,
            "engine.peak_torque_nm": 1.053,
        },
        "price_inr": 16500.0,
        "price_usd": None,
        "mrp_inr": 19000.0,
        "retailer": "Trishul (Pune)",
        "retailer_url": None,
        "availability": "in_stock",
        "estimated_delivery_days": 2,
        "last_price_check": "2026-04-27",
    },
}


_JSON_COLS = (
    "fitment_rules",
    "compatible_bikes",
    "specifications",
    "param_overrides",
    "param_deltas",
    "param_multipliers",
)
_COLS = (
    "brand",
    "model_name",
    "fitment_rules",
    "compatible_bikes",
    "fitment_universal",
    "fitment_notes",
    "specifications",
    "param_overrides",
    "param_deltas",
    "param_multipliers",
    "price_inr",
    "price_usd",
    "mrp_inr",
    "retailer",
    "retailer_url",
    "availability",
    "estimated_delivery_days",
    "last_price_check",
)


def mark(pn: str) -> dict:
    """The ``product_check`` mark of a restored row."""
    e = UNVERIFIED_PARTS[pn]
    return {
        "status": STATUS,
        "audit": SECTION,
        "removed_in": e["removed_in"],
        "searched": e["searched"],
        "not_read": e["not_read"],
    }


def _loads(v):
    if v is None or isinstance(v, dict):
        return v
    return json.loads(v)


def _restore(conn, pn: str) -> int:
    r = ROWS[pn]
    cat = conn.execute(
        "SELECT id FROM parts_categories WHERE name = ?", (r["category"],)
    ).fetchone()[0]
    taken = conn.execute("SELECT 1 FROM parts WHERE id = ?", (r["id"],)).fetchone()
    values = [
        json.dumps(r[c]) if c in _JSON_COLS and r[c] is not None else r[c]
        for c in _COLS
    ]
    cols = ["category_id", "part_number", *_COLS]
    if not taken:
        cols.insert(0, "id")
        values = [r["id"], cat, pn, *values]
    else:
        values = [cat, pn, *values]
    cur = conn.execute(
        f"INSERT INTO parts ({', '.join(cols)}) "
        f"VALUES ({', '.join('?' for _ in cols)})",
        values,
    )
    return r["id"] if not taken else cur.lastrowid


def apply_unverified_parts(conn, *, min_id: int = 0, dry_run: bool = False) -> dict:
    """Put back each row in ``UNVERIFIED_PARTS`` that the catalog lacks, and
    write its ``product_check`` mark.

    Only rows with ``id > min_id`` are marked (a seed on a populated catalog
    passes its protected-id ceiling). Idempotent. Returns ``{"restored",
    "marked", "unchanged"}`` (part numbers).
    """
    restored, marked, unchanged = [], [], []
    for pn in UNVERIFIED_PARTS:
        row = conn.execute(
            "SELECT id, specifications FROM parts WHERE part_number = ?", (pn,)
        ).fetchone()
        if row is None:
            restored.append(pn)
            if dry_run:
                continue
            pid = _restore(conn, pn)
            row = (pid, json.dumps(ROWS[pn]["specifications"]))
        if row[0] <= min_id:
            continue
        specs = _loads(row[1]) or {}
        if specs.get(MARK_KEY) == mark(pn):
            unchanged.append(pn)
            continue
        marked.append(pn)
        if not dry_run:
            specs[MARK_KEY] = mark(pn)
            conn.execute(
                "UPDATE parts SET specifications=?, updated_at=CURRENT_TIMESTAMP "
                "WHERE id=?",
                (json.dumps(specs), row[0]),
            )
    if not dry_run:
        conn.commit()
    return {"restored": restored, "marked": marked, "unchanged": unchanged}
