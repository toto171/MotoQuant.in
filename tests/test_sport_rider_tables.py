"""Sport Rider's archive tables are held as printed.

``scripts/sport_rider_tables.json`` is every row of the magazine's two
archive pages (quarter mile, roll-ons and top speed; dyno power and scale
weights), transcribed twice on 8 December 2026. It is the largest set of
runs in the corpus with a measured weight, a measured power and a stated
venue. These tests guard the transcription: the shape of the file, the
plausibility of every cell, and its agreement with the rows the benchmarks
already cite.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TABLES = json.loads(
    (ROOT / "scripts" / "sport_rider_tables.json").read_text(encoding="utf-8")
)
ARCHIVE = json.loads(
    (ROOT / "scripts" / "sport_rider_archive.json").read_text(encoding="utf-8")
)
PERFORMANCE = TABLES["performance"]
DYNO = TABLES["dyno_and_weight"]

MAKERS = {
    "Aprilia",
    "BMW",
    "Buell",
    "Ducati",
    "Honda",
    "Hyosung",
    "Kawasaki",
    "KTM",
    "Laverda",
    "Moto Guzzi",
    "MV Agusta",
    "Suzuki",
    "Triumph",
    "Yamaha",
}


def _key(row):
    return (row["manufacturer"], row["printed"], row["issue"])


def test_the_tables_are_complete():
    assert TABLES["reads"] == 2
    assert len(PERFORMANCE) == 376
    assert len(DYNO) == 400
    assert {r["manufacturer"] for r in PERFORMANCE} == MAKERS
    assert {r["manufacturer"] for r in DYNO} == MAKERS


def test_no_row_is_listed_twice():
    for rows in (PERFORMANCE, DYNO):
        keys = [_key(r) for r in rows]
        assert len(keys) == len(set(keys))


def test_performance_cells_are_plausible():
    for r in PERFORMANCE:
        if r["et_s"] is not None:
            assert 9.0 < r["et_s"] < 17.0, r
            assert 75.0 < r["trap_mph"] < 160.0, r
            # a quarter mile covered in et_s averages 900 / et_s mph; a
            # standing-start pass finishes at 1.3 to 1.8 times that
            assert 1.3 < r["trap_mph"] * r["et_s"] / 900.0 < 1.8, r
        for name in ("rollon_60_80_s", "rollon_80_100_s"):
            if r[name] is not None:
                assert 1.5 < r[name] < 12.0, r
        if r["top_speed_mph"] is not None:
            assert 95.0 < r["top_speed_mph"] < 200.0, r
    # all but a handful of motorcycle cells carry the model year
    undated = [
        r["printed"] for r in PERFORMANCE if not re.search(r"\('?\d\d", r["printed"])
    ]
    assert len(undated) <= 5, undated


def test_dyno_and_weight_cells_are_plausible():
    odd_tanks = []
    for r in DYNO:
        if r["hp"] is not None:
            assert 20.0 < r["hp"] < 200.0, r
        if r["hp_rpm"] is not None:
            assert 4000 <= r["hp_rpm"] <= 17000, r
        if r["wet_lb"] is not None:
            assert 300.0 < r["wet_lb"] < 750.0, r
        if r["wet_lb"] is not None and r["tank_empty_lb"] is not None:
            assert r["wet_lb"] > r["tank_empty_lb"], r
            # the difference is a tank of fuel: 2.5 to 7.5 US gallons
            if not 12.0 <= r["wet_lb"] - r["tank_empty_lb"] <= 46.0:
                odd_tanks.append((r["printed"], r["issue"]))
    # Four rows print a pair of weights that cannot both be right (the
    # K1200GT's are 117 lb apart, the RC8 R's 3 lb). They are kept as
    # printed; a new one would be a transcription error.
    assert sorted(odd_tanks) == [
        ("K1200GT ('08)", "6/08"),
        ("RC8 R ('12)", "9/12"),
        ("YZF-R6 ('08)", "4/08"),
        ("ZRX1100 ('99)", "10/99"),
    ]


def test_misprints_are_kept_and_marked():
    # Three 2/05 rows print hp and torque in each other's column and one
    # prints a trap speed where the rpm belongs. They stay as printed, with
    # a note, so nothing downstream takes them for measurements.
    odd = [
        r for r in DYNO if r["hp"] and r["torque_lbft"] and r["torque_lbft"] > r["hp"]
    ]
    assert len(odd) == 4
    assert all("note" in r for r in odd)
    cbr = next(r for r in DYNO if _key(r) == ("Honda", "CBR954RR ('02)", "6/02"))
    assert cbr["hp"] == 130.8 and cbr["hp_rpm"] is None and "misprint" in cbr["note"]


def test_the_rows_the_benchmarks_cite_agree_with_the_tables():
    # scripts/sport_rider_archive.json was read on 1 December 2026, a week
    # before these tables: a third read of the same 52 rows.
    by_key = {_key(r): r for r in PERFORMANCE}
    assert len(ARCHIVE["rows"]) >= 50
    for a in ARCHIVE["rows"]:
        row = by_key.get((a["manufacturer"], a["printed"], a["issue"]))
        assert row is not None, a
        assert (row["et_s"], row["trap_mph"]) == (a["et_s"], a["trap_mph"]), a


def test_the_pinned_reference_bikes_are_in_the_tables():
    by_key = {_key(r): r for r in PERFORMANCE}
    k5 = by_key[("Suzuki", "GSX-R1000 ('05)", "5/05, 12/05, 8/05")]
    assert (k5["et_s"], k5["trap_mph"]) == (9.79, 148.4)
    r1 = by_key[("Yamaha", "YZF-R1 ('07)", "3/07")]
    assert (r1["et_s"], r1["trap_mph"]) == (9.86, 147.0)
