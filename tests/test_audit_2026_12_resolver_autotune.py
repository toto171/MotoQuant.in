"""
December 2026 codebase audit, rows C8 (bike resolver) and C9 (autotune
gearing sweep).

Each test failed on the code before the fix:

* C8: a model year in the query blocked the match ("zx-10r 2004" -> None,
  "hayabusa 2021" -> None); ties went to the oldest generation ("r15" -> the
  2008 V1); "k5" resolved to the GSX-R750 K5 and "r1" to the 2002 R1.
* C9: the autotune gearing sweep (-3..+5 teeth) left its recommendation on
  the sweep edge for 33 of 71 chain bikes with a quicker tooth count just
  outside, and said nothing.
"""

from __future__ import annotations

import os
import shutil

import pytest

from motoquant.analysis.ecu_autotune import _gearing_recommendation
from motoquant.analysis.roi import SimMemo
from motoquant.database.bridge import db_row_to_config
from motoquant.database.connection import MotoQuantDB
from motoquant.llm.resolver import resolve_bike

REPO_DB = os.path.join(os.path.dirname(__file__), "..", "motoquant.db")


@pytest.fixture(scope="module")
def db(tmp_path_factory):
    path = tmp_path_factory.mktemp("resolver_audit") / "t.db"
    shutil.copyfile(REPO_DB, path)
    d = MotoQuantDB(str(path))
    d.connect()
    yield d
    d.close()


def _row(db, bike_id):
    return db.conn.execute(
        "SELECT model_name, model_code, year_from, year_to FROM bike_models WHERE id=?",
        (bike_id,),
    ).fetchone()


# ─── C8 ────────────────────────────────────────────────────────────────────


@pytest.mark.parametrize(
    "query,name,year",
    [
        ("zx-10r 2004", "ZX-10R", 2004),
        ("hayabusa 2021", "Hayabusa", 2021),
        ("yzf r1 2009", "YZF-R1", 2009),
    ],
)
def test_a_model_year_picks_the_generation_that_covers_it(db, query, name, year):
    bike_id, _ = resolve_bike(query, db)
    assert bike_id is not None  # old: None
    row = _row(db, bike_id)
    assert name in row["model_name"]
    assert row["year_from"] <= year and (
        row["year_to"] is None or year <= row["year_to"]
    )


def test_ties_go_to_the_newest_generation(db):
    bike_id, _ = resolve_bike("r15", db)
    assert _row(db, bike_id)["model_name"].startswith("YZF-R15 V4")  # old: V1 (2008)


@pytest.mark.parametrize(
    "query,name,code",
    [("k5", "GSX-R 1000", "K5"), ("r1", "YZF-R1", "4C8"), ("busa", "Hayabusa", None)],
)
def test_nicknames_mean_the_benchmarked_bike(db, query, name, code):
    bike_id, _ = resolve_bike(query, db)
    row = _row(db, bike_id)
    assert name in row["model_name"]  # old: "k5" -> GSX-R750 K5, "r1" -> 2002 R1
    if code:
        assert row["model_code"] == code


# ─── C9 ────────────────────────────────────────────────────────────────────


def _config(db, bike_id):
    return db_row_to_config(dict(db.bikes.get_current_config(bike_id)), name="x")


def _rec(db, bike_id):
    cfg = _config(db, bike_id)
    memo = SimMemo()
    et, trap = memo(cfg)
    return cfg, _gearing_recommendation(cfg, et, stock_trap=trap, sim=memo)


@pytest.mark.parametrize("bike_id", [68, 167])  # Duke 250, Meteor 350
def test_recommendation_is_not_left_on_a_winning_sweep_edge(db, bike_id):
    cfg, rec = _rec(db, bike_id)
    rear = int(cfg.drivetrain.rear_sprocket)
    teeth = [c["rear_sprocket"] for c in rec["candidates"]]
    best = rec["recommended_rear"]
    if best in (min(teeth), max(teeth)) and best != rear:
        # Only the plausibility window may stop the walk, and it says so.
        assert best in (max(1, round(rear * 0.85)), round(rear * 1.20))
        assert rec["at_sweep_limit"] is True
        assert "limit" in rec["recommendation"]
    else:
        assert rec["at_sweep_limit"] is False
    assert best > rear + 5  # old: stopped at rear + 5


def test_interior_optimum_is_not_flagged(db):
    _cfg, rec = _rec(db, 1)  # GSX-R 1000 K5
    teeth = [c["rear_sprocket"] for c in rec["candidates"]]
    assert teeth == sorted(teeth)
    if rec["recommended_rear"] not in (min(teeth), max(teeth)):
        assert rec["at_sweep_limit"] is False
