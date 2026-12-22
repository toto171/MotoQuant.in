"""
test_gearing_sanity.py
======================
Parametric sanity checks over ALL_KNOWN_BIKES gear cassette data.

Rules
-----
1. top-gear ratio < 1.40 (catches data-entry TOP_GEAR_CRITICAL bugs like the
   old GSX-R 600 K6 at 1.407; the real-world range for any street/race bike
   is < 1.35, with documented exceptions noted below).
2. 1st-gear ratio >= 1.50 (floor for any production geared motorcycle; even
   adventure/touring bikes with short 1st gears are >= 1.8 — the 1.50 floor
   is a generous sanity bound to catch impossible values like 0.9 in 1st).
3. Gear count 4, 5, or 6 (3-speed and 7-speed exist as genuine edge cases
   in very old or racing-only machines; none are in ALL_KNOWN_BIKES today).
4. Gear ratios are strictly descending (each gear < previous).
5. No ratio <= 0 (negative or zero would crash the physics engine).

Known documented exceptions to rule 1 (top_gear >= 1.30):
- Suzuki Hayabusa (all gens): 6th = 1.304 — highway hyperbike, by design
- Honda CBR 600RR (PC40): 6th = 1.315 — close-ratio race gearbox, by design

These are explicitly whitelisted by (manufacturer_fragment, model_fragment).
"""

from __future__ import annotations

# Use -B flag equivalent by ensuring we read from source, not .pyc
import sys

import pytest


def _fresh_import(mod_path: str):
    """Import a module from source, bypassing .pyc cache."""
    if mod_path in sys.modules:
        del sys.modules[mod_path]
    import importlib.util

    spec_obj = importlib.util.find_spec(mod_path)
    if spec_obj is None:
        raise ImportError(mod_path)
    importlib.util.source_from_spec(spec_obj) if hasattr(spec_obj, "origin") else None
    mod = importlib.import_module(mod_path)
    return mod


from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES

# ── Whitelist: bikes whose top gear is legitimately >= 1.30 ──────────────────
# Each entry is (manufacturer_fragment, model_fragment) — both case-insensitive
TOP_GEAR_WHITELIST: list[tuple[str, str]] = [
    # ("suzuki", "hayabusa") REMOVED 2026-08-08: that entry was protecting a
    # data bug, not documenting reality. The old catalog cassette's 1.304 6th
    # (labelled "confirmed service manual" — it wasn't) rev-limited the bike
    # ~30 km/h below its own 299 limiter annotation. The real GSX1300R box
    # (34/13..24/23, service manual) has 6th = 1.043, which passes the
    # ordinary bound.
    ("honda", "cbr 600rr"),  # PC40 close-ratio race box: 6th = 1.315
    ("honda", "cbr600rr"),  # alternate model_name spelling
]


def _is_whitelisted(spec) -> bool:
    mfr = spec.manufacturer.lower()
    mdl = spec.model_name.lower()
    return any(mf in mfr and ml in mdl for mf, ml in TOP_GEAR_WHITELIST)


# Build parametrize list: only bikes that actually have gear_ratios set
_SPECS_WITH_RATIOS = [
    s
    for s in ALL_KNOWN_BIKES
    if s.gear_ratios
    and len(s.gear_ratios) >= 2
    and all(r is not None for r in s.gear_ratios)
]


def _spec_id(spec) -> str:
    return f"{spec.manufacturer} {spec.model_name} ({spec.year_from})"


# ── Test 1: top-gear ratio < 1.40 ────────────────────────────────────────────
@pytest.mark.parametrize("spec", _SPECS_WITH_RATIOS, ids=_spec_id)
def test_top_gear_below_1_40(spec):
    """Top-gear internal ratio must be < 1.40 for any bike without a whitelist entry.

    Threshold is 1.40 (not 1.10) because many legitimate close-ratio gearboxes
    sit in the 1.10-1.30 range. 1.40+ is a clear data-entry error — no
    production gearbox in the catalog should exceed this.
    Whitelisted exceptions (Hayabusa 1.304, CBR600RR PC40 1.315) are documented.
    """
    top = spec.gear_ratios[-1]
    if _is_whitelisted(spec):
        pytest.skip(f"Whitelisted: {spec.model_name} top={top:.3f}")
    assert top < 1.40, (
        f"{spec.manufacturer} {spec.model_name} ({spec.year_from}): "
        f"top-gear={top:.3f} >= 1.40 — likely data-entry error. "
        f"Check service manual for correct 6th-gear ratio."
    )


# ── Test 2: first-gear ratio >= 1.50 ─────────────────────────────────────────
@pytest.mark.parametrize("spec", _SPECS_WITH_RATIOS, ids=_spec_id)
def test_first_gear_above_1_50(spec):
    """1st-gear ratio must be >= 1.50.

    Even the most extreme overdrive 1st gears (adventure bikes with short 1st
    for trail use) stay above 2.0. The 1.50 floor catches impossible values
    (< 1.0 would mean 1st gear is an overdrive, which is never true for a
    motorcycle).
    """
    first = spec.gear_ratios[0]
    assert first >= 1.50, (
        f"{spec.manufacturer} {spec.model_name} ({spec.year_from}): "
        f"1st-gear={first:.3f} < 1.50 — physically impossible. "
        f"Check service manual."
    )


# ── Test 3: gear count in expected range ────────────────────────────────────
@pytest.mark.parametrize("spec", _SPECS_WITH_RATIOS, ids=_spec_id)
def test_gear_count_4_to_6(spec):
    """ALL_KNOWN_BIKES should only contain 4-, 5-, or 6-speed transmissions.

    3-speed and 7-speed are genuine edge cases that do not appear in this
    catalog. If a new bike is added with an unusual gear count, it should
    be explicitly reviewed and this whitelist updated.
    """
    n = len(spec.gear_ratios)
    assert n in (4, 5, 6), (
        f"{spec.manufacturer} {spec.model_name} ({spec.year_from}): "
        f"{n}-speed transmission is outside expected range 4-6. "
        f"If correct, add a documented exception to this test."
    )


# ── Test 4: ratios are strictly descending ────────────────────────────────────
@pytest.mark.parametrize("spec", _SPECS_WITH_RATIOS, ids=_spec_id)
def test_ratios_strictly_descending(spec):
    """Each successive gear ratio must be lower than the previous.

    This is a fundamental mechanical property: higher gear = lower ratio.
    A non-descending sequence indicates copy-paste errors or swapped entries.
    """
    ratios = spec.gear_ratios
    for i in range(len(ratios) - 1):
        assert ratios[i] > ratios[i + 1], (
            f"{spec.manufacturer} {spec.model_name} ({spec.year_from}): "
            f"gear {i + 1}={ratios[i]:.3f} <= gear {i + 2}={ratios[i + 1]:.3f} "
            f"— ratios must be strictly descending."
        )


# ── Test 5: no non-positive ratio ────────────────────────────────────────────
@pytest.mark.parametrize("spec", _SPECS_WITH_RATIOS, ids=_spec_id)
def test_no_nonpositive_ratio(spec):
    """All gear ratios must be positive numbers."""
    for i, r in enumerate(spec.gear_ratios, 1):
        assert r > 0, (
            f"{spec.manufacturer} {spec.model_name} ({spec.year_from}): "
            f"gear {i} ratio={r} <= 0 — physically impossible."
        )


# ── Test 6: pin gear COUNTS corrected by the GEARAUDIT pass (2026-06-13) ──────
# These bikes had their gear count verified against real-world specs and
# corrected. A future copy-paste from a sibling spec must not silently revert
# the count. Each tuple: (model_name, model_code, expected_gear_count).
# Sources are documented inline in known_bikes*.py next to each spec.
GEARAUDIT_PINNED_COUNTS: list[tuple[str, str, int]] = [
    # (The Suzuki Intruder 250 pin was dropped on 2026-12-01 with the entry:
    # no such production model was found.)
    # Suzuki V-Strom SX 250 (DR-Z250SX) — same SG250 engine as Gixxer 250 →
    # 6-speed (the prior "Gixxer 250 5-speed" comment was factually wrong). Was 5.
    ("V-Strom SX 250", "DR-Z250SX", 6),
]


@pytest.mark.parametrize(
    "model_name,model_code,expected_count",
    GEARAUDIT_PINNED_COUNTS,
    ids=[f"{m} ({c})" for m, c, _ in GEARAUDIT_PINNED_COUNTS],
)
def test_gearaudit_pinned_gear_counts(model_name, model_code, expected_count):
    """Pin the gear counts corrected by the 2026-06-13 GEARAUDIT pass.

    Guards against a future copy-paste from a sibling spec silently reverting a
    verified count (the documented copy-paste failure mode in this codebase).
    """
    matches = [
        s
        for s in ALL_KNOWN_BIKES
        if s.model_name == model_name and s.model_code == model_code
    ]
    assert matches, f"{model_name} ({model_code}) not found in ALL_KNOWN_BIKES"
    spec = matches[0]
    assert spec.gears == expected_count, (
        f"{model_name} ({model_code}): spec.gears={spec.gears} "
        f"!= verified {expected_count} (see GEARAUDIT comment in known_bikes*.py)"
    )
    assert spec.gear_ratios is not None and len(spec.gear_ratios) == expected_count, (
        f"{model_name} ({model_code}): len(gear_ratios)="
        f"{len(spec.gear_ratios) if spec.gear_ratios else None} "
        f"!= verified {expected_count}"
    )


# ── Overall-gearing plausibility gate ────────────────────────────────────────
# The cassette checks above never look at the primary reduction, so a bike can
# pass every one of them and still be geared 40-60 % too tall (a litre-bike
# primary on a 150 cc single). scripts/check_gearing_plausibility.py measures
# top-gear speed at peak-power rpm against the simulated terminal speed and the
# gear in which terminal speed is reached. tests/data/gearing_plausibility_baseline.json
# records the bikes flagged TODAY: a new bike may not join them, and a baselined
# bike that is fixed must be removed (regenerate with --write-baseline).


def _plausibility_state():
    import importlib.util
    from pathlib import Path

    path = (
        Path(__file__).resolve().parent.parent
        / "scripts"
        / "check_gearing_plausibility.py"
    )
    spec = importlib.util.spec_from_file_location("check_gearing_plausibility", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    specs = list(ALL_KNOWN_BIKES)
    keys = mod.bike_keys(specs)
    base = mod.load_baseline()
    # A bike absent from the cached terminal table (newly added) is simulated.
    missing = {k for k in keys if k not in base["terminal"]}
    terminal = dict(base["terminal"])
    terminal.update(mod.compute_terminal_table(specs, keys, only=missing, workers=1))
    return mod, base, mod.evaluate(specs, keys, terminal)


@pytest.fixture(scope="module")
def plausibility():
    return _plausibility_state()


def test_no_new_gearing_plausibility_flags(plausibility):
    _mod, base, flagged = plausibility
    new = sorted(set(flagged) - set(base["flagged"]))
    assert not new, (
        "bikes with implausible overall gearing that are not in the baseline "
        f"(top-gear speed at peak rpm > 1.25x terminal, or terminal 2+ gears below "
        f"top): {new}. Fix the bike's primary_ratio/cassette from a sourced "
        "manual; do not add it to the baseline."
    )


def test_gearing_plausibility_baseline_shrinks(plausibility):
    _mod, base, flagged = plausibility
    fixed = sorted(set(base["flagged"]) - set(flagged))
    assert not fixed, (
        f"{fixed} are no longer flagged: regenerate the baseline with "
        "`python scripts/check_gearing_plausibility.py --write-baseline` so it shrinks."
    )


def test_gearing_plausibility_baseline_covers_whole_catalog(plausibility):
    mod, base, _flagged = plausibility
    keys = mod.bike_keys(list(ALL_KNOWN_BIKES))
    stale = sorted(set(base["terminal"]) - set(keys))
    assert not stale, (
        f"baseline terminal table lists bikes no longer in the catalog: {stale}"
    )


@pytest.mark.skipif(
    __import__("os").environ.get("MOTOQUANT_SLOW_TESTS") != "1",
    reason="re-simulates terminal speed for a sample of bikes",
)
def test_cached_terminal_speeds_match_fresh_simulation(plausibility):
    mod, base, _flagged = plausibility
    specs = list(ALL_KNOWN_BIKES)
    keys = mod.bike_keys(specs)
    for i in range(0, len(specs), 60):
        fresh = mod.terminal_speed(specs[i])
        cached = base["terminal"][keys[i]]
        assert abs(fresh[0] - cached[0]) < 0.01 and fresh[1] == cached[1], keys[i]


def test_every_tier1_maker_key_can_match_a_catalog_bike():
    """A Tier-1 entry whose maker key matches no catalog maker is dead data.

    ``lookup_gear_ratios`` slugs the maker with underscores ("MV Agusta" ->
    "mv_agusta"), so a key written with a space never matched (audit D3,
    22 Dec 2026).
    """
    from motoquant.scraper import gear_ratios
    from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES

    slugs = {b.manufacturer.lower().strip().replace(" ", "_") for b in ALL_KNOWN_BIKES}
    dead = [(e["mfr"], e["model"]) for e in gear_ratios._DB if e["mfr"] not in slugs]
    assert not dead, dead
