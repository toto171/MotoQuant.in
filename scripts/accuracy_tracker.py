#!/usr/bin/env python3
"""accuracy_tracker.py -- track simulated-vs-published accuracy over time.

The headline accuracy number (the weighted mean |sim ET - published ET| of
``scripts/phys_weighted_sweep.py``, epoch rules) used to be measured by hand
for the pull requests that meant to move it. A data or physics change that
moved it by accident went unnoticed. This script makes the number a gate:

* ``reports/accuracy/baseline.json`` holds the current accuracy, overall and
  per class. It is committed, so every commit carries the accuracy it ships.
* ``reports/accuracy/history.jsonl`` gains one line each time the baseline is
  updated, so the trend is in the repository (``git log -p`` on the file
  shows which commit moved what).
* ``check`` re-measures and FAILS when accuracy got worse than the baseline
  beyond the tolerances below, or when it changed in any way and the
  baseline was not updated (so the history cannot silently skip a change).
* ``update`` re-measures, refuses to record a regression unless one is
  explicitly accepted with a reason, writes the baseline and appends history.

The measurement is exactly the published sweep: every catalog bike in
``ALL_KNOWN_BIKES`` simulated by ``phys_weighted_sweep.sweep_bike`` (1-ft
rollout and first-motion runs), bound and weighted by
``phys_weighted_sweep.scored_deltas`` (epoch binding, source weights
instrumented 1.0 / magazine 0.7 / aggregator 0.5 / forum 0.3 / derived 0.1),
grouped by ``sweep_with_clusters.cluster_for``. A row whose source states its
test conditions (``scripts/benchmark_conditions.json``) is scored on the run
made under them, with the test bike's measured weight and power where the
tester printed them; ``generic_day`` in the baseline holds the same rows
scored on the generic day with the catalog's bike, so the cost of ignoring
stated conditions stays visible. It reads the specs, not
``motoquant.db``. With the Rust core built (``make native``) a full
measurement takes ~10 s; the Python reference gives identical numbers in
~5 min.

Usage::

    python scripts/accuracy_tracker.py check   [--out JSON] [--summary-md MD] [--require-native]
    python scripts/accuracy_tracker.py update  --note "what changed" [--allow-regression "why"]
    python scripts/accuracy_tracker.py history [--class CLUSTER]

``make accuracy`` runs ``check``; ``make accuracy-update NOTE="..."`` runs
``update``.

Each class is aimed at its own noise floor, not a flat 0.1 s (owner
decision 2026-12-10): the error a perfect simulator would still score
against the same published rows, because one magazine pass carries noise of
its own (``noise_floor``; reports/noise_floor_2026_12.md). The floor is
reported beside each class, not gated. A second floor (``floor_term_s``)
adds the offsets between source-periods that the bikes tested by more than
one of them show and that hold up with each bike left out in turn
(``source_period_term``; reports/noise_floor_2026_12.md, section 11).
"""

from __future__ import annotations

import argparse
import json
import logging
import math
import statistics
import subprocess
import sys
import warnings
from datetime import datetime, timezone
from pathlib import Path

_REPO_ROOT = Path(__file__).resolve().parent.parent
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

logging.getLogger("motoquant").setLevel(logging.ERROR)
warnings.filterwarnings("ignore")

BASELINE_PATH = _REPO_ROOT / "reports" / "accuracy" / "baseline.json"
HISTORY_PATH = _REPO_ROOT / "reports" / "accuracy" / "history.jsonl"

#: Bump when the measurement itself changes (binding rules, source weights,
#: timing convention, statistics). A version change makes ``check`` ask for
#: an update instead of comparing numbers that do not mean the same thing.
#: 2 (2026-12): rows whose source states its test conditions are simulated
#: under them, and a strip-timed row's trap is the sim's last-66-ft average.
#: 3 (2026-12): a row whose tester weighed and dyno-tested its bike is
#: simulated at that weight and rear-wheel power (the 52 Sport Rider rows).
#: 4 (2026-12-09): a bike with several separately timed measured tests is
#: scored against their weighted mean (owner decision), each test under its
#: own convention and conditions; Motorcyclist's tests are second tests.
#: (2026-12-15, still 4: a row timed over a standing 400 m is scored on the
#: sim's 400 m split. No existing row's measurement changed, so the numbers
#: stay comparable and the new rows' effect shows as a change.)
#: 5 (2026-12-16): an estimate or owner run whose benchmark-review score
#: sits within the reference fit's own uncertainty of the cut scores at the
#: share of its source weight the review gives it
#: (``sweep_lib.review_weights``) instead of in full or not at all.
#: 6 (2026-12-22, codebase audit G4/G9): a bike with several tests counts at
#: the weight of its best-sourced test (it took the first bound row's), and
#: ``generic_day`` scores the same tests as the headline.
#: 7 (2026-12-22, codebase audit G5): a published test that several catalog
#: bikes are scored on counts once, its weight split between them
#: (``phys_weighted_sweep.share_tests``); eight tests, 17 bikes.
METRIC_VERSION = 7
METRIC = (
    "weighted mean |sim ET - published ET| (s) over every catalog bike bound "
    "to a published standing quarter-mile (or standing 400 m, scored at 400 m), "
    "epoch binding and source weights "
    "(scripts/phys_weighted_sweep.py), each row timed under its own convention "
    "and simulated under the test conditions its source states, with the "
    "test bike's own measured weight and power where the tester printed them "
    "(scripts/benchmark_conditions.json; the generic day and the catalog's "
    "bike otherwise); a bike with several separately timed measured tests is "
    "scored against their source-weighted mean (phys_weighted_sweep.tests_for); "
    "a test that several catalog bikes are scored on counts once, its weight "
    "split between them (phys_weighted_sweep.share_tests); "
    "an estimate or owner run near the benchmark review's cut counts at the "
    "share of its source weight the review gives it (sweep_lib.review_weights)"
)

# ── Regression tolerances ──────────────────────────────────────────────────
#: Overall weighted mean |ET error| may not grow by more than this (s).
OVERALL_TOL_S = 0.001
#: A class's weighted mean |ET error| may not grow by more than this (s).
#: Classes are thin (2-76 rows), so the band is wider than the overall one.
CLASS_TOL_S = 0.010
#: Overall weighted mean |trap speed error| may not grow by more than this.
TRAP_TOL_KMH = 0.10
#: Two measured values closer than this are the same number (the stored
#: figures are rounded to 4 decimals).
SAME_EPS = 5e-5


# ── Noise floor ────────────────────────────────────────────────────────────
#: A test counts as measured from this source weight up (instrumented 1.0,
#: magazine 0.7): the rows whose session noise the floor can estimate.
MEASURED_WEIGHT = 0.7
#: A class has a floor only when measured rows carry at least this share of
#: its weight and number at least ``FLOOR_MIN_MEASURED``; below that its
#: error is mostly the noise of rows nobody has measured, and the lever is
#: better rows, not the model.
FLOOR_MIN_SHARE = 0.75
FLOOR_MIN_MEASURED = 4
#: E|x| of a zero-mean normal is this times its standard deviation.
_MEAN_ABS_PER_SD = math.sqrt(2.0 / math.pi)


def pass_noise(scored):
    """``(sd_s, n_pairs)``: the session noise of one measured pass, from the
    bikes scored against several measured tests. The simulator's own error
    is the same in every test of one bike, so the spread between a bike's
    test errors is the tests' noise: for two passes with noise sd ``s``,
    ``E[(d_i - d_j)^2] = 2 s^2``. Differences in the stated conditions the
    sim models imperfectly also land in it, so it is an upper bound.
    ``(None, 0)`` when no bike has two measured tests."""
    sq = []
    for s in scored:
        tests = [t for t in s.get("tests", []) if t["weight"] >= MEASURED_WEIGHT]
        for i in range(len(tests)):
            for j in range(i + 1, len(tests)):
                sq.append((tests[i]["delta_s"] - tests[j]["delta_s"]) ** 2)
    if not sq:
        return None, 0
    return math.sqrt(sum(sq) / len(sq) / 2.0), len(sq)


def bike_floor(s, sd):
    """Expected |error| of a perfect simulator against this bike's score:
    the weighted mean of its tests' noise (sd ``sd`` each), or ``None`` for
    a bike scored against a row that is not measured."""
    tests = s.get("tests") or [s]
    if any(t["weight"] < MEASURED_WEIGHT for t in tests):
        return None
    W = sum(t["weight"] for t in tests)
    return _MEAN_ABS_PER_SD * sd * math.sqrt(sum(t["weight"] ** 2 for t in tests)) / W


def class_floor(rows, sd):
    """The noise-floor fields of one class: ``floor_s`` (None when the class
    has too few measured rows to judge), ``gap_s`` (the measured rows' error
    above the floor), ``measured_n``, ``measured_share`` and
    ``measured_w_mean_abs`` (the error over the measured rows alone)."""
    W = sum(r["weight"] for r in rows) or 1e-9
    meas = [(r, bike_floor(r, sd)) for r in rows] if sd is not None else []
    meas = [(r, f) for r, f in meas if f is not None]
    Wm = sum(r["weight"] for r, _ in meas)
    share = Wm / W
    out = {
        "measured_n": len(meas),
        "measured_share": round(share, 3),
        "measured_w_mean_abs": (
            round(sum(abs(r["delta_s"]) * r["weight"] for r, _ in meas) / Wm, 4)
            if meas
            else None
        ),
        "floor_s": None,
        "gap_s": None,
    }
    if len(meas) >= FLOOR_MIN_MEASURED and share >= FLOOR_MIN_SHARE:
        floor = sum(f * r["weight"] for r, f in meas) / Wm
        out["floor_s"] = round(floor, 4)
        out["gap_s"] = round(out["measured_w_mean_abs"] - floor, 4)
    return out


# ── The floor with a source-period term (coordinator request 2026-12-15) ───
#: A publisher's eras, by the first test year of each later era. Sport Rider
#: moved from its 2,000 ft strip to Fontana and Buttonwillow in 2011
#: (scripts/benchmark_conditions.json); its 2015-16 sessions and Cycle
#: World's from 2017 read slow on the same bikes
#: (reports/quick_classes_split_2026_12.md, section 6).
SOURCE_ERAS = {"Sport Rider": (2011, 2015), "Cycle World": (2017,)}
#: A source-period can have a term of its own only when this many bikes have
#: a measured test in it and one in another period.
TERM_MIN_SHARED = 4


def test_year(src):
    """The year a benchmark row's source label dates its test to ("Sport
    Rider 6/04", "Cycle World May 1994", "MotoStatz 2025"), or ``None``."""
    import re

    s = src or ""
    m = re.search(r"\b(\d{1,2})/(\d{2})\b", s)
    if m:
        y = int(m.group(2))
        return y + 2000 if y < 50 else y + 1900
    m = re.search(r"\b(19[5-9]\d|20[0-4]\d)\b", s)
    return int(m.group(1)) if m else None


def source_period(test):
    """The publisher family of a test (``sweep_lib.source_family``) and, for
    a family with eras (``SOURCE_ERAS``), the era its test year falls in."""
    from scripts.sweep_lib import source_family

    fam = source_family(test.get("src"))
    bounds = SOURCE_ERAS.get(fam)
    if not bounds:
        return fam
    y = test_year(test.get("src"))
    if y is None:
        return f"{fam} (undated)"
    if y < bounds[0]:
        return f"{fam} to {bounds[0] - 1}"
    for lo, hi in zip(bounds, bounds[1:]):
        if lo <= y < hi:
            return f"{fam} {lo}-{str(hi - 1)[2:]}"
    return f"{fam} {bounds[-1]}+"


def _multi_period_bikes(scored):
    """``[(index, [(period, delta_s), ...])]`` for each bike scored against
    two or more measured tests."""
    out = []
    for i, s in enumerate(scored):
        tests = [
            (source_period(t), t["delta_s"])
            for t in s.get("tests", [])
            if t["weight"] >= MEASURED_WEIGHT
        ]
        if len(tests) >= 2:
            out.append((i, tests))
    return out


def _shared_bikes(bikes, free, skip=None):
    """Per group (each period in ``free``, ``None`` for the pooled rest), the
    bikes with a measured test in it and one in another group."""
    count = {}
    for i, tests in bikes:
        if i == skip:
            continue
        groups = {p if p in free else None for p, _ in tests}
        if len(groups) >= 2:
            for g in groups:
                count[g] = count.get(g, 0) + 1
    return count


def _period_offsets(bikes, free, skip=None):
    """Least-squares offsets of the periods in ``free`` against the pooled
    rest (offset 0), from the differences between one bike's tests only:
    each bike's own mean error, the simulator's error on it, is removed
    first, so no offset comes from how the simulator scores a source's
    bikes. ``skip`` leaves one bike out; a period none of the remaining
    bikes shares gets 0."""
    import numpy as np

    free = sorted(free)
    if not free:
        return {}
    col = {p: k for k, p in enumerate(free)}
    X, y = [], []
    for i, tests in bikes:
        if i == skip:
            continue
        rows = []
        for p, _ in tests:
            x = [0.0] * len(free)
            if p in col:
                x[col[p]] = 1.0
            rows.append(x)
        xm = [sum(c) / len(rows) for c in zip(*rows)]
        dm = sum(d for _, d in tests) / len(tests)
        for x, (_, d) in zip(rows, tests):
            X.append([a - b for a, b in zip(x, xm)])
            y.append(d - dm)
    if not X:
        return dict.fromkeys(free, 0.0)
    b, *_ = np.linalg.lstsq(np.array(X), np.array(y), rcond=None)
    return {p: float(b[col[p]]) for p in free}


def _held_out_pairs(bikes, free, only=None):
    """``(raw, adjusted)`` differences between each pair of one bike's
    tests, the adjusted one net of offsets fitted without that bike; with
    ``only``, just the pairs that cross into that period."""
    raw, adj = [], []
    for i, tests in bikes:
        off = _period_offsets(bikes, free, skip=i)
        for a in range(len(tests)):
            for b in range(a + 1, len(tests)):
                (pa, da), (pb, db) = tests[a], tests[b]
                if only is not None and (pa == pb or only not in (pa, pb)):
                    continue
                raw.append(da - db)
                adj.append(da - db - (off.get(pa, 0.0) - off.get(pb, 0.0)))
    return raw, adj


def _pair_sd(diffs):
    return math.sqrt(sum(d * d for d in diffs) / len(diffs) / 2.0) if diffs else None


def source_period_term(scored):
    """The between-source part of the floor: an offset for each source-period
    (``source_period``) whose tests sit apart from the other periods' tests
    of the same bikes. A period is a candidate when ``TERM_MIN_SHARED``
    bikes share it with another period; fitted alone against the pooled
    rest, it keeps its term only if that lowers the disagreement of its
    cross-period pairs with each bike left out of the fit in turn. The kept
    terms are then fitted together, and the pass noise is measured again on
    every pair net of offsets fitted without that pair's bike.

    Only the offsets' differences mean anything (they are read against the
    pooled rest, and their level is arbitrary when nothing is pooled); the
    class floor takes each class at its own level.

    Returns ``(summary, offsets_of)``: ``summary`` for the baseline, and
    ``offsets_of(i)``, the offsets that scored bike ``i``'s floor uses (fitted
    without it when it is one of the bikes the fit comes from)."""
    bikes = _multi_period_bikes(scored)
    periods = sorted({p for _, tests in bikes for p, _ in tests})
    cand = {}
    for p in periods:
        shared = _shared_bikes(bikes, {p}).get(p, 0)
        if shared < TERM_MIN_SHARED:
            continue
        raw, adj = _held_out_pairs(bikes, {p}, only=p)
        cand[p] = {
            "shared_bikes": shared,
            "offset_alone_s": round(_period_offsets(bikes, {p})[p], 4),
            "cross_pairs": len(raw),
            "held_out_without_s": round(_pair_sd(raw), 4),
            "held_out_with_s": round(_pair_sd(adj), 4),
        }
        cand[p]["kept"] = cand[p]["held_out_with_s"] < cand[p]["held_out_without_s"]
    kept = {p for p, c in cand.items() if c["kept"]}
    offsets = _period_offsets(bikes, kept)
    raw, adj = _held_out_pairs(bikes, kept)
    own = {i: _period_offsets(bikes, kept, skip=i) for i, _ in bikes}
    summary = {
        "min_shared_bikes": TERM_MIN_SHARED,
        "eras": {f: list(b) for f, b in SOURCE_ERAS.items()},
        "candidates": cand,
        "offsets_s": {p: round(o, 4) for p, o in sorted(offsets.items())},
        "pass_noise_sd_s": None if not adj else round(_pair_sd(adj), 4),
        "n_pairs": len(adj),
    }
    return summary, lambda i: own.get(i, offsets)


def _mean_abs_normal(mu, sd):
    """E|x| for x ~ N(mu, sd^2)."""
    if sd <= 0:
        return abs(mu)
    z = mu / sd
    return sd * _MEAN_ABS_PER_SD * math.exp(-z * z / 2) + mu * math.erf(
        z / math.sqrt(2)
    )


def class_floor_with_term(rows, sd, offsets):
    """``floor_term_s`` and ``gap_term_s`` of one class: its floor when each
    measured test also carries its source-period's offset (``offsets[i]``
    for the bike at ``rows[i]``, as ``source_period_term`` gives them). Offsets only say how sources sit apart, so
    the class is taken at the one level that gives it the lowest floor, the
    best any simulator could do on its rows; a class of one source-period
    keeps the plain floor at that period's noise. Same rule for which classes
    have a floor as ``class_floor``."""
    W = sum(r["weight"] for r in rows) or 1e-9
    items = []
    for r, off in zip(rows, offsets):
        tests = r.get("tests") or [r]
        if sd is None or any(t["weight"] < MEASURED_WEIGHT for t in tests):
            continue
        Wt = sum(t["weight"] for t in tests)
        items.append(
            (
                r,
                [(t["weight"], off.get(source_period(t), 0.0)) for t in tests],
                Wt,
                sd * math.sqrt(sum(t["weight"] ** 2 for t in tests)) / Wt,
            )
        )
    Wm = sum(r["weight"] for r, *_ in items)
    out = {"floor_term_s": None, "gap_term_s": None}
    if len(items) < FLOOR_MIN_MEASURED or Wm / W < FLOOR_MIN_SHARE:
        return out

    def floor(level):
        return (
            sum(
                r["weight"]
                * _mean_abs_normal(sum(w * (o - level) for w, o in ts) / Wt, s)
                for r, ts, Wt, s in items
            )
            / Wm
        )

    # the floor is convex in the level: ternary search between the offsets
    lo = min(o for _, ts, *_ in items for _, o in ts) - 0.01
    hi = max(o for _, ts, *_ in items for _, o in ts) + 0.01
    for _ in range(100):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        if floor(a) <= floor(b):
            hi = b
        else:
            lo = a
    f = floor((lo + hi) / 2)
    err = sum(abs(r["delta_s"]) * r["weight"] for r, *_ in items) / Wm
    out["floor_term_s"] = round(f, 4)
    out["gap_term_s"] = round(err - f, 4)
    return out


# ── Measurement ────────────────────────────────────────────────────────────
def _round(x, nd=4):
    return None if x is None else round(float(x), nd)


def _wstats(items):
    """Weighted |error| / bias over ``(delta, weight)`` pairs.

    Sums use ``math.fsum``: Python 3.12 made ``sum()`` of floats compensated,
    so a plain ``sum`` gives different last bits on 3.11 (CI, production)
    and 3.12+, and a weight sum of 11.495 rounded to 11.5 on one and 11.49
    on the other. ``fsum`` is exact and the same on every interpreter."""
    if not items:
        return {"n": 0, "w_sum": 0.0, "w_mean_abs": None, "w_bias": None}
    W = math.fsum(w for _, w in items) or 1e-9
    return {
        "n": len(items),
        "w_sum": round(W, 2),
        "w_mean_abs": round(math.fsum(abs(d) * w for d, w in items) / W, 4),
        "w_bias": round(math.fsum(d * w for d, w in items) / W, 4),
    }


def source_breakdown(scored):
    """The headline's tests by publisher family (``sweep_lib.source_family``):
    per family, its tests' weighted |error| and bias (``n_tests``,
    ``w_sum``, ``w_mean_abs``, ``w_bias``, each test at its own source
    weight, split between the bikes scored on it), and ``without``: the
    headline with that family's tests taken out (a bike keeps its other
    tests, averaged and weighted the way ``scored_deltas`` does; a bike
    with no other test drops out). Reported, not gated: it shows how much
    of a change in the headline is one source's."""
    from scripts.phys_weighted_sweep import bike_weight
    from scripts.sweep_lib import source_family

    def tests(s):
        return s.get("tests") or [s]

    fams: dict = {}
    for s in scored:
        for t in tests(s):
            fams.setdefault(source_family(t.get("src")), []).append(
                (t["delta_s"], t["weight"] * t.get("share", 1.0))
            )
    out = {}
    for fam in sorted(fams):
        st = _wstats(fams[fam])
        rest = []
        for s in scored:
            keep = [t for t in tests(s) if source_family(t.get("src")) != fam]
            if not keep:
                continue
            W = sum(t["weight"] for t in keep) or 1e-9
            rest.append(
                (sum(t["delta_s"] * t["weight"] for t in keep) / W, bike_weight(keep))
            )
        out[fam] = {"n_tests": st.pop("n"), **st, "without": _wstats(rest)}
    return out


# ── Engine platforms ───────────────────────────────────────────────────────
#: A source's own offset is taken out of its tests only when it has at least
#: this many measured tests; a smaller family's mean is mostly its bikes.
PLATFORM_OFFSET_MIN_TESTS = 20
#: A platform is ranked once it has this many independent measured tests.
PLATFORM_MIN_TESTS = 2
#: History keeps the platforms that stand out by at least this many
#: standard errors, at most ``PLATFORM_HISTORY_TOP`` of them.
PLATFORM_FLAG_Z = 2.0
PLATFORM_HISTORY_TOP = 8


def offset_group(test):
    """The group whose shared offset is taken out of a test before it is
    pooled by engine: its publisher family (``sweep_lib.source_family``),
    with Sport Rider's 2,000 ft era (to 2010, conditions ``sport-rider-hpcc``)
    apart from its later tests."""
    from scripts.sweep_lib import source_family

    fam = source_family(test.get("src"))
    if fam == "Sport Rider" and "hpcc" in (test.get("conditions") or ""):
        return "Sport Rider (2,000 ft era)"
    return fam


def platform_breakdown(scored, platforms, noise_sd=None):
    """Measured tests pooled by engine platform, net of source offsets.

    ``platforms`` maps ``(manufacturer, model, year_from)`` of a scored bike
    to its engine platform (``outlier_review.engine_signature``: maker, bore
    and stroke to the millimetre, cylinders, stroke type). An error that
    every bike of one engine shares, across tests and sources, points at
    the catalog's engine data (rated power, curve, rev limit, gearing); an
    error on one bike only is its chassis data or its test.

    Each measured test (source weight ``MEASURED_WEIGHT`` or more) loses the
    mean error of its ``offset_group`` when that group has
    ``PLATFORM_OFFSET_MIN_TESTS`` tests or more (Sport Rider's 2,000 ft
    era reads slow, inSella quick). A row scored on two bikes of one
    platform counts once, at its mean. A platform with
    ``PLATFORM_MIN_TESTS`` independent tests is listed with its weighted
    bias, ``z`` (bias over its standard error, the spread of its tests
    floored at one pass's noise ``noise_sd``), its mean trap error in %
    where tests printed a trap, and each bike's mean. Sorted by ``|z|``.
    Reported, not gated."""
    tests = []
    for s in scored:
        plat = platforms.get(
            (s.get("manufacturer"), s.get("model"), s.get("year_from"))
        )
        if plat is None:
            continue
        bike = f"{s.get('manufacturer')} {s.get('model')} ({s.get('year_from')})"
        for t in s.get("tests") or [s]:
            if t.get("weight", 0) < MEASURED_WEIGHT:
                continue
            tests.append((plat, bike, t))
    groups: dict = {}
    for _p, _b, t in tests:
        groups.setdefault(offset_group(t), []).append((t["delta_s"], t["weight"]))
    offsets = {}
    for g, items in sorted(groups.items()):
        if len(items) >= PLATFORM_OFFSET_MIN_TESTS:
            W = sum(w for _d, w in items) or 1e-9
            offsets[g] = round(sum(d * w for d, w in items) / W, 4)
    rows: dict = {}
    for plat, bike, t in tests:
        net = t["delta_s"] - offsets.get(offset_group(t), 0.0)
        rid = (t.get("src"), round(float(t.get("tgt_et") or 0.0), 2))
        r = rows.setdefault(plat, {}).setdefault(
            rid, {"net": [], "weight": t["weight"], "trap": [], "bikes": set()}
        )
        r["net"].append(net)
        r["bikes"].add(bike)
        tgt = t.get("tgt_trap_kmh")
        if t.get("delta_trap_kmh") is not None and tgt:
            r["trap"].append(100.0 * t["delta_trap_kmh"] / tgt)
    floor = noise_sd or 0.0
    out = []
    for plat, rs in rows.items():
        if len(rs) < PLATFORM_MIN_TESTS:
            continue
        nets = [(statistics.fmean(r["net"]), r["weight"]) for r in rs.values()]
        W = sum(w for _d, w in nets)
        bias = sum(d * w for d, w in nets) / W
        sd = max(statistics.pstdev([d for d, _w in nets]), floor)
        se = sd / math.sqrt(len(nets)) if sd > 0 else None
        traps = [statistics.fmean(r["trap"]) for r in rs.values() if r["trap"]]
        per_bike: dict = {}
        for r in rs.values():
            for b in r["bikes"]:
                per_bike.setdefault(b, []).append(statistics.fmean(r["net"]))
        bikes = {b: round(statistics.fmean(v), 3) for b, v in sorted(per_bike.items())}
        out.append(
            {
                "platform": plat,
                "n_bikes": len(bikes),
                "n_tests": len(nets),
                "w_bias": round(bias, 4),
                "z": None if se is None else round(bias / se, 2),
                "trap_pct": round(statistics.fmean(traps), 2) if traps else None,
                "bikes_same_sign": sum(
                    1 for v in bikes.values() if (v > 0) == (bias > 0)
                ),
                "bikes": bikes,
            }
        )
    out.sort(key=lambda p: (-abs(p["z"] or 0.0), p["platform"]))
    return {"offsets_s": offsets, "platforms": out}


def platform_table_md(cur, top=10):
    """Markdown table: the platforms that stand out (``|z|`` at least
    ``PLATFORM_FLAG_Z``), most first."""
    plat = (cur.get("by_platform") or {}).get("platforms") or []
    flagged = [p for p in plat if abs(p["z"] or 0.0) >= PLATFORM_FLAG_Z][:top]
    if not flagged:
        return ""
    lines = [
        "| Engine platform | Bikes (same sign) | Tests | Bias net of sources (s) "
        "| z | Trap (%) |",
        "|---|---|---|---|---|---|",
    ]
    for p in flagged:
        trap = "—" if p["trap_pct"] is None else f"{p['trap_pct']:+.1f}"
        lines.append(
            f"| {p['platform']} | {p['n_bikes']} ({p['bikes_same_sign']}) | "
            f"{p['n_tests']} | {p['w_bias']:+.3f} | {p['z']:+.1f} | {trap} |"
        )
    return "\n".join(lines)


def summarize(
    scored, n_swept, n_failed, references, engine, scored_generic=None, platforms=None
):
    """Turn ``phys_weighted_sweep.scored_deltas`` rows into the tracked
    summary (pure function; the unit tests drive it with synthetic rows).
    ``scored_generic`` is the same sweep scored on the generic day; when
    given, its overall figures are kept under ``generic_day`` for
    comparison (they are reported, not gated)."""
    from scripts.gen_accuracy_viz_data import CLUSTER_LABELS

    by_cluster: dict = {}
    for s in scored:
        by_cluster.setdefault(s["cluster"], []).append(s)

    def block(rows):
        st = _wstats([(r["delta_s"], r["weight"]) for r in rows])
        trap = [
            (r["delta_trap_kmh"], r["weight"])
            for r in rows
            if r.get("delta_trap_kmh") is not None
        ]
        Wt = math.fsum(w for _, w in trap) or 1e-9
        st["trap_w_mean_abs_kmh"] = (
            round(math.fsum(abs(d) * w for d, w in trap) / Wt, 2) if trap else None
        )
        return st

    overall = block(scored)
    overall["within_0_10"] = sum(1 for s in scored if abs(s["delta_s"]) <= 0.10)
    overall["within_0_20"] = sum(1 for s in scored if abs(s["delta_s"]) <= 0.20)
    overall["n_timing_fallback"] = sum(1 for s in scored if s.get("fell_back"))
    # tests (a bike can have several) simulated under their stated conditions
    overall["n_stated_conditions"] = sum(
        1 for s in scored for t in s.get("tests", [s]) if t.get("conditions")
    )
    sd, n_pairs = pass_noise(scored)
    term, offsets_of = source_period_term(scored)
    offsets = {}
    for i, s in enumerate(scored):
        offsets.setdefault(s["cluster"], []).append(offsets_of(i))
    clusters = {}
    for cl in sorted(by_cluster):
        clusters[cl] = {
            "label": CLUSTER_LABELS.get(cl, cl),
            **block(by_cluster[cl]),
            **class_floor(by_cluster[cl], sd),
            **class_floor_with_term(
                by_cluster[cl], term["pass_noise_sd_s"], offsets[cl]
            ),
        }
    out = {
        "metric": METRIC,
        "metric_version": METRIC_VERSION,
        "engine": engine,
        "n_bikes_swept": n_swept,
        "n_sim_failures": n_failed,
        "references": references,
        "overall": overall,
        "clusters": clusters,
        # the target each class is aimed at (reported, not gated)
        # the headline's tests by publisher (reported, not gated)
        "by_source": source_breakdown(scored),
        "noise_floor": {
            "pass_noise_sd_s": None if sd is None else round(sd, 4),
            "n_pairs": n_pairs,
            "measured_weight": MEASURED_WEIGHT,
            "min_share": FLOOR_MIN_SHARE,
            "min_measured": FLOOR_MIN_MEASURED,
            # the same floor with the source-period term
            "source_period": term,
        },
    }
    if platforms is not None:
        # the measured tests by engine platform (reported, not gated)
        out["by_platform"] = platform_breakdown(scored, platforms, sd)
    if scored_generic is not None:
        out["generic_day"] = block(scored_generic)
    return out


def measure(specs=None, require_native=False):
    """Sweep ``specs`` (default: the whole catalog) and summarise."""
    from motoquant.defaults import gsxr1000_k5, hayabusa_gen1, yzfr1_4c8
    from motoquant.engine_select import engine_class, make_engine
    from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES
    from scripts.phys_weighted_sweep import (
        CONDITIONS_GENERIC,
        HEADLINE_RULES,
        scored_deltas,
        sweep_bike,
    )

    engine = engine_class().__name__
    if require_native and engine != "NativeEngine":
        raise SystemExit(
            f"--require-native: the Rust core is not in use (engine {engine}); "
            "build it with `make native`"
        )
    specs = ALL_KNOWN_BIKES if specs is None else specs
    rows = [sweep_bike(i, spec) for i, spec in enumerate(specs)]
    n_failed = sum(1 for r in rows if r.get("error") or r.get("sim_et") is None)
    refs = {}
    for label, fn in [
        ("K5", gsxr1000_k5),
        ("R1", yzfr1_4c8),
        ("Hayabusa", hayabusa_gen1),
    ]:
        r = make_engine(fn()).run(use_adaptive_dt=False, max_time=26.0)
        refs[label] = round(float(r.time_quarter), 4)
    scored = scored_deltas(rows, HEADLINE_RULES)
    # The same tests as the headline, each on the generic day (metric
    # version 6; without ``average=True`` the generic day scored the bound
    # row of each bike only, 291 rows against the headline's 390 tests).
    generic = scored_deltas(
        rows, HEADLINE_RULES, conditions=CONDITIONS_GENERIC, average=True
    )
    return summarize(
        scored, len(rows), n_failed, refs, engine, generic, platforms_of(specs)
    )


def platforms_of(specs):
    """``(manufacturer, model, year_from) -> engine platform`` for the
    catalog specs that carry bore and stroke (``platform_breakdown``)."""
    from scripts.outlier_review import describe_signature, engine_signature

    sigs = [(spec, engine_signature(spec)) for spec in specs]
    # The signature lower-cases the maker; name the platform with the
    # catalog's own spelling ("BMW", not "Bmw"), one spelling per maker.
    maker = {}
    for spec, sig in sigs:
        if sig is not None:
            maker.setdefault(sig[0], spec.manufacturer)
    out = {}
    for spec, sig in sigs:
        if sig is not None:
            name = describe_signature(sig)
            out[(spec.manufacturer, spec.model_name, spec.year_from)] = (
                maker[sig[0]] + name[len(sig[0]) :]
            )
    return out


# ── Comparison ─────────────────────────────────────────────────────────────
def _differs(a, b):
    if a is None or b is None:
        return a is not b
    return abs(float(a) - float(b)) > SAME_EPS


def compare(base, cur):
    """Return ``(regressions, changes)``: lists of human-readable lines.

    A regression is a change for the worse beyond the tolerances; a change
    is any difference at all in a tracked figure (regressions included).
    """
    regressions: list[str] = []
    changes: list[str] = []
    if base.get("metric_version") != cur.get("metric_version"):
        changes.append(
            f"metric version {base.get('metric_version')} -> "
            f"{cur.get('metric_version')}: the measurement itself changed"
        )
        return regressions, changes

    bo, co = base["overall"], cur["overall"]
    d = co["w_mean_abs"] - bo["w_mean_abs"]
    if d > OVERALL_TOL_S:
        regressions.append(
            f"overall ET error {bo['w_mean_abs']:.4f} -> {co['w_mean_abs']:.4f} s "
            f"(+{d:.4f} s, tolerance {OVERALL_TOL_S} s)"
        )
    if co["n"] < bo["n"]:
        regressions.append(
            f"matched runs {bo['n']} -> {co['n']}: benchmark coverage shrank"
        )
    if cur["n_sim_failures"] > base["n_sim_failures"]:
        regressions.append(
            f"bikes that fail to simulate {base['n_sim_failures']} -> "
            f"{cur['n_sim_failures']}"
        )
    bt, ct = bo.get("trap_w_mean_abs_kmh"), co.get("trap_w_mean_abs_kmh")
    if bt is not None and ct is not None and ct - bt > TRAP_TOL_KMH:
        regressions.append(
            f"overall trap error {bt:.2f} -> {ct:.2f} km/h "
            f"(+{ct - bt:.2f}, tolerance {TRAP_TOL_KMH} km/h)"
        )
    for key in ("w_mean_abs", "w_bias", "n", "w_sum", "trap_w_mean_abs_kmh"):
        if _differs(bo.get(key), co.get(key)):
            changes.append(f"overall {key}: {bo.get(key)} -> {co.get(key)}")
    for key in (
        "within_0_10",
        "within_0_20",
        "n_timing_fallback",
        "n_stated_conditions",
    ):
        if bo.get(key) != co.get(key):
            changes.append(f"overall {key}: {bo.get(key)} -> {co.get(key)}")
    for key in ("n_bikes_swept", "n_sim_failures"):
        if base.get(key) != cur.get(key):
            changes.append(f"{key}: {base.get(key)} -> {cur.get(key)}")

    bc, cc = base["clusters"], cur["clusters"]
    for cl in sorted(set(bc) | set(cc)):
        if cl not in cc:
            changes.append(f"class {cl} no longer exists (had {bc[cl]['n']} runs)")
            continue
        if cl not in bc:
            changes.append(f"new class {cl} ({cc[cl]['n']} runs)")
            continue
        b, c = bc[cl], cc[cl]
        d = c["w_mean_abs"] - b["w_mean_abs"]
        if d > CLASS_TOL_S:
            regressions.append(
                f"class {cl}: ET error {b['w_mean_abs']:.4f} -> "
                f"{c['w_mean_abs']:.4f} s (+{d:.4f} s, tolerance {CLASS_TOL_S} s)"
            )
        for key in ("n", "w_mean_abs", "w_bias", "w_sum"):
            if _differs(b.get(key), c.get(key)):
                changes.append(f"class {cl} {key}: {b.get(key)} -> {c.get(key)}")
    return regressions, changes


# ── Reporting ──────────────────────────────────────────────────────────────
def _fmt(x, nd=4):
    return "—" if x is None else f"{x:.{nd}f}"


def table_md(base, cur):
    """Markdown table: overall + every class, baseline vs now."""
    lines = [
        "| Class | Runs | Baseline error (s) | Now (s) | Change (s) | Bias now (s) "
        "| Noise floor (s) | Gap (s) | Floor, source term (s) | Gap, source term (s) |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]

    def row(name, b, c):
        bn = b["w_mean_abs"] if b else None
        cn = c["w_mean_abs"] if c else None
        ch = "—" if bn is None or cn is None else f"{cn - bn:+.4f}"
        n = c["n"] if c else 0
        bias = c.get("w_bias") if c else None
        floor = c.get("floor_s") if c else None
        gap = c.get("gap_s") if c else None
        floor_t = c.get("floor_term_s") if c else None
        gap_t = c.get("gap_term_s") if c else None
        return (
            f"| {name} | {n} | {_fmt(bn)} | {_fmt(cn)} | {ch} | "
            f"{'—' if bias is None else f'{bias:+.4f}'} | {_fmt(floor)} | "
            f"{'—' if gap is None else f'{gap:+.4f}'} | {_fmt(floor_t)} | "
            f"{'—' if gap_t is None else f'{gap_t:+.4f}'} |"
        )

    lines.append(row("**All matched runs**", base["overall"], cur["overall"]))
    names = sorted(
        set(base["clusters"]) | set(cur["clusters"]),
        key=lambda k: -(cur["clusters"].get(k) or base["clusters"][k])["n"],
    )
    for cl in names:
        c = cur["clusters"].get(cl)
        b = base["clusters"].get(cl)
        label = (c or b).get("label", cl)
        lines.append(row(f"{label} (`{cl}`)", b, c))
    return "\n".join(lines)


def source_table_md(cur):
    """Markdown table: the headline's tests by publisher family, and the
    headline without each family (``by_source``)."""
    src = cur.get("by_source")
    if not src:
        return ""
    o = cur["overall"]
    lines = [
        "| Source | Tests | Error (s) | Bias (s) | Headline without it (s) "
        "| Runs without it |",
        "|---|---|---|---|---|---|",
    ]
    for fam, v in sorted(src.items(), key=lambda kv: -kv[1]["n_tests"]):
        wo, bias = v["without"], v["w_bias"]
        lines.append(
            f"| {fam} | {v['n_tests']} | {_fmt(v['w_mean_abs'])} | "
            f"{'—' if bias is None else f'{bias:+.4f}'} | "
            f"{_fmt(wo['w_mean_abs'])} | {wo['n']} of {o['n']} |"
        )
    return "\n".join(lines)


def _git_head():
    try:
        sha = subprocess.run(
            ["git", "rev-parse", "--short=12", "HEAD"],
            cwd=_REPO_ROOT,
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
        dirty = subprocess.run(
            ["git", "status", "--porcelain", "--untracked-files=no"],
            cwd=_REPO_ROOT,
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
        return sha + ("+changes" if dirty else "")
    except Exception:
        return None


def history_entry(summary, note, allowed=None, measured_on=None):
    """One history line: the summary minus its constant fields."""
    return {
        "date": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "measured_on": measured_on,
        "note": note,
        "regression_accepted": allowed,
        "metric_version": summary["metric_version"],
        "engine": summary["engine"],
        "n_bikes_swept": summary["n_bikes_swept"],
        "overall": summary["overall"],
        "clusters": {
            cl: {
                k: v.get(k)
                for k in (
                    "n",
                    "w_mean_abs",
                    "w_bias",
                    "floor_s",
                    "gap_s",
                    "floor_term_s",
                    "gap_term_s",
                )
                if k in v
            }
            for cl, v in summary["clusters"].items()
        },
        "by_source": {
            fam: {
                "n_tests": v["n_tests"],
                "w_mean_abs": v["w_mean_abs"],
                "w_bias": v["w_bias"],
                "without_n": v["without"]["n"],
                "without_w_mean_abs": v["without"]["w_mean_abs"],
            }
            for fam, v in (summary.get("by_source") or {}).items()
        },
        "by_platform": [
            {k: p[k] for k in ("platform", "n_bikes", "n_tests", "w_bias", "z")}
            for p in ((summary.get("by_platform") or {}).get("platforms") or [])
            if abs(p["z"] or 0.0) >= PLATFORM_FLAG_Z
        ][:PLATFORM_HISTORY_TOP],
    }


def load_baseline(path=None):
    return json.loads(Path(path or BASELINE_PATH).read_text())


def write_baseline(summary, path=None):
    path = path or BASELINE_PATH
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(summary, indent=1, sort_keys=True) + "\n")


def append_history(entry, path=None):
    path = path or HISTORY_PATH
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a") as f:
        f.write(json.dumps(entry, sort_keys=True) + "\n")


def read_history(path=None):
    p = Path(path or HISTORY_PATH)
    if not p.exists():
        return []
    return [json.loads(line) for line in p.read_text().splitlines() if line.strip()]


# ── Commands ───────────────────────────────────────────────────────────────
def cmd_check(args):
    cur = measure(require_native=args.require_native)
    if args.out:
        Path(args.out).write_text(json.dumps(cur, indent=1, sort_keys=True) + "\n")
    base = load_baseline()
    regressions, changes = compare(base, cur)
    table = table_md(base, cur)
    o = cur["overall"]
    head = (
        f"Accuracy: {o['w_mean_abs']:.4f} s weighted mean |ET error| over "
        f"{o['n']} matched runs (bias {o['w_bias']:+.4f} s, baseline "
        f"{base['overall']['w_mean_abs']:.4f} s) [{cur['engine']}]"
    )
    if regressions:
        verdict = "FAIL: accuracy regressed."
        advice = (
            "Fix the regression, or if it is deliberate and justified, record "
            'it: make accuracy-update NOTE="..." ALLOW_REGRESSION="why".'
        )
    elif changes:
        verdict = "FAIL: accuracy changed but the committed baseline was not updated."
        advice = (
            'Record it: make accuracy-update NOTE="what changed", then commit '
            "reports/accuracy/baseline.json and reports/accuracy/history.jsonl."
        )
    else:
        verdict = "OK: accuracy matches the committed baseline."
        advice = ""
    detail = [f"- REGRESSION: {r}" for r in regressions]
    detail += [f"- changed: {c}" for c in changes]
    sources = source_table_md(cur)
    if sources:
        table += "\n\nBy source (reported, not gated):\n\n" + sources
    plat = platform_table_md(cur)
    if plat:
        table += (
            "\n\nEngine platforms whose bikes share an error, net of source "
            "offsets (reported, not gated):\n\n" + plat
        )
    text = "\n".join([head, "", table, "", verdict, *detail, "", advice]).rstrip()
    print(text)
    if args.summary_md:
        with open(args.summary_md, "a") as f:
            f.write("## Simulation accuracy\n\n" + text + "\n")
    return 1 if (regressions or changes) else 0


def cmd_update(args):
    cur = measure(require_native=args.require_native)
    base = load_baseline() if BASELINE_PATH.exists() else None
    if base is not None:
        regressions, changes = compare(base, cur)
        print(table_md(base, cur))
        if cur.get("by_source"):
            print("\nBy source (reported, not gated):\n\n" + source_table_md(cur))
        plat = platform_table_md(cur)
        if plat:
            print(
                "\nEngine platforms whose bikes share an error, net of source "
                "offsets (reported, not gated):\n\n" + plat
            )
        if not changes and not regressions and cur == base:
            print("Accuracy unchanged; nothing to record.")
            return 0
        if regressions and not args.allow_regression:
            print("\nRefusing to record a regression:")
            for r in regressions:
                print(f"- {r}")
            print(
                'Pass --allow-regression "why" (ALLOW_REGRESSION=... in make) to accept it.'
            )
            return 1
    if not args.note:
        print('--note "what changed" is required (NOTE=... in make).')
        return 1
    write_baseline(cur)
    append_history(
        history_entry(cur, args.note, args.allow_regression, measured_on=_git_head())
    )
    o = cur["overall"]
    print(
        f"\nRecorded: {o['w_mean_abs']:.4f} s over {o['n']} runs "
        f"(bias {o['w_bias']:+.4f} s). Commit reports/accuracy/baseline.json and "
        "reports/accuracy/history.jsonl with the change."
    )
    return 0


def cmd_history(args):
    hist = read_history()
    if args.cls:
        print("| Date | Runs | Error (s) | Bias (s) | Note |\n|---|---|---|---|---|")
        for h in hist:
            c = h.get("clusters", {}).get(args.cls)
            if c is None:
                continue
            print(
                f"| {h['date']} | {c['n']} | {_fmt(c['w_mean_abs'])} | "
                f"{c['w_bias']:+.4f} | {h['note']} |"
            )
        return 0
    print("| Date | Runs | Error (s) | Bias (s) | Within 0.20 s | Note |")
    print("|---|---|---|---|---|---|")
    for h in hist:
        o = h["overall"]
        w20 = o.get("within_0_20")
        print(
            f"| {h['date']} | {o['n']} | {_fmt(o['w_mean_abs'])} | "
            f"{o['w_bias']:+.4f} | {'—' if w20 is None else w20} | {h['note']} |"
        )
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check", help="measure and compare with the committed baseline")
    c.add_argument("--out", help="also write the measurement to this JSON file")
    c.add_argument("--summary-md", help="append the report to this markdown file")
    c.add_argument(
        "--require-native",
        action="store_true",
        help="fail unless the Rust core is in use",
    )
    c.set_defaults(func=cmd_check)
    u = sub.add_parser("update", help="measure, write the baseline, append history")
    u.add_argument("--note", help="what changed (goes into the history line)")
    u.add_argument(
        "--allow-regression", metavar="WHY", help="accept a regression, with the reason"
    )
    u.add_argument("--require-native", action="store_true")
    u.set_defaults(func=cmd_update)
    h = sub.add_parser("history", help="print the recorded trend")
    h.add_argument("--class", dest="cls", help="one class's trend (cluster key)")
    h.set_defaults(func=cmd_history)
    args = ap.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
