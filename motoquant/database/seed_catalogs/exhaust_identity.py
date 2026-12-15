"""
MotoQuant — exhaust rows renamed to the product their maker sells (Dec 2026)
===========================================================================

The December 2026 mod audit (``reports/mod_audit_2026_12.md``, sections 27
and 28) looked for every product a parts row names. Where the maker sells no
such product, the row is removed (``phantom_parts.py``). Where the maker
sells the product for the same bike under another name or part number, the
row is renamed to it here, and its values come from that product.

* **Akrapovič Tiger 1200** (``AK-TIGER1200-FS-TI``). The row was a Racing
  Line full system for the 2022-on Tiger 1200. Akrapovič sells no full system
  for that bike; its product is the Slip-On Line (Titanium) S-T12SO6-HJA,
  listed for the Tiger 1200 GT / Rally from 2022. Its dyno table (99.3 to
  99.6 kW, 3.77 to 2.35 kg, no remap) was read twice from two dealer pages
  (``scripts/mod_evidence_2026_12.json``, "sourced"), so the row now carries
  that table through ``maker_dyno.py`` and leaves the twin and triple
  full-system class (``full_systems.py``).

The part number stays as the catalog's key (saved builds name it); the
name, type and fitment wording change. The old name and type are kept in
``specifications["renamed_from"]``.
"""

from __future__ import annotations

import json

from .maker_dyno import MAKER_DYNO

# part_number -> what the row was written as, and the product it is.
EXHAUST_IDENTITY: dict[str, dict] = {
    "AK-TIGER1200-FS-TI": {
        "was": {
            "model_name": "Racing Full System Tiger 1200",
            "type": "full_system",
        },
        "model_name": "Slip-On Line (Titanium) Tiger 1200 GT / Rally",
        "type": "slip_on",
        "notes": (
            "Akrapovic Slip-On Line (Titanium) S-T12SO6-HJA for the Triumph "
            "Tiger 1200 GT / Rally (2022 on); no remap needed"
        ),
    },
}


def _loads(v):
    if not v:
        return None
    return json.loads(v) if isinstance(v, str) else v


def renamed_row(
    part_number: str, name: str, notes: str | None, specs: dict, rules: dict | None
):
    """The row's name, notes, specifications and fitment rules after renaming.

    Only a row still written as its old product is renamed (so a second run
    changes nothing). A row with a maker table drops any class power source
    a class list gave it before: its power comes from the table
    (``dyno_source``).
    """
    e = EXHAUST_IDENTITY[part_number]
    specs = dict(specs)
    rules = json.loads(json.dumps(rules)) if rules else rules
    # the seed writes the brand in front of the name; the shipped catalog
    # does not
    was_name = e["was"]["model_name"]
    old_name = name == was_name or (name or "").endswith(" " + was_name)
    if old_name and specs.get("type") == e["was"]["type"]:
        specs["renamed_from"] = dict(e["was"])
    if "renamed_from" in specs:
        name = e["model_name"]
        specs["type"] = e["type"]
        notes = e["notes"]
        if rules and rules.get("description"):
            rules["description"] = e["notes"]
    if part_number in MAKER_DYNO:
        specs.pop("power_source", None)
    return name, notes, specs, rules


def apply_exhaust_identity(conn, *, min_id: int = 0, dry_run: bool = False) -> dict:
    """Rename the rows in ``EXHAUST_IDENTITY``.

    Run before ``apply_maker_dyno``, which then writes the product's table.
    Only rows with ``id > min_id`` are touched. Idempotent. Returns
    ``{"changed", "unchanged", "missing"}`` (part numbers).
    """
    changed, unchanged, missing = [], [], []
    for pn in EXHAUST_IDENTITY:
        row = conn.execute(
            "SELECT id, model_name, fitment_notes, specifications, fitment_rules "
            "FROM parts WHERE part_number=?",
            (pn,),
        ).fetchone()
        if row is None:
            missing.append(pn)
            continue
        row_id, name, notes, specs_v, rules_v = row
        if row_id <= min_id:
            continue
        specs = _loads(specs_v) or {}
        rules = _loads(rules_v)
        after = renamed_row(pn, name, notes, specs, rules)
        if after == (name, notes, specs, rules):
            unchanged.append(pn)
            continue
        changed.append(pn)
        if not dry_run:
            new_name, new_notes, new_specs, new_rules = after
            conn.execute(
                "UPDATE parts SET model_name=?, fitment_notes=?, specifications=?, "
                "fitment_rules=?, updated_at=CURRENT_TIMESTAMP WHERE id=?",
                (
                    new_name,
                    new_notes,
                    json.dumps(new_specs),
                    json.dumps(new_rules) if new_rules else None,
                    row_id,
                ),
            )
    if not dry_run:
        conn.commit()
    return {"changed": changed, "unchanged": unchanged, "missing": missing}
