"""Accuracy tracking over time (scripts/accuracy_tracker.py, INVARIANTS I10).

Pins:

* the summary statistics (weighted |error|, bias, within-0.10/0.20 counts,
  per-class split) on synthetic rows;
* the comparison rules: what counts as a regression (beyond the overall /
  class / trap tolerances, lost coverage, new simulation failures) and what
  counts as an unrecorded change;
* ``check`` and ``update`` exit codes and files, driven through ``main``;
* the end-to-end measurement on a slice of the real catalog equals
  ``phys_weighted_sweep.score_rows`` on the same swept rows (the published
  sweep's own numbers, not a re-implementation);
* the committed baseline is consistent with the history, the pinned
  reference times and the current class taxonomy.
"""

from __future__ import annotations

import copy
import json
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scripts import accuracy_tracker as at  # noqa: E402


def _row(cluster, delta, weight=1.0, trap=None):
    return {
        "cluster": cluster,
        "delta_s": delta,
        "weight": weight,
        "src": "test",
        "delta_trap_kmh": trap,
        "fell_back": False,
    }


def _summary(rows=None):
    rows = rows or [
        _row("other", 0.30, 1.0, 5.0),
        _row("other", -0.10, 0.5, -3.0),
        _row("litre-sport-600-1000", 0.05, 1.0, 2.0),
        _row("litre-sport-600-1000", -0.15, 0.7),
    ]
    return at.summarize(rows, 10, 0, {"K5": 10.0798}, "NativeEngine")


def test_summarize_weights_and_counts():
    s = _summary()
    o = s["overall"]
    assert o["n"] == 4
    assert o["w_sum"] == 3.2
    # (0.30*1 + 0.10*0.5 + 0.05*1 + 0.15*0.7) / 3.2
    assert o["w_mean_abs"] == round((0.30 + 0.05 + 0.05 + 0.105) / 3.2, 4)
    assert o["w_bias"] == round((0.30 - 0.05 + 0.05 - 0.105) / 3.2, 4)
    assert o["within_0_10"] == 2 and o["within_0_20"] == 3
    # trap only over rows that have a published trap
    assert o["trap_w_mean_abs_kmh"] == round((5.0 + 1.5 + 2.0) / 2.5, 2)
    assert set(s["clusters"]) == {"other", "litre-sport-600-1000"}
    assert s["clusters"]["other"]["n"] == 2
    assert s["clusters"]["other"]["w_mean_abs"] == round(0.35 / 1.5, 4)
    assert s["metric_version"] == at.METRIC_VERSION


def test_weighted_sums_do_not_depend_on_the_interpreter():
    # Python 3.12 made sum() of floats compensated. These weights (the
    # entry-200-300 class on 16 Dec 2026: reviewed shares x source weights)
    # sum to 11.495000000000001 with plain addition (3.11, CI) and to
    # 11.495 compensated (3.12+): 11.5 against 11.49 at two decimals, which
    # failed the accuracy gate on CI only. The stats use math.fsum, exact on
    # every interpreter.
    weights = [0.19 * 0.1, 0.87 * 0.1, 0.91 * 0.1, 0.098, 0.1, 0.1] + [1.0] * 11
    plain = 0.0
    for w in weights:
        plain += w
    assert round(plain, 2) == 11.5  # what 3.11's sum() gives
    items = [(0.1, w) for w in weights]
    assert at._wstats(items)["w_sum"] == 11.49
    from scripts import phys_weighted_sweep as pws

    assert pws.wstats(items)["w_sum"] == 11.49


def test_compare_identical_is_clean():
    s = _summary()
    assert at.compare(s, copy.deepcopy(s)) == ([], [])


def test_compare_overall_regression_beyond_tolerance():
    base = _summary()
    cur = copy.deepcopy(base)
    cur["overall"]["w_mean_abs"] += at.OVERALL_TOL_S + 0.0005
    reg, ch = at.compare(base, cur)
    assert any("overall ET error" in r for r in reg)
    assert ch


def test_compare_small_worsening_is_a_change_not_a_regression():
    base = _summary()
    cur = copy.deepcopy(base)
    cur["overall"]["w_mean_abs"] += at.OVERALL_TOL_S / 2
    reg, ch = at.compare(base, cur)
    assert reg == []
    assert any("w_mean_abs" in c for c in ch)


def test_compare_class_regression_and_improvement():
    base = _summary()
    worse = copy.deepcopy(base)
    worse["clusters"]["other"]["w_mean_abs"] += at.CLASS_TOL_S + 0.001
    reg, _ = at.compare(base, worse)
    assert any("class other" in r for r in reg)

    better = copy.deepcopy(base)
    better["clusters"]["other"]["w_mean_abs"] -= 0.05
    reg, ch = at.compare(base, better)
    assert reg == [] and any("class other" in c for c in ch)


def test_compare_coverage_failures_and_trap():
    base = _summary()
    cur = copy.deepcopy(base)
    cur["overall"]["n"] -= 1
    assert any("coverage" in r for r in at.compare(base, cur)[0])

    cur = copy.deepcopy(base)
    cur["n_sim_failures"] = 1
    assert any("fail to simulate" in r for r in at.compare(base, cur)[0])

    cur = copy.deepcopy(base)
    cur["overall"]["trap_w_mean_abs_kmh"] += at.TRAP_TOL_KMH + 0.05
    assert any("trap" in r for r in at.compare(base, cur)[0])


def test_compare_new_and_removed_classes_are_changes():
    base = _summary()
    rows = [
        _row("adventure", 0.30, 1.0, 5.0),
        _row("other", -0.10, 0.5, -3.0),
        _row("litre-sport-600-1000", 0.05, 1.0, 2.0),
        _row("litre-sport-600-1000", -0.15, 0.7),
    ]
    cur = _summary(rows)
    reg, ch = at.compare(base, cur)
    assert any("new class adventure" in c for c in ch)
    # 'other' keeps existing with one row; its error moved
    assert any("class other" in c for c in ch)


def test_compare_metric_version_change_asks_for_update():
    base = _summary()
    cur = copy.deepcopy(base)
    cur["metric_version"] = base["metric_version"] + 1
    reg, ch = at.compare(base, cur)
    assert reg == [] and any("metric version" in c for c in ch)


@pytest.fixture
def tmp_tracker(tmp_path, monkeypatch):
    """Point the tracker at temp files and a fake measurement."""
    monkeypatch.setattr(at, "BASELINE_PATH", tmp_path / "baseline.json")
    monkeypatch.setattr(at, "HISTORY_PATH", tmp_path / "history.jsonl")
    state = {"summary": _summary()}
    monkeypatch.setattr(at, "measure", lambda **kw: copy.deepcopy(state["summary"]))
    return tmp_path, state


def test_update_then_check_round_trip(tmp_tracker):
    tmp, state = tmp_tracker
    assert at.main(["update", "--note", "first"]) == 0
    assert json.loads((tmp / "baseline.json").read_text()) == state["summary"]
    hist = at.read_history(tmp / "history.jsonl")
    assert len(hist) == 1 and hist[0]["note"] == "first"
    assert at.main(["check"]) == 0
    # an unchanged update records nothing
    assert at.main(["update", "--note", "again"]) == 0
    assert len(at.read_history(tmp / "history.jsonl")) == 1


def test_check_fails_on_unrecorded_improvement(tmp_tracker):
    tmp, state = tmp_tracker
    at.main(["update", "--note", "first"])
    state["summary"]["overall"]["w_mean_abs"] -= 0.01
    assert at.main(["check"]) == 1
    assert at.main(["update", "--note", "better"]) == 0
    assert at.main(["check"]) == 0
    assert len(at.read_history(tmp / "history.jsonl")) == 2


def test_update_refuses_regression_without_reason(tmp_tracker):
    tmp, state = tmp_tracker
    at.main(["update", "--note", "first"])
    state["summary"]["clusters"]["other"]["w_mean_abs"] += 0.05
    assert at.main(["check"]) == 1
    assert at.main(["update", "--note", "worse"]) == 1
    assert len(at.read_history(tmp / "history.jsonl")) == 1
    assert at.main(["update", "--note", "worse", "--allow-regression", "why"]) == 0
    hist = at.read_history(tmp / "history.jsonl")
    assert hist[-1]["regression_accepted"] == "why"
    assert at.main(["check"]) == 0


def test_update_requires_a_note(tmp_tracker):
    _, state = tmp_tracker
    at.main(["update", "--note", "first"])
    state["summary"]["overall"]["w_mean_abs"] -= 0.01
    assert at.main(["update"]) == 1


def test_check_writes_summary_markdown(tmp_tracker, tmp_path):
    at.main(["update", "--note", "first"])
    md = tmp_path / "summary.md"
    out = tmp_path / "measured.json"
    assert at.main(["check", "--summary-md", str(md), "--out", str(out)]) == 0
    text = md.read_text()
    assert "Simulation accuracy" in text and "`other`" in text
    assert json.loads(out.read_text())["overall"]["n"] == 4


def test_measure_matches_published_sweep_on_a_slice():
    """Production path: the tracker's numbers on real catalog bikes equal
    phys_weighted_sweep.score_rows on the same swept records."""
    from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES
    from scripts import phys_weighted_sweep as pws

    bm = pws._bench_map()
    picked = []
    for spec in ALL_KNOWN_BIKES:
        rec = {
            "manufacturer": spec.manufacturer,
            "model": spec.model_name,
            "year_from": spec.year_from,
            "year_to": spec.year_to,
        }
        if pws.bind(rec, bm) is not None:
            picked.append(spec)
        if len(picked) == 8:
            break
    assert len(picked) == 8
    got = at.measure(specs=picked)
    rows = [pws.sweep_bike(i, s) for i, s in enumerate(picked)]
    want = pws.score_rows(rows)
    assert got["overall"]["n"] == want["overall"]["n"] == 8
    assert got["overall"]["w_mean_abs"] == want["overall"]["w_mean_abs"]
    assert got["overall"]["w_bias"] == want["overall"]["w_bias"]
    for cl, st in want["clusters"].items():
        assert got["clusters"][cl]["w_mean_abs"] == st["w_mean_abs"]
        assert got["clusters"][cl]["n"] == st["n"]
    assert got["references"]["K5"] == 10.0798


def test_committed_baseline_is_consistent():
    from scripts.check_baselines import BASELINES
    from scripts.sweep_with_clusters import TAG_TO_CLUSTER

    base = at.load_baseline()
    assert base["metric_version"] == at.METRIC_VERSION
    pins = {
        "K5": BASELINES["GSX-R 1000 K5"][1],
        "R1": BASELINES["YZF-R1 4C8"][1],
        "Hayabusa": BASELINES["Hayabusa Gen1"][1],
    }
    for k, v in pins.items():
        assert base["references"][k] == round(v, 4)
    assert set(base["clusters"]) <= set(TAG_TO_CLUSTER.values())
    assert sum(c["n"] for c in base["clusters"].values()) == base["overall"]["n"]
    hist = at.read_history()
    assert hist, "reports/accuracy/history.jsonl is empty"
    last = hist[-1]
    assert last["overall"] == base["overall"]
    assert {k: v["w_mean_abs"] for k, v in last["clusters"].items()} == {
        k: v["w_mean_abs"] for k, v in base["clusters"].items()
    }
    dates = [h["date"] for h in hist]
    assert dates == sorted(dates)


# ── the noise floor each class is aimed at (owner decision 2026-12-10) ─────


def _bike(cluster, deltas, weights=None):
    """A scored bike with one test per delta (weights default 1.0)."""
    weights = weights or [1.0] * len(deltas)
    tests = [{"delta_s": d, "weight": w} for d, w in zip(deltas, weights)]
    W = sum(weights)
    return {
        **_row(cluster, sum(d * w for d, w in zip(deltas, weights)) / W, weights[0]),
        "tests": tests,
    }


def test_pass_noise_is_the_spread_between_one_bikes_tests():
    # the sim's own error (+0.5) is common to both tests and cancels
    scored = [_bike("c", [0.5 + 0.1, 0.5 - 0.1]), _bike("c", [0.2, 0.2])]
    sd, n = at.pass_noise(scored)
    assert n == 2
    # pair differences 0.2 and 0.0: sqrt((0.04 + 0) / 2 / 2)
    assert sd == pytest.approx(0.1)
    assert at.pass_noise([_bike("c", [0.3])]) == (None, 0)
    # a test that is not measured says nothing about measured passes
    assert at.pass_noise([_bike("c", [0.3, -0.3], [1.0, 0.5])]) == (None, 0)


def test_two_tests_lower_a_bikes_floor_by_root_two():
    one = at.bike_floor(_bike("c", [0.1]), 0.15)
    two = at.bike_floor(_bike("c", [0.1, 0.0]), 0.15)
    assert one == pytest.approx(0.15 * (2 / 3.141592653589793) ** 0.5)
    assert two == pytest.approx(one / 2**0.5)
    # a bike scored against an estimate has no floor
    assert at.bike_floor(_bike("c", [0.1], [0.5]), 0.15) is None


def test_a_class_needs_measured_rows_for_a_floor():
    measured = [_bike("c", [d]) for d in (0.2, -0.1, 0.3, -0.2)]
    got = at.class_floor(measured, 0.15)
    assert got["measured_n"] == 4 and got["measured_share"] == 1.0
    assert got["floor_s"] == round(0.15 * (2 / 3.141592653589793) ** 0.5, 4)
    assert got["gap_s"] == round(got["measured_w_mean_abs"] - got["floor_s"], 4)
    # mostly estimates: the error is the rows' own noise, so no floor
    thin = measured[:3] + [_bike("c", [0.4], [0.5]) for _ in range(3)]
    assert at.class_floor(thin, 0.15)["floor_s"] is None
    assert at.class_floor(measured[:3], 0.15)["floor_s"] is None
    assert at.class_floor(measured, None)["floor_s"] is None


def test_the_summary_reports_each_class_against_its_floor():
    rows = [_bike("c", [0.3, 0.1])] + [_bike("c", [d]) for d in (0.2, -0.1, 0.25)]
    s = at.summarize(rows, 10, 0, {"K5": 10.0798}, "NativeEngine")
    # one pair, 0.2 apart: sqrt(0.2 ** 2 / 2)
    assert s["noise_floor"]["pass_noise_sd_s"] == pytest.approx(0.1414, abs=1e-4)
    assert s["clusters"]["c"]["floor_s"] is not None
    table = at.table_md(s, s)
    assert "Noise floor (s)" in table and "Gap (s)" in table


def test_the_committed_baseline_carries_the_floors():
    base = at.load_baseline()
    assert base["noise_floor"]["n_pairs"] > 0
    assert base["clusters"]["litre-sport-600-1000"]["floor_s"] is not None
    assert base["clusters"]["litre-sport-600-1000"]["floor_term_s"] is not None
    term = base["noise_floor"]["source_period"]
    assert term["n_pairs"] == base["noise_floor"]["n_pairs"]
    # every kept term was checked held out on enough shared bikes
    for p in term["offsets_s"]:
        c = term["candidates"][p]
        assert c["kept"] and c["shared_bikes"] >= at.TERM_MIN_SHARED
        assert c["held_out_with_s"] < c["held_out_without_s"]


# ── the floor with a source-period term (coordinator request 2026-12-15) ───


def _src_test(src, delta, weight=1.0, conditions=None):
    return {"src": src, "delta_s": delta, "weight": weight, "conditions": conditions}


def _multi(cluster, tests):
    W = sum(t["weight"] for t in tests)
    return {
        **_row(cluster, sum(t["delta_s"] * t["weight"] for t in tests) / W),
        "tests": tests,
    }


def test_a_tests_year_and_source_period_come_from_its_label():
    assert at.test_year("Sport Rider 6/04, CBR1000RR ('04)") == 2004
    assert at.test_year("Cycle World May 1994 (timing-strip)") == 1994
    assert at.test_year("Cycle World Issue 3 2022 (Nightster comparison)") == 2022
    assert at.test_year("MotoStatz (Dragy, stock)") is None
    sp = at.source_period
    assert sp({"src": "Sport Rider 7/09 (Cycle World sportbike-...)"}) == (
        "Sport Rider to 2010"
    )
    assert sp({"src": "Sport Rider 8/13, Ninja 300 ('13)"}) == "Sport Rider 2011-14"
    assert sp({"src": "Sport Rider 9/15, YZF-R3 ('15)"}) == "Sport Rider 2015+"
    assert sp({"src": "Cycle World 7/15 (2015 YZF-R1 road test)"}) == (
        "Cycle World to 2016"
    )
    assert sp({"src": "Cycle World web 12/18 (Ninja H2 SX SE)"}) == "Cycle World 2017+"
    # a family without eras is one period
    assert sp({"src": "inSella instrumented 0-400 m test (Italy, 2019 bike)"}) == (
        "inSella"
    )


def _paired(n, offset, other="Sport Rider 6/04", period_src="inSella test"):
    """n bikes, each with a large sim error of its own, tested once in a
    reference period and once in a period that reads ``offset`` apart."""
    return [
        _multi(
            "c",
            [
                _src_test(other, 0.5 * k - 1.0),
                _src_test(period_src, 0.5 * k - 1.0 + offset),
            ],
        )
        for k in range(n)
    ]


def test_an_offset_comes_from_the_differences_within_each_bike():
    # the bikes' own errors (-1.0 .. +1.0 s) cancel; only the -0.3 s shift
    # between the two tests of each bike is the offset
    scored = _paired(5, -0.3)
    term, offsets_of = at.source_period_term(scored)
    assert term["candidates"]["inSella"]["shared_bikes"] == 5
    assert term["candidates"]["inSella"]["offset_alone_s"] == pytest.approx(-0.3)
    # only the offsets' differences mean anything
    off = offsets_of(0)
    assert off["inSella"] - off.get("Sport Rider to 2010", 0.0) == pytest.approx(-0.3)
    # an exact offset leaves no pair noise once it is taken out
    assert term["pass_noise_sd_s"] == pytest.approx(0.0, abs=1e-9)


def test_a_period_shared_by_too_few_bikes_has_no_term():
    term, _ = at.source_period_term(_paired(at.TERM_MIN_SHARED - 1, -0.3))
    assert term["offsets_s"] == {}
    assert "inSella" not in term["candidates"]


def test_a_period_whose_offset_does_not_hold_out_is_dropped():
    # the shifts are +-0.3 s around zero: fitted without each bike, the
    # offset points the wrong way for that bike
    scored = [
        _multi(
            "c",
            [_src_test("Sport Rider 6/04", 0.0), _src_test("inSella t", 0.3 * s)],
        )
        for s in (1, -1, 1, -1, 1, -1)
    ]
    term, _ = at.source_period_term(scored)
    c = term["candidates"]["inSella"]
    assert not c["kept"] and c["held_out_with_s"] > c["held_out_without_s"]
    assert term["offsets_s"] == {}


def test_a_class_floor_with_the_term():
    sd = 0.15
    one = [_multi("c", [_src_test("inSella t", d)]) for d in (0.2, -0.1, 0.3, -0.2)]
    # one source-period: the plain floor at the given noise
    got = at.class_floor_with_term(one, sd, [{"inSella": -0.4}] * 4)
    assert got["floor_term_s"] == round(0.15 * (2 / 3.141592653589793) ** 0.5, 4)
    assert got["gap_term_s"] == round(0.2 - got["floor_term_s"], 4)
    # two periods 0.4 s apart: no single level fits both, so the floor rises
    two = one[:2] + [
        _multi("c", [_src_test("Sport Rider 6/04", d)]) for d in (0.3, -0.2)
    ]
    mixed = at.class_floor_with_term(two, sd, [{"inSella": -0.4}] * 4)
    assert mixed["floor_term_s"] > got["floor_term_s"] + 0.05
    # no offsets: the plain floor
    assert at.class_floor_with_term(two, sd, [{}] * 4) == got
    # too few measured rows: no floor
    assert at.class_floor_with_term(one[:3], sd, [{}] * 3)["floor_term_s"] is None


# ── the headline by source (coordinator request 2026-12-15) ────────────────


def test_source_family_names_the_publisher():
    from scripts.sweep_lib import source_family

    assert (
        source_family(
            "inSella instrumented 0-400 m test, Leane-Suchy GPS (Italy, 2024 bike)"
        )
        == "inSella"
    )
    # Sport Rider's labels cite Cycle World's archive page
    assert (
        source_family(
            "Sport Rider 7/07 (Cycle World sportbike-performance-numbers, timing-strip)"
        )
        == "Sport Rider"
    )
    assert source_family("Cycle World 3/08 (road test)") == "Cycle World"
    # a figure derived from a magazine's test is an estimate, not its test
    assert (
        source_family("GSX-S1000 platform 10.64s (Sport Rider 1/16)")
        == "estimates and aggregators"
    )
    assert source_family("DERIVED (0-100 x 1.6)") == "estimates and aggregators"
    assert source_family("Otomotif Racelogic instrumented 402m") == "Indonesian press"
    assert source_family("a source nobody listed") == "other"
    assert source_family(None) == "other"


def _test(src, delta, weight=1.0):
    return {"src": src, "delta_s": delta, "weight": weight}


def test_the_headline_is_also_reported_without_each_source():
    ins = "inSella instrumented 0-400 m test"
    cw = "Cycle World 3/08 (road test)"
    sr = "Sport Rider 7/07 (timing-strip)"

    def bike(*tests):
        W = sum(t["weight"] for t in tests)
        return {
            **_row("c", sum(t["delta_s"] * t["weight"] for t in tests) / W),
            "src": tests[0]["src"],
            "tests": list(tests),
        }

    scored = [
        bike(_test(ins, -0.3), _test(cw, 0.1)),
        bike(_test(ins, -0.2)),
        bike(_test(sr, 0.1, 0.7)),
    ]
    by = at.source_breakdown(scored)
    assert by["inSella"]["n_tests"] == 2
    assert by["inSella"]["w_bias"] == -0.25
    # without inSella: the first bike keeps its Cycle World test, the
    # second has no other test and drops out
    wo = by["inSella"]["without"]
    assert wo["n"] == 2
    assert wo["w_mean_abs"] == 0.1 and wo["w_bias"] == 0.1
    # without Cycle World every bike stays, the first on its inSella test
    assert by["Cycle World"]["without"]["n"] == 3
    s = at.summarize(scored, 3, 0, {"K5": 10.0798}, "NativeEngine")
    assert s["by_source"] == by
    table = at.source_table_md(s)
    assert "| inSella | 2 |" in table and "2 of 3" in table
    entry = at.history_entry(s, "note")
    assert entry["by_source"]["inSella"]["without_n"] == 2


def test_the_committed_baseline_reports_each_source():
    base = at.load_baseline()
    by = base["by_source"]
    assert sum(v["n_tests"] for v in by.values()) >= base["overall"]["n"]
    assert by["inSella"]["without"]["n"] < base["overall"]["n"]
    last = at.read_history()[-1]
    assert (
        last["by_source"]["inSella"]["without_w_mean_abs"]
        == (by["inSella"]["without"]["w_mean_abs"])
    )


def _ptest(src, delta, et, weight=1.0, trap=None, tgt_trap=None, conditions=None):
    return {
        "src": src,
        "delta_s": delta,
        "weight": weight,
        "tgt_et": et,
        "delta_trap_kmh": trap,
        "tgt_trap_kmh": tgt_trap,
        "conditions": conditions,
    }


def _pbike(model, *tests):
    W = sum(t["weight"] for t in tests)
    return {
        "manufacturer": "M",
        "model": model,
        "year_from": 2020,
        **_row("c", sum(t["delta_s"] * t["weight"] for t in tests) / W),
        "src": tests[0]["src"],
        "tests": list(tests),
    }


def test_tests_are_pooled_by_engine_platform_net_of_source_offsets(monkeypatch):
    ins = "inSella instrumented 0-400 m test"
    cw = "Cycle World 3/08 (road test)"
    monkeypatch.setattr(at, "PLATFORM_OFFSET_MIN_TESTS", 3)
    scored = [
        # engine A: both bikes slow, one on inSella and one on Cycle World
        _pbike("a1", _ptest(ins, 0.4, 11.6)),
        _pbike("a2", _ptest(cw, 0.5, 11.5, trap=-2.0, tgt_trap=200.0)),
        # engine B: one magazine row bound to two bikes counts once
        _pbike("b1", _ptest(ins, -0.6, 12.0)),
        _pbike("b2", _ptest(ins, -0.6, 12.0)),
        # engine C: one test only, not ranked
        _pbike("c1", _ptest(cw, 0.9, 10.0)),
        # an estimate does not count
        _pbike("a3", _ptest("DERIVED (0-100 x 1.6)", 2.0, 12.0, weight=0.1)),
    ]
    platforms = {
        ("M", m, 2020): m[0].upper() for m in ("a1", "a2", "a3", "b1", "b2", "c1")
    }
    by = at.platform_breakdown(scored, platforms, noise_sd=0.15)
    # inSella has 3 tests (its offset -0.2667 is taken out); Cycle World 2 (kept)
    assert by["offsets_s"] == {"inSella": -0.2667}
    names = [p["platform"] for p in by["platforms"]]
    assert names == ["A"]  # B has one independent test, C one test
    a = by["platforms"][0]
    assert a["n_bikes"] == 2 and a["n_tests"] == 2 and a["bikes_same_sign"] == 2
    assert a["w_bias"] == pytest.approx((0.4 + 0.2667 + 0.5) / 2, abs=1e-4)
    assert a["trap_pct"] == -1.0
    # spread of the two tests is below one pass's noise: the floor is used
    assert a["z"] == pytest.approx(a["w_bias"] / (0.15 / 2**0.5), abs=0.01)


def test_sport_riders_2000_ft_era_is_its_own_offset_group():
    sr = "Sport Rider 7/07 (timing-strip)"
    assert at.offset_group({"src": sr, "conditions": "sport-rider-hpcc"}) == (
        "Sport Rider (2,000 ft era)"
    )
    assert at.offset_group({"src": sr, "conditions": "sport-rider-fontana"}) == (
        "Sport Rider"
    )


def test_the_summary_and_history_carry_the_platforms_that_stand_out(monkeypatch):
    cw = "Cycle World 3/08 (road test)"
    monkeypatch.setattr(at, "PLATFORM_OFFSET_MIN_TESTS", 99)
    scored = [
        _pbike("a1", _ptest(cw, 0.6, 11.6)),
        _pbike("a2", _ptest(cw, 0.7, 11.5)),
        _pbike("b1", _ptest(cw, 0.05, 12.0)),
        _pbike("b2", _ptest(cw, -0.05, 12.1)),
    ]
    platforms = {("M", m, 2020): m[0].upper() for m in ("a1", "a2", "b1", "b2")}
    s = at.summarize(scored, 4, 0, {"K5": 10.0798}, "NativeEngine", platforms=platforms)
    assert [p["platform"] for p in s["by_platform"]["platforms"]] == ["A", "B"]
    assert "| A | 2 (2) | 2 | +0.650 |" in at.platform_table_md(s)
    assert "| B |" not in at.platform_table_md(s)
    entry = at.history_entry(s, "note")
    assert [p["platform"] for p in entry["by_platform"]] == ["A"]
    # no platform map, no block (synthetic summaries stay as they were)
    assert "by_platform" not in at.summarize(scored, 4, 0, {}, "NativeEngine")


def test_the_committed_baseline_ranks_engine_platforms():
    base = at.load_baseline()
    plat = base["by_platform"]["platforms"]
    assert len(plat) >= 20
    assert all(p["n_tests"] >= at.PLATFORM_MIN_TESTS for p in plat)
    zs = [abs(p["z"] or 0.0) for p in plat]
    assert zs == sorted(zs, reverse=True)
    assert "inSella" in base["by_platform"]["offsets_s"]


def test_platforms_are_named_with_the_catalogs_spelling_of_the_maker():
    from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES

    names = set(at.platforms_of(ALL_KNOWN_BIKES).values())
    assert any(n.startswith("BMW ") for n in names)
    assert not any(n.startswith("Bmw ") for n in names)
