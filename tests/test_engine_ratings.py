"""Guard: catalog ratings that cannot all be true.

``scripts/check_engine_ratings.py`` checks each row's four rating figures
against each other (torque at the power peak cannot exceed peak torque,
power at the torque peak cannot exceed peak power, the power peak comes
after the torque peak), against the lowest torque-at-power-peak fraction
among maker-documented rows of the same engine type, against same-engine
rows of the same maker, against overlapping rows of the same model, and
the documented rows against their documents (``scripts/maker_ratings.json``).
A new finding fails here; ``tests/data/engine_ratings_baseline.json`` holds
the open ones (reports/engine_ratings_2026_12.md).
"""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parent.parent


def _module():
    spec = importlib.util.spec_from_file_location(
        "check_engine_ratings", ROOT / "scripts" / "check_engine_ratings.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _bike(model, hp, prpm, tq, trpm, **kw):
    base = {
        "manufacturer": "Testmoto",
        "model_name": model,
        "year_from": 2020,
        "year_to": 2022,
        "cylinders": 2,
        "stroke_type": 4,
        "bore_mm": 80.0,
        "stroke_mm": 60.0,
        "displacement_cc": 603,
        "peak_power_hp": hp,
        "peak_power_rpm": prpm,
        "peak_torque_nm": tq,
        "peak_torque_rpm": trpm,
    }
    base.update(kw)
    return SimpleNamespace(**base)


def _codes(findings, model):
    return {f["code"] for f in findings if f["bike"][1] == model}


def test_no_new_finding_and_no_stale_baseline_entry():
    mod = _module()
    keys = {mod.finding_key(f) for f in mod.scan()}
    base = mod.load_baseline()
    new = sorted(keys - set(base))
    stale = sorted(set(base) - keys)
    assert not new, (
        f"rating findings not in the baseline (fix from a maker document): {new}"
    )
    assert not stale, f"baseline entries no longer flagged, remove them: {stale}"


def test_baseline_entries_say_why():
    data = json.loads(
        (ROOT / "tests" / "data" / "engine_ratings_baseline.json").read_text()
    )
    assert all(e["why"].strip() for e in data["findings"])


def test_registry_rows_resolve_and_match_their_document():
    mod = _module()
    from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES

    keys = {mod.bike_key(s) for s in ALL_KNOWN_BIKES}
    rows = mod.load_registry()
    assert rows
    for row in rows:
        key = (row["manufacturer"], row["model_name"], row["year_from"])
        assert key in keys, f"maker_ratings.json row names no catalog row: {key}"
        assert row["power_unit"] in mod.HP_PER
        assert row["source"] and row["quote"]
    drift = [f for f in mod.scan() if f["code"] == "differs-from-maker-document"]
    assert not drift, drift


def test_bands_come_from_documented_rows():
    mod = _module()
    from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES

    rows = mod.load_registry()
    band = mod.bands(ALL_KNOWN_BIKES, rows)
    by_key = {mod.bike_key(s): s for s in ALL_KNOWN_BIKES}
    for engine_type, (lo, n) in band.items():
        fractions = [
            mod.doc_torque_fraction(r)
            for r in rows
            if mod.engine_type(
                by_key[(r["manufacturer"], r["model_name"], r["year_from"])]
            )
            == engine_type
        ]
        assert n == len(fractions) >= mod.MIN_VERIFIED
        assert lo == min(fractions)
        assert 0.5 < lo < 1.0


def test_physical_bounds():
    mod = _module()
    good = _bike("good", 72.4, 9000, 68.0, 6500)  # Tenere 700
    # torque at the power peak above peak torque (the 959's old 157 hp @
    # 10,500 with 102 Nm)
    high_t = _bike("hight", 157.0, 10500, 102.0, 8000, cylinders=2)
    # power at the torque peak above peak power
    high_p = _bike("highp", 64.8, 7700, 80.0, 5900, bore_mm=70.0)
    # power peak not above torque peak
    order = _bike("order", 40.0, 6000, 50.0, 6000, bore_mm=90.0)
    findings = mod.scan([good, high_t, high_p, order], registry=[])
    assert not _codes(findings, "good")
    assert "torque-at-power-peak-above-peak-torque" in _codes(findings, "hight")
    assert "power-at-torque-peak-above-peak-power" in _codes(findings, "highp")
    assert "power-rpm-not-above-torque-rpm" in _codes(findings, "order")


def test_rounding_slack():
    mod = _module()
    # 0.8 % over: inside ROUND_TOL
    tq = 72.4 * mod.W_PER_HP / mod.omega(9000) / 1.008
    findings = mod.scan([_bike("round", 72.4, 9000, tq, 6500)], registry=[])
    assert not _codes(findings, "round")


def test_band_flags_low_fraction_once_enough_rows_are_documented():
    mod = _module()
    docs, registry = [], []
    for i in range(mod.MIN_VERIFIED):
        b = _bike(
            f"doc{i}",
            30.0,
            8000,
            27.5 + 0.3 * i,
            6000,
            cylinders=1,
            bore_mm=70.0 + 3 * i,
        )
        docs.append(b)
        registry.append(
            {
                "manufacturer": b.manufacturer,
                "model_name": b.model_name,
                "year_from": b.year_from,
                "power": b.peak_power_hp,
                "power_unit": "hp",
                "power_rpm": b.peak_power_rpm,
                "torque_nm": b.peak_torque_nm,
                "torque_rpm": b.peak_torque_rpm,
                "source": "test",
                "quote": "test",
            }
        )
    lo = min(mod.torque_fraction(b) for b in docs)
    # the SR400's old rating: 20 hp @ 5,500 with 33 Nm @ 4,000 (0.785)
    low = _bike("low", 20.0, 5500, 33.0, 4000, cylinders=1, bore_mm=40.0)
    assert mod.torque_fraction(low) < lo
    findings = mod.scan(docs + [low], registry=registry)
    assert "torque-fraction-below-verified" in _codes(findings, "low")
    assert not any(_codes(findings, b.model_name) for b in docs)
    # one documented row short of MIN_VERIFIED: no band
    findings = mod.scan(docs + [low], registry=registry[:-1])
    assert "torque-fraction-below-verified" not in _codes(findings, "low")


def test_engine_family_rpm_and_overlap():
    mod = _module()
    # the KTM 373 cc case: same engine and figures, other rpm
    a = _bike(
        "Duke 390", 42.9, 9000, 37.0, 7000, cylinders=1, bore_mm=89.0, stroke_mm=60.0
    )
    b = _bike(
        "RC 390", 42.9, 8000, 37.0, 6500, cylinders=1, bore_mm=89.0, stroke_mm=60.0
    )
    # a duplicate row of the same model with another rating
    c = _bike(
        "390 Duke (2023-2024)",
        46.0,
        9000,
        37.0,
        7000,
        cylinders=1,
        bore_mm=89.0,
        stroke_mm=60.0,
        year_from=2021,
        year_to=2024,
    )
    # another maker's engine of the same size is not a family
    d = _bike(
        "RC 390",
        42.9,
        8000,
        37.0,
        6500,
        cylinders=1,
        bore_mm=89.0,
        stroke_mm=60.0,
        manufacturer="Othermoto",
    )
    findings = mod.scan([a, b, c, d], registry=[])
    assert "engine-family-rpm" in _codes(findings, "RC 390")
    assert "engine-family-rpm" in _codes(findings, "Duke 390")
    assert "overlapping-rows-conflict" in _codes(findings, "390 Duke (2023-2024)")
    assert not any(
        f["code"] == "engine-family-rpm" and f["bike"][0] == "Othermoto"
        for f in findings
    )


def test_document_drift():
    mod = _module()
    b = _bike("drift", 80.0, 9250, 70.0, 6500)
    row = {
        "manufacturer": "Testmoto",
        "model_name": "drift",
        "year_from": 2020,
        "power": 59.0,
        "power_unit": "kW",
        "power_rpm": 9250,
        "torque_nm": 70.0,
        "torque_rpm": [6000, 7000],
        "source": "test",
        "quote": "test",
    }
    # 80 hp is the CV figure: 59 kW is 79.1 hp
    findings = mod.scan([b], registry=[row])
    assert "differs-from-maker-document" in _codes(findings, "drift")
    b.peak_power_hp = 79.1
    assert not mod.scan([b], registry=[row])
