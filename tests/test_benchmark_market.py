"""The market and model-year gate, and the two catalog splits it came with.

scripts/check_benchmark_market.py flags a measured test scored on a catalog
row of another market or another tune; reports/market_mismatch_2026_12.md
has the audit. The Bonneville T100 and the CB650F were split by power
rating on maker documents (patch_2026_12_15_market_splits.py).
"""

from __future__ import annotations

import dataclasses
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import check_benchmark_market as gate  # noqa: E402

from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES  # noqa: E402
from motoquant.scraper.sourced_gearing import sourced_gearing_for  # noqa: E402


def _spec(model, year_from):
    for s in ALL_KNOWN_BIKES:
        if s.model_name == model and s.year_from == year_from:
            return s
    raise AssertionError(f"{model} {year_from} not in the catalog")


def test_gate_matches_its_baseline():
    assert gate.main([]) == 0


def test_every_baselined_finding_says_why():
    data = json.loads(gate.BASELINE_PATH.read_text(encoding="utf-8"))
    for entry in data["accepted"]:
        assert len(entry["why"]) > 40 and "TODO" not in entry["why"], entry["id"]


@pytest.mark.parametrize(
    "source, market",
    [
        ("Otomotif Racelogic instrumented 402m test (Indonesia, 4/2021)", "ID"),
        ("GridOto Racelogic instrumented 402m test", "ID"),
        (
            "inSella instrumented 0-400 m test, Corrsys-Datron DAS-1 (Italy, 2018 bike)",
            "EU",
        ),
        (
            "Sport Rider (Cycle World sportbike-performance-numbers, timing-strip 2006)",
            "US",
        ),
        ("Cycle World 7/17 (2017 Z900, middleweight naked comparison)", "US"),
        ("MCN dragstrip test", "EU"),
        ("MotoStatz 2018", None),
        ("DERIVED (134hp boxer)", None),
    ],
)
def test_test_market(source, market):
    assert gate.test_market(source) == market


def test_catalog_market_from_name_and_entry():
    assert gate.catalog_market("Y15ZR (Malaysia)") == frozenset({"MY"})
    assert gate.catalog_market("MT-15 (Indonesia)") == frozenset({"ID"})
    assert gate.catalog_market("Z650") is None
    # The Indian MT-15 V2 names no market; its entry states it.
    assert gate.catalog_market("MT-15 V2", _spec("MT-15 V2", 2021)) == frozenset({"IN"})


def test_market_rule_fires_on_the_indonesian_r15m_test():
    rules = {f["rule"] for f in gate.findings().values()}
    assert {"market", "engine"} <= rules
    assert any(
        f["rule"] == "market" and f["bike"].startswith("Yamaha|YZF-R15M|")
        for f in gate.findings().values()
    )


def test_engine_rule_catches_the_old_t100_row():
    """The pre-split row (2017-2026, the 2021 rating) against inSella's 2018
    test bike, whose dyno peaks at 6,000 rpm: flagged. The 2017-2020 row the
    test is now scored on is not."""
    new = _spec("Bonneville T100", 2017)
    old = dataclasses.replace(
        new, year_to=2026, peak_power_hp=65.0, peak_power_rpm=7400, peak_torque_rpm=3750
    )
    old_found = gate.findings([old])
    assert any(f["rule"] == "engine" for f in old_found.values()), old_found
    assert not gate.findings([new])


def test_t100_split_on_triumph_figures():
    early, late = _spec("Bonneville T100", 2017), _spec("Bonneville T100", 2021)
    assert (early.year_to, late.year_to) == (2020, 2026)
    # 55 PS / 54 bhp (40.5 kW) @ 5,900; 80 Nm @ 3,230; dry 213 kg.
    assert (early.peak_power_hp, early.peak_power_rpm) == (54.3, 5900)
    assert (early.peak_torque_nm, early.peak_torque_rpm) == (80.0, 3230)
    assert early.dry_mass_kg == 213.0
    # 65 PS / 64.1 bhp (47.8 kW) @ 7400; 80 Nm @ 3750; wet 228 kg.
    assert (late.peak_power_hp, late.peak_power_rpm) == (64.1, 7400)
    assert (late.peak_torque_nm, late.peak_torque_rpm) == (80.0, 3750)
    assert late.wet_mass_kg == 228.0


def test_cb650f_split_on_honda_figures():
    early, late = _spec("CB650F", 2014), _spec("CB650F", 2017)
    assert (early.year_to, late.year_to) == (2016, 2018)
    # 64 kW and 63 Nm (2014 and 16YM press packs); 66 kW and 64 Nm (2017).
    assert (early.peak_power_hp, early.peak_torque_nm) == (85.83, 63.0)
    assert (late.peak_power_hp, late.peak_torque_nm) == (88.51, 64.0)
    # Both carry the 2018 owner's manual gearing.
    assert sourced_gearing_for("Honda", "CB650F", 2014) == sourced_gearing_for(
        "Honda", "CB650F", 2017
    )
    assert sourced_gearing_for("Honda", "CB650F", 2017) is not None


def test_split_patch_runs_before_the_reseed():
    text = (ROOT / "Makefile").read_text(encoding="utf-8")
    chain = text.split("RESEED_CHAIN :=", 1)[1].split("\n\n", 1)[0].split()
    chain = [c for c in chain if c != "\\"]
    assert chain[0] == "patch_2026_12_15_market_splits"
    assert chain[1] == "reseed_configs_from_specs"
