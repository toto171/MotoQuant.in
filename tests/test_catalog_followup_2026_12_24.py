"""Catalog leads settled on 24 December 2026
(reports/rated_power_2026_12.md section 17)."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

from motoquant.scraper.importer import tire_rolling_radius_m
from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

SPEC = {(s.manufacturer, s.model_name, s.year_from): s for s in ALL_KNOWN_BIKES}
CLASSIC = SPEC[("Royal Enfield", "Classic 350", 2021)]
TRIMS = ("Classic 350 Halcyon", "Goan Classic 350")


@pytest.mark.parametrize("model", TRIMS)
def test_classic_350_trims_carry_its_engine_and_drag(model):
    trim = SPEC[("Royal Enfield", model, 2024)]
    for field in (
        "bore_mm",
        "stroke_mm",
        "compression_ratio",
        "peak_power_hp",
        "peak_power_rpm",
        "peak_torque_nm",
        "peak_torque_rpm",
        "cd",
        "frontal_area_m2",
    ):
        assert getattr(trim, field) == getattr(CLASSIC, field), field


@pytest.mark.parametrize("model", TRIMS)
def test_classic_350_trims_score_the_measured_test(model):
    from sweep_lib import SAME_PLATFORM_FALLBACKS

    assert SAME_PLATFORM_FALLBACKS[("royal enfield", model.lower())] == frozenset(
        {("classic 350", 2022)}
    )


def test_pulsar_ns_200_is_the_2012_bike_relaunched():
    old = SPEC[("Bajaj", "Pulsar NS200", 2012)]
    new = SPEC[("Bajaj", "Pulsar NS 200", 2017)]
    for field in ("bore_mm", "stroke_mm", "cd", "frontal_area_m2", "fuel_system"):
        assert getattr(new, field) == getattr(old, field), field
    rs = SPEC[("Bajaj", "Pulsar RS 200", 2015)]
    assert (rs.bore_mm, rs.stroke_mm) == (72.0, 49.0)


def test_rc30_has_hondas_tyres():
    rc30 = SPEC[("Honda", "RC30 (VFR750R)", 1988)]
    assert (rc30.front_tire_size, rc30.rear_tire_size) == ("120/70-17", "170/60R18")
    assert tire_rolling_radius_m(rc30.rear_tire_size) == pytest.approx(0.3306, abs=1e-4)


def test_v85_strada_test_is_a_platform_row():
    from check_benchmark_market import PLATFORM_SIBLINGS
    from validation_sweep import BENCHMARKS

    rows = [b for b in BENCHMARKS if b[:3] == ("Moto Guzzi", "V85 TT", 2024)]
    assert [r[3] for r in rows] == [12.8]
    assert "platform" in rows[0][5]
    assert PLATFORM_SIBLINGS[("Moto Guzzi", "V85 TT", 2024)]["et"] == 12.8
