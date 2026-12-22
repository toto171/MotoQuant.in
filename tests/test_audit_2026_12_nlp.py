"""
December 2026 codebase audit, natural-language rows C5 and C6.

Each test failed on the code before the fix:

* C5: ``nl`` applied the parts it picked outside ``parts.build.plan_build``,
  so an exhaust whose power figure includes its own ECU map AND a flash both
  counted (10.003 s vs 10.102 s for the build the simulator carries), and an
  "ECU" request could be met by a quickshifter controller filed under ecu.
* C6: "K5 with a 200 lb rider" resolved to the Harley-Davidson Low Rider;
  rider mass, "at 1500 m", "altitude 1,500 m", "1.5 km altitude", "16/43
  gearing", "humidity 80", "headwind 30" were read as nothing, silently; a
  "$2000" budget fitted a Rs 1,95,000 exhaust.
"""

from __future__ import annotations

import os
import shutil

import pytest

from motoquant.database.bridge import apply_part_to_config, db_row_to_config
from motoquant.database.connection import MotoQuantDB
from motoquant.database.parts_repo import enrich_bike_row_for_fitment
from motoquant.engine_select import make_engine
from motoquant.nlp import NLQueryParser, NLSimRunner
from motoquant.parts.build import plan_build

REPO_DB = os.path.join(os.path.dirname(__file__), "..", "motoquant.db")


@pytest.fixture(scope="module")
def db(tmp_path_factory):
    path = tmp_path_factory.mktemp("nlp_audit") / "t.db"
    shutil.copyfile(REPO_DB, path)
    d = MotoQuantDB(str(path))
    d.connect()
    yield d
    d.close()


@pytest.fixture(scope="module")
def runner(db):
    return NLSimRunner(db)


@pytest.fixture(scope="module")
def parser():
    return NLQueryParser()


@pytest.fixture(scope="module")
def stock(runner):
    return runner.run_query("hayabusa gen1")


# ─── C6: parser ────────────────────────────────────────────────────────────


@pytest.mark.parametrize(
    "text,kg",
    [
        ("hayabusa with 80 kg rider", 80.0),
        ("K5 with a 200 lb rider at 35C", 90.7),
        ("cbr600rr with 75kg rider and 10 kg weight reduction", 75.0),
        ("r15 v4, rider weight 60 kg", 60.0),
    ],
)
def test_rider_mass_is_read(parser, text, kg):
    assert parser.parse(text).rider_mass_kg == pytest.approx(kg, abs=0.1)


def test_rider_phrase_never_names_the_bike(parser):
    q = parser.parse("K5 with a 200 lb rider at 35C")
    assert q.bike_query == "k5"  # old: 'rider'


@pytest.mark.parametrize(
    "text,metres",
    [
        ("R1 at 1500 m", 1500.0),
        ("R1 at altitude 1,500 m", 1500.0),
        ("R1 at 1.5 km altitude", 1500.0),
        ("R1 at 5000 ft", 1524.0),
        ("R1 at 1500 m altitude", 1500.0),
    ],
)
def test_altitude_forms(parser, text, metres):
    assert parser.parse(text).altitude_m == pytest.approx(metres)


@pytest.mark.parametrize("text", ["ET at 400 m", "time at 1000 ft", "busa 5 m/s"])
def test_strip_distances_are_not_altitudes(parser, text):
    assert parser.parse(text).altitude_m is None


@pytest.mark.parametrize(
    "text,front,rear",
    [
        ("gsxr 1000 with 16/43 gearing", 16, 43),
        ("K5 16T front 43T rear sprocket", 16, 43),
        ("h2 with 15T front sprocket", 15, None),
        ("zx-10r with gearing 15:45", 15, 45),
    ],
)
def test_gearing_is_read(parser, text, front, rear):
    q = parser.parse(text)
    assert (q.front_sprocket, q.rear_sprocket) == (front, rear)


@pytest.mark.parametrize(
    "text,rh", [("K5 humidity 80", 80.0), ("K5 80 percent humidity", 80.0)]
)
def test_humidity_forms(parser, text, rh):
    q = parser.parse(text)
    assert q.humidity_pct == rh
    assert q.bike_query == "k5"  # old: 'k5 80 percent'


@pytest.mark.parametrize(
    "text,word",
    [
        ("busa headwind 30", "wind"),
        ("busa 5 m/s crosswind", "crosswind"),
        ("hayabusa at 95 degrees", "no scale"),
        ("R1 altitude high", "altitude"),
    ],
)
def test_unread_input_gets_a_note(parser, text, word):
    assert any(word in n for n in parser.parse(text).notes)


def test_bare_degrees_read_as_celsius_with_a_note(parser):
    q = parser.parse("hayabusa at 40 degrees")
    assert q.temperature_c == 40.0
    assert any("°C" in n for n in q.notes)


@pytest.mark.parametrize("text", ["ninja 400 budget $2000", "budget 2000 usd"])
def test_foreign_currency_budget_is_unread_not_unlimited(parser, text):
    q = parser.parse(text)
    assert q.budget_inr is None and q.budget_unread
    assert any("rupees" in n for n in q.notes)


# ─── C6: runner ────────────────────────────────────────────────────────────


def test_rider_mass_moves_the_run(runner, stock):
    heavy = runner.run_query("hayabusa gen1 with 120 kg rider")
    assert heavy["environment"]["rider_mass_kg"] == 120.0
    assert heavy["et_s"] > stock["et_s"] + 0.1  # old: identical


def test_k5_with_a_rider_is_the_k5(runner):
    out = runner.run_query("K5 with a 200 lb rider at 35C")
    assert "GSX-R 1000" in out["bike_name"]  # old: Harley-Davidson Low Rider ST


def test_bare_altitude_moves_the_run(runner, stock):
    out = runner.run_query("hayabusa gen1 at 1500 m")
    assert out["environment"]["altitude_m"] == 1500.0
    assert out["et_s"] > stock["et_s"]


def test_stated_teeth_are_fitted_not_a_catalog_sprocket(runner, stock):
    a = runner.run_query("hayabusa gen1 with 16/43 gearing")
    b = runner.run_query("hayabusa gen1 with 16T front and 43T rear sprocket")
    for out in (a, b):
        env = out["environment"]
        assert (env["front_sprocket"], env["rear_sprocket"]) == (16, 43)
        assert out["applied_parts"] == []  # old (b): an 18T catalog sprocket
    assert a["et_s"] == b["et_s"] != stock["et_s"]


def test_unread_budget_holds_parts_back(runner, stock):
    out = runner.run_query("hayabusa gen1 budget $2000 with exhaust")
    assert out["applied_parts"] == []  # old: a Rs 1,95,000 Yoshimura system
    assert out["parts_not_applied"][0]["category"] == "exhaust"
    assert "budget" in out["parts_not_applied"][0]["reason"]
    assert out["et_s"] == stock["et_s"]


# ─── C5: the NL build is the plan_build build ─────────────────────────────


def _plan_et(db, bike_id, part_ids):
    conn = db.conn
    fit = enrich_bike_row_for_fitment(
        conn,
        dict(
            conn.execute("SELECT * FROM bike_models WHERE id=?", (bike_id,)).fetchone()
        ),
    )
    plan = plan_build(conn, part_ids, fit)
    assert plan.skipped == []
    cfg = db_row_to_config(dict(db.bikes.get_current_config(bike_id)), name="x")
    for p in plan.parts:
        p = dict(p)
        p.pop("category_name", None)
        cfg = apply_part_to_config(cfg, p)
    return round(make_engine(cfg).run().time_quarter, 4)


def test_exhaust_with_its_own_map_blocks_a_flash(runner, db):
    out = runner.run_query(
        "gsxr 1000 k5 with exhaust and ecu and quickshifter and air filter and sprocket"
    )
    cats = [d["category"] for d in out["applied_part_details"]]
    assert "exhaust" in cats and "ecu" not in cats  # old: both fitted
    miss = [m for m in out["parts_not_applied"] if m["category"] == "ecu"]
    assert miss and "engine map" in miss[0]["reason"]
    assert out["et_s"] == _plan_et(
        db, 1, out["applied_part_ids"]
    )  # old: 9.868 vs 9.967


def test_ecu_request_is_never_a_quickshifter_controller(runner):
    out = runner.run_query("gsxr 1000 k5 with ecu")
    for d in out["applied_part_details"]:
        assert "QuickShifter" not in d["name"]
