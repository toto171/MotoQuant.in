#!/usr/bin/env python3
"""Automated review of the quarter-mile benchmark rows. No simulation.

A benchmark row is a published time and (usually) a finish-line speed for
one catalog bike. Three things about it can be checked against the rest of
the corpus without running the engine:

* ``et``: the elapsed time against what measured bikes of the same
  power-to-weight ratio run;
* ``trap``: the finish-line speed against the same;
* ``ratio``: the finish-line speed divided by the mean speed of the run
  (402.336 m / ET). A time and a speed that cannot belong to the same run
  show up here whatever the bike is.

The reference for all three is the set of rows measured by an instrument
or a magazine (source weight 0.7 or more). Each quantity is fitted as a
quadratic in ``ln(power / mass with rider)`` over that set, and the spread
is the robust standard deviation of the reference residuals
(1.4826 x median absolute deviation). A row is *flagged* when any of the
three sits more than ``Z_LIMIT`` spreads from the fit (3.5, the usual cut
for the modified z-score, Iglewicz and Hoaglin 1993).

Beyond the power-to-weight range of the reference rows the fit is not
extrapolated. The curve is held at its end value and only the impossible
direction is flagged: a bike weaker than every reference bike cannot be
quicker, trap faster or carry more of its speed to the line than the
weakest of them, and the reverse at the strong end.

What a flag does depends on what the row is:

* an **estimate, an owner's run or an unverified citation** (source labels
  ``derived``, ``estimate``, ``forum_or_timeslip`` and ``unverified``) that
  fails is *held*: the bike is
  left without a benchmark until a measured test replaces the row. Held
  bindings live in ``scripts/benchmark_holds.json`` and
  ``sweep_lib.bind_benchmark_for_record`` skips them;
* a **measured row** that fails is *advisory*: the measurement stands and
  the catalog entry (power, mass) is the thing to check.

A fourth check needs no fit. A row whose time and speed another bike's
row from the same publisher repeats exactly (``duplicate``) cannot be two
tests: two different bikes do not run the same time to the hundredth and
the same speed to the tenth in one magazine's pages, and the rows that did
(the bare "Cycle World 2017/2020" rows at 9.95 s @ 240 km/h for a
GSX-R1000, a Z H2 and a CBR1000RR-R) turned out to be templated, not
printed. Declared platform substitutions repeat a sibling's run on purpose
and are exempt. A duplicate is held or advisory by the same rule as the
other checks.

Only quarter-mile rows are reviewed: the fits are quarter-mile fits. A row
timed over another distance (inSella's standing 400 m,
``sweep_lib.distance_for_source``) is a measured test, which would only be
advisory, so it is left out of the reference set and of the review.

The reviewer uses peak power only, so it is a blunt instrument: it cannot
tell a peaky two-stroke from a flat single. That is why the cut is wide and
why it never overrides a measurement. Measured tests are judged against
each other instead, engine by engine and with the bikes simulated, by
``scripts/outlier_review.py``.

``scripts/check_benchmark_review.py`` is the gate that keeps the holds file
equal to what this module computes.
"""

from __future__ import annotations

import math
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.sweep_lib import binding_key  # noqa: E402

QUARTER_MILE_M = 402.336

#: Modified z-score cut (Iglewicz and Hoaglin, "How to Detect and Handle
#: Outliers", 1993).
Z_LIMIT = 3.5

#: Rows at or above this source weight are measurements and form the
#: reference set (instrumented 1.0, magazine 0.7).
REFERENCE_MIN_WEIGHT = 0.7

#: Source labels (``sweep_lib.source_quality``) that are not measurements
#: of the bike under controlled conditions. A flagged row with one of
#: these labels is held. ``unverified`` is a row whose cited test could not
#: be found or read: a citation nobody can check is not a measurement.
HOLDABLE_LABELS = frozenset({"derived", "estimate", "forum_or_timeslip", "unverified"})

#: Labels that may repeat another bike's figures on purpose: a declared
#: platform substitution times a sibling, and estimates are already held
#: on their own merits. The duplicate check skips them.
DUPLICATE_EXEMPT_LABELS = frozenset({"platform_substitution", "derived", "estimate"})

#: Two finish-line speeds this close (km/h) are the same printed figure.
DUPLICATE_TRAP_KMH = 0.05

#: Below this many reference rows the fit is not trusted and nothing is
#: flagged.
MIN_REFERENCE_ROWS = 30

CHECKS = ("et", "trap", "ratio")

# Which sign of z is impossible beyond each end of the reference range.
# Weaker than every reference bike: quicker (et z < 0), faster at the line
# (trap z > 0) or a higher speed ratio (ratio z > 0) is flagged.
_BELOW_RANGE_SIGN = {"et": -1.0, "trap": +1.0, "ratio": +1.0}
_ABOVE_RANGE_SIGN = {"et": +1.0, "trap": -1.0, "ratio": -1.0}


def speed_ratio(et_s: float, trap_kmh: float) -> float:
    """Finish-line speed over the mean speed of the run."""
    return (trap_kmh / 3.6) / (QUARTER_MILE_M / et_s)


def bound_pairs() -> list[dict]:
    """Every catalog bike with a quarter-mile benchmark, holds ignored.

    One dict per bike: ``key``, ``manufacturer``, ``model``, ``year_from``,
    ``power_hp``, ``mass_kg`` (bike, fluids and rider, as the engine runs
    it), ``et_s``, ``trap_kmh`` (None when the row has none), ``src``,
    ``weight`` and ``label``.
    """
    from motoquant.scraper.importer import spec_to_bike_config
    from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES
    from scripts.sweep_lib import (
        bind_benchmark_for_record,
        build_bench_map,
        distance_for_source,
        source_quality,
    )
    from scripts.validation_sweep import BENCHMARKS

    bench_map = build_bench_map(BENCHMARKS)
    out = []
    for spec in ALL_KNOWN_BIKES:
        hit = bind_benchmark_for_record(
            spec.manufacturer,
            spec.model_name,
            spec.year_from,
            spec.year_to,
            bench_map,
            policy="epoch",
            apply_holds=False,
        )
        if hit is None or not spec.peak_power_hp:
            continue
        et, trap, src = hit
        if distance_for_source(src) != QUARTER_MILE_M:
            continue
        weight, label = source_quality(src)
        cfg = spec_to_bike_config(spec)
        out.append(
            {
                "key": binding_key(spec.manufacturer, spec.model_name, spec.year_from),
                "manufacturer": spec.manufacturer,
                "model": spec.model_name,
                "year_from": spec.year_from,
                "power_hp": float(spec.peak_power_hp),
                "mass_kg": float(cfg.chassis.total_mass_kg),
                "et_s": float(et),
                "trap_kmh": float(trap) if trap else None,
                "src": src,
                "weight": weight,
                "label": label,
            }
        )
    return out


def publisher(src: str) -> str:
    """The outlet a source string names: its leading words, before the first
    digit, bracket, comma or semicolon, in lower case ("Cycle World 3/08
    (road test)" -> "cycle world", "MotoStatz (Dragy, ...)" -> "motostatz")."""
    m = re.match(r"[^\d(,;]+", (src or "").strip())
    return m.group(0).strip().lower() if m else ""


def _same_trap(a, b) -> bool:
    if not a or not b:
        return not a and not b
    return abs(float(a) - float(b)) <= DUPLICATE_TRAP_KMH


def duplicate_rows(rows=None) -> dict:
    """Rows whose time and speed a different bike's row from the same
    publisher repeats.

    ``rows`` are ``(manufacturer, model, year, et, trap, src, ...)`` tuples
    (default: ``BENCHMARKS`` and ``SECOND_TESTS``). Returns
    ``(src, et, trap)`` -> sorted ``"Manufacturer Model year"`` of every
    bike that carries the repeated figures, for each row whose label is not
    in ``DUPLICATE_EXEMPT_LABELS``.
    """
    from scripts.sweep_lib import source_quality

    if rows is None:
        from scripts.validation_sweep import BENCHMARKS, SECOND_TESTS

        rows = list(BENCHMARKS) + list(SECOND_TESTS)
    live = [r for r in rows if source_quality(r[5])[1] not in DUPLICATE_EXEMPT_LABELS]
    out: dict = {}
    for i, a in enumerate(live):
        for b in live[i + 1 :]:
            if (a[0].lower(), a[1].lower()) == (b[0].lower(), b[1].lower()):
                continue
            if a[3] != b[3] or not _same_trap(a[4], b[4]):
                continue
            if publisher(a[5]) != publisher(b[5]):
                continue
            bikes = {f"{a[0]} {a[1]} {a[2]}", f"{b[0]} {b[1]} {b[2]}"}
            for x in (a, b):
                key = (x[5], float(x[3]), float(x[4]) if x[4] else None)
                out.setdefault(key, set()).update(bikes)
    return {k: sorted(v) for k, v in out.items()}


def _row_id(pair: dict) -> tuple:
    return (pair["src"], float(pair["et_s"]), pair.get("trap_kmh") or None)


def _robust_sigma(residuals: np.ndarray) -> float:
    med = float(np.median(residuals))
    return 1.4826 * float(np.median(np.abs(residuals - med)))


def _values(pair: dict) -> dict:
    """The three reviewed quantities of one pair (None where no trap)."""
    trap = pair.get("trap_kmh")
    return {
        "et": math.log(pair["et_s"]),
        "trap": math.log(trap) if trap else None,
        "ratio": speed_ratio(pair["et_s"], trap) if trap else None,
    }


def fit_reference(pairs: list[dict]) -> dict | None:
    """Quadratic fits of the three quantities over the measured rows.

    Returns ``None`` when there are too few reference rows to trust a fit.
    """
    ref = [p for p in pairs if p["weight"] >= REFERENCE_MIN_WEIGHT]
    if len(ref) < MIN_REFERENCE_ROWS:
        return None
    x = np.array([math.log(p["power_hp"] / p["mass_kg"]) for p in ref])
    vals = [_values(p) for p in ref]
    model = {
        "n_reference": len(ref),
        "x_min": float(x.min()),
        "x_max": float(x.max()),
        "checks": {},
    }
    for name in CHECKS:
        mask = np.array([v[name] is not None for v in vals])
        if mask.sum() < MIN_REFERENCE_ROWS:
            return None
        y = np.array([v[name] for v, m in zip(vals, mask) if m])
        design = np.vander(x[mask], 3)
        coef = np.linalg.lstsq(design, y, rcond=None)[0]
        sigma = _robust_sigma(y - design @ coef)
        if not sigma > 0.0:
            return None
        model["checks"][name] = {
            "coef": [float(c) for c in coef],
            "sigma": sigma,
            "n": int(mask.sum()),
        }
    return model


def review_pair(pair: dict, model: dict) -> dict:
    """Score one pair against the reference fits.

    Returns ``z`` (per check, None without a trap), ``failed`` (the checks
    beyond ``Z_LIMIT`` in a direction that counts), ``in_range`` and
    ``status``: ``ok``, ``held`` or ``advisory``.
    """
    x = math.log(pair["power_hp"] / pair["mass_kg"])
    x_eval = min(max(x, model["x_min"]), model["x_max"])
    below, above = x < model["x_min"], x > model["x_max"]
    vals = _values(pair)
    z, failed = {}, []
    for name in CHECKS:
        if vals[name] is None:
            z[name] = None
            continue
        chk = model["checks"][name]
        a, b, c = chk["coef"]
        pred = a * x_eval * x_eval + b * x_eval + c
        zi = (vals[name] - pred) / chk["sigma"]
        z[name] = zi
        if below:
            bad = zi * _BELOW_RANGE_SIGN[name] > Z_LIMIT
        elif above:
            bad = zi * _ABOVE_RANGE_SIGN[name] > Z_LIMIT
        else:
            bad = abs(zi) > Z_LIMIT
        if bad:
            failed.append(name)
    if not failed:
        status = "ok"
    elif pair["label"] in HOLDABLE_LABELS:
        status = "held"
    else:
        status = "advisory"
    return {
        "z": z,
        "failed": failed,
        "in_range": not (below or above),
        "status": status,
    }


_WORDS = {
    "et": ("the time is slower", "the time is quicker"),
    "trap": ("the finish-line speed is higher", "the finish-line speed is lower"),
    "ratio": (
        "the finish-line speed is too high for the time",
        "the finish-line speed is too low for the time",
    ),
}


def reason(pair: dict, result: dict) -> str:
    """One plain sentence saying which checks failed and by how much."""
    parts = []
    for name in result["failed"]:
        if name == "duplicate":
            parts.append(
                "the same time and speed appear for different bikes in the "
                "same source (" + "; ".join(result["duplicate_of"]) + ")"
            )
            continue
        zi = result["z"][name]
        hi, lo = _WORDS[name]
        text = hi if zi > 0 else lo
        if name != "ratio":
            text += " than measured bikes of this power-to-weight ratio show"
        parts.append(f"{text} ({zi:+.1f} spreads)")
    trap = f" at {pair['trap_kmh']:.0f} km/h" if pair.get("trap_kmh") else ""
    return f"{pair['et_s']:.2f} s{trap}: " + "; ".join(parts)


def review(pairs: list[dict] | None = None, rows=None) -> dict:
    """Review every bound pair.

    ``rows`` are the benchmark rows the duplicate check scans (default:
    ``BENCHMARKS`` and ``SECOND_TESTS``; see ``duplicate_rows``).

    Returns ``model`` (None when the corpus is too small to review),
    ``results`` (``key`` -> pair fields plus the review fields and a
    ``reason`` for flagged rows), and the two flagged maps ``held`` and
    ``advisory`` (``key`` -> reason).
    """
    if pairs is None:
        pairs = bound_pairs()
    model = fit_reference(pairs)
    results, held, advisory = {}, {}, {}
    if model is None:
        return {"model": None, "results": results, "held": held, "advisory": advisory}
    dups = duplicate_rows(rows)
    for pair in pairs:
        res = review_pair(pair, model)
        others = dups.get(_row_id(pair))
        if others and pair["label"] not in DUPLICATE_EXEMPT_LABELS:
            res["failed"].append("duplicate")
            res["duplicate_of"] = others
            res["status"] = "held" if pair["label"] in HOLDABLE_LABELS else "advisory"
        entry = {**pair, **res}
        if res["status"] != "ok":
            entry["reason"] = reason(pair, res)
            (held if res["status"] == "held" else advisory)[pair["key"]] = entry[
                "reason"
            ]
        results[pair["key"]] = entry
    return {"model": model, "results": results, "held": held, "advisory": advisory}
