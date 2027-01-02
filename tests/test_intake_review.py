"""Automated intake review (motoquant/scraper/intake_review.py).

The 2026-12 data audit found 25 bikes whose manufacturer kerb weight had
been entered as ``dry_mass_kg``, and a database patch that kept writing a
stale mass back. These tests pin the reviewer that now catches both without
a human reading a triage report:

* mass labels from a source are normalised and a kerb figure filed as dry is
  moved to ``wet_mass_kg`` (so the simulator carries exactly kerb + rider);
* a dry mass from a kerb-only manufacturer is flagged, and fixed for mined
  data, for the audit's own defects re-entered as mined specs;
* readings of one bike from several sources are reconciled by rule;
* power-to-weight, dry/kerb pairs and gearing are checked;
* the import path holds back rejects and records flags, end to end through
  ``import --spec-json`` and a real database;
* the curated catalog matches the checked-in baseline, and the shipped
  database carries the mass its curated spec derives (no patch drift).
"""

from __future__ import annotations

import copy
import importlib.util
import json
import logging
import os
import subprocess
import sys
from pathlib import Path

import pytest

from motoquant.database.bridge import db_row_to_config
from motoquant.database.connection import MotoQuantDB
from motoquant.scraper import intake_review as IR
from motoquant.scraper.importer import import_batch, import_spec, spec_to_bike_config
from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES
from motoquant.scraper.spec import BikeSpec

ROOT = Path(__file__).resolve().parent.parent


def _spec(manufacturer: str, model: str, year_from: int) -> BikeSpec:
    for s in ALL_KNOWN_BIKES:
        if (s.manufacturer, s.model_name, s.year_from) == (
            manufacturer,
            model,
            year_from,
        ):
            return s
    raise LookupError((manufacturer, model, year_from))


def _mined(spec: BikeSpec, source: str = "bikez", **changes) -> BikeSpec:
    out = copy.deepcopy(spec)
    out.source_name = source
    out.raw_data = None
    for k, v in changes.items():
        setattr(out, k, v)
    return out


@pytest.fixture
def mdb():
    d = MotoQuantDB(":memory:")
    d.initialize()
    yield d
    d.close()


@pytest.fixture(autouse=True)
def _quiet():
    logging.disable(logging.CRITICAL)
    yield
    logging.disable(logging.NOTSET)


# ── Label normalisation ────────────────────────────────────────────────


@pytest.mark.parametrize(
    "label,kind",
    [
        ("Dry weight", IR.DRY),
        ("Weight (dry)", IR.DRY),
        ("Kerb Weight", IR.WET),
        ("Curb mass (full tank)", IR.WET),
        ("Wet weight", IR.WET),
        ("Wet weight (including full oil and fuel tank)", IR.WET),
        ("Ready to ride weight (90% fuel)", IR.WET),
        ("Road-ready, fully fuelled", IR.WET),
        ("Weight in running order", IR.WET),
        ("Weight without fuel", IR.NO_FUEL),
        ("Dry weight (without fuel)", IR.NO_FUEL),
        ("Weight", None),
        ("Unladen weight", None),
        ("", None),
        (None, None),
    ],
)
def test_mass_labels_normalise(label, kind):
    assert IR.normalize_mass_label(label) == kind


def test_kerb_label_in_dry_field_is_moved_and_simulated_as_kerb():
    base = _spec("Yamaha", "YZF-R6", 2017)  # Yamaha 190 kg wet
    mined = _mined(
        base,
        dry_mass_kg=190.0,
        wet_mass_kg=None,
        raw_data={"dry_mass_label": "Wet weight"},
    )
    review = IR.review_spec(mined)
    assert "mass-label-kerb-in-dry" in review.codes
    fixed = IR.apply_review_fixes(mined, review)
    assert fixed.dry_mass_kg is None and fixed.wet_mass_kg == 190.0
    chassis = spec_to_bike_config(fixed).chassis
    assert chassis.dry_mass_kg + chassis.fluid_mass_kg == pytest.approx(190.0)
    assert "mass-label-kerb-in-dry" not in IR.review_spec(fixed).codes


def test_without_fuel_label_adds_the_fuel():
    base = _spec("Yamaha", "YZF-R6", 2017)
    mined = _mined(
        base,
        dry_mass_kg=180.0,
        wet_mass_kg=None,
        fuel_capacity_l=17.0,
        raw_data={"dry_mass_label": "Weight without fuel"},
    )
    fixed = IR.apply_review_fixes(mined, IR.review_spec(mined))
    assert fixed.wet_mass_kg == pytest.approx(180.0 + 17.0 * 0.74, abs=0.05)


def test_conflicting_label_and_wet_figure_is_rejected():
    base = _spec("Yamaha", "YZF-R6", 2017)
    mined = _mined(
        base,
        dry_mass_kg=170.0,
        wet_mass_kg=190.0,
        raw_data={"dry_mass_label": "Kerb weight"},
    )
    assert IR.review_spec(mined).rejected


# ── Kerb-only manufacturers: the 2026-12 audit's own defects ─────────────

# (manufacturer, model, year_from, the old "dry" figure, published kerb)
# from reports/data_audit_2026_12_01.md: 19 of its 25 mass fixes. The other
# six are not claimed: the 2024 ZX-6R's 140 kg was an unsourced number below
# even the dry weight, and the R3's 167 kg sits where a dry R3 would (the
# peer test cannot tell). The Vulcan S (226 kg), MT-03 (168 kg) and Z400
# (167 kg) joined the R3 with kerb-weight batch 4: their peers' figures are
# now sourced (Royal Enfield 650 cruisers at 240-243 kg; 350-450 cc Royal
# Enfield, Yezdi and Hero roadsters at 178-191 kg), and each figure plus its
# fluids lands within the peers' spread, so read as dry it fits as well as
# read as kerb. Moving the line far enough to catch them (KERB_PRIOR_SHARE
# 1.1) would also flag the 2017 Bonneville Bobber's 228 kg, a dry figure
# from Triumph's press kit (reports/kerb_weights_2026_12.md, batch 4). The
# XSR900 (193 kg) left the list with the published kerb-weight pass of
# 8 Dec 2026: 130 more peers now carry kerb weights (heavier than their old
# dry-plus-fluids figures), and 193 kg read as dry lands inside their spread.
AUDIT_KERB_AS_DRY = [
    ("Kawasaki", "Z 650", 2017, 187.0, 187.0),
    ("Kawasaki", "Ninja 1000 (Z1000SX)", 2011, 229.0, 228.0),
    ("Suzuki", "V-Strom 650 (DL650)", 2012, 214.0, 220.0),
    ("Suzuki", "Hayabusa 25th Anniversary", 2024, 221.0, 264.0),
    ("Suzuki", "SV650X", 2018, 199.0, 198.0),
    ("Honda", "CBR 600RR (2013-2020)", 2013, 186.0, 186.0),
    ("Suzuki", "Hayabusa", 2021, 264.0, 264.0),
    ("Yamaha", "YZF-R1", 2015, 199.0, 199.0),
    ("Yamaha", "YZF-R6", 2017, 190.0, 190.0),
    ("Yamaha", "YZF-R15 V4", 2021, 142.0, 141.0),
    ("Yamaha", "MT-15 V2", 2021, 142.0, 141.0),
    ("Honda", "CBR 250R", 2011, 160.0, 162.0),
    ("Yamaha", "YZF-R7", 2022, 188.0, 188.0),
    ("Suzuki", "SV650", 2016, 197.0, 197.0),
    ("Suzuki", "Katana", 2019, 215.0, 215.0),
    ("Honda", "CB1100", 2013, 237.0, 245.0),
    ("Yamaha", "FJR1300", 2013, 289.0, 289.0),
    ("Kawasaki", "Versys 650", 2015, 216.0, 216.0),
    ("Suzuki", "V-Strom 1050", 2020, 247.0, 247.0),
]


@pytest.mark.parametrize("mfr,model,year,old_dry,kerb", AUDIT_KERB_AS_DRY)
def test_audit_kerb_as_dry_entries_are_caught_and_fixed(
    mfr, model, year, old_dry, kerb
):
    base = _spec(mfr, model, year)
    mined = _mined(base, dry_mass_kg=old_dry, wet_mass_kg=None)
    review = IR.review_spec(mined)
    assert "dry-mass-from-kerb-only-oem" in review.codes
    fixed = IR.apply_review_fixes(mined, review)
    assert fixed.dry_mass_kg is None
    # Moved to the kerb field (the 25th Anniversary's 221 kg had no source,
    # so only the move is checked there).
    assert fixed.wet_mass_kg == old_dry
    if abs(old_dry - kerb) <= 10.0:
        assert abs(fixed.wet_mass_kg - kerb) <= 8.0
    assert not IR.review_spec(fixed).findings or (
        "dry-mass-from-kerb-only-oem" not in IR.review_spec(fixed).codes
    )


def test_curated_kerb_only_flag_is_not_auto_fixed():
    """A curated primary-source entry is flagged, never rewritten."""
    base = _spec("Suzuki", "SV650", 2016)
    curated = copy.deepcopy(base)
    curated.dry_mass_kg, curated.wet_mass_kg = 197.0, None
    review = IR.review_spec(curated)
    finding = next(
        f for f in review.findings if f.code == "dry-mass-from-kerb-only-oem"
    )
    assert finding.fix is None


def test_primary_dry_label_attests_a_dry_figure():
    base = _spec("Suzuki", "SV650", 2016)
    curated = copy.deepcopy(base)
    curated.dry_mass_kg, curated.wet_mass_kg = 197.0, None
    curated.raw_data = {"dry_mass_label": "Dry weight (Suzuki press kit)"}
    assert "dry-mass-from-kerb-only-oem" not in IR.review_spec(curated).codes
    # An aggregator's "Dry weight" is no attestation.
    mined = _mined(curated, raw_data={"dry_mass_label": "Dry weight"})
    assert "dry-mass-from-kerb-only-oem" in IR.review_spec(mined).codes


def test_a_genuine_dry_figure_from_a_kerb_only_oem_is_left_alone():
    # 2009 GSX-R1000 as the catalog held it until it took a measured kerb
    # weight (2026-12): 166 kg reads as dry (166 + fluids ~ 183 kg against
    # ~200 kg kerb peers); reading it as kerb would be far too light.
    spec = copy.deepcopy(_spec("Suzuki", "GSX-R 1000", 2009))
    spec.dry_mass_kg, spec.wet_mass_kg = 166.0, None
    assert "dry-mass-from-kerb-only-oem" not in IR.review_spec(spec).codes


# ── Pair, power-to-weight and gearing checks ────────────────────────────


def _africa_twin_dry_equals_kerb():
    """The Africa Twin as it stood before the 2026-12 kerb-weight fix: Honda's
    226 kg wet figure entered in both mass fields."""
    spec = copy.deepcopy(_spec("Honda", "CRF1100L Africa Twin", 2020))
    spec.dry_mass_kg = spec.wet_mass_kg = 226.0
    return spec


def test_dry_equal_to_kerb_is_kept_as_kerb():
    spec = _africa_twin_dry_equals_kerb()
    review = IR.review_spec(spec)
    assert "dry-equals-kerb" in review.codes
    fixed = IR.apply_review_fixes(spec, review)
    assert fixed.dry_mass_kg is None and fixed.wet_mass_kg == 226.0


def test_impossible_power_to_weight_is_rejected_by_the_importer(mdb):
    # A 95 kg "kerb" 600 with 160 hp: every field is inside the validator's
    # bounds, but 1.68 hp/kg is beyond any road motorcycle.
    typo = _mined(
        _spec("Yamaha", "YZF-R6", 2017),
        dry_mass_kg=None,
        wet_mass_kg=95.0,
        peak_power_hp=160.0,
    )
    review = IR.review_spec(typo)
    assert "power-to-weight-impossible" in review.codes
    assert review.rejected
    assert import_spec(mdb, typo) is None
    assert mdb.bikes.count_models() == 0


def test_bad_sprockets_and_gear_count_are_flagged():
    base = _spec("Yamaha", "YZF-R6", 2017)
    bad = _mined(base, front_sprocket=36, rear_sprocket=30, gears=5)
    codes = IR.review_spec(bad).codes
    assert "final-drive-out-of-range" in codes
    assert "gear-count-mismatch" in codes


def test_cassette_from_another_bike_trips_the_road_speed_check():
    base = _spec("Yamaha", "YZF-R15 V4", 2021)
    # A litre bike's primary on a 155 cc single.
    bad = _mined(base, primary_ratio=1.0, front_sprocket=17, rear_sprocket=36)
    codes = IR.review_spec(bad).codes
    assert {"top-gear-mismatch", "primary-out-of-range"} & set(codes)


# --- figures copied from another engine (2026-12 engine-platform pass) ---
#
# The 2021 Bonneville T100 and the Benda LFC 700 have no sourced gearing (the
# 750 H2 and the 1997 CBR1100XX served here until their maker documents were
# found in January 2027); the MT-07 2018 has (Yamaha's documents). Each
# review gets an explicit peer pool so the test sees only the bikes it names.

_COPY_CODES = {
    "gear-set-of-another-engine",
    "gear-set-shared-across-engines",
    "primary-of-another-engine",
    "power-figures-of-another-engine",
}


def _copy_codes(spec, peers):
    return set(IR.review_spec(spec, peers=peers).codes) & _COPY_CODES


def test_catalog_test_bikes_start_without_copy_findings():
    t100 = _spec("Triumph", "Bonneville T100", 2021)
    lfc = _spec("Benda", "LFC 700 (2022-2026)", 2022)
    mt07 = _spec("Yamaha", "MT-07", 2018)
    for spec in (t100, lfc):
        assert _copy_codes(spec, [t100, lfc, mt07]) == set()


def test_documented_gear_set_of_another_engine_is_flagged():
    mt07 = _spec("Yamaha", "MT-07", 2018)
    doc = [2.846, 2.125, 1.631, 1.3, 1.09, 0.964]  # Yamaha's MT-07 gearbox
    copied = _mined(_spec("Triumph", "Bonneville T100", 2021), gear_ratios=doc)
    assert "gear-set-of-another-engine" in _copy_codes(copied, [copied, mt07])


def test_gear_set_shared_by_two_undocumented_engines_is_flagged_on_both():
    t100 = _spec("Triumph", "Bonneville T100", 2021)
    lfc = _mined(
        _spec("Benda", "LFC 700 (2022-2026)", 2022),
        gear_ratios=list(t100.gear_ratios),
    )
    for spec in (t100, lfc):
        assert "gear-set-shared-across-engines" in _copy_codes(spec, [t100, lfc])


def test_one_gearbox_in_several_models_of_one_engine_is_not_flagged():
    mt07 = _spec("Yamaha", "MT-07", 2018)
    sibling = _mined(
        mt07,
        manufacturer="Testmoto",
        model_name="Twin 700",
        gear_ratios=[2.846, 2.125, 1.631, 1.3, 1.09, 0.964],
        primary_ratio=1.925,
    )
    assert _copy_codes(sibling, [sibling, mt07]) == set()
    # The same bike on another bore and stroke is another engine.
    other = _mined(sibling, bore_mm=72.0, stroke_mm=60.0)
    assert {"gear-set-of-another-engine", "primary-of-another-engine"} <= (
        _copy_codes(other, [other, mt07])
    )


def test_primary_of_another_engine_is_flagged_but_a_round_one_is_not():
    mt07 = _spec("Yamaha", "MT-07", 2018)
    t100 = _spec("Triumph", "Bonneville T100", 2021)
    copied = _mined(t100, primary_ratio=1.925)  # Yamaha's MT-07 primary
    assert "primary-of-another-engine" in _copy_codes(copied, [copied, mt07])
    lfc = _mined(
        _spec("Benda", "LFC 700 (2022-2026)", 2022),
        primary_ratio=2.0,
    )
    round_one = _mined(t100, primary_ratio=2.0)
    assert "primary-of-another-engine" not in _copy_codes(round_one, [round_one, lfc])


def test_power_figures_of_another_engine_are_flagged():
    cbr = _spec("Honda", "CBR1100XX Super Blackbird (1997-1998)", 1997)
    figures = {
        "peak_power_hp": cbr.peak_power_hp,
        "peak_power_rpm": cbr.peak_power_rpm,
        "peak_torque_nm": cbr.peak_torque_nm,
        "peak_torque_rpm": cbr.peak_torque_rpm,
    }
    copied = _mined(_spec("Kawasaki", "750 H2 Mach IV", 1972), **figures)
    assert "power-figures-of-another-engine" in _copy_codes(copied, [copied, cbr])
    # Same figures on the same bore, stroke and layout: one engine, no finding.
    same = _mined(
        copied,
        bore_mm=cbr.bore_mm,
        stroke_mm=cbr.stroke_mm,
        cylinders=cbr.cylinders,
        stroke_type=cbr.stroke_type,
    )
    assert "power-figures-of-another-engine" not in _copy_codes(same, [same, cbr])


def test_review_never_mutates_the_spec():
    spec = _mined(
        _spec("Yamaha", "YZF-R6", 2017),
        dry_mass_kg=190.0,
        wet_mass_kg=None,
        peak_power_hp=88.0,  # kW typo the validator would convert in place
        raw_data={"dry_mass_label": "Wet weight"},
    )
    snapshot = copy.deepcopy(spec.__dict__)
    IR.review_spec(spec)
    assert spec.__dict__ == snapshot


# ── Cross-source agreement ──────────────────────────────────────────────


def test_agreeing_sources_confirm_the_bike():
    base = _spec("Yamaha", "YZF-R6", 2017)
    a = _mined(base, source="bikez")
    b = _mined(base, source="bikeswiki", peak_power_hp=base.peak_power_hp * 1.02)
    merged, review = IR.reconcile_sources([a, b])
    assert review.findings == []
    assert merged.source_name == "scraped_confirmed"
    assert merged.peak_power_hp == a.peak_power_hp  # the more trusted source


def test_kilowatt_figure_is_converted_not_outvoted():
    base = _spec("Yamaha", "YZF-R6", 2017)
    a = _mined(base, source="bikez", peak_power_hp=118.0)
    b = _mined(base, source="bikeswiki", peak_power_hp=88.0)  # kW
    merged, review = IR.reconcile_sources([a, b])
    assert "source-unit-converted" in review.codes
    assert merged.peak_power_hp == pytest.approx(118.0, rel=0.01)


def test_a_primary_source_wins_a_disagreement():
    base = _spec("Yamaha", "YZF-R6", 2017)
    oem = _mined(base, source="manufacturer", peak_power_hp=118.0)
    agg = _mined(base, source="bikez", peak_power_hp=130.0)
    merged, review = IR.reconcile_sources([agg, oem])
    assert merged.peak_power_hp == 118.0
    assert "sources-disagree" in review.codes and not review.rejected


def test_unresolvable_critical_disagreement_holds_the_bike_back():
    base = _spec("Yamaha", "YZF-R6", 2017)
    a = _mined(base, source="bikez", peak_power_hp=118.0)
    b = _mined(base, source="bikeswiki", peak_power_hp=100.0)
    result = IR.review_intake([a, b])
    assert result.accepted == []
    assert result.reviews[0].rejected
    assert "sources-disagree-unresolved" in result.reviews[0].codes


def test_non_critical_disagreement_drops_the_field():
    base = _spec("Yamaha", "YZF-R6", 2017)
    a = _mined(base, source="bikez", wheelbase_mm=1375.0)
    b = _mined(base, source="bikeswiki", wheelbase_mm=1450.0)
    merged, review = IR.reconcile_sources([a, b])
    assert merged.wheelbase_mm is None
    assert "sources-disagree-dropped" in review.codes


def test_masses_are_compared_on_a_kerb_basis():
    # A dry figure and a kerb figure for the same bike agree once fluids
    # are added; the kerb figure is kept as kerb.
    base = _spec("Yamaha", "YZF-R6", 2017)
    dry_src = _mined(
        base,
        source="bikez",
        dry_mass_kg=175.0,
        wet_mass_kg=None,
        raw_data={"dry_mass_label": "Dry weight"},
    )
    kerb_src = _mined(base, source="manufacturer", dry_mass_kg=None, wet_mass_kg=190.0)
    merged, review = IR.reconcile_sources([dry_src, kerb_src])
    assert merged.wet_mass_kg == pytest.approx(190.0)
    assert merged.dry_mass_kg is None
    assert not review.rejected


def test_same_number_under_two_labels_is_flagged():
    # The VMAX case: 310 kg called wet by one site and dry by another.
    base = _spec("Yamaha", "VMAX 1700", 2009)
    a = _mined(
        base,
        source="manufacturer",
        dry_mass_kg=None,
        wet_mass_kg=310.0,
        raw_data={"wet_mass_label": "Wet weight"},
    )
    b = _mined(
        base,
        source="bikez",
        dry_mass_kg=310.0,
        wet_mass_kg=None,
        raw_data={"dry_mass_label": "Dry weight"},
    )
    merged, review = IR.reconcile_sources([b, a])
    assert "mass-label-disagree" in review.codes
    assert merged.wet_mass_kg == 310.0 and merged.dry_mass_kg is None


def test_identity_key_ignores_spelling():
    a = BikeSpec(manufacturer="Yamaha", model_name="YZF-R6", year_from=2017)
    b = BikeSpec(manufacturer="yamaha ", model_name="YZF R6", year_from=2017)
    assert IR.identity_key(a) == IR.identity_key(b)


# ── Import path, end to end ─────────────────────────────────────────────


def test_import_records_flags_and_lowers_confidence(mdb):
    spec = _africa_twin_dry_equals_kerb()
    review = IR.review_spec(spec)
    assert review.flags and not review.rejected
    _model_id, config_id = import_spec(mdb, copy.deepcopy(spec))
    rows = mdb.conn.execute(
        "SELECT notes FROM data_provenance WHERE entity_id = ? "
        "AND source_type = 'intake_review'",
        (config_id,),
    ).fetchall()
    assert any("dry-equals-kerb" in r["notes"] for r in rows)


def test_import_batch_counts_held_back_specs(mdb):
    good = copy.deepcopy(_spec("Yamaha", "YZF-R6", 2017))
    bad = copy.deepcopy(good)
    bad.model_name = "YZF-R6 typo"
    bad.wet_mass_kg, bad.peak_power_hp = 95.0, 160.0
    summary = import_batch(mdb, [good, bad])
    assert summary["imported"] == 1
    assert summary["held_back_review"] == 1


def test_spec_json_cli_reconciles_fixes_and_holds_back(tmp_path):
    base = _spec("Yamaha", "YZF-R6", 2017)
    keep = {
        k: getattr(base, k)
        for k in (
            "manufacturer",
            "model_name",
            "year_from",
            "year_to",
            "category",
            "displacement_cc",
            "bore_mm",
            "stroke_mm",
            "peak_power_hp",
            "peak_power_rpm",
            "peak_torque_nm",
            "peak_torque_rpm",
            "cylinders",
            "gears",
            "gear_ratios",
            "wheelbase_mm",
            "front_tire_size",
            "rear_tire_size",
        )
    }
    # Source 1: the kerb figure filed as dry with its label; source 2 agrees.
    src1 = {
        **keep,
        "source_name": "bikez",
        "dry_mass_kg": 190.0,
        "raw_data": {"dry_mass_label": "Wet weight"},
    }
    src2 = {**keep, "source_name": "bikeswiki", "wet_mass_kg": 190.0}
    # A second bike whose two sources disagree on power: held back.
    other = {
        **keep,
        "model_name": "YZF-R6 Race",
        "year_from": 2019,
        "wet_mass_kg": 190.0,
    }
    src3 = {**other, "source_name": "bikez", "peak_power_hp": 118.0}
    src4 = {**other, "source_name": "bikeswiki", "peak_power_hp": 96.0}
    f1, f2 = tmp_path / "a.json", tmp_path / "b.json"
    f1.write_text(json.dumps([src1, src3]))
    f2.write_text(json.dumps([src2, src4]))
    db_path = tmp_path / "intake.db"
    report = tmp_path / "review.md"
    env = {**os.environ, "PYTHONPATH": str(ROOT)}
    run = [sys.executable, "-m", "motoquant.run", "--db", str(db_path)]
    subprocess.run(
        [*run, "db", "init"], check=True, cwd=ROOT, env=env, capture_output=True
    )
    out = subprocess.run(
        [
            *run,
            "import",
            "--spec-json",
            str(f1),
            str(f2),
            "--review-report",
            str(report),
        ],
        check=True,
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
    ).stdout
    assert "1 accepted" in out and "1 held back" in out
    assert "sources-disagree-unresolved" in report.read_text()
    db = MotoQuantDB(str(db_path))
    db.connect()
    try:
        rows = db.conn.execute(
            "SELECT bm.model_name, bm.wet_mass_kg, bc.* FROM bike_configs bc "
            "JOIN bike_models bm ON bc.bike_model_id = bm.id"
        ).fetchall()
        assert len(rows) == 1 and rows[0]["model_name"].startswith("YZF-R6 (")
        chassis = db_row_to_config(rows[0]).chassis
        assert chassis.dry_mass_kg + chassis.fluid_mass_kg == pytest.approx(190.0)
        assert rows[0]["source"] == "scraped_confirmed"
    finally:
        db.close()


# ── The curated catalog and the shipped database ────────────────────────


def _gate():
    path = ROOT / "scripts" / "check_intake_review.py"
    spec = importlib.util.spec_from_file_location("check_intake_review", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_no_curated_bike_is_rejected():
    rejects = [
        (key, f.code)
        for key, review in IR.review_catalog(list(ALL_KNOWN_BIKES)).items()
        for f in review.findings
        if f.severity == IR.REJECT
    ]
    assert rejects == []


def test_catalog_matches_the_intake_review_baseline(capsys):
    assert _gate().main([]) == 0, (
        capsys.readouterr().out
        + "\nFix the data, or if the finding is a known false positive run "
        "`python scripts/check_intake_review.py --write-baseline` and say why."
    )


def test_shipped_database_carries_the_mass_its_spec_derives():
    """No data patch may write a mass the curated spec does not give.

    patch_2026_11_10_epoch kept writing kerb - 25 kg into three bikes'
    headline columns after the specs had been corrected; this compares
    every catalog bike's stored physics mass and headline masses with
    what the importer derives from its curated spec today.
    """
    from tests._helpers import live_db_copy

    sys.path.insert(0, str(ROOT / "scripts"))
    from reseed_configs_from_specs import match_spec_to_row, strip_year

    db = live_db_copy(ROOT / "motoquant.db")
    if db is None:
        pytest.skip("motoquant.db not available")
    try:
        specs: dict = {}
        for s in ALL_KNOWN_BIKES:
            key = (s.manufacturer.strip().lower(), strip_year(s.model_name).lower())
            specs.setdefault(key, []).append(s)
        rows = db.conn.execute(
            "SELECT bc.*, bm.dry_mass_kg AS h_dry, bm.wet_mass_kg AS h_wet, "
            "m.name AS manufacturer, bm.model_name, bm.year_from, bm.year_to "
            "FROM bike_configs bc JOIN bike_models bm ON bc.bike_model_id = bm.id "
            "JOIN manufacturers m ON bm.manufacturer_id = m.id "
            "WHERE bc.is_current = 1 AND bc.config_name = 'stock'"
        ).fetchall()
        drift, matched = [], 0
        for row in rows:
            row = dict(row)
            spec = match_spec_to_row(row, specs)
            if spec is None:
                continue
            matched += 1
            want = spec_to_bike_config(spec).chassis
            got = json.loads(row["chassis_params"])
            name = f"{row['manufacturer']} {row['model_name']}"
            if abs(got["dry_mass_kg"] - want.dry_mass_kg) > 1e-6:
                drift.append((name, "blob dry", got["dry_mass_kg"], want.dry_mass_kg))
            if abs(got["fluid_mass_kg"] - want.fluid_mass_kg) > 1e-6:
                drift.append(
                    (name, "blob fluid", got["fluid_mass_kg"], want.fluid_mass_kg)
                )
            if row["h_dry"] is not None and abs(row["h_dry"] - want.dry_mass_kg) > 0.05:
                drift.append((name, "headline dry", row["h_dry"], want.dry_mass_kg))
            if spec.wet_mass_kg and row["h_wet"] not in (None, spec.wet_mass_kg):
                drift.append((name, "headline wet", row["h_wet"], spec.wet_mass_kg))
        assert matched >= len(ALL_KNOWN_BIKES) - 5
        assert drift == []
    finally:
        path = str(db.path)
        db.close()
        os.unlink(path)


# ── Regressions from the independent review of this module ──────────────


def test_without_fuel_figure_is_not_rejected_on_the_second_pass():
    base = _spec("Yamaha", "YZF-R6", 2017)
    for field_name in ("dry_mass_kg", "wet_mass_kg"):
        mined = _mined(base, dry_mass_kg=None, wet_mass_kg=None, fuel_capacity_l=17.0)
        setattr(mined, field_name, 180.0)
        mined.raw_data = {
            field_name.replace("_kg", "_label"): "Weight without fuel",
        }
        result = IR.review_intake([mined])
        assert result.rejected == [], result.reviews[0].as_dict()
        (fixed,) = result.accepted
        assert fixed.wet_mass_kg == pytest.approx(180.0 + 17.0 * 0.74, abs=0.05)
        assert fixed.dry_mass_kg is None


def test_one_primary_source_outweighs_two_aggregators():
    base = _spec("Yamaha", "YZF-R6", 2017)
    oem = _mined(base, source="manufacturer", peak_power_hp=118.0)
    a = _mined(base, source="bikez", peak_power_hp=100.3)
    b = _mined(base, source="bikeswiki", peak_power_hp=100.3)
    merged, review = IR.reconcile_sources([a, b, oem])
    assert merged.peak_power_hp == 118.0
    assert merged.field_confidence.get("peak_power_hp", 0) < 0.97


def test_a_duplicate_reading_is_not_a_confirmation():
    base = _mined(_spec("Yamaha", "YZF-R6", 2017), source="bikez")
    merged, review = IR.reconcile_sources([base, copy.deepcopy(base)])
    assert merged.source_name == "bikez"
    assert review.findings == []


def test_numeric_exact_fields_compare_as_numbers():
    base = _spec("Yamaha", "YZF-R6", 2017)
    a = _mined(base, source="bikez", gears=6)
    b = _mined(base, source="bikeswiki", gears=6.0)
    merged, review = IR.reconcile_sources([a, b])
    assert merged.gears == 6
    assert "sources-disagree-dropped" not in review.codes


def test_fixes_run_to_a_fixpoint():
    # A Yamaha figure labelled "Dry weight" but filed as wet: moved to dry,
    # then (kerb-only manufacturer, aggregator label) moved back to kerb.
    base = _spec("Yamaha", "YZF-R6", 2017)
    mined = _mined(
        base,
        dry_mass_kg=None,
        wet_mass_kg=190.0,
        raw_data={"wet_mass_label": "Dry weight"},
    )
    fixed, review = IR.review_and_fix(mined)
    assert not any("not applied" in f.message for f in review.findings)
    assert fixed.wet_mass_kg == 190.0 and fixed.dry_mass_kg is None


def test_a_confirmed_kerb_reading_is_kept_as_kerb():
    base = _spec("Yamaha", "YZF-R6", 2017)
    dry_src = _mined(
        base,
        source="bikez",
        dry_mass_kg=176.6,
        wet_mass_kg=None,
        raw_data={"dry_mass_label": "Dry weight"},
    )
    kerb_src = _mined(base, source="bikeswiki", dry_mass_kg=None, wet_mass_kg=190.0)
    result = IR.review_intake([dry_src, kerb_src])
    (fixed,) = result.accepted
    assert fixed.wet_mass_kg == 190.0 and fixed.dry_mass_kg is None


@pytest.mark.parametrize(
    "label,kind",
    [
        ("Unfuelled weight", IR.NO_FUEL),
        ("Weight, tank empty", IR.NO_FUEL),
        ("Weight (fuel tank full)", IR.WET),
        ("Weight with all fluids", IR.WET),
    ],
)
def test_more_labels_normalise(label, kind):
    assert IR.normalize_mass_label(label) == kind


def test_reconciliation_findings_reach_provenance(mdb):
    base = _spec("Yamaha", "YZF-R6", 2017)
    oem = _mined(base, source="manufacturer", peak_power_hp=118.0)
    agg = _mined(base, source="bikez", peak_power_hp=130.0)
    result = IR.review_intake([oem, agg])
    summary = import_batch(mdb, result.accepted, reviews=result.accepted_reviews)
    assert summary["imported"] == 1
    notes = [
        r["notes"]
        for r in mdb.conn.execute(
            "SELECT notes FROM data_provenance WHERE source_type = 'intake_review'"
        )
    ]
    assert any(n.startswith("sources-disagree") for n in notes)
