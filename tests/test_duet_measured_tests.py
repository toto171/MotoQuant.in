"""The measured tests applied from task 3 of the Duet pack (24 December 2026).

``scripts/duet_measured_tests.json`` lists every test the results label as
the right bike and year, with the two reads made for the results, what a
third read found, and what was done with it. These tests tie the file to the
benchmark tables: a scored test is a row with the printed figures, at its own
distance and under its publication's rule; a test that is not scored is not
a row; the rows the results showed to be another bike's are gone.

Write-up: reports/duet_measured_tests_2026_12.md.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

from scripts import sweep_lib
from scripts.benchmark_conditions import row_key
from scripts.validation_sweep import BENCHMARKS, SECOND_TESTS

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "scripts" / "duet_measured_tests.json").read_text("utf-8"))
TESTS = DATA["tests"]
SCORED = [t for t in TESTS if t["decision"] == "scored"]
MPH_TO_KMH = 1.609344


def _corpus():
    rows = {(*b, None) for b in BENCHMARKS}
    rows |= set(SECOND_TESTS)
    return rows


def test_the_file_covers_the_results():
    # 71 tests labelled the right bike and year, and the 2015 Versys 650
    # test the results filed under another catalog entry's years
    assert len(TESTS) == 72
    assert len({t["duet_row"] for t in TESTS}) == 72
    counts = {d: sum(t["decision"] == d for t in TESTS) for d in ("scored",)}
    # 2026-12-25: Motosprint's NS400R test scored in place of the summary
    # table figure the bike was scored on (31 -> 32, 34 -> 33)
    assert counts == {"scored": 32}
    assert sum(t["decision"] == "already_scored" for t in TESTS) == 7
    assert sum(t["decision"] == "not_scored" for t in TESTS) == 33
    for t in TESTS:
        assert t["rule"] in DATA["rules"], t["duet_row"]
        assert t["reason"].strip(), t["duet_row"]
        assert t["read_1"].strip() and t["read_2"].strip(), t["duet_row"]
        assert ("row" in t) == (t["decision"] == "scored"), t["duet_row"]
        # addresses that carry a licence plate stay out of the repository
        assert "voertuig" not in t["url"]


def test_every_scored_test_is_a_corpus_row():
    corpus = _corpus()
    for t in SCORED:
        if t.get("superseded_by"):
            # re-cited by a later batch (the RGV250's InMoto row is now
            # Motosprint's print of the same test, January 2027)
            continue
        r = t["row"]
        row = (
            r["manufacturer"],
            r["model"],
            r["year"],
            r["et"],
            r["trap_kmh"],
            r["source"],
            r["test_id"],
        )
        assert row in corpus, row
        assert (r["kind"] == "second_test") == (r["test_id"] is not None)
        if r["test_id"]:
            # a second test's id is in its label, as the other batches' are
            assert r["test_id"] in r["source"].lower(), row


def _printed_speed_kmh(text):
    m = re.search(r"([\d.,]+)\s*(mph|km/?h|kmph)", text, re.I)
    if not m:
        return None
    value = float(m.group(1).replace(",", "."))
    return value * MPH_TO_KMH if m.group(2).lower() == "mph" else value


@pytest.mark.parametrize("t", SCORED, ids=lambda t: f"row {t['duet_row']}")
def test_a_row_carries_the_printed_figures(t):
    r = t["row"]
    assert r["et"] == pytest.approx(float(t["printed"]["et_s"]), abs=1e-9)
    speed = _printed_speed_kmh(t["printed"]["speed"])
    if speed is None:
        assert r["trap_kmh"] == 0.0
    else:
        assert r["trap_kmh"] == pytest.approx(speed, abs=0.051)
    # timed over 400 m exactly when the source says so
    metric = t["printed"]["distance"].strip().lower() == "400 m"
    over_400 = sweep_lib.distance_for_source(r["source"]) == sweep_lib.DISTANCE_400M
    assert over_400 == metric, r["source"]
    assert "0-100" not in r["source"]


#: rule -> (allowed (weight, label) tiers, allowed (convention, basis))
_RULE_TIERS = {
    "insella": ({(1.0, "instrumented")}, {("first_motion", "onboard_logger")}),
    "indonesian_racelogic": (
        {(1.0, "instrumented")},
        {("first_motion", "device_default")},
    ),
    "zigwheels": (
        {(1.0, "instrumented"), (0.7, "magazine")},
        {("first_motion", "device_default")},
    ),
    "bennetts": ({(1.0, "instrumented")}, {("first_motion", "onboard_logger")}),
    "cycle_world": (
        {(0.7, "magazine")},
        {("rollout_1ft", "na_magazine"), ("rollout_1ft", "strip_beam")},
    ),
    "motorcycle_consumer_news": (
        {(1.0, "instrumented")},
        {("rollout_1ft", "na_magazine")},
    ),
    "italian_print": (
        {(1.0, "instrumented"), (0.7, "magazine")},
        {("rollout_1ft", "undocumented")},
    ),
    "young_machine": ({(0.7, "magazine")}, {("rollout_1ft", "undocumented")}),
}


@pytest.mark.parametrize("t", SCORED, ids=lambda t: f"row {t['duet_row']}")
def test_a_row_is_weighed_and_timed_by_its_publications_rule(t):
    src = t["row"]["source"]
    tiers, timings = _RULE_TIERS[t["rule"]]
    assert DATA["rules"][t["rule"]]["scored"] is True
    assert sweep_lib.source_quality(src) in tiers, src
    assert sweep_lib.timing_convention_meta(src) in timings, src
    low = src.lower()
    if t["rule"] == "zigwheels":
        # full weight only where the test's own page names the meter
        named = "vbox" in low
        assert (sweep_lib.source_weight(src) == 1.0) == named, src
        assert named == ("vbox" in t["timing_method"].lower() or "VBox" in t["reason"])
    if t["rule"] == "italian_print":
        assert (sweep_lib.source_weight(src) == 1.0) == ("nord electronic" in low)


def test_no_unscored_test_is_a_row():
    scored_rows = {
        (t["row"]["manufacturer"], t["row"]["model"], t["row"]["et"]) for t in SCORED
    }
    for b in list(BENCHMARKS) + [s[:6] for s in SECOND_TESTS]:
        # Dueruote names no timing device: recorded, never scored
        assert "dueruote" not in b[5].lower(), b
    assert DATA["rules"]["dueruote"]["scored"] is False
    dueruote = [t for t in TESTS if t["rule"] == "dueruote"]
    assert len(dueruote) == 18
    assert all(t["decision"] == "not_scored" for t in dueruote)
    # a test left out for a reason of its own is not in the tables under
    # another label either (same bike, same time)
    for t in TESTS:
        if t["decision"] != "not_scored" or not t["printed"]["et_s"]:
            continue
        key = (t["manufacturer"], t["model"], float(t["printed"]["et_s"]))
        assert key not in scored_rows, key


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


def test_the_gen3_hayabusa_trim_borrows_the_gen3_test_only():
    allowed = sweep_lib.SAME_PLATFORM_FALLBACKS[("suzuki", "hayabusa 25th anniversary")]
    assert allowed == frozenset({("hayabusa", 2021)})


def test_rows_shown_to_be_another_bikes_are_gone():
    # 12.96 s @ 99.15 mph is Motorcycle Consumer News's 2007 Versys 650 test
    assert not [b for b in BENCHMARKS if "versys 1000" in b[1].lower()]
    assert not [b for b in BENCHMARKS if b[3] == 12.96 and "versys" in b[1].lower()]
    # Cycle's 11.77 s was a Japanese RZV500R (the row's own cited source)
    assert not [b for b in BENCHMARKS if b[1] == "RD500LC" and b[3] == 11.77]
    # the estimates and aggregator copies the measured rows replaced
    gone = {
        ("BMW", "R 1250 GS", 2019, 11.30, 190),
        ("Bajaj", "Dominar 400", 2019, 13.20, 140),
        ("Bajaj", "Pulsar NS 200", 2017, 15.70, 130),
        ("Honda", "CB 300R", 2019, 15.10, 140),
        ("Suzuki", "Gixxer 250", 2019, 16.10, 126),
        ("Bajaj", "Pulsar F250", 2021, 15.00, 130),
        ("Honda", "RC30 (VFR750R)", 1989, 11.80, 0.0),
        ("Husqvarna", "701 Supermoto", 2018, 12.50, 0.0),
    }
    assert not gone & {b[:5] for b in BENCHMARKS}
    for label in ("zeroto60times aggregator (BMW list)", "FastestLaps + Mantra Racing"):
        assert not [b for b in BENCHMARKS if label in b[5]]


def test_bennetts_and_the_indian_team_have_their_own_source_lines():
    fam = sweep_lib.source_family
    by_rule = {}
    for t in SCORED:
        by_rule.setdefault(t["rule"], set()).add(fam(t["row"]["source"]))
    assert by_rule["zigwheels"] == {"ZigWheels and BikeDekho"}
    assert by_rule["bennetts"] == {"Bennetts BikeSocial"}
    assert by_rule["insella"] == {"inSella"}
    assert by_rule["cycle_world"] == {"Cycle World"}
    # a figure derived from one of these outlets stays an estimate
    assert fam("DERIVED (0-100 ~10.3s x1.6 BS6, BikeDekho)") == (
        "estimates and aggregators"
    )
