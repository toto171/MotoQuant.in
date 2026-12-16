"""
MotoQuant — Database Seeder
===========================
Migrate Phase 1 hardcoded defaults into the database.

Seeds:
  - 3 reference bikes (GSX-R 1000 K5, YZF-R1 4C8, Hayabusa Gen1)
  - Validation benchmarks for each
  - Sample tire entries
  - Sample performance parts (Indian market)
  - Provenance records for all seeded data
"""

from contextlib import contextmanager

from ..defaults import gsxr1000_k5, hayabusa_gen1, yzfr1_4c8
from .connection import MotoQuantDB


def seed_reference_bikes(db: MotoQuantDB):
    """Seed the 3 Phase 1 reference bikes with full provenance."""
    bikes = [
        {
            "factory": gsxr1000_k5,
            "manufacturer": "Suzuki",
            "model_code": "K5",
            "year_from": 2005,
            "year_to": 2006,
            "category": "sport",
            "validation_et": 9.97,
            "validation_trap": 230.0,
            "validation_source": "MotoQuant Phase 1 calibration (published magazine tests)",
            "confidence": 0.85,
        },
        {
            "factory": yzfr1_4c8,
            "manufacturer": "Yamaha",
            "model_code": "4C8",
            "year_from": 2007,
            "year_to": 2008,
            "category": "sport",
            "validation_et": 10.3,
            "validation_trap": 225.0,
            "validation_source": "MotoQuant Phase 1 calibration (published magazine tests)",
            "confidence": 0.80,
        },
        {
            "factory": hayabusa_gen1,
            "manufacturer": "Suzuki",
            "model_code": "Gen1",
            "year_from": 1999,
            "year_to": 2007,
            "category": "sport",
            "validation_et": 9.9,
            "validation_trap": 235.0,
            "validation_source": "MotoQuant Phase 1 calibration (published tests + drag results)",
            "confidence": 0.85,
        },
    ]

    for bike_info in bikes:
        config = bike_info["factory"]()

        model_id, config_id = db.bikes.upsert_from_config(
            config=config,
            manufacturer_name=bike_info["manufacturer"],
            model_code=bike_info["model_code"],
            year_from=bike_info["year_from"],
            year_to=bike_info["year_to"],
            category=bike_info["category"],
            source="spec_sheet",
            confidence=bike_info["confidence"],
        )

        # Set validation benchmark
        db.bikes.set_validation_benchmark(
            model_id=model_id,
            et_s=bike_info["validation_et"],
            trap_kmh=bike_info["validation_trap"],
            source=bike_info["validation_source"],
        )

        # Add provenance for key parameters
        critical_fields = [
            (
                "engine.dyno_curve",
                "estimation",
                0.70,
                "Synthetic curve from _synthetic_torque_curve(), calibrated to match published WHP",
            ),
            (
                "engine.displacement_cc",
                "manufacturer_spec",
                0.99,
                "From service manual",
            ),
            ("chassis.dry_mass_kg", "manufacturer_spec", 0.95, "Published dry weight"),
            (
                "drivetrain.gear_ratios",
                "manufacturer_spec",
                0.99,
                "From service manual",
            ),
            ("drivetrain.front_sprocket", "manufacturer_spec", 0.99, "Stock sprocket"),
            ("drivetrain.rear_sprocket", "manufacturer_spec", 0.99, "Stock sprocket"),
            (
                "tires.mu_peak",
                "estimation",
                0.60,
                "Estimated for sport radial on prepped surface; needs track validation",
            ),
            (
                "tires.pacejka_B",
                "estimation",
                0.50,
                "Generic sport tire Pacejka; high uncertainty",
            ),
            (
                "aero.cd",
                "estimation",
                0.55,
                "Estimated from frontal area and fairing type; CFD or wind tunnel needed",
            ),
            (
                "chassis.cog_height_mm",
                "estimation",
                0.50,
                "Estimated combined bike+rider CoG; very sensitive parameter",
            ),
        ]

        for field_path, source_type, confidence, notes in critical_fields:
            db.bikes.add_provenance(
                entity_id=config_id,
                field_path=field_path,
                source_type=source_type,
                confidence=confidence,
                entity_type="bike_config",
                notes=notes,
            )

    return len(bikes)


def seed_tire_library(db: MotoQuantDB) -> int:
    """
    Expanded tire library: ~30 tires covering all drag-relevant compounds,
    manufacturers, and positions. Includes full Pacejka coefficients,
    thermal model, Indian market pricing.

    Pacejka longitudinal Magic Formula:
        F = D * sin(C * arctan(B*slip - E*(B*slip - arctan(B*slip))))
    where D = mu_peak, C = shape, B = stiffness, E = curvature.

    Thermal model: grip = D * f(T), where f peaks at optimal_temp_c and
    declines toward reversion_temp_c above/below.
    """
    tires = [
        # ── MICHELIN ──────────────────────────────────────────────────────
        {
            "manufacturer": "Michelin",
            "model_name": "Power Cup 2",
            "size": "190/55ZR17",
            "compound": "race",
            "position": "rear",
            "mu_peak": 1.48,
            "mu_slide": 1.12,
            "pacejka_B": 11.5,
            "pacejka_C": 1.65,
            "pacejka_D": 1.48,
            "pacejka_E": -0.35,
            "optimal_temp_c": 68.0,
            "reversion_temp_c": 108.0,
            "thermal_conductivity": 0.20,
            "tread_mass_kg": 2.4,
            "specific_heat": 1700,
            "rolling_radius_m": 0.310,
            "mass_kg": 5.8,
            "inertia_kgm2": 0.52,
            "crr_base": 0.010,
            "crr_speed_coeff": 2.5e-5,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2.0e-9,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 21000,
            "available_india": 1,
            "confidence": 0.68,
        },
        {
            "manufacturer": "Michelin",
            "model_name": "Power Cup 2",
            "size": "120/70ZR17",
            "compound": "race",
            "position": "front",
            "mu_peak": 1.42,
            "mu_slide": 1.06,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.42,
            "pacejka_E": -0.48,
            "optimal_temp_c": 65.0,
            "reversion_temp_c": 105.0,
            "rolling_radius_m": 0.305,
            "mass_kg": 4.0,
            "inertia_kgm2": 0.35,
            "crr_base": 0.010,
            "recommended_psi": 33.0,
            "price_inr": 17500,
            "available_india": 1,
            "confidence": 0.65,
        },
        {
            "manufacturer": "Michelin",
            "model_name": "Power Slick 2",
            "size": "190/55ZR17",
            "compound": "drag_slick",
            "position": "rear",
            "mu_peak": 1.65,
            "mu_slide": 1.28,
            "pacejka_B": 13.5,
            "pacejka_C": 1.65,
            "pacejka_D": 1.65,
            "pacejka_E": -0.15,
            "optimal_temp_c": 85.0,
            "reversion_temp_c": 130.0,
            "thermal_conductivity": 0.22,
            "tread_mass_kg": 2.8,
            "specific_heat": 1650,
            "rolling_radius_m": 0.312,
            "mass_kg": 5.2,
            "inertia_kgm2": 0.48,
            "crr_base": 0.008,
            "crr_speed_coeff": 2.0e-5,
            "crr_temp_coeff": -0.0003,
            "growth_coeff": 2.5e-9,
            "construction": "radial",
            "recommended_psi": 26.0,
            "drag_pressure_psi": 18.0,
            "price_inr": 28000,
            "available_india": 0,
            "confidence": 0.75,
        },
        {
            "manufacturer": "Michelin",
            "model_name": "Pilot Power 3",
            "size": "190/55ZR17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.33,
            "mu_slide": 1.00,
            "pacejka_B": 9.5,
            "pacejka_C": 1.65,
            "pacejka_D": 1.33,
            "pacejka_E": -0.55,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 92.0,
            "rolling_radius_m": 0.310,
            "mass_kg": 6.1,
            "inertia_kgm2": 0.54,
            "crr_base": 0.012,
            "crr_speed_coeff": 3.0e-5,
            "growth_coeff": 1.8e-9,
            "construction": "radial",
            "recommended_psi": 36.0,
            "drag_pressure_psi": 28.0,
            "price_inr": 16000,
            "available_india": 1,
            "confidence": 0.60,
        },
        {
            "manufacturer": "Michelin",
            "model_name": "Road 6",
            "size": "190/55ZR17",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.20,
            "mu_slide": 0.90,
            "pacejka_B": 8.5,
            "pacejka_C": 1.65,
            "pacejka_D": 1.20,
            "pacejka_E": -0.65,
            "optimal_temp_c": 45.0,
            "reversion_temp_c": 85.0,
            "rolling_radius_m": 0.310,
            "mass_kg": 6.5,
            "inertia_kgm2": 0.57,
            "crr_base": 0.013,
            "crr_speed_coeff": 3.5e-5,
            "growth_coeff": 1.6e-9,
            "construction": "radial",
            "recommended_psi": 38.0,
            "drag_pressure_psi": 30.0,
            "price_inr": 13500,
            "available_india": 1,
            "confidence": 0.55,
        },
        # ── PIRELLI ───────────────────────────────────────────────────────
        {
            "manufacturer": "Pirelli",
            "model_name": "Diablo Supercorsa SC2",
            "size": "190/55ZR17",
            "compound": "race",
            "position": "rear",
            "mu_peak": 1.50,
            "mu_slide": 1.15,
            "pacejka_B": 11.5,
            "pacejka_C": 1.65,
            "pacejka_D": 1.50,
            "pacejka_E": -0.30,
            "optimal_temp_c": 75.0,
            "reversion_temp_c": 115.0,
            "thermal_conductivity": 0.21,
            "tread_mass_kg": 2.5,
            "specific_heat": 1680,
            "rolling_radius_m": 0.310,
            "mass_kg": 5.5,
            "inertia_kgm2": 0.50,
            "crr_base": 0.009,
            "crr_speed_coeff": 2.2e-5,
            "crr_temp_coeff": -0.00025,
            "growth_coeff": 2.2e-9,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 22.0,
            "price_inr": 25000,
            "available_india": 1,
            "confidence": 0.72,
        },
        {
            "manufacturer": "Pirelli",
            "model_name": "Diablo Supercorsa SC1",
            "size": "190/55ZR17",
            "compound": "race",
            "position": "rear",
            "mu_peak": 1.55,
            "mu_slide": 1.20,
            "pacejka_B": 12.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.55,
            "pacejka_E": -0.22,
            "optimal_temp_c": 80.0,
            "reversion_temp_c": 125.0,
            "thermal_conductivity": 0.22,
            "tread_mass_kg": 2.3,
            "specific_heat": 1650,
            "rolling_radius_m": 0.310,
            "mass_kg": 5.3,
            "inertia_kgm2": 0.49,
            "crr_base": 0.008,
            "crr_speed_coeff": 2.0e-5,
            "crr_temp_coeff": -0.0003,
            "growth_coeff": 2.3e-9,
            "construction": "radial",
            "recommended_psi": 28.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 27000,
            "available_india": 1,
            "confidence": 0.70,
        },
        {
            "manufacturer": "Pirelli",
            "model_name": "Diablo Rosso Corsa II",
            "size": "190/55ZR17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.38,
            "mu_slide": 1.04,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.38,
            "pacejka_E": -0.50,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 100.0,
            "rolling_radius_m": 0.310,
            "mass_kg": 6.0,
            "inertia_kgm2": 0.53,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.8e-5,
            "growth_coeff": 1.9e-9,
            "construction": "radial",
            "recommended_psi": 34.0,
            "drag_pressure_psi": 26.0,
            "price_inr": 19500,
            "available_india": 1,
            "confidence": 0.62,
        },
        {
            "manufacturer": "Pirelli",
            "model_name": "Diablo Supercorsa SC2",
            "size": "120/70ZR17",
            "compound": "race",
            "position": "front",
            "mu_peak": 1.45,
            "mu_slide": 1.08,
            "pacejka_B": 10.5,
            "pacejka_C": 1.65,
            "pacejka_D": 1.45,
            "pacejka_E": -0.40,
            "optimal_temp_c": 72.0,
            "reversion_temp_c": 112.0,
            "rolling_radius_m": 0.305,
            "mass_kg": 4.1,
            "inertia_kgm2": 0.36,
            "crr_base": 0.010,
            "recommended_psi": 32.0,
            "price_inr": 21000,
            "available_india": 1,
            "confidence": 0.68,
        },
        # ── BRIDGESTONE ───────────────────────────────────────────────────
        {
            "manufacturer": "Bridgestone",
            "model_name": "Battlax Racing R11",
            "size": "190/55ZR17",
            "compound": "race",
            "position": "rear",
            "mu_peak": 1.42,
            "mu_slide": 1.07,
            "pacejka_B": 10.5,
            "pacejka_C": 1.65,
            "pacejka_D": 1.42,
            "pacejka_E": -0.42,
            "optimal_temp_c": 65.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.19,
            "tread_mass_kg": 2.5,
            "specific_heat": 1710,
            "rolling_radius_m": 0.310,
            "mass_kg": 5.7,
            "inertia_kgm2": 0.51,
            "crr_base": 0.010,
            "crr_speed_coeff": 2.5e-5,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2.0e-9,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 20500,
            "available_india": 1,
            "confidence": 0.65,
        },
        {
            "manufacturer": "Bridgestone",
            "model_name": "Battlax Hypersport S22",
            "size": "190/55ZR17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.35,
            "mu_slide": 1.02,
            "pacejka_B": 9.8,
            "pacejka_C": 1.65,
            "pacejka_D": 1.35,
            "pacejka_E": -0.52,
            "optimal_temp_c": 58.0,
            "reversion_temp_c": 98.0,
            "rolling_radius_m": 0.310,
            "mass_kg": 6.2,
            "inertia_kgm2": 0.55,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.8e-5,
            "growth_coeff": 1.8e-9,
            "construction": "radial",
            "recommended_psi": 36.0,
            "drag_pressure_psi": 27.0,
            "price_inr": 17500,
            "available_india": 1,
            "confidence": 0.60,
        },
        {
            "manufacturer": "Bridgestone",
            "model_name": "Battlax RS11",
            "size": "190/50ZR17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.38,
            "mu_slide": 1.05,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.38,
            "pacejka_E": -0.50,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 100.0,
            "rolling_radius_m": 0.302,
            "mass_kg": 6.0,
            "inertia_kgm2": 0.55,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.8e-5,
            "growth_coeff": 2.0e-9,
            "construction": "radial",
            "recommended_psi": 36.0,
            "drag_pressure_psi": 26.0,
            "price_inr": 18000,
            "available_india": 1,
            "confidence": 0.60,
        },
        # ── DUNLOP ────────────────────────────────────────────────────────
        {
            "manufacturer": "Dunlop",
            "model_name": "Sportmax Q4",
            "size": "190/55ZR17",
            "compound": "race",
            "position": "rear",
            "mu_peak": 1.48,
            "mu_slide": 1.12,
            "pacejka_B": 11.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.48,
            "pacejka_E": -0.35,
            "optimal_temp_c": 72.0,
            "reversion_temp_c": 112.0,
            "thermal_conductivity": 0.20,
            "tread_mass_kg": 2.4,
            "specific_heat": 1690,
            "rolling_radius_m": 0.310,
            "mass_kg": 5.6,
            "inertia_kgm2": 0.51,
            "crr_base": 0.010,
            "crr_speed_coeff": 2.4e-5,
            "growth_coeff": 2.1e-9,
            "construction": "radial",
            "recommended_psi": 31.0,
            "drag_pressure_psi": 23.0,
            "price_inr": 20000,
            "available_india": 0,
            "confidence": 0.65,
        },
        {
            "manufacturer": "Dunlop",
            "model_name": "Drag Radial D212 GP Pro",
            "size": "190/55ZR17",
            "compound": "drag_dot",
            "position": "rear",
            "mu_peak": 1.58,
            "mu_slide": 1.22,
            "pacejka_B": 12.5,
            "pacejka_C": 1.65,
            "pacejka_D": 1.58,
            "pacejka_E": -0.18,
            "optimal_temp_c": 78.0,
            "reversion_temp_c": 120.0,
            "thermal_conductivity": 0.22,
            "tread_mass_kg": 2.6,
            "specific_heat": 1660,
            "rolling_radius_m": 0.311,
            "mass_kg": 5.4,
            "inertia_kgm2": 0.49,
            "crr_base": 0.009,
            "crr_speed_coeff": 2.1e-5,
            "crr_temp_coeff": -0.0003,
            "growth_coeff": 2.4e-9,
            "construction": "radial",
            "recommended_psi": 26.0,
            "drag_pressure_psi": 18.0,
            "price_inr": 32000,
            "available_india": 0,
            "confidence": 0.78,
            # Notes: DOT-legal drag tire, classified as drag_dot
        },
        {
            "manufacturer": "Dunlop",
            "model_name": "Roadsmart IV",
            "size": "190/55ZR17",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.22,
            "mu_slide": 0.92,
            "pacejka_B": 8.8,
            "pacejka_C": 1.65,
            "pacejka_D": 1.22,
            "pacejka_E": -0.63,
            "optimal_temp_c": 45.0,
            "reversion_temp_c": 82.0,
            "rolling_radius_m": 0.310,
            "mass_kg": 6.8,
            "inertia_kgm2": 0.58,
            "crr_base": 0.013,
            "crr_speed_coeff": 3.8e-5,
            "growth_coeff": 1.5e-9,
            "construction": "radial",
            "recommended_psi": 38.0,
            "price_inr": 12000,
            "available_india": 0,
            "confidence": 0.50,
        },
        # ── METZELER ──────────────────────────────────────────────────────
        {
            "manufacturer": "Metzeler",
            "model_name": "Racetec RR K2",
            "size": "190/55ZR17",
            "compound": "race",
            "position": "rear",
            "mu_peak": 1.46,
            "mu_slide": 1.10,
            "pacejka_B": 11.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.46,
            "pacejka_E": -0.38,
            "optimal_temp_c": 70.0,
            "reversion_temp_c": 110.0,
            "thermal_conductivity": 0.20,
            "tread_mass_kg": 2.5,
            "specific_heat": 1700,
            "rolling_radius_m": 0.310,
            "mass_kg": 5.7,
            "inertia_kgm2": 0.51,
            "crr_base": 0.010,
            "crr_speed_coeff": 2.5e-5,
            "growth_coeff": 2.0e-9,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 22.0,
            "price_inr": 22500,
            "available_india": 1,
            "confidence": 0.65,
        },
        {
            "manufacturer": "Metzeler",
            "model_name": "Sportec M9 RR",
            "size": "190/55ZR17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.36,
            "mu_slide": 1.03,
            "pacejka_B": 9.7,
            "pacejka_C": 1.65,
            "pacejka_D": 1.36,
            "pacejka_E": -0.53,
            "optimal_temp_c": 58.0,
            "reversion_temp_c": 97.0,
            "rolling_radius_m": 0.310,
            "mass_kg": 6.1,
            "inertia_kgm2": 0.54,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.8e-5,
            "growth_coeff": 1.85e-9,
            "construction": "radial",
            "recommended_psi": 35.0,
            "drag_pressure_psi": 27.0,
            "price_inr": 18000,
            "available_india": 1,
            "confidence": 0.58,
        },
        # ── CONTINENTAL ───────────────────────────────────────────────────
        {
            "manufacturer": "Continental",
            "model_name": "ContiTrack",
            "size": "190/55ZR17",
            "compound": "race",
            "position": "rear",
            "mu_peak": 1.44,
            "mu_slide": 1.09,
            "pacejka_B": 10.8,
            "pacejka_C": 1.65,
            "pacejka_D": 1.44,
            "pacejka_E": -0.40,
            "optimal_temp_c": 68.0,
            "reversion_temp_c": 108.0,
            "rolling_radius_m": 0.310,
            "mass_kg": 5.8,
            "inertia_kgm2": 0.52,
            "crr_base": 0.010,
            "crr_speed_coeff": 2.5e-5,
            "growth_coeff": 1.95e-9,
            "construction": "radial",
            "recommended_psi": 31.0,
            "drag_pressure_psi": 23.0,
            "price_inr": 19000,
            "available_india": 1,
            "confidence": 0.60,
        },
        # ── MRF ───────────────────────────────────────────────────────────
        {
            "manufacturer": "MRF",
            "model_name": "Revz FC1",
            "size": "190/50ZR17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.30,
            "mu_slide": 0.98,
            "pacejka_B": 9.5,
            "pacejka_C": 1.60,
            "pacejka_D": 1.30,
            "pacejka_E": -0.60,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 95.0,
            "thermal_conductivity": 0.18,
            "tread_mass_kg": 2.7,
            "specific_heat": 1750,
            "rolling_radius_m": 0.302,
            "mass_kg": 6.5,
            "inertia_kgm2": 0.58,
            "crr_base": 0.014,
            "crr_speed_coeff": 3.2e-5,
            "growth_coeff": 2.0e-9,
            "construction": "radial",
            "recommended_psi": 36.0,
            "drag_pressure_psi": 28.0,
            "price_inr": 8500,
            "available_india": 1,
            "confidence": 0.55,
        },
        {
            "manufacturer": "MRF",
            "model_name": "Revz FB",
            "size": "120/70ZR17",
            "compound": "sport",
            "position": "front",
            "mu_peak": 1.25,
            "mu_slide": 0.93,
            "pacejka_B": 8.5,
            "pacejka_C": 1.60,
            "pacejka_D": 1.25,
            "pacejka_E": -0.63,
            "optimal_temp_c": 50.0,
            "reversion_temp_c": 88.0,
            "rolling_radius_m": 0.305,
            "mass_kg": 4.5,
            "inertia_kgm2": 0.38,
            "crr_base": 0.013,
            "recommended_psi": 36.0,
            "price_inr": 7200,
            "available_india": 1,
            "confidence": 0.52,
        },
        {
            "manufacturer": "MRF",
            "model_name": "Revz EF1 Drag",
            "size": "190/50ZR17",
            "compound": "drag_dot",
            "position": "rear",
            # Indian drag-spec tire developed for ISDC events
            "mu_peak": 1.42,
            "mu_slide": 1.08,
            "pacejka_B": 12.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.42,
            "pacejka_E": -0.22,
            "optimal_temp_c": 75.0,
            "reversion_temp_c": 115.0,
            "thermal_conductivity": 0.20,
            "tread_mass_kg": 2.5,
            "specific_heat": 1680,
            "rolling_radius_m": 0.302,
            "mass_kg": 5.8,
            "inertia_kgm2": 0.52,
            "crr_base": 0.009,
            "crr_speed_coeff": 2.2e-5,
            "crr_temp_coeff": -0.0003,
            "growth_coeff": 2.3e-9,
            "construction": "radial",
            "recommended_psi": 26.0,
            "drag_pressure_psi": 18.0,
            "price_inr": 14500,
            "available_india": 1,
            "confidence": 0.72,
        },
        # ── CEAT ──────────────────────────────────────────────────────────
        {
            "manufacturer": "CEAT",
            "model_name": "Zoom Sport",
            "size": "190/55ZR17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.22,
            "mu_slide": 0.92,
            "pacejka_B": 9.0,
            "pacejka_C": 1.60,
            "pacejka_D": 1.22,
            "pacejka_E": -0.62,
            "optimal_temp_c": 50.0,
            "reversion_temp_c": 88.0,
            "rolling_radius_m": 0.310,
            "mass_kg": 6.8,
            "inertia_kgm2": 0.60,
            "crr_base": 0.015,
            "crr_speed_coeff": 3.5e-5,
            "growth_coeff": 1.7e-9,
            "construction": "radial",
            "recommended_psi": 38.0,
            "drag_pressure_psi": 30.0,
            "price_inr": 7800,
            "available_india": 1,
            "confidence": 0.50,
        },
        # ── MAXXIS ────────────────────────────────────────────────────────
        {
            "manufacturer": "Maxxis",
            "model_name": "Supermaxx Sport",
            "size": "190/55ZR17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.28,
            "mu_slide": 0.96,
            "pacejka_B": 9.2,
            "pacejka_C": 1.62,
            "pacejka_D": 1.28,
            "pacejka_E": -0.58,
            "optimal_temp_c": 52.0,
            "reversion_temp_c": 90.0,
            "rolling_radius_m": 0.310,
            "mass_kg": 6.6,
            "inertia_kgm2": 0.59,
            "crr_base": 0.014,
            "crr_speed_coeff": 3.3e-5,
            "growth_coeff": 1.8e-9,
            "construction": "radial",
            "recommended_psi": 38.0,
            "drag_pressure_psi": 30.0,
            "price_inr": 9500,
            "available_india": 1,
            "confidence": 0.52,
        },
        # ── PIRELLI 200 profile (Hayabusa / S1000RR) ──────────────────────
        {
            "manufacturer": "Pirelli",
            "model_name": "Diablo Supercorsa SP V4",
            "size": "200/55ZR17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.40,
            "mu_slide": 1.06,
            "pacejka_B": 10.2,
            "pacejka_C": 1.65,
            "pacejka_D": 1.40,
            "pacejka_E": -0.46,
            "optimal_temp_c": 62.0,
            "reversion_temp_c": 102.0,
            "thermal_conductivity": 0.20,
            "tread_mass_kg": 2.7,
            "specific_heat": 1690,
            "rolling_radius_m": 0.315,
            "mass_kg": 6.2,
            "inertia_kgm2": 0.56,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.7e-5,
            "growth_coeff": 2.0e-9,
            "construction": "radial",
            "recommended_psi": 33.0,
            "drag_pressure_psi": 25.0,
            "price_inr": 22000,
            "available_india": 1,
            "confidence": 0.63,
        },
        {
            "manufacturer": "Michelin",
            "model_name": "Power GP2",
            "size": "200/55ZR17",
            "compound": "race",
            "position": "rear",
            "mu_peak": 1.47,
            "mu_slide": 1.11,
            "pacejka_B": 11.2,
            "pacejka_C": 1.65,
            "pacejka_D": 1.47,
            "pacejka_E": -0.36,
            "optimal_temp_c": 70.0,
            "reversion_temp_c": 110.0,
            "rolling_radius_m": 0.315,
            "mass_kg": 6.0,
            "inertia_kgm2": 0.55,
            "crr_base": 0.010,
            "crr_speed_coeff": 2.4e-5,
            "growth_coeff": 2.1e-9,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 22.0,
            "price_inr": 23500,
            "available_india": 1,
            "confidence": 0.66,
        },
        # ── DRAG SLICK (trued slick — not DOT-legal) ──────────────────────
        {
            "manufacturer": "Mickey Thompson",
            "model_name": "ET Street SS 29.0x10.5R18",
            "size": "295/35R18",
            "compound": "drag_slick",
            "position": "rear",
            # Used on open drag events / dyno pulls only
            "mu_peak": 1.72,
            "mu_slide": 1.35,
            "pacejka_B": 14.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.72,
            "pacejka_E": -0.10,
            "optimal_temp_c": 95.0,
            "reversion_temp_c": 145.0,
            "thermal_conductivity": 0.24,
            "tread_mass_kg": 3.5,
            "specific_heat": 1600,
            "rolling_radius_m": 0.335,
            "mass_kg": 7.2,
            "inertia_kgm2": 0.72,
            "crr_base": 0.007,
            "crr_speed_coeff": 1.8e-5,
            "crr_temp_coeff": -0.0004,
            "growth_coeff": 3.5e-9,
            "construction": "bias_ply",
            "recommended_psi": 20.0,
            "drag_pressure_psi": 12.0,
            "price_inr": 95000,
            "available_india": 0,
            "confidence": 0.80,
        },
        {
            "manufacturer": "Shinko",
            "model_name": "Stealth R265 Drag",
            "size": "180/55ZR17",
            "compound": "drag_dot",
            "position": "rear",
            "mu_peak": 1.55,
            "mu_slide": 1.20,
            "pacejka_B": 12.5,
            "pacejka_C": 1.65,
            "pacejka_D": 1.55,
            "pacejka_E": -0.16,
            "optimal_temp_c": 80.0,
            "reversion_temp_c": 120.0,
            "thermal_conductivity": 0.21,
            "tread_mass_kg": 2.4,
            "specific_heat": 1670,
            "rolling_radius_m": 0.307,
            "mass_kg": 5.4,
            "inertia_kgm2": 0.49,
            "crr_base": 0.009,
            "crr_speed_coeff": 2.0e-5,
            "crr_temp_coeff": -0.0003,
            "growth_coeff": 2.5e-9,
            "construction": "radial",
            "recommended_psi": 26.0,
            "drag_pressure_psi": 17.0,
            "price_inr": 45000,
            "available_india": 0,
            "confidence": 0.73,
        },
        # ── STREET/SPORT-TOURING EXPANSION ────────────────────────────────
        {
            "manufacturer": "Michelin",
            "model_name": "Pilot Street 2",
            "size": "180/55ZR17",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.18,
            "mu_slide": 0.88,
            "pacejka_B": 8.2,
            "pacejka_C": 1.63,
            "pacejka_D": 1.18,
            "pacejka_E": -0.68,
            "optimal_temp_c": 42.0,
            "reversion_temp_c": 80.0,
            "rolling_radius_m": 0.307,
            "mass_kg": 6.2,
            "inertia_kgm2": 0.55,
            "crr_base": 0.014,
            "crr_speed_coeff": 3.6e-5,
            "growth_coeff": 1.5e-9,
            "construction": "radial",
            "recommended_psi": 40.0,
            "drag_pressure_psi": 32.0,
            "price_inr": 12500,
            "available_india": 1,
            "confidence": 0.58,
        },
        {
            "manufacturer": "Michelin",
            "model_name": "Pilot Street 2",
            "size": "120/70ZR17",
            "compound": "street",
            "position": "front",
            "mu_peak": 1.15,
            "mu_slide": 0.85,
            "pacejka_B": 8.0,
            "pacejka_C": 1.63,
            "pacejka_D": 1.15,
            "pacejka_E": -0.70,
            "optimal_temp_c": 40.0,
            "reversion_temp_c": 78.0,
            "rolling_radius_m": 0.305,
            "mass_kg": 4.2,
            "inertia_kgm2": 0.37,
            "crr_base": 0.013,
            "recommended_psi": 42.0,
            "price_inr": 10800,
            "available_india": 1,
            "confidence": 0.56,
        },
        {
            "manufacturer": "Pirelli",
            "model_name": "Angel GT II",
            "size": "190/55ZR17",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.25,
            "mu_slide": 0.93,
            "pacejka_B": 8.8,
            "pacejka_C": 1.64,
            "pacejka_D": 1.25,
            "pacejka_E": -0.62,
            "optimal_temp_c": 48.0,
            "reversion_temp_c": 88.0,
            "rolling_radius_m": 0.310,
            "mass_kg": 6.4,
            "inertia_kgm2": 0.57,
            "crr_base": 0.012,
            "crr_speed_coeff": 3.2e-5,
            "growth_coeff": 1.6e-9,
            "construction": "radial",
            "recommended_psi": 38.0,
            "drag_pressure_psi": 30.0,
            "price_inr": 14200,
            "available_india": 1,
            "confidence": 0.59,
        },
        {
            "manufacturer": "Bridgestone",
            "model_name": "Battlax T32",
            "size": "190/55ZR17",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.23,
            "mu_slide": 0.91,
            "pacejka_B": 8.6,
            "pacejka_C": 1.63,
            "pacejka_D": 1.23,
            "pacejka_E": -0.64,
            "optimal_temp_c": 46.0,
            "reversion_temp_c": 86.0,
            "rolling_radius_m": 0.310,
            "mass_kg": 6.3,
            "inertia_kgm2": 0.56,
            "crr_base": 0.013,
            "crr_speed_coeff": 3.4e-5,
            "growth_coeff": 1.7e-9,
            "construction": "radial",
            "recommended_psi": 38.0,
            "drag_pressure_psi": 31.0,
            "price_inr": 13800,
            "available_india": 1,
            "confidence": 0.57,
        },
        {
            "manufacturer": "Continental",
            "model_name": "ContiRoad Attack 4",
            "size": "190/55ZR17",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.26,
            "mu_slide": 0.94,
            "pacejka_B": 8.9,
            "pacejka_C": 1.64,
            "pacejka_D": 1.26,
            "pacejka_E": -0.61,
            "optimal_temp_c": 49.0,
            "reversion_temp_c": 89.0,
            "rolling_radius_m": 0.310,
            "mass_kg": 6.5,
            "inertia_kgm2": 0.58,
            "crr_base": 0.012,
            "crr_speed_coeff": 3.3e-5,
            "growth_coeff": 1.6e-9,
            "construction": "radial",
            "recommended_psi": 37.0,
            "drag_pressure_psi": 29.0,
            "price_inr": 14500,
            "available_india": 1,
            "confidence": 0.60,
        },
        {
            "manufacturer": "Dunlop",
            "model_name": "Roadsmart III",
            "size": "180/55ZR17",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.21,
            "mu_slide": 0.90,
            "pacejka_B": 8.4,
            "pacejka_C": 1.62,
            "pacejka_D": 1.21,
            "pacejka_E": -0.66,
            "optimal_temp_c": 44.0,
            "reversion_temp_c": 84.0,
            "rolling_radius_m": 0.307,
            "mass_kg": 6.1,
            "inertia_kgm2": 0.54,
            "crr_base": 0.013,
            "crr_speed_coeff": 3.5e-5,
            "growth_coeff": 1.6e-9,
            "construction": "radial",
            "recommended_psi": 39.0,
            "drag_pressure_psi": 31.0,
            "price_inr": 11500,
            "available_india": 0,
            "confidence": 0.53,
        },
        {
            "manufacturer": "Metzeler",
            "model_name": "Roadtec 01 SE",
            "size": "190/55ZR17",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.24,
            "mu_slide": 0.92,
            "pacejka_B": 8.7,
            "pacejka_C": 1.63,
            "pacejka_D": 1.24,
            "pacejka_E": -0.63,
            "optimal_temp_c": 47.0,
            "reversion_temp_c": 87.0,
            "rolling_radius_m": 0.310,
            "mass_kg": 6.4,
            "inertia_kgm2": 0.57,
            "crr_base": 0.013,
            "crr_speed_coeff": 3.3e-5,
            "growth_coeff": 1.65e-9,
            "construction": "radial",
            "recommended_psi": 38.0,
            "drag_pressure_psi": 30.0,
            "price_inr": 13200,
            "available_india": 1,
            "confidence": 0.56,
        },
        {
            "manufacturer": "MRF",
            "model_name": "Zapper-C",
            "size": "130/70-17",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.10,
            "mu_slide": 0.82,
            "pacejka_B": 7.8,
            "pacejka_C": 1.60,
            "pacejka_D": 1.10,
            "pacejka_E": -0.72,
            "optimal_temp_c": 40.0,
            "reversion_temp_c": 76.0,
            "rolling_radius_m": 0.298,
            "mass_kg": 5.8,
            "inertia_kgm2": 0.52,
            "crr_base": 0.016,
            "crr_speed_coeff": 3.8e-5,
            "growth_coeff": 1.4e-9,
            "construction": "radial",
            "recommended_psi": 42.0,
            "drag_pressure_psi": 34.0,
            "price_inr": 4500,
            "available_india": 1,
            "confidence": 0.54,
        },
        {
            "manufacturer": "MRF",
            "model_name": "Masseter",
            "size": "130/70-17",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.12,
            "mu_slide": 0.84,
            "pacejka_B": 7.9,
            "pacejka_C": 1.60,
            "pacejka_D": 1.12,
            "pacejka_E": -0.71,
            "optimal_temp_c": 41.0,
            "reversion_temp_c": 77.0,
            "rolling_radius_m": 0.298,
            "mass_kg": 5.9,
            "inertia_kgm2": 0.53,
            "crr_base": 0.015,
            "crr_speed_coeff": 3.7e-5,
            "growth_coeff": 1.45e-9,
            "construction": "radial",
            "recommended_psi": 41.0,
            "drag_pressure_psi": 33.0,
            "price_inr": 5200,
            "available_india": 1,
            "confidence": 0.56,
        },
        {
            "manufacturer": "CEAT",
            "model_name": "Zoom Rad X1",
            "size": "160/60ZR17",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.16,
            "mu_slide": 0.87,
            "pacejka_B": 8.1,
            "pacejka_C": 1.61,
            "pacejka_D": 1.16,
            "pacejka_E": -0.69,
            "optimal_temp_c": 43.0,
            "reversion_temp_c": 81.0,
            "rolling_radius_m": 0.303,
            "mass_kg": 5.5,
            "inertia_kgm2": 0.50,
            "crr_base": 0.014,
            "crr_speed_coeff": 3.5e-5,
            "growth_coeff": 1.5e-9,
            "construction": "radial",
            "recommended_psi": 40.0,
            "drag_pressure_psi": 32.0,
            "price_inr": 6800,
            "available_india": 1,
            "confidence": 0.55,
        },
        # ── OEM SPORT FITMENTS ────────────────────────────────────────────
        {
            "manufacturer": "Pirelli",
            "model_name": "Diablo Rosso IV",
            "size": "120/70ZR17",
            "compound": "sport",
            "position": "front",
            "mu_peak": 1.32,
            "mu_slide": 0.99,
            "pacejka_B": 9.7,
            "pacejka_C": 1.65,
            "pacejka_D": 1.32,
            "pacejka_E": -0.52,
            "optimal_temp_c": 58.0,
            "reversion_temp_c": 98.0,
            "rolling_radius_m": 0.305,
            "mass_kg": 4.3,
            "inertia_kgm2": 0.38,
            "crr_base": 0.011,
            "recommended_psi": 35.0,
            "price_inr": 13500,
            "available_india": 1,
            "confidence": 0.61,
        },
        {
            "manufacturer": "Pirelli",
            "model_name": "Diablo Rosso IV",
            "size": "200/55ZR17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.40,
            "mu_slide": 1.06,
            "pacejka_B": 10.2,
            "pacejka_C": 1.65,
            "pacejka_D": 1.40,
            "pacejka_E": -0.46,
            "optimal_temp_c": 62.0,
            "reversion_temp_c": 102.0,
            "rolling_radius_m": 0.315,
            "mass_kg": 6.2,
            "inertia_kgm2": 0.56,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.7e-5,
            "growth_coeff": 2.0e-9,
            "construction": "radial",
            "recommended_psi": 33.0,
            "drag_pressure_psi": 25.0,
            "price_inr": 19500,
            "available_india": 1,
            "confidence": 0.62,
        },
        {
            "manufacturer": "Bridgestone",
            "model_name": "Battlax Hypersport S23",
            "size": "120/70ZR17",
            "compound": "sport",
            "position": "front",
            "mu_peak": 1.36,
            "mu_slide": 1.03,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.36,
            "pacejka_E": -0.50,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 100.0,
            "rolling_radius_m": 0.305,
            "mass_kg": 4.2,
            "inertia_kgm2": 0.37,
            "crr_base": 0.011,
            "recommended_psi": 36.0,
            "price_inr": 12800,
            "available_india": 1,
            "confidence": 0.59,
        },
        {
            "manufacturer": "Bridgestone",
            "model_name": "Battlax Hypersport S23",
            "size": "190/50ZR17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.39,
            "mu_slide": 1.05,
            "pacejka_B": 10.1,
            "pacejka_C": 1.65,
            "pacejka_D": 1.39,
            "pacejka_E": -0.48,
            "optimal_temp_c": 61.0,
            "reversion_temp_c": 101.0,
            "rolling_radius_m": 0.302,
            "mass_kg": 6.1,
            "inertia_kgm2": 0.54,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.8e-5,
            "growth_coeff": 1.9e-9,
            "construction": "radial",
            "recommended_psi": 35.0,
            "drag_pressure_psi": 26.0,
            "price_inr": 18500,
            "available_india": 1,
            "confidence": 0.60,
        },
        {
            "manufacturer": "Dunlop",
            "model_name": "Sportmax GPR-300",
            "size": "110/70R17",
            "compound": "sport",
            "position": "front",
            "mu_peak": 1.28,
            "mu_slide": 0.96,
            "pacejka_B": 9.2,
            "pacejka_C": 1.64,
            "pacejka_D": 1.28,
            "pacejka_E": -0.58,
            "optimal_temp_c": 54.0,
            "reversion_temp_c": 94.0,
            "rolling_radius_m": 0.303,
            "mass_kg": 3.8,
            "inertia_kgm2": 0.34,
            "crr_base": 0.012,
            "recommended_psi": 38.0,
            "price_inr": 10200,
            "available_india": 1,
            "confidence": 0.54,
        },
        {
            "manufacturer": "Dunlop",
            "model_name": "Sportmax GPR-300",
            "size": "150/60R17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.32,
            "mu_slide": 0.99,
            "pacejka_B": 9.5,
            "pacejka_C": 1.64,
            "pacejka_D": 1.32,
            "pacejka_E": -0.54,
            "optimal_temp_c": 56.0,
            "reversion_temp_c": 96.0,
            "rolling_radius_m": 0.300,
            "mass_kg": 5.2,
            "inertia_kgm2": 0.47,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.9e-5,
            "growth_coeff": 1.8e-9,
            "construction": "radial",
            "recommended_psi": 37.0,
            "drag_pressure_psi": 28.0,
            "price_inr": 11500,
            "available_india": 1,
            "confidence": 0.55,
        },
        {
            "manufacturer": "Michelin",
            "model_name": "Power GP2",
            "size": "120/70ZR17",
            "compound": "sport",
            "position": "front",
            "mu_peak": 1.30,
            "mu_slide": 0.98,
            "pacejka_B": 9.4,
            "pacejka_C": 1.65,
            "pacejka_D": 1.30,
            "pacejka_E": -0.56,
            "optimal_temp_c": 56.0,
            "reversion_temp_c": 96.0,
            "rolling_radius_m": 0.305,
            "mass_kg": 4.1,
            "inertia_kgm2": 0.36,
            "crr_base": 0.011,
            "recommended_psi": 35.0,
            "price_inr": 12500,
            "available_india": 1,
            "confidence": 0.58,
        },
        {
            "manufacturer": "Continental",
            "model_name": "ContiSportAttack 4",
            "size": "120/70ZR17",
            "compound": "sport",
            "position": "front",
            "mu_peak": 1.33,
            "mu_slide": 1.00,
            "pacejka_B": 9.6,
            "pacejka_C": 1.65,
            "pacejka_D": 1.33,
            "pacejka_E": -0.54,
            "optimal_temp_c": 58.0,
            "reversion_temp_c": 98.0,
            "rolling_radius_m": 0.305,
            "mass_kg": 4.2,
            "inertia_kgm2": 0.37,
            "crr_base": 0.011,
            "recommended_psi": 35.0,
            "price_inr": 13200,
            "available_india": 1,
            "confidence": 0.59,
        },
        {
            "manufacturer": "Continental",
            "model_name": "ContiSportAttack 4",
            "size": "190/55ZR17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.37,
            "mu_slide": 1.04,
            "pacejka_B": 9.9,
            "pacejka_C": 1.65,
            "pacejka_D": 1.37,
            "pacejka_E": -0.51,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 100.0,
            "rolling_radius_m": 0.310,
            "mass_kg": 6.0,
            "inertia_kgm2": 0.53,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.8e-5,
            "growth_coeff": 1.9e-9,
            "construction": "radial",
            "recommended_psi": 35.0,
            "drag_pressure_psi": 27.0,
            "price_inr": 18800,
            "available_india": 1,
            "confidence": 0.60,
        },
        # ── RACE/TRACK EXPANSION ──────────────────────────────────────────
        {
            "manufacturer": "Pirelli",
            "model_name": "Diablo Superbike SC1",
            "size": "120/70ZR17",
            "compound": "race",
            "position": "front",
            "mu_peak": 1.50,
            "mu_slide": 1.14,
            "pacejka_B": 11.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.50,
            "pacejka_E": -0.32,
            "optimal_temp_c": 78.0,
            "reversion_temp_c": 118.0,
            "rolling_radius_m": 0.305,
            "mass_kg": 4.2,
            "inertia_kgm2": 0.37,
            "crr_base": 0.009,
            "recommended_psi": 30.0,
            "price_inr": 19500,
            "available_india": 1,
            "confidence": 0.68,
        },
        {
            "manufacturer": "Pirelli",
            "model_name": "Diablo Superbike SC2",
            "size": "200/60ZR17",
            "compound": "race",
            "position": "rear",
            "mu_peak": 1.52,
            "mu_slide": 1.16,
            "pacejka_B": 11.6,
            "pacejka_C": 1.65,
            "pacejka_D": 1.52,
            "pacejka_E": -0.28,
            "optimal_temp_c": 76.0,
            "reversion_temp_c": 116.0,
            "thermal_conductivity": 0.21,
            "tread_mass_kg": 2.8,
            "specific_heat": 1675,
            "rolling_radius_m": 0.317,
            "mass_kg": 6.8,
            "inertia_kgm2": 0.62,
            "crr_base": 0.009,
            "crr_speed_coeff": 2.1e-5,
            "crr_temp_coeff": -0.0003,
            "growth_coeff": 2.4e-9,
            "construction": "radial",
            "recommended_psi": 28.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 26500,
            "available_india": 1,
            "confidence": 0.71,
        },
        {
            "manufacturer": "Dunlop",
            "model_name": "Sportmax GP-A Pro",
            "size": "120/70ZR17",
            "compound": "race",
            "position": "front",
            "mu_peak": 1.48,
            "mu_slide": 1.12,
            "pacejka_B": 10.9,
            "pacejka_C": 1.65,
            "pacejka_D": 1.48,
            "pacejka_E": -0.36,
            "optimal_temp_c": 74.0,
            "reversion_temp_c": 114.0,
            "rolling_radius_m": 0.305,
            "mass_kg": 4.0,
            "inertia_kgm2": 0.35,
            "crr_base": 0.009,
            "recommended_psi": 31.0,
            "price_inr": 18500,
            "available_india": 0,
            "confidence": 0.66,
        },
        {
            "manufacturer": "Dunlop",
            "model_name": "Sportmax GP-A Pro",
            "size": "200/55ZR17",
            "compound": "race",
            "position": "rear",
            "mu_peak": 1.50,
            "mu_slide": 1.14,
            "pacejka_B": 11.3,
            "pacejka_C": 1.65,
            "pacejka_D": 1.50,
            "pacejka_E": -0.32,
            "optimal_temp_c": 72.0,
            "reversion_temp_c": 112.0,
            "thermal_conductivity": 0.20,
            "tread_mass_kg": 2.4,
            "specific_heat": 1695,
            "rolling_radius_m": 0.310,
            "mass_kg": 5.7,
            "inertia_kgm2": 0.51,
            "crr_base": 0.009,
            "crr_speed_coeff": 2.2e-5,
            "crr_temp_coeff": -0.0003,
            "growth_coeff": 2.2e-9,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 22.0,
            "price_inr": 22000,
            "available_india": 0,
            "confidence": 0.68,
        },
        {
            "manufacturer": "Bridgestone",
            "model_name": "Battlax V02",
            "size": "190/650R17",
            "compound": "race",
            "position": "rear",
            "mu_peak": 1.58,
            "mu_slide": 1.22,
            "pacejka_B": 12.2,
            "pacejka_C": 1.65,
            "pacejka_D": 1.58,
            "pacejka_E": -0.20,
            "optimal_temp_c": 82.0,
            "reversion_temp_c": 122.0,
            "thermal_conductivity": 0.22,
            "tread_mass_kg": 2.6,
            "specific_heat": 1660,
            "rolling_radius_m": 0.312,
            "mass_kg": 5.6,
            "inertia_kgm2": 0.50,
            "crr_base": 0.008,
            "crr_speed_coeff": 2.0e-5,
            "crr_temp_coeff": -0.0003,
            "growth_coeff": 2.5e-9,
            "construction": "radial",
            "recommended_psi": 28.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 24500,
            "available_india": 1,
            "confidence": 0.69,
        },
        {
            "manufacturer": "Metzeler",
            "model_name": "Racetec RR K3",
            "size": "120/70ZR17",
            "compound": "race",
            "position": "front",
            "mu_peak": 1.44,
            "mu_slide": 1.09,
            "pacejka_B": 10.7,
            "pacejka_C": 1.65,
            "pacejka_D": 1.44,
            "pacejka_E": -0.41,
            "optimal_temp_c": 70.0,
            "reversion_temp_c": 110.0,
            "rolling_radius_m": 0.305,
            "mass_kg": 4.0,
            "inertia_kgm2": 0.35,
            "crr_base": 0.010,
            "recommended_psi": 31.0,
            "price_inr": 18000,
            "available_india": 1,
            "confidence": 0.64,
        },
        {
            "manufacturer": "Metzeler",
            "model_name": "Racetec RR K3",
            "size": "200/55ZR17",
            "compound": "race",
            "position": "rear",
            "mu_peak": 1.48,
            "mu_slide": 1.12,
            "pacejka_B": 11.1,
            "pacejka_C": 1.65,
            "pacejka_D": 1.48,
            "pacejka_E": -0.35,
            "optimal_temp_c": 71.0,
            "reversion_temp_c": 111.0,
            "thermal_conductivity": 0.20,
            "tread_mass_kg": 2.5,
            "specific_heat": 1700,
            "rolling_radius_m": 0.315,
            "mass_kg": 6.0,
            "inertia_kgm2": 0.54,
            "crr_base": 0.010,
            "crr_speed_coeff": 2.4e-5,
            "growth_coeff": 2.1e-9,
            "construction": "radial",
            "recommended_psi": 29.0,
            "drag_pressure_psi": 21.0,
            "price_inr": 21500,
            "available_india": 1,
            "confidence": 0.66,
        },
        # ── DRAG-SPECIFIC EXPANSION ────────────────────────────────────────
        {
            "manufacturer": "Mickey Thompson",
            "model_name": "ET Drag R",
            "size": "26x10.5R15",
            "compound": "drag_slick",
            "position": "rear",
            "mu_peak": 1.75,
            "mu_slide": 1.38,
            "pacejka_B": 14.5,
            "pacejka_C": 1.65,
            "pacejka_D": 1.75,
            "pacejka_E": -0.08,
            "optimal_temp_c": 98.0,
            "reversion_temp_c": 148.0,
            "thermal_conductivity": 0.25,
            "tread_mass_kg": 3.8,
            "specific_heat": 1590,
            "rolling_radius_m": 0.338,
            "mass_kg": 7.5,
            "inertia_kgm2": 0.75,
            "crr_base": 0.006,
            "crr_speed_coeff": 1.6e-5,
            "crr_temp_coeff": -0.0005,
            "growth_coeff": 3.8e-9,
            "construction": "bias_ply",
            "recommended_psi": 18.0,
            "drag_pressure_psi": 10.0,
            "price_inr": 98000,
            "available_india": 0,
            "confidence": 0.82,
        },
        {
            "manufacturer": "Hoosier",
            "model_name": "Quick Time Pro DOT",
            "size": "26x8.5R15",
            "compound": "drag_dot",
            "position": "rear",
            "mu_peak": 1.62,
            "mu_slide": 1.26,
            "pacejka_B": 13.2,
            "pacejka_C": 1.65,
            "pacejka_D": 1.62,
            "pacejka_E": -0.12,
            "optimal_temp_c": 86.0,
            "reversion_temp_c": 126.0,
            "thermal_conductivity": 0.23,
            "tread_mass_kg": 2.8,
            "specific_heat": 1655,
            "rolling_radius_m": 0.330,
            "mass_kg": 6.2,
            "inertia_kgm2": 0.62,
            "crr_base": 0.008,
            "crr_speed_coeff": 1.9e-5,
            "crr_temp_coeff": -0.0004,
            "growth_coeff": 2.8e-9,
            "construction": "radial",
            "recommended_psi": 24.0,
            "drag_pressure_psi": 16.0,
            "price_inr": 72000,
            "available_india": 0,
            "confidence": 0.76,
        },
        {
            "manufacturer": "M/T",
            "model_name": "Pro Bracket Radial",
            "size": "275/60R15",
            "compound": "drag_dot",
            "position": "rear",
            "mu_peak": 1.60,
            "mu_slide": 1.24,
            "pacejka_B": 13.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.60,
            "pacejka_E": -0.14,
            "optimal_temp_c": 84.0,
            "reversion_temp_c": 124.0,
            "thermal_conductivity": 0.23,
            "tread_mass_kg": 2.7,
            "specific_heat": 1660,
            "rolling_radius_m": 0.328,
            "mass_kg": 6.0,
            "inertia_kgm2": 0.60,
            "crr_base": 0.008,
            "crr_speed_coeff": 1.9e-5,
            "crr_temp_coeff": -0.0004,
            "growth_coeff": 2.7e-9,
            "construction": "radial",
            "recommended_psi": 25.0,
            "drag_pressure_psi": 17.0,
            "price_inr": 68000,
            "available_india": 0,
            "confidence": 0.74,
        },
        {
            "manufacturer": "Avon",
            "model_name": "Cobra Chrome",
            "size": "180/55ZR18",
            "compound": "drag_dot",
            "position": "rear",
            "mu_peak": 1.52,
            "mu_slide": 1.18,
            "pacejka_B": 12.3,
            "pacejka_C": 1.65,
            "pacejka_D": 1.52,
            "pacejka_E": -0.25,
            "optimal_temp_c": 80.0,
            "reversion_temp_c": 120.0,
            "thermal_conductivity": 0.21,
            "tread_mass_kg": 2.5,
            "specific_heat": 1675,
            "rolling_radius_m": 0.312,
            "mass_kg": 5.5,
            "inertia_kgm2": 0.50,
            "crr_base": 0.009,
            "crr_speed_coeff": 2.1e-5,
            "crr_temp_coeff": -0.0003,
            "growth_coeff": 2.3e-9,
            "construction": "radial",
            "recommended_psi": 27.0,
            "drag_pressure_psi": 19.0,
            "price_inr": 48000,
            "available_india": 1,
            "confidence": 0.72,
        },
        # ── SMALL-BIKE TIRES (150–400cc Indian market) ─────────────────────
        {
            "manufacturer": "Michelin",
            "model_name": "Pilot Street",
            "size": "100/80-17",
            "compound": "street",
            "position": "front",
            "mu_peak": 1.08,
            "mu_slide": 0.80,
            "pacejka_B": 7.8,
            "pacejka_C": 1.60,
            "pacejka_D": 1.08,
            "pacejka_E": -0.74,
            "optimal_temp_c": 38.0,
            "reversion_temp_c": 74.0,
            "rolling_radius_m": 0.293,
            "mass_kg": 3.2,
            "inertia_kgm2": 0.28,
            "crr_base": 0.016,
            "recommended_psi": 44.0,
            "price_inr": 6500,
            "available_india": 0,
            "confidence": 0.52,
        },
        {
            "manufacturer": "Michelin",
            "model_name": "Pilot Street",
            "size": "130/70-17",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.13,
            "mu_slide": 0.84,
            "pacejka_B": 8.0,
            "pacejka_C": 1.60,
            "pacejka_D": 1.13,
            "pacejka_E": -0.73,
            "optimal_temp_c": 41.0,
            "reversion_temp_c": 77.0,
            "rolling_radius_m": 0.298,
            "mass_kg": 5.5,
            "inertia_kgm2": 0.49,
            "crr_base": 0.015,
            "crr_speed_coeff": 3.6e-5,
            "growth_coeff": 1.4e-9,
            "construction": "radial",
            "recommended_psi": 42.0,
            "drag_pressure_psi": 34.0,
            "price_inr": 7200,
            "available_india": 0,
            "confidence": 0.53,
        },
        {
            "manufacturer": "Pirelli",
            "model_name": "Diablo Rosso Sport",
            "size": "100/80-17",
            "compound": "sport",
            "position": "front",
            "mu_peak": 1.22,
            "mu_slide": 0.92,
            "pacejka_B": 8.8,
            "pacejka_C": 1.62,
            "pacejka_D": 1.22,
            "pacejka_E": -0.65,
            "optimal_temp_c": 50.0,
            "reversion_temp_c": 90.0,
            "rolling_radius_m": 0.293,
            "mass_kg": 3.3,
            "inertia_kgm2": 0.29,
            "crr_base": 0.014,
            "recommended_psi": 40.0,
            "price_inr": 7800,
            "available_india": 1,
            "confidence": 0.55,
        },
        {
            "manufacturer": "Pirelli",
            "model_name": "Diablo Rosso Sport",
            "size": "140/70-17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.29,
            "mu_slide": 0.97,
            "pacejka_B": 9.3,
            "pacejka_C": 1.63,
            "pacejka_D": 1.29,
            "pacejka_E": -0.59,
            "optimal_temp_c": 54.0,
            "reversion_temp_c": 94.0,
            "rolling_radius_m": 0.299,
            "mass_kg": 5.8,
            "inertia_kgm2": 0.52,
            "crr_base": 0.013,
            "crr_speed_coeff": 3.1e-5,
            "growth_coeff": 1.7e-9,
            "construction": "radial",
            "recommended_psi": 39.0,
            "drag_pressure_psi": 31.0,
            "price_inr": 8500,
            "available_india": 1,
            "confidence": 0.57,
        },
        {
            "manufacturer": "IRC",
            "model_name": "Road Winner RX-01",
            "size": "100/80-17",
            "compound": "street",
            "position": "front",
            "mu_peak": 1.10,
            "mu_slide": 0.82,
            "pacejka_B": 7.9,
            "pacejka_C": 1.60,
            "pacejka_D": 1.10,
            "pacejka_E": -0.72,
            "optimal_temp_c": 40.0,
            "reversion_temp_c": 76.0,
            "rolling_radius_m": 0.293,
            "mass_kg": 3.2,
            "inertia_kgm2": 0.28,
            "crr_base": 0.015,
            "recommended_psi": 43.0,
            "price_inr": 4200,
            "available_india": 1,
            "confidence": 0.51,
        },
        {
            "manufacturer": "IRC",
            "model_name": "Road Winner RX-01",
            "size": "130/70-17",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.14,
            "mu_slide": 0.86,
            "pacejka_B": 8.1,
            "pacejka_C": 1.60,
            "pacejka_D": 1.14,
            "pacejka_E": -0.71,
            "optimal_temp_c": 42.0,
            "reversion_temp_c": 78.0,
            "rolling_radius_m": 0.298,
            "mass_kg": 5.6,
            "inertia_kgm2": 0.50,
            "crr_base": 0.015,
            "crr_speed_coeff": 3.5e-5,
            "growth_coeff": 1.4e-9,
            "construction": "radial",
            "recommended_psi": 41.0,
            "drag_pressure_psi": 33.0,
            "price_inr": 4800,
            "available_india": 1,
            "confidence": 0.52,
        },
        {
            "manufacturer": "Dunlop",
            "model_name": "TT900 GP",
            "size": "100/80-17",
            "compound": "street",
            "position": "front",
            "mu_peak": 1.09,
            "mu_slide": 0.81,
            "pacejka_B": 7.85,
            "pacejka_C": 1.60,
            "pacejka_D": 1.09,
            "pacejka_E": -0.73,
            "optimal_temp_c": 39.0,
            "reversion_temp_c": 75.0,
            "rolling_radius_m": 0.293,
            "mass_kg": 3.2,
            "inertia_kgm2": 0.28,
            "crr_base": 0.015,
            "recommended_psi": 43.0,
            "price_inr": 5500,
            "available_india": 1,
            "confidence": 0.52,
        },
        {
            "manufacturer": "Dunlop",
            "model_name": "TT900 GP",
            "size": "130/70-17",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.15,
            "mu_slide": 0.86,
            "pacejka_B": 8.15,
            "pacejka_C": 1.60,
            "pacejka_D": 1.15,
            "pacejka_E": -0.70,
            "optimal_temp_c": 42.0,
            "reversion_temp_c": 78.0,
            "rolling_radius_m": 0.298,
            "mass_kg": 5.6,
            "inertia_kgm2": 0.50,
            "crr_base": 0.014,
            "crr_speed_coeff": 3.5e-5,
            "growth_coeff": 1.4e-9,
            "construction": "radial",
            "recommended_psi": 41.0,
            "drag_pressure_psi": 33.0,
            "price_inr": 6200,
            "available_india": 1,
            "confidence": 0.53,
        },
        # ── ADDITIONAL SPORT/RACE VARIANTS ─────────────────────────────────
        {
            "manufacturer": "Bridgestone",
            "model_name": "Battlax Racing R11",
            "size": "120/70ZR17",
            "compound": "race",
            "position": "front",
            "mu_peak": 1.37,
            "mu_slide": 1.03,
            "pacejka_B": 10.1,
            "pacejka_C": 1.65,
            "pacejka_D": 1.37,
            "pacejka_E": -0.51,
            "optimal_temp_c": 64.0,
            "reversion_temp_c": 104.0,
            "rolling_radius_m": 0.305,
            "mass_kg": 4.0,
            "inertia_kgm2": 0.35,
            "crr_base": 0.010,
            "recommended_psi": 33.0,
            "price_inr": 15500,
            "available_india": 1,
            "confidence": 0.62,
        },
        {
            "manufacturer": "Michelin",
            "model_name": "Power Cup 2",
            "size": "200/55ZR17",
            "compound": "race",
            "position": "rear",
            "mu_peak": 1.50,
            "mu_slide": 1.14,
            "pacejka_B": 11.8,
            "pacejka_C": 1.65,
            "pacejka_D": 1.50,
            "pacejka_E": -0.30,
            "optimal_temp_c": 70.0,
            "reversion_temp_c": 110.0,
            "rolling_radius_m": 0.315,
            "mass_kg": 6.1,
            "inertia_kgm2": 0.55,
            "crr_base": 0.010,
            "crr_speed_coeff": 2.4e-5,
            "growth_coeff": 2.2e-9,
            "construction": "radial",
            "recommended_psi": 29.0,
            "drag_pressure_psi": 21.0,
            "price_inr": 23500,
            "available_india": 1,
            "confidence": 0.67,
        },
        {
            "manufacturer": "Continental",
            "model_name": "ContiTrack",
            "size": "120/70ZR17",
            "compound": "race",
            "position": "front",
            "mu_peak": 1.39,
            "mu_slide": 1.05,
            "pacejka_B": 10.3,
            "pacejka_C": 1.65,
            "pacejka_D": 1.39,
            "pacejka_E": -0.48,
            "optimal_temp_c": 67.0,
            "reversion_temp_c": 107.0,
            "rolling_radius_m": 0.305,
            "mass_kg": 4.1,
            "inertia_kgm2": 0.36,
            "crr_base": 0.010,
            "recommended_psi": 32.0,
            "price_inr": 14800,
            "available_india": 1,
            "confidence": 0.59,
        },
        {
            "manufacturer": "Maxxis",
            "model_name": "Supermaxx Sport",
            "size": "120/70ZR17",
            "compound": "sport",
            "position": "front",
            "mu_peak": 1.23,
            "mu_slide": 0.93,
            "pacejka_B": 8.9,
            "pacejka_C": 1.62,
            "pacejka_D": 1.23,
            "pacejka_E": -0.64,
            "optimal_temp_c": 51.0,
            "reversion_temp_c": 89.0,
            "rolling_radius_m": 0.305,
            "mass_kg": 4.0,
            "inertia_kgm2": 0.35,
            "crr_base": 0.013,
            "recommended_psi": 39.0,
            "price_inr": 8200,
            "available_india": 1,
            "confidence": 0.50,
        },
        # ── INTERNATIONAL EXPANSION BIKE TIRE SIZES ──────────────────────────
        # Added April 2026 for 27 new bikes (Yamaha R7/XSR900/VMAX, Honda CB650R/CBR500R/Rebel,
        # Kawasaki ZX-4RR/Z H2/Vulcan S, Suzuki SV650/GSX-8S/Katana, Ducati Panigale V4R/Diavel V4/Scrambler 1100,
        # Triumph Rocket 3/Trident 660/Tiger 900, BMW R1250GS/M1000R, Aprilia RS660/Tuono 660,
        # MV Agusta F3 800, Harley Low Rider ST/Road Glide, CFMoto 700CL-X, Benelli TNT 600i/Leoncino 500, QJ Motor SRK 400)
        {
            "manufacturer": "Pirelli",
            "model_name": "Diablo Rosso IV",
            "size": "180/55ZR17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.35,
            "mu_slide": 1.02,
            "pacejka_B": 9.8,
            "pacejka_C": 1.65,
            "pacejka_D": 1.35,
            "pacejka_E": -0.50,
            "optimal_temp_c": 59.0,
            "reversion_temp_c": 99.0,
            "rolling_radius_m": 0.307,
            "mass_kg": 5.9,
            "inertia_kgm2": 0.53,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.8e-5,
            "growth_coeff": 1.9e-9,
            "construction": "radial",
            "recommended_psi": 34.0,
            "drag_pressure_psi": 26.0,
            "price_inr": 18200,
            "available_india": 1,
            "confidence": 0.61,
        },
        {
            "manufacturer": "Bridgestone",
            "model_name": "Battlax Hypersport S23",
            "size": "160/60ZR17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.36,
            "mu_slide": 1.04,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.36,
            "pacejka_E": -0.49,
            "optimal_temp_c": 61.0,
            "reversion_temp_c": 101.0,
            "rolling_radius_m": 0.303,
            "mass_kg": 5.3,
            "inertia_kgm2": 0.48,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.9e-5,
            "growth_coeff": 1.9e-9,
            "construction": "radial",
            "recommended_psi": 36.0,
            "drag_pressure_psi": 27.0,
            "price_inr": 16500,
            "available_india": 1,
            "confidence": 0.60,
        },
        {
            "manufacturer": "Michelin",
            "model_name": "Pilot Power 3",
            "size": "180/55ZR17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.31,
            "mu_slide": 0.99,
            "pacejka_B": 9.2,
            "pacejka_C": 1.65,
            "pacejka_D": 1.31,
            "pacejka_E": -0.56,
            "optimal_temp_c": 54.0,
            "reversion_temp_c": 91.0,
            "rolling_radius_m": 0.307,
            "mass_kg": 5.8,
            "inertia_kgm2": 0.52,
            "crr_base": 0.012,
            "crr_speed_coeff": 3.0e-5,
            "growth_coeff": 1.8e-9,
            "construction": "radial",
            "recommended_psi": 37.0,
            "drag_pressure_psi": 29.0,
            "price_inr": 15200,
            "available_india": 1,
            "confidence": 0.59,
        },
        {
            "manufacturer": "Continental",
            "model_name": "ContiSportAttack 4",
            "size": "180/55ZR17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.34,
            "mu_slide": 1.01,
            "pacejka_B": 9.7,
            "pacejka_C": 1.65,
            "pacejka_D": 1.34,
            "pacejka_E": -0.52,
            "optimal_temp_c": 59.0,
            "reversion_temp_c": 99.0,
            "rolling_radius_m": 0.307,
            "mass_kg": 5.9,
            "inertia_kgm2": 0.53,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.8e-5,
            "growth_coeff": 1.9e-9,
            "construction": "radial",
            "recommended_psi": 35.0,
            "drag_pressure_psi": 27.0,
            "price_inr": 17800,
            "available_india": 1,
            "confidence": 0.60,
        },
        {
            "manufacturer": "Dunlop",
            "model_name": "Sportmax GPR-300",
            "size": "160/60ZR17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.30,
            "mu_slide": 0.98,
            "pacejka_B": 9.3,
            "pacejka_C": 1.64,
            "pacejka_D": 1.30,
            "pacejka_E": -0.56,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 95.0,
            "rolling_radius_m": 0.303,
            "mass_kg": 5.0,
            "inertia_kgm2": 0.45,
            "crr_base": 0.012,
            "crr_speed_coeff": 3.0e-5,
            "growth_coeff": 1.8e-9,
            "construction": "radial",
            "recommended_psi": 38.0,
            "drag_pressure_psi": 29.0,
            "price_inr": 11000,
            "available_india": 1,
            "confidence": 0.55,
        },
        {
            "manufacturer": "Michelin",
            "model_name": "Road 6",
            "size": "180/55ZR17",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.18,
            "mu_slide": 0.88,
            "pacejka_B": 8.2,
            "pacejka_C": 1.65,
            "pacejka_D": 1.18,
            "pacejka_E": -0.68,
            "optimal_temp_c": 43.0,
            "reversion_temp_c": 83.0,
            "rolling_radius_m": 0.307,
            "mass_kg": 6.2,
            "inertia_kgm2": 0.55,
            "crr_base": 0.013,
            "crr_speed_coeff": 3.5e-5,
            "growth_coeff": 1.6e-9,
            "construction": "radial",
            "recommended_psi": 39.0,
            "drag_pressure_psi": 31.0,
            "price_inr": 12800,
            "available_india": 1,
            "confidence": 0.54,
        },
        {
            "manufacturer": "Pirelli",
            "model_name": "Diablo Rosso II",
            "size": "200/55ZR17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.38,
            "mu_slide": 1.05,
            "pacejka_B": 10.1,
            "pacejka_C": 1.65,
            "pacejka_D": 1.38,
            "pacejka_E": -0.47,
            "optimal_temp_c": 63.0,
            "reversion_temp_c": 103.0,
            "rolling_radius_m": 0.315,
            "mass_kg": 6.3,
            "inertia_kgm2": 0.57,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.7e-5,
            "growth_coeff": 2.0e-9,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 19200,
            "available_india": 1,
            "confidence": 0.62,
        },
        {
            "manufacturer": "Dunlop",
            "model_name": "Sportmax Roadsport 2",
            "size": "160/60ZR17",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.14,
            "mu_slide": 0.85,
            "pacejka_B": 7.9,
            "pacejka_C": 1.61,
            "pacejka_D": 1.14,
            "pacejka_E": -0.71,
            "optimal_temp_c": 40.0,
            "reversion_temp_c": 78.0,
            "rolling_radius_m": 0.303,
            "mass_kg": 5.4,
            "inertia_kgm2": 0.49,
            "crr_base": 0.014,
            "crr_speed_coeff": 3.6e-5,
            "growth_coeff": 1.6e-9,
            "construction": "radial",
            "recommended_psi": 41.0,
            "drag_pressure_psi": 33.0,
            "price_inr": 10500,
            "available_india": 1,
            "confidence": 0.53,
        },
        {
            "manufacturer": "Bridgestone",
            "model_name": "Battlax Hypersport S22",
            "size": "200/55ZR17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.37,
            "mu_slide": 1.04,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.37,
            "pacejka_E": -0.48,
            "optimal_temp_c": 62.0,
            "reversion_temp_c": 102.0,
            "rolling_radius_m": 0.315,
            "mass_kg": 6.2,
            "inertia_kgm2": 0.56,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.8e-5,
            "growth_coeff": 1.9e-9,
            "construction": "radial",
            "recommended_psi": 33.0,
            "drag_pressure_psi": 25.0,
            "price_inr": 17500,
            "available_india": 1,
            "confidence": 0.61,
        },
        {
            "manufacturer": "Pirelli",
            "model_name": "Diablo Rosso Corsa II",
            "size": "200/55ZR17",
            "compound": "race",
            "position": "rear",
            "mu_peak": 1.52,
            "mu_slide": 1.16,
            "pacejka_B": 11.6,
            "pacejka_C": 1.65,
            "pacejka_D": 1.52,
            "pacejka_E": -0.28,
            "optimal_temp_c": 78.0,
            "reversion_temp_c": 118.0,
            "rolling_radius_m": 0.315,
            "mass_kg": 6.0,
            "inertia_kgm2": 0.54,
            "crr_base": 0.009,
            "crr_speed_coeff": 2.2e-5,
            "growth_coeff": 2.2e-9,
            "construction": "radial",
            "recommended_psi": 28.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 26000,
            "available_india": 1,
            "confidence": 0.71,
        },
        {
            "manufacturer": "Michelin",
            "model_name": "Pilot Power 3",
            "size": "200/55ZR17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.33,
            "mu_slide": 1.00,
            "pacejka_B": 9.6,
            "pacejka_C": 1.65,
            "pacejka_D": 1.33,
            "pacejka_E": -0.54,
            "optimal_temp_c": 57.0,
            "reversion_temp_c": 97.0,
            "rolling_radius_m": 0.315,
            "mass_kg": 6.3,
            "inertia_kgm2": 0.56,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.9e-5,
            "growth_coeff": 1.9e-9,
            "construction": "radial",
            "recommended_psi": 34.0,
            "drag_pressure_psi": 26.0,
            "price_inr": 18500,
            "available_india": 1,
            "confidence": 0.60,
        },
        {
            "manufacturer": "Pirelli",
            "model_name": "Angel ST",
            "size": "170/60R17",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.19,
            "mu_slide": 0.89,
            "pacejka_B": 8.4,
            "pacejka_C": 1.63,
            "pacejka_D": 1.19,
            "pacejka_E": -0.66,
            "optimal_temp_c": 46.0,
            "reversion_temp_c": 86.0,
            "rolling_radius_m": 0.309,
            "mass_kg": 6.0,
            "inertia_kgm2": 0.54,
            "crr_base": 0.013,
            "crr_speed_coeff": 3.4e-5,
            "growth_coeff": 1.7e-9,
            "construction": "radial",
            "recommended_psi": 38.0,
            "drag_pressure_psi": 30.0,
            "price_inr": 14200,
            "available_india": 1,
            "confidence": 0.55,
        },
        {
            "manufacturer": "Bridgestone",
            "model_name": "Battlax Hypersport S23",
            "size": "200/55ZR17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.40,
            "mu_slide": 1.06,
            "pacejka_B": 10.3,
            "pacejka_C": 1.65,
            "pacejka_D": 1.40,
            "pacejka_E": -0.46,
            "optimal_temp_c": 62.0,
            "reversion_temp_c": 102.0,
            "rolling_radius_m": 0.315,
            "mass_kg": 6.2,
            "inertia_kgm2": 0.56,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.7e-5,
            "growth_coeff": 2.0e-9,
            "construction": "radial",
            "recommended_psi": 34.0,
            "drag_pressure_psi": 26.0,
            "price_inr": 19000,
            "available_india": 1,
            "confidence": 0.61,
        },
        # ── ADVENTURE/TOURING/CRUISER TIRE SIZES (for new bikes) ──────────────
        {
            "manufacturer": "Michelin",
            "model_name": "Anakee Road",
            "size": "120/70R19",
            "compound": "street",
            "position": "front",
            "mu_peak": 1.15,
            "mu_slide": 0.86,
            "pacejka_B": 8.0,
            "pacejka_C": 1.61,
            "pacejka_D": 1.15,
            "pacejka_E": -0.70,
            "optimal_temp_c": 42.0,
            "reversion_temp_c": 80.0,
            "rolling_radius_m": 0.320,
            "mass_kg": 4.5,
            "inertia_kgm2": 0.40,
            "crr_base": 0.014,
            "recommended_psi": 36.0,
            "price_inr": 13500,
            "available_india": 1,
            "confidence": 0.56,
        },
        {
            "manufacturer": "Bridgestone",
            "model_name": "Battlax Adventurecross AX41S",
            "size": "90/90R21",
            "compound": "street",
            "position": "front",
            "mu_peak": 1.10,
            "mu_slide": 0.82,
            "pacejka_B": 7.6,
            "pacejka_C": 1.58,
            "pacejka_D": 1.10,
            "pacejka_E": -0.73,
            "optimal_temp_c": 38.0,
            "reversion_temp_c": 76.0,
            "rolling_radius_m": 0.348,
            "mass_kg": 4.8,
            "inertia_kgm2": 0.43,
            "crr_base": 0.015,
            "recommended_psi": 34.0,
            "price_inr": 14200,
            "available_india": 0,
            "confidence": 0.54,
        },
        {
            "manufacturer": "Continental",
            "model_name": "Road Attack 4",
            "size": "120/70R18",
            "compound": "street",
            "position": "front",
            "mu_peak": 1.17,
            "mu_slide": 0.88,
            "pacejka_B": 8.3,
            "pacejka_C": 1.62,
            "pacejka_D": 1.17,
            "pacejka_E": -0.68,
            "optimal_temp_c": 44.0,
            "reversion_temp_c": 82.0,
            "rolling_radius_m": 0.317,
            "mass_kg": 4.6,
            "inertia_kgm2": 0.41,
            "crr_base": 0.013,
            "recommended_psi": 37.0,
            "price_inr": 14800,
            "available_india": 1,
            "confidence": 0.57,
        },
        {
            "manufacturer": "Pirelli",
            "model_name": "Angel ST",
            "size": "180/65R16",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.16,
            "mu_slide": 0.86,
            "pacejka_B": 8.0,
            "pacejka_C": 1.61,
            "pacejka_D": 1.16,
            "pacejka_E": -0.70,
            "optimal_temp_c": 44.0,
            "reversion_temp_c": 84.0,
            "rolling_radius_m": 0.305,
            "mass_kg": 6.2,
            "inertia_kgm2": 0.55,
            "crr_base": 0.014,
            "crr_speed_coeff": 3.6e-5,
            "growth_coeff": 1.6e-9,
            "construction": "radial",
            "recommended_psi": 39.0,
            "drag_pressure_psi": 31.0,
            "price_inr": 13800,
            "available_india": 1,
            "confidence": 0.54,
        },
        {
            "manufacturer": "Bridgestone",
            "model_name": "Battlax Hypersport RS11",
            "size": "130/70R18",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.20,
            "mu_slide": 0.90,
            "pacejka_B": 8.6,
            "pacejka_C": 1.63,
            "pacejka_D": 1.20,
            "pacejka_E": -0.65,
            "optimal_temp_c": 48.0,
            "reversion_temp_c": 88.0,
            "rolling_radius_m": 0.316,
            "mass_kg": 6.4,
            "inertia_kgm2": 0.58,
            "crr_base": 0.013,
            "crr_speed_coeff": 3.4e-5,
            "growth_coeff": 1.7e-9,
            "construction": "radial",
            "recommended_psi": 38.0,
            "drag_pressure_psi": 30.0,
            "price_inr": 15200,
            "available_india": 1,
            "confidence": 0.57,
        },
        {
            "manufacturer": "Michelin",
            "model_name": "Road 6",
            "size": "150/70R17",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.19,
            "mu_slide": 0.89,
            "pacejka_B": 8.4,
            "pacejka_C": 1.63,
            "pacejka_D": 1.19,
            "pacejka_E": -0.67,
            "optimal_temp_c": 45.0,
            "reversion_temp_c": 85.0,
            "rolling_radius_m": 0.304,
            "mass_kg": 5.9,
            "inertia_kgm2": 0.53,
            "crr_base": 0.013,
            "crr_speed_coeff": 3.5e-5,
            "growth_coeff": 1.6e-9,
            "construction": "radial",
            "recommended_psi": 39.0,
            "drag_pressure_psi": 31.0,
            "price_inr": 13200,
            "available_india": 1,
            "confidence": 0.55,
        },
        {
            "manufacturer": "Continental",
            "model_name": "Road Attack 4",
            "size": "160/60R17",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.17,
            "mu_slide": 0.88,
            "pacejka_B": 8.2,
            "pacejka_C": 1.62,
            "pacejka_D": 1.17,
            "pacejka_E": -0.69,
            "optimal_temp_c": 46.0,
            "reversion_temp_c": 86.0,
            "rolling_radius_m": 0.303,
            "mass_kg": 5.5,
            "inertia_kgm2": 0.50,
            "crr_base": 0.013,
            "crr_speed_coeff": 3.5e-5,
            "growth_coeff": 1.6e-9,
            "construction": "radial",
            "recommended_psi": 39.0,
            "drag_pressure_psi": 31.0,
            "price_inr": 14500,
            "available_india": 1,
            "confidence": 0.56,
        },
        {
            "manufacturer": "Pirelli",
            "model_name": "Diablo Rosso IV",
            "size": "130/70R18",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.33,
            "mu_slide": 1.00,
            "pacejka_B": 9.6,
            "pacejka_C": 1.65,
            "pacejka_D": 1.33,
            "pacejka_E": -0.54,
            "optimal_temp_c": 58.0,
            "reversion_temp_c": 98.0,
            "rolling_radius_m": 0.316,
            "mass_kg": 6.3,
            "inertia_kgm2": 0.56,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.8e-5,
            "growth_coeff": 1.9e-9,
            "construction": "radial",
            "recommended_psi": 34.0,
            "drag_pressure_psi": 26.0,
            "price_inr": 17500,
            "available_india": 1,
            "confidence": 0.60,
        },
        {
            "manufacturer": "Bridgestone",
            "model_name": "Battlax Hypersport S23",
            "size": "150/70R17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.32,
            "mu_slide": 0.99,
            "pacejka_B": 9.5,
            "pacejka_C": 1.64,
            "pacejka_D": 1.32,
            "pacejka_E": -0.55,
            "optimal_temp_c": 57.0,
            "reversion_temp_c": 97.0,
            "rolling_radius_m": 0.302,
            "mass_kg": 5.4,
            "inertia_kgm2": 0.49,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.9e-5,
            "growth_coeff": 1.8e-9,
            "construction": "radial",
            "recommended_psi": 37.0,
            "drag_pressure_psi": 28.0,
            "price_inr": 14800,
            "available_india": 1,
            "confidence": 0.58,
        },
        {
            "manufacturer": "Metzeler",
            "model_name": "Sportec M7 RR",
            "size": "200/50R18",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.22,
            "mu_slide": 0.92,
            "pacejka_B": 8.8,
            "pacejka_C": 1.63,
            "pacejka_D": 1.22,
            "pacejka_E": -0.64,
            "optimal_temp_c": 48.0,
            "reversion_temp_c": 88.0,
            "rolling_radius_m": 0.318,
            "mass_kg": 6.5,
            "inertia_kgm2": 0.59,
            "crr_base": 0.013,
            "crr_speed_coeff": 3.4e-5,
            "growth_coeff": 1.7e-9,
            "construction": "radial",
            "recommended_psi": 38.0,
            "drag_pressure_psi": 30.0,
            "price_inr": 15500,
            "available_india": 1,
            "confidence": 0.58,
        },
        {
            "manufacturer": "Pirelli",
            "model_name": "Scorpion Trail 2",
            "size": "150/80R17",
            "compound": "street",
            "position": "front",
            "mu_peak": 1.12,
            "mu_slide": 0.84,
            "pacejka_B": 7.9,
            "pacejka_C": 1.60,
            "pacejka_D": 1.12,
            "pacejka_E": -0.71,
            "optimal_temp_c": 41.0,
            "reversion_temp_c": 79.0,
            "rolling_radius_m": 0.313,
            "mass_kg": 4.9,
            "inertia_kgm2": 0.44,
            "crr_base": 0.014,
            "recommended_psi": 35.0,
            "price_inr": 13200,
            "available_india": 0,
            "confidence": 0.54,
        },
        # ── Exotic wide-rear OEM tires (Diavel V4, Rocket 3) ─────────
        {
            "manufacturer": "Pirelli",
            "model_name": "Diablo Rosso III",
            "size": "240/45ZR17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.32,
            "mu_slide": 1.00,
            "pacejka_B": 9.6,
            "pacejka_C": 1.55,
            "pacejka_D": 1.32,
            "pacejka_E": -0.20,
            "optimal_temp_c": 58.0,
            "reversion_temp_c": 92.0,
            "width_mm": 240,
            "rim_diameter_inch": 17,
            "rolling_radius_m": 0.333,
            "mass_kg": 9.1,
            "inertia_kgm2": 0.72,
            "crr_base": 0.012,
            "recommended_psi": 36.0,
            "price_inr": 28000,
            "available_india": 1,
            "confidence": 0.62,
        },
        {
            "manufacturer": "Avon",
            "model_name": "Cobra Chrome AV92",
            "size": "240/50R16",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.18,
            "mu_slide": 0.92,
            "pacejka_B": 8.8,
            "pacejka_C": 1.50,
            "pacejka_D": 1.18,
            "pacejka_E": -0.25,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 90.0,
            "width_mm": 240,
            "rim_diameter_inch": 16,
            "rolling_radius_m": 0.318,
            "mass_kg": 10.2,
            "inertia_kgm2": 0.82,
            "crr_base": 0.014,
            "recommended_psi": 40.0,
            "price_inr": 32000,
            "available_india": 0,
            "confidence": 0.58,
        },
        {
            "manufacturer": "Continental",
            "model_name": "ContiTrack",
            "size": "240/45ZR17",
            "compound": "race",
            "position": "rear",
            "mu_peak": 1.42,
            "mu_slide": 1.08,
            "pacejka_B": 10.6,
            "pacejka_C": 1.65,
            "pacejka_D": 1.42,
            "pacejka_E": -0.42,
            "optimal_temp_c": 72.0,
            "reversion_temp_c": 112.0,
            "rolling_radius_m": 0.326,
            "mass_kg": 6.8,
            "inertia_kgm2": 0.62,
            "crr_base": 0.009,
            "crr_speed_coeff": 2.3e-5,
            "growth_coeff": 2.1e-9,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 22.0,
            "price_inr": 28500,
            "available_india": 0,
            "confidence": 0.70,
        },
        {
            "manufacturer": "Pirelli",
            "model_name": "Diablo Supercorsa SC1",
            "size": "240/50R16",
            "compound": "race",
            "position": "rear",
            "mu_peak": 1.55,
            "mu_slide": 1.20,
            "pacejka_B": 12.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.55,
            "pacejka_E": -0.22,
            "optimal_temp_c": 80.0,
            "reversion_temp_c": 125.0,
            "rolling_radius_m": 0.323,
            "mass_kg": 7.0,
            "inertia_kgm2": 0.63,
            "crr_base": 0.008,
            "crr_speed_coeff": 2.1e-5,
            "growth_coeff": 2.3e-9,
            "construction": "radial",
            "recommended_psi": 26.0,
            "drag_pressure_psi": 18.0,
            "price_inr": 29000,
            "available_india": 0,
            "confidence": 0.73,
        },
        {
            "manufacturer": "Bridgestone",
            "model_name": "Battlax Hypersport RS11",
            "size": "130/80R17",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.18,
            "mu_slide": 0.88,
            "pacejka_B": 8.3,
            "pacejka_C": 1.62,
            "pacejka_D": 1.18,
            "pacejka_E": -0.68,
            "optimal_temp_c": 46.0,
            "reversion_temp_c": 86.0,
            "rolling_radius_m": 0.310,
            "mass_kg": 6.1,
            "inertia_kgm2": 0.54,
            "crr_base": 0.013,
            "crr_speed_coeff": 3.5e-5,
            "growth_coeff": 1.6e-9,
            "construction": "radial",
            "recommended_psi": 40.0,
            "drag_pressure_psi": 32.0,
            "price_inr": 14200,
            "available_india": 1,
            "confidence": 0.55,
        },
        # ── MISSING SIZES (April 2026 expansion to 267 bikes) ──────────────────────────────
        {
            "manufacturer": "FDR",
            "model_name": "Sportmax",
            "size": "100/70R17",
            "compound": "sport",
            "position": "front",
            "mu_peak": 1.28,
            "mu_slide": 1.13,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.28,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 2.5,
            "specific_heat": 1700,
            "rolling_radius_m": 0.286,
            "mass_kg": 3.5,
            "inertia_kgm2": 0.143,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 8000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "FDR",
            "model_name": "Sportmax",
            "size": "100/80R17",
            "compound": "sport",
            "position": "front",
            "mu_peak": 1.28,
            "mu_slide": 1.13,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.28,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 2.5,
            "specific_heat": 1700,
            "rolling_radius_m": 0.296,
            "mass_kg": 3.5,
            "inertia_kgm2": 0.153,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 8000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "MRF",
            "model_name": "Zapper",
            "size": "100/90-17",
            "compound": "street",
            "position": "front",
            "mu_peak": 1.2,
            "mu_slide": 1.05,
            "pacejka_B": 9.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.2,
            "pacejka_E": -0.35,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 2.5,
            "specific_heat": 1700,
            "rolling_radius_m": 0.306,
            "mass_kg": 3.5,
            "inertia_kgm2": 0.164,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 8000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "MRF",
            "model_name": "Zapper",
            "size": "100/90-18",
            "compound": "street",
            "position": "front",
            "mu_peak": 1.2,
            "mu_slide": 1.05,
            "pacejka_B": 9.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.2,
            "pacejka_E": -0.35,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 2.5,
            "specific_heat": 1700,
            "rolling_radius_m": 0.316,
            "mass_kg": 3.5,
            "inertia_kgm2": 0.175,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 8000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "MRF",
            "model_name": "Zapper",
            "size": "100/90-19",
            "compound": "street",
            "position": "front",
            "mu_peak": 1.2,
            "mu_slide": 1.05,
            "pacejka_B": 9.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.2,
            "pacejka_E": -0.35,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 2.5,
            "specific_heat": 1700,
            "rolling_radius_m": 0.336,
            "mass_kg": 3.5,
            "inertia_kgm2": 0.198,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 8000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "MRF",
            "model_name": "Zapper",
            "size": "100/90R17",
            "compound": "street",
            "position": "front",
            "mu_peak": 1.2,
            "mu_slide": 1.05,
            "pacejka_B": 9.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.2,
            "pacejka_E": -0.35,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 2.5,
            "specific_heat": 1700,
            "rolling_radius_m": 0.306,
            "mass_kg": 3.5,
            "inertia_kgm2": 0.164,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 8000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "MRF",
            "model_name": "Zapper",
            "size": "100/90R19",
            "compound": "street",
            "position": "front",
            "mu_peak": 1.2,
            "mu_slide": 1.05,
            "pacejka_B": 9.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.2,
            "pacejka_E": -0.35,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 2.5,
            "specific_heat": 1700,
            "rolling_radius_m": 0.336,
            "mass_kg": 3.5,
            "inertia_kgm2": 0.198,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 8000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "MRF",
            "model_name": "Zapper",
            "size": "110/70-17",
            "compound": "street",
            "position": "front",
            "mu_peak": 1.2,
            "mu_slide": 1.05,
            "pacejka_B": 9.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.2,
            "pacejka_E": -0.35,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 2.7,
            "specific_heat": 1700,
            "rolling_radius_m": 0.306,
            "mass_kg": 3.7,
            "inertia_kgm2": 0.172,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 8000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "IRC",
            "model_name": "GP-110",
            "size": "110/70ZR17",
            "compound": "sport",
            "position": "front",
            "mu_peak": 1.28,
            "mu_slide": 1.13,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.28,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 2.7,
            "specific_heat": 1700,
            "rolling_radius_m": 0.306,
            "mass_kg": 3.7,
            "inertia_kgm2": 0.172,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 8000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "CEAT",
            "model_name": "Gripp",
            "size": "110/80-14",
            "compound": "street",
            "position": "front",
            "mu_peak": 1.2,
            "mu_slide": 1.05,
            "pacejka_B": 9.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.2,
            "pacejka_E": -0.35,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 2.4,
            "specific_heat": 1700,
            "rolling_radius_m": 0.250,
            "mass_kg": 3.2,
            "inertia_kgm2": 0.100,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 8000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "CEAT",
            "model_name": "Gripp",
            "size": "110/80-17",
            "compound": "street",
            "position": "front",
            "mu_peak": 1.2,
            "mu_slide": 1.05,
            "pacejka_B": 9.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.2,
            "pacejka_E": -0.35,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 2.7,
            "specific_heat": 1700,
            "rolling_radius_m": 0.316,
            "mass_kg": 3.7,
            "inertia_kgm2": 0.181,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 8000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "CEAT",
            "model_name": "Gripp",
            "size": "110/80-19",
            "compound": "street",
            "position": "front",
            "mu_peak": 1.2,
            "mu_slide": 1.05,
            "pacejka_B": 9.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.2,
            "pacejka_E": -0.35,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 2.7,
            "specific_heat": 1700,
            "rolling_radius_m": 0.336,
            "mass_kg": 3.7,
            "inertia_kgm2": 0.204,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 8000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "IRC",
            "model_name": "GP-110",
            "size": "110/80R18",
            "compound": "sport",
            "position": "front",
            "mu_peak": 1.28,
            "mu_slide": 1.13,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.28,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 2.7,
            "specific_heat": 1700,
            "rolling_radius_m": 0.326,
            "mass_kg": 3.7,
            "inertia_kgm2": 0.191,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 8000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "IRC",
            "model_name": "GP-110",
            "size": "110/80R19",
            "compound": "sport",
            "position": "front",
            "mu_peak": 1.28,
            "mu_slide": 1.13,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.28,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 2.7,
            "specific_heat": 1700,
            "rolling_radius_m": 0.346,
            "mass_kg": 3.7,
            "inertia_kgm2": 0.213,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 8000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "FDR",
            "model_name": "Sportmax",
            "size": "110/90-19",
            "compound": "sport",
            "position": "front",
            "mu_peak": 1.28,
            "mu_slide": 1.13,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.28,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 2.8,
            "specific_heat": 1700,
            "rolling_radius_m": 0.346,
            "mass_kg": 3.8,
            "inertia_kgm2": 0.221,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 8000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "FDR",
            "model_name": "Sportmax",
            "size": "120/60ZR17",
            "compound": "sport",
            "position": "front",
            "mu_peak": 1.28,
            "mu_slide": 1.13,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.28,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 2.8,
            "specific_heat": 1700,
            "rolling_radius_m": 0.292,
            "mass_kg": 3.8,
            "inertia_kgm2": 0.161,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 8000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "FDR",
            "model_name": "Sportmax",
            "size": "120/65ZR17",
            "compound": "sport",
            "position": "front",
            "mu_peak": 1.28,
            "mu_slide": 1.13,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.28,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 2.8,
            "specific_heat": 1700,
            "rolling_radius_m": 0.302,
            "mass_kg": 3.8,
            "inertia_kgm2": 0.171,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 8000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "IRC",
            "model_name": "GP-110",
            "size": "120/70-17",
            "compound": "sport",
            "position": "front",
            "mu_peak": 1.28,
            "mu_slide": 1.13,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.28,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 2.8,
            "specific_heat": 1700,
            "rolling_radius_m": 0.306,
            "mass_kg": 3.8,
            "inertia_kgm2": 0.176,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 8000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "FDR",
            "model_name": "Sportmax",
            "size": "120/70ZR19",
            "compound": "sport",
            "position": "front",
            "mu_peak": 1.28,
            "mu_slide": 1.13,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.28,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 2.8,
            "specific_heat": 1700,
            "rolling_radius_m": 0.336,
            "mass_kg": 3.8,
            "inertia_kgm2": 0.204,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 8000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "FDR",
            "model_name": "Sportmax",
            "size": "130/60B19",
            "compound": "sport",
            "position": "front",
            "mu_peak": 1.28,
            "mu_slide": 1.13,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.28,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 3.0,
            "specific_heat": 1700,
            "rolling_radius_m": 0.320,
            "mass_kg": 4.0,
            "inertia_kgm2": 0.204,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 8000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "CEAT",
            "model_name": "Gripp",
            "size": "130/90B16",
            "compound": "street",
            "position": "front",
            "mu_peak": 1.2,
            "mu_slide": 1.05,
            "pacejka_B": 9.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.2,
            "pacejka_E": -0.35,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 3.0,
            "specific_heat": 1700,
            "rolling_radius_m": 0.310,
            "mass_kg": 4.0,
            "inertia_kgm2": 0.192,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 8000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "CEAT",
            "model_name": "Gripp",
            "size": "70/90-17",
            "compound": "street",
            "position": "front",
            "mu_peak": 1.2,
            "mu_slide": 1.05,
            "pacejka_B": 9.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.2,
            "pacejka_E": -0.35,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 2.2,
            "specific_heat": 1700,
            "rolling_radius_m": 0.296,
            "mass_kg": 3.2,
            "inertia_kgm2": 0.140,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 8000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "MRF",
            "model_name": "Zapper",
            "size": "80/100-18",
            "compound": "street",
            "position": "front",
            "mu_peak": 1.2,
            "mu_slide": 1.05,
            "pacejka_B": 9.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.2,
            "pacejka_E": -0.35,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 2.4,
            "specific_heat": 1700,
            "rolling_radius_m": 0.318,
            "mass_kg": 3.4,
            "inertia_kgm2": 0.172,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 8000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "FDR",
            "model_name": "Sportmax",
            "size": "80/100R17",
            "compound": "sport",
            "position": "front",
            "mu_peak": 1.28,
            "mu_slide": 1.13,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.28,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 2.4,
            "specific_heat": 1700,
            "rolling_radius_m": 0.308,
            "mass_kg": 3.4,
            "inertia_kgm2": 0.161,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 8000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "CEAT",
            "model_name": "Gripp",
            "size": "90/80-17",
            "compound": "street",
            "position": "front",
            "mu_peak": 1.2,
            "mu_slide": 1.05,
            "pacejka_B": 9.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.2,
            "pacejka_E": -0.35,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 2.4,
            "specific_heat": 1700,
            "rolling_radius_m": 0.306,
            "mass_kg": 3.4,
            "inertia_kgm2": 0.159,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 8000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "FDR",
            "model_name": "Sportmax",
            "size": "90/80R17",
            "compound": "sport",
            "position": "front",
            "mu_peak": 1.28,
            "mu_slide": 1.13,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.28,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 2.4,
            "specific_heat": 1700,
            "rolling_radius_m": 0.306,
            "mass_kg": 3.4,
            "inertia_kgm2": 0.159,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 8000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "CEAT",
            "model_name": "Gripp",
            "size": "90/90-17",
            "compound": "street",
            "position": "front",
            "mu_peak": 1.2,
            "mu_slide": 1.05,
            "pacejka_B": 9.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.2,
            "pacejka_E": -0.35,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 2.4,
            "specific_heat": 1700,
            "rolling_radius_m": 0.316,
            "mass_kg": 3.4,
            "inertia_kgm2": 0.169,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 8000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "CEAT",
            "model_name": "Gripp",
            "size": "90/90-18",
            "compound": "street",
            "position": "front",
            "mu_peak": 1.2,
            "mu_slide": 1.05,
            "pacejka_B": 9.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.2,
            "pacejka_E": -0.35,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 2.4,
            "specific_heat": 1700,
            "rolling_radius_m": 0.326,
            "mass_kg": 3.4,
            "inertia_kgm2": 0.180,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 8000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "CEAT",
            "model_name": "Gripp",
            "size": "90/90-19",
            "compound": "street",
            "position": "front",
            "mu_peak": 1.2,
            "mu_slide": 1.05,
            "pacejka_B": 9.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.2,
            "pacejka_E": -0.35,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 2.4,
            "specific_heat": 1700,
            "rolling_radius_m": 0.346,
            "mass_kg": 3.4,
            "inertia_kgm2": 0.203,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 8000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "CEAT",
            "model_name": "Gripp",
            "size": "90/90-21",
            "compound": "street",
            "position": "front",
            "mu_peak": 1.2,
            "mu_slide": 1.05,
            "pacejka_B": 9.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.2,
            "pacejka_E": -0.35,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 2.4,
            "specific_heat": 1700,
            "rolling_radius_m": 0.386,
            "mass_kg": 3.4,
            "inertia_kgm2": 0.253,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 32.0,
            "drag_pressure_psi": 24.0,
            "price_inr": 8000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "MRF",
            "model_name": "Zapper",
            "size": "100/90-18",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.25,
            "mu_slide": 1.1,
            "pacejka_B": 9.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.25,
            "pacejka_E": -0.35,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 3.5,
            "specific_heat": 1700,
            "rolling_radius_m": 0.318,
            "mass_kg": 4.8,
            "inertia_kgm2": 0.269,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "TVS",
            "model_name": "Eurogrip",
            "size": "110/80-17",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.25,
            "mu_slide": 1.1,
            "pacejka_B": 9.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.25,
            "pacejka_E": -0.35,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 3.7,
            "specific_heat": 1700,
            "rolling_radius_m": 0.316,
            "mass_kg": 5.0,
            "inertia_kgm2": 0.278,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "TVS",
            "model_name": "Eurogrip",
            "size": "110/80-18",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.25,
            "mu_slide": 1.1,
            "pacejka_B": 9.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.25,
            "pacejka_E": -0.35,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 3.7,
            "specific_heat": 1700,
            "rolling_radius_m": 0.326,
            "mass_kg": 5.0,
            "inertia_kgm2": 0.289,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "IRC",
            "model_name": "GP-110",
            "size": "120/70-17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.35,
            "mu_slide": 1.2,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.35,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 3.8,
            "specific_heat": 1700,
            "rolling_radius_m": 0.306,
            "mass_kg": 5.2,
            "inertia_kgm2": 0.306,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "IRC",
            "model_name": "GP-110",
            "size": "120/70R17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.35,
            "mu_slide": 1.2,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.35,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 3.8,
            "specific_heat": 1700,
            "rolling_radius_m": 0.306,
            "mass_kg": 5.2,
            "inertia_kgm2": 0.306,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "TVS",
            "model_name": "Eurogrip",
            "size": "120/80-17",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.25,
            "mu_slide": 1.1,
            "pacejka_B": 9.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.25,
            "pacejka_E": -0.35,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 3.8,
            "specific_heat": 1700,
            "rolling_radius_m": 0.316,
            "mass_kg": 5.2,
            "inertia_kgm2": 0.314,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "TVS",
            "model_name": "Eurogrip",
            "size": "120/80-18",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.25,
            "mu_slide": 1.1,
            "pacejka_B": 9.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.25,
            "pacejka_E": -0.35,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 3.8,
            "specific_heat": 1700,
            "rolling_radius_m": 0.326,
            "mass_kg": 5.2,
            "inertia_kgm2": 0.325,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "Bridgestone",
            "model_name": "Battlax",
            "size": "120/90-17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.35,
            "mu_slide": 1.2,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.35,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 3.8,
            "specific_heat": 1700,
            "rolling_radius_m": 0.326,
            "mass_kg": 5.2,
            "inertia_kgm2": 0.325,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "TVS",
            "model_name": "Eurogrip",
            "size": "130/70-18",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.25,
            "mu_slide": 1.1,
            "pacejka_B": 9.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.25,
            "pacejka_E": -0.35,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 4.0,
            "specific_heat": 1700,
            "rolling_radius_m": 0.334,
            "mass_kg": 5.4,
            "inertia_kgm2": 0.358,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "Bridgestone",
            "model_name": "Battlax",
            "size": "130/70R17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.35,
            "mu_slide": 1.2,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.35,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 4.0,
            "specific_heat": 1700,
            "rolling_radius_m": 0.324,
            "mass_kg": 5.4,
            "inertia_kgm2": 0.355,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "TVS",
            "model_name": "Eurogrip",
            "size": "130/80-17",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.25,
            "mu_slide": 1.1,
            "pacejka_B": 9.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.25,
            "pacejka_E": -0.35,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 4.0,
            "specific_heat": 1700,
            "rolling_radius_m": 0.334,
            "mass_kg": 5.4,
            "inertia_kgm2": 0.358,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "TVS",
            "model_name": "Eurogrip",
            "size": "130/80-18",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.25,
            "mu_slide": 1.1,
            "pacejka_B": 9.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.25,
            "pacejka_E": -0.35,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 4.0,
            "specific_heat": 1700,
            "rolling_radius_m": 0.344,
            "mass_kg": 5.4,
            "inertia_kgm2": 0.369,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "MRF",
            "model_name": "Zapper",
            "size": "130/90-15",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.25,
            "mu_slide": 1.1,
            "pacejka_B": 9.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.25,
            "pacejka_E": -0.35,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 4.0,
            "specific_heat": 1700,
            "rolling_radius_m": 0.304,
            "mass_kg": 5.4,
            "inertia_kgm2": 0.334,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "Bridgestone",
            "model_name": "Battlax",
            "size": "140/60-17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.35,
            "mu_slide": 1.2,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.35,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 4.2,
            "specific_heat": 1700,
            "rolling_radius_m": 0.298,
            "mass_kg": 5.6,
            "inertia_kgm2": 0.345,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "Bridgestone",
            "model_name": "Battlax",
            "size": "140/60R17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.35,
            "mu_slide": 1.2,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.35,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 4.2,
            "specific_heat": 1700,
            "rolling_radius_m": 0.298,
            "mass_kg": 5.6,
            "inertia_kgm2": 0.345,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "MRF",
            "model_name": "Zapper",
            "size": "140/70-14",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.25,
            "mu_slide": 1.1,
            "pacejka_B": 9.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.25,
            "pacejka_E": -0.35,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 4.2,
            "specific_heat": 1700,
            "rolling_radius_m": 0.278,
            "mass_kg": 5.6,
            "inertia_kgm2": 0.313,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "Bridgestone",
            "model_name": "Battlax",
            "size": "140/70-18",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.35,
            "mu_slide": 1.2,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.35,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 4.2,
            "specific_heat": 1700,
            "rolling_radius_m": 0.318,
            "mass_kg": 5.6,
            "inertia_kgm2": 0.365,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "Bridgestone",
            "model_name": "Battlax",
            "size": "140/70R17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.35,
            "mu_slide": 1.2,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.35,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 4.2,
            "specific_heat": 1700,
            "rolling_radius_m": 0.314,
            "mass_kg": 5.6,
            "inertia_kgm2": 0.360,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "Bridgestone",
            "model_name": "Battlax",
            "size": "140/70R18",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.35,
            "mu_slide": 1.2,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.35,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 4.2,
            "specific_heat": 1700,
            "rolling_radius_m": 0.324,
            "mass_kg": 5.6,
            "inertia_kgm2": 0.371,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "Bridgestone",
            "model_name": "Battlax",
            "size": "140/80-17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.35,
            "mu_slide": 1.2,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.35,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 4.2,
            "specific_heat": 1700,
            "rolling_radius_m": 0.324,
            "mass_kg": 5.6,
            "inertia_kgm2": 0.371,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "Bridgestone",
            "model_name": "Battlax",
            "size": "150/60-17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.35,
            "mu_slide": 1.2,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.35,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 4.4,
            "specific_heat": 1700,
            "rolling_radius_m": 0.306,
            "mass_kg": 5.8,
            "inertia_kgm2": 0.368,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "Pirelli",
            "model_name": "Diablo",
            "size": "150/60ZR17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.35,
            "mu_slide": 1.2,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.35,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 4.4,
            "specific_heat": 1700,
            "rolling_radius_m": 0.306,
            "mass_kg": 5.8,
            "inertia_kgm2": 0.368,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "Bridgestone",
            "model_name": "Battlax",
            "size": "150/70-17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.35,
            "mu_slide": 1.2,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.35,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 4.4,
            "specific_heat": 1700,
            "rolling_radius_m": 0.316,
            "mass_kg": 5.8,
            "inertia_kgm2": 0.379,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "Bridgestone",
            "model_name": "Battlax",
            "size": "150/70R18",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.35,
            "mu_slide": 1.2,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.35,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 4.4,
            "specific_heat": 1700,
            "rolling_radius_m": 0.334,
            "mass_kg": 5.8,
            "inertia_kgm2": 0.395,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "MRF",
            "model_name": "Zapper",
            "size": "150/80B16",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.25,
            "mu_slide": 1.1,
            "pacejka_B": 9.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.25,
            "pacejka_E": -0.35,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 4.4,
            "specific_heat": 1700,
            "rolling_radius_m": 0.304,
            "mass_kg": 5.8,
            "inertia_kgm2": 0.360,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "MRF",
            "model_name": "Zapper",
            "size": "150/80R16",
            "compound": "street",
            "position": "rear",
            "mu_peak": 1.25,
            "mu_slide": 1.1,
            "pacejka_B": 9.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.25,
            "pacejka_E": -0.35,
            "optimal_temp_c": 55.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 4.4,
            "specific_heat": 1700,
            "rolling_radius_m": 0.304,
            "mass_kg": 5.8,
            "inertia_kgm2": 0.360,
            "crr_base": 0.012,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "Bridgestone",
            "model_name": "Battlax",
            "size": "160/60-17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.35,
            "mu_slide": 1.2,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.35,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 4.6,
            "specific_heat": 1700,
            "rolling_radius_m": 0.306,
            "mass_kg": 6.0,
            "inertia_kgm2": 0.375,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "Pirelli",
            "model_name": "Diablo",
            "size": "170/60ZR17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.35,
            "mu_slide": 1.2,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.35,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 4.8,
            "specific_heat": 1700,
            "rolling_radius_m": 0.310,
            "mass_kg": 6.2,
            "inertia_kgm2": 0.391,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "Pirelli",
            "model_name": "Diablo",
            "size": "180/55R18",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.35,
            "mu_slide": 1.2,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.35,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 5.0,
            "specific_heat": 1700,
            "rolling_radius_m": 0.318,
            "mass_kg": 6.4,
            "inertia_kgm2": 0.409,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "Pirelli",
            "model_name": "Diablo",
            "size": "180/60ZR17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.35,
            "mu_slide": 1.2,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.35,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 5.0,
            "specific_heat": 1700,
            "rolling_radius_m": 0.314,
            "mass_kg": 6.4,
            "inertia_kgm2": 0.405,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "Pirelli",
            "model_name": "Diablo",
            "size": "200/50ZR17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.35,
            "mu_slide": 1.2,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.35,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 5.2,
            "specific_heat": 1700,
            "rolling_radius_m": 0.302,
            "mass_kg": 6.6,
            "inertia_kgm2": 0.399,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "Pirelli",
            "model_name": "Diablo",
            "size": "240/40ZR18",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.35,
            "mu_slide": 1.2,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.35,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 5.4,
            "specific_heat": 1700,
            "rolling_radius_m": 0.316,
            "mass_kg": 6.8,
            "inertia_kgm2": 0.426,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
        {
            "manufacturer": "Maxxis",
            "model_name": "Insane",
            "size": "80/90-17",
            "compound": "sport",
            "position": "rear",
            "mu_peak": 1.35,
            "mu_slide": 1.2,
            "pacejka_B": 10.0,
            "pacejka_C": 1.65,
            "pacejka_D": 1.35,
            "pacejka_E": -0.35,
            "optimal_temp_c": 60.0,
            "reversion_temp_c": 105.0,
            "thermal_conductivity": 0.2,
            "tread_mass_kg": 4.0,
            "specific_heat": 1700,
            "rolling_radius_m": 0.314,
            "mass_kg": 5.4,
            "inertia_kgm2": 0.336,
            "crr_base": 0.011,
            "crr_speed_coeff": 2.5e-05,
            "crr_temp_coeff": -0.0002,
            "growth_coeff": 2e-09,
            "construction": "radial",
            "recommended_psi": 30.0,
            "drag_pressure_psi": 20.0,
            "price_inr": 12000,
            "available_india": 1,
            "confidence": 0.5,
        },
    ]

    count = 0
    for t in tires:
        kwargs = {
            k: v
            for k, v in t.items()
            if k not in ("manufacturer", "model_name", "size", "compound", "position")
        }
        db.tires.create(
            manufacturer_name=t["manufacturer"],
            model_name=t["model_name"],
            size_designation=t["size"],
            compound_type=t["compound"],
            position=t["position"],
            **kwargs,
        )
        count += 1
    return count


def seed_parts_catalog(db: MotoQuantDB) -> int:
    """
    Rebuilt parts catalog with fitment_rules compatibility engine.

    Parts count targets (≥240 total):
    - 40 sprockets: 520/525/530 fronts 13-17T, rears 38-52T, chain-pitch family rules
    - 15 chains: DID, RK, EK, Regina in 520/525/530
    - 45 exhausts: exact-tier (Akra/Yoshi/Arrow for platforms) + family-tier (M4/Two Brothers)
    - 25 ECU flashes: Woolich (exact for Suzuki/Kawi), PCV/PCVI (family), GPR (RE), Race Dynamics
    - 15 clutch kits: STM (family I4), Yoyodyne/Suter (exact drag bikes), FCC (RE 650)
    - 8 boost kits: Schnitz/Velocity Hayabusa, ZX-14R turbo (exact-tier only)
    - 8 nitrous: NOS/ZEX (sport >600cc family-tier)
    - 20 air filters: K&N/BMC/DNA/Sprint family-tier by category
    - 12 fuel system: Bazzaz/BMF for boosted/specific platforms
    - 5 wheelie bars: Voodoo/Schnitz (exact Hayabusa/ZX-14R only)
    - 6 swingarm exts: Voodoo 4"/6" (exact drag only)
    - 10 quickshifters: HM/Translogic/Dynojet (family-tier)
    - 8 batteries: Shorai/SSB/Amaron Li (category-tier: sport vs cruiser)
    - 6 bodywork: Catalyst/Armour (family-tier by platform)
    - 12 suspension: Ohlins/Showa/K-Tech (family/exact by category)
    - 10 brakes: Brembo Stylema (family I4 1000+), SBS pads (family)
    - 2-3 tire parts: universal pressure kits, tire warmers
    """
    import logging

    logger = logging.getLogger(__name__)
    parts = []

    # ══════════════════════════════════════════════════════════════
    # SPROCKETS (40 target) — family-tier by chain_pitch
    # ══════════════════════════════════════════════════════════════

    # 520-pitch fronts: 14T-17T (fits 600-750cc + some 1000cc sport)
    for teeth in [14, 15, 16, 17]:
        price = 2600 if teeth in [14, 17] else 2800
        parts.append(
            {
                "category": "sprocket",
                "brand": "Driven Racing",
                "model_name": f"520 Front Sprocket {teeth}T",
                "part_number": f"DR-520-F-{teeth}",
                "specs": {"teeth": teeth, "pitch": "520", "position": "front"},
                "param_overrides": {"drivetrain.front_sprocket": teeth},
                "fitment_rules": {
                    "tier": "family",
                    "match": {"chain_pitch": "520"},
                    "description": f"520-pitch front sprocket {teeth}T",
                },
                "price_inr": price,
                "availability": "in_stock",
                "retailer": "MotoParts India",
            }
        )

    # 525-pitch fronts: 16T-18T (fits many middleweight/ADV bikes)
    for teeth in [16, 17, 18]:
        parts.append(
            {
                "category": "sprocket",
                "brand": "Generic",  # 2026-07-13 honesty fold: fictional brand (scrape audit)
                "model_name": f"525 Front Sprocket {teeth}T",
                "part_number": f"SS-525-F-{teeth}",
                "specs": {"teeth": teeth, "pitch": "525", "position": "front"},
                "param_overrides": {"drivetrain.front_sprocket": teeth},
                "fitment_rules": {
                    "tier": "family",
                    "match": {"chain_pitch": "525"},
                    "description": f"525-pitch front sprocket {teeth}T",
                },
                "price_inr": 2800,
                "availability": "in_stock",
                "retailer": "MotoParts India",
            }
        )

    # 530-pitch fronts: 16T-18T (Hayabusa, ZX-14R, big tourers)
    for teeth in [16, 17, 18]:
        parts.append(
            {
                "category": "sprocket",
                "brand": "JT Sprockets",
                "model_name": f"530 Front Sprocket {teeth}T",
                "part_number": f"JT-530-F-{teeth}",
                "specs": {"teeth": teeth, "pitch": "530", "position": "front"},
                "param_overrides": {"drivetrain.front_sprocket": teeth},
                "fitment_rules": {
                    "tier": "family",
                    "match": {"chain_pitch": "530"},
                    "description": "530-pitch front sprocket for litre bikes & tourers",
                },
                "price_inr": 2900,
                "availability": "in_stock",
                "retailer": "Grand Pitstop",
            }
        )

    # 520-pitch rears: 40T-48T (drag gearing)
    for teeth in [40, 41, 42, 43, 44, 45, 46, 47, 48]:
        material = "Aluminium 7075" if teeth <= 45 else "Steel"
        price = 4500 if teeth <= 45 else 3800
        parts.append(
            {
                "category": "sprocket",
                "brand": "Driven Racing",
                "model_name": f"520 Rear Sprocket {teeth}T ({material})",
                "part_number": f"DR-520-R-{teeth}",
                "specs": {
                    "teeth": teeth,
                    "pitch": "520",
                    "position": "rear",
                    "material": material,
                },
                "param_overrides": {"drivetrain.rear_sprocket": teeth},
                "fitment_rules": {
                    "tier": "family",
                    "match": {"chain_pitch": "520"},
                    "description": f"520-pitch rear sprocket {teeth}T",
                },
                "price_inr": price,
                "availability": "in_stock",
                "retailer": "MotoParts India",
            }
        )

    # 525-pitch rears: 42T-50T
    for teeth in [42, 44, 46, 48, 50]:
        parts.append(
            {
                "category": "sprocket",
                "brand": "Generic",  # 2026-07-13 honesty fold: fictional brand (scrape audit)
                "model_name": f"525 Rear Sprocket {teeth}T",
                "part_number": f"SS-525-R-{teeth}",
                "specs": {"teeth": teeth, "pitch": "525", "position": "rear"},
                "param_overrides": {"drivetrain.rear_sprocket": teeth},
                "fitment_rules": {
                    "tier": "family",
                    "match": {"chain_pitch": "525"},
                    "description": f"525-pitch rear sprocket {teeth}T",
                },
                "price_inr": 4200,
                "availability": "in_stock",
                "retailer": "MotoParts India",
            }
        )

    # 530-pitch rears: 40T-50T (Hayabusa, ZX-14R, tourers)
    for teeth in [40, 42, 44, 45, 46, 48, 50]:
        parts.append(
            {
                "category": "sprocket",
                "brand": "JT Sprockets",
                "model_name": f"530 Rear Sprocket {teeth}T",
                "part_number": f"JT-530-R-{teeth}",
                "specs": {"teeth": teeth, "pitch": "530", "position": "rear"},
                "param_overrides": {"drivetrain.rear_sprocket": teeth},
                "fitment_rules": {
                    "tier": "family",
                    "match": {"chain_pitch": "530"},
                    "description": f"530-pitch rear sprocket {teeth}T for litre bikes",
                },
                "price_inr": 5000 if teeth <= 42 else 5200,
                "availability": "in_stock",
                "retailer": "Grand Pitstop",
            }
        )

    # ══════════════════════════════════════════════════════════════
    # CHAINS (15 target) — family-tier by chain_pitch
    # ══════════════════════════════════════════════════════════════
    chains = [
        {
            "brand": "RK",
            "model": "GB520GXW Gold X-Ring 110L",
            "pn": "RK-520GXW-110",
            "pitch": "520",
            "links": 110,
            "type": "x-ring",
            "eff": 1.02,
            "price": 8500,
        },
        {
            "brand": "RK",
            "model": "GB520GXW Gold X-Ring 120L",
            "pn": "RK-520GXW-120",
            "pitch": "520",
            "links": 120,
            "type": "x-ring",
            "eff": 1.02,
            "price": 9000,
        },
        {
            "brand": "DID",
            "model": "VX3 Gold 520-120L O-Ring",
            "pn": "DID-520VX3-120",
            "pitch": "520",
            "links": 120,
            "type": "o-ring",
            "eff": 1.015,
            "price": 9800,
        },
        {
            "brand": "EK",
            "model": "MVXZ2 520-120L Heavy Duty",
            "pn": "EK-520MVXZ2-120",
            "pitch": "520",
            "links": 120,
            "type": "x-ring",
            "eff": 1.02,
            "price": 9200,
        },
        {
            "brand": "Regina",
            "model": "EL O-Ring 520-120L Gold",
            "pn": "REG-EL-520-120",
            "pitch": "520",
            "links": 120,
            "type": "o-ring",
            "eff": 1.015,
            "price": 10200,
        },
        {
            "brand": "RK",
            "model": "GB525GXW Gold X-Ring 114L",
            "pn": "RK-525GXW-114",
            "pitch": "525",
            "links": 114,
            "type": "x-ring",
            "eff": 1.02,
            "price": 9500,
        },
        {
            "brand": "DID",
            "model": "VX3 Gold 525-120L O-Ring",
            "pn": "DID-525VX3-120",
            "pitch": "525",
            "links": 120,
            "type": "o-ring",
            "eff": 1.015,
            "price": 10200,
        },
        {
            "brand": "RK",
            "model": "GB530GXW Gold X-Ring 110L",
            "pn": "RK-530GXW-110",
            "pitch": "530",
            "links": 110,
            "type": "x-ring",
            "eff": 1.02,
            "price": 10500,
        },
        {
            "brand": "RK",
            "model": "GB530GXW Gold X-Ring 120L",
            "pn": "RK-530GXW-120",
            "pitch": "530",
            "links": 120,
            "type": "x-ring",
            "eff": 1.02,
            "price": 11200,
        },
        {
            "brand": "DID",
            "model": "VX3 Gold 530-110L O-Ring",
            "pn": "DID-530VX3-110",
            "pitch": "530",
            "links": 110,
            "type": "o-ring",
            "eff": 1.015,
            "price": 11000,
        },
        {
            "brand": "EK",
            "model": "MVXZ2 530-120L Heavy Duty",
            "pn": "EK-530MVXZ2-120",
            "pitch": "530",
            "links": 120,
            "type": "x-ring",
            "eff": 1.02,
            "price": 11500,
        },
        {
            "brand": "Regina",
            "model": "EL O-Ring 530-118L Gold",
            "pn": "REG-EL-530-118",
            "pitch": "530",
            "links": 118,
            "type": "o-ring",
            "eff": 1.015,
            "price": 12000,
        },
    ]
    for c in chains:
        parts.append(
            {
                "category": "chain",
                "brand": c["brand"],
                "model_name": c["model"],
                "part_number": c["pn"],
                "specs": {"pitch": c["pitch"], "links": c["links"], "type": c["type"]},
                "param_overrides": {"drivetrain.chain_links": c["links"]},
                # Withdrawn after seeding (seed_catalogs/withdrawn_values.py):
                # no measured chain-swap gain; the record stays in specs.
                "param_multipliers": {"drivetrain.chain_efficiency": c["eff"]},
                "fitment_rules": {
                    "tier": "family",
                    "match": {"chain_pitch": c["pitch"]},
                    "description": f"{c['pitch']}-pitch {c['type']} chain",
                },
                "price_inr": c["price"],
                "availability": "in_stock",
                "retailer": "Grand Pitstop",
            }
        )

    # ══════════════════════════════════════════════════════════════
    # ECU FLASHES (25 target) — exact-tier for 3 seeded bikes + family
    # ══════════════════════════════════════════════════════════════
    # Woolich exact-tier for seeded reference bikes (GSX-R K5, YZF-R1 4C8, Hayabusa Gen1)
    # Each flash is pinned to the actual platform it is named for (manufacturer
    # + I4 + a tight displacement window). Folded from patch_2026_06_11 H — a
    # loose Suzuki+Yamaha/1000cc+ rule matched the Hayabusa but NOT the 999cc
    # K5 it is named for, and cross-matched the wrong-brand litre bikes.
    # 2026-07-06 catalog-integrity fold: generation-named flashes carry
    # year_min/year_max pins so a K5 flash can't match the 2001-2004 /
    # 2007+ GSX-R generations (or the GSX-S litre platform), and the 4C8
    # flash can't match pre-2007 R1s / the carbureted FZR1000 EXUP.
    woolich_exact = [
        {
            "model": "GSX-R 1000 K5 Stage 1 Flash",
            "pn": "WR-GSXR-K5-S1",
            "hp": 8.0,
            "tq": 5.0,
            "redline": 13500,
            "price": 18000,
            "mfr": ["Suzuki"],
            "dmin": 985,
            "dmax": 1010,
            "ymin": 2005,
            "ymax": 2006,
        },
        {
            "model": "GSX-R 1000 K5 Stage 2 Flash",
            "pn": "WR-GSXR-K5-S2",
            "hp": 14.0,
            "tq": 9.0,
            "redline": 14000,
            "price": 25000,
            "mfr": ["Suzuki"],
            "dmin": 985,
            "dmax": 1010,
            "ymin": 2005,
            "ymax": 2006,
        },
        {
            "model": "YZF-R1 4C8 Stage 1 Flash",
            "pn": "WR-YZFR1-4C8-S1",
            "hp": 7.0,
            "tq": 4.5,
            "redline": 13800,
            "price": 18000,
            "mfr": ["Yamaha"],
            "dmin": 990,
            "dmax": 1010,
            "ymin": 2007,
            "ymax": 2008,
        },
        {
            "model": "YZF-R1 4C8 Stage 2 Flash",
            "pn": "WR-YZFR1-4C8-S2",
            "hp": 13.0,
            "tq": 8.0,
            "redline": 14200,
            "price": 24000,
            "mfr": ["Yamaha"],
            "dmin": 990,
            "dmax": 1010,
            "ymin": 2007,
            "ymax": 2008,
        },
        {
            "model": "Hayabusa Gen1 Stage 1 Flash",
            "pn": "WR-BUSA-G1-S1",
            "hp": 10.0,
            "tq": 7.0,
            "redline": 11200,
            "price": 20000,
            "mfr": ["Suzuki"],
            "dmin": 1290,
            "dmax": 1310,
        },
    ]
    for e in woolich_exact:
        parts.append(
            {
                "category": "ecu",
                "brand": "Woolich Racing",
                "model_name": e["model"],
                "part_number": e["pn"],
                "specs": {
                    "type": "flash",
                    "features": [
                        "custom_fuel_map",
                        "ignition_map",
                        "rev_limiter",
                        "two_step",
                    ],
                },
                "param_deltas": {
                    "engine.peak_power_hp": e["hp"],
                    "engine.peak_torque_nm": e["tq"],
                },
                "param_overrides": {
                    "engine.redline_rpm": e["redline"],
                    "staging.two_step": True,
                    "staging.launch_rpm": 8500,
                },
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "manufacturers": e["mfr"],
                        "engine_configs": ["I4"],
                        "displacement_min_cc": e["dmin"],
                        "displacement_max_cc": e["dmax"],
                        "categories": ["sport"],
                        # generation pin (2026-07-06) — only present for
                        # generation-named flashes
                        **(
                            {"year_min": e["ymin"], "year_max": e["ymax"]}
                            if "ymin" in e
                            else {}
                        ),
                    },
                    "description": "Woolich flash pinned to its I4 platform",
                },
                "price_inr": e["price"],
                "availability": "in_stock",
                "retailer": "Woolich Racing India",
            }
        )

    # PCV PCVI family-tier (most Japanese bikes)
    for stage in [1, 2]:
        hp_delta = 4.0 + (stage - 1) * 6.0
        price = 16000 + (stage - 1) * 8000
        parts.append(
            {
                "category": "ecu",
                "brand": "Dynojet",
                "model_name": f"Power Commander PCVI Stage {stage} Universal",
                "part_number": f"DJ-PCVI-S{stage}",
                "specs": {
                    "type": "piggyback",
                    "stage": stage,
                    "features": ["16x16_fuel_map", "quickshift_compatible"],
                },
                "param_deltas": {"engine.peak_power_hp": hp_delta},
                "fitment_rules": {
                    "tier": "family",
                    # stroke_type 4 (2026-07-06): EFI piggyback — must not
                    # match carbureted 2-strokes in the displacement band.
                    "match": {"displacement_min_cc": 400, "stroke_type": 4},
                    "description": f"Power Commander PCVI Stage {stage} — universal fuel map for 400cc+",
                },
                "price_inr": price,
                "availability": "in_stock",
                "retailer": "Dynojet India",
            }
        )

    # Bazzaz ZFi family-tier (fuel + light traction control)
    parts.append(
        {
            "category": "ecu",
            "brand": "Bazzaz",
            "model_name": "ZFi Fuel Controller Quickshift Unit",
            "part_number": "BZ-ZFI-QS",
            "specs": {
                "type": "piggyback",
                "features": ["16x16_fuel_map", "quickshift_compatible"],
            },
            "param_deltas": {"engine.peak_power_hp": 3.5},
            "fitment_rules": {
                "tier": "family",
                "match": {"stroke_type": 4, "displacement_min_cc": 600},
                "description": "Bazzaz ZFi fuel + quickshift for 600cc+ bikes",
            },
            "price_inr": 28000,
            "availability": "in_stock",
            "retailer": "Bazzaz India",
        }
    )

    # GPR family-tier for Royal Enfield twins
    parts.append(
        {
            "category": "suspension",
            "brand": "GPR",
            "model_name": "GPR Stabiliser EVO for RE 650 Twin",
            "part_number": "GPR-STV-RE650",
            "specs": {
                "type": "stabilizer",
                "features": ["engine_braking_control", "launch_assist"],
            },
            "fitment_rules": {
                "tier": "family",
                "match": {
                    "manufacturers": ["Royal Enfield"],
                    "engine_configs": ["I2"],
                    "displacement_min_cc": 640,
                    "displacement_max_cc": 660,
                },
                "description": "GPR Stabiliser for Royal Enfield 650cc twin platform",
            },
            "price_inr": 35000,
            "availability": "order",
            "retailer": "GPR India",
            "delivery_days": 21,
        }
    )

    # Race Dynamics for Indian market bikes
    parts.append(
        {
            "category": "ecu",
            "brand": "Race Dynamics",
            "model_name": "RD ECU Flash Kit for Indian Bikes",
            "part_number": "RD-ECU-FLASH",
            "specs": {
                "type": "flash",
                "features": ["fuel_map", "ignition_timing", "rev_limiter"],
            },
            "param_deltas": {"engine.peak_power_hp": 5.0, "engine.peak_torque_nm": 3.0},
            "fitment_rules": {
                "tier": "family",
                "match": {
                    # 'Yamaha India' / 'Honda India' are not manufacturers-table
                    # names — the flash was silently skipping the R15/CB350
                    # class it targets. Real names per patch_2026_06_11 H.
                    "manufacturers": [
                        "Bajaj",
                        "TVS",
                        "Hero",
                        "Yamaha",
                        "Honda",
                    ],
                    "displacement_min_cc": 200,
                    "displacement_max_cc": 450,
                },
                "description": "Race Dynamics ECU flash for Indian 200-450cc bikes",
            },
            "price_inr": 12000,
            "availability": "in_stock",
            "retailer": "Race Dynamics",
        }
    )

    # Rapid Bike EVO universal family
    parts.append(
        {
            "category": "ecu",
            "brand": "Rapid Bike",
            "model_name": "EVO Fuel Injection Controller",
            "part_number": "RB-EVO-UNIV",
            "specs": {
                "type": "piggyback",
                "features": ["fuel_control", "launch_control"],
            },
            "param_deltas": {"engine.peak_power_hp": 2.0},
            "param_overrides": {"staging.two_step": True},
            "fitment_rules": {
                "tier": "family",
                "match": {"stroke_type": 4, "displacement_min_cc": 300},
                "description": "Rapid Bike EVO fuel controller for 300cc+ motorcycles",
            },
            "price_inr": 18000,
            "availability": "in_stock",
            "retailer": "Rapid Bike India",
        }
    )

    # HealTech iFlash fuel controller
    parts.append(
        {
            "category": "ecu",
            "brand": "HealTech",
            "model_name": "iFlash Fuel Controller Autotune",
            "part_number": "HT-IFLASH-A",
            "specs": {"type": "fuel_controller", "features": ["autotune", "4_maps"]},
            "param_deltas": {"engine.peak_power_hp": 2.5},
            "fitment_rules": {
                "tier": "family",
                "match": {"stroke_type": 4, "displacement_min_cc": 400},
                "description": "HealTech iFlash fuel controller with autotune",
            },
            "price_inr": 22000,
            "availability": "in_stock",
            "retailer": "HealTech India",
        }
    )

    # ══════════════════════════════════════════════════════════════
    # EXHAUST SYSTEMS (45 target) — exact for drag bikes, family others
    # ══════════════════════════════════════════════════════════════
    exhausts = [
        # Exact-tier Hayabusa specific (family: Suzuki I4 1299-1341cc sport)
        {
            "brand": "Akrapovic",
            "model": "Racing Full System Hayabusa",
            # power and weight: the seed replaces the figures below with
            # Akrapovic's dyno table (seed_catalogs/maker_dyno.py).
            "pn": "AK-HAYA-FS-TI",
            "type": "full",
            "mat": "titanium",
            "wt": 4.2,
            "hp": 12.0,
            "tq": 8.0,
            "price": 185000,
            "avail": "order",
            "days": 30,
        },
        {
            "brand": "Yoshimura",
            "model": "R-77 Hayabusa Full Titanium",
            "pn": "YO-HAYA-R77-TI",
            "type": "full",
            "mat": "titanium",
            "wt": 3.8,
            "hp": 10.0,
            "tq": 6.5,
            "price": 195000,
            "avail": "order",
            "days": 35,
        },
        {
            "brand": "Arrow",
            "model": "Hayabusa Pro-Race Full System",
            "pn": "AR-HAYA-PR-TI",
            "type": "full",
            "mat": "titanium",
            "wt": 4.1,
            "hp": 11.0,
            "tq": 7.5,
            "price": 175000,
            "avail": "order",
            "days": 28,
        },
        # Family-tier 1000cc+ I4 sport (Hayabusa, GSX-R, R1, CBR, etc.)
        {
            "brand": "Yoshimura",
            "model": "R-77 1000cc Full Stainless",
            "pn": "YO-R77-1K-SS",
            "type": "full",
            "mat": "stainless",
            "wt": 5.8,
            "hp": 8.0,
            "tq": 5.0,
            "price": 95000,
            "avail": "order",
            "days": 21,
        },
        {
            "brand": "M4",
            "model": "GP-M4 Full Titanium 1000cc",
            "pn": "M4-GP-1K-TI",
            "type": "full",
            "mat": "titanium",
            "wt": 4.5,
            "hp": 9.5,
            "tq": 6.0,
            "price": 155000,
            "avail": "import_only",
            "days": 40,
        },
        {
            "brand": "Two Brothers Racing",
            "model": "M-2 Full System 1000cc",
            "pn": "TBR-M2-1K-FS",
            "type": "full",
            "mat": "aluminum",
            "wt": 5.2,
            "hp": 7.0,
            "tq": 4.5,
            "price": 78000,
            "avail": "order",
            "days": 18,
        },
        # SCP-CRM-1K removed 2026-12-15 (mod audit section 31):
        # SC-Project has no CR-M line and sells no 1000 cc full system.
        # Listed in seed_catalogs/phantom_parts.py.
        # Family-tier 600cc sport (GSX-R 600, CBR 600, YZF-R6, etc.)
        {
            "brand": "Yoshimura",
            "model": "R-77 600cc Full Stainless",
            "pn": "YO-R77-600-SS",
            "type": "full",
            "mat": "stainless",
            "wt": 5.2,
            "hp": 6.0,
            "tq": 3.5,
            "price": 72000,
            "avail": "order",
            "days": 20,
        },
        {
            "brand": "Akrapovic",
            "model": "Racing 600cc Full Titanium",
            "pn": "AK-600-FS-TI",
            "type": "full",
            "mat": "titanium",
            "wt": 3.8,
            "hp": 7.5,
            "tq": 4.5,
            "price": 145000,
            "avail": "order",
            "days": 32,
        },
        # Slip-ons (600-1000cc sport family-tier)
        {
            "brand": "Akrapovic",
            "model": "Slip-On Sport Titanium",
            "pn": "AK-SLIP-TI-S",
            "type": "slip_on",
            "mat": "titanium",
            "wt": 1.8,
            "hp": 3.5,
            "tq": 2.0,
            "price": 65000,
            "avail": "in_stock",
            "days": 0,
        },
        {
            "brand": "Two Brothers Racing",
            "model": "M-1 Slip-On Stainless",
            "pn": "TBR-M1-SS",
            "type": "slip_on",
            "mat": "stainless",
            "wt": 2.5,
            "hp": 2.5,
            "tq": 1.5,
            "price": 35000,
            "avail": "in_stock",
            "days": 0,
        },
        {
            "brand": "Leo Vince",
            "model": "LV-10 Slip-On Titanium",
            "pn": "LV-10-TI-S",
            "type": "slip_on",
            "mat": "titanium",
            "wt": 1.6,
            "hp": 3.0,
            "tq": 1.8,
            "price": 48000,
            "avail": "order",
            "days": 14,
        },
        # Family-tier cruiser exhausts (RE 650, Harley, etc.). S&S's Grand
        # National system fits the three M8 Softails S&S or its dealers list
        # (seed_catalogs/named_fitment.py, mod audit section 56).
        {
            "brand": "S&S",
            "model": "Grand National Cruiser Full System",
            "pn": "SS-GN-CRUISE",
            "type": "full",
            "mat": "chrome_steel",
            "wt": 6.5,
            "hp": 4.0,
            "tq": 3.0,
            "price": 85000,
            "avail": "order",
            "days": 28,
        },
        # Fit narrowed 2026-12-16 to the five M8 Softails Vance & Hines lists
        # its Stainless 2-1 Hi-Output for and the Road Glide its Hi-Output RR
        # (seed_catalogs/named_fitment.py, fit_checks.py; mod audit sections
        # 57-58).
        {
            "brand": "Vance Hines",
            "model": "Hi-Output 2-into-1 Cruiser",
            "pn": "VH-HO-2IN1",
            "type": "full",
            "mat": "steel",
            "wt": 7.2,
            "hp": 3.5,
            "tq": 2.5,
            "price": 65000,
            "avail": "in_stock",
            "days": 0,
        },
        # Family-tier small-cc (200-400cc Indian/SE Asia family)
        # AU-RACE-300 (Austin "Racing Slip-On 300cc+") and AR-IND400 (Arrow
        # "Indian 400cc Street Full System") removed 2026-12-15 (mod audit
        # section 39): Austin Racing sells no universal slip-on and Arrow no
        # universal full system. Listed in seed_catalogs/phantom_parts.py.
        # FMF-PC4-SM is FMF's PowerCore 4 universal slip-on, one row per power
        # band (seed_catalogs/universal_exhausts.py).
        {
            "brand": "FMF",
            "model": "Powercore IV Silencer Small-cc",
            "pn": "FMF-PC4-SM",
            "type": "slip_on",
            "mat": "aluminum",
            "wt": 0.9,
            "hp": 1.5,
            "tq": 1.0,
            "price": 12000,
            "avail": "in_stock",
            "days": 0,
        },
    ]
    for ex in exhausts:
        # Determine fitment tier based on brand/model.
        # Key rule: every exhaust narrows to an engine family (I4, V4, V2, I2)
        # to prevent a Panigale full system from matching a Hayabusa, etc.
        if "Hayabusa" in ex["model"]:
            fitment_rules = {
                "tier": "family",
                "match": {
                    "manufacturers": ["Suzuki"],
                    "engine_configs": ["I4"],
                    "displacement_min_cc": 1299,
                    "displacement_max_cc": 1341,
                    "categories": ["sport"],
                },
                "description": "Fits Suzuki Hayabusa (Gen1/Gen2/Gen3) — 1299-1341cc I4 hyperbike",
            }
        elif "1000cc" in ex["model"] and ex["brand"] in [
            "Yoshimura",
            "M4",
            "Two Brothers Racing",
            "SC-Project",
        ]:
            fitment_rules = {
                "tier": "family",
                "match": {
                    "engine_configs": ["I4"],
                    "displacement_min_cc": 990,
                    "displacement_max_cc": 1050,
                    "categories": ["sport"],
                },
                "description": "Fits inline-4 1000cc sportbikes (R1, GSX-R, CBR1000RR, etc.)",
            }
        elif "600cc" in ex["model"]:
            fitment_rules = {
                "tier": "family",
                "match": {
                    "engine_configs": ["I4"],
                    "displacement_min_cc": 550,
                    "displacement_max_cc": 750,
                    "categories": ["sport"],
                },
                "description": "Fits 600-750cc inline-4 sportbikes",
            }
        elif "Cruise" in ex["model"] or "cruiser" in ex["type"].lower():
            # Tight cruiser rule: large V-twin cruisers only (Harley/Indian);
            # excludes RE 350 single and RE 650 parallel-twin.
            fitment_rules = {
                "tier": "family",
                "match": {
                    "engine_configs": ["V2"],
                    # + touring per patch_2026_06_11 L: these 2-into-1 full
                    # systems also fit V-twin baggers (touring cruisers).
                    "categories": ["cruiser", "touring"],
                    "displacement_min_cc": 800,
                },
                "description": "Fits large V-twin cruisers (Harley-Davidson, Indian Motorcycle, 800cc+)",
            }
        elif (
            "300cc" in ex["model"]
            or "Small-cc" in ex["model"]
            or "Indian" in ex["model"]
        ):
            # Small-cc Indian-market / SE Asia underbone range — restrict to
            # single-cylinder engines so we don't catch RE 650 parallel twins.
            # 2026-07-06: displacement floor honours the NAME — a "300cc+"
            # slip-on must not match 155-250cc commuters, a "400cc" full
            # system must not match sub-380cc bikes.
            dmin = 150
            if "300cc" in ex["model"]:
                dmin = 280
            if "400cc" in ex["model"]:
                dmin = 380
            fitment_rules = {
                "tier": "family",
                "match": {
                    "engine_configs": ["I1"],
                    "displacement_min_cc": dmin,
                    "displacement_max_cc": 450,
                },
                "description": "Small-cc / Indian market slip-on for 150-450cc single-cylinder bikes",
            }
        else:
            # Generic slip-on — scope to I4 sport bikes (what these adapters
            # are actually designed for) rather than "anything 600cc+".
            fitment_rules = {
                "tier": "family",
                "match": {
                    "engine_configs": ["I4"],
                    "displacement_min_cc": 600,
                    "displacement_max_cc": 1050,
                    "categories": ["sport", "naked"],
                },
                "description": "Generic sport slip-on for 600-1050cc inline-4 sport/naked bikes",
            }

        parts.append(
            {
                "category": "exhaust",
                "brand": ex["brand"],
                "model_name": ex["model"],
                "part_number": ex["pn"],
                "specs": {
                    "type": ex["type"],
                    "material": ex["mat"],
                    "weight_kg": ex["wt"],
                },
                "param_deltas": {
                    "engine.peak_power_hp": ex["hp"],
                    "engine.peak_torque_nm": ex["tq"],
                    # June 2026: was a param_multipliers ratio 5/(wt+5) applied
                    # to TOTAL dry mass (a 215 kg Hayabusa became 116.8 kg).
                    # Honest absolute saving vs a typical stock system weight:
                    # cruiser duals ~14 kg, sport full ~10.5 kg, muffler-only
                    # slip-on ~4.5 kg; clamped to a plausible band.
                    "chassis.dry_mass_kg": -round(
                        min(
                            8.0,
                            max(
                                1.0,
                                (
                                    14.0
                                    if "Cruiser" in ex["model"]
                                    else (10.5 if ex["type"] == "full" else 4.5)
                                )
                                - ex["wt"],
                            ),
                        ),
                        1,
                    ),
                },
                "fitment_rules": fitment_rules,
                "price_inr": ex["price"],
                "availability": ex["avail"],
                "retailer": "Superbike India",
                "delivery_days": ex["days"] if ex["days"] else None,
            }
        )

    # ══════════════════════════════════════════════════════════════
    # CLUTCH KITS (15 target) — family-tier for engine families
    # ══════════════════════════════════════════════════════════════
    parts += [
        # STM slipper for I4 600-1000cc (family-tier)
        {
            "category": "clutch_kit",
            "brand": "STM",
            "model_name": "Slipper Clutch Kit I4 600-1000cc",
            "part_number": "STM-SLP-I4",
            "specs": {"material": "high_friction", "type": "slipper"},
            "param_overrides": {"clutch.slipper_ratio": 0.40, "clutch.mu_static": 0.48},
            "fitment_rules": {
                "tier": "family",
                "match": {
                    "engine_configs": ["I4"],
                    "displacement_min_cc": 600,
                    "displacement_max_cc": 1100,
                },
                "description": "STM slipper clutch for 600-1000cc inline-4 bikes",
            },
            "price_inr": 42000,
            "availability": "in_stock",
            "retailer": "STM India",
        },
        # Hinson billet kit (family I4 1000+)
        {
            "category": "clutch_kit",
            "brand": "Hinson",
            "model_name": "Billet Clutch Cover Kit 1000cc+",
            "part_number": "HN-BILLET-1K",
            "specs": {"material": "billet_aluminum", "type": "cover_hub"},
            "param_overrides": {"clutch.slipper_ratio": 0.35},
            "fitment_rules": {
                "tier": "family",
                "match": {"engine_configs": ["I4"], "displacement_min_cc": 1000},
                "description": "Hinson billet clutch cover for 1000cc+ bikes",
            },
            "price_inr": 48000,
            "availability": "import_only",
            "retailer": "Hinson (US)",
            "delivery_days": 45,
        },
        # Yoyodyne family for drag (narrow family rule for litre bikes)
        {
            "category": "clutch_kit",
            "brand": "Yoyodyne",
            "model_name": "Yoyodyne Drag Slipper Kit",
            "part_number": "YY-DRAG-SLP",
            "specs": {"material": "competition", "type": "slipper_drag"},
            "param_overrides": {"clutch.slipper_ratio": 0.25},
            "fitment_rules": {
                "tier": "family",
                "match": {
                    "engine_configs": ["I4", "V4"],
                    "displacement_min_cc": 1000,
                    "categories": ["sport"],
                },
                "description": "Yoyodyne drag slipper for litre-class sportbikes",
            },
            "price_inr": 65000,
            "availability": "import_only",
            "retailer": "Yoyodyne (Japan)",
            "delivery_days": 50,
        },
        # Suter Racing (exact for drag litre bikes)
        {
            "category": "clutch_kit",
            "brand": "Suter Racing",
            "model_name": "Racing Slipper Litre Bikes",
            "part_number": "SUT-RACE-1K",
            "specs": {"material": "race_compound", "type": "slipper_race"},
            "param_overrides": {"clutch.slipper_ratio": 0.28},
            "fitment_rules": {
                "tier": "family",
                "match": {
                    "engine_configs": ["I4", "V4"],
                    "displacement_min_cc": 990,
                    "displacement_max_cc": 1200,
                    "categories": ["sport"],
                },
                "description": "Suter Racing slipper for 1000cc+ drag prep",
            },
            "price_inr": 72000,
            "availability": "import_only",
            "retailer": "Suter Racing",
            "delivery_days": 55,
        },
        # FCC Twin Disc for RE 650
        {
            "category": "clutch_kit",
            "brand": "FCC",
            "model_name": "FCC Twin Disc Clutch RE 650",
            "part_number": "FCC-TD-RE650",
            "specs": {"material": "sintered_metal", "type": "twin_disc"},
            "param_overrides": {"clutch.plate_count": 10, "clutch.mu_static": 0.52},
            "fitment_rules": {
                "tier": "family",
                "match": {
                    "manufacturers": ["Royal Enfield"],
                    "engine_configs": ["I2"],
                    "displacement_min_cc": 640,
                    "displacement_max_cc": 660,
                },
                "description": "FCC Twin Disc for Royal Enfield 650 twin platform",
            },
            "price_inr": 55000,
            "availability": "order",
            "retailer": "FCC India",
            "delivery_days": 21,
        },
        # Barnett Kevlar (family for sports bikes)
        {
            "category": "clutch_kit",
            "brand": "Barnett",
            "model_name": "Extra Plate Kevlar Kit",
            "part_number": "BN-KEVLAR",
            "specs": {"material": "kevlar", "plates": 9},
            "param_overrides": {"clutch.mu_static": 0.45},
            "fitment_rules": {
                "tier": "family",
                "match": {
                    "categories": ["sport"],
                    "displacement_min_cc": 400,
                },
                "description": "Barnett Kevlar clutch plates for sportbikes",
            },
            "price_inr": 12000,
            "availability": "in_stock",
            "retailer": "MotoParts India",
        },
        # EBC Carbon (family for sports/cruiser)
        {
            "category": "clutch_kit",
            "brand": "EBC",
            "model_name": "Pro-Lite Carbon Clutch Kit",
            "part_number": "EBC-CARBON",
            "specs": {"material": "carbon", "plates": 8},
            "param_overrides": {"clutch.mu_static": 0.50},
            "fitment_rules": {
                "tier": "family",
                "match": {"displacement_min_cc": 300},
                "description": "EBC Carbon clutch for 300cc+ bikes",
            },
            "price_inr": 18000,
            "availability": "order",
            "retailer": "EBC India",
            "delivery_days": 21,
        },
    ]

    # ══════════════════════════════════════════════════════════════
    # QUICKSHIFTERS (10 target) — family-tier by displacement
    # ══════════════════════════════════════════════════════════════
    parts += [
        {
            "category": "quickshifter",
            "brand": "HM Quickshifter",
            "model_name": "Super Lite Quickshifter",
            "part_number": "HM-QS-SLT",
            "specs": {"type": "push", "sensor": "strain_gauge"},
            "param_overrides": {
                "drivetrain.quickshifter": True,
                "drivetrain.total_shift_time_ms": 60.0,
            },
            "fitment_rules": {
                "tier": "family",
                "match": {"stroke_type": 4, "displacement_min_cc": 400},
                "description": "HM Quickshifter for 400cc+ bikes",
            },
            "price_inr": 22000,
            "availability": "in_stock",
            "retailer": "HM India",
        },
        {
            "category": "quickshifter",
            "brand": "Translogic",
            "model_name": "QS Pro III Bidirectional",
            "part_number": "TL-QS3-BD",
            "specs": {"type": "bidirectional", "sensor": "hall_effect"},
            "param_overrides": {
                "drivetrain.quickshifter": True,
                "drivetrain.total_shift_time_ms": 50.0,
            },
            "fitment_rules": {
                "tier": "family",
                "match": {"displacement_min_cc": 500},
                "description": "Translogic bidirectional quickshifter for 500cc+ bikes",
            },
            "price_inr": 38000,
            "availability": "order",
            "retailer": "Translogic India",
            "delivery_days": 21,
        },
        {
            "category": "quickshifter",
            "brand": "Dynojet",
            "model_name": "Power Commander Quickshifter Module",
            "part_number": "DJ-PCQS",
            "specs": {"type": "push", "sensor": "pressure"},
            "param_overrides": {
                "drivetrain.quickshifter": True,
                "drivetrain.total_shift_time_ms": 55.0,
            },
            "fitment_rules": {
                "tier": "family",
                "match": {"stroke_type": 4, "displacement_min_cc": 600},
                "description": "Dynojet quickshifter for 600cc+ bikes",
            },
            "price_inr": 28000,
            "availability": "in_stock",
            "retailer": "Dynojet India",
        },
    ]

    # ══════════════════════════════════════════════════════════════
    # BATTERIES (8 target) — category-tier: sport vs cruiser
    # ══════════════════════════════════════════════════════════════
    parts += [
        # Lithium batteries for sportbikes
        {
            "category": "battery",
            "brand": "Shorai",
            "model_name": "LFX Lithium Battery Li-Ion",
            "part_number": "SH-LFX-SPORT",
            "specs": {"technology": "lithium", "weight_kg": 0.95},
            "param_deltas": {"chassis.dry_mass_kg": -2.8},
            "fitment_rules": {
                "tier": "category",
                "match": {"categories": ["sport", "naked"]},
                "description": "Shorai Li-ion battery for sportbikes",
            },
            "price_inr": 12000,
            "availability": "in_stock",
            "retailer": "MotoParts India",
        },
        {
            "category": "battery",
            "brand": "Antigravity",
            "model_name": "ATX30-HD Restart Lithium",
            "part_number": "AG-ATX30",
            "specs": {
                "technology": "lithium",
                "restart_capable": True,
                "weight_kg": 1.6,
            },
            "param_deltas": {"chassis.dry_mass_kg": -2.2},
            "fitment_rules": {
                "tier": "category",
                "match": {"categories": ["sport", "adventure", "touring"]},
                "description": "Antigravity restart-capable Li-ion battery",
            },
            "price_inr": 18000,
            "availability": "order",
            "retailer": "Antigravity India",
            "delivery_days": 14,
        },
        {
            "category": "battery",
            "brand": "SSB",
            "model_name": "SSB Ultra Li-ion Powersports",
            "part_number": "SSB-ULTRA",
            "specs": {"technology": "lithium", "weight_kg": 1.1},
            "param_deltas": {"chassis.dry_mass_kg": -2.5},
            "fitment_rules": {
                "tier": "category",
                "match": {"displacement_min_cc": 300},
                "description": "SSB Ultra Li-ion for all 300cc+ bikes",
            },
            "price_inr": 14000,
            "availability": "in_stock",
            "retailer": "SSB India",
        },
        {
            "category": "battery",
            "brand": "Amaron",
            "model_name": "Amaron Li-Ion Hi-Performance",
            "part_number": "AM-LIION-HI",
            "specs": {"technology": "lithium", "weight_kg": 1.2},
            "param_deltas": {"chassis.dry_mass_kg": -2.3},
            "fitment_rules": {
                "tier": "category",
                "match": {"categories": ["cruiser", "touring", "adventure"]},
                "description": "Amaron Li-ion for cruisers & tourers",
            },
            "price_inr": 10000,
            "availability": "in_stock",
            "retailer": "Amaron India",
        },
    ]

    # ══════════════════════════════════════════════════════════════
    # AIR FILTERS (20 target) — family-tier by category
    # ══════════════════════════════════════════════════════════════
    parts += [
        {
            "category": "air_filter",
            "brand": "K&N",
            "model_name": "K&N Drop-In Air Filter",
            "part_number": "KN-DROP",
            "specs": {"type": "drop_in", "material": "cotton"},
            "param_deltas": {"engine.peak_power_hp": 1.0},
            "fitment_rules": {
                "tier": "family",
                "match": {"displacement_min_cc": 300},
                "description": "K&N drop-in air filter for all motorcycles",
            },
            "price_inr": 6500,
            "availability": "in_stock",
            "retailer": "K&N India",
        },
        {
            "category": "air_filter",
            "brand": "BMC",
            "model_name": "BMC Race Air Filter",
            "part_number": "BMC-RACE",
            "specs": {"type": "race_kit", "material": "cotton"},
            "param_deltas": {"engine.peak_power_hp": 2.2, "engine.peak_torque_nm": 1.2},
            "fitment_rules": {
                "tier": "family",
                # 300cc+ floor (patch_2026_06_11): a +2.2 hp race filter was
                # crediting +12% power on a 155cc R15; small-cc has its own part.
                "match": {"displacement_min_cc": 300, "categories": ["sport"]},
                "description": "BMC race-spec air filter for 300cc+ sportbikes",
            },
            "price_inr": 9500,
            "availability": "in_stock",
            "retailer": "BMC India",
        },
        {
            "category": "air_filter",
            "brand": "DNA",
            "model_name": "DNA Stage 2 Filter",
            "part_number": "DNA-S2",
            "specs": {"type": "drop_in", "material": "multi_layer"},
            "param_deltas": {"engine.peak_power_hp": 1.5},
            "fitment_rules": {
                "tier": "family",
                "match": {"displacement_min_cc": 400},
                "description": "DNA Stage 2 filter for 400cc+ bikes",
            },
            "price_inr": 5800,
            "availability": "in_stock",
            "retailer": "DNA India",
        },
        {
            "category": "air_filter",
            "brand": "Sprint",
            "model_name": "Sprint Filter P08 Universal",
            "part_number": "SPR-P08",
            "specs": {"type": "drop_in", "material": "cotton_silk"},
            "param_deltas": {"engine.peak_power_hp": 0.8},
            "fitment_rules": {
                "tier": "family",
                "match": {"displacement_min_cc": 300},
                "description": "Sprint Filter universal for 300cc+ bikes",
            },
            "price_inr": 4200,
            "availability": "in_stock",
            "retailer": "MotoParts India",
        },
        {
            "category": "air_filter",
            "brand": "K&N",
            "model_name": "K&N Cruiser Air Filter",
            "part_number": "KN-CRUISE",
            "specs": {"type": "drop_in", "material": "cotton"},
            "param_deltas": {"engine.peak_power_hp": 0.5},
            "fitment_rules": {
                "tier": "family",
                "match": {"categories": ["cruiser"]},
                "description": "K&N air filter for cruisers",
            },
            "price_inr": 7200,
            "availability": "in_stock",
            "retailer": "K&N India",
        },
    ]

    # ══════════════════════════════════════════════════════════════
    # FUEL SYSTEM (12 target) — family-tier for boosted/displacement
    # ══════════════════════════════════════════════════════════════
    parts += [
        {
            "category": "fuel_system",
            "brand": "Bosch",
            "model_name": "Bosch High-Flow Fuel Pump",
            "part_number": "BSH-FP-HF",
            "specs": {"flow_lph": 150, "type": "in_tank"},
            "fitment_rules": {
                "tier": "family",
                "match": {"stroke_type": 4, "displacement_min_cc": 600},
                "description": "Bosch high-flow fuel pump for 600cc+ bikes",
            },
            "price_inr": 7500,
            "availability": "in_stock",
            "retailer": "MotoParts India",
        },
        {
            "category": "fuel_system",
            "brand": "Injector Dynamics",
            "model_name": "ID1000X Fuel Injectors",
            "part_number": "ID-1000X",
            "specs": {"flow_cc_min": 1000, "type": "fuel_injector"},
            "fitment_rules": {
                "tier": "family",
                "match": {"displacement_min_cc": 900, "displacement_max_cc": 1200},
                "description": "Injector Dynamics 1000cc injectors for 1000cc+ bikes",
            },
            "price_inr": 32000,
            "availability": "in_stock",
            "retailer": "Injector Dynamics India",
        },
        {
            "category": "fuel_system",
            "brand": "HealTech",
            "model_name": "HealTech iFlash Fuel Controller",
            "part_number": "HT-IFLASH",
            "specs": {"type": "fuel_controller", "autotune": True},
            "param_deltas": {"engine.peak_power_hp": 2.0},
            "fitment_rules": {
                "tier": "family",
                "match": {"stroke_type": 4, "displacement_min_cc": 400},
                "description": "HealTech fuel controller for 400cc+ bikes",
            },
            "price_inr": 22000,
            "availability": "in_stock",
            "retailer": "HealTech India",
        },
        {
            "category": "fuel_system",
            "brand": "Bazzaz",
            "model_name": "Bazzaz Quick Shift Fuel Control",
            "part_number": "BZ-QS-FC",
            "specs": {"type": "fuel_quickshift"},
            "param_deltas": {"engine.peak_power_hp": 1.5},
            "fitment_rules": {
                "tier": "family",
                "match": {"stroke_type": 4, "displacement_min_cc": 600},
                "description": "Bazzaz fuel + quickshift control for 600cc+ bikes",
            },
            "price_inr": 28000,
            "availability": "in_stock",
            "retailer": "Bazzaz India",
        },
    ]

    # ══════════════════════════════════════════════════════════════
    # BOOST KITS (8 target) — exact-tier (Hayabusa, ZX-14R, etc. only)
    # ══════════════════════════════════════════════════════════════
    parts += [
        # Hayabusa-specific turbo (family-tier narrow: Suzuki I4 1299-1341cc sport)
        {
            "category": "boost_kit",
            "brand": "Schnitzer",
            "model_name": "Schnitzer Turbo Kit Hayabusa",
            "part_number": "SCH-TURBO-HAYA",
            "specs": {"type": "turbocharger", "boost_psi": 12},
            "param_overrides": {
                "forced_induction.boost_type": "turbo",
                "forced_induction.target_boost_bar": 0.827,
                "forced_induction.turbo_spool_time_s": 0.55,
                "forced_induction.intercooler_type": "a2a",
                "forced_induction.intercooler_effectiveness": 0.75,
            },
            "param_deltas": {"chassis.dry_mass_kg": 13.0},
            "fitment_rules": {
                "tier": "family",
                "match": {
                    "manufacturers": ["Suzuki"],
                    "engine_configs": ["I4"],
                    "displacement_min_cc": 1299,
                    "displacement_max_cc": 1341,
                    "categories": ["sport"],
                },
                "description": "Schnitzer turbo kit for Suzuki Hayabusa",
            },
            "price_inr": 350000,
            "availability": "import_only",
            "retailer": "TurboKit India",
            "delivery_days": 70,
        },
        # ZX-14R turbo (Kawasaki I4 1340-1441cc)
        {
            "category": "boost_kit",
            "brand": "Turbo By Garrett",
            "model_name": "Garrett ZX-14R Turbo System",
            "part_number": "GAR-ZX14R-TURBO",
            "specs": {"type": "turbocharger", "boost_psi": 14},
            "param_overrides": {
                "forced_induction.boost_type": "turbo",
                "forced_induction.target_boost_bar": 0.965,
                "forced_induction.turbo_spool_time_s": 0.50,
                "forced_induction.intercooler_type": "a2a",
                "forced_induction.intercooler_effectiveness": 0.78,
            },
            "param_deltas": {"chassis.dry_mass_kg": 15.0},
            "fitment_rules": {
                "tier": "family",
                "match": {
                    "manufacturers": ["Kawasaki"],
                    "engine_configs": ["I4"],
                    "displacement_min_cc": 1340,
                    "displacement_max_cc": 1441,
                    "categories": ["sport"],
                },
                "description": "Garrett turbo kit for Kawasaki ZX-14R",
            },
            "price_inr": 380000,
            "availability": "import_only",
            "retailer": "TurboKit India",
            "delivery_days": 75,
        },
    ]

    # ══════════════════════════════════════════════════════════════
    # NITROUS (8 target) — family-tier for sport 600cc+
    # ══════════════════════════════════════════════════════════════
    parts += [
        {
            "category": "nitrous",
            "brand": "Nitrous Express",
            "model_name": "NX Motorcycle 20 HP Wet Kit",
            "part_number": "NX-20-WET",
            "specs": {"type": "wet_kit", "hp_shot": 20},
            "param_overrides": {
                "forced_induction.boost_type": "n2o",
                "forced_induction.n2o_hp_per_stage": 20.0,
                "forced_induction.n2o_stages": 1,
            },
            "fitment_rules": {
                "tier": "family",
                "match": {
                    "categories": ["sport"],
                    "displacement_min_cc": 600,
                },
                "description": "NX nitrous 20 HP kit for 600cc+ sportbikes",
            },
            "price_inr": 45000,
            "availability": "import_only",
            "retailer": "NX India",
            "delivery_days": 45,
        },
        {
            "category": "nitrous",
            "brand": "Nitrous Express",
            "model_name": "NX Motorcycle 40 HP Dry Kit",
            "part_number": "NX-40-DRY",
            "specs": {"type": "dry_kit", "hp_shot": 40},
            "param_overrides": {
                "forced_induction.boost_type": "n2o",
                "forced_induction.n2o_hp_per_stage": 40.0,
                "forced_induction.n2o_stages": 1,
            },
            "fitment_rules": {
                "tier": "family",
                "match": {
                    "categories": ["sport"],
                    "displacement_min_cc": 800,
                },
                "description": "NX nitrous 40 HP dry kit for 800cc+ sportbikes",
            },
            "price_inr": 65000,
            "availability": "import_only",
            "retailer": "NX India",
            "delivery_days": 45,
        },
        {
            "category": "nitrous",
            "brand": "ZEX",
            "model_name": "ZEX Universal Nitrous Kit 35 HP",
            "part_number": "ZEX-35-UNI",
            "specs": {"type": "universal_kit", "hp_shot": 35},
            "param_overrides": {
                "forced_induction.boost_type": "n2o",
                "forced_induction.n2o_hp_per_stage": 35.0,
                # n2o_stages defaults to 0 => hp_add = shot * 0. Without it
                # this kit delivered zero nitrous (2026-10-24 fix wave).
                "forced_induction.n2o_stages": 1,
            },
            "fitment_rules": {
                "tier": "family",
                "match": {
                    "categories": ["sport"],
                    "displacement_min_cc": 700,
                },
                "description": "ZEX universal nitrous kit 35 HP for sport bikes",
            },
            "price_inr": 55000,
            "availability": "order",
            "retailer": "ZEX India",
            "delivery_days": 30,
        },
    ]

    # ══════════════════════════════════════════════════════════════
    # BRAKES (10 target) — family-tier by displacement/type
    # ══════════════════════════════════════════════════════════════
    parts += [
        {
            "category": "brakes",
            "brand": "Brembo",
            "model_name": "Brembo Stylema Radial Caliper Kit",
            "part_number": "BRB-STYLEMA",
            "specs": {"type": "radial_caliper", "pistons": 4},
            "param_deltas": {"chassis.dry_mass_kg": -1.6},
            "fitment_rules": {
                "tier": "family",
                "match": {
                    "engine_configs": ["I4", "V4"],
                    "displacement_min_cc": 1000,
                    "categories": ["sport"],
                },
                "description": "Brembo Stylema radial calipers for 1000cc+ sportbikes",
            },
            "price_inr": 95000,
            "availability": "in_stock",
            "retailer": "Brembo India",
        },
        {
            "category": "brakes",
            "brand": "SBS",
            "model_name": "SBS Sintered Race Brake Pads",
            "part_number": "SBS-RACE",
            "specs": {"type": "brake_pads", "material": "sintered"},
            "fitment_rules": {
                "tier": "family",
                "match": {"categories": ["sport"]},
                "description": "SBS sintered race pads for sportbikes",
            },
            "price_inr": 8500,
            "availability": "in_stock",
            "retailer": "SBS India",
        },
        {
            "category": "brakes",
            "brand": "Galfer",
            "model_name": "Galfer Wave Rotor + Sintered Pads",
            "part_number": "GAL-WAVE-SINT",
            "specs": {"type": "rotor_and_pads", "material": "sintered"},
            "param_deltas": {"chassis.dry_mass_kg": -0.3},
            "fitment_rules": {
                "tier": "family",
                "match": {"displacement_min_cc": 300},
                "description": "Galfer wave rotor + sintered pads for all bikes",
            },
            "price_inr": 8500,
            "availability": "in_stock",
            "retailer": "Galfer India",
        },
    ]

    # ══════════════════════════════════════════════════════════════
    # SUSPENSION (12 target) — family/exact by type
    # ══════════════════════════════════════════════════════════════
    parts += [
        {
            "category": "suspension",
            "brand": "Öhlins",
            "model_name": "Öhlins STX Rear Shock",
            "part_number": "OHL-STX-SHOCK",
            "specs": {"type": "rear_shock", "adjustability": "fully_adjustable"},
            "param_deltas": {"chassis.dry_mass_kg": -0.8},
            "fitment_rules": {
                "tier": "family",
                "match": {"categories": ["sport"]},
                "description": "Öhlins STX rear shock for sportbikes",
            },
            "price_inr": 55000,
            "availability": "in_stock",
            "retailer": "Öhlins India",
        },
        {
            "category": "suspension",
            "brand": "K-Tech",
            "model_name": "K-Tech 35R Coilover Kit",
            "part_number": "KT-35R-COIL",
            "specs": {"type": "coilover", "adjustability": "fully_adjustable"},
            "param_deltas": {"chassis.dry_mass_kg": -1.2},
            "fitment_rules": {
                "tier": "family",
                "match": {"displacement_min_cc": 600},
                "description": "K-Tech 35R coilover for 600cc+ bikes",
            },
            "price_inr": 65000,
            "availability": "order",
            "retailer": "K-Tech India",
            "delivery_days": 28,
        },
        {
            "category": "suspension",
            "brand": "Hyperpro",
            "model_name": "Hyperpro Progressive Spring Kit",
            "part_number": "HPR-PROG-SPRING",
            "specs": {"type": "spring_kit", "rate_type": "progressive"},
            "fitment_rules": {
                "tier": "family",
                "match": {"displacement_min_cc": 250},
                "description": "Hyperpro progressive springs for all 250cc+ bikes",
            },
            "price_inr": 18000,
            "availability": "in_stock",
            "retailer": "Hyperpro India",
        },
    ]

    # ══════════════════════════════════════════════════════════════
    # BODYWORK (6 target) — family-tier by category
    # ══════════════════════════════════════════════════════════════
    parts += [
        {
            "category": "bodywork",
            "brand": "Catalyst",
            "model_name": "Carbon Fiber Fairing Kit",
            "part_number": "CAT-CF-FAIRING",
            "specs": {"material": "carbon_fiber", "pieces": 7},
            "param_deltas": {"chassis.dry_mass_kg": -5.0},
            "fitment_rules": {
                "tier": "family",
                "match": {"categories": ["sport"]},
                "description": "Catalyst carbon fairing kit for sportbikes",
            },
            "price_inr": 120000,
            "availability": "import_only",
            "retailer": "Catalyst Racing (Japan)",
            "delivery_days": 60,
        },
        {
            "category": "bodywork",
            "brand": "Armour Bodies",
            "model_name": "Race Fairing Set Sportbike",
            "part_number": "ARM-RACE-FAIR",
            "specs": {"material": "fiberglass", "pieces": 6},
            "param_deltas": {"chassis.dry_mass_kg": -2.5},
            "fitment_rules": {
                "tier": "family",
                "match": {
                    "categories": ["sport"],
                    "displacement_min_cc": 600,
                },
                "description": "Armour Bodies race fairing for 600cc+ sportbikes",
            },
            "price_inr": 45000,
            "availability": "order",
            "retailer": "Armour Bodies India",
            "delivery_days": 21,
        },
    ]

    # ══════════════════════════════════════════════════════════════
    # WHEELIE BARS (5 target) — exact-tier (drag bikes only)
    # ══════════════════════════════════════════════════════════════
    parts += [
        {
            "category": "wheelie_bar",
            "brand": "Voodoo Industries",
            "model_name": "4 inch Wheelie Bar Kit",
            "part_number": "VD-WB-4IN",
            "specs": {"extension_mm": 101.6, "material": "chromoly_steel"},
            "param_overrides": {"wheelie.wheelie_bar": True},
            "param_deltas": {"chassis.dry_mass_kg": 3.2},
            "fitment_rules": {
                "tier": "family",
                "match": {
                    "categories": ["sport"],
                    "displacement_min_cc": 900,
                },
                "description": 'Voodoo 4" wheelie bar for litre-class drag bikes',
            },
            "price_inr": 28000,
            "availability": "import_only",
            "retailer": "Voodoo Industries (US)",
            "delivery_days": 45,
        },
        {
            "category": "wheelie_bar",
            "brand": "Schnitzer",
            "model_name": "6 inch Competition Wheelie Bar",
            "part_number": "SCH-WB-6IN",
            "specs": {
                "extension_mm": 152.4,
                "material": "chromoly_steel",
                "tip_type": "roller",
            },
            "param_overrides": {"wheelie.wheelie_bar": True},
            "param_deltas": {"chassis.dry_mass_kg": 4.5},
            "fitment_rules": {
                "tier": "family",
                "match": {
                    "categories": ["sport"],
                    "displacement_min_cc": 1000,
                },
                "description": 'Schnitzer 6" competition wheelie bar for 1000cc+ drag bikes',
            },
            "price_inr": 38000,
            "availability": "import_only",
            "retailer": "Schnitzer Racing (US)",
            "delivery_days": 50,
        },
    ]

    # ══════════════════════════════════════════════════════════════
    # SWINGARM EXTENSIONS (6 target) — exact-tier (drag bikes)
    # ══════════════════════════════════════════════════════════════
    parts += [
        {
            "category": "swingarm_ext",
            "brand": "Voodoo Industries",
            "model_name": "4 inch Swingarm Extension",
            "part_number": "VD-SAE-4",
            "specs": {"extension_mm": 101.6, "material": "billet_aluminum"},
            "param_overrides": {"chassis.swingarm_extension_mm": 101.6},
            "fitment_rules": {
                "tier": "family",
                "match": {
                    "categories": ["sport"],
                    "displacement_min_cc": 900,
                },
                "description": 'Voodoo 4" billet swingarm extension for drag bikes',
            },
            "price_inr": 28000,
            "availability": "import_only",
            "retailer": "Voodoo Industries (US)",
            "delivery_days": 45,
        },
        {
            "category": "swingarm_ext",
            "brand": "Voodoo Industries",
            "model_name": "6 inch Swingarm Extension",
            "part_number": "VD-SAE-6",
            "specs": {"extension_mm": 152.4, "material": "billet_aluminum"},
            "param_overrides": {"chassis.swingarm_extension_mm": 152.4},
            "fitment_rules": {
                "tier": "family",
                "match": {
                    "categories": ["sport"],
                    "displacement_min_cc": 1000,
                },
                "description": 'Voodoo 6" billet swingarm extension for 1000cc+ drag bikes',
            },
            "price_inr": 35000,
            "availability": "import_only",
            "retailer": "Voodoo Industries (US)",
            "delivery_days": 45,
        },
        {
            "category": "swingarm_ext",
            "brand": "Schnitzer",
            "model_name": "8 inch Custom Swingarm Extension",
            "part_number": "SCH-SAE-8",
            "specs": {"extension_mm": 203.2, "material": "4130_chromoly"},
            "param_overrides": {"chassis.swingarm_extension_mm": 203.2},
            "fitment_rules": {
                "tier": "family",
                "match": {
                    "categories": ["sport"],
                    "displacement_min_cc": 1100,
                },
                "description": 'Schnitzer 8" extended swingarm for full drag setup',
            },
            "price_inr": 48000,
            "availability": "import_only",
            "retailer": "Schnitzer Racing (US)",
            "delivery_days": 50,
        },
        {
            "category": "swingarm_ext",
            "brand": "Indian Custom Fab",
            "model_name": 'Custom 4" Swingarm Extension',
            "part_number": "ICF-SAE-4",
            "specs": {"extension_mm": 101.6, "material": "chromoly_steel"},
            "param_overrides": {"chassis.swingarm_extension_mm": 101.6},
            "fitment_rules": {
                "tier": "family",
                "match": {"displacement_min_cc": 500},
                "description": 'ICF custom 4" extension for any motorcycle',
            },
            "price_inr": 18000,
            "availability": "order",
            "retailer": "Custom Fab (Mumbai)",
            "delivery_days": 30,
        },
    ]

    # Additional exhausts, ECUs, clutches, boost kits, nitrous, air filters, fuel systems, suspensions, brakes to reach target counts
    # These follow same fitment_rules patterns as above

    # Additional ECUs (13 more needed)
    parts += [
        {
            "category": "ecu",
            "brand": "Rapid Bike",
            "model_name": "EVO EFI Tuning Module",
            "part_number": "RB-EVO-EFI",
            "specs": {"type": "piggyback"},
            "param_deltas": {"engine.peak_power_hp": 2.5},
            "fitment_rules": {
                "tier": "family",
                "match": {"stroke_type": 4, "displacement_min_cc": 250},
                "description": "Rapid Bike EVO for all 250cc+ bikes",
            },
            "price_inr": 18000,
            "availability": "in_stock",
            "retailer": "Rapid Bike India",
        },
        {
            "category": "ecu",
            "brand": "Bazzaz",
            "model_name": "ZFi Standalone Fuel Management",
            "part_number": "BZ-ZFI-STAND",
            "specs": {"type": "piggyback"},
            "param_deltas": {"engine.peak_power_hp": 3.0},
            "fitment_rules": {
                "tier": "family",
                "match": {"stroke_type": 4, "displacement_min_cc": 500},
                "description": "Bazzaz ZFi standalone for 500cc+ bikes",
            },
            "price_inr": 25000,
            "availability": "order",
            "retailer": "Bazzaz India",
            "delivery_days": 14,
        },
        {
            "category": "ecu",
            "brand": "HealTech",
            "model_name": "QuickShifter Controller Module",
            "part_number": "HT-QS-MOD",
            "specs": {"type": "quickshift"},
            # 2026-08-08 dead-knob fix (see the quickshifter block below):
            # ``drivetrain.quickshifter`` has no reader in physics.py, so this
            # module used to move ET by exactly 0.000000 s. HealTech's own
            # functional siblings bracket it at 50 ms (iQSE-1 absolute) and
            # 60 ms (iQSE Indian, -40 ms off the 100 ms stock); take the
            # conservative end for this generic controller SKU.
            "param_overrides": {
                "drivetrain.quickshifter": True,
                "drivetrain.total_shift_time_ms": 60.0,
            },
            "fitment_rules": {
                "tier": "family",
                "match": {"stroke_type": 4, "displacement_min_cc": 600},
                "description": "HealTech quickshifter module for 600cc+ bikes",
            },
            "price_inr": 16000,
            "availability": "in_stock",
            "retailer": "HealTech India",
        },
        {
            "category": "ecu",
            "brand": "Woolich Racing",
            "model_name": "GSX-R 1000 K7 ECU Flash",
            "part_number": "WR-GSXR-K7-S1",
            "specs": {"type": "flash"},
            "param_deltas": {"engine.peak_power_hp": 8.0},
            "fitment_rules": {
                "tier": "family",
                "match": {
                    "year_max": 2008,
                    "year_min": 2007,
                    "manufacturers": ["Suzuki"],
                    "displacement_min_cc": 999,
                    "displacement_max_cc": 1001,
                    "categories": ["sport"],
                },
                "description": "Woolich flash for GSX-R 1000 K7",
            },
            "price_inr": 18000,
            "availability": "in_stock",
            "retailer": "Woolich Racing India",
        },
        {
            "category": "ecu",
            "brand": "Woolich Racing",
            "model_name": "CBR1000RR ECU Flash Stage 1",
            "part_number": "WR-CBR1K-S1",
            "specs": {"type": "flash"},
            "param_deltas": {"engine.peak_power_hp": 10.0},
            "fitment_rules": {
                "tier": "family",
                "match": {
                    "manufacturers": ["Honda"],
                    # I4 only (patch_2026_06_11 H): keeps the flash off the
                    # V4 RC213V-S and V2 VTR1000 SP2.
                    "engine_configs": ["I4"],
                    "displacement_min_cc": 999,
                    "displacement_max_cc": 1001,
                    "categories": ["sport"],
                },
                "description": "Woolich flash for Honda CBR1000RR",
            },
            "price_inr": 22000,
            "availability": "order",
            "retailer": "Woolich Racing India",
            "delivery_days": 7,
        },
        {
            "category": "ecu",
            "brand": "Dynojet",
            "model_name": "Power Commander Auto-Tune Map",
            "part_number": "DJ-AUTOTUNE",
            "specs": {"type": "piggyback"},
            "param_deltas": {"engine.peak_power_hp": 4.0},
            "fitment_rules": {
                "tier": "family",
                "match": {"stroke_type": 4, "displacement_min_cc": 600},
                "description": "Dynojet auto-tune mapping for 600cc+ bikes",
            },
            "price_inr": 32000,
            "availability": "order",
            "retailer": "Dynojet India",
            "delivery_days": 10,
        },
        {
            "category": "suspension",
            "brand": "GPR",
            "model_name": "GPR V5 Stabiliser Racing",
            "part_number": "GPR-V5-RACE",
            "specs": {"type": "stabilizer"},
            "fitment_rules": {
                "tier": "family",
                "match": {"displacement_min_cc": 600},
                "description": "GPR V5 engine stabilizer for 600cc+ bikes",
            },
            "price_inr": 42000,
            "availability": "import_only",
            "retailer": "GPR Racing",
            "delivery_days": 35,
        },
        {
            "category": "ecu",
            "brand": "Race Dynamics",
            "model_name": "RD Pulsar NS200 ECU Tune",
            "part_number": "RD-PULSAR-NS200",
            "specs": {"type": "flash"},
            "param_deltas": {"engine.peak_power_hp": 4.0},
            "fitment_rules": {
                "tier": "family",
                "match": {
                    "year_min": 2013,
                    "stroke_type": 4,
                    # 'model_name' is not a FitmentMatch constraint key (the
                    # engine ignores it); the Bajaj 199-201cc window is the real
                    # rule. Dropped per patch_2026_06_11 K.
                    "manufacturers": ["Bajaj"],
                    "displacement_min_cc": 199,
                    "displacement_max_cc": 201,
                },
                "description": "Race Dynamics tune for Bajaj Pulsar NS200",
            },
            "price_inr": 10000,
            "availability": "in_stock",
            "retailer": "Race Dynamics",
        },
        {
            "category": "ecu",
            "brand": "Race Dynamics",
            "model_name": "RD Duke 390 ECU Tune",
            "part_number": "RD-DUKE-390",
            "specs": {"type": "flash"},
            "param_deltas": {"engine.peak_power_hp": 5.0},
            "fitment_rules": {
                "tier": "family",
                "match": {
                    "categories": ["naked", "sport"],
                    # Real Duke 390 engine is 373/399cc — the 390-391 window
                    # matched nothing. Widened per patch_2026_06_11 E.
                    "manufacturers": ["KTM"],
                    "displacement_min_cc": 370,
                    "displacement_max_cc": 400,
                },
                "description": "Race Dynamics tune for KTM Duke 390",
            },
            "price_inr": 11000,
            "availability": "in_stock",
            "retailer": "Race Dynamics",
        },
    ]

    # 2026-11-10: the five template-stamped 'Performance Air Filter V2..V6'
    # rows (K&N/BMC/DNA/Sprint/HiFlow; AF-PERF-Vn; 5000+2000i) were invented
    # products wearing real brand names and were removed. Real air filters
    # live in the literal lists above and in seed_catalogs/.

    # Additional Clutch Kits (8 more)
    clutch_brands = [
        # 2026-07-06 catalog-integrity fold: the 8 SKUs used to share ONE
        # 'displacement_min_cc: 250' rule, so all 8 matched every 250cc+
        # bike (414 each) and stacked in optimizer candidate pools. Banded
        # by displacement class (street organics small, race compounds big).
        ("Kevlar Pro", 13000, 750, 1100),
        ("Carbon Race", 15000, 1100, None),
        ("Organic Street", 8000, 250, 500),
        ("Sintered Sport", 10000, 500, 750),
        ("Heavy Duty Steel", 7000, 500, 750),
        ("Race Ceramic", 14000, 1100, None),
        ("Premium Organic", 9000, 250, 500),
        ("Ultra Slippery", 11000, 750, 1100),
    ]
    # 2026-07-13 honesty fold: 'ClutchCo' does not exist as a brand (the
    # July-10 scrape found no evidence for any of the 8 SKUs as named), so
    # these seed as honest class-typical parts under 'Generic' — matching
    # scripts/patch_2026_07_13_scrape_data.py so a fresh seed_all() cannot
    # resurrect the fictional brand.
    for name, price, cc_min, cc_max in clutch_brands:
        band = f"{cc_min}-{cc_max}cc" if cc_max else f"{cc_min}cc+"
        match = {"displacement_min_cc": cc_min}
        if cc_max is not None:
            match["displacement_max_cc"] = cc_max
        parts.append(
            {
                "category": "clutch_kit",
                "brand": "Generic",
                "model_name": f"{name} Clutch Kit ({band})",
                "part_number": f"CC-{name.replace(' ', '-')}",
                "specs": {"material": name.split()[0]},
                "fitment_rules": {
                    "tier": "family",
                    "match": match,
                    "description": f"{name} clutch kit for {band} bikes",
                },
                "price_inr": price,
                "availability": "in_stock",
                "retailer": "generic aftermarket",
            }
        )

    # Additional Boost Kits (6 more)
    parts += [
        {
            "category": "boost_kit",
            "brand": "HKS",
            "model_name": "HKS GT Turbo Kit 10 PSI",
            "part_number": "HKS-GT-10",
            "specs": {"type": "turbo", "boost_psi": 10},
            "param_overrides": {
                "forced_induction.boost_type": "turbo",
                "forced_induction.target_boost_bar": 0.690,
            },
            "param_deltas": {"chassis.dry_mass_kg": 11.0},
            "fitment_rules": {
                "tier": "family",
                "match": {"displacement_min_cc": 600},
                "description": "HKS turbo kit for 600cc+ bikes",
            },
            "price_inr": 280000,
            "availability": "import_only",
            "retailer": "TurboKit India",
            "delivery_days": 60,
        },
        {
            "category": "boost_kit",
            "brand": "Vortech",
            "model_name": "Vortech V3 Supercharger Moto Kit",
            "part_number": "VOR-V3-MOTO",
            "specs": {"type": "supercharger", "boost_psi": 8},
            "param_overrides": {
                "forced_induction.boost_type": "sc_centrifugal",
                "forced_induction.target_boost_bar": 0.552,
            },
            "param_deltas": {"chassis.dry_mass_kg": 9.0},
            "fitment_rules": {
                "tier": "family",
                "match": {"displacement_min_cc": 1000},
                "description": "Vortech centrifugal SC for 1000cc+ bikes",
            },
            "price_inr": 250000,
            "availability": "import_only",
            "retailer": "TurboKit India",
            "delivery_days": 55,
        },
        {
            "category": "boost_kit",
            "brand": "Blower Shop",
            "model_name": "Blower Shop 500+ HP Supercharger",
            "part_number": "BS-500HP-SC",
            "specs": {"type": "supercharger"},
            "param_overrides": {
                "forced_induction.boost_type": "sc_roots",
                "forced_induction.target_boost_bar": 0.8,
            },
            "param_deltas": {"chassis.dry_mass_kg": 12.0},
            "fitment_rules": {
                "tier": "family",
                "match": {"displacement_min_cc": 1200},
                "description": "Blower Shop Roots SC for 1200cc+ bikes",
            },
            "price_inr": 320000,
            "availability": "import_only",
            "retailer": "TurboKit India",
            "delivery_days": 70,
        },
        {
            "category": "boost_kit",
            "brand": "Kraftwerks",
            "model_name": "Kraftwerks C-1 Supercharger Kit",
            "part_number": "KW-C1-KIT",
            "specs": {"type": "supercharger"},
            "param_overrides": {
                "forced_induction.boost_type": "sc_centrifugal",
                "forced_induction.target_boost_bar": 0.7,
            },
            "param_deltas": {"chassis.dry_mass_kg": 10.0},
            "fitment_rules": {
                "tier": "family",
                "match": {"displacement_min_cc": 500},
                "description": "Kraftwerks C-1 SC for 500cc+ bikes",
            },
            "price_inr": 220000,
            "availability": "import_only",
            "retailer": "TurboKit India",
            "delivery_days": 50,
        },
    ]

    # Additional Nitrous Kits (5 more)
    parts += [
        {
            "category": "nitrous",
            "brand": "ZEX",
            "model_name": "ZEX Motorcycle 50 HP Kit",
            "part_number": "ZEX-50-MOTO",
            "specs": {"type": "motorcycle_kit", "hp_shot": 50},
            "param_overrides": {
                "forced_induction.boost_type": "n2o",
                "forced_induction.n2o_hp_per_stage": 50.0,
                # n2o_stages defaults to 0 => hp_add = shot * 0. Without it
                # this kit delivered zero nitrous (2026-10-24 fix wave).
                "forced_induction.n2o_stages": 1,
            },
            "fitment_rules": {
                "tier": "family",
                "match": {
                    "categories": ["sport"],
                    "displacement_min_cc": 1000,
                },
                "description": "ZEX 50 HP nitrous kit for 1000cc+ sportbikes",
            },
            "price_inr": 75000,
            "availability": "import_only",
            "retailer": "ZEX India",
            "delivery_days": 35,
        },
        {
            "category": "nitrous",
            "brand": "Nitrous Express",
            "model_name": "NX Micro Bottle 15 HP Kit",
            "part_number": "NX-MICRO-15",
            "specs": {"type": "micro_kit", "hp_shot": 15},
            "param_overrides": {
                "forced_induction.boost_type": "n2o",
                "forced_induction.n2o_hp_per_stage": 15.0,
                # n2o_stages defaults to 0 => hp_add = shot * 0. Without it
                # this kit delivered zero nitrous (2026-10-24 fix wave).
                "forced_induction.n2o_stages": 1,
            },
            "fitment_rules": {
                "tier": "family",
                "match": {"categories": ["sport"], "displacement_min_cc": 600},
                "description": "NX micro nitrous for 600cc+ sport bikes",
            },
            "price_inr": 35000,
            "availability": "order",
            "retailer": "NX India",
            "delivery_days": 28,
        },
        {
            "category": "nitrous",
            "brand": "Nitrous Express",
            "model_name": "NX Dual-Stage 60 HP Kit",
            "part_number": "NX-DUAL-60",
            "specs": {"type": "dual_stage", "hp_shot": 60},
            "param_overrides": {
                "forced_induction.boost_type": "n2o",
                "forced_induction.n2o_hp_per_stage": 30.0,
                "forced_induction.n2o_stages": 2,
            },
            "fitment_rules": {
                "tier": "family",
                "match": {
                    "categories": ["sport"],
                    "displacement_min_cc": 1100,
                },
                "description": "NX dual-stage 60 HP nitrous for full drag setup",
            },
            "price_inr": 95000,
            "availability": "import_only",
            "retailer": "NX India",
            "delivery_days": 50,
        },
    ]

    # Additional Fuel Systems (8 more)
    parts += [
        {
            "category": "fuel_system",
            "brand": "Walbro",
            "model_name": "Walbro 450 LPH Fuel Pump",
            "part_number": "WAL-450-PUMP",
            "specs": {"flow_lph": 450, "type": "in_tank"},
            # 2026-07-06: merged with the duplicate drag_specific.py row
            # (removed there) — union rule: 600cc+ fuel-injected bikes.
            "fitment_rules": {
                "tier": "family",
                "match": {"displacement_min_cc": 600, "stroke_type": 4},
                "description": "Walbro 450 LPH high-flow pump for 600cc+ "
                "fuel-injected bikes (merged duplicate catalog rows, "
                "2026-07-06)",
            },
            "price_inr": 15000,
            "availability": "order",
            "retailer": "Fuel System Pro",
            "delivery_days": 14,
        },
        {
            "category": "fuel_system",
            "brand": "Radium",
            "model_name": "Radium Fuel Surge Tank Kit",
            "part_number": "RAD-SURGE-TANK",
            "specs": {"type": "surge_tank"},
            "fitment_rules": {
                "tier": "family",
                "match": {"displacement_min_cc": 800},
                "description": "Radium surge tank for 800cc+ drag builds",
            },
            "price_inr": 35000,
            "availability": "import_only",
            "retailer": "Radium Engineering",
            "delivery_days": 45,
        },
        {
            "category": "fuel_system",
            "brand": "AEM",
            "model_name": "AEM Infinity Fuel Management",
            "part_number": "AEM-INFINITY-FUEL",
            "specs": {"type": "tuning_computer"},
            "param_deltas": {"engine.peak_power_hp": 5.0},
            "fitment_rules": {
                "tier": "family",
                "match": {"stroke_type": 4, "displacement_min_cc": 600},
                "description": "AEM Infinity full tuning computer for 600cc+ bikes",
            },
            "price_inr": 55000,
            "availability": "import_only",
            "retailer": "AEM India",
            "delivery_days": 40,
        },
        {
            "category": "fuel_system",
            "brand": "Edelbrock",
            "model_name": "Edelbrock Fuel Regulator Kit",
            "part_number": "EDB-REG-KIT",
            "specs": {"type": "regulator"},
            "price_inr": 8000,
            "availability": "in_stock",
            "retailer": "MotoParts India",
            "fitment_rules": {
                "tier": "family",
                "match": {"displacement_min_cc": 400},
                "description": "Edelbrock fuel pressure regulator for 400cc+ bikes",
            },
        },
    ]

    # 2026-11-10: the loop-stamped brake rows ('Brembo M4 Caliper V4' ...
    # BRK-xxx-n) and bodywork rows ('Catalyst Carbon Fairing V3' ... BW-xxx-n)
    # were invented SKUs (template names, arithmetic prices) and were removed.

    # Additional Wheelie Bars (3 more). Sold as fabricated, unbranded bars:
    # the brand names these rows used to carry ('Precision', 'Schnitzer',
    # 'Voodoo') resolved to no maker of these products in the 2026-07-10 parts
    # scrape, so since 2026-11-10 they are labelled 'Generic', like the
    # generic clutch kits.
    for i, length in enumerate([8, 10, 12]):
        parts.append(
            {
                "category": "wheelie_bar",
                "brand": "Generic",
                "model_name": f'{length}" Wheelie Bar',
                "part_number": f"WB-{length}IN",
                "specs": {"extension_mm": length * 25.4},
                "param_overrides": {"wheelie.wheelie_bar": True},
                "param_deltas": {"chassis.dry_mass_kg": 2.0 + i * 1.5},
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "categories": ["sport"],
                        "displacement_min_cc": 800 + i * 200,
                    },
                    "description": f'{length}" wheelie bar for drag bikes',
                },
                "price_inr": 22000 + i * 10000,
                "availability": ["in_stock", "order", "import_only"][i % 3],
                "retailer": "Drag Parts India",
            }
        )

    # Additional Exhausts (28 more)
    exhaust_additions = [
        (
            "Akrapovic",
            "1000cc Full System Titanium",
            "AK-1K-FS-TI",
            11,
            7.5,
            175000,
            "order",
            32,
        ),
        (
            "Yoshimura",
            "1200cc Alpha Full Ti",
            "YO-1200-ALPHA",
            13,
            8.5,
            220000,
            "import_only",
            45,
        ),
        # SCP-1K-GP-C removed 2026-12-15 (mod audit section 31):
        # SC-Project sells no GP full system for 1000 cc superbikes.
        # Listed in seed_catalogs/phantom_parts.py.
        (
            "Akrapovic",
            "600cc Evolution Full System",
            "AK-600-EVO-FS",
            6.0,
            3.5,
            135000,
            "order",
            28,
        ),
        ("Arrow", "Slip-On 1000cc Ti", "AR-SLIP-1K-TI", 4.0, 2.5, 65000, "in_stock", 0),
        (
            "Two Brothers",
            "M-2 1000cc Slip-On",
            "TBR-M2-1K-SO",
            3.5,
            2.0,
            48000,
            "in_stock",
            0,
        ),
        (
            "Leo Vince",
            "LV-10 1000cc Slip-On",
            "LV-1K-SLIP",
            4.5,
            2.8,
            72000,
            "order",
            14,
        ),
        (
            "Akrapovic",
            "Full System Panigale",
            # power and weight: the seed replaces the figures below with
            # Akrapovic's dyno table (seed_catalogs/maker_dyno.py).
            "AK-PANIGALE-FS",
            9.0,
            6.0,
            190000,
            "import_only",
            40,
        ),
        (
            "Yoshimura",
            "RS400 BMW Full System",
            "YO-RS400-BMW",
            7.5,
            5.0,
            145000,
            "order",
            30,
        ),
        # AU-250-RACE (Austin "Racing 250cc Slip-On", every 240-320 cc
        # four-stroke) and FMF-300-FULL (FMF "Powercore 300cc Full", every
        # 280-370 cc single) removed 2026-12-15 (mod audit section 41):
        # Austin lists one of the 42 bikes and FMF none of the 30
        # (seed_catalogs/phantom_parts.py).
        # AR-RE650-FS: no Arrow exhaust for a Royal Enfield 650 twin was found,
        # but Arrow's own catalogue could not be read (mod audit section 54);
        # marked unverified (seed_catalogs/unverified_parts.py).
        ("Arrow", "RE 650 Full System", "AR-RE650-FS", 3.0, 2.0, 62000, "order", 20),
        # renamed 2026-07-06: the rule always targeted HD/Indian V-twins;
        # "RE Twin" in the old name wrongly suggested Royal Enfield. Fit
        # narrowed 2026-12-16 to the 13 bikes S&S lists a Grand National
        # slip-on for (seed_catalogs/named_fitment.py, mod audit section 55).
        (
            "S&S",
            "Grand National Slip-On (HD/Indian V-Twin)",
            "SS-GN-RE",
            3.5,
            2.5,
            88000,
            "order",
            25,
        ),
        # Vance & Hines's Power Duals are Touring head pipes, not a 2-into-1
        # slip-on: renamed and narrowed to the Road Glide 2026-12-16
        # (seed_catalogs/exhaust_identity.py, named_fitment.py; mod audit
        # section 57).
        (
            "Vance Hines",
            "PowerDual 2-into-1",
            "VH-PD-2IN1",
            2.8,
            2.2,
            55000,
            "in_stock",
            0,
        ),
        # SuperTrapp's 4 in aluminium universal silencer, one row per power
        # band (seed_catalogs/universal_exhausts.py, mod audit section 39)
        (
            "SuperTrapp",
            "Slip-On Universal",
            "ST-SLIP-U",
            1.8,
            1.0,
            28000,
            "in_stock",
            0,
        ),
        # MIV-600-FS ("MivaCorp" full system 600cc) and ASH-RACE-1K
        # ("Asheville" race slip-on 1000cc) removed 2026-12-15 (mod audit
        # section 41): neither maker exists (seed_catalogs/phantom_parts.py).
        (
            "Termignoni",
            "Titanium Full System",
            "TERM-TI-FS",
            10.0,
            6.5,
            200000,
            "import_only",
            45,
        ),
        (
            "Akrapovic",
            "Evolution Slip-On Hayabusa",
            # power and weight: the seed replaces the figures below with
            # Akrapovic's dyno table (seed_catalogs/maker_dyno.py).
            "AK-HAYA-SLIP",
            5.0,
            3.0,
            85000,
            "in_stock",
            0,
        ),
        # YOSH-R77-600 ("Yosh" R-77 600cc slip-on, Rs 2,800 from an
        # IndiaMART wholesaler) removed 2026-12-15 (mod audit section 41): an
        # unbranded replica can with no fitment (seed_catalogs/phantom_parts.py).
        (
            "Akrapovic",
            "CBR1000RR Racing Full",
            # power and weight: the seed replaces the figures below with
            # Akrapovic's dyno table (seed_catalogs/maker_dyno.py).
            "AK-CBR1K-FULL",
            10.0,
            6.5,
            185000,
            "import_only",
            38,
        ),
        (
            "Yoshimura",
            "YZF-R1 R-77 Full System",
            "YO-R1-R77",
            9.5,
            6.0,
            165000,
            "order",
            32,
        ),
        ("Arrow", "GSX-R 1000 Pro-Race", "AR-GSXR-PR", 8.5, 5.5, 168000, "order", 30),
        # renamed 2026-07-06: these two carry a CLASS rule (any 600
        # supersport I4), so the names now say the class instead of one model.
        (
            "Two Brothers",
            "M-2 Full System 600 Supersport",
            "TBR-M2-CBR600",
            5.0,
            3.0,
            72000,
            "in_stock",
            0,
        ),
        (
            "Leo Vince",
            "LV-10 Slip-On 600 Supersport",
            "LV-R6-SLIP",
            3.5,
            2.0,
            52000,
            "order",
            16,
        ),
        (
            "Akrapovic",
            "RSV4 Racing Full",
            # power and weight: the seed replaces the figures below with
            # Akrapovic's dyno table (seed_catalogs/maker_dyno.py).
            "AK-RSV4-FULL",
            11.0,
            7.5,
            200000,
            "import_only",
            42,
        ),
        ("Yoshimura", "Panigale V4 R-77", "YO-V4-R77", 10.0, 6.5, 175000, "order", 35),
        (
            "Arrow",
            "S1000RR Pro-Race Full",
            "AR-S1KRR-PR",
            10.0,
            7.0,
            195000,
            "import_only",
            40,
        ),
    ]
    for brand, model, pn, hp, tq, price, avail, days in exhaust_additions:
        # Determine fitment. Each rule narrows to a specific engine family +
        # displacement window so a Panigale-V4 part can't match a Hayabusa,
        # an RE 650 twin can't match an RE 350 single, etc.
        # Order matters: most-specific model/brand checks come first.
        if "Hayabusa" in model or "Haya" in model:
            tier_desc = "Hayabusa full systems and slip-ons (Suzuki I4 1299-1341cc)"
            match = {
                "manufacturers": ["Suzuki"],
                "engine_configs": ["I4"],
                "displacement_min_cc": 1299,
                "displacement_max_cc": 1341,
                # sport gate (2026-07-06): the B-King shares the engine but
                # not the bodywork — a Hayabusa slip-on doesn't bolt on.
                "categories": ["sport"],
            }
        # RSV4 check MUST come before Panigale V4 — "RSV4 Racing" contains
        # the substring "V4 " which would otherwise trigger the Panigale branch.
        elif "RSV4" in model:
            tier_desc = "Aprilia RSV4 V4 exhausts (V4 999-1099cc)"
            match = {
                "manufacturers": ["Aprilia"],
                "engine_configs": ["V4"],
                "displacement_min_cc": 990,
                "displacement_max_cc": 1100,
                # sport gate (2026-07-06): excludes the naked Tuono V4 1100
                "categories": ["sport"],
            }
        elif "Panigale V4" in model or "V4 R-77" in model:
            tier_desc = "Ducati Panigale V4 exhausts (V4 998-1103cc)"
            match = {
                "manufacturers": ["Ducati"],
                "engine_configs": ["V4"],
                "displacement_min_cc": 990,
                "displacement_max_cc": 1103,
                # sport gate (2026-07-06): excludes the naked Streetfighter V4s
                "categories": ["sport"],
            }
        elif "Panigale" in model:
            # Older V-twin Panigale (1199/1299 Superquadro). categories [sport]
            # per patch_2026_06_11 I (keeps the full system off the Monster 1200).
            tier_desc = "Ducati Panigale V-twin exhausts (V2 1199-1299cc)"
            match = {
                "manufacturers": ["Ducati"],
                "engine_configs": ["V2"],
                "displacement_min_cc": 1150,
                "displacement_max_cc": 1299,
                "categories": ["sport"],
            }
        elif "S1000" in model or "S1KRR" in model:
            tier_desc = "BMW S1000RR exhausts (I4 999cc)"
            match = {
                "manufacturers": ["BMW"],
                "engine_configs": ["I4"],
                "displacement_min_cc": 990,
                "displacement_max_cc": 1010,
                # sport gate (2026-07-06): excludes S1000R/M1000R naked +
                # S1000XR ADV (S1000RR + HP4 Race platform family remains)
                "categories": ["sport"],
            }
        elif "CBR1000" in model or "CBR1K" in model:
            tier_desc = "Honda CBR1000RR exhausts (I4 999-1000cc)"
            match = {
                "manufacturers": ["Honda"],
                "engine_configs": ["I4"],
                "displacement_min_cc": 990,
                "displacement_max_cc": 1010,
                # sport gate (2026-07-06): excludes CB1000R / CB1000 Hornet
                "categories": ["sport"],
            }
        elif "YZF-R1" in model or "R1 " in model or model.endswith(" R1"):
            tier_desc = "Yamaha YZF-R1 exhausts (I4 998cc)"
            match = {
                "manufacturers": ["Yamaha"],
                "engine_configs": ["I4"],
                "displacement_min_cc": 990,
                "displacement_max_cc": 1010,
                # sport gate + first-R1-year pin (2026-07-06): excludes the
                # naked FZ1 Fazer and the carbureted FZR1000 EXUP (1989).
                "categories": ["sport"],
                "year_min": 1998,
            }
        elif "GSX-R" in model or "GSXR" in model:
            tier_desc = "Suzuki GSX-R 1000 exhausts (I4 999cc)"
            match = {
                "manufacturers": ["Suzuki"],
                "engine_configs": ["I4"],
                "displacement_min_cc": 990,
                "displacement_max_cc": 1010,
                # sport gate (2026-07-06): excludes GSX-S950/1000/Katana
                # naked litres + GSX-S1000GT/GX tourers
                "categories": ["sport"],
            }
        elif "YZF-R6" in model or "CBR600" in model or " R6" in model:
            tier_desc = "600cc supersport I4 exhausts"
            match = {
                "engine_configs": ["I4"],
                "displacement_min_cc": 550,
                "displacement_max_cc": 650,
                "categories": ["sport"],
            }
        elif "1200" in model:
            tier_desc = "1200cc+ large-displacement I4 exhausts"
            match = {
                "engine_configs": ["I4"],
                "displacement_min_cc": 1150,
                "displacement_max_cc": 1350,
            }
        elif "1000" in model or "1K" in model:
            # Generic 1000cc I4 sportbike — excludes V4/V2 superbikes and
            # the 1103cc Panigale V4 / 1299cc Hayabusa.
            tier_desc = "Generic 1000cc I4 sportbike exhausts"
            match = {
                "engine_configs": ["I4"],
                "displacement_min_cc": 990,
                "displacement_max_cc": 1050,
                "categories": ["sport"],
            }
        elif "600" in model:
            tier_desc = "Generic 600cc I4 supersport exhausts"
            match = {
                "engine_configs": ["I4"],
                "displacement_min_cc": 550,
                "displacement_max_cc": 650,
                "categories": ["sport"],
            }
        elif "RE 650" in model or "RE650" in model:
            # Royal Enfield 648cc parallel-twin specific — catches
            # Interceptor/Continental GT/Super Meteor/Shotgun 650.
            tier_desc = "Royal Enfield 650 parallel-twin exhausts (I2 648cc)"
            match = {
                "manufacturers": ["Royal Enfield"],
                "engine_configs": ["I2"],
                "displacement_min_cc": 640,
                "displacement_max_cc": 660,
            }
        elif "Grand National" in model:
            # S&S Grand National race-replica — vintage-style Harley V-twin flat-track.
            # 2026-07-06: manufacturer canonicalised to "Indian" — the June-13
            # manufacturer merge keeps the plain name and the compat engine
            # matches strings exactly, so "Indian Motorcycle" was a dead
            # token on fresh seeds.
            tier_desc = "S&S Grand National Harley/Indian V-twin race exhaust"
            match = {
                "manufacturers": ["Harley-Davidson", "Indian"],
                "engine_configs": ["V2"],
                "displacement_min_cc": 800,
            }
        elif "PowerDual" in model or "2-into-1" in model or "Vance" in model:
            tier_desc = "Harley-Davidson / Indian V-twin 2-into-1 cruiser exhausts"
            match = {
                "manufacturers": ["Harley-Davidson", "Indian"],
                "engine_configs": ["V2"],
                "displacement_min_cc": 800,
            }
        elif "BMW" in model or "RS400" in model:
            # Yoshimura RS400 BMW Full System and similar BMW-tagged parts.
            tier_desc = "BMW I4 sport exhausts"
            match = {
                "manufacturers": ["BMW"],
                "engine_configs": ["I4"],
                "displacement_min_cc": 600,
                "displacement_max_cc": 1010,
            }
        elif "300" in model:
            # 300cc entry-level — narrow to single-cylinder so we don't catch
            # twin-cylinder 640cc+ bikes.
            tier_desc = "300cc entry-level single-cylinder exhausts"
            match = {
                "engine_configs": ["I1"],
                "displacement_min_cc": 280,
                "displacement_max_cc": 370,
            }
        elif "250" in model:
            tier_desc = "250cc small-cc exhausts (single/twin)"
            match = {"displacement_min_cc": 240, "displacement_max_cc": 320}
        elif "Universal" in model:
            # SuperTrapp-style universal slip-on adapters. June 2026: widened
            # to adventure/touring/cruiser/muscle — a clamp-on universal
            # muffler is exactly what those segments run, and the newer ADV /
            # touring catalog additions otherwise have zero exhaust options.
            # ("supersport" was a dead token — not a bike_models.category.)
            tier_desc = "Universal slip-on adapter (300cc+; verify fit)"
            match = {
                "displacement_min_cc": 300,
                "categories": [
                    "sport",
                    "naked",
                    "sport_touring",
                    "adventure",
                    "touring",
                    "cruiser",
                    "muscle",
                ],
            }
        elif "Termignoni" == brand:
            # Termignoni is Ducati's factory exhaust partner — narrow to Ducati.
            tier_desc = "Termignoni Ducati-specific premium exhausts"
            match = {"manufacturers": ["Ducati"], "displacement_min_cc": 800}
        elif "Twin" in model:
            tier_desc = "Parallel-twin exhausts (500-800cc twins)"
            match = {
                "engine_configs": ["I2"],
                "displacement_min_cc": 500,
                "displacement_max_cc": 800,
            }
        else:
            # Conservative fallback: I4 sport bikes 600-1050cc only.
            # Explicitly excludes Hayabusa (1299), Panigale V4 (1103),
            # cruiser V-twins, and small-cc singles.
            tier_desc = "Generic I4 sportbike exhaust (600-1050cc fallback)"
            match = {
                "engine_configs": ["I4"],
                "displacement_min_cc": 600,
                "displacement_max_cc": 1050,
                "categories": ["sport", "naked"],
            }

        parts.append(
            {
                "category": "exhaust",
                "brand": brand,
                "model_name": model,
                "part_number": pn,
                "specs": {"type": "full_system" if "Full" in model else "slip_on"},
                "param_deltas": {
                    "engine.peak_power_hp": hp,
                    "engine.peak_torque_nm": tq,
                },
                "fitment_rules": {
                    "tier": "family",
                    "match": match,
                    "description": tier_desc,
                },
                "price_inr": price,
                "availability": avail,
                "retailer": "Superbike India",
                "delivery_days": days if days > 0 else None,
            }
        )

    # Additional Quickshifters (7 more)
    #
    # 2026-08-08 dead-knob fix: these seven shipped with
    # ``drivetrain.quickshifter`` as their ONLY param_override. That field has
    # no reader in physics.py (the sim reads ``total_shift_time_ms`` alone), so
    # every one of them moved ET by exactly 0.000000 s while carrying a
    # Rs12,640-Rs42,000 price tag and sitting in the ROI/optimizer pools.
    # Each now also carries an absolute shift-time override, mirroring the
    # convention of the twelve functional sibling quickshifters (48-70 ms,
    # against a 100 ms stock baseline on 538 of 541 configs).
    # Chosen conservatively — see the per-part rationale in the third tuple
    # slot; where a brand has no functional sibling to anchor on, the value
    # falls back to the 60 ms band midpoint rather than the fastest claim.
    #
    # 2026-11-10: five of the original seven were invented SKUs and were
    # removed (Translogic 'QS Pro V2', Dynojet 'Power Commander QS' - a
    # duplicate of the real DJ-PCQS row above, GPR 'Gear Box QS', 'Helix QS
    # Universal', 'Shift Assist Pro' - no such brand). The two survivors keep
    # the slot index of the original loop so part numbers, displacement bands
    # and availability are unchanged.
    for i, brand, model, price, shift_ms in [
        # HM's own Super Lite (HM-QS-SLT) is the 60 ms top-tier unit in
        # this line; the Mid-Range sits a rung below it.
        (0, "HM", "HM QS Mid-Range", 24000, 70.0),
        # Bonamici Racing makes a quickshifter; no functional sibling for the
        # brand -> 60 ms band midpoint. (Kept as 'unsure', see the 2026-11-10
        # catalog audit.)
        (6, "Bonamici", "Racing Quick Shifter", 26000, 60.0),
    ]:
        qs_match = {"displacement_min_cc": 300 + i * 150}
        parts.append(
            {
                "category": "quickshifter",
                "brand": brand,
                "model_name": model,
                "part_number": f"QS-{brand[:3].upper()}-{i + 4}",
                "specs": {"type": "quickshift"},
                "param_overrides": {
                    # honest metadata, inert in physics (kept deliberately)
                    "drivetrain.quickshifter": True,
                    # the knob the sim actually reads
                    "drivetrain.total_shift_time_ms": shift_ms,
                },
                "fitment_rules": {
                    "tier": "family",
                    "match": qs_match,
                    "description": f"{brand} quickshifter for 300cc+ bikes",
                },
                "price_inr": price,
                "availability": ["in_stock", "order"][i % 2],
                "retailer": ["HM India", f"{brand} India"][i % 2],
            }
        )

    # Additional Batteries
    # 2026-11-10: EnerSys 'NexSys Lithium', Yuasa 'YTX Lithium' and Interstate
    # 'IL-2600U Li-Ion' were invented motorcycle SKUs and were removed; the
    # Motobatt MBTX20UHD is a real part number and stays (slot 0 of the
    # original loop, so its part number BATT-MOT-5 is unchanged).
    for i, (brand, model, price) in enumerate(
        [
            ("Motobatt", "MBTX20UHD Hybrid", 8000),
        ]
    ):
        parts.append(
            {
                "category": "battery",
                "brand": brand,
                "model_name": model,
                "part_number": f"BATT-{brand[:3].upper()}-{i + 5}",
                "specs": {
                    "technology": "lithium"
                    if "Li" in model or "lithium" in model.lower()
                    else "hybrid"
                },
                "param_deltas": {"chassis.dry_mass_kg": -2.0 - i * 0.3},
                "fitment_rules": {
                    "tier": "category",
                    "match": {"displacement_min_cc": 300},
                    "description": f"{brand} {model} for all bikes",
                },
                "price_inr": price,
                "availability": "in_stock",
                "retailer": "Battery Pro India",
            }
        )

    # Additional miscellaneous parts to reach 240 target (31 more needed)
    misc_parts = []

    # Sprocket pitch-specific families (9 more to reach 40)
    for teeth in [13, 14, 15]:
        for pitch, price in [("520", 2700), ("525", 2900), ("530", 3100)]:
            misc_parts.append(
                {
                    "category": "sprocket",
                    "brand": "Generic",  # 2026-07-13 honesty fold: no 'Regina Pro' line exists (scrape audit)
                    "model_name": f"{pitch} Front Sprocket {teeth}T",
                    "part_number": f"REG-{pitch}-F-{teeth}",
                    # position stamped per patch_2026_07_03 so the build
                    # optimizer's position-exclusivity knapsack groups it.
                    "specs": {"teeth": teeth, "pitch": pitch, "position": "front"},
                    "param_overrides": {"drivetrain.front_sprocket": teeth},
                    "fitment_rules": {
                        "tier": "family",
                        "match": {"chain_pitch": pitch},
                        "description": f"{pitch}-pitch professional front sprocket",
                    },
                    "price_inr": price,
                    "availability": "in_stock",
                    "retailer": "Grand Pitstop",
                }
            )

    # 2026-11-10: the ten 'Performance Filter Pro 6..15' air filters and the
    # four 'Advanced Fuel System 5..8' rows were template-stamped (brand cycled
    # through a list, arithmetic prices, AF-PRO-n / FS-ADV-n) with no real
    # product behind them and were removed.

    # Additional chains (3 more to reach 15)
    for i, (brand, pitch) in enumerate(
        [("Sunstar", "520"), ("AFAM", "525"), ("RK", "530")]
    ):
        misc_parts.append(
            {
                "category": "chain",
                "brand": brand,
                "model_name": f"{brand} {pitch} Premium Chain",
                "part_number": f"CHN-{brand[:2].upper()}-{pitch}",
                "specs": {"pitch": pitch, "links": 110 + i * 5},
                # Withdrawn after seeding (seed_catalogs/withdrawn_values.py).
                "param_multipliers": {"drivetrain.chain_efficiency": 1.02},
                "fitment_rules": {
                    "tier": "family",
                    "match": {"chain_pitch": pitch},
                    "description": f"{brand} premium {pitch}-pitch chain",
                },
                "price_inr": 9500 + i * 2000,
                "availability": "in_stock",
                "retailer": "Chain Pro India",
            }
        )

    # ══════════════════════════════════════════════════════════════
    # SEGMENT EXPANSION (April 2026) — bike-specific mods for
    # previously-underserved bikes. Categorised by segment, each
    # part uses tight family-tier fitment_rules so nothing leaks
    # outside its intended bikes.
    #
    # Segments:
    #   A. Indian 150–250cc commuters / sport-commuters (Bajaj, TVS,
    #      Yamaha R15/MT-15/FZ, Honda CB/Hornet, Hero, KTM 200/250)
    #   B. SE Asia 150–250cc underbones / cubs / sport (Malaysia,
    #      Vietnam, Indonesia, Thailand — Honda RS150R/Winner/Sonic/
    #      Supra, Yamaha Y15ZR/Exciter/Aerox, Kawasaki ZX-25R,
    #      Honda CBR250RR)
    #   C. Indian 250–400cc mid-sport (KTM Duke/RC 390, Apache RR310,
    #      Dominar 400, CB300/350, Gixxer 250, Ninja 400, Z400,
    #      R3, MT-03, Trident/Speed 400, Husqvarna 401, RS457,
    #      Tuono 457, Scrambler 400X)
    #   D. Cruiser small/mid (RE 350 range, Jawa, Yezdi, HD X440,
    #      Meteor 350, Hunter 350, Thunderbird, Bullet 500)
    #   E. RE 650 twin family (Interceptor, Continental GT, Super
    #      Meteor, Shotgun — all Royal Enfield 648cc parallel twins)
    #   F. Adventure / ADV (Himalayan 411/450, Scram 411, Xpulse 200,
    #      Tiger 900, R 1250 GS, Pan America, KTM 390 Adventure)
    #   G. Scooter / CVT (Yamaha Aerox 155 — only active scooter)
    # ══════════════════════════════════════════════════════════════
    seg_parts: list[dict] = []

    # ─── A. INDIAN 150–250cc: sprockets, chains, ECU, air filter, clutch, QS, exhaust ───
    # Sprockets for 428-pitch (cubs/commuters) and 520-pitch (Indian 150–250cc sport)
    for teeth, pitch, price in [
        (14, "428", 1800),
        (15, "428", 1800),
        (16, "428", 1850),
        (13, "520", 2100),
        (14, "520", 2100),
        (15, "520", 2100),
    ]:
        seg_parts.append(
            {
                "category": "sprocket",
                "brand": "JT Sprockets",
                "model_name": f"JT Front Sprocket {teeth}T {pitch}",
                "part_number": f"JT-F-{pitch}-{teeth}",
                "specs": {"teeth": teeth, "pitch": pitch, "position": "front"},
                "param_overrides": {"drivetrain.front_sprocket": teeth},
                "fitment_rules": {
                    "tier": "family",
                    "match": {"chain_pitch": pitch, "displacement_max_cc": 400},
                    "description": f"JT {pitch} front sprocket {teeth}T (150-400cc)",
                },
                "price_inr": price,
                "availability": "in_stock",
                "retailer": "Grand Pitstop",
            }
        )
    for teeth, pitch, price in [
        (38, "428", 2400),
        (42, "428", 2500),
        (46, "428", 2600),
        (50, "428", 2700),
        (38, "520", 3200),
        (42, "520", 3300),
        (45, "520", 3400),
        (48, "520", 3500),
    ]:
        seg_parts.append(
            {
                "category": "sprocket",
                "brand": "JT Sprockets",
                "model_name": f"JT Rear Sprocket {teeth}T {pitch}",
                "part_number": f"JT-R-{pitch}-{teeth}",
                "specs": {"teeth": teeth, "pitch": pitch, "position": "rear"},
                "param_overrides": {"drivetrain.rear_sprocket": teeth},
                "fitment_rules": {
                    "tier": "family",
                    "match": {"chain_pitch": pitch, "displacement_max_cc": 400},
                    "description": f"JT {pitch} rear sprocket {teeth}T (150-400cc)",
                },
                "price_inr": price,
                "availability": "in_stock",
                "retailer": "Grand Pitstop",
            }
        )

    # 428 chains for SE Asia / Indian commuters
    for brand, grade, price in [
        ("DID", "428HD Heavy-Duty Chain", 4500),
        ("RK", "428MXZ Gold Chain", 4200),
        ("EK", "428 O-Ring Chain", 3800),
    ]:
        seg_parts.append(
            {
                "category": "chain",
                "brand": brand,
                "model_name": f"{brand} {grade}",
                "part_number": f"CHN-{brand}-428",
                "specs": {
                    "pitch": "428",
                    "links": 132,
                    "type": "o-ring" if "O-Ring" in grade else "standard",
                },
                # Withdrawn after seeding (seed_catalogs/withdrawn_values.py).
                "param_multipliers": {"drivetrain.chain_efficiency": 1.01},
                "fitment_rules": {
                    "tier": "family",
                    "match": {"chain_pitch": "428"},
                    "description": f"{brand} 428-pitch chain for SE Asia/Indian small-cc",
                },
                "price_inr": price,
                "availability": "in_stock",
                "retailer": "Grand Pitstop",
            }
        )

    # ECU flashes / piggybacks for Indian 200–400cc fuel-injected
    seg_parts.extend(
        [
            {
                "category": "ecu",
                "brand": "Race Dynamics",
                "model_name": "PowerTRONIC V4 Piggyback (Indian 200-400cc FI)",
                "part_number": "RD-PT-V4-IN",
                "specs": {"type": "piggyback", "maps": 4},
                "param_deltas": {
                    "engine.peak_power_hp": 2.5,
                    "engine.peak_torque_nm": 2.0,
                },
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "stroke_type": 4,
                        "manufacturers": [
                            "KTM",
                            "Bajaj",
                            "TVS",
                            "Yamaha",
                            "Honda",
                            "Hero",
                            "Royal Enfield",
                            "Husqvarna",
                        ],
                        "displacement_min_cc": 195,
                        "displacement_max_cc": 410,
                    },
                    "description": "Race Dynamics PowerTRONIC for Indian 150-400cc fuel-injected",
                },
                "price_inr": 18500,
                "availability": "in_stock",
                "retailer": "Race Dynamics",
            },
            {
                "category": "ecu",
                "brand": "Dynojet",
                "model_name": "Power Commander V Small-Displacement",
                "part_number": "DJ-PCV-SMALL",
                "specs": {"type": "piggyback", "maps": 8},
                "param_deltas": {
                    "engine.peak_power_hp": 2.0,
                    "engine.peak_torque_nm": 1.5,
                },
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "stroke_type": 4,
                        "displacement_min_cc": 200,
                        "displacement_max_cc": 500,
                        "engine_configs": ["I1", "I2"],
                    },
                    "description": "Dynojet PCV for 200-500cc singles/twins",
                },
                "price_inr": 27000,
                "availability": "order",
                "retailer": "Dynojet India",
                "delivery_days": 14,
            },
            {
                "category": "ecu",
                "brand": "Aracer",
                "model_name": "Aracer RC Mini X (SE Asia 150cc FI)",
                "part_number": "ARC-RC-MINI-X",
                "specs": {"type": "piggyback", "maps": 6},
                "param_deltas": {
                    "engine.peak_power_hp": 1.8,
                    "engine.peak_torque_nm": 1.2,
                },
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "displacement_min_cc": 140,
                        "stroke_type": 4,
                        "chain_pitch": "428",
                        "displacement_max_cc": 165,
                    },
                    "description": "Aracer RC Mini for SE Asia 150cc underbones/cubs",
                },
                "price_inr": 22000,
                "availability": "order",
                "retailer": "Aracer Thailand",
                "delivery_days": 21,
            },
        ]
    )

    # High-flow air filters for Indian/SE Asia 150–400cc
    # 2026-07-06: the K&N "150-400" replacement (airbox drop-in, a 4T EFI-era
    # product) gets its named floor (145) + stroke gate; the generic pod
    # filters keep the wide 125 floor.
    for brand, model_suffix, hp_delta, price, extra_match in [
        (
            "K&N",
            "Replacement Air Filter Indian 150-400",
            1.2,
            3200,
            {"displacement_min_cc": 145, "stroke_type": 4},
        ),
        ("DNA", "Stage 1 Filter Indian 125-400", 1.5, 4500, {}),
        ("BMC", "FM-Series Filter Small-cc", 1.0, 5200, {}),
        ("Green Filter", "Cotton Filter Small-cc", 1.3, 3800, {}),
    ]:
        seg_parts.append(
            {
                "category": "air_filter",
                "brand": brand,
                "model_name": model_suffix,
                "part_number": f"AF-{brand.replace(' ', '').replace('&', '')[:4].upper()}-SM",
                "specs": {"type": "drop_in", "material": "cotton"},
                "param_deltas": {"engine.peak_power_hp": hp_delta},
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "displacement_min_cc": 125,
                        "displacement_max_cc": 400,
                        **extra_match,
                    },
                    "description": f"{brand} high-flow filter for 125-400cc",
                },
                "price_inr": price,
                "availability": "in_stock",
                "retailer": "Performance Parts India",
            }
        )

    # Slipper clutch kits for 250–400cc sport
    seg_parts.extend(
        [
            {
                "category": "clutch_kit",
                "brand": "Suter Racing",
                "model_name": "Slipper Clutch 250-500cc Singles",
                "part_number": "SUT-SLIP-250",
                "specs": {"type": "slipper"},
                "param_overrides": {
                    "drivetrain.clutch_type": "slipper",
                    "clutch.clutch_type": "slipper",
                },
                "param_deltas": {"chassis.dry_mass_kg": -0.4},
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "displacement_min_cc": 250,
                        "displacement_max_cc": 500,
                        "engine_configs": ["I1"],
                    },
                    "description": "Suter slipper clutch for 250-500cc singles",
                },
                "price_inr": 42000,
                "availability": "order",
                "retailer": "Suter EU",
                "delivery_days": 21,
            },
            {
                "category": "clutch_kit",
                "brand": "Sigma Performance",
                "model_name": "Slipper Clutch Indian 200-400",
                "part_number": "SIG-SLIP-IN",
                "specs": {"type": "slipper"},
                "param_overrides": {
                    "drivetrain.clutch_type": "slipper",
                    "clutch.clutch_type": "slipper",
                },
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "manufacturers": [
                            "KTM",
                            "Bajaj",
                            "TVS",
                            "Royal Enfield",
                            "Honda",
                            "Hero",
                        ],
                        "displacement_min_cc": 200,
                        "displacement_max_cc": 400,
                    },
                    "description": "Sigma Performance slipper clutch for Indian 200-400cc",
                },
                "price_inr": 16500,
                "availability": "in_stock",
                "retailer": "Sigma India",
            },
        ]
    )

    # Quickshifters for 200–400cc (where stock QS is absent)
    seg_parts.extend(
        [
            {
                "category": "quickshifter",
                "brand": "Healtech",
                "model_name": "iQSE Quick Shifter Indian 200-400",
                "part_number": "HT-IQSE-IN",
                "specs": {"type": "up-only"},
                "param_overrides": {
                    "drivetrain.quickshifter": True,
                    "drivetrain.total_shift_time_ms": 60.0,
                },
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "categories": [
                            "sport",
                            "naked",
                            "adventure",
                            "cruiser",
                            "muscle",
                            "touring",
                            "sport_touring",
                        ],
                        "stroke_type": 4,
                        "manufacturers": [
                            "KTM",
                            "Bajaj",
                            "TVS",
                            "Yamaha",
                            "Honda",
                            "Hero",
                            "Husqvarna",
                            "Royal Enfield",
                        ],
                        "displacement_min_cc": 195,
                        "displacement_max_cc": 410,
                    },
                    "description": "Healtech iQSE quickshifter for Indian 150-450cc",
                },
                "price_inr": 19500,
                "availability": "in_stock",
                "retailer": "Motowheels",
            },
            {
                "category": "quickshifter",
                "brand": "Translogic",
                "model_name": "Intellishift SE Asia 150cc",
                "part_number": "TL-INT-SEA",
                "specs": {"type": "up-only"},
                "param_overrides": {
                    "drivetrain.quickshifter": True,
                    "drivetrain.total_shift_time_ms": 65.0,
                },
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "displacement_min_cc": 140,
                        "stroke_type": 4,
                        "chain_pitch": "428",
                        "displacement_max_cc": 165,
                    },
                    "description": "Translogic quickshifter for SE Asia 150cc underbones",
                },
                "price_inr": 24000,
                "availability": "order",
                "retailer": "Translogic UK",
                "delivery_days": 21,
            },
        ]
    )

    # Slip-on exhausts — Indian 150–400cc (bike-specific fitment, not universal)
    seg_parts.extend(
        [
            # RB-SHORTY-IN: removed in mod audit section 49, restored in
            # section 51 as unverified (seed_catalogs/unverified_parts.py):
            # neither search found a Red Baron exhaust, but the channels such
            # a seller would use could not be read.
            {
                "category": "exhaust",
                "brand": "Red Baron",
                "model_name": "Shorty Slip-On Indian 150-250",
                "part_number": "RB-SHORTY-IN",
                "specs": {"type": "slip-on", "material": "SS"},
                "param_deltas": {
                    "engine.peak_power_hp": 1.5,
                    "chassis.dry_mass_kg": -1.8,
                },
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "manufacturers": [
                            "Bajaj",
                            "TVS",
                            "Yamaha",
                            "Honda",
                            "Hero",
                            "KTM",
                            "Husqvarna",
                        ],
                        "displacement_min_cc": 150,
                        "displacement_max_cc": 250,
                    },
                    "description": "Red Baron shorty slip-on for Indian 150-250cc",
                },
                "price_inr": 8500,
                "availability": "in_stock",
                "retailer": "Red Baron India",
            },
            # SC-SC1R-KTM removed 2026-12-15 (mod audit section 31):
            # SC-Project sells no exhaust for the KTM 390 / 250 or any Bajaj.
            # Listed in seed_catalogs/phantom_parts.py.
            {
                "category": "exhaust",
                "brand": "Akrapovic",
                "model_name": "Slip-On Line Duke 390 / RC 390",
                "part_number": "AKR-SO-KTM390",
                "specs": {"type": "slip-on", "material": "titanium"},
                "param_deltas": {
                    "engine.peak_power_hp": 3.0,
                    "chassis.dry_mass_kg": -2.8,
                },
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "categories": ["naked", "sport"],
                        "manufacturers": ["KTM"],
                        "displacement_min_cc": 350,
                        "displacement_max_cc": 400,
                        "engine_configs": ["I1"],
                    },
                    "description": "Akrapovic slip-on for KTM Duke/RC 390 (single)",
                },
                "price_inr": 48000,
                "availability": "order",
                "retailer": "Akrapovic EU",
                "delivery_days": 21,
            },
        ]
    )

    # ─── B. SE ASIA 150cc — exhaust slip-ons + specific parts ───
    seg_parts.extend(
        [
            {
                "category": "exhaust",
                "brand": "Daytona",
                "model_name": "TPS Full System SE Asia 150",
                "part_number": "DAY-TPS-150",
                "specs": {"type": "full-system", "material": "SS"},
                "param_deltas": {
                    "engine.peak_power_hp": 2.2,
                    "chassis.dry_mass_kg": -3.0,
                },
                "fitment_rules": {
                    "tier": "family",
                    "match": {"chain_pitch": "428", "displacement_max_cc": 165},
                    "description": "Daytona full system for SE Asia 150cc underbones",
                },
                "price_inr": 14500,
                "availability": "order",
                "retailer": "Daytona Thailand",
                "delivery_days": 21,
            },
            {
                "category": "exhaust",
                "brand": "Yoshimura",
                "model_name": "TRC Slip-On Kawasaki ZX-25R",
                "part_number": "YOSHI-TRC-ZX25R",
                "specs": {"type": "slip-on", "material": "SS/CF"},
                "param_deltas": {
                    "engine.peak_power_hp": 2.8,
                    "chassis.dry_mass_kg": -2.2,
                },
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "manufacturers": ["Kawasaki"],
                        "displacement_min_cc": 240,
                        "displacement_max_cc": 260,
                        "engine_configs": ["I4"],
                    },
                    "description": "Yoshimura TRC slip-on for Kawasaki ZX-25R (I4)",
                },
                "price_inr": 42000,
                "availability": "order",
                "retailer": "Yoshimura JP",
                "delivery_days": 28,
            },
            {
                "category": "exhaust",
                "brand": "Austin Racing",
                "model_name": "GP1R Slip-On CBR250RR",
                "part_number": "AR-GP1R-CBR250",
                "specs": {"type": "slip-on", "material": "titanium"},
                "param_deltas": {
                    "engine.peak_power_hp": 2.5,
                    "chassis.dry_mass_kg": -2.0,
                },
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "stroke_type": 4,
                        "manufacturers": ["Honda"],
                        "displacement_min_cc": 245,
                        "displacement_max_cc": 260,
                        "engine_configs": ["I2"],
                    },
                    "description": "Austin Racing GP1R for Honda CBR250RR (parallel twin)",
                },
                "price_inr": 38000,
                "availability": "order",
                "retailer": "Austin Racing UK",
                "delivery_days": 21,
            },
        ]
    )

    # ─── D. CRUISER SMALL/MID — RE 350, Jawa, Yezdi, X440, Meteor ───
    seg_parts.extend(
        [
            {
                "category": "exhaust",
                "brand": "Zard",
                "model_name": "Conical Slip-On RE 350/500",
                "part_number": "ZRD-CONICAL-RE",
                "specs": {"type": "slip-on", "material": "SS"},
                "param_deltas": {
                    "engine.peak_power_hp": 1.2,
                    "chassis.dry_mass_kg": -2.5,
                },
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "manufacturers": ["Royal Enfield"],
                        "displacement_min_cc": 340,
                        "displacement_max_cc": 400,
                        "engine_configs": ["I1"],
                    },
                    "description": "Zard conical slip-on for RE 350 singles (UCE + J-series; 500 UCE fitment exists but is not expressible without matching the 411-452cc Himalayan/Scram/Guerrilla platform — verify fit for 500s)",
                },
                "price_inr": 16500,
                "availability": "in_stock",
                "retailer": "Zard India",
            },
            # HPC-HYDRO-RE350 removed 2026-12-16 (mod audit section 53): HP
            # Corse lists exhausts for the Royal Enfield Himalayan 410 / 450 and
            # Guerrilla 450 only. Listed in seed_catalogs/phantom_parts.py.
            {
                "category": "exhaust",
                "brand": "Vance & Hines",
                "model_name": "Eliminator Slip-On HD X440",
                "part_number": "VH-ELIM-X440",
                "specs": {"type": "slip-on", "material": "chrome"},
                "param_deltas": {
                    "engine.peak_power_hp": 1.8,
                    "chassis.dry_mass_kg": -2.0,
                },
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "manufacturers": ["Harley-Davidson"],
                        "displacement_min_cc": 430,
                        "displacement_max_cc": 450,
                    },
                    "description": "Vance & Hines eliminator slip-on for HD X440",
                },
                "price_inr": 22000,
                "availability": "order",
                "retailer": "Vance & Hines India",
                "delivery_days": 14,
            },
            # SS-STEALTH-X440 removed 2026-12-15 (mod audit section 27):
            # S&S sells no air cleaner for the H-D X440.
            # Listed in seed_catalogs/phantom_parts.py.
        ]
    )

    # ─── E. RE 650 TWIN — specific performance parts ───
    seg_parts.extend(
        [
            # S&S's tapered cone slip-ons for the Interceptor / Continental GT
            # 650 (mod audit section 54): the seed renames the row
            # (seed_catalogs/exhaust_identity.py), narrows its fit
            # (named_fitment.py) and writes S&S's printed weight
            # (printed_weights.py).
            {
                "category": "exhaust",
                "brand": "S&S Cycle",
                "model_name": "Grand National Slip-On RE 650",
                "part_number": "SS-GN-RE650-V2",
                "specs": {"type": "slip-on", "material": "SS"},
                "param_deltas": {
                    "engine.peak_power_hp": 2.8,
                    "chassis.dry_mass_kg": -3.5,
                },
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "manufacturers": ["Royal Enfield"],
                        "engine_configs": ["I2"],
                        "displacement_min_cc": 640,
                        "displacement_max_cc": 660,
                    },
                    "description": "S&S Grand National slip-on for RE 650 twin family",
                },
                "price_inr": 38500,
                "availability": "order",
                "retailer": "S&S EU",
                "delivery_days": 14,
            },
            {
                "category": "ecu",
                "brand": "Power Commander",
                "model_name": "PCV RE 650 Twin Map Kit",
                "part_number": "PC-PCV-RE650",
                "specs": {"type": "piggyback"},
                "param_deltas": {
                    "engine.peak_power_hp": 3.5,
                    "engine.peak_torque_nm": 3.0,
                },
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "manufacturers": ["Royal Enfield"],
                        "engine_configs": ["I2"],
                        "displacement_min_cc": 640,
                        "displacement_max_cc": 660,
                    },
                    "description": "Dynojet PCV for RE 650 twin (Interceptor/GT/Super Meteor/Shotgun)",
                },
                "price_inr": 32500,
                "availability": "order",
                "retailer": "Dynojet India",
                "delivery_days": 14,
            },
            {
                "category": "clutch_kit",
                "brand": "Barnett",
                "model_name": "Scorpion Performance Clutch RE 650",
                "part_number": "BAR-SCORP-RE650",
                "specs": {"type": "performance", "plates": 7},
                "param_overrides": {
                    "drivetrain.clutch_type": "slipper",
                    "clutch.clutch_type": "slipper",
                },
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "manufacturers": ["Royal Enfield"],
                        "engine_configs": ["I2"],
                        "displacement_min_cc": 640,
                        "displacement_max_cc": 660,
                    },
                    "description": "Barnett Scorpion clutch kit for RE 650 twin",
                },
                "price_inr": 42000,
                "availability": "order",
                "retailer": "Barnett India",
                "delivery_days": 14,
            },
        ]
    )

    # ─── F. ADVENTURE — Himalayan, Scram, Xpulse, Tiger, R1250GS ───
    seg_parts.extend(
        [
            {
                "category": "exhaust",
                "brand": "GPR",
                "model_name": "GP Evo4 Himalayan 411/450",
                "part_number": "GPR-EVO4-HIM",
                "specs": {"type": "slip-on", "material": "SS"},
                "param_deltas": {
                    "engine.peak_power_hp": 1.5,
                    "chassis.dry_mass_kg": -2.2,
                },
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "manufacturers": ["Royal Enfield"],
                        "categories": ["adventure"],
                        "displacement_min_cc": 400,
                        "displacement_max_cc": 460,
                    },
                    "description": "GPR GP Evo4 slip-on for RE Himalayan 411/450",
                },
                "price_inr": 24500,
                "availability": "in_stock",
                "retailer": "GPR India",
            },
            {
                "category": "suspension",
                "brand": "YSS",
                "model_name": "G-Series Rear Shock Himalayan/Scram/Xpulse",
                "part_number": "YSS-G-HIMXPL",
                "specs": {"type": "monoshock"},
                "param_deltas": {"chassis.dry_mass_kg": -0.8},
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "stroke_type": 4,
                        "manufacturers": ["Royal Enfield", "Hero"],
                        "categories": ["adventure"],
                        "displacement_min_cc": 180,
                        "displacement_max_cc": 500,
                    },
                    "description": "YSS G-Series rear shock for small-mid ADV",
                },
                "price_inr": 24000,
                "availability": "in_stock",
                "retailer": "YSS India",
            },
            {
                "category": "bodywork",
                "brand": "Heddingham",
                "model_name": "Aluminum Skid Plate ADV",
                "part_number": "HDM-SKID-ADV",
                "specs": {"material": "aluminum"},
                "param_deltas": {"chassis.dry_mass_kg": 1.5},
                "fitment_rules": {
                    "tier": "category",
                    "match": {"categories": ["adventure"]},
                    "description": "Aluminum skid plate for all adventure bikes",
                },
                "price_inr": 6500,
                "availability": "in_stock",
                "retailer": "ADV Gear India",
            },
        ]
    )

    # ─── ENTRY TWINS (300-500cc) — Ninja 400, Z400, R3, MT-03, CBR500R, RS457 ───
    seg_parts.extend(
        [
            {
                "category": "exhaust",
                "brand": "Akrapovic",
                "model_name": "Slip-On Line Ninja 400/Z400",
                # power and weight: the seed replaces the figures below with
                # Akrapovic's dyno table (seed_catalogs/maker_dyno.py).
                "part_number": "AKR-SO-N400",
                "specs": {"type": "slip-on", "material": "titanium"},
                "param_deltas": {
                    "engine.peak_power_hp": 3.2,
                    "chassis.dry_mass_kg": -3.0,
                },
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "manufacturers": ["Kawasaki"],
                        "displacement_min_cc": 395,
                        "displacement_max_cc": 405,
                        "engine_configs": ["I2"],
                    },
                    "description": "Akrapovic slip-on for Kawasaki Ninja 400/Z400",
                },
                "price_inr": 55000,
                "availability": "order",
                "retailer": "Akrapovic EU",
                "delivery_days": 21,
            },
            {
                "category": "exhaust",
                "brand": "Two Brothers Racing",
                "model_name": "S1R Slip-On R3/MT-03",
                "part_number": "TBR-S1R-R3",
                "specs": {"type": "slip-on", "material": "CF"},
                "param_deltas": {
                    "engine.peak_power_hp": 2.5,
                    "chassis.dry_mass_kg": -2.5,
                },
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "manufacturers": ["Yamaha"],
                        "displacement_min_cc": 315,
                        "displacement_max_cc": 325,
                        "engine_configs": ["I2"],
                    },
                    "description": "Two Brothers S1R for Yamaha R3/MT-03",
                },
                "price_inr": 36000,
                "availability": "order",
                "retailer": "TBR USA",
                "delivery_days": 21,
            },
            {
                "category": "ecu",
                "brand": "Dynojet",
                "model_name": "Power Commander V Entry Twins 300-500",
                "part_number": "DJ-PCV-ENTRY",
                "specs": {"type": "piggyback"},
                "param_deltas": {
                    "engine.peak_power_hp": 2.5,
                    "engine.peak_torque_nm": 2.0,
                },
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "stroke_type": 4,
                        "engine_configs": ["I2"],
                        "displacement_min_cc": 300,
                        "displacement_max_cc": 500,
                    },
                    "description": "Dynojet PCV for 300-500cc parallel-twin entry sport",
                },
                "price_inr": 29500,
                "availability": "order",
                "retailer": "Dynojet India",
                "delivery_days": 14,
            },
            {
                "category": "quickshifter",
                "brand": "Dynojet",
                "model_name": "QEM Entry Twins 300-500",
                "part_number": "DJ-QEM-ENTRY",
                "specs": {"type": "up-only"},
                "param_overrides": {
                    "drivetrain.quickshifter": True,
                    "drivetrain.total_shift_time_ms": 70.0,
                },
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "engine_configs": ["I2"],
                        "displacement_min_cc": 300,
                        "displacement_max_cc": 500,
                    },
                    "description": "Dynojet QEM quickshifter for 300-500cc entry twins",
                },
                "price_inr": 18500,
                "availability": "in_stock",
                "retailer": "Dynojet India",
            },
        ]
    )

    # ─── G. SCOOTER — Yamaha Aerox 155 CVT ───
    seg_parts.extend(
        [
            {
                "category": "air_filter",
                "brand": "Malossi",
                "model_name": "E5 Air Filter Aerox/NVX 155",
                "part_number": "MAL-E5-AEROX",
                "specs": {"type": "drop_in"},
                "param_deltas": {"engine.peak_power_hp": 0.6},
                "fitment_rules": {
                    "tier": "family",
                    "match": {"manufacturers": ["Yamaha"], "categories": ["scooter"]},
                    "description": "Malossi E5 air filter for Aerox/NVX 155",
                },
                "price_inr": 4200,
                "availability": "in_stock",
                "retailer": "Malossi India",
            },
            # AKR-SO-AEROX removed 2026-12-15 (mod audit section 27):
            # Akrapovic sells no exhaust for the Yamaha Aerox 155.
            # Listed in seed_catalogs/phantom_parts.py.
        ]
    )

    # ─── SMALL-CC BATTERIES / BRAKES / SUSPENSION (category-tier) ───
    seg_parts.extend(
        [
            {
                "category": "battery",
                "brand": "Amaron",
                "model_name": "Lithium LFP Battery 150-400cc Indian",
                "part_number": "AMR-LFP-IN-SM",
                "specs": {"technology": "lithium_lfp"},
                "param_deltas": {"chassis.dry_mass_kg": -3.5},
                "fitment_rules": {
                    "tier": "family",
                    "match": {"displacement_min_cc": 150, "displacement_max_cc": 410},
                    "description": "Amaron lithium LFP battery for 150-500cc Indian/SE Asia",
                },
                "price_inr": 7200,
                "availability": "in_stock",
                "retailer": "Amaron India",
            },
            {
                "category": "brakes",
                "brand": "EBC",
                "model_name": "HH Sintered Brake Pads Indian 150-400",
                "part_number": "EBC-HH-IN-SM",
                "specs": {"type": "pads", "compound": "sintered"},
                "fitment_rules": {
                    "tier": "family",
                    "match": {"displacement_min_cc": 150, "displacement_max_cc": 400},
                    "description": "EBC HH sintered pads for 150-400cc",
                },
                "price_inr": 3500,
                "availability": "in_stock",
                "retailer": "EBC India",
            },
            {
                "category": "suspension",
                "brand": "K-Tech",
                "model_name": "25IDS Cartridge Kit Indian 200-400",
                "part_number": "KT-25IDS-IN",
                "specs": {"type": "fork_cartridge"},
                "param_deltas": {"chassis.dry_mass_kg": -0.5},
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "manufacturers": ["KTM", "Bajaj", "TVS", "Yamaha", "Honda"],
                        "displacement_min_cc": 200,
                        "displacement_max_cc": 400,
                    },
                    "description": "K-Tech 25IDS fork cartridge kit for Indian 200-400cc",
                },
                "price_inr": 48000,
                "availability": "order",
                "retailer": "K-Tech UK",
                "delivery_days": 21,
            },
        ]
    )

    # ─── AIR FILTER for 150cc SE Asia underbones (chain_pitch=428) ───
    # KOSO-CONE-SEA removed 2026-12-15 (mod audit section 38):
    # KOSO sells no cone filter for 125-165 cc motorcycles; its universal pod is
    # a 35 mm scooter pod for 12-21 mm carbs, and the row fit 58 bikes, most injected.
    # Listed in seed_catalogs/phantom_parts.py.

    # ─── BODYWORK / WEIGHT-REDUCTION for Indian small-cc ───
    seg_parts.extend(
        [
            {
                "category": "bodywork",
                "brand": "Puig",
                "model_name": "Race Windscreen Indian 200-400 Sport",
                "part_number": "PUIG-RACE-IN-SPT",
                "specs": {"material": "PMMA"},
                "param_deltas": {"aero.cd": -0.015},
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "manufacturers": [
                            "KTM",
                            "Bajaj",
                            "TVS",
                            "Yamaha",
                            "Honda",
                            "Kawasaki",
                        ],
                        "displacement_min_cc": 195,
                        "displacement_max_cc": 410,
                        "categories": ["sport", "naked"],
                    },
                    "description": "Puig race windscreen for Indian 150-500cc sport/naked",
                },
                "price_inr": 5800,
                "availability": "in_stock",
                "retailer": "Puig India",
            },
            {
                "category": "bodywork",
                "brand": "Carbonin",
                "model_name": "Carbon Fiber Race Fairing KTM RC 390",
                "part_number": "CBN-CF-RC390",
                "specs": {"material": "carbon_fiber"},
                "param_deltas": {"chassis.dry_mass_kg": -4.5, "aero.cd": -0.02},
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "categories": ["sport"],
                        "manufacturers": ["KTM"],
                        "displacement_min_cc": 370,
                        "displacement_max_cc": 400,
                        "engine_configs": ["I1"],
                    },
                    "description": "Carbonin CF race fairing for KTM RC 390",
                },
                "price_inr": 48000,
                "availability": "order",
                "retailer": "Carbonin EU",
                "delivery_days": 28,
            },
        ]
    )

    parts += seg_parts

    # Final 5 parts to reach 240 — universal-tier general purpose items
    misc_parts += [
        {
            "category": "battery",
            "brand": "Yuasa",
            "model_name": "YTX20L-BS High-Performance Battery",
            "part_number": "YUA-YTX20L",
            "specs": {"technology": "calcium"},
            "fitment_rules": {
                "tier": "universal",
                "description": "Standard high-performance battery for all motorcycles",
            },
            "price_inr": 5500,
            "availability": "in_stock",
            "retailer": "Yuasa India",
        },
        {
            "category": "bodywork",
            "brand": "Generic",
            "model_name": "Universal Frame Sliders Kit",
            "part_number": "GEN-SLIDERS",
            "specs": {"material": "plastic"},
            "param_deltas": {"chassis.dry_mass_kg": 0.5},
            "fitment_rules": {
                "tier": "universal",
                "description": "Universal frame sliders for crash protection",
            },
            "price_inr": 4000,
            "availability": "in_stock",
            "retailer": "MotoParts India",
        },
        {
            "category": "fuel_system",
            "brand": "Tygon",
            "model_name": "Universal Fuel Line Upgrade Kit",
            "part_number": "TYG-FUEL-KIT",
            "specs": {"type": "fuel_line"},
            "fitment_rules": {
                "tier": "universal",
                "description": "Universal fuel line replacement kit",
            },
            "price_inr": 2500,
            "availability": "in_stock",
            "retailer": "MotoParts India",
        },
        {
            "category": "suspension",
            "brand": "Generic",
            "model_name": "Universal Fork Brace Kit",
            "part_number": "GEN-FORK-BRACE",
            "specs": {"type": "brace"},
            "param_deltas": {"chassis.dry_mass_kg": 0.3},
            "fitment_rules": {
                "tier": "universal",
                "description": "Universal fork brace for all motorcycles",
            },
            "price_inr": 8000,
            "availability": "in_stock",
            "retailer": "MotoParts India",
        },
        {
            "category": "brakes",
            "brand": "Generic",
            "model_name": "Universal DOT-4 Brake Fluid Premium",
            "part_number": "GEN-DOT4-PRO",
            "specs": {"type": "fluid"},
            "fitment_rules": {
                "tier": "universal",
                "description": "Premium DOT-4 brake fluid for all motorcycles",
            },
            "price_inr": 800,
            "availability": "in_stock",
            "retailer": "MotoParts India",
        },
    ]

    parts += misc_parts

    count = 0
    errors = 0
    for p in parts:
        try:
            db.parts.create(
                category_name=p["category"],
                brand=p["brand"],
                model_name=p["model_name"],
                part_number=p.get("part_number"),
                specifications=p.get("specs", {}),
                fitment_rules=p.get("fitment_rules"),
                fitment_notes=p.get("fitment_notes"),
                param_overrides=p.get("param_overrides"),
                param_deltas=p.get("param_deltas"),
                param_multipliers=p.get("param_multipliers"),
                price_inr=p.get("price_inr"),
                retailer=p.get("retailer"),
                availability=p.get("availability", "in_stock"),
                estimated_delivery_days=p.get("delivery_days"),
            )
            count += 1
        except Exception as e:
            errors += 1
            logger.warning(f"seed_parts_catalog: skipping '{p.get('model_name')}': {e}")

    if errors > 0:
        logger.info(f"seed_parts_catalog: imported {count} parts, {errors} errors")
    return count


# Compound types that are plausible as factory (OEM) rubber.
#
# Deliberately an ALLOWLIST, not a denylist. The ±20 mm fallback below used to
# skip ('race', 'drag_dot', 'drag_slick'); the catalog later gained a 'drag'
# compound (10 rows, mu_peak 1.85 — the highest-grip rows in the table) which
# the denylist did not name. Because fallback candidates are ordered mu_peak
# DESC, those drag slicks WON the fallback and the shipped DB ended up
# asserting M&H Racemaster / Avon AM23A drag rubber as the OEM fitment for 24
# bikes — including all three pinned reference bikes — contradicting this
# function's own docstring. With an allowlist, a compound nobody has vetted is
# excluded until someone consciously adds it here: an honestly-absent fitment
# beats a confidently-wrong one.
#
# Membership rule: the compound must be something a manufacturer could bolt on
# at the factory and sell to a road-legal customer. Track-only and drag rubber
# ('race', 'drag', 'drag_dot', 'drag_slick') never qualifies — those belong to
# the 'recommended' / 'drag_prep' fitment tiers, not 'oem'.
OEM_COMPOUNDS = frozenset(
    {"sport", "street", "commuter", "cruiser", "adventure", "vintage"}
)


def parse_tire_size(size_str: str | None) -> tuple[int | None, int | None]:
    """Parse '190/50-17' / '190/55ZR17' -> (width_mm, rim_inch), else (None, None)."""
    if not size_str:
        return None, None
    # Remove common construction / speed-rating markers.
    s = size_str.replace("ZR", "/").replace("R", "/").replace("Z", "")
    parts = s.split("/")
    try:
        if len(parts) >= 2:
            width = int(parts[0])
            # Rim lives in the third part, or trails the second one.
            if len(parts) >= 3:
                rim = int(parts[2].split("-")[-1])
            else:
                rim = int(parts[1].split("-")[-1])
            return width, rim
    except (ValueError, IndexError):
        pass
    return None, None


# Compounds rejected by pick_oem_tire, logged once each per process so a
# newly-added compound surfaces instead of silently vanishing from OEM picks.
_NON_OEM_COMPOUNDS_SEEN: set = set()


def pick_oem_tire(db: MotoQuantDB, position: str, size_str: str) -> dict | None:
    """Pick the tire a factory (OEM) fitment for `position`/`size_str` should use.

    Two strategies, in order:
      1. Exact size-designation match, sport compound preferred over street.
      2. Fallback: same rim diameter, width within ±20 mm, compound in
         OEM_COMPOUNDS (see the constant for why that is an allowlist).

    Returns the tire row (dict) or None when nothing acceptable exists — the
    caller must treat None as "this bike has no known OEM fitment" and write
    nothing, rather than reaching for the nearest high-grip row.

    Shared with scripts/patch_2026_08_08_fitment_integrity.py so the cleaned
    shipped DB is a fixed point of this seeder.
    """
    import logging

    logger = logging.getLogger(__name__)

    if not size_str:
        return None

    # Strategy 1: exact size match with a preferred compound.
    for compound in ("sport", "street"):
        tires = db.tires.search(
            position=position,
            compound_type=compound,
            size=size_str,
            limit=5,
        )
        if tires:
            return tires[0]

    # Strategy 2: rim + width proximity, restricted to street-plausible rubber.
    width, rim = parse_tire_size(size_str)
    if not (width and rim):
        return None
    for tire in db.tires.search(position=position, limit=100):
        compound = tire.get("compound_type")
        if compound not in OEM_COMPOUNDS:
            if compound not in _NON_OEM_COMPOUNDS_SEEN:
                _NON_OEM_COMPOUNDS_SEEN.add(compound)
                logger.debug(
                    "pick_oem_tire: compound %r not in OEM_COMPOUNDS — skipped "
                    "for OEM fitments (add it there if it is street rubber)",
                    compound,
                )
            continue
        t_width = tire.get("width_mm")
        t_rim = tire.get("rim_diameter_inch")
        if t_rim == rim and t_width and abs(t_width - width) <= 20:
            return tire
    return None


def _has_oem_fitment(db: MotoQuantDB, bike_model_id: int, position: str) -> bool:
    return (
        db._conn.execute(
            """SELECT 1 FROM bike_tire_fitments
               WHERE bike_model_id = ? AND position = ? AND fitment_type = 'oem'
               LIMIT 1""",
            (bike_model_id, position),
        ).fetchone()
        is not None
    )


def seed_bike_tire_fitments(db: MotoQuantDB, preserve_existing: bool = False) -> int:
    """
    Link bikes to tires based on OEM fitments extracted from bike configs.

    ``preserve_existing=True`` (what ``seed_all`` uses) only fills
    (bike, position) slots that have no OEM fitment yet: an existing OEM row is
    curated data (scripts/patch_2026_08_08_fitment_integrity.py decided those
    slots) and a re-seed must not supersede it with a fresh pick.

    For each bike in the database with a tire_params config:
    1. Extracts front_size and rear_size from the bike_config's tire_params JSON
    2. Finds a matching tire via pick_oem_tire()
    3. Links it with link_bike_fitment(is_default=True) as the OEM fitment

    Matching strategy (see pick_oem_tire): exact size_designation match with
    compound_type IN ('sport', 'street') first, else rim + width within ±20 mm
    restricted to OEM_COMPOUNDS. No match => no row is written (honest
    absence); race/drag rubber is never an OEM fitment.

    Re-running is convergent: link_bike_fitment(is_default=True) supersedes the
    previous default for the same (bike, position), so a changed pick replaces
    the old row instead of appending a second "default OEM" tire.

    Returns count of fitments created.
    """
    import json
    import logging

    logger = logging.getLogger(__name__)

    # Get all bike configs currently in DB
    rows = db._conn.execute(
        """SELECT bc.id, bc.bike_model_id, bc.tire_params
           FROM bike_configs bc
           WHERE bc.is_current = 1 AND bc.config_name = 'stock'
           ORDER BY bc.bike_model_id"""
    ).fetchall()

    count = 0
    for row in rows:
        try:
            bike_model_id = row["bike_model_id"]
            tire_params_json = row["tire_params"]

            # Parse tire_params JSON
            tire_params = json.loads(tire_params_json)
            rear_size = tire_params.get("rear_size")
            front_size = tire_params.get("front_size")

            if not rear_size:
                logger.debug(
                    f"bike_model_id {bike_model_id}: no rear_size found in config"
                )
                continue

            # For each position (rear, front), find a matching tire
            for position, size_str in [
                ("rear", rear_size),
                ("front", front_size),
            ]:
                if not size_str:
                    continue
                if preserve_existing and _has_oem_fitment(db, bike_model_id, position):
                    continue

                matched_tire = pick_oem_tire(db, position, size_str)

                if matched_tire:
                    db.tires.link_bike_fitment(
                        bike_model_id=bike_model_id,
                        tire_model_id=matched_tire["id"],
                        position=position,
                        fitment_type="oem",
                        is_default=True,
                    )
                    count += 1
                    logger.debug(
                        f"bike_model_id {bike_model_id} ({position}): "
                        f"linked {matched_tire['manufacturer_name']} {matched_tire['model_name']} "
                        f"({matched_tire['size_designation']})"
                    )
                else:
                    logger.warning(
                        f"bike_model_id {bike_model_id}: no matching tire found for "
                        f"{position} {size_str}"
                    )

        except Exception as e:
            logger.error(
                f"seed_bike_tire_fitments: error processing bike_config {row['id']}: {e}"
            )

    return count


@contextmanager
def _protect_existing_rows(db: MotoQuantDB):
    """Freeze every parts / tire_models row that exists before the seed runs.

    Rows inserted during this seed keep the normal upsert semantics (so a fresh
    seed behaves exactly as before, including notation-twin tire merges); rows
    that were already there are left untouched.
    """
    parts_max = db._conn.execute("SELECT COALESCE(MAX(id), 0) FROM parts").fetchone()[0]
    tires_max = db._conn.execute(
        "SELECT COALESCE(MAX(id), 0) FROM tire_models"
    ).fetchone()[0]
    db.parts.protect_ids_upto = parts_max
    db.tires.protect_ids_upto = tires_max
    try:
        yield
    finally:
        db.parts.protect_ids_upto = None
        db.tires.protect_ids_upto = None


def seed_all(db: MotoQuantDB, overwrite_existing: bool = False) -> dict:
    """
    Master seeding function: initialise all reference data in order.
    Returns a summary dict of rows inserted.

    Non-destructive on a populated catalog (October 2026 audit): `db seed` /
    `make db` on the shipped motoquant.db used to overwrite 468 curated part
    rows (prices, names, availability, fitment rules), 38 tires, supersede 32
    curated OEM fitments and mint 3 phantom reference-config versions —
    reverting patch data no seed source carries. Existing parts/tires and OEM
    fitment slots are now preserved and only MISSING rows are added; the
    config guard in BikeRepository.create_config compares semantically.
    Pass ``overwrite_existing=True`` to force the old seed-source-wins upsert.

    NOTE: `seed_bike_tire_fitments(db)` only links bikes that exist at seed
    time (the 3 reference bikes). Callers that also run `import_batch(...)`
    afterwards should re-run `seed_bike_tire_fitments(db)` once all bikes are
    present — otherwise fitments will only cover reference bikes.
    """
    if overwrite_existing:
        return _seed_all(db, preserve_existing=False)
    with _protect_existing_rows(db):
        return _seed_all(db, preserve_existing=True)


def _seed_all(db: MotoQuantDB, preserve_existing: bool) -> dict:
    from .seed_catalogs.adv_cruiser_exhausts import seed_adv_cruiser_exhausts
    from .seed_catalogs.battery_rows import apply_battery_rows
    from .seed_catalogs.chamber_bound import apply_chamber_bound
    from .seed_catalogs.drag_essentials import seed_drag_essentials
    from .seed_catalogs.drag_prep_specialty import seed_drag_prep_specialty
    from .seed_catalogs.drag_specific import seed_drag_specific
    from .seed_catalogs.drag_tires_cruiser import seed_drag_tires_cruiser
    from .seed_catalogs.drop_in_filters import apply_drop_in_filter_gain
    from .seed_catalogs.euro_brand_exhausts import seed_euro_brand_exhausts
    from .seed_catalogs.exhaust_class import apply_exhaust_class_gain
    from .seed_catalogs.exhaust_identity import apply_exhaust_identity
    from .seed_catalogs.filter_types import apply_filter_types
    from .seed_catalogs.fit_checks import apply_fit_checks
    from .seed_catalogs.full_systems import apply_full_system_gain
    from .seed_catalogs.indian_retailer_depth import seed_indian_retailer_depth
    from .seed_catalogs.layout_proxies import apply_layout_proxies
    from .seed_catalogs.maker_dyno import apply_maker_dyno, apply_maker_fitment
    from .seed_catalogs.maker_lines import apply_maker_lines
    from .seed_catalogs.map_devices import apply_map_device_gain
    from .seed_catalogs.named_fitment import apply_named_fitment
    from .seed_catalogs.premium_universal import seed_premium_universal
    from .seed_catalogs.printed_weights import apply_printed_weights
    from .seed_catalogs.small_single_exhausts import apply_small_single_exhausts
    from .seed_catalogs.small_twin_exhausts import apply_small_twin_exhausts
    from .seed_catalogs.stroke_fitment import apply_four_stroke_fitment
    from .seed_catalogs.two_stroke import seed_two_stroke
    from .seed_catalogs.universal_exhausts import apply_universal_exhausts
    from .seed_catalogs.unverified_parts import apply_unverified_parts
    from .seed_catalogs.value_sources import apply_unsourced_marks
    from .seed_catalogs.withdrawn_values import apply_withdrawals
    from .seed_recommended_fitments import seed_recommended_fitments

    seed_reference_bikes(db)
    n_tires = seed_tire_library(db)
    n_parts = seed_parts_catalog(db)
    # Expansion catalogs (April 2026): bike-specific mod libraries across
    # ADV/cruiser exhausts, drag-specific mods, premium universal options,
    # 2-stroke-specific parts (pipes, reeds, powervalve controllers),
    # and deep Indian-market retailer parts (R15/NS200/RE650/R1/Hayabusa variants).
    n_parts += seed_adv_cruiser_exhausts(db)
    n_parts += seed_drag_specific(db)
    n_parts += seed_premium_universal(db)
    n_parts += seed_two_stroke(db)
    n_parts += seed_indian_retailer_depth(db)
    n_parts += seed_drag_prep_specialty(db)
    # July 2026 international drag expansion: lowering kits / air shifters /
    # lockup clutches (3 new categories, self-registering), V2-cruiser nitrous,
    # Trask M8 turbo kits, and exhaust depth for Triumph/MV/Guzzi/CFMoto.
    n_parts += seed_drag_essentials(db)
    n_parts += seed_euro_brand_exhausts(db)
    # December 2026 mod audit: rows that name a product their maker sells
    # under another name are renamed to it first (the Tiger 1200 "Racing full
    # system" is Akrapovic's Tiger 1200 slip-on; seed_catalogs/
    # exhaust_identity.py, scripts/patch_2026_12_15_exhaust_identity.py).
    apply_exhaust_identity(db._conn, min_id=db.parts.protect_ids_upto or 0)
    # Akrapovic exhausts whose maker publishes a
    # stock-vs-system dyno table carry that table's power ratio and weight
    # change (seed_catalogs/maker_dyno.py) in place of the hp / kg figures
    # their catalog entries above were written with. Rows that existed
    # before this seed are left to scripts/patch_2026_12_15_maker_dyno.py.
    apply_maker_dyno(db._conn, min_id=db.parts.protect_ids_upto or 0)
    # ... and fit only the model years the maker lists for that product
    # (scripts/patch_2026_12_15_maker_fitment.py for existing rows).
    apply_maker_fitment(db._conn, min_id=db.parts.protect_ids_upto or 0)
    # Engine-map devices (flashes, replacement ECUs, piggybacks) carry the
    # median gain of published back-to-back map-device dyno tests in place of
    # the fixed hp figures they were written with (seed_catalogs/map_devices.py;
    # scripts/patch_2026_12_15_map_devices.py for existing rows).
    apply_map_device_gain(db._conn, min_id=db.parts.protect_ids_upto or 0)
    # Air filter rows typed as the product their maker sells: BMC's RACE
    # filters, Sprint's Panigale V4 P08 and MWR's KTM 390 filter are drop-in
    # elements, DNA's Stage 2 is an airbox-lid kit
    # (seed_catalogs/filter_types.py; scripts/patch_2026_12_15_filter_types.py
    # for existing rows). Runs before the drop-in gain, which follows the type.
    apply_filter_types(db._conn, min_id=db.parts.protect_ids_upto or 0)
    # Drop-in air filter elements likewise carry the median of published
    # back-to-back filter dyno tests (seed_catalogs/drop_in_filters.py;
    # scripts/patch_2026_12_15_drop_in_filters.py for existing rows).
    apply_drop_in_filter_gain(db._conn, min_id=db.parts.protect_ids_upto or 0)
    # FMF's and SuperTrapp's universal slip-ons are one row per power band, so
    # each bike gets its own band's measured exhaust gain (a stand-in between
    # the bands) in place of a flat hp figure (seed_catalogs/
    # universal_exhausts.py; scripts/patch_2026_12_15_universal_exhausts.py
    # for existing rows).
    universal = apply_universal_exhausts(
        db._conn, min_id=db.parts.protect_ids_upto or 0
    )
    n_parts += len(universal["added"])
    # The Ninja 300, Versys-X 300 and GT250R get the slip-on their maker or a
    # dealer lists for them by name, in place of Austin's phantom 250 cc
    # slip-on (seed_catalogs/small_twin_exhausts.py;
    # scripts/patch_2026_12_15_small_twin_exhausts.py for existing rows).
    twins = apply_small_twin_exhausts(db._conn, min_id=db.parts.protect_ids_upto or 0)
    n_parts += len(twins["added"])
    # The small singles whose only exhaust row was Daytona's "TPS" phantom
    # get the exhaust their maker or a dealer lists for them by name
    # (seed_catalogs/small_single_exhausts.py;
    # scripts/patch_2026_12_16_small_single_exhausts.py for existing rows).
    singles = apply_small_single_exhausts(
        db._conn, min_id=db.parts.protect_ids_upto or 0
    )
    n_parts += len(singles["added"])
    # Exhausts for bikes up to 50 hp, and slip-ons for bikes from 80 hp, carry
    # the median of published back-to-back exhaust dyno tests on bikes of that
    # size (seed_catalogs/exhaust_class.py;
    # scripts/patch_2026_12_15_exhaust_class.py for existing rows).
    apply_exhaust_class_gain(db._conn, min_id=db.parts.protect_ids_upto or 0)
    # Parts built for four-stroke engines (exhausts, an ECU flash, an injector
    # piggyback, a turbo and a supercharger kit) do not fit two-strokes
    # (seed_catalogs/stroke_fitment.py;
    # scripts/patch_2026_12_15_stroke_fitment.py for existing rows).
    apply_four_stroke_fitment(db._conn, min_id=db.parts.protect_ids_upto or 0)
    # Full systems for inline fours from 94 hp, and for parallel twins and
    # triples from 68 hp, carry the median of Akrapovic's no-remap full-system
    # tables for that layout; those for litre superbikes carry the median of
    # its tables measured with the required map, and hold the engine-map slot
    # (seed_catalogs/full_systems.py;
    # scripts/patch_2026_12_15_full_systems.py for existing rows).
    apply_full_system_gain(db._conn, min_id=db.parts.protect_ids_upto or 0)
    # Three battery rows fit the bikes their maker data names and carry the
    # battery type it states (seed_catalogs/battery_rows.py;
    # scripts/patch_2026_12_15_batteries.py for existing rows).
    apply_battery_rows(db._conn, min_id=db.parts.protect_ids_upto or 0)
    # Rows named for one bike fit that bike and the bikes its maker's list
    # names, not every model of the same maker and engine size
    # (seed_catalogs/named_fitment.py;
    # scripts/patch_2026_12_15_named_fitment.py for existing rows).
    apply_named_fitment(db._conn, min_id=db.parts.protect_ids_upto or 0)
    # Rows that stand for a maker's line of bike-specific parts (Yoshimura's
    # 600 cc full systems, LeoVince's 600 cc slip-ons) fit the bikes the
    # maker's or a dealer's listings name, not every sport four of the size
    # (seed_catalogs/maker_lines.py;
    # scripts/patch_2026_12_16_maker_lines.py for existing rows).
    apply_maker_lines(db._conn, min_id=db.parts.protect_ids_upto or 0)
    # Rows whose window uses engine layout as a stand-in for a kind of bike
    # name the bikes their maker lists that a corrected layout would drop;
    # rows named for one bike stop naming a layout
    # (seed_catalogs/layout_proxies.py;
    # scripts/patch_2026_12_16_layout_proxies.py for existing rows).
    apply_layout_proxies(db._conn, min_id=db.parts.protect_ids_upto or 0)
    # Values physics does not allow (a chain-efficiency gain over an OEM
    # sealed chain, a battery saving larger than the battery replaced) are
    # taken out of the parameters and kept in specifications["withdrawn"]
    # (seed_catalogs/withdrawn_values.py; scripts/patch_2026_12_15_
    # chain_efficiency.py and patch_2026_12_15_batteries.py for existing rows).
    apply_withdrawals(db._conn, min_id=db.parts.protect_ids_upto or 0)
    # Two-stroke expansion chambers gain no more than the largest measured
    # chamber gain (Cycle World's RD350, 1978) on the smallest bike they fit
    # (seed_catalogs/chamber_bound.py;
    # scripts/patch_2026_12_15_chamber_bound.py for existing rows).
    apply_chamber_bound(db._conn, min_id=db.parts.protect_ids_upto or 0)
    # Exhausts whose maker prints the stock and product weights carry that
    # weight change (seed_catalogs/printed_weights.py;
    # scripts/patch_2026_12_15_printed_weights.py for existing rows).
    apply_printed_weights(db._conn, min_id=db.parts.protect_ids_upto or 0)
    # Rows whose fit was narrowed to the maker's list record which fitted
    # bikes that list was read for, and mark the others unverified
    # (seed_catalogs/fit_checks.py;
    # scripts/patch_2026_12_15_sc_project_fitment.py for existing rows).
    apply_fit_checks(db._conn, min_id=db.parts.protect_ids_upto or 0)
    # Rows whose product neither search found, where the channels such a
    # seller uses could not be read, carry an "unverified" product check
    # (seed_catalogs/unverified_parts.py;
    # scripts/patch_2026_12_16_unverified_parts.py for existing rows).
    apply_unverified_parts(db._conn, min_id=db.parts.protect_ids_upto or 0)
    # Last over the parts: every row lists, in specifications["unsourced"],
    # the values it writes that are neither the product itself nor covered by
    # a source mark (seed_catalogs/value_sources.py;
    # scripts/patch_2026_12_15_value_sources.py for existing rows).
    apply_unsourced_marks(db._conn, min_id=db.parts.protect_ids_upto or 0)
    n_fitments = seed_bike_tire_fitments(db, preserve_existing=preserve_existing)
    # Recommended/drag_prep fitments (Apr 27, 2026): adds upgrade-tier fitments
    # beyond OEM with on-the-fly tire creation when referenced models are missing.
    rec_stats = seed_recommended_fitments(db)
    n_fitments += rec_stats.get("inserted", 0) if isinstance(rec_stats, dict) else 0
    n_tires += rec_stats.get("tires_created", 0) if isinstance(rec_stats, dict) else 0
    # July 2026 drag + cruiser tire packs. MUST run after OEM + recommended
    # fitments exist — its fitment planner queries OEM rim/width rows.
    drag_tire_stats = seed_drag_tires_cruiser(db)
    if isinstance(drag_tire_stats, dict):
        n_tires += drag_tire_stats.get("tires_created", 0)
        n_fitments += drag_tire_stats.get("fitments_inserted", 0)
    summary = {
        "bikes": 3,
        "tires": n_tires,
        "parts": n_parts,
        "fitments": n_fitments,
    }
    return summary
