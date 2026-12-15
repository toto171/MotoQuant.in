"""
MotoQuant — expansion-chamber gains held inside the largest measured gain
=========================================================================

The December 2026 mod audit (``reports/mod_audit_2026_12.md``, section 23).
The catalog's two-stroke expansion chambers (fourteen then, thirteen since
section 34) carry power figures nobody has measured (``two_stroke.py``). A
chamber's gain over the stock pipe
comes with the jetting it needs, and the only published test of a road bike's
aftermarket chambers found, Cycle World's RD350 with DG chambers (March 1978,
``scripts/build_tests.json``), measured both runs on the same day:

    stock 14.82 s at 86.35 mph, with chambers 13.91 s at 92.30 mph.

A quarter mile's trap speed goes with the cube root of power to weight, and
its elapsed time with the inverse cube root (Hale's relations), so the
chambers raised the RD350's power by a ratio of (92.30 / 86.35) ** 3 = 1.221
by the trap and (14.82 / 13.91) ** 3 = 1.209 by the time. The larger of the
two is the bound. Every other measured chamber test found sits well inside
it: Otomotif's four chambers on a stock Ninja 150 RR (1.075 to 1.112) and
Motocross Action's FMF pipe on the TC250 and KTM 300SX (1.024, 1.057).

A chamber row's figure is a horsepower delta on every bike it fits, so the
bound is applied as a cap: a row whose delta would raise its smallest fitted
bike's power by more than the bound takes the largest delta that does not
(``(bound - 1) x`` that bike's catalog power), and its torque delta shrinks in
the same proportion. Rows inside the bound keep their values; all of them
stay marked unsourced (``value_sources.py``). The figure a capped row was
written with is kept in ``specifications["bounded"]``, so ``restore_bounded``
can put it back.

The smallest fitted bike of each capped row is listed here, because a fresh
seed holds only the reference bikes; ``tests/test_chamber_bound.py`` checks
the list against the shipped catalog's fitment.
"""

from __future__ import annotations

import json
import math

# Cycle World, March 1978: Yamaha RD350 stock and with DG chambers (and the
# jetting they need), same session (scripts/build_tests.json,
# "cw-1978-03-rd350-dg-chambers").
RD350_TEST_ID = "cw-1978-03-rd350-dg-chambers"
RD350_STOCK = (14.82, 86.35)  # elapsed time s, trap mph
RD350_CHAMBERS = (13.91, 92.30)

TRAP_POWER_RATIO: float = (RD350_CHAMBERS[1] / RD350_STOCK[1]) ** 3
ET_POWER_RATIO: float = (RD350_STOCK[0] / RD350_CHAMBERS[0]) ** 3
CHAMBER_GAIN_BOUND: float = max(TRAP_POWER_RATIO, ET_POWER_RATIO)

_HP = "engine.peak_power_hp"
_TQ = "engine.peak_torque_nm"
BOUND_KEY = "bounded"
RULE = "chamber_gain"

# Capped row -> (its smallest fitted bike, that bike's catalog power, hp).
# Section 34 (``chamber_makers.py``) turned the RD500 and RX rows, capped
# here on the RZV500R and RX100, into chambers JL and Tyga sell for the RD500LC
# and RX-Z 135 only. They keep the figures capped here, which sit inside the
# bound on those bikes, and leave this list; the Yezdi row was removed.
CAPS: dict[str, tuple[str, float]] = {
    "JL-RD-350-400": ("RD350 (1973-1975)", 39.0),
}


def _loads(v):
    if not v:
        return {}
    return json.loads(v) if isinstance(v, str) else dict(v)


def capped_deltas(deltas: dict, smallest_hp: float) -> dict:
    """The row's deltas with power held inside the bound on its smallest bike.

    Returns ``deltas`` unchanged when the power delta is already inside it.
    """
    # rounded down to 0.01 hp, so the cap never steps past the bound
    cap = math.floor((CHAMBER_GAIN_BOUND - 1.0) * smallest_hp * 100.0) / 100.0
    hp = deltas.get(_HP)
    if hp is None or hp <= cap:
        return deltas
    out = dict(deltas)
    out[_HP] = cap
    if _TQ in deltas:
        out[_TQ] = round(deltas[_TQ] * cap / hp, 2)
    return out


def apply_chamber_bound(conn, *, min_id: int = 0, dry_run: bool = False) -> dict:
    """Cap the chamber rows in ``CAPS`` at the measured bound.

    Only rows with ``id > min_id`` are touched. Idempotent. Returns
    ``{"changed", "unchanged", "missing"}`` (part numbers).
    """
    changed, unchanged, missing = [], [], []
    for pn, (bike, smallest_hp) in CAPS.items():
        rows = conn.execute(
            "SELECT id, param_deltas, specifications FROM parts WHERE part_number = ?",
            (pn,),
        ).fetchall()
        if not rows:
            missing.append(pn)
            continue
        for row_id, deltas_json, specs_json in rows:
            if row_id <= min_id:
                continue
            deltas = _loads(deltas_json)
            specs = _loads(specs_json)
            # Cap from the figure the row was written with, so a change to
            # the bound or to the smallest bike's power re-caps it cleanly.
            original = dict(deltas)
            original.update((specs.get(BOUND_KEY) or {}).get("param_deltas", {}))
            after = capped_deltas(original, smallest_hp)
            new_specs = dict(specs)
            new_specs.pop(BOUND_KEY, None)
            if after != original:
                new_specs[BOUND_KEY] = {
                    "rule": RULE,
                    "bound": round(CHAMBER_GAIN_BOUND, 4),
                    "smallest_bike": bike,
                    "param_deltas": {
                        p: original[p] for p in (_HP, _TQ) if p in original
                    },
                }
            if after == deltas and new_specs == specs:
                unchanged.append(pn)
                continue
            changed.append(pn)
            specs = new_specs
            if not dry_run:
                conn.execute(
                    "UPDATE parts SET param_deltas=?, specifications=?, "
                    "updated_at=CURRENT_TIMESTAMP WHERE id=?",
                    (json.dumps(after), json.dumps(specs), row_id),
                )
    if not dry_run:
        conn.commit()
    return {"changed": changed, "unchanged": unchanged, "missing": missing}


def restore_bounded(conn, part_numbers=None) -> list[str]:
    """Put back the figures capped rows were written with. Returns the part
    numbers restored. Remove a row from ``CAPS`` too, or a reseed caps it
    again."""
    restored = []
    for row_id, pn, deltas_json, specs_json in conn.execute(
        "SELECT id, part_number, param_deltas, specifications FROM parts"
    ).fetchall():
        if part_numbers is not None and pn not in part_numbers:
            continue
        specs = _loads(specs_json)
        held = specs.pop(BOUND_KEY, None)
        if not held:
            continue
        deltas = _loads(deltas_json)
        deltas.update(held["param_deltas"])
        conn.execute(
            "UPDATE parts SET param_deltas=?, specifications=?, "
            "updated_at=CURRENT_TIMESTAMP WHERE id=?",
            (json.dumps(deltas), json.dumps(specs), row_id),
        )
        restored.append(pn)
    conn.commit()
    return restored
