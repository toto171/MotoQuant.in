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
Rows whose source states nothing keep the generic day. A strip-timed row's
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
    TRAP_STRIP_66FT,
    bind_benchmark_for_record,
    build_bench_map,
    rollout_m_for_source,
    sim_et_for_convention,
    sim_trap_for_convention,
    source_quality_legacy,
    source_weight,  # noqa: F401  (canonical classifier; re-exported)
    timing_convention,
    trap_66ft_kmh,
    trap_convention,
)
from scripts.sweep_with_clusters import cluster_for
from scripts.validation_sweep import BENCHMARKS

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


def bind(rec, bm, rules=HEADLINE_RULES, with_key=False):
    """Bind one swept record to a benchmark under ``rules``.

    Returns ``(tgt_et, tgt_trap, src, weight)`` or ``None``; with
    ``with_key=True`` the bound row's identity
    (``benchmark_conditions.row_key``) follows as a fifth item.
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
    if with_key:
        return (te, tt, src, wfn(src), row_key(bmfr, bmodel, byear))
    return (te, tt, src, wfn(src))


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
    hit = bind(rec, _BENCH_MAP, HEADLINE_RULES, with_key=True)
    if hit is None:
        return {}
    _te, _tt, src, _w, key = hit
    cond = load_conditions().get(key)
    if cond is None:
        return {}

    def run(c):
        cfg = apply_to_config(spec_to_bike_config(spec), c)
        r = make_engine(cfg).run(
            use_adaptive_dt=False, max_time=26.0, rollout_m=rollout_m_for_source(src)
        )
        if not r.finished_quarter:
            return None
        trap = float(r.speed_quarter * 3.6)
        if trap_convention(src) == TRAP_STRIP_66FT:
            trap = trap_66ft_kmh(r) or trap
        return publish(float(r.time_quarter), trap, c)

    full = run(cond)
    if full is None:
        return {}
    out = {
        "conditions_row": key,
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
    """ET weighted stats over ``(delta_s, weight, ...)`` tuples."""
    if not items:
        return {}
    W = sum(w for _, w, *_ in items) or 1e-9
    return {
        "n": len(items),
        "w_sum": round(W, 2),
        "w_mean_abs": round(sum(abs(d) * w for d, w, *_ in items) / W, 4),
        "w_bias": round(sum(d * w for d, w, *_ in items) / W, 4),
        "raw_mean_abs": round(statistics.mean([abs(d) for d, *_ in items]), 4),
    }


def trap_wstats(items):
    """Trap weighted stats (km/h) over ``(delta_kmh, weight)`` tuples."""
    if not items:
        return {}
    W = sum(w for _, w in items) or 1e-9
    return {
        "n": len(items),
        "w_mean_abs_kmh": round(sum(abs(d) * w for d, w in items) / W, 2),
        "w_bias_kmh": round(sum(d * w for d, w in items) / W, 2),
        "raw_mean_abs_kmh": round(statistics.mean([abs(d) for d, _ in items]), 2),
    }


def scored_sim_et(rec, src, timing="row"):
    """``(sim_et, fell_back)`` — the record's sim ET under the row's timing
    convention (``timing="row"``) or always the default 1-ft run
    (``timing="1ft"``). A first-motion row on a record without the
    rollout-0 run falls back to ``sim_et`` with ``fell_back=True``."""
    if timing == "1ft":
        return rec["sim_et"], False
    et = sim_et_for_convention(rec, src)
    if et is None:
        return rec["sim_et"], timing_convention(src) != "rollout_1ft"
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
    """``(sim_et, sim_trap_kmh, tag)`` of the record's run under its
    benchmark's stated conditions, or ``None`` when that run does not
    apply: generic scoring was asked for, the sweep stored no such run, the
    run was made for another row (the binding changed since the sweep), or
    the question is the legacy rules or the uniform 1-ft timing, which
    reproduce older reports."""
    if conditions not in _STATED or rules != HEADLINE_RULES or timing != "row":
        return None
    if rec.get("sim_et_conditions") is None or rec.get("conditions_row") != key:
        return None
    if conditions == CONDITIONS_TEST_DAY and rec.get("sim_et_test_day") is not None:
        return (
            rec["sim_et_test_day"],
            rec.get("sim_trap_kmh_test_day"),
            rec.get("conditions"),
        )
    return (
        rec["sim_et_conditions"],
        rec.get("sim_trap_kmh_conditions"),
        rec.get("conditions"),
    )


def scored_deltas(rows, rules=HEADLINE_RULES, timing="row", conditions="row"):
    """Bind + score swept rows under one rule set, one dict per matched row:
    ``cluster``, ``delta_s`` (sim - published ET), ``weight``, ``src``,
    ``delta_trap_kmh`` (None without a published trap), ``fell_back``
    (``timing``: "row" = each benchmark row's own convention, "1ft" =
    everything at the 1-ft rollout) and ``conditions`` (the stated-conditions
    profile the row was scored under, or None for the generic day;
    ``conditions="generic"`` scores every row on the generic day)."""
    bm = _bench_map()
    out = []
    for rec in rows:
        if rec.get("error") or rec.get("sim_et") is None:
            continue
        hit = bind(rec, bm, rules, with_key=True)
        if hit is None:
            continue
        te, tt, src, w, key = hit
        sim_et, fell_back = scored_sim_et(rec, src, timing)
        # The headline reads a strip-timed row's speed the way the strip
        # did. Generic scoring, the legacy rules and the uniform 1-ft timing
        # are the pre-2026-12 comparison: speed at the line.
        if conditions in _STATED and (rules, timing) == (HEADLINE_RULES, "row"):
            sim_trap = sim_trap_for_convention(rec, src)
        else:
            sim_trap = rec.get("sim_trap_kmh")
        tag = None
        stated = conditions_sim(rec, key, rules, timing, conditions)
        if stated is not None:
            sim_et, sim_trap, tag = stated
            fell_back = False
        cl = cluster_for(
            rec["manufacturer"],
            rec["model"],
            rec["disp_cc"],
            rec["power_hp"],
            rec["stroke_type"],
            rec["category"],
            cylinders=rec.get("cylinders"),
        )
        dt = None
        if tt and sim_trap is not None:
            dt = sim_trap - tt
        out.append(
            {
                "manufacturer": rec["manufacturer"],
                "model": rec["model"],
                "year_from": rec.get("year_from"),
                "cluster": cl,
                "delta_s": sim_et - te,
                "weight": w,
                "src": src,
                "delta_trap_kmh": dt,
                "fell_back": fell_back,
                "conditions": tag,
            }
        )
    return out


def score_rows(rows, rules=HEADLINE_RULES, timing="row", conditions="row"):
    """Bind + score swept rows under one rule set (``timing``: "row" = each
    benchmark row's own convention, "1ft" = everything at the 1-ft
    rollout; ``conditions``: "row" = each row under the conditions its
    source states, "generic" = every row on the generic day)."""
    by_cluster: dict = {}
    trap_by_cluster: dict = {}
    overall = []
    trap_overall = []
    scored = scored_deltas(rows, rules, timing, conditions)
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
        "n_stated_conditions": sum(1 for s in scored if s["conditions"]),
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
    generic = scored_deltas(rows, HEADLINE_RULES, conditions=CONDITIONS_GENERIC)
    day = scored_deltas(rows, HEADLINE_RULES, conditions=CONDITIONS_TEST_DAY)
    groups: dict = {}
    for s, g, d in zip(stated, generic, day):
        if not s["conditions"]:
            continue
        groups.setdefault(s["conditions"], []).append((s, g, d))
        groups.setdefault("all rows with stated conditions", []).append((s, g, d))

    def both(pairs, idx):
        picked = [p[idx] for p in pairs]
        return {
            **wstats([(r["delta_s"], r["weight"]) for r in picked]),
            "trap": trap_wstats(
                [
                    (r["delta_trap_kmh"], r["weight"])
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
