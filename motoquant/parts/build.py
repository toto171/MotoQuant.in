"""
MotoQuant — which requested parts a simulated build actually carries
=====================================================================

One rule for every surface that turns a list of part ids into a bike
(``POST /api/simulate`` and the other sim routes, the chat agent, the CLI):

1. a repeated id is one part (the same exhaust cannot be bolted on twice);
2. an id the catalog does not have is skipped;
3. a part that does not fit the bike is skipped (``parts.is_compatible``,
   the engine ``GET /api/parts?bike_id=`` lists by);
4. one part per physical slot (``analysis.roi.exclusive_slot``, the rule the
   optimizer's knapsack uses): the first requested part in a slot is fitted,
   a later one in the same slot is skipped. Two exhausts, a nitrous kit next
   to a turbo, or a fuel controller next to a Power Commander used to be
   applied one after the other, the later part erasing or stacking on the
   earlier (December 2026 mod audit). An exhaust whose figure is measured
   with its own ECU map holds the engine-map slot too (``roi.slot_atoms``);
5. the fitted parts are applied in the optimizer's canonical order
   (``roi._apply_order``: naturally aspirated parts before boost, then the
   cheapest first, then by id), so the same build gives the same time
   whatever order it was asked in.

Each skipped id comes back as ``{"id", "reason", "detail"}`` in request
order; the reason codes are the ones the API reports in
``parts_skipped_detail``.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

SKIP_UNKNOWN = "unknown_part"
SKIP_DOES_NOT_FIT = "does_not_fit"
SKIP_SLOT_TAKEN = "slot_taken"
SKIP_NOT_APPLIED = "not_applied"

# Plain words for a slot key in a skip message; anything else is spelled
# from the key ("sprocket:rear" -> "rear sprocket").
_SLOT_WORDS: dict[str, str] = {
    "boost_kit": "turbo, supercharger or nitrous",
    "ecu": "engine map (ECU flash, piggyback or fuel controller)",
    "clutch_kit": "clutch",
    "quickshifter": "shifter",
    "air_filter": "air filter",
    "wheelie_bar": "wheelie bar",
    "swingarm_ext": "swingarm",
    "lowering_kit": "lowering",
    "steering_damper": "steering damper",
    "powervalve_controller": "power-valve controller",
    "cylinder_head": "cylinder head",
    "exhaust_servo": "exhaust servo",
}


def slot_words(slot: str) -> str:
    """Readable name of a slot key for a skip message."""
    if slot in _SLOT_WORDS:
        return _SLOT_WORDS[slot]
    parts = slot.split(":")
    if parts[0] == "sprocket" and len(parts) == 2:
        return f"{parts[1]} sprocket"
    if parts[0] in ("brakes", "suspension") and len(parts) >= 2:
        return " ".join(reversed([p.replace("_", " ") for p in parts[1:]]))
    if parts[0] == "fuel_system" and len(parts) == 2:
        return f"fuel {parts[1].replace('_', ' ')}"
    return " ".join(p.replace("_", " ") for p in parts)


def _label(part: dict) -> str:
    return " ".join(x for x in (part.get("brand"), part.get("model_name")) if x)


@dataclass
class PlannedBuild:
    """The parts a build carries (canonical apply order) and the ones skipped."""

    parts: list[dict] = field(default_factory=list)
    skipped: list[dict[str, Any]] = field(default_factory=list)


def plan_build(conn, part_ids, fit_row: dict | None) -> PlannedBuild:
    """Decide which of ``part_ids`` a build carries, and in what order.

    ``conn`` is a sqlite3 connection (rows as ``sqlite3.Row``); ``fit_row`` is
    the bike's catalog row enriched by ``enrich_bike_row_for_fitment``, or
    None when the bike has no catalog row (then fitment is not judged; the
    slot rule still holds). Returned part rows carry ``category_name``.
    """
    from ..analysis.roi import (
        _BOOST_CATEGORIES,
        exclusive_slot,
        includes_ecu_map,
        slot_atoms,
    )
    from .compatibility import is_compatible

    out = PlannedBuild()
    ids = list(dict.fromkeys(part_ids or ()))
    taken: dict[str, dict] = {}  # slot -> the part fitted there
    for pid in ids:
        row = conn.execute(
            "SELECT p.*, pc.name AS category_name FROM parts p "
            "LEFT JOIN parts_categories pc ON pc.id = p.category_id "
            "WHERE p.id=?",
            (pid,),
        ).fetchone()
        if not row:
            out.skipped.append(
                {
                    "id": pid,
                    "reason": SKIP_UNKNOWN,
                    "detail": "No part with this id is in the catalog.",
                }
            )
            continue
        part = dict(row)
        label = _label(part) or "This part"
        if fit_row is not None:
            fits, fit_reason = is_compatible(part, fit_row)
            if not fits:
                out.skipped.append(
                    {
                        "id": pid,
                        "reason": SKIP_DOES_NOT_FIT,
                        "detail": f"{label} does not fit this bike"
                        + (f" ({fit_reason})." if fit_reason else "."),
                    }
                )
                continue
        slots = slot_atoms(exclusive_slot(part))
        clash = next((s for s in sorted(slots) if s in taken), None)
        if clash is not None:
            holder = taken[clash]
            first = _label(holder) or f"part {holder['id']}"
            detail = (
                f"{label} was not fitted: {first} already takes "
                f"the {slot_words(clash)} slot, and a bike carries one"
            )
            if clash == "ecu" and (includes_ecu_map(part) or includes_ecu_map(holder)):
                mapped = part if includes_ecu_map(part) else holder
                detail += (
                    f" ({_label(mapped) or 'the exhaust'}'s figure is measured "
                    "with its own ECU map)"
                )
            out.skipped.append(
                {"id": pid, "reason": SKIP_SLOT_TAKEN, "detail": detail + "."}
            )
            continue
        for s in slots:
            taken[s] = part
        out.parts.append(part)

    out.parts.sort(
        key=lambda d: (
            1 if (d.get("category_name") or "").lower() in _BOOST_CATEGORIES else 0,
            d.get("price_inr") or 0.0,
            d["id"],
        )
    )
    return out
