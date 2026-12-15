#!/usr/bin/env python3
"""tune_known_conditions_2026_12.py — class retune on the conditions-aware
benchmark, weighted toward runs whose conditions are known (2026-12).

Since 2026-12 a benchmark row is simulated the way its source says the test
was run (``scripts/benchmark_conditions.json``): the venue's altitude, the
publisher's own correction, the tester's weight and, for the bikes Sport
Rider weighed and ran on its dyno, the test bike's own weight and power.
This script asks whether any class parameter should move now that those
mismatches are out of the comparison, and answers with cross-validation
rather than with the in-sample optimum.

Objective, per class (the published sweep's rows, weights and scoring)::

    J = w|d|_ET + 0.01 s/(km/h) x w|d|_trap

with a row's source weight multiplied by ``KNOWN_WEIGHT`` (3) when its
source states its conditions: such a row says more about the model, and less
about an unknown test day, than a row simulated on the generic day.

Candidates, per class: the shipped parameters; every single-parameter change
on the grids below; and the best single change combined with every value of
each other parameter (forward selection, two parameters at most).

Selection: grouped 5-fold cross-validation (bikes sharing a benchmark row
stay together), repeated ``REPEATS`` times. In each fold the candidate with
the lowest training objective (plus a small penalty per changed parameter)
is scored on the held-out rows, and the shipped parameters are scored on the
same rows. A class moves only if the held-out gain is larger than
``MIN_GAIN_S`` and than twice its spread over the repeats, the class has at
least ``MIN_ROWS`` rows in ``MIN_GROUPS`` groups, and the change holds in
every group of tests: rows are grouped by the conditions they were run under
(each stated-conditions profile, and the generic day), and no group of
``MIN_GROUP_ROWS`` or more may get worse by more than ``GROUP_TOLERANCE_S``.
The last rule is what separates a property of the class from the offset of
one tester's era: cross-validation cannot, because every fold has the same
mix of testers.

``scan`` repeats the measurement for the one universal launch constant
(``constants.LAUNCH_WHEELIE_CONTROL``). Changing it moves the pinned
reference times, so the scan only reports.

Usage:
  python scripts/tune_known_conditions_2026_12.py tune OUT_JSON
  python scripts/tune_known_conditions_2026_12.py scan OUT_JSON
"""

from __future__ import annotations

import json
import logging
import multiprocessing as mp
import random
import statistics
import sys
import time
import warnings
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
logging.getLogger("motoquant").setLevel(logging.ERROR)
warnings.filterwarnings("ignore")

from motoquant import category_profiles as cp  # noqa: E402
from scripts.benchmark_conditions import load_conditions  # noqa: E402
from scripts.phys_weighted_sweep import HEADLINE_RULES  # noqa: E402
from scripts.tune_cluster_knobs import (  # noqa: E402
    CLUSTER_TO_TAG,
    _sim_one,
    build_matches,
)

LAM = 0.01  # s per km/h, as in scripts/tune_epoch_2026_10_24.py
KNOWN_WEIGHT = 3.0
FOLDS = 5
REPEATS = 40
MIN_ROWS = 8
MIN_GROUPS = 6
MIN_GAIN_S = 0.005
MIN_GROUP_ROWS = 5
GROUP_TOLERANCE_S = 0.01
COMPLEXITY_PENALTY_S = 0.002  # per changed parameter, in the selection only
DNF_ET_S = 30.0

GRIDS = {
    "mu_peak_scale": [round(0.85 + 0.05 * k, 2) for k in range(9)],
    "wheelie_margin": [round(0.85 + 0.05 * k, 2) for k in range(7)],
    "parasitic_mult": [round(0.7 + 0.1 * k, 1) for k in range(7)],
    "launch_rpm_factor": [None, 0.5, 0.6, 0.7, 0.8],
}
KNOBS = tuple(GRIDS)
LAUNCH_SCAN = [round(0.70 + 0.02 * k, 2) for k in range(11)]


def shipped(tag: str) -> dict:
    prof = cp._PROFILES[tag]
    return {k: getattr(prof, k) for k in KNOBS}


def _task(args):
    """Simulate one class's rows under one parameter set (and, for the
    launch scan, one launch constant). Returns ``[(et, trap) | None, ...]``."""
    tag, theta, rows, launch = args
    if launch is not None:
        import motoquant.physics as physics

        physics.LAUNCH_WHEELIE_CONTROL = launch
    over = {tag: theta} if tag is not None else {}
    return [
        _sim_one((i, rollout, over, key, strip, src))[1]
        for i, rollout, key, strip, src in rows
    ]


def _rows_of(matches):
    return [
        (m["i"], m["rollout_m"], m["conditions_row"], m["strip_trap"], m["source"])
        for m in matches
    ]


def _residuals(matches, sims):
    """Per row: (|dET|, |dTrap| or None, dET, dTrap or None)."""
    out = []
    for m, s in zip(matches, sims):
        if s is None:
            out.append(
                (DNF_ET_S - m["target_et"], None, DNF_ET_S - m["target_et"], None)
            )
            continue
        d = s[0] - m["target_et"]
        dt = (s[1] - m["target_trap"]) if m["target_trap"] else None
        out.append((abs(d), None if dt is None else abs(dt), d, dt))
    return out


def objective(res, weights, idx=None):
    idx = range(len(res)) if idx is None else idx
    w_et = sum(weights[j] for j in idx) or 1e-9
    et = sum(weights[j] * res[j][0] for j in idx) / w_et
    tr_idx = [j for j in idx if res[j][1] is not None]
    w_tr = sum(weights[j] for j in tr_idx)
    trap = sum(weights[j] * res[j][1] for j in tr_idx) / w_tr if w_tr else 0.0
    return et + LAM * trap


def plain_stats(res, matches, idx=None):
    """The published sweep's statistics (source weights only)."""
    idx = list(range(len(res)) if idx is None else idx)
    if not idx:
        return None
    w = [matches[j]["weight"] for j in idx]
    tot = sum(w)
    tr = [(matches[j]["weight"], res[j]) for j in idx if res[j][1] is not None]
    wt = sum(a for a, _ in tr)
    return {
        "n": len(idx),
        "mean_abs_et_s": round(sum(a * res[j][0] for a, j in zip(w, idx)) / tot, 4),
        "bias_et_s": round(sum(a * res[j][2] for a, j in zip(w, idx)) / tot, 4),
        "mean_abs_trap_kmh": round(sum(a * r[1] for a, r in tr) / wt, 2)
        if wt
        else None,
        "bias_trap_kmh": round(sum(a * r[3] for a, r in tr) / wt, 2) if wt else None,
    }


def _changed(theta, base):
    return sum(theta[k] != base[k] for k in KNOBS)


def _label(theta, base):
    diff = {k: theta[k] for k in KNOBS if theta[k] != base[k]}
    return diff or "shipped"


def _folds(groups, seed):
    names = sorted(set(groups))
    random.Random(seed).shuffle(names)
    fold_of = {g: n % FOLDS for n, g in enumerate(names)}
    return [[j for j, g in enumerate(groups) if fold_of[g] == f] for f in range(FOLDS)]


def tune_class(pool, cluster, tag, matches):
    base = shipped(tag)
    rows = _rows_of(matches)
    weights = [
        m["weight"] * (KNOWN_WEIGHT if m["conditions_row"] else 1.0) for m in matches
    ]
    groups = [
        m["conditions_row"] or f"{m['target_et']}|{m['target_trap']}|{m['source']}"
        for m in matches
    ]
    known = [j for j, m in enumerate(matches) if m["conditions_row"]]
    conditions = load_conditions()
    test_groups: dict = {}
    for j, m in enumerate(matches):
        name = (
            conditions[m["conditions_row"]].tag
            if m["conditions_row"]
            else "generic day"
        )
        test_groups.setdefault(name, []).append(j)

    def evaluate(thetas):
        sims = pool.map(_task, [(tag, t, rows, None) for t in thetas])
        return [_residuals(matches, s) for s in sims]

    singles = [{**base, k: v} for k in KNOBS for v in GRIDS[k] if v != base[k]]
    cands = [base, *singles]
    res = evaluate(cands)
    full = [objective(r, weights) for r in res]
    best_single = min(range(1, len(cands)), key=lambda c: full[c])
    first = next(k for k in KNOBS if cands[best_single][k] != base[k])
    pairs = [
        {**cands[best_single], k: v}
        for k in KNOBS
        if k != first
        for v in GRIDS[k]
        if v != base[k]
    ]
    cands += pairs
    res += evaluate(pairs)
    full = [objective(r, weights) for r in res]
    penalty = [COMPLEXITY_PENALTY_S * _changed(c, base) for c in cands]

    out = {
        "tag": tag,
        "n_rows": len(matches),
        "n_groups": len(set(groups)),
        "n_stated_conditions": len(known),
        "shipped": {"parameters": base, **plain_stats(res[0], matches)},
        "shipped_stated": plain_stats(res[0], matches, known),
        "candidates": len(cands),
    }
    pick = min(range(len(cands)), key=lambda c: full[c] + penalty[c])
    out["in_sample_best"] = {
        "change": _label(cands[pick], base),
        "objective_gain_s": round(full[0] - full[pick], 4),
        **plain_stats(res[pick], matches),
    }
    out["in_sample_best_stated"] = plain_stats(res[pick], matches, known)
    if len(matches) < MIN_ROWS or len(set(groups)) < MIN_GROUPS:
        out["decision"] = "keep"
        out["why"] = (
            f"too thin to fit ({len(matches)} rows in {len(set(groups))} groups)"
        )
        return out

    gains = []
    for rep in range(REPEATS):
        held_new = held_old = 0.0
        w_tot = 0.0
        for test in _folds(groups, 20261208 + rep):
            if not test:
                continue
            held = set(test)
            train = [j for j in range(len(matches)) if j not in held]
            c = min(
                range(len(cands)),
                key=lambda c: objective(res[c], weights, train) + penalty[c],
            )
            wf = sum(weights[j] for j in test)
            held_new += wf * objective(res[c], weights, test)
            held_old += wf * objective(res[0], weights, test)
            w_tot += wf
        gains.append((held_old - held_new) / w_tot)
    gain = statistics.mean(gains)
    se = statistics.stdev(gains)
    out["cross_validated"] = {
        "held_out_gain_s": round(gain, 4),
        "spread_over_repeats_s": round(se, 4),
        "repeats": REPEATS,
        "folds": FOLDS,
    }
    by_group = {}
    worse = []
    for name, idx in sorted(test_groups.items()):
        a = plain_stats(res[0], matches, idx)
        b = plain_stats(res[pick], matches, idx)
        by_group[name] = {
            "n": len(idx),
            "shipped_mean_abs_et_s": a["mean_abs_et_s"],
            "best_mean_abs_et_s": b["mean_abs_et_s"],
        }
        if (
            len(idx) >= MIN_GROUP_ROWS
            and b["mean_abs_et_s"] > a["mean_abs_et_s"] + GROUP_TOLERANCE_S
        ):
            worse.append(name)
    out["in_sample_best_by_test_group"] = by_group
    if pick == 0:
        out["decision"], out["why"] = "keep", "the shipped parameters are the optimum"
    elif gain <= MIN_GAIN_S or gain <= 2.0 * se:
        out["decision"] = "keep"
        out["why"] = (
            f"held-out gain {gain:+.4f} s (spread {se:.4f}) is not distinguishable "
            "from picking noise"
        )
    elif worse:
        out["decision"] = "keep"
        out["why"] = (
            "it fits one group of tests at another's expense: worse on "
            + ", ".join(worse)
        )
    else:
        out["decision"] = "move"
        out["why"] = f"held-out gain {gain:+.4f} s (spread {se:.4f})"
        out["selected"] = {k: cands[pick][k] for k in KNOBS}
    return out


def _by_cluster(matches):
    by: dict = {}
    for m in matches:
        by.setdefault(m["cluster"], []).append(m)
    return by


def cmd_tune(out_json):
    matches = build_matches(HEADLINE_RULES)
    by = _by_cluster(matches)
    report = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "objective": f"w|d|_ET + {LAM} s/(km/h) x w|d|_trap; rows with stated "
        f"conditions weigh x{KNOWN_WEIGHT:g}",
        "grids": GRIDS,
        "rule": f"move only if the held-out gain exceeds {MIN_GAIN_S} s and twice "
        f"its spread over {REPEATS} repeats of grouped {FOLDS}-fold "
        f"cross-validation, with at least {MIN_ROWS} rows in {MIN_GROUPS} groups, "
        f"and no group of {MIN_GROUP_ROWS} or more tests run under the same "
        f"conditions gets worse by more than {GROUP_TOLERANCE_S} s",
        "n_rows": len(matches),
        "n_stated_conditions": sum(1 for m in matches if m["conditions_row"]),
        "clusters": {},
    }
    with mp.Pool(4) as pool:
        for cluster in sorted(by):
            tag = CLUSTER_TO_TAG.get(cluster)
            if tag is None:
                continue
            r = tune_class(pool, cluster, tag, by[cluster])
            report["clusters"][cluster] = r
            print(
                f"{cluster:22s} n={r['n_rows']:3d} stated={r['n_stated_conditions']:2d} "
                f"shipped {r['shipped']['mean_abs_et_s']:.4f} "
                f"best {r['in_sample_best']['change']} "
                f"({r['in_sample_best']['mean_abs_et_s']:.4f}) -> {r['decision']}: {r['why']}",
                flush=True,
            )
    report["moved"] = {
        c: r["selected"]
        for c, r in report["clusters"].items()
        if r["decision"] == "move"
    }
    Path(out_json).write_text(json.dumps(report, indent=1) + "\n", encoding="utf-8")


def cmd_scan(out_json):
    matches = build_matches(HEADLINE_RULES)
    rows = _rows_of(matches)
    chunks = [list(range(k, len(rows), 8)) for k in range(8)]
    known = [j for j, m in enumerate(matches) if m["conditions_row"]]
    measured = [
        j
        for j in known
        if "wheel_power_hp" in load_conditions()[matches[j]["conditions_row"]].settings
    ]
    out = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "constant": "motoquant.constants.LAUNCH_WHEELIE_CONTROL",
        "shipped": 0.80,
        "scan": {},
    }
    with mp.Pool(4, maxtasksperchild=1) as pool:
        for v in LAUNCH_SCAN:
            parts = pool.map(
                _task, [(None, {}, [rows[j] for j in ch], v) for ch in chunks]
            )
            sims: list = [None] * len(rows)
            for ch, part in zip(chunks, parts):
                for j, s in zip(ch, part):
                    sims[j] = s
            res = _residuals(matches, sims)
            out["scan"][f"{v:.2f}"] = {
                "all": plain_stats(res, matches),
                "stated_conditions": plain_stats(res, matches, known),
                "measured_bike": plain_stats(res, matches, measured),
            }
            a = out["scan"][f"{v:.2f}"]
            print(
                f"{v:.2f}  all {a['all']['mean_abs_et_s']:.4f} ({a['all']['bias_et_s']:+.4f})"
                f"  stated {a['stated_conditions']['mean_abs_et_s']:.4f}"
                f" ({a['stated_conditions']['bias_et_s']:+.4f})"
                f"  measured bike {a['measured_bike']['mean_abs_et_s']:.4f}"
                f" ({a['measured_bike']['bias_et_s']:+.4f})",
                flush=True,
            )
    Path(out_json).write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 2 or argv[0] not in ("tune", "scan"):
        print(__doc__)
        return 2
    (cmd_tune if argv[0] == "tune" else cmd_scan)(argv[1])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
