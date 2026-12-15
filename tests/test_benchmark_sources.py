"""A benchmark row that cites Sport Rider carries what Sport Rider printed.

In December 2026 fourteen rows labelled "Sport Rider YYYY" turned out to be
rounded approximations, up to 0.47 s away from the test they named, and two
cited tests that do not exist (a "Sport Rider 2021" Hayabusa, four years
after the magazine closed). ``scripts/sport_rider_archive.json`` holds the
archive rows the benchmarks cite, each read twice from the published table.
These tests keep the two in step:

* every benchmark row whose source names Sport Rider has an archive entry;
* its time is the archive's time and its finish-line speed is the archive's
  speed converted to km/h;
* its label names the issue the archive gives, so the next reader can find
  the row.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from scripts.validation_sweep import BENCHMARKS, REFERENCE_BIKES

ROOT = Path(__file__).resolve().parent.parent
ARCHIVE_PATH = ROOT / "scripts" / "sport_rider_archive.json"
REFERENCE_PATH = ROOT / "scripts" / "reference_bike_sources.json"
MPH_TO_KMH = 1.609344

#: Rows that mention Sport Rider without taking their figures from it.
#: (The Daytona 675 aggregate row named Sport Rider's run as set aside until
#: 2026-12-15, when that run became a second test of the bike.)
_NOT_FROM_THE_ARCHIVE: tuple[str, ...] = ()


def _archive() -> dict:
    data = json.loads(ARCHIVE_PATH.read_text(encoding="utf-8"))
    return {(r["manufacturer"], r["model"], r["year"]): r for r in data["rows"]}


def _citing_rows() -> list[tuple]:
    out = []
    for row in BENCHMARKS:
        src = row[5].lower()
        if "sport rider" not in src and "sportbike-performance" not in src:
            continue
        if any(token in src for token in _NOT_FROM_THE_ARCHIVE):
            continue
        out.append(row)
    return out


def test_the_corpus_cites_sport_rider():
    # Guards the filter above: if the labels are renamed the checks below
    # must not pass on an empty list.
    assert len(_citing_rows()) >= 45


@pytest.mark.parametrize(
    "row", _citing_rows(), ids=lambda r: f"{r[0]} {r[1]} {r[2]}".replace(" ", "_")
)
def test_a_row_citing_sport_rider_matches_the_archive(row):
    mfr, model, year, et, trap, src = row
    entry = _archive().get((mfr, model, year))
    assert entry is not None, (
        f"{mfr} {model} {year} cites Sport Rider ({src!r}) but has no entry in "
        f"{ARCHIVE_PATH.name}. Read the row from the archive page, have it "
        "read a second time, and add it."
    )
    assert et == pytest.approx(entry["et_s"], abs=0.0005), (
        f"{mfr} {model} {year}: row says {et} s, the archive says "
        f"{entry['et_s']} s ({entry['printed']}, {entry['issue']})"
    )
    # Rows are stored to the nearest km/h or tenth; allow the rounding.
    assert trap == pytest.approx(entry["trap_mph"] * MPH_TO_KMH, abs=0.6), (
        f"{mfr} {model} {year}: row says {trap} km/h, the archive says "
        f"{entry['trap_mph']} mph = {entry['trap_mph'] * MPH_TO_KMH:.1f} km/h"
    )


def test_no_row_cites_a_bare_sport_rider_year():
    # "Sport Rider 2007" with nothing after it is how the approximate rows
    # were labelled. A row from the archive names its issue.
    import re

    bare = [r for r in BENCHMARKS if re.fullmatch(r"sport rider \d{4}", r[5].lower())]
    assert bare == []


def test_no_sport_rider_test_is_dated_after_the_magazine_closed():
    for entry in _archive().values():
        # the first issue listed is month/two-digit year
        first = entry["issue"].split(",")[0].strip()
        if first.isdigit():
            # one cell is printed as a spreadsheet date serial (41377 is
            # 13 April 2013, the GT250R's 4/13 issue)
            import datetime as _dt

            year = (_dt.date(1899, 12, 30) + _dt.timedelta(days=int(first))).year
        else:
            yy = int(first.split("/")[1])
            year = 1900 + yy if yy >= 90 else 2000 + yy
        assert 1996 <= year <= 2017, entry


def test_archive_entries_are_all_used():
    used = {(r[0], r[1], r[2]) for r in _citing_rows()}
    unused = sorted(set(_archive()) - used)
    assert unused == [], f"archive entries no benchmark row cites: {unused}"


# ── the three reference bikes ──────────────────────────────────────────────
#
# Until December 2026 the reference bikes were compared with 9.97 s
# ("Cycle World 2005"), 10.30 s ("Sport Rider 2007") and 10.40 s ("Cycle
# World 1999"). None was what the magazine printed: Sport Rider timed the
# 2007 YZF-R1 at 9.86 s and Cycle World the 1999 Hayabusa at 9.86 s.


def _reference_sources() -> dict:
    data = json.loads(REFERENCE_PATH.read_text(encoding="utf-8"))
    return {(r["name"], r["year"]): r for r in data["rows"]}


def test_every_reference_bike_has_a_read_source():
    assert {(r[0], r[1]) for r in REFERENCE_BIKES} == set(_reference_sources())


@pytest.mark.parametrize("row", REFERENCE_BIKES, ids=lambda r: r[0].replace(" ", "_"))
def test_a_reference_bike_carries_what_its_source_printed(row):
    name, year, _factory, et, trap, src = row
    entry = _reference_sources()[(name, year)]
    assert et == pytest.approx(entry["et_s"], abs=0.0005), (
        f"{name}: row says {et} s, {entry['magazine']} {entry['issue']} "
        f"printed {entry['et_s']} s"
    )
    assert trap == pytest.approx(entry["trap_mph"] * MPH_TO_KMH, abs=0.06), (
        f"{name}: row says {trap} km/h, the source says {entry['trap_mph']} mph "
        f"= {entry['trap_mph'] * MPH_TO_KMH:.1f} km/h"
    )
    first_issue = entry["issue"].split(",")[0].strip()
    assert src.startswith(f"{entry['magazine']} {first_issue}"), src


def test_reference_sport_rider_rows_agree_with_the_archive_page_url():
    archive_url = json.loads(ARCHIVE_PATH.read_text(encoding="utf-8"))["url"]
    for entry in _reference_sources().values():
        if entry["magazine"] == "Sport Rider":
            assert entry["url"] == archive_url
