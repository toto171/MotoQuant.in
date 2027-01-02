"""A bike is scored against the weighted mean of its separately timed tests.

One magazine pass carries about 0.15 s of noise (two tests of the same bike,
weighed and dyno-tested alike, differ by that much; see
``reports/noise_floor_2026_12.md``). On 2026-12-09 the owner chose to score
a bike with more than one measured test against their weighted mean, each
test simulated under its own timing convention and stated conditions
(accuracy metric version 4). These tests keep that true on the production
path (``phys_weighted_sweep.tests_for`` / ``scored_deltas``):

* only measured tests (weight >= ``AVERAGE_MIN_WEIGHT``) in the bike's model
  years are averaged, and one pass printed twice counts once;
* the legacy rules, out-of-range fallbacks and bikes with one test score
  exactly as before;
* ``SECOND_TESTS`` are the Motorcyclist table's printed figures.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES
from scripts import benchmark_conditions as bc, phys_weighted_sweep as pws, sweep_lib
from scripts.accuracy_tracker import METRIC_VERSION
from scripts.validation_sweep import BENCHMARKS, SECOND_TESTS

_MPH_TO_KMH = 1.609344
TABLE = json.loads(
    (Path(bc.CONDITIONS_PATH).with_name("motorcyclist_tables.json")).read_text(
        encoding="utf-8"
    )
)


def _rec(manufacturer, model, year_from, year_to=None):
    return {
        "manufacturer": manufacturer,
        "model": model,
        "year_from": year_from,
        "year_to": year_to or year_from,
    }


def _spec_rec(manufacturer, model):
    for spec in ALL_KNOWN_BIKES:
        if spec.manufacturer == manufacturer and spec.model_name == model:
            return spec, _rec(manufacturer, model, spec.year_from, spec.year_to)
    raise LookupError((manufacturer, model))


# ── the second tests ───────────────────────────────────────────────────────


def test_second_tests_are_the_printed_figures():
    rows = {r["printed"]: r for r in TABLE["rows"]}
    motorcyclist = [t for t in SECOND_TESTS if t[6] == "motorcyclist"]
    assert len(motorcyclist) == 16
    for mfr, model, year, et, trap, src, test_id in motorcyclist:
        m = re.match(
            r"Motorcyclist Hard Numbers, (.+), last tested (\S+) "
            r"\(timing-strip, LACR, corrected to sea level\)$",
            src,
        )
        assert m, src
        row = rows[m.group(1)]
        assert row["last_tested"] == m.group(2)
        assert et == row["et_s"]
        assert trap == round(row["trap_mph"] * _MPH_TO_KMH, 1)
        # the model year printed with the bike, e.g. ('06)
        printed_year = int(re.search(r"\('(\d\d)\)", m.group(1)).group(1))
        assert year == 2000 + printed_year, src


def test_other_second_tests_are_measured_and_name_their_session():
    for mfr, model, year, et, trap, src, test_id in SECOND_TESTS:
        if test_id == "motorcyclist":
            continue
        # a second test is a measurement with its own session label
        assert sweep_lib.source_weight(src) >= pws.AVERAGE_MIN_WEIGHT, src
        assert test_id and test_id.lower() in src.lower(), (src, test_id)


def test_second_tests_join_an_existing_group_and_are_not_a_bound_row():
    groups = {(b[0].lower(), b[1].lower()) for b in BENCHMARKS}
    keys = {bc.row_key(b[0], b[1], b[2]) for b in BENCHMARKS}
    for mfr, model, year, *_rest, test_id in SECOND_TESTS:
        assert (mfr.lower(), model.lower()) in groups, (mfr, model)
        assert bc.row_key(mfr, model, year, test_id) not in keys


def test_no_second_test_repeats_a_pass_already_listed():
    # Motorcyclist and Sport Rider printed some of the same sessions; those
    # passes are left out of SECOND_TESTS rather than counted twice
    for mfr, model, _y, et, trap, *_ in SECOND_TESTS:
        for b in BENCHMARKS:
            if (b[0], b[1]) == (mfr, model):
                assert not pws._same_pass((et, trap), (b[3], b[4])), (mfr, model)


# ── which tests a bike is scored against ───────────────────────────────────

ZRX_TESTS = [
    "kawasaki|zrx1200r|2001",
    "kawasaki|zrx1200r|2001|motorcyclist",
    "kawasaki|zrx1200r|2001|motorcycle consumer news",
]


def test_a_bike_with_several_measured_tests_takes_them_all():
    # Cycle World 6/01, Motorcyclist's Hard Numbers and (since January 2027)
    # Motorcycle Consumer News's Performance Index
    _spec, rec = _spec_rec("Kawasaki", "ZRX1200R (2001-2008)")
    tests = pws.tests_for(rec, pws._bench_map())
    assert [t[4] for t in tests] == ZRX_TESTS
    assert all(t[3] >= pws.AVERAGE_MIN_WEIGHT for t in tests)


def test_a_test_outside_the_bikes_years_is_not_taken():
    # the 2001 catalog year only: a test of 2002 or later is another bike
    bm = pws._bench_map()
    tests = pws.tests_for(_rec("Kawasaki", "Ninja ZX-12R", 2000, 2001), bm)
    assert all("2003" not in t[4] and "2002" not in t[4] for t in tests)


def test_legacy_rules_keep_one_row():
    _spec, rec = _spec_rec("Kawasaki", "ZRX1200R (2001-2008)")
    assert len(pws.tests_for(rec, pws._bench_map(), "legacy")) == 1


def test_a_bike_with_no_measured_test_keeps_its_bound_row():
    bm = pws._bench_map()
    seen = 0
    for spec in ALL_KNOWN_BIKES:
        rec = _rec(spec.manufacturer, spec.model_name, spec.year_from, spec.year_to)
        hit = pws.bind(rec, bm, with_key=True)
        if hit is None or hit[3] >= pws.AVERAGE_MIN_WEIGHT:
            continue
        tests = pws.tests_for(rec, bm)
        if any(t[3] >= pws.AVERAGE_MIN_WEIGHT for t in tests):
            continue  # a measured second test outweighs an estimate
        assert tests == [hit]
        seen += 1
    assert seen > 20


def test_one_pass_printed_twice_counts_once():
    assert pws._same_pass((9.94, 238.0), (9.944, 238.4))
    assert not pws._same_pass((9.94, 238.0), (9.96, 238.0))
    assert not pws._same_pass((9.94, 238.0), (9.94, 239.0))
    assert pws._same_pass((11.0, None), (11.0, None))
    assert not pws._same_pass((11.0, None), (11.0, 190.0))


def test_a_duplicate_row_in_a_group_is_dropped():
    _spec, rec = _spec_rec("Kawasaki", "ZRX1200R (2001-2008)")
    bm = {k: list(v) for k, v in pws._bench_map().items()}
    first = bm[("kawasaki", "zrx1200r")][0]
    # the same pass under another magazine's name and year
    bm[("kawasaki", "zrx1200r")].append(
        (first[0] + 1, first[1], first[2], "Motorcyclist 2002 (timing-strip)")
    )
    tests = pws.tests_for(rec, bm)
    # the heavier copy binds; the other is the same pass and is dropped
    same = [t for t in tests if (t[0], t[1]) == (first[1], first[2])]
    assert [t[4] for t in same] == ["kawasaki|zrx1200r|2002"]
    assert len(tests) == len(ZRX_TESTS)


# ── the score ──────────────────────────────────────────────────────────────


@pytest.fixture(scope="module")
def zrx():
    spec, _rec_ = _spec_rec("Kawasaki", "ZRX1200R (2001-2008)")
    return pws.sweep_bike(0, spec)


def test_every_test_is_run_under_its_own_conditions(zrx):
    by_row = zrx["conditions_by_row"]
    assert set(by_row) == set(ZRX_TESTS)
    # the Performance Index row runs on the test bike's wet weight and
    # rear-wheel power (January 2027)
    assert (
        by_row["kawasaki|zrx1200r|2001|motorcycle consumer news"]["conditions"] == "row"
    )
    # Cycle World 6/01 states no venue, but its panel prints the test bike's
    # dyno power (2026-12-15): the row is run on that power
    cw = by_row["kawasaki|zrx1200r|2001"]
    assert cw["conditions"] == "row"
    assert cw["sim_et_conditions"] != pytest.approx(cw["sim_et_test_day"])
    run = by_row["kawasaki|zrx1200r|2001|motorcyclist"]
    assert run["conditions"] == "motorcyclist-lacr"
    # the tester weighed the bike, so the catalog's bike is also run on the
    # test day (here the catalog already carries the same scale weight)
    assert run["sim_et_test_day"] == pytest.approx(run["sim_et_conditions"])


def test_the_score_is_the_weighted_mean_of_the_tests(zrx):
    s = pws.scored_deltas([zrx])[0]
    assert s["n_tests"] == len(ZRX_TESTS)
    t1, t2, t3 = s["tests"]
    # Cycle World 2001 states the test bike's dyno power only; Motorcyclist's
    # run is made at LACR and corrected the way the magazine printed it
    assert t1["conditions"] == "row" and t2["conditions"] == "motorcyclist-lacr"
    for t in (t1, t2, t3):
        run = zrx["conditions_by_row"][t["key"]]
        assert t["sim_et"] == run["sim_et_conditions"]
    w = sum(t["weight"] for t in s["tests"])
    assert s["delta_s"] == pytest.approx(
        sum(t["delta_s"] * t["weight"] for t in s["tests"]) / w
    )
    # the bike counts at its best-sourced test's weight (codebase audit G4:
    # it took the first row's, 0.7 for a magazine row ahead of a 1.0 test)
    assert t1["weight"] < t2["weight"] == t3["weight"]
    # the first of the heaviest
    assert s["weight"] == t2["weight"] and s["src"] == t2["src"]
    traps = [t for t in s["tests"] if t["delta_trap_kmh"] is not None]
    assert s["delta_trap_kmh"] == pytest.approx(
        sum(t["delta_trap_kmh"] * t["weight"] for t in traps)
        / sum(t["weight"] for t in traps)
    )


def test_the_older_comparisons_score_the_bound_row_alone(zrx):
    # the legacy rules, the uniform 1-ft timing and the generic day are the
    # pre-2026-12-09 comparisons the epoch tuner reproduces
    for kwargs in (
        {"rules": "legacy"},
        {"timing": "1ft"},
        {"conditions": pws.CONDITIONS_GENERIC},
    ):
        assert pws.scored_deltas([zrx], **kwargs)[0]["n_tests"] == 1, kwargs
    # the test day is the headline's day with the catalog's bike: averaged
    day = pws.scored_deltas([zrx], conditions=pws.CONDITIONS_TEST_DAY)[0]
    assert day["n_tests"] == len(ZRX_TESTS)


def test_the_conditions_check_compares_test_by_test(zrx):
    groups = pws.conditions_delta([zrx])
    lacr = groups["motorcyclist-lacr"]
    assert lacr["stated"]["n"] == lacr["generic"]["n"] == lacr["test_day"]["n"] == 1


def test_the_metric_version_records_the_change():
    assert METRIC_VERSION >= 7


# ── one published test scored on several catalog bikes (audit G5) ───────────


@pytest.fixture(scope="module")
def rs660s():
    """The three Aprilia RS 660 rows, swept the way the headline sweeps them.
    All three are scored on MotoStatz's one RS 660 pass."""
    out = []
    for i, model in enumerate(("RS 660", "RS 660 Factory", "RS 660 Extrema")):
        spec, _ = _spec_rec("Aprilia", model)
        out.append(pws.sweep_bike(i, spec))
    return out


def test_a_test_shared_by_several_bikes_counts_once(rs660s):
    scored = pws.scored_deltas(rs660s)
    assert len(scored) == 3
    assert len({t["key"] for s in scored for t in s["tests"]}) == 1
    for s in scored:
        assert s["n_tests"] == 1
        assert s["share"] == pytest.approx(1 / 3)
        assert s["tests"][0]["share"] == pytest.approx(1 / 3)
        assert s["weight"] == pytest.approx(s["src_weight"] / 3)
    # together the three bikes carry the test's one vote
    assert sum(s["weight"] for s in scored) == pytest.approx(scored[0]["src_weight"])
    # and the class and headline figures read the cut weight
    head = pws.score_rows(rs660s)["overall"]
    assert head["n"] == 3
    assert head["w_mean_abs"] == pytest.approx(
        sum(abs(s["delta_s"]) for s in scored) / 3, abs=1e-4
    )


def test_a_bike_scored_alone_keeps_its_full_weight(rs660s, zrx):
    alone = pws.scored_deltas(rs660s[:1])[0]
    assert alone["share"] == 1.0 and alone["weight"] == alone["src_weight"]
    # a bike none of whose tests another bike carries is untouched, to the bit
    mixed = pws.scored_deltas([zrx, *rs660s])
    z = mixed[0]
    assert z["share"] == 1.0 and z["weight"] == z["src_weight"]
    assert all(t["share"] == 1.0 for t in z["tests"])


def test_the_older_comparisons_keep_one_vote_per_bound_row(rs660s):
    # the legacy rules and the uniform 1-ft timing reproduce older reports
    for kwargs in ({"rules": "legacy"}, {"timing": "1ft"}):
        for s in pws.scored_deltas(rs660s, **kwargs):
            assert s["share"] == 1.0 and s["weight"] == s["src_weight"], kwargs


def test_the_switch_restores_the_version_6_weights(rs660s, monkeypatch):
    monkeypatch.setattr(pws, "COUNT_SHARED_TEST_ONCE", False)
    for s in pws.scored_deltas(rs660s):
        assert s["share"] == 1.0 and s["weight"] == s["src_weight"]


def test_two_passes_under_one_row_key_are_two_tests():
    a = {"key": "x|y|2020", "tgt_et": 10.5, "weight": 1.0}
    b = {"key": "x|y|2020", "tgt_et": 10.8, "weight": 1.0}
    scored = [
        {"src_weight": 1.0, "weight": 1.0, "share": 1.0, "tests": [dict(a)]},
        {"src_weight": 1.0, "weight": 1.0, "share": 1.0, "tests": [dict(b)]},
        {"src_weight": 1.0, "weight": 1.0, "share": 1.0, "tests": [dict(a), dict(b)]},
    ]
    pws.share_tests(scored)
    # each pass is carried by two bikes; the third bike owns half of each
    assert [s["weight"] for s in scored] == pytest.approx([0.5, 0.5, 0.5])
