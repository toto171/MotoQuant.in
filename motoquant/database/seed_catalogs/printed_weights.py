"""
MotoQuant — exhaust weights their makers print (Dec 2026)
=========================================================

Section 32 of the December 2026 mod audit (``reports/mod_audit_2026_12.md``).
Several exhaust rows carry a mass change that was written when the part was
catalogued, or none at all, while the maker's own product page prints the
stock silencer's weight next to its product's ("Stock 2,9 Kg / SC 1,7 Kg").
Each page here was read twice, the second time by a fresh reader given only
the maker, product and bike, and both reads print the same weights
(``scripts/mod_evidence_2026_12.json``, "printed_weights").

A row takes the printed change only when every catalog bike it fits is a
bike the page names, or one its year range covers without naming
(``covered``), which the row's fit check marks unverified
(``fit_checks.py``). Section 40 adds two SC-Project rows whose fit it
narrowed or whose product it named: the SC1-R carbon M08B-91C on the F3 800
(and the F3 RR, covered by the F3 800's 2017-2024 range) and the Rally Raid
titanium on the Africa Twin. SC-Project sells the Africa Twin two Rally Raid
codes; the row takes the 2020-2023 one's (H36A-101T, -2.7 kg; the 2024 on
H49A-101T prints -2.8 kg against a 5.1 kg stock silencer). The change is the product's weight minus the stock
weight, in kg, rounded to 0.1 kg; Two Brothers prints pounds. The row then
carries ``specifications["weight_source"]``, a source mark that covers the
mass path alone (``value_sources.SOURCE_MARKS``), and the product's printed
weight as ``weight_kg``. Its power value keeps whatever source it had.
Section 54 adds S&S's tapered cone slip-ons for the Royal Enfield
Interceptor 650 and Continental GT 650, after its fit was narrowed to those
two bikes: S&S prints the stock pair at 22.4 lb, its US-compliant set (the
row's 1740024/B) at 10.8 lb and its race-only set at 9 lb.

``scripts/patch_2026_12_15_printed_weights.py`` writes the same values to an
existing database. Idempotent.
"""

from __future__ import annotations

import json

_PARAMS = ("param_overrides", "param_deltas", "param_multipliers")
_MASS = "chassis.dry_mass_kg"
LB_TO_KG = 0.45359237

# part number -> what the maker's page prints. "stock" and "product" are the
# printed weights in the printed unit; "bikes" is the model name(s) the page
# gives, each of which must begin the catalog name of every bike the row fits
# unless "covered" names that bike (a bike the page's year range covers
# without naming it, marked unverified by fit_checks.py).
PRINTED_WEIGHTS: dict[str, dict] = {
    "SCP-M09-T68C": {
        "maker": "SC-Project",
        "code": "M09A-T68C",
        "unit": "kg",
        "stock": 4.5,
        "product": 0.9,
        "bikes": ("Brutale 1000 RR",),
    },
    "SCP-T25-D38": {
        "maker": "SC-Project",
        "code": "T25A-D38TR",
        "unit": "kg",
        "stock": 2.9,
        "product": 1.7,
        "bikes": ("Speed Triple 1200 RS", "Speed Triple 1200 RR"),
    },
    "SCP-T25A-102C": {
        "maker": "SC-Project",
        "code": "T25A-102C",
        "unit": "kg",
        "stock": 2.9,
        "product": 2.1,
        "bikes": ("Speed Triple 1200 RS", "Speed Triple 1200 RR"),
    },
    "SCP-CRT-1290SAR-FS": {
        "maker": "SC-Project",
        "code": "KTM18A-88T",
        "unit": "kg",
        "stock": 6.6,
        "product": 3.8,
        "bikes": ("1290 Super Adventure",),
    },
    "SCP-CRM-NORDEN-FS": {
        "maker": "SC-Project",
        "code": "HU08A-100T",
        "unit": "kg",
        "stock": 3.6,
        "product": 2.7,
        "bikes": ("Norden 901",),
    },
    # section 40
    "SCP-SC1R-MV-B3": {
        "maker": "SC-Project",
        "code": "M08B-91C",
        "unit": "kg",
        "stock": 7.1,
        "product": 4.0,
        "bikes": ("F3 800",),
        "covered": ("F3 RR (2024-2026)",),
    },
    "SCP-AFTATWIN-SLIP": {
        "maker": "SC-Project",
        "code": "H36A-101T",
        "unit": "kg",
        "stock": 5.5,
        "product": 2.8,
        "bikes": ("CRF1100L Africa Twin",),
    },
    "TBR-VULCAN-S-M2": {
        "maker": "Two Brothers Racing",
        "code": "005-4200199",
        "unit": "lb",
        "stock": 22.0,
        "product": 10.0,
        "bikes": ("Vulcan S",),
    },
    # section 54: S&S prints the stock pair and both versions of its set
    "SS-GN-RE650-V2": {
        "maker": "S&S Cycle",
        "code": "1740024/B (US compliant)",
        "unit": "lb",
        "stock": 22.4,
        "product": 10.8,
        "bikes": ("Interceptor 650", "Continental GT 650"),
    },
}


def _kg(entry: dict, key: str) -> float:
    v = entry[key]
    return v * LB_TO_KG if entry["unit"] == "lb" else v


def mass_change_kg(part_number: str) -> float:
    """The printed weight change, kg, rounded to 0.1 kg."""
    e = PRINTED_WEIGHTS[part_number]
    return round(_kg(e, "product") - _kg(e, "stock"), 1)


def product_kg(part_number: str) -> float:
    return round(_kg(PRINTED_WEIGHTS[part_number], "product"), 1)


def source_text(part_number: str) -> str:
    e = PRINTED_WEIGHTS[part_number]
    u = e["unit"]
    return (
        f"{e['maker']} prints stock {e['stock']:g} {u} / {e['code']} "
        f"{e['product']:g} {u} (mod audit Dec 2026)"
    )


def _loads(v):
    if not v:
        return None
    return json.loads(v) if isinstance(v, str) else v


def apply_printed_weights(conn, *, min_id: int = 0, dry_run: bool = False) -> dict:
    """Write each row's printed weight change and its source mark.

    Only rows with ``id > min_id`` are touched. Idempotent. Returns
    ``{"changed", "unchanged", "missing"}`` (part numbers).
    """
    changed, unchanged, missing = [], [], []
    for pn in PRINTED_WEIGHTS:
        row = conn.execute(
            "SELECT id, specifications, param_deltas FROM parts WHERE part_number = ?",
            (pn,),
        ).fetchone()
        if row is None:
            missing.append(pn)
            continue
        if row[0] <= min_id:
            continue
        specs = dict(_loads(row[1]) or {})
        deltas = dict(_loads(row[2]) or {})
        new_specs = dict(specs)
        new_deltas = dict(deltas)
        new_deltas[_MASS] = mass_change_kg(pn)
        new_specs["weight_kg"] = product_kg(pn)
        new_specs["weight_source"] = source_text(pn)
        if new_specs == specs and new_deltas == deltas:
            unchanged.append(pn)
            continue
        if _MASS in deltas and deltas[_MASS] != new_deltas[_MASS]:
            new_specs.setdefault("mass_was", deltas[_MASS])
        changed.append(pn)
        if not dry_run:
            conn.execute(
                "UPDATE parts SET specifications=?, param_deltas=?, "
                "updated_at=CURRENT_TIMESTAMP WHERE id=?",
                (json.dumps(new_specs), json.dumps(new_deltas), row[0]),
            )
    if not dry_run:
        conn.commit()
    return {"changed": changed, "unchanged": unchanged, "missing": missing}
