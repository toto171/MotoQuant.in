"""2026-12 class split of the old "other" catch-all.

Pins:

* representative catalog bikes route to the new classes (adventure, touring,
  cruiser_700_1300, big_road_1100p, commuter_sub150);
* the split moves no simulated time: each new class carries exactly the
  "other" knobs, and a bike simulated under its new tag runs bit-identically
  to the same bike forced back to "other" (production path: the importer's
  config through the selected engine);
* the tracked catalog database carries the new tags (no current config is
  still tagged "other").
"""

from __future__ import annotations

import copy
import os
import sqlite3
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from motoquant import category_profiles as cp  # noqa: E402
from motoquant.engine_select import make_engine  # noqa: E402
from motoquant.scraper.importer import spec_to_bike_config  # noqa: E402
from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES  # noqa: E402

SPLIT = (
    cp.CATEGORY_ADVENTURE,
    cp.CATEGORY_TOURING,
    cp.CATEGORY_CRUISER_700_1300,
    cp.CATEGORY_BIG_ROAD_1100P,
    cp.CATEGORY_COMMUTER_SUB150,
)

#: (manufacturer, model, year_from) -> expected tag
EXAMPLES = [
    ("Honda", "CRF1100L Africa Twin", 2020, cp.CATEGORY_ADVENTURE),
    ("Ducati", "Multistrada V4", 2021, cp.CATEGORY_ADVENTURE),
    ("Yamaha", "FJR1300", 2013, cp.CATEGORY_TOURING),
    ("Kawasaki", "ZZR1400", 2006, cp.CATEGORY_TOURING),
    ("Indian", "Scout", 2015, cp.CATEGORY_CRUISER_700_1300),
    ("Harley-Davidson", "V-Rod Muscle", 2009, cp.CATEGORY_CRUISER_700_1300),
    ("Suzuki", "Hayabusa", 2021, cp.CATEGORY_BIG_ROAD_1100P),
    ("Suzuki", "B-King", 2008, cp.CATEGORY_BIG_ROAD_1100P),
    ("Honda", "Shine 125", 2019, cp.CATEGORY_COMMUTER_SUB150),
    ("Honda", "Grom MSX125", 2022, cp.CATEGORY_COMMUTER_SUB150),
]


def _spec(mfr, model, year):
    hits = [
        s
        for s in ALL_KNOWN_BIKES
        if s.manufacturer == mfr and s.model_name == model and s.year_from == year
    ]
    assert len(hits) == 1, (mfr, model, year, len(hits))
    return hits[0]


@pytest.mark.parametrize("mfr,model,year,tag", EXAMPLES)
def test_examples_route_to_new_classes(mfr, model, year, tag):
    cfg = spec_to_bike_config(_spec(mfr, model, year))
    assert cfg.category_tag == tag


@pytest.mark.parametrize("tag", SPLIT)
def test_new_classes_carry_the_other_knobs(tag):
    other = cp.get_profile(cp.CATEGORY_OTHER)
    prof = cp.get_profile(tag)
    assert prof.name == tag
    for field in other.__dataclass_fields__:
        if field in ("name", "notes"):
            continue
        assert getattr(prof, field) == getattr(other, field), (tag, field)


@pytest.mark.parametrize("mfr,model,year,tag", EXAMPLES[::2])
def test_split_is_bit_identical(mfr, model, year, tag):
    cfg = spec_to_bike_config(_spec(mfr, model, year))
    assert cfg.category_tag == tag
    as_other = copy.deepcopy(cfg)
    as_other.category_tag = cp.CATEGORY_OTHER
    a = make_engine(cfg).run(use_adaptive_dt=False, max_time=26.0)
    b = make_engine(as_other).run(use_adaptive_dt=False, max_time=26.0)
    assert a.time_quarter == b.time_quarter
    assert a.speed_quarter == b.speed_quarter


def test_split_tags_are_registered_and_reported():
    from scripts.sweep_with_clusters import TAG_TO_CLUSTER
    from scripts.tune_cluster_knobs import CLUSTER_TO_TAG

    for tag in SPLIT:
        assert tag in cp.ALL_CATEGORIES
        label = TAG_TO_CLUSTER[tag]
        assert label != "other"
        assert CLUSTER_TO_TAG[label] == tag


def test_catalog_db_carries_the_new_tags():
    db = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "motoquant.db"
    )
    conn = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    try:
        tags = dict(
            conn.execute(
                "SELECT category_tag, COUNT(*) FROM bike_configs "
                "WHERE is_current = 1 GROUP BY category_tag"
            ).fetchall()
        )
    finally:
        conn.close()
    assert tags.get(cp.CATEGORY_OTHER, 0) == 0
    for tag in SPLIT:
        assert tags.get(tag, 0) > 0, tag
