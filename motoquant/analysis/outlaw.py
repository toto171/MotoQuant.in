"""
Outlaw / open-class ("max effort") build pipeline.

Composes the three previously-disjoint engines into one no-budget-limit
drag build, in the order that matters physically:

  1. TIRES    — best drag_prep rear fitment (highest mu_peak) applied first,
                because optimal parts/gearing shift once launch grip changes.
                Its price is deducted from the parts budget and included in
                total_cost_inr (itemised as tire_cost_inr / parts_cost_inr).
  2. PARTS    — build_optimizer.optimize_build with profile "full_race"
                (which whitelists every real category in the catalog:
                exhaust/ECU/boost/nitrous/wheelie bar/swingarm ext/...).
                "Unlimited" budget resolves to the ₹5M API ceiling — the sum
                of every premium part for a litre bike is ~₹1.5-2.5M, so the
                cap is unreachable in practice while keeping the knapsack DP
                memory bounded (roi.py allocates one bucket per ₹100 and
                overflows on float('inf')).
  3. SETUP    — ecu_autotune.autotune on the MODIFIED config (gearing sweep +
                launch-RPM sweep where the sim models it + tyre pressure and
                fuel/timing guidance, which are not simulated).
                Sprocket parts selected in stage 2 become the sweep center —
                autotune's rear-sprocket sweep owns the final gearing word.
  4. VERIFY   — autotune's combined verification sim (recommended gearing, plus
                launch RPM where modelled, on the full build) is the headline
                number; it is never slower than the built bike before setup.

Progress is partitioned across the stages like /api/jobs/compare does:
tires 0-0.05, parts 0.05-0.68, autotune 0.68-0.97, wrap-up to 1.0.
"""

from __future__ import annotations

import logging
from typing import Any

from .roi import json_safe as _finite  # shared JSON-safety net (nulls inf/nan)

logger = logging.getLogger(__name__)


# The API-level knapsack ceiling (see OptimizeBuildRequest.budget_inr le=5M).
UNLIMITED_BUDGET_INR = 5_000_000.0


def _span(progress_cb, lo: float, hi: float):
    """Map a stage's 0..1 progress onto the [lo, hi] slice of the whole job."""
    if progress_cb is None:
        return None

    def tick(frac: float, stage: str | None = None) -> None:
        try:
            frac = max(0.0, min(1.0, float(frac)))
        except (TypeError, ValueError):
            frac = 0.0
        progress_cb(lo + frac * (hi - lo), stage)

    return tick


def _best_drag_tire(tire_repo, bike_model_id: int) -> dict[str, Any] | None:
    """Highest-grip rear drag_prep fitment for the bike, or None."""
    try:
        fitments = tire_repo.get_bike_fitments(
            bike_model_id, position="rear", fitment_type="drag_prep"
        )
    except Exception:  # noqa: BLE001
        logger.debug("drag_prep fitment lookup failed", exc_info=True)
        return None
    best = None
    for f in fitments:
        mu = f.get("mu_peak")
        if mu is None:
            continue
        if best is None or mu > best.get("mu_peak", 0):
            best = f
    return best


def drag_tire_mu(
    tire_repo, bike_model_id: int | None, current_mu: float, tyre: dict
) -> float:
    """Grip with ``tyre`` (a fitment row) on the rear instead of the OEM tyre.

    The swap rule of every tyre path (``tire_repo.swapped_rear_mu``): grip
    scales by the ratio of the drag tyre's table grip to the bike's OEM rear
    tyre's, so a drag tyre's gain does not depend on which scale the bike's
    stock grip figure is on.
    """
    from ..database.tire_repo import swapped_rear_mu

    oem_mu = None
    getter = getattr(tire_repo, "oem_rear_mu", None)
    if getter is not None:
        try:
            oem_mu = getter(bike_model_id)
        except Exception:  # noqa: BLE001 — fall back to the table value
            logger.debug("OEM rear tyre lookup failed", exc_info=True)
    return swapped_rear_mu(current_mu, float(tyre["mu_peak"]), oem_mu)


def optimize_outlaw(
    base_config,
    parts_repo,
    tire_repo,
    *,
    bike_model_id: int | None = None,
    budget_inr: float | None = None,
    goal: str = "min_et",
    surrogate=None,
    surrogate_source: str = "none",
    max_candidates: int | None = None,
    gear_span: int = 3,
    launch_steps: int = 6,
    progress_cb=None,
) -> dict[str, Any]:
    """Run the composed outlaw/open-class pipeline. Returns a JSON-ready dict.

    ``budget_inr=None`` means "no limit" (resolved to the ₹5M internal cap —
    never pass float('inf') into the knapsack).
    """
    import copy

    from ..engine_select import make_engine
    from .build_optimizer import optimize_build
    from .ecu_autotune import autotune

    resolved_budget = (
        UNLIMITED_BUDGET_INR
        if budget_inr is None or budget_inr <= 0
        else min(float(budget_inr), UNLIMITED_BUDGET_INR)
    )

    config = copy.deepcopy(base_config)
    if progress_cb:
        progress_cb(0.01, "Baseline run")

    baseline = make_engine(copy.deepcopy(config)).run()
    baseline_et = float(baseline.time_quarter)
    baseline_trap_kmh = float(baseline.speed_quarter) * 3.6

    # ── Stage 1: drag rubber ────────────────────────────────────────────
    # The tyre is a purchase like any part: its price comes out of the parts
    # budget and is reported in total_cost_inr (the old pipeline spent the
    # full budget on parts AND fitted a ₹41,400 slick, overrunning a ₹60k
    # budget by 67% while reporting ₹58,700). A tyre that alone exceeds the
    # user's budget is skipped.
    tire_stage: dict[str, Any] = {"applied": False}
    tire_cost = 0.0
    budget_limited = not (budget_inr is None or budget_inr <= 0)
    if tire_repo is not None and bike_model_id is not None:
        if progress_cb:
            progress_cb(0.02, "Selecting drag rubber")
        best = _best_drag_tire(tire_repo, bike_model_id)
        if best is not None:
            stock_mu = float(config.tires.mu_peak)
            new_mu = drag_tire_mu(tire_repo, bike_model_id, stock_mu, best)
            price = float(best.get("price_inr") or 0.0)
            if new_mu > stock_mu and budget_limited and price > resolved_budget:
                tire_stage = {
                    "applied": False,
                    "note": (
                        f"best drag tyre (₹{price:,.0f}) exceeds the "
                        f"₹{resolved_budget:,.0f} budget — kept stock rubber"
                    ),
                    "price_inr": price,
                }
            elif new_mu > stock_mu:
                tire_cost = price
                config.tires.mu_peak = new_mu
                tire_stage = {
                    "applied": True,
                    "tire": f"{best.get('tire_manufacturer', '')} "
                    f"{best.get('model_name', '')}".strip(),
                    "size": best.get("size_designation"),
                    "mu_peak": new_mu,
                    "stock_mu_peak": stock_mu,
                    "price_inr": best.get("price_inr"),
                }
            else:
                tire_stage = {
                    "applied": False,
                    "note": "stock rubber already matches the best drag fitment",
                }
        else:
            tire_stage = {
                "applied": False,
                "note": "no drag_prep rear fitment in catalog for this bike",
            }

    # ── Stage 2: parts knapsack (full_race = every category eligible) ──
    parts_budget = max(0.0, resolved_budget - tire_cost)
    build = optimize_build(
        config,
        parts_budget,
        parts_repo,
        goal=goal,
        profile="full_race",
        bike_model_id=bike_model_id,
        surrogate=surrogate,
        surrogate_source=surrogate_source,
        max_candidates=max_candidates,
        progress_cb=_span(progress_cb, 0.05, 0.68),
    )
    build_dict = build.to_dict()
    # Apply in the order the optimizer verified (NA parts before boost),
    # NOT display order — re-applying display order flipped the final
    # boost_type and autotuned a different bike from the one priced.
    selected_ids = list(build_dict.get("applied_part_ids") or []) or [
        p["part_id"] for p in build_dict.get("parts", [])
    ]

    # ── Stage 3: apply build + autotune the modified bike ──────────────
    if progress_cb:
        progress_cb(0.68, "Applying build")
    modified = copy.deepcopy(config)
    if selected_ids:
        try:
            modified = parts_repo.apply_multiple(selected_ids, modified)
        except Exception as e:  # noqa: BLE001
            logger.warning("apply_multiple failed on outlaw build: %s", e)

    setup = autotune(
        modified,
        gear_span=gear_span,
        launch_steps=launch_steps,
        include_combined=True,
        progress_cb=_span(progress_cb, 0.70, 0.97),
    )
    setup_dict = setup.to_dict()

    # ── Wrap-up: headline numbers ───────────────────────────────────────
    combined = setup_dict.get("combined") or {}
    final_et = combined.get("et_s") or build_dict.get("optimized_et_s")
    final_trap = combined.get("trap_kmh") or build_dict.get("optimized_trap_kmh")

    if progress_cb:
        progress_cb(1.0, "Done")

    return _finite(
        {
            "class_label": "outlaw",
            "goal": goal,
            "budget_inr": None if budget_inr is None else float(budget_inr),
            "budget_resolved_inr": resolved_budget,
            "budget_unlimited": budget_inr is None or budget_inr <= 0,
            "baseline_et_s": round(baseline_et, 4),
            "baseline_trap_kmh": round(baseline_trap_kmh, 1),
            "tire_stage": tire_stage,
            "build": build_dict,
            "setup": setup_dict,
            "final_et_s": round(float(final_et), 4) if final_et else None,
            "final_trap_kmh": round(float(final_trap), 1) if final_trap else None,
            "total_delta_s": (
                round(float(final_et) - baseline_et, 4) if final_et else None
            ),
            "parts_budget_inr": parts_budget,
            "parts_cost_inr": build_dict.get("total_cost_inr"),
            "tire_cost_inr": tire_cost,
            "total_cost_inr": round(
                float(build_dict.get("total_cost_inr") or 0.0) + tire_cost, 2
            ),
            "notes": [
                "Stage order: drag rubber → parts (full_race knapsack) → gearing "
                "(and launch RPM where modelled) autotune on the modified bike → "
                "combined verification sim.",
                "Sprocket parts selected by the optimizer become the autotune "
                "gearing-sweep center; autotune owns the final gearing word.",
            ],
        }
    )
