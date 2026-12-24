"""Sport Rider tests added on 2026-12-15 from Sport Rider's archive table:
a first batch for entry, mid-twin, adventure, big-road and touring bikes, a
second for sport bikes without a measured row, and a third of second tests
for sport bikes that already had one measured strip test. Each row is a cell of the
table as transcribed twice (scripts/sport_rider_tables.json), the test
bike's scale weight and dyno power are its conditions, and it scores the
catalog bike of the same model whose model years hold the tested year.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from scripts import benchmark_conditions as bc, phys_weighted_sweep as pws, sweep_lib
from scripts.validation_sweep import BENCHMARKS, SECOND_TESTS

ROOT = Path(__file__).resolve().parent.parent
TABLE = json.loads((ROOT / "scripts" / "sport_rider_tables.json").read_text("utf-8"))
CONDITIONS = json.loads(
    (ROOT / "scripts" / "benchmark_conditions.json").read_text("utf-8")
)
_MPH_TO_KMH = 1.609344
_LABEL = re.compile(
    r"Sport Rider (\d+/\d\d), (.+) "
    r"\(Cycle World sportbike-performance-numbers, timing-strip\)$"
)
# Issue cells the label does not copy: the table prints one as a spreadsheet
# date serial (41377 is 13 April 2013; the dyno table prints the same bike's
# issue as 4/13), and some list two issues; the label names the first.
_ISSUE_CELL = {
    ("GT250R ('13)", "4/13"): "41377",
    ("996 ('99)", "4/99"): "4/99, 10/00",
    ("YZF-R6 ('03)", "6/03"): "6/03, 12/03",
    ("999 ('05)", "7/05"): "7/05, 12/05",
}
# Test bikes whose dyno-table weights are not used: the wet and tank-empty
# figures differ by less than a full tank (ZX-14R 6.8 kg, YZF-R6 4/08
# 3.6 kg, RC8 R 9/12 1.4 kg), so one of them is wrong and only the power is
# a condition.
_POWER_ONLY = {
    ("Kawasaki", "Ninja ZX-14R", 2012, "sport rider 6/12"),
    ("Yamaha", "YZF-R6 (13S)", 2008, "sport rider 4/08"),
    ("KTM", "1190 RC8 R", 2012, None),
}


def _rows():
    """Both batches as ``(manufacturer, model, year, et, trap, source,
    test_id)``: the Sport Rider second tests and the new bound rows (the
    BENCHMARKS rows labelled the way these batches label them)."""
    seconds = [t for t in SECOND_TESTS if t[6] and t[6].startswith("sport rider ")]
    bound = [(*b, None) for b in BENCHMARKS if _LABEL.match(b[5])]
    return seconds + bound


def _year(printed, issue):
    m = re.search(r"\('(\d\d)\)", printed)
    yy = int(m.group(1)) if m else int(issue.split("/")[1])
    return 1900 + yy if yy > 50 else 2000 + yy


def test_the_batches_are_the_seventy_five_tests():
    rows = _rows()
    # 13 second tests and the GT250R (first batch); 10 second tests and six
    # new bound rows (second batch); 42 second tests (third batch). The 2008
    # 848's row became a bound row when its entry was renamed "848"
    # (2026-12-16), so 41 of the 42 stay second tests. Three second tests
    # whose dyno row is printed under another spelling or as the S variant
    # (Z1000 7/14, RC8 R 9/12, 1098 9/07) joined on 2026-12-16. Three second tests became
    # bound rows on 2026-12-24, when the 2005 999, the 2012 RC8 R and the 2006
    # GSX-R750 got catalog rows of their own.
    assert len(rows) == 75
    assert len({bc.row_key(r[0], r[1], r[2], r[6]) for r in rows}) == 75
    assert len([r for r in rows if r[6] is None]) == 11


def test_every_row_is_the_table_cell():
    perf = {(r["printed"], r["issue"]): r for r in TABLE["performance"]}
    for mfr, model, year, et, trap, src, test_id in _rows():
        m = _LABEL.match(src)
        assert m, src
        issue, printed = m.groups()
        cell = perf[(printed, _ISSUE_CELL.get((printed, issue), issue))]
        assert cell["manufacturer"] == mfr
        assert et == cell["et_s"], src
        assert trap == round(cell["trap_mph"] * _MPH_TO_KMH, 1), src
        assert year == _year(printed, issue), src
        if test_id is not None:
            assert test_id == f"sport rider {issue}"


def test_rows_are_measured_strip_passes():
    for *_head, src, _tid in _rows():
        assert sweep_lib.source_weight(src) == 1.0, src
        assert sweep_lib.timing_convention_meta(src) == ("rollout_1ft", "strip_beam")
        assert sweep_lib.distance_for_source(src) == sweep_lib.QUARTER_MILE_M


def test_every_row_carries_the_test_bike_from_the_dyno_table():
    listed = {
        bc.row_key(r["manufacturer"], r["model"], r["year"], r.get("test_id")): r
        for r in CONDITIONS["rows"]
    }
    for mfr, model, year, _et, _trap, src, test_id in _rows():
        row = listed[bc.row_key(mfr, model, year, test_id)]
        issue = _LABEL.match(src).group(1)
        assert row["test"] == f"Sport Rider {issue}"
        # the dyno row of the issue the pass was printed in (its cell may
        # list that issue and another)
        dyno_issues = [i.strip() for i in row["measured_bike"]["issue"].split(",")]
        assert issue in dyno_issues, row
        if (mfr, model, year, test_id) in _POWER_ONLY:
            assert set(row["set"]) == {"wheel_power_hp"}, row
        else:
            # both figures are used for every other test bike
            assert set(row["set"]) == {"bike_wet_mass_kg", "wheel_power_hp"}, row


def test_no_row_repeats_a_pass_already_listed():
    for mfr, model, year, et, trap, src, test_id in _rows():
        others = [
            (b[3], b[4])
            for b in BENCHMARKS
            if (b[0], b[1]) == (mfr, model) and b[5] != src
        ] + [
            (t[3], t[4])
            for t in SECOND_TESTS
            if (t[0], t[1]) == (mfr, model) and t[5] != src
        ]
        for o in others:
            assert not pws._same_pass((et, trap), o), (mfr, model, year)


def test_every_row_scores_a_catalog_bike_in_its_years():
    from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES

    bm = pws._bench_map()
    want = {bc.row_key(r[0], r[1], r[2], r[6]) for r in _rows()}
    scored = set()
    for s in ALL_KNOWN_BIKES:
        rec = {
            "manufacturer": s.manufacturer,
            "model": s.model_name,
            "year_from": s.year_from,
            "year_to": s.year_to,
        }
        for t in pws.tests_for(rec, bm):
            if t[4] in want:
                scored.add(t[4])
                year = int(t[4].split("|")[2])
                assert s.year_from <= year <= (s.year_to or s.year_from), rec
    assert scored == want
