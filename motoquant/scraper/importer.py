"""
MotoQuant — Spec Importer
=========================
Converts validated BikeSpec → BikeConfig and upserts into MotoQuantDB.

Mapping strategy:
  - Known fields map directly to BikeConfig sub-dataclasses
  - Unknown fields fall back to category-appropriate defaults
  - Per-field confidence from BikeSpec flows through to data_provenance table
  - Compression ratio → engine.compression_ratio
  - Tire sizes → TireParams (front/rear size strings only, not Pacejka)
  - Gear ratios → DrivetrainParams (direct list assignment)
  - Power/torque: if dyno_curve not available, synthetic curve is generated
    from peak_power_hp + peak_torque_nm using defaults._synthetic_torque_curve
"""

import logging

from ..defaults import gsxr1000_k5  # used to get default sub-configs
from ..models import (
    DRIVE_BELT,
    DRIVE_CHAIN,
    DRIVE_SHAFT,
    AeroParams,
    BikeConfig,
    ChassisParams,
    DrivetrainParams,
    EngineParams,
    TireParams,
)
from .gear_ratios import lookup_gear_ratios
from .intake_review import IntakeReview, review_spec
from .sourced_gearing import sourced_gearing_for
from .sourced_rev_limits import sourced_rev_limit_for
from .spec import BikeSpec, ValidationResult
from .validator import score_spec, validate_spec

logger = logging.getLogger(__name__)


# ────────────────────────────────────────────────────────
# Category-based aerodynamic defaults
# ────────────────────────────────────────────────────────

CATEGORY_AERO = {
    "sport": {"cd": 0.65, "frontal_area_m2": 0.45, "wheelie_tendency": 1.2},
    "naked": {"cd": 0.80, "frontal_area_m2": 0.54, "wheelie_tendency": 0.8},
    "cruiser": {"cd": 0.90, "frontal_area_m2": 0.62, "wheelie_tendency": 0.4},
    "adventure": {"cd": 0.85, "frontal_area_m2": 0.58, "wheelie_tendency": 0.6},
    "touring": {"cd": 0.78, "frontal_area_m2": 0.65, "wheelie_tendency": 0.3},
    "scooter": {"cd": 0.70, "frontal_area_m2": 0.42, "wheelie_tendency": 0.2},
}

# Category-based inertia FALLBACK for engine rotating mass (crankshaft +
# primary drive + clutch basket). Retained only for specs with missing
# cylinder_count or displacement_cc — first choice is the
# displacement-scaled formula below (`_engine_inertia_from_spec`).
#
# These values are sized for K5-class litre I4s and were the ONLY available
# inertia estimate prior to the April 24, 2026 physics fix; applying 0.040
# uniformly to a 155 cc single overstated rotational mass by ~6× and was
# the root cause of the documented small-cc ET bias (+4.73 s avg on the
# 150-300 cc cluster). Historical: validation_sweep 2026-04-22.
CATEGORY_ENGINE_INERTIA = {
    "sport": 0.040,
    "naked": 0.042,
    "cruiser": 0.060,
    "adventure": 0.045,
    "touring": 0.055,
}


def _engine_inertia_from_spec(spec: "BikeSpec") -> float:
    """Displacement-scaled engine rotational inertia, category-modulated.

    Physics derivation
    ------------------
    Crankshaft rotational inertia on a reciprocating IC engine is driven by:
      • Per-cylinder rotating mass (throws, rods, bearings): scales with
        ``bore × stroke`` per cyl, ≈ linear in displacement-per-cyl.
      • Flywheel + primary + clutch basket: sized to the engine's peak
        torque envelope, ≈ linear in total displacement.
      • Engine-character bias: sport bikes use light flywheels so they
        can rev quickly (low rotational inertia is sought after, even at
        the cost of throttle-response smoothness); cruisers and muscle
        bikes deliberately specify HEAVY flywheels for low-rev character
        and smoothness, sometimes 30-50 % more crank-assembly inertia
        than a sport bike of the same displacement.

    Two-term linear decomposition + category factor:

        I = (a · N_cyl + b · V_disp) · k_category

    Fit constants
    -------------
    a = 0.002, b = 0.024, calibrated against published Hayabusa 1340cc I4
    crank-assembly inertia of 0.040 kg·m² (sport factor 1.0):
        Hayabusa 1340cc 4cyl, sport: (0.008 + 0.024·1.340) · 1.0 = 0.040 ✓
        K5 1000cc 4cyl, sport:        (0.008 + 0.024)         · 1.0 = 0.032

    Note K5 catalog value drops from the historical 0.040 → 0.032; the
    `defaults.gsxr1000_k5()` reference function still hardcodes 0.040 for
    the K5 reference benchmark, so K5 ref ET stays at 10.033 s. The
    catalog K5 entry (importer-built) gets the slightly lower value,
    closer to actual measured K5 crankshaft inertia per Suzuki service
    documentation.

    Pre-Apr-24-PM the displacement coefficient was 0.030 (calibrated
    against a stale 0.040 K5 baseline); the resulting formula
    over-counted inertia for ≥1300cc bikes by 15-30 %, slowing the
    catalog Hayabusa 2021, ZX-14R, ZZR1400, and Z H2 sims by 0.2-0.6 s
    relative to their Cycle World / MCN benchmarks.

    Category multiplier k_category
    -------------------------------
    Sport, naked, adventure: 1.00 (baseline)
    Cruiser:                 1.35 (heavy flywheel for low-rev character —
                                   VMAX 1700 V4, Triumph Rocket 3 I3,
                                   Harley Big Twin / M-8)
    Touring:                 1.10 (slightly heavier flywheel for cruise
                                   smoothness)
    Scooter:                 0.70 (CVT primary takes the role of flywheel)

    For two-strokes (piston-port or powervalve) the 0.60× multiplier is
    preserved — no valvetrain, no cams, and typically a lighter flywheel
    because these engines rev quickly and brake-light inertia is desirable.

    Clipped to [0.005, 0.090] kg·m² so a malformed spec can't push the
    coefficient to an absurd value (e.g. 0 cc listing → 0 inertia →
    infinite theoretical acceleration). Upper bound widened from 0.080
    to 0.090 to accommodate 2.5 L cruisers (Rocket 3) with the cruiser
    multiplier.
    """
    cyl = int(spec.cylinders) if spec.cylinders else 1
    disp_cc = float(spec.displacement_cc) if spec.displacement_cc else 0.0
    base = 0.002 * cyl + 0.024 * (disp_cc / 1000.0)

    # Category multiplier — captures engine-character flywheel weighting.
    # Defaults to sport factor (1.0) when category is missing or unknown.
    cat = (spec.category or "sport").lower()
    k_cat = {
        "sport": 1.00,
        "naked": 1.00,
        "adventure": 1.00,
        "touring": 1.10,
        "cruiser": 1.35,
        "scooter": 0.70,
    }.get(cat, 1.00)

    inertia = base * k_cat
    return max(0.005, min(0.090, inertia))


# Category-based CoG height estimate (mm)
CATEGORY_COG_HEIGHT = {
    "sport": 540,
    "naked": 560,
    "cruiser": 620,
    "adventure": 580,
    "touring": 600,
}


def _fluid_mass_from_spec(spec: "BikeSpec") -> float:
    """Displacement-scaled fluid payload (fuel + oil + coolant) in kg.

    Apr-24-PM kaizen: pre-fix ``_build_chassis_from_spec`` hardcoded
    ``fluid_mass_kg = 17.0`` (K5 reference) for every spec'd bike. For
    small-cc commuters whose real fuel+oil+coolant payload is 8-10 kg,
    that added 7-9 kg of phantom chassis mass, visible as a ~0.5 s ET
    penalty on 19 s small-cc sims. Reference K5/R1/Hayabusa are hand-
    built in ``defaults.py`` and NOT affected by this function.

    Formula: ``clip(8.0 + 0.009 x disp_cc, 7.0, 22.0)`` -- calibrated so
    1000 cc -> 17.0 kg (matches K5) and 155 cc -> 9.4 kg (matches real
    R15 V3 fuel + oil + coolant payload).
    """
    disp_cc = float(spec.displacement_cc) if spec.displacement_cc else 1000.0
    fluid = 8.0 + 0.009 * disp_cc
    return max(7.0, min(22.0, fluid))


def _basket_inertia_from_spec(spec: "BikeSpec") -> float:
    """Displacement-scaled clutch-basket rotational inertia (kg.m^2).

    Apr-24-PM kaizen: pre-fix ``spec_to_bike_config`` inherited K5's
    ``basket_inertia_kgm2 = 0.010`` for every bike via
    ``base_config.clutch``. The basket inertia is reflected to the
    wheel by ``(i_total / r_w)^2``. For R15 V3 in gear 1 that factor
    is 2478, so the 0.010->0.0015 over-estimate becomes ~21 kg of
    phantom rotational mass on the wheel -- ~9 % of effective mass in
    gear 1, a real ~0.5 s ET penalty. Reference K5/R1/Hayabusa hand-
    built configs in ``defaults.py`` keep their own basket_inertia
    values and are unaffected.

    Formula: ``clip(0.00001 x disp_cc, 0.0010, 0.020)``. Calibrated so
    1000 cc -> 0.010 kg.m^2 (matches K5 hand-built).
    """
    disp_cc = float(spec.displacement_cc) if spec.displacement_cc else 1000.0
    inertia = 0.00001 * disp_cc
    return max(0.0010, min(0.020, inertia))


def _clutch_on_crankshaft(spec: "BikeSpec") -> bool:
    """True when the clutch is bolted to the crankshaft (Dec 2026).

    Every wet multi-plate motorcycle clutch sits on the gearbox input shaft
    behind the primary reduction, so its basket turns at crank speed /
    primary and counts as I_b / primary² at the crank
    (``BikeConfig.basket_inertia_at_crank``). Two families put a
    car-style single-disc dry clutch on the crankshaft instead, ahead of a
    separate gearbox whose input stage the catalog stores as the "primary":

    * BMW air/oil-cooled boxers (R nineT, R 12 nineT, R 18): BMW technical
      data "Hydraulically operated single-disc dry clutch"
      (bmw-motorrad.ee R nineT technical data; R 12 nineT technical data on
      bmw-motorrad.co.uk; R 18 press kit). The plate sits between the
      engine and the separate gearbox, which has to come off to reach it
      (forums.bmwmoa.org thread 44302; bmwmotorcycletech.info/clutch.htm).
      The liquid-cooled boxers moved to a wet clutch fed through a geared
      shaft below the crank (Cycle World, January 2013, "A cooler boxer":
      the balance shaft is the one "driven at crank speed"), so they keep
      the referral.
    * Moto Guzzi air-cooled small block (V85 TT): workshop manual (E4/E5
      engine) "Clutch-crankshaft screws M8 6 38-42 Nm" and "Insert the
      spacer plate on the crankshaft". The liquid-cooled V100 Mandello has
      a hydraulic multi-plate wet clutch behind a 31/48 primary (press
      kit), so it keeps the referral.
    """
    mfr = (spec.manufacturer or "").strip().lower()
    cooling = (spec.cooling or "").strip().lower()
    if (spec.cylinders or 0) != 2 or not cooling or "liquid" in cooling:
        return False
    if "air" not in cooling and "oil" not in cooling:
        return False
    if mfr == "bmw":
        return (spec.model_name or "").strip().upper().startswith("R")
    return mfr == "moto guzzi"


# ────────────────────────────────────────────────────────
# Cylinder-config inference for parts-compatibility fitment
# ────────────────────────────────────────────────────────
# Manufacturers whose 2-cylinder engines are V-twins (90° or 45°/60° V)
# rather than parallel twins. Used when a spec lists cylinders=2 without
# an explicit engine_config.
_V_TWIN_2CYL_MAKES = {
    "Ducati",
    "Harley-Davidson",
    "Harley Davidson",
    "Harley",
    "HD",
    "Indian Motorcycle",
    "Indian",  # DB stores as plain "Indian"
    "Moto Guzzi",
    "Buell",
    "Victory",
    "Hyosung",
}

# Specific 2-cylinder bikes whose manufacturer isn't exclusively V-twin but
# the named model is (e.g. Suzuki SV650, Honda's Shadow line, KTM's LC8 series).
_V_TWIN_MODEL_TOKENS = {
    "SV650",
    "SV1000",
    "Shadow",
    "VT750",
    "VT1100",
    "VT1300",
    "1190",
    "1290",
    "LC8",
    "RC8",
    "Ducati",  # Ducati as fallback
    "V7",
    "V9",
    "California",  # Moto Guzzi (also covered by make)
    "VTR",  # Honda VTR250/VTR1000F/VTR1000 SP1/SP2 are all 90-deg V-twins
    "RC51",  # US name for the VTR1000 SP1/SP2 RC51 homologation V-twin
    # July 6, 2026 (catalog-integrity audit): the 1390 Super Duke R EVO is
    # the LC8 V2 platform successor to the 1290 — without this token the
    # importer stamped it I2 (audit fix class F, bike 341).
    "1390",
    # December 16, 2026 (layout audit): V-twins the importer stamped I2.
    # Each layout is read in two documents in scripts/engine_layouts.json,
    # which scripts/check_engine_layouts.py holds the catalog to.
    "TL1000",  # Suzuki TL1000R: 90-degree V-twin
    "V-Strom 650",  # Suzuki DL650: the SV650's 90-degree V-twin
    "V-Strom 1050",  # Suzuki DL1050: 90-degree V-twin
    "RSV Mille",  # Aprilia: Rotax 60-degree V-twin
    "Tuono 1000",  # Aprilia Tuono 1000 R: the RSV's 60-degree V-twin
    "MT-01",  # Yamaha: 48-degree V-twin
    "Tesi 1D",  # Bimota: Ducati 851 90-degree V-twin
    "1250TR-G",  # CFMoto: 75-degree V-twin
    "Chinchilla",  # Benda Chinchilla 500: V-twin
    # Two-stroke 250 V-twins, held until the parts rules that used "I2" for a
    # small bike named their bikes (mod audit section 47).
    "RGV250",  # Suzuki RGV250 Gamma: 90-degree V-twin
    "NSR250",  # Honda NSR250R: 90-degree V-twin
    "RS250",  # Aprilia RS250: the RGV250's Suzuki V-twin
}

# 4-cylinder V4 models (rest are assumed I4).
_V4_MODEL_TOKENS = {
    "Panigale V4",
    "Streetfighter V4",
    "Multistrada V4",
    "Diavel V4",
    "RSV4",
    "Tuono V4",
    "VFR1200",
    "VFR800",
    "RC213V",  # Honda RC213V-S — MotoGP-derived 90-deg V4
    "RC8",
    # July 6, 2026 (catalog-integrity audit): Yamaha's 1984-86 500cc GP
    # replicas are 50-deg V4 TWO-strokes — the importer stamped them I4,
    # which let the Zeeltronic YPVS controller's V4 gate mis-bind (audit
    # fix classes B/F, bikes 273/274).
    "RD500",
    "RZV500",
    # December 16, 2026 (layout audit, scripts/engine_layouts.json): V4s the
    # importer stamped I4.
    "V4SV",  # Norton V4SV: 72-degree V4
    "VMAX",  # Yamaha VMAX 1200 (70-degree) and VMAX 1700 (65-degree) V4s
    # Held until the parts rules that used "I4" for a sport bike named their
    # bikes (mod audit section 47, layout_proxies.py).
    "VFR750",  # Honda RC30 (VFR750R): 90-degree V4
    "RC30",
}

# 4-cylinder square fours (two crankshafts, cylinders in a square).
# December 16, 2026 (layout audit): Suzuki's RG500 Gamma is a square-four
# two-stroke, from the RG500 GP bike.
_SQUARE_4_MODEL_TOKENS = {
    "RG500",
}

# 2-cylinder flat twins: BMW's R models are its boxer twins, from the R 32
# to the R 1300 and R 12; its F twins are parallel twins (December 16, 2026
# layout audit, scripts/engine_layouts.json).
_BMW_BOXER_PREFIX = "R"

# 3-cylinder V3 models (rest are assumed I3). December 16, 2026 (layout
# audit): Honda's NS400R is a 90-degree V3 two-stroke.
_V3_MODEL_TOKENS = {
    "NS400R",
}


def _infer_cylinder_config(spec: "BikeSpec") -> str | None:
    """
    Infer the cylinder configuration (I1/I2/I3/I4/I6, V2/V3/V4, flat_2,
    flat_6, square_4) from a BikeSpec.

    Used to populate EngineParams.cylinder_config at import time so the
    parts-compatibility engine can filter fitment by engine family.
    Returns None if the cylinder count isn't known — callers should leave
    the field unset rather than guess.
    """
    cyls = spec.cylinders
    if cyls is None:
        return None

    make = (spec.manufacturer or "").strip()
    model = spec.model_name or ""

    if cyls == 1:
        return "I1"
    if cyls == 2:
        # V-twin vs flat twin vs parallel twin discrimination
        if make == "BMW" and model.startswith(_BMW_BOXER_PREFIX):
            return "flat_2"
        if make in _V_TWIN_2CYL_MAKES:
            return "V2"
        for tok in _V_TWIN_MODEL_TOKENS:
            if tok in model:
                return "V2"
        return "I2"
    if cyls == 3:
        for tok in _V3_MODEL_TOKENS:
            if tok in model:
                return "V3"
        return "I3"
    if cyls == 4:
        for tok in _SQUARE_4_MODEL_TOKENS:
            if tok in model:
                return "square_4"
        for tok in _V4_MODEL_TOKENS:
            if tok in model:
                return "V4"
        return "I4"
    if cyls == 6:
        # Honda Gold Wing / BMW K1600 are flat-6 / I6 respectively;
        # not critical for drag compatibility, best-guess I6.
        if make == "Honda" and "Gold Wing" in model:
            return "flat_6"
        return "I6"
    return None


# ────────────────────────────────────────────────────────
# Chain pitch inference (428 / 520 / 525 / 530 / None=belt/shaft)
# ────────────────────────────────────────────────────────

# Makes that predominantly ship belt on larger models (whole-fleet exclusion)
# July 6, 2026: "Indian" added — the June-13 manufacturer merge canonicalised
# "Indian Motorcycle" -> "Indian", after which this set matched NOTHING and
# every Indian model reseeded with a phantom chain pitch (audit fix class A).
_BELT_DRIVE_MAKES = {"Indian", "Indian Motorcycle", "Victory"}
# Harley-Davidson is belt drive EXCEPT for Bajaj-built single-cylinder X440 (chain)
# and Buell uses belt.
_HD_CHAIN_MODELS = {
    "X440",
    # Pan America 1250 — CHAIN final drive, 19/48 (Harley-Davidson 2022
    # RA1250 official spec sheet, h-dmediakit.com: "Final Drive: Chain,
    # 19/48 ratio"; Cycle World "Why does Harley-Davidson's ADV bike have
    # chain final drive"). Was belt-by-make until 2026-10.
    "Pan America",
}
# Indian Motorcycle is belt drive EXCEPT the chain-drive FTR family.
_INDIAN_CHAIN_MODELS = {"FTR"}

# BMW-specific: R-series boxer and K-series inline-4 are shaft drive;
# S1000/F-series parallel-twin/G-series are chain drive.
_BMW_SHAFT_MODELS = {
    "R 1250",
    "R1250",
    "R 1300",  # July 6, 2026: 2024+ boxer generation (audit fix class A)
    "R1300",
    "R 1200",
    "R1200",
    "R nineT",
    "R 12",  # 2024+ R 12 / R 12 nineT — shaft, not covered by "R nineT" token
    "R 18",  # 2020+ R 18 cruiser boxer — shaft (its spec carries the 0/0
    #   sentinel; the heuristic missed it and inferred a 530 chain)
    "K 1600",
    "K1600",
    "K 1300",
    "K1300",
}
# Moto Guzzi V-twins are shaft drive
# July 6, 2026: "V100" added (Mandello — shaft; audit fix class A)
_MG_SHAFT_MODELS = {"V7", "V9", "V85", "V100", "California", "Griso", "Stelvio"}

# Individual non-chain models from chain-drive makes (edge cases), mapped to
# their final-drive type. The importer stamps this onto
# DrivetrainParams.drive_type (2026-10 data epoch), so a wrong entry here is a
# physics error, not just a parts-fitment one — keep every entry cited.
_NON_CHAIN_MODEL_DRIVE: dict[str, str] = {
    "VMAX": DRIVE_SHAFT,  # Yamaha VMAX 1200 + 1700 — shaft (Yamaha 2009 VMAX
    #   launch spec "Final Drive: Shaft"; 1985 V-Max shaft per CW 1985)
    "Gold Wing": DRIVE_SHAFT,  # Honda Gold Wing — shaft drive
    "1125R": DRIVE_BELT,  # Buell 1125R — belt drive
    # July 6, 2026 (audit fix class A — these reseeded with phantom chain
    # pitches and matched sprocket/chain parts they can't physically take):
    "Rocket 3": DRIVE_SHAFT,  # Triumph Rocket 3 — shaft drive
    "FJR1300": DRIVE_SHAFT,  # Yamaha FJR1300 — shaft drive
    "Tiger 1200": DRIVE_SHAFT,  # Triumph Tiger 1200 — shaft drive
    # CVT belt scooters: no chain final drive. models.py has no CVT drive
    # type, so they map to DRIVE_BELT (rubber V-belt variator; the chain
    # slack dead-zone does not apply). A CVT efficiency model is a physics
    # item — DrivetrainParams.chain_efficiency still sets their eta.
    "Aerox": DRIVE_BELT,  # Yamaha Aerox 155 — CVT
    "NTorq": DRIVE_BELT,  # TVS NTorq 125 — CVT
    # 2026-10 epoch additions (each was a drive-type hole in the heuristic):
    "Super Tenere": DRIVE_SHAFT,  # Yamaha XT1200Z — shaft (secondary
    "XT1200Z": DRIVE_SHAFT,  #   reduction 2.987, Yamaha owner's manual p.100)
}
# Back-compat name (pre-epoch callers/tests): the set of non-chain tokens.
# NOTE: "CB1100" was REMOVED (2026-10): the Honda CB1100 is CHAIN drive —
# #530 O-ring chain, 18/39 (Ultimate Motorcycling 2013 CB1100 spec list;
# powersports.com listing) — not the shaft drive this list claimed.
_NON_CHAIN_MODELS = set(_NON_CHAIN_MODEL_DRIVE)

# Models with explicit 530 pitch (mostly 1300cc+ drag platforms, older litre sport)
_530_PITCH_MODELS = {"Hayabusa", "ZX-14R", "ZZR1400", "ZRX1200"}
# Models with explicit 428 pitch (SE Asia cubs / underbones / <150cc)
_428_PITCH_MODELS = {
    "RS150R",
    "Winner X",
    "Supra GTR",
    "Sonic 150R",
    "Y15ZR",
    "Exciter 150",
    "Exciter 155",
    "Xpulse 200",  # Hero Xpulse uses 428 stock
}

# ── Shaft/belt final-drive ratios (July 3, 2026 sentinel fix) ─────────────
# BikeSpec uses front_sprocket=0 / rear_sprocket=0 as the DOCUMENTED sentinel
# for shaft/belt final drives (the same convention
# scripts/refresh_gearing_from_lookup.py guards against). Until July 2026
# ``_build_drivetrain_from_spec``'s `or`-chains treated the 0 sentinel as
# "missing" and fabricated CHAIN gearing for all 20 shaft/belt specs (K5's
# 17/42 = 2.471 or a Tier-2 category sprocket default). On sentinel we now
# keep the sprockets at 0 — ``DrivetrainParams.final_ratio`` falls back to
# ``final_drive_ratio`` when either sprocket is 0 — and resolve the real
# ratio here, keyed by lower-cased model-name tokens (first match wins, so
# keep more specific tokens above shorter ones, e.g. "r 12 ninet" before
# "ninet").
#
# Sources (researched July 3, 2026): entries marked VERIFIED cite published
# tooth counts / spec sheets; entries marked ESTIMATED are category-typical
# values pending service-manual confirmation — flag for the next
# weighted-sweep validation pass after reseed.
_SHAFT_BELT_FINAL_DRIVE: list[tuple[str, float]] = [
    # BMW boxers / K-series (shaft, bevel drive)
    ("r 1300 gs", 2.91),  # ESTIMATED: BMW does not publish the R1300GS final
    #   drive — confirmed absent from the R1300GS manual/press kit (owner
    #   reverse-engineering only). Family value carried from R1250GS 2.91.
    ("r 1250 gs", 2.91),  # VERIFIED: 32/11 crown/pinion carried from the late
    #   R1200GS (BMW press 2010: 2.82→2.91; advrider/BMW MOA gearing tables).
    ("r1200gs", 2.91),  # VERIFIED: 2.91:1 (32/11) from MY2008 on (BMW press;
    #   ninetowners final-drive interchange table lists R1200GS 08-12 = 32/11).
    ("r 1200 gs", 2.91),  # alias spelling
    ("r 12 ninet", 2.91),  # ESTIMATED: 2024 R 12 nineT shares the 1170 air/oil
    #   boxer; BMW does not separately list its bevel, so the VERIFIED R nineT
    #   32/11 = 2.91 is carried across the platform.
    ("ninet", 2.91),  # VERIFIED: R nineT runs the 2.91 (32/11) final drive
    #   (ninetowners.com final-drive interchange table + BMW R nineT rider's
    #   manual, confirmed across multiple sources July 2026).
    ("k1300", 2.82),  # VERIFIED: K1300S bevel 31/11 = 2.818 ≈ 2.82
    #   (motoperf/k-bikes.com/BMW MOA final-drive tables — 11T pinion, 31T ring).
    ("k1600", 2.75),  # VERIFIED: K1600 (K48) bevel 33/12 = 2.75
    #   (k1600forum K48 final-drive spec; MY2022's "taller gearing" is the
    #   gearbox internals, not the bevel).
    ("r 18", 2.75),  # ESTIMATED fallback only. The catalog R 18 (2020) now
    #   takes BMW's own figure from sourced_gearing.py: the 04/2020 R 18 press
    #   kit prints "Rear wheel drive: universal shaft, transmission ratio
    #   3.091" (with primary 1.16), so the motorcycle.com 3.09 rejected here
    #   earlier was right. Kept for any R 18 variant without a sourced entry.
    # Yamaha shaft
    ("fjr1300", 2.698),  # VERIFIED: Gen II/III secondary reduction
    #   35/37 × 21/27 × 33/9 = 2.698 (Yamaha owner's manual / fjrowners.com).
    ("super tenere", 2.987),  # VERIFIED: XT1200Z secondary reduction ratio
    ("xt1200z", 2.987),  # 2.987 (21/25 × 32/9), Yamaha owner's manual p.100.
    # Triumph shaft
    ("tiger 1200", 2.7),  # ESTIMATED: Triumph does not publish the new (2022+)
    #   lightweight bevel-box ratio; shaft-ADV typical, taller street bias than
    #   the GS/Tenere (peers R1250GS 2.91, XT1200Z 2.99).
    ("rocket 3", 2.846),  # VERIFIED-ish: Triumph Rocket 3 published/derived
    #   final-output ratio ≈ 2.846-2.86 (R3Owners forum spec sheets; "same
    #   final drive as the 2005 Rocket III, 2.846:1"). Replaces the earlier
    #   fabricated 47/18=2.611 chain-equivalent; ET moves 10.58→10.64s (in
    #   class for the ~10.5-11s Rocket 3 R quarter).
    # Belt cruisers / sport
    ("v-rod", 2.571),  # VERIFIED: 72T rear / 28T front pulleys, 1⅜" belt
    ("vrsc", 2.571),  # (Zodiac & MSI stock pulley charts, 2002-06 VRSCA/B).
    ("1125r", 2.593),  # VERIFIED: Buell 1125R 70T rear / 27T front pulleys
    #   (Buell forums / OEM 145T belt listings).
    ("chief", 2.2),  # VERIFIED: Indian publishes final drive 2.2:1 belt for
    #   the 2022+ Chief family (indianmotorcycle.com spec sheet).
    ("pursuit", 2.379),  # VERIFIED (2026-10): Indian Pursuit (Challenger
    #   platform, PowerPlus 108) belt final drive 2.379:1
    #   (indianmotorcycle.in 2024 Pursuit Dark Horse spec; motorcycle.com 2.38).
    # Moto Guzzi shaft
    ("v85", 3.29),  # ESTIMATED (effective): V85 TT service manual gives bevel
    #   8/33 = 4.125 and primary 18/23 = 1.277 (real total secondary 5.27).
    #   The importer fabricates a 1.6 category primary for this spec, so the
    #   EFFECTIVE bevel the sim must carry is 5.27/1.6 = 3.29 to keep the
    #   overall reduction physically correct (raw 4.125 would over-gear 25%).
    #   ET unchanged 12.88s (V85 is not gearing-limited in this window).
    ("v100 mandello", 2.75),  # ESTIMATED: 2023+ compact-block sport-tourer;
    #   Guzzi does not publish the V100 bevel/primary and it differs from the
    #   small-block, so a sport-tourer-typical value (FJR1300-adjacent) is kept.
    # CVT scooters (synthetic stepped-gear model; value kept at the prior
    # effective Tier-2 ratio 43/16 so behaviour is unchanged for these two)
    ("aerox", 2.6875),  # ESTIMATED: CVT — synthetic gear model.
    ("ntorq", 2.6875),  # ESTIMATED: CVT — synthetic gear model.
    # Data-artifact entries (chain bikes carrying the 0/0 sentinel in specs)
    ("tesi", 2.6),  # ESTIMATED: Bimota Tesi 1D is chain drive (Ducati 851
    #   platform, 15/39 = 2.6); spec carries the 0/0 sentinel as shipped.
]

# Category-typical fallback for future shaft/belt specs that miss the table.
_SHAFT_BELT_DEFAULT_BY_CATEGORY: dict[str, float] = {
    "cruiser": 2.4,  # belt cruisers run tall (Indian 2.2, H-D ~2.4-2.8)
    "touring": 2.75,
    "adventure": 2.9,  # shaft ADV cluster (R1250GS 2.91, XT1200Z 2.99)
    "scooter": 2.6875,
}
_SHAFT_BELT_DEFAULT = 2.75  # generic shaft (ESTIMATED)


def _shaft_belt_final_drive(spec: "BikeSpec") -> float:
    """Resolve the effective final-drive ratio for a shaft/belt spec
    (front/rear sprocket sentinel 0). Token match first, then a
    category-typical estimate."""
    name = (spec.model_name or "").lower()
    for token, ratio in _SHAFT_BELT_FINAL_DRIVE:
        if token in name:
            return ratio
    return _SHAFT_BELT_DEFAULT_BY_CATEGORY.get(
        (spec.category or "").lower(), _SHAFT_BELT_DEFAULT
    )


# Standard chain pitch codes the curated specs carry. 420/428 are the 1/2"
# (12.7 mm) pitch small-cc chains, 520/525/530/532 the 5/8" (15.875 mm) ones —
# the codes differ in roller width, not pitch.
_CHAIN_PITCH_CODES = {"420", "428", "520", "525", "530", "532"}
_DRIVE_WORDS = {"chain": DRIVE_CHAIN, "belt": DRIVE_BELT, "shaft": DRIVE_SHAFT}


def _spec_declared_drive_type(spec: "BikeSpec") -> str | None:
    """Final-drive type stated by the curated spec, or None when it is silent.

    ``spec.final_drive`` ("chain"/"belt"/"shaft") wins; otherwise the
    ``spec.chain_pitch`` field, which the catalog uses both for pitch codes
    ("520" ⇒ chain) and for the drive word ("belt"/"shaft").
    """
    fd = (spec.final_drive or "").strip().lower()
    if fd in _DRIVE_WORDS:
        return _DRIVE_WORDS[fd]
    if fd == "cvt":
        return DRIVE_BELT
    cp = (spec.chain_pitch or "").strip().lower()
    if cp in _DRIVE_WORDS:
        return _DRIVE_WORDS[cp]
    if cp in _CHAIN_PITCH_CODES:
        return DRIVE_CHAIN
    return None


def _heuristic_drive_type(spec: "BikeSpec") -> str:
    """Manufacturer/model heuristic for the final-drive type (used only when
    the spec does not declare one). Belt: Harley-Davidson / Buell / Indian /
    Victory (minus their chain exceptions); shaft: BMW boxer + K-series, Moto
    Guzzi V-twins; per-model exceptions in ``_NON_CHAIN_MODEL_DRIVE``; chain
    otherwise."""
    make = (spec.manufacturer or "").strip()
    model = spec.model_name or ""
    if make in _BELT_DRIVE_MAKES:
        if not any(tok in model for tok in _INDIAN_CHAIN_MODELS):
            return DRIVE_BELT
    if make == "Harley-Davidson":
        if not any(tok in model for tok in _HD_CHAIN_MODELS):
            return DRIVE_BELT
    if make == "Buell":
        return DRIVE_BELT
    if make == "BMW":
        for tok in _BMW_SHAFT_MODELS:
            if tok in model:
                return DRIVE_SHAFT
    if make == "Moto Guzzi":
        for tok in _MG_SHAFT_MODELS:
            if tok in model:
                return DRIVE_SHAFT
    for tok, drive in _NON_CHAIN_MODEL_DRIVE.items():
        if tok in model:
            return drive
    return DRIVE_CHAIN


def _infer_drive_type(spec: "BikeSpec") -> str:
    """Final-drive type for a spec: the curated declaration
    (:func:`_spec_declared_drive_type`) when present, else the
    manufacturer/model heuristic.

    2026-10 data epoch: before this the importer never set
    ``DrivetrainParams.drive_type``, so every belt/shaft/CVT bike simulated
    with chain efficiency and the chain-slack launch dead-zone, and the spec's
    ``final_drive`` / ``chain_pitch`` declarations were discarded.
    """
    return _spec_declared_drive_type(spec) or _heuristic_drive_type(spec)


def _infer_chain_pitch(spec: "BikeSpec") -> str | None:
    """
    Standard chain pitch code (420 / 428 / 520 / 525 / 530 / 532) for a
    BikeSpec, or None for belt/shaft/CVT drive and unknown displacement.

    Precedence (2026-10 data epoch):
      1. A non-chain final drive (declared or heuristic) → None.
      2. A pitch code the curated spec declares (``spec.chain_pitch``) is
         used verbatim — the curated value beats the displacement heuristic.
      3. Heuristic (coarse but accurate for drag-relevant catalogs):
         • Explicit model hits (Hayabusa/ZX-14R → "530"; SE Asia 150s → "428")
         • ≤165cc → "428" (most Indian/SE Asia small-cc)
         • 166–499cc → "520"
         • 500–999cc → "520" (modern sport) / "525" (older litre)
         • 1000–1299cc → "525"
         • ≥1300cc → "530"

    Chain pitch feeds the parts-compatibility engine (sprocket/chain fitment
    rules); it has no physics consumer.
    """
    if _infer_drive_type(spec) != DRIVE_CHAIN:
        return None
    declared = (spec.chain_pitch or "").strip()
    if declared in _CHAIN_PITCH_CODES:
        return declared

    model = spec.model_name or ""
    cc = spec.displacement_cc

    # Explicit model overrides
    for tok in _530_PITCH_MODELS:
        if tok in model:
            return "530"
    for tok in _428_PITCH_MODELS:
        if tok in model:
            return "428"

    if cc is None:
        return None

    # Displacement-based rules
    if cc <= 165:
        return "428"
    if cc < 500:
        return "520"
    if cc < 1000:
        # Most modern 600–1000cc sport bikes use 520; older litre 525
        if spec.year_from is not None and spec.year_from < 2005 and cc >= 900:
            return "525"
        return "520"
    if cc < 1300:
        return "525"
    return "530"


# ────────────────────────────────────────────────────────
# Synthetic torque curve builder
# ────────────────────────────────────────────────────────


# Library (measured chassis-dyno) curve plausibility gate — 2026-10 data
# epoch. An at-wheel curve's peak power divided by a clean chain driveline's
# efficiency (primary 0.99 × gear mesh 0.985 × chain 0.97 = 0.946, the sim's
# own DrivetrainParams default) is the crank power it implies. When that
# exceeds the spec's rated crank power by more than this factor the curve
# belongs to a different engine/tune or is a crank figure mislabelled as
# at-wheel, and is rejected in favour of the synthetic path. At 2026-10 it
# rejects: Ninja ZX-10R 2004 (Gen1 table 189 whp vs 175 hp claim → 1.14),
# GSX-R 1000 2003 (K5 table via the ±3-year fallback → 1.10; the lookup has
# no such fallback since 2026-12-22, so that bike finds no curve at all),
# GSX-S1000 2021 (158 whp vs 152 hp → 1.10).
#
# 2026-12: the limit is 1 / 0.946 = 1.057, which says one thing: a wheel
# curve may not peak above the bike's rated crank power. The 2026-10 value
# was 1.10, and it meant the same while every wheel curve was also scaled by
# the reference-day factor (1.10 x 0.946 x 0.961 = 1.00 of rated power at
# the wheel). Since a wheel curve now delivers its own power
# (submodels/environmental.py, reference_day_factor), 1.10 would let a
# "wheel" curve put 4 % more than the rated crank power on the road. Three
# more curves fail: BMW S1000R 2021 (168.5 whp vs 165 hp), Ducati 1199
# Panigale 2012 (199.1 vs 195) and KTM 1290 Super Duke R 2022 (187.3 vs
# 180). They are crank figures labelled as wheel curves, and those bikes
# take the synthetic path.
_CLEAN_CHAIN_ETA = 0.99 * 0.985 * 0.97
_LIBRARY_CURVE_MAX_IMPLIED_RATIO = 1.0 / _CLEAN_CHAIN_ETA


def _library_curve_plausible(curve, spec: "BikeSpec") -> bool:
    """True if a library dyno curve is consistent with the spec's rated power
    (see ``_LIBRARY_CURVE_MAX_IMPLIED_RATIO``)."""
    if not spec.peak_power_hp:
        return True
    import numpy as np

    rpm = np.asarray(curve.rpm, dtype=float)
    tq = np.asarray(curve.torque_nm, dtype=float)
    peak_hp = float((tq * rpm * 2.0 * np.pi / 60.0 / 745.7).max())
    implied_crank_hp = peak_hp / _CLEAN_CHAIN_ETA if curve.is_at_wheel else peak_hp
    ratio = implied_crank_hp / float(spec.peak_power_hp)
    if ratio > _LIBRARY_CURVE_MAX_IMPLIED_RATIO:
        logger.info(
            "Library dyno curve rejected for %s %s %s: implies %.0f crank hp vs "
            "rated %.0f (%.2fx > %.2fx); using the synthetic curve",
            spec.manufacturer,
            spec.model_name,
            spec.year_from,
            implied_crank_hp,
            spec.peak_power_hp,
            ratio,
            _LIBRARY_CURVE_MAX_IMPLIED_RATIO,
        )
        return False
    return True


#: Where the torque peak sits, as a share of the power-peak rpm, for a spec
#: that states the power peak but not the torque peak (an imported or
#: estimated bike; every catalog spec states both). The catalog's medians:
#: 0.786 over 523 four-strokes (0.69 to 0.86 for the middle 80 %), 0.895 over
#: 21 two-strokes. Until the 2026-12-22 audit (D7) the fallback was the GSX-R
#: 1000 K5's own 8,500 rpm, above the red line of a 350 cc single: a Classic
#: 350 entered without its torque rpm ran 23.5 s for 18.6 s.
TORQUE_PEAK_RPM_SHARE_4T = 0.786
TORQUE_PEAK_RPM_SHARE_2T = 0.895

# Rev limit of a four-stroke single or twin under 700 cc, as a multiple of
# its rated peak-power rpm, for bikes with no limit in sourced_rev_limits.py.
# Calibrated (2026-12-15) as the median of the sourced limits in
# sourced_rev_limits.py: rev limiters read on Otomotif dynos, Yamaha
# owner's-manual red zones, BMW and Suzuki maximum engine speeds and a
# magazine redline. Under 500 cc, 12 engines: median x1.15 (x1.08-x1.18,
# the Duke 390 x1.30 on the catalog's own peak rpm). From 500 cc, 5 twins:
# median x1.11 (RE 650 x1.03, Tenere 700 x1.04, MT-07 x1.11, SV650 x1.18, the
# 2025 MT-07 x1.20; x1.08 until the last joined on 2026-12-24):
# the spread is wide (the held Z650 limiter would be x1.31), so a sourced
# entry matters more here than the factor does.
# The previous x1.30 / x1.32 put the limit 13-28 % too high, so the
# synthetic curve ran on past the real cut and simulated top speeds were
# 10 km/h fast. tests/test_sourced_rev_limits.py keeps each factor within
# 0.03 of its class median. See reports/rev_limits_small_bikes_2026_12.md.
SMALL_4T_REDLINE_FACTOR = 1.15  # singles / twins under 500 cc
MID_TWIN_REDLINE_FACTOR = 1.11  # singles / twins 500-700 cc

# The same rule from 700 cc (checked 2026-12-15 on 23 sourced road and sport
# bikes and 11 cruisers and tourers, reports/rev_limits_big_bikes_2026_12.md):
# road and sport engines of every layout sit at a median x1.09 of their rated
# peak-power rpm (inline fours x1.09 over 13 bikes, from x1.03 for a modern
# superbike to x1.27 for a midrange-tuned Bandit), so x1.10 stays. Cruisers
# and tourers from 1,200 cc sit at x1.16 (x1.09-x1.27, 7 bikes), where the
# rule gave x1.22 (1,200-1,400 cc) and x1.30 (from 1,400 cc); under 1,200 cc
# they sit at x1.10. tests/test_sourced_rev_limits.py keeps each factor within
# 0.03 of its class median.
LARGE_4T_REDLINE_FACTOR = 1.10  # from 700 cc, and cruisers under 1,200 cc
BIG_CRUISER_REDLINE_FACTOR = 1.16  # cruisers / tourers / muscle from 1,200 cc


def _build_engine_from_spec(spec: BikeSpec) -> EngineParams:
    """
    Build an EngineParams from a BikeSpec.
    First checks for a known dyno curve from the dyno_curves library.
    Falls back to synthetic curve generation if no known curve exists.

    For 2-stroke bikes (spec.stroke_type == 2), uses the expansion-chamber
    resonance synthetic curve so the characteristic narrow powerband around
    tuned_rpm is preserved — a 4-stroke parabolic curve would massively
    over-predict low-RPM torque on a 2T.
    """
    from ..defaults import _synthetic_2stroke_torque_curve, _synthetic_torque_curve
    from .dyno_curves import get_dyno_curve

    is_two_stroke = spec.stroke_type == 2

    # Start with K5 defaults as a base (reasonable sport bike values)
    base = gsxr1000_k5().engine

    # Peak power and torque
    #
    # Convention: spec.peak_power_hp is interpreted as WHEEL power (the
    # value the synthetic dyno curve is constrained against). This is
    # the implicit assumption the rest of the physics — particularly the
    # chain efficiency, parasitic loss model, and tire-grip thresholds —
    # has been calibrated around since the original K5 reference baseline
    # was set. Apr-24 experiment with applying a 12 % wheel-loss factor
    # to all catalog crank/marketing values made cluster averages
    # uniformly WORSE (litre +0.14, twin +0.67, 150-300cc +3.49) — the
    # other physics layers were already accounting for drivetrain losses
    # implicitly. Reverted; logged as a potential follow-up if a
    # full physics-stack re-calibration is undertaken.
    peak_hp = spec.peak_power_hp or base.peak_power_hp
    peak_hp_rpm = spec.peak_power_rpm or base.peak_power_rpm

    # Derive peak torque from power if available; else use spec or fallback
    if spec.peak_torque_nm:
        peak_tq = spec.peak_torque_nm
    elif spec.peak_power_hp and spec.peak_power_rpm:
        # T = P / ω, where ω = RPM × 2π / 60
        import math

        peak_tq = (
            spec.peak_power_hp * 745.7 / (spec.peak_power_rpm * 2.0 * math.pi / 60.0)
        )
    else:
        peak_tq = base.peak_torque_nm

    if spec.peak_torque_rpm:
        peak_tq_rpm = spec.peak_torque_rpm
    elif spec.peak_power_rpm:
        share = TORQUE_PEAK_RPM_SHARE_2T if is_two_stroke else TORQUE_PEAK_RPM_SHARE_4T
        peak_tq_rpm = round(spec.peak_power_rpm * share)
    else:
        peak_tq_rpm = base.peak_torque_rpm
    cc = spec.displacement_cc or 1000
    cyls = spec.cylinders or 4

    if spec.peak_power_rpm:
        # Peak power RPM is not the redline; engines continue to rev above it.
        # The headroom varies with engine type:
        #   Large inline-4 / V4 / triple / twin from 700 cc: ×1.10, cruisers
        #     and tourers from 1,200 cc ×1.16 (LARGE_4T_ / BIG_CRUISER_
        #     REDLINE_FACTOR, calibrated on printed and measured limits)
        #   600cc inline-4 (R6, CBR600, ZX-6R): ×1.14
        #   Single / twin under 700 cc: SMALL_4T_REDLINE_FACTOR (×1.15) under
        #     500 cc, MID_TWIN_REDLINE_FACTOR (×1.11) from 500 cc, both
        #     calibrated on printed and measured limits (see the constants)
        #   Two-stroke: ×1.18-1.26 (narrow band; over-rev kills power fast
        #     once out of expansion-chamber resonance)
        if is_two_stroke:
            # 2T over-rev varies strongly with powervalve presence. Power-
            # valved bikes (YPVS/RAVE/HPP/KIPS) have more usable band above
            # peak (NSR250 peak 9500 → redline 12000 = 1.26); naked-pipe bikes
            # fall off fast (RD350 peak 7500 → redline 9500 = 1.27 but
            # power-wise falls into noise by 8500). We split the difference.
            redline_factor = 1.26 if (spec.powervalve) else 1.18
        elif cc < 500 and cyls <= 2:
            redline_factor = SMALL_4T_REDLINE_FACTOR  # small singles / twins
        elif cc < 700 and cyls <= 2:
            # 2026-12-15: 1.32 -> 1.08 (1.11 since 2026-12-24). The April 2026 raise from 1.22 assumed
            # 10,500-11,000 rpm limits at 8,000-8,500 rpm peaks; the printed
            # ones are lower (MT-07 red zone 10,000 at 9,000, Tenere 700
            # 9,400, SV650 10,000 at 8,500, RE 650 redline 7,500 at 7,250).
            redline_factor = MID_TWIN_REDLINE_FACTOR  # MT-07, SV650, RE 650
        elif cc < 700:
            redline_factor = 1.14  # 600cc-class inline-4 (R6, CBR600RR, ZX-6R)
        elif spec.category in ("cruiser", "touring", "muscle"):
            # 2026-12-15: 1.30 (from 1,400 cc) and 1.22 (1,200-1,400 cc) ->
            # 1.16. The printed limits of big cruisers and tourers (Challenger
            # 6,500 at 5,500, R 18 5,500 at 4,750, Milwaukee-Eight 117 5,500
            # at 4,750, FJR1300 9,000 at 8,000) sit well under the old factors.
            if cc >= 1200:
                redline_factor = BIG_CRUISER_REDLINE_FACTOR
            else:
                redline_factor = LARGE_4T_REDLINE_FACTOR
        else:
            # Large inline-4, triple, V4 and twin from 700 cc.
            redline_factor = LARGE_4T_REDLINE_FACTOR
        redline = int(peak_hp_rpm * redline_factor)
    else:
        redline = base.redline_rpm
    # A rev limit read from a manufacturer document or a magazine test of
    # this exact bike replaces the class-factor estimate above: big-bore
    # road and cruiser engines spread from x1.09 to x1.27 of their rated
    # peak-power rpm (see sourced_rev_limits.py).
    sourced_redline = sourced_rev_limit_for(
        spec.manufacturer, spec.model_name, spec.year_from
    )
    if sourced_redline is not None:
        redline = sourced_redline
    # 2-strokes idle higher (needs transfer port gas velocity to sustain firing)
    idle = 1800 if is_two_stroke else 1200

    # Tuned RPM for 2T: prefer explicit, else compute from peak_power_rpm
    # Expansion chambers peak below peak-power RPM (~0.82 factor)
    if spec.tuned_rpm:
        tuned_rpm = spec.tuned_rpm
    elif is_two_stroke and spec.peak_power_rpm:
        tuned_rpm = int(spec.peak_power_rpm * 0.82)
    else:
        tuned_rpm = peak_hp_rpm if is_two_stroke else None

    # Try to find a known dyno curve for this bike
    dyno = get_dyno_curve(
        manufacturer=spec.manufacturer,
        model=spec.model_name,
        year=spec.year_from,
        model_code=spec.model_code,
    )
    if dyno is not None and not _library_curve_plausible(dyno, spec):
        dyno = None  # fall through to the synthetic path (logged)

    # If no known curve found, generate a synthetic one based on peak power/torque.
    #
    # 2026-08-08 epoch: synthetic curves are CRANK estimates (is_at_wheel=False).
    # They are built to reproduce the spec's rated figures, which are
    # manufacturer crank claims; flagging them at-wheel made the engine skip
    # drivetrain efficiency + parasitic losses, so every catalog bike
    # delivered full rated crank power at the rear wheel (2026-07-25 audit
    # §3.1) and 29 priced chain/parasitic parts moved ET by ~0. Real measured
    # curves from get_dyno_curve() stay at-wheel — a chassis dyno measures the
    # wheel. Cluster knobs were retuned against the weighted corpus in the
    # same pass (see category_profiles.py).
    if dyno is None:
        if is_two_stroke:
            dyno = _synthetic_2stroke_torque_curve(
                peak_torque_nm=float(peak_tq),
                tuned_rpm=float(tuned_rpm or peak_hp_rpm),
                redline_rpm=float(redline),
                idle_rpm=float(idle),
                powervalve=bool(spec.powervalve),
                peak_power_hp=float(peak_hp),
                peak_power_rpm=float(peak_hp_rpm),
                cylinders=int(cyls or 1),
                displacement_cc=float(cc),
                points=100,
                is_at_wheel=False,
                peak_torque_rpm=float(peak_tq_rpm),
            )
        else:
            dyno = _synthetic_torque_curve(
                peak_torque_nm=float(peak_tq),
                peak_rpm=float(peak_tq_rpm),
                redline_rpm=float(redline),
                idle_rpm=float(idle),
                peak_power_hp=float(peak_hp),
                peak_power_rpm=float(peak_hp_rpm),
                points=100,
                cylinders=spec.cylinders,
                is_at_wheel=False,
            )

    # 2-strokes have much lower rotating inertia (no valvetrain, lighter crank)
    # — use ~60% of the category default, which changes launch RPM-drop behaviour.
    # Displacement-scaled engine rotational inertia — physics-derived
    # two-term formula (see `_engine_inertia_from_spec` docstring). The
    # legacy CATEGORY_ENGINE_INERTIA lookup remains as fallback if the
    # spec doesn't carry displacement info; the new formula always wins
    # when displacement_cc is populated (which is true for every entry in
    # ALL_KNOWN_BIKES after the April 20 catalog expansion).
    base_inertia = (
        _engine_inertia_from_spec(spec)
        if (spec.cylinders and spec.displacement_cc)
        else CATEGORY_ENGINE_INERTIA.get(spec.category, 0.042)
    )
    engine_inertia = base_inertia * 0.60 if is_two_stroke else base_inertia

    return EngineParams(
        dyno_curve=dyno,
        peak_power_hp=float(peak_hp),
        peak_torque_nm=float(peak_tq),
        peak_power_rpm=int(peak_hp_rpm),
        peak_torque_rpm=int(peak_tq_rpm),
        redline_rpm=int(redline),
        launch_rpm=int(peak_tq_rpm)
        if spec.displacement_cc and spec.displacement_cc < 400
        else int(
            redline * 0.55
        ),  # Apr-27: <400cc launches at peak_torque_rpm (max torque available); >400cc at 55% of redline
        idle_rpm=idle,
        displacement_cc=spec.displacement_cc or base.displacement_cc,
        bore_mm=spec.bore_mm or base.bore_mm,
        stroke_mm=spec.stroke_mm or base.stroke_mm,
        compression_ratio=spec.compression_ratio or base.compression_ratio,
        engine_inertia_kgm2=engine_inertia,
        cylinder_count=spec.cylinders,
        cylinder_config=_infer_cylinder_config(spec),
        stroke_type=(2 if is_two_stroke else 4),
        tuned_rpm=(float(tuned_rpm) if tuned_rpm else None),
        expansion_chamber=bool(spec.expansion_chamber),
        reed_valve=bool(spec.reed_valve),
        powervalve=bool(spec.powervalve),
    )


def _build_chassis_from_spec(spec: BikeSpec) -> ChassisParams:
    """Build ChassisParams from a BikeSpec.

    Apr-24-PM kaizen: ``fluid_mass_kg`` and ``fuel_mass_kg`` were both
    K5-default constants (17 and 18 kg) applied to every bike regardless
    of size. That overcharged ~7-9 kg of phantom mass to every <300 cc
    commuter, a real ET penalty of ~0.5 s on a 19 s small-cc sim. Both
    now scale with displacement via ``_fluid_mass_from_spec``.
    K5/R1/Hayabusa reference baselines are hand-built in ``defaults.py``
    and unaffected.
    """
    base = gsxr1000_k5().chassis

    dry_mass = spec.dry_mass_kg or spec.wet_mass_kg or base.dry_mass_kg
    fluid_mass = _fluid_mass_from_spec(spec)
    # If only the wet (kerb) mass is published, the dry mass is the kerb mass
    # less the same fluid payload the chassis adds back below, so the sim
    # carries exactly kerb + rider. (Was a flat wet - 25 kg, which on a 150 cc
    # bike with ~9 kg of fluids under-weighted the bike by ~16 kg and on a
    # litre bike by ~8 kg; 2026-12 data audit.)
    if spec.dry_mass_kg is None and spec.wet_mass_kg:
        dry_mass = spec.wet_mass_kg - fluid_mass
    # fuel_mass_kg is a decorative field (the live consumed mass during
    # the sim is tracked separately via fuel_consumption_gs); keep it in
    # rough sync with fluid_mass so UIs showing "fuel weight" don't lie.
    # Use spec value when given, else displacement-scaled estimate.
    if spec.fuel_capacity_l:
        fuel_mass = float(spec.fuel_capacity_l) * 0.74
    else:
        disp = float(spec.displacement_cc) if spec.displacement_cc else 1000.0
        fuel_l = max(7.0, min(22.0, 7.0 + 0.011 * disp))
        fuel_mass = fuel_l * 0.74

    return ChassisParams(
        dry_mass_kg=float(dry_mass),
        rider_mass_kg=75.0,
        fluid_mass_kg=float(fluid_mass),
        fuel_mass_kg=float(fuel_mass),
        wheelbase_mm=float(spec.wheelbase_mm or base.wheelbase_mm),
        cog_height_mm=float(CATEGORY_COG_HEIGHT.get(spec.category, 540)),
        seat_height_mm=float(spec.seat_height_mm or base.seat_height_mm),
    )


# Primary reduction for a bike that prints its own gearbox ratios but no
# primary, has no manufacturer document (sourced_gearing.py) and no Tier-1
# entry in gear_ratios.py (2026-12-10). The Tier-2 tables are keyed on
# category alone, so every small "sport" single took the 600-class primary
# (1.9) and every small naked the mid-weight one (1.85). The primaries read
# from manufacturer documents sit in tight bands by stroke, cylinder count and
# displacement: singles under 200 cc 2.82-3.72 (median 3.25, 23 gearboxes),
# so a 150 cc bike on 1.9 ran gear 1 to ~90 km/h and the whole quarter mile
# two or three gears below where it belongs (the gearing plausibility gate,
# scripts/check_gearing_plausibility.py, flagged 76 such bikes as
# "generic-primary"; 9 remain, and 93 flagged bikes in all fell to 25).
# Each value below is the median
# primary of the sourced gearboxes in that band (one vote per gearbox entry);
# a band with fewer than three falls back to the stroke's displacement band
# over all cylinder counts, then to the stroke's median. The table is
# regenerated from SOURCED_GEARING by tests/test_band_primary.py, which fails
# when the two drift apart. Keys: (stroke, cylinder group 1/2/3+, displacement
# upper edge in cc, 9999 = no edge).
_SOURCED_PRIMARY_BANDS: dict[tuple[int, int, int], float] = {
    (2, 2, 300): 2.565,
    (2, 3, 500): 2.2308,
    (4, 1, 200): 3.26,
    (4, 1, 300): 2.807,
    (4, 1, 500): 2.6364,
    (4, 1, 800): 2.1944,
    (4, 2, 300): 2.9123,
    (4, 2, 500): 2.0513,
    (4, 2, 800): 2.05,
    (4, 2, 9999): 1.7878,
    (4, 3, 800): 1.864,
    (4, 3, 9999): 1.6273,
}
_SOURCED_PRIMARY_BY_STROKE_CC: dict[tuple[int, int], float] = {
    (2, 300): 2.565,
    (2, 500): 2.481,
    (4, 200): 3.26,
    (4, 300): 2.8075,
    (4, 500): 2.312,
    (4, 800): 1.925,
    (4, 9999): 1.652,
}
_SOURCED_PRIMARY_BY_STROKE: dict[int, float] = {2: 2.565, 4: 1.85}
_PRIMARY_BAND_EDGES_CC = (200, 300, 500, 800)


def primary_band_key(spec: BikeSpec) -> tuple[int, int, int]:
    """(stroke, cylinder group, displacement band edge) of a spec."""
    stroke = 2 if spec.stroke_type == 2 else 4
    cyl = spec.cylinders or 0
    group = 1 if cyl == 1 else 2 if cyl == 2 else 3
    cc = spec.displacement_cc or 0
    edge = next((e for e in _PRIMARY_BAND_EDGES_CC if cc < e), 9999)
    return stroke, group, edge


def band_primary(spec: BikeSpec) -> float:
    """Median sourced primary for the spec's band (see _SOURCED_PRIMARY_BANDS)."""
    stroke, group, edge = primary_band_key(spec)
    if (stroke, group, edge) in _SOURCED_PRIMARY_BANDS:
        return _SOURCED_PRIMARY_BANDS[(stroke, group, edge)]
    if (stroke, edge) in _SOURCED_PRIMARY_BY_STROKE_CC:
        return _SOURCED_PRIMARY_BY_STROKE_CC[(stroke, edge)]
    return _SOURCED_PRIMARY_BY_STROKE[stroke]


def _build_drivetrain_from_spec(
    spec: BikeSpec, engine: EngineParams
) -> DrivetrainParams:
    """
    Build DrivetrainParams from BikeSpec.

    Priority:
      1. Service-manual ratios on the spec (gear_ratios list, front/rear sprockets)
      2. gear_ratios.lookup_gear_ratios() — Tier 1 named-model lookup (conf 0.75)
         then Tier 2 category+displacement defaults (conf 0.30–0.45)
      3. Legacy gsxr1000_k5 base defaults (last resort)
    """
    base = gsxr1000_k5().drivetrain

    ratios = spec.gear_ratios
    front = spec.front_sprocket
    rear = spec.rear_sprocket
    primary = spec.primary_ratio

    # ALWAYS run the gear-ratio lookup — not just when ratios are missing.
    # A bike can ship real service-manual gear ratios but no primary_ratio
    # field, in which case falling back to the K5 base primary (1.553) is
    # catastrophic for non-superbikes: CB650R's real 2.176 primary becomes
    # 1.553, which makes gear 1 top-out at ~145 km/h instead of ~95 km/h
    # and the sim lugs the entire quarter in first gear. See the April 22
    # mid-range audit (CLAUDE.md) for the full diagnosis.
    lu_ratios, lu_front, lu_rear, lu_primary, _conf = lookup_gear_ratios(
        manufacturer=spec.manufacturer,
        model_name=spec.model_name,
        year=spec.year_from,
        category=spec.category,
        displacement_cc=spec.displacement_cc,
        gears=spec.gears,
    )
    if not ratios:
        ratios = lu_ratios
    elif not primary and _conf < 0.5:
        # Own gearbox ratios, no primary, and only a Tier-2 category default
        # to fall back on: take the sourced band median instead (see
        # _SOURCED_PRIMARY_BANDS). Tier-2 ratios keep the Tier-2 primary they
        # were tabulated with.
        primary = band_primary(spec)
    primary = primary or lu_primary
    primary = primary or base.primary_ratio

    # Sourced gearing (2026-12): figures read from a manufacturer document
    # (owner's/service manual, parts catalogue, OEM spec sheet) override every
    # other gearing input for the exact catalog bike they name. The spec's
    # own cassette is frequently a family placeholder (Classic 350 carried a
    # 2.917 first and a 1.92 primary against Royal Enfield's 2.615 / 2.313),
    # so a cited document always wins. See sourced_gearing.py.
    sourced = sourced_gearing_for(spec.manufacturer, spec.model_name, spec.year_from)
    if sourced is not None:
        ratios = list(sourced["ratios"])
        primary = float(sourced["primary"])
        front = int(sourced["front"])
        rear = int(sourced["rear"])

    # July 3, 2026 sentinel fix: front/rear_sprocket == 0 is the DOCUMENTED
    # shaft/belt sentinel — NOT a missing value — so it must be merged with
    # `is None` semantics. The old `front = front or lu_front or base...`
    # chain treated 0 as falsy and fabricated chain gearing (K5 17/42 or a
    # Tier-2 category sprocket set) for all 20 shaft/belt specs — e.g. the
    # R1250GS ran final 2.471 instead of its real ~2.91 bevel.
    if front is None:
        front = lu_front
    if rear is None:
        rear = lu_rear

    if front == 0 or rear == 0:
        # Shaft/belt: keep the sprockets at the 0 sentinel and set the
        # researched final-drive ratio. DrivetrainParams.final_ratio only
        # prefers tooth counts when BOTH sprockets are > 0, so the ratio
        # below is what the sim actually consumes.
        front = 0
        rear = 0
        final_drive_ratio = _shaft_belt_final_drive(spec)
        if sourced is not None and sourced.get("final_ratio"):
            # Shaft final drive from the manufacturer document (bevel ×
            # secondary as printed); there are no teeth to carry.
            final_drive_ratio = float(sourced["final_ratio"])
    else:
        front = front or base.front_sprocket
        rear = rear or base.rear_sprocket
        final_drive_ratio = float(rear) / float(front)

    # Final-drive type (2026-10 data epoch): the spec's declaration
    # (final_drive / chain_pitch "belt"|"shaft"|pitch code) wins, else the
    # manufacturer/model heuristic. Feeds DrivetrainParams.drivetrain_efficiency()
    # (shaft → shaft_efficiency) and the chain-slack launch dead-zone
    # (submodels/chain.py, chain only). Before this every catalog bike ran as
    # a chain bike.
    drive_type = _infer_drive_type(spec)
    pitch = _infer_chain_pitch(spec)
    # Pitch in mm: 420/428 = 12.7 (1/2"), 520/525/530/532 = 15.875 (5/8") —
    # the codes within a pitch differ in roller width, not pitch. No physics
    # consumer reads chain_pitch_mm today.
    chain_pitch_mm = 12.7 if pitch in ("420", "428") else base.chain_pitch_mm

    # Naked bikes across 500-700cc have thinner chains and efficiency losses
    # similar to small-cc despite larger displacement
    cc = spec.displacement_cc or 1000
    if cc < 700 and (spec.category or "sport").lower() in ("sport", "naked"):
        chain_eff = 0.95  # aggressive for small/mid naked bikes
    else:
        chain_eff = base.chain_efficiency  # full-size default (0.97)

    return DrivetrainParams(
        gear_ratios=list(ratios),
        final_drive_ratio=float(final_drive_ratio),
        front_sprocket=int(front),
        rear_sprocket=int(rear),
        chain_pitch_mm=chain_pitch_mm,
        chain_pitch=pitch,
        drive_type=drive_type,
        chain_links=base.chain_links,
        primary_ratio=float(primary),
        chain_efficiency=chain_eff,
        speed_limiter_kmh=(
            float(spec.speed_limiter_kmh)
            if spec.speed_limiter_kmh is not None
            else None
        ),
    )


def tire_rolling_radius_m(size: str | None) -> float | None:
    """Static rolling radius (m) of a tyre from its size designation, or None.

    Rim radius plus section height. Metric sizes give the height as width ×
    aspect: "190/50ZR17", "150/80R16", "120/70-17", and two-digit widths such
    as the underbone "80/90-17" or the commuter "80/100-18". Slick sizes
    print the overall diameter instead ("190/650R17": 650 mm). Inch sizes
    ("3.50-18", "2.75-18", "4.10-18") are the full-profile series, whose
    section height equals the section width. Before 15 December 2026 the
    parser read only three-digit metric widths, so 21 catalog bikes on
    two-digit or inch sizes (Indonesian and Malaysian 150 cc underbones,
    Indian commuters, 1970s two-strokes, a 12-inch scooter) ran the 0.302 m
    default of a 190/50-17 superbike tyre whatever their wheels, and the
    Ninja H2R's 190/650R17 slick was read as a 65 % sidewall.
    """
    if not size:
        return None
    import re

    m = re.match(r"\s*(\d{2,3})/(\d{2,3})", size)
    if m and int(m.group(2)) >= 300:
        # Slick notation: width / overall diameter in mm ("190/650R17").
        return int(m.group(2)) / 2000.0
    if m:
        sidewall = float(m.group(1)) * float(m.group(2)) / 100.0
    else:
        m = re.match(r"\s*(\d{1,2}\.\d{1,2})\s*-", size)
        if not m:
            return None
        sidewall = float(m.group(1)) * 25.4
    # Rim diameter: "ZR17", a single-letter radial/bias code ("R16", "B16"),
    # or a hyphen ("-17"). 2026-07-02: the old [ZRB]R pattern required TWO
    # letters, so 32 bikes on non-17" rims (Sportster S 16", Rocket 3 16",
    # Boulevard M109R 18", ...) silently fell to the 17" default.
    rim_m = re.search(r"[ZRB]R(\d{2})\b", size, re.IGNORECASE)
    if not rim_m:
        rim_m = re.search(r"[RB](\d{2})\b", size, re.IGNORECASE)
    if not rim_m:
        rim_m = re.search(r"-(\d{2})\b", size)
    rim_half = (int(rim_m.group(1)) * 25.4 / 2) if rim_m else 215.9
    return (rim_half + sidewall) / 1000.0


def _build_tires_from_spec(spec: BikeSpec) -> TireParams:
    """Build basic TireParams from tire size strings.

    Uses category-aware mu_peak defaults:
    - Sport/superbike race tires: mu_peak=1.40 (Pirelli SC / Michelin Power GP)
    - Naked/streetfighter: mu_peak=1.35 (sport-touring compounds)
    - Indian-market entry-level (<300cc): mu_peak=1.15 (MRF/CEAT budget rubber)
    - Indian-market mid (300-500cc): mu_peak=1.25 (MRF Zapper-C / Pirelli Angel)
    - Cruiser: mu_peak=1.20 (touring compounds, heavier)
    - Adventure: mu_peak=1.15 (knobby/trail rubber)
    """
    base = gsxr1000_k5().tires

    # Category + displacement-aware mu_peak selection
    # Sport superbikes keep the K5 default (1.4) — validated against real data.
    # Only lower mu for genuinely lower-compound tires.
    disp = spec.displacement_cc or 1000
    cat = (spec.category or "sport").lower()

    if cat in ("sport", "naked") and disp >= 600:
        mu = base.mu_peak  # 1.4 — race/sport compound (validated for superbikes)
    elif cat in ("sport", "naked") and disp >= 500:
        mu = 1.30  # 500-600cc sport/naked (SV650, Z650, MT-07 class) — verified sticky radials
    elif cat in ("sport", "naked") and disp >= 300:
        mu = 1.15  # 300-500cc middleweight sport (Ninja 400, R3, RC 390, Duke 390)
        # 2026-05-25 calibration: lowered from 1.30 to 1.15 — benchmark sweep on
        # 13 matched mid-twin-300-500 bikes showed mu=1.30 made KTM/RC 390, RS 457
        # ~0.6-0.9s too fast. Real bikes run stock Metzeler Sportec M5 / MRF Revz /
        # Pirelli Diablo Street (NOT superbike-grade race rubber). mu=1.15 reduces
        # cluster mean|Δ| from 0.564s → 0.499s (-65ms, crosses 50ms improvement gate).
    elif cat in ("sport", "naked") and disp < 300:
        mu = 1.15  # entry-level budget tires (R15, Duke 200, Pulsar)
    elif cat in ("cruiser", "adventure") and (spec.peak_power_hp or 0.0) >= 162:
        # Sport-derived muscle cruisers / crossover ADVs (Diavel V4, Rocket 3
        # Storm R, Multistrada V4/RS, S1000XR) ship on sport / sport-touring
        # radials (Diablo Rosso III, Scorpion Trail II, 240-section rears) --
        # NOT the touring/knobby compounds the category defaults assume.
        # 2026-07-02 forensics: category-default grip left these rear-traction
        # starved at launch (60ft 2.1s+ vs real ~1.65s), uniformly +0.5..+0.8s
        # slow vs instrumented benchmarks. Gate at 165hp so genuine ADVs on
        # trail rubber (1290 SAR 160hp, Pan America 150hp) keep the default.
        # 2026-12-16: the gate was drawn when the S1000XR carried BMW's 165 PS
        # as hp. In hp (121 kW = 162.3 hp) the same bikes are in at 162 and
        # the 1290 SAR (160) stays out; no bike changes side.
        mu = 1.40 if cat == "cruiser" else 1.32
    elif cat == "cruiser":
        mu = 1.20  # touring compound, heavier loads
    elif cat == "adventure":
        mu = 1.15  # knobby/trail rubber
    elif cat == "touring":
        mu = 1.18  # touring compound
    else:
        mu = base.mu_peak  # fallback to K5 default

    # Small-cc bikes have higher rolling resistance (skinnier tires, higher pressure)
    # 500-700cc naked bikes also need elevated rolling resistance (not as much as <500 though)
    crr = base.crr_base  # base is 0.012
    if disp < 500:
        crr = 0.013  # small-cc aggressive bump
    elif disp < 700 and cat in ("sport", "naked"):
        crr = 0.0135  # 500-700cc naked/sport: higher CRR (fatter tires at lower pressures)

    result = TireParams(
        front_size=spec.front_tire_size or base.front_size,
        rear_size=spec.rear_tire_size or base.rear_size,
        mu_peak=mu,
        pacejka_B=base.pacejka_B,
        pacejka_C=base.pacejka_C,
        pacejka_D=base.pacejka_D,
        pacejka_E=base.pacejka_E,
        optimal_temp_c=base.optimal_temp_c,
        crr_base=crr,
    )

    # Estimate rolling radius from rear tire size
    radius = tire_rolling_radius_m(spec.rear_tire_size)
    if radius is not None:
        result.rear_rolling_radius_m = radius

    return result


def _build_aero_from_spec(spec: BikeSpec) -> AeroParams:
    """Build AeroParams from spec or category defaults.

    Cd convention (2026-10 data epoch — the SAME scale as the hand-curated
    references in ``motoquant/defaults.py``):

      ``spec.cd`` × ``spec.frontal_area_m2`` is the drag area of the
      BIKE + RIDER system with the rider in the normal riding tuck, i.e. the
      ``AeroParams.cd`` / ``frontal_area_m2`` pair consumed as-is by
      ``AeroParams.cd_a_effective`` (``rider_position`` = ``RIDER_TUCK``
      applies no modifier). The rider model
      (``submodels/rider_dynamics.RiderDynamicsModel.cd_a``) then inflates it
      ×1.18 for the upright launch stance and eases back to it over
      ``RiderParams.tuck_transition_time_s``.

    Reference values on this scale (defaults.py, used verbatim by the
    pinned baselines):

      Suzuki GSX-R 1000 K5   cd 0.70 × A 0.45 m² = CdA 0.315 m²
      Yamaha YZF-R1 4C8      cd 0.72 × A 0.44 m² = CdA 0.317 m²
      Suzuki Hayabusa Gen1   cd 0.62 × A 0.50 m² = CdA 0.310 m²

    The curated catalog specs are already on this scale (faired sport
    median cd 0.64 / A 0.45 m² across ALL_KNOWN_BIKES), so they are used
    verbatim.

    History — the removed ×0.55 "tuck normalisation": from April 24, 2026
    until this epoch, every ``category == "sport"`` spec with cd > 0.45 was
    rescaled ``cd = max(0.30, cd × 0.55)`` (192 catalog specs, 135 of the 276
    benchmark-matched rows). Its premise was that the references carry a "tuck Cd of
    0.32/0.33/0.31" — but those numbers are the references' Cd·A in m²
    (0.315/0.317/0.310 above), not their Cd. The rescale therefore gave the
    catalog faired bikes about HALF the drag area of the references they are
    validated alongside (CdA ≈ 0.15-0.17 m² vs ≈ 0.31 m²): the corpus-wide
    +13.8 km/h trap-speed and +24.3 km/h top-speed overshoot of the
    2026-08-08 sweep concentrated in exactly those bikes (CdA < 0.17 bucket
    trap bias +19.0 km/h, n=99, vs +8.1 km/h for CdA ≥ 0.30, n=125). The
    sub-500 cc faired-sport default (cd 0.42) that was derived from the same
    premise is removed with it; such specs now take the category default.
    Naked/cruiser/adventure values were never rescaled and are unchanged.
    Measured on the HEAD physics: those 192 bikes' mean CdA 0.160 → 0.292 m²,
    ET +0.24 s, trap −9.3 km/h; top-speed sweep mean|Δ| 28.1 → 16.8 km/h.
    """
    aero_defaults = CATEGORY_AERO.get(spec.category, CATEGORY_AERO["sport"])
    base = gsxr1000_k5().aero
    cc = spec.displacement_cc or 1000

    # Sub-500cc naked default: no fairing to tuck behind, so the rider's
    # upright torso dominates. (Only reached when a spec carries no cd —
    # every curated ALL_KNOWN_BIKES entry does.)
    if cc < 500 and spec.category == "naked":
        aero_defaults = {
            "cd": 0.86,
            "frontal_area_m2": 0.55,
            "wheelie_tendency": 0.8,
        }

    cd = spec.cd if spec.cd is not None else aero_defaults["cd"]

    return AeroParams(
        cd=cd,
        frontal_area_m2=spec.frontal_area_m2 or aero_defaults["frontal_area_m2"],
        # All other aero params stay at base defaults
        cl=base.cl,
        rider_position=base.rider_position,
        belly_pan=base.belly_pan,
        ram_air_efficiency=base.ram_air_efficiency,
        ram_air_area_cm2=base.ram_air_area_cm2,
    )


def spec_to_bike_config(spec: BikeSpec) -> BikeConfig:
    """
    Convert a validated BikeSpec to a BikeConfig.

    Uses category-appropriate defaults for any fields not present in the spec.
    Physics-critical fields (gear ratios, tire friction, aero) get defaults
    if not available from the scrape, with lower confidence.

    Returns a BikeConfig ready for simulation.
    """
    base_config = gsxr1000_k5()  # use as default template

    engine = _build_engine_from_spec(spec)
    chassis = _build_chassis_from_spec(spec)
    drivetrain = _build_drivetrain_from_spec(spec, engine)
    tires = _build_tires_from_spec(spec)
    aero = _build_aero_from_spec(spec)

    # ── Staging: override for 2-strokes ─────────────────────────────────
    # K5-default launch_rpm=7000 is fine for a litre I4 (peak torque ~10k,
    # 7k is a sensible clutch-dump RPM). For a 2-stroke it's a disaster —
    # RD350 at 7000 rpm is off-pipe (≈ 40% of peak torque) and the sim
    # simply cannot get the bike moving from the staging window. In real
    # drag racing, 2T riders launch with the clutch slipping at or above
    # the pipe's tuned RPM. We reproduce that by setting launch_rpm to
    # tuned_rpm × 0.92 (gives slight headroom before the pipe comes on).
    import copy

    staging = copy.deepcopy(base_config.staging)
    # Apr-27: Small-cc 4T launch optimization — launch at peak_torque_rpm where torque peaks,
    # not at 55% redline (which is for 1000cc superbikes). Small bikes are torque-limited.
    if spec.stroke_type != 2 and spec.displacement_cc and spec.displacement_cc < 400:
        staging.launch_rpm = float(engine.peak_torque_rpm)
    elif spec.stroke_type == 2:
        # Apr-24-PM kaizen: previous ``tuned * 0.92`` put commuter 2T
        # launches (RX100 peak_tq=6500, tuned=7500 -> launch=6900) BELOW
        # peak-torque RPM, firing off the rising edge of the Gaussian
        # band at half available torque. Fixed: clamp launch_rpm at the
        # maximum of (peak_torque_rpm, tuned_rpm), capped at 96 % of
        # redline so the rev-limiter doesn't fire at the staging beam.
        tuned = float(spec.tuned_rpm or spec.peak_power_rpm or engine.peak_power_rpm)
        peak_tq = float(spec.peak_torque_rpm or engine.peak_torque_rpm)
        launch = max(peak_tq, tuned)
        launch = min(launch, float(engine.redline_rpm) * 0.96)
        staging.launch_rpm = float(int(launch))
        staging.two_step = True  # 2T drag launches almost always use a limiter

    # Parasitic: 2-strokes have no valvetrain; pre-mix bikes have no oil
    # pump at all, oil-injected 2Ts have a tiny one. Collapse those losses.
    # Displacement-scaled parasitic losses.
    #
    # Oil-pump and valve-train power loss both scale ≈ linearly with
    # engine displacement: oil-pump volumetric flow ≈ Vd × N (pump
    # displacement per crank turn × rpm), valve-train friction ≈
    # cylinder count × valve count × spring force × peak velocity.
    # K5 baseline (1000cc I4) is the calibration point:
    #   oil_pump_power_w  = 500  → coefficient 0.50 W/cc
    #   valve_train_power = 250  → coefficient 0.25 W/cc
    # Alternator power is dominated by ELECTRICAL LOAD (lights, ECU,
    # ignition, accessories), not engine size — kept roughly flat
    # across displacement classes with a mild downscale for the
    # smallest commuter electrics (no quickshifter motor, no heated
    # grips, simpler ECU).
    #
    # Pre-fix the small-cc 4T branch hardcoded oil_pump=300, valve=150
    # — that's 60 % and 60 % of the K5 values applied to a 155 cc
    # engine that displaces 15 % of K5's volume. Net: parasitic
    # losses on a 155 cc R15 were 510 W out of 14 400 W peak power
    # (3.5 %), vs the physically-correct ~150 W (1.0 %). The extra
    # 360 W = 0.48 hp robbed from a small-cc bike's quarter-mile pull.
    parasitic = copy.deepcopy(base_config.parasitic)
    if spec.stroke_type == 2:
        # 2T: no valvetrain (port timing in cylinder walls), no oil
        # pump on Autolube/premix systems, possibly no water pump on
        # air-cooled vintage 2Ts.
        parasitic.valve_train_power_w = 0.0
        parasitic.oil_pump_power_w = 60.0  # micro premix pump
        if spec.cooling == "air":
            parasitic.water_pump_electric = True
    elif spec.displacement_cc:
        disp = float(spec.displacement_cc)
        # Linear scaling with K5 calibration. Floor at 30 / 20 W keeps
        # the smallest 100 cc cubs from having near-zero (which would
        # be physically wrong — an oil pump still has to overcome
        # spring + bearing drag at minimum).
        parasitic.oil_pump_power_w = max(30.0, 0.50 * disp)
        parasitic.valve_train_power_w = max(20.0, 0.25 * disp)
        # Alternator: K5 default 150 W. Small-cc commuters typically
        # 60-80 W, mid-size 80-120 W, litre and up 150 W.
        if disp < 300:
            parasitic.alternator_power_w = 60.0
        elif disp < 700:
            parasitic.alternator_power_w = 80.0
        elif disp < 1000:
            parasitic.alternator_power_w = 120.0
        # else: leave at K5 base default 150 W

    # ── Clutch: scale basket inertia with displacement ──────────────
    # Apr-24-PM kaizen: K5 default ``basket_inertia=0.010 kg.m^2`` is
    # a 1000 cc-I4 figure. Applied unchanged to a 155 cc R15 V3 single
    # it inflates effective mass at the wheel by ~21 kg in gear 1 --
    # a real ~0.5 s ET penalty. Reference K5/R1/Hayabusa hand-built
    # configs in ``defaults.py`` keep their original basket_inertia
    # values and are unaffected.
    clutch = copy.deepcopy(base_config.clutch)
    clutch.basket_inertia_kgm2 = _basket_inertia_from_spec(spec)
    clutch.basket_on_crankshaft = _clutch_on_crankshaft(spec)

    # Compose model name
    year_tag = ""
    if spec.year_from:
        year_tag = f" ({spec.year_from})"
        if spec.year_to and spec.year_to != spec.year_from:
            year_tag = f" ({spec.year_from}-{spec.year_to})"

    name = f"{spec.manufacturer} {spec.model_name}{year_tag}"

    # Auto-derive the category_tag for cluster-flavoured physics dispatch.
    # See motoquant.category_profiles.derive_category_tag — mirrors
    # scripts/sweep_with_clusters.py::cluster_for so benchmark grouping and
    # physics dispatch share one taxonomy.
    from ..category_profiles import derive_category_tag

    category_tag = derive_category_tag(
        manufacturer=spec.manufacturer,
        model_name=spec.model_name,
        displacement_cc=spec.displacement_cc,
        peak_power_hp=spec.peak_power_hp,
        stroke_type=spec.stroke_type,
        category=spec.category,
        cylinders=spec.cylinders,
    )

    return BikeConfig(
        name=name,
        category_tag=category_tag,
        engine=engine,
        chassis=chassis,
        drivetrain=drivetrain,
        tires=tires,
        aero=aero,
        # Retain all other sub-configs at defaults
        forced_induction=base_config.forced_induction,
        clutch=clutch,
        suspension=base_config.suspension,
        braking=base_config.braking,
        wheelie=base_config.wheelie,
        rider=base_config.rider,
        parasitic=parasitic,
        staging=staging,
        environment=base_config.environment,
    )


# ────────────────────────────────────────────────────────
# DB import
# ────────────────────────────────────────────────────────


# Confidence lost per intake-review flag (the validator charges 0.03 per
# warning; a flag is the same order of doubt).
REVIEW_FLAG_PENALTY = 0.03


def import_spec(
    db,  # MotoQuantDB
    spec: BikeSpec,
    validation_result: ValidationResult | None = None,
    dry_run: bool = False,
    review: IntakeReview | None = None,
) -> tuple[int, int] | None:
    """
    Import a BikeSpec into MotoQuantDB.

    Steps:
      1. Validate (if not already done)
      2. Automated intake review (``intake_review.review_spec``): a
         ``reject`` finding holds the bike back, each ``flag`` lowers the
         confidence by REVIEW_FLAG_PENALTY and is written to provenance
      3. Convert to BikeConfig via spec_to_bike_config()
      4. Upsert manufacturer + model + config
      5. Write per-field provenance records
      6. Return (model_id, config_id) or None if invalid / dry_run

    The review never changes the spec here: fixes are applied by the
    automated intake front-ends (``intake_review.review_intake``) before
    they call this, so the curated catalog imports exactly as it reseeds.

    Args:
        db:                MotoQuantDB instance (initialized)
        spec:              BikeSpec to import
        validation_result: Pre-computed result (skip re-validation if provided)
        dry_run:           If True, validate but don't write to DB
        review:            Pre-computed intake review (reviewed here if None)

    Returns:
        (model_id, config_id) on success, None on failure.
    """
    if validation_result is None:
        validation_result = validate_spec(spec)

    confidence = score_spec(spec, validation_result)
    validation_result.overall_confidence = confidence

    if not validation_result.is_valid:
        logger.warning(
            f"Skipping invalid spec: {spec.manufacturer} {spec.model_name} — "
            + "; ".join(validation_result.errors)
        )
        return None

    if review is None:
        review = review_spec(spec)
    if review.rejected:
        logger.warning(
            f"Held back by intake review: {spec.manufacturer} {spec.model_name} — "
            + "; ".join(f.message for f in review.findings if f.severity == "reject")
        )
        return None
    confidence = max(0.0, confidence - REVIEW_FLAG_PENALTY * len(review.flags))
    validation_result.overall_confidence = confidence

    if dry_run:
        logger.info(
            f"[DRY RUN] Would import: {spec.manufacturer} {spec.model_name} "
            f"(conf={confidence:.2f})"
        )
        return None

    try:
        config = spec_to_bike_config(spec)

        model_id, config_id = db.bikes.upsert_from_config(
            config=config,
            manufacturer_name=spec.manufacturer,
            model_code=spec.model_code,
            year_from=spec.year_from,
            year_to=spec.year_to,
            category=spec.category,
            source=spec.source_name,
            confidence=confidence,
            spec=spec,
        )

        # Write provenance records for each known field
        for field_name, field_conf in spec.field_confidence.items():
            try:
                db.bikes.add_provenance(
                    entity_id=config_id,
                    entity_type="bike_config",
                    field_path=f"scraped.{field_name}",
                    source_type=spec.source_name,
                    source_url=spec.source_url,
                    confidence=field_conf,
                    notes=f"Scraped at {spec.scraped_at}",
                )
            except Exception as e:
                logger.debug(f"Provenance write error for {field_name}: {e}")
        for finding in review.flags:
            try:
                db.bikes.add_provenance(
                    entity_id=config_id,
                    entity_type="bike_config",
                    field_path=f"review.{finding.field or 'spec'}",
                    source_type="intake_review",
                    source_url=spec.source_url,
                    confidence=confidence,
                    notes=f"{finding.code}: {finding.message}",
                )
            except Exception as e:
                logger.debug(f"Review provenance write error: {e}")

        logger.info(
            f"Imported: {spec.manufacturer} {spec.model_name} "
            f"→ model_id={model_id}, config_id={config_id} "
            f"(conf={confidence:.2f})"
        )
        return model_id, config_id

    except Exception as e:
        logger.error(f"Import failed for {spec.manufacturer} {spec.model_name}: {e}")
        return None


def import_batch(
    db,
    specs: list[BikeSpec],
    dry_run: bool = False,
    stop_on_error: bool = False,
    reviews: list[IntakeReview] | None = None,
) -> dict[str, int]:
    """
    Import a list of BikeSpec objects into the database.

    Delegates each spec to import_spec() so that callers (and tests) can
    monkeypatch import_spec without needing to replace the whole batch function.

    Returns summary counts:
        {"imported": N, "skipped_invalid": N, "held_back_review": N,
         "flagged_review": N, "errors": N, "dry_run": bool}

    ``reviews`` (aligned with ``specs``) supplies each spec's intake review,
    as ``intake_review.review_intake`` returns them in ``accepted_reviews``.
    ``held_back_review`` counts specs the automated intake review rejected;
    ``flagged_review`` counts imported specs that carry review flags.
    """
    imported = 0
    skipped = 0
    held_back = 0
    flagged = 0
    errors = 0

    for i, spec in enumerate(specs):
        result = validate_spec(spec)
        score = score_spec(spec, result)
        result.overall_confidence = score

        if not result.is_valid:
            logger.warning(
                f"Invalid: {spec.manufacturer} {spec.model_name} — "
                + "; ".join(result.errors)
            )
            skipped += 1
            continue

        # A review handed in by the intake front-end (review_intake) also
        # carries what reconciling the sources found; otherwise review here.
        review = reviews[i] if reviews is not None else review_spec(spec)
        if review.rejected:
            logger.warning(
                f"Held back by intake review: {spec.manufacturer} "
                f"{spec.model_name} — "
                + "; ".join(
                    f.message for f in review.findings if f.severity == "reject"
                )
            )
            held_back += 1
            continue
        flagged += bool(review.flags)

        try:
            ids = import_spec(db, spec, result, dry_run, review=review)
            if ids is None and not dry_run:
                # import_spec returns None on failure (invalid spec or DB error)
                errors += 1
                if stop_on_error:
                    break
            else:
                imported += 1
        except Exception as e:
            logger.error(f"Error importing {spec.manufacturer} {spec.model_name}: {e}")
            errors += 1
            if stop_on_error:
                raise

    return {
        "imported": imported,
        "skipped_invalid": skipped,
        "held_back_review": held_back,
        "flagged_review": flagged,
        "errors": errors,
        "dry_run": dry_run,
    }
