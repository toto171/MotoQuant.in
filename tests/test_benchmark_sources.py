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

from scripts.validation_sweep import BENCHMARKS

ROOT = Path(__file__).resolve().parent.parent
ARCHIVE_PATH = ROOT / "scripts" / "sport_rider_archive.json"
MPH_TO_KMH = 1.609344

#: Rows that mention Sport Rider without taking their figures from it.
_NOT_FROM_THE_ARCHIVE = (
    # Daytona 675 (2013): an aggregate figure; the label says the Sport
    # Rider run was set aside.
    "set aside",
)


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
        yy = int(first.split("/")[1])
        year = 1900 + yy if yy >= 90 else 2000 + yy
        assert 1996 <= year <= 2017, entry


def test_archive_entries_are_all_used():
    used = {(r[0], r[1], r[2]) for r in _citing_rows()}
    unused = sorted(set(_archive()) - used)
    assert unused == [], f"archive entries no benchmark row cites: {unused}"
