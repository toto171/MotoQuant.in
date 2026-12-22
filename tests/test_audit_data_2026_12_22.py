"""Data-path findings of the 22 December 2026 codebase audit
(``reports/codebase_audit_2026_12_22.md``, section 2).

D7: a spec that states its power peak but not its torque-peak rpm (an
imported or estimated bike) took the GSX-R 1000 K5's 8,500 rpm, above the
red line of a small single, and still validated without a word. The torque
peak is now placed at the catalog's median share of the power-peak rpm, and
the validator says which rpm figures it had to assume.
"""

from __future__ import annotations

import dataclasses
import statistics

import pytest

from motoquant.engine_select import make_engine
from motoquant.scraper import importer
from motoquant.scraper.importer import spec_to_bike_config
from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES
from motoquant.scraper.validator import validate_spec


def _spec(prefix: str):
    return next(s for s in ALL_KNOWN_BIKES if s.model_name.startswith(prefix))


def test_every_catalog_spec_states_both_rpm_figures():
    # the fallbacks below are for imported bikes: no catalog time rests on them
    missing = [
        (s.manufacturer, s.model_name)
        for s in ALL_KNOWN_BIKES
        if not (s.peak_power_rpm and s.peak_torque_rpm)
    ]
    assert missing == []


@pytest.mark.parametrize("stroke, name", [(4, "4T"), (2, "2T")])
def test_the_share_is_the_catalogs_median(stroke, name):
    ratios = [
        s.peak_torque_rpm / s.peak_power_rpm
        for s in ALL_KNOWN_BIKES
        if (s.stroke_type == 2) == (stroke == 2)
    ]
    assert len(ratios) >= 15
    share = getattr(importer, f"TORQUE_PEAK_RPM_SHARE_{name}")
    assert share == pytest.approx(statistics.median(ratios), abs=0.02)


@pytest.mark.parametrize("prefix", ["Classic 350", "MT-07", "GSX-R 600"])
def test_a_missing_torque_rpm_is_estimated_from_the_power_peak(prefix):
    full = _spec(prefix)
    partial = dataclasses.replace(full, peak_torque_rpm=None)
    engine = spec_to_bike_config(partial).engine
    assert engine.peak_torque_rpm == round(
        full.peak_power_rpm * importer.TORQUE_PEAK_RPM_SHARE_4T
    )
    assert engine.peak_torque_rpm < full.peak_power_rpm
    # the run stays close to the fully specified bike's (it was 4.9 s off on
    # the Classic 350 with the reference bike's 8,500 rpm)
    et_full = make_engine(spec_to_bike_config(full)).run().time_quarter
    et_partial = make_engine(spec_to_bike_config(partial)).run().time_quarter
    assert abs(et_partial - et_full) < 0.35, (prefix, et_full, et_partial)


def test_a_two_stroke_uses_its_own_share():
    full = next(s for s in ALL_KNOWN_BIKES if s.stroke_type == 2)
    partial = dataclasses.replace(full, peak_torque_rpm=None)
    assert spec_to_bike_config(partial).engine.peak_torque_rpm == round(
        full.peak_power_rpm * importer.TORQUE_PEAK_RPM_SHARE_2T
    )


def test_a_stated_torque_rpm_is_kept():
    full = _spec("Classic 350")
    assert spec_to_bike_config(full).engine.peak_torque_rpm == full.peak_torque_rpm


def test_the_validator_says_which_rpm_it_assumed():
    full = _spec("Classic 350")
    clean = validate_spec(dataclasses.replace(full))
    assert "peak_torque_rpm" not in clean.defaulted_fields
    assert not any("rpm is missing" in w for w in clean.warnings)

    no_torque_rpm = validate_spec(dataclasses.replace(full, peak_torque_rpm=None))
    assert no_torque_rpm.is_valid
    assert "peak_torque_rpm" in no_torque_rpm.defaulted_fields
    assert any("peak_torque_rpm is missing" in w for w in no_torque_rpm.warnings)

    no_rpm = validate_spec(
        dataclasses.replace(full, peak_torque_rpm=None, peak_power_rpm=None)
    )
    assert "peak_power_rpm" in no_rpm.defaulted_fields
    assert any("peak_power_rpm is missing" in w for w in no_rpm.warnings)
