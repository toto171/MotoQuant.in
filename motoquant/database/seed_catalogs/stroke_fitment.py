"""
MotoQuant — four-stroke parts do not fit two-stroke bikes (Dec 2026)
====================================================================

Family fitment rules match on maker, engine layout, displacement and
category. Twelve parts built for four-stroke engines had no stroke rule, so
they also reached two-strokes in the same displacement window: a "Shorty
Slip-On Indian 150-250" on an NSR250R, a Daytona full system for SE Asia 150s
on a Yamaha RX100, an ECU flash kit on an RD350, a turbo kit on a Kawasaki H2
Mach IV. None of these can be fitted:

* a two-stroke's exhaust is an expansion chamber tuned to its port timing; the
  catalog sells chambers and their silencers as their own rows (stroke rule
  2), and every exhaust below is a header, link pipe or silencer made for a
  four-stroke bike (FMF's Powercore IV is its four-stroke line);
* an ECU flash or an injector piggyback (EJK) needs an injection ECU; every
  two-stroke these two reached is carburetted;
* the HKS turbo and Kraftwerks supercharger kits are made for four-stroke
  sport bikes; a crankcase-scavenged two-stroke has no bolt-on kit.

Each row below gets ``stroke_type: 4`` in its family match, which keeps every
four-stroke bike it fitted and drops only the two-strokes
(``parts/compatibility.py``; a bike with no stroke field counts as a
four-stroke). Nitrous kits are left alone: nitrous is run on two-strokes.
``tests/test_stroke_fitment.py`` also checks that no other exhaust, engine-map
or turbo/supercharger row reaches a two-stroke without a stroke rule.
"""

from __future__ import annotations

import json

# part_number -> what the part is built for (the reason it is four-stroke only)
FOUR_STROKE_ONLY: dict[str, str] = {
    "AU-RACE-300": "slip-on for 300 cc-plus four-stroke singles",
    "FMF-PC4-SM": "FMF Powercore IV, FMF's four-stroke silencer line",
    "AU-250-RACE": "slip-on for 250 cc four-strokes",
    "FMF-300-FULL": "full system (header and silencer) for a 300 cc four-stroke single",
    "ST-SLIP-U": "SuperTrapp universal slip-on for four-stroke road bikes",
    "RB-SHORTY-IN": "slip-on for Indian 150-250 cc four-stroke commuters",
    "SC-SC1R-KTM": "slip-on for the KTM / Husqvarna / Bajaj 200-390 four-strokes",
    "DAY-TPS-150": "full system for SE Asian 150 cc four-strokes",
    "RD-ECU-FLASH": "flash of a fuel-injection ECU (Indian four-strokes)",
    "EJK-KIT": "piggyback that drives fuel injectors",
    "HKS-GT-10": "turbo kit for four-stroke sport bikes",
    "KW-C1-KIT": "supercharger kit for four-stroke sport bikes",
}


def _loads(v):
    if not v:
        return None
    return json.loads(v) if isinstance(v, str) else v


def four_stroke_fitment(rules: dict | None) -> dict | None:
    """The rules with ``stroke_type: 4`` added to a family or category match.

    Other tiers (exact lists, universal) and rules that already name a stroke
    are returned unchanged.
    """
    if not rules or rules.get("tier") not in ("family", "category"):
        return rules
    if (rules.get("match") or {}).get("stroke_type") is not None:
        return rules
    out = json.loads(json.dumps(rules))
    out.setdefault("match", {})["stroke_type"] = 4
    return out


def apply_four_stroke_fitment(conn, *, min_id: int = 0, dry_run: bool = False) -> dict:
    """Add the stroke rule to the rows in ``FOUR_STROKE_ONLY``.

    Only rows with ``id > min_id`` are touched. Idempotent. Returns
    ``{"changed", "unchanged", "missing"}`` (part numbers).
    """
    changed, unchanged, missing = [], [], []
    for pn in FOUR_STROKE_ONLY:
        rows = conn.execute(
            "SELECT id, fitment_rules FROM parts WHERE part_number = ?", (pn,)
        ).fetchall()
        if not rows:
            missing.append(pn)
            continue
        for row_id, rules_json in rows:
            if row_id <= min_id:
                continue
            before = _loads(rules_json)
            after = four_stroke_fitment(before)
            if after == before:
                unchanged.append(pn)
                continue
            changed.append(pn)
            if not dry_run:
                conn.execute(
                    "UPDATE parts SET fitment_rules=?, updated_at=CURRENT_TIMESTAMP "
                    "WHERE id=?",
                    (json.dumps(after), row_id),
                )
    if not dry_run:
        conn.commit()
    return {"changed": changed, "unchanged": unchanged, "missing": missing}
