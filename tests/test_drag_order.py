"""Guard: no catalog drag area contradicts the bike's bodywork.

``scripts/check_drag_order.py`` compares the drag area the simulator uses
across bikes on one engine platform (touring and adventure above naked and
sport, naked above faired sport), holds upright bodies above the median
faired sport bike, and holds every Cd at or above 0.50. The Tracer 9 GT broke
the first rule until its trap showed the touring default was right. ``KNOWN``
holds the bikes whose own measured test disputes the class default; one
that is fixed must leave it.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parent.parent


def _module():
    spec = importlib.util.spec_from_file_location(
        "check_drag_order", ROOT / "scripts" / "check_drag_order.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_no_new_drag_area_against_bodywork():
    mod = _module()
    flagged = {f["bike"]: f["reasons"] for f in mod.scan()}
    new = {b: r for b, r in flagged.items() if b not in mod.KNOWN}
    assert not new, f"drag area contradicts bodywork: {new}"


def test_known_list_has_no_fixed_entries():
    mod = _module()
    flagged = {f["bike"] for f in mod.scan()}
    stale = set(mod.KNOWN) - flagged
    assert not stale, f"no longer flagged, remove from KNOWN: {stale}"


def _bike(model, category, cd, area, bore=80.0):
    return SimpleNamespace(
        manufacturer="Maker",
        model_name=model,
        year_from=2024,
        category=category,
        cd=cd,
        frontal_area_m2=area,
        displacement_cc=900,
        bore_mm=bore,
        stroke_mm=60.0,
        cylinders=3,
        stroke_type=4,
    )


def test_scan_catches_each_rule():
    mod = _module()
    bikes = [
        _bike("Naked", "naked", 0.80, 0.52),  # 0.416
        _bike("Sport", "sport", 0.65, 0.45),  # 0.2925
        _bike("Tourer", "touring", 0.65, 0.55),  # 0.358 < naked sibling
        _bike("Racer", "sport", 0.42, 0.50, bore=70.0),  # Cd floor
        _bike("Bobber", "cruiser", 0.50, 0.45, bore=75.0),  # < sport median
        _bike("Adv", "adventure", 0.85, 0.58),  # 0.493: fine
    ]
    found = {f["bike"][1]: f["reasons"] for f in mod.scan(bikes)}
    assert set(found) == {"Tourer", "Racer", "Bobber"}
    assert "naked Naked" in found["Tourer"][0]
    assert "Cd 0.42" in found["Racer"][-1]
    assert "sport median" in found["Bobber"][0]
