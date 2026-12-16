"""
MotoQuant — Two-Stroke Specific Parts Catalog
=============================================
Seeds ~40 two-stroke-specific parts across 7 sub-categories:
  - Expansion chambers (pipes): FMF / DEP / Tyga / Jolly Moto / JL / Arrow (10 parts)
  - Reed valves: VForce 3/4, Boyesen RAD Valve, Moto Tassinari (6 parts)
  - Powervalve ECU / controller upgrades: Zeeltronic RAVE/YPVS controllers (5 parts)
  - Jet kits & carb rejetting: Dynojet Stage 1/2/3 for 2T (5 parts)
  - Head mods: squish band machining, compression bumps (4 parts)
  - 2T-specific ignition (Zeeltronic programmable, Vape CDI, HPI stator) (4 parts)
  - 2T carb upgrades (Keihin PWK, Mikuni TMX) (4 parts)

All parts target the 20 2-stroke bikes seeded in `known_bikes.py`:
  RD350/RD400/RD500LC/RZV500R/RX100/RX135/RXZ135/TZR250 (Yamaha)
  RGV250/RG500/GT750 (Suzuki)
  KR-1S/H2 Mach IV (Kawasaki)
  NSR250R/CR500R (Honda)
  RS125/RS250 (Aprilia)
  KTM 300 EXC / 250 SX
  Yezdi 250 (single)

Fitment rules use `manufacturers` + `engine_configs` + displacement bounds. Many
fitment blocks include `stroke_type_filter: 2` as a description hint — the runtime
fitment engine does not yet check this field, but `engine_configs` filters I1/I2
inherently separate 2T from 4T since no family overlaps on the exact match set.

Price range: ₹4k (jet kit) – ₹75k (full expansion chamber + silencer).
"""

from motoquant.database.seed_catalogs import _create_parts_batch
from motoquant.database.seed_catalogs.chamber_makers import seed_entry, split_entry
from motoquant.database.seed_catalogs.two_stroke_renames import renamed_entry


def seed_two_stroke(db) -> int:
    """
    Seeds 2-stroke-specific performance parts.
    Returns count of parts created.
    """
    parts = []

    # Written as one Arrow chamber set for three 250 twins; seeded below as the
    # chamber set Tyga sells for each (mod audit section 37).
    arrow_gp250 = {
        "category": "exhaust",
        "brand": "Arrow",
        "model_name": "Arrow Expansion Chambers RS250 / RGV250 / NSR250",
        "part_number": "ARR-GP250-PIPE",
        "specs": {
            "type": "expansion_chamber",
            "material": "stainless_steel",
            "config": "twin_pipe",
            "stroke_type": 2,
            "weight_kg": 5.5,
        },
        "param_deltas": {
            "engine.peak_power_hp": 8,
            "engine.peak_torque_nm": 4,
            "chassis.dry_mass_kg": -2.8,
        },
        "param_overrides": {
            "engine.expansion_chamber": True,
            "engine.tuned_rpm": 11200,
        },
        "fitment_rules": {
            "tier": "family",
            "match": {
                "manufacturers": ["Aprilia", "Honda", "Suzuki"],
                "engine_configs": ["I2", "V2"],
                "displacement_min_cc": 245,
                "displacement_max_cc": 260,
                "stroke_type": 2,
            },
            "description": "Arrow GP-spec pipes for 250 V-twin 2T (RS250 / RGV250 / NSR250); 11.2k tuned peak",
        },
        "price_inr": 55000,
        "availability": "import_only",
        "retailer": "Arrow Europe",
        "delivery_days": 25,
    }

    # ══════════════════════════════════════════════════════════════
    # EXPANSION CHAMBERS (10 parts)
    # Pipe tuning is THE single biggest mod for a 2T — shifts torque peak
    # RPM and widens powerband. Param deltas: +peak_power_hp, +peak_torque_nm,
    # and engine.tuned_rpm bump (upshift pipe = higher RPM peak).
    # ══════════════════════════════════════════════════════════════

    parts.extend(
        [
            # --- Yamaha RD / RZ / RX series (air-cooled & LC twins) ---
            {
                "category": "exhaust",
                "brand": "Jim Lomas (JL)",
                "model_name": "JL Expansion Chambers RD350/RD400",
                "part_number": "JL-RD-350-400",
                "specs": {
                    "type": "expansion_chamber",
                    "material": "mild_steel",
                    "stroke_type": 2,
                    "config": "twin_pipe",
                    "silencer": "aluminium_stinger",
                    "weight_kg": 7.5,
                },
                "param_deltas": {
                    "engine.peak_power_hp": 9,
                    "engine.peak_torque_nm": 5,
                    "chassis.dry_mass_kg": -3.5,
                },
                "param_overrides": {
                    "engine.expansion_chamber": True,
                    "engine.tuned_rpm": 8200,
                },
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "manufacturers": ["Yamaha"],
                        "engine_configs": ["I2"],
                        "displacement_min_cc": 330,
                        "displacement_max_cc": 410,
                        "stroke_type": 2,
                    },
                    "description": "JL pipes for air-cooled RD350/400 twins; race-spec, tuned_rpm pushed to 8200",
                },
                "price_inr": 42000,
                "availability": "import_only",
                "retailer": "Jim Lomas UK",
                "delivery_days": 30,
            },
            # TYG-RD500-QUAD: the maker named here sells no such chamber. The row is
            # the chamber its maker sells for the bike (mod audit section 34,
            # seed_catalogs/chamber_makers.py); the figures below are the ones
            # it was written with.
            seed_entry(
                {
                    "category": "exhaust",
                    "brand": "Tyga Performance",
                    "model_name": "Tyga Expansion Chambers RD500LC / RZV500R",
                    "part_number": "TYG-RD500-QUAD",
                    "specs": {
                        "type": "expansion_chamber",
                        "material": "mild_steel",
                        "config": "quad_pipe_v4",
                        "stroke_type": 2,
                        "weight_kg": 11.0,
                    },
                    "param_deltas": {
                        "engine.peak_power_hp": 22,
                        "engine.peak_torque_nm": 10,
                        "chassis.dry_mass_kg": -5.0,
                    },
                    "param_overrides": {
                        "engine.expansion_chamber": True,
                        "engine.tuned_rpm": 10200,
                    },
                    "fitment_rules": {
                        "tier": "family",
                        "match": {
                            "manufacturers": ["Yamaha"],
                            "engine_configs": ["I4", "V4"],
                            "displacement_min_cc": 495,
                            "displacement_max_cc": 510,
                            "stroke_type": 2,
                        },
                        "description": "Tyga quad-pipe set for RD500LC / RZV500R V4 2T; full race, 10k tuned peak",
                    },
                    "price_inr": 75000,
                    "availability": "import_only",
                    "retailer": "Tyga Thailand",
                    "delivery_days": 21,
                }
            ),
            # JM-YAM-RX-100-135: the maker named here sells no such chamber. The row is
            # the chamber its maker sells for the bike (mod audit section 34,
            # seed_catalogs/chamber_makers.py); the figures below are the ones
            # it was written with.
            seed_entry(
                {
                    "category": "exhaust",
                    "brand": "Jolly Moto",
                    "model_name": "Jolly Moto Chambers RX100 / RX135 / RXZ",
                    "part_number": "JM-YAM-RX-100-135",
                    "specs": {
                        "type": "expansion_chamber",
                        "material": "mild_steel",
                        "config": "single_pipe",
                        "stroke_type": 2,
                        "weight_kg": 3.8,
                    },
                    "param_deltas": {
                        "engine.peak_power_hp": 4,
                        "engine.peak_torque_nm": 2,
                        "chassis.dry_mass_kg": -1.5,
                    },
                    "param_overrides": {
                        "engine.expansion_chamber": True,
                        "engine.tuned_rpm": 8000,
                    },
                    "fitment_rules": {
                        "tier": "family",
                        "match": {
                            "manufacturers": ["Yamaha"],
                            "engine_configs": ["I1"],
                            "displacement_min_cc": 95,
                            "displacement_max_cc": 140,
                            "stroke_type": 2,
                        },
                        "description": "Jolly Moto pipe for Yamaha RX100/RX135/RXZ135 singles; drag-scene staple",
                    },
                    "price_inr": 14000,
                    "availability": "in_stock",
                    "retailer": "Jolly Moto India",
                    "delivery_days": 5,
                }
            ),
            # --- Aprilia / Honda / Suzuki 250 GP replica twins ---
            # ARR-GP250-PIPE: Arrow sells silencers, no chambers, for these bikes. The
            # row is Tyga's RS250 chamber set, and Tyga's RGV250 VJ22 and NSR250 MC21
            # sets are rows of their own with the same figures (mod audit section 37,
            # seed_catalogs/chamber_makers.py); the figures are the ones written above.
            seed_entry(arrow_gp250),
            split_entry(arrow_gp250, "TYGA-EXCS-0010"),
            split_entry(arrow_gp250, "TYGA-EXCS-0006A"),
            # DEP-S7-RS125: the maker named here sells no such chamber. The row is
            # the chamber its maker sells for the bike (mod audit section 34,
            # seed_catalogs/chamber_makers.py); the figures below are the ones
            # it was written with.
            seed_entry(
                {
                    "category": "exhaust",
                    "brand": "DEP Pipes",
                    "model_name": "DEP S7 Expansion Chamber Aprilia RS125",
                    "part_number": "DEP-S7-RS125",
                    "specs": {
                        "type": "expansion_chamber",
                        "material": "mild_steel",
                        "config": "single_pipe",
                        "stroke_type": 2,
                        "weight_kg": 3.2,
                    },
                    "param_deltas": {
                        "engine.peak_power_hp": 6,
                        "engine.peak_torque_nm": 3,
                        "chassis.dry_mass_kg": -1.8,
                    },
                    "param_overrides": {
                        "engine.expansion_chamber": True,
                        "engine.tuned_rpm": 11500,
                    },
                    "fitment_rules": {
                        "tier": "family",
                        "match": {
                            "manufacturers": ["Aprilia"],
                            "engine_configs": ["I1"],
                            "displacement_min_cc": 120,
                            "displacement_max_cc": 135,
                            "stroke_type": 2,
                        },
                        "description": "DEP S7 pipe for Aprilia RS125; race-spec, 11.5k tuned peak",
                    },
                    "price_inr": 22000,
                    "availability": "import_only",
                    "retailer": "DEP UK",
                    "delivery_days": 14,
                }
            ),
            # --- Kawasaki triples & parallel twins ---
            {
                "category": "exhaust",
                "brand": "Higgspeed",
                "model_name": "Higgspeed Triple Chambers H2 Mach IV",
                "part_number": "HIG-KAW-H2-750",
                "specs": {
                    "type": "expansion_chamber",
                    "material": "mild_steel",
                    "config": "triple_pipe",
                    "stroke_type": 2,
                    "weight_kg": 12.0,
                },
                "param_deltas": {
                    "engine.peak_power_hp": 15,
                    "engine.peak_torque_nm": 8,
                    "chassis.dry_mass_kg": -6.0,
                },
                "param_overrides": {
                    "engine.expansion_chamber": True,
                    "engine.tuned_rpm": 8200,
                },
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "manufacturers": ["Kawasaki"],
                        "engine_configs": ["I3"],
                        "displacement_min_cc": 740,
                        "displacement_max_cc": 760,
                        "stroke_type": 2,
                    },
                    "description": "Higgspeed 3-pipe set for Kawasaki H2 Mach IV 750 triple 2T; widow-maker tamer",
                },
                "price_inr": 68000,
                "availability": "import_only",
                "retailer": "Higgspeed Cycles",
                "delivery_days": 35,
            },
            # TYG-KAW-KR1S: the maker named here sells no such chamber. The row is
            # the chamber its maker sells for the bike (mod audit section 34,
            # seed_catalogs/chamber_makers.py); the figures below are the ones
            # it was written with.
            seed_entry(
                {
                    "category": "exhaust",
                    "brand": "Tyga Performance",
                    "model_name": "Tyga Expansion Chambers KR-1S",
                    "part_number": "TYG-KAW-KR1S",
                    "specs": {
                        "type": "expansion_chamber",
                        "material": "mild_steel",
                        "config": "twin_pipe",
                        "stroke_type": 2,
                        "weight_kg": 5.0,
                    },
                    "param_deltas": {
                        "engine.peak_power_hp": 7,
                        "engine.peak_torque_nm": 4,
                        "chassis.dry_mass_kg": -2.5,
                    },
                    "param_overrides": {
                        "engine.expansion_chamber": True,
                        "engine.tuned_rpm": 11000,
                    },
                    "fitment_rules": {
                        "tier": "family",
                        "match": {
                            "manufacturers": ["Kawasaki"],
                            "engine_configs": ["I2"],
                            "displacement_min_cc": 245,
                            "displacement_max_cc": 260,
                            "stroke_type": 2,
                        },
                        "description": "Tyga pipes for KR-1S 250 parallel twin 2T",
                    },
                    "price_inr": 52000,
                    "availability": "import_only",
                    "retailer": "Tyga Thailand",
                    "delivery_days": 21,
                }
            ),
            # --- Suzuki RG500 / GT750 ---
            # MC-SUZ-RG500: the maker named here sells no such chamber. The row is
            # the chamber its maker sells for the bike (mod audit section 34,
            # seed_catalogs/chamber_makers.py); the figures below are the ones
            # it was written with.
            seed_entry(
                {
                    "category": "exhaust",
                    "brand": "Moto Carrera",
                    "model_name": "Moto Carrera Quad Pipes RG500 Gamma",
                    "part_number": "MC-SUZ-RG500",
                    "specs": {
                        "type": "expansion_chamber",
                        "material": "mild_steel",
                        "config": "quad_pipe_square_four",
                        "stroke_type": 2,
                        "weight_kg": 11.5,
                    },
                    "param_deltas": {
                        "engine.peak_power_hp": 20,
                        "engine.peak_torque_nm": 10,
                        "chassis.dry_mass_kg": -5.5,
                    },
                    "param_overrides": {
                        "engine.expansion_chamber": True,
                        "engine.tuned_rpm": 10200,
                    },
                    "fitment_rules": {
                        "tier": "family",
                        "match": {
                            "manufacturers": ["Suzuki"],
                            "engine_configs": ["I4", "V4"],
                            "displacement_min_cc": 495,
                            "displacement_max_cc": 510,
                            "stroke_type": 2,
                        },
                        "description": "Moto Carrera quad pipes for RG500 Gamma square-four 2T; GP-derived",
                    },
                    "price_inr": 72000,
                    "availability": "import_only",
                    "retailer": "Moto Carrera Italy",
                    "delivery_days": 28,
                }
            ),
            # --- Suzuki GT750 water-cooled triple ---
            # MAC-GT750-TRIPLE: the maker named here sells no such chamber. The row is
            # the chamber its maker sells for the bike (mod audit section 34,
            # seed_catalogs/chamber_makers.py); the figures below are the ones
            # it was written with.
            seed_entry(
                {
                    "category": "exhaust",
                    "brand": "MAC Exhaust",
                    "model_name": "MAC 3-into-3 Expansion Chambers GT750",
                    "part_number": "MAC-GT750-TRIPLE",
                    "specs": {
                        "type": "expansion_chamber",
                        "material": "mild_steel",
                        "config": "triple_pipe",
                        "stroke_type": 2,
                        "weight_kg": 10.5,
                    },
                    "param_deltas": {
                        "engine.peak_power_hp": 10,
                        "engine.peak_torque_nm": 6,
                        "chassis.dry_mass_kg": -5.0,
                    },
                    "param_overrides": {
                        "engine.expansion_chamber": True,
                        "engine.tuned_rpm": 7200,
                    },
                    "fitment_rules": {
                        "tier": "family",
                        "match": {
                            "manufacturers": ["Suzuki"],
                            "engine_configs": ["I3"],
                            "displacement_min_cc": 725,
                            "displacement_max_cc": 760,
                            "stroke_type": 2,
                        },
                        "description": "MAC 3-pipe set for Suzuki GT750 water-cooled triple 2T; vintage-resto drag",
                    },
                    "price_inr": 62000,
                    "availability": "import_only",
                    "retailer": "MAC Exhaust USA",
                    "delivery_days": 30,
                }
            ),
            # --- Yamaha TZR250 3MA reverse-cylinder ---
            {
                "category": "exhaust",
                "brand": "Tyga Performance",
                "model_name": "Tyga Expansion Chambers TZR250 3MA",
                "part_number": "TYG-YAM-TZR250-3MA",
                "specs": {
                    "type": "expansion_chamber",
                    "material": "mild_steel",
                    "config": "twin_pipe_reverse",
                    "stroke_type": 2,
                    "weight_kg": 5.0,
                },
                "param_deltas": {
                    "engine.peak_power_hp": 8,
                    "engine.peak_torque_nm": 4,
                    "chassis.dry_mass_kg": -2.5,
                },
                "param_overrides": {
                    "engine.expansion_chamber": True,
                    "engine.tuned_rpm": 11000,
                },
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "manufacturers": ["Yamaha"],
                        "engine_configs": ["I2"],
                        "displacement_min_cc": 245,
                        "displacement_max_cc": 260,
                        "stroke_type": 2,
                    },
                    "description": "Tyga pipes for Yamaha TZR250 3MA reverse-cylinder 2T parallel twin",
                },
                "price_inr": 54000,
                "availability": "import_only",
                "retailer": "Tyga Thailand",
                "delivery_days": 21,
            },
            # JM-YEZDI-250 removed 2026-12-15 (mod audit section 34):
            # JollyMoto (JL Exhausts) sells no Jawa or Yezdi exhaust, and no chamber
            # for the Yezdi 250 Classic was found from any maker
            # Listed in seed_catalogs/phantom_parts.py.
            # --- Motocross / enduro: KTM 300 EXC, 250 SX, CR500R ---
            {
                "category": "exhaust",
                "brand": "FMF Racing",
                "model_name": "FMF Gnarly Pipe KTM 300 EXC / 250 SX",
                "part_number": "FMF-GNARLY-KTM-300",
                "specs": {
                    "type": "expansion_chamber",
                    "material": "mild_steel",
                    "config": "single_pipe_low_mid",
                    "stroke_type": 2,
                    "weight_kg": 2.8,
                },
                "param_deltas": {
                    "engine.peak_power_hp": 3,
                    "engine.peak_torque_nm": 2,
                    "chassis.dry_mass_kg": -0.8,
                },
                "param_overrides": {
                    "engine.expansion_chamber": True,
                    "engine.tuned_rpm": 7800,
                },
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "manufacturers": ["KTM"],
                        "engine_configs": ["I1"],
                        "displacement_min_cc": 245,
                        "displacement_max_cc": 310,
                        "stroke_type": 2,
                    },
                    "description": "FMF Gnarly for KTM 300 EXC / 250 SX; broad enduro powerband, low-mid bias",
                },
                "price_inr": 36000,
                "availability": "in_stock",
                "retailer": "FMF India",
                "delivery_days": 7,
            },
            {
                "category": "exhaust",
                "brand": "FMF Racing",
                "model_name": "FMF Fatty Pipe Honda CR500R",
                "part_number": "FMF-FATTY-CR500",
                "specs": {
                    "type": "expansion_chamber",
                    "material": "mild_steel",
                    "config": "single_pipe",
                    "stroke_type": 2,
                    "weight_kg": 3.5,
                },
                "param_deltas": {
                    "engine.peak_power_hp": 5,
                    "engine.peak_torque_nm": 3,
                    "chassis.dry_mass_kg": -0.8,
                },
                "param_overrides": {
                    "engine.expansion_chamber": True,
                    "engine.tuned_rpm": 7200,
                },
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "manufacturers": ["Honda"],
                        "engine_configs": ["I1"],
                        "displacement_min_cc": 480,
                        "displacement_max_cc": 510,
                        "stroke_type": 2,
                    },
                    "description": "FMF Fatty for CR500R MX 2T; wakes the beast — 7.2k peak",
                },
                "price_inr": 38000,
                "availability": "order",
                "retailer": "FMF Racing USA",
                "delivery_days": 14,
            },
            # TYGA-NS400R-EX removed 2026-12-15 (mod audit section 37):
            # Tyga sells only silencers for the NS400R (EXPS-0169), and no chamber for
            # the bike was found from any maker
            # Listed in seed_catalogs/phantom_parts.py.
        ]
    )

    # ══════════════════════════════════════════════════════════════
    # REED VALVES (6 parts)
    # VForce / Boyesen reed cages improve mid-range fill on case-reed 2T
    # engines. Multiplier applied to peak_power_hp (+2–4%).
    # ══════════════════════════════════════════════════════════════

    parts.extend(
        [
            {
                "category": "air_filter",  # mapped to air/intake category
                "brand": "Moto Tassinari",
                "model_name": "VForce 4 Reed Cage KTM 250/300",
                "part_number": "MT-VF4-KTM-300",
                "specs": {
                    "type": "reed_valve",
                    "material": "carbon_fibre_petals",
                    "cage": "vforce_4_multi_stage",
                    "stroke_type": 2,
                },
                "param_multipliers": {
                    "engine.peak_power_hp": 1.035,
                    "engine.peak_torque_nm": 1.030,
                },
                "param_overrides": {"engine.reed_valve": True},
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "manufacturers": ["KTM"],
                        "engine_configs": ["I1"],
                        "displacement_min_cc": 245,
                        "displacement_max_cc": 310,
                        "stroke_type": 2,
                    },
                    "description": "VForce 4 multi-stage reeds for KTM 250/300 2T; +3.5% power, wider powerband",
                },
                "price_inr": 17500,
                "availability": "in_stock",
                "retailer": "Moto Tassinari USA",
                "delivery_days": 10,
            },
            {
                "category": "air_filter",
                "brand": "Boyesen",
                "model_name": "Boyesen RAD Valve Honda CR500R",
                "part_number": "BOY-RAD-CR500",
                "specs": {
                    "type": "reed_valve",
                    "material": "fibreglass_petals",
                    "cage": "boyesen_rad_dual_stage",
                    "stroke_type": 2,
                },
                "param_multipliers": {
                    "engine.peak_power_hp": 1.030,
                    "engine.peak_torque_nm": 1.025,
                },
                "param_overrides": {"engine.reed_valve": True},
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "manufacturers": ["Honda"],
                        "engine_configs": ["I1"],
                        "displacement_min_cc": 480,
                        "displacement_max_cc": 510,
                        "stroke_type": 2,
                    },
                    "description": "Boyesen RAD dual-stage reeds for CR500R; smoother throttle response + power",
                },
                "price_inr": 13500,
                "availability": "order",
                "retailer": "Boyesen USA",
                "delivery_days": 12,
            },
            # MT-VF3-GP250: removed in mod audit section 33, restored in section 52
            # (unverified: Moto Tassinari's model lists could
            # not be read). seed_catalogs/unverified_parts.py marks it.
            {
                "category": "air_filter",
                "brand": "Moto Tassinari",
                "model_name": "VForce 3 Reed Cage RGV250 / NSR250",
                "part_number": "MT-VF3-GP250",
                "specs": {
                    "type": "reed_valve",
                    "material": "carbon_fibre_petals",
                    "cage": "vforce_3",
                    "stroke_type": 2,
                },
                "param_multipliers": {"engine.peak_power_hp": 1.030},
                "param_overrides": {"engine.reed_valve": True},
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "manufacturers": ["Suzuki", "Honda"],
                        "engine_configs": ["I2", "V2"],
                        "displacement_min_cc": 245,
                        "displacement_max_cc": 260,
                        "stroke_type": 2,
                    },
                    "description": "VForce 3 for RGV250 / NSR250 V-twin 2T; throttle response + top-end",
                },
                "price_inr": 19500,
                "availability": "import_only",
                "retailer": "Moto Tassinari USA",
                "delivery_days": 15,
            },
            # BOY-SS-RD-400: its maker sells this kind of part for the bike under
            # another name. The row is the product the maker sells (mod audit
            # section 35, seed_catalogs/two_stroke_renames.py); the factors
            # below are the ones it was written with.
            renamed_entry(
                {
                    "category": "air_filter",
                    "brand": "Boyesen",
                    "model_name": "Boyesen Super Stock Reeds RD350 / RD400",
                    "part_number": "BOY-SS-RD-400",
                    "specs": {
                        "type": "reed_valve",
                        "material": "fibreglass",
                        "cage": "boyesen_super_stock",
                        "stroke_type": 2,
                    },
                    "param_multipliers": {"engine.peak_power_hp": 1.025},
                    "param_overrides": {"engine.reed_valve": True},
                    "fitment_rules": {
                        "tier": "family",
                        "match": {
                            "manufacturers": ["Yamaha"],
                            "engine_configs": ["I2"],
                            "displacement_min_cc": 330,
                            "displacement_max_cc": 410,
                            "stroke_type": 2,
                        },
                        "description": "Boyesen replacement reeds for RD350/RD400 twins",
                    },
                    "price_inr": 9500,
                    "availability": "import_only",
                    "retailer": "Boyesen USA",
                    "delivery_days": 14,
                }
            ),
            {
                "category": "air_filter",
                "brand": "VForce",
                "model_name": "VForce 3 Reed Cage Aprilia RS125",
                "part_number": "VF3-RS125",
                "specs": {
                    "type": "reed_valve",
                    "material": "carbon_fibre_petals",
                    "cage": "vforce_3",
                    "stroke_type": 2,
                },
                "param_multipliers": {"engine.peak_power_hp": 1.030},
                "param_overrides": {"engine.reed_valve": True},
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "manufacturers": ["Aprilia"],
                        "engine_configs": ["I1"],
                        "displacement_min_cc": 120,
                        "displacement_max_cc": 135,
                        "stroke_type": 2,
                    },
                    "description": "VForce 3 for Aprilia RS125; crisp throttle, +3% power",
                },
                "price_inr": 15500,
                "availability": "import_only",
                "retailer": "VForce EU",
                "delivery_days": 14,
            },
            # BAR-REED-RX: removed in mod audit section 33, restored in section 52
            # (unverified: barikit.com refuses automated reads). seed_catalogs/unverified_parts.py marks it.
            {
                "category": "air_filter",
                "brand": "Barikit",
                "model_name": "Barikit Reed Kit RX100 / RX135",
                "part_number": "BAR-REED-RX",
                "specs": {
                    "type": "reed_valve",
                    "material": "stainless_petals",
                    "stroke_type": 2,
                },
                "param_multipliers": {"engine.peak_power_hp": 1.020},
                "param_overrides": {"engine.reed_valve": True},
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "manufacturers": ["Yamaha"],
                        "engine_configs": ["I1"],
                        "displacement_min_cc": 95,
                        "displacement_max_cc": 140,
                        "stroke_type": 2,
                    },
                    "description": "Barikit reed upgrade for RX100/RX135 — drag-scene mod",
                },
                "price_inr": 3500,
                "availability": "in_stock",
                "retailer": "Moto Madras Parts",
                "delivery_days": 4,
            },
        ]
    )

    # ══════════════════════════════════════════════════════════════
    # POWERVALVE / RAVE / YPVS CONTROLLER UPGRADES (5 parts)
    # Zeeltronic / Nova Racing controllers override stock powervalve
    # opening curves — widens the powerband meaningfully (simulated as
    # small peak_power bump + powervalve override True).
    # ══════════════════════════════════════════════════════════════

    parts.extend(
        [
            # ZT-PPV-YPVS: its maker sells this kind of part for the bike under
            # another name. The row is the product the maker sells (mod audit
            # section 35, seed_catalogs/two_stroke_renames.py); the factors
            # below are the ones it was written with.
            renamed_entry(
                {
                    "category": "ecu",
                    "brand": "Zeeltronic",
                    "model_name": "Zeeltronic PPV-YZR YPVS Controller RD500LC / TZR250",
                    "part_number": "ZT-PPV-YPVS",
                    "specs": {
                        "type": "programmable_powervalve_controller",
                        "valve_system": "YPVS",
                        "compatible": ["RD500LC", "RZV500R", "TZR250"],
                        "stroke_type": 2,
                    },
                    "param_multipliers": {
                        "engine.peak_power_hp": 1.025,
                        "engine.peak_torque_nm": 1.030,
                    },
                    "param_overrides": {"engine.powervalve": True},
                    "fitment_rules": {
                        "tier": "family",
                        "match": {
                            "year_min": 1983,
                            "manufacturers": ["Yamaha"],
                            "engine_configs": ["I2", "V4"],
                            "displacement_min_cc": 245,
                            "displacement_max_cc": 510,
                            "stroke_type": 2,
                        },
                        "description": "Zeeltronic YPVS controller for Yamaha 2T with powervalve; wider mid-range",
                    },
                    "price_inr": 28000,
                    "availability": "order",
                    "retailer": "Zeeltronic Slovenia",
                    "delivery_days": 14,
                }
            ),
            # ZT-PPV-RAVE: its maker sells this kind of part for the bike under
            # another name. The row is the product the maker sells (mod audit
            # section 35, seed_catalogs/two_stroke_renames.py); the factors
            # below are the ones it was written with.
            renamed_entry(
                {
                    "category": "ecu",
                    "brand": "Zeeltronic",
                    "model_name": "Zeeltronic RAVE Controller Aprilia RS125 / RS250",
                    "part_number": "ZT-PPV-RAVE",
                    "specs": {
                        "type": "programmable_powervalve_controller",
                        "valve_system": "RAVE",
                        "compatible": ["RS125", "RS250"],
                        "stroke_type": 2,
                    },
                    "param_multipliers": {
                        "engine.peak_power_hp": 1.030,
                        "engine.peak_torque_nm": 1.025,
                    },
                    "param_overrides": {"engine.powervalve": True},
                    "fitment_rules": {
                        "tier": "family",
                        "match": {
                            "manufacturers": ["Aprilia"],
                            "engine_configs": ["I1", "V2"],
                            "displacement_min_cc": 120,
                            "displacement_max_cc": 260,
                            "stroke_type": 2,
                        },
                        "description": "Zeeltronic RAVE controller for Aprilia RS125/RS250; programmable opening curve",
                    },
                    "price_inr": 24000,
                    "availability": "order",
                    "retailer": "Zeeltronic Slovenia",
                    "delivery_days": 14,
                }
            ),
            # ZT-PPV-RCV-MC21: removed in mod audit section 33, restored in
            # section 52 as the unit Zeeltronic sells for the NSR250 (PDCI-NS1V,
            # wiring diagram for the MC21). No dealer prints its price: the price
            # is the regular price of Zeeltronic's two-channel V-twin sibling,
            # the PDCI-20V (EUR 466.65, Moto Racing Shop), marked estimated. The
            # factors are the ones the row was written with.
            {
                "category": "ecu",
                "brand": "Zeeltronic",
                "model_name": (
                    "PDCI-NS1V Programmable Ignition + Power Valve Controller Honda NSR250"
                ),
                "part_number": "ZT-PPV-RCV-MC21",
                "specs": {
                    "type": "programmable_powervalve_controller",
                    "valve_system": "HPP_RC_Valve",
                    "stroke_type": 2,
                    "controls": ["ignition", "power_valve"],
                    "product_code": "PDCI-NS1V",
                    "compatible": ["NSR250", "RS250"],
                    "price_estimated": True,
                    "price_basis": (
                        "no price printed for the PDCI-NS1V; EUR 466.65 is the regular "
                        "price of the PDCI-20V (RGV250 / RS250) at Moto Racing Shop"
                    ),
                    "replaced_from": {
                        "part_number": "ZT-PPV-RCV-MC21",
                        "brand": "Zeeltronic",
                        "model_name": "RC-Valve Controller NSR250R MC21",
                        "reason": (
                            "Zeeltronic sells no stand-alone RC-Valve controller; its "
                            "NSR250 unit is the PDCI-NS1V ignition with power-valve "
                            "control"
                        ),
                        "audit": "mod audit section 52",
                    },
                },
                "param_multipliers": {
                    "engine.peak_power_hp": 1.030,
                    "engine.peak_torque_nm": 1.030,
                },
                "param_overrides": {"engine.powervalve": True},
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "manufacturers": ["Honda"],
                        "engine_configs": ["I2", "V2"],
                        "displacement_min_cc": 245,
                        "displacement_max_cc": 260,
                        "stroke_type": 2,
                        "models": ["NSR250R SP (1990-1993)"],
                    },
                    "description": (
                        "Zeeltronic PDCI-NS1V programmable ignition with power-valve "
                        "control for the Honda NSR250 (MC21) two-stroke"
                    ),
                },
                "price_inr": 71108.08,
                "mrp_inr": 71108.08,
                "availability": "import_only",
                "retailer": "Zeeltronic",
                "retailer_url": "https://www.zeeltronic.com/page/PDCI-NS1V.php",
                "delivery_days": 14,
            },
            # NOVA-SAPC-RGV-VJ22 removed 2026-12-15 (mod audit section 33):
            # Nova Racing makes gearboxes, no SAPC; the VJ22 controller found is
            # Zeeltronic's PDCI-20V
            # Listed in seed_catalogs/phantom_parts.py.
            # ZT-PPV-KIPS: its maker sells this kind of part for the bike under
            # another name. The row is the product the maker sells (mod audit
            # section 35, seed_catalogs/two_stroke_renames.py); the factors
            # below are the ones it was written with.
            renamed_entry(
                {
                    "category": "ecu",
                    "brand": "Zeeltronic",
                    "model_name": "Zeeltronic KIPS Controller KR-1S",
                    "part_number": "ZT-PPV-KIPS",
                    "specs": {
                        "type": "programmable_powervalve_controller",
                        "valve_system": "KIPS",
                        "stroke_type": 2,
                    },
                    "param_multipliers": {"engine.peak_power_hp": 1.025},
                    "param_overrides": {"engine.powervalve": True},
                    "fitment_rules": {
                        "tier": "family",
                        "match": {
                            "manufacturers": ["Kawasaki"],
                            "engine_configs": ["I2"],
                            "displacement_min_cc": 245,
                            "displacement_max_cc": 260,
                            "stroke_type": 2,
                        },
                        "description": "Zeeltronic KIPS controller for Kawasaki KR-1S 250",
                    },
                    "price_inr": 24000,
                    "availability": "order",
                    "retailer": "Zeeltronic Slovenia",
                    "delivery_days": 14,
                }
            ),
        ]
    )

    # ══════════════════════════════════════════════════════════════
    # JET KITS / CARB REJET (5 parts)
    # Dynojet 2T Stage 1/2/3 — main + pilot jets, needle, slide.
    # ══════════════════════════════════════════════════════════════

    parts.extend(
        [
            # DJ-2T-RD-400 removed 2026-12-15 (mod audit section 33):
            # Dynojet lists no RD350 / RD400 kit (its two-stroke Yamaha kit is for the
            # RZ350)
            # Listed in seed_catalogs/phantom_parts.py.
            # DJ-2T-RGV-250 removed 2026-12-15 (mod audit section 33):
            # Dynojet lists no RGV250 kit
            # Listed in seed_catalogs/phantom_parts.py.
            {
                "category": "fuel_system",
                "brand": "JD Jetting",
                "model_name": "JD Jetting Kit KTM 250 SX / 300 EXC",
                "part_number": "JDJ-KTM-300",
                "specs": {
                    "type": "jet_kit",
                    "stage": 2,
                    "carb": "Keihin_PWK_38mm",
                    "stroke_type": 2,
                },
                "param_multipliers": {"engine.peak_power_hp": 1.020},
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "manufacturers": ["KTM"],
                        "engine_configs": ["I1"],
                        "displacement_min_cc": 245,
                        "displacement_max_cc": 310,
                        "stroke_type": 2,
                    },
                    "description": "JD Jetting for KTM 2T — adjustable needle for altitude compensation",
                },
                "price_inr": 5500,
                "availability": "order",
                "retailer": "JD Jetting USA",
                "delivery_days": 10,
            },
            # DJ-2T-RS125 removed 2026-12-15 (mod audit section 33):
            # Dynojet lists no RS125 kit
            # Listed in seed_catalogs/phantom_parts.py.
            # RDS-JET-RX: removed in mod audit section 33, restored in section 52
            # (unverified: an Indian seller whose channels could
            # not be read). seed_catalogs/unverified_parts.py marks it.
            {
                "category": "fuel_system",
                "brand": "RD Stuff",
                "model_name": "RD Stuff Performance Jet Kit RX100 / RX135",
                "part_number": "RDS-JET-RX",
                "specs": {
                    "type": "jet_kit",
                    "stage": 1,
                    "carb": "Mikuni_VM_20mm",
                    "stroke_type": 2,
                },
                "param_multipliers": {"engine.peak_power_hp": 1.018},
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "manufacturers": ["Yamaha"],
                        "engine_configs": ["I1"],
                        "displacement_min_cc": 95,
                        "displacement_max_cc": 140,
                        "stroke_type": 2,
                    },
                    "description": "RD Stuff jet kit for RX100/RX135 — Indian drag-scene standard",
                },
                "price_inr": 2800,
                "availability": "in_stock",
                "retailer": "RD Stuff India",
                "delivery_days": 3,
            },
        ]
    )

    # ══════════════════════════════════════════════════════════════
    # HEAD MODS / COMPRESSION BUMPS (4 parts)
    # Machined squish-band, domed inserts — raises compression
    # (1.0 pt typical). Uses param_deltas on compression_ratio.
    # ══════════════════════════════════════════════════════════════

    parts.extend(
        [
            # MILL-KTM-300-HEAD removed 2026-12-15 (mod audit section 33):
            # Millennium Technologies plates cylinders and makes no 'Mill-Tek' head
            # Listed in seed_catalogs/phantom_parts.py.
            # WIS-HEAD-RD-350 removed 2026-12-15 (mod audit section 33):
            # Wiseco sells RD350 pistons and gaskets, no head insert
            # Listed in seed_catalogs/phantom_parts.py.
            # ATH-CR500-HEAD removed 2026-12-15 (mod audit section 33):
            # Athena sells CR500R gaskets, no big-bore head
            # Listed in seed_catalogs/phantom_parts.py.
            # TM-RGV250-HEAD removed 2026-12-15 (mod audit section 33):
            # TM Racing makes its own bikes' parts, nothing for the RGV250
            # Listed in seed_catalogs/phantom_parts.py.
        ]
    )

    # ══════════════════════════════════════════════════════════════
    # 2T IGNITION UPGRADES (4 parts)
    # CDI / programmable ignition — timing curves that sharpen torque.
    # ══════════════════════════════════════════════════════════════

    parts.extend(
        [
            # VAPE-RD-CDI: its maker sells this kind of part for the bike under
            # another name. The row is the product the maker sells (mod audit
            # section 35, seed_catalogs/two_stroke_renames.py); the factors
            # below are the ones it was written with.
            renamed_entry(
                {
                    "category": "ecu",
                    "brand": "Vape",
                    "model_name": "Vape Digital CDI Ignition RD350 / RD400",
                    "part_number": "VAPE-RD-CDI",
                    "specs": {
                        "type": "cdi_ignition",
                        "programmable": True,
                        "stroke_type": 2,
                    },
                    "param_multipliers": {
                        "engine.peak_power_hp": 1.020,
                        "engine.peak_torque_nm": 1.015,
                    },
                    "fitment_rules": {
                        "tier": "family",
                        "match": {
                            "manufacturers": ["Yamaha"],
                            "engine_configs": ["I2"],
                            "displacement_min_cc": 330,
                            "displacement_max_cc": 410,
                            "stroke_type": 2,
                        },
                        "description": "Vape CDI for RD350/RD400 — replaces aging points + coils",
                    },
                    "price_inr": 28000,
                    "availability": "import_only",
                    "retailer": "Vape Germany",
                    "delivery_days": 18,
                }
            ),
            # HPI-STATOR-RS-GP: removed in mod audit section 33, restored in
            # section 52 as the kit HPI (Horse Power Ignition, Belgium) sells for
            # the RS 125: 068K057, inner rotor, stator and analogue CDI, EUR 188
            # (webshop.hpi.be). HPI lists no ignition for the RS 250, so the row
            # fits the RS 125 only. The factor is the one it was written with.
            {
                "category": "ecu",
                "brand": "HPI",
                "model_name": "068K057 Inner-Rotor Ignition Kit (rotor, stator, CDI) Aprilia RS 125",
                "part_number": "HPI-STATOR-RS-GP",
                "specs": {
                    "type": "race_stator_cdi_combo",
                    "stroke_type": 2,
                    "product_code": "068K057",
                    "includes": ["inner rotor", "stator", "analogue CDI"],
                    "compatible": ["RS125"],
                    "price_printed": "EUR 188.00 (as listed)",
                    "replaced_from": {
                        "part_number": "HPI-STATOR-RS-GP",
                        "brand": "HPI Racing",
                        "model_name": "Stator + CDI RS125 / RS250",
                        "reason": (
                            "HPI's RS 125 kit is the 068K057 inner-rotor ignition with "
                            "an analogue (not programmable) CDI; it lists no ignition "
                            "for the RS 250"
                        ),
                        "audit": "mod audit section 52",
                    },
                },
                "param_multipliers": {"engine.peak_power_hp": 1.025},
                "fitment_rules": {
                    "tier": "family",
                    "match": {
                        "manufacturers": ["Aprilia"],
                        "engine_configs": ["I1", "V2"],
                        "displacement_min_cc": 120,
                        "displacement_max_cc": 260,
                        "stroke_type": 2,
                        "models": ["RS125 (1995-2012)"],
                    },
                    "description": (
                        "HPI 068K057 inner-rotor ignition kit (rotor, stator, analogue "
                        "CDI) for the Aprilia RS 125 two-stroke"
                    ),
                },
                "price_inr": 28841.49,
                "mrp_inr": 28841.49,
                "availability": "import_only",
                "retailer": "HPI (Horse Power Ignition)",
                "retailer_url": (
                    "https://webshop.hpi.be/product-categorie/brand/aprilia/roadbike/"
                    "rs125-1996-2005/"
                ),
                "delivery_days": 21,
            },
            # REX-CR500-IGN removed 2026-12-15 (mod audit section 33):
            # Rex's Speedshop lists no CR500R ignition (the CR500 ignition found is
            # HPI's)
            # Listed in seed_catalogs/phantom_parts.py.
            # VAPE-RX-CDI removed 2026-12-15 (mod audit section 33):
            # Vape lists RD, R5, DS7 and DT ignitions, none for the RX100 / RX135
            # Listed in seed_catalogs/phantom_parts.py.
        ]
    )

    # ══════════════════════════════════════════════════════════════
    # 2T CARBURETOR UPGRADES (4 parts)
    # Keihin PWK / Mikuni TMX flat-slide carbs — flow improvement.
    # ══════════════════════════════════════════════════════════════

    parts.extend(
        [
            # KEI-PWK-38-KTM removed 2026-12-15 (mod audit section 36):
            # the KTM 300 EXC TPI and 250 SX it fit are injected or carry a Mikuni
            # TMX 38; Keihin's PWK 38 is listed for the 1996-99 KTMs and ATVs
            # Listed in seed_catalogs/phantom_parts.py.
            # MIK-TMX-38-CR500: a universal carb that riders adapt to the bike; the row
            # names it as the universal part (mod audit section 36,
            # seed_catalogs/two_stroke_renames.py); the factors below are the
            # ones it was written with.
            renamed_entry(
                {
                    "category": "fuel_system",
                    "brand": "Mikuni",
                    "model_name": "Mikuni TMX 38 Flat-Slide Carb CR500R",
                    "part_number": "MIK-TMX-38-CR500",
                    "specs": {
                        "type": "carburetor",
                        "diameter_mm": 38,
                        "slide_type": "flat",
                        "stroke_type": 2,
                    },
                    "param_multipliers": {
                        "engine.peak_power_hp": 1.035,
                        "engine.peak_torque_nm": 1.030,
                    },
                    "fitment_rules": {
                        "tier": "family",
                        "match": {
                            "manufacturers": ["Honda"],
                            "engine_configs": ["I1"],
                            "displacement_min_cc": 480,
                            "displacement_max_cc": 510,
                            "stroke_type": 2,
                        },
                        "description": "Mikuni TMX 38 flat-slide for CR500R — big-bore 2T race-ready",
                    },
                    "price_inr": 22000,
                    "availability": "import_only",
                    "retailer": "Mikuni Japan",
                    "delivery_days": 18,
                }
            ),
            # KEI-PWK-28-RS125: a universal carb that riders adapt to the bike; the row
            # names it as the universal part (mod audit section 36,
            # seed_catalogs/two_stroke_renames.py); the factors below are the
            # ones it was written with.
            renamed_entry(
                {
                    "category": "fuel_system",
                    "brand": "Keihin",
                    "model_name": "Keihin PWK 28 Carb Kit RS125",
                    "part_number": "KEI-PWK-28-RS125",
                    "specs": {
                        "type": "carburetor",
                        "diameter_mm": 28,
                        "slide_type": "flat",
                        "stroke_type": 2,
                    },
                    "param_multipliers": {"engine.peak_power_hp": 1.025},
                    "fitment_rules": {
                        "tier": "family",
                        "match": {
                            "manufacturers": ["Aprilia"],
                            "engine_configs": ["I1"],
                            "displacement_min_cc": 120,
                            "displacement_max_cc": 135,
                            "stroke_type": 2,
                        },
                        "description": "Keihin PWK 28 for Aprilia RS125 — superior to stock Dellorto at high RPM",
                    },
                    "price_inr": 15500,
                    "availability": "import_only",
                    "retailer": "Keihin USA",
                    "delivery_days": 14,
                }
            ),
            # MIK-VM-34-RD500 removed 2026-12-15 (mod audit section 36):
            # Mikuni's VM34 is a single universal carb; no set exists for the
            # RD500 / RZV500R V4 (four 26 mm Mikunis stock)
            # Listed in seed_catalogs/phantom_parts.py.
        ]
    )

    # ══════════════════════════════════════════════════════════════
    # CREATE PARTS IN DATABASE
    # ══════════════════════════════════════════════════════════════

    return _create_parts_batch(db, parts, label="Two-Stroke Parts")
