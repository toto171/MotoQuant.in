#!/usr/bin/env python3
"""phys_weighted_sweep.py — resumable, chunked, WEIGHTED benchmark sweep.

Runs the catalog sweep in disk-persisted chunks, binds each catalog bike to a
benchmark through ``scripts.sweep_lib.bind_benchmark_for_record`` (the ONE
binding implementation), and computes per-cluster + overall WEIGHTED
mean|Δ| / bias for ET and trap speed.

Simulations run on ``motoquant.engine_select.make_engine`` — the Rust core
when it is built and current (bit-identical to the Python reference, ~50x
faster), the Python reference otherwise.

Timing convention (2026-10 epoch, round 2): every benchmark row is scored
against the sim ET timed the way that row was timed
(``sweep_lib.timing_convention``) — the default run is timed from the 1-ft
rollout (strip / N.A.-magazine / Dragy rows), and each bike is ALSO run with
``rollout_m=0.0`` (``sim_et_first_motion``) for the rows timed from first
motion (Indonesian Racelogic tests). Chunk files written before round 2 carry
no first-motion run; such rows fall back to ``sim_et`` and are COUNTED
(``n_timing_fallback``), exactly like scripts/gen_accuracy_viz_data.py.

Test conditions (2026-12): where a benchmark's source states how its test
was run (venue altitude, the correction it applied to its own pass, the
tester's weight: ``scripts/benchmark_conditions.json``), the bike is also
simulated that way (``sim_et_conditions``) and the row is scored on that run.
Rows whose source states nothing keep the generic day. A row timed over a
standing 400 m (``sweep_lib.distance_for_source``) is scored on the same
runs' 400 m splits (``sim_et_400m``, ``sim_et_400m_first_motion``). A strip-timed row's
finish speed is compared with the sim's average over the last 66 ft, which is
what a strip's speed trap prints (``sweep_lib.trap_convention``).
``conditions_generic`` in the report scores every row the old way (generic
day, speed at the line), so the two can be compared.

Two rule sets are reported (2026-10 data epoch):

* ``epoch`` (the headline): epoch binding (highest-weight in-range entry;
  out-of-year only via ``SAME_PLATFORM_FALLBACKS``) + epoch source weights
  (``sweep_lib.source_weight``).
* ``legacy``: the pre-epoch binding (first in-range entry, else the group's
  first entry whatever its year) + the pre-epoch classifier
  (``sweep_lib.source_quality_legacy``). Reproduces the 2026-08-08 published
  headline on 2026-08-08 data, so a metric change can always be separated
  from a model change.

Source weights: instrumented 1.0 / magazine 0.7 / aggregator 0.5 /
forum 0.3 / DERIVED-or-estimate 0.1.

Usage:
  python scripts/phys_weighted_sweep.py run    STATE_DIR [CHUNK_SIZE]  # advance one chunk
  python scripts/phys_weighted_sweep.py report STATE_DIR OUT_JSON       # summarise (all chunks done)
"""

import dataclasses
import json
import logging
import math
import statistics
import sys
import time
import warnings
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
logging.getLogger("motoquant").setLevel(logging.ERROR)
warnings.filterwarnings("ignore")

from motoquant.engine_select import engine_class, make_engine
from motoquant.scraper.importer import spec_to_bike_config
from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES
from scripts.benchmark_conditions import (
    BIKE_FIELDS,
    apply_to_config,
    load_conditions,
    publish,
    row_key,
)
from scripts.sweep_lib import (
    DISTANCE_400M,
    SIM_ET_400M_KEY,
    SIM_V400M_KEY,
    TIMING_FIRST_MOTION,
    TIMING_ROLLOUT_1FT,
    TRAP_STRIP_66FT,
    bind_benchmark_for_record,
    binding_key,
    build_bench_map,
    held_rows,
    review_weights,
    rollout_m_for_source,
    sim_et_key,
    sim_trap_for_convention,
    source_quality_legacy,
    source_weight,  # noqa: F401  (canonical classifier; re-exported)
    timed_split,
    trap_66ft_kmh,
    trap_convention,
)
from scripts.sweep_with_clusters import cluster_for
from scripts.validation_sweep import BENCHMARKS, SECOND_TESTS

# NOTE (roadmap A4-27): source_weight was previously defined locally here and
# diverged from scripts.sweep_lib.source_quality. The two are unified onto
# scripts.sweep_lib as the single source of truth; this module re-exports the
# canonical scalar weight (still callable as phys_weighted_sweep.source_weight).
# See tests/test_sweep_source_weight.py.
#
# 2026-10: the inline copy of the LEGACY binding that lived in report() is
# gone — binding now delegates to sweep_lib.bind_benchmark_for_record for
# BOTH rule sets, so there is exactly one binding implementation.

#: rule-set name -> (binding policy, scalar source-weight function)
RULES = {
    "epoch": ("epoch", source_weight),
    "legacy": ("legacy", lambda s: source_quality_legacy(s)[0]),
}
HEADLINE_RULES = "epoch"


def _bench_map():
    """BENCHMARKS grouped by (manufacturer, model) — the input shape of
    ``sweep_lib.bind_benchmark_for_record`` (also reused by
    scripts/gen_accuracy_viz_data.py)."""
    return build_bench_map(BENCHMARKS)


def _bound_weight(rec, src, wfn, rules) -> float:
    """The bound row's source weight, times the share the benchmark review
    leaves it under the headline rules (``sweep_lib.review_weights``: an
    estimate or owner run whose score sits within the reference fit's own
    uncertainty of the review's cut counts by how likely it is to pass)."""
    w = wfn(src)
    if rules != HEADLINE_RULES:
        return w
    key = binding_key(rec["manufacturer"], rec["model"], rec.get("year_from"))
    return w * review_weights().get(key, 1.0)


def bind(rec, bm, rules=HEADLINE_RULES, with_key=False):
    """Bind one swept record to a benchmark under ``rules``.

    Returns ``(tgt_et, tgt_trap, src, weight)`` or ``None``; with
    ``with_key=True`` the bound row's identity
    (``benchmark_conditions.row_key``) follows as a fifth item. The weight
    is the source weight, scaled under the headline rules by the benchmark
    review's share (``_bound_weight``).
    """
    policy, wfn = RULES[rules]
    hit = bind_benchmark_for_record(
        rec["manufacturer"],
        rec["model"],
        rec.get("year_from"),
        rec.get("year_to"),
        bm,
        policy=policy,
        weight_fn=wfn,
        with_row=True,
    )
    if hit is None:
        return None
    te, tt, src, byear, _in_range, bmfr, bmodel = hit
    w = _bound_weight(rec, src, wfn, rules)
    if with_key:
        return (te, tt, src, w, row_key(bmfr, bmodel, byear))
    return (te, tt, src, w)


#: A bike whose bound row weighs at least this much is scored against every
#: separately timed test of it that weighs as much (owner decision
#: 2026-12-09): measured rows are averaged with measured rows only, so an
#: estimate never dilutes a test and a bike with only estimates keeps its one
#: row.
AVERAGE_MIN_WEIGHT = 0.7

#: Two rows whose times agree within this (s) and whose speeds agree within
#: ``SAME_PASS_TRAP_KMH`` (or both print none) are one pass printed twice
#: (two magazines sharing a session, or a figure reprinted): it counts once.
SAME_PASS_ET_S = 0.006
SAME_PASS_TRAP_KMH = 0.6


def _same_pass(a, b) -> bool:
    """``a``/``b`` are ``(et, trap_kmh)``."""
    if abs(a[0] - b[0]) > SAME_PASS_ET_S:
        return False
    if a[1] is None or b[1] is None:
        return a[1] is None and b[1] is None
    return abs(a[1] - b[1]) <= SAME_PASS_TRAP_KMH


def tests_for(rec, bm, rules=HEADLINE_RULES, average=True):
    """Every test a swept record is scored against, as ``(tgt_et, tgt_trap,
    src, weight, key)``; ``[]`` when it binds nothing.

    Under the headline rules a bike bound in range is scored against every
    measured test of it (weight >= ``AVERAGE_MIN_WEIGHT``) taken in its
    model years: the in-range rows of the bound row's (manufacturer, model)
    group and the ``SECOND_TESTS`` written to that group, one per separately
    timed pass, the bound row first when it is one of them. A bike with no
    such test keeps its bound row alone, and so do out-of-range fallbacks,
    the legacy rules and ``average=False``, which reproduce older reports.
    A test held as an engine-family outlier (``sweep_lib.held_rows``,
    ``scripts/outlier_review.py``) is left out."""
    policy, wfn = RULES[rules]
    hit = bind_benchmark_for_record(
        rec["manufacturer"],
        rec["model"],
        rec.get("year_from"),
        rec.get("year_to"),
        bm,
        policy=policy,
        weight_fn=wfn,
        with_row=True,
    )
    if hit is None:
        return []
    te, tt, src, byear, in_range, bmfr, bmodel = hit
    bound = (
        te,
        tt,
        src,
        _bound_weight(rec, src, wfn, rules),
        row_key(bmfr, bmodel, byear),
    )
    if not average or rules != HEADLINE_RULES or not in_range:
        return [bound]
    yf = rec.get("year_from") or 0
    yt = rec.get("year_to") or yf
    candidates = (
        [bound]
        + [
            (et, trap, s, wfn(s), row_key(bmfr, bmodel, y))
            for y, et, trap, s in bm.get((bmfr, bmodel), [])
            if yf <= y <= yt
        ]
        + [
            (et, trap, s, wfn(s), row_key(m, mo, y, tid))
            for m, mo, y, et, trap, s, tid in SECOND_TESTS
            if (m.lower(), mo.lower()) == (bmfr, bmodel) and yf <= y <= yt
        ]
    )
    held = held_rows()
    tests = []
    for t in candidates:
        if t[3] < AVERAGE_MIN_WEIGHT:
            continue
        if held and f"{t[4]} @ {float(t[0]):.2f}" in held:
            continue
        if any(_same_pass((t[0], t[1]), (u[0], u[1])) for u in tests):
            continue
        tests.append(t)
    return tests or [bound]


_BENCH_MAP = None


def conditions_run(spec):
    """Simulate ``spec`` the way its benchmark was run, if the benchmark's
    source states how (``scripts/benchmark_conditions.json``).

    The bike is bound under the headline rules; the run uses the row's
    stated conditions and its timing convention, and the result carries the
    correction the publisher applied to its own pass. Returns the record
    fields to merge (empty when the bike has no benchmark, the row states
    no conditions, or the run does not finish).
    """
    global _BENCH_MAP
    if _BENCH_MAP is None:
        _BENCH_MAP = _bench_map()
    rec = {
        "manufacturer": spec.manufacturer,
        "model": spec.model_name,
        "year_from": spec.year_from,
        "year_to": spec.year_to,
    }
    conds = load_conditions()
    by_row = {}
    for _te, _tt, src, _w, key in tests_for(rec, _BENCH_MAP, HEADLINE_RULES):
        cond = conds.get(key)
        if cond is None:
            continue
        got = _conditions_runs(spec, src, cond)
        if got:
            by_row[key] = got
    if not by_row:
        return {}
    out = {"conditions_by_row": by_row}
    # The bound row's run also under the pre-2026-12-09 field names.
    first = next(iter(by_row))
    out.update({"conditions_row": first, **by_row[first]})
    return out


def _conditions_runs(spec, src, cond):
    """The fields of one test's runs under its stated conditions (``{}``
    when the run does not finish): the published-convention time and speed,
    and with the catalog's bike on the same day where the tester measured
    the bike."""

    def run(c):
        cfg = apply_to_config(spec_to_bike_config(spec), c)
        r = make_engine(cfg).run(
            use_adaptive_dt=False, max_time=26.0, rollout_m=rollout_m_for_source(src)
        )
        split = timed_split(r, src)
        if split is None:
            return None
        et, trap = split
        if trap_convention(src) == TRAP_STRIP_66FT:
            trap = trap_66ft_kmh(r) or trap
        return publish(et, trap, c)

    full = run(cond)
    if full is None:
        return {}
    out = {
        "conditions": cond.tag,
        "sim_et_conditions": full[0],
        "sim_trap_kmh_conditions": full[1],
    }
    # Where the tester also measured the bike, keep the run with the
    # catalog's weight and power under the same test day: the difference
    # between the two is what the measured bike is worth.
    if any(k in cond.settings for k in BIKE_FIELDS):
        day = run(
            dataclasses.replace(
                cond,
                settings={
                    k: v for k, v in cond.settings.items() if k not in BIKE_FIELDS
                },
            )
        )
        if day is not None:
            out["sim_et_test_day"], out["sim_trap_kmh_test_day"] = day
    return out


def sweep_bike(i, spec):
    """Simulate one catalog spec the way the published sweep does: the
    default run (timed from the 1-ft rollout) plus the same run timed from
    first motion. Returns the swept record (``error`` set on failure)."""
    try:
        cfg = spec_to_bike_config(spec)
        r = make_engine(cfg).run(use_adaptive_dt=False, max_time=26.0)
        fin = bool(r.finished_quarter)
        t60 = getattr(r, "time_60ft", None)
        # the same run timed from first motion (rows timed that way)
        r0 = make_engine(cfg).run(use_adaptive_dt=False, max_time=26.0, rollout_m=0.0)
        fin0 = bool(r0.finished_quarter)
        # the standing 400 m of the same two runs (rows timed over 400 m)
        s400 = r.split_at(DISTANCE_400M) if fin else None
        s400_0 = r0.split_at(DISTANCE_400M) if fin0 else None
        # the same bike under the conditions its benchmark's source states
        cond = conditions_run(spec) if fin else {}
        return {
            **cond,
            "i": i,
            "manufacturer": spec.manufacturer,
            "model": spec.model_name,
            "year_from": spec.year_from,
            "year_to": spec.year_to,
            "disp_cc": spec.displacement_cc,
            "power_hp": spec.peak_power_hp,
            "stroke_type": getattr(spec, "stroke_type", 4) or 4,
            "category": getattr(spec, "category", None),
            "cylinders": getattr(spec, "cylinders", None),
            "finished": fin,
            "sim_et": float(r.time_quarter) if fin else None,
            "sim_trap_kmh": float(r.speed_quarter * 3.6) if fin else None,
            # what a strip's 66 ft speed trap would print for the same run
            "sim_trap66_kmh": trap_66ft_kmh(r) if fin else None,
            "sim_t60": float(t60) if fin and t60 is not None else None,
            "sim_et_first_motion": float(r0.time_quarter) if fin0 else None,
            "sim_t60_first_motion": (
                float(r0.time_60ft) if fin0 and r0.time_60ft > 0 else None
            ),
            SIM_ET_400M_KEY[TIMING_ROLLOUT_1FT]: float(s400[0]) if s400 else None,
            SIM_ET_400M_KEY[TIMING_FIRST_MOTION]: (
                float(s400_0[0]) if s400_0 else None
            ),
            SIM_V400M_KEY: float(s400[1] * 3.6) if s400 else None,
        }
    except Exception as exc:
        return {
            "i": i,
            "manufacturer": spec.manufacturer,
            "model": spec.model_name,
            "error": f"{type(exc).__name__}: {exc}"[:200],
        }


def run_chunk(state_dir, chunk_size):
    sd = Path(state_dir)
    sd.mkdir(parents=True, exist_ok=True)
    prog = sd / "progress.json"
    start = 0
    if prog.exists():
        start = json.loads(prog.read_text()).get("next", 0)
    end = min(start + chunk_size, len(ALL_KNOWN_BIKES))
    if start >= len(ALL_KNOWN_BIKES):
        print(f"DONE all {len(ALL_KNOWN_BIKES)} bikes already swept.")
        return 0
    t0 = time.time()
    rows = [sweep_bike(i, ALL_KNOWN_BIKES[i]) for i in range(start, end)]
    # append to chunk file
    (sd / f"chunk_{start:04d}.json").write_text(json.dumps(rows))
    prog.write_text(json.dumps({"next": end, "total": len(ALL_KNOWN_BIKES)}))
    print(
        f"chunk {start}-{end} done in {time.time() - t0:.1f}s "
        f"[{engine_class().__name__}]; next={end}/{len(ALL_KNOWN_BIKES)}"
    )
    return 0


def wstats(items):
    """ET weighted stats over ``(delta_s, weight, ...)`` tuples. Sums use
    ``math.fsum`` so the figures are the same on Python 3.11 and 3.12+
    (``accuracy_tracker._wstats``)."""
    if not items:
        return {}
    W = math.fsum(w for _, w, *_ in items) or 1e-9
    return {
        "n": len(items),
        "w_sum": round(W, 2),
        "w_mean_abs": round(math.fsum(abs(d) * w for d, w, *_ in items) / W, 4),
        "w_bias": round(math.fsum(d * w for d, w, *_ in items) / W, 4),
        "raw_mean_abs": round(statistics.mean([abs(d) for d, *_ in items]), 4),
    }


def trap_wstats(items):
    """Trap weighted stats (km/h) over ``(delta_kmh, weight)`` tuples."""
    if not items:
        return {}
    W = math.fsum(w for _, w in items) or 1e-9
    return {
        "n": len(items),
        "w_mean_abs_kmh": round(math.fsum(abs(d) * w for d, w in items) / W, 2),
        "w_bias_kmh": round(math.fsum(d * w for d, w in items) / W, 2),
        "raw_mean_abs_kmh": round(statistics.mean([abs(d) for d, _ in items]), 2),
    }


def scored_sim_et(rec, src, timing="row"):
    """``(sim_et, fell_back)`` — the record's sim time at the row's distance
    under the row's timing convention (``timing="row"``) or always from the
    1-ft rollout (``timing="1ft"``). A row whose run the record lacks (a
    first-motion or 400 m row on an older sweep) falls back to ``sim_et``
    with ``fell_back=True``."""
    if timing == "1ft":
        key = sim_et_key(src, TIMING_ROLLOUT_1FT)
    else:
        key = sim_et_key(src)
    et = rec.get(key) if key != "sim_et" else rec["sim_et"]
    if et is None:
        return rec["sim_et"], True
    return et, False


#: ``conditions=`` values of the scoring functions: each row under the
#: conditions its source states, or every row on the generic day.
CONDITIONS_ROW = "row"
CONDITIONS_GENERIC = "generic"
#: The stated test day (venue, weather, rider, the publisher's correction)
#: with the catalog's bike: a row's measured weight and power are left out.
CONDITIONS_TEST_DAY = "test_day"
_STATED = (CONDITIONS_ROW, CONDITIONS_TEST_DAY)


def conditions_sim(rec, key, rules=HEADLINE_RULES, timing="row", conditions="row"):
    """``(sim_et, sim_trap_kmh, tag)`` of the record's run under the stated
    conditions of benchmark row ``key``, or ``None`` when that run does not
    apply: generic scoring was asked for, the sweep stored no run for that
    row (it states no conditions, or the binding changed since the sweep),
    or the question is the legacy rules or the uniform 1-ft timing, which
    reproduce older reports."""
    if conditions not in _STATED or rules != HEADLINE_RULES or timing != "row":
        return None
    run = (rec.get("conditions_by_row") or {}).get(key)
    if run is None and rec.get("conditions_row") == key:
        run = rec  # a sweep from before 2026-12-09 stored the bound row only
    if run is None or run.get("sim_et_conditions") is None:
        return None
    if conditions == CONDITIONS_TEST_DAY and run.get("sim_et_test_day") is not None:
        return (
            run["sim_et_test_day"],
            run.get("sim_trap_kmh_test_day"),
            run.get("conditions"),
        )
    return (
        run["sim_et_conditions"],
        run.get("sim_trap_kmh_conditions"),
        run.get("conditions"),
    )


def _test_delta(rec, test, rules, timing, conditions):
    """One test's ``(sim_et, sim_trap_kmh, fell_back, tag)`` as scored."""
    te, tt, src, _w, key = test
    sim_et, fell_back = scored_sim_et(rec, src, timing)
    # The headline reads a strip-timed row's speed the way the strip did.
    # Generic scoring, the legacy rules and the uniform 1-ft timing are the
    # pre-2026-12 comparison: speed at the line.
    if conditions in _STATED and (rules, timing) == (HEADLINE_RULES, "row"):
        sim_trap = sim_trap_for_convention(rec, src)
    else:
        sim_trap = rec.get("sim_trap_kmh")
    tag = None
    stated = conditions_sim(rec, key, rules, timing, conditions)
    if stated is not None:
        sim_et, sim_trap, tag = stated
        fell_back = False
    return sim_et, sim_trap, fell_back, tag


#: A published test bound to several catalog rows is one piece of evidence
#: (one Aprilia RS 660 pass scores the RS 660, the Factory and the Extrema):
#: the bikes that carry it share its weight instead of each counting it in
#: full (metric version 7). ``False`` restores the version-6 weights, every
#: bike a full vote.
COUNT_SHARED_TEST_ONCE = True


def _test_id(test):
    """What makes two scored tests the same published pass: the benchmark
    row (``key``) and its time (two rows of one model year share a key)."""
    return test["key"], round(float(test["tgt_et"]), 3)


def bike_weight(tests):
    """The weight a bike counts at in its class and in the headline: that of
    its best-sourced test, times the share of its tests that is its own
    (``share`` of a test: one over the number of bikes scored on it)."""
    lead = max(t["weight"] for t in tests)
    own = math.fsum(t["weight"] * t.get("share", 1.0) for t in tests)
    return lead * own / math.fsum(t["weight"] for t in tests)


def share_tests(scored):
    """Split each test carried by several of the ``scored`` bikes between
    them, in place: every test gets ``share`` (1.0 when one bike carries
    it), every bike ``share`` (its weight over its source weight) and a
    ``weight`` cut by it. A bike none of whose tests is shared keeps its
    weight to the bit."""
    carriers: dict = {}
    for s in scored:
        for t in s["tests"]:
            carriers[_test_id(t)] = carriers.get(_test_id(t), 0) + 1
    for s in scored:
        if all(carriers[_test_id(t)] == 1 for t in s["tests"]):
            continue
        for t in s["tests"]:
            t["share"] = 1.0 / carriers[_test_id(t)]
        s["weight"] = bike_weight(s["tests"])
        s["share"] = s["weight"] / s["src_weight"]
    return scored


def scored_deltas(
    rows, rules=HEADLINE_RULES, timing="row", conditions="row", average=None
):
    """Bind + score swept rows under one rule set, one dict per matched bike:
    ``cluster``, ``delta_s`` (sim - published ET), ``weight``, ``src``,
    ``delta_trap_kmh`` (None without a published trap), ``fell_back``
    (``timing``: "row" = each benchmark row's own convention, "1ft" =
    everything at the 1-ft rollout) and ``conditions`` (the stated-conditions
    profile the first test was scored under, or None for the generic day;
    ``conditions="generic"`` scores every row on the generic day).

    A bike with several measured tests (``tests_for``) is scored against
    their source-weighted mean: each test is simulated under its own timing
    convention and stated conditions, ``delta_s`` is the weighted mean of
    the tests' errors, ``delta_trap_kmh`` that of the tests that print a
    speed, ``src_weight`` and ``src`` the heaviest test's (the first of them).
    ``weight`` is what the bike counts at: ``src_weight``, cut by ``share``
    when other bikes scored in the same call carry one of its tests (see
    ``share_tests``; headline averaging only, so the older comparisons keep
    one full vote per bound row). ``tests``
    lists each test's own ``key``, ``src``, ``weight``, ``tgt_et``,
    ``tgt_trap_kmh``, ``sim_et``, ``sim_trap_kmh``, ``delta_s``,
    ``delta_trap_kmh``, ``fell_back``, ``conditions`` and ``share``;
    ``n_tests`` counts them.

    Averaging is the headline's (metric version 4): ``average=None`` averages
    under the headline rules, each row's own timing and stated conditions,
    and scores the bound row alone for the generic day, the legacy rules and
    the uniform 1-ft timing, the pre-2026-12-09 comparisons that the epoch
    tuner reproduces. ``average=True`` or ``False`` forces either."""
    if average is None:
        average = conditions in _STATED and (rules, timing) == (HEADLINE_RULES, "row")
    bm = _bench_map()
    out = []
    for rec in rows:
        if rec.get("error") or rec.get("sim_et") is None:
            continue
        tests = tests_for(rec, bm, rules, average)
        if not tests:
            continue
        per = []
        for te, tt, src, w, key in tests:
            sim_et, sim_trap, fb, tag = _test_delta(
                rec, (te, tt, src, w, key), rules, timing, conditions
            )
            per.append(
                {
                    "key": key,
                    "src": src,
                    "weight": w,
                    "tgt_et": te,
                    "tgt_trap_kmh": tt,
                    "sim_et": sim_et,
                    "sim_trap_kmh": sim_trap,
                    "delta_s": sim_et - te,
                    "delta_trap_kmh": (
                        sim_trap - tt if tt and sim_trap is not None else None
                    ),
                    "fell_back": fb,
                    "conditions": tag,
                    "share": 1.0,
                }
            )
        w_et = sum(p["weight"] for p in per)
        # The bike counts in its class and in the headline at the weight of
        # its best-sourced test (the first of them when several tie), not at
        # the weight of whichever row happens to be bound first: a 0.7
        # magazine row ahead of a 1.0 instrumented second test used to
        # count the pair at 0.7 (metric version 6).
        lead = max(per, key=lambda p: p["weight"])
        trap = [p for p in per if p["delta_trap_kmh"] is not None]
        w_trap = sum(p["weight"] for p in trap)
        cl = cluster_for(
            rec["manufacturer"],
            rec["model"],
            rec["disp_cc"],
            rec["power_hp"],
            rec["stroke_type"],
            rec["category"],
            cylinders=rec.get("cylinders"),
        )
        out.append(
            {
                "manufacturer": rec["manufacturer"],
                "model": rec["model"],
                "year_from": rec.get("year_from"),
                "cluster": cl,
                "delta_s": sum(p["delta_s"] * p["weight"] for p in per) / w_et,
                "weight": lead["weight"],
                "src_weight": lead["weight"],
                "share": 1.0,
                "src": lead["src"],
                "delta_trap_kmh": (
                    sum(p["delta_trap_kmh"] * p["weight"] for p in trap) / w_trap
                    if trap
                    else None
                ),
                "fell_back": any(p["fell_back"] for p in per),
                "conditions": per[0]["conditions"],
                "n_tests": len(per),
                "tests": per,
            }
        )
    if average and COUNT_SHARED_TEST_ONCE:
        share_tests(out)
    return out


def score_rows(
    rows, rules=HEADLINE_RULES, timing="row", conditions="row", average=None
):
    """Bind + score swept rows under one rule set (``timing``: "row" = each
    benchmark row's own convention, "1ft" = everything at the 1-ft
    rollout; ``conditions``: "row" = each row under the conditions its
    source states, "generic" = every row on the generic day; ``average``:
    see ``scored_deltas``)."""
    by_cluster: dict = {}
    trap_by_cluster: dict = {}
    overall = []
    trap_overall = []
    scored = scored_deltas(rows, rules, timing, conditions, average)
    for s in scored:
        cl, d, w = s["cluster"], s["delta_s"], s["weight"]
        by_cluster.setdefault(cl, []).append((d, w, s["src"]))
        overall.append((d, w))
        if s["delta_trap_kmh"] is not None:
            trap_by_cluster.setdefault(cl, []).append((s["delta_trap_kmh"], w))
            trap_overall.append((s["delta_trap_kmh"], w))
    return {
        "binding_policy": RULES[rules][0],
        "timing": timing,
        "conditions": conditions,
        # tests (a bike can have several) run under their stated conditions
        "n_stated_conditions": sum(
            1 for s in scored for t in s["tests"] if t["conditions"]
        ),
        "n_timing_fallback": sum(s["fell_back"] for s in scored),
        "clusters": {cl: wstats(items) for cl, items in sorted(by_cluster.items())},
        "overall": wstats(overall),
        "trap_clusters": {
            cl: trap_wstats(items) for cl, items in sorted(trap_by_cluster.items())
        },
        "trap_overall": trap_wstats(trap_overall),
    }


def conditions_delta(rows):
    """The data-accurate vs generalised check: every row whose source states
    its conditions, scored both ways and grouped by profile. Per profile:
    ``stated`` and ``generic`` weighted ET stats and trap stats over the
    same rows, and ``test_day``: the stated day with the catalog's bike
    (differs from ``stated`` on rows whose tester weighed and dyno-tested
    the bike)."""
    stated = scored_deltas(rows, HEADLINE_RULES)
    # the same tests on the generic day, test by test
    generic = scored_deltas(
        rows, HEADLINE_RULES, conditions=CONDITIONS_GENERIC, average=True
    )
    day = scored_deltas(rows, HEADLINE_RULES, conditions=CONDITIONS_TEST_DAY)
    groups: dict = {}
    for bs, bg, bd in zip(stated, generic, day):
        # per test: a bike's tests can come from sources with other profiles
        for s, g, d in zip(bs["tests"], bg["tests"], bd["tests"]):
            if not s["conditions"]:
                continue
            groups.setdefault(s["conditions"], []).append((s, g, d))
            groups.setdefault("all rows with stated conditions", []).append((s, g, d))

    def both(pairs, idx):
        picked = [p[idx] for p in pairs]
        return {
            **wstats([(r["delta_s"], r["weight"] * r["share"]) for r in picked]),
            "trap": trap_wstats(
                [
                    (r["delta_trap_kmh"], r["weight"] * r["share"])
                    for r in picked
                    if r["delta_trap_kmh"] is not None
                ]
            ),
        }

    return {
        name: {
            "stated": both(pairs, 0),
            "test_day": both(pairs, 2),
            "generic": both(pairs, 1),
        }
        for name, pairs in sorted(groups.items())
    }


def report(state_dir, out_json):
    sd = Path(state_dir)
    rows = []
    for cf in sorted(sd.glob("chunk_*.json")):
        rows.extend(json.loads(cf.read_text()))
    # reference baselines
    from motoquant.defaults import gsxr1000_k5, hayabusa_gen1, yzfr1_4c8

    refs = {}
    for label, fn in [
        ("K5", gsxr1000_k5),
        ("R1", yzfr1_4c8),
        ("Hayabusa", hayabusa_gen1),
    ]:
        r = make_engine(fn()).run(use_adaptive_dt=False, max_time=26.0)
        refs[label] = round(float(r.time_quarter), 4)

    head = score_rows(rows, HEADLINE_RULES)
    out = {
        # When the report was written: motoquant/acc_reports.py ranks the
        # newest report by it (names stop sorting by date once two work
        # streams publish on the same day).
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "references": refs,
        "engine": engine_class().__name__,
        "n_bikes_swept": len(rows),
        "rules": HEADLINE_RULES,
        "clusters": head["clusters"],
        "overall": head["overall"],
        "trap_clusters": head["trap_clusters"],
        "trap_overall": head["trap_overall"],
        "by_rules": {name: score_rows(rows, name) for name in RULES},
        "timing_uniform_1ft": score_rows(rows, HEADLINE_RULES, timing="1ft"),
        # every row on the generic day (the headline until 2026-12), and the
        # rows with stated conditions scored both ways
        "conditions_generic": score_rows(
            rows, HEADLINE_RULES, conditions=CONDITIONS_GENERIC
        ),
        "conditions_delta": conditions_delta(rows),
    }
    Path(out_json).write_text(json.dumps(out, indent=1))
    print(
        json.dumps(
            {
                "references": refs,
                "engine": out["engine"],
                **{
                    name: {"overall": v["overall"], "trap": v["trap_overall"]}
                    for name, v in out["by_rules"].items()
                },
                "generic_day": {
                    "overall": out["conditions_generic"]["overall"],
                    "trap": out["conditions_generic"]["trap_overall"],
                },
            },
            indent=1,
        )
    )
    return 0


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "run":
        sys.exit(run_chunk(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 120))
    elif cmd == "report":
        sys.exit(report(sys.argv[2], sys.argv[3]))
