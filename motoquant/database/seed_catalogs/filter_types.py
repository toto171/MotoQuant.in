"""
MotoQuant — air filter rows typed as the product their maker sells (Dec 2026)
============================================================================

Whether an air filter row carries the measured drop-in filter gain
(``drop_in_filters.py``) depends on its specification type: a replacement
element that sits in the stock airbox is ``drop_in``; pods, cones,
airbox-lid kits and full intakes are a different change and keep their
labelled values. The December 2026 mod audit
(``reports/mod_audit_2026_12.md``, section 25) found six rows typed as
something their makers do not sell. Each maker or dealer page was read
twice (``scripts/mod_evidence_2026_12.json``, "filter_types").

* **BMC race filters** (``BMC-RACE``, and ``BMC-RFD180-GSXR``, which is
  BMC's FM529/04RACE for the 2008-2020 Hayabusa; section 22). BMC files its
  RACE filters under Engine Filter > Panel: each "is installed in the
  vehicle's original airbox to replace the OEM air filter". They were typed
  as a race kit and a 180 mm cone; they are drop-in elements, and carry the
  drop-in class gain. K&N's Race-Spec element on the GSX-R600 is one of that
  class's tests.
* **Sprint Filter P08 for the Panigale V4** (``SPRINT-P08-PANI``), typed as a
  race cone: the dealer page sells it as a "Direct OEM replacement" air
  filter. **MWR's KTM 390 filter** (``MWR-PRO-KTM390``), typed as a cone: the
  row's own retailer page (MWR MC-050-15) says it "is perfectly
  interchangeable with the original, does not require modifications". Both
  are drop-in elements and carry the drop-in class gain.
* **DNA Stage 2** (``DNA-S2``, ``DNA-STAGE2-I4``). DNA's Stage 2 kit is
  "designed to replace the stock air filter and the stock plastic air box
  intake cover" and "eliminates the O.E.M. intake snorkel": an airbox-lid
  kit, not a drop-in element. ``DNA-S2`` was typed drop-in and so carried
  the drop-in class gain as if it were measured. It leaves the class. No
  lid-kit test was found, so it keeps the same factor as a stand-in, now
  marked unsourced like the other lid kits (its catalog entry's flat +1.5 hp
  would be +6 % on a 24 hp single, the problem the drop-in class fixed).
  ``DNA-STAGE2-I4`` was typed as a foam cone; its labelled value is kept.

The old type is kept in ``specifications["type_was"]``.
"""

from __future__ import annotations

import json

from .drop_in_filters import DROP_IN_FILTER_GAIN

_HP = "engine.peak_power_hp"
_TQ = "engine.peak_torque_nm"

DROP_IN = "drop_in"
AIRBOX_KIT = "airbox_kit"

# part_number -> (type the row was written with, the product's type)
FILTER_TYPES: dict[str, tuple[str, str]] = {
    "BMC-RACE": ("race_kit", DROP_IN),
    "BMC-RFD180-GSXR": ("race_cone", DROP_IN),
    "DNA-S2": (DROP_IN, AIRBOX_KIT),
    "DNA-STAGE2-I4": ("cone", AIRBOX_KIT),
    "SPRINT-P08-PANI": ("race_cone", DROP_IN),
    "MWR-PRO-KTM390": ("cone", DROP_IN),
}

# part_number -> (model_name, fitment_notes or None, specification keys that
# describe the wrong product and go)
FILTER_IDENTITY: dict[str, tuple[str, str | None, tuple[str, ...]]] = {
    "BMC-RFD180-GSXR": (
        "Race Air Filter FM529/04RACE Hayabusa",
        "BMC FM529/04RACE race panel filter for the 2008-2020 Hayabusa; "
        "fits the stock airbox in place of the original element",
        ("diameter_mm", "flow_improvement"),
    ),
    "DNA-STAGE2-I4": (
        "Stage 2 Intake Kit I4 600+",
        "DNA Stage 2 kit: filter plus airbox intake cover, snorkel removed; "
        "+3.2% peak power, unsourced",
        ("diameter_mm",),
    ),
    "SPRINT-P08-PANI": (
        "P08 Ducati V4 Panigale",
        "Sprint Filter P08 for the Panigale V4: a direct OEM replacement "
        "element for the stock airbox",
        ("diameter_mm", "flow_improvement"),
    ),
    "MWR-PRO-KTM390": (
        "KTM 390 / Husqvarna 401",
        "MWR performance filter for the KTM 390 (MWR MC-050-15): "
        "interchangeable with the original element, no modifications",
        ("diameter_mm", "flow_improvement"),
    ),
}

# Rows leaving the drop-in class keep its factor as an unsourced stand-in.
STAND_IN_GAIN: dict[str, float] = {
    "DNA-S2": DROP_IN_FILTER_GAIN,
}
STAND_IN_NOTE = (
    "airbox-lid kit: no isolated test found; carries the drop-in filter "
    "median as a stand-in (mod audit Dec 2026, section 25)"
)


def _loads(v):
    if not v:
        return None
    return json.loads(v) if isinstance(v, str) else v


def _dumps(v):
    return json.dumps(v) if v else None


def apply_filter_types(conn, *, min_id: int = 0, dry_run: bool = False) -> dict:
    """Type the six rows as the products they are.

    Run before ``apply_drop_in_filter_gain``, which then gives the class gain
    to the rows that are drop-in elements. A row that is not a drop-in
    element keeps that factor as an unsourced stand-in (``STAND_IN_GAIN``).
    Only rows with ``id > min_id`` are touched. Idempotent. Returns
    ``{"changed", "unchanged", "missing"}`` (part numbers).
    """
    changed, unchanged, missing = [], [], []
    for pn, (was, now) in FILTER_TYPES.items():
        row = conn.execute(
            "SELECT id, model_name, fitment_notes, specifications, "
            "param_deltas, param_multipliers FROM parts WHERE part_number=?",
            (pn,),
        ).fetchone()
        if row is None:
            missing.append(pn)
            continue
        row_id, name, notes, specs_v, deltas_v, mults_v = row
        if row_id <= min_id:
            continue
        specs = dict(_loads(specs_v) or {})
        deltas = dict(_loads(deltas_v) or {})
        mults = dict(_loads(mults_v) or {})
        before = (name, notes, dict(specs), dict(deltas), dict(mults))

        if specs.get("type") == was:
            specs["type"] = now
            specs["type_was"] = was
        if pn in FILTER_IDENTITY:
            name, new_notes, drops = FILTER_IDENTITY[pn]
            notes = new_notes or notes
            for key in drops:
                specs.pop(key, None)
        if pn in STAND_IN_GAIN:
            specs.pop("power_source", None)
            specs["power_note"] = STAND_IN_NOTE
            deltas.pop(_HP, None)
            deltas.pop(_TQ, None)
            mults[_HP] = mults[_TQ] = STAND_IN_GAIN[pn]

        if (name, notes, specs, deltas, mults) == before:
            unchanged.append(pn)
            continue
        changed.append(pn)
        if not dry_run:
            conn.execute(
                "UPDATE parts SET model_name=?, fitment_notes=?, "
                "specifications=?, param_deltas=?, param_multipliers=?, "
                "updated_at=CURRENT_TIMESTAMP WHERE id=?",
                (name, notes, _dumps(specs), _dumps(deltas), _dumps(mults), row_id),
            )
    if not dry_run:
        conn.commit()
    return {"changed": changed, "unchanged": unchanged, "missing": missing}
