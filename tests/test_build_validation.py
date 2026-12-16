"""
tests/test_build_validation.py
==============================
December 2026 mod audit (reports/mod_audit_2026_12.md, section 15): whole
builds against published tests of modified bikes.

* every printed figure a build test uses equals both independent reads, and
  the 1098S test bike's weight and dyno figure are the ones read twice off
  Cycle World's spec panel;
* each test's catalog build fits the catalog bike whole: the app's build
  planner keeps every part it names, except a part marked ``expected_skip``,
  which it skips for that reason (a map device next to a litre-superbike full
  system, whose factor already includes a map; section 17);
* the set stays out of the accuracy headline: no benchmark row is one of these
  tests, and the headline's scripts never read the build files;
* the committed results are what a fresh run gives, so a change to these
  parts or to the physics that moves a build is seen (regenerate with
  ``python scripts/build_validation.py --write`` and read the report again).
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from scripts import build_validation as bv
from scripts.validation_sweep import BENCHMARKS, SECOND_TESTS

_REPO = Path(__file__).resolve().parent.parent
_CW_TESTS = _REPO / "scripts" / "cycle_world_tests.json"
_HEADLINE_SCRIPTS = (
    "scripts/validation_sweep.py",
    "scripts/phys_weighted_sweep.py",
    "scripts/accuracy_tracker.py",
    "scripts/sweep_lib.py",
)
LB_KG = 0.45359237

# Every printed figure each kind needs.
REQUIRED = {
    "quarter_mile_same_session": {
        "stock_et_s",
        "stock_trap_mph",
        "build_et_s",
        "build_trap_mph",
    },
    "quarter_mile_measured_build": {"build_et_s", "build_trap_mph"},
    "dyno_same_article": {"stock_hp", "build_hp"},
}


@pytest.fixture(scope="module")
def tests_data():
    return bv.load_tests()


@pytest.fixture(scope="module")
def fresh():
    return bv.evaluate()


class TestEvidence:
    def test_kinds_carry_what_they_score(self, tests_data):
        assert len(tests_data) >= 4
        for t in tests_data:
            assert t["kind"] in bv.KINDS, t["id"]
            assert REQUIRED[t["kind"]] <= set(t["printed"]), t["id"]
            assert t["url"].startswith("https://"), t["id"]
            assert t["catalog_build"], t["id"]

    def test_every_printed_figure_equals_both_reads(self, tests_data):
        for t in tests_data:
            r1, r2 = t["reads"]["read_1"], t["reads"]["read_2"]
            for key, value in t["printed"].items():
                assert r1.get(key) == value, (t["id"], key, "read_1")
                assert r2.get(key) == value, (t["id"], key, "read_2")

    def test_measured_1098s_is_the_spec_panel_read_twice(self, tests_data):
        (t,) = [x for x in tests_data if x["kind"] == "quarter_mile_measured_build"]
        mb = t["measured_bike"]
        rows = json.loads(_CW_TESTS.read_text(encoding="utf-8"))["rows"]
        (panel,) = [
            r for r in rows if r["model"] == "1098" and r["issue"] == "20070601"
        ]
        reads = panel["printed"]
        for read in (reads["first_read"], reads["second_read"]):
            text = json.dumps(read)
            assert f"{mb['wheel_power_hp']:.2f} @ 9800" in text
            assert f"{mb['tank_full_lb']} lb." in text
        assert mb["bike_wet_mass_kg"] == round(mb["tank_full_lb"] * LB_KG, 2)
        # the panel's quarter mile is the June pass this test scores
        assert panel["printed_quarter_mile"] == (
            f"{t['printed']['build_et_s']:.2f} sec. @ "
            f"{t['printed']['build_trap_mph']:.2f} mph"
        )


class TestCatalogBuilds:
    def test_every_named_part_fits_and_is_applied(self, tests_data, fresh):
        by_id = {r["id"]: r for r in fresh["tests"]}
        for t in tests_data:
            r = by_id[t["id"]]
            kept = [
                p["part_number"] for p in t["catalog_build"] if "expected_skip" not in p
            ]
            assert sorted(r["parts_applied"]) == sorted(kept), t["id"]
            expected = {
                p["part_number"]: p["expected_skip"]
                for p in t["catalog_build"]
                if "expected_skip" in p
            }
            got = {d["part_number"]: d["reason"] for d in r["parts_skipped"]}
            assert got == expected, t["id"]

    def test_a_map_device_on_a_litre_superbike_system_is_skipped(self, fresh):
        (r,) = [x for x in fresh["tests"] if "graves" in x["id"]]
        (skip,) = r["parts_skipped"]
        assert skip["part_number"] == "DJ-AUTOTUNE"
        assert "already includes an ECU map" in skip["detail"]
        # the build gains what the class measured with a map, near Cycle
        # World's +4.4 % (it was +10.7 % with exhaust and map multiplied)
        assert r["dyno"]["sim_gain_pct"] == pytest.approx(3.4, abs=0.05)

    def test_every_part_is_labelled_exact_or_stand_in(self, tests_data):
        for t in tests_data:
            for p in t["catalog_build"]:
                assert p["match"] in ("exact", "stand-in"), (t["id"], p)
                assert p["for"], (t["id"], p)


class TestTwoStrokePipes:
    def test_rd350_chambers_change_is_near_cycle_world(self, fresh):
        # The catalog's chambers (+8.6 hp since section 23 held them inside
        # this test's own gain) take 0.78 s and add 5.6 mph; Cycle World's
        # pipes (with the jetting they need) took 0.91 s and added 5.95 mph,
        # so the row is not too high (report sections 21 and 23).
        (r,) = [x for x in fresh["tests"] if "rd350" in x["id"]]
        c = r["change"]
        assert c["measured_et_s"] == pytest.approx(-0.91, abs=1e-9)
        assert -0.91 < c["sim_et_s"] < -0.5
        assert 0 < c["sim_trap_mph"] < c["measured_trap_mph"]

    def test_fmf_pipe_on_the_250_runs_above_mxa(self, fresh):
        # A flat +3 hp is +6.4 % on the catalog's 48 hp 250 SX; MXA measured
        # +2.4 % with the Factory Fatty and silencer (the row is a Gnarly).
        (r,) = [x for x in fresh["tests"] if "tc250" in x["id"]]
        assert r["dyno"]["measured_gain_pct"] == pytest.approx(2.42, abs=0.01)
        assert r["dyno"]["sim_gain_pct"] == pytest.approx(6.4, abs=0.05)


class TestSeparateFromHeadline:
    def test_no_benchmark_row_is_a_build_test(self, tests_data):
        labels = [str(row[5]).lower() for row in list(BENCHMARKS) + list(SECOND_TESTS)]
        # Cycle World's kitted 1098S is a build test; Sport Rider's stock
        # 1098S (9/07) is a headline second test of the 1098, so the word
        # to keep out is the build test's own label.
        for word in (
            "kryptonite",
            "1098s road test",
            "ducati corse",
            "graves",
            "quick fix",
            "dg chambers",
            "fmf",
        ):
            assert not any(word in lab for lab in labels), word

    def test_headline_scripts_do_not_read_the_build_files(self):
        for rel in _HEADLINE_SCRIPTS:
            text = (_REPO / rel).read_text(encoding="utf-8")
            assert "build_tests" not in text, rel
            assert "build_validation" not in text, rel


def _close(a, b, path=""):
    if isinstance(a, dict):
        assert set(a) == set(b), path
        for k in a:
            _close(a[k], b[k], f"{path}/{k}")
    elif isinstance(a, list):
        assert len(a) == len(b), path
        for i, (x, y) in enumerate(zip(a, b)):
            _close(x, y, f"{path}[{i}]")
    elif isinstance(a, float) or isinstance(b, float):
        assert a == pytest.approx(b, abs=2e-3), path
    else:
        assert a == b, path


def test_committed_report_matches_a_fresh_run(fresh):
    committed = json.loads(bv.REPORT_PATH.read_text(encoding="utf-8"))
    try:
        _close(committed, fresh)
    except AssertionError as exc:
        raise AssertionError(
            f"build validation moved at {exc}: run "
            "`python scripts/build_validation.py --write` and read "
            "reports/mod_audit_2026_12.md section 15 again"
        ) from None
