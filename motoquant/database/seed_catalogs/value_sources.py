"""
MotoQuant — every part value says whether it is sourced (Dec 2026)
==================================================================

The December 2026 mod audit (``reports/mod_audit_2026_12.md``) replaced the
hand-written power figures of several classes of parts with published,
twice-read dyno evidence. Every value it could not source was left as it was,
and the audit's rule is to mark such a value as unsourced rather than guess a
new one. This module writes that mark into the data, so the mark travels with
the row instead of living only in the report.

A path a part writes is one of three kinds:

* **product**: the value is what the product is, so it needs no test (a
  sprocket's tooth count, a swingarm extension's length, a wheelie bar or a
  quickshifter being fitted, a nitrous kit's labelled shot, a slipper clutch
  being a slipper clutch). ``PRODUCT_PATHS``.
* **sourced**: the row carries a source mark that covers the path. A class
  gain (``power_source``, ``class_gain.apply_class_gain``) covers power; a
  maker dyno table (``dyno_source``, ``maker_dyno``) covers power and the
  maker's weight change; the weights a maker prints for the stock part and
  its own (``weight_source``, ``printed_weights``) cover the mass change.
  ``SOURCE_MARKS``.
* **estimate**: anything else, written when the part was catalogued, with no
  published evidence found for it. These are listed, sorted, in the row's
  ``specifications["unsourced"]``. ``ESTIMATE_PATHS`` names every such path a
  part writes today.

``tests/test_value_sources.py`` checks that every row's mark matches what it
writes and that every path a part writes is classified here, so a part added
later with a new kind of value fails the test until that value is classified.
"""

from __future__ import annotations

import json

_PARAMS = ("param_overrides", "param_deltas", "param_multipliers")
_HP = "engine.peak_power_hp"
_TQ = "engine.peak_torque_nm"
_MASS = "chassis.dry_mass_kg"

# The value is the product itself: a fitted / not-fitted switch, a tooth
# count, a length, a type, or the shot a nitrous kit is sold as.
PRODUCT_PATHS: frozenset[str] = frozenset(
    {
        "drivetrain.front_sprocket",
        "drivetrain.rear_sprocket",
        "drivetrain.chain_links",
        "drivetrain.quickshifter",
        "drivetrain.air_shifter",
        "drivetrain.clutch_type",
        "clutch.clutch_type",
        "clutch.plate_count",
        "chassis.swingarm_extension_mm",
        "wheelie.wheelie_bar",
        "wheelie.bar_length_mm",
        "engine.expansion_chamber",
        "engine.reed_valve",
        "engine.powervalve",
        "staging.two_step",
        "forced_induction.boost_type",
        "forced_induction.intercooler_type",
        "forced_induction.n2o_hp_per_stage",
        "forced_induction.n2o_stages",
    }
)

# Every other path a part writes today. A value on one of these is an
# estimate unless the row's source mark covers it.
ESTIMATE_PATHS: frozenset[str] = frozenset(
    {
        _HP,
        _TQ,
        _MASS,
        "engine.compression_ratio",
        "engine.redline_rpm",
        "engine.tuned_rpm",
        "chassis.cog_height_mm",
        "aero.cd",
        "aero.frontal_area_m2",
        "drivetrain.chain_efficiency",
        "drivetrain.total_shift_time_ms",
        "clutch.engage_rpm",
        "clutch.mu_static",
        "clutch.slipper_ratio",
        "clutch.spring_preload_n",
        "staging.launch_rpm",
        "forced_induction.target_boost_bar",
        "forced_induction.turbo_spool_time_s",
        "forced_induction.intercooler_effectiveness",
    }
)

# specifications key -> the paths its source covers.
SOURCE_MARKS: dict[str, frozenset[str]] = {
    "power_source": frozenset({_HP, _TQ}),
    "dyno_source": frozenset({_HP, _TQ, _MASS}),
    # the stock and product weights the maker prints (printed_weights.py)
    "weight_source": frozenset({_MASS}),
    # the boost the maker prints for its kit (maker_boost_kits.py)
    "boost_source": frozenset({"forced_induction.target_boost_bar"}),
}

MARK_KEY = "unsourced"


def _loads(v):
    if not v:
        return None
    return json.loads(v) if isinstance(v, str) else v


def written_paths(row: dict) -> set[str]:
    """Every param path the row writes (overrides, deltas and multipliers)."""
    out: set[str] = set()
    for key in _PARAMS:
        out.update((_loads(row.get(key)) or {}).keys())
    return out


def sourced_paths(specs: dict | None) -> set[str]:
    """The paths the row's source marks cover."""
    out: set[str] = set()
    for key, paths in SOURCE_MARKS.items():
        if (specs or {}).get(key):
            out |= paths
    return out


def unsourced_paths(row: dict) -> list[str]:
    """Sorted paths the row writes that are neither product nor sourced."""
    specs = _loads(row.get("specifications")) or {}
    return sorted(written_paths(row) - PRODUCT_PATHS - sourced_paths(specs))


def marked_specs(row: dict) -> dict:
    """The row's specifications with the ``unsourced`` mark brought up to date."""
    specs = dict(_loads(row.get("specifications")) or {})
    paths = unsourced_paths(row)
    if paths:
        specs[MARK_KEY] = paths
    else:
        specs.pop(MARK_KEY, None)
    return specs


def apply_unsourced_marks(conn, *, min_id: int = 0, dry_run: bool = False) -> dict:
    """Write the ``unsourced`` mark on every parts row.

    Only rows with ``id > min_id`` are touched (a seed on a populated catalog
    passes its protected-id ceiling). Idempotent. Returns
    ``{"changed", "unchanged"}`` (part ids).
    """
    cur = conn.execute(
        "SELECT id, specifications, param_overrides, param_deltas, "
        "param_multipliers FROM parts ORDER BY id"
    )
    cols = [c[0] for c in cur.description]
    changed, unchanged = [], []
    for values in cur.fetchall():
        row = dict(zip(cols, values))
        if row["id"] <= min_id:
            continue
        before = _loads(row["specifications"]) or {}
        after = marked_specs(row)
        if after == before:
            unchanged.append(row["id"])
            continue
        changed.append(row["id"])
        if not dry_run:
            conn.execute(
                "UPDATE parts SET specifications=?, updated_at=CURRENT_TIMESTAMP "
                "WHERE id=?",
                (json.dumps(after) if after else None, row["id"]),
            )
    if not dry_run:
        conn.commit()
    return {"changed": changed, "unchanged": unchanged}
