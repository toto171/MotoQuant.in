"""2026-12-01 data audit (reports/data_audit_2026_12_01.md).

* kerb (wet) weights that had been stored as dry mass now sit in
  ``wet_mass_kg``, and the simulated bike carries exactly kerb + rider;
* the Hayabusa Gen3 and 25th Anniversary share one engine and chassis;
* the nine 2025-2026 models are in the catalog, and the two held back are not;
* the shipped knobs of the retuned clusters are the tuner's choice recorded
  in reports/tune_2026_12_01.json, except litre_sport_195p, whose gate-escape
  pick was not shipped;
* the published accuracy report is the newest acc_final and shows the
  improvement the write-up claims.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from motoquant import category_profiles as cp
from motoquant.acc_reports import newest_acc_report
from motoquant.scraper.importer import spec_to_bike_config
from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES
from motoquant.scraper.known_bikes_2026_dec import DEC2026_EXPANSION_BIKES

ROOT = Path(__file__).resolve().parent.parent
TUNE = ROOT / "reports" / "tune_2026_12_01.json"
ACC = ROOT / "reports" / "acc_final_2026_12_01.json"
KNOBS = (
    "over_clutch_factor",
    "max_engine_decel_rads2",
    "launch_floor_factor",
    "mu_peak_override",
    "mu_peak_scale",
    "parasitic_mult",
    "launch_rpm_factor",
    "cd_floor",
    "wheelie_margin",
)


def _spec(manufacturer: str, model: str, year_from: int):
    for s in ALL_KNOWN_BIKES:
        if (s.manufacturer, s.model_name, s.year_from) == (
            manufacturer,
            model,
            year_from,
        ):
            return s
    raise LookupError((manufacturer, model, year_from))


@pytest.mark.parametrize(
    "manufacturer,model,year_from,kerb_kg",
    [
        ("Suzuki", "Hayabusa", 2021, 264.0),
        ("Yamaha", "YZF-R1", 2015, 199.0),
        ("Yamaha", "YZF-R6", 2017, 190.0),
        ("Yamaha", "YZF-R15 V4", 2021, 141.0),
        ("Kawasaki", "ZX-6R", 2024, 196.0),
        ("Honda", "CB1100", 2013, 245.0),
        ("Yamaha", "FJR1300", 2013, 289.0),
    ],
)
def test_kerb_weights_are_wet_and_simulated_as_kerb(
    manufacturer, model, year_from, kerb_kg
):
    spec = _spec(manufacturer, model, year_from)
    assert spec.dry_mass_kg is None
    assert spec.wet_mass_kg == pytest.approx(kerb_kg)
    chassis = spec_to_bike_config(spec).chassis
    assert chassis.dry_mass_kg + chassis.fluid_mass_kg == pytest.approx(kerb_kg)


def test_hayabusa_gen3_and_25th_anniversary_share_engine_and_chassis():
    gen3 = _spec("Suzuki", "Hayabusa", 2021)
    anniv = _spec("Suzuki", "Hayabusa 25th Anniversary", 2024)
    for field in (
        "displacement_cc",
        "bore_mm",
        "stroke_mm",
        "peak_power_hp",
        "peak_power_rpm",
        "peak_torque_nm",
        "gear_ratios",
        "primary_ratio",
        "wet_mass_kg",
        "wheelbase_mm",
        "front_tire_size",
        "rear_tire_size",
    ):
        assert getattr(anniv, field) == getattr(gen3, field), field
    # 140 kW, not the 190 PS figure
    assert gen3.peak_power_hp == pytest.approx(187.7)


def test_new_models_are_in_the_catalog():
    assert len(DEC2026_EXPANSION_BIKES) == 9
    names = {(s.manufacturer, s.model_name) for s in ALL_KNOWN_BIKES}
    for spec in DEC2026_EXPANSION_BIKES:
        assert (spec.manufacturer, spec.model_name) in names
        assert spec.wet_mass_kg and spec.peak_power_hp and spec.gear_ratios
    # held back until gearing is published (module docstring)
    models = {s.model_name for s in ALL_KNOWN_BIKES}
    assert not any(m.startswith("Thruxton 400") for m in models)
    assert not any(m.startswith("Apache RTX 300") for m in models)


def test_new_models_simulate_to_plausible_times():
    from motoquant.engine_select import make_engine

    for spec in DEC2026_EXPANSION_BIKES:
        r = make_engine(spec_to_bike_config(spec)).run(
            use_adaptive_dt=False, max_time=26.0
        )
        assert r.finished_quarter, spec.model_name
        assert 9.0 < float(r.time_quarter) < 19.0, spec.model_name


def test_retuned_knobs_are_the_tuners_choice():
    """The audit's retune still decides every knob it chose, except the two
    launch fits the 2026-12 physics core retired (wheelie_margin, now the
    neutral multiplier on one universal launch control, and
    launch_rpm_factor; reports/physics_core_2026_12.md). The grip scales it
    chose ship unchanged."""
    tune = json.loads(TUNE.read_text())
    not_shipped = set(tune["not_shipped"])
    assert not_shipped == {cp.CATEGORY_LITRE_SPORT_195P}
    retired = {"wheelie_margin": 1.0, "launch_rpm_factor": None}
    for tag, rec in tune["clusters"].items():
        prof = cp.get_profile(tag)
        shipped = {k: getattr(prof, k) for k in KNOBS}
        if tag in not_shipped:
            assert prof.wheelie_margin == 1.0 and prof.mu_peak_scale == 1.0
            continue
        assert shipped == {**rec["theta"], **retired}, tag


def test_published_accuracy_is_the_newest_and_improved():
    # Later sweeps (sourced gearing, December 2026) publish newer reports;
    # this audit's own report must still be among them and improved.
    newest = newest_acc_report(ROOT / "reports")
    assert ACC.exists() and newest.name >= ACC.name
    new = json.loads(ACC.read_text())
    old = json.loads((ROOT / "reports" / "acc_final_2026_11_10.json").read_text())
    assert new["overall"]["n"] == old["overall"]["n"] == 263
    assert new["overall"]["w_mean_abs"] < old["overall"]["w_mean_abs"]
    for tag, rec in new["clusters"].items():
        if tag in old["clusters"]:
            # no class got worse
            assert rec["w_mean_abs"] <= old["clusters"][tag]["w_mean_abs"] + 1e-9, tag
