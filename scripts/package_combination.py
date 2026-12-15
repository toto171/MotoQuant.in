#!/usr/bin/env python3
"""package_combination.py -- do stacked breathing parts gain the product of their factors?

Part of the December 2026 mod audit (reports/mod_audit_2026_12.md, section
17). The app applies parts one after the other, so an exhaust, an air filter
and an ECU map device together gain the product of their class factors. The
whole-build check (section 15) found stacked power parts too high on a litre
superbike. This script tests the product on every published package of such
parts found (``scripts/mod_evidence_2026_12.json``, "breathing_packages",
each figure read twice):

* each package's residual against the product of the catalog's current class
  factors, ``ln(measured ratio / product)``;
* a diminishing factor ``d`` on every part after the first
  (``r = f1 * prod(1 + d (f_i - 1))``), fitted to the packages and checked
  leave-one-out against the plain product;
* the litre-superbike tables (Akrapovic, measured with the map the page
  requires) against the product the app gave before (inline-four full system
  times a map device) and against their own median, leave-one-out.

Nothing here touches the catalog; ``tests/test_package_combination.py`` holds
the evidence file's "fit" block to a fresh run.

Usage:
    python scripts/package_combination.py          # print the analysis
    python scripts/package_combination.py --write  # also write the fit block
"""

from __future__ import annotations

import json
import math
import statistics as st
import sys
from pathlib import Path

_REPO = Path(__file__).resolve().parent.parent
EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"

# The grid ``d`` is searched on: 0 (later parts add nothing) to 2 (they add
# twice their factor), in steps of 0.01.
D_GRID = tuple(i / 100 for i in range(201))


def load(path: Path = EVIDENCE) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))["breathing_packages"]


def measured_ratio(pkg: dict) -> float:
    return st.mean(pkg["after"]) / pkg["before"]


def predicted(pkg: dict, factors: dict, d: float = 1.0) -> float:
    """The package's ratio when every part after the first gains ``d`` times
    its class gain. On a stock bike the first added part counts in full; on a
    bike that already carries parts every added part is a later one."""
    r = 1.0
    for i, cls in enumerate(pkg["added"]):
        full = i == 0 and pkg["base"] == "stock"
        r *= 1.0 + (factors[cls] - 1.0) * (1.0 if full else d)
    return r


def residual(pkg: dict, factors: dict, d: float = 1.0) -> float:
    return math.log(measured_ratio(pkg) / predicted(pkg, factors, d))


def fit_d(pkgs: list[dict], factors: dict) -> float:
    """The grid ``d`` with the least summed absolute residual (first on ties)."""
    return min(D_GRID, key=lambda d: sum(abs(residual(p, factors, d)) for p in pkgs))


def leave_one_out(pkgs: list[dict], factors: dict) -> list[dict]:
    out = []
    for i, p in enumerate(pkgs):
        d = fit_d(pkgs[:i] + pkgs[i + 1 :], factors)
        out.append(
            {
                "label": p["label"],
                "d": d,
                "abs_pct_product": round(100 * abs(residual(p, factors)), 2),
                "abs_pct_d_rule": round(100 * abs(residual(p, factors, d)), 2),
            }
        )
    return out


def superbike_check(lsb: dict, factors: dict) -> dict:
    """Litre-superbike tables: the old product against the class median."""
    ratios = [u["system_kw"] / u["stock_kw"] for u in lsb["used"]]
    product = factors["i4_full_system"] * factors["map_device"]
    loo = [st.median(ratios[:i] + ratios[i + 1 :]) for i in range(len(ratios))]
    e_prod = [abs(math.log(r / product)) for r in ratios]
    e_med = [abs(math.log(r / m)) for r, m in zip(ratios, loo)]
    return {
        "n": len(ratios),
        "min_ratio": round(min(ratios), 4),
        "max_ratio": round(max(ratios), 4),
        "median": round(st.median(ratios), 4),
        "old_product": round(product, 4),
        "loo_median_abs_pct": {
            "product": round(100 * st.median(e_prod), 2),
            "class_median": round(100 * st.median(e_med), 2),
        },
        "loo_max_abs_pct_class_median": round(100 * max(e_med), 2),
    }


def analyse(bp: dict | None = None) -> dict:
    bp = bp if bp is not None else load()
    factors = bp["class_factors"]
    pkgs = bp["packages"]
    res = [residual(p, factors) for p in pkgs]
    loo = leave_one_out(pkgs, factors)

    def _loo_summary(rows):
        a = [r["abs_pct_product"] for r in rows]
        b = [r["abs_pct_d_rule"] for r in rows]
        return {
            "median_abs_pct": {
                "product": round(st.median(a), 2),
                "d_rule": round(st.median(b), 2),
            },
            "mean_abs_pct": {
                "product": round(st.mean(a), 2),
                "d_rule": round(st.mean(b), 2),
            },
        }

    approx = [p for p in pkgs if "approximate" not in p.get("note", "")]
    return {
        "n_packages": len(pkgs),
        "residual_pct": {
            "median": round(100 * st.median(res), 2),
            "mean": round(100 * st.mean(res), 2),
        },
        "d_all": fit_d(pkgs, factors),
        "leave_one_out": _loo_summary(loo),
        "d_without_approximate_stock": fit_d(approx, factors),
        "leave_one_out_without_approximate_stock": _loo_summary(
            leave_one_out(approx, factors)
        ),
        "litre_superbike": superbike_check(bp["litre_superbike"], factors),
    }


def main(argv: list[str]) -> int:
    bp = load()
    factors = bp["class_factors"]
    for p in bp["packages"]:
        print(
            f"{p['label'][:64]:64s} measured {measured_ratio(p):.4f} "
            f"product {predicted(p, factors):.4f} "
            f"residual {100 * residual(p, factors):+.2f} %"
        )
    fit = analyse(bp)
    print(json.dumps(fit, indent=1))
    if "--write" in argv:
        data = json.loads(EVIDENCE.read_text(encoding="utf-8"))
        data["breathing_packages"]["fit"] = fit
        EVIDENCE.write_text(
            json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        print(f"wrote the fit block to {EVIDENCE.relative_to(_REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
