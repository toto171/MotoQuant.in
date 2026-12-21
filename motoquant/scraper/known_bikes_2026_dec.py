"""
December 2026 catalog expansion: current-year models (2025-2026).

Nine bikes that went on sale in 2025-2026 and were missing from the
catalog: Suzuki GSX-8T and GSX-R1000R (2026 return), Triumph Trident 800,
the fourth-generation Yamaha MT-07, the 2025 Kawasaki Z900, the BMW R 1300 R
roadster, the 2025 Aprilia Tuono V4 Factory, and two India-market bikes
(KTM 160 Duke, Royal Enfield Scram 440).

Researched but held back: the Triumph Thruxton 400 and TVS Apache RTX 300.
Their engine and mass data are sourced (Autocar India, Sep / Dec 2025:
Thruxton 400 398 cc, 42 hp @ 9,000 rpm, 37.5 Nm @ 7,500 rpm, kerb 183 kg;
RTX 300 299.1 cc, 36 PS @ 9,000 rpm, 28.5 Nm @ 7,000 rpm, kerb 180 kg), but
no primary reduction or gearbox is published for either, and the Tier-2
fallback trips scripts/check_gearing_plausibility.py. They go in when their
gearing is found, rather than growing the implausible-gearing list.

Data rules (same as the other expansion modules):

* Every engine and mass figure is the manufacturer's published value as
  read from the source named in the entry's comment block. Masses are
  entered as ``wet_mass_kg`` (kerb / curb / wet, full tank) because that is
  what manufacturers publish today; the importer derives dry mass as kerb
  less its fluid payload, so the sim carries kerb + rider.
* Gearing is the field most often unpublished. Where the manufacturer (or a
  press spec sheet) gives the cassette it is used; where the bike shares an
  engine and gearbox with a catalog bike, that sibling's cassette is used
  and named; otherwise the importer's Tier-2 category cassette is written out
  explicitly (``test_all_known_bikes_have_gear_ratios`` contract) and marked
  as such, to be replaced when a service manual circulates.
* ``cd`` / ``frontal_area_m2`` are estimates against the closest catalog
  sibling, named inline.

No benchmark rows are added: none of these model-years has a published,
instrumented standing quarter-mile yet. Autocar India's instrumented 0-100
km/h runs for the 160 Duke and Scram 440 are recorded in the comments for the next contributor; a 0-100 time is not an ET and is
not converted into one.

Wired into ``ALL_KNOWN_BIKES`` at the bottom of ``known_bikes.py``.
"""

from __future__ import annotations

from .bikez import spec_from_dict

# ── Suzuki GSX-8T (2025-2026) ───────────────────────────────────────────────
# Retro roadster on the GSX-8S / GSX-8R 776 cc 270° parallel twin.
# Sources:
#   - globalsuzuki.com 2026 GSX-8T specifications (EU spec): 776 cm3,
#     84.0 x 70.0 mm, 12.8:1, 6-speed, "Curb mass 201 kg", wheelbase
#     1,465 mm, 16.5 L, 120/70ZR17 / 180/55ZR17
#   - motorcyclespecs.co.za "2026 Suzuki GSX-8T": 61 kW @ 8,500 rpm,
#     78 Nm @ 6,800 rpm, "Wet Weight 201 kg"
# Gearing: same engine and gearbox as the catalog's GSX-8S (2023-2026); its
# cassette and F14/R46 are carried over (GSX-8T final drive not published
# separately).
SUZUKI_GSX_8T_2025 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "GSX-8T (2025-2026)",
        "model_code": "GSX8T_2025",
        "year_from": 2025,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 776,
        "bore_mm": 84.0,
        "stroke_mm": 70.0,
        "compression_ratio": 12.8,
        "cylinders": 2,
        "rated_power": {
            "kw": 61.0,
            "reads": [
                "Le Repaire des Motards GSX-8T 2025: '82,9 ch (61 kW) à 8.500 tours/minute'",
                "Motorrad & Reisen GSX-8T 2025-2026: '83 PS ( 61 kW ) bei 8.500 U/min'",
            ],
        },
        "peak_power_hp": 81.8,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 78.0,
        "peak_torque_rpm": 6800,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.416, 1.764, 1.38, 1.125, 0.961, 0.851],  # GSX-8S
        "front_sprocket": 14,
        "rear_sprocket": 46,
        "chain_pitch": "520",
        "wet_mass_kg": 201.0,
        "wheelbase_mm": 1465.0,
        "seat_height_mm": 815.0,
        "fuel_capacity_l": 16.5,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.81,  # ESTIMATE: GSX-8S @ 0.81 (unfaired roadster)
        "frontal_area_m2": 0.51,
    },
    source_name="spec_sheet",
)

# ── Suzuki GSX-R1000R (2026 return) ─────────────────────────────────────────
# The L7 GSX-R1000R platform back for 2026 (Euro 5+): compression up from
# 13.2 to 13.8:1, revised internals, 195 PS @ 13,200 rpm.
# Sources:
#   - motorcyclespecs.co.za "2026 Suzuki GSX-R 1000/R": 998.6 cc, 76.0 x
#     55.1 mm, 13.8:1, 143.5 kW @ 13,200 rpm, 110 Nm @ 11,000 rpm, "Wet
#     Weight 203 kg", wheelbase 1420 mm, 16 L
#   - Cycle News "Suzuki brings the GSX-R1000R back for 2026" (Jul 2025):
#     192 hp @ 13,200 rpm claimed (US), wet 448 lb, 120/70 ZR17 / 190/55 ZR17
# Gearing: carried over from the 2017-2023 GSX-R1000 (catalog entry's
# cassette and F17/R43); Suzuki lists no change to the gearbox.
SUZUKI_GSX_R1000R_2026 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "GSX-R1000R (2026)",
        "model_code": "GSXR1000R_2026",
        "year_from": 2026,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 998.6,
        "bore_mm": 76.0,
        "stroke_mm": 55.1,
        "compression_ratio": 13.8,
        "cylinders": 4,
        "rated_power": {
            "kw": 143.5,
            "reads": [
                "motorcyclespecs GSX-R1000R 2026: '143.5 kW / 195 hp @ 13200 rpm'",
                "Visordown 2026 GSX-R1000R spec table: '143.5kW (192bhp) / 13,200rpm'",
            ],
        },
        "peak_power_hp": 192.4,  # 143.5 kW (195 PS)
        "peak_power_rpm": 13200,
        "peak_torque_nm": 110.0,
        "peak_torque_rpm": 11000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.588, 2.095, 1.733, 1.5, 1.37, 1.241],  # 2017 box
        "front_sprocket": 17,
        "rear_sprocket": 43,
        "chain_pitch": "525",  # DID525HV3 per motorcyclespecs
        "wet_mass_kg": 203.0,
        "wheelbase_mm": 1420.0,
        "fuel_capacity_l": 16.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        "cd": 0.65,  # ESTIMATE: 2017 GSX-R1000 @ 0.65 (bodywork carried over)
        "frontal_area_m2": 0.46,
    },
    source_name="spec_sheet",
)

# ── Triumph Trident 800 (2026) ──────────────────────────────────────────────
# Roadster on the Tiger Sport 800's 798 cc T-plane triple.
# Sources:
#   - Cycle News "2026 Triumph Trident 800 First Look and Specifications"
#     (Oct 2025): 798 cc, 78.0 x 61.9 mm, 12.3:1, 113 hp @ 10,750 rpm,
#     62 lb-ft (84 Nm) @ 8,500 rpm, curb 436 lb (197.8 kg), 3.7 gal (14 L),
#     wheelbase 55.5 in (1410 mm), 120/70ZR-17 / 180/55ZR-17
#   - Visordown "New 113bhp Triumph Trident 800 confirmed for 2026"
# Gearing: same engine as the catalog's Tiger Sport 800 (2025-); its
# cassette and F16/R47 are used until Triumph publishes the Trident's own.
TRIUMPH_TRIDENT_800_2026 = spec_from_dict(
    {
        "manufacturer": "Triumph",
        "model_name": "Trident 800 (2026)",
        "model_code": "TRIDENT800_2026",
        "year_from": 2026,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 798,
        "bore_mm": 78.0,
        # 2026-12 engine-platform pass: stroke was 61.9, which is the torque in lb-ft (Cycle News'
        # 2026 spec table prints 78.0 x 61.9). Triumph prints 78 x 55.7 mm (triumphmotorcycles.com
        # Trident 800 page; Bennetts' 2026 review table 78 x 55.7). Read twice.
        "stroke_mm": 55.7,
        "compression_ratio": 12.3,
        "cylinders": 3,
        "rated_power": {
            "kw": 85.0,
            "reads": [
                "motorradonline Trident 800 2026 launch: '115 PS (85 kW) bei 10.750/min'",
                "Cycle News 2026 Trident 800 first look: 'claimed to produce 113 hp at 10,750 rpm' (= 84.3 kW, within 0.9 %)",
            ],
        },
        "peak_power_hp": 114.0,
        "peak_power_rpm": 10750,
        "peak_torque_nm": 84.0,
        "peak_torque_rpm": 8500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.692, 2.117, 1.7, 1.444, 1.286, 1.13],  # Tiger Sport 800
        "front_sprocket": 16,
        "rear_sprocket": 47,
        "chain_pitch": "525",
        "wet_mass_kg": 197.8,
        "wheelbase_mm": 1410.0,
        "seat_height_mm": 805.0,
        "fuel_capacity_l": 14.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.82,  # ESTIMATE: Trident 660 @ 0.82 (same roadster stance)
        "frontal_area_m2": 0.51,
    },
    source_name="spec_sheet",
)

# ── Yamaha MT-07 (2025-2026, fourth generation) ─────────────────────────────
# New frame, bodywork and electronics; the CP2 689 cc twin is carried over.
# Sources:
#   - moto-data.net "Yamaha MT-07 (2025)": 689 cc, 80 x 68.6 mm, 11.5:1,
#     54 kW (73.4 hp) @ 8,750 rpm, 68 Nm @ 6,500 rpm, "Wet Weight: 183 kg"
#     (Y-AMT 186 kg), 14 L, wheelbase 1395 mm, 120/70 ZR17 / 180/55 ZR17
#   - yamahamotorsports.com 2025 MT-07 specs: wet 403 lb (183 kg), footnote
#     "all standard equipment, all fluids and a full tank of fuel"
# Gearing: CP2 gearbox carried over; cassette and F16/R47 from the
# catalog's 2018-2024 MT-07.
YAMAHA_MT07_2025 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "MT-07 (2025-2026)",
        "model_code": "MT07_2025",
        "year_from": 2025,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 689,
        "bore_mm": 80.0,
        "stroke_mm": 68.6,
        "compression_ratio": 11.5,
        "cylinders": 2,
        "rated_power": {
            "kw": 54.0,
            "reads": [
                "moto-data.net Yamaha MT-07 (2025): '54 kW (73.4 hp) @ 8,750 rpm'",
                "Motorrad & Reisen MT-07 2025: '73,4 PS ( 54 kW ) bei 8.750 U/min'",
            ],
        },
        "peak_power_hp": 72.4,
        "peak_power_rpm": 8750,
        "peak_torque_nm": 68.0,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.846, 2.133, 1.7, 1.45, 1.286, 1.16],  # 2018 MT-07
        "front_sprocket": 16,
        "rear_sprocket": 47,
        "chain_pitch": "520",
        "wet_mass_kg": 183.0,
        "wheelbase_mm": 1395.0,
        "seat_height_mm": 805.0,
        "fuel_capacity_l": 14.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.78,  # ESTIMATE: 2018 MT-07 @ 0.78
        "frontal_area_m2": 0.52,
    },
    source_name="spec_sheet",
)

# ── Kawasaki Z900 (2025-2026) ───────────────────────────────────────────────
# Updated for 2025: Euro 5+ engine, new electronics (IMU), restyled.
# Sources:
#   - Kawasaki USA 2025 Z900 ABS spec sheet: 948 cc, 73.4 x 56.0 mm, 11.8:1,
#     123.0 hp @ 9,500 rpm (ISO 4106), 73.1 lb-ft (99.1 Nm) @ 7,700 rpm,
#     "Curb Weight 467.5 lb" (212.1 kg; full tank > 90 %), 4.5 gal (17 L),
#     wheelbase 57.1 in (1450 mm), 120/70-17 / 180/55-17
#   - Cycle News "2025 Kawasaki Z900 ABS and Z900 ABS SE First Look"
# Gearing: same engine and gearbox family as the catalog's 2020-2024 Z900;
# its cassette and F15/R41 are carried over.
KAWASAKI_Z900_2025 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Z900 (2025-2026)",
        "model_code": "Z900_2025",
        "year_from": 2025,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 948,
        "bore_mm": 73.4,
        "stroke_mm": 56.0,
        "compression_ratio": 11.8,
        "cylinders": 4,
        "peak_power_hp": 123.0,
        "peak_power_rpm": 9500,
        "peak_torque_nm": 99.1,
        "peak_torque_rpm": 7700,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.571, 1.947, 1.607, 1.393, 1.261, 1.148],  # 2020 Z900
        "front_sprocket": 15,
        "rear_sprocket": 41,
        "chain_pitch": "525",
        "wet_mass_kg": 212.1,
        "wheelbase_mm": 1450.0,
        "fuel_capacity_l": 17.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.78,  # ESTIMATE: 2020 Z900 @ 0.78
        "frontal_area_m2": 0.52,
    },
    source_name="spec_sheet",
)

# ── BMW R 1300 R (2025-2026) ────────────────────────────────────────────────
# Roadster on the R 1300 GS boxer.
# Sources:
#   - motorcyclespecs.co.za "2025 BMW R 1300R Roadster": 1300 cc, 106.5 x
#     73 mm, 13.3:1, 108 kW (145 hp) @ 7,750 rpm, 149 Nm @ 6,500 rpm;
#     gearbox 2.438 / 1.714 / 1.296 / 1.059 / 0.906 / 0.794, primary 1.479,
#     secondary 2.910, shaft; "Wet Weight 239 kg"; wheelbase 1511 mm; 17 L;
#     120/70 R17 / 190/55 R17
#   - BMW Group press release "BMW Motorrad presents the new BMW R 1300 R"
#     (10 Apr 2025): same engine, ratio 1st 2.438, 120/70 ZR 17 / 190/55 ZR 17
# Shaft drive: sprockets 0/0 per the catalog's BMW boxer convention (see
# the R 1300 GS entry).
BMW_R1300R_2025 = spec_from_dict(
    {
        "manufacturer": "BMW",
        "model_name": "R 1300 R (2025-2026)",
        "model_code": "R1300R_2025",
        "year_from": 2025,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 1300,
        "bore_mm": 106.5,
        "stroke_mm": 73.0,
        "compression_ratio": 13.3,
        "cylinders": 2,
        "rated_power": {
            "kw": 107.0,
            "reads": [
                "BMW Motorrad UK R 1300 R technical data: '107 kW at 7,750 rpm'",
                "motorcyclespecs R 1300 R press text: '107 kW (145 hp)' at 7 750 rpm",
            ],
        },
        # Rating: BMW Motorrad UK technical data "107 kW at 7,750 rpm", "149 Nm at
        # 6,500 rpm"; motorcyclespecs press text "107 kW (145 hp)" at 7 750 rpm
        # (its table prints 108 kW). 107 kW x 1.341 = 143.5 hp.
        "peak_power_hp": 143.5,
        "peak_power_rpm": 7750,
        "peak_torque_nm": 149.0,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.438, 1.714, 1.296, 1.059, 0.906, 0.794],
        "primary_ratio": 1.479,
        "front_sprocket": 0,  # shaft drive
        "rear_sprocket": 0,
        "final_drive": "shaft",
        "wet_mass_kg": 239.0,
        "wheelbase_mm": 1511.0,
        "fuel_capacity_l": 17.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        "cd": 0.80,  # ESTIMATE: unfaired roadster; R nineT class
        "frontal_area_m2": 0.58,  # boxer cylinders widen the frontal area
    },
    source_name="spec_sheet",
)

# ── Aprilia Tuono V4 Factory (2025-2026) ────────────────────────────────────
# 2025 update: new bodywork and electronics, 1099 cc V4 at 180 hp.
# Sources:
#   - motorcycle.com 2025 Aprilia Tuono V4 Factory 1100 specs: 1099 cc,
#     81 x 53.3 mm, 13.6:1, 180 hp @ 11,800 rpm, 121 Nm @ 9,600 rpm,
#     "Wet Weight 211 kg", 18 L, wheelbase 1450 mm, 120/70 ZR17 / 200/55 ZR17
#   - totalmotorcycle.com 2025 Tuono V4 Factory (US block 175 hp; body text
#     180 hp @ 11,800 rpm; curb 460 lb)
# Gearing: carried over from the catalog's 2021-2024 Tuono V4 1100.
APRILIA_TUONO_V4_FACTORY_2025 = spec_from_dict(
    {
        "manufacturer": "Aprilia",
        "model_name": "Tuono V4 Factory (2025-2026)",
        "model_code": "TUONOV4F_2025",
        "year_from": 2025,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 1099,
        "bore_mm": 81.0,
        "stroke_mm": 53.3,
        "compression_ratio": 13.6,
        "cylinders": 4,
        "rated_power": {
            "kw": 132.4,
            "reads": [
                "Motorrad & Reisen Tuono V4 Factory 2025: '180 PS ( 132,4 kW ) bei 11.800 U/min'",
                "motofichas Tuono V4 2025 (the Factory is listed at the same 180 CV): 'Potencia máxima declarada: 180 CV (132,39 kW) a 11.800 rpm'",
            ],
        },
        "peak_power_hp": 177.5,
        "peak_power_rpm": 11800,
        "peak_torque_nm": 121.0,
        "peak_torque_rpm": 9600,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.615, 1.937, 1.6, 1.38, 1.238, 1.13],  # 2021 Tuono V4
        "front_sprocket": 15,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        "wet_mass_kg": 211.0,
        "wheelbase_mm": 1450.0,
        "fuel_capacity_l": 18.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/55ZR17",
        "cd": 0.74,  # ESTIMATE: 2021 Tuono V4 1100 @ 0.74
        "frontal_area_m2": 0.52,
    },
    source_name="spec_sheet",
)

# The Tier-2 category cassette for small Indian-market bikes whose gearbox
# is unpublished (what the importer would select anyway; written out per the
# every-spec-ships-a-cassette contract and replaceable when a service manual
# surfaces).
_TIER2_SMALL_CASSETTE = [2.6, 1.882, 1.562, 1.333, 1.192, 1.095]

# ── KTM 160 Duke (2025-2026) ────────────────────────────────────────────────
# India-only entry Duke, 164.2 cc liquid-cooled single.
# Sources:
#   - Autocar India "KTM Duke 160 performance tested and explained"
#     (Oct 2025): 164.2 cc, 19 hp @ 9,500 rpm, 15.5 Nm @ 7,500 rpm,
#     6-speed, 45-tooth rear sprocket, "Kerb weight 147kg", 10.1 L,
#     110/70-17 / 140/60-R17.
#     MEASURED (Autocar India, damp road): 0-60 km/h 4.59 s, 0-100 km/h
#     14.59 s. No 0-400 m figure.
# Gearing: the 160 Duke is built on the 125 / 200 Duke platform. The 45T
# rear is published (above); the rest comes from the platform research in
# reports/gearing_research_2026_11_10.json ("KTM 125 Duke and 200 Duke"):
# primary 22/72 (3.273) and the 6-speed tooth pairs 12:34, 15:31, 18:28,
# 21:26, 22:23, 24:22 (motorcyclespecs, 200 Duke; secondary source), and the
# 14T front of the 2024-2026 125 Duke (JT Sprockets catalogue). Replace with
# the 160 Duke's own figures when a manual circulates.
KTM_160_DUKE_2025 = spec_from_dict(
    {
        "manufacturer": "KTM",
        "model_name": "160 Duke (2025-2026)",
        "model_code": "DUKE160_2025",
        "year_from": 2025,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 164.2,
        "cylinders": 1,
        "peak_power_hp": 19.0,
        "peak_power_rpm": 9500,
        "peak_torque_nm": 15.5,
        "peak_torque_rpm": 7500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.833, 2.067, 1.556, 1.238, 1.045, 0.917],
        "primary_ratio": 3.273,
        "front_sprocket": 14,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        "wet_mass_kg": 147.0,
        "wheelbase_mm": 1357.0,  # ESTIMATE: Duke 200 class (unpublished here)
        "fuel_capacity_l": 10.1,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "140/60R17",
        "cd": 0.82,  # ESTIMATE: Duke 200 @ 0.82
        "frontal_area_m2": 0.46,
    },
    source_name="spec_sheet",
)

# ── Royal Enfield Scram 440 (2025-2026) ─────────────────────────────────────
# Bored-out (411 → 443 cc) LS-series air/oil single, now with a 6-speed box.
# Sources:
#   - Autocar India Scram 440 specifications: 443 cc, 81 x 86 mm,
#     25.4 bhp @ 6,250 rpm, 34 Nm @ 4,000 rpm, 6 gears, "Kerb Weight 196 kg",
#     15 L, wheelbase 1460 mm, 100/90-19 / 120/90-17
#   - Autocar India "Royal Enfield Scram 440 performance tested and
#     explained" (Oct 2025): same engine figures; quotes "Kerb weight 179 Kg"
#     (conflicts with the spec page's 196 kg — the spec page's figure is
#     used as it is the larger, model-page value and the Scram 411 it
#     replaces is 185 kg kerb). MEASURED (Autocar India): 0-60 km/h 3.67 s,
#     0-100 km/h 10.47 s. No 0-400 m figure.
ROYAL_ENFIELD_SCRAM_440_2025 = spec_from_dict(
    {
        "manufacturer": "Royal Enfield",
        "model_name": "Scram 440 (2025-2026)",
        "model_code": "SCRAM440_2025",
        "year_from": 2025,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 443,
        "bore_mm": 81.0,
        "stroke_mm": 86.0,
        "cylinders": 1,
        "peak_power_hp": 25.4,
        "peak_power_rpm": 6250,
        "peak_torque_nm": 34.0,
        "peak_torque_rpm": 4000,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 6,
        "gear_ratios": _TIER2_SMALL_CASSETTE,  # Tier-2 (unpublished)
        "primary_ratio": 1.85,
        "front_sprocket": 15,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        "wet_mass_kg": 196.0,
        "wheelbase_mm": 1460.0,
        "fuel_capacity_l": 15.0,
        "front_tire_size": "100/90-19",
        "rear_tire_size": "120/90-17",
        "cd": 0.82,  # ESTIMATE: Scram 411 @ 0.82
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)


DEC2026_EXPANSION_BIKES = [
    SUZUKI_GSX_8T_2025,
    SUZUKI_GSX_R1000R_2026,
    TRIUMPH_TRIDENT_800_2026,
    YAMAHA_MT07_2025,
    KAWASAKI_Z900_2025,
    BMW_R1300R_2025,
    APRILIA_TUONO_V4_FACTORY_2025,
    KTM_160_DUKE_2025,
    ROYAL_ENFIELD_SCRAM_440_2025,
]

#: No instrumented standing quarter-mile exists yet for these model-years
#: (see the module docstring). Kept as an explicit empty list so the
#: benchmark wiring is uniform with the other expansion modules.
ET_BENCHMARKS: list[tuple] = []
