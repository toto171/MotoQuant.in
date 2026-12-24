"""
test_clutch_basket_referral.py
==============================
Dec 2026 physics-core fix: the clutch basket turns at crank speed / primary
ratio, so its inertia counts as I_b / primary² at the crankshaft
(``BikeConfig.basket_inertia_at_crank``). Until then the sim added it at
crank speed, which overstated the first-gear equivalent mass most on small
bikes with tall primaries (MT-15: 75.6 kg of engine-side mass in first gear
instead of 61.2 kg). Clutches bolted to the crankshaft (BMW air/oil boxers,
the Moto Guzzi small block) keep I_b.

See reports/clutch_basket_inertia_2026_12.md.
"""

from __future__ import annotations

import copy

import pytest

import motoquant
from motoquant import native
from motoquant.defaults import gsxr1000_k5, hayabusa_gen1
from motoquant.scraper.importer import _clutch_on_crankshaft, spec_to_bike_config
from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES


def _spec(mfr, model, year):
    for s in ALL_KNOWN_BIKES:
        if (s.manufacturer, s.model_name, s.year_from) == (mfr, model, year):
            return s
    raise LookupError((mfr, model, year))


def test_basket_is_referred_through_the_primary():
    cfg = gsxr1000_k5()
    p = cfg.drivetrain.primary_ratio
    assert cfg.basket_inertia_at_crank() == cfg.clutch.basket_inertia_kgm2 / (p * p)
    # 0.010 kg·m² at basket speed behind the K5's 1.553 primary.
    assert cfg.basket_inertia_at_crank() == pytest.approx(0.004146, abs=1e-6)


def test_crankshaft_clutch_keeps_its_inertia():
    cfg = copy.deepcopy(gsxr1000_k5())
    cfg.clutch.basket_on_crankshaft = True
    assert cfg.basket_inertia_at_crank() == cfg.clutch.basket_inertia_kgm2


def test_locked_engine_term_uses_the_referred_basket():
    eng = motoquant.MotoQuantEngine(hayabusa_gen1())
    cfg = eng.cfg
    r_w = cfg.tires.rear_rolling_radius_m
    m = eng.m_total
    for g in range(len(cfg.drivetrain.gear_ratios)):
        i_total = cfg.drivetrain.overall_ratio(g)
        engine_term = eng.effective_mass(g) - eng._drivetrain.effective_mass_slipping(m)
        want = (cfg.engine.engine_inertia_kgm2 + cfg.basket_inertia_at_crank()) * (
            i_total / r_w
        ) ** 2
        assert engine_term == pytest.approx(want, rel=1e-12)
        # The old crank-speed basket would have been heavier by
        # I_b·(1 - 1/p²)·(i/r)².
        old = (cfg.engine.engine_inertia_kgm2 + cfg.clutch.basket_inertia_kgm2) * (
            i_total / r_w
        ) ** 2
        assert engine_term < old


def test_native_resolve_hands_rust_the_referred_basket():
    eng = motoquant.MotoQuantEngine(gsxr1000_k5())
    resolved = native.resolve_engine(eng)
    assert (
        resolved["clutch"]["basket_inertia_kgm2"] == eng.cfg.basket_inertia_at_crank()
    )
    assert (
        resolved["clutch"]["engine_inertia_kgm2"] == eng.cfg.engine.engine_inertia_kgm2
    )


def test_mt15_first_gear_equivalent_mass():
    """The case the fix was found on: a 155 cc single behind a 3.042 primary."""
    cfg = spec_to_bike_config(_spec("Yamaha", "MT-15 V2", 2021))
    p = cfg.drivetrain.primary_ratio
    assert p == pytest.approx(3.042, abs=1e-3)
    r_w = cfg.tires.rear_rolling_radius_m
    k = (cfg.drivetrain.overall_ratio(0) / r_w) ** 2
    new = (cfg.engine.engine_inertia_kgm2 + cfg.basket_inertia_at_crank()) * k
    old = (cfg.engine.engine_inertia_kgm2 + cfg.clutch.basket_inertia_kgm2) * k
    # The basket's own share falls from about a fifth of the engine side to
    # about 3 %; about 14 kg less equivalent mass in first gear.
    assert old - new > 10.0
    assert cfg.basket_inertia_at_crank() / cfg.clutch.basket_inertia_kgm2 == (
        pytest.approx(1.0 / (p * p))
    )


CRANK_CLUTCH = {
    ("BMW", "R nineT", 2014),
    ("BMW", "R 12 nineT", 2024),
    ("BMW", "R 18", 2020),
    ("Moto Guzzi", "V85 TT", 2019),
    ("Moto Guzzi", "V85 TT", 2021),
    ("Moto Guzzi", "V85 TT", 2024),
}


def test_crankshaft_clutches_in_the_catalog():
    """Single-disc dry clutches on the crank: BMW air/oil boxers and the Guzzi
    small block. The liquid-cooled boxers and the V100 run wet clutches behind
    a geared primary and keep the referral."""
    found = {
        (s.manufacturer, s.model_name, s.year_from)
        for s in ALL_KNOWN_BIKES
        if _clutch_on_crankshaft(s)
    }
    assert found == CRANK_CLUTCH
    for key in CRANK_CLUTCH:
        assert spec_to_bike_config(_spec(*key)).clutch.basket_on_crankshaft
    for key in (
        ("BMW", "R 1250 GS", 2019),
        ("BMW", "R1200GS", 2013),
        ("BMW", "R 1300 GS", 2024),
        ("Moto Guzzi", "V100 Mandello S", 2022),
    ):
        assert not spec_to_bike_config(_spec(*key)).clutch.basket_on_crankshaft
