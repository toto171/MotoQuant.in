"""
MotoQuant — one measured power factor for a whole class of parts (Dec 2026)
===========================================================================

Some parts are sold for many bikes but measured only as a class: back-to-back
dyno tests that change one ECU map device, or one air filter element, on one
bike each. The catalog wrote those parts with hand-picked figures, often a
fixed horsepower that is a few per cent on a superbike and tens of per cent on
a small single. A class here carries the median of its isolated tests as a
whole-curve factor on ``engine.peak_power_hp`` (and the same factor on the
display-only ``engine.peak_torque_nm``); ``bridge.apply_part_to_config``
scales the bike's torque curve by it.

The classes and their evidence live in their own modules
(``map_devices.py``, ``drop_in_filters.py``); this module holds what they
share: the median over bikes, the rewrite of a row's three param dicts, and
the idempotent pass over the parts table that the seed and the data patches
run.
"""

from __future__ import annotations

import json
import statistics
from collections import defaultdict
from collections.abc import Callable, Iterable

_HP = "engine.peak_power_hp"
_TQ = "engine.peak_torque_nm"
_PARAMS = ("param_overrides", "param_deltas", "param_multipliers")


def median_by_bike(tests: Iterable[tuple[str, str, float, float]]) -> float:
    """Median over bikes of ``after / before`` peak power.

    ``tests`` holds ``(label, bike, before, after)``. Tests of the same bike
    (two filters in one session) count once, as the mean of their ratios, so
    one dyno day cannot outvote other bikes. Rounded to three places.
    """
    by_bike: dict[str, list[float]] = defaultdict(list)
    for _label, bike, before, after in tests:
        by_bike[bike].append(after / before)
    return round(statistics.median(statistics.fmean(r) for r in by_bike.values()), 3)


def _loads(v):
    if not v:
        return None
    return json.loads(v) if isinstance(v, str) else v


def sourced_params(
    params: dict[str, dict | None], gain: float
) -> dict[str, dict | None]:
    """The three param dicts of a class member (None for an empty one).

    Any hp / torque delta, multiplier or override goes; power and the
    display-only torque factor become ``gain``. Every other path (a rev
    limit, launch control, a mass change) is kept.
    """
    out: dict[str, dict | None] = {}
    for key in _PARAMS:
        d = dict(params.get(key) or {})
        d.pop(_HP, None)
        d.pop(_TQ, None)
        if key == "param_multipliers":
            d[_HP] = gain
            d[_TQ] = gain
        out[key] = d or None
    return out


def apply_class_gain(
    conn,
    *,
    is_member: Callable[[dict], bool],
    gain: float,
    power_source: str,
    extra_specs: dict | None = None,
    min_id: int = 0,
    dry_run: bool = False,
) -> dict:
    """Write ``gain`` to every parts row ``is_member`` accepts.

    ``extra_specs`` are merged into the row's specifications with the power
    source. ``is_member`` gets the row as a dict with ``category_name``. Only rows
    with ``id > min_id`` are touched (a seed on a populated catalog passes its
    protected-id ceiling). Idempotent. Returns ``{"changed", "unchanged"}``
    (part ids).
    """
    cur = conn.execute(
        "SELECT p.*, pc.name AS category_name FROM parts p "
        "JOIN parts_categories pc ON pc.id = p.category_id ORDER BY p.id"
    )
    cols = [c[0] for c in cur.description]
    changed, unchanged = [], []
    for values in cur.fetchall():
        row = dict(zip(cols, values))
        if row["id"] <= min_id or not is_member(row):
            continue
        before = {k: _loads(row[k]) for k in _PARAMS}
        after = sourced_params(before, gain)
        specs_before = _loads(row["specifications"]) or {}
        specs_after = {
            **specs_before,
            "power_source": power_source,
            **(extra_specs or {}),
        }
        if after == before and specs_after == specs_before:
            unchanged.append(row["id"])
            continue
        changed.append(row["id"])
        if not dry_run:
            conn.execute(
                "UPDATE parts SET specifications=?, param_overrides=?, "
                "param_deltas=?, param_multipliers=?, "
                "updated_at=CURRENT_TIMESTAMP WHERE id=?",
                (
                    json.dumps(specs_after),
                    *(json.dumps(after[k]) if after[k] else None for k in _PARAMS),
                    row["id"],
                ),
            )
    if not dry_run:
        conn.commit()
    return {"changed": changed, "unchanged": unchanged}
