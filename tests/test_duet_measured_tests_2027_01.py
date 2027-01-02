"""Duet's January 2027 measured tests (round-1 batch A, round-2 2-1 to 2-5a).

``scripts/duet_measured_tests_2027_01.json`` lists every test Duet returned
for these tasks, its two reads, and what was done with it. These tests tie
the file to the benchmark tables: a scored test is a row with the printed
figures, weighed and timed by its publication's rule; a test that is not
scored is not a row; the held rows the results showed to be wrong are
changed or gone.

Write-up: reports/duet_measured_tests_2027_01.md.
"""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

import pytest

from scripts import sweep_lib
from scripts.benchmark_conditions import row_key
from scripts.validation_sweep import BENCHMARKS, SECOND_TESTS

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads(
    (ROOT / "scripts" / "duet_measured_tests_2027_01.json").read_text("utf-8")
)
TESTS = DATA["tests"]
SCORED = [t for t in TESTS if t["decision"] == "scored"]
MPH_TO_KMH = 1.609344
_QM = 402.336  # a quarter mile, the default distance


def _corpus():
    rows = {(*b, None) for b in BENCHMARKS}
    rows |= set(SECOND_TESTS)
    return rows


def _as_tuple(r):
    return (
        r["manufacturer"],
        r["model"],
        r["year"],
        r["et"],
        r["trap_kmh"],
        r["source"],
        r["test_id"],
    )


def test_the_counts_are_pinned():
    assert len(TESTS) == 368
    assert Counter(t["decision"] for t in TESTS) == {
        "not_scored": 225,
        "scored": 95,
        "same_test": 28,
        "already_scored": 11,
        "recited": 9,
    }
    kinds = Counter(t["row"]["kind"] for t in SCORED)
    assert kinds == {"benchmark": 10, "second_test": 85}


def test_every_scored_test_is_a_corpus_row():
    corpus = _corpus()
    for t in SCORED:
        r = t["row"]
        assert _as_tuple(r) in corpus, _as_tuple(r)
        assert (r["kind"] == "second_test") == (r["test_id"] is not None)
        if r["test_id"]:
            assert r["test_id"] in r["source"].lower(), r
    keys = [
        row_key(
            t["row"]["manufacturer"],
            t["row"]["model"],
            t["row"]["year"],
            t["row"]["test_id"],
        )
        for t in SCORED
    ]
    assert len(keys) == len(set(keys))


@pytest.mark.parametrize("t", SCORED, ids=lambda t: t["duet_id"])
def test_a_row_carries_the_printed_time(t):
    r = t["row"]
    printed = float(t["printed"]["et_s"])
    if "1-ft rollout" in r["source"]:
        # Cycle World 7/24 prints both; the row is its 1-ft rollout figure
        assert r["et"] < printed
    else:
        assert r["et"] == pytest.approx(printed, abs=1e-9)
    assert "0-100" not in r["source"]


#: rule -> allowed (weight, label) tiers, (convention, basis), distances
_RULE_TIERS = {
    "insella": (
        {(1.0, "instrumented")},
        {("first_motion", "onboard_logger")},
        {sweep_lib.DISTANCE_400M},
    ),
    "indonesian_racelogic": (
        {(1.0, "instrumented")},
        {("first_motion", "device_default")},
        {_QM},
    ),
    "zigwheels": (
        {(1.0, "instrumented")},
        {("first_motion", "device_default")},
        {_QM},
    ),
    "bennetts": (
        {(1.0, "instrumented")},
        {("first_motion", "onboard_logger")},
        {_QM},
    ),
    "cycle_world": (
        {(0.7, "magazine")},
        {("rollout_1ft", "na_magazine"), ("rollout_1ft", "label")},
        {_QM},
    ),
    "motorcycle_consumer_news": (
        {(1.0, "instrumented")},
        {("rollout_1ft", "na_magazine")},
        {_QM},
    ),
    "motorcyclist_us": (
        {(0.7, "magazine")},
        {("rollout_1ft", "na_magazine")},
        {_QM},
    ),
    "italian_print": (
        {(0.7, "magazine")},
        {("rollout_1ft", "undocumented")},
        {sweep_lib.DISTANCE_400M},
    ),
    "moto_it": (
        {(0.7, "magazine")},
        {("rollout_1ft", "undocumented")},
        {sweep_lib.DISTANCE_400M},
    ),
    "moto_greece": (
        {(0.7, "magazine")},
        {("rollout_1ft", "undocumented")},
        {sweep_lib.DISTANCE_400M},
    ),
    "young_machine": (
        {(0.7, "magazine")},
        {("rollout_1ft", "undocumented")},
        {sweep_lib.DISTANCE_400M},
    ),
    "mcn_uk": (
        {(0.7, "magazine")},
        {("rollout_1ft", "undocumented")},
        {_QM},
    ),
    "bike_india": (
        {(0.7, "magazine")},
        {("rollout_1ft", "undocumented")},
        {_QM},
    ),
    "motostatz": (
        {(1.0, "instrumented")},
        {("rollout_1ft", "device_default_reported")},
        {_QM},
    ),
}


@pytest.mark.parametrize("t", SCORED, ids=lambda t: t["duet_id"])
def test_a_row_is_weighed_and_timed_by_its_publications_rule(t):
    src = t["row"]["source"]
    tiers, timings, distances = _RULE_TIERS[t["rule"]]
    assert DATA["rules"][t["rule"]]["scored"] is True
    assert sweep_lib.source_quality(src) in tiers, src
    assert sweep_lib.timing_convention_meta(src) in timings, src
    assert sweep_lib.distance_for_source(src) in distances, src
    if t["rule"] == "zigwheels":
        # full weight only where the test's own page names the meter
        assert "vbox" in src.lower()


def test_unscored_rules_score_nothing():
    for t in TESTS:
        if not DATA["rules"][t["rule"]]["scored"]:
            assert t["decision"] != "scored", t["duet_id"]


def test_no_unscored_test_is_a_row():
    rows = {(b[0], b[1], b[3]) for b in BENCHMARKS} | {
        (s[0], s[1], s[3]) for s in SECOND_TESTS
    }
    scored = {
        (t["row"]["manufacturer"], t["row"]["model"], t["row"]["et"]) for t in SCORED
    }
    for t in TESTS:
        if t["decision"] != "not_scored" or t["rule"] in ("none", "other_version"):
            continue
        if t["duet_id"] == "2-3#70":
            # the FZ1 '09 line repeats the '06 test's figures, which are scored
            continue
        try:
            et = float(str(t["printed"]["et_s"]).split()[0])
        except (ValueError, IndexError):
            continue  # no time printed
        key = (t["manufacturer"], t["model"], et)
        assert key not in scored, (t["duet_id"], key)
        # no Racebox-timed test is a row under its own name
        if t["rule"] == "racebox":
            assert key not in rows, (t["duet_id"], key)


def test_the_held_rows_were_changed():
    corpus = _corpus()
    names = {(r[0], r[1], r[2]) for r in corpus}
    for c in DATA["row_changes"]:
        mfr, model, year = c["row"]
        was = c["was"]
        was_year = was[3] if len(was) > 3 else year
        assert (mfr, model, was_year, was[0], was[1], was[2], None) not in corpus, c
        if c["change"] == "removed":
            assert (mfr, model, year) not in names, c
        else:
            et, trap, src = c["now"]
            assert (mfr, model, year, et, trap, src, None) in corpus, c
    # the Corner Speed 990 RC R figure is an estimate, weighed as one
    rc = next(b for b in BENCHMARKS if b[:2] == ("KTM", "990 RC R"))
    assert sweep_lib.source_weight(rc[5]) == pytest.approx(0.1)


def test_every_scored_row_scores_a_catalog_bike_in_its_years():
    from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES
    from scripts import phys_weighted_sweep as pws

    bm = pws._bench_map()
    scored = set()
    for s in ALL_KNOWN_BIKES:
        rec = {
            "manufacturer": s.manufacturer,
            "model": s.model_name,
            "year_from": s.year_from,
            "year_to": s.year_to,
        }
        for test in pws.tests_for(rec, bm):
            scored.add(test[4])
    want = {
        row_key(
            t["row"]["manufacturer"],
            t["row"]["model"],
            t["row"]["year"],
            t["row"]["test_id"],
        )
        for t in SCORED
    }
    assert sorted(want - scored) == []


def test_performance_index_rows_carry_the_test_bikes_weight_and_power():
    from scripts import benchmark_conditions as bc

    rows = {
        row_key(r["manufacturer"], r["model"], r["year"], r.get("test_id")): r
        for r in json.loads(
            (ROOT / "scripts" / "benchmark_conditions.json").read_text("utf-8")
        )["rows"]
    }
    for t in SCORED:
        if t["rule"] != "motorcycle_consumer_news":
            continue
        r = t["row"]
        cond = rows[row_key(r["manufacturer"], r["model"], r["year"], r["test_id"])]
        lb = float(t["printed"]["weight"])
        assert cond["set"]["bike_wet_mass_kg"] == pytest.approx(
            lb * 0.45359237, abs=0.051
        )
        assert cond["set"]["wheel_power_hp"] == float(t["printed"]["rear_wheel_hp"])
        assert r["trap_kmh"] == pytest.approx(
            float(t["printed"]["speed"].split()[0]) * MPH_TO_KMH, abs=0.051
        )
    assert bc  # the module the rows feed
