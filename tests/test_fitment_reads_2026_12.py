"""The second fitment reads (mod audit section 80,
reports/mod_audit_2026_12.md).

Sections 42-78 fitted 473 part and bike pairs that no page read had named.
``scripts/mod_fitment_reads_2026_12.json`` holds a read for each and what the
catalog does with it; the catalog must do exactly that.
"""

from __future__ import annotations

import json
import sqlite3
from collections import Counter, defaultdict
from pathlib import Path

import pytest

from motoquant.database.parts_repo import enrich_bike_row_for_fitment
from motoquant.database.seed_catalogs.fit_checks import FIT_CHECKS
from motoquant.parts import is_compatible

_REPO = Path(__file__).resolve().parent.parent
_READS = _REPO / "scripts" / "mod_fitment_reads_2026_12.json"


@pytest.fixture(scope="module")
def reads():
    return json.loads(_READS.read_text(encoding="utf-8"))["rows"]


@pytest.fixture(scope="module")
def catalog(reads):
    c = sqlite3.connect(f"file:{_REPO / 'motoquant.db'}?mode=ro", uri=True)
    c.row_factory = sqlite3.Row
    try:
        bikes = {
            r["model_name"]: enrich_bike_row_for_fitment(c, dict(r))
            for r in c.execute("SELECT * FROM bike_models")
        }
        parts = [dict(r) for r in c.execute("SELECT * FROM parts")]
    finally:
        c.close()
    return bikes, parts


def test_every_read_has_a_page_and_its_words(reads):
    # 185, 52 and 236 of 473 when read; the bikes split by model year on
    # 24 December 2026 carry their pair's read on each row
    assert Counter(r["decision"] for r in reads) == {
        "checked": 196,
        "unverified": 54,
        "dropped": 244,
    }
    pairs = [(r["part_number"], r["bike"]) for r in reads]
    assert len(set(pairs)) == len(pairs) == 494
    for r in reads:
        assert r["url"].startswith("https://"), r["bike"]
        assert r["quote"], r["bike"]
        if r["decision"] == "checked":
            assert r["verdict"] == "listed" and r["years_listed"], r["bike"]
        if r["decision"] == "dropped":
            assert r["verdict"] == "not listed" and r["note"], r["bike"]


def test_the_catalog_does_what_the_reads_say(reads, catalog):
    bikes, parts = catalog
    by_pn = {p["part_number"]: p for p in parts}
    want = defaultdict(lambda: defaultdict(set))
    for r in reads:
        want[r["part_number"]][r["decision"]].add(r["bike"])
    # section 82 moved this bike to the row of the system the read names
    (moved,) = [p for p in parts if p["part_number"] == "YOSH-11211AP520"]
    anniversary = "Hayabusa 25th Anniversary (2024)"
    assert is_compatible(moved, bikes[anniversary])[0]
    want["YO-HAYA-R77-TI"]["checked"].remove(anniversary)
    for pn, w in want.items():
        assert w["checked"] <= set(FIT_CHECKS[pn]["checked"]), pn
        # nothing on these rows stays unverified without a reason
        assert w["unverified"] == set(FIT_CHECKS[pn]["unverified"]), pn
        for bike in w["unverified"]:
            if len(w["unverified"]) > 4:
                assert bike in FIT_CHECKS[pn]["unverified_why"], (pn, bike)
        for bike in w["dropped"] & set(bikes):
            assert not is_compatible(by_pn[pn], bikes[bike])[0], (pn, bike)


def test_a_dropped_bike_keeps_a_part_of_the_kind(reads, catalog):
    # the drops leave no bike without a fuel tuner, filter, exhaust or turbo
    # of any maker where it had one
    bikes, parts = catalog
    by_pn = {p["part_number"]: p for p in parts}
    for r in reads:
        if r["decision"] != "dropped" or r["bike"] not in bikes:
            continue
        cat = by_pn[r["part_number"]]["category_id"]
        assert any(
            p["category_id"] == cat and is_compatible(p, bikes[r["bike"]])[0]
            for p in parts
        ), (r["part_number"], r["bike"])
