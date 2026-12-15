#!/usr/bin/env python3
"""Engine-family outlier review of the measured tests. Simulates.

``scripts/benchmark_review.py`` judges estimates and owner runs against the
measured corpus without running the engine, and never holds a measured
test. Two measured tests of one machine can still disagree by far more than
one pass's noise: the OtoRider MT-15 test (19.6 s) and Otomotif's (17.3 s)
are 2.3 s apart. With one test per bike nothing shows which one is wrong;
with several tests of the same engine in different bikes it does.

The rule:

* Bikes are grouped by engine: manufacturer, bore and stroke to the nearest
  millimetre, cylinder count and stroke type (``engine_signature``). The
  MT-15, YZF-R15 V3/V4, R15M and XSR155 share one group; the YZF-R15 V2's
  57.3 mm bore puts it in another.
* Each bike is simulated the way the published sweep does
  (``phys_weighted_sweep.sweep_bike``: its own mass, gearing, drag and each
  test's timing and stated conditions), so a test's *residual* (sim minus
  test) carries the bikes' differences and leaves the test.
* A group needs ``MIN_TESTS`` independent measured tests (source weight 0.7
  or more, one pass printed twice counted once, a row scored on two bikes
  of the group counted once at its mean residual).
* A test's *deviation* is its residual minus the median residual of the
  other tests of its group. The spread is the robust standard deviation of
  every deviation in every group (1.4826 x median absolute deviation). It
  is wider than the pass noise of one bike (``accuracy_tracker.pass_noise``)
  because it also carries what the catalog gets wrong per bike (drag,
  gearing, power), which differs between bikes of one engine.
* A test more than ``K`` spreads from the others is *held*: it is listed in
  the ``outliers`` part of ``scripts/benchmark_holds.json`` with the
  evidence, and ``sweep_lib`` leaves that one row out of binding and
  scoring. The bike keeps its other tests; a bike whose only test is held
  has no benchmark until another measured test arrives.

The cut was chosen on the whole corpus before it was enabled
(``reports/platform_outliers_2026_12.md``): at 4 to 5 times the pass noise
(0.7 to 0.9 s) it also held tests nothing else contradicts, so it is set on
the group spread instead.

``scripts/check_benchmark_review.py`` keeps the file equal to what this
module computes (row ids only: the residuals move with every catalog edit).
It runs this review only on the Rust core unless asked, and CI runs it in
the accuracy workflow, which builds the core.
"""

from __future__ import annotations

import math
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.phys_weighted_sweep import (  # noqa: E402
    ALL_KNOWN_BIKES,
    AVERAGE_MIN_WEIGHT,
    HEADLINE_RULES,
    _bench_map,
    scored_deltas,
    sweep_bike,
    tests_for,
)
from scripts.sweep_lib import row_holds_suspended  # noqa: E402

#: Hold a test whose deviation exceeds this many group spreads.
K = 5.0
#: A group needs this many independent measured tests.
MIN_TESTS = 3
#: 1.4826 x MAD estimates a normal standard deviation.
MAD_TO_SD = 1.4826


def _nearest_mm(x: float) -> int:
    return int(math.floor(float(x) + 0.5))


def engine_signature(spec):
    """``(manufacturer, bore mm, stroke mm, cylinders, stroke type)`` of a
    catalog spec, or ``None`` when the catalog lacks bore or stroke."""
    bore = getattr(spec, "bore_mm", None)
    stroke = getattr(spec, "stroke_mm", None)
    cyl = getattr(spec, "cylinders", None)
    if not bore or not stroke or not cyl:
        return None
    return (
        (spec.manufacturer or "").lower(),
        _nearest_mm(bore),
        _nearest_mm(stroke),
        int(cyl),
        int(getattr(spec, "stroke_type", 4) or 4),
    )


def describe_signature(sig) -> str:
    mfr, bore, stroke, cyl, st = sig
    kind = {1: "single", 2: "twin", 3: "triple", 4: "four"}.get(cyl, f"{cyl}-cylinder")
    two = " two-stroke" if st == 2 else ""
    return f"{mfr.title()} {bore} x {stroke} mm{two} {kind}"


def _rec(spec) -> dict:
    return {
        "manufacturer": spec.manufacturer,
        "model": spec.model_name,
        "year_from": spec.year_from,
        "year_to": spec.year_to,
    }


def _bike(spec) -> str:
    return f"{spec.manufacturer} {spec.model_name} ({spec.year_from})"


def collect(specs=None) -> dict:
    """``signature -> {row_id: {"residuals": [(bike, s)], "et": s, "src": label}}``
    for every engine group with at least ``MIN_TESTS`` measured tests, every
    test simulated with no outlier hold in force."""
    specs = list(ALL_KNOWN_BIKES if specs is None else specs)
    bm = _bench_map()
    with row_holds_suspended():
        members: dict = {}
        for i, spec in enumerate(specs):
            sig = engine_signature(spec)
            if sig is None:
                continue
            tests = [
                t
                for t in tests_for(_rec(spec), bm, HEADLINE_RULES)
                if t[3] >= AVERAGE_MIN_WEIGHT
            ]
            if not tests:
                continue
            m = members.setdefault(sig, {"specs": [], "rows": set()})
            m["specs"].append((i, spec))
            m["rows"].update(f"{t[4]} @ {float(t[0]):.2f}" for t in tests)
        groups: dict = {}
        for sig, m in members.items():
            if len(m["rows"]) < MIN_TESTS:
                continue
            rows: dict = {}
            for i, spec in m["specs"]:
                rec = sweep_bike(i, spec)
                if rec.get("error") or rec.get("sim_et") is None:
                    continue
                for scored in scored_deltas([rec], HEADLINE_RULES):
                    for p in scored["tests"]:
                        if p["weight"] < AVERAGE_MIN_WEIGHT:
                            continue
                        rid = f"{p['key']} @ {float(p['tgt_et']):.2f}"
                        r = rows.setdefault(
                            rid, {"residuals": [], "et": p["tgt_et"], "src": p["src"]}
                        )
                        r["residuals"].append((_bike(spec), float(p["delta_s"])))
            if len(rows) >= MIN_TESTS:
                groups[sig] = rows
    return groups


def deviations(groups: dict) -> list[dict]:
    """One entry per test of every group: its residual (mean over the
    group's bikes it is scored on), the median of the others' and the
    deviation between the two."""
    out = []
    for sig, rows in groups.items():
        res = {
            rid: statistics.fmean(s for _b, s in r["residuals"])
            for rid, r in rows.items()
        }
        for rid, r in rows.items():
            others = {o: v for o, v in res.items() if o != rid}
            med = statistics.median(others.values())
            out.append(
                {
                    "row": rid,
                    "signature": sig,
                    "bikes": sorted({b for b, _s in r["residuals"]}),
                    "et_s": r["et"],
                    "src": r["src"],
                    "residual_s": res[rid],
                    "others": others,
                    "others_median_s": med,
                    "deviation_s": res[rid] - med,
                }
            )
    return out


def spread(devs: list[dict]) -> float | None:
    if not devs:
        return None
    return MAD_TO_SD * statistics.median(abs(d["deviation_s"]) for d in devs)


def reason(d: dict, sd: float) -> str:
    n = len(d["others"])
    side = "quicker" if d["deviation_s"] < 0 else "slower"
    return (
        f"{d['et_s']:.2f} s: the sim is {abs(d['deviation_s']):.2f} s {side} "
        f"on this test than on the median of the {n} other measured tests of "
        f"the same engine ({describe_signature(d['signature'])}), "
        f"{abs(d['deviation_s']) / sd:.1f} spreads of {sd:.3f} s (cut {K:g})"
    )


def flag(devs: list[dict], k: float = K) -> tuple[float | None, dict]:
    """The spread and the held tests (row id -> reason and evidence)."""
    sd = spread(devs)
    held = {}
    if sd:
        for d in devs:
            if abs(d["deviation_s"]) > k * sd:
                held[d["row"]] = {
                    "reason": reason(d, sd),
                    "bikes": d["bikes"],
                    "residual_s": round(d["residual_s"], 3),
                    "others_s": {
                        o: round(v, 3) for o, v in sorted(d["others"].items())
                    },
                }
    return sd, dict(sorted(held.items()))


def review(specs=None, k: float = K) -> dict:
    """``{"spread_s", "k", "deviations", "held"}``; ``held`` maps a row id
    to its reason and evidence."""
    devs = deviations(collect(specs))
    sd, held = flag(devs, k)
    return {"spread_s": sd, "k": k, "deviations": devs, "held": held}


def main(argv: list[str]) -> int:
    n = int(argv[argv.index("--list") + 1]) if "--list" in argv else 20
    res = review()
    devs = sorted(res["deviations"], key=lambda d: -abs(d["deviation_s"]))
    sd = res["spread_s"] or float("nan")
    groups = {d["signature"] for d in devs}
    print(
        f"{len(groups)} engine groups with {MIN_TESTS}+ measured tests, "
        f"{len(devs)} tests; spread {sd:.3f} s, cut {K:g} x = {K * sd:.2f} s"
    )
    for d in devs[:n]:
        mark = "HOLD" if d["row"] in res["held"] else "    "
        print(
            f"{mark} {d['deviation_s']:+.2f} s ({d['deviation_s'] / sd:+.1f}) "
            f"{d['row']}  [{', '.join(d['bikes'])}]  {d['src'][:70]}"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
