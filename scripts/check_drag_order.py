#!/usr/bin/env python3
"""Catalog drag areas that contradict the bike's bodywork.

The catalog gives most bikes their own drag coefficient and frontal area,
and few of those pairs are sourced. One was wrong in a way bodywork alone
shows: the Tracer 9 GT (half fairing, screen) had less drag area than the
naked MT-09 on the same engine, and its measured trap matched only once it
took the touring default (``reports/platform_errors_2026_12.md`` section 8).
This scan flags the same kind of contradiction across the catalog, on the
drag area the simulator uses (``importer._build_aero_from_spec``):

* **platform order**: on one engine platform (``outlier_review``'s engine
  signature), a touring or adventure bike must not have less drag area than
  a naked or faired sport sibling, and a naked bike must not have less than
  a faired sport sibling (a fairing lowers Cd more than it adds area);
* **upright floor**: a touring, adventure or cruiser bike must not have less
  drag area than the median faired sport bike, since the rider sits up;
* **Cd floor**: no bike with a rider has a drag coefficient below 0.50,
  lower than a racer tucked behind a full fairing (0.42 is the sub-500 cc
  faired-sport default that ``importer._build_aero_from_spec`` dropped).

The catalog prints no width or height, so frontal area cannot be checked
against the bike's dimensions.

``KNOWN`` lists the bikes still flagged, each with the measured test that
keeps its value from being settled by the class default.
``tests/test_drag_order.py`` fails on any other finding.

Usage::

    python scripts/check_drag_order.py            # list findings
"""

from __future__ import annotations

import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from motoquant.scraper.importer import _build_aero_from_spec  # noqa: E402
from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES  # noqa: E402
from scripts.outlier_review import engine_signature  # noqa: E402

#: Bodies that put the rider upright behind a screen or none.
UPRIGHT_SCREEN = ("touring", "adventure")
UPRIGHT = (*UPRIGHT_SCREEN, "cruiser")
#: Drag area a bike may fall below a sibling it should exceed, m^2.
ORDER_TOL = 0.005
CD_FLOOR = 0.50

#: Still flagged, value kept because a measured test of the bike disputes
#: the class default: (manufacturer, model_name, year_from) -> why.
KNOWN: dict[tuple[str, str, int], str] = {
    ("Kawasaki", "Ninja H2 SX SE+", 2024): (
        "0.280 m2 sits below its sport siblings, but Cycle World's 12/18 "
        "trap (231.7 km/h) is already 2.6 % above the simulated one at this "
        "drag area; more drag widens the gap. The supercharger's boost is "
        "not modelled."
    ),
    ("Suzuki", "V-Strom 800DE", 2023): (
        "0.365 m2 sits below the GSX-8S, but the simulator is already 0.18 s "
        "slow of inSella's 0-400 m test; no trap or top speed to settle drag."
    ),
    ("BMW", "R 1300 GS", 2024): (
        "0.374 m2 sits below the R 1300 R, but the simulator is already "
        "0.12 s slow of inSella's 0-400 m test; no trap or top speed."
    ),
    ("CFMoto", "450MT", 2024): (
        "0.348 m2 sits below the 450NK; inSella's 0-400 m test is matched "
        "(+0.03 s) at this value; no trap or top speed."
    ),
    ("Honda", "CB650F", 2014): (
        "0.275 m2 sits below the CBR650R. Otomotif's trap (177.5 km/h) is "
        "7.5 % below the simulated one, which more drag would close, but "
        "road-logger tests trap low by about that much on every bike "
        "(reports/logger_splits_2026_12.md), so it does not settle drag."
    ),
    ("Honda", "CB650F", 2017): (
        "The 2017-2018 CB650F: the 2014 entry's body and drag figures, split "
        "from it by power rating on 2026-12-15 (reports/market_mismatch_2026_12.md); "
        "no test of its own."
    ),
}


def drag_area(spec) -> tuple[float, float]:
    """``(Cd, CdA m^2)`` the simulator gives this spec."""
    aero = _build_aero_from_spec(spec)
    return aero.cd, aero.cd * aero.frontal_area_m2


def _key(spec) -> tuple[str, str, int]:
    return (spec.manufacturer, spec.model_name, spec.year_from)


def scan(bikes=None) -> list[dict]:
    """Every bike whose drag area contradicts its bodywork."""
    bikes = list(ALL_KNOWN_BIKES if bikes is None else bikes)
    aero = {_key(s): drag_area(s) for s in bikes}
    sport = [aero[_key(s)][1] for s in bikes if s.category == "sport"]
    sport_median = statistics.median(sport) if sport else 0.0

    platforms: dict[tuple, list] = {}
    for s in bikes:
        sig = engine_signature(s)
        if sig is not None:
            platforms.setdefault(sig, []).append(s)

    reasons: dict[tuple[str, str, int], list[str]] = {}
    for s in bikes:
        k = _key(s)
        cd, cda = aero[k]
        why = reasons.setdefault(k, [])
        if s.category in UPRIGHT_SCREEN:
            lower = ("naked", "sport")
        elif s.category == "naked":
            lower = ("sport",)
        else:
            lower = ()
        above: dict[str, tuple[str, float]] = {}
        for sib in platforms.get(engine_signature(s), []):
            if sib is s or sib.category not in lower:
                continue
            sib_cda = aero[_key(sib)][1]
            if (
                cda < sib_cda - ORDER_TOL
                and sib_cda > above.get(sib.model_name, ("", 0.0))[1]
            ):
                above[sib.model_name] = (sib.category, sib_cda)
        for name, (cat, sib_cda) in sorted(above.items()):
            why.append(
                f"{s.category} {cda:.3f} m2 below {cat} {name} "
                f"{sib_cda:.3f} on its engine"
            )
        if s.category in UPRIGHT and cda < sport_median - ORDER_TOL:
            why.append(
                f"{s.category} {cda:.3f} m2 below the sport median {sport_median:.3f}"
            )
        if cd < CD_FLOOR:
            why.append(f"Cd {cd:.2f} below {CD_FLOOR:.2f}")
    return [
        {"bike": k, "cda": aero[k][1], "reasons": v}
        for k, v in sorted(reasons.items())
        if v
    ]


def main() -> int:
    findings = scan()
    new = [f for f in findings if f["bike"] not in KNOWN]
    for f in findings:
        tag = "known" if f["bike"] in KNOWN else "NEW"
        print(f"[{tag}] {' '.join(map(str, f['bike']))}: {f['cda']:.3f} m2")
        for r in f["reasons"]:
            print(f"    {r}")
    stale = set(KNOWN) - {f["bike"] for f in findings}
    for bike in sorted(stale):
        print(f"STALE KNOWN entry no longer flagged: {bike}")
    print(f"{len(findings)} flagged, {len(new)} new, {len(stale)} stale")
    return 1 if new or stale else 0


if __name__ == "__main__":
    sys.exit(main())
