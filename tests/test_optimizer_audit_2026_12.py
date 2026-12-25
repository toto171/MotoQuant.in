"""
Regression tests for the build-optimizer findings of the 22 December 2026
codebase audit (findings O1-O3):

  O1  the single-part guard ran inside ``_swap_repair``, before the drop-one
      pass, and collapsed a stacked build to one part although dropping the
      build's redundant part beat that part by far (ZX-10R 2004, ₹5M, max
      trap: 262.7 km/h shipped vs 281.4 after refine). It now runs on the
      refined build (``_single_part_guard``).
  O2  the knapsack adds single-part gains, so two parts fixing one limit were
      both bought; refine dropped one and its budget was never re-spent (K5
      at ₹60k: 9.185 s with ₹21.6k unspent, brute force 8.663 s). The
      optimizer now selects again without the dropped parts. Since 25
      December 2026 it also does so when the swap pass traded the redundant
      part's rival away, which left drop-one nothing to find.
  O3  the Bayesian optimizer and Sobol scored a did-not-finish as ET 0.0 (the
      slowest runs read as the fastest), and the Bayesian power knob could
      take a sub-32 hp bike down to the 1 hp clamp.
"""

from __future__ import annotations

import copy
import math
import os
import shutil

import pytest

from motoquant import engine_select
from motoquant.analysis import bayesian_opt, build_optimizer as bo, sobol
from motoquant.analysis.roi import BuildRefinement, refine_build
from motoquant.database.connection import MotoQuantDB

REPO_DB = os.path.join(os.path.dirname(__file__), "..", "motoquant.db")
_NATIVE = engine_select.native_active()
needs_native = pytest.mark.skipif(
    not (_NATIVE or os.environ.get("MOTOQUANT_SLOW_TESTS") == "1"),
    reason="whole-catalog optimizer runs: need the Rust core or MOTOQUANT_SLOW_TESTS=1",
)

GSXR_K5 = 1
GSXR_K7 = 8
NINJA_H2_SX = 4584
ZX10R_2004 = 37
SR400 = 326
SPLENDOR_PLUS = 716  # weakest catalog bike (7.9 hp)


@pytest.fixture(scope="module")
def db(tmp_path_factory):
    path = tmp_path_factory.mktemp("optimizer_audit") / "t.db"
    shutil.copyfile(REPO_DB, path)
    d = MotoQuantDB(str(path))
    d.connect()
    yield d
    d.close()


def _cfg(db, bike_id):
    return db.bikes.to_config(db.bikes.get_current_config(bike_id)["id"])


# ───────────────────────────── stubs (unit) ─────────────────────────────
class _Part:
    def __init__(self, pid, cat, price, gain):
        self.part_id, self.category, self.price_inr = pid, cat, float(price)
        self.delta_et_s, self.delta_trap_ms = float(gain), 0.0
        self.is_compatible = True


class _StubRepo:
    _conn = None

    def apply_multiple(self, ids, cfg):
        return tuple(sorted(ids))


class _Table:
    """Non-additive joint ET table: sorted ids -> ET (10.0 = stock)."""

    def __init__(self, table):
        self.table = table

    def __call__(self, key):
        return self.table.get(tuple(key) if key else (), 10.0), 50.0

    full_sim = __call__


def _stacked_case():
    # A (wheelie bar) and B (swingarm) fix the same limit: together they are
    # worse than C alone, but A alone beats C.
    a = _Part(1, "x_a", 100, 0.60)
    b = _Part(2, "x_b", 100, 0.30)
    c = _Part(3, "x_c", 100, 0.40)
    table = {
        (): 10.0,
        (1,): 9.40,
        (2,): 9.70,
        (3,): 9.60,
        (1, 2): 9.65,
        (1, 3): 9.90,
        (2, 3): 9.80,
    }
    return [a, b, c], _Table(table)


class TestGuardRunsAfterRefine:
    def test_swap_repair_no_longer_collapses_a_stacked_build(self):
        (a, b, c), table = _stacked_case()
        out, sims = bo._swap_repair(
            None,
            [a, b],
            [a, b, c],
            200.0,
            "min_et",
            parts_repo=_StubRepo(),
            predictor=table,
            position_of={},
            slot_of={},
        )
        # {A, B} (9.65) is worse than C alone (9.60); the old guard swapped
        # the whole build for C here.
        assert {r.part_id for r in out} == {1, 2}
        assert sims <= bo.SWAP_REPAIR_MAX_SIMS - bo._SINGLE_PART_GUARD_SIMS

    def test_refined_build_beats_the_single_the_old_guard_chose(self):
        (a, b, c), table = _stacked_case()
        refined = refine_build(None, [a, b], [a, b, c], 200.0, _StubRepo(), table)
        assert [r.part_id for r in refined.selected] == [1]
        guarded, sims = bo._single_part_guard(
            None,
            refined,
            [a, b, c],
            [a, b, c],
            200.0,
            "min_et",
            parts_repo=_StubRepo(),
            sim_fn=table,
        )
        assert [r.part_id for r in guarded.selected] == [1]
        assert guarded.et_s == pytest.approx(9.40)
        assert sims <= bo._SINGLE_PART_GUARD_SIMS

    def test_guard_still_replaces_a_worse_refined_build(self):
        (a, b, c), _ = _stacked_case()
        # A stack the drop-one pass cannot unwind: every subset is worse than
        # C alone.
        table = _Table({(1, 2): 9.65, (1,): 9.70, (2,): 9.70, (3,): 9.60})
        refined = BuildRefinement(
            selected=[a, b],
            et_s=9.65,
            trap_ms=50.0,
            sims=0,
            gearing_changed=False,
            dropped=[],
        )
        guarded, _ = bo._single_part_guard(
            None,
            refined,
            [a, b, c],
            [a, b, c],
            200.0,
            "min_et",
            parts_repo=_StubRepo(),
            sim_fn=table,
        )
        assert [r.part_id for r in guarded.selected] == [3]
        assert guarded.et_s == pytest.approx(9.60)


# ─────────────────────────── catalog (integration) ───────────────────────────
@needs_native
class TestOptimizerOnTheCatalog:
    def test_zx10r_stacked_build_is_not_collapsed(self, db):
        cfg = _cfg(db, ZX10R_2004)
        res = bo.optimize_build(
            copy.deepcopy(cfg),
            5_000_000,
            db.parts,
            goal="max_trap",
            bike_model_id=ZX10R_2004,
            include_next_upgrade=False,
        )
        # 262.65 km/h with 2 parts before the fix; refine alone gives 281.4.
        assert len(res.parts) > 2
        assert res.optimized_trap_kmh > 275.0
        assert res.total_cost_inr <= 5_000_000

    def test_freed_budget_is_re_spent(self, db, monkeypatch):
        # On the 2007-08 GSX-R1000. The K5 showed it until the 8 inch wheelie
        # bar ran at its own length (mod audit section 88): its extension now
        # adds to the bar (9.449 -> 9.295 s) and nothing is redundant.
        cfg = _cfg(db, GSXR_K7)

        def run():
            return bo.optimize_build(
                copy.deepcopy(cfg),
                60_000,
                db.parts,
                bike_model_id=GSXR_K7,
                include_next_upgrade=False,
            )

        new = run()
        monkeypatch.setattr(bo, "RESPEND_ROUNDS", 0)
        one_pass = run()
        # One pass drops a part that fixes the same limit as another and
        # leaves its budget unspent (9.738 s, ₹41,106 of ₹60,000).
        assert one_pass.scoring_stats["dropped_part_ids"]
        assert new.optimized_et_s < one_pass.optimized_et_s - 0.1
        assert new.total_cost_inr <= 60_000
        dropped = set(new.scoring_stats["dropped_part_ids"])
        assert not dropped & {p.part_id for p in new.parts}

    def test_swap_pass_does_not_hide_a_redundant_part(self, db):
        """The swap pass traded the wheelie bar away and kept the swingarm
        extension, so drop-one found nothing and the build stopped at
        9.770 s. The bar without the extension runs 9.578 s."""
        cfg = _cfg(db, NINJA_H2_SX)
        res = bo.optimize_build(
            copy.deepcopy(cfg),
            60_000,
            db.parts,
            bike_model_id=NINJA_H2_SX,
            include_next_upgrade=False,
        )
        cats = {p.category for p in res.parts}
        assert "wheelie_bar" in cats and "swingarm_ext" not in cats
        assert res.optimized_et_s < 9.65
        assert res.total_cost_inr <= 60_000
        shipped = {p.part_id for p in res.parts}
        assert not shipped & set(res.scoring_stats["dropped_part_ids"])

    def test_more_passes_never_ship_a_slower_build(self, db, monkeypatch):
        for bike_id, budget in ((GSXR_K5, 150_000), (ZX10R_2004, 400_000)):
            cfg = _cfg(db, bike_id)
            new = bo.optimize_build(
                copy.deepcopy(cfg),
                budget,
                db.parts,
                bike_model_id=bike_id,
                include_next_upgrade=False,
            )
            with monkeypatch.context() as m:
                m.setattr(bo, "RESPEND_ROUNDS", 0)
                one_pass = bo.optimize_build(
                    copy.deepcopy(cfg),
                    budget,
                    db.parts,
                    bike_model_id=bike_id,
                    include_next_upgrade=False,
                )
            assert new.optimized_et_s <= one_pass.optimized_et_s + 1e-4


# ─────────────────────────────── O3: DNF ───────────────────────────────
@needs_native
class TestDidNotFinishIsNeverFast:
    def test_slow_run_gets_its_real_et(self, db):
        opt = bayesian_opt.BayesianBuildOptimizer(_cfg(db, SR400), budget_inr=60_000)
        # 22.9 hp detuned to 2.9 hp: misses the 26 s window, finishes later.
        cfg = opt._apply_params_to_config({"power_delta_hp": -20.0})
        assert not engine_select.make_engine(cfg).run().finished_quarter
        et = sobol.quarter_et_or_nan(cfg)
        assert 26.0 < et < sobol.DNF_RETRY_MAX_TIME_S

    def test_unfinished_run_scores_slow_in_the_bayesian_objective(self, db):
        opt = bayesian_opt.BayesianBuildOptimizer(_cfg(db, SR400), budget_inr=60_000)
        params = {"power_delta_hp": -30.0}  # clamped to 1 hp: never finishes
        assert math.isnan(opt._run_et(opt._apply_params_to_config(params)))
        et, _cost = opt._objective_with_penalty(params)
        assert et >= sobol.DNF_RETRY_MAX_TIME_S
        assert et > opt.base_et_s

    def test_power_bound_follows_the_bike(self, db):
        small = bayesian_opt.BayesianBuildOptimizer(_cfg(db, SR400), budget_inr=60_000)
        lo, hi = small.param_bounds["power_delta_hp"]
        nominal = small.base_config.engine.peak_power_hp
        assert lo == pytest.approx(-0.5 * nominal)
        assert (
            hi == bayesian_opt.BayesianBuildOptimizer.PARAM_BOUNDS["power_delta_hp"][1]
        )
        et, _ = small._objective_with_penalty({"power_delta_hp": lo})
        assert 0.0 < et < sobol.DNF_RETRY_MAX_TIME_S
        big = bayesian_opt.BayesianBuildOptimizer(_cfg(db, GSXR_K5), budget_inr=60_000)
        assert big.param_bounds["power_delta_hp"][0] == -30.0

    def test_sobol_on_a_weak_bike_has_no_index_above_one(self, db):
        pytest.importorskip("SALib")
        # 7.9 hp: samples with less power and more mass miss the 26 s window.
        # They used to enter the indices as 0.0 s (ET range from 0.0, total
        # indices near 8 on four parameters).
        res = sobol.compute_sobol_indices(_cfg(db, SPLENDOR_PLUS), n_samples=16)
        assert res.et_range[0] > 15.0
        assert float(res.ST.max()) <= 1.2  # sampling noise only
