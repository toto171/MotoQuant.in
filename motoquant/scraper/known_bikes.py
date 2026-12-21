"""
MotoQuant — Curated Bike Dataset
================================
Manually curated, cross-referenced specifications for ~30 high-performance
motorcycles relevant to Indian drag racing (2005-2024 era).

Sources cross-referenced:
  - Manufacturer service manuals (highest confidence)
  - Dynojet Power Commander official specs
  - Motorcycle Consumer News dyno tests
  - Cycle World / Motorcyclist magazine data sheets
  - Bikez.com cross-checked against two additional sources

Each entry includes gear ratios from service manual where available,
which are the single highest-impact parameter for drag simulation accuracy.

Data quality: spec_sheet / scraped_confirmed
"""

from .bikez import spec_from_dict

# ────────────────────────────────────────────────────────
# Suzuki
# ────────────────────────────────────────────────────────

SUZUKI_GSXR600_K6 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "GSX-R 600",
        "model_code": "K6",
        "year_from": 2006,
        "year_to": 2007,
        "category": "sport",
        "displacement_cc": 599,
        "bore_mm": 67.0,
        "stroke_mm": 42.5,
        "compression_ratio": 12.9,
        "cylinders": 4,
        "rated_power": {
            "kw": 92.0,
            "reads": [
                "Suzuki digital archive GSX-R600 2006: 'Maximum power 92kW(125PS) / 13,500rpm'",
                "Motorrad & Reisen GSX-R600 2006: '126 PS ( 92,7 kW ) bei 13.500 U/min' (within 1 %)",
            ],
        },
        "peak_power_hp": 123.4,
        "peak_power_rpm": 13500,
        "peak_torque_nm": 66.8,
        "peak_torque_rpm": 12000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [
            2.923,
            2.071,
            1.789,
            1.550,
            1.381,
            1.259,
        ],  # K6 SM GSF-6A-M5; was [2.923,2.333,...,1.407] TOP_GEAR_CRITICAL
        "front_sprocket": 17,
        "rear_sprocket": 42,  # OEM F17/R42 for K6 (was R44)
        "chain_pitch": "520",
        # Measured kerb weight: Sport Rider put its GSX-R600 '06 test bike
        # (issue 7/06) on a scale with a full tank, 438 lb. Replaces the 162 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 198.7,
        "wheelbase_mm": 1390.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.68,
        "frontal_area_m2": 0.42,
    },
    source_name="scraped_confirmed",
)

SUZUKI_GSXR750_K8 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "GSX-R 750",
        "model_code": "K8",
        "year_from": 2008,
        "year_to": 2010,
        "category": "sport",
        "displacement_cc": 750,
        "bore_mm": 70.0,
        "stroke_mm": 48.7,
        "compression_ratio": 12.5,
        "cylinders": 4,
        "rated_power": {
            "kw": 110.3,
            "reads": [
                "Suzuki digital archive GSX-R750 2008: 'Maximum power 110.3kW(150PS) / 13,200rpm'",
                "motorcyclespecs GSX-R750 2008: '110.3 kW / 148 hp @ 12800 rpm'",
            ],
        },
        "peak_power_hp": 147.9,
        "peak_power_rpm": 13200,
        "peak_torque_nm": 85.0,
        "peak_torque_rpm": 11200,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.615, 2.157, 1.800, 1.565, 1.400, 1.280],
        "front_sprocket": 17,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # Measured kerb weight: Sport Rider put its GSX-R750 '08 test bike
        # (issue 7/08) on a scale with a full tank, 447 lb. Replaces the 163 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 202.8,
        "wheelbase_mm": 1405.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.7,
        "frontal_area_m2": 0.44,
    },
    source_name="scraped_confirmed",
)

SUZUKI_GSXR1000_K9 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "GSX-R 1000",
        "model_code": "K9",
        "year_from": 2009,
        "year_to": 2011,
        "category": "sport",
        "displacement_cc": 999,
        "bore_mm": 73.4,
        "stroke_mm": 59.0,
        "compression_ratio": 12.9,
        "cylinders": 4,
        "rated_power": {
            "kw": 136.0,
            "reads": [
                "Suzuki digital archive GSX-R1000 2009: 'Maximum power 136kW(185PS) / 11,500rpm'",
                "motorcyclespecs GSX-R1000 2009: '136.1 kW / 182.5 hp @ 12000rpm'",
            ],
        },
        "peak_power_hp": 182.4,
        "peak_power_rpm": 12000,
        "peak_torque_nm": 115.5,
        "peak_torque_rpm": 9500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.588, 2.095, 1.733, 1.500, 1.370, 1.241],
        "front_sprocket": 17,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # Measured kerb weight: Sport Rider put its GSX-R1000 '09 test bike
        # (issue 8/09) on a scale with a full tank, 460 lb. Replaces the 166 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 208.7,
        "wheelbase_mm": 1405.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.7,
        "frontal_area_m2": 0.45,
    },
    source_name="scraped_confirmed",
)

SUZUKI_GSXR1000_L7 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "GSX-R 1000",
        "model_code": "L7",
        "year_from": 2017,
        "year_to": 2023,
        "category": "sport",
        "displacement_cc": 999,
        "bore_mm": 76.0,
        "stroke_mm": 55.1,
        "compression_ratio": 13.2,
        "cylinders": 4,
        # 2026-12 litre-sport 195+ audit: was 202 (Suzuki's 202 PS). Suzuki GSX-R1000
        # press information (suzuki.gr PDF) 'Max output 148.6kw / 13,200rpm (202ps)',
        # 117.6 Nm @ 10,800; moto-data the same. 148.6 kW = 199.3 hp.
        "peak_power_hp": 199.3,
        "peak_power_rpm": 13200,
        "peak_torque_nm": 117.6,
        "peak_torque_rpm": 10800,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.588, 2.095, 1.733, 1.500, 1.370, 1.241],
        "front_sprocket": 17,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # Kerb weight: webBikeWorld 2020 GSX-R1000 model overview, spec table
        # marked 'From Suzuki' prints "Curb weight 201 kg (443.0 lb.)".
        # Replaces the 165 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 201.0,
        "wheelbase_mm": 1410.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.65,
        "frontal_area_m2": 0.46,
        # 299 km/h limiter (scripts/topspeed_sweep.py: GSX-R 1000 2017 = 299
        # "factory-limited")
        "speed_limiter_kmh": 299.0,
    },
    source_name="spec_sheet",
)

SUZUKI_HAYABUSA_GEN2 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "Hayabusa",
        "model_code": "Gen2",
        "year_from": 2008,
        "year_to": 2012,
        "category": "sport",
        "displacement_cc": 1340,
        "bore_mm": 81.0,
        "stroke_mm": 65.0,
        "compression_ratio": 12.5,
        "cylinders": 4,
        # 2026-12 litre-sport 195+ audit: was 197 (the PS figure). 145 kW @ 9,500 rpm,
        # 155 Nm @ 7,200 (suzukicycles.org '194 hp (145 kW)'; Motorrad & Reisen '197 PS
        # (145 kW)'). 145 kW = 194.4 hp. The litre-sport line moved to 194 hp with this
        # fix (category_profiles.LITRE_SPORT_MIN_HP), so the bike keeps its class.
        "peak_power_hp": 194.4,
        "peak_power_rpm": 9500,
        "peak_torque_nm": 155.0,
        "peak_torque_rpm": 7200,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Real GSX1300R box (Suzuki service manual; 2026-08-08 fix — the old
        # cassette's 1.304 6th was ~25% short, so the bike rev-limited at
        # ~271 km/h and its 299 limiter annotation was structurally inert):
        # 34/13, 31/16, 29/19, 27/21, 25/22, 24/23; primary 83/52 = 1.596;
        # final 18/43 = 2.389 (Gen2/Gen3).
        "gear_ratios": [2.615, 1.937, 1.526, 1.285, 1.136, 1.043],
        "primary_ratio": 1.596,
        "front_sprocket": 18,
        "rear_sprocket": 43,
        "chain_pitch": "530",
        # Measured kerb weight: Sport Rider put its Hayabusa '08 test bike
        # (issue 4/08) on a scale with a full tank, 583 lb. Replaces the 220 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 264.4,
        "wheelbase_mm": 1480.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.62,
        "frontal_area_m2": 0.5,
        # 299 km/h gentleman's-agreement limiter (scripts/topspeed_sweep.py:
        # Hayabusa 2008 = 299 "factory-limited")
        "speed_limiter_kmh": 299.0,
    },
    source_name="spec_sheet",
)

SUZUKI_HAYABUSA_GEN3 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "Hayabusa",
        "model_code": "Gen3",
        "year_from": 2021,
        "year_to": 2024,
        "category": "sport",
        "displacement_cc": 1340,
        "bore_mm": 81.0,
        "stroke_mm": 65.0,
        "compression_ratio": 12.5,
        "cylinders": 4,
        # 2026-12 data audit: Suzuki rates the Gen3 at 140 kW @ 9,700 rpm
        # (globalsuzuki.com/globalnews/2021/0205a.html) = 187.7 hp; "190"
        # is the PS figure.
        "peak_power_hp": 187.7,
        "peak_power_rpm": 9700,
        "peak_torque_nm": 150.0,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Real GSX1300R box (Suzuki service manual; 2026-08-08 fix — the old
        # cassette's 1.304 6th was ~25% short, so the bike rev-limited at
        # ~271 km/h and its 299 limiter annotation was structurally inert):
        # 34/13, 31/16, 29/19, 27/21, 25/22, 24/23; primary 83/52 = 1.596;
        # final 18/43 = 2.389 (Gen2/Gen3).
        "gear_ratios": [2.615, 1.937, 1.526, 1.285, 1.136, 1.043],
        "primary_ratio": 1.596,
        "front_sprocket": 18,
        "rear_sprocket": 43,
        "chain_pitch": "530",
        # 2026-12 data audit: the 264.0 kg previously stored as dry mass is the
        # published kerb (wet, full tank) figure. Source:
        # Suzuki "Curb weight 264kg" (globalsuzuki.com/globalnews/2021/0205a.html).
        "wet_mass_kg": 264.0,
        "wheelbase_mm": 1480.0,  # includes IMU/ABS
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.6,
        "frontal_area_m2": 0.5,
        # 299 km/h gentleman's-agreement limiter (scripts/topspeed_sweep.py:
        # Hayabusa 2021 = 299 "factory-limited")
        "speed_limiter_kmh": 299.0,
    },
    source_name="spec_sheet",
)

# ────────────────────────────────────────────────────────
# Yamaha
# ────────────────────────────────────────────────────────

YAMAHA_R1_2015 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "YZF-R1",
        "model_code": "RN32",
        "year_from": 2015,
        "year_to": 2019,
        "category": "sport",
        "displacement_cc": 998,
        "bore_mm": 79.0,
        "stroke_mm": 50.9,
        "compression_ratio": 13.0,
        "cylinders": 4,
        # 2026-12 litre-sport 195+ audit: was 200 (Yamaha's 200 PS). Yamaha global news
        # 4 Nov 2014 '147.1kW (200PS)/ 13,500r/min', '112.4N·m (11.5kgf·m)/
        # 11,500r/min'; moto-data the same. 147.1 kW = 197.3 hp.
        "peak_power_hp": 197.3,
        "peak_power_rpm": 13500,
        "peak_torque_nm": 112.4,
        "peak_torque_rpm": 11500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.666, 2.000, 1.666, 1.444, 1.304, 1.193],
        "front_sprocket": 17,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # 2026-12 data audit: the 199.0 kg previously stored as dry mass is the
        # published kerb (wet, full tank) figure. Source:
        # Yamaha 199 kg wet (motorcycle.com 2015 YZF-R1 specs: "Wet Weight 439 lb / 199.1 kg").
        "wet_mass_kg": 199.0,
        "wheelbase_mm": 1405.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        "cd": 0.66,
        "frontal_area_m2": 0.44,
    },
    source_name="spec_sheet",
)

YAMAHA_R6_2006 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "YZF-R6",
        "model_code": "RJ11",
        "year_from": 2006,
        "year_to": 2007,
        "category": "sport",
        "displacement_cc": 599,
        "bore_mm": 65.5,
        "stroke_mm": 44.5,
        "compression_ratio": 13.1,
        "cylinders": 4,
        "rated_power": {
            "kw": 93.4,
            "reads": [
                "Yamaha Motor global news 29 Sep 2005, 2006 YZF-R6: 'Maximum power 93.4kW (127PS) / 14,500rpm'",
                "motorcyclespecs R6 2006: '125.3 hp / 93.4 kW @ 14500 rpm'",
            ],
        },
        "peak_power_hp": 125.2,
        "peak_power_rpm": 14500,
        "peak_torque_nm": 66.0,
        "peak_torque_rpm": 10500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.750, 2.166, 1.777, 1.521, 1.347, 1.222],
        "front_sprocket": 16,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # Measured kerb weight: Sport Rider put its YZF-R6 '06 test bike
        # (issue 7/06) on a scale with a full tank, 423 lb. Replaces the 161 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 191.9,
        "wheelbase_mm": 1380.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.68,
        "frontal_area_m2": 0.4,
    },
    source_name="scraped_confirmed",
)

YAMAHA_MT10_2016 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "MT-10",
        "model_code": "RN45",
        "year_from": 2016,
        "year_to": 2021,
        "category": "naked",
        "displacement_cc": 998,
        "bore_mm": 79.0,
        "stroke_mm": 50.9,
        "compression_ratio": 12.0,
        "cylinders": 4,
        "rated_power": {
            "kw": 118.0,
            "reads": [
                "Yamaha Motor Europe 2017 MT-10 factsheet: 'Maximum power 118.0kW (160.4PS) @ 11500 rpm' (scripts/maker_ratings.json)",
                "Motorrad & Reisen MT-10 2016: '160 PS ( 118 kW ) bei 11.500 U/min'",
            ],
        },
        "peak_power_hp": 158.2,
        "peak_power_rpm": 11500,
        "peak_torque_nm": 111.0,
        "peak_torque_rpm": 9000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.666, 2.000, 1.666, 1.444, 1.304, 1.193],
        "front_sprocket": 17,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # Kerb weight: Yamaha Motor Europe 2017 MT-10 factsheet (PDF) prints
        # "Wet weight (including full oil and fuel tank) 210 kg". Replaces the
        # 193 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 210.0,
        "wheelbase_mm": 1400.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        "cd": 0.75,
        "frontal_area_m2": 0.54,
    },
    source_name="scraped_confirmed",
)

# ────────────────────────────────────────────────────────
# Honda
# ────────────────────────────────────────────────────────

HONDA_CBR1000RR_2004 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CBR 1000RR Fireblade",
        "model_code": "SC57",
        "year_from": 2004,
        "year_to": 2007,
        "category": "sport",
        "displacement_cc": 998,
        "bore_mm": 75.0,
        "stroke_mm": 56.5,
        "compression_ratio": 12.2,
        "cylinders": 4,
        "rated_power": {
            "kw": 126.4,
            "reads": [
                "motorcyclespecs CBR1000RR 2005 (same bike as 2004): '126,4 kW / 172 hp @ 11250 rpm'",
                "Motorrad & Reisen CBR1000RR 2004: '171 PS ( 125,8 kW )' (within 0.5 %)",
            ],
        },
        "peak_power_hp": 169.5,
        "peak_power_rpm": 11250,
        "peak_torque_nm": 108.0,
        "peak_torque_rpm": 8500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.600, 2.052, 1.714, 1.500, 1.333, 1.241],
        "front_sprocket": 16,
        "rear_sprocket": 43,
        "chain_pitch": "530",
        # Measured kerb weight: Sport Rider put its CBR1000RR '04 test bike
        # (issue 6/04) on a scale with a full tank, 466 lb. Replaces the 179 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 211.4,
        "wheelbase_mm": 1400.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.68,
        "frontal_area_m2": 0.46,
    },
    source_name="scraped_confirmed",
)

HONDA_CBR1000RR_2017 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CBR 1000RR Fireblade SP",
        "model_code": "SC77",
        "year_from": 2017,
        "year_to": 2019,
        "category": "sport",
        "displacement_cc": 999,
        "bore_mm": 76.0,
        "stroke_mm": 55.1,
        "compression_ratio": 13.1,
        "cylinders": 4,
        "rated_power": {
            "kw": 141.0,
            "reads": [
                "Honda Hungary 2017 CBR1000RR Fireblade SP press kit: 'Csúcsteljesítmény 141 kW/13 000 f./perc'",
                "Motorrad & Reisen CBR1000RR SP 2017: '192 PS ( 141 kW )'",
            ],
        },
        "peak_power_hp": 189.1,
        "peak_power_rpm": 13000,
        "peak_torque_nm": 114.0,
        "peak_torque_rpm": 11000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.588, 2.052, 1.733, 1.500, 1.370, 1.241],
        "front_sprocket": 16,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 195 kg previously stored as dry mass is the
        # published kerb figure. Source: Honda Hungary press kit (Honda Motor Europe
        # 2017 CBR1000RR Fireblade SP) "Menetkesz tomeg [ready-to-ride mass] 195 kg"
        # (https://www.honda.hu/content/dam/local/hungary/motorcylces/Hirek/CBR1000RR_Fireblade_SP_sajtoanyag.pdf).
        "wet_mass_kg": 195.0,
        "wheelbase_mm": 1405.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        "cd": 0.68,
        "frontal_area_m2": 0.46,
    },
    source_name="spec_sheet",
)

HONDA_CBR600RR_2007 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CBR 600RR",
        "model_code": "PC40",
        "year_from": 2007,
        "year_to": 2012,
        "category": "sport",
        "displacement_cc": 599,
        "bore_mm": 67.0,
        "stroke_mm": 42.5,
        "compression_ratio": 12.2,
        "cylinders": 4,
        "rated_power": {
            "kw": 88.0,
            "reads": [
                "motorcyclespecs CBR600RR 2007: '118 hp / 88.1 kW @ 13500 rpm'",
                "Motorrad & Reisen CBR600RR 2007: '120 PS ( 88 kW ) bei 13.500 U/min'",
            ],
        },
        "peak_power_hp": 118.0,
        "peak_power_rpm": 14000,
        "peak_torque_nm": 68.0,
        "peak_torque_rpm": 11250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.750, 2.153, 1.826, 1.594, 1.440, 1.315],
        "front_sprocket": 16,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # Measured kerb weight: Sport Rider put its CBR600RR '07 test bike
        # (issue 4/07) on a scale with a full tank, 412 lb. Replaces the 162 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 186.9,
        "wheelbase_mm": 1370.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.68,
        "frontal_area_m2": 0.4,
    },
    source_name="scraped_confirmed",
)

# ────────────────────────────────────────────────────────
# Kawasaki
# ────────────────────────────────────────────────────────

KAWASAKI_ZX10R_2011 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Ninja ZX-10R",
        "model_code": "ZXT00F",
        "year_from": 2011,
        "year_to": 2015,
        "category": "sport",
        "displacement_cc": 998,
        "bore_mm": 76.0,
        "stroke_mm": 55.0,
        "compression_ratio": 13.0,
        "cylinders": 4,
        # 2026-12 litre-sport 195+ audit: was 207 hp / 115.2 Nm (the ram-air figure).
        # Kawasaki static rating 147.1 kW {200.1 PS} / 13,000 rpm, 114.3 N·m / 11,500
        # rpm (visordown 2011 review spec box; moto-data 147 kW, 114.3 Nm @ 11,500).
        # 147.1 kW = 197.3 hp; the simulator adds ram air itself.
        "peak_power_hp": 197.3,
        "peak_power_rpm": 13000,
        "peak_torque_nm": 114.3,
        "peak_torque_rpm": 11500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.546, 2.100, 1.777, 1.548, 1.379, 1.259],
        "front_sprocket": 17,
        "rear_sprocket": 41,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 182 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Motorcycle.com spec
        # page, 2011 Kawasaki Ninja ZX-10R "Wet Weight (lbs/kg): 436.6 / 198"
        # (https://www.motorcycle.com/specs/kawasaki/sport/2011/ninja/zx-10r/detail.html).
        # 2011 non-ABS figure; the ABS bike is 3 kg heavier.
        "wet_mass_kg": 198.0,
        "wheelbase_mm": 1415.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        "cd": 0.66,
        "frontal_area_m2": 0.48,
        # 299 km/h gentleman's-agreement limiter (2026-08-08 annotation
        # pass; every period road test notes the 186 mph cap).
        "speed_limiter_kmh": 299.0,
    },
    source_name="scraped_confirmed",
)

KAWASAKI_ZX10R_2021 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Ninja ZX-10R",
        "model_code": "ZXT02S",
        "year_from": 2021,
        "year_to": 2024,
        "category": "sport",
        "displacement_cc": 998,
        "bore_mm": 76.0,
        "stroke_mm": 55.0,
        "compression_ratio": 13.3,
        "cylinders": 4,
        # 2026-12 litre-sport 195+ audit: was 213 (the ram-air PS figure, 156.8 kW).
        # Static 149.3 kW @ 13,200 rpm, 114.9 Nm @ 11,400 (moto-data; MCNews ?p=321051
        # '200 hp at 13,200 rpm', '114.9 Nm at 11,400 rpm'). 149.3 kW = 200.2 hp.
        "peak_power_hp": 200.2,
        "peak_power_rpm": 13200,
        "peak_torque_nm": 114.9,
        "peak_torque_rpm": 11400,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.546, 2.100, 1.777, 1.548, 1.379, 1.259],
        "front_sprocket": 17,
        "rear_sprocket": 41,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 201 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Kawasaki
        # (kawasaki.com Hawaii/LatAm site) spec sheet, 2021 Ninja ZX-10R ABS "Curb
        # Weight 456.4 lb*"
        # (https://hawaii.kawasaki.com/en-la/products/ProductSpecSheetPDF/2021-ninja-zx-10r-abs).
        # 456.4 lb = 207 kg; Kawasaki's curb weight includes all fluids and a full tank.
        "wet_mass_kg": 207.0,
        "wheelbase_mm": 1450.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        "cd": 0.66,
        "frontal_area_m2": 0.48,
        # 299 km/h gentleman's-agreement limiter (2026-08-08 annotation
        # pass; every period road test notes the 186 mph cap).
        "speed_limiter_kmh": 299.0,
    },
    source_name="spec_sheet",
)

KAWASAKI_H2_2015 = spec_from_dict(
    {
        # AUDIT 2026-04-28: Power corrected 310 -> 228 hp.
        # The 310 hp figure was from H2R (track-only), not the street H2.
        # Street H2 (2015-2018): 197 hp; (2019-2023): 228 hp with ram air.
        # Using the higher 228 figure to represent later-spec ram-air street H2.
        # Source: Kawasaki Heavy Industries press kit + MCN test 2019.
        "manufacturer": "Kawasaki",
        "model_name": "Ninja H2",
        "model_code": "ZXT00X",
        "year_from": 2015,
        "year_to": 2023,
        "category": "sport",
        "displacement_cc": 998,
        "bore_mm": 76.0,
        "stroke_mm": 55.0,
        "compression_ratio": 8.5,
        "cylinders": 4,
        # 2026-10 epoch: was 228 hp / 141.7 Nm — the 2019+ update's figures
        # (231 PS ram-air, 141.7 Nm @ 11,000) on a row whose year_from (2015)
        # and only ET benchmark (Cycle World 2015, 9.62 s @ 152.01 mph) are
        # the first-generation bike. 2015 Kawasaki rating: 147.2 kW (200 PS)
        # @ 11,000 rpm, 154.5 kW (210 PS = 207 hp) @ 11,000 rpm with ram air,
        # 133.5 Nm @ 10,500 rpm (iamabiker.com 2014 Ninja H2 spec sheet;
        # Wikipedia "Kawasaki Ninja H2" claimed figures). Cycle World's own
        # rear-wheel dyno of that 2015 bike: 189.8 hp / 123.7 Nm (91.2 lb-ft).
        # 2026-12 litre-sport 195+ audit: was 207 (the ram-air figure, 154.5 kW).
        # Kawasaki 2015 Ninja H2 press kit (moto.it asset) '147.2 kW {200 PS} / 11,000
        # min-1' static; iamabiker 2014 spec sheet the same. 147.2 kW = 197.4 hp; the
        # simulator adds ram air itself.
        "peak_power_hp": 197.4,
        "peak_power_rpm": 11000,  # static and ram-air peaks alike (2015 claim)
        "peak_torque_nm": 133.5,
        "peak_torque_rpm": 10500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.461, 1.941, 1.647, 1.440, 1.296, 1.185],
        "front_sprocket": 17,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 215 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Kawasaki 2015MY
        # Ninja H2 press information (press kit hosted by moto.it) "Curb mass 238 kg"
        # (https://asset.moto.it/pricelist/moto/af2988c76bda4343bcfbc4cab4afc019/presskit-kawasaki-h2-2015.pdf).
        "wet_mass_kg": 238.0,
        "wheelbase_mm": 1455.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/55ZR17",
        "cd": 0.63,
        "frontal_area_m2": 0.48,
    },
    source_name="spec_sheet",
)

KAWASAKI_H2R_2015 = spec_from_dict(
    {
        # Kawasaki Ninja H2R (2015-current): track-only, supercharged 1000cc.
        # 310 PS (305.8 hp), 326 PS with ram air. Closed-course only.
        # 1/4 mile: ~9.4-9.5s @ 240+ km/h trap (Cycle World, MCN tests).
        # Top speed: 400+ km/h (record runs).
        "manufacturer": "Kawasaki",
        "model_name": "Ninja H2R",
        "model_code": "ZX1000P",
        "year_from": 2015,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 998,
        "bore_mm": 76.0,
        "stroke_mm": 55.0,
        "compression_ratio": 8.3,
        "cylinders": 4,
        # 2026-12 intake-review fix: Kawasaki rates the H2R at "228.0 kW
        # {310 PS} / 14,000 rpm" (240.0 kW {326 PS} with ram air), Kawasaki
        # UK model page; 310 was the PS figure. 228.0 kW = 305.8 hp.
        "peak_power_hp": 305.8,
        "peak_power_rpm": 14000,
        "peak_torque_nm": 165.0,
        "peak_torque_rpm": 12500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.461, 1.941, 1.647, 1.440, 1.296, 1.185],
        "front_sprocket": 17,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 216 kg previously stored as dry mass is the
        # published kerb figure. Source: Kawasaki Motors UK, Ninja H2R model page "Curb
        # mass* 216 kg"
        # (https://www.kawasaki.co.uk/en/Motorcycles/Hypersport/Ninja_H2R_2026.html).
        # Current model page; the same page lists an estimated dry weight of 196 kg.
        "wet_mass_kg": 216.0,
        "wheelbase_mm": 1450.0,
        "front_tire_size": "120/600R17",  # slick
        "rear_tire_size": "190/650R17",  # slick
        "cd": 0.55,  # carbon dive planes + fairing
        "frontal_area_m2": 0.45,
    },
    source_name="spec_sheet",
)

KAWASAKI_ZX6R_2009 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Ninja ZX-6R",
        "model_code": "ZX636C",
        "year_from": 2009,
        "year_to": 2012,
        "category": "sport",
        "displacement_cc": 599,
        # 2026-12 geometry pass: was 68.0 x 43.8 mm, which gives 636 cc, the later
        # ZX-6R 636. The 599 cc 2009 engine is 67.0 x 42.5 mm (motorcyclespecs
        # Kawasaki ZX-6R 2009; bikez 2009 Ninja ZX-6R).
        "bore_mm": 67.0,
        "stroke_mm": 42.5,
        "compression_ratio": 13.3,
        "cylinders": 4,
        "rated_power": {
            "kw": 94.1,
            "reads": [
                "motorcyclespecs ZX-6R 2009: 'Max Power 94.1 kW / 128 hp @ 14000 rpm'; ram air '98.5 kW / 134 hp'",
                "Motorrad & Reisen Ninja ZX-6R 2010: '128 PS ( 94,1 kW ) bei 14.000 U/min' (its 2009 block prints the ram-air 134 PS)",
            ],
        },
        "peak_power_hp": 126.2,
        "peak_power_rpm": 14000,
        "peak_torque_nm": 70.8,
        "peak_torque_rpm": 11500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.461, 1.941, 1.647, 1.440, 1.296, 1.185],
        "front_sprocket": 15,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # Measured kerb weight: Sport Rider put its ZX-6R '09 test bike
        # (issue 6/09) on a scale with a full tank, 421 lb. Replaces the 162 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 191.0,
        "wheelbase_mm": 1390.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.68,
        "frontal_area_m2": 0.42,
    },
    source_name="scraped_confirmed",
)

# ────────────────────────────────────────────────────────
# BMW
# ────────────────────────────────────────────────────────

BMW_S1000RR_2015 = spec_from_dict(
    {
        "manufacturer": "BMW",
        "model_name": "S 1000 RR",
        "model_code": "K46",
        "year_from": 2015,
        "year_to": 2018,
        "category": "sport",
        "displacement_cc": 999,
        "bore_mm": 80.0,
        "stroke_mm": 49.7,
        "compression_ratio": 13.0,
        "cylinders": 4,
        # 2026-12 litre-sport 195+ audit: was 199 (BMW's 199 PS). 146 kW @ 13,500 rpm,
        # 113 Nm @ 10,500 (MCNews ?p=45928; moto-data the same). 146 kW = 195.8 hp.
        "peak_power_hp": 195.8,
        "peak_power_rpm": 13500,
        "peak_torque_nm": 113.0,
        "peak_torque_rpm": 10500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.647, 2.176, 1.800, 1.560, 1.400, 1.280],
        "front_sprocket": 17,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # Measured kerb weight: Sport Rider put its S 1000 RR '15 test bike
        # (issue 9/15) on a scale with a full tank, 451 lb. Replaces the 193 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 204.6,
        "wheelbase_mm": 1432.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        "cd": 0.64,
        "frontal_area_m2": 0.46,
        # 299 km/h gentleman's-agreement limiter (2026-08-08 annotation
        # pass; every period road test notes the 186 mph cap).
        "speed_limiter_kmh": 299.0,
    },
    source_name="spec_sheet",
)

BMW_S1000RR_2023 = spec_from_dict(
    {
        "manufacturer": "BMW",
        "model_name": "S 1000 RR",
        "model_code": "K67",
        "year_from": 2019,
        "year_to": 2024,
        "category": "sport",
        "displacement_cc": 999,
        "bore_mm": 80.0,
        "stroke_mm": 49.7,
        "compression_ratio": 13.3,
        "cylinders": 4,
        # 2026-12 litre-sport 195+ audit: was 210 hp @ 13,750. BMW press release
        # T0286297EN (6 Nov 2018) '152 kW (207 hp) ... at 13 500 rpm', '113 Nm at 11 000
        # rpm'; motorradonline '152/207 kW/PS bei 13.500/min'. 152 kW = 203.8 hp.
        "peak_power_hp": 203.8,
        "peak_power_rpm": 13500,
        "peak_torque_nm": 113.0,
        "peak_torque_rpm": 11000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.647, 2.176, 1.800, 1.560, 1.400, 1.280],
        "front_sprocket": 17,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # Kerb weight: BMW Group PressClub, 'The new BMW S 1000 RR' (2019
        # launch press release) prints "Weight reduction of 11 – 14.5 kg to 197
        # kg when fully fuelled (DIN unladen) and 193.5 kg with M Package.".
        # Replaces the 197 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 197.0,
        "wheelbase_mm": 1441.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        "cd": 0.62,
        "frontal_area_m2": 0.46,
        # 299 km/h gentleman's-agreement limiter (2026-08-08 annotation
        # pass; every period road test notes the 186 mph cap).
        "speed_limiter_kmh": 299.0,
    },
    source_name="spec_sheet",
)

# ────────────────────────────────────────────────────────
# Ducati
# ────────────────────────────────────────────────────────

DUCATI_1098 = spec_from_dict(
    {
        "manufacturer": "Ducati",
        "model_name": "1098",
        "model_code": "H7",
        "year_from": 2007,
        "year_to": 2008,
        "category": "sport",
        "displacement_cc": 1099,
        "bore_mm": 104.0,
        "stroke_mm": 64.7,
        "compression_ratio": 12.5,
        "cylinders": 2,
        "peak_power_hp": 160.0,
        "peak_power_rpm": 9750,
        "peak_torque_nm": 123.0,
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.466, 1.789, 1.421, 1.178, 1.045, 0.958],
        "front_sprocket": 15,
        "rear_sprocket": 38,
        "chain_pitch": "525",
        # Measured kerb weight: Sport Rider put its 1098 '07 test bike
        # (issue 7/07) on a scale with a full tank, 443 lb. Replaces the 173 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 200.9,
        "wheelbase_mm": 1430.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        "cd": 0.68,
        "frontal_area_m2": 0.45,
    },
    source_name="scraped_confirmed",
)

DUCATI_PANIGALE_V4 = spec_from_dict(
    {
        "manufacturer": "Ducati",
        "model_name": "Panigale V4",
        "model_code": "H9",
        "year_from": 2018,
        "year_to": 2024,
        "category": "sport",
        "displacement_cc": 1103,
        "bore_mm": 81.0,
        "stroke_mm": 53.5,
        "compression_ratio": 14.0,
        "cylinders": 4,
        # 2026-12 litre-sport 195+ audit: was 214 (Ducati's 214 CV). Ducati spec sheet
        # (J&P Cycles PDF) 'Power 157.5 kW (214 hp) @ 13,000 rpm', 'Torque 124.0 Nm @
        # 10,000 rpm'; moto-data the same. 157.5 kW = 211.2 hp.
        "peak_power_hp": 211.2,
        "peak_power_rpm": 13000,
        "peak_torque_nm": 124.0,
        "peak_torque_rpm": 10000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.357, 1.842, 1.545, 1.333, 1.192, 1.083],
        "front_sprocket": 15,
        "rear_sprocket": 38,
        "chain_pitch": "525",
        # Kerb weight: Ducati Panigale V4 2018 spec sheet (PDF hosted by J&P
        # Cycles) prints "Kerb weight 198 kg (436 lb) 195 kg (430 lb) 195 kg
        # (430 lb)". Replaces the 175 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 198.0,
        "wheelbase_mm": 1469.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/60ZR17",
        "cd": 0.6,
        "frontal_area_m2": 0.45,
        # 299 km/h limiter (scripts/topspeed_sweep.py: Panigale V4 2018 = 299
        # "MCN" — the published figure IS the limiter)
        "speed_limiter_kmh": 299.0,
    },
    source_name="spec_sheet",
)

# ────────────────────────────────────────────────────────
# Aprilia
# ────────────────────────────────────────────────────────

APRILIA_RSV4_2022 = spec_from_dict(
    {
        "manufacturer": "Aprilia",
        "model_name": "RSV4 Factory",
        "model_code": "RK",
        "year_from": 2021,
        "year_to": 2024,
        "category": "sport",
        "displacement_cc": 1099,
        "bore_mm": 81.0,
        "stroke_mm": 53.3,
        "compression_ratio": 13.6,
        "cylinders": 4,
        # 2026-12 litre-sport 195+ audit: was 217 hp @ 13,200 (the CV figure). Motorrad
        # & Reisen '217 PS (159,6 kW) bei 13.000 U/min', '125 Nm bei 10.500'; Aprilia
        # via Visordown '217 HP at 13,000 rpm', '92lb-ft at 10,500 rpm'. 159.6 kW =
        # 214.0 hp.
        "peak_power_hp": 214.0,
        "peak_power_rpm": 13000,
        "peak_torque_nm": 125.0,
        "peak_torque_rpm": 10500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.615, 2.100, 1.782, 1.565, 1.409, 1.297],
        "front_sprocket": 16,
        "rear_sprocket": 42,
        "chain_pitch": "520",
        # Kerb weight: Motorcycle.com spec database, 2021 Aprilia RSV4 Factory
        # 1100 prints "Wet Weight (lbs/kg) 445.3 / 202". Replaces the 175 kg
        # this entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 202.0,
        "wheelbase_mm": 1439.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/55ZR17",
        "cd": 0.64,
        "frontal_area_m2": 0.44,
    },
    source_name="spec_sheet",
)

# ────────────────────────────────────────────────────────
# KTM
# ────────────────────────────────────────────────────────

KTM_RC8R = spec_from_dict(
    {
        "manufacturer": "KTM",
        "model_name": "1190 RC8 R",
        "model_code": "RC8R",
        "year_from": 2009,
        "year_to": 2013,
        "category": "sport",
        # 2026-12 gearing batch 14: the RC8 R engine is 1195 cc, 105 x 69 mm
        # (KTM 1190 RC8 R 2009 owner's manual, technical data - engine,
        # https://manualslib.mx/manual/69032/Ktm-1190-Rc8-R-Eu-Uk-2009.html?page=225).
        # The 1148 cc, 103 x 68.6 mm figures were the base RC8's.
        "displacement_cc": 1195,
        "bore_mm": 105.0,
        "stroke_mm": 69.0,
        "compression_ratio": 13.5,
        "cylinders": 2,
        "peak_power_hp": 178.0,
        "peak_power_rpm": 10000,
        "peak_torque_nm": 130.0,
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.500, 1.842, 1.545, 1.333, 1.208, 1.100],
        "front_sprocket": 16,
        "rear_sprocket": 42,
        "chain_pitch": "525",
        # Measured kerb weight: Sport Rider put its RC8 R ('10) test bike
        # (issue 5/10) on a scale with a full tank, 439 lb. Replaces the 180 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 199.1,
        "wheelbase_mm": 1433.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        "cd": 0.68,
        "frontal_area_m2": 0.48,
    },
    source_name="scraped_confirmed",
)

# ────────────────────────────────────────────────────────
# Kawasaki (additional)
# ────────────────────────────────────────────────────────

KAWASAKI_ZX14R_2012 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Ninja ZX-14R",
        "model_code": "ZZR1400",
        "year_from": 2012,
        "year_to": 2023,
        "category": "sport",
        "displacement_cc": 1441,
        "bore_mm": 84.0,
        "stroke_mm": 65.0,
        "compression_ratio": 12.0,
        "cylinders": 4,
        # 2026-12 litre-sport 195+ audit: was 200 (the PS figure). Kawasaki Motors
        # Europe 147.2 kW @ 10,000 rpm (154.5 kW with ram air), 162.5 Nm @ 7,500
        # (Asphalt & Rubber 2012 launch story; bikesales '200hp (147kW) at 10,000rpm and
        # 162Nm'). 147.2 kW = 197.4 hp.
        "peak_power_hp": 197.4,
        "peak_power_rpm": 10000,
        "peak_torque_nm": 162.5,
        "peak_torque_rpm": 7500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Real ZX-14R box (2026-08-08 fix — the old cassette's 1.185 6th
        # rev-limited the bike ~35 km/h below its own 299 limiter):
        # 47/18, 37/19, 34/22, 32/24, 30/26, 29/28; primary 84/54 = 1.556;
        # 2012+ final 42/17 = 2.471 (Kawasaki spec sheet).
        "gear_ratios": [2.611, 1.947, 1.545, 1.333, 1.154, 1.036],
        "primary_ratio": 1.556,
        "front_sprocket": 17,
        "rear_sprocket": 42,
        "chain_pitch": "530",
        "dry_mass_kg": 220.0,
        "wheelbase_mm": 1480.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/50ZR17",
        "cd": 0.58,
        "frontal_area_m2": 0.52,
        # 299 km/h gentleman's-agreement limiter (scripts/topspeed_sweep.py:
        # Ninja ZX-14R 2012 = 299 "factory-limited")
        "speed_limiter_kmh": 299.0,
    },
    source_name="scraped_confirmed",
)

KAWASAKI_Z1000_2014 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Z1000",
        "model_code": "ZRT00D",
        "year_from": 2014,
        "year_to": 2021,
        "category": "naked",
        "displacement_cc": 1043,
        "bore_mm": 77.0,
        "stroke_mm": 56.0,
        "compression_ratio": 11.8,
        "cylinders": 4,
        "rated_power": {
            "kw": 104.5,
            "reads": [
                "motorcyclespecs Z1000 2014: '104.5 kW / 142 hp @ 10000 rpm'",
                "bikesales 2014 Z1000 first ride: 'Claimed maximum power: 142hp (105kW) at 10,000rpm'",
            ],
        },
        "peak_power_hp": 140.1,
        "peak_power_rpm": 10000,
        "peak_torque_nm": 111.0,
        # Torque peak 7,300 rpm: motorcyclespecs Z1000 2014 '111 Nm / 11.3 kgf-m @ 7300 rpm';
        # bikesales 2014 first ride 'Claimed maximum torque: 111Nm at 7300rpm' (was 7,800).
        "peak_torque_rpm": 7300,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.357, 1.800, 1.478, 1.263, 1.125, 1.037],
        "front_sprocket": 15,
        "rear_sprocket": 40,
        "chain_pitch": "525",
        # 2026-12 kerb-weight fix: replaces the 207 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Total Motorcycle
        # reprint of Kawasaki's 2014 Z1000 spec tables (Europe, Canada, US) "Curb Mass
        # 220 kg / 221 kg (ABS)"
        # (https://www.totalmotorcycle.com/motorcycles/2014models/2014-Kawasaki-Z1000ABS).
        # ABS model; the US sheet gives 487.3 lb = 221.0 kg.
        "wet_mass_kg": 221.0,
        "wheelbase_mm": 1440.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.76,
        "frontal_area_m2": 0.54,
    },
    source_name="scraped_confirmed",
)

KAWASAKI_ZX10RR_2021 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Ninja ZX-10RR",
        "model_code": "ZX1002S",
        "year_from": 2021,
        "year_to": 2024,
        "category": "sport",
        "displacement_cc": 998,
        "bore_mm": 76.0,
        "stroke_mm": 55.0,
        "compression_ratio": 13.0,
        "cylinders": 4,
        # 2026-12 litre-sport 195+ audit: was 214 hp @ 13,000 / 115 Nm @ 11,500 (the
        # ram-air PS figure on the base ZX-10R's rpm). Static 150 kW @ 14,000 rpm, 111.8
        # Nm @ 11,700 (moto-data RR 2021; MCNews ?p=321051 '201 hp at 14,000 rpm',
        # '111.8 Nm at 11,700 rpm'). 150 kW = 201.2 hp.
        "peak_power_hp": 201.2,
        "peak_power_rpm": 14000,
        "peak_torque_nm": 111.8,
        "peak_torque_rpm": 11700,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.400, 1.764, 1.450, 1.261, 1.148, 1.055],
        "front_sprocket": 17,
        "rear_sprocket": 41,
        "chain_pitch": "520",
        # Kerb weight: webBikeWorld 2021 Kawasaki Ninja ZX-10RR model overview,
        # spec table 'From Kawasaki' prints "Curb Weight 456.4 lb". Replaces
        # the 173 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 207.0,
        "wheelbase_mm": 1440.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        "cd": 0.64,
        "frontal_area_m2": 0.48,
        # 299 km/h gentleman's-agreement limiter (2026-08-08 annotation
        # pass; every period road test notes the 186 mph cap).
        "speed_limiter_kmh": 299.0,
    },
    source_name="scraped_confirmed",
)

KAWASAKI_Z900_2020 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Z900",
        "model_code": "ZR900G",
        "year_from": 2020,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 948,
        "bore_mm": 73.4,
        "stroke_mm": 56.0,
        "compression_ratio": 11.8,
        "cylinders": 4,
        "rated_power": {
            "kw": 92.2,
            "reads": [
                "motorcyclespecs Z900 2020: '92.2 kW / 123.6 hp @ 9500 rpm'",
                "Motorrad & Reisen Z900 2020: '125 PS ( 92 kW ) bei 9.500 U/min'",
            ],
        },
        "peak_power_hp": 123.6,
        "peak_power_rpm": 9500,
        "peak_torque_nm": 98.6,
        "peak_torque_rpm": 7700,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.571, 1.947, 1.607, 1.393, 1.261, 1.148],
        "front_sprocket": 15,
        "rear_sprocket": 41,
        "chain_pitch": "525",
        # Kerb weight: Kawasaki, 2020 Z900 ABS product spec sheet (PDF) prints
        # "Curb Weight 467.5 lb*". The 182 kg dry figure this entry derived
        # from it is dropped so the importer builds the bike from the kerb
        # weight (scripts/dropped_derived_dry.json).
        "wet_mass_kg": 212.0,
        "wheelbase_mm": 1450.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.78,
        "frontal_area_m2": 0.52,
    },
    source_name="scraped_confirmed",
)

# ────────────────────────────────────────────────────────
# Yamaha (additional)
# ────────────────────────────────────────────────────────

YAMAHA_R1M_2015 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "YZF-R1M",
        "model_code": "RN49",
        "year_from": 2015,
        "year_to": 2023,
        "category": "sport",
        "displacement_cc": 998,
        "bore_mm": 79.0,
        "stroke_mm": 50.9,
        "compression_ratio": 13.0,
        "cylinders": 4,
        # 2026-12 litre-sport 195+ audit: was 200 hp / 113.0 Nm. Yamaha global news 4
        # Nov 2014 rates R1 and R1M alike: '147.1kW (200PS)/ 13,500r/min', '112.4N·m /
        # 11,500r/min'; moto-data the same. 147.1 kW = 197.3 hp.
        "peak_power_hp": 197.3,
        "peak_power_rpm": 13500,
        "peak_torque_nm": 112.4,
        "peak_torque_rpm": 11500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.857, 2.214, 1.789, 1.520, 1.360, 1.238],
        "front_sprocket": 17,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 183 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Total Motorcycle
        # (reprint of Yamaha US/Canada/UK-EU spec tables), 2015 YZF-R1M "Wet weight
        # (including full oil and fuel tank) 200 kg"
        # (https://www.totalmotorcycle.com/motorcycles/2015/2015-Yamaha-YZF-R1M). 2015
        # EU figure (US 443 lb, Canada 201 kg); the 2020 update was not checked.
        "wet_mass_kg": 200.0,
        "wheelbase_mm": 1405.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        "cd": 0.66,
        "frontal_area_m2": 0.44,
    },
    source_name="scraped_confirmed",
)

YAMAHA_MT09_2021 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "MT-09",
        "model_code": "RN69",
        "year_from": 2021,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 889,
        "bore_mm": 78.0,
        "stroke_mm": 62.1,
        "compression_ratio": 11.5,
        "cylinders": 3,
        "rated_power": {
            "kw": 87.5,
            "reads": [
                "motorcyclespecs MT-09 2021: '117.4 hp / 119PS / 87.5 kW @ 10000 rpm'",
                "Motorrad & Reisen MT-09 2021: '119 PS ( 88 kW ) bei 10.000 U/min' (119 PS = 87.5 kW)",
            ],
        },
        "peak_power_hp": 117.3,
        "peak_power_rpm": 10000,
        "peak_torque_nm": 93.0,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.846, 2.200, 1.741, 1.478, 1.304, 1.178],
        "front_sprocket": 16,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # Kerb weight: Total Motorcycle 2021 MT-09 page quoting Yamaha
        # EU/US/Canada specs prints "Wet weight (including full oil and fuel
        # tank) 189 kg". Replaces the 175 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 189.0,
        "wheelbase_mm": 1430.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.78,
        "frontal_area_m2": 0.54,
    },
    source_name="scraped_confirmed",
)

YAMAHA_MT07_2018 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "MT-07",
        "model_code": "RM30",
        "year_from": 2018,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 689,
        "bore_mm": 80.0,
        "stroke_mm": 68.6,
        "compression_ratio": 11.5,
        "cylinders": 2,
        "rated_power": {
            "kw": 55.0,
            "reads": [
                "Yamaha 2018 MT-07 factsheet (fi-FI): 'Maksimiteho 55.0kW (74.8PS) @ 9,000 rpm'",
                "Motorrad & Reisen MT-07 2018: '75 PS ( 55 kW ) bei 9.000 U/min'",
            ],
        },
        "peak_power_hp": 73.8,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 68.0,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.846, 2.133, 1.700, 1.450, 1.286, 1.160],
        "front_sprocket": 16,
        "rear_sprocket": 47,
        "chain_pitch": "520",
        # Kerb weight: Total Motorcycle 2018 MT-07 review page quoting Yamaha
        # EU/US/Canada specs prints "Wet weight (including full oil and fuel
        # tank) 182 kg". Replaces the 168 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 182.0,
        "wheelbase_mm": 1400.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.78,
        "frontal_area_m2": 0.52,
    },
    source_name="scraped_confirmed",
)

YAMAHA_R6_2017 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "YZF-R6",
        "model_code": "RJ27",
        "year_from": 2017,
        "year_to": 2022,
        "category": "sport",
        "displacement_cc": 599,
        "bore_mm": 67.0,
        "stroke_mm": 42.5,
        "compression_ratio": 13.1,
        "cylinders": 4,
        "rated_power": {
            "kw": 87.1,
            "reads": [
                "bikesales 2017 YZF-R6 launch review: 'Claimed maximum power: 116hp (87.1kW) at 14,500rpm'",
                "Motorrad & Reisen YZF-R6 2017: '118 PS ( 87 kW ) bei 14.500 U/min'",
            ],
        },
        "peak_power_hp": 116.8,
        "peak_power_rpm": 14500,
        "peak_torque_nm": 61.7,
        "peak_torque_rpm": 10500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.857, 2.133, 1.739, 1.478, 1.333, 1.208],
        "front_sprocket": 15,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # 2026-12 data audit: the 190.0 kg previously stored as dry mass is the
        # published kerb (wet, full tank) figure. Source:
        # Yamaha 190 kg wet (moto-data.net yzf-600-r6-2017: "Wet Weight 190 kg").
        "wet_mass_kg": 190.0,
        "wheelbase_mm": 1375.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.66,
        "frontal_area_m2": 0.4,
    },
    source_name="scraped_confirmed",
)

# ────────────────────────────────────────────────────────
# Honda (additional)
# ────────────────────────────────────────────────────────

HONDA_CBR1000RR_R_2020 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CBR1000RR-R Fireblade SP",
        "model_code": "SC82",
        "year_from": 2020,
        "year_to": 2023,  # EPOCH 2026-11-10: SC82 2020-2023; the 2024+ update is its own row
        "category": "sport",
        "displacement_cc": 999,
        "bore_mm": 81.0,
        "stroke_mm": 48.5,
        "compression_ratio": 13.5,
        "cylinders": 4,
        # 2026-12 litre-sport 195+ audit: was 217 (Honda's 217 PS). 160 kW @ 14,500 rpm,
        # 113 Nm @ 12,500 (Motorrad & Reisen '217 PS / 160 kW'; moto-data the same). 160
        # kW = 214.6 hp.
        "peak_power_hp": 214.6,
        "peak_power_rpm": 14500,
        "peak_torque_nm": 113.0,
        "peak_torque_rpm": 12500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.846, 2.125, 1.679, 1.375, 1.190, 1.043],
        "front_sprocket": 16,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # Kerb weight: American Honda press site (hondanews.com), 2021
        # CBR1000RR-R Fireblade SP Specifications prints "Curb Weight* 443 lbs.
        # *Includes all standard equipment, required fluids and full tank of
        # fuel—ready to ride". Replaces the 183 kg this entry stored as dry
        # mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 200.9,
        "wheelbase_mm": 1455.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        "cd": 0.62,
        "frontal_area_m2": 0.46,
        # 299 km/h limiter (scripts/topspeed_sweep.py: CBR1000RR 2020 = 299
        # "MCN" — the published figure IS the limiter on the SC82 RR-R)
        "speed_limiter_kmh": 299.0,
    },
    source_name="spec_sheet",
)

HONDA_CB1000R_2021 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CB1000R",
        "model_code": "SC80",
        "year_from": 2021,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 998,
        "bore_mm": 75.0,
        "stroke_mm": 56.5,
        "compression_ratio": 11.6,
        "cylinders": 4,
        "rated_power": {
            "kw": 107.0,
            "reads": [
                "Honda UK CB1000R Black Edition 2021 specifications: 'Max. Power Output 107kW @ 10,500rpm'",
                "1000PS CB 1000 R 2021: 'Engine power 145 HP' at '10,500 rpm' (1000PS prints PS as HP; 145 PS = 106.6 kW)",
            ],
        },
        "peak_power_hp": 143.5,
        "peak_power_rpm": 10500,
        "peak_torque_nm": 104.0,
        "peak_torque_rpm": 8250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.846, 2.125, 1.750, 1.500, 1.304, 1.148],
        "front_sprocket": 16,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 196 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: 1000PS model data,
        # Honda CB 1000 R 2021 "Kerb Weight (with ABS) 212 kg"
        # (https://www.1000ps.com/en-gb/model/3258/honda-cb-1000-r/2021). 1000PS lists
        # 212 kg for 2018-2024; Honda US gives 467 lb ready to ride for the 2021 Black
        # Edition.
        "wet_mass_kg": 212.0,
        "wheelbase_mm": 1455.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        "cd": 0.78,
        "frontal_area_m2": 0.52,
    },
    source_name="scraped_confirmed",
)

HONDA_CBR650R_2019 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CBR650R",
        "model_code": "RH03",
        "year_from": 2019,
        "year_to": 2024,
        "category": "sport",
        "displacement_cc": 649,
        "bore_mm": 67.0,
        "stroke_mm": 46.0,
        "compression_ratio": 11.6,
        "cylinders": 4,
        "rated_power": {
            "kw": 70.0,
            "reads": [
                "Honda Motor Europe 2019 CBR650R press kit: 'Max. Power Output 70kW @ 12,000rpm (95/1/EC)'",
                "Motorrad & Reisen CBR650R 2019: '95 PS ( 70 kW ) bei 12.000 U/min'",
            ],
        },
        "peak_power_hp": 93.9,
        "peak_power_rpm": 12000,
        "peak_torque_nm": 64.0,
        "peak_torque_rpm": 8500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.857, 2.200, 1.778, 1.520, 1.357, 1.240],
        "front_sprocket": 15,
        "rear_sprocket": 40,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 191 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Honda Motor Europe
        # press release (hondanews.eu), 2019 Honda CBR650R, 06 Nov 2018 "Kerb Weight |
        # 207kg"
        # (https://hondanews.eu/eu/cs/motorcycles/media/pressreleases/155724/2019-honda-cbr650r).
        # 2019 model; later model years are quoted at 208-209 kg.
        "wet_mass_kg": 207.0,
        "wheelbase_mm": 1450.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.68,
        "frontal_area_m2": 0.43,
    },
    source_name="scraped_confirmed",
)

# ────────────────────────────────────────────────────────
# BMW (additional)
# ────────────────────────────────────────────────────────

BMW_M1000RR_2021 = spec_from_dict(
    {
        "manufacturer": "BMW",
        "model_name": "M1000RR",
        "model_code": "K66",
        "year_from": 2021,
        "year_to": 2024,
        "category": "sport",
        "displacement_cc": 999,
        "bore_mm": 80.0,
        "stroke_mm": 49.7,
        "compression_ratio": 13.3,
        "cylinders": 4,
        # 2026-12 litre-sport 195+ audit: was 212 (BMW's 212 PS). 156 kW @ 14,500 rpm,
        # 113 Nm @ 11,000 (Cycle News 2021 first look; moto-data the same). The 2023
        # model kept 156 kW (motorradonline 2023: 'bleibt ... bei maximal 212 PS (156
        # kW)'). 156 kW = 209.2 hp.
        "peak_power_hp": 209.2,
        "peak_power_rpm": 14500,
        "peak_torque_nm": 113.0,
        "peak_torque_rpm": 11000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [
            2.640,
            2.176,
            1.800,
            1.560,
            1.400,
            1.280,
        ],  # K67 close-ratio; BMW M1000RR homologation 2021
        "front_sprocket": 17,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # Kerb weight: BMW Motorrad UK, M 1000 RR (2023) technical data prints
        # "Unladen weight, road ready, fully fuelled 193 kg (M Competition
        # Package 191.8 kg) 1)" plus 1.2 kg of fuel to fill the 16.5 L tank.
        # Replaces the 175 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 194.2,
        "wheelbase_mm": 1441.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        "cd": 0.62,
        "frontal_area_m2": 0.46,
    },
    source_name="spec_sheet",
)

BMW_S1000R_2021 = spec_from_dict(
    {
        "manufacturer": "BMW",
        "model_name": "S1000R",
        "model_code": "K63",
        "year_from": 2021,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 999,
        "bore_mm": 80.0,
        "stroke_mm": 49.7,
        "compression_ratio": 13.3,
        "cylinders": 4,
        # BMW rates the 2026 S 1000 R at 125 kW (BMW Australia technical data); this
        # row ends at 2024.
        "rated_power": {
            "kw": 121.0,
            "reads": [
                "Total Motorcycle 2021 S1000R, European table (BMW's): 'Max. output 121 kW (165 PS) at 11,000 rpm'",
                "Visordown 2021 S 1000 R spec table: '121 kW/165 hp at 11000 rpm'",
            ],
        },
        "peak_power_hp": 162.3,
        "peak_power_rpm": 11000,
        "peak_torque_nm": 114.0,
        "peak_torque_rpm": 9250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.640, 2.062, 1.667, 1.421, 1.259, 1.130],
        "front_sprocket": 17,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        "dry_mass_kg": 181.0,
        "wheelbase_mm": 1441.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        "cd": 0.76,
        "frontal_area_m2": 0.52,
    },
    source_name="scraped_confirmed",
)

# ────────────────────────────────────────────────────────
# Ducati (additional)
# ────────────────────────────────────────────────────────

DUCATI_PANIGALE_V2 = spec_from_dict(
    {
        "manufacturer": "Ducati",
        "model_name": "Panigale V2",
        "model_code": "H9C",
        "year_from": 2020,
        "year_to": 2024,
        "category": "sport",
        "displacement_cc": 955,
        "bore_mm": 100.0,
        "stroke_mm": 60.8,
        "compression_ratio": 12.5,
        "cylinders": 2,
        "rated_power": {
            "kw": 114.0,
            "reads": [
                "motorcyclespecs Panigale V2 2020: '114 kW / 155 hp @ 10750 rpm'",
                "Motorrad & Reisen Panigale V2 2021-2024: '155 PS ( 114 kW ) bei 10.750 U/min' (its 2020 block prints 113,1 kW)",
            ],
        },
        "peak_power_hp": 152.9,
        "peak_power_rpm": 10750,
        "peak_torque_nm": 104.0,
        "peak_torque_rpm": 9000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.214, 1.714, 1.400, 1.200, 1.069, 0.964],
        "front_sprocket": 15,
        "rear_sprocket": 38,
        "chain_pitch": "525",
        # Kerb weight: Motorcycle.com spec database, 2020 Ducati Panigale V2
        # prints "Wet Weight (lbs/kg) 441 / 200". Replaces the 176 kg this
        # entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 200.0,
        "wheelbase_mm": 1431.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/60ZR17",
        "cd": 0.62,
        "frontal_area_m2": 0.44,
    },
    source_name="spec_sheet",
)

DUCATI_STREETFIGHTER_V4 = spec_from_dict(
    {
        "manufacturer": "Ducati",
        "model_name": "Streetfighter V4",
        "model_code": "HD",
        "year_from": 2020,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 1103,
        "bore_mm": 81.0,
        "stroke_mm": 53.5,
        "compression_ratio": 14.0,
        "cylinders": 4,
        # 2026-12 litre-sport 195+ audit: was 208 hp, torque @ 8,750. 153 kW (208 CV) @
        # 12,750 rpm, 123 Nm @ 11,500 (MCNews ?p=284980; moto-data the same). 153 kW =
        # 205.2 hp.
        "peak_power_hp": 205.2,
        "peak_power_rpm": 12750,
        "peak_torque_nm": 123.0,
        "peak_torque_rpm": 11500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.353, 1.765, 1.350, 1.087, 0.958, 0.885],
        "front_sprocket": 15,
        "rear_sprocket": 38,
        "chain_pitch": "525",
        # Kerb weight: Total Motorcycle 2020 Ducati Streetfighter V4 guide
        # (reprints Ducati spec sheet) prints "Kerb weight* 201 kg (443 lb)"
        # plus 1.2 kg of fuel to fill the 16 L tank. Replaces the 178 kg this
        # entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 202.2,
        "wheelbase_mm": 1488.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/60ZR17",
        "cd": 0.75,
        "frontal_area_m2": 0.52,
    },
    source_name="spec_sheet",
)

DUCATI_MONSTER_1200 = spec_from_dict(
    {
        "manufacturer": "Ducati",
        "model_name": "Monster 1200",
        "model_code": "M9",
        "year_from": 2014,
        "year_to": 2016,
        "category": "naked",
        "displacement_cc": 1198,
        "bore_mm": 106.0,
        "stroke_mm": 67.9,
        "compression_ratio": 11.5,
        "cylinders": 2,
        # Ducati's 2014-2016 rating for the base bike (reports/rated_power_2026_12.md
        # section 13): 135 PS (99 kW) at 8,750 rpm and 118 Nm at 7,250. The
        # row carried the 2017 bike's 150 hp; the 2017 update is its own row.
        "rated_power": {
            "kw": 99.0,
            "reads": [
                "Motorrad & Reisen datenbank Monster 1200 2014: '135 PS ( 99 kW ) bei 8.750 U/min', '118 Nm bei 7.250 U/min'",
                "Le Repaire des Motards Monster 1200: '135 cv a 8.750 tr/min' (99.3 kW, 0.3 % from 99), '118 Nm a 7.250 tr/min'",
            ],
        },
        "peak_power_hp": 132.8,
        "peak_power_rpm": 8750,
        "peak_torque_nm": 118.0,
        "peak_torque_rpm": 7250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.466, 1.867, 1.545, 1.333, 1.185, 1.065],
        "front_sprocket": 15,
        "rear_sprocket": 38,
        "chain_pitch": "525",
        # Measured kerb weight: Sport Rider put its Monster 1200 S '14 test bike
        # (issue 7/14) on a scale with a full tank, 475 lb. Replaces the 166 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 215.5,
        "wheelbase_mm": 1468.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/55ZR17",
        "cd": 0.78,
        "frontal_area_m2": 0.52,
    },
    source_name="scraped_confirmed",
)

DUCATI_MONSTER_1200_2017 = spec_from_dict(
    {
        "manufacturer": "Ducati",
        "model_name": "Monster 1200",
        "model_code": "M9-2017",
        "year_from": 2017,
        "year_to": 2021,
        "category": "naked",
        "displacement_cc": 1198,
        "bore_mm": 106.0,
        "stroke_mm": 67.9,
        "compression_ratio": 11.5,
        "cylinders": 2,
        # The 2017 Euro 4 update (reports/rated_power_2026_12.md section 13):
        # 150 hp (110.3 kW) at 9,250 rpm and 126.2 Nm at 7,750 for the 1200 and
        # 1200 S alike. Ducati also prints 108 kW (147 hp) and 124 Nm, the
        # figures MotoStatz quotes for its test bike, for years not found.
        # Gearing and chassis figures are the 2014 bike's.
        "rated_power": {
            "kw": 110.3,
            "reads": [
                "Ducati Monster 1200 / 1200 S specifications (ducati.com): '110.3 kW (150 hp) @ 9,250 rpm', '126.2 Nm (93.1 lb-ft) @ 7,750 rpm'",
                "Motorrad & Reisen datenbank Monster 1200 2019: '150 PS ( 109,5 kW ) bei 9.250 U/min' (0.7 % from 110.3), '126 Nm bei 7.750 U/min'",
            ],
        },
        "peak_power_hp": 147.9,
        "peak_power_rpm": 9250,
        "peak_torque_nm": 126.2,
        "peak_torque_rpm": 7750,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.466, 1.867, 1.545, 1.333, 1.185, 1.065],
        "front_sprocket": 15,
        "rear_sprocket": 38,
        "chain_pitch": "525",
        # Ducati's 2017 Monster 1200 S wet weight, 211 kg: motorcycle.com's 2017
        # Monster 1200 S specifications ('Wet Weight 465.2 lbs / 211 kg') and
        # Le Repaire des Motards' 2017 launch article ('209 kg (211 kilos)',
        # the 1200 and the 1200 S).
        "wet_mass_kg": 211.0,
        "wheelbase_mm": 1468.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/55ZR17",
        "cd": 0.78,
        "frontal_area_m2": 0.52,
    },
    source_name="scraped_confirmed",
)

# ────────────────────────────────────────────────────────
# KTM (additional)
# ────────────────────────────────────────────────────────

KTM_1290_SUPERDUKE_R = spec_from_dict(
    {
        "manufacturer": "KTM",
        "model_name": "1290 Super Duke R",
        "model_code": "EVO",
        "year_from": 2022,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 1301,
        "bore_mm": 108.0,
        "stroke_mm": 71.0,
        "compression_ratio": 13.6,
        "cylinders": 2,
        # Rating: "180 PS ( 132 kW ) bei 9.500 U/min", "140 Nm bei 8.000 U/min"
        # (Motorrad & Reisen, Baujahr 2021-2022). 132 kW = 177.0 hp; the entry
        # carried the PS figure at 9,000 rpm, which put 142.4 Nm at the power
        # peak, above its own peak torque (reports/engine_ratings_2026_12.md).
        "peak_power_hp": 177.0,
        "peak_power_rpm": 9500,
        "peak_torque_nm": 140.0,
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.500, 1.857, 1.538, 1.300, 1.148, 1.000],
        "front_sprocket": 17,
        "rear_sprocket": 41,
        "chain_pitch": "525",
        # Kerb weight: Rider Magazine, 2022 KTM 1290 Super Duke R Evo road test
        # spec box prints "Wet Weight: 466 lbs.". Replaces the 175 kg this
        # entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 211.4,
        "wheelbase_mm": 1487.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/55ZR17",
        "cd": 0.73,
        "frontal_area_m2": 0.54,
    },
    source_name="scraped_confirmed",
)

KTM_890_DUKE_R = spec_from_dict(
    {
        "manufacturer": "KTM",
        "model_name": "890 Duke R",
        "model_code": "890DR",
        "year_from": 2020,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 889,
        "bore_mm": 90.0,
        "stroke_mm": 70.0,
        "compression_ratio": 13.5,
        "cylinders": 2,
        # motorcyclespecs prints 99 Nm at 7,750 rpm; the stored 7,250 is left for
        # the rated-rpm pass.
        "rated_power": {
            "kw": 89.0,
            "reads": [
                "Bennetts 890 Duke R: '89 kW (119 bhp) @ 9,250 rpm'",
                "Motorrad & Reisen 890 Duke R 2020: '121 PS ( 89 kW ) bei 9.250 U/min'",
                "motorcyclespecs 890 Duke R 2020: '89 kW / 119 hp @ 9250 rpm'",
            ],
        },
        "peak_power_hp": 119.3,
        "peak_power_rpm": 9250,
        "peak_torque_nm": 99.0,
        "peak_torque_rpm": 7250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.538, 1.933, 1.600, 1.381, 1.238, 1.130],
        "front_sprocket": 16,
        "rear_sprocket": 42,
        "chain_pitch": "520",
        # Kerb weight: Cycle World, 2020 KTM 890 Duke R buyer's guide (tested
        # specifications) prints "Wet Weight: 406 lb.". Replaces the 169 kg
        # this entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 184.2,
        "wheelbase_mm": 1447.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.75,
        "frontal_area_m2": 0.52,
    },
    source_name="scraped_confirmed",
)

# ── KTM 390 Duke (2023-2024) — REMOVED 2026-12-16 (duplicate) ──────────────
# This entry was the 373 cc Duke 390 entered twice: 373 cc, 89 x 60 mm,
# KTM's 2018 owner's manual gearing and Rider Magazine's 2018 kerb weight,
# under the name "390 Duke" and the years 2023-2024. The 2023 bike is the
# last year of the "Duke 390" 2017-2023 entry; the 2024 bike is the 399 cc
# third generation ("390 Duke Gen 3", 2024-2026). It carried 46 hp, which
# no KTM figure for the 373 cc engine prints (32 kW, 42.9 hp). The catalog
# rating check flagged the two rows as overlapping with conflicting ratings
# (scripts/check_engine_ratings.py). No test scored on it.
# scripts/patch_2026_12_16_duplicate_rows.py removes the database row.
# reports/engine_ratings_2026_12.md, section 10.

# ────────────────────────────────────────────────────────
# Triumph
# ────────────────────────────────────────────────────────

TRIUMPH_SPEED_TRIPLE_1200_RS = spec_from_dict(
    {
        "manufacturer": "Triumph",
        "model_name": "Speed Triple 1200 RS",
        "model_code": "T509",
        "year_from": 2021,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 1160,
        "bore_mm": 90.0,
        "stroke_mm": 60.8,
        "compression_ratio": 13.2,
        "cylinders": 3,
        "peak_power_hp": 177.0,
        "peak_power_rpm": 10750,
        "peak_torque_nm": 125.0,
        "peak_torque_rpm": 9000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.615, 2.000, 1.636, 1.375, 1.182, 1.040],
        "front_sprocket": 16,
        "rear_sprocket": 41,
        "chain_pitch": "520",
        # Kerb weight: Bennetts BikeSocial, new Triumph Speed Triple 1200 RS
        # 2021 (launch news with maker spec table) prints "Wet weight 198kg
        # (437 lb)". Replaces the 183 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 198.0,
        "wheelbase_mm": 1443.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        "cd": 0.74,
        "frontal_area_m2": 0.53,
    },
    source_name="scraped_confirmed",
)

TRIUMPH_STREET_TRIPLE_765_RS = spec_from_dict(
    {
        "manufacturer": "Triumph",
        "model_name": "Street Triple 765 RS",
        "model_code": "L67LT",
        "year_from": 2020,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 765,
        "bore_mm": 78.8,
        "stroke_mm": 52.3,
        "compression_ratio": 12.6,
        "cylinders": 3,
        "rated_power": {
            "kw": 90.5,
            "reads": [
                "Triumph media kit 2020 Street Triple RS: 'Max power 123PS / 121.36 BHP (90.5kW) @11750rpm'",
                "motorcyclespecs Street Triple RS 2020: '121.3 hp / 123 PS / 90 kW @ 11,750 rpm' (within 0.6 %)",
            ],
        },
        "peak_power_hp": 121.4,
        "peak_power_rpm": 11700,
        "peak_torque_nm": 79.0,
        "peak_torque_rpm": 9350,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.692, 2.000, 1.619, 1.371, 1.200, 1.059],
        "front_sprocket": 16,
        "rear_sprocket": 47,
        "chain_pitch": "520",
        "dry_mass_kg": 166.0,
        "wheelbase_mm": 1399.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.76,
        "frontal_area_m2": 0.5,
    },
    source_name="scraped_confirmed",
)

TRIUMPH_DAYTONA_675 = spec_from_dict(
    {
        "manufacturer": "Triumph",
        "model_name": "Daytona 675",
        "model_code": "D67",
        "year_from": 2013,
        "year_to": 2017,
        "category": "sport",
        "displacement_cc": 675,
        "bore_mm": 74.0,
        "stroke_mm": 52.3,
        "compression_ratio": 12.65,
        "cylinders": 3,
        "rated_power": {
            "kw": 94.0,
            "reads": [
                "moto-data Daytona 675 2013: '94 kW / 126 hp @ 12500rpm'",
                "Motorrad & Reisen Daytona 675 2013: '128 PS ( 93,4 kW ) bei 12.500 U/min' (128 PS = 94.1 kW; its kW within 0.6 %)",
            ],
        },
        "peak_power_hp": 126.1,
        "peak_power_rpm": 12500,
        "peak_torque_nm": 72.0,
        "peak_torque_rpm": 11700,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.615, 1.955, 1.600, 1.367, 1.200, 1.087],
        "front_sprocket": 16,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # Measured kerb weight: Sport Rider put its Daytona 675R ('13) test
        # bike (issue 8/13) on a scale with a full tank, 420 lb. The Daytona
        # 675R, the only 2013-2017 Daytona 675 the magazine weighed; the R
        # differs in suspension and brakes. Replaces the 175 kg this entry
        # stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 190.5,
        "wheelbase_mm": 1372.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.68,
        "frontal_area_m2": 0.43,
    },
    source_name="scraped_confirmed",
)

# ────────────────────────────────────────────────────────
# MV Agusta
# ────────────────────────────────────────────────────────

MV_AGUSTA_BRUTALE_1000_RR = spec_from_dict(
    {
        "manufacturer": "MV Agusta",
        "model_name": "Brutale 1000 RR",
        "model_code": "B1000RR",
        "year_from": 2019,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 998,
        "bore_mm": 79.0,
        "stroke_mm": 50.9,
        "compression_ratio": 13.3,
        "cylinders": 4,
        # 2026-12 litre-sport 195+ audit: was 208 hp @ 13,450. MV Agusta Brutale 1000 RR
        # MY21/22 and MY24 sheets '153,0 kW (208 hp) at 13.000 r.p.m.', '116,5 Nm at
        # 11.000'; moto-data 2020 and Cycle News 2020 the same. 153 kW = 205.2 hp.
        "peak_power_hp": 205.2,
        "peak_power_rpm": 13000,
        "peak_torque_nm": 116.5,
        "peak_torque_rpm": 11000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.615, 2.062, 1.700, 1.450, 1.280, 1.150],
        "front_sprocket": 16,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # Kerb weight: MV Agusta, Brutale 1000 RR MY24 technical sheet (PDF)
        # prints "Mass in running order (without fuel) 203 kg (447.54 lbs.)"
        # plus 11.8 kg of fuel to fill the 16 L tank. Replaces the 186 kg this
        # entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 214.8,
        "wheelbase_mm": 1415.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/55ZR17",
        "cd": 0.75,
        "frontal_area_m2": 0.51,
    },
    source_name="scraped_confirmed",
)

# ────────────────────────────────────────────────────────
# Aprilia (additional)
# ────────────────────────────────────────────────────────

APRILIA_TUONO_V4_1100 = spec_from_dict(
    {
        "manufacturer": "Aprilia",
        "model_name": "Tuono V4 1100",
        "model_code": "RR",
        "year_from": 2021,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 1077,
        "bore_mm": 81.0,
        "stroke_mm": 52.3,
        "compression_ratio": 13.6,
        "cylinders": 4,
        # Rated rpm is printed as 11,000 (motofichas), 11,300 (Motorrad & Reisen) and
        # 11,350 (motorcyclespecs, motorcycle.com); the stored 11,000 is left for the
        # rated-rpm pass.
        "rated_power": {
            "kw": 128.7,
            "reads": [
                "motofichas Tuono V4 2021-2024: 'Potencia máxima declarada 175 CV (128,71 kW) a 11.000 rpm'",
                "motorcyclespecs Tuono V4 1100 2021: '129 kW / 175 hp @ 11350 rpm' (within 0.3 %)",
            ],
        },
        "peak_power_hp": 172.6,
        "peak_power_rpm": 11000,
        "peak_torque_nm": 121.0,
        "peak_torque_rpm": 9000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.615, 1.937, 1.600, 1.380, 1.238, 1.130],
        "front_sprocket": 15,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # Kerb weight: Motorcycle.com spec database, 2021 Aprilia Tuono V4 1100
        # (base) prints "Wet Weight (lbs/kg) 461 / 209". Replaces the 184 kg
        # this entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 209.0,
        "wheelbase_mm": 1445.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/55ZR17",
        "cd": 0.74,
        "frontal_area_m2": 0.52,
    },
    source_name="scraped_confirmed",
)

# ────────────────────────────────────────────────────────
# Suzuki (additional)
# ────────────────────────────────────────────────────────

SUZUKI_GSX_S1000_2021 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "GSX-S1000",
        "model_code": "GSX-S10",
        "year_from": 2021,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 999,
        # 2026-12 engine-platform pass: bore and stroke were the GSX-R1000 L7's (76.0 x 55.1).
        # Suzuki prints 73.4 x 59.0 mm (suzukicycles.com 2025 GSX-S1000 spec page; globalsuzuki
        # digital archive lists the 2021 GSX-S1000 at 73.4 x 59.0). Read twice.
        "bore_mm": 73.4,
        "stroke_mm": 59.0,
        "compression_ratio": 12.0,
        "cylinders": 4,
        "rated_power": {
            "kw": 112.0,
            "reads": [
                "Suzuki global news 26 Apr 2021, GSX-S1000 European specification: 'Maximum output 112kW/11,000rpm'",
                "motorradonline GSX-S 1000 (2021): '152 PS bei 11.000/min'",
            ],
        },
        "peak_power_hp": 150.2,
        "peak_power_rpm": 11000,
        "peak_torque_nm": 106.0,
        "peak_torque_rpm": 9250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.588, 2.095, 1.733, 1.500, 1.370, 1.241],
        "front_sprocket": 17,
        "rear_sprocket": 44,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 197 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Suzuki Motor USA
        # (suzukicycles.com) 2022 GSX-S1000 spec page "Curb Weight 214 kg (472 lb.)"
        # (https://suzukicycles.com/street/2020/gsx-s1000). 2022 US figure.
        "wet_mass_kg": 214.0,
        "wheelbase_mm": 1460.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.75,
        "frontal_area_m2": 0.48,
    },
    source_name="scraped_confirmed",
)

# ────────────────────────────────────────────────────────
# Royal Enfield
# ────────────────────────────────────────────────────────

# EPOCH 2026-11-10 (duplicate adjudication): the second Continental GT 650 entry (2020-2024, F16/R43)
# that lived here described the SAME motorcycle as ROYAL_ENFIELD_CONTINENTAL_GT_650_2018
# below and was removed. The surviving row is the later, source-cited one (geometry
# adjudicated 2026-08-08); it takes this row's dry-convention mass (182 kg). See
# reports/session_2026_11_10_epoch.md.


# EPOCH 2026-11-10 (duplicate adjudication): the second Interceptor 650 entry (2020-2024, F16/R46) was
# removed for the same reason; ROYAL_ENFIELD_INTERCEPTOR_650_2018 is the single row and
# takes this row's dry-convention mass (181 kg).


# EPOCH 2026-11-10 (duplicate adjudication): the first Super Meteor 650 entry (2023-2024, 140/70-17
# rear) was removed; ROYAL_ENFIELD_SUPER_METEOR_650_2023 in known_bikes_extended.py (the
# later, source-cited entry, 2023-2026) is the single row.


# ────────────────────────────────────────────────────────
# Indian small-displacement (popular at Indian drag events)
# ────────────────────────────────────────────────────────

TVS_APACHE_RR310 = spec_from_dict(
    {
        "manufacturer": "TVS",
        "model_name": "Apache RR 310",
        "model_code": "RR310",
        "year_from": 2018,
        "year_to": 2024,
        "category": "sport",
        "displacement_cc": 312,
        "bore_mm": 70.0,
        "stroke_mm": 81.0,
        "compression_ratio": 12.35,
        "cylinders": 1,
        "peak_power_hp": 34.0,
        "peak_power_rpm": 9700,
        "peak_torque_nm": 27.3,
        "peak_torque_rpm": 7700,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [3.166, 2.294, 1.762, 1.440, 1.217, 1.055],
        "front_sprocket": 14,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        "dry_mass_kg": 159.0,
        "wheelbase_mm": 1350.0,
        "front_tire_size": "110/70R17",
        "rear_tire_size": "150/60R17",
        "cd": 0.72,
        "frontal_area_m2": 0.4,
    },
    source_name="spec_sheet",
)

BAJAJ_DOMINAR_400 = spec_from_dict(
    {
        "manufacturer": "Bajaj",
        "model_name": "Dominar 400",
        "model_code": "D400",
        "year_from": 2019,
        "year_to": 2024,
        "category": "sport",
        "displacement_cc": 373,
        "bore_mm": 89.0,
        "stroke_mm": 60.0,
        "compression_ratio": 12.0,
        "cylinders": 1,
        "peak_power_hp": 40.0,
        "peak_power_rpm": 8800,
        "peak_torque_nm": 35.0,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.833, 2.062, 1.571, 1.304, 1.111, 0.958],
        "front_sprocket": 14,
        "rear_sprocket": 44,
        "chain_pitch": "520",
        "dry_mass_kg": 167.0,
        "wheelbase_mm": 1453.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "150/60-17",
        "cd": 0.76,
        "frontal_area_m2": 0.48,
    },
    source_name="spec_sheet",
)

KAWASAKI_NINJA_650 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Ninja 650",
        "model_code": "ER650H",
        "year_from": 2020,
        "year_to": 2024,
        "category": "sport",
        "displacement_cc": 649,
        "bore_mm": 83.0,
        "stroke_mm": 60.0,
        "compression_ratio": 10.8,
        "cylinders": 2,
        "rated_power": {
            "kw": 50.2,
            "reads": [
                "motorcyclespecs Ninja 650 KRT 2022 (same engine): '50.2 kW / 67.3 hp @ 8,500 rpm'",
                "Motorrad & Reisen Ninja 650 2020: '68 PS ( 50 kW ) bei 8.000 U/min' (within 0.4 %)",
            ],
        },
        "peak_power_hp": 67.3,
        "peak_power_rpm": 8000,
        "peak_torque_nm": 65.7,
        "peak_torque_rpm": 6700,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # April 22, 2026: corrected per Kawasaki ER650H service manual.
        # Old ratios [2.933, 2.200, 1.755, 1.476, 1.296, 1.148] had 6th > 1
        # (not overdriven) and F14/R43 — both wrong. Real ER650 box is
        # fully overdriven and runs F15/R46.
        "gear_ratios": [2.438, 1.714, 1.333, 1.111, 0.966, 0.852],
        "front_sprocket": 15,
        "rear_sprocket": 46,
        "chain_pitch": "520",
        # Kerb weight: webBikeWorld 2020 Kawasaki Ninja 650 (USA) model
        # overview, spec table prints "Curb Weight | 423 lbs (192 kg)".
        # Replaces the 178 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 192.0,
        "wheelbase_mm": 1410.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "160/60ZR17",
        "cd": 0.7,
        "frontal_area_m2": 0.42,
    },
    source_name="scraped_confirmed",
)

# ────────────────────────────────────────────────────────
# Historic generation fills — drag-racing competitive bikes
# ────────────────────────────────────────────────────────

# Suzuki GSX-R 1000 K1/K2 (2001-02) — first-gen litre bike, sub-11s potential
SUZUKI_GSXR1000_K1 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "GSX-R 1000",
        "model_code": "K1",
        "year_from": 2001,
        "year_to": 2002,
        "category": "sport",
        "displacement_cc": 999,
        "bore_mm": 73.4,
        "stroke_mm": 59.0,
        "compression_ratio": 11.5,
        "cylinders": 4,
        "rated_power": {
            "kw": 117.7,
            "reads": [
                "Suzuki digital archive GSX-R1000 2001: 'Maximum power 117.7kW(160PS) / 10,800rpm'",
                "motorcyclespecs GSX-R1000 2001: '118 kW / 160 hp @ 10800 rpm'",
            ],
        },
        "peak_power_hp": 157.8,
        "peak_power_rpm": 11000,
        "peak_torque_nm": 111.0,
        "peak_torque_rpm": 9000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.562, 1.947, 1.565, 1.350, 1.238, 1.130],
        "front_sprocket": 17,
        "rear_sprocket": 44,
        "chain_pitch": "530",
        # Measured kerb weight: Sport Rider put its GSX-R1000 '01 test bike
        # (issue 6/01, 12/01) on a scale with a full tank, 437 lb. Replaces the 170 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 198.2,
        "wheelbase_mm": 1390.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.7,
        "frontal_area_m2": 0.45,
    },
    source_name="scraped_confirmed",
)

# Suzuki GSX-R 1000 K3/K4 (2003-04) — revised airbox, more top-end
SUZUKI_GSXR1000_K3 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "GSX-R 1000",
        "model_code": "K3",
        "year_from": 2003,
        "year_to": 2004,
        "category": "sport",
        "displacement_cc": 999,
        "bore_mm": 73.4,
        "stroke_mm": 59.0,
        "compression_ratio": 11.8,
        "cylinders": 4,
        "rated_power": {
            "kw": 120.6,
            "reads": [
                "Suzuki digital archive GSX-R1000 2003: 'Maximum power 120.6kW(164PS) / 10,800rpm'",
                "Motorrad & Reisen GSX-R1000 2003: '164 PS ( 119,7 kW ) bei 10.800 U/min' (within 1 %)",
            ],
        },
        "peak_power_hp": 161.7,
        "peak_power_rpm": 11200,
        "peak_torque_nm": 114.0,
        "peak_torque_rpm": 9200,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.562, 1.947, 1.565, 1.350, 1.238, 1.130],
        "front_sprocket": 17,
        "rear_sprocket": 43,
        "chain_pitch": "530",
        # Measured kerb weight: Sport Rider put its GSX-R1000 '03 test bike
        # (issue 8/03, 12/03) on a scale with a full tank, 442 lb. Replaces the 166 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 200.5,
        "wheelbase_mm": 1395.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.7,
        "frontal_area_m2": 0.45,
    },
    source_name="scraped_confirmed",
)

# Suzuki GSX-R 1000 K7/K8 (2007-08) — track-biased revision, lighter frame
SUZUKI_GSXR1000_K7 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "GSX-R 1000",
        "model_code": "K7",
        "year_from": 2007,
        "year_to": 2008,
        "category": "sport",
        "displacement_cc": 999,
        "bore_mm": 73.4,
        "stroke_mm": 59.0,
        "compression_ratio": 12.5,
        "cylinders": 4,
        "rated_power": {
            "kw": 136.0,
            "reads": [
                "Suzuki digital archive GSX-R1000 2007: 'Maximum power 136kW(185PS) / 12,000rpm'",
                "Motorrad & Reisen GSX-R1000 2007: '185 PS ( 136 kW )'",
            ],
        },
        "peak_power_hp": 182.4,
        "peak_power_rpm": 11250,
        "peak_torque_nm": 115.0,
        "peak_torque_rpm": 9500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.562, 1.947, 1.565, 1.350, 1.238, 1.130],
        "front_sprocket": 17,
        "rear_sprocket": 42,
        "chain_pitch": "530",
        # Measured kerb weight: Sport Rider put its GSX-R1000'07 test bike
        # (issue 7/07) on a scale with a full tank, 471 lb. Replaces the 166 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 213.6,
        "wheelbase_mm": 1395.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        "cd": 0.7,
        "frontal_area_m2": 0.45,
    },
    source_name="scraped_confirmed",
)

# Suzuki TL1000R (1998-2003) — 996cc V-twin, underrated drag weapon
SUZUKI_TL1000R = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "TL1000R",
        "model_code": "TL1000R",
        "year_from": 1998,
        "year_to": 2003,
        "category": "sport",
        "displacement_cc": 996,
        "bore_mm": 98.0,
        "stroke_mm": 66.0,
        "compression_ratio": 11.3,
        "cylinders": 2,
        # Suzuki's digital archive prints 68.4 kW (93 PS) at 8,500 rpm, the
        # Japanese-market bike. Both reads print 106 Nm at 7,500 rpm; the stored
        # 110 Nm at 7,000 rpm is left for the rated-rpm pass.
        "rated_power": {
            "kw": 99.3,
            "reads": [
                "Motorrad & Reisen TL 1000 R 1998: '135 PS ( 99,3 kW ) bei 9.500 U/min'",
                "motorcyclespecs TL1000R 1998-99: '98.4 kW / 135 hp @ 9500 rpm' (within 0.9 %)",
            ],
        },
        "peak_power_hp": 133.2,
        "peak_power_rpm": 9500,
        "peak_torque_nm": 110.0,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.533, 1.867, 1.524, 1.304, 1.178, 1.074],
        "front_sprocket": 16,
        "rear_sprocket": 40,
        "chain_pitch": "530",
        # Measured kerb weight: Sport Rider put its TL1000R '98 test bike
        # (issue 10/98) on a scale with a full tank, 505 lb. Replaces the 198 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 229.1,
        "wheelbase_mm": 1420.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.7,
        "frontal_area_m2": 0.46,
    },
    source_name="spec_sheet",
)

# Yamaha R1 2nd gen (2002-03) — 150 hp, class-competitive
YAMAHA_R1_2002 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "YZF-R1",
        "model_code": "5PW",
        "year_from": 2002,
        "year_to": 2003,
        "category": "sport",
        "displacement_cc": 998,
        "bore_mm": 74.0,
        "stroke_mm": 58.0,
        "compression_ratio": 11.8,
        "cylinders": 4,
        "rated_power": {
            "kw": 111.8,
            "reads": [
                "Yamaha Motor global news 18 Sep 2001, 2002 YZF-R1 (Italian spec): 'Maximum power 111.8kW (152 hp) @ 10,500rpm'",
                "Motorrad & Reisen YZF-R1 2002: '152 PS ( 110,9 kW ) bei 10.500 U/min' (within 1 %)",
            ],
        },
        "peak_power_hp": 149.9,
        "peak_power_rpm": 10500,
        "peak_torque_nm": 108.0,
        "peak_torque_rpm": 8500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.533, 1.888, 1.524, 1.304, 1.178, 1.074],
        "front_sprocket": 17,
        "rear_sprocket": 45,
        "chain_pitch": "530",
        # Measured kerb weight: Sport Rider put its YZF-R1 '02 test bike
        # (issue 8/02) on a scale with a full tank, 438 lb. Replaces the 172 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 198.7,
        "wheelbase_mm": 1395.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.68,
        "frontal_area_m2": 0.44,
    },
    source_name="spec_sheet",
)

# Yamaha R1 3rd gen (2004-06) — 172 hp, revised 77mm bore
YAMAHA_R1_2004 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "YZF-R1",
        "model_code": "5VY",
        "year_from": 2004,
        "year_to": 2006,
        "category": "sport",
        "displacement_cc": 998,
        "bore_mm": 77.0,
        "stroke_mm": 53.6,
        "compression_ratio": 12.4,
        "cylinders": 4,
        "rated_power": {
            "kw": 126.4,
            "reads": [
                "Yamaha Motor global news 22 Oct 2003 (Tokyo show), 2004 European YZF-R1: '126.4kW(172PS)/12,500rpm(without direct air induction)'",
                "motorcyclespecs R1 2004: '171.3 hp / 126 kW @ 12500 rpm' (text: 180 HP with forced air intake)",
            ],
        },
        "peak_power_hp": 169.5,
        "peak_power_rpm": 11750,
        "peak_torque_nm": 113.0,
        "peak_torque_rpm": 10000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.533, 1.888, 1.524, 1.304, 1.178, 1.074],
        "front_sprocket": 17,
        "rear_sprocket": 45,
        "chain_pitch": "530",
        # Measured kerb weight: Sport Rider put its YZF-R1 '04 test bike
        # (issue 6/04) on a scale with a full tank, 450 lb. Replaces the 172 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 204.1,
        "wheelbase_mm": 1395.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.68,
        "frontal_area_m2": 0.44,
    },
    source_name="spec_sheet",
)

# Yamaha R1 4th gen (2007-08) — 180 hp, lighter frame
YAMAHA_R1_2007 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "YZF-R1",
        "model_code": "4C8",
        "year_from": 2007,
        "year_to": 2008,
        "category": "sport",
        "displacement_cc": 998,
        "bore_mm": 77.0,
        "stroke_mm": 53.6,
        "compression_ratio": 12.7,
        "cylinders": 4,
        "rated_power": {
            "kw": 132.4,
            "reads": [
                "Yamaha Motor global news 10 Oct 2006, 2007 European YZF-R1: '132.4kW(180 PS) / 12,500rpm (without ram air)'",
                "motorcyclespecs R1 2007: 'Max Power 132.4 kW / 180 hp @ 12500 rpm'; ram air '139.0 kW / 189 hp'",
            ],
        },
        "peak_power_hp": 177.5,
        "peak_power_rpm": 12500,
        "peak_torque_nm": 115.3,
        "peak_torque_rpm": 10000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.533, 1.888, 1.524, 1.304, 1.178, 1.074],
        "front_sprocket": 17,
        "rear_sprocket": 45,
        "chain_pitch": "530",
        "dry_mass_kg": 177.0,
        "wheelbase_mm": 1415.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        "cd": 0.72,
        "frontal_area_m2": 0.44,
    },
    source_name="spec_sheet",
)

# Yamaha R1 5th gen (2009-14) — crossplane crank, iconic feel, ~182 hp
YAMAHA_R1_2009 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "YZF-R1",
        "model_code": "1KB",
        "year_from": 2009,
        "year_to": 2014,
        "category": "sport",
        "displacement_cc": 998,
        "bore_mm": 78.0,
        "stroke_mm": 52.2,
        "compression_ratio": 12.7,
        "cylinders": 4,
        "rated_power": {
            "kw": 133.9,
            "reads": [
                "Yamaha Motor global news 9 Sep 2008, 2009 European YZF-R1: '133.9kW (182PS) / 12,500r/min'",
                "motorcyclespecs R1 2009: '133.9 kW / 182 hp @ 12500 rpm'",
            ],
        },
        "peak_power_hp": 179.6,
        "peak_power_rpm": 12500,
        "peak_torque_nm": 115.5,
        "peak_torque_rpm": 10000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.533, 1.888, 1.524, 1.304, 1.178, 1.074],
        "front_sprocket": 17,
        "rear_sprocket": 45,
        "chain_pitch": "530",
        # Measured kerb weight: Sport Rider put its YZF-R1 '09 test bike
        # (issue 7/09, 8/09) on a scale with a full tank, 477 lb. Replaces the 177 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 216.4,
        "wheelbase_mm": 1415.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        "cd": 0.66,
        "frontal_area_m2": 0.44,
    },
    source_name="spec_sheet",
)

# Honda CBR1000RR SC59 (2008-12) — 178 hp, strong drag track record
HONDA_CBR1000RR_2008 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CBR1000RR",
        "model_code": "SC59",
        "year_from": 2008,
        "year_to": 2012,
        "category": "sport",
        "displacement_cc": 999,
        "bore_mm": 76.0,
        "stroke_mm": 55.1,
        "compression_ratio": 12.3,
        "cylinders": 4,
        "rated_power": {
            "kw": 131.0,
            "reads": [
                "motorcyclespecs CBR1000RR 2008: '175.6 hp / 131.0 kW @ 12000 rpm'",
                "Motorrad & Reisen CBR1000RR 2008: '178 PS (131 kW) bei 12.000 U/min'",
            ],
        },
        "peak_power_hp": 175.7,
        "peak_power_rpm": 12000,
        "peak_torque_nm": 112.0,
        # Peak torque at 8,500 rpm, not 9,500: Honda's 95/1/EC figures as
        # bikesales.com.au printed them at the 2008 launch ("113.8Nm /
        # 8,500min-1") and the Fireblade technical page at
        # mv.helsinki.fi/home/jalaaman/bladetech.html ("112.0 Nm @ 8,500 rpm").
        # The two reads differ on the Nm and the power (130.7 kW in the launch
        # figures, 178 hp / 133 kW on the technical page and in this entry),
        # so those stay as they were.
        "peak_torque_rpm": 8500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.846, 2.118, 1.652, 1.333, 1.176, 1.054],
        "front_sprocket": 16,
        "rear_sprocket": 40,
        "chain_pitch": "520",
        # Measured kerb weight: Sport Rider put its CBR1000RR '08 test bike
        # (issue 6/08) on a scale with a full tank, 440 lb. Replaces the 178 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 199.6,
        "wheelbase_mm": 1412.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        "cd": 0.68,
        "frontal_area_m2": 0.46,
    },
    source_name="spec_sheet",
)

# Kawasaki ZX-10R 1st gen (2004-05) — 175 hp, first ZX-10R
KAWASAKI_ZX10R_2004 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Ninja ZX-10R",
        "model_code": "ZX1000C",
        "year_from": 2004,
        "year_to": 2005,
        "category": "sport",
        "displacement_cc": 998,
        "bore_mm": 76.0,
        "stroke_mm": 55.0,
        "compression_ratio": 12.7,
        "cylinders": 4,
        "rated_power": {
            "kw": 128.7,
            "reads": [
                "Motorrad & Reisen Ninja ZX-10R 2004: '175 PS ( 128,8 kW ) bei 11.700 U/min'",
                "bikesales ZX-10R tech review (Dec 2003): '175ps static power output'; '184ps at 11,700rpm with the ram-air effect included'",
            ],
        },
        "peak_power_hp": 172.6,
        "peak_power_rpm": 11700,
        "peak_torque_nm": 112.0,
        "peak_torque_rpm": 10000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.533, 1.867, 1.490, 1.270, 1.130, 1.038],
        "front_sprocket": 17,
        "rear_sprocket": 42,
        "chain_pitch": "520",
        # Measured kerb weight: Sport Rider put its ZX-10R '04 test bike
        # (issue 6/04, 10/04) on a scale with a full tank, 436 lb. Replaces the 175 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 197.8,
        "wheelbase_mm": 1400.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.66,
        "frontal_area_m2": 0.48,
        # 299 km/h gentleman's-agreement limiter (2026-08-08 annotation
        # pass; every period road test notes the 186 mph cap).
        "speed_limiter_kmh": 299.0,
    },
    source_name="spec_sheet",
)

# Kawasaki ZX-10R 2nd gen (2006-07) — 185 hp, improved ECU
KAWASAKI_ZX10R_2006 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Ninja ZX-10R",
        "model_code": "ZX1000D",
        "year_from": 2006,
        "year_to": 2007,
        "category": "sport",
        "displacement_cc": 998,
        "bore_mm": 76.0,
        "stroke_mm": 55.0,
        "compression_ratio": 12.7,
        "cylinders": 4,
        "rated_power": {
            "kw": 128.7,
            "reads": [
                "motorcyclespecs ZX-10R 2006: '175 hp / 128.4 kW @ 11700 rpm'",
                "1000PS Ninja ZX-10R 2006: 'Engine power 175 HP' (1000PS prints PS as HP; 175 PS = 128.7 kW)",
            ],
        },
        "peak_power_hp": 172.6,
        "peak_power_rpm": 11700,
        "peak_torque_nm": 113.0,
        "peak_torque_rpm": 10000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.533, 1.867, 1.490, 1.270, 1.130, 1.038],
        "front_sprocket": 17,
        "rear_sprocket": 42,
        "chain_pitch": "520",
        # Measured kerb weight: Sport Rider put its ZX-10R '06 test bike
        # (issue 6/06) on a scale with a full tank, 451 lb. Replaces the 173 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 204.6,
        "wheelbase_mm": 1400.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.66,
        "frontal_area_m2": 0.48,
        # 299 km/h gentleman's-agreement limiter (2026-08-08 annotation
        # pass; every period road test notes the 186 mph cap).
        "speed_limiter_kmh": 299.0,
    },
    source_name="spec_sheet",
)

# Kawasaki ZX-10R 3rd gen (2008-10) — 182 hp, balanced revision
KAWASAKI_ZX10R_2008 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Ninja ZX-10R",
        "model_code": "ZX1000E",
        "year_from": 2008,
        "year_to": 2010,
        "category": "sport",
        "displacement_cc": 998,
        "bore_mm": 76.0,
        "stroke_mm": 55.0,
        "compression_ratio": 12.9,
        "cylinders": 4,
        "rated_power": {
            "kw": 138.3,
            "reads": [
                "motorcyclespecs ZX-10R 2008: 'Max Power 138.3 kW / 188 hp @ 12500 rpm'; 'Max Power with Ram Air 147.1 kW / 200 hp'",
                "Motorrad & Reisen Ninja ZX-10R 2009: '188 PS ( 138,3 kW ) bei 12.500 U/min' (2008 block: 'Mit Ram-Air-Unterstützung: 147 kW / 200 PS')",
            ],
        },
        "peak_power_hp": 185.5,
        "peak_power_rpm": 11700,
        "peak_torque_nm": 113.0,
        "peak_torque_rpm": 9500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.400, 1.700, 1.333, 1.111, 0.966, 0.871],
        "front_sprocket": 17,
        "rear_sprocket": 41,
        "chain_pitch": "520",
        # Measured kerb weight: Sport Rider put its ZX-10R '08 test bike
        # (issue 6/08) on a scale with a full tank, 463 lb. Replaces the 175 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 210.0,
        "wheelbase_mm": 1405.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        "cd": 0.66,
        "frontal_area_m2": 0.48,
        # 299 km/h gentleman's-agreement limiter (2026-08-08 annotation
        # pass; every period road test notes the 186 mph cap).
        "speed_limiter_kmh": 299.0,
    },
    source_name="spec_sheet",
)

# Kawasaki ZX-9R (2000-03) — 899cc, 143 hp, budget drag contender
KAWASAKI_ZX9R = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Ninja ZX-9R",
        "model_code": "ZX900E",
        "year_from": 2000,
        "year_to": 2003,
        "category": "sport",
        "displacement_cc": 899,
        "bore_mm": 73.4,
        "stroke_mm": 53.0,
        "compression_ratio": 11.8,
        "cylinders": 4,
        "rated_power": {
            "kw": 105.0,
            "reads": [
                "Motorrad & Reisen Ninja ZX-9R 2000: '143 PS ( 105 kW ) bei 11.000 U/min'",
                "motorcyclespecs ZX-9R 2000: '144 hp / 105 kW @ 11000 rpm'",
            ],
        },
        "peak_power_hp": 140.8,
        "peak_power_rpm": 11000,
        "peak_torque_nm": 100.0,
        "peak_torque_rpm": 8500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.625, 1.941, 1.529, 1.296, 1.148, 1.038],
        "front_sprocket": 15,
        "rear_sprocket": 41,
        "chain_pitch": "520",
        # Measured kerb weight: Sport Rider put its ZX-9R '00 test bike
        # (issue 4/00) on a scale with a full tank, 466 lb. Replaces the 183 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 211.4,
        "wheelbase_mm": 1415.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.7,
        "frontal_area_m2": 0.46,
    },
    source_name="spec_sheet",
)

# Kawasaki ZZR1400 (2006-11) — 1352cc, 197 hp, fastest standard production bike of its era
KAWASAKI_ZZR1400_2006 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "ZZR1400",
        "model_code": "ZX14A",
        "year_from": 2006,
        "year_to": 2011,
        "category": "sport_touring",
        "displacement_cc": 1352,
        "bore_mm": 84.0,
        "stroke_mm": 61.0,
        "compression_ratio": 12.0,
        "cylinders": 4,
        "rated_power": {
            "kw": 139.5,
            "reads": [
                "motorcyclespecs ZZR1400 2006: 'Without Ram Air 187 hp / 139.5 kW at 9,500 rpm', 'With Ram Air 197 hp / 147 kW'",
                "bikesales: 'It claims 187hp or 197 with ram-air effect'",
            ],
        },
        # Rating: motorcyclespecs ZZR1400 2006 "Without Ram Air 187 hp / 139.5 kW
        # at 9,500 rpm", "With Ram Air 197 hp / 147 kW"; bikesales "It claims
        # 187hp or 197 with ram-air effect". The row carried the ram-air figure;
        # static 139.5 kW x 1.341 = 187.1 hp (the sim adds ram air itself).
        "peak_power_hp": 187.1,
        "peak_power_rpm": 9500,
        "peak_torque_nm": 155.0,
        "peak_torque_rpm": 7500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Real ZX-14/ZZR1400 box (2026-08-08 fix; Kawasaki spec sheet):
        # 47/18, 37/19, 34/22, 32/24, 30/26, 29/28; primary 84/54 = 1.556;
        # 2006-2011 final 41/17 = 2.412.
        "gear_ratios": [2.611, 1.947, 1.545, 1.333, 1.154, 1.036],
        "primary_ratio": 1.556,
        "front_sprocket": 17,
        "rear_sprocket": 41,
        "chain_pitch": "530",
        # Measured kerb weight: Sport Rider put its ZX-14R '06 test bike
        # (issue 8/06) on a scale with a full tank, 563 lb. Replaces the 215 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 255.4,
        "wheelbase_mm": 1460.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/50ZR17",
        "cd": 0.58,
        "frontal_area_m2": 0.52,
        # 299 km/h gentleman's-agreement limiter (scripts/topspeed_sweep.py:
        # ZZR1400 2006 = 299 "factory-limited")
        "speed_limiter_kmh": 299.0,
    },
    source_name="spec_sheet",
)

# Kawasaki ZX-6R 636 (2003-04) — over-displaced 636cc, dominant in drag
KAWASAKI_ZX6R_636_2003 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Ninja ZX-6R",
        "model_code": "ZX636B",
        "year_from": 2003,
        "year_to": 2004,
        "category": "sport",
        "displacement_cc": 636,
        "bore_mm": 68.0,
        "stroke_mm": 43.8,
        "compression_ratio": 13.0,
        "cylinders": 4,
        "peak_power_hp": 120.0,
        "peak_power_rpm": 14500,
        "peak_torque_nm": 66.0,
        "peak_torque_rpm": 11000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.933, 2.200, 1.778, 1.517, 1.360, 1.240],
        "front_sprocket": 16,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # Measured kerb weight: Sport Rider put its ZX-6R '03 test bike
        # (issue 6/03) on a scale with a full tank, 418 lb. Replaces the 162 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 189.6,
        "wheelbase_mm": 1390.0,
        "front_tire_size": "120/65ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.68,
        "frontal_area_m2": 0.42,
    },
    source_name="spec_sheet",
)

# Kawasaki ZX-6R (2019+) — 636cc Euro5, 128 hp, modern class racer
KAWASAKI_ZX6R_2019 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Ninja ZX-6R",
        "model_code": "ZX636G",
        "year_from": 2019,
        "year_to": 2024,
        "category": "sport",
        "displacement_cc": 636,
        "bore_mm": 68.0,
        "stroke_mm": 43.8,
        "compression_ratio": 13.3,
        "cylinders": 4,
        "rated_power": {
            "kw": 95.4,
            "reads": [
                "MCNews 2019 ZX-6R spec table: 'Maximum power 95.4 kW (130 PS) / 13,500 rpm'; with RAM air '100 kW (136 PS)'",
                "MCN 2019 ZX-6R review spec table: 'Max power 128 bhp' (= 95.4 kW)",
            ],
        },
        "peak_power_hp": 127.9,
        "peak_power_rpm": 14000,
        "peak_torque_nm": 70.8,
        "peak_torque_rpm": 11000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.933, 2.200, 1.778, 1.517, 1.360, 1.240],
        "front_sprocket": 16,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 193 kg previously stored as dry mass is the
        # published kerb figure. Source: Kawasaki Motors Corp. USA spec sheet, 2021
        # Ninja ZX-6R "Curb Weight 425.6 lb.*"
        # (https://www.kawasaki.com/en-us/products/ProductSpecSheetPDF/2021-ninja-zx-6r).
        # 425.6 lb = 193 kg; Kawasaki's curb weight includes all fluids and a full tank.
        # 2021 sheet, same generation.
        "wet_mass_kg": 193.0,
        "wheelbase_mm": 1400.0,
        "front_tire_size": "120/65ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.66,
        "frontal_area_m2": 0.42,
    },
    source_name="spec_sheet",
)

# Ducati 848 / 848 EVO (2008-13) — 134 hp twin, nimble drag machine
# GEOMETRY CORRECTED 2026-08-08. This entry carried 90.0 x 67.0 mm; the
# Testastretta Evoluzione in both the 848 and the 848 EVO is 94.0 x 61.2 mm
# for 849.4 cc. The catalogue's other 848 EVO entry (2011-2013) already had
# the right numbers, so the same engine was modelled two different ways
# depending on which row a DB regen matched.
# Sources: Wikipedia "Ducati 848" and Motorcycle.com's 2011/2013 848 EVO
#          specification pages (849.4 cc, 94.0 x 61.2 mm, 13.2:1,
#          140 bhp @ 10,500 rpm, 98 Nm @ 9750 rpm).
# RENAMED 2026-12-16: this entry was the pre-EVO 848 (2008-2010) under the
# name "848 EVO" and the years 2008-2013, so it overlapped the real 848 EVO
# entry (2011-2013) and carried the EVO's rating. It is now "848",
# 2008-2010; scripts/patch_2026_12_16_duplicate_rows.py renames its
# database row in place (same id). reports/engine_ratings_2026_12.md,
# section 10.
DUCATI_848 = spec_from_dict(
    {
        "manufacturer": "Ducati",
        "model_name": "848",
        "model_code": "848",
        "year_from": 2008,
        "year_to": 2010,
        "category": "sport",
        "displacement_cc": 849,
        "bore_mm": 94.0,  # was 90.0
        "stroke_mm": 61.2,  # was 67.0
        "compression_ratio": 13.2,
        "cylinders": 2,
        # Rating: the 2008 Ducati Superbike range copy (header "DUCATI
        # SUPERBIKE") prints "134hp (98.5kW) at 10,000 rpm" and "9.8kgm
        # (96Nm) at 8250 rpm" for the 848; Motorrad & Reisen's database
        # prints 134 PS at 10,000 and 96 Nm at 8,250 for 2010.
        # The entry carried the 848 EVO's 140 hp at 10,500 and 98 Nm at
        # 9,750. 98.5 kW is 132.1 hp. reports/engine_ratings_2026_12.md.
        "rated_power": {
            "kw": 98.5,
            "reads": [
                "Ducati 2008 Superbike range copy: '134hp (98.5kW) at 10,000 rpm'",
                "Motorrad & Reisen 848 2010: 134 PS at 10,000 rpm and 96 Nm at 8,250 rpm (134 PS = 98.6 kW)",
            ],
        },
        "peak_power_hp": 132.1,
        "peak_power_rpm": 10000,
        "peak_torque_nm": 96.0,
        "peak_torque_rpm": 8250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.466, 1.875, 1.523, 1.304, 1.171, 1.056],
        "front_sprocket": 15,
        "rear_sprocket": 39,
        "chain_pitch": "520",
        # Measured kerb weight: Sport Rider put its 848 '08 test bike
        # (issue 7/08) on a scale with a full tank, 435 lb. Replaces the 168 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 197.3,
        "wheelbase_mm": 1420.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.68,
        "frontal_area_m2": 0.44,
    },
    source_name="spec_sheet",
)

# Ducati 959 Panigale (2016-19) — 157 hp twin, mid-pack drag contender
DUCATI_959_PANIGALE = spec_from_dict(
    {
        "manufacturer": "Ducati",
        "model_name": "959 Panigale",
        "model_code": "959",
        "year_from": 2016,
        "year_to": 2019,
        "category": "sport",
        "displacement_cc": 955,
        "bore_mm": 94.0,
        "stroke_mm": 68.8,
        "compression_ratio": 13.3,
        "cylinders": 2,
        # Rating: Ducati MY2016 Superbike catalogue (Nov 2015): "115,5 kW (157 CV)
        # @ 10.500 giri/min", "107,4 Nm (10,9 kgm) @ 9.000 giri/min". The entry
        # carried 157 hp (the CV figure) and 102 Nm @ 8,000, which put 106.5 Nm
        # at the power peak, above its own peak torque (reports/engine_ratings_2026_12.md).
        "rated_power": {
            "kw": 115.5,
            "reads": [
                "Ducati MY2016 Superbike catalogue (Nov 2015): '115,5 kW (157 CV) @ 10.500 giri/min'",
                "Motorrad & Reisen 959 Panigale 2016: '158 PS ( 116 kW ) bei 10.500 U/min' (within 0.5 %)",
            ],
        },
        "peak_power_hp": 154.9,
        "peak_power_rpm": 10500,
        "peak_torque_nm": 107.4,
        "peak_torque_rpm": 9000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.466, 1.875, 1.523, 1.304, 1.171, 1.056],
        "front_sprocket": 15,
        "rear_sprocket": 39,
        "chain_pitch": "520",
        # Measured kerb weight: Sport Rider put its 959 Panigale '16 test bike
        # (issue 3/17) on a scale with a full tank, 434 lb. Replaces the 176 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 196.9,
        "wheelbase_mm": 1431.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/60ZR17",
        "cd": 0.64,
        "frontal_area_m2": 0.43,
    },
    source_name="spec_sheet",
)

# Ducati 1199 Panigale (2012-14) — 195 hp, first superquadro, strong drag record
DUCATI_1199_PANIGALE = spec_from_dict(
    {
        "manufacturer": "Ducati",
        "model_name": "1199 Panigale",
        "model_code": "1199",
        "year_from": 2012,
        "year_to": 2014,
        "category": "sport",
        "displacement_cc": 1198,
        "bore_mm": 112.0,
        "stroke_mm": 60.8,
        "compression_ratio": 13.0,
        "cylinders": 2,
        "peak_power_hp": 195.0,
        "peak_power_rpm": 11000,
        "peak_torque_nm": 132.0,
        "peak_torque_rpm": 9000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.466, 1.875, 1.523, 1.304, 1.171, 1.056],
        "front_sprocket": 15,
        "rear_sprocket": 38,
        "chain_pitch": "520",
        # Measured kerb weight: Sport Rider put its 1199 Panigale '12 test bike
        # (issue 9/12) on a scale with a full tank, 423 lb. Replaces the 164 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 191.9,
        "wheelbase_mm": 1437.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/55ZR17",
        "cd": 0.64,
        "frontal_area_m2": 0.44,
    },
    source_name="spec_sheet",
)

# Ducati 1299 Panigale (2015-17) — 205 hp, peak pre-V4 twin
DUCATI_1299_PANIGALE = spec_from_dict(
    {
        "manufacturer": "Ducati",
        "model_name": "1299 Panigale",
        "model_code": "1299",
        "year_from": 2015,
        "year_to": 2017,
        "category": "sport",
        "displacement_cc": 1285,
        "bore_mm": 116.0,
        "stroke_mm": 60.8,
        "compression_ratio": 13.0,
        "cylinders": 2,
        "rated_power": {
            "kw": 150.8,
            "reads": [
                "motorcyclespecs 1299 Panigale 2015: '150.8 kW / 205 hp @ 10500 rpm'",
                "Motorrad & Reisen 1299 Panigale 2015: '205 PS ( 149,6 kW ) bei 10.500 U/min' (within 0.8 %)",
            ],
        },
        "peak_power_hp": 202.2,
        "peak_power_rpm": 10500,
        "peak_torque_nm": 144.0,
        "peak_torque_rpm": 8750,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.466, 1.875, 1.523, 1.304, 1.171, 1.056],
        "front_sprocket": 15,
        "rear_sprocket": 38,
        "chain_pitch": "520",
        # Kerb weight: Motorcycle.com spec database, 2015 Ducati Panigale 1299
        # S prints "Wet Weight (lbs/kg) 420 / 190.5". Replaces the 166 kg this
        # entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 190.5,
        "wheelbase_mm": 1437.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/55ZR17",
        "cd": 0.62,
        "frontal_area_m2": 0.45,
    },
    source_name="spec_sheet",
)

# Harley-Davidson V-Rod Muscle VRSCF (2009-17) — 1247cc, 122 hp, heavy but torquey
HARLEY_VROD_MUSCLE = spec_from_dict(
    {
        "manufacturer": "Harley-Davidson",
        "model_name": "V-Rod Muscle",
        "model_code": "VRSCF",
        "year_from": 2009,
        "year_to": 2017,
        # 2026-10 epoch — harmonised with its VRSC platform sibling (the
        # VRSCA V-Rod entry). The two had opposite ~1 s residuals on one
        # engine family. Category "muscle" -> "cruiser": "muscle" fell to the
        # importer's sport-compound default tyre mu 1.40, while the VRSCA got
        # the cruiser 1.20 — yet the VRSCF ships on the Michelin Scorcher 11
        # 240/40R18 cruiser compound (OE per H-D parts page 43189-11 /
        # easyparts Scorcher 11 fitment list). Engine: Revolution 1250 is
        # 105 x 72 mm (1000ps.com 2009 VRSCF), not 100 x 79.4.
        "category": "cruiser",
        "displacement_cc": 1247,
        "bore_mm": 105.0,
        "stroke_mm": 72.0,
        "compression_ratio": 11.3,
        "cylinders": 2,
        "peak_power_hp": 122.0,
        "peak_power_rpm": 8250,
        # Was 128 Nm @ 6500. H-D 2009 VRSCF: 85 ft-lb (115 Nm) @ 7,000 rpm,
        # 122 hp @ 8,250 rpm (totalmotorcycle.com 2009 VRSCF spec page;
        # 1000ps.com lists 115 Nm).
        "peak_torque_nm": 115.0,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 5,
        "gear_ratios": [2.944, 2.125, 1.591, 1.280, 1.043],
        "front_sprocket": 32,
        "rear_sprocket": 68,
        "chain_pitch": "belt",
        # Was 254 kg — lighter than the 270 kg VRSCA, though the Muscle is
        # the heavier bike. 1000ps.com 2009 VRSCF: 292 kg dry.
        # 2026-12 kerb-weight fix: replaces the 292 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Total Motorcycle
        # (reprint of Harley-Davidson 2009 US and Canada spec sheets) "In Running Order
        # 673 lbs. (305.27 kg)"
        # (https://www.totalmotorcycle.com/2009-Harley-Davidson-VRSC-VRSCFV-RodMuscle.htm).
        # 673 lb = 305.3 kg, Harley-Davidson's running-order weight.
        "wet_mass_kg": 305.3,
        "wheelbase_mm": 1625.0,
        "front_tire_size": "120/70ZR19",
        "rear_tire_size": "240/40ZR18",
        "cd": 0.85,
        "frontal_area_m2": 0.6,
    },
    source_name="spec_sheet",
)

# Harley-Davidson Sportster S (2021+) — Revolution Max 1252cc, modern muscle
HARLEY_SPORTSTER_S = spec_from_dict(
    {
        "manufacturer": "Harley-Davidson",
        "model_name": "Sportster S",
        "model_code": "RH1250S",
        "year_from": 2021,
        "year_to": 2024,
        "category": "muscle",
        "displacement_cc": 1252,
        "bore_mm": 101.0,
        "stroke_mm": 78.0,
        "compression_ratio": 12.0,
        "cylinders": 2,
        "peak_power_hp": 121.0,
        "peak_power_rpm": 7500,
        "peak_torque_nm": 127.0,
        "peak_torque_rpm": 6000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.533, 1.909, 1.545, 1.304, 1.148, 1.000],
        "front_sprocket": 24,
        "rear_sprocket": 68,
        "chain_pitch": "belt",
        # Kerb weight: Harley-Davidson Europe, Sportster S specs page prints
        # "Weight, In Running Order 228 kg". Replaces the 228 kg this entry
        # stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 228.0,
        "wheelbase_mm": 1520.0,
        "front_tire_size": "130/70R18",
        "rear_tire_size": "150/80R16",
        "cd": 0.82,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)

# Indian FTR 1200 S (2019+) — 123 hp flat-track-derived V-twin
INDIAN_FTR1200 = spec_from_dict(
    {
        "manufacturer": "Indian",
        "model_name": "FTR 1200 S",
        "model_code": "FTR1200",
        "year_from": 2019,
        "year_to": 2024,
        "category": "muscle",
        "displacement_cc": 1203,
        "bore_mm": 107.0,
        "stroke_mm": 67.0,
        "compression_ratio": 12.5,
        "cylinders": 2,
        "peak_power_hp": 123.0,
        "peak_power_rpm": 8250,
        "peak_torque_nm": 120.0,
        "peak_torque_rpm": 6000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.533, 1.909, 1.545, 1.304, 1.148, 1.000],
        "front_sprocket": 16,
        "rear_sprocket": 46,
        "chain_pitch": "520",
        # Kerb weight: Motorcycle.com spec database, 2019 Indian FTR 1200 S
        # prints "Wet Weight (lbs/kg) 518 / 235". Replaces the 200 kg this
        # entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 235.0,
        "wheelbase_mm": 1524.0,
        # Tyres of the 2019 FTR 1200 S, the bike every test of this entry
        # ran (MotoStatz ~2020, inSella 2019): Dunlop DT3-R "120/70R 19 60V"
        # front and "150/80R 18 70V" rear on a 19 x 3 in / 18 x 4.25 in
        # pair (motorcycle.com spec database, 2019 Indian FTR 1200 S;
        # motorcyclespecs.co.za Indian_FTR1200S_19 prints the same sizes).
        # The entry carried 17-inch sizes, a 12 % shorter rear rolling
        # radius than the bike's.
        "front_tire_size": "120/70R19",
        "rear_tire_size": "150/80R18",
        # Drag area 0.532 m^2 (was 0.74 x 0.52 = 0.385, a faired-naked
        # value on a bike with flat-track bars and no screen). Fitted to
        # the MotoStatz Dragy trap (193 km/h) with the tyres above: at
        # 0.385 the sim traps 8.6 km/h fast. Checked against the source it
        # was not fitted to, inSella's 2019 test at its own Dynojet power
        # (108.7 hp at the wheel): 400 m error -0.35 -> -0.17 s, 400-1000 m
        # -1.44 -> -0.83 s, top speed +43 -> +27 km/h. inSella asks for more
        # drag still; across the bikes both sources tested it reads about
        # 1.3x the drag of the quarter-mile tests, so the smaller value is
        # kept (reports/top_end_leads_2026_12.md section 8). The frontal
        # area is not measured: cd carries the fitted drag area.
        "cd": 1.023,
        "frontal_area_m2": 0.52,
    },
    source_name="spec_sheet",
)

# Indian Scout (2015+) — 1133cc V-twin, lightweight classic drag bike
INDIAN_SCOUT = spec_from_dict(
    {
        "manufacturer": "Indian",
        "model_name": "Scout",
        "model_code": "SCOUT",
        "year_from": 2015,
        "year_to": 2024,
        "category": "cruiser",
        "displacement_cc": 1133,
        "bore_mm": 99.0,
        "stroke_mm": 73.6,
        "compression_ratio": 10.7,
        "cylinders": 2,
        "peak_power_hp": 100.0,
        "peak_power_rpm": 8100,
        "peak_torque_nm": 98.0,
        "peak_torque_rpm": 5900,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.867, 1.933, 1.524, 1.267, 1.117, 0.980],
        "front_sprocket": 20,
        "rear_sprocket": 52,
        "chain_pitch": "belt",
        # Kerb weight: Polaris/Indian, 2022 Indian Scout / Scout Sixty Owner's
        # Manual (specifications) prints "Wet Weight (with fuel/fluids) | 564
        # lb (256 kg)". Replaces the 228 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 256.0,
        "wheelbase_mm": 1562.0,
        "front_tire_size": "130/60B19",
        "rear_tire_size": "150/80B16",
        "cd": 0.8,
        "frontal_area_m2": 0.56,
    },
    source_name="spec_sheet",
)

# Aprilia RSV4 1000 (2009-14) — 180 hp V4, first gen, factory-backed drag campaigner
APRILIA_RSV4_2009 = spec_from_dict(
    {
        "manufacturer": "Aprilia",
        "model_name": "RSV4 1000",
        "model_code": "RSV4-R",
        "year_from": 2009,
        "year_to": 2014,
        "category": "sport",
        "displacement_cc": 999,
        "bore_mm": 78.0,
        "stroke_mm": 52.3,
        "compression_ratio": 13.0,
        "cylinders": 4,
        "rated_power": {
            "kw": 132.4,
            "reads": [
                "Le Repaire des Motards RSV4 1000 Factory 2009: '180 CV (132,4 kW) à 12 500 t/min'",
                "motofichas RSV4 Factory 2009: '180 CV (132,39 kW) a 12.500 rpm'",
                "motorcyclespecs RSV4 R 2010 (the Sport Rider test bike): '132 kW / 180 hp @ 12500 rpm' (within 0.5 %)",
            ],
        },
        "peak_power_hp": 177.5,
        "peak_power_rpm": 12500,
        "peak_torque_nm": 115.0,
        "peak_torque_rpm": 10000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.667, 1.955, 1.556, 1.333, 1.188, 1.074],
        "front_sprocket": 15,
        "rear_sprocket": 42,
        "chain_pitch": "520",
        # Measured kerb weight: Sport Rider put its RSV4 R '10 test bike
        # (issue 6/10) on a scale with a full tank, 473 lb. Replaces the 184 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 214.5,
        "wheelbase_mm": 1422.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        "cd": 0.64,
        "frontal_area_m2": 0.44,
    },
    source_name="spec_sheet",
)

# ────────────────────────────────────────────────────────
# KTM — popular in Indian drag racing
# ────────────────────────────────────────────────────────

KTM_DUKE_200_2017 = spec_from_dict(
    {
        "manufacturer": "KTM",
        "model_name": "Duke 200",
        "model_code": "2017",
        "year_from": 2017,
        "year_to": 2023,
        "category": "naked",
        "displacement_cc": 199,
        # 2026-12: stroke was 61.0, the 250 Duke's. 72 x 49 mm gives the 199.5 cc
        # KTM prints (Wikipedia KTM 200 Duke; KTM CA 2023 sheet 199.5 cm3).
        "bore_mm": 72.0,
        "stroke_mm": 49.0,
        "compression_ratio": 11.5,
        "cylinders": 1,
        # 2026-10 epoch: was 24.8 hp @ 9000 / 18.5 Nm @ 6500 — physically
        # inconsistent (the torque at the power peak would exceed peak torque).
        # KTM rating 25 PS (24.7 hp) @ 10,000 rpm / 19.3 Nm @ 8,000 rpm
        # (rushlane.com BS6 KTM Duke & RC launch spec table, 2020).
        "peak_power_hp": 24.7,
        "peak_power_rpm": 10000,
        "peak_torque_nm": 19.3,
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [3.230, 2.153, 1.571, 1.272, 1.089, 0.927],
        "front_sprocket": 16,
        "rear_sprocket": 49,
        "chain_pitch": "520",
        "dry_mass_kg": 148.0,
        "wheelbase_mm": 1345.0,
        "front_tire_size": "100/80R17",
        "rear_tire_size": "130/70R17",
        "cd": 0.82,
        "frontal_area_m2": 0.46,
    },
    source_name="spec_sheet",
)

KTM_DUKE_390_2017 = spec_from_dict(
    {
        "manufacturer": "KTM",
        "model_name": "Duke 390",
        "model_code": "2017",
        "year_from": 2017,
        "year_to": 2023,
        "category": "naked",
        "displacement_cc": 373,
        "bore_mm": 89.0,
        "stroke_mm": 60.0,
        "compression_ratio": 12.5,
        "cylinders": 1,
        # Rating: KTM's MY2017 launch data, 32 kW (44 PS) at 9,000 rpm and
        # 37 Nm at 7,000 rpm (MOTORRAD, 'KTM 390 Duke (2017)', 8 Nov 2016,
        # Technische Daten; moto.it EICMA report the same day prints 44 CV at
        # 9,000). The entry carried 8,000 / 6,500 rpm, which no KTM figure
        # prints, and 43.5 hp, which is the 44 PS read as hp (32 kW is
        # 42.9 hp). reports/ktm_373_ratings_2026_12.md.
        "peak_power_hp": 42.9,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 37.0,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [3.230, 2.153, 1.571, 1.272, 1.089, 0.927],
        "front_sprocket": 16,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # Kerb weight: Rider Magazine, 2018 KTM 390 Duke road test spec box
        # prints "Wet Weight: 359 lbs.". Replaces the 149 kg this entry stored
        # as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 162.8,
        "wheelbase_mm": 1365.0,
        "front_tire_size": "110/70R17",
        "rear_tire_size": "150/60R17",
        "cd": 0.81,
        "frontal_area_m2": 0.47,
    },
    source_name="spec_sheet",
)

KTM_RC_390_2022 = spec_from_dict(
    {
        "manufacturer": "KTM",
        "model_name": "RC 390",
        "model_code": "2022",
        "year_from": 2022,
        "year_to": 2024,
        "category": "sport",
        "displacement_cc": 373,
        "bore_mm": 89.0,
        "stroke_mm": 60.0,
        "compression_ratio": 12.5,
        "cylinders": 1,
        # Rating: 44 PS at 9,000 rpm and 37 Nm at 7,000 rpm (MOTORRAD, 'KTM
        # RC 390: In Modena gefahren', 4 Sep 2021, the 2022 bike's launch).
        # The entry carried 8,000 / 6,500 rpm and 43.5 hp; 44 PS is 43.4 hp.
        # reports/ktm_373_ratings_2026_12.md.
        "peak_power_hp": 43.4,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 37.0,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [3.230, 2.153, 1.571, 1.272, 1.089, 0.927],
        "front_sprocket": 16,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # Kerb weight: ZigWheels, '2022 KTM RC 390: Lighter Or Heavier Than
        # Before?' prints "While the current bike's 172kg kerb weight isn't
        # under question". Replaces the 149 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 172.0,
        "wheelbase_mm": 1365.0,
        "front_tire_size": "110/70R17",
        "rear_tire_size": "150/60R17",
        "cd": 0.68,
        "frontal_area_m2": 0.41,
    },
    source_name="spec_sheet",
)

KTM_DUKE_250_2017 = spec_from_dict(
    {
        "manufacturer": "KTM",
        "model_name": "Duke 250",
        "model_code": "2017",
        "year_from": 2017,
        "year_to": 2023,
        "category": "naked",
        "displacement_cc": 248,
        # 2026-12: was 75 x 56 mm. 72 x 61.1 mm, 248.8 cc (bikez KTM 250 Duke
        # 2017; motorcyclespecs.co.za KTM Duke 250 2015).
        "bore_mm": 72.0,
        "stroke_mm": 61.1,
        "compression_ratio": 11.6,
        "cylinders": 1,
        # 2026-10 epoch: was 30.0 hp @ 8000 / 24 Nm @ 6500 (inconsistent:
        # needs 26.7 Nm at the power peak). KTM rating 30 PS (29.6 hp) @
        # 9,000 rpm / 24 Nm @ 7,500 rpm (rushlane.com BS6 KTM Duke & RC
        # launch spec table, 2020; the 2017 launch figure was 31.3 PS @ 9,000
        # / 24 Nm @ 7,250).
        "peak_power_hp": 29.6,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 24.0,
        "peak_torque_rpm": 7500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [3.230, 2.153, 1.571, 1.272, 1.089, 0.927],
        "front_sprocket": 16,
        "rear_sprocket": 47,
        "chain_pitch": "520",
        # Kerb weight: MotorBeam, 2017 KTM Duke 250 review (spec page) prints
        # "Kerb Weight: 161 kgs". Replaces the 148 kg this entry stored as dry
        # mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 161.0,
        "wheelbase_mm": 1355.0,
        "front_tire_size": "100/80R17",
        "rear_tire_size": "140/70R17",
        "cd": 0.82,
        "frontal_area_m2": 0.46,
    },
    source_name="spec_sheet",
)

KTM_RC_200_2022 = spec_from_dict(
    {
        "manufacturer": "KTM",
        "model_name": "RC 200",
        "model_code": "2022",
        "year_from": 2022,
        "year_to": 2024,
        "category": "sport",
        "displacement_cc": 199,
        "bore_mm": 72.0,
        # 2026-12 geometry pass: stroke was 61.0, the 250 Duke's. 72 x 49 mm gives the
        # 199.5 cc KTM prints (motorcyclespecs KTM RC 200 2020; BikeDekho RC 200).
        "stroke_mm": 49.0,
        "compression_ratio": 11.5,
        "cylinders": 1,
        # 2026-10 epoch: was 24.8 hp @ 9000 / 18.5 Nm @ 6500 (inconsistent).
        # KTM rating 25 PS (24.7 hp) @ 10,000 rpm / 19.2 Nm @ 8,000 rpm
        # (rushlane.com BS6 KTM Duke & RC launch spec table, 2020).
        "peak_power_hp": 24.7,
        "peak_power_rpm": 10000,
        "peak_torque_nm": 19.2,
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [3.230, 2.153, 1.571, 1.272, 1.089, 0.927],
        "front_sprocket": 16,
        "rear_sprocket": 49,
        "chain_pitch": "520",
        # Kerb weight: evo India, 2022 KTM RC 200 first ride review prints "it
        # is identical to the identical model at 160kg". Replaces the 148 kg
        # this entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 160.0,
        "wheelbase_mm": 1345.0,
        "front_tire_size": "100/80R17",
        "rear_tire_size": "130/70R17",
        "cd": 0.68,
        "frontal_area_m2": 0.40,
    },
    source_name="spec_sheet",
)

# ────────────────────────────────────────────────────────
# Bajaj — major Indian manufacturer
# ────────────────────────────────────────────────────────

BAJAJ_PULSAR_NS200_2017 = spec_from_dict(
    {
        "manufacturer": "Bajaj",
        "model_name": "Pulsar NS 200",
        "model_code": "2017",
        "year_from": 2017,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 199,
        "bore_mm": 66.0,
        "stroke_mm": 57.3,
        "compression_ratio": 10.5,
        "cylinders": 1,
        "peak_power_hp": 24.2,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 18.3,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 5,
        "gear_ratios": [3.083, 1.947, 1.435, 1.143, 0.971],
        "front_sprocket": 16,
        "rear_sprocket": 48,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 160 kg previously stored as dry mass is the
        # published kerb figure. Source: Bajaj Auto India Pulsar NS200 specifications
        # page "Kerb weight 158 kg"
        # (https://www.bajajauto.com/motor-bikes/pulsar-ns200/specifications). Bajaj's
        # figure for the current model; no launch-year figure is published online.
        "wet_mass_kg": 158.0,
        "wheelbase_mm": 1337.0,
        "front_tire_size": "100/70R17",
        "rear_tire_size": "130/70R17",
        "cd": 0.80,
        "frontal_area_m2": 0.47,
    },
    source_name="spec_sheet",
)

BAJAJ_PULSAR_RS200_2015 = spec_from_dict(
    {
        "manufacturer": "Bajaj",
        "model_name": "Pulsar RS 200",
        "model_code": "2015",
        "year_from": 2015,
        "year_to": 2024,
        "category": "sport",
        "displacement_cc": 199,
        "bore_mm": 66.0,
        "stroke_mm": 57.3,
        "compression_ratio": 10.5,
        "cylinders": 1,
        "peak_power_hp": 24.2,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 18.3,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 5,
        "gear_ratios": [3.083, 1.947, 1.435, 1.143, 0.971],
        "front_sprocket": 16,
        "rear_sprocket": 48,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 165 kg previously stored as dry mass is the
        # published kerb figure. Source: BikeDekho spec page, Bajaj Pulsar RS 200
        # [2015-2024] "Kerb Weight | 165 Kgs"
        # (https://www.bikedekho.com/bajaj/pulsar-rs-200-2015-2024).
        "wet_mass_kg": 165.0,
        "wheelbase_mm": 1337.0,
        "front_tire_size": "100/70R17",
        "rear_tire_size": "130/70R17",
        "cd": 0.70,
        "frontal_area_m2": 0.42,
    },
    source_name="spec_sheet",
)

BAJAJ_DOMINAR_400_2019 = spec_from_dict(
    {
        "manufacturer": "Bajaj",
        "model_name": "Dominar 400",
        "model_code": "2019",
        "year_from": 2019,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 373,
        "bore_mm": 80.0,
        "stroke_mm": 74.0,
        "compression_ratio": 11.5,
        "cylinders": 1,
        "peak_power_hp": 40.0,
        "peak_power_rpm": 8000,
        "peak_torque_nm": 35.0,
        "peak_torque_rpm": 6250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [3.269, 2.066, 1.481, 1.174, 0.978, 0.826],
        "front_sprocket": 16,
        "rear_sprocket": 46,
        "chain_pitch": "520",
        # Kerb weight: ZigWheels, Bajaj Dominar 400 (2019-2024) specifications
        # page prints "Kerb Weight | 193 Kg". The 168 kg dry figure this entry
        # derived from it is dropped so the importer builds the bike from the
        # kerb weight (scripts/dropped_derived_dry.json).
        "wet_mass_kg": 193.0,
        "wheelbase_mm": 1410.0,
        "front_tire_size": "110/70R17",
        "rear_tire_size": "150/60R17",
        "cd": 0.79,
        "frontal_area_m2": 0.49,
    },
    source_name="spec_sheet",
)

BAJAJ_DOMINAR_250_2020 = spec_from_dict(
    {
        "manufacturer": "Bajaj",
        "model_name": "Dominar 250",
        "model_code": "2020",
        "year_from": 2020,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 248,
        "bore_mm": 70.0,
        "stroke_mm": 64.0,
        "compression_ratio": 10.7,
        "cylinders": 1,
        "peak_power_hp": 27.0,
        "peak_power_rpm": 8000,
        "peak_torque_nm": 23.5,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [3.269, 2.066, 1.481, 1.174, 0.978, 0.826],
        "front_sprocket": 16,
        "rear_sprocket": 48,
        "chain_pitch": "520",
        # Kerb weight: Bajaj Auto, Dominar 250 specifications page prints "Kerb
        # Weight 180 kg". The 155 kg dry figure this entry derived from it is
        # dropped so the importer builds the bike from the kerb weight
        # (scripts/dropped_derived_dry.json).
        "wet_mass_kg": 180.0,
        "wheelbase_mm": 1400.0,
        "front_tire_size": "110/70R17",
        "rear_tire_size": "140/70R17",
        "cd": 0.79,
        "frontal_area_m2": 0.48,
    },
    source_name="spec_sheet",
)

BAJAJ_PULSAR_220F_2007 = spec_from_dict(
    {
        "manufacturer": "Bajaj",
        "model_name": "Pulsar 220F",
        "model_code": "2007",
        "year_from": 2007,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 220,
        "bore_mm": 66.4,
        "stroke_mm": 63.8,
        "compression_ratio": 10.2,
        "cylinders": 1,
        "peak_power_hp": 21.2,
        "peak_power_rpm": 8000,
        "peak_torque_nm": 19.0,
        "peak_torque_rpm": 6000,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [3.500, 1.846, 1.227, 0.923, 0.734],
        "front_sprocket": 16,
        "rear_sprocket": 50,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 155 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Bajaj Auto India
        # Pulsar 220F specifications page "Kerb Weight 160 kg"
        # (https://www.bajajauto.com/motor-bikes/pulsar-220f/specifications). Bajaj's
        # figure for the current model; no launch-year figure is published online.
        "wet_mass_kg": 160.0,
        "wheelbase_mm": 1320.0,
        "front_tire_size": "100/70R17",
        "rear_tire_size": "130/70R17",
        "cd": 0.83,
        "frontal_area_m2": 0.46,
    },
    source_name="spec_sheet",
)

# ────────────────────────────────────────────────────────
# TVS — Indian manufacturer, growing drag presence
# ────────────────────────────────────────────────────────

TVS_APACHE_RR_310_2018 = spec_from_dict(
    {
        "manufacturer": "TVS",
        "model_name": "Apache RR 310",
        "model_code": "2018",
        "year_from": 2018,
        "year_to": 2024,
        "category": "sport",
        "displacement_cc": 312,
        "bore_mm": 80.0,
        "stroke_mm": 62.0,
        "compression_ratio": 12.2,
        "cylinders": 1,
        "peak_power_hp": 34.2,
        "peak_power_rpm": 9700,
        "peak_torque_nm": 27.3,
        "peak_torque_rpm": 7700,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [3.000, 2.062, 1.457, 1.102, 0.881, 0.726],
        "front_sprocket": 17,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        "dry_mass_kg": 156.0,
        "wheelbase_mm": 1360.0,
        "front_tire_size": "110/70R17",
        "rear_tire_size": "140/70R17",
        "cd": 0.68,
        "frontal_area_m2": 0.42,
    },
    source_name="spec_sheet",
)

TVS_APACHE_RTR_200_4V_2016 = spec_from_dict(
    {
        "manufacturer": "TVS",
        "model_name": "Apache RTR 200 4V",
        "model_code": "2016",
        "year_from": 2016,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 197,
        "bore_mm": 67.0,
        "stroke_mm": 55.4,
        "compression_ratio": 10.8,
        "cylinders": 1,
        # Rating: TVS's figures for the carburetted 2016 bike (BikeWale, 21 Jan
        # 2016): "20.21bhp at 8500rpm and a peak torque of 18.1Nm at 7000rpm".
        # The entry carried 16.8 Nm @ 6,000 (reports/engine_ratings_2026_12.md).
        "peak_power_hp": 20.2,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 18.1,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 5,
        # AUDIT 2026-04-28: Gear ratios corrected from TVS Apache RTR 200 4V
        # service manual (ManualsLib manual #1402437).
        # Previous values [3.214, 1.947, 1.333, 1.000, 0.800] had 4th = 1.000
        # (suspiciously "round" direct-drive placeholder) and wrong 1st/2nd/5th.
        # Verified: 1st=2.917, 2nd=1.857, 3rd=1.333 (unchanged), 4th=1.050,
        # 5th=0.880.  Secondary reduction F16/R48 (3.000) unchanged.
        # Source: TVS Apache RTR 200 4V Service Manual, ManualsLib #1402437
        "gear_ratios": [2.917, 1.857, 1.333, 1.050, 0.880],
        # ACCURACY 2026-06-11 (DERIVED): TVS does not publish the primary
        # reduction. Back-calculated ~3.1 from the published ~127 km/h top
        # speed at ~9100 rpm in 5th (0.88) with the 130/70-17 rear
        # (r ~ 0.305 m) and 48/16 final. Without an explicit value the
        # importer back-filled the Tier-2 default primary 2.0, leaving the
        # bike ~35% over-geared (sim 19.3 s vs ~16.5 s real-world class
        # times despite a measured wheel curve).
        "primary_ratio": 3.1,
        "front_sprocket": 16,
        "rear_sprocket": 48,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 142 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Autocar India spec
        # page, TVS Apache RTR 200 4V (2026) "Kerb Weight 152 kg"
        # (https://www.autocarindia.com/bikes/tvs/apache-rtr-200-4v/specifications).
        # Current-model figure; the 2016 launch weight was not found.
        "wet_mass_kg": 152.0,
        "wheelbase_mm": 1330.0,
        "front_tire_size": "100/70R17",
        "rear_tire_size": "130/70R17",
        "cd": 0.81,
        "frontal_area_m2": 0.45,
    },
    source_name="spec_sheet",
)

TVS_APACHE_RTR_160_4V_2018 = spec_from_dict(
    {
        "manufacturer": "TVS",
        "model_name": "Apache RTR 160 4V",
        "model_code": "2018",
        "year_from": 2018,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 159,
        "bore_mm": 61.0,
        "stroke_mm": 54.1,
        "compression_ratio": 10.5,
        "cylinders": 1,
        "peak_power_hp": 16.8,
        "peak_power_rpm": 8400,
        "peak_torque_nm": 14.7,
        "peak_torque_rpm": 5750,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 5,
        "gear_ratios": [3.182, 1.909, 1.313, 0.987, 0.789],
        "front_sprocket": 16,
        "rear_sprocket": 48,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 129 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: TVS Motor Apache RTR
        # 160 4V leaflet PDF "Kerb Weight 146 kg"
        # (https://tvsmotor.com:443/tvs-apache/-/media/Brand-Pages/Apache/Brochure/Apache-160-4V-Leaflet.pdf).
        # Undated leaflet for the current dual-channel ABS bike; the 2018 weight was not
        # found.
        "wet_mass_kg": 146.0,
        "wheelbase_mm": 1320.0,
        "front_tire_size": "90/80R17",
        "rear_tire_size": "120/70R17",
        "cd": 0.82,
        "frontal_area_m2": 0.44,
    },
    source_name="spec_sheet",
)

# ────────────────────────────────────────────────────────
# Royal Enfield — heritage Indian brand, growing performance segment
# ────────────────────────────────────────────────────────

# ── Royal Enfield Continental GT 650 (2018-2024) ────────────────────────
# GEOMETRY CORRECTED 2026-08-08. This entry carried an 84.0 x 58.0 mm
# over-square twin; Royal Enfield's 648 cc air/oil-cooled 270-degree
# parallel twin is 78.0 x 67.8 mm at 9.5:1, identical in the Continental
# GT and the Interceptor. The 84 x 58 figures made the same engine look
# like two different engines depending on which of the two catalogue
# generations a DB row matched.
# Sources: Wikipedia "Royal Enfield Interceptor 650" and IndianAutosBlog's
#          leaked-specification piece (648 cc, 78 x 67.8 mm, SOHC 8-valve,
#          270-degree crank, ~47 bhp / 52 Nm, 6-speed with slipper clutch);
#          Royal Enfield Continental GT 650 technical specification.
# NOT changed (source spread, and outside the geometry defect): the 47.2 hp
# @ 7250 / 52 Nm @ 5250 figures here sit inside the published spread
# (47 PS @ 7250 with 52.3 Nm @ 5150 per RE Europe; 47 bhp @ 7100 with
# 52 Nm @ 5200 per Wikipedia), and the F17/R45 final drive still disagrees
# with gear_ratios.py's F14/R43 (and with the F16/R43 of the 2020-2024
# duplicate entry removed on 2026-11-10). Neither is sourced.
ROYAL_ENFIELD_CONTINENTAL_GT_650_2018 = spec_from_dict(
    {
        "manufacturer": "Royal Enfield",
        "model_name": "Continental GT 650",
        "model_code": "2018",
        "year_from": 2018,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 648,
        "bore_mm": 78.0,  # was 84.0
        "stroke_mm": 67.8,  # was 58.0
        "compression_ratio": 9.5,  # was 9.0
        "cylinders": 2,
        "peak_power_hp": 47.2,
        "peak_power_rpm": 7250,
        "peak_torque_nm": 52.0,
        "peak_torque_rpm": 5250,
        "fuel_system": "fi",
        "cooling": "air/oil",  # air/oil-cooled twin (was mislabelled liquid)
        "valve_config": "sohc",
        "gears": 6,
        "gear_ratios": [3.692, 2.105, 1.526, 1.179, 0.966, 0.814],
        "front_sprocket": 17,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # EPOCH 2026-11-10: was 202.0 - a published KERB figure (sources give
        # 198-214 kg kerb) stored as dry mass, so the importer added fluids on
        # top of it. 182.0 is the dry-convention figure the removed duplicate
        # carried.
        # 2026-12 kerb-weight fix: replaces the 182 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Total Motorcycle
        # 2019 Royal Enfield Continental GT 650 guide (reprints OEM spec, North America
        # launch) "Kerb Weight: 198 kg (no fuel); Fuel Capacity: 12.5 Ltr"
        # (https://www.totalmotorcycle.com/motorcycles/2019/2019-royal-enfield-continental-gt-650).
        # Royal Enfield's figure excludes fuel: 198 kg plus a full 12.5 L tank at 0.74
        # kg/L (the intake reviewer's no-fuel conversion) is 207.2 kg.
        "wet_mass_kg": 207.2,
        "wheelbase_mm": 1398.0,  # Autocar India / 1000PS (was 1412)
        "front_tire_size": "100/90R19",
        "rear_tire_size": "130/70R17",
        "cd": 0.85,
        "frontal_area_m2": 0.52,
    },
    source_name="spec_sheet",
)

# ── Royal Enfield Interceptor 650 (2018-2024) ───────────────────────────
# GEOMETRY CORRECTED 2026-08-08 — same defect and same sources as the
# Continental GT 650 entry above (the two share one engine): the 648 cc
# air/oil-cooled 270-degree parallel twin is 78.0 x 67.8 mm at 9.5:1, not
# 84.0 x 58.0 at 9.0:1.
ROYAL_ENFIELD_INTERCEPTOR_650_2018 = spec_from_dict(
    {
        "manufacturer": "Royal Enfield",
        "model_name": "Interceptor 650",
        "model_code": "2018",
        "year_from": 2018,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 648,
        "bore_mm": 78.0,  # was 84.0
        "stroke_mm": 67.8,  # was 58.0
        "compression_ratio": 9.5,  # was 9.0
        "cylinders": 2,
        "peak_power_hp": 47.2,
        "peak_power_rpm": 7250,
        "peak_torque_nm": 52.0,
        "peak_torque_rpm": 5250,
        "fuel_system": "fi",
        "cooling": "air/oil",  # air/oil-cooled twin (was mislabelled liquid)
        "valve_config": "sohc",
        "gears": 6,
        "gear_ratios": [3.692, 2.105, 1.526, 1.179, 0.966, 0.814],
        "front_sprocket": 17,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # EPOCH 2026-11-10: was 202.0 - a published KERB figure (sources give
        # 202-218 kg kerb) stored as dry mass, so the importer added fluids on
        # top of it. 181.0 is the dry-convention figure the removed duplicate
        # carried.
        # 2026-12 kerb-weight fix: replaces the 181 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Royal Enfield India
        # Interceptor 650 technical specifications PDF "Kerb weight: 202 kg (without
        # fuel); Fuel capacity: 13.7 litres"
        # (https://www.royalenfield.com/content/dam/royal-enfield/india/motorcycles/interceptor/specifications/Royal%20Enfield%20Interceptor%20650.pdf).
        # Royal Enfield's figure excludes fuel: 202 kg plus a full 13.7 L tank at 0.74
        # kg/L (the intake reviewer's no-fuel conversion) is 212.1 kg.
        "wet_mass_kg": 212.1,
        "wheelbase_mm": 1398.0,  # Autocar India (was 1412)
        "front_tire_size": "100/90R19",
        "rear_tire_size": "130/70R17",
        "cd": 0.86,
        "frontal_area_m2": 0.53,
    },
    source_name="spec_sheet",
)

ROYAL_ENFIELD_HIMALAYAN_450_2024 = spec_from_dict(
    {
        "manufacturer": "Royal Enfield",
        "model_name": "Himalayan 450",
        "model_code": "2024",
        "year_from": 2024,
        "year_to": 2024,
        "category": "adventure",
        "displacement_cc": 452,
        # 2026-12 geometry pass: was 79.0 x 73.0 mm (358 cc) and 40.0 hp @ 7,250,
        # 40 Nm @ 5,550. Royal Enfield prints 84 x 81.5 mm, 452 cc, 29.44 kW
        # (40.02 PS) @ 8,000 rpm and 40 Nm @ 5,500 rpm in both its new Himalayan
        # 450 and its North America technical specification sheets; motorcycle.com
        # 2027 Himalayan 450 spec agrees on the rpm. 29.44 kW = 39.5 hp.
        "bore_mm": 84.0,
        "stroke_mm": 81.5,
        "compression_ratio": 10.5,
        "cylinders": 1,
        "peak_power_hp": 39.5,
        "peak_power_rpm": 8000,
        "peak_torque_nm": 40.0,
        "peak_torque_rpm": 5500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [3.692, 2.105, 1.526, 1.179, 0.966, 0.814],
        "front_sprocket": 17,
        "rear_sprocket": 47,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 190 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Royal Enfield
        # Himalayan 450 technical specifications PDF "Kerb Weight (90% Fuel + Oil) 196
        # kg"
        # (https://www.royalenfield.com/content/dam/open-pdf/royal-enfield-new-himalayan-450-technical-specifications.pdf).
        "wet_mass_kg": 196.0,
        "wheelbase_mm": 1465.0,
        "front_tire_size": "90/90R21",
        "rear_tire_size": "130/80R17",
        "cd": 0.88,
        "frontal_area_m2": 0.54,
    },
    source_name="spec_sheet",
)

# ────────────────────────────────────────────────────────
# Yamaha — Indian market models
# ────────────────────────────────────────────────────────

YAMAHA_R15_V4_2021 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "YZF-R15 V4",
        "model_code": "2021",
        "year_from": 2021,
        "year_to": 2024,
        "category": "sport",
        "displacement_cc": 155,
        "bore_mm": 58.0,
        "stroke_mm": 58.7,
        "compression_ratio": 11.6,
        "cylinders": 1,
        "peak_power_hp": 18.1,
        "peak_power_rpm": 10000,
        "peak_torque_nm": 14.1,
        "peak_torque_rpm": 7500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # ACCURACY 2026-06-11: previous [3.533, 2.333, 1.722, 1.357, 1.129,
        # 0.966] cassette + 42T rear was unsourced (the 2026-04-28 note
        # claimed a "redesigned V4 gearbox" — no such redesign exists).
        # The V4 carries the V3's R155 6-speed box unchanged: 1st 34/12,
        # 2nd 30/16, 3rd 30/22, 4th 24/21, 5th 22/23, 6th 21/25; primary
        # 73/24 = 3.042; secondary 48/14 on a 428 chain.
        # Sources: Yamaha R15 V3/V4 service manual via ManualsLib;
        # ultimatespecs.com R15 V4 2023 (58.0x58.7, 11.6:1, 18.4 PS @
        # 10000 carried over); OEM kit listings (Rolon/DriveChain 14T/48T
        # 428 pitch for R15 V4).
        "gear_ratios": [2.833, 1.875, 1.364, 1.143, 0.957, 0.840],
        "primary_ratio": 3.042,
        "front_sprocket": 14,
        "rear_sprocket": 48,
        "chain_pitch": "428",
        # 2026-12 data audit: the 142.0 kg previously stored as dry mass is a
        # kerb (wet, full tank) weight, not a dry one. Published kerb weight:
        # Yamaha India 141 kg kerb (autocarindia.com yzf-r15-v4 specifications: "Kerb Weight 141 kg").
        "wet_mass_kg": 141.0,
        "wheelbase_mm": 1325.0,
        "front_tire_size": "100/80-17",
        "rear_tire_size": "140/70R17",
        # ACCURACY 2026-06-11: cd 0.69/fa 0.41 had the V4 at 5% MORE CdA
        # than the V3 (0.56/0.48) — backwards vs Yamaha's documented V4
        # aero improvement. Both were desk estimates; pair normalised to
        # V3 0.63x0.45 / V4 0.62x0.45.
        "cd": 0.62,
        "frontal_area_m2": 0.45,
    },
    source_name="spec_sheet",
)

YAMAHA_MT15_V2_2021 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "MT-15 V2",
        "model_code": "2021",
        "year_from": 2021,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 155,
        "bore_mm": 58.0,
        "stroke_mm": 58.7,
        "compression_ratio": 11.6,
        "cylinders": 1,
        "peak_power_hp": 18.1,
        "peak_power_rpm": 10000,
        "peak_torque_nm": 14.1,
        "peak_torque_rpm": 7500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # ACCURACY 2026-06-11: real R155 cassette (same box as R15 V3/V4,
        # see the R15 V4 entry); the MT-15 runs a shorter 52T rear vs the
        # R15's 48T. Source: Rolon NMR F348 OEM chain kit for MT-15
        # (14T/52T, 428 chain, 130 links).
        "gear_ratios": [2.833, 1.875, 1.364, 1.143, 0.957, 0.840],
        "primary_ratio": 3.042,
        "front_sprocket": 14,
        "rear_sprocket": 52,
        "chain_pitch": "428",
        # 2026-12 data audit: the 142.0 kg previously stored as dry mass is a
        # kerb (wet, full tank) weight, not a dry one. Published kerb weight:
        # Yamaha India 141 kg kerb (autocarindia.com mt-15-v2 specifications: "Kerb Weight 141 kg").
        "wet_mass_kg": 141.0,
        "wheelbase_mm": 1345.0,
        "front_tire_size": "110/70R17",
        "rear_tire_size": "140/70R17",
        "cd": 0.80,
        "frontal_area_m2": 0.46,
    },
    source_name="spec_sheet",
)

# Yamaha MT-15 as sold in Indonesia and Malaysia (MTN155, 2019-2024): the
# bike Otomotif and OtoRider tested. The "MT-15 V2" above is the Indian bike
# (18.1 hp at 10,000 rpm, 14.1 Nm at 7,500 rpm, 141 kg kerb); the Indonesian
# one is rated 14.2 kW (19.0 hp) at 10,000 rpm and 14.7 Nm at 8,500 rpm, the
# R15 V3's figures, and is lighter.
# Sources:
#   power/torque: Yamaha Indonesia's launch statement as printed by detikOto
#     (18 Jan 2019, https://oto.detik.com/motor/d-4390413/): "14,2 kW di
#     10.000 rpm dan torsi maksimum 14,7 Nm pada 8.500 rpm"; Otomotif's
#     launch spec of the same day (231608132) prints the same.
#   curb weight, gearbox, tyres, wheelbase, bore x stroke: Yamaha MTN155
#     owner's manual BHM-F8199-30, 1st edition June 2020 (Malaysia,
#     yamaha-motor.com.my BHM1-MTN155-FULL.pdf): curb 133 kg; 2.833 (34/12),
#     1.875 (30/16), 1.364 (30/22), 1.143 (24/21), 0.957 (22/23), 0.840
#     (21/25); 110/70-17 and 140/70-17; 1335 mm; 58.0 x 58.7 mm. It prints
#     no primary or secondary reduction.
#   sprockets: Yamaha MTN155 (BHM1) Malaysia parts catalogue, 1st edition
#     June 2020: "SPROCKET, DRIVE (14T)", "B8D-F5452-00 SPROCKET, DRIVEN
#     (52T)". The primary is the R15 V3's 3.042 (73/24, printed in the
#     Malaysian R15 owner's manual B2S-F8199-30); the MT-15 catalogue names
#     the gears (3C1-E6111-00, BK6-E6150-00) without tooth counts.
#   drag: the MT-15 V2's estimate (same bodywork).
# Every figure read twice, the second time blind
# (reports/entry_150_200_diagnosis_2026_12.md).
YAMAHA_MT15_INDONESIA_2019 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "MT-15 (Indonesia)",
        "model_code": "MTN155",
        "year_from": 2019,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 155,
        "bore_mm": 58.0,
        "stroke_mm": 58.7,
        "compression_ratio": 11.6,
        "cylinders": 1,
        "peak_power_hp": 19.04,  # 14.2 kW
        "peak_power_rpm": 10000,
        "peak_torque_nm": 14.7,
        "peak_torque_rpm": 8500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",
        "gears": 6,
        "gear_ratios": [2.833, 1.875, 1.364, 1.143, 0.957, 0.840],
        "primary_ratio": 3.042,
        "front_sprocket": 14,
        "rear_sprocket": 52,
        "chain_pitch": "428",
        "wet_mass_kg": 133.0,
        "wheelbase_mm": 1335.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "140/70-17",
        "cd": 0.80,
        "frontal_area_m2": 0.46,
    },
    source_name="spec_sheet",
)

YAMAHA_FZ_X_2021 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "FZ-X",
        "model_code": "2021",
        "year_from": 2021,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 149,
        # 2026-10 epoch: bore/stroke/CR were 52 x 70 / 11.0 — the FZ 149cc
        # air-cooled 2V is 57.3 x 57.9 mm, CR 9.6:1 (bikeleague.in FZ-X spec;
        # 91wheels FZ-X spec page).
        "bore_mm": 57.3,
        "stroke_mm": 57.9,
        "compression_ratio": 9.6,
        "cylinders": 1,
        # 2026-10 epoch: rpm points were 6000 / 4500 with 12.7 Nm
        # (inconsistent). Yamaha India rating 12.4 PS (12.2 hp) @ 7,250 rpm /
        # 13.3 Nm @ 5,500 rpm (team-bhp, 91wheels, bikeleague FZ-X specs).
        "peak_power_hp": 12.2,
        "peak_power_rpm": 7250,
        "peak_torque_nm": 13.3,
        "peak_torque_rpm": 5500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 5,
        "gear_ratios": [3.500, 1.846, 1.227, 0.923, 0.734],
        "front_sprocket": 16,
        "rear_sprocket": 48,
        # 2026-10 epoch: was "520". The FZ 149cc family (FZ V2/V3/FZ-X/V4)
        # runs a 428 chain (Diamond K224 kit "J428H-XR-128L", lrlmotors.com).
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 142 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Autocar India spec
        # page "Kerb Weight | 139 kg"
        # (https://www.autocarindia.com/bikes/yamaha/fz-x/specifications). Page shows
        # the current model; the launch-year figure was not separately published.
        "wet_mass_kg": 139.0,
        "wheelbase_mm": 1360.0,
        "front_tire_size": "100/90R17",
        "rear_tire_size": "130/70R17",
        "cd": 0.82,
        "frontal_area_m2": 0.47,
    },
    source_name="spec_sheet",
)

# ────────────────────────────────────────────────────────
# Honda — Indian market models
# ────────────────────────────────────────────────────────

HONDA_CBR250R_2011 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CBR 250R",
        "model_code": "2011",
        "year_from": 2011,
        "year_to": 2019,
        "category": "sport",
        "displacement_cc": 249,
        "bore_mm": 76.0,
        "stroke_mm": 55.0,
        "compression_ratio": 10.8,
        "cylinders": 1,
        # Rating: Honda's Japanese release of 15 Mar 2011 prints 20 kW (27 PS) at
        # 8,500 rpm and 23 N.m at 7,000 rpm; MOTORRAD's data for the European
        # 2011/2012 bike prints 26.4 PS (19.4 kW = 26.0 hp). The entry carried
        # 26 hp @ 8,000 and 22.6 Nm @ 6,500, 23.1 Nm at the power peak, above its
        # own peak torque (reports/engine_ratings_2026_12.md).
        "peak_power_hp": 26.0,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 23.0,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [3.083, 1.947, 1.435, 1.143, 0.971, 0.857],
        "front_sprocket": 17,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # 2026-12 data audit: the 160.0 kg previously stored as dry mass is a
        # kerb (wet, full tank) weight, not a dry one. Published kerb weight:
        # Honda US 2013 CBR250R: "Curb Weight 357 pounds" (161.9 kg, full tank; totalmotorcycle.com spec block).
        "wet_mass_kg": 162.0,
        "wheelbase_mm": 1335.0,
        "front_tire_size": "110/70R17",
        "rear_tire_size": "140/60R17",
        "cd": 0.70,
        "frontal_area_m2": 0.42,
    },
    source_name="spec_sheet",
)

HONDA_CB300R_2019 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CB 300R",
        "model_code": "2019",
        "year_from": 2019,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 286,
        "bore_mm": 76.0,
        "stroke_mm": 63.0,
        "compression_ratio": 10.7,
        "cylinders": 1,
        "peak_power_hp": 30.5,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 27.5,
        "peak_torque_rpm": 6100,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [3.133, 1.882, 1.357, 1.037, 0.842, 0.710],
        "front_sprocket": 17,
        "rear_sprocket": 41,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 168 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: American Honda 2019
        # CB300R specifications "Curb Weight: 317 lbs. (CB300R ABS)"
        # (https://hondanews.com/en-US/powersports/releases/release-44042217f67e4ee0b997261464f36828-2019-honda-cb300r-specifications).
        # 317 lb = 143.8 kg, ready to ride with a full tank.
        "wet_mass_kg": 143.8,
        "wheelbase_mm": 1350.0,
        "front_tire_size": "110/70R17",
        "rear_tire_size": "150/60R17",
        "cd": 0.79,
        "frontal_area_m2": 0.47,
    },
    source_name="spec_sheet",
)

# ── Honda Hornet 2.0 (2020-2024) ────────────────────────────────────────
# GEOMETRY CORRECTED 2026-08-08. The Hornet 2.0's 184.4 cc air-cooled
# single measures 61.0 x 63.1 mm (published bore 61.0 mm; the stroke
# follows from the published 184.4 cc swept volume). This entry had
# 64.0 x 57.0 and the 2024-2025 entry had 63.0 x 77.8 with a 194 cc
# displacement that does not exist — the same engine modelled three ways.
# Sources: 91Wheels / ZigWheels / BikeWale / Haritha Honda Hornet 2.0
#          specification (184.4 cc single, bore 61.0 mm, 17.03 bhp @ 8500,
#          15.9 Nm @ 6000, 142 kg kerb, 1355 mm wheelbase, 5-speed,
#          air-cooled).
# NOT changed (unsourced): this entry's 520 chain vs the 2024-2025 entry's
# 428 - a 520 chain on a 184 cc commuter is implausible but no OEM part
# reference was found; and the two entries' F16/R46 vs F17/R44 final drives
# still disagree (gear_ratios.py's Tier-1 entry backs F16/R46).
HONDA_HORNET_2_0_2020 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "Hornet 2.0",
        "model_code": "2020",
        "year_from": 2020,
        "year_to": 2026,  # EPOCH 2026-11-10: one row; the OBD-2B refresh kept the engine
        "category": "naked",
        "displacement_cc": 184.4,  # was 184
        "bore_mm": 61.0,  # was 64.0
        "stroke_mm": 63.1,  # was 57.0
        "compression_ratio": 10.0,
        "cylinders": 1,
        "peak_power_hp": 17.0,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 15.9,  # was 16.0 @ 6500
        "peak_torque_rpm": 6000,
        "fuel_system": "fi",
        "cooling": "air",  # air-cooled; was mislabelled liquid
        "valve_config": "dohc",
        "gears": 5,
        "gear_ratios": [3.313, 1.842, 1.157, 0.862, 0.688],
        "front_sprocket": 16,
        "rear_sprocket": 46,
        "chain_pitch": "520",
        # EPOCH 2026-11-10: 142 kg is the published KERB weight (Honda India);
        # recorded as wet so the importer does not add fluids on top of it.
        "wet_mass_kg": 142.0,
        "wheelbase_mm": 1355.0,  # published wheelbase (was 1320)
        "front_tire_size": "100/70R17",
        "rear_tire_size": "130/70R17",
        "cd": 0.80,
        "frontal_area_m2": 0.45,
    },
    source_name="spec_sheet",
)

# ────────────────────────────────────────────────────────
# Kawasaki — Indian market models
# ────────────────────────────────────────────────────────

KAWASAKI_NINJA_300_2013 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Ninja 300",
        "model_code": "2013",
        "year_from": 2013,
        "year_to": 2024,
        "category": "sport",
        "displacement_cc": 296,
        # 2026-12 geometry pass: was 65.0 x 70.0 mm, which gives 465 cc for two
        # cylinders. The 296 cc twin is 62 x 49 mm (Wikipedia Kawasaki Ninja 300;
        # motorcycle.com 2016 Ninja 300 spec).
        "bore_mm": 62.0,
        "stroke_mm": 49.0,
        "compression_ratio": 11.0,
        "cylinders": 2,
        # 2026-10 epoch: torque was 23.8 Nm @ 9000 (inconsistent — 39 hp @
        # 11,000 needs 25 Nm there). Kawasaki rating 39 PS (38.5 hp) @ 11,000
        # rpm / 27.0 Nm @ 10,000 rpm (1000ps.com 2013 Ninja 300 spec;
        # iamabiker spec sheet 38.45 hp @ 11,000 / 27 Nm @ 10,000).
        "peak_power_hp": 38.5,
        "peak_power_rpm": 11000,
        "peak_torque_nm": 27.0,
        "peak_torque_rpm": 10000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [3.360, 2.111, 1.542, 1.188, 0.966, 0.811],
        "front_sprocket": 17,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 167.6 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Total Motorcycle
        # (reprints Kawasaki USA/Canada/UK/Australia 2013 spec sheets) "Curb Mass 172 kg
        # / 174 kg (ABS)"
        # (https://www.totalmotorcycle.com/motorcycles/2013models/2013-Kawasaki-Ninja300R).
        # 2013 non-ABS figure; ABS is 174 kg.
        "wet_mass_kg": 172.0,
        "wheelbase_mm": 1340.0,
        "front_tire_size": "110/70R17",
        "rear_tire_size": "140/70R17",
        "cd": 0.69,
        "frontal_area_m2": 0.41,
    },
    source_name="spec_sheet",
)

KAWASAKI_NINJA_400_2018 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Ninja 400",
        "model_code": "2018",
        "year_from": 2018,
        "year_to": 2024,
        "category": "sport",
        "displacement_cc": 399,
        # 2026-12 engine-platform pass: was 71.0 x 80.0. Kawasaki prints 70.0 x 51.8 mm
        # (kawasaki.co.th Ninja 400 page; Kawasaki USA 2021 Ninja 400 ABS spec sheet). Read twice.
        "bore_mm": 70.0,
        "stroke_mm": 51.8,
        "compression_ratio": 10.8,
        "cylinders": 2,
        # 2026-10 epoch round 2: catalog power is the RATED (crank) figure —
        # the importer applies drivetrain losses itself — so the old 44.8 hp
        # rear-wheel dyno figure double-counted them. Kawasaki Canada /
        # North-American spec: 36 kW {49 PS} @ 10,000, 38 N.m @ 8,000
        # (https://www.totalmotorcycle.com/motorcycles/2018/2018-kawasaki-ninja-400abs-krt-review;
        # the EU A2 version is 33.4 kW {45 PS}). MotoStatz (US) tested the
        # North-American bike.
        "peak_power_hp": 48.3,
        "peak_power_rpm": 10000,
        "peak_torque_nm": 38.0,
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # 2026-10 epoch round 2: the previous "service manual p. 3-33"
        # cassette [2.846, 2.071, 1.700, 1.441, 1.241, 1.107], primary 2.073
        # (85/41) and 15/46 sprockets contradict Kawasaki's published Ninja
        # 400 data (Canadian + European spec, same gearing): primary 2.219
        # (71/32); 1st 2.929 (41/14) 2nd 2.056 (37/18) 3rd 1.619 (34/21) 4th
        # 1.333 (32/24) 5th 1.154 (30/26) 6th 1.037 (28/27); final 2.929
        # (41/14); wheelbase 1,370 mm; curb 166 kg (Canada) / 172-174 kg (EU,
        # ABS) — https://www.totalmotorcycle.com/motorcycles/2018/2018-kawasaki-ninja-400abs-krt-review
        "gear_ratios": [2.929, 2.056, 1.619, 1.333, 1.154, 1.037],
        "primary_ratio": 2.219,
        "front_sprocket": 14,
        "rear_sprocket": 41,
        "chain_pitch": "520",
        # Was 168 kg "dry" (above the 166 kg curb). Dry ~= curb 166 - full
        # 14 L tank x 0.74 kg/L (10.4) = 155.6 kg; oil + coolant ignored
        # (not published; the importer adds its own fluid payload).
        # Kerb weight: Ultimate Motorcycling, 2018 Kawasaki Ninja 400 First
        # Look (Dec 2017), spec list prints "Curb Weight: 366 pounds (368.2 CA
        # model)". Replaces the 155.6 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 166.0,
        "wheelbase_mm": 1370.0,
        "front_tire_size": "110/70R17",
        "rear_tire_size": "150/60R17",  # corrected from 140/70R17
        "cd": 0.69,
        "frontal_area_m2": 0.41,
    },
    source_name="spec_sheet",
)

KAWASAKI_Z650_2017 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Z 650",
        "model_code": "2017",
        "year_from": 2017,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 649,
        "bore_mm": 68.0,
        "stroke_mm": 88.0,
        "compression_ratio": 10.2,
        "cylinders": 2,
        # The 68.3 hp this row carried is 50.2 kW in PS. motorcyclespecs rates 8,500 rpm
        # and 65.7 Nm at 7,000 against the stored 8,000 and 63.8 Nm at 6,700: left for
        # the rated-rpm pass.
        "rated_power": {
            "kw": 50.2,
            "reads": [
                "motorcyclespecs Z650 2017: '50.2 kW / 67.3 hp @ 8500 rpm'",
                "Motorrad & Reisen Z650 2017-2026: '68 PS ( 50 kW ) bei 8.000 U/min' (within 0.4 %)",
            ],
        },
        "peak_power_hp": 67.3,
        "peak_power_rpm": 8000,
        "peak_torque_nm": 63.8,
        "peak_torque_rpm": 6700,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [3.133, 2.091, 1.521, 1.222, 1.034, 0.900],
        "front_sprocket": 17,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # 2026-12 data audit: the 187.0 kg previously stored as dry mass is the
        # published kerb (wet, full tank) figure. Source:
        # Kawasaki 187 kg wet (motorcycle.com 2017 Z650 ABS specs: "Wet Weight 412.3 lb / 187 kg").
        "wet_mass_kg": 187.0,
        "wheelbase_mm": 1410.0,
        "front_tire_size": "110/70R17",
        "rear_tire_size": "150/60R17",
        "cd": 0.80,
        "frontal_area_m2": 0.49,
    },
    source_name="spec_sheet",
)

# ────────────────────────────────────────────────────────
# Triumph — growing in Indian performance segment
# ────────────────────────────────────────────────────────

TRIUMPH_SPEED_400_2023 = spec_from_dict(
    {
        "manufacturer": "Triumph",
        "model_name": "Speed 400",
        "model_code": "2023",
        "year_from": 2023,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 398,
        # 2026-12 engine-platform pass: bore and stroke were 90.0 x 62.0 and power 40.0 (the PS
        # figure). Triumph prints 89.0 x 64.0 mm and EC 40 PS / 39.5 bhp @ 8,000 rpm
        # (triumphmotorcycles.co.uk and .com.au Speed 400 specification pages). Read twice.
        "bore_mm": 89.0,
        "stroke_mm": 64.0,
        "compression_ratio": 11.0,
        "cylinders": 1,
        "peak_power_hp": 39.5,
        "peak_power_rpm": 8000,
        "peak_torque_nm": 37.5,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [3.095, 1.952, 1.410, 1.090, 0.893, 0.756],
        "front_sprocket": 17,
        "rear_sprocket": 44,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 188 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Triumph Motorcycles
        # UK "Wet Weight 170 kg"
        # (https://www.triumphmotorcycles.co.uk/motorcycles/classic/speed-400/speed-400-2024).
        "wet_mass_kg": 170.0,
        "wheelbase_mm": 1402.0,
        "front_tire_size": "110/70R17",
        "rear_tire_size": "150/60R17",
        "cd": 0.81,
        "frontal_area_m2": 0.48,
    },
    source_name="spec_sheet",
)

TRIUMPH_SPEED_TWIN_900_2019 = spec_from_dict(
    {
        "manufacturer": "Triumph",
        "model_name": "Speed Twin 900",
        "model_code": "2019",
        "year_from": 2019,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 900,
        "bore_mm": 81.0,
        "stroke_mm": 86.0,
        "compression_ratio": 11.0,
        "cylinders": 2,
        # Triumph rates 80 Nm at 3,800 rpm; the stored 7,700 rpm and 80 Nm at 5,900 are
        # left for the rated-rpm pass.
        "rated_power": {
            "kw": 47.8,
            "reads": [
                "Triumph UK Speed Twin 900 specification: 'Max Power EC 65 PS / 64 bhp (47.8 kW) @ 7,500 rpm'",
                "Triumph 2019 Street Twin media kit: '65PS / 64 BHP (48 kW) @ 7,500 rpm' (within 0.4 %)",
            ],
        },
        "peak_power_hp": 64.1,
        "peak_power_rpm": 7700,
        "peak_torque_nm": 80.0,
        "peak_torque_rpm": 5900,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [3.316, 2.240, 1.628, 1.245, 1.025, 0.876],
        "front_sprocket": 17,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the stored figure is Triumph's published dry weight
        # for the start of this band. Source: motorcycle.com spec page, 2019 Triumph
        # Street Twin "Dry Weight (lbs/kg) 436.5 / 198"
        # (https://www.motorcycle.com/specs/triumph/standard/2019/street-twin/base/detail.html).
        # The 2019 bike was sold as the Street Twin. Triumph quotes 216 kg wet for the
        # 2023 Speed Twin 900.
        # Kerb weight: Triumph, Speed Twin 900 2023 (previous model year)
        # specification prints "Wet Weight | 476 lb (216 kg)". Replaces the 198
        # kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 216.0,
        "raw_data": {"dry_mass_label": "Dry Weight"},
        "wheelbase_mm": 1425.0,
        "front_tire_size": "110/70R17",
        "rear_tire_size": "150/60R17",
        "cd": 0.81,
        "frontal_area_m2": 0.49,
    },
    source_name="spec_sheet",
)

# ────────────────────────────────────────────────────────
# Husqvarna — modern lightweight middleweight platform
# ────────────────────────────────────────────────────────

HUSQVARNA_SVARTPILEN_401_2020 = spec_from_dict(
    {
        "manufacturer": "Husqvarna",
        "model_name": "Svartpilen 401",
        "model_code": "2020",
        "year_from": 2020,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 373,
        "bore_mm": 89.0,
        "stroke_mm": 60.0,
        "compression_ratio": 12.5,
        "cylinders": 1,
        # Rating: 44 PS (32 kW) at 9,000 rpm and 37 Nm at 7,000 rpm, the KTM
        # 373 cc single's rating (Motorrad & Reisen, 'Husqvarna Vitpilen 401
        # und Svartpilen 401', 8 Feb 2022, model year 2022). The entry carried
        # 8,000 / 6,500 rpm and 43.5 hp, the 44 PS read as hp (32 kW is
        # 42.9 hp). reports/ktm_373_ratings_2026_12.md.
        "peak_power_hp": 42.9,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 37.0,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [3.230, 2.153, 1.571, 1.272, 1.089, 0.927],
        "front_sprocket": 16,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # Kerb weight: Motorcycle.com, 2018 Husqvarna Vitpilen & Svartpilen 401
        # first ride review prints "increasing the Svartpilen's weight to 343
        # lbs on our official scales.". Replaces the 148 kg this entry stored
        # as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 155.6,
        "wheelbase_mm": 1365.0,
        "front_tire_size": "110/70R17",
        "rear_tire_size": "150/60R17",
        "cd": 0.80,
        "frontal_area_m2": 0.48,
    },
    source_name="spec_sheet",
)

HUSQVARNA_VITPILEN_401_2020 = spec_from_dict(
    {
        "manufacturer": "Husqvarna",
        "model_name": "Vitpilen 401",
        "model_code": "2020",
        "year_from": 2020,
        "year_to": 2024,
        "category": "sport",
        "displacement_cc": 373,
        "bore_mm": 89.0,
        "stroke_mm": 60.0,
        "compression_ratio": 12.5,
        "cylinders": 1,
        # Rating: 44 PS (32 kW) at 9,000 rpm and 37 Nm at 7,000 rpm, the KTM
        # 373 cc single's rating (Motorrad & Reisen, 'Husqvarna Vitpilen 401
        # und Svartpilen 401', 8 Feb 2022, model year 2022). The entry carried
        # 8,000 / 6,500 rpm and 43.5 hp, the 44 PS read as hp (32 kW is
        # 42.9 hp). reports/ktm_373_ratings_2026_12.md.
        "peak_power_hp": 42.9,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 37.0,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [3.230, 2.153, 1.571, 1.272, 1.089, 0.927],
        "front_sprocket": 16,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # Kerb weight: Motorcycle.com, 2018 Husqvarna Vitpilen & Svartpilen 401
        # first ride review prints "At 339 lbs soaking wet, the Vitpilen 401 is
        # an incredibly flickable motorcycle.". Replaces the 148 kg this entry
        # stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 153.8,
        "wheelbase_mm": 1365.0,
        "front_tire_size": "110/70R17",
        "rear_tire_size": "150/60R17",
        "cd": 0.68,
        "frontal_area_m2": 0.41,
    },
    source_name="spec_sheet",
)

# ────────────────────────────────────────────────────────
# Hero — budget entry-level drag competitor
# ────────────────────────────────────────────────────────

HERO_XTREME_160R_2020 = spec_from_dict(
    {
        "manufacturer": "Hero",
        "model_name": "Xtreme 160R",
        "model_code": "2020",
        "year_from": 2020,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 163,
        "bore_mm": 65.0,
        "stroke_mm": 61.5,
        "compression_ratio": 10.2,
        "cylinders": 1,
        "peak_power_hp": 15.2,
        "peak_power_rpm": 8000,
        "peak_torque_nm": 14.0,
        "peak_torque_rpm": 5500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [3.500, 1.846, 1.227, 0.923, 0.734],
        "front_sprocket": 16,
        "rear_sprocket": 50,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 128 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Autocar India spec
        # page, Hero Xtreme 160R (2V) "The Xtreme 160R has a 790mm seat height and a
        # kerb weight of 139.5kg."
        # (https://www.autocarindia.com/bikes/hero-motocorp/xtreme-160r/specifications).
        # Current 2V page; one weight for both disc variants.
        "wet_mass_kg": 139.5,
        "wheelbase_mm": 1310.0,
        "front_tire_size": "80/100R17",
        "rear_tire_size": "120/70R17",
        "cd": 0.83,
        "frontal_area_m2": 0.44,
    },
    source_name="spec_sheet",
)

# ────────────────────────────────────────────────────────
# International Market Expansion (April 2026)
# ────────────────────────────────────────────────────────
# Sources: manufacturer spec sheets, MCN dyno tests,
# Cycle World / Motorcyclist data sheets, bikez.com cross-ref

# ── Yamaha (international additions) ───────────────────

YAMAHA_R7_2022 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "YZF-R7",
        "model_code": "2022",
        "year_from": 2022,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 689,
        "bore_mm": 80.0,
        "stroke_mm": 68.6,
        "compression_ratio": 11.5,
        "cylinders": 2,
        # motorcyclespecs prints 55 kW, the 2018 MT-07's figure (1.9 % high).
        "rated_power": {
            "kw": 54.0,
            "reads": [
                "motofichas YZF-R7 2022-2025: '73.4 CV (53,99 kW) a 8.750 rpm'",
                "Motorrad & Reisen R7 2021-2024: '73 PS ( 54 kW ) bei 8.750 U/min'",
            ],
        },
        "peak_power_hp": 72.4,
        "peak_power_rpm": 8750,
        "peak_torque_nm": 67.0,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.846, 2.125, 1.631, 1.300, 1.090, 0.964],
        "front_sprocket": 16,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # 2026-12 data audit: the 188.0 kg previously stored as dry mass is the
        # published kerb (wet, full tank) figure. Source:
        # Yamaha 188 kg wet (motorcyclespecs.co.za yamaha_r7_22: "Wet Weight 188 kg").
        "wet_mass_kg": 188.0,
        "wheelbase_mm": 1395.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.65,
        "frontal_area_m2": 0.42,
    },
    source_name="spec_sheet",
)

YAMAHA_XSR900_2022 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "XSR900",
        "model_code": "2022",
        "year_from": 2022,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 890,
        "bore_mm": 78.0,
        "stroke_mm": 62.1,
        "compression_ratio": 11.5,
        "cylinders": 3,
        "rated_power": {
            "kw": 87.5,
            "reads": [
                "motorcyclespecs XSR900 2022: '117.4 hp / 87.5 kW @ 10000 rpm'",
                "1000PS XSR900 2022: 'Engine power 119 HP' at '10,000 rpm' (PS; 119 PS = 87.5 kW)",
            ],
        },
        "peak_power_hp": 117.3,
        "peak_power_rpm": 10000,
        "peak_torque_nm": 93.0,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.666, 2.000, 1.619, 1.333, 1.111, 0.966],
        "front_sprocket": 16,
        "rear_sprocket": 45,
        "chain_pitch": "525",
        # 2026-12 data audit: the 193.0 kg previously stored as dry mass is the
        # published kerb (wet, full tank) figure. Source:
        # Yamaha 193 kg wet (moto-data.net xsr-900-2022: "Wet Weight 193 kg").
        "wet_mass_kg": 193.0,
        "wheelbase_mm": 1495.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.82,
        "frontal_area_m2": 0.52,
    },
    source_name="spec_sheet",
)

YAMAHA_VMAX_2009 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "VMAX 1700",
        "model_code": "2009",
        "year_from": 2009,
        "year_to": 2020,
        # April 24, 2026 — recategorized "muscle" (was "cruiser"). VMAX is
        # NOT a chrome-cruiser body shape — it's a stub-tail muscle bike
        # with a streamlined fuel-tank-and-airbox cluster more akin to a
        # naked sport-tourer aero profile. The "cruiser" category factor
        # was applying a 1.35× inertia multiplier (heavy-flywheel
        # convention) which doesn't match VMAX's high-rev V-Boost engine
        # design. "naked" gets a 1.0× factor — closer to physical truth.
        "category": "naked",
        "displacement_cc": 1679,
        "bore_mm": 90.0,
        "stroke_mm": 66.0,
        "compression_ratio": 11.3,
        "cylinders": 4,
        "peak_power_hp": 197.0,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 166.8,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 5,
        "gear_ratios": [2.294, 1.555, 1.217, 1.000, 0.806],
        "front_sprocket": 18,
        "rear_sprocket": 46,
        # 2026-10 epoch: was "530" — the VMAX 1700 is SHAFT drive (Yamaha
        # 2009 VMAX launch spec "Transmission 5-speed... Final Drive Shaft",
        # thekneeslider.com official specifications; 1000ps.com "prop
        # shaft"). The 18/46 sprocket pair below is kept as the effective
        # final ratio (2.556) — UNVERIFIED: dealer listings (bikesales.com.au)
        # quote a 3.082 secondary + 1.509 primary and a 2.375/1.810/1.400/
        # 1.115/0.935 box that does not match this entry's cassette either.
        "chain_pitch": "shaft",
        # 2026-12 kerb-weight fix: the 310 kg previously stored as dry mass is the
        # published kerb figure. Source: Motorcycle.com spec page "Wet Weight (lbs/kg)
        # 683 / 309.8"
        # (https://www.motorcycle.com/specs/yamaha/standard/2009/v-max/base/detail.html).
        # 683 lb = 309.8 kg, US 2009 model with a full tank.
        "wet_mass_kg": 309.8,
        "wheelbase_mm": 1700.0,
        "front_tire_size": "120/70R18",
        "rear_tire_size": "200/50R18",
        # April 24, 2026 — Cd lowered 0.85 → 0.55. Original spec was an
        # upright-stance Cd; VMAX in any meaningful drag-strip launch is
        # ridden tucked over the tank, with the aero profile dominated by
        # the bike's flat tank + small front fairing.
        # UNVERIFIED (December 2026): this note had cited "0.55-0.65 (Yamaha
        # press kit + MCN tunnel)", and neither could be traced. Yamaha's
        # Technical Review article on the 2008 VMAX
        # (https://global.yamaha-motor.com/jp/profile/technical/product/pdf/browse/44ss02.pdf)
        # gives no aero figure, and no MCN tunnel test was found. The value is kept until a second
        # test or a measured top speed allows a held-out check: Cycle
        # World's test traps 4.5 km/h high at the test bike's own dyno power
        # and weight (reports/quick_classes_split_2026_12.md, section 4).
        "cd": 0.55,
        "frontal_area_m2": 0.58,
        # Factory limiter: VMAX 1700 is electronically limited to 220 km/h
        # (137 mph) — widely documented in period tests (2026-08-08).
        "speed_limiter_kmh": 220.0,
    },
    source_name="spec_sheet",
)

# ── Honda (international additions) ────────────────────

HONDA_CB650R_2021 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CB650R",
        "model_code": "2021",
        "year_from": 2021,
        "year_to": 2025,
        "category": "naked",
        "displacement_cc": 649,
        "bore_mm": 67.0,
        "stroke_mm": 46.0,
        "compression_ratio": 11.6,
        "cylinders": 4,
        "rated_power": {
            "kw": 70.0,
            "reads": [
                "motorcyclespecs CB650R 2021: '70kW / 94 hp @ 12000rpm'",
                "Motorrad & Reisen CB650R 2021: '95 PS ( 70 kW ) bei 12.000 U/min'",
            ],
        },
        "peak_power_hp": 93.9,
        "peak_power_rpm": 12000,
        "peak_torque_nm": 63.0,
        "peak_torque_rpm": 8500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.571, 1.944, 1.590, 1.333, 1.153, 1.035],
        "front_sprocket": 15,
        "rear_sprocket": 42,
        "chain_pitch": "525",
        # 2026-12 kerb-weight fix: the 202 kg previously stored as dry mass is the
        # published kerb figure. Source: Padgett's Motorcycles (Honda dealer) reprint of
        # Honda Motor Europe 22YM CB650R press kit "Kerb Weight | 202.5kg"
        # (https://www.padgettsmotorcycles.com/?p=42447).
        "wet_mass_kg": 202.5,
        "wheelbase_mm": 1450.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.80,
        "frontal_area_m2": 0.50,
    },
    source_name="spec_sheet",
)

HONDA_CBR500R_2022 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CBR500R",
        "model_code": "2022",
        "year_from": 2022,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 471,
        "bore_mm": 67.0,
        "stroke_mm": 66.8,
        "compression_ratio": 10.7,
        "cylinders": 2,
        "peak_power_hp": 47.0,
        "peak_power_rpm": 8600,
        "peak_torque_nm": 43.2,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [3.285, 2.105, 1.600, 1.300, 1.090, 0.967],
        "front_sprocket": 15,
        "rear_sprocket": 41,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 192 kg previously stored as dry mass is the
        # published kerb figure. Source: Padgett's Motorcycles (Honda dealer) reprint of
        # Honda Motor Europe 22YM CBR500R press kit "Kerb Weight | 192kg"
        # (https://www.padgettsmotorcycles.com/?p=42417).
        "wet_mass_kg": 192.0,
        "wheelbase_mm": 1410.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "160/60ZR17",
        "cd": 0.67,
        "frontal_area_m2": 0.43,
    },
    source_name="spec_sheet",
)

HONDA_REBEL_1100_2021 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "Rebel 1100",
        "model_code": "2021",
        "year_from": 2021,
        "year_to": 2026,
        "category": "cruiser",
        "displacement_cc": 1084,
        "bore_mm": 92.0,
        "stroke_mm": 81.4,
        "compression_ratio": 10.1,
        "cylinders": 2,
        "peak_power_hp": 86.0,
        "peak_power_rpm": 7000,
        "peak_torque_nm": 98.0,
        "peak_torque_rpm": 4750,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",
        "gears": 6,
        "gear_ratios": [2.562, 1.894, 1.454, 1.181, 0.969, 0.827],
        "front_sprocket": 16,
        "rear_sprocket": 40,
        "chain_pitch": "520",
        # Kerb weight: American Honda press site (hondanews.com), 2022 Honda
        # Rebel 1100 Specifications prints "Curb Weight* 509 lbs. 487 lbs.
        # *Includes all standard equipment, required fluids and full tank of
        # fuel—ready to ride". Replaces the 209 kg this entry stored as dry
        # mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 220.9,
        "wheelbase_mm": 1520.0,
        "front_tire_size": "130/70R18",
        "rear_tire_size": "180/65R16",
        "cd": 0.88,
        "frontal_area_m2": 0.55,
    },
    source_name="spec_sheet",
)

# ── Kawasaki (international additions) ─────────────────

KAWASAKI_ZX4RR_2023 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Ninja ZX-4RR",
        "model_code": "2023",
        "year_from": 2023,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 399,
        "bore_mm": 57.0,
        "stroke_mm": 39.1,
        "compression_ratio": 12.3,
        "cylinders": 4,
        # Rating: Kawasaki UK ZX-4RR: "57.0 kW {77 PS} / 14,500 rpm" (58.7 kW
        # with ram air; the simulator adds ram air itself), "39.0 N.m / 13,000
        # rpm". The entry carried 77 hp (the PS figure) and 37.2 Nm @ 11,000
        # (reports/engine_ratings_2026_12.md).
        "peak_power_hp": 76.4,
        "peak_power_rpm": 14500,
        "peak_torque_nm": 39.0,
        "peak_torque_rpm": 13000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [3.090, 2.437, 1.904, 1.560, 1.347, 1.208],
        "front_sprocket": 14,
        "rear_sprocket": 46,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 189 kg previously stored as dry mass is the
        # published kerb figure. Source: Kawasaki Motors Corp. USA spec sheet, 2023
        # Ninja ZX-4RR KRT Edition "Curb Weight 414.5 lb*"
        # (https://kawasaki.com/en-us/products/ProductSpecSheetPDF/2023-ninja-zx-4rr-krt-edition).
        # 414.5 lb = 188 kg; Kawasaki's curb weight includes all fluids and a full tank.
        "wet_mass_kg": 188.0,
        "wheelbase_mm": 1380.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "160/60ZR17",
        "cd": 0.64,
        "frontal_area_m2": 0.40,
    },
    source_name="spec_sheet",
)

KAWASAKI_Z_H2_2020 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Z H2",
        "model_code": "2020",
        "year_from": 2020,
        "year_to": 2025,
        "category": "naked",
        "displacement_cc": 998,
        "bore_mm": 76.0,
        "stroke_mm": 55.0,
        "compression_ratio": 11.2,
        "cylinders": 4,
        "peak_power_hp": 197.3,
        "peak_power_rpm": 11000,
        "peak_torque_nm": 137.3,
        "peak_torque_rpm": 8500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.600, 2.000, 1.667, 1.444, 1.296, 1.185],
        "front_sprocket": 16,
        "rear_sprocket": 42,
        "chain_pitch": "525",
        # 2026-12 kerb-weight fix: the 240 kg previously stored as dry mass is the
        # published kerb figure. Source: Kawasaki Motors Corp. USA spec sheet, 2020 Z H2
        # "Curb Weight 527.0 lb*"
        # (https://www.kawasaki.com/en-us/products/ProductSpecSheetPDF/2020-z-h2). 527.0
        # lb = 239 kg; Kawasaki's curb weight includes all fluids and a full tank.
        "wet_mass_kg": 239.0,
        "wheelbase_mm": 1455.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/55ZR17",
        "cd": 0.82,
        "frontal_area_m2": 0.54,
    },
    source_name="spec_sheet",
)

KAWASAKI_VULCAN_S_2015 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Vulcan S",
        "model_code": "2015",
        "year_from": 2015,
        "year_to": 2026,
        "category": "cruiser",
        "displacement_cc": 649,
        "bore_mm": 83.0,
        "stroke_mm": 60.0,
        "compression_ratio": 10.8,
        "cylinders": 2,
        # Rating: Kawasaki Europe 2017 brochure "45.0 kW {61 PS} / 7,500 rpm",
        # "63.0 N.m / 6,600 rpm". 45.0 kW = 60.3 hp; the entry carried the PS
        # figure (reports/engine_ratings_2026_12.md).
        "rated_power": {
            "kw": 45.0,
            "reads": [
                "Motorrad & Reisen Vulcan S 2015-2026: '61 PS ( 45 kW ) bei 7.500 U/min'",
                "soymotero Vulcan S: '61 CV a 7.500 rpm' (44.9 kW, within 0.3 %)",
            ],
        },
        "peak_power_hp": 60.3,
        "peak_power_rpm": 7500,
        "peak_torque_nm": 63.0,
        "peak_torque_rpm": 6600,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.846, 2.125, 1.631, 1.300, 1.090, 0.964],
        "front_sprocket": 15,
        "rear_sprocket": 46,
        "chain_pitch": "520",
        # 2026-12 data audit: the 226.0 kg previously stored as dry mass is the
        # published kerb (wet, full tank) figure. Source:
        # Kawasaki US Vulcan S ABS spec sheet: "Curb Weight 498.3 lb" (226.0 kg, full tank).
        "wet_mass_kg": 226.0,
        "wheelbase_mm": 1575.0,
        "front_tire_size": "120/70R18",
        "rear_tire_size": "160/60R17",
        "cd": 0.88,
        "frontal_area_m2": 0.55,
    },
    source_name="spec_sheet",
)

# ── Suzuki (international additions) ───────────────────

SUZUKI_SV650_2016 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "SV650",
        "model_code": "2016",
        "year_from": 2016,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 645,
        "bore_mm": 81.0,
        "stroke_mm": 62.6,
        "compression_ratio": 11.2,
        "cylinders": 2,
        "rated_power": {
            "kw": 56.0,
            "reads": [
                "motorcyclespecs SV650 2016: '56 kW / 75 hp @ 8500 rpm'",
                "Motorrad & Reisen SV650 2016: '76 PS ( 56 kW ) bei 8.500 U/min'",
            ],
        },
        "peak_power_hp": 75.1,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 64.0,
        "peak_torque_rpm": 8100,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.562, 1.894, 1.454, 1.181, 0.969, 0.827],
        "front_sprocket": 15,
        "rear_sprocket": 46,
        "chain_pitch": "525",
        # 2026-12 data audit: the 197.0 kg previously stored as dry mass is the
        # published kerb (wet, full tank) figure. Source:
        # Suzuki 197 kg curb ABS / 195 kg non-ABS (suzukicycles.org SV650 2017-on spec).
        "wet_mass_kg": 197.0,
        "wheelbase_mm": 1450.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "160/60ZR17",
        "cd": 0.82,
        "frontal_area_m2": 0.52,
    },
    source_name="spec_sheet",
)

SUZUKI_GSX8S_2023 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "GSX-8S",
        "model_code": "2023",
        "year_from": 2023,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 776,
        "bore_mm": 84.0,
        "stroke_mm": 70.0,
        "compression_ratio": 12.8,
        "cylinders": 2,
        # Suzuki Japan prints 59 kW (80 PS) at 8,500 rpm for the Japanese market;
        # the European figure is 61 kW.
        "rated_power": {
            "kw": 61.0,
            "reads": [
                "Le Repaire des Motards GSX-8S 2023: '82,9 ch (61 kW) à 8.500 tours/minute'",
                "Motorrad & Reisen GSX-8S 2023: '83 PS ( 61 kW ) bei 8.500 U/min'",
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
        "gear_ratios": [2.416, 1.764, 1.380, 1.125, 0.961, 0.851],
        "front_sprocket": 14,
        "rear_sprocket": 46,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 202 kg previously stored as dry mass is the
        # published kerb figure. Source: Suzuki Motor USA (suzukicycles.com) 2026 GSX-8S
        # specifications "Curb Weight 202 kg (445 lb.)"
        # (https://www.suzukicycles.com/street/2026/gsx-8s).
        "wet_mass_kg": 202.0,
        "wheelbase_mm": 1465.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.81,
        "frontal_area_m2": 0.51,
    },
    source_name="spec_sheet",
)

SUZUKI_KATANA_2019 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "Katana",
        "model_code": "2019",
        "year_from": 2019,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 999,
        "bore_mm": 73.4,
        "stroke_mm": 59.0,
        "compression_ratio": 12.2,
        "cylinders": 4,
        "rated_power": {
            "kw": 110.0,
            "reads": [
                "Suzuki (Greece) KATANA press information: 'Max power 110kW/10,000rpm', '110kW (150PS)'",
                "1000PS Katana 2019: 'Engine power 150 HP' at '10,000 rpm' (1000PS prints PS as HP)",
            ],
        },
        "peak_power_hp": 147.5,
        "peak_power_rpm": 10000,
        "peak_torque_nm": 108.0,
        "peak_torque_rpm": 9500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [
            2.571,
            1.894,
            1.571,
            1.381,
            1.238,
            1.130,
        ],  # GSX-S1000 platform SM 99500-39390-01E
        "front_sprocket": 17,
        "rear_sprocket": 44,
        "chain_pitch": "525",
        # 2026-12 data audit: the 215.0 kg previously stored as dry mass is the
        # published kerb (wet, full tank) figure. Source:
        # Suzuki 215 kg curb (cyclechaos Suzuki Katana 2019+: "Curb (wet) weight 215 kg").
        "wet_mass_kg": 215.0,
        "wheelbase_mm": 1460.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.80,
        "frontal_area_m2": 0.52,
    },
    source_name="spec_sheet",
)

# ── Ducati (international additions) ───────────────────

DUCATI_PANIGALE_V4R_2019 = spec_from_dict(
    {
        "manufacturer": "Ducati",
        "model_name": "Panigale V4R",
        "model_code": "2019",
        "year_from": 2019,
        "year_to": 2025,
        "category": "sport",
        "displacement_cc": 998,
        "bore_mm": 81.0,
        "stroke_mm": 48.4,
        "compression_ratio": 14.0,
        "cylinders": 4,
        # 2026-12 litre-sport 195+ audit: was 221 (Ducati's 221 CV). 162 kW @ 15,250
        # rpm, 112 Nm @ 11,500 (Cycle News 4 Nov 2018 '221 hp (162 kW) at 15,250 rpm';
        # motorcyclespecs the same). 162 kW = 217.2 hp. The Euro 5 bike (2021+) is 160.4
        # kW @ 15,500 / 111.3 Nm @ 12,000 (Ducati scheda): this row spans both.
        "peak_power_hp": 217.2,
        "peak_power_rpm": 15250,
        "peak_torque_nm": 112.0,
        "peak_torque_rpm": 11500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.466, 2.066, 1.762, 1.545, 1.380, 1.260],
        "front_sprocket": 16,
        "rear_sprocket": 39,
        "chain_pitch": "520",
        # Kerb weight: Total Motorcycle 2019 Ducati Panigale V4 R guide
        # (reprints Ducati spec sheet) prints "Kerb weight 193 kg (425 lb)".
        # Replaces the 172 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 193.0,
        "wheelbase_mm": 1471.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/55ZR17",
        "cd": 0.62,
        "frontal_area_m2": 0.42,
    },
    source_name="spec_sheet",
)

DUCATI_DIAVEL_V4_2023 = spec_from_dict(
    {
        "manufacturer": "Ducati",
        "model_name": "Diavel V4",
        "model_code": "2023",
        "year_from": 2023,
        "year_to": 2026,
        "category": "cruiser",
        "displacement_cc": 1158,
        # 2026-12 geometry pass: bore was 81.0 mm, which gives 1,103 cc. Ducati prints
        # 83 x 53.5 mm (ducati.com Diavel V4; motorcycle.com and bikez 2023 Diavel
        # V4). Power was 168.0, Ducati's 168 PS taken as hp: Ducati prints 123.5 kW,
        # Goodwood 168 PS (124 kW). 168 PS = 165.7 hp.
        "bore_mm": 83.0,
        "stroke_mm": 53.5,
        "compression_ratio": 14.0,
        "cylinders": 4,
        "peak_power_hp": 165.7,
        "peak_power_rpm": 10750,
        "peak_torque_nm": 126.0,
        "peak_torque_rpm": 7500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.466, 1.944, 1.545, 1.333, 1.178, 1.062],
        "front_sprocket": 17,
        "rear_sprocket": 44,
        "chain_pitch": "525",
        # Kerb weight: Total Motorcycle 2023 Ducati Diavel V4 guide (reprints
        # Ducati spec sheet and press text) prints "KERB WEIGHT 236 kg (520
        # lb)". Replaces the 211 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 236.0,
        "wheelbase_mm": 1590.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "240/45ZR17",
        "cd": 0.80,
        "frontal_area_m2": 0.54,
    },
    source_name="spec_sheet",
)

DUCATI_SCRAMBLER_1100_2018 = spec_from_dict(
    {
        "manufacturer": "Ducati",
        "model_name": "Scrambler 1100",
        "model_code": "2018",
        "year_from": 2018,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 1079,
        "bore_mm": 98.0,
        "stroke_mm": 71.5,
        "compression_ratio": 11.0,
        "cylinders": 2,
        "peak_power_hp": 86.0,
        "peak_power_rpm": 7500,
        "peak_torque_nm": 88.0,
        "peak_torque_rpm": 4750,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.466, 1.764, 1.353, 1.100, 0.952, 0.846],
        "front_sprocket": 15,
        "rear_sprocket": 45,
        "chain_pitch": "525",
        # Kerb weight: Motorcycle.com spec database, 2018 Ducati Scrambler 1100
        # prints "Wet Weight (lbs/kg) 454.1 / 206". Replaces the 206 kg this
        # entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 206.0,
        "wheelbase_mm": 1514.0,
        "front_tire_size": "120/70R18",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.85,
        "frontal_area_m2": 0.55,
    },
    source_name="spec_sheet",
)

# ── Triumph (international additions) ──────────────────

TRIUMPH_ROCKET_3_2020 = spec_from_dict(
    {
        "manufacturer": "Triumph",
        "model_name": "Rocket 3 R",
        "model_code": "2020",
        "year_from": 2020,
        "year_to": 2026,
        # April 24, 2026 — recategorized "naked" (was "cruiser"). Rocket
        # 3 R is the naked-roadster variant (Rocket 3 GT is the cruiser
        # variant with forward controls + screen). The R has standard
        # ergos, no chrome, no big screen, and Triumph markets it as a
        # "muscle naked". The cruiser-class 1.35× inertia and 0.90 Cd
        # defaults don't match its physical configuration.
        "category": "naked",
        "displacement_cc": 2458,
        "bore_mm": 110.2,
        "stroke_mm": 85.9,
        "compression_ratio": 10.8,
        "cylinders": 3,
        "peak_power_hp": 165.0,
        "peak_power_rpm": 6000,
        "peak_torque_nm": 221.0,
        "peak_torque_rpm": 4000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.352, 1.750, 1.368, 1.130, 0.974, 0.843],
        "front_sprocket": 18,
        "rear_sprocket": 47,
        "chain_pitch": "shaft",  # 2026-07-06: final drive metadata (importer's _infer_chain_pitch
        # doesn't read this yet — see patch_2026_07_06_catalog_integrity.py)
        # 2026-12 kerb-weight fix: the stored figure is Triumph's published dry weight
        # for the start of this band. Source: Triumph Motorcycles USA, MY24 Rocket 3 R
        # specification "Dry Weight 641.5lb (291kg)"
        # (https://www.triumphmotorcycles.com/motorcycles/rocket-3/rocket-3/rocket-3-r/specification).
        # Triumph publishes no wet figure for this model.
        "dry_mass_kg": 291.0,
        "raw_data": {"dry_mass_label": "Dry Weight"},
        "wheelbase_mm": 1677.0,
        "front_tire_size": "150/80R17",
        "rear_tire_size": "240/50R16",
        # April 24, 2026 — Cd lowered 0.88 → 0.62. Rocket 3 R has a
        # naked-roadster aero profile (small headlight nacelle, no
        # screen, integrated tank-and-airbox). Real wind-tunnel Cd in
        # tuck position is 0.55-0.65 per Triumph press kit + MCN test.
        "cd": 0.62,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)

TRIUMPH_TRIDENT_660_2021 = spec_from_dict(
    {
        "manufacturer": "Triumph",
        "model_name": "Trident 660",
        "model_code": "2021",
        "year_from": 2021,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 660,
        "bore_mm": 74.0,
        "stroke_mm": 51.1,
        "compression_ratio": 11.95,
        "cylinders": 3,
        "rated_power": {
            "kw": 60.0,
            "reads": [
                "Triumph Motorcycles USA Trident 660 2021 page: 'Max power 81 PS / 81 HP (60 kW) @ 10,250 rpm'",
                "Motorrad & Reisen Trident 660 2021: '81 PS ( 60 kW ) bei 10.250 U/min'",
            ],
        },
        "peak_power_hp": 80.5,
        "peak_power_rpm": 10250,
        "peak_torque_nm": 64.0,
        "peak_torque_rpm": 6250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.615, 2.000, 1.590, 1.318, 1.128, 1.000],
        "front_sprocket": 14,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 189 kg previously stored as dry mass is the
        # published kerb figure. Source: Triumph Motorcycles USA "Wet Weight 416.7 lb
        # (189 kg)"
        # (https://www.triumphmotorcycles.com/motorcycles/previous-model-year/trident-660-2021).
        # 416.7 lb = 189 kg.
        "wet_mass_kg": 189.0,
        "wheelbase_mm": 1401.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.82,
        "frontal_area_m2": 0.51,
    },
    source_name="spec_sheet",
)

TRIUMPH_TIGER_900_2020 = spec_from_dict(
    {
        "manufacturer": "Triumph",
        "model_name": "Tiger 900 Rally",
        "model_code": "2020",
        "year_from": 2020,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 888,
        "bore_mm": 78.0,
        "stroke_mm": 62.1,
        "compression_ratio": 11.27,
        "cylinders": 3,
        "peak_power_hp": 93.9,
        "peak_power_rpm": 8750,
        "peak_torque_nm": 87.0,
        "peak_torque_rpm": 7250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.615, 1.952, 1.555, 1.285, 1.096, 0.952],
        "front_sprocket": 16,
        "rear_sprocket": 44,
        "chain_pitch": "525",
        # 2026-12 kerb-weight fix: Triumph's published dry weight for the start of this
        # band. Source: Total Motorcycle (reprint of Triumph OEM 2020 Tiger 900 Rally
        # spec tables) "Dry Weight 196 kg"
        # (https://www.totalmotorcycle.com/motorcycles/2020/2020-triumph-tiger-900-rally).
        # Replaces 228 kg, which is the MY24 Rally Pro wet weight (a different variant).
        "dry_mass_kg": 196.0,
        "raw_data": {"dry_mass_label": "Dry Weight"},
        "wheelbase_mm": 1551.0,
        "front_tire_size": "90/90R21",
        "rear_tire_size": "150/70R17",
        "cd": 0.85,
        "frontal_area_m2": 0.56,
    },
    source_name="spec_sheet",
)

# ── BMW (international additions) ──────────────────────

BMW_R1250GS_2019 = spec_from_dict(
    {
        "manufacturer": "BMW",
        "model_name": "R 1250 GS",
        "model_code": "2019",
        "year_from": 2019,
        "year_to": 2025,
        "category": "adventure",
        "displacement_cc": 1254,
        "bore_mm": 102.5,
        "stroke_mm": 76.0,
        "compression_ratio": 12.5,
        "cylinders": 2,
        "peak_power_hp": 136.0,
        "peak_power_rpm": 7750,
        "peak_torque_nm": 143.0,
        "peak_torque_rpm": 6250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.438, 1.714, 1.296, 1.059, 0.909, 0.811],
        "front_sprocket": 0,
        "rear_sprocket": 0,
        "chain_pitch": "shaft",
        # 2026-12 kerb-weight fix: the 249 kg previously stored as dry mass is the
        # published kerb figure. Source: 1000PS.com model data, BMW R 1250 GS 2019 "Kerb
        # Weight (with ABS) 249 kg"
        # (https://www.1000ps.com/en-gb/model/9500/bmw-r-1250-gs/2019).
        "wet_mass_kg": 249.0,
        "wheelbase_mm": 1573.0,
        "front_tire_size": "120/70R19",
        "rear_tire_size": "170/60R17",
        "cd": 0.85,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)

BMW_M1000R_2023 = spec_from_dict(
    {
        "manufacturer": "BMW",
        "model_name": "M 1000 R",
        "model_code": "2023",
        "year_from": 2023,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 999,
        "bore_mm": 80.0,
        "stroke_mm": 49.7,
        "compression_ratio": 13.3,
        "cylinders": 4,
        # 2026-12 litre-sport 195+ audit: was 207 hp, torque @ 11,000. BMW Motorrad UK
        # and AU technical data '154 kW (210 hp) at 13,750 rpm', '113 Nm at 11,100 rpm';
        # MCNews ?p=402109 154 kW @ 13,750 (torque @ 11,000). 154 kW = 206.5 hp.
        "peak_power_hp": 206.5,
        "peak_power_rpm": 13750,
        "peak_torque_nm": 113.0,
        "peak_torque_rpm": 11100,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [
            2.640,
            2.176,
            1.800,
            1.560,
            1.400,
            1.280,
        ],  # K67 engine; BMW M 1000 R owner's manual 01498053618
        "front_sprocket": 17,
        "rear_sprocket": 45,
        "chain_pitch": "525",
        # Kerb weight: BMW Motorrad UK, M 1000 R (2023) technical data prints
        # "Unladen weight, road ready, fully fuelled 199 kg 1)" plus 1.2 kg of
        # fuel to fill the 16.5 L tank. Replaces the 199 kg this entry stored
        # as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 200.2,
        "wheelbase_mm": 1450.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/55ZR17",
        "cd": 0.80,
        "frontal_area_m2": 0.52,
    },
    source_name="spec_sheet",
)

# ── Aprilia (international additions) ──────────────────

APRILIA_RS660_2021 = spec_from_dict(
    {
        "manufacturer": "Aprilia",
        "model_name": "RS 660",
        "model_code": "2021",
        "year_from": 2021,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 659,
        "bore_mm": 81.0,
        "stroke_mm": 63.93,
        "compression_ratio": 13.5,
        "cylinders": 2,
        # Rating: Aprilia 2022 spec sheet "100 hp (73.5 kW) at 10500 rpm", "67.0
        # Nm (6.83 kg) at 8500 rpm". 73.5 kW = 98.6 hp; Aprilia's "hp" is CV
        # (reports/engine_ratings_2026_12.md).
        "rated_power": {
            "kw": 73.5,
            "reads": [
                "Aprilia RS 660 2022 spec sheet: '100 hp (73.5 kW) at 10500 rpm'",
                "Motorrad & Reisen RS 660 2020: '100 PS ( 73,5 kW ) bei 10.500 U/min' (its 2021 block prints 74 kW, within 0.7 %)",
            ],
        },
        "peak_power_hp": 98.6,
        "peak_power_rpm": 10500,
        "peak_torque_nm": 67.0,
        "peak_torque_rpm": 8500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.687, 2.062, 1.647, 1.368, 1.173, 1.037],
        "front_sprocket": 15,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # Kerb weight: Aprilia India, RS 660 technical specification PDF prints
        # "Wet weight* 183 Kg" plus 1.1 kg of fuel to fill the 15 L tank.
        # Replaces the 183 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 184.1,
        "wheelbase_mm": 1370.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.63,
        "frontal_area_m2": 0.41,
    },
    source_name="spec_sheet",
)

APRILIA_TUONO_660_2021 = spec_from_dict(
    {
        "manufacturer": "Aprilia",
        "model_name": "Tuono 660",
        "model_code": "2021",
        "year_from": 2021,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 659,
        "bore_mm": 81.0,
        "stroke_mm": 63.93,
        "compression_ratio": 13.5,
        "cylinders": 2,
        "rated_power": {
            "kw": 70.0,
            "reads": [
                "Le Repaire des Motards Tuono 660 2021: '95 cv (70 kW) à 10.500 tours/minute'",
                "motofichas Tuono 660 2021: '95 CV (69,87 kW) a 10.500 rpm'",
            ],
        },
        "peak_power_hp": 93.9,
        "peak_power_rpm": 10500,
        "peak_torque_nm": 67.0,
        "peak_torque_rpm": 8500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.687, 2.062, 1.647, 1.368, 1.173, 1.037],
        "front_sprocket": 15,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # Kerb weight: Piaggio Group press release, 'Aprilia Tuono 660' prints
        # "its kerb weight of just 183 kg". Replaces the 183 kg this entry
        # stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 183.0,
        "wheelbase_mm": 1370.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.78,
        "frontal_area_m2": 0.48,
    },
    source_name="spec_sheet",
)

# ── MV Agusta (international additions) ────────────────

MV_AGUSTA_F3_800_2014 = spec_from_dict(
    {
        "manufacturer": "MV Agusta",
        "model_name": "F3 800",
        "model_code": "2014",
        "year_from": 2014,
        "year_to": 2025,
        "category": "sport",
        "displacement_cc": 798,
        "bore_mm": 79.0,
        "stroke_mm": 54.3,
        "compression_ratio": 13.3,
        "cylinders": 3,
        "rated_power": {
            "kw": 108.8,
            "reads": [
                "motorcyclespecs F3 800 2014: '108.8 kW / 148 hp @ 13000 rpm'",
                "Motorrad & Reisen F3 800 2014: '148 PS ( 108 kW ) bei 13.000' (within 1 %)",
            ],
        },
        "peak_power_hp": 145.9,
        "peak_power_rpm": 13000,
        "peak_torque_nm": 88.0,
        "peak_torque_rpm": 10600,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.583, 2.000, 1.666, 1.400, 1.230, 1.100],
        "front_sprocket": 16,
        "rear_sprocket": 41,
        "chain_pitch": "520",
        # Measured kerb weight: Sport Rider put its F3 800 '14 test bike
        # (issue 5/14) on a scale with a full tank, 431 lb. Replaces the 173 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 195.5,
        "wheelbase_mm": 1380.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.64,
        "frontal_area_m2": 0.40,
    },
    source_name="spec_sheet",
)

# ── Harley-Davidson (international additions) ──────────

HARLEY_LOW_RIDER_ST_2022 = spec_from_dict(
    {
        "manufacturer": "Harley-Davidson",
        "model_name": "Low Rider ST",
        "model_code": "2022",
        "year_from": 2022,
        "year_to": 2026,
        "category": "cruiser",
        "displacement_cc": 1923,
        "bore_mm": 104.8,
        "stroke_mm": 111.1,
        "compression_ratio": 10.5,
        "cylinders": 2,
        "peak_power_hp": 103.0,
        "peak_power_rpm": 5020,
        "peak_torque_nm": 169.0,
        "peak_torque_rpm": 3000,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "ohv",
        "gears": 6,
        "gear_ratios": [3.627, 2.279, 1.585, 1.250, 1.000, 0.840],
        "front_sprocket": 34,
        "rear_sprocket": 66,
        "chain_pitch": "belt",
        # Kerb weight: Total Motorcycle 2022 Low Rider ST guide (reproduces H-D
        # spec table) prints "Weight, In Running Order | 721 lb. (327 kg)".
        # Replaces the 308 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 327.0,
        "wheelbase_mm": 1625.0,
        "front_tire_size": "130/80R17",
        "rear_tire_size": "180/65R16",
        "cd": 0.90,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)

HARLEY_ROAD_GLIDE_2023 = spec_from_dict(
    {
        "manufacturer": "Harley-Davidson",
        "model_name": "Road Glide",
        "model_code": "2023",
        "year_from": 2023,
        "year_to": 2026,
        "category": "touring",
        "displacement_cc": 1923,
        "bore_mm": 104.8,
        "stroke_mm": 111.1,
        "compression_ratio": 10.5,
        "cylinders": 2,
        "peak_power_hp": 93.0,
        "peak_power_rpm": 5020,
        "peak_torque_nm": 160.0,
        "peak_torque_rpm": 3000,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "ohv",
        "gears": 6,
        "gear_ratios": [3.627, 2.279, 1.585, 1.250, 1.000, 0.840],
        "front_sprocket": 34,
        "rear_sprocket": 66,
        "chain_pitch": "belt",
        # Kerb weight: Total Motorcycle 2023 Road Glide ST guide (H-D spec
        # table) - the 2023 Road Glide variant with the 1923 cc 117 engine
        # prints "Weight, in running order: 842 lb. / 382 kg". Replaces the 379
        # kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 382.0,
        "wheelbase_mm": 1625.0,
        "front_tire_size": "130/80R17",
        "rear_tire_size": "180/65R16",
        "cd": 0.78,
        "frontal_area_m2": 0.60,
    },
    source_name="spec_sheet",
)

# ── CFMoto (Chinese market — growing international) ────

CFMOTO_700CL_X_2022 = spec_from_dict(
    {
        "manufacturer": "CFMoto",
        "model_name": "700CL-X Sport",
        "model_code": "2022",
        "year_from": 2022,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 693,
        "bore_mm": 83.0,
        "stroke_mm": 64.0,
        "compression_ratio": 11.5,
        "cylinders": 2,
        "peak_power_hp": 72.6,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 68.0,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.846, 2.125, 1.631, 1.300, 1.090, 0.964],
        "front_sprocket": 16,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        "dry_mass_kg": 196.0,
        "wheelbase_mm": 1420.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "160/60ZR17",
        "cd": 0.82,
        "frontal_area_m2": 0.50,
    },
    source_name="spec_sheet",
)

# ── Benelli (Indian + international market) ────────────

BENELLI_TNT_600I_2014 = spec_from_dict(
    {
        "manufacturer": "Benelli",
        "model_name": "TNT 600i",
        "model_code": "2014",
        "year_from": 2014,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 600,
        "bore_mm": 65.0,
        "stroke_mm": 45.2,
        "compression_ratio": 11.5,
        "cylinders": 4,
        # Both reads print 52 Nm at 10,500 rpm; the stored 55 Nm is the later bike's
        # (Motorrad & Reisen 2016 and 2024: '55 Nm bei 8.000 U/min'). Left for the
        # rated-rpm pass.
        "rated_power": {
            "kw": 60.0,
            "reads": [
                "moto.it listino BN 600i 2012-2016: '82 CV - 60 kW - 11.500 rpm'",
                "motorcyclespecs BN 600i / TNT 600i 2015: '60 kW / 82 hp @ 11500 rpm'",
            ],
        },
        "peak_power_hp": 80.5,
        "peak_power_rpm": 11500,
        "peak_torque_nm": 55.0,
        "peak_torque_rpm": 10500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.750, 2.062, 1.647, 1.380, 1.178, 1.045],
        "front_sprocket": 16,
        "rear_sprocket": 46,
        "chain_pitch": "525",
        "dry_mass_kg": 220.0,
        "wheelbase_mm": 1430.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "160/60ZR17",
        "cd": 0.80,
        "frontal_area_m2": 0.50,
    },
    source_name="spec_sheet",
)

BENELLI_LEONCINO_500_2018 = spec_from_dict(
    {
        "manufacturer": "Benelli",
        "model_name": "Leoncino 500",
        "model_code": "2018",
        "year_from": 2018,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 500,
        "bore_mm": 69.0,
        "stroke_mm": 66.8,
        "compression_ratio": 11.5,
        "cylinders": 2,
        "rated_power": {
            "kw": 35.0,
            "reads": [
                "Benelli press kit Leoncino: '47.6 HP (35 kW) at 8500 rpm'",
                "motofichas Leoncino 500 2021-2024: '47.6 CV (35,01 kW) a 8.500 rpm'",
            ],
        },
        "peak_power_hp": 46.9,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 46.0,
        "peak_torque_rpm": 6000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.833, 2.062, 1.550, 1.272, 1.083, 0.967],
        "front_sprocket": 14,
        "rear_sprocket": 44,
        "chain_pitch": "520",
        # Kerb weight: Autocar India, Benelli Leoncino 500 specifications
        # prints "Kerb Weight | 207 kg". Replaces the 207 kg this entry stored
        # as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 207.0,
        "wheelbase_mm": 1480.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "160/60ZR17",
        "cd": 0.82,
        "frontal_area_m2": 0.52,
    },
    source_name="spec_sheet",
)

# ── QJ Motor (Benelli/QJ — growing in India) ──────────

QJ_MOTOR_SRK_400_2022 = spec_from_dict(
    {
        "manufacturer": "QJ Motor",
        "model_name": "SRK 400",
        "model_code": "2022",
        "year_from": 2022,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 400,
        "bore_mm": 70.5,
        "stroke_mm": 51.2,
        "compression_ratio": 11.5,
        "cylinders": 2,
        "peak_power_hp": 43.5,
        "peak_power_rpm": 9500,
        "peak_torque_nm": 37.0,
        "peak_torque_rpm": 7500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.833, 2.062, 1.550, 1.272, 1.083, 0.967],
        "front_sprocket": 14,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # Kerb weight: Autocar India, QJ Motor SRK 400 specifications prints
        # "Kerb Weight 186 kg". Replaces the 192 kg this entry stored as dry
        # mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 186.0,
        "wheelbase_mm": 1400.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "160/60ZR17",
        "cd": 0.80,
        "frontal_area_m2": 0.50,
    },
    source_name="spec_sheet",
)

# ═══════════════════════════════════════════════════════════════════════
# PHASE 4+ EXPANSION (April 2026) — Indian market 200cc+ since 2000
# ═══════════════════════════════════════════════════════════════════════

# ── Bajaj (Indian market — flagship drag race brand) ──────────────────
BAJAJ_PULSAR_200_2007 = spec_from_dict(
    {
        "manufacturer": "Bajaj",
        "model_name": "Pulsar 200",
        "model_code": "DTSi",
        "year_from": 2007,
        "year_to": 2012,
        "category": "naked",
        "displacement_cc": 199,
        "bore_mm": 67.0,
        "stroke_mm": 56.4,
        "compression_ratio": 9.5,
        "cylinders": 1,
        "peak_power_hp": 18.0,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 17.5,
        "peak_torque_rpm": 6000,
        "fuel_system": "carb",
        "cooling": "oil",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [2.917, 1.938, 1.500, 1.227, 1.053],
        "front_sprocket": 14,
        "rear_sprocket": 40,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 145 kg previously stored as dry mass is the
        # published kerb figure. Source: Rearset blog, "Bajaj Pulsar 200: Full Specs"
        # (29 Jan 2007), reprinting a spec list posted in the BajajPulsar Yahoo group
        # "Vehicle kerb weight: 145 Kg"
        # (https://rearset.blogspot.com/2007/01/bajaj-pulsar-200-full-specs.html).
        # Secondary source: a 2007 blog post reprinting the launch spec list; no Bajaj
        # page for this bike was reachable.
        "wet_mass_kg": 145.0,
        "wheelbase_mm": 1345.0,
        "front_tire_size": "90/90-17",
        "rear_tire_size": "120/80-17",
        "cd": 0.82,
        "frontal_area_m2": 0.55,
    },
    source_name="spec_sheet",
)

BAJAJ_PULSAR_NS200_2012 = spec_from_dict(
    {
        "manufacturer": "Bajaj",
        "model_name": "Pulsar NS200",
        "model_code": "NS200-Gen1",
        "year_from": 2012,
        "year_to": 2016,
        "category": "naked",
        "displacement_cc": 199.5,
        "bore_mm": 72.0,
        "stroke_mm": 49.0,
        "compression_ratio": 10.8,
        "cylinders": 1,
        "peak_power_hp": 23.5,
        "peak_power_rpm": 9500,
        "peak_torque_nm": 18.3,
        "peak_torque_rpm": 8000,
        "fuel_system": "carb",
        "cooling": "liquid",
        "valve_config": "sohc",
        "gears": 6,
        "gear_ratios": [2.929, 2.063, 1.556, 1.250, 1.043, 0.913],
        "front_sprocket": 14,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 145 kg previously stored as dry mass is the
        # published kerb figure. Source: Motorcycle.com, 2012 Bajaj Pulsar 200NS review
        # spec table (1 Apr 2012) "Curb Weight | 145kg (319 lbs)"
        # (https://www.motorcycle.com/manufacturer/2012-bajaj-pulsar-200ns-review-91269.htm).
        "wet_mass_kg": 145.0,
        "wheelbase_mm": 1363.0,
        "front_tire_size": "100/80-17",
        "rear_tire_size": "130/70-17",
        "cd": 0.80,
        "frontal_area_m2": 0.55,
    },
    source_name="spec_sheet",
)

BAJAJ_AVENGER_CRUISE_220_2015 = spec_from_dict(
    {
        "manufacturer": "Bajaj",
        "model_name": "Avenger Cruise 220",
        "model_code": "Cruise-220",
        "year_from": 2015,
        "year_to": 2024,
        "category": "cruiser",
        "displacement_cc": 219.9,
        "bore_mm": 67.0,
        "stroke_mm": 62.4,
        "compression_ratio": 9.5,
        "cylinders": 1,
        "peak_power_hp": 19.0,
        "peak_power_rpm": 8400,
        "peak_torque_nm": 17.5,
        "peak_torque_rpm": 7000,
        "fuel_system": "carb",
        "cooling": "oil",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [2.917, 1.938, 1.500, 1.227, 1.053],
        "front_sprocket": 15,
        "rear_sprocket": 41,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 160 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Bajaj Auto India
        # Avenger 220 Cruise specifications page "Kerb Weight 163 kg"
        # (https://www.bajajauto.com/motor-bikes/avenger-cruise-220/specifications).
        # Bajaj's figure for the current model; no launch-year figure is published
        # online.
        "wet_mass_kg": 163.0,
        "wheelbase_mm": 1480.0,
        "front_tire_size": "90/90-17",
        "rear_tire_size": "130/90-15",
        "cd": 0.92,
        "frontal_area_m2": 0.60,
    },
    source_name="spec_sheet",
)

BAJAJ_PULSAR_N250_2021 = spec_from_dict(
    {
        "manufacturer": "Bajaj",
        "model_name": "Pulsar N250",
        "model_code": "N250",
        "year_from": 2021,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 249.07,
        "bore_mm": 72.0,
        "stroke_mm": 61.2,
        "compression_ratio": 10.8,
        "cylinders": 1,
        "peak_power_hp": 24.5,
        "peak_power_rpm": 8750,
        "peak_torque_nm": 21.5,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "oil",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [2.917, 1.938, 1.500, 1.227, 1.053],
        "front_sprocket": 14,
        "rear_sprocket": 42,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 162 kg previously stored as dry mass is the
        # published kerb figure. Source: Bajaj Auto press release, 28 Oct 2021 launch of
        # Pulsar N250/F250 "Kerb weight(kg) | 162 (N250), 164 (F250)"
        # (https://www.bajajauto.com/news-media/press-releases/release---bajaj-auto-launches-two-all-new-pulsar-250s-the-biggest-pulsars-yet).
        "wet_mass_kg": 162.0,
        "wheelbase_mm": 1352.0,
        "front_tire_size": "100/80-17",
        "rear_tire_size": "130/70-17",
        "cd": 0.80,
        "frontal_area_m2": 0.54,
    },
    source_name="spec_sheet",
)

BAJAJ_PULSAR_F250_2021 = spec_from_dict(
    {
        "manufacturer": "Bajaj",
        "model_name": "Pulsar F250",
        "model_code": "F250",
        "year_from": 2021,
        "year_to": 2024,
        "category": "sport",
        "displacement_cc": 249.07,
        "bore_mm": 72.0,
        "stroke_mm": 61.2,
        "compression_ratio": 10.8,
        "cylinders": 1,
        "peak_power_hp": 24.5,
        "peak_power_rpm": 8750,
        "peak_torque_nm": 21.5,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "oil",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [2.917, 1.938, 1.500, 1.227, 1.053],
        "front_sprocket": 14,
        "rear_sprocket": 42,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 164 kg previously stored as dry mass is the
        # published kerb figure. Source: Bajaj Auto press release, 28 Oct 2021 launch of
        # Pulsar N250/F250 "Kerb weight(kg) | 162 (N250), 164 (F250)"
        # (https://www.bajajauto.com/news-media/press-releases/release---bajaj-auto-launches-two-all-new-pulsar-250s-the-biggest-pulsars-yet).
        "wet_mass_kg": 164.0,
        "wheelbase_mm": 1351.0,
        "front_tire_size": "100/80-17",
        "rear_tire_size": "130/70-17",
        "cd": 0.75,
        "frontal_area_m2": 0.52,
    },
    source_name="spec_sheet",
)

BAJAJ_PULSAR_NS400Z_2024 = spec_from_dict(
    {
        "manufacturer": "Bajaj",
        "model_name": "Pulsar NS400Z",
        "model_code": "NS400Z",
        "year_from": 2024,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 373.3,
        "bore_mm": 89.0,
        "stroke_mm": 60.0,
        "compression_ratio": 12.5,
        "cylinders": 1,
        "peak_power_hp": 40.0,
        "peak_power_rpm": 8800,
        "peak_torque_nm": 35.0,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.714, 1.938, 1.526, 1.261, 1.091, 0.958],
        "front_sprocket": 15,
        "rear_sprocket": 40,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 172 kg previously stored as dry mass is the
        # published kerb figure. Source: Bajaj Auto Sri Lanka model page
        # (bajajauto.com/en-lk) "Kerb Weight - 174 Kg"
        # (https://www.bajajauto.com/en-lk/bikes/pulsar-ns400z). Bajaj Sri Lanka page;
        # the Indian brochure table carries the same model.
        "wet_mass_kg": 174.0,
        "wheelbase_mm": 1355.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "140/70-17",
        "cd": 0.78,
        "frontal_area_m2": 0.55,
    },
    source_name="spec_sheet",
)

BAJAJ_AVENGER_STREET_220_2015 = spec_from_dict(
    {
        "manufacturer": "Bajaj",
        "model_name": "Avenger Street 220",
        "model_code": "Street-220",
        "year_from": 2015,
        "year_to": 2024,
        "category": "cruiser",
        "displacement_cc": 219.9,
        "bore_mm": 67.0,
        "stroke_mm": 62.4,
        "compression_ratio": 9.5,
        "cylinders": 1,
        "peak_power_hp": 19.0,
        "peak_power_rpm": 8400,
        "peak_torque_nm": 17.5,
        "peak_torque_rpm": 7000,
        "fuel_system": "carb",
        "cooling": "oil",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [2.917, 1.938, 1.500, 1.227, 1.053],
        "front_sprocket": 15,
        "rear_sprocket": 41,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 157 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Autocar India spec
        # page "Kerb Weight 160 kg"
        # (https://www.autocarindia.com/bikes/bajaj/avenger-220-street/specifications).
        # Current-model figure; the 2015 launch weight was not found.
        "wet_mass_kg": 160.0,
        "wheelbase_mm": 1480.0,
        "front_tire_size": "90/90-17",
        "rear_tire_size": "130/90-15",
        "cd": 0.90,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)

# ── TVS (Indian market) ───────────────────────────────────────────────
# ── TVS Apache RTR 200 (2007-2015) — REMOVED 2026-12-01 ─────────────────────
# This entry was removed: no production model found. TVS launched the
# Apache RTR 200 4V in 2016; the 2007-2015 Apaches were the RTR 160 and
# RTR 180 (the RTR 180 is in the catalog).
# Removed with the other entries that have no real bike behind them, on the
# owner's decision of 2026-12-01 (see reports/kerb_weights_2026_12.md);
# scripts/patch_2026_12_01_remove_phantoms.py removes the database row.

TVS_RONIN_225_2022 = spec_from_dict(
    {
        "manufacturer": "TVS",
        "model_name": "Ronin 225",
        "model_code": "Ronin",
        "year_from": 2022,
        "year_to": 2025,
        "category": "naked",
        "displacement_cc": 225.9,
        "bore_mm": 66.0,
        "stroke_mm": 66.0,
        "compression_ratio": 10.1,
        "cylinders": 1,
        "peak_power_hp": 20.1,
        "peak_power_rpm": 7750,
        "peak_torque_nm": 19.93,
        "peak_torque_rpm": 3750,
        "fuel_system": "fi",
        "cooling": "oil",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [2.923, 1.947, 1.476, 1.200, 1.000],
        "front_sprocket": 14,
        "rear_sprocket": 42,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 160 kg previously stored as dry mass is the
        # published kerb figure. Source: TVS Motor Ronin Specifications & Features PDF
        # "Kerb Weight 159 kg (RONIN SS & DS); 160 kg (RONIN TD)"
        # (https://www.tvsmotor.com/tvs-ronin/-/media/U368Media/File/TVS-Ronin-Specifications--Features.pdf).
        # Base SS and DS figure; the TD is 160 kg.
        "wet_mass_kg": 159.0,
        "wheelbase_mm": 1357.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "130/70-17",
        "cd": 0.82,
        "frontal_area_m2": 0.55,
    },
    source_name="spec_sheet",
)

# ── Yamaha (Indian market) ─────────────────────────────────────────────
YAMAHA_FZ25_2017 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "FZ25",
        "model_code": "FZ25",
        "year_from": 2017,
        "year_to": 2023,
        "category": "naked",
        "displacement_cc": 249.0,
        "bore_mm": 74.0,
        "stroke_mm": 58.0,
        "compression_ratio": 9.8,
        "cylinders": 1,
        "peak_power_hp": 20.6,
        "peak_power_rpm": 8000,
        "peak_torque_nm": 20.1,
        "peak_torque_rpm": 6000,
        "fuel_system": "fi",
        "cooling": "oil",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [2.833, 1.875, 1.429, 1.160, 0.963],
        "front_sprocket": 14,
        "rear_sprocket": 42,
        "chain_pitch": "520",
        # Kerb weight: MotorBeam, Yamaha FZ25 review/test ride (July 2017),
        # page 2 prints "The Yamaha FZ25 feels a little heavy at 148 kgs of
        # kerb weight.". Replaces the 148 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 148.0,
        "wheelbase_mm": 1360.0,
        "front_tire_size": "100/80-17",
        "rear_tire_size": "140/70-17",
        "cd": 0.80,
        "frontal_area_m2": 0.54,
    },
    source_name="spec_sheet",
)

YAMAHA_R15_V1_2008 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "YZF-R15 V1",
        "model_code": "R15-V1",
        "year_from": 2008,
        "year_to": 2011,
        "category": "sport",
        "displacement_cc": 149.8,
        "bore_mm": 57.3,
        "stroke_mm": 58.7,
        "compression_ratio": 10.4,
        "cylinders": 1,
        "peak_power_hp": 17.0,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 15.0,
        "peak_torque_rpm": 7500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",
        "gears": 6,
        "gear_ratios": [2.833, 1.875, 1.429, 1.160, 0.963, 0.840],
        "front_sprocket": 14,
        "rear_sprocket": 42,
        # 2026-10 epoch: was "520". The R15 runs a 428 chain (Uno Minda CH
        # 7010 kit for the R15 V2: "R428H 132L, 15T/47T"; V1 = same platform).
        # The importer now honours this field instead of the displacement
        # heuristic, so the wrong code would have reached parts fitment.
        "chain_pitch": "428",
        # Kerb weight: bikesales.com.au, 'Launch: 2011 Yamaha YZF-R15' (Feb
        # 2011) prints "Claimed wet weight: 131kg". Replaces the 131 kg this
        # entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 131.0,
        "wheelbase_mm": 1345.0,
        "front_tire_size": "90/80-17",
        "rear_tire_size": "130/70-17",
        "cd": 0.58,
        "frontal_area_m2": 0.48,
    },
    source_name="spec_sheet",
)

YAMAHA_R15_V2_2011 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "YZF-R15 V2",
        "model_code": "R15-V2",
        "year_from": 2011,
        "year_to": 2017,
        "category": "sport",
        "displacement_cc": 149.8,
        "bore_mm": 57.3,
        "stroke_mm": 58.7,
        "compression_ratio": 10.4,
        "cylinders": 1,
        "peak_power_hp": 17.0,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 15.0,
        "peak_torque_rpm": 7500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",
        "gears": 6,
        "gear_ratios": [2.833, 1.875, 1.429, 1.160, 0.963, 0.840],
        "front_sprocket": 14,
        "rear_sprocket": 48,
        # 2026-10 epoch: was "520". The R15 runs a 428 chain (Uno Minda CH
        # 7010 kit for the R15 V2: "R428H 132L, 15T/47T"; V1 = same platform).
        # The importer now honours this field instead of the displacement
        # heuristic, so the wrong code would have reached parts fitment.
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: the 136 kg previously stored as dry mass is the
        # published kerb figure. Source: BikeWale spec page "Kerb Weight136 kg"
        # (https://www.bikewale.com/yamaha-bikes/r15-2011-2018/specifications-features/?vid=504).
        "wet_mass_kg": 136.0,
        "wheelbase_mm": 1345.0,
        "front_tire_size": "90/80-17",
        "rear_tire_size": "130/70-17",
        "cd": 0.58,
        "frontal_area_m2": 0.48,
    },
    source_name="spec_sheet",
)

YAMAHA_R15_V3_2017 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "YZF-R15 V3",
        "model_code": "R15-V3",
        # 2026-12-16: from 2017, not 2018. The third-generation R15 went on
        # sale in Indonesia first: "The new YZF-R15 will be launched in April
        # 2017 for Indonesia and subsequently also go on sale in other ASEAN
        # markets" (Yamaha Motor news release, 31 March 2017,
        # https://global.yamaha-motor.com/news/2017/0331/yzf-r15.html); India
        # followed in February 2018. Otomotif's 2017 test of the Indonesian
        # bike scores it (reports/r15_v3_band_2026_12_16.md).
        "year_from": 2017,
        "year_to": 2021,
        "category": "sport",
        "displacement_cc": 155.0,
        "bore_mm": 58.0,
        "stroke_mm": 58.7,
        "compression_ratio": 11.6,
        "cylinders": 1,
        # 2026-12-16: 19.04 hp, not 19.3. Yamaha India rates the engine at
        # "19.3 PS power at 10,000 RPM" (press release, 7 February 2018) and
        # Yamaha Indonesia at 14.2 kW / 10000 rpm (YIMM specification as
        # printed by Otomotif, 23 January 2017): the row carried the PS figure
        # as hp. The sim runs this bike on the measured wheel curve
        # (dyno_curves.dyno_yamaha_r15_v4), so no simulated time moves.
        "peak_power_hp": 19.04,
        "peak_power_rpm": 10000,
        "peak_torque_nm": 14.7,
        "peak_torque_rpm": 8500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",
        "gears": 6,
        # AUDIT 2026-04-28: Gear ratios 3/4/5 corrected from Yamaha YZF-R15 V3
        # service manual (ManualsLib).  Previous values [.., 1.429, 1.160, 0.963, ..]
        # were identical to V1/V2 ratios (copy-paste from older spec); V3 redesigned
        # gearbox has verified 3rd=1.364, 4th=1.143, 5th=0.957.
        # Source: Yamaha YZF-R15 V3 Service Manual via ManualsLib
        "gear_ratios": [2.833, 1.875, 1.364, 1.143, 0.957, 0.840],
        # ACCURACY 2026-06-11: primary 73/24 = 3.042 (Yamaha R15 V3 service
        # manual). Without it the importer back-filled primary from the
        # Tier-1 gear table where "YZF-R15 V3" substring-matched the
        # "yzf-r1" entry — the R15 was simulating with the R1's 1.609
        # primary, roughly HALF its real total reduction.
        "primary_ratio": 3.042,
        "front_sprocket": 14,
        "rear_sprocket": 48,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: the 139 kg previously stored as dry mass is the
        # published kerb figure. Source: India Yamaha Motor press release, 7 Feb 2018
        # (R15 V3.0 India launch) "With its weight (wet) of 139 kg and a massive 170 mm
        # ground clearance"
        # (https://yamaha-motor-india.com/news-yamaha-backbeats-in-r-dna-legacy-as-r15v3-debuts-in-india.html).
        "wet_mass_kg": 139.0,
        "wheelbase_mm": 1325.0,
        "front_tire_size": "100/80-17",
        "rear_tire_size": "140/70-17",
        # ACCURACY 2026-06-11: aero pair-normalised with the R15 V4 entry
        # (was cd 0.56 / fa 0.48; see V4 comment).
        "cd": 0.63,
        "frontal_area_m2": 0.45,
    },
    source_name="spec_sheet",
)

YAMAHA_R3_2015 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "YZF-R3",
        "model_code": "RH07",
        "year_from": 2015,
        "year_to": 2022,
        "category": "sport",
        "displacement_cc": 321.0,
        "bore_mm": 68.0,
        "stroke_mm": 44.1,
        "compression_ratio": 11.2,
        "cylinders": 2,
        "peak_power_hp": 42.0,
        "peak_power_rpm": 10750,
        "peak_torque_nm": 29.6,
        "peak_torque_rpm": 9000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.667, 1.933, 1.500, 1.227, 1.045, 0.923],
        "front_sprocket": 14,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # 2026-12 data audit: the 167.0 kg previously stored as dry mass is the
        # published kerb (wet, full tank) figure. Source:
        # Yamaha 167 kg wet (moto-data.net yzf-r3-2015: "Wet Weight 167 kg").
        "wet_mass_kg": 167.0,
        "wheelbase_mm": 1380.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "140/70-17",
        "cd": 0.62,
        "frontal_area_m2": 0.50,
    },
    source_name="spec_sheet",
)

YAMAHA_MT03_2020 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "MT-03",
        "model_code": "RH12",
        "year_from": 2020,
        "year_to": 2025,
        "category": "naked",
        "displacement_cc": 321.0,
        "bore_mm": 68.0,
        "stroke_mm": 44.1,
        "compression_ratio": 11.2,
        "cylinders": 2,
        "peak_power_hp": 42.0,
        "peak_power_rpm": 10750,
        "peak_torque_nm": 29.6,
        "peak_torque_rpm": 9000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.667, 1.933, 1.500, 1.227, 1.045, 0.923],
        "front_sprocket": 14,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # 2026-12 data audit: the 168.0 kg previously stored as dry mass is the
        # published kerb (wet, full tank) figure. Source:
        # Yamaha 168 kg kerb with ABS (1000ps.com model 2250 MT-03 2020: "Kerb Weight (with ABS) 168 kg").
        "wet_mass_kg": 168.0,
        "wheelbase_mm": 1380.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "140/70-17",
        "cd": 0.76,
        "frontal_area_m2": 0.52,
    },
    source_name="spec_sheet",
)

# ── Honda (Indian market 300-350cc) ───────────────────────────────────
HONDA_CB350_HNESS_2020 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "H'ness CB350",
        "model_code": "CB350-HN",
        "year_from": 2020,
        "year_to": 2025,
        "category": "cruiser",
        "displacement_cc": 348.36,
        "bore_mm": 70.0,
        "stroke_mm": 90.5,
        "compression_ratio": 9.5,
        "cylinders": 1,
        "peak_power_hp": 20.8,
        "peak_power_rpm": 5500,
        "peak_torque_nm": 30.0,
        "peak_torque_rpm": 3000,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [2.846, 1.947, 1.440, 1.125, 0.923],
        "front_sprocket": 15,
        "rear_sprocket": 42,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 181 kg previously stored as dry mass is the
        # published kerb figure. Source: Honda Motorcycle & Scooter India (HMSI)
        # official CB350 H'ness brochure PDF "Kerb weight (kg) 181"
        # (https://edge.sitecorecloud.io/hondamotorc388f-hmsi8ece-prodb777-e813/media/Project/HONDA2WI/honda2wheelersindia/motorcycle/CB350-Hness/cb350-hness-Brochure.pdf).
        "wet_mass_kg": 181.0,
        "wheelbase_mm": 1441.0,
        "front_tire_size": "100/90-19",
        "rear_tire_size": "130/70-18",
        "cd": 0.88,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)

HONDA_CB350RS_2021 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CB350RS",
        "model_code": "CB350RS",
        "year_from": 2021,
        "year_to": 2025,
        "category": "naked",
        "displacement_cc": 348.36,
        "bore_mm": 70.0,
        "stroke_mm": 90.5,
        "compression_ratio": 9.5,
        "cylinders": 1,
        "peak_power_hp": 20.8,
        "peak_power_rpm": 5500,
        "peak_torque_nm": 30.0,
        "peak_torque_rpm": 3000,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [2.846, 1.947, 1.440, 1.125, 0.923],
        "front_sprocket": 15,
        "rear_sprocket": 42,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 179 kg previously stored as dry mass is the
        # published kerb figure. Source: Honda Motorcycle & Scooter India official
        # CB350RS brochure (PDF copy hosted by BikeDekho) "Kerb weight 179kg"
        # (https://cdn.bikedekho.com/upload/E-brochure/Honda%20CB350RS/1728-CB350RS_brochure.pdf).
        # Honda India brochure, copy hosted by BikeDekho.
        "wet_mass_kg": 179.0,
        "wheelbase_mm": 1441.0,
        "front_tire_size": "100/90-19",
        "rear_tire_size": "150/70-17",
        "cd": 0.82,
        "frontal_area_m2": 0.56,
    },
    source_name="spec_sheet",
)

HONDA_CB300F_2022 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CB300F",
        "model_code": "CB300F",
        "year_from": 2022,
        "year_to": 2025,
        "category": "naked",
        "displacement_cc": 293.52,
        "bore_mm": 76.0,
        "stroke_mm": 64.7,
        "compression_ratio": 10.7,
        "cylinders": 1,
        "peak_power_hp": 24.5,
        "peak_power_rpm": 7500,
        "peak_torque_nm": 25.6,
        "peak_torque_rpm": 5500,
        "fuel_system": "fi",
        "cooling": "oil",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.800, 1.895, 1.500, 1.261, 1.087, 0.960],
        "front_sprocket": 15,
        "rear_sprocket": 41,
        "chain_pitch": "520",
        # Kerb weight: Autocar India, Honda CB300F review (14 Aug 2022) prints
        # "a lithe 153kg kerb weight and a very accessible 789mm seat height".
        # Replaces the 153 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 153.0,
        "wheelbase_mm": 1347.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "140/70-17",
        "cd": 0.80,
        "frontal_area_m2": 0.54,
    },
    source_name="spec_sheet",
)

# ── Suzuki (Indian market 250cc) ──────────────────────────────────────
SUZUKI_GIXXER_SF_250_2019 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "Gixxer SF 250",
        "model_code": "SF250",
        "year_from": 2019,
        "year_to": 2025,
        "category": "sport",
        "displacement_cc": 249.0,
        "bore_mm": 76.0,
        "stroke_mm": 54.9,
        "compression_ratio": 10.7,
        "cylinders": 1,
        "peak_power_hp": 26.5,
        "peak_power_rpm": 9300,
        "peak_torque_nm": 22.2,
        "peak_torque_rpm": 7300,
        "fuel_system": "fi",
        "cooling": "oil",
        "valve_config": "sohc",
        "gears": 6,
        "gear_ratios": [2.800, 1.895, 1.500, 1.261, 1.087, 0.960],
        "front_sprocket": 14,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 161 kg previously stored as dry mass is the
        # published kerb figure. Source: Suzuki Motorcycle India Gixxer SF 250 / Gixxer
        # 250 brochure "Kerb Mass (GIXXER SF 250): 161 kg"
        # (https://s3.ap-south-1.amazonaws.com/suzuki-website-s3/public-live/uploads/brochure/pdf/gixxer-(for-both-sf-250-and-sf)-a4-6-pager-min-25.pdf).
        "wet_mass_kg": 161.0,
        "wheelbase_mm": 1345.0,
        "front_tire_size": "100/80-17",
        "rear_tire_size": "140/60-17",
        "cd": 0.62,
        "frontal_area_m2": 0.50,
    },
    source_name="spec_sheet",
)

SUZUKI_GIXXER_250_2019 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "Gixxer 250",
        "model_code": "G250",
        "year_from": 2019,
        "year_to": 2025,
        "category": "naked",
        "displacement_cc": 249.0,
        "bore_mm": 76.0,
        "stroke_mm": 54.9,
        "compression_ratio": 10.7,
        "cylinders": 1,
        "peak_power_hp": 26.5,
        "peak_power_rpm": 9300,
        "peak_torque_nm": 22.2,
        "peak_torque_rpm": 7300,
        "fuel_system": "fi",
        "cooling": "oil",
        "valve_config": "sohc",
        "gears": 6,
        "gear_ratios": [2.800, 1.895, 1.500, 1.261, 1.087, 0.960],
        "front_sprocket": 14,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 156 kg previously stored as dry mass is the
        # published kerb figure. Source: Suzuki Motorcycle India Gixxer SF 250 / Gixxer
        # 250 brochure "Kerb Mass (GIXXER 250): 156 kg"
        # (https://s3.ap-south-1.amazonaws.com/suzuki-website-s3/public-live/uploads/brochure/pdf/gixxer-(for-both-sf-250-and-sf)-a4-6-pager-min-25.pdf).
        "wet_mass_kg": 156.0,
        "wheelbase_mm": 1345.0,
        "front_tire_size": "100/80-17",
        "rear_tire_size": "140/60-17",
        "cd": 0.80,
        "frontal_area_m2": 0.54,
    },
    source_name="spec_sheet",
)

# ── Suzuki Intruder 250 (2018-2022) — REMOVED 2026-12-01 ────────────────────
# This entry was removed: no production model found. Suzuki India sold
# the Intruder 150 in these years; no Intruder 250 was found on any Suzuki page, and the one
# spec page found was an empty placeholder.
# Removed with the other entries that have no real bike behind them, on the
# owner's decision of 2026-12-01 (see reports/kerb_weights_2026_12.md);
# scripts/patch_2026_12_01_remove_phantoms.py removes the database row.

# ── Mahindra / Hyosung / Hero (Indian market) ─────────────────────────
MAHINDRA_MOJO_XT300_2015 = spec_from_dict(
    {
        "manufacturer": "Mahindra",
        "model_name": "Mojo XT300",
        "model_code": "XT300",
        "year_from": 2015,
        "year_to": 2020,
        "category": "sport",
        "displacement_cc": 294.72,
        "bore_mm": 72.0,
        "stroke_mm": 72.4,
        "compression_ratio": 11.0,
        "cylinders": 1,
        "peak_power_hp": 27.0,
        "peak_power_rpm": 8000,
        "peak_torque_nm": 30.0,
        "peak_torque_rpm": 5500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.833, 1.875, 1.500, 1.227, 1.043, 0.912],
        "front_sprocket": 15,
        "rear_sprocket": 40,
        "chain_pitch": "520",
        "dry_mass_kg": 165.0,
        "wheelbase_mm": 1465.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "150/60-17",
        "cd": 0.82,
        "frontal_area_m2": 0.56,
    },
    source_name="spec_sheet",
)

HYOSUNG_GT250R_2008 = spec_from_dict(
    {
        "manufacturer": "Hyosung",
        "model_name": "GT250R",
        "model_code": "GT250R",
        "year_from": 2008,
        "year_to": 2016,
        "category": "sport",
        "displacement_cc": 249.0,
        "bore_mm": 57.0,
        "stroke_mm": 48.8,
        "compression_ratio": 10.3,
        "cylinders": 2,
        "peak_power_hp": 28.0,
        "peak_power_rpm": 10000,
        "peak_torque_nm": 22.0,
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "oil",
        "valve_config": "dohc",
        "gears": 5,
        "gear_ratios": [2.667, 1.875, 1.428, 1.190, 1.020],
        "front_sprocket": 14,
        "rear_sprocket": 42,
        "chain_pitch": "520",
        # Measured kerb weight: Sport Rider put its GT250R '11 test bike
        # (issue 5/11) on a scale with a full tank, 414 lb. Replaces the 168 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 187.8,
        "wheelbase_mm": 1435.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "150/70-17",
        "cd": 0.66,
        "frontal_area_m2": 0.52,
    },
    source_name="spec_sheet",
)

HYOSUNG_GT650R_2010 = spec_from_dict(
    {
        "manufacturer": "Hyosung",
        "model_name": "GT650R",
        "model_code": "GT650R",
        "year_from": 2010,
        "year_to": 2017,
        "category": "sport",
        "displacement_cc": 647.0,
        "bore_mm": 81.5,
        "stroke_mm": 62.0,
        "compression_ratio": 11.6,
        "cylinders": 2,
        "peak_power_hp": 73.5,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 60.9,
        "peak_torque_rpm": 7500,
        "fuel_system": "fi",
        "cooling": "oil",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.500, 1.750, 1.375, 1.136, 0.960, 0.840],
        "front_sprocket": 15,
        "rear_sprocket": 46,
        "chain_pitch": "520",
        # Kerb weight: Total Motorcycle, 2017 Hyosung GT650R (USA spec table,
        # reproduces maker specs) prints "Curb Weight 474lbs". Replaces the 198
        # kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 215.0,
        "wheelbase_mm": 1435.0,
        "front_tire_size": "120/70-17",
        "rear_tire_size": "160/60-17",
        "cd": 0.64,
        "frontal_area_m2": 0.50,
    },
    source_name="spec_sheet",
)

HERO_KARIZMA_R_2003 = spec_from_dict(
    {
        "manufacturer": "Hero",
        "model_name": "Karizma R",
        "model_code": "Karizma",
        "year_from": 2003,
        "year_to": 2014,
        "category": "sport",
        "displacement_cc": 223.0,
        "bore_mm": 65.5,
        "stroke_mm": 66.2,
        "compression_ratio": 9.0,
        "cylinders": 1,
        "peak_power_hp": 17.5,
        "peak_power_rpm": 7000,
        "peak_torque_nm": 18.35,
        "peak_torque_rpm": 6000,
        "fuel_system": "carb",
        "cooling": "oil",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [2.917, 1.938, 1.500, 1.227, 1.053],
        "front_sprocket": 15,
        "rear_sprocket": 39,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 153 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: BikeWale spec page,
        # [2003-2014] Hero Karizma "Kerb Weight 150 kg"
        # (https://bikewale.com/hero-bikes/2003-2014-karizma). BikeWale lists one weight
        # for the whole 2003-2014 generation.
        "wet_mass_kg": 150.0,
        "wheelbase_mm": 1355.0,
        "front_tire_size": "80/100-18",
        "rear_tire_size": "100/90-18",
        "cd": 0.75,
        "frontal_area_m2": 0.52,
    },
    source_name="spec_sheet",
)

HERO_KARIZMA_XMR_210_2023 = spec_from_dict(
    {
        "manufacturer": "Hero",
        "model_name": "Karizma XMR 210",
        "model_code": "XMR210",
        "year_from": 2023,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 210.0,
        "bore_mm": 72.0,
        "stroke_mm": 51.6,
        "compression_ratio": 11.0,
        "cylinders": 1,
        "peak_power_hp": 25.15,
        "peak_power_rpm": 9250,
        "peak_torque_nm": 20.4,
        "peak_torque_rpm": 7250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.833, 1.875, 1.500, 1.227, 1.043, 0.913],
        "front_sprocket": 15,
        "rear_sprocket": 44,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 160 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Autocar India spec
        # page, Hero Karizma XMR (2026) "Kerb Weight 163.5 kg"
        # (https://www.autocarindia.com/bikes/hero-motocorp/karizma-xmr/specifications).
        # Current-model page.
        "wet_mass_kg": 163.5,
        "wheelbase_mm": 1370.0,
        "front_tire_size": "100/80-17",
        "rear_tire_size": "140/70-17",
        "cd": 0.58,
        "frontal_area_m2": 0.48,
    },
    source_name="spec_sheet",
)

HERO_XPULSE_200_2019 = spec_from_dict(
    {
        "manufacturer": "Hero",
        "model_name": "Xpulse 200",
        "model_code": "Xpulse200",
        "year_from": 2019,
        "year_to": 2025,
        "category": "adventure",
        "displacement_cc": 199.6,
        "bore_mm": 65.5,
        "stroke_mm": 59.3,
        "compression_ratio": 9.6,
        "cylinders": 1,
        "peak_power_hp": 18.1,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 17.35,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "oil",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [2.833, 1.875, 1.430, 1.160, 0.950],
        "front_sprocket": 14,
        "rear_sprocket": 50,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: the 156 kg previously stored as dry mass is the
        # published kerb figure. Source: Autocar India launch news, 1 May 2019 "The 200
        # is the heavier bike at 154kg, while the 200T has a slightly lighter kerb
        # weight of 150kg."
        # (https://autocarindia.com/bike-news/hero-xpulse-200-200t-launched-from-rs-94000-412555).
        # 2019 launch figure.
        "wet_mass_kg": 154.0,
        "wheelbase_mm": 1410.0,
        "front_tire_size": "90/90-21",
        "rear_tire_size": "120/80-18",
        "cd": 0.86,
        "frontal_area_m2": 0.60,
    },
    source_name="spec_sheet",
)

# ── Royal Enfield (Indian market — beyond already-catalogued) ─────────
RE_CLASSIC_350_J_2021 = spec_from_dict(
    {
        "manufacturer": "Royal Enfield",
        "model_name": "Classic 350",
        "model_code": "J-series",
        "year_from": 2021,
        "year_to": 2026,
        "category": "cruiser",
        "displacement_cc": 349.34,
        "bore_mm": 72.0,
        "stroke_mm": 85.8,
        "compression_ratio": 9.5,
        "cylinders": 1,
        "peak_power_hp": 20.2,
        "peak_power_rpm": 6100,
        "peak_torque_nm": 27.0,
        "peak_torque_rpm": 4000,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [2.917, 1.938, 1.474, 1.167, 0.955],
        "front_sprocket": 15,
        "rear_sprocket": 39,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: the 195 kg previously stored as dry mass is the
        # published kerb figure. Source: Royal Enfield 'New Classic 350' specification
        # PDF "KERB WEIGHT 195 KG (WITH 90% FUEL & OIL)"
        # (https://www.royalenfield.com/content/dam/open-pdf/royal-enfield-new-classic-350.pdf).
        # Sheet is the current J-platform model.
        "wet_mass_kg": 195.0,
        "wheelbase_mm": 1390.0,
        "front_tire_size": "100/90-19",
        "rear_tire_size": "120/80-18",
        "cd": 0.92,
        "frontal_area_m2": 0.60,
    },
    source_name="spec_sheet",
)

RE_METEOR_350_2020 = spec_from_dict(
    {
        "manufacturer": "Royal Enfield",
        "model_name": "Meteor 350",
        "model_code": "Meteor",
        "year_from": 2020,
        "year_to": 2026,
        "category": "cruiser",
        "displacement_cc": 349.34,
        "bore_mm": 72.0,
        "stroke_mm": 85.8,
        "compression_ratio": 9.5,
        "cylinders": 1,
        "peak_power_hp": 20.2,
        "peak_power_rpm": 6100,
        "peak_torque_nm": 27.0,
        "peak_torque_rpm": 4000,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [2.917, 1.938, 1.474, 1.167, 0.955],
        "front_sprocket": 15,
        "rear_sprocket": 39,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 191 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Royal Enfield India
        # Meteor 350 technical specification PDF "Kerb Weight (Without Fuel) 191 kg;
        # Fuel Capacity 15 Litres"
        # (https://www.royalenfield.com/content/dam/open-pdf/royal-enfield-meteor-350-technical-specification-india.pdf).
        # Royal Enfield's figure excludes fuel: 191 kg plus a full 15 L tank at 0.74
        # kg/L (the intake reviewer's no-fuel conversion) is 202.1 kg.
        "wet_mass_kg": 202.1,
        "wheelbase_mm": 1400.0,
        "front_tire_size": "100/90-19",
        "rear_tire_size": "140/70-17",
        "cd": 0.90,
        "frontal_area_m2": 0.60,
    },
    source_name="spec_sheet",
)

# ── Royal Enfield Hunter 350 (2022-2026) ────────────────────────────────
# CANONICAL ENTRY (2026-08-08 de-duplication). An exact-key duplicate of
# this bike also lived in known_bikes_extended.py; it was removed because
# this entry is family-consistent with the other J-platform siblings
# (Classic 350 / Meteor 350 / Bullet 350 all carry the same cassette) and
# its 181 kg matches Royal Enfield's published kerb weight, whereas the
# extended twin carried an unsourced 171 kg and a lone-outlier cassette.
# rear_sprocket corrected 39 -> 42 the same pass: BOTH duplicates were
# wrong. RE's Hunter 350 owner's manual states a secondary (final drive)
# ratio of 2.800:1, and the OEM chain/sprocket kit KAA00059/A is 15T/42T
# (42/15 = 2.800 exactly; 39/15 = 2.600 does not match any RE figure).
# Sources: Royal Enfield Hunter 350 owner's manual (secondary ratio
#          2.800:1, 5-speed constant mesh);
#          Royal Enfield genuine chain & sprocket kit KAA00059/A
#          (15T front / 42T rear, 104-link chain — shared with Meteor 350
#          and Classic 350 Reborn);
#          ZigWheels / BikeWale / Royal Enfield technical specification
#          (349.34 cc, 72.0 x 85.8 mm, 20.2 bhp @ 6100, 27 Nm @ 4000,
#          181 kg kerb, 1370 mm wheelbase, 110/70-17 & 140/70-17).
# NOTE for a follow-up pass (deliberately NOT changed here — out of the
# de-duplication scope): Classic 350 / Meteor 350 / Bullet 350 carry the
# same 39T rear and should almost certainly also be 42T, and the RE
# owner's-manual internal ratios (2.615 / 1.706 / 1.300 / 1.040 / 0.875,
# primary 2.313) differ from the whole family's catalogued cassette.
RE_HUNTER_350_2022 = spec_from_dict(
    {
        "manufacturer": "Royal Enfield",
        "model_name": "Hunter 350",
        "model_code": "Hunter",
        "year_from": 2022,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 349.34,
        "bore_mm": 72.0,
        "stroke_mm": 85.8,
        "compression_ratio": 9.5,
        "cylinders": 1,
        "peak_power_hp": 20.2,
        "peak_power_rpm": 6100,
        "peak_torque_nm": 27.0,
        "peak_torque_rpm": 4000,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [2.917, 1.938, 1.474, 1.167, 0.955],
        "front_sprocket": 15,
        # 42T verified: RE owner's manual secondary ratio 2.800:1 and OEM
        # kit KAA00059/A. Was 39 (this entry) / 40 (deleted extended twin).
        "rear_sprocket": 42,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 181 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Royal Enfield Hunter
        # 350 technical specifications PDF (launch sheet) "Mass - wet (kg) 181 178"
        # (https://royalenfield.COM/content/dam/open-pdf/royal-enfield-hunter-350-technical-specifications.pdf).
        # Columns are Metro (dual-channel ABS) 181 kg and Retro (base) 178 kg; the base
        # Retro figure is used.
        "wet_mass_kg": 178.0,
        "wheelbase_mm": 1370.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "140/70-17",
        "cd": 0.80,
        "frontal_area_m2": 0.55,
    },
    source_name="spec_sheet",
)

RE_THUNDERBIRD_350_2012 = spec_from_dict(
    {
        "manufacturer": "Royal Enfield",
        "model_name": "Thunderbird 350",
        "model_code": "TB350",
        "year_from": 2012,
        "year_to": 2019,
        "category": "cruiser",
        "displacement_cc": 346.0,
        "bore_mm": 70.0,
        "stroke_mm": 90.0,
        "compression_ratio": 8.5,
        "cylinders": 1,
        "peak_power_hp": 19.8,
        "peak_power_rpm": 5250,
        "peak_torque_nm": 28.0,
        "peak_torque_rpm": 4000,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [2.850, 1.950, 1.470, 1.140, 0.930],
        "front_sprocket": 15,
        "rear_sprocket": 38,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: the 195 kg previously stored as dry mass is the
        # published kerb figure. Source: Royal Enfield India Thunderbird 350
        # specification sheet (PDF) "Kerb weight 197 Kg (with 90% fuel & oil)"
        # (https://www.royalenfield.com/content/dam/royal-enfield/india/motorcycles/thunderbird/thunderbird-350/specifications/thunderbird-350-specifications.pdf).
        # Undated sheet for the late (dual-channel ABS) bike; the 2012 figure was not
        # found.
        "wet_mass_kg": 197.0,
        "wheelbase_mm": 1350.0,
        "front_tire_size": "90/90-19",
        "rear_tire_size": "120/80-18",
        "cd": 0.90,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)

RE_BULLET_500_2008 = spec_from_dict(
    {
        "manufacturer": "Royal Enfield",
        "model_name": "Bullet 500",
        "model_code": "B500-UCE",
        "year_from": 2008,
        "year_to": 2020,
        "category": "cruiser",
        "displacement_cc": 499.0,
        "bore_mm": 84.0,
        "stroke_mm": 90.0,
        "compression_ratio": 8.5,
        "cylinders": 1,
        "peak_power_hp": 27.2,
        "peak_power_rpm": 5250,
        "peak_torque_nm": 41.3,
        "peak_torque_rpm": 4000,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "ohv",
        "gears": 5,
        "gear_ratios": [3.000, 1.950, 1.410, 1.120, 0.900],
        "front_sprocket": 17,
        "rear_sprocket": 38,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: the 194 kg previously stored as dry mass is the
        # published kerb figure. Source: Royal Enfield 'new Bullet 500' specification
        # sheet (PDF, royalenfield.com home platform) "Kerb weight 196 kg (with 90% fuel
        # & oil)"
        # (https://www.royalenfield.com/content/dam/re-platform-images/home/motorcycles/specifications/spec-pdfs/new-bullet-500.pdf).
        # Undated 'Bullet 500 Black' sheet with dual-channel ABS (late in the band); the
        # 2008 figure was not found. The UK sheet gives 195 kg.
        "wet_mass_kg": 196.0,
        "wheelbase_mm": 1370.0,
        "front_tire_size": "90/90-19",
        "rear_tire_size": "110/80-18",
        "cd": 0.92,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)

RE_HIMALAYAN_411_2016 = spec_from_dict(
    {
        "manufacturer": "Royal Enfield",
        "model_name": "Himalayan 411",
        "model_code": "H411",
        "year_from": 2016,
        "year_to": 2023,
        "category": "adventure",
        "displacement_cc": 411.0,
        "bore_mm": 78.0,
        "stroke_mm": 86.0,
        "compression_ratio": 9.5,
        "cylinders": 1,
        "peak_power_hp": 24.3,
        "peak_power_rpm": 6500,
        "peak_torque_nm": 32.0,
        "peak_torque_rpm": 4000,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [2.917, 1.938, 1.474, 1.167, 0.955],
        "front_sprocket": 15,
        "rear_sprocket": 40,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 199 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Royal Enfield
        # Himalayan specification sheet (PDF) "Kerb Weight 191 kg"
        # (https://www.royalenfield.com/content/dam/re-platform-images/himalayan/specification-pdf/Himalayan.pdf).
        # BS IV launch bike (24.5 bhp sheet), no fuel qualifier printed. The later
        # dual-ABS bike is 199 kg in running order (Royal Enfield Indonesia).
        "wet_mass_kg": 191.0,
        "wheelbase_mm": 1465.0,
        "front_tire_size": "90/90-21",
        "rear_tire_size": "120/90-17",
        "cd": 0.85,
        "frontal_area_m2": 0.62,
    },
    source_name="spec_sheet",
)

RE_SCRAM_411_2022 = spec_from_dict(
    {
        "manufacturer": "Royal Enfield",
        "model_name": "Scram 411",
        "model_code": "Scram",
        "year_from": 2022,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 411.0,
        "bore_mm": 78.0,
        "stroke_mm": 86.0,
        "compression_ratio": 9.5,
        "cylinders": 1,
        # Rating: Royal Enfield "24.3BHP(17.88KW)@6500RPM", "32NM 4000-4500RPM".
        # 17.88 kW is 24.0 hp (24.3 is its PS figure, printed as bhp)
        # (reports/engine_ratings_2026_12.md).
        "peak_power_hp": 24.0,
        "peak_power_rpm": 6500,
        "peak_torque_nm": 32.0,
        "peak_torque_rpm": 4000,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [2.917, 1.938, 1.474, 1.167, 0.955],
        "front_sprocket": 15,
        "rear_sprocket": 40,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 185 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Royal Enfield Scram
        # 411 specifications PDF "KERB WEIGHT (WITHOUT FUEL) 185 KG; FUEL CAPACITY 15
        # LITRES (APPROX)"
        # (https://www.royalenfield.com/content/dam/royal-enfield/scram/specifications/scram-411-specifications.pdf).
        # Royal Enfield's figure excludes fuel: 185 kg plus a full 15 L tank at 0.74
        # kg/L (the intake reviewer's no-fuel conversion) is 196.1 kg.
        "wet_mass_kg": 196.1,
        "wheelbase_mm": 1455.0,
        "front_tire_size": "100/90-19",
        "rear_tire_size": "120/90-17",
        "cd": 0.82,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)

RE_SHOTGUN_650_2024 = spec_from_dict(
    {
        "manufacturer": "Royal Enfield",
        "model_name": "Shotgun 650",
        "model_code": "Shotgun",
        "year_from": 2024,
        "year_to": 2026,
        "category": "cruiser",
        "displacement_cc": 648.0,
        "bore_mm": 78.0,
        "stroke_mm": 67.8,
        "compression_ratio": 9.5,
        "cylinders": 2,
        "rated_power": {
            "kw": 34.6,
            "reads": [
                "Royal Enfield Shotgun 650 technical specifications (Indonesia): 'Daya maks 34,6 kW @ 7250 rpm'",
                "Motorrad & Reisen Shotgun 650 2024: '47 PS ( 34,6 kW ) bei 7.250 U/min'",
            ],
        },
        "peak_power_hp": 46.4,
        "peak_power_rpm": 7250,
        "peak_torque_nm": 52.3,
        "peak_torque_rpm": 5650,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 6,
        "gear_ratios": [2.786, 1.938, 1.478, 1.182, 0.960, 0.821],
        "front_sprocket": 15,
        "rear_sprocket": 40,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 240 kg previously stored as dry mass is the
        # published kerb figure. Source: Royal Enfield UK Shotgun 650 tech specs PDF
        # "Kerb Weight 240 kg (with 90% fuel & oil)"
        # (https://www.royalenfield.com/content/dam/royal-enfield/united-kingdom/motorcycles/technical-specifications/royal-enfield-shotgun-650-tech-specs-uk-english.pdf).
        "wet_mass_kg": 240.0,
        "wheelbase_mm": 1465.0,
        "front_tire_size": "100/90-18",
        "rear_tire_size": "150/70-17",
        "cd": 0.88,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)

RE_GUERRILLA_450_2024 = spec_from_dict(
    {
        "manufacturer": "Royal Enfield",
        "model_name": "Guerrilla 450",
        "model_code": "G450",
        "year_from": 2024,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 452.0,
        "bore_mm": 84.0,
        "stroke_mm": 81.5,
        "compression_ratio": 11.5,
        "cylinders": 1,
        # Rating: Royal Enfield "Maximum Power 29.44 kW @ 8000 rpm", "Maximum
        # Torque 40 Nm @ 5500 rpm". 29.44 kW = 39.5 hp; the entry carried the
        # 40.02 PS figure (reports/engine_ratings_2026_12.md).
        "peak_power_hp": 39.5,
        "peak_power_rpm": 8000,
        "peak_torque_nm": 40.0,
        "peak_torque_rpm": 5500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.786, 1.938, 1.478, 1.182, 0.960, 0.821],
        "front_sprocket": 15,
        "rear_sprocket": 40,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 185 kg previously stored as dry mass is the
        # published kerb figure. Source: Royal Enfield India Guerrilla 450 technical
        # specifications PDF "Kerb Weight (90% Fuel + Oil) 185 kg"
        # (https://www.royalenfield.com/content/dam/open-pdf/royal-enfield-guerrilla-450-technical-specifications_IN.pdf).
        # Sheet is the 2026 model.
        "wet_mass_kg": 185.0,
        "wheelbase_mm": 1440.0,
        "front_tire_size": "120/70-17",
        "rear_tire_size": "160/60-17",
        "cd": 0.78,
        "frontal_area_m2": 0.54,
    },
    source_name="spec_sheet",
)

# ── Jawa / Yezdi (Indian market retro brands) ─────────────────────────
JAWA_42_2018 = spec_from_dict(
    {
        "manufacturer": "Jawa",
        "model_name": "Jawa 42",
        "model_code": "J42",
        "year_from": 2018,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 293.9,
        "bore_mm": 76.0,
        "stroke_mm": 65.0,
        "compression_ratio": 10.5,
        "cylinders": 1,
        # 2026-10 epoch: was 27.33 "hp" — that is the PS rating. Classic
        # Legends' 27.33 PS = 26.96 hp ("just a hair under 27 hp", RideApart
        # 2021 Jawa Forty-Two report; 27.02 Nm torque unchanged). The PS
        # value as hp made the pair inconsistent (1.06x).
        "peak_power_hp": 26.96,
        "peak_power_rpm": 6800,
        "peak_torque_nm": 27.02,
        "peak_torque_rpm": 5000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.833, 1.875, 1.500, 1.227, 1.043, 0.912],
        "front_sprocket": 15,
        "rear_sprocket": 40,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 170 kg previously stored as dry mass is the
        # published kerb figure. Source: BikeAdvice, "Jawa, Forty Two & Perak BS6
        # Weights Listed" (12 Jun 2020) "Forty Two 170 kg (BS4) 172 kg (BS6)"
        # (https://bikeadvice.in/bs6-jawa-weight-forty-two-perak/). BS4 figure from the
        # table's 'Forty Two' row; BS6 is 172 kg. DriveSpark's 2018 launch report also
        # gives 170 kg kerb.
        "wet_mass_kg": 170.0,
        "wheelbase_mm": 1369.0,
        "front_tire_size": "90/90-18",
        "rear_tire_size": "120/80-17",
        "cd": 0.86,
        "frontal_area_m2": 0.56,
    },
    source_name="spec_sheet",
)

JAWA_PERAK_2020 = spec_from_dict(
    {
        "manufacturer": "Jawa",
        "model_name": "Perak",
        "model_code": "Perak",
        "year_from": 2020,
        "year_to": 2026,
        "category": "cruiser",
        "displacement_cc": 334.0,
        "bore_mm": 81.0,
        "stroke_mm": 65.0,
        "compression_ratio": 10.5,
        "cylinders": 1,
        "peak_power_hp": 30.64,
        "peak_power_rpm": 8000,
        "peak_torque_nm": 32.7,
        "peak_torque_rpm": 5500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.833, 1.875, 1.500, 1.227, 1.043, 0.912],
        "front_sprocket": 15,
        "rear_sprocket": 40,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 175 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Autocar India Jawa
        # Perak specifications (2026) "Kerb Weight 187 kg"
        # (https://www.autocarindia.com/bikes/jawa/perak/specifications). Page shows the
        # current model.
        "wet_mass_kg": 187.0,
        "wheelbase_mm": 1438.0,
        "front_tire_size": "90/90-18",
        "rear_tire_size": "120/80-17",
        "cd": 0.90,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)

# ── Yezdi Roadster 334 (2022-2026) ──────────────────────────────────────
# CANONICAL ENTRY (2026-08-08 de-duplication). An exact-key duplicate lived
# in known_bikes_extended.py and was removed; this entry survives because
# its 29.0 hp is the better read of the published 29.7 PS crank claim (the
# twin said 28.6 hp) and its mass follows the same kerb-based convention as
# the rest of the Indian catalogue. Two fields were taken FROM the deleted
# twin because they were verifiably right and this entry was wrong: the
# tyre sizes. Mass corrected 188 -> 184 kg (the published kerb figure).
# Sources: ZigWheels / BikeDekho Yezdi Roadster specification
#          (334 cc, 81.0 x 65.0 mm bore x stroke, 29.7 PS, 29.0 Nm,
#          184 kg kerb, 1440 mm wheelbase, 100/90-18 front and
#          130/80-17 rear tyres, 6-speed, 12.5 L tank);
#          Yezdi Scrambler brochure (shared 334 cc BG6 platform,
#          81 x 65 mm confirmed across Roadster / Scrambler / Adventure).
# Follow-up (NOT changed here, unsourced either way): this entry's F15/R40
# final drive and the deleted twin's F15/R37 disagree; neither could be
# confirmed against a Classic Legends parts catalogue.
YEZDI_ROADSTER_2022 = spec_from_dict(
    {
        "manufacturer": "Yezdi",
        "model_name": "Roadster",
        "model_code": "Roadster",
        "year_from": 2022,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 334.0,
        "bore_mm": 81.0,
        "stroke_mm": 65.0,
        "compression_ratio": 10.5,
        "cylinders": 1,
        "peak_power_hp": 29.0,
        "peak_power_rpm": 7300,
        "peak_torque_nm": 29.0,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.833, 1.875, 1.500, 1.227, 1.043, 0.912],
        "front_sprocket": 15,
        "rear_sprocket": 40,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 184 kg previously stored as dry mass is the
        # published kerb figure. Source: GaadiWaadi, 'Yezdi Roadster vs Adventure vs
        # Scrambler key differences' (20 Jan 2022, launch) "Roadster 184 kg"
        # (https://gaadiwaadi.com/yezdi-roadster-vs-adventure-vs-scrambler-key-differences-explained/).
        # From the article's kerb-weight comparison, 20 Jan 2022 launch.
        "wet_mass_kg": 184.0,
        "wheelbase_mm": 1440.0,
        # 18" front / 17" rear per the factory tyre specification.
        "front_tire_size": "100/90-18",
        "rear_tire_size": "130/80-17",
        "cd": 0.82,
        "frontal_area_m2": 0.55,
    },
    source_name="spec_sheet",
)

YEZDI_SCRAMBLER_2022 = spec_from_dict(
    {
        "manufacturer": "Yezdi",
        "model_name": "Scrambler",
        "model_code": "Scrambler",
        "year_from": 2022,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 334.0,
        "bore_mm": 81.0,
        "stroke_mm": 65.0,
        "compression_ratio": 10.5,
        "cylinders": 1,
        "peak_power_hp": 29.0,
        "peak_power_rpm": 8000,
        "peak_torque_nm": 28.2,
        "peak_torque_rpm": 6750,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.833, 1.875, 1.500, 1.227, 1.043, 0.912],
        "front_sprocket": 15,
        "rear_sprocket": 40,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 182 kg previously stored as dry mass is the
        # published kerb figure. Source: GaadiWaadi, 'Yezdi Roadster vs Adventure vs
        # Scrambler key differences' (20 Jan 2022, launch) "Scrambler 182 kg"
        # (https://gaadiwaadi.com/yezdi-roadster-vs-adventure-vs-scrambler-key-differences-explained/).
        # From the article's kerb-weight comparison, 20 Jan 2022 launch.
        "wet_mass_kg": 182.0,
        "wheelbase_mm": 1435.0,
        "front_tire_size": "100/90-19",
        "rear_tire_size": "140/80-17",
        "cd": 0.84,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)

# ── Yezdi Adventure 334 (2022-2026) ─────────────────────────────────────
# CANONICAL ENTRY (2026-08-08 de-duplication). An exact-key duplicate lived
# in known_bikes_extended.py and was removed; this entry survives because
# its engine figures match the published Adventure tune (30 bhp @ 8000 rpm,
# 29.9 Nm @ 6500 — the deleted twin carried the Roadster's 28.6 hp @ 7300)
# and its 187 kg is the published kerb weight. BOTH duplicates had the
# wheels wrong: the Adventure runs a 21" front, not a 19".
# Sources: ZigWheels / BikeWale / CarDekho Yezdi Adventure specification
#          (334 cc, 29.6 PS class figure @ 8000 rpm, 29.9 Nm, 187 kg kerb,
#          1465 mm wheelbase, 21" front and 17" rear spoke wheels wearing
#          90/90-21 and 130/80-17 CEAT Gripp XL tyres);
#          Yezdi Scrambler brochure (shared 334 cc BG6 platform,
#          81 x 65 mm bore x stroke across all three variants).
YEZDI_ADVENTURE_2022 = spec_from_dict(
    {
        "manufacturer": "Yezdi",
        "model_name": "Adventure",
        "model_code": "Adv",
        "year_from": 2022,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 334.0,
        "bore_mm": 81.0,
        "stroke_mm": 65.0,
        "compression_ratio": 10.5,
        "cylinders": 1,
        "peak_power_hp": 30.2,
        "peak_power_rpm": 8000,
        "peak_torque_nm": 29.9,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.833, 1.875, 1.500, 1.227, 1.043, 0.912],
        "front_sprocket": 15,
        "rear_sprocket": 40,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 187 kg previously stored as dry mass is the
        # published kerb figure. Source: GaadiWaadi, 'Yezdi Roadster vs Adventure vs
        # Scrambler key differences' (20 Jan 2022, launch) "ADV weighs 188 kg"
        # (https://gaadiwaadi.com/yezdi-roadster-vs-adventure-vs-scrambler-key-differences-explained/).
        # From the article's kerb-weight comparison, 20 Jan 2022 launch.
        "wet_mass_kg": 188.0,
        "wheelbase_mm": 1465.0,
        # 21"/17" ADV wheel pair (was 100/90-19 + 140/80-17 here and
        # 100/90-19 + 130/80-17 on the deleted twin — both wrong up front).
        "front_tire_size": "90/90-21",
        "rear_tire_size": "130/80-17",
        "cd": 0.86,
        "frontal_area_m2": 0.60,
    },
    source_name="spec_sheet",
)

# ── Benelli (Indian market) ───────────────────────────────────────────
BENELLI_302R_2017 = spec_from_dict(
    {
        "manufacturer": "Benelli",
        "model_name": "302R",
        "model_code": "302R",
        "year_from": 2017,
        "year_to": 2022,
        "category": "sport",
        "displacement_cc": 300.0,
        "bore_mm": 65.0,
        "stroke_mm": 45.2,
        "compression_ratio": 11.5,
        "cylinders": 2,
        "peak_power_hp": 38.0,
        "peak_power_rpm": 11500,
        "peak_torque_nm": 26.5,
        "peak_torque_rpm": 10000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.786, 1.938, 1.478, 1.182, 0.960, 0.821],
        "front_sprocket": 14,
        "rear_sprocket": 44,
        "chain_pitch": "520",
        # Kerb weight: Autocar India, '2017 Benelli 302R vs Kawasaki Ninja 300:
        # Specifications comparison' (26 Jul 2017) prints "Kerb weight |
        # 198kg". Replaces the 193 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 198.0,
        "wheelbase_mm": 1410.0,
        "front_tire_size": "120/70-17",
        "rear_tire_size": "160/60-17",
        "cd": 0.62,
        "frontal_area_m2": 0.50,
    },
    source_name="spec_sheet",
)

BENELLI_TNT_300_2018 = spec_from_dict(
    {
        "manufacturer": "Benelli",
        "model_name": "TNT 300",
        "model_code": "TNT300",
        "year_from": 2018,
        "year_to": 2022,
        "category": "naked",
        "displacement_cc": 300.0,
        "bore_mm": 65.0,
        "stroke_mm": 45.2,
        "compression_ratio": 11.5,
        "cylinders": 2,
        "peak_power_hp": 38.0,
        "peak_power_rpm": 11500,
        "peak_torque_nm": 26.5,
        "peak_torque_rpm": 10000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.786, 1.938, 1.478, 1.182, 0.960, 0.821],
        "front_sprocket": 14,
        "rear_sprocket": 44,
        "chain_pitch": "520",
        "dry_mass_kg": 196.0,
        "wheelbase_mm": 1410.0,
        "front_tire_size": "120/70-17",
        "rear_tire_size": "160/60-17",
        "cd": 0.78,
        "frontal_area_m2": 0.54,
    },
    source_name="spec_sheet",
)

BENELLI_IMPERIALE_400_2019 = spec_from_dict(
    {
        "manufacturer": "Benelli",
        "model_name": "Imperiale 400",
        "model_code": "Imp400",
        "year_from": 2019,
        "year_to": 2024,
        "category": "cruiser",
        "displacement_cc": 374.0,
        "bore_mm": 82.0,
        "stroke_mm": 70.8,
        "compression_ratio": 9.5,
        "cylinders": 1,
        "peak_power_hp": 21.1,
        "peak_power_rpm": 5500,
        "peak_torque_nm": 29.0,
        "peak_torque_rpm": 4500,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [2.846, 1.947, 1.440, 1.125, 0.923],
        "front_sprocket": 17,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # Kerb weight: Motorcycle.com specs, 2024 Benelli Imperiale 400 prints
        # "Wet Weight (lbs/kg) 452 / 205". Replaces the 205 kg this entry
        # stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 205.0,
        "wheelbase_mm": 1440.0,
        "front_tire_size": "110/90-19",
        "rear_tire_size": "140/70-18",
        "cd": 0.92,
        "frontal_area_m2": 0.60,
    },
    source_name="spec_sheet",
)

BENELLI_502C_2020 = spec_from_dict(
    {
        "manufacturer": "Benelli",
        "model_name": "502C",
        "model_code": "502C",
        "year_from": 2020,
        "year_to": 2025,
        "category": "cruiser",
        "displacement_cc": 500.0,
        "bore_mm": 69.0,
        "stroke_mm": 66.8,
        "compression_ratio": 11.5,
        "cylinders": 2,
        # Rating: Benelli press kit "47.6 hp (35 kW) at 8500 rpm, with torque of
        # 46 Nm at 6000 rpm". 35 kW = 46.9 hp; 47.6 is the CV figure
        # (reports/engine_ratings_2026_12.md).
        "rated_power": {
            "kw": 35.0,
            "reads": [
                "Benelli press kit 502C: '47.6 hp (35 kW) at 8500 rpm'",
                "soymotero 502C: '47,8 CV a 8.500 rpm' (35.2 kW, within 0.5 %)",
            ],
        },
        "peak_power_hp": 46.9,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 46.0,
        "peak_torque_rpm": 6000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.786, 1.938, 1.478, 1.182, 0.960, 0.821],
        "front_sprocket": 15,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # Kerb weight: Autocar India, Benelli 502C specifications prints "Kerb
        # Weight on the Benelli 502C Standard: 216 kg.". Replaces the 217 kg
        # this entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 216.0,
        "wheelbase_mm": 1600.0,
        "front_tire_size": "120/70-17",
        "rear_tire_size": "160/60-17",
        "cd": 0.88,
        "frontal_area_m2": 0.60,
    },
    source_name="spec_sheet",
)

# ── CFMoto (Indian market 2023+) ──────────────────────────────────────
CFMOTO_300NK_2024 = spec_from_dict(
    {
        "manufacturer": "CFMoto",
        "model_name": "300NK",
        "model_code": "300NK",
        "year_from": 2024,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 292.4,
        "bore_mm": 78.0,
        "stroke_mm": 61.2,
        "compression_ratio": 11.5,
        "cylinders": 1,
        "peak_power_hp": 29.1,
        "peak_power_rpm": 8750,
        "peak_torque_nm": 25.3,
        "peak_torque_rpm": 7250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.786, 1.938, 1.478, 1.182, 0.960, 0.821],
        "front_sprocket": 14,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        "dry_mass_kg": 151.0,
        "wheelbase_mm": 1365.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "140/60-17",
        "cd": 0.80,
        "frontal_area_m2": 0.54,
    },
    source_name="spec_sheet",
)

CFMOTO_450NK_2024 = spec_from_dict(
    {
        "manufacturer": "CFMoto",
        "model_name": "450NK",
        "model_code": "450NK",
        "year_from": 2024,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 449.5,
        "bore_mm": 72.0,
        "stroke_mm": 55.2,
        "compression_ratio": 11.5,
        "cylinders": 2,
        "peak_power_hp": 47.6,
        "peak_power_rpm": 10000,
        "peak_torque_nm": 39.0,
        "peak_torque_rpm": 7500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.786, 1.938, 1.478, 1.182, 0.960, 0.821],
        "front_sprocket": 15,
        "rear_sprocket": 41,
        "chain_pitch": "520",
        # Kerb weight: CFMOTO Australia, 450NK ABS model page prints "Wet
        # Weight:173kg". Replaces the 172 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 173.0,
        "wheelbase_mm": 1365.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "150/60-17",
        "cd": 0.80,
        "frontal_area_m2": 0.54,
    },
    source_name="spec_sheet",
)

CFMOTO_650NK_2023 = spec_from_dict(
    {
        "manufacturer": "CFMoto",
        "model_name": "650NK",
        "model_code": "650NK",
        "year_from": 2023,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 649.3,
        "bore_mm": 83.0,
        "stroke_mm": 60.0,
        "compression_ratio": 11.3,
        "cylinders": 2,
        "peak_power_hp": 61.0,
        "peak_power_rpm": 8750,
        "peak_torque_nm": 56.0,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.636, 1.778, 1.381, 1.136, 0.955, 0.840],
        "front_sprocket": 15,
        "rear_sprocket": 41,
        "chain_pitch": "520",
        "dry_mass_kg": 206.0,
        "wheelbase_mm": 1415.0,
        "front_tire_size": "120/70-17",
        "rear_tire_size": "160/60-17",
        "cd": 0.82,
        "frontal_area_m2": 0.56,
    },
    source_name="spec_sheet",
)

CFMOTO_300SR_2024 = spec_from_dict(
    {
        "manufacturer": "CFMoto",
        "model_name": "300SR",
        "model_code": "300SR",
        "year_from": 2024,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 292.4,
        "bore_mm": 78.0,
        "stroke_mm": 61.2,
        "compression_ratio": 11.5,
        "cylinders": 1,
        "peak_power_hp": 29.0,
        "peak_power_rpm": 8750,
        "peak_torque_nm": 25.3,
        "peak_torque_rpm": 7250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.786, 1.938, 1.478, 1.182, 0.960, 0.821],
        "front_sprocket": 14,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        "dry_mass_kg": 158.0,
        "wheelbase_mm": 1360.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "140/60-17",
        "cd": 0.62,
        "frontal_area_m2": 0.50,
    },
    source_name="spec_sheet",
)

# ── BMW Motorrad India (TVS-built 310 series) ─────────────────────────
BMW_G310R_2017 = spec_from_dict(
    {
        "manufacturer": "BMW",
        "model_name": "G310R",
        "model_code": "G310R",
        "year_from": 2017,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 313.0,
        "bore_mm": 80.0,
        "stroke_mm": 62.1,
        "compression_ratio": 10.6,
        "cylinders": 1,
        "peak_power_hp": 34.0,
        "peak_power_rpm": 9500,
        "peak_torque_nm": 28.0,
        "peak_torque_rpm": 7500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.600, 1.800, 1.400, 1.158, 1.000, 0.870],
        "front_sprocket": 16,
        "rear_sprocket": 40,
        "chain_pitch": "520",
        "dry_mass_kg": 158.5,
        "wheelbase_mm": 1374.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "150/60-17",
        "cd": 0.78,
        "frontal_area_m2": 0.52,
    },
    source_name="spec_sheet",
)

BMW_G310GS_2017 = spec_from_dict(
    {
        "manufacturer": "BMW",
        "model_name": "G310GS",
        "model_code": "G310GS",
        "year_from": 2017,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 313.0,
        "bore_mm": 80.0,
        "stroke_mm": 62.1,
        "compression_ratio": 10.6,
        "cylinders": 1,
        "peak_power_hp": 34.0,
        "peak_power_rpm": 9500,
        "peak_torque_nm": 28.0,
        "peak_torque_rpm": 7500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.600, 1.800, 1.400, 1.158, 1.000, 0.870],
        "front_sprocket": 16,
        "rear_sprocket": 40,
        "chain_pitch": "520",
        "dry_mass_kg": 169.5,
        "wheelbase_mm": 1420.0,
        "front_tire_size": "110/80-19",
        "rear_tire_size": "150/70-17",
        "cd": 0.85,
        "frontal_area_m2": 0.60,
    },
    source_name="spec_sheet",
)

BMW_G310RR_2021 = spec_from_dict(
    {
        "manufacturer": "BMW",
        "model_name": "G310RR",
        "model_code": "G310RR",
        "year_from": 2021,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 312.2,
        "bore_mm": 80.0,
        "stroke_mm": 62.1,
        "compression_ratio": 10.6,
        "cylinders": 1,
        "peak_power_hp": 34.0,
        "peak_power_rpm": 9700,
        "peak_torque_nm": 27.3,
        "peak_torque_rpm": 7700,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.600, 1.800, 1.400, 1.158, 1.000, 0.870],
        "front_sprocket": 14,
        "rear_sprocket": 46,
        "chain_pitch": "520",
        # Kerb weight: BMW Motorrad India, G 310 RR technical data prints
        # "Unladen weight, road ready, fully fuelled 174 kg 1)" plus 0.8 kg of
        # fuel to fill the 11 L tank. Replaces the 169 kg this entry stored as
        # dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 174.8,
        "wheelbase_mm": 1354.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "150/60-17",
        "cd": 0.64,
        "frontal_area_m2": 0.50,
    },
    source_name="spec_sheet",
)

# ── Harley-Davidson India (Hero-built) ────────────────────────────────
HARLEY_X440_2023 = spec_from_dict(
    {
        "manufacturer": "Harley-Davidson",
        "model_name": "X440",
        "model_code": "X440",
        "year_from": 2023,
        "year_to": 2026,
        "category": "cruiser",
        "displacement_cc": 440.0,
        "bore_mm": 79.6,
        "stroke_mm": 88.4,
        "compression_ratio": 9.5,
        "cylinders": 1,
        "peak_power_hp": 27.0,
        "peak_power_rpm": 6000,
        "peak_torque_nm": 38.0,
        "peak_torque_rpm": 4000,
        "fuel_system": "fi",
        "cooling": "oil",
        "valve_config": "sohc",
        "gears": 6,
        "gear_ratios": [2.923, 1.947, 1.476, 1.200, 1.000, 0.833],
        "front_sprocket": 15,
        "rear_sprocket": 44,
        "chain_pitch": "520",
        # Kerb weight: 91Wheels, Harley-Davidson X440 specifications prints
        # "The seat height of Harley-Davidson X440 is 805 mm and the kerb
        # weight is 190.5 kg.". Replaces the 190.5 kg this entry stored as dry
        # mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 190.5,
        "wheelbase_mm": 1418.0,
        "front_tire_size": "100/90-18",
        "rear_tire_size": "140/70-17",
        "cd": 0.92,
        "frontal_area_m2": 0.60,
    },
    source_name="spec_sheet",
)

# ── Aprilia (Indian market RS 457) ────────────────────────────────────
APRILIA_RS457_2024 = spec_from_dict(
    {
        "manufacturer": "Aprilia",
        "model_name": "RS 457",
        "model_code": "RS457",
        "year_from": 2024,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 457.0,
        "bore_mm": 69.0,
        "stroke_mm": 61.1,
        "compression_ratio": 13.1,
        "cylinders": 2,
        "peak_power_hp": 47.6,
        "peak_power_rpm": 9400,
        "peak_torque_nm": 43.5,
        "peak_torque_rpm": 6700,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.750, 1.938, 1.478, 1.182, 0.960, 0.821],
        "front_sprocket": 14,
        "rear_sprocket": 42,
        "chain_pitch": "520",
        # Kerb weight: Motorcycle.com spec database, 2024 Aprilia RS 457 prints
        # "Wet Weight (lbs/kg) 385 / 174.6". Replaces the 159 kg this entry
        # stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 174.6,
        "wheelbase_mm": 1365.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "150/60-17",
        "cd": 0.58,
        "frontal_area_m2": 0.48,
    },
    source_name="spec_sheet",
)

# EPOCH 2026-11-10 (duplicate adjudication): the 2024-2026 Tuono 457 entry (47.0 hp) was removed; the
# bike launched for 2025 and APRILIA_TUONO_457_2025 in known_bikes_extended.py (47.6 hp @
# 9400, Rider / Motorcycle.com) is the single row.


# ── Triumph (Indian market Scrambler 400X) ────────────────────────────
TRIUMPH_SCRAMBLER_400X_2023 = spec_from_dict(
    {
        "manufacturer": "Triumph",
        "model_name": "Scrambler 400X",
        "model_code": "S400X",
        "year_from": 2023,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 398.15,
        "bore_mm": 89.0,
        "stroke_mm": 64.0,
        "compression_ratio": 12.0,
        "cylinders": 1,
        # 2026-12 engine-platform pass: power was 40.0 (the PS figure). Triumph prints EC 40 PS /
        # 39.5 bhp @ 8,000 rpm (triumphmotorcycles.co.uk and .com.au Scrambler 400 X pages). Read twice.
        "peak_power_hp": 39.5,
        "peak_power_rpm": 8000,
        "peak_torque_nm": 37.5,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.833, 1.882, 1.500, 1.227, 1.043, 0.912],
        "front_sprocket": 15,
        "rear_sprocket": 44,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 179 kg previously stored as dry mass is the
        # published kerb figure. Source: Triumph Motorcycles UK specification page "Wet
        # Weight 179 kg"
        # (https://triumphmotorcycles.co.uk/motorcycles/classic/scrambler-400-x/specification).
        # Undated Triumph page.
        "wet_mass_kg": 179.0,
        "wheelbase_mm": 1418.0,
        "front_tire_size": "100/90-19",
        "rear_tire_size": "140/80-17",
        "cd": 0.84,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)

# ── KTM (Indian market — earlier gens + 390 Adventure) ────────────────
KTM_DUKE_390_2013 = spec_from_dict(
    {
        "manufacturer": "KTM",
        "model_name": "Duke 390",
        "model_code": "390-Gen1",
        "year_from": 2013,
        "year_to": 2016,
        "category": "naked",
        "displacement_cc": 373.2,
        "bore_mm": 89.0,
        "stroke_mm": 60.0,
        "compression_ratio": 12.6,
        "cylinders": 1,
        "peak_power_hp": 43.0,
        "peak_power_rpm": 9500,
        "peak_torque_nm": 35.0,
        "peak_torque_rpm": 7250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.833, 1.875, 1.500, 1.227, 1.043, 0.912],
        "front_sprocket": 15,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # Kerb weight: Rider Magazine, 2018 KTM 390 Duke road test (text)
        # prints "raised the curb weight by 19 pounds, from 340 to 359".
        # Replaces the 139 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 154.2,
        "wheelbase_mm": 1367.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "150/60-17",
        "cd": 0.80,
        "frontal_area_m2": 0.52,
    },
    source_name="spec_sheet",
)

KTM_390_ADVENTURE_2020 = spec_from_dict(
    {
        "manufacturer": "KTM",
        "model_name": "390 Adventure",
        "model_code": "390Adv",
        "year_from": 2020,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 373.2,
        "bore_mm": 89.0,
        "stroke_mm": 60.0,
        "compression_ratio": 12.6,
        "cylinders": 1,
        "peak_power_hp": 43.0,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 37.0,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.833, 1.875, 1.500, 1.227, 1.043, 0.912],
        "front_sprocket": 15,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # Kerb weight: Rider Magazine, 2020 KTM 390 Adventure road test spec
        # box prints "Wet Weight: 387 lbs. (as tested)". Replaces the 172 kg
        # this entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 175.5,
        "wheelbase_mm": 1430.0,
        "front_tire_size": "100/90-19",
        "rear_tire_size": "130/80-17",
        "cd": 0.82,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)

# ═══════════════════════════════════════════════════════════════════════
# PHASE 4+ EXPANSION (April 2026) — Worldwide 300cc+ since 2000
# ═══════════════════════════════════════════════════════════════════════

# ── Honda (worldwide) ───────────────────────────────────
HONDA_CBR929RR_2000 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CBR929RR Fireblade",
        "model_code": "SC44",
        "year_from": 2000,
        "year_to": 2001,
        "category": "sport",
        "displacement_cc": 929.0,
        "bore_mm": 74.0,
        "stroke_mm": 54.0,
        "compression_ratio": 11.3,
        "cylinders": 4,
        "rated_power": {
            "kw": 111.8,
            "reads": [
                "motorcyclespecs CBR929RR 2001: '111.8 kW / 152 hp @ 10750rpm'",
                "Motorrad & Reisen CBR900RR 2000: '152 PS ( 111,9 kW ) bei 11.000 U/min'",
            ],
        },
        "peak_power_hp": 149.9,
        "peak_power_rpm": 11000,
        "peak_torque_nm": 104.0,
        "peak_torque_rpm": 8500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.750, 2.000, 1.667, 1.444, 1.286, 1.150],
        "front_sprocket": 16,
        "rear_sprocket": 42,
        "chain_pitch": "530",
        # Measured kerb weight: Sport Rider put its CBR929RR '00 test bike
        # (issue 6/00, 8/00, 12/01) on a scale with a full tank, 434 lb. Replaces the 170 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 196.9,
        "wheelbase_mm": 1405.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.62,
        "frontal_area_m2": 0.49,
    },
    source_name="spec_sheet",
)

HONDA_CBR954RR_2002 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CBR954RR Fireblade",
        "model_code": "SC50",
        "year_from": 2002,
        "year_to": 2003,
        "category": "sport",
        "displacement_cc": 954.0,
        "bore_mm": 75.0,
        "stroke_mm": 54.0,
        "compression_ratio": 11.5,
        "cylinders": 4,
        "peak_power_hp": 154.0,
        "peak_power_rpm": 11250,
        "peak_torque_nm": 105.0,
        "peak_torque_rpm": 8500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.750, 2.000, 1.667, 1.444, 1.286, 1.150],
        "front_sprocket": 16,
        "rear_sprocket": 40,
        "chain_pitch": "530",
        # Measured kerb weight: Sport Rider put its CBR954RR '02 test bike
        # (issue 6/02) on a scale with a full tank, 429 lb. Replaces the 168 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 194.6,
        "wheelbase_mm": 1400.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.60,
        "frontal_area_m2": 0.48,
    },
    source_name="spec_sheet",
)

HONDA_VTR1000_SP2_2002 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "VTR1000 SP2 (RC51)",
        "model_code": "SC45",
        "year_from": 2002,
        "year_to": 2006,
        "category": "sport",
        "displacement_cc": 999.0,
        "bore_mm": 100.0,
        "stroke_mm": 63.6,
        "compression_ratio": 10.8,
        "cylinders": 2,
        "peak_power_hp": 133.0,
        "peak_power_rpm": 9500,
        "peak_torque_nm": 105.0,
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.615, 1.928, 1.571, 1.333, 1.181, 1.086],
        "front_sprocket": 16,
        "rear_sprocket": 41,
        "chain_pitch": "530",
        # Measured kerb weight: Sport Rider put its RC51 '02 test bike
        # (issue 10/02) on a scale with a full tank, 483 lb. Replaces the 194 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 219.1,
        "wheelbase_mm": 1420.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.62,
        "frontal_area_m2": 0.50,
    },
    source_name="spec_sheet",
)

HONDA_VFR800_2014 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "VFR800F Interceptor",
        "model_code": "RC79",
        "year_from": 2014,
        "year_to": 2021,
        "category": "sport",
        "displacement_cc": 782.0,
        "bore_mm": 72.0,
        "stroke_mm": 48.0,
        "compression_ratio": 11.8,
        "cylinders": 4,
        "rated_power": {
            "kw": 77.9,
            "reads": [
                "Honda Motor Europe 2014 VFR800F press pack: 'Max. Power Output 77.9kW @ 10,250rpm'",
                "Motorrad & Reisen VFR800F 2014: '106 PS ( 78 kW ) bei 10.250 U/min'",
            ],
        },
        "peak_power_hp": 104.5,
        "peak_power_rpm": 10250,
        "peak_torque_nm": 75.0,
        "peak_torque_rpm": 8500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.615, 1.937, 1.578, 1.333, 1.160, 1.038],
        "front_sprocket": 16,
        "rear_sprocket": 43,
        "chain_pitch": "530",
        # 2026-12 kerb-weight fix: replaces the 219 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Honda Motor Europe
        # 2014 VFR800F press pack (hondanews.eu), 4 Nov 2013 "Kerb Weight: 242kg"
        # (https://hondanews.eu/eu/en/motorcycles/media/pressreleases/35085/2014-vfr800f-press-pack).
        "wet_mass_kg": 242.0,
        "wheelbase_mm": 1460.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.68,
        "frontal_area_m2": 0.54,
    },
    source_name="spec_sheet",
)

HONDA_CB500F_2019 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CB500F",
        "model_code": "PC58",
        "year_from": 2019,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 471.0,
        "bore_mm": 67.0,
        "stroke_mm": 66.8,
        "compression_ratio": 10.7,
        "cylinders": 2,
        "peak_power_hp": 47.0,
        "peak_power_rpm": 8600,
        "peak_torque_nm": 43.0,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # 2026-10 epoch round 2: gearing UNVERIFIED (open) — this cassette
        # and the importer's Tier-2 primary (1.85) give an overall 1st of
        # ~13.9:1, while the CBR500R Tier-1 entry (same 471 cc twin and
        # gearbox family) gives ~18.2:1; no primary source located.
        "gear_ratios": [2.750, 1.857, 1.444, 1.200, 1.035, 0.925],
        "front_sprocket": 15,
        "rear_sprocket": 41,
        "chain_pitch": "520",
        # Was 189 kg = Honda's KERB mass entered as dry (Padgett's 21YM spec:
        # kerb 189 kg, fuel 17.1 L inc. reserve —
        # https://www.padgettsmotorcycles.com/honda/21ym-honda-cb500f/), then
        # the importer added its own 12.2 kg fluid payload on top. Dry ~=
        # 189 - 17.1 L x 0.74 kg/L (12.7) = 176.3 kg (oil + coolant ignored).
        # 2026-12 kerb-weight fix: replaces the 176.3 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Honda Motor Europe
        # press release (hondanews.eu), 2019 Honda CB500F, 6 Nov 2018 "Kerb Weight |
        # 189kg"
        # (https://hondanews.eu/eu/en/motorcycles/media/pressreleases/155718/2019-honda-cb500f).
        "wet_mass_kg": 189.0,
        "wheelbase_mm": 1410.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "160/60ZR17",
        "cd": 0.75,
        "frontal_area_m2": 0.53,
    },
    source_name="spec_sheet",
)

HONDA_AFRICA_TWIN_1100_2020 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CRF1100L Africa Twin",
        "model_code": "SD09",
        "year_from": 2020,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 1084.0,
        "bore_mm": 92.0,
        "stroke_mm": 81.5,
        "compression_ratio": 10.1,
        "cylinders": 2,
        "peak_power_hp": 101.0,
        "peak_power_rpm": 7500,
        "peak_torque_nm": 105.0,
        "peak_torque_rpm": 6250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",
        "gears": 6,
        "gear_ratios": [2.615, 1.823, 1.409, 1.136, 0.956, 0.800],
        "front_sprocket": 16,
        "rear_sprocket": 42,
        "chain_pitch": "525",
        # 2026-12 kerb-weight fix: the 226 kg previously stored as dry mass is the
        # published kerb figure. Source: Honda Canada press release (hondanews.ca), 2020
        # Honda Africa Twin, 23 Sep 2019 "Wet weight is 4 kg (8.8 lb) lighter, at 226 kg
        # (498 lb)."
        # (https://hondanews.ca/en-CA/hci-power/releases/release-6b762a2251af77961fd0a35574728b5e3805c9cd-2020-honda-africa-twin).
        # Honda publishes no dry weight for it; the release does not say manual or DCT.
        "wet_mass_kg": 226.0,
        "wheelbase_mm": 1575.0,
        "front_tire_size": "90/90-21",
        "rear_tire_size": "150/70R18",
        "cd": 0.85,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)

HONDA_CB1100_2013 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CB1100",
        "model_code": "SC65",
        "year_from": 2013,
        "year_to": 2020,
        "category": "naked",
        "displacement_cc": 1140.0,
        "bore_mm": 73.5,
        "stroke_mm": 67.2,
        "compression_ratio": 9.5,
        "cylinders": 4,
        "peak_power_hp": 89.0,
        "peak_power_rpm": 7500,
        "peak_torque_nm": 93.0,
        "peak_torque_rpm": 5000,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "dohc",
        "gears": 5,
        "gear_ratios": [2.615, 1.818, 1.380, 1.125, 0.961],
        "front_sprocket": 18,
        "rear_sprocket": 42,
        "chain_pitch": "530",
        # 2026-12 data audit: the 237.0 kg previously stored as dry mass was an
        # estimate (Honda's kerb weight less 11 kg), which the importer's
        # fluid model then put ~10 kg above kerb. Published kerb weight:
        # Honda US 2013 CB1100 spec release: "Curb Weight 540 pounds" (244.9 kg, full tank).
        "wet_mass_kg": 245.0,
        "wheelbase_mm": 1490.0,
        "front_tire_size": "110/80R18",
        "rear_tire_size": "140/70R18",
        "cd": 0.78,
        "frontal_area_m2": 0.56,
    },
    source_name="spec_sheet",
)

# ── Yamaha (worldwide) ──────────────────────────────────
YAMAHA_R6_2003 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "YZF-R6 (5SL)",
        "model_code": "5SL",
        "year_from": 2003,
        "year_to": 2005,
        "category": "sport",
        "displacement_cc": 599.0,
        "bore_mm": 65.5,
        "stroke_mm": 44.5,
        "compression_ratio": 12.4,
        "cylinders": 4,
        "rated_power": {
            "kw": 86.0,
            "reads": [
                "Yamaha Motor global news 11 Sep 2002, 2003 YZF-R6 German market: '86.0kW(117HP)/13,000rpm'; ram air '90.5kW (123HP) @ 13,000rpm'",
                "motorcyclespecs R6 2003: '115.3 hp / 86.0 kW @ 13000 rpm' (labelled rear wheel by the page; same as Yamaha's static figure)",
            ],
        },
        "peak_power_hp": 115.3,
        "peak_power_rpm": 13000,
        "peak_torque_nm": 66.0,
        "peak_torque_rpm": 12000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [
            2.750,
            2.000,
            1.667,
            1.444,
            1.304,
            1.208,
        ],  # 5SL SM 5SL-W001E-01; 6th=1.208 (13S=1.150)
        "front_sprocket": 16,
        "rear_sprocket": 45,
        "chain_pitch": "525",
        # Measured kerb weight: Sport Rider put its YZF-R6 '03 test bike
        # (issue 6/03, 12/03) on a scale with a full tank, 415 lb. Replaces the 162 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 188.2,
        "wheelbase_mm": 1380.0,
        "front_tire_size": "120/60ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.58,
        "frontal_area_m2": 0.47,
    },
    source_name="spec_sheet",
)

YAMAHA_R6_2008 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "YZF-R6 (13S)",
        "model_code": "13S",
        "year_from": 2008,
        "year_to": 2016,
        "category": "sport",
        "displacement_cc": 599.0,
        "bore_mm": 67.0,
        "stroke_mm": 42.5,
        "compression_ratio": 13.1,
        "cylinders": 4,
        "rated_power": {
            "kw": 94.9,
            "reads": [
                "Yamaha Motor global news 11 Sep 2007, 2008 European YZF-R6: 'Maximum power 94.9kW/14,500r/min'",
                "motorcyclespecs R6 2008: '94.9 kW / 129 hp @ 14500 rpm'; ram air '99.6 kW / 135 hp'",
            ],
        },
        "peak_power_hp": 127.3,
        "peak_power_rpm": 14500,
        "peak_torque_nm": 66.0,
        "peak_torque_rpm": 10500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.583, 2.000, 1.666, 1.444, 1.286, 1.150],
        "front_sprocket": 16,
        "rear_sprocket": 45,
        "chain_pitch": "525",
        # Measured kerb weight: Sport Rider put its YZF-R6 '08 test bike
        # (issue 7/08) on a scale with a full tank, 427 lb. Replaces the 166 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 193.7,
        "wheelbase_mm": 1380.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.58,
        "frontal_area_m2": 0.47,
    },
    source_name="spec_sheet",
)

YAMAHA_FZ1_2006 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "FZ1 Fazer",
        "model_code": "RN16",
        "year_from": 2006,
        "year_to": 2015,
        "category": "naked",
        "displacement_cc": 998.0,
        "bore_mm": 77.0,
        "stroke_mm": 53.6,
        "compression_ratio": 11.5,
        "cylinders": 4,
        "rated_power": {
            "kw": 110.3,
            "reads": [
                "Yamaha Motor global news 29 Sep 2005, 2006 FZ1: 'Maximum power 110.3kW (150PS) / 11,000rpm'",
                "Motorrad & Reisen FZ1 Fazer 2007-2009 (same RN16 engine): '150 PS ( 110 kW ) bei 11.000 U/min'",
            ],
        },
        "peak_power_hp": 147.9,
        "peak_power_rpm": 11000,
        "peak_torque_nm": 106.0,
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.531, 1.947, 1.555, 1.333, 1.190, 1.083],
        "front_sprocket": 17,
        "rear_sprocket": 45,
        "chain_pitch": "530",
        # Measured kerb weight: Sport Rider put its FZ1 '07 test bike
        # (issue 9/07) on a scale with a full tank, 496 lb. Replaces the 199 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 225.0,
        "wheelbase_mm": 1460.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.72,
        "frontal_area_m2": 0.55,
    },
    source_name="spec_sheet",
)

YAMAHA_FZ6_2004 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "FZ6 Fazer",
        "model_code": "RJ07",
        "year_from": 2004,
        "year_to": 2009,
        "category": "naked",
        "displacement_cc": 600.0,
        "bore_mm": 65.5,
        "stroke_mm": 44.5,
        "compression_ratio": 12.2,
        "cylinders": 4,
        "rated_power": {
            "kw": 72.0,
            "reads": [
                "Yamaha Motor global news 21 Aug 2003, 2004 European FZ6-S Fazer: 'Maximum power 72kW(97.9PS)@12,000rpm'",
                "motorcyclespecs FZ6 Fazer 2004: '98 hp / 72 kW @ 12000 rpm'",
            ],
        },
        "peak_power_hp": 96.6,
        "peak_power_rpm": 12000,
        "peak_torque_nm": 63.0,
        "peak_torque_rpm": 10000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.583, 1.947, 1.545, 1.333, 1.190, 1.083],
        "front_sprocket": 16,
        "rear_sprocket": 46,
        "chain_pitch": "530",
        # Measured kerb weight: Sport Rider put its FZ6 '04 test bike
        # (issue 12/04) on a scale with a full tank, 461 lb. Replaces the 186 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 209.1,
        "wheelbase_mm": 1440.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.75,
        "frontal_area_m2": 0.55,
    },
    source_name="spec_sheet",
)

YAMAHA_FJR1300_2013 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "FJR1300",
        "model_code": "RP23",
        "year_from": 2013,
        "year_to": 2022,
        "category": "touring",
        "displacement_cc": 1298.0,
        "bore_mm": 79.0,
        "stroke_mm": 66.2,
        "compression_ratio": 10.8,
        "cylinders": 4,
        "rated_power": {
            "kw": 107.5,
            "reads": [
                "Yamaha Motor Europe 2018 FJR1300AE factsheet (engine as 2013): '107.5kW (146.2PS) @ 8,000 rpm'",
                "Motorrad & Reisen FJR1300 2013-2020: '146 PS (107 kW) bei 8.000'",
            ],
        },
        # Rating: Yamaha Europe FJR1300AE factsheet (2018; engine as 2013)
        # "107.5kW (146.2PS) @ 8,000 rpm", "138.0Nm (14.1kg-m) @ 7,000 rpm";
        # Motorrad & Reisen 2013-2020 "146 PS (107 kW) bei 8.000", "138 Nm bei
        # 7.000". 107.5 kW x 1.341 = 144.2 hp (146 is PS).
        "peak_power_hp": 144.2,
        "peak_power_rpm": 8000,
        "peak_torque_nm": 138.0,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.571, 1.667, 1.286, 1.040, 0.888, 0.777],
        "front_sprocket": 0,
        "rear_sprocket": 0,
        "chain_pitch": "shaft",
        "final_drive": "shaft",
        # 2026-12 data audit: the 289.0 kg previously stored as dry mass is the
        # published kerb (wet, full tank) figure. Source:
        # Yamaha EU FJR1300A factsheet: "Wet weight (including full oil and fuel tank) 289 kg".
        "wet_mass_kg": 289.0,
        "wheelbase_mm": 1545.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.78,
        "frontal_area_m2": 0.60,
    },
    source_name="spec_sheet",
)

YAMAHA_MT01_2005 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "MT-01",
        "model_code": "5YU",
        "year_from": 2005,
        "year_to": 2012,
        "category": "naked",
        "displacement_cc": 1670.0,
        "bore_mm": 97.0,
        "stroke_mm": 113.0,
        "compression_ratio": 8.4,
        "cylinders": 2,
        "rated_power": {
            "kw": 66.3,
            "reads": [
                "Yamaha Motor global showroom, MT-01 (2005): '66.3kW(90PS) / 4,750rpm'",
                "motorcyclespecs MT-01: '66.3 kW / 90 hp @ 4750 rpm'",
            ],
        },
        # Rating: Yamaha global showroom MT-01 (2005) "66.3kW(90PS) / 4,750rpm",
        # "150.1Nm (15.3kgf·m) / 3,750rpm"; motorcyclespecs "66.3 kW / 90 hp @
        # 4750 rpm", "150.1 Nm @ 3750". 66.3 kW x 1.341 = 88.9 hp (90 is PS).
        "peak_power_hp": 88.9,
        "peak_power_rpm": 4750,
        "peak_torque_nm": 150.1,
        "peak_torque_rpm": 3750,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "ohv",
        "gears": 5,
        "gear_ratios": [2.500, 1.625, 1.250, 1.038, 0.884],
        "front_sprocket": 17,
        "rear_sprocket": 40,
        "chain_pitch": "530",
        "dry_mass_kg": 240.0,
        "wheelbase_mm": 1525.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.80,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)

YAMAHA_SUPER_TENERE_1200_2014 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "Super Tenere XT1200Z",
        "model_code": "DP01",
        "year_from": 2014,
        "year_to": 2021,
        "category": "adventure",
        "displacement_cc": 1199.0,
        "bore_mm": 98.0,
        "stroke_mm": 79.5,
        "compression_ratio": 11.0,
        "cylinders": 2,
        "peak_power_hp": 112.0,
        "peak_power_rpm": 7250,
        "peak_torque_nm": 117.0,
        "peak_torque_rpm": 6000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.353, 1.647, 1.318, 1.083, 0.916, 0.800],
        "front_sprocket": 0,
        "rear_sprocket": 0,
        "chain_pitch": "shaft",
        "final_drive": "shaft",
        # 2026-12 kerb-weight fix: the 261 kg previously stored as dry mass is the
        # published kerb figure. Source: 1000PS model page (European spec table) "Kerb
        # Weight (with ABS) | 261 kg"
        # (https://www.1000ps.com/en-gb/model/4451/yamaha-xt1200z-super-tenere/2014).
        "wet_mass_kg": 261.0,
        "wheelbase_mm": 1540.0,
        "front_tire_size": "110/80R19",
        "rear_tire_size": "150/70R17",
        "cd": 0.85,
        "frontal_area_m2": 0.60,
    },
    source_name="spec_sheet",
)

# ── Kawasaki (worldwide) ────────────────────────────────
KAWASAKI_ZX7R_2003 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Ninja ZX-7R",
        "model_code": "ZX750P",
        "year_from": 2000,
        "year_to": 2003,
        "category": "sport",
        "displacement_cc": 748.0,
        "bore_mm": 73.0,
        "stroke_mm": 44.7,
        "compression_ratio": 11.5,
        "cylinders": 4,
        "peak_power_hp": 122.0,
        "peak_power_rpm": 11800,
        "peak_torque_nm": 80.0,
        "peak_torque_rpm": 9500,
        "fuel_system": "carb",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.571, 2.000, 1.666, 1.444, 1.304, 1.200],
        "front_sprocket": 16,
        "rear_sprocket": 43,
        "chain_pitch": "530",
        # Measured kerb weight: Sport Rider put its ZX-7R '00 test bike
        # (issue 6/00) on a scale with a full tank, 527 lb. Replaces the 203 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 239.0,
        "wheelbase_mm": 1435.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.60,
        "frontal_area_m2": 0.49,
    },
    source_name="spec_sheet",
)

KAWASAKI_Z750_2007 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Z750",
        "model_code": "ZR750L",
        "year_from": 2007,
        "year_to": 2012,
        "category": "naked",
        "displacement_cc": 748.0,
        "bore_mm": 68.4,
        "stroke_mm": 50.9,
        "compression_ratio": 11.3,
        "cylinders": 4,
        "rated_power": {
            "kw": 78.0,
            "reads": [
                "Motorrad & Reisen Z750 2007: '106 PS ( 78 kW ) bei 10.500 U/min'",
                "motorcyclespecs Z750 2007-08: '77.7 kW / 106 hp @ 10500 rpm'",
            ],
        },
        "peak_power_hp": 104.6,
        "peak_power_rpm": 10500,
        "peak_torque_nm": 78.0,
        "peak_torque_rpm": 8300,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.571, 1.941, 1.555, 1.333, 1.200, 1.095],
        "front_sprocket": 15,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        "dry_mass_kg": 203.0,
        "wheelbase_mm": 1440.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.75,
        "frontal_area_m2": 0.54,
    },
    source_name="spec_sheet",
)

KAWASAKI_Z800_2013 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Z800",
        "model_code": "ZR800A",
        "year_from": 2013,
        "year_to": 2016,
        "category": "naked",
        "displacement_cc": 806.0,
        "bore_mm": 71.0,
        "stroke_mm": 50.9,
        "compression_ratio": 11.9,
        "cylinders": 4,
        "rated_power": {
            "kw": 83.0,
            "reads": [
                "motorcyclespecs Z800 2013: '83.0 kW / 113 hp @ 10200 rpm'",
                "Motorrad & Reisen Z800 2013: '113 PS ( 83 kW ) bei 10.200 U/min'",
            ],
        },
        "peak_power_hp": 111.3,
        "peak_power_rpm": 10200,
        "peak_torque_nm": 83.0,
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.571, 1.941, 1.555, 1.333, 1.200, 1.095],
        "front_sprocket": 15,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 231 kg previously stored as dry mass is the
        # published kerb figure. Source: Total Motorcycle reprint of Kawasaki's 2013
        # Z800 spec tables "Curb Mass 229 kg"
        # (https://www.totalmotorcycle.com/motorcycles/2013models/2013-Kawasaki-Z800).
        # UK listing; the Australian listing gives 231 kg.
        "wet_mass_kg": 229.0,
        "wheelbase_mm": 1445.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.75,
        "frontal_area_m2": 0.55,
    },
    source_name="spec_sheet",
)

# ── Kawasaki Versys 650 KLE650F (2015-2020; 2021-2024 below) ─────────────────────────────
# CANONICAL ENTRY (2026-08-08 de-duplication). An exact-key duplicate lived
# in known_bikes_extended.py and was removed; every field the two disagreed
# on resolves in this entry's favour against Kawasaki's own published
# figures: 1415 mm wheelbase (the twin said 1450), a 15T/46T final drive
# (the twin said 15/43 — Kawasaki publishes a final reduction ratio of
# 3.067, and 46/15 = 3.067 exactly while 43/15 = 2.867 matches nothing),
# 216 kg curb mass, and radial 120/70ZR17 / 160/60ZR17 rubber.
# Sources: Kawasaki 2015 Versys 650 specification (649 cc, 51 kW @ 8500,
#          216 kg curb, 1415 mm wheelbase, final reduction 3.067,
#          21 L tank) via motorcyclespecifications.com and ultimatespecs;
#          Dennis Kirk / JT OEM fitment data for the 2015 KLE650F
#          (520 chain, 114 links, 15T front, 46T rear).
KAWASAKI_VERSYS_650_2015 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Versys 650",
        "model_code": "KLE650F",
        "year_from": 2015,
        "year_to": 2020,
        "category": "adventure",
        "displacement_cc": 649.0,
        "bore_mm": 83.0,
        "stroke_mm": 60.0,
        "compression_ratio": 10.8,
        "cylinders": 2,
        # Kawasaki's 2015-2020 rating (reports/rated_power_2026_12.md section 12):
        # 69 PS (51 kW) at 8,500 rpm and 64 Nm at 7,000; the 2021 Euro 5 bike
        # is its own row.
        "rated_power": {
            "kw": 51.0,
            "reads": [
                "Motorrad & Reisen datenbank Versys 650 2015-2020: '69 PS (51 kW) bei 8.500 U/min', '64 Nm bei 7.000 U/min'",
                "Le Repaire des Motards Versys 650 modele 2015: '69 cv a 8.500 tr/min' (50.7 kW, 0.6 % from 51), '64 Nm a 7.000 tr/min'",
            ],
        },
        "peak_power_hp": 68.4,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 64.0,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.438, 1.714, 1.333, 1.111, 0.965, 0.851],
        "front_sprocket": 15,
        "rear_sprocket": 46,
        "chain_pitch": "520",
        # 2026-12 data audit: the 216.0 kg previously stored as dry mass is the
        # published kerb (wet, full tank) figure. Source:
        # Kawasaki 216 kg wet (motorcycle.com 2015 Versys 650 ABS specs: "Wet Weight 476.3 lb / 216 kg").
        "wet_mass_kg": 216.0,
        "wheelbase_mm": 1415.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "160/60ZR17",
        "cd": 0.85,
        "frontal_area_m2": 0.57,
    },
    source_name="spec_sheet",
)

KAWASAKI_VERSYS_650_2021 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Versys 650",
        "model_code": "KLE650F-2021",
        "year_from": 2021,
        "year_to": 2024,
        "category": "adventure",
        "displacement_cc": 649.0,
        "bore_mm": 83.0,
        "stroke_mm": 60.0,
        "compression_ratio": 10.8,
        "cylinders": 2,
        # The Euro 5 update (reports/rated_power_2026_12.md section 12): 67 PS
        # (49 kW) at 8,500 rpm and 61 Nm at 7,000. Gearing, mass and chassis
        # figures are the 2015 bike's.
        "rated_power": {
            "kw": 49.0,
            "reads": [
                "Motorrad & Reisen datenbank Versys 650 2021-2024: '67 PS (49 kW) bei 8.500 U/min', '61 Nm bei 7.000 U/min'",
                "moto.it listino Kawasaki Versys 650 (2021 - 24): '67 CV - 49 kW - 8.500 rpm', '61 Nm - 7.000 rpm'",
            ],
        },
        "peak_power_hp": 65.7,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 61.0,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.438, 1.714, 1.333, 1.111, 0.965, 0.851],
        "front_sprocket": 15,
        "rear_sprocket": 46,
        "chain_pitch": "520",
        # 2026-12 data audit: the 216.0 kg previously stored as dry mass is the
        # published kerb (wet, full tank) figure. Source:
        # Kawasaki 216 kg wet (motorcycle.com 2015 Versys 650 ABS specs: "Wet Weight 476.3 lb / 216 kg").
        "wet_mass_kg": 216.0,
        "wheelbase_mm": 1415.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "160/60ZR17",
        "cd": 0.85,
        "frontal_area_m2": 0.57,
    },
    source_name="spec_sheet",
)

KAWASAKI_VERSYS_1000_2019 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Versys 1000",
        "model_code": "KLZ1000D",
        "year_from": 2019,
        "year_to": 2024,
        "category": "adventure",
        "displacement_cc": 1043.0,
        "bore_mm": 77.0,
        "stroke_mm": 56.0,
        "compression_ratio": 10.3,
        "cylinders": 4,
        "peak_power_hp": 120.0,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 102.0,
        "peak_torque_rpm": 7500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.438, 1.714, 1.333, 1.111, 0.965, 0.851],
        "front_sprocket": 15,
        "rear_sprocket": 42,
        "chain_pitch": "525",
        # 2026-12 kerb-weight fix: the 255 kg previously stored as dry mass is the
        # published kerb figure. Source: Bennetts BikeSocial 2019 Versys 1000 specs
        # "Kerb weight 253kg [257kg]"
        # (https://bennetts.co.uk/bikesocial/reviews/bikes/kawasaki/kawasaki-versys-1000-review-2019-specs).
        # Base model; the bracketed 257 kg is the SE.
        "wet_mass_kg": 253.0,
        "wheelbase_mm": 1520.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.82,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)

KAWASAKI_NINJA_1000_2011 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Ninja 1000 (Z1000SX)",
        "model_code": "ZX1000G",
        "year_from": 2011,
        "year_to": 2019,
        "category": "sport",
        "displacement_cc": 1043.0,
        "bore_mm": 77.0,
        "stroke_mm": 56.0,
        "compression_ratio": 11.8,
        "cylinders": 4,
        "rated_power": {
            "kw": 101.5,
            "reads": [
                "motorcyclespecs Z1000SX 2011-12: '101.5 kW / 138 hp @ 9600 rpm'",
                "1000PS Z1000SX 2011: 'Engine power 138 HP' at '9600 rpm' (PS; 138 PS = 101.5 kW)",
            ],
        },
        "peak_power_hp": 136.1,
        "peak_power_rpm": 10000,
        "peak_torque_nm": 111.0,
        "peak_torque_rpm": 7300,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.600, 1.950, 1.600, 1.389, 1.238, 1.107],
        "front_sprocket": 15,
        "rear_sprocket": 41,
        "chain_pitch": "525",
        # 2026-12 data audit: the 229.0 kg previously stored as dry mass is a
        # kerb (wet, full tank) weight, not a dry one. Published kerb weight:
        # Kawasaki 228 kg wet, 231 kg ABS (moto-data.net ninja-1000-2011).
        "wet_mass_kg": 228.0,
        "wheelbase_mm": 1440.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.68,
        "frontal_area_m2": 0.52,
    },
    source_name="spec_sheet",
)

KAWASAKI_W800_2019 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "W800",
        "model_code": "EJ800A",
        "year_from": 2019,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 773.0,
        "bore_mm": 77.0,
        "stroke_mm": 83.0,
        "compression_ratio": 8.4,
        "cylinders": 2,
        # The 47.6 hp this row carried is 35 kW in PS. Rated speed is 6,000 rpm in
        # motorcyclespecs and Motorrad & Reisen's 2020-on blocks (stored 6,500): left for
        # the rated-rpm pass.
        "rated_power": {
            "kw": 35.0,
            "reads": [
                "motorcyclespecs W800 Street 2019: '35 kW / 47 hp @ 6000 rpm'",
                "Motorrad & Reisen W800 2019: '48 PS ( 35 kW ) bei 6.500 U/min'",
            ],
        },
        "peak_power_hp": 46.9,
        "peak_power_rpm": 6500,
        "peak_torque_nm": 62.0,
        "peak_torque_rpm": 4800,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [2.352, 1.631, 1.227, 0.958, 0.785],
        "front_sprocket": 15,
        "rear_sprocket": 39,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 221 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Kawasaki
        # (kawasaki.com Hawaii, en-us) spec sheet, 2020 W800 "Curb Weight 496.1 lb.*"
        # (https://hawaii.kawasaki.com/en-us/products/ProductSpecSheetPDF/2020-w800).
        # 496.1 lb = 225 kg; Kawasaki's curb weight includes all fluids and a full tank.
        # 2020 sheet; the standard W800 was not sold in the US in 2019.
        "wet_mass_kg": 225.0,
        "wheelbase_mm": 1465.0,
        "front_tire_size": "100/90-19",
        "rear_tire_size": "130/80-18",
        "cd": 0.82,
        "frontal_area_m2": 0.56,
    },
    source_name="spec_sheet",
)

KAWASAKI_Z400_2019 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Z400",
        "model_code": "ER400D",
        "year_from": 2019,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 399.0,
        "bore_mm": 70.0,
        "stroke_mm": 51.8,
        "compression_ratio": 11.5,
        "cylinders": 2,
        "peak_power_hp": 45.0,
        "peak_power_rpm": 10000,
        "peak_torque_nm": 38.0,
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.916, 2.058, 1.631, 1.333, 1.153, 1.037],
        "front_sprocket": 14,
        "rear_sprocket": 42,
        "chain_pitch": "520",
        # 2026-12 data audit: the 167.0 kg previously stored as dry mass is a
        # kerb (wet, full tank) weight, not a dry one. Published kerb weight:
        # Kawasaki US Z400 ABS spec sheet: "Curb Weight 363.8 lb" (165.0 kg, full tank).
        "wet_mass_kg": 165.0,
        "wheelbase_mm": 1370.0,
        "front_tire_size": "110/70R17",
        "rear_tire_size": "150/60R17",
        "cd": 0.78,
        "frontal_area_m2": 0.52,
    },
    source_name="spec_sheet",
)

# ── Suzuki (worldwide) ──────────────────────────────────
SUZUKI_BANDIT_1250_2007 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "GSF1250 Bandit",
        "model_code": "GW72A",
        "year_from": 2007,
        "year_to": 2016,
        "category": "naked",
        "displacement_cc": 1255.0,
        "bore_mm": 79.0,
        "stroke_mm": 64.0,
        "compression_ratio": 10.5,
        "cylinders": 4,
        "rated_power": {
            "kw": 72.0,
            "reads": [
                "suzukicycles.org GSF1250: '98 hp (72 kW) @ 7 500 rpm'",
                "Motorrad & Reisen GSF 1250 Bandit 2007-2016: '98 PS (72 kW) bei 7.500'",
            ],
        },
        # Rating: suzukicycles.org GSF1250 "98 hp (72 kW) @ 7 500 rpm, 108 Nm @
        # 3 700 rpm"; Motorrad & Reisen 2007-2016 "98 PS (72 kW) bei 7.500", "108
        # Nm bei 3.700". 72 kW x 1.341 = 96.6 hp (98 is PS).
        "peak_power_hp": 96.6,
        "peak_power_rpm": 7500,
        "peak_torque_nm": 108.0,
        "peak_torque_rpm": 3700,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.461, 1.777, 1.380, 1.125, 0.961, 0.851],
        "front_sprocket": 15,
        "rear_sprocket": 45,
        "chain_pitch": "530",
        # Measured kerb weight: Sport Rider put its Bandit 1250S '07 test bike
        # (issue 7/07) on a scale with a full tank, 565 lb. Replaces the 229 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 256.3,
        "wheelbase_mm": 1480.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.78,
        "frontal_area_m2": 0.56,
    },
    source_name="spec_sheet",
)

SUZUKI_VSTROM_650_2012 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "V-Strom 650 (DL650)",
        "model_code": "C733",
        "year_from": 2012,
        "year_to": 2016,
        "category": "adventure",
        "displacement_cc": 645.0,
        "bore_mm": 81.0,
        "stroke_mm": 62.6,
        "compression_ratio": 11.2,
        "cylinders": 2,
        # Suzuki's 2012-2016 rating (reports/rated_power_2026_12.md section 12):
        # 49 kW at 8,800 rpm and 60 Nm at 6,400. Suzuki's 2012 European launch
        # material printed 69 PS (50.7 kW); the later years' tables, which
        # cover inSella's and MCN's 2015 test bikes, print 67 PS.
        "rated_power": {
            "kw": 49.0,
            "reads": [
                "Suzuki digital archive V-Strom 650 (dual_109.php), 2013 generation: '49kW (66PS) @ 8,800rpm', '59N-m @ 6,500rpm'",
                "Motorrad & Reisen datenbank V-Strom 650 2013-2016: '67 PS (49 kW) bei 8.800 U/min', '60 Nm bei 6.400 U/min'",
                "1000PS V-Strom 650 2015: '67 HP' (PS) at 8800 rpm (49.3 kW, 0.6 % from 49), '60 Nm' at 6400 rpm",
            ],
        },
        "peak_power_hp": 65.7,
        "peak_power_rpm": 8800,
        "peak_torque_nm": 60.0,
        "peak_torque_rpm": 6400,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.461, 1.777, 1.380, 1.125, 0.961, 0.851],
        "front_sprocket": 15,
        "rear_sprocket": 47,
        "chain_pitch": "525",
        # 2026-12 data audit: the 214.0 kg previously stored as dry mass is a
        # kerb (wet, full tank) weight, not a dry one. Published kerb weight:
        # Suzuki 220 kg kerb with ABS (1000ps.com V-Strom 650 2012: "Kerb Weight (with ABS) 220 kg").
        "wet_mass_kg": 220.0,
        "wheelbase_mm": 1555.0,
        "front_tire_size": "110/80R19",
        "rear_tire_size": "150/70R17",
        "cd": 0.82,
        "frontal_area_m2": 0.56,
    },
    source_name="spec_sheet",
)

SUZUKI_VSTROM_650_2017 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "V-Strom 650 (DL650)",
        "model_code": "C733-2017",
        "year_from": 2017,
        "year_to": 2023,
        "category": "adventure",
        "displacement_cc": 645.0,
        "bore_mm": 81.0,
        "stroke_mm": 62.6,
        "compression_ratio": 11.2,
        "cylinders": 2,
        # The 2017 update (reports/rated_power_2026_12.md section 12): the
        # European rating is 71 PS (52 kW) at 8,800 rpm and 62 Nm at 6,500
        # (Suzuki's archive prints the 51 kW general-market figure; the
        # European one is used, as for the GSX-S1000). Gearing, mass and
        # chassis figures are the 2012 bike's.
        "rated_power": {
            "kw": 52.0,
            "reads": [
                "Motorrad & Reisen datenbank V-Strom 650 2017-2020: '71 PS (52 kW)', '62 Nm bei 6.500 U/min'",
                "Le Repaire des Motards V-Strom 650 2017-2020 (Euro 4): '71 cv a 8.800 tours/minute' (52.2 kW, 0.4 % from 52), '62 Nm a 6.400 tr/min'",
            ],
        },
        "peak_power_hp": 69.7,
        "peak_power_rpm": 8800,
        "peak_torque_nm": 62.0,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.461, 1.777, 1.380, 1.125, 0.961, 0.851],
        "front_sprocket": 15,
        "rear_sprocket": 47,
        "chain_pitch": "525",
        # 2026-12 data audit: the 214.0 kg previously stored as dry mass is a
        # kerb (wet, full tank) weight, not a dry one. Published kerb weight:
        # Suzuki 220 kg kerb with ABS (1000ps.com V-Strom 650 2012: "Kerb Weight (with ABS) 220 kg").
        "wet_mass_kg": 220.0,
        "wheelbase_mm": 1555.0,
        "front_tire_size": "110/80R19",
        "rear_tire_size": "150/70R17",
        "cd": 0.82,
        "frontal_area_m2": 0.56,
    },
    source_name="spec_sheet",
)

SUZUKI_VSTROM_1050_2020 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "V-Strom 1050",
        "model_code": "AE",
        "year_from": 2020,
        "year_to": 2022,
        "category": "adventure",
        "displacement_cc": 1037.0,
        "bore_mm": 100.0,
        "stroke_mm": 66.0,
        "compression_ratio": 11.5,
        "cylinders": 2,
        # Rating: Suzuki Hungary V-Strom 1050 product information "79.0kW /
        # 8,500rpm"; moto-data.net dl-1050-v-strom-2023 "107.4 hp / 79 kW @ 8500
        # rpm". 79 kW x 1.341 = 105.9 hp (107 is PS).
        "peak_power_hp": 105.9,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 100.0,
        "peak_torque_rpm": 6000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Gearbox and final drive as Suzuki printed them for the 2020-2022 bike:
        # see sourced_gearing.py. The row used to carry an unsourced set
        # (2.687 ... 0.823) that matches neither of Suzuki's.
        "gear_ratios": [3.000, 1.933, 1.500, 1.227, 1.086, 1.000],
        "front_sprocket": 17,
        "rear_sprocket": 41,
        "chain_pitch": "525",
        # 2026-12 data audit: the 247.0 kg previously stored as dry mass is the
        # published kerb (wet, full tank) figure. Source:
        # Suzuki "Curb Weight 247 kg" (suzukicycles.org V-Strom 1050XT 2020-2022).
        "wet_mass_kg": 247.0,
        "wheelbase_mm": 1555.0,
        "front_tire_size": "110/80R19",
        "rear_tire_size": "150/70R17",
        "cd": 0.82,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)

# Suzuki V-Strom 1050 (2023-2026): the 2023 update kept the engine and changed
# the gearbox (taller 1st and 6th) and the final drive (17/41 to 17/45), so the
# 2020-2026 entry was split at 2023 (reports/adventure_audit_2026_12.md).
SUZUKI_VSTROM_1050_2023 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "V-Strom 1050",
        "model_code": "AE",
        "year_from": 2023,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 1037.0,
        "bore_mm": 100.0,
        "stroke_mm": 66.0,
        "compression_ratio": 11.5,
        "cylinders": 2,
        # Rating: MCNews.com.au 2023 V-Strom 1050DE review, spec table "Power
        # 106 hp / 79 kW at 8500 rpm" (same for 2023 and the earlier bike);
        # moto-data.net dl-1050-v-strom-2023 "107.4 hp / 79 kW @ 8500 rpm".
        # 79 kW x 1.341 = 105.9 hp (107 is PS).
        "peak_power_hp": 105.9,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 100.0,
        "peak_torque_rpm": 6000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Gearbox and final drive: see sourced_gearing.py (2023 set).
        "gear_ratios": [2.666, 1.933, 1.500, 1.227, 1.086, 0.913],
        "front_sprocket": 17,
        "rear_sprocket": 45,
        "chain_pitch": "525",
        # Kerb weight: Suzuki product information 99999-A0025-221 (Sep 2022,
        # V-STROM 1050 / 1050DE, suzuki.co.nz) "Curb mass 242kg (534lbs)" for the
        # V-Strom 1050; MCNews.com.au "Kerb mass 242 kg with full tank". inSella's
        # 2023 SE quotes 242 kg declared.
        "wet_mass_kg": 242.0,
        "wheelbase_mm": 1555.0,
        "front_tire_size": "110/80R19",
        "rear_tire_size": "150/70R17",
        "cd": 0.82,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)

SUZUKI_BKING_2008 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "B-King",
        "model_code": "GSX1300BK",
        "year_from": 2008,
        "year_to": 2012,
        "category": "naked",
        "displacement_cc": 1340.0,
        "bore_mm": 81.0,
        "stroke_mm": 65.0,
        "compression_ratio": 12.5,
        "cylinders": 4,
        "peak_power_hp": 181.0,
        "peak_power_rpm": 9500,
        "peak_torque_nm": 146.0,
        "peak_torque_rpm": 7200,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.562, 1.947, 1.555, 1.333, 1.190, 1.083],
        "front_sprocket": 18,
        "rear_sprocket": 43,
        "chain_pitch": "530",
        # Measured kerb weight: Sport Rider put its B-King '08 test bike
        # (issue 3/08) on a scale with a full tank, 578 lb. Replaces the 235 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 262.2,
        "wheelbase_mm": 1525.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/50ZR17",
        "cd": 0.72,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)

SUZUKI_GSXR750_K5 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "GSX-R750 K5",
        "model_code": "GR7EA",
        "year_from": 2005,
        "year_to": 2006,
        "category": "sport",
        "displacement_cc": 749.0,
        "bore_mm": 70.0,
        "stroke_mm": 48.7,
        "compression_ratio": 12.5,
        "cylinders": 4,
        "rated_power": {
            "kw": 108.8,
            "reads": [
                "Suzuki digital archive GSX-R750 2004: 'Maximum power 108.8kW(148PS) / 12,800rpm'",
                "motorradonline GSX-R 750 technische Daten 2004: '148.2 PS'",
            ],
        },
        "peak_power_hp": 145.9,
        "peak_power_rpm": 13200,
        "peak_torque_nm": 86.0,
        "peak_torque_rpm": 11200,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.785, 2.052, 1.714, 1.500, 1.347, 1.208],
        "front_sprocket": 17,
        "rear_sprocket": 43,
        "chain_pitch": "525",
        # Measured kerb weight: Sport Rider put its GSX-R750 ('04) test bike
        # (issue 8/04, 10/04) on a scale with a full tank, 434 lb. The 2004
        # model, first year of the K4-K5 generation this entry is (the entry's
        # own benchmark is Cycle World's test of the 2004 bike); the 2006 bike
        # in the table is the next generation. Replaces the 163 kg this entry
        # stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 196.9,
        "wheelbase_mm": 1400.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.58,
        "frontal_area_m2": 0.47,
    },
    source_name="spec_sheet",
)

# ── BMW (worldwide) ─────────────────────────────────────
BMW_K1300S_2008 = spec_from_dict(
    {
        "manufacturer": "BMW",
        "model_name": "K1300S",
        "model_code": "K40",
        "year_from": 2008,
        "year_to": 2016,
        "category": "sport",
        "displacement_cc": 1293.0,
        "bore_mm": 80.0,
        "stroke_mm": 64.3,
        "compression_ratio": 13.0,
        "cylinders": 4,
        "rated_power": {
            "kw": 129.0,
            "reads": [
                "Motorrad & Reisen K 1300 S 2009-2015: '175 PS (129 kW) bei 9.250'",
                "motorcyclespecs K1300S: '129 kW (175 hp) at 9,250 rpm'",
            ],
        },
        # Rating: Motorrad & Reisen 2009-2015 "175 PS (129 kW) bei 9.250", "140 Nm
        # bei 8.250"; motorcyclespecs "129 kW (175 hp) at 9,250 rpm, ... 140
        # Newton-meters ... at 8,250 rpm". 129 kW x 1.341 = 173.0 hp (175 is PS).
        "peak_power_hp": 173.0,
        "peak_power_rpm": 9250,
        "peak_torque_nm": 140.0,
        "peak_torque_rpm": 8250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.294, 1.696, 1.296, 1.043, 0.870, 0.750],
        "front_sprocket": 0,
        "rear_sprocket": 0,
        "chain_pitch": "shaft",
        "final_drive": "shaft",
        # Measured kerb weight: Sport Rider put its K1300S '09 test bike
        # (issue 9/09) on a scale with a full tank, 569 lb. Replaces the 228 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 258.1,
        "wheelbase_mm": 1585.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        "cd": 0.70,
        "frontal_area_m2": 0.54,
    },
    source_name="spec_sheet",
)

BMW_R1200GS_2013 = spec_from_dict(
    {
        "manufacturer": "BMW",
        "model_name": "R1200GS",
        "model_code": "K50",
        "year_from": 2013,
        "year_to": 2018,
        "category": "adventure",
        "displacement_cc": 1170.0,
        "bore_mm": 101.0,
        "stroke_mm": 73.0,
        "compression_ratio": 12.5,
        "cylinders": 2,
        # Rating: moto-data.net r-1200gs-lc-2013 "92 kW / 125 hp @ 7750 rpm";
        # soymotero.net r-1200-gs-2013 "Potencia kW/CV 92/125 a 7.750 rpm". 92 kW x
        # 1.341 = 123.4 hp (125 is PS).
        "peak_power_hp": 123.4,
        "peak_power_rpm": 7750,
        "peak_torque_nm": 125.0,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.437, 1.706, 1.296, 1.058, 0.903, 0.800],
        "front_sprocket": 0,
        "rear_sprocket": 0,
        "chain_pitch": "shaft",
        "final_drive": "shaft",
        # Measured kerb weight: Sport Rider put its R 1200 GS ('14) test bike
        # (issue 10/14) on a scale with a full tank, 582 lb. Replaces the 238
        # kg this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 264.0,
        "wheelbase_mm": 1507.0,
        "front_tire_size": "120/70R19",
        "rear_tire_size": "170/60R17",
        "cd": 0.85,
        "frontal_area_m2": 0.60,
    },
    source_name="spec_sheet",
)

BMW_RNINET_2014 = spec_from_dict(
    {
        "manufacturer": "BMW",
        "model_name": "R nineT",
        "model_code": "K21",
        "year_from": 2014,
        "year_to": 2023,
        "category": "naked",
        "displacement_cc": 1170.0,
        "bore_mm": 101.0,
        "stroke_mm": 73.0,
        "compression_ratio": 12.0,
        "cylinders": 2,
        "rated_power": {
            "kw": 81.0,
            "reads": [
                "Motorrad & Reisen R nineT 2014: '110 PS ( 81 kW ) bei 7.500 U/min'",
                "bikesales.com.au 2014 R nineT: '110hp (81kW) at 7750rpm and 119Nm at 6000rpm'",
            ],
        },
        "peak_power_hp": 108.6,
        "peak_power_rpm": 7750,
        "peak_torque_nm": 119.0,
        "peak_torque_rpm": 6000,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.437, 1.706, 1.296, 1.058, 0.903, 0.800],
        "front_sprocket": 0,
        "rear_sprocket": 0,
        "chain_pitch": "shaft",
        "final_drive": "shaft",
        # 2026-12 kerb-weight fix: the 222 kg previously stored as dry mass is the
        # published kerb figure. Source: 1000PS.com model data, BMW R nineT 2014 "Kerb
        # Weight (with ABS) 222 kg"
        # (https://www.1000ps.com/en-gb/model/7553/bmw-r-ninet/2014). 1000PS lists 221
        # kg for 2021-2023.
        "wet_mass_kg": 222.0,
        "wheelbase_mm": 1476.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.80,
        "frontal_area_m2": 0.56,
    },
    source_name="spec_sheet",
)

BMW_F900R_2020 = spec_from_dict(
    {
        "manufacturer": "BMW",
        "model_name": "F900R",
        "model_code": "K83",
        "year_from": 2020,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 895.0,
        "bore_mm": 86.0,
        "stroke_mm": 77.0,
        "compression_ratio": 13.1,
        "cylinders": 2,
        "rated_power": {
            "kw": 77.0,
            "reads": [
                "BMW UK F 900 R technical data: '77 kW (105 hp) at 8,500 rpm'",
                "Motorrad & Reisen F 900 R 2020: '105 PS ( 77 kW ) bei 8.500 U/min'",
            ],
        },
        "peak_power_hp": 103.3,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 92.0,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.615, 1.812, 1.400, 1.130, 0.960, 0.827],
        "front_sprocket": 16,
        "rear_sprocket": 47,
        "chain_pitch": "525",
        "dry_mass_kg": 211.0,
        "wheelbase_mm": 1515.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.75,
        "frontal_area_m2": 0.55,
    },
    source_name="spec_sheet",
)

BMW_F850GS_2018 = spec_from_dict(
    {
        "manufacturer": "BMW",
        "model_name": "F850GS",
        "model_code": "K81",
        "year_from": 2018,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 853.0,
        "bore_mm": 84.0,
        "stroke_mm": 77.0,
        "compression_ratio": 12.7,
        "cylinders": 2,
        # Rating: BMW Motorrad Malaysia F 850 GS technical data "70 kW (95 hp) at
        # 8,250 rpm" (bmw-motorrad.com.my); motorradundreisen.de "95 PS (70 kW) bei
        # 8.250". 70 kW x 1.341 = 93.9 hp (95 is PS).
        "peak_power_hp": 93.9,
        "peak_power_rpm": 8250,
        "peak_torque_nm": 92.0,
        "peak_torque_rpm": 6250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.615, 1.812, 1.400, 1.130, 0.960, 0.827],
        "front_sprocket": 16,
        "rear_sprocket": 42,
        "chain_pitch": "525",
        # Kerb weight: Motorcycle.com spec database, 2021 BMW F 850 GS prints
        # "Wet Weight (lbs/kg) 504 / 229". Replaces the 229 kg this entry
        # stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 229.0,
        "wheelbase_mm": 1593.0,
        "front_tire_size": "90/90-21",
        "rear_tire_size": "150/70R17",
        "cd": 0.85,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)

BMW_S1000XR_2020 = spec_from_dict(
    {
        "manufacturer": "BMW",
        "model_name": "S1000XR",
        "model_code": "K69",
        "year_from": 2020,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 999.0,
        "bore_mm": 80.0,
        "stroke_mm": 49.7,
        "compression_ratio": 12.5,
        "cylinders": 4,
        # Rating: BMW Motorrad Australia 2020 S 1000 XR launch data, "Output 121/165
        # kW/hp at 11,000 rpm" (mcnews.com.au/?p=287415); moto-data.net s-1000xr-2020
        # "121 kW / 165 hp @ 11000". 121 kW x 1.341 = 162.3 hp (165 is PS).
        "peak_power_hp": 162.3,
        "peak_power_rpm": 11000,
        "peak_torque_nm": 114.0,
        "peak_torque_rpm": 9250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.647, 2.091, 1.727, 1.500, 1.333, 1.200],
        "front_sprocket": 17,
        "rear_sprocket": 45,
        "chain_pitch": "525",
        # Kerb weight: MCNews.com.au, 2020 BMW S 1000 XR launch report,
        # specifications block (BMW Motorrad Australia data) prints "Wet weight
        # (full tank) Standard: 226 Kg". Replaces the 226 kg this entry stored
        # as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 226.0,
        "wheelbase_mm": 1552.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        "cd": 0.78,
        "frontal_area_m2": 0.56,
    },
    source_name="spec_sheet",
)

# ── Ducati (worldwide) ──────────────────────────────────
DUCATI_999_2003 = spec_from_dict(
    {
        "manufacturer": "Ducati",
        "model_name": "999",
        "model_code": "999",
        "year_from": 2003,
        "year_to": 2006,
        "category": "sport",
        "displacement_cc": 998.0,
        "bore_mm": 100.0,
        "stroke_mm": 63.5,
        "compression_ratio": 11.4,
        "cylinders": 2,
        "peak_power_hp": 140.0,
        "peak_power_rpm": 9750,
        "peak_torque_nm": 108.0,
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.466, 1.765, 1.350, 1.091, 0.958, 0.846],
        "front_sprocket": 15,
        "rear_sprocket": 38,
        "chain_pitch": "525",
        # Measured kerb weight: Sport Rider put its 999 '03 test bike
        # (issue 4/03, 10/03) on a scale with a full tank, 468 lb. Replaces the 186 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 212.3,
        "wheelbase_mm": 1420.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.58,
        "frontal_area_m2": 0.48,
    },
    source_name="spec_sheet",
)

DUCATI_848_EVO_2011 = spec_from_dict(
    {
        "manufacturer": "Ducati",
        "model_name": "848 EVO",
        "model_code": "848EVO",
        "year_from": 2011,
        "year_to": 2013,
        "category": "sport",
        "displacement_cc": 849.0,
        "bore_mm": 94.0,
        "stroke_mm": 61.2,
        "compression_ratio": 13.2,
        "cylinders": 2,
        # Rating: Total Motorcycle's 2012 848 EVO specifications print
        # "140hp (103kw) @ 10,500rpm" and "72.3lb-ft (98Nm) @ 9,750rpm";
        # Ducati's claim at launch (bikesales.com.au, 21 July 2010) and
        # Motorrad & Reisen's database (2011-2013) print the same 140 hp at
        # 10,500 and 98 Nm at 9,750. The entry carried 97 Nm at 9,500.
        # 103 kW is 138.1 hp. reports/engine_ratings_2026_12.md.
        "rated_power": {
            "kw": 103.0,
            "reads": [
                "Total Motorcycle 2012 848 EVO: '140hp (103kw) @ 10,500rpm'",
                "Motorrad & Reisen 848 EVO 2011-2013: 140 PS at 10,500 rpm and 98 Nm at 9,750 rpm (140 PS = 103.0 kW)",
            ],
        },
        "peak_power_hp": 138.1,
        "peak_power_rpm": 10500,
        "peak_torque_nm": 98.0,
        "peak_torque_rpm": 9750,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.466, 1.764, 1.350, 1.090, 0.958, 0.840],
        "front_sprocket": 14,
        "rear_sprocket": 39,
        "chain_pitch": "525",
        # Measured kerb weight: Sport Rider put its 848 EVO Corse SE ('12) test
        # bike (issue 7/12) on a scale with a full tank, 437 lb. The 848 EVO
        # Corse SE: the 2011 848 EVO's printed pair (457 lb full, 412 lb empty)
        # is 20 kg of fuel for a 15.5 L tank, a misprint. Replaces the 168 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 198.2,
        "wheelbase_mm": 1430.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.58,
        "frontal_area_m2": 0.47,
    },
    source_name="spec_sheet",
)

DUCATI_HYPERMOTARD_950_2019 = spec_from_dict(
    {
        "manufacturer": "Ducati",
        "model_name": "Hypermotard 950",
        "model_code": "Hyper950",
        "year_from": 2019,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 937.0,
        "bore_mm": 94.0,
        "stroke_mm": 67.5,
        "compression_ratio": 13.3,
        "cylinders": 2,
        "rated_power": {
            "kw": 84.0,
            "reads": [
                "Ducati Hypermotard 950 technical specifications (ducati.com): '84 kW (114 hp) @ 9,000 rpm'",
                "Motorrad & Reisen Hypermotard 950 2019-2025: '114 PS ( 84 kW ) bei 9.000 U/min' (its 2019-2020 blocks print 83,9 kW)",
            ],
        },
        "peak_power_hp": 112.6,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 96.0,
        "peak_torque_rpm": 7250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.466, 1.764, 1.350, 1.090, 0.958, 0.840],
        "front_sprocket": 15,
        "rear_sprocket": 43,
        "chain_pitch": "525",
        # Kerb weight: Total Motorcycle 2019 Ducati Hypermotard 950 guide
        # (reprints Ducati spec sheet) prints "Kerb weight 200 kg (440 lb) 198
        # kg (436 lb)" plus 1.1 kg of fuel to fill the 14.5 L tank. Replaces
        # the 178 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 201.1,
        "wheelbase_mm": 1493.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.80,
        "frontal_area_m2": 0.55,
    },
    source_name="spec_sheet",
)

DUCATI_MULTISTRADA_V4_2021 = spec_from_dict(
    {
        "manufacturer": "Ducati",
        "model_name": "Multistrada V4",
        "model_code": "MTS_V4",
        "year_from": 2021,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 1158.0,
        "bore_mm": 83.0,
        "stroke_mm": 53.5,
        "compression_ratio": 14.0,
        "cylinders": 4,
        # Rating: Ducati Canada launch release, Multistrada V4 "170 hp (125 kW) at
        # 10,500 rpm" (ducati.com/ca/en/news/ducati-presents-the-new-multistrada-v4-
        # ruling-all-roads-has-never-been-so-easy); mcnews.com.au/?p=318591 "170 hp
        # (125 kW) @ 10,500 rpm". 125 kW x 1.341 = 167.6 hp (170 is CV).
        "peak_power_hp": 167.6,
        "peak_power_rpm": 10500,
        "peak_torque_nm": 125.0,
        "peak_torque_rpm": 8750,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.466, 1.764, 1.350, 1.090, 0.958, 0.840],
        "front_sprocket": 16,
        "rear_sprocket": 43,
        "chain_pitch": "525",
        # Kerb weight: Motorcycle.com spec database, 2021 Ducati Multistrada V4
        # (base) prints "Wet Weight (lbs/kg) 529 / 240". Replaces the 218 kg
        # this entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 240.0,
        "wheelbase_mm": 1567.0,
        "front_tire_size": "120/70ZR19",
        "rear_tire_size": "170/60ZR17",
        "cd": 0.82,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)

DUCATI_MONSTER_821_2017 = spec_from_dict(
    {
        "manufacturer": "Ducati",
        "model_name": "Monster 821",
        "model_code": "M821",
        "year_from": 2017,
        "year_to": 2020,
        "category": "naked",
        "displacement_cc": 821.0,
        "bore_mm": 88.0,
        "stroke_mm": 67.5,
        "compression_ratio": 12.8,
        "cylinders": 2,
        # Torque: Total Motorcycle prints 89.4 Nm at 7,750 rpm, Motorrad & Reisen 86 Nm
        # (stored): left for the rated-rpm pass.
        "rated_power": {
            "kw": 82.4,
            "reads": [
                "Total Motorcycle 2017 Monster 821: '82.4 kW (112 hp) @ 9,250 rpm'",
                "Motorrad & Reisen Monster 821 2017: '112 PS ( 82 kW ) bei 9.250 U/min' (within 0.5 %)",
            ],
        },
        "peak_power_hp": 110.5,
        "peak_power_rpm": 9250,
        "peak_torque_nm": 86.0,
        "peak_torque_rpm": 7750,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.466, 1.764, 1.350, 1.090, 0.958, 0.840],
        "front_sprocket": 15,
        "rear_sprocket": 46,
        "chain_pitch": "525",
        # Kerb weight: Motorcycle.com spec database, 2017 Ducati Monster 821
        # prints "Wet Weight (lbs/kg) 453 / 205.5". Replaces the 180 kg this
        # entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 205.5,
        "wheelbase_mm": 1480.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.75,
        "frontal_area_m2": 0.53,
    },
    source_name="spec_sheet",
)

DUCATI_MONSTER_937_2021 = spec_from_dict(
    {
        "manufacturer": "Ducati",
        "model_name": "Monster 937",
        "model_code": "M937",
        "year_from": 2021,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 937.0,
        "bore_mm": 94.0,
        "stroke_mm": 67.5,
        "compression_ratio": 13.3,
        "cylinders": 2,
        "rated_power": {
            "kw": 82.0,
            "reads": [
                "Total Motorcycle 2021 Monster: '111 hp (82 kW) @ 9,250 rpm'",
                "Motorrad & Reisen Monster 2021: '111 PS ( 82 kW ) bei 9.250 U/min'",
            ],
        },
        "peak_power_hp": 110.0,
        "peak_power_rpm": 9250,
        "peak_torque_nm": 93.0,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.466, 1.764, 1.350, 1.090, 0.958, 0.840],
        "front_sprocket": 15,
        "rear_sprocket": 45,
        "chain_pitch": "525",
        # Kerb weight: Motorcycle.com spec database, 2021 Ducati Monster 937
        # (page display name 'Monster 937+') prints "Wet Weight (lbs/kg) 414 /
        # 188". Replaces the 166 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 188.0,
        "wheelbase_mm": 1474.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.75,
        "frontal_area_m2": 0.52,
    },
    source_name="spec_sheet",
)

DUCATI_SCRAMBLER_800_2015 = spec_from_dict(
    {
        "manufacturer": "Ducati",
        "model_name": "Scrambler Icon 800",
        "model_code": "Scr800",
        "year_from": 2015,
        "year_to": 2022,
        "category": "naked",
        "displacement_cc": 803.0,
        "bore_mm": 88.0,
        "stroke_mm": 66.0,
        "compression_ratio": 11.0,
        "cylinders": 2,
        "peak_power_hp": 73.0,
        "peak_power_rpm": 8250,
        "peak_torque_nm": 67.0,
        "peak_torque_rpm": 5750,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.466, 1.764, 1.350, 1.090, 0.958, 0.840],
        "front_sprocket": 15,
        "rear_sprocket": 46,
        "chain_pitch": "525",
        # Kerb weight: Motorcycle.com spec database, 2016 Ducati Scrambler Icon
        # (introduced 2015) prints "Wet Weight (lbs/kg) 410 / 186". Replaces
        # the 186 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 186.0,
        "wheelbase_mm": 1445.0,
        "front_tire_size": "110/80R18",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.80,
        "frontal_area_m2": 0.54,
    },
    source_name="spec_sheet",
)

# ── Aprilia (worldwide) ─────────────────────────────────
APRILIA_RSV_MILLE_2001 = spec_from_dict(
    {
        "manufacturer": "Aprilia",
        "model_name": "RSV Mille",
        "model_code": "ME",
        "year_from": 2001,
        "year_to": 2004,
        "category": "sport",
        "displacement_cc": 998.0,
        "bore_mm": 97.0,
        "stroke_mm": 67.5,
        "compression_ratio": 11.8,
        "cylinders": 2,
        # The 138 hp this row carried is the 2004 RSV 1000 R's figure. Torque is
        # 97 Nm at 7,300 rpm (Motorrad & Reisen) or 103 Nm at 7,250 (motorcyclespecs)
        # against the stored 107 at 7,500: left for the rated-rpm pass.
        "rated_power": {
            "kw": 93.4,
            "reads": [
                "Motorrad & Reisen RSV Mille 2001: '128 PS ( 93,4 kW ) bei 9.250 U/min'",
                "motorcyclespecs RSV 1000 Mille 2001: '93.3 kW / 128 hp @ 9500 rpm' (within 0.1 %)",
            ],
        },
        "peak_power_hp": 125.2,
        "peak_power_rpm": 9500,
        "peak_torque_nm": 107.0,
        "peak_torque_rpm": 7500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.500, 1.812, 1.444, 1.217, 1.066, 0.958],
        "front_sprocket": 16,
        "rear_sprocket": 40,
        "chain_pitch": "525",
        # Measured kerb weight: Sport Rider put its RSV Mille '02 test bike
        # (issue 10/02) on a scale with a full tank, 482 lb. Replaces the 189 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 218.6,
        "wheelbase_mm": 1415.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.60,
        "frontal_area_m2": 0.48,
    },
    source_name="spec_sheet",
)

APRILIA_TUONO_1000_V2_2006 = spec_from_dict(
    {
        "manufacturer": "Aprilia",
        "model_name": "Tuono 1000 R",
        "model_code": "RP",
        "year_from": 2006,
        "year_to": 2010,
        "category": "naked",
        "displacement_cc": 998.0,
        "bore_mm": 100.0,
        "stroke_mm": 63.5,
        "compression_ratio": 11.8,
        "cylinders": 2,
        "peak_power_hp": 139.0,
        "peak_power_rpm": 9500,
        "peak_torque_nm": 107.0,
        "peak_torque_rpm": 7250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.500, 1.812, 1.444, 1.217, 1.066, 0.958],
        "front_sprocket": 16,
        "rear_sprocket": 42,
        "chain_pitch": "525",
        # Measured kerb weight: Sport Rider put its Tuono R '07 test bike
        # (issue 09/07) on a scale with a full tank, 472 lb. Replaces the 186 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 214.1,
        "wheelbase_mm": 1415.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.75,
        "frontal_area_m2": 0.54,
    },
    source_name="spec_sheet",
)

# ── Triumph (worldwide) ─────────────────────────────────
TRIUMPH_SPRINT_ST_955_2003 = spec_from_dict(
    {
        "manufacturer": "Triumph",
        "model_name": "Sprint ST 955i",
        "model_code": "T595",
        "year_from": 2003,
        "year_to": 2004,
        "category": "sport",
        "displacement_cc": 955.0,
        "bore_mm": 79.0,
        "stroke_mm": 65.0,
        "compression_ratio": 11.2,
        "cylinders": 3,
        "rated_power": {
            "kw": 87.5,
            "reads": [
                "motorcyclespecs Sprint ST 2003: '87.5 kW / 120 hp @ 9100 rpm'",
                "Motorrad & Reisen Sprint ST 2003: '120 PS ( 87,6 kW ) bei 9.100 U/min'",
            ],
        },
        "peak_power_hp": 117.3,
        "peak_power_rpm": 9250,
        "peak_torque_nm": 98.0,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.571, 1.813, 1.450, 1.217, 1.066, 0.965],
        "front_sprocket": 18,
        "rear_sprocket": 43,
        "chain_pitch": "530",
        "dry_mass_kg": 210.0,
        "wheelbase_mm": 1457.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.68,
        "frontal_area_m2": 0.54,
    },
    source_name="spec_sheet",
)

TRIUMPH_BONNEVILLE_T120_2016 = spec_from_dict(
    {
        "manufacturer": "Triumph",
        "model_name": "Bonneville T120",
        "model_code": "T120",
        "year_from": 2016,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 1200.0,
        "bore_mm": 97.6,
        "stroke_mm": 80.0,
        "compression_ratio": 10.0,
        "cylinders": 2,
        # Triumph's page is the current (Euro 5) bike; the rating has been 80 PS since
        # 2016 (Motorrad & Reisen), while the torque peak moved from 3,100 to 3,500 rpm.
        "rated_power": {
            "kw": 58.8,
            "reads": [
                "Triumph UK Bonneville T120 specification: 'Max Power EC 80 PS / 78.9 bhp (58.8 kW) @ 6550 rpm'",
                "Motorrad & Reisen Bonneville T120 2016: '80 PS ( 59 kW ) bei 6.550 U/min' (within 0.3 %)",
            ],
        },
        "peak_power_hp": 78.9,
        "peak_power_rpm": 6550,
        "peak_torque_nm": 105.0,
        "peak_torque_rpm": 3100,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",
        "gears": 6,
        "gear_ratios": [2.687, 1.842, 1.400, 1.125, 0.961, 0.851],
        "front_sprocket": 18,
        "rear_sprocket": 43,
        "chain_pitch": "525",
        # 2026-12 kerb-weight fix: the stored figure is Triumph's published dry weight
        # for the start of this band. Source: Total Motorcycle (reprint of Triumph OEM
        # 2016 T120 spec tables) "Dry Weight 494 lbs (224 Kg)"
        # (https://www.totalmotorcycle.com/motorcycles/2016/2016-Triumph-Bonneville-T120/).
        # Triumph quotes 236 kg wet for the current model.
        "dry_mass_kg": 224.0,
        "raw_data": {"dry_mass_label": "Dry Weight"},
        "wheelbase_mm": 1450.0,
        "front_tire_size": "100/90-18",
        "rear_tire_size": "150/70-17",
        "cd": 0.82,
        "frontal_area_m2": 0.56,
    },
    source_name="spec_sheet",
)

TRIUMPH_THRUXTON_1200_2016 = spec_from_dict(
    {
        "manufacturer": "Triumph",
        "model_name": "Thruxton 1200 R",
        "model_code": "T12R",
        "year_from": 2016,
        "year_to": 2022,
        "category": "sport",
        "displacement_cc": 1200.0,
        "bore_mm": 97.6,
        "stroke_mm": 80.0,
        "compression_ratio": 11.0,
        "cylinders": 2,
        # Motorrad & Reisen prints 70,8 kW at 6,250 rpm for 2016-2018.
        "rated_power": {
            "kw": 71.5,
            "reads": [
                "Triumph 2019 Speed Twin media kit (the Thruxton R's engine tune): '97 PS / 96 BHP (71.5 kW) @ 6,750 rpm'",
                "Total Motorcycle 2016 Thruxton 1200 R, Triumph European table: 'Max power 97 PS/ 96 Bhp (72 kW) @ 6750 rpm' (within 0.7 %, rounded)",
            ],
        },
        "peak_power_hp": 95.9,
        "peak_power_rpm": 6750,
        "peak_torque_nm": 112.0,
        "peak_torque_rpm": 4950,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",
        "gears": 6,
        "gear_ratios": [2.687, 1.842, 1.400, 1.125, 0.961, 0.851],
        "front_sprocket": 18,
        "rear_sprocket": 42,
        "chain_pitch": "525",
        # 2026-12 kerb-weight fix: the stored figure is Triumph's published dry weight
        # for the start of this band. Source: Total Motorcycle (reprint of Triumph OEM
        # 2016 Thruxton 1200R spec tables) "Dry Weight 448 lbs (203 Kg)"
        # (https://www.totalmotorcycle.com/motorcycles/2016/2016-Triumph-Thruxton1200R).
        "dry_mass_kg": 203.0,
        "raw_data": {"dry_mass_label": "Dry Weight"},
        "wheelbase_mm": 1415.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "160/60ZR17",
        "cd": 0.75,
        "frontal_area_m2": 0.54,
    },
    source_name="spec_sheet",
)

TRIUMPH_SPEED_TWIN_1200_2019 = spec_from_dict(
    {
        "manufacturer": "Triumph",
        "model_name": "Speed Twin 1200",
        "model_code": "T1200",
        "year_from": 2019,
        "year_to": 2020,
        "category": "naked",
        "displacement_cc": 1200.0,
        "bore_mm": 97.6,
        "stroke_mm": 80.0,
        "compression_ratio": 12.1,
        "cylinders": 2,
        # Split by Triumph's ratings (reports/rated_power_2026_12.md section 11):
        # the 2019-2020 bike is 97 PS at 6,750 rpm and 112 Nm at 4,950; the row
        # had run 2019-2026 with the 2021 bike's 100 PS and the 2019 rpm.
        "rated_power": {
            "kw": 71.5,
            "reads": [
                "Triumph 2019 Speed Twin media kit: '97 PS / 96 bhp (71.5 kW) @ 6,750 rpm', '112 Nm @ 4,950 rpm'",
                "Le Repaire des Motards Speed Twin 2019-2020: '97 ch à 6.750 tours/minute' (71.3 kW, within 0.3 %)",
            ],
        },
        "peak_power_hp": 95.9,
        "peak_power_rpm": 6750,
        "peak_torque_nm": 112.0,
        "peak_torque_rpm": 4950,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",
        "gears": 6,
        "gear_ratios": [2.687, 1.842, 1.400, 1.125, 0.961, 0.851],
        "front_sprocket": 18,
        "rear_sprocket": 43,
        "chain_pitch": "525",
        # 2026-12 kerb-weight fix: Triumph's published dry weight for the start of this
        # band. Source: Total Motorcycle (reprint of Triumph OEM 2019 Speed Twin spec
        # tables) "Dry Weight 432 lbs (196kg)"
        # (https://www.totalmotorcycle.com/motorcycles/2019/2019-triumph-speed-twin/).
        # Replaces 216 kg, which is the 2021 model's wet weight.
        "dry_mass_kg": 196.0,
        "raw_data": {"dry_mass_label": "Dry Weight"},
        "wheelbase_mm": 1413.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "160/60ZR17",
        "cd": 0.76,
        "frontal_area_m2": 0.55,
    },
    source_name="spec_sheet",
)

TRIUMPH_SPEED_TWIN_1200_2021 = spec_from_dict(
    {
        "manufacturer": "Triumph",
        "model_name": "Speed Twin 1200",
        "model_code": "T1200-2021",
        "year_from": 2021,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 1200.0,
        "bore_mm": 97.6,
        "stroke_mm": 80.0,
        "compression_ratio": 12.1,
        "cylinders": 2,
        # The Euro 5 update (reports/rated_power_2026_12.md section 11): 100 PS at
        # 7,250 rpm and 112 Nm at 4,250. Gearing and chassis figures are the
        # 2019 bike's; no document for a change was found.
        "rated_power": {
            "kw": 73.6,
            "reads": [
                "Triumph 2021 Speed Twin 1200 media kit: '100 PS / 98.6 bhp (73.6 kW) @ 7250 rpm', '112 Nm @ 4250 rpm', wet weight '216 kg'",
                "Le Repaire des Motards Speed Twin 2021-2024: '100 ch (73,6 kW) à 7.250 tours/minute', '216 kg, tous pleins faits'",
            ],
        },
        "peak_power_hp": 98.7,
        "peak_power_rpm": 7250,
        "peak_torque_nm": 112.0,
        "peak_torque_rpm": 4250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",
        "gears": 6,
        "gear_ratios": [2.687, 1.842, 1.400, 1.125, 0.961, 0.851],
        "front_sprocket": 18,
        "rear_sprocket": 43,
        "chain_pitch": "525",
        # Triumph's published wet weight, 216 kg, for this generation: Triumph's 2021 media kit and Le Repaire des Motards ('216 kg, tous pleins faits').
        "wet_mass_kg": 216.0,
        "wheelbase_mm": 1413.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "160/60ZR17",
        "cd": 0.76,
        "frontal_area_m2": 0.55,
    },
    source_name="spec_sheet",
)

TRIUMPH_SPEED_TWIN_1200_2025 = spec_from_dict(
    {
        "manufacturer": "Triumph",
        "model_name": "Speed Twin 1200",
        "model_code": "T1200-2025",
        "year_from": 2025,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 1200.0,
        "bore_mm": 97.6,
        "stroke_mm": 80.0,
        "compression_ratio": 12.1,
        "cylinders": 2,
        # The 2025 update (reports/rated_power_2026_12.md section 11): 105 PS at
        # 7,750 rpm and 112 Nm at 4,250, the RS's engine. Gearing and chassis
        # figures are the 2019 bike's; no document for a change was found.
        "rated_power": {
            "kw": 77.2,
            "reads": [
                "Triumph UK Speed Twin 1200 specification: 'Max Power EC 105 PS / 103.5 bhp (77.2 kW) @ 7,750 rpm', 'Max Torque EC 112 Nm @ 4,250 rpm', 'Wet Weight 216 kg'",
                "Le Repaire des Motards Speed Twin 2025: '105 ch (77,2 kW) à 7.750 tours/minute'",
            ],
        },
        "peak_power_hp": 103.5,
        "peak_power_rpm": 7750,
        "peak_torque_nm": 112.0,
        "peak_torque_rpm": 4250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",
        "gears": 6,
        "gear_ratios": [2.687, 1.842, 1.400, 1.125, 0.961, 0.851],
        "front_sprocket": 18,
        "rear_sprocket": 43,
        "chain_pitch": "525",
        # Triumph's published wet weight, 216 kg, for this generation: Triumph UK specification page ('Wet Weight 216 kg') and motorcyclespecs 2025 ('216kg').
        "wet_mass_kg": 216.0,
        "wheelbase_mm": 1413.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "160/60ZR17",
        "cd": 0.76,
        "frontal_area_m2": 0.55,
    },
    source_name="spec_sheet",
)

TRIUMPH_TIGER_1200_2022 = spec_from_dict(
    {
        "manufacturer": "Triumph",
        "model_name": "Tiger 1200 GT Pro",
        "model_code": "T1200GT",
        "year_from": 2022,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 1160.0,
        "bore_mm": 90.0,
        "stroke_mm": 60.8,
        "compression_ratio": 13.2,
        "cylinders": 3,
        "peak_power_hp": 148.0,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 130.0,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.526, 1.818, 1.400, 1.130, 0.956, 0.827],
        "front_sprocket": 0,
        "rear_sprocket": 0,
        "chain_pitch": "shaft",
        "final_drive": "shaft",
        # 2026-12 kerb-weight fix: the 245 kg previously stored as dry mass is the
        # published kerb figure. Source: Total Motorcycle (reprint of Triumph OEM 2022
        # spec tables) "Wet weight* ... 245 kg"
        # (https://www.totalmotorcycle.com/motorcycles/2022/2022-triumph-triger-1200gt-pro).
        # European table, GT Pro column; the footnote defines the figure as 90% fuel,
        # mass in running order.
        "wet_mass_kg": 245.0,
        "wheelbase_mm": 1560.0,
        "front_tire_size": "120/70R19",
        "rear_tire_size": "150/70R18",
        "cd": 0.84,
        "frontal_area_m2": 0.60,
    },
    source_name="spec_sheet",
)

# ── MV Agusta (worldwide) ───────────────────────────────
MV_AGUSTA_F4_1000_2010 = spec_from_dict(
    {
        "manufacturer": "MV Agusta",
        "model_name": "F4 1000 R",
        "model_code": "F4R",
        "year_from": 2010,
        "year_to": 2018,
        "category": "sport",
        "displacement_cc": 998.0,
        "bore_mm": 76.0,
        "stroke_mm": 55.0,
        "compression_ratio": 13.4,
        "cylinders": 4,
        # The figures are the 2010 F4's (Sport Rider tested an 'F4 (10)'). All three
        # reads print 114 Nm at 9,500 rpm; the stored 9,200 is left for the rated-rpm pass.
        "rated_power": {
            "kw": 137.0,
            "reads": [
                "MV Agusta F4 technical sheet Rev. 1, 27/10/09 (autoevolution press attachment): 'Full power version: 137 kW (186 HP) at 12900'",
                "moto-data.net F4 2010: '137 kW / 186 hp @ 12900 rpm'",
                "motorcyclespecs F4 2010: '137 kW / 186 hp @ 12900 rpm'",
            ],
        },
        "peak_power_hp": 183.7,
        "peak_power_rpm": 12900,
        "peak_torque_nm": 114.0,
        "peak_torque_rpm": 9200,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.470, 1.850, 1.500, 1.282, 1.133, 1.033],
        "front_sprocket": 16,
        "rear_sprocket": 41,
        "chain_pitch": "525",
        "dry_mass_kg": 192.0,
        "wheelbase_mm": 1430.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        "cd": 0.58,
        "frontal_area_m2": 0.47,
    },
    source_name="spec_sheet",
)

MV_AGUSTA_BRUTALE_800_2016 = spec_from_dict(
    {
        "manufacturer": "MV Agusta",
        "model_name": "Brutale 800 Dragster",
        "model_code": "B800",
        "year_from": 2016,
        "year_to": 2023,
        "category": "naked",
        "displacement_cc": 798.0,
        "bore_mm": 79.0,
        "stroke_mm": 54.3,
        "compression_ratio": 13.3,
        "cylinders": 3,
        # The row's power, torque and both rpms are the Dragster 800 RR's (140 CV at
        # 13,100 rpm, 86-87 Nm at 10,100 rpm), so it carries the RR's 103 kW.
        "rated_power": {
            "kw": 103.0,
            "reads": [
                "Visordown, Dragster RR spec sheet (2014 reveal): '103 kW (140 hp) at 13.100 r.p.m.'",
                "MV Agusta Dragster 800 RR MY2017 sheet (02/11/16): 'Max. power- r.p.m. (at the crankshaft) 103 kW (140 hp) at 13.100 r.p.m.'",
            ],
        },
        "peak_power_hp": 138.1,
        "peak_power_rpm": 13100,
        "peak_torque_nm": 87.0,
        "peak_torque_rpm": 10100,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.470, 1.850, 1.500, 1.282, 1.133, 1.033],
        "front_sprocket": 16,
        "rear_sprocket": 41,
        "chain_pitch": "520",
        "dry_mass_kg": 167.0,
        "wheelbase_mm": 1380.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/50ZR17",
        "cd": 0.72,
        "frontal_area_m2": 0.52,
    },
    source_name="spec_sheet",
)

# ── Harley-Davidson (worldwide) ─────────────────────────
HARLEY_VROD_2002 = spec_from_dict(
    {
        "manufacturer": "Harley-Davidson",
        "model_name": "VRSCA V-Rod",
        "model_code": "VRSCA",
        "year_from": 2002,
        "year_to": 2006,
        "category": "cruiser",
        "displacement_cc": 1130.0,
        "bore_mm": 100.0,
        "stroke_mm": 72.0,
        "compression_ratio": 11.3,
        "cylinders": 2,
        "peak_power_hp": 115.0,
        "peak_power_rpm": 8250,
        "peak_torque_nm": 100.0,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 5,
        "gear_ratios": [3.250, 2.083, 1.556, 1.250, 1.040],
        "front_sprocket": 0,
        "rear_sprocket": 0,
        "chain_pitch": "belt",
        "final_drive": "belt",
        # 2026-10 epoch: 272 -> 270.4 kg (595.7 lb dry, totalmotorcycle.com
        # 2003 VRSCA spec sheet; 115 hp @ 8,250 / 74 lb-ft = 100 Nm @ 7,000
        # rpm in the same sheet — matches the values below).
        # Kerb weight: Total Motorcycle 2002 VRSCA V-Rod guide (reproduces H-D
        # spec table) prints "Vehicle Weight In Running Order (int'l measure)
        # 615.5 lbs.(279.4 kg)". Replaces the 270.4 kg this entry stored as dry
        # mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 279.4,
        "wheelbase_mm": 1715.0,
        "front_tire_size": "120/70R19",
        "rear_tire_size": "180/55R18",
        "cd": 0.85,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)

HARLEY_PAN_AMERICA_2021 = spec_from_dict(
    {
        "manufacturer": "Harley-Davidson",
        "model_name": "Pan America 1250",
        "model_code": "RA1250",
        "year_from": 2021,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 1252.0,
        "bore_mm": 105.0,
        "stroke_mm": 72.3,
        "compression_ratio": 13.0,
        "cylinders": 2,
        "peak_power_hp": 150.0,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 128.0,
        "peak_torque_rpm": 6750,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # 2026-10 epoch: gearing re-derived from the Harley-Davidson 2022
        # RA1250 official spec sheet (h-dmediakit.com): primary "Gear, 49/89",
        # final drive "Chain, 19/48", overall ratios 13.11 / 9.687 / 7.509 /
        # 6.057 / 5.08 / 4.436. Internal ratio = overall / (89/49 × 48/19).
        # Was [2.647, 1.862, 1.400, 1.130, 0.956, 0.827] with 19/43 and no
        # primary (the lookup supplied one). The final drive is CHAIN (not
        # belt like the rest of the H-D line).
        "gear_ratios": [2.857, 2.111, 1.636, 1.32, 1.107, 0.967],
        "primary_ratio": 1.8163,
        "front_sprocket": 19,
        "rear_sprocket": 48,
        "chain_pitch": "525",
        "dry_mass_kg": 258.0,
        "wheelbase_mm": 1580.0,
        "front_tire_size": "120/70R19",
        "rear_tire_size": "170/60R17",
        "cd": 0.85,
        "frontal_area_m2": 0.60,
    },
    source_name="spec_sheet",
)

# ── Indian Motorcycle (worldwide) ───────────────────────
INDIAN_CHIEF_2022 = spec_from_dict(
    {
        "manufacturer": "Indian",
        "model_name": "Chief Dark Horse",
        "model_code": "Chief",
        "year_from": 2022,
        "year_to": 2026,
        "category": "cruiser",
        "displacement_cc": 1890.0,
        "bore_mm": 103.2,
        "stroke_mm": 113.0,
        "compression_ratio": 9.5,
        "cylinders": 2,
        "peak_power_hp": 94.0,
        "peak_power_rpm": 4900,
        "peak_torque_nm": 162.0,
        "peak_torque_rpm": 3200,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "ohv",
        "gears": 6,
        "gear_ratios": [3.100, 1.978, 1.550, 1.290, 1.115, 0.980],
        "front_sprocket": 0,
        "rear_sprocket": 0,
        "chain_pitch": "belt",
        "final_drive": "belt",
        # Kerb weight: Motorcycle.com spec database, 2022 Indian Chief Dark
        # Horse prints "Wet Weight (lbs/kg) 670 / 304". Replaces the 304 kg
        # this entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 304.0,
        "wheelbase_mm": 1626.0,
        "front_tire_size": "130/90B16",
        "rear_tire_size": "150/80B16",
        "cd": 0.88,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)

# ── KTM (worldwide) ─────────────────────────────────────
KTM_690_DUKE_2012 = spec_from_dict(
    {
        "manufacturer": "KTM",
        "model_name": "690 Duke R",
        "model_code": "690Duke",
        "year_from": 2012,
        "year_to": 2017,
        "category": "naked",
        "displacement_cc": 690.0,
        "bore_mm": 102.0,
        "stroke_mm": 84.5,
        "compression_ratio": 13.1,
        "cylinders": 1,
        # 2026-10 epoch round 2: KTM data for the 690 cc (102 x 84.5) Duke R
        # (motorcyclespecs 2012 + 2013 690 Duke R —
        # https://www.motorcyclespecs.co.za/model/ktm/ktm_690%20r%20duke%2012.htm,
        # https://www.motorcyclespecs.co.za/model/ktm/ktm_690_duke%20r%2013.htm):
        # 52.2 kW (70 hp) @ 7,500, 69.8 Nm @ 6,550 (was 75 hp @ 8,000 / 72 Nm
        # — the 2016+ 693 cc engine's figures); primary 36:79; gears 14:35,
        # 16:28, 21:28, 21:23, 23:22, 23:20; final 16:40; "weight without
        # fuel approx. 149.5 kg". The old cassette [2.833, 1.937, 1.500,
        # 1.227, 1.043, 0.912] had no source and no primary was set (the
        # importer used the Tier-2 1.85).
        "peak_power_hp": 70.0,
        "peak_power_rpm": 7500,
        "peak_torque_nm": 69.8,
        "peak_torque_rpm": 6550,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",
        "gears": 6,
        "gear_ratios": [2.500, 1.750, 1.333, 1.095, 0.957, 0.870],
        "primary_ratio": 2.194,
        "front_sprocket": 16,
        "rear_sprocket": 40,
        "chain_pitch": "520",
        "dry_mass_kg": 149.5,
        "wheelbase_mm": 1466.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "160/60ZR17",
        "cd": 0.76,
        "frontal_area_m2": 0.52,
    },
    source_name="spec_sheet",
)

KTM_790_DUKE_2018 = spec_from_dict(
    {
        "manufacturer": "KTM",
        "model_name": "790 Duke",
        "model_code": "790Duke",
        "year_from": 2018,
        "year_to": 2022,
        "category": "naked",
        "displacement_cc": 799.0,
        "bore_mm": 88.0,
        "stroke_mm": 65.7,
        "compression_ratio": 12.7,
        "cylinders": 2,
        # motorcyclespecs' table for the same bike prints 78 kW.
        "rated_power": {
            "kw": 77.0,
            "reads": [
                "Motorrad & Reisen 790 Duke 2018-2021: '105 PS ( 77 kW ) bei 9.000 U/min'",
                "motorcyclespecs 790 Duke 2018, key features: '77 kW (102 bhp) @ 9,000 rpm'",
            ],
        },
        "peak_power_hp": 103.3,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 87.0,
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.833, 1.937, 1.500, 1.227, 1.043, 0.912],
        "front_sprocket": 16,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # Kerb weight: Rider Magazine, 2019 KTM 790 Duke first ride review spec
        # box prints "Wet Weight: 411 lbs.". Replaces the 169 kg this entry
        # stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 186.4,
        "wheelbase_mm": 1475.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.74,
        "frontal_area_m2": 0.54,
    },
    source_name="spec_sheet",
)

KTM_1290_SUPER_ADV_R_2021 = spec_from_dict(
    {
        "manufacturer": "KTM",
        "model_name": "1290 Super Adventure R",
        "model_code": "1290SAR",
        "year_from": 2021,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 1301.0,
        "bore_mm": 108.0,
        "stroke_mm": 71.0,
        "compression_ratio": 13.1,
        "cylinders": 2,
        "peak_power_hp": 160.0,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 138.0,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.833, 1.937, 1.500, 1.227, 1.043, 0.912],
        "front_sprocket": 17,
        "rear_sprocket": 42,
        "chain_pitch": "525",
        # Kerb weight: KTM UK, 2023 KTM 1290 Super Adventure R technical
        # specifications prints "Weight (without fuel) 228 kg" plus 17 kg of
        # fuel to fill the 23 L tank. Replaces the 221 kg this entry stored as
        # dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 245.0,
        "wheelbase_mm": 1580.0,
        "front_tire_size": "90/90-21",
        "rear_tire_size": "150/70R18",
        "cd": 0.86,
        "frontal_area_m2": 0.60,
    },
    source_name="spec_sheet",
)

# ── Moto Guzzi (worldwide) ──────────────────────────────
MOTO_GUZZI_V85_TT_2019 = spec_from_dict(
    {
        "manufacturer": "Moto Guzzi",
        "model_name": "V85 TT",
        "model_code": "V85TT",
        "year_from": 2019,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 853.0,
        "bore_mm": 84.0,
        "stroke_mm": 77.0,
        "compression_ratio": 10.5,
        "cylinders": 2,
        # Rating: Moto Guzzi launch data "80 HP (59 kW) at 7,750 rpm" (visordown.com
        # moto-guzzi-v85-tt-specs-tech-and-video); motorcyclespecs.co.za
        # Moto_Guzzi_V85TT_19 "80 hp / 59 kW @ 7750 rpm". 59 kW x 1.341 = 79.1 hp
        # (80 is CV).
        "peak_power_hp": 79.1,
        "peak_power_rpm": 7750,
        "peak_torque_nm": 80.0,
        "peak_torque_rpm": 5000,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "ohv",
        "gears": 6,
        "gear_ratios": [2.437, 1.706, 1.296, 1.058, 0.903, 0.800],
        "front_sprocket": 0,
        "rear_sprocket": 0,
        "chain_pitch": "shaft",
        "final_drive": "shaft",
        # 2026-12 kerb-weight fix: the 229 kg previously stored as dry mass is the
        # published kerb figure. Source: 1000PS.com model data, Moto Guzzi V85 TT 2019
        # "Kerb Weight (with ABS) 229 kg"
        # (https://www.1000ps.com/en-gb/model/9251/moto-guzzi-v85-tt/2019). 1000PS lists
        # 230 kg from 2022.
        "wet_mass_kg": 229.0,
        "wheelbase_mm": 1530.0,
        "front_tire_size": "110/80R19",
        "rear_tire_size": "150/70R17",
        "cd": 0.85,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)

# ── Husqvarna (worldwide) ───────────────────────────────
HUSQVARNA_NORDEN_901_2022 = spec_from_dict(
    {
        "manufacturer": "Husqvarna",
        "model_name": "Norden 901",
        "model_code": "Norden901",
        "year_from": 2022,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 889.0,
        "bore_mm": 90.7,
        "stroke_mm": 68.8,
        "compression_ratio": 13.5,
        "cylinders": 2,
        "peak_power_hp": 105.0,
        "peak_power_rpm": 8000,
        "peak_torque_nm": 100.0,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.833, 1.937, 1.500, 1.227, 1.043, 0.912],
        "front_sprocket": 16,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # Kerb weight: Rider Magazine, 2022 Husqvarna Norden 901 first ride
        # review prints "Wet Weight: 481 lbs. (claimed)". Replaces the 204 kg
        # this entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 218.2,
        "wheelbase_mm": 1510.0,
        "front_tire_size": "110/80R19",
        "rear_tire_size": "150/70R17",
        "cd": 0.84,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)

HUSQVARNA_VITPILEN_701_2018 = spec_from_dict(
    {
        "manufacturer": "Husqvarna",
        "model_name": "Vitpilen 701",
        "model_code": "Vit701",
        "year_from": 2018,
        "year_to": 2022,
        "category": "naked",
        "displacement_cc": 693.0,
        "bore_mm": 105.0,
        "stroke_mm": 80.0,
        "compression_ratio": 12.8,
        "cylinders": 1,
        # Rating: "75 PS ( 55 kW ) bei 8.500 U/min", "72 Nm bei 6.750 U/min"
        # (Motorrad & Reisen, Baujahr 2018-2022). 55 kW = 73.8 hp; the entry
        # carried the PS figure (reports/engine_ratings_2026_12.md).
        "peak_power_hp": 73.8,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 72.0,
        "peak_torque_rpm": 6750,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",
        "gears": 6,
        # 2026-10 epoch round 2: cassette UNVERIFIED (open). Primary 36:79 =
        # 2.194 (2018 Vitpilen 701 spec, Bikesales AU listings —
        # https://www.bikesales.com.au/bikes/details/2018-husqvarna-vitpilen-701/SSE-AD-19489692);
        # none was set, so the importer used the Tier-2 1.85.
        "gear_ratios": [2.833, 1.937, 1.500, 1.227, 1.043, 0.912],
        "primary_ratio": 2.194,
        "front_sprocket": 16,
        "rear_sprocket": 40,
        "chain_pitch": "520",
        # Kerb weight: Motorcycle.com, 2018 Husqvarna Vitpilen 701 first ride
        # review spec box prints "Wet Weight 362 lb (as measured)". Replaces
        # the 157 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 164.2,
        "wheelbase_mm": 1440.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "160/60ZR17",
        "cd": 0.72,
        "frontal_area_m2": 0.52,
    },
    source_name="spec_sheet",
)

# ── Buell (worldwide) ───────────────────────────────────
BUELL_1125R_2008 = spec_from_dict(
    {
        "manufacturer": "Buell",
        "model_name": "1125R",
        "model_code": "1125R",
        "year_from": 2008,
        "year_to": 2010,
        "category": "sport",
        "displacement_cc": 1125.0,
        "bore_mm": 103.0,
        "stroke_mm": 67.5,
        "compression_ratio": 12.3,
        "cylinders": 2,
        "rated_power": {
            "kw": 109.0,
            "reads": [
                "Motorrad & Reisen 1125R 2008: '148 PS ( 109 kW ) bei 9.800 U/min'",
                "Total Motorcycle 2008 1125R (North America, SAE J607): '146 hp @ 9800 rpm' (108.9 kW, within 0.1 %)",
            ],
        },
        "peak_power_hp": 146.2,
        "peak_power_rpm": 9800,
        "peak_torque_nm": 111.0,
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.615, 1.900, 1.500, 1.230, 1.065, 0.956],
        "front_sprocket": 0,
        "rear_sprocket": 0,
        "chain_pitch": "belt",
        "final_drive": "belt",
        # Measured kerb weight: Sport Rider put its 1125R '08 test bike
        # (issue 9/08) on a scale with a full tank, 474 lb. Replaces the 170 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 215.0,
        "wheelbase_mm": 1384.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.62,
        "frontal_area_m2": 0.49,
    },
    source_name="spec_sheet",
)

# ═══════════════════════════════════════════════════════════════════════
# PHASE 4+ EXPANSION (April 2026) — SE Asia small-cc enthusiast/drag bikes
# Malaysia, Thailand, Indonesia, Vietnam, Philippines underbones & small sports
# ═══════════════════════════════════════════════════════════════════════

# ── Honda SE Asia underbones / small sports ─────────────
HONDA_RS150R_2017 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "RS150R (Malaysia)",
        "model_code": "RS150R",
        "year_from": 2017,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 149.16,
        "bore_mm": 57.3,
        "stroke_mm": 57.8,
        "compression_ratio": 11.3,
        "cylinders": 1,
        "peak_power_hp": 16.1,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 13.8,
        "peak_torque_rpm": 7500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.833, 1.875, 1.400, 1.133, 0.969, 0.852],
        "front_sprocket": 15,
        "rear_sprocket": 43,
        "chain_pitch": "428",
        "dry_mass_kg": 118.0,
        "wheelbase_mm": 1300.0,
        "front_tire_size": "70/90-17",
        "rear_tire_size": "80/90-17",
        "cd": 0.72,
        "frontal_area_m2": 0.44,
    },
    source_name="spec_sheet",
)

HONDA_WINNER_X_2019 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "Winner X (Vietnam)",
        "model_code": "WinnerX",
        "year_from": 2019,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 149.16,
        "bore_mm": 57.3,
        "stroke_mm": 57.84,
        "compression_ratio": 11.3,
        "cylinders": 1,
        "peak_power_hp": 15.5,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 13.5,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.833, 1.875, 1.400, 1.133, 0.969, 0.852],
        "front_sprocket": 15,
        "rear_sprocket": 41,
        "chain_pitch": "428",
        "dry_mass_kg": 122.0,
        "wheelbase_mm": 1284.0,
        "front_tire_size": "90/80-17",
        "rear_tire_size": "120/70-17",
        "cd": 0.74,
        "frontal_area_m2": 0.45,
    },
    source_name="spec_sheet",
)

# Supra GTR 150: launched in Bogor on 24 May 2016 (detik oto d-3216364,
# "Selasa (24/5/2016) di Bogor"; parts catalogue FS150FG, first issue 1 March
# 2016) and refreshed in September 2019. Astra Honda rated the two differently,
# so the catalog carries one entry per rating (reports/supra_gtr_split_2026_12_16.md).
HONDA_SUPRA_GTR150_2016 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "Supra GTR 150 (Indonesia)",
        "model_code": "SupraGTR150",
        "year_from": 2016,
        "year_to": 2018,
        "category": "sport",
        "displacement_cc": 149.16,
        "bore_mm": 57.3,
        "stroke_mm": 57.8,
        "compression_ratio": 11.3,
        "cylinders": 1,
        "rated_power": {
            "kw": 11.6,
            "reads": [
                "detik oto, 24 May 2016 (d-3216364): 'hingga 11,6 kW (15,9 PS) / 9.000 rpm'",
                "Otomotif, 24 May 2016 (231126411): 'Power maksimalnya tembus 15,74 dk @ 9.000 rpm'",
            ],
        },
        # Launch rating: detik oto 24 May 2016 "hingga 11,6 kW (15,9 PS) / 9.000
        # rpm"; Otomotif 24 May 2016 (231126411) "15,74 dk @ 9.000 rpm" and
        # "torsinya sama-sama 13,5 Nm @ 6.500 rpm"; paultan.org 31 May 2016
        # "15.9 PS at 9,000 rpm, while torque is rated at 13.5 Nm at 6,500 rpm".
        # 11.6 kW = 15.6 hp (15,74 dk is the same kW; 15,9 PS is not).
        "peak_power_hp": 15.6,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 13.5,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Gearing and tyres from Astra Honda's SUPRA GTR 150 parts catalogue
        # (FS150FG, first issue 1 March 2016): primary 75/23, gears 37/12,
        # 33/17, 30/20, 27/22, 25/24, 24/26, sprockets 15/44, tyres 90/80-17
        # and 120/70-17 (reports/gearing_sourcing_2026_12.md, batch 21).
        "primary_ratio": 3.2609,
        "gear_ratios": [3.0833, 1.9412, 1.5, 1.2273, 1.0417, 0.9231],
        "front_sprocket": 15,
        "rear_sprocket": 44,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 122 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Wahana Honda
        # (official Astra Honda Motor main dealer, Jakarta) product spec page "Berat
        # Kosong : 119 Kg" (https://www.wahanahonda.com/produk/honda-supra-gtr-150).
        # Astra Honda's 'berat kosong' is its curb-weight figure (fuel and fluids in).
        # The page is the current (2019-on) bike's; no 2016 document read prints
        # a weight, and paultan.org says the 2019 bike changed only in styling.
        "wet_mass_kg": 119.0,
        "wheelbase_mm": 1286.0,
        "front_tire_size": "90/80-17",
        "rear_tire_size": "120/70-17",
        "cd": 0.74,
        "frontal_area_m2": 0.44,
    },
    source_name="spec_sheet",
)

HONDA_SUPRA_GTR150_2019 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "Supra GTR 150 (Indonesia)",
        "model_code": "SupraGTR150",
        "year_from": 2019,
        "year_to": 2024,
        "category": "sport",
        "displacement_cc": 149.16,
        "bore_mm": 57.3,
        "stroke_mm": 57.8,
        "compression_ratio": 11.3,
        "cylinders": 1,
        "rated_power": {
            "kw": 12.0,
            "reads": [
                "Otomotif, 23 September 2019 (231861274): 'tenaga yang berlimpah hingga 12,0 kW (16,3 PS)/9.000 rpm'",
                "Wahana Honda (Astra Honda main dealer) spec page: 'Daya Maksimum 12,0 kW (16,3 PS) / 9.000 rpm'",
            ],
        },
        # September 2019 refresh: Otomotif 23 Sep 2019 (231861274) and detik oto
        # d-4717822 "12,0 kW (16,3 PS)/9.000 rpm"; Wahana Honda (Astra Honda main
        # dealer) spec page "12,0 kW (16,3 PS) / 9.000 rpm", "14,2 Nm (1,45 kgf.m)
        # / 6.500 rpm"; paultan.org 26 Sep 2019 "16.3 PS at 9,000 rpm and 14.2 Nm
        # of torque at 6,500 rpm", "Aside from the cosmetic changes, all other
        # things remain the same". 12.0 kW = 16.1 hp. Gearing, tyres and weight
        # carry over from the 2016 bike's documents (paultan, above).
        "peak_power_hp": 16.1,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 14.2,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Gearing and tyres from Astra Honda's SUPRA GTR 150 parts catalogue
        # (FS150FG, first issue 1 March 2016): primary 75/23, gears 37/12,
        # 33/17, 30/20, 27/22, 25/24, 24/26, sprockets 15/44, tyres 90/80-17
        # and 120/70-17 (reports/gearing_sourcing_2026_12.md, batch 21).
        "primary_ratio": 3.2609,
        "gear_ratios": [3.0833, 1.9412, 1.5, 1.2273, 1.0417, 0.9231],
        "front_sprocket": 15,
        "rear_sprocket": 44,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 122 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Wahana Honda
        # (official Astra Honda Motor main dealer, Jakarta) product spec page "Berat
        # Kosong : 119 Kg" (https://www.wahanahonda.com/produk/honda-supra-gtr-150).
        # Astra Honda's 'berat kosong' is its curb-weight figure (fuel and fluids in).
        "wet_mass_kg": 119.0,
        "wheelbase_mm": 1286.0,
        "front_tire_size": "90/80-17",
        "rear_tire_size": "120/70-17",
        "cd": 0.74,
        "frontal_area_m2": 0.44,
    },
    source_name="spec_sheet",
)

HONDA_SONIC_150R_2015 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "Sonic 150R (Indonesia)",
        "model_code": "Sonic150R",
        "year_from": 2015,
        "year_to": 2022,
        "category": "sport",
        "displacement_cc": 149.16,
        "bore_mm": 57.3,
        "stroke_mm": 57.8,
        "compression_ratio": 11.3,
        "cylinders": 1,
        "peak_power_hp": 16.0,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 13.5,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Gearing from Astra Honda's SONIC 150R parts catalogue (FS150G, 20 May
        # 2015): primary 75/23, gears 37/12, 33/17, 30/20, 27/22, 25/24, 24/26
        # (3rd/4th mainshaft teeth from the same part in the Supra GTR 150
        # catalogue), sprockets 15/42 (gearing_sourcing_2026_12.md, batch 21).
        "primary_ratio": 3.2609,
        "gear_ratios": [3.0833, 1.9412, 1.5, 1.2273, 1.0417, 0.9231],
        "front_sprocket": 15,
        "rear_sprocket": 42,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: the 114 kg previously stored as dry mass is the
        # published kerb figure. Source: Wahana Honda (official Astra Honda Motor main
        # dealer, Jakarta) product spec page "Berat Kosong: 114 Kg"
        # (https://www.wahanahonda.com/produk/honda-sonic-150r). Astra Honda's 'berat
        # kosong' is its curb-weight figure (fuel and fluids in).
        "wet_mass_kg": 114.0,
        "wheelbase_mm": 1275.0,
        "front_tire_size": "70/90-17",
        "rear_tire_size": "80/90-17",
        "cd": 0.72,
        "frontal_area_m2": 0.43,
    },
    source_name="spec_sheet",
)

HONDA_CB150R_STREETFIRE_2017 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CB150R StreetFire (Indonesia)",
        "model_code": "CB150R",
        "year_from": 2017,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 149.16,
        "bore_mm": 57.3,
        "stroke_mm": 57.8,
        "compression_ratio": 11.3,
        "cylinders": 1,
        "peak_power_hp": 16.0,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 13.8,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.833, 1.875, 1.400, 1.133, 0.969, 0.852],
        "front_sprocket": 15,
        "rear_sprocket": 41,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 133 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Oto.com (Indonesia),
        # 6 May 2021, new vs old CB150R StreetFire "Jika sebelumnya berat kosong
        # mencapai 136 kg [previously the kerb weight was 136 kg]"
        # (https://www.oto.com/berita-motor/honda-cb150r-streetfire-baru-meluncur-apa-saja-bedanya-dengan-model-lama).
        # Figure for the model sold before the May 2021 update; the update is 134-135
        # kg.
        "wet_mass_kg": 136.0,
        "wheelbase_mm": 1311.0,
        "front_tire_size": "90/80-17",
        "rear_tire_size": "130/70-17",
        "cd": 0.78,
        "frontal_area_m2": 0.48,
    },
    source_name="spec_sheet",
)

HONDA_CBR150R_2021 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CBR150R (Indonesia)",
        "model_code": "CBR150R",
        "year_from": 2021,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 149.16,
        "bore_mm": 57.3,
        "stroke_mm": 57.8,
        "compression_ratio": 11.3,
        "cylinders": 1,
        "peak_power_hp": 17.1,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 14.4,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Gearing (December 2026) from Honda Motor Co.'s Philippine CBR150R
        # owner's manual (same K45 engine), other-market evidence; see
        # sourced_gearing.py. Was a placeholder 2.833 ... 0.852 cassette on 15/40.
        "primary_ratio": 3.260,
        "gear_ratios": [3.083, 1.941, 1.500, 1.227, 1.041, 0.923],
        "front_sprocket": 15,
        "rear_sprocket": 45,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: the 136 kg previously stored as dry mass is the
        # published kerb figure. Source: Wahana Honda (official Astra Honda Motor main
        # dealer, Jakarta) product spec page "Berat Kosong : 137 kg (Non ABS)/139 kg
        # (ABS)" (https://www.wahanahonda.com/produk/honda-cbr150r). Astra Honda's
        # 'berat kosong' is its curb-weight figure (fuel and fluids in). Non-ABS; ABS
        # 139 kg.
        "wet_mass_kg": 137.0,
        "wheelbase_mm": 1311.0,
        "front_tire_size": "100/80-17",
        "rear_tire_size": "130/70-17",
        "cd": 0.62,
        "frontal_area_m2": 0.45,
    },
    source_name="spec_sheet",
)

# Honda CBR250RR (Indonesia), MC51, built by Astra Honda Motor. Split by
# model year in December 2026: the 2017-2019 bike, the 2020-2022 SP and the
# 2023-2026 SP have different engine ratings and three different gearboxes.
# Until then one 2017-2026 entry carried the later SP's 42 hp, 14/38
# sprockets and a 1.9 primary (a Tier-1 match to the CBR250R) on the 2017
# bike. Gearing is from Honda Motor Co.'s Japanese documents for the same
# MC51 (no Astra Honda document prints it; see sourced_gearing.py, evidence
# "other_market"); the 14T drive sprocket is in the Indonesian 2016 parts
# catalog. Power, torque and curb mass are Astra Honda's Indonesian figures.
HONDA_CBR250RR_2017 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CBR250RR (Indonesia)",
        "model_code": "CBR250RR",
        "year_from": 2017,
        "year_to": 2019,
        "category": "sport",
        "displacement_cc": 249.7,
        "bore_mm": 62.0,
        "stroke_mm": 41.4,
        "compression_ratio": 11.5,
        "cylinders": 2,
        # Astra Honda's launch specification (October 2016): 27.1 kW
        # (36.8 PS) at 12,500 rpm, 22.5 Nm at 10,500 rpm. Read in detikOto,
        # 'Ini Spesifikasi Resmi Honda CBR250RR', 25 Oct 2016
        # (https://oto.detik.com/motor/d-3328745/ini-spesifikasi-resmi-honda-cbr250rr)
        # and Otomotifnet, 26 Oct 2016, "36,4 dk/12.500 rpm", "22,5 Nm/10.500
        # rpm" (article 231133410). 27.1 kW = 36.3 hp.
        "peak_power_hp": 36.3,
        "peak_power_rpm": 12500,
        "peak_torque_nm": 22.5,
        "peak_torque_rpm": 10500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Honda Motor Co. press information, CBR250RR (2BK-MC51), May 2017:
        # primary 2.781, final 2.928 (41/14).
        "gear_ratios": [3.272, 2.187, 1.727, 1.421, 1.222, 1.068],
        "primary_ratio": 2.781,
        "front_sprocket": 14,
        "rear_sprocket": 41,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: Source: detikOto (Indonesia), 'Ini Spesifikasi
        # Resmi Honda CBR250RR', 25 Oct 2016 (reprints Astra Honda's official spec
        # table) "Curb Mas (kg) 168 (ABS), 165 (STD)"
        # (https://oto.detik.com/motor/d-3328745/ini-spesifikasi-resmi-honda-cbr250rr).
        # STD model; ABS 168 kg. Tank 14.5 L.
        "wet_mass_kg": 165.0,
        "wheelbase_mm": 1389.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "140/70-17",
        "cd": 0.60,
        "frontal_area_m2": 0.46,
    },
    source_name="spec_sheet",
)

# The 2020 SP and SP Quick Shifter: a new engine (12.1:1) that the standard
# bike did not get; the standard kept the 2017 engine.
HONDA_CBR250RR_SP_2020 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CBR250RR SP (Indonesia)",
        "model_code": "CBR250RR-SP",
        "year_from": 2020,
        "year_to": 2022,
        "category": "sport",
        "displacement_cc": 249.7,
        "bore_mm": 62.0,
        "stroke_mm": 41.4,
        "compression_ratio": 12.1,
        "cylinders": 2,
        # Astra Honda, July 2020: 30 kW (41 PS) at 13,000 rpm, 25 Nm at
        # 11,000 rpm, curb 168 kg (detikOto, 'Spesifikasi Lengkap Honda
        # CBR250RR SP Quick Shifter', 24 Jul 2020,
        # https://oto.detik.com/motor/d-5106934); Otomotifnet, 5 Oct 2020,
        # "40,4 dk pada 13.000 rpm", 25 Nm at 11,000 rpm (article 232367475).
        # 41 PS = 40.4 hp.
        "peak_power_hp": 40.4,
        "peak_power_rpm": 13000,
        "peak_torque_nm": 25.0,
        "peak_torque_rpm": 11000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Honda Motor Co. press release, CBR250RR (2BK-MC51), 23 Jul 2020:
        # primary 2.781, final 2.928 (41/14); first gear 3.181.
        "gear_ratios": [3.181, 2.187, 1.727, 1.421, 1.222, 1.068],
        "primary_ratio": 2.781,
        "front_sprocket": 14,
        "rear_sprocket": 41,
        "chain_pitch": "520",
        "wet_mass_kg": 168.0,
        "wheelbase_mm": 1389.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "140/70-17",
        "cd": 0.60,
        "frontal_area_m2": 0.46,
    },
    source_name="spec_sheet",
)

# The 2023 SP (launched September 2022): cylinder head, piston rings and
# camshaft changed, and a new gearbox and final drive.
HONDA_CBR250RR_SP_2023 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CBR250RR SP (Indonesia)",
        "model_code": "CBR250RR-SP",
        "year_from": 2023,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 249.7,
        "bore_mm": 62.0,
        "stroke_mm": 41.4,
        "compression_ratio": 12.1,
        "cylinders": 2,
        # Astra Honda, September 2022: 31 kW (42 PS) at 13,000 rpm, 25 Nm at
        # 11,000 rpm (Otomotifnet, 19 Sep 2022, article 233485826; Autofun
        # Indonesia, 24 Sep 2022, quoting AHM's technical service division).
        # 42 PS = 41.4 hp. Honda Japan rates the same engine 42 PS at 13,500.
        "peak_power_hp": 41.4,
        "peak_power_rpm": 13000,
        "peak_torque_nm": 25.0,
        "peak_torque_rpm": 11000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Honda Motor Co. specification sheet, CBR250RR (8BK-MC51), as of
        # January 2023: primary 2.781, final 3.000 (42/14).
        "gear_ratios": [3.272, 2.285, 1.772, 1.428, 1.208, 1.041],
        "primary_ratio": 2.781,
        "front_sprocket": 14,
        "rear_sprocket": 42,
        "chain_pitch": "520",
        # Honda Japan's vehicle mass for 8BK-MC51 (Astra Honda printed none
        # for the 2023 SP; its 2020 SP was also 168 kg).
        "wet_mass_kg": 168.0,
        "wheelbase_mm": 1389.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "140/70-17",
        "cd": 0.60,
        "frontal_area_m2": 0.46,
    },
    source_name="spec_sheet",
)

# ── Yamaha SE Asia underbones / small sports ────────────
YAMAHA_Y15ZR_2015 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "Y15ZR (Malaysia)",
        "model_code": "Y15ZR",
        "year_from": 2015,
        "year_to": 2020,
        "category": "sport",
        "displacement_cc": 149.7,
        "bore_mm": 57.0,
        "stroke_mm": 58.7,
        "compression_ratio": 10.4,
        "cylinders": 1,
        "peak_power_hp": 15.3,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 13.8,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",
        "gears": 5,
        # Gearing, kerb weight and tyres (December 2026) from Yamaha's T150
        # owner's manual (B17-F8199-30, July 2015), served by Hong Leong Yamaha
        # Motor as the Y15ZR manual: primary 3.042 (73/24), 34/12 30/16 30/21
        # 24/21 22/23, final 42/14, "Curb weight: 115 kg", rear 120/70-17M/C
        # (https://www.yamaha-motor.com.my/wp-content/uploads/2019/01/B17-Y15ZR-EN.pdf).
        # The row carried a placeholder cassette with no primary, an 80/90-17
        # rear, and the 115 kg as a dry weight from a launch report (Bikes
        # Republic "Dry weight 115 kg"); the maker prints it as curb weight.
        "primary_ratio": 3.0417,
        "gear_ratios": [2.8333, 1.875, 1.4286, 1.1429, 0.9565],
        "front_sprocket": 14,
        "rear_sprocket": 42,
        "chain_pitch": "428",
        "wet_mass_kg": 115.0,
        "wheelbase_mm": 1290.0,
        "front_tire_size": "70/90-17",
        "rear_tire_size": "120/70-17",
        "cd": 0.72,
        "frontal_area_m2": 0.44,
    },
    source_name="spec_sheet",
)

YAMAHA_Y15ZR_V2_2021 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "Y15ZR V2 (Malaysia)",
        "model_code": "Y15ZR_V2",
        "year_from": 2021,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 149.7,
        "bore_mm": 57.0,
        "stroke_mm": 58.7,
        "compression_ratio": 10.4,
        "cylinders": 1,
        "peak_power_hp": 15.4,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 13.8,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [2.833, 1.882, 1.400, 1.133, 0.956],
        "front_sprocket": 14,
        "rear_sprocket": 42,
        "chain_pitch": "428",
        "dry_mass_kg": 118.0,
        "wheelbase_mm": 1285.0,
        "front_tire_size": "70/90-17",
        "rear_tire_size": "80/90-17",
        "cd": 0.72,
        "frontal_area_m2": 0.44,
    },
    source_name="spec_sheet",
)

YAMAHA_EXCITER_150_2015 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "Exciter 150 (Vietnam)",
        "model_code": "Exciter150",
        "year_from": 2015,
        "year_to": 2020,
        "category": "sport",
        "displacement_cc": 149.7,
        "bore_mm": 57.0,
        "stroke_mm": 58.7,
        "compression_ratio": 10.4,
        "cylinders": 1,
        "peak_power_hp": 15.4,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 13.8,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [2.833, 1.882, 1.400, 1.133, 0.956],
        "front_sprocket": 14,
        "rear_sprocket": 42,
        "chain_pitch": "428",
        "dry_mass_kg": 115.0,
        "wheelbase_mm": 1275.0,
        "front_tire_size": "70/90-17",
        "rear_tire_size": "80/90-17",
        "cd": 0.72,
        "frontal_area_m2": 0.44,
    },
    source_name="spec_sheet",
)

YAMAHA_EXCITER_155_VVA_2021 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "Exciter 155 VVA (Vietnam)",
        "model_code": "Exciter155",
        "year_from": 2021,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 155.0,
        "bore_mm": 58.0,
        "stroke_mm": 58.7,
        "compression_ratio": 11.6,
        "cylinders": 1,
        "peak_power_hp": 17.7,
        "peak_power_rpm": 10000,
        "peak_torque_nm": 14.4,
        "peak_torque_rpm": 8500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",
        "gears": 6,
        "gear_ratios": [2.833, 1.882, 1.400, 1.133, 0.956, 0.833],
        "front_sprocket": 14,
        "rear_sprocket": 42,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 118 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: ZigWheels Vietnam
        # spec page "Kerb Weight 121 kg"
        # (https://www.zigwheels.vn/new-motorcycles/yamaha/exciter/specifications). Page
        # shows the current model.
        "wet_mass_kg": 121.0,
        "wheelbase_mm": 1280.0,
        "front_tire_size": "90/80-17",
        "rear_tire_size": "120/70-17",
        "cd": 0.72,
        "frontal_area_m2": 0.44,
    },
    source_name="spec_sheet",
)

YAMAHA_AEROX_155_2020 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "Aerox 155 (SE Asia)",
        "model_code": "Aerox155",
        "year_from": 2020,
        "year_to": 2026,
        "category": "scooter",
        "displacement_cc": 155.0,
        "bore_mm": 58.0,
        "stroke_mm": 58.7,
        "compression_ratio": 11.6,
        "cylinders": 1,
        "peak_power_hp": 15.1,
        "peak_power_rpm": 8000,
        "peak_torque_nm": 13.9,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [3.500, 2.200, 1.450, 1.050, 0.830],
        "front_sprocket": 0,
        "rear_sprocket": 0,
        "chain_pitch": "belt",
        "final_drive": "belt",
        # 2026-12 kerb-weight fix: the 122 kg previously stored as dry mass is the
        # published kerb figure. Source: GridOto (Indonesian press, launch article)
        # "salah satunya berat isi motor yang kini menjadi 125 kg (ABS) 122 kg
        # (Standar)."
        # (https://www.gridoto.com/read/222410651/gara-gara-komponen-ini-yamaha-all-new-aerox-155-connected-lebih-berat).
        "wet_mass_kg": 122.0,
        "wheelbase_mm": 1350.0,
        "front_tire_size": "110/80-14",
        "rear_tire_size": "140/70-14",
        "cd": 0.70,
        "frontal_area_m2": 0.46,
    },
    source_name="spec_sheet",
)

YAMAHA_R25_2014 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "YZF-R25 (Indonesia)",
        "model_code": "R25",
        "year_from": 2014,
        "year_to": 2018,
        "category": "sport",
        "displacement_cc": 249.0,
        "bore_mm": 60.0,
        "stroke_mm": 44.1,
        "compression_ratio": 11.6,
        "cylinders": 2,
        # 2026-10 epoch round 2: Yamaha Indonesia launch spec (detikOto
        # 2014-05-20 — https://oto.detik.com/motor/d-2586754/intip-spesifikasi-motor-sport-yamaha-r25):
        # 26.5 kW (36 PS) @ 12,000; 22.6 N.m @ 10,000 (was 22.1); berat isi
        # (curb) 166 kg; tank 14.3 L. Gearing UNVERIFIED (open): no primary
        # is published, so the importer uses the Tier-2 1.9.
        "peak_power_hp": 35.5,
        "peak_power_rpm": 12000,
        "peak_torque_nm": 22.6,
        "peak_torque_rpm": 10000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.666, 2.000, 1.619, 1.381, 1.190, 1.037],
        "front_sprocket": 14,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # Was 166 kg = the CURB mass entered as dry (the importer then adds
        # its own fluid payload). Dry ~= 166 - 14.3 L x 0.74 kg/L (10.6) =
        # 155.4 kg (oil + coolant ignored).
        # 2026-12 kerb-weight fix: replaces the 155.4 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: detikOto (Indonesian
        # press, launch spec list) "Berat Isi: 166 kg"
        # (https://oto.detik.com/motor/d-2586754/intip-spesifikasi-motor-sport-yamaha-r25).
        "wet_mass_kg": 166.0,
        "wheelbase_mm": 1380.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "140/70-17",
        "cd": 0.62,
        "frontal_area_m2": 0.46,
    },
    source_name="spec_sheet",
)

# ── Kawasaki SE Asia small sports ───────────────────────
KAWASAKI_ZX25R_2020 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Ninja ZX-25R (Indonesia)",
        "model_code": "ZX250G",
        "year_from": 2020,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 249.8,
        "bore_mm": 50.0,
        "stroke_mm": 31.8,
        "compression_ratio": 12.5,
        "cylinders": 4,
        "peak_power_hp": 50.0,
        "peak_power_rpm": 15500,
        "peak_torque_nm": 22.9,
        "peak_torque_rpm": 14500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # 2026-10 epoch round 2 (data audit): the old cassette [2.600, 1.950,
        # 1.611, 1.400, 1.238, 1.107] matched no Kawasaki document and the
        # spec carried no primary, so the importer fell back to the Tier-2
        # 600 cc-sport primary 1.9 (real 2.900) — overall 1st was 16.9:1 vs
        # the real 29.1:1 (first gear ran to ~118 km/h). Kawasaki Thailand
        # official spec (https://www.kawasaki.co.th/en/motorcycle/ninjazx25r):
        # 1st 2.929 (41/14) 2nd 2.056 (37/18) 3rd 1.619 (34/21) 4th 1.333
        # (32/24) 5th 1.154 (30/26) 6th 1.037 (28/27), primary 2.900 (87/30);
        # Motor-Fan (JP) spec repeats 41/14, 37/18, 28/27. Final 48/14 =
        # 3.429 for the Indonesian/global bike (motorcyclespecs.co.za 2022
        # ZX-25R; the Thai/JDM sheet's 50/14 is a market variant).
        "gear_ratios": [2.929, 2.056, 1.619, 1.333, 1.154, 1.037],
        "primary_ratio": 2.900,
        "front_sprocket": 14,
        "rear_sprocket": 48,
        "chain_pitch": "520",
        # Kawasaki publishes curb mass only: 182 kg for the Indonesian ABS/SE
        # unit (Autocar India / Rushlane launch specs; motorcyclespecs 180 kg
        # base / 182 kg SE). The old 183 kg "dry" entry exceeded the curb
        # mass and the importer then added its own 10.2 kg fluid payload on
        # top. Dry ~= curb 182 - full 15 L tank x 0.74 kg/L (11.1) = 170.9 kg
        # (oil + coolant ignored, as for the other round-2 curb conversions).
        # Kerb weight: Motor-Fan (motor-fan.jp), 'Kawasaki Ninja ZX-25R
        # (Indonesia-spec)' spec table, re-edited 21 Dec 2021 from 18 Nov 2020
        # original prints "車両重量：180kg". Replaces the 170.9 kg this entry stored
        # as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 180.0,
        "wheelbase_mm": 1380.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "150/60-17",
        "cd": 0.60,
        "frontal_area_m2": 0.46,
    },
    source_name="spec_sheet",
)

KAWASAKI_NINJA_RR_MONO_2014 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Ninja RR Mono 250 (Indonesia)",
        "model_code": "BX250A",
        "year_from": 2014,
        "year_to": 2017,
        "category": "sport",
        "displacement_cc": 249.0,
        "bore_mm": 72.0,
        "stroke_mm": 61.2,
        "compression_ratio": 11.3,
        "cylinders": 1,
        "peak_power_hp": 27.8,
        "peak_power_rpm": 9700,
        "peak_torque_nm": 22.6,
        "peak_torque_rpm": 8200,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.714, 1.842, 1.428, 1.166, 1.000, 0.888],
        "front_sprocket": 14,
        "rear_sprocket": 42,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 152 kg previously stored as dry mass is the
        # published kerb figure. Source: 1000PS Kawasaki Ninja 250 SL 2015 spec table
        # "Kerb Weight 151 kg; Kerb Weight (with ABS) 152 kg"
        # (https://www.1000ps.com/en-gb/model/8020/kawasaki-ninja-250-sl/2015). Sold as
        # the Ninja 250SL outside Indonesia; 1000PS's 2015 250SL table, non-ABS (ABS 152
        # kg).
        "wet_mass_kg": 151.0,
        "wheelbase_mm": 1330.0,
        "front_tire_size": "100/80-17",
        "rear_tire_size": "130/70-17",
        "cd": 0.62,
        "frontal_area_m2": 0.45,
    },
    source_name="spec_sheet",
)

# ════════════════════════════════════════════════════════════════════════════
# 2-STROKE DRAG / ENTHUSIAST CATALOG (April 20, 2026)
# ────────────────────────────────────────────────────────────────────────────
# Used at Aamby Valley + SE Asia drag scenes. Data sourced from Yamaha /
# Suzuki / Honda / Kawasaki service manuals and RD / RZ / RGV / NSR / KR /
# RS owner-community compiled databases. `stroke_type=2` flags the
# importer → uses 2T-specific expansion-chamber torque curve. `tuned_rpm`
# is where the expansion chamber comes "on pipe"; usually = peak_power_rpm.
# `powervalve=True` for bikes with YPVS / RC Valve / HPP / KIPS / ATAC —
# widens the usable band and softens hit-in-the-arse. Compression ratios
# are *corrected* (trapped) — 2T measured CR runs 11–13 but real CR after
# transfer-port loss is 6–8 which matches validator's widened 2T range.
# ════════════════════════════════════════════════════════════════════════════

YAMAHA_RD350_1974 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "RD350",
        "model_code": "352",
        "year_from": 1973,
        "year_to": 1975,
        "category": "sport",
        "displacement_cc": 347.0,
        "bore_mm": 64.0,
        "stroke_mm": 54.0,
        "compression_ratio": 6.6,
        "cylinders": 2,
        "peak_power_hp": 39.0,
        "peak_power_rpm": 7500,
        # Torque left as-is (unsourced, open): motorcyclespecs' 24.1 lb-ft /
        # 32.6 Nm @ 7,000 cannot be adopted — it is inconsistent with the
        # same page's 39 hp @ 7,500 (needs >= 37 Nm at 7,500 rpm).
        "peak_torque_nm": 36.0,
        "peak_torque_rpm": 6500,
        "fuel_system": "carb",
        "cooling": "air",
        "valve_config": "2T_reed",
        "stroke_type": 2,
        "tuned_rpm": 7500,
        "expansion_chamber": True,
        "reed_valve": True,
        "powervalve": False,
        "gears": 6,
        "gear_ratios": [2.461, 1.555, 1.190, 0.961, 0.821, 0.740],
        # 2026-10 epoch round 2: no primary was set, so the importer used the
        # Tier-2 600 cc-sport primary 1.9 -> overall 1st 10.8:1. The period
        # road-test data (motorcyclespecs RD350 '73, same URL) gives OVERALL
        # ratios 1st 19.86, 2nd 12.74, 3rd 9.45, 4th 7.46, 5th 6.37:1. With
        # this cassette and 37/16 final, primary = 19.86 / (2.461 x 37/16) =
        # 3.490 reproduces the published 1st exactly and 2nd-5th within ~4 %
        # (12.55 / 9.60 / 7.76 / 6.63), so the cassette is consistent and only
        # the primary was wrong. Derived, not a published primary figure.
        "primary_ratio": 3.490,
        "front_sprocket": 16,
        "rear_sprocket": 37,
        "chain_pitch": "520",
        # Was 155 kg = the published WET mass (155 kg / 342 lb wet —
        # Wikipedia RD350 (McDiarmid 1998) and motorcyclespecs) entered as
        # dry. Dry ~= 155 - 15.5 L tank x 0.74 kg/L (11.5) = 143.5 kg (oils
        # ignored); Rajdoot RD350 dry 143 kg corroborates.
        "dry_mass_kg": 143.5,
        "wheelbase_mm": 1320.0,
        "front_tire_size": "90/90-18",
        "rear_tire_size": "110/80-18",
        "cd": 0.62,
        "frontal_area_m2": 0.50,
    },
    source_name="spec_sheet",
)

YAMAHA_RD400_1978 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "RD400 Daytona",
        "model_code": "1A3",
        "year_from": 1976,
        "year_to": 1979,
        "category": "sport",
        "displacement_cc": 398.0,
        "bore_mm": 64.0,
        "stroke_mm": 62.0,
        "compression_ratio": 6.6,
        "cylinders": 2,
        "peak_power_hp": 44.0,
        "peak_power_rpm": 7000,
        "peak_torque_nm": 41.0,
        "peak_torque_rpm": 6500,
        "fuel_system": "carb",
        "cooling": "air",
        "valve_config": "2T_reed",
        "stroke_type": 2,
        "tuned_rpm": 7000,
        "expansion_chamber": True,
        "reed_valve": True,
        "powervalve": False,
        "gears": 6,
        "gear_ratios": [2.461, 1.555, 1.190, 0.961, 0.821, 0.740],
        "front_sprocket": 16,
        "rear_sprocket": 38,
        "chain_pitch": "520",
        "dry_mass_kg": 160.0,
        "wheelbase_mm": 1350.0,
        "front_tire_size": "3.00-18",
        "rear_tire_size": "3.50-18",
        "cd": 0.62,
        "frontal_area_m2": 0.50,
    },
    source_name="spec_sheet",
)

YAMAHA_RD500LC_1984 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "RD500LC",
        "model_code": "47X",
        "year_from": 1984,
        "year_to": 1986,
        "category": "sport",
        "displacement_cc": 499.0,
        "bore_mm": 56.4,
        "stroke_mm": 50.0,
        "compression_ratio": 6.6,
        "cylinders": 4,
        "peak_power_hp": 87.0,
        "peak_power_rpm": 9500,
        "peak_torque_nm": 67.0,
        "peak_torque_rpm": 8500,
        "fuel_system": "carb",
        "cooling": "liquid",
        "valve_config": "2T_reed",
        "stroke_type": 2,
        "tuned_rpm": 9500,
        "expansion_chamber": True,
        "reed_valve": True,
        "powervalve": True,  # YPVS on all four cylinders
        "gears": 6,
        # 2026-10 epoch round 2: the old cassette [2.571, 1.777, 1.333, 1.111,
        # 0.961, 0.851] + 16/40 + Tier-2 primary 1.9 gave overall 6th 4.0:1 —
        # peak power (9,500) at ~290 km/h vs the published 238 km/h top
        # speed. Gearbox per motorcyclespecs / moto-data RD500LC-RZV500-RZ500
        # spec (https://www.motorcyclespecs.co.za/model/yamaha/yamaha_rd500lc.htm):
        # 1st 2.250 2nd 1.685 3rd 1.363 4th 1.166 5th 1.043 6th 0.960.
        # Primary 69/31 (2.226) and 15/38 sprockets per the motorbikespecs.net
        # RD500 entry (chassis 47X; cited from its search-index text — the
        # page itself returned 503). Physical cross-check: overall 6th =
        # 2.226 x 0.960 x 38/15 = 5.41:1 puts the published 238 km/h at
        # ~10,300 rpm, just past the 9,500 power peak, as a road bike is
        # geared.
        "gear_ratios": [2.250, 1.685, 1.363, 1.166, 1.043, 0.960],
        "primary_ratio": 2.226,
        "front_sprocket": 15,
        "rear_sprocket": 38,
        "chain_pitch": "530",
        "dry_mass_kg": 180.0,
        "wheelbase_mm": 1375.0,
        "front_tire_size": "110/90-16",
        "rear_tire_size": "130/80-18",
        "cd": 0.60,
        "frontal_area_m2": 0.48,
    },
    source_name="spec_sheet",
)

YAMAHA_RZV500R_1984 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "RZV500R (Japan)",
        "model_code": "51X",
        "year_from": 1984,
        "year_to": 1986,
        "category": "sport",
        "displacement_cc": 499.0,
        "bore_mm": 56.4,
        "stroke_mm": 50.0,
        "compression_ratio": 6.6,
        "cylinders": 4,
        "peak_power_hp": 64.0,  # Japan domestic gentleman's agreement limit
        "peak_power_rpm": 9500,
        "peak_torque_nm": 50.0,
        "peak_torque_rpm": 8500,
        "fuel_system": "carb",
        "cooling": "liquid",
        "valve_config": "2T_reed",
        "stroke_type": 2,
        "tuned_rpm": 9500,
        "expansion_chamber": True,
        "reed_valve": True,
        "powervalve": True,
        "gears": 6,
        "gear_ratios": [2.571, 1.777, 1.333, 1.111, 0.961, 0.851],
        "front_sprocket": 16,
        "rear_sprocket": 39,
        "chain_pitch": "530",
        "dry_mass_kg": 173.0,  # aluminum frame — lighter than RD500LC
        "wheelbase_mm": 1375.0,
        "front_tire_size": "110/90-16",
        "rear_tire_size": "130/80-18",
        "cd": 0.60,
        "frontal_area_m2": 0.48,
    },
    source_name="spec_sheet",
)

YAMAHA_RX100_1985 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "RX100",
        "model_code": "1V1",
        "year_from": 1985,
        "year_to": 1996,
        "category": "naked",
        "displacement_cc": 98.0,
        "bore_mm": 50.0,
        "stroke_mm": 50.0,
        "compression_ratio": 6.6,
        "cylinders": 1,
        "peak_power_hp": 11.0,
        "peak_power_rpm": 7500,
        "peak_torque_nm": 10.5,
        "peak_torque_rpm": 6500,
        "fuel_system": "carb",
        "cooling": "air",
        "valve_config": "2T_piston",
        "stroke_type": 2,
        "tuned_rpm": 7500,
        "expansion_chamber": True,
        "reed_valve": False,  # piston-port induction
        "powervalve": False,
        "gears": 4,
        "gear_ratios": [2.833, 1.705, 1.238, 1.000],
        "front_sprocket": 14,
        "rear_sprocket": 50,
        "chain_pitch": "428",
        "dry_mass_kg": 100.0,
        "wheelbase_mm": 1245.0,
        "front_tire_size": "2.50-18",
        "rear_tire_size": "2.75-18",
        "cd": 0.70,
        "frontal_area_m2": 0.52,
    },
    source_name="spec_sheet",
)

YAMAHA_RX135_1997 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "RX135 (5-speed India)",
        "model_code": "5DM",
        "year_from": 1997,
        "year_to": 2005,
        "category": "naked",
        "displacement_cc": 132.0,
        "bore_mm": 58.0,
        "stroke_mm": 50.0,
        "compression_ratio": 6.8,
        "cylinders": 1,
        "peak_power_hp": 14.0,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 13.0,
        "peak_torque_rpm": 7500,
        "fuel_system": "carb",
        "cooling": "air",
        "valve_config": "2T_reed",
        "stroke_type": 2,
        "tuned_rpm": 8500,
        "expansion_chamber": True,
        "reed_valve": True,
        "powervalve": False,
        "gears": 5,
        "gear_ratios": [2.833, 1.842, 1.333, 1.047, 0.869],
        "front_sprocket": 14,
        "rear_sprocket": 47,
        "chain_pitch": "428",
        "dry_mass_kg": 105.0,
        "wheelbase_mm": 1245.0,
        "front_tire_size": "2.75-18",
        "rear_tire_size": "3.00-18",
        "cd": 0.70,
        "frontal_area_m2": 0.52,
    },
    source_name="spec_sheet",
)

YAMAHA_RXZ135_1990 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "RXZ135 (Malaysia)",
        "model_code": "3KB",
        "year_from": 1985,
        "year_to": 2000,
        "category": "naked",
        "displacement_cc": 133.0,
        "bore_mm": 56.0,
        "stroke_mm": 54.0,
        "compression_ratio": 6.9,
        "cylinders": 1,
        "peak_power_hp": 15.0,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 13.5,
        "peak_torque_rpm": 7500,
        "fuel_system": "carb",
        "cooling": "air",
        "valve_config": "2T_reed",
        "stroke_type": 2,
        "tuned_rpm": 8500,
        "expansion_chamber": True,
        "reed_valve": True,
        "powervalve": False,
        "gears": 5,
        "gear_ratios": [2.833, 1.875, 1.368, 1.041, 0.846],
        "front_sprocket": 14,
        "rear_sprocket": 45,
        "chain_pitch": "428",
        "dry_mass_kg": 106.0,
        "wheelbase_mm": 1250.0,
        "front_tire_size": "2.75-18",
        "rear_tire_size": "100/90-18",
        "cd": 0.70,
        "frontal_area_m2": 0.52,
    },
    source_name="spec_sheet",
)

YAMAHA_TZR250_3MA_1990 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "TZR250 Reverse-Cylinder",
        "model_code": "3MA",
        "year_from": 1989,
        "year_to": 1991,
        "category": "sport",
        "displacement_cc": 249.0,
        "bore_mm": 56.4,
        "stroke_mm": 50.0,
        "compression_ratio": 6.6,
        "cylinders": 2,
        "peak_power_hp": 45.0,  # Japan limit; de-restricted ~60 HP
        "peak_power_rpm": 9500,
        "peak_torque_nm": 36.0,
        "peak_torque_rpm": 8500,
        "fuel_system": "carb",
        "cooling": "liquid",
        "valve_config": "2T_reed",
        "stroke_type": 2,
        "tuned_rpm": 9500,
        "expansion_chamber": True,
        "reed_valve": True,
        "powervalve": True,  # YPVS
        "gears": 6,
        "gear_ratios": [2.416, 1.687, 1.294, 1.086, 0.956, 0.863],
        "front_sprocket": 15,
        "rear_sprocket": 42,
        "chain_pitch": "520",
        "dry_mass_kg": 128.0,
        "wheelbase_mm": 1370.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "140/60-17",
        "cd": 0.58,
        "frontal_area_m2": 0.45,
    },
    source_name="spec_sheet",
)

SUZUKI_RGV250_VJ22_1992 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "RGV250 Gamma",
        "model_code": "VJ22",
        "year_from": 1991,
        "year_to": 1996,
        "category": "sport",
        "displacement_cc": 249.0,
        "bore_mm": 56.0,
        "stroke_mm": 50.6,
        "compression_ratio": 7.5,
        "cylinders": 2,
        "peak_power_hp": 62.0,  # export-spec; JP was 45 HP — AUDIT 2026-04-28: corrected 60→62hp per Wikipedia RGV250 article citing 1990 export spec
        "peak_power_rpm": 10500,
        "peak_torque_nm": 42.0,
        "peak_torque_rpm": 9500,
        "fuel_system": "carb",
        "cooling": "liquid",
        "valve_config": "2T_reed",
        "stroke_type": 2,
        "tuned_rpm": 10500,
        "expansion_chamber": True,
        "reed_valve": True,
        "powervalve": True,  # AETC (Auto Exhaust Timing Control)
        "gears": 6,
        "gear_ratios": [2.357, 1.647, 1.263, 1.045, 0.913, 0.821],
        "front_sprocket": 14,
        "rear_sprocket": 39,
        "chain_pitch": "520",
        "dry_mass_kg": 128.0,
        "wheelbase_mm": 1380.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "150/60-17",
        "cd": 0.58,
        "frontal_area_m2": 0.45,
    },
    source_name="spec_sheet",
)

SUZUKI_RG500_GAMMA_1986 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "RG500 Gamma",
        "model_code": "RG500",
        "year_from": 1985,
        "year_to": 1987,
        "category": "sport",
        "displacement_cc": 498.0,
        "bore_mm": 56.0,
        "stroke_mm": 50.6,
        "compression_ratio": 6.8,
        "cylinders": 4,  # square-four 2T
        "peak_power_hp": 95.0,
        "peak_power_rpm": 9500,
        "peak_torque_nm": 72.0,
        "peak_torque_rpm": 8500,
        "fuel_system": "carb",
        "cooling": "liquid",
        "valve_config": "2T_piston",  # rotary disc valves, not reed
        "stroke_type": 2,
        "tuned_rpm": 9500,
        "expansion_chamber": True,
        "reed_valve": False,  # rotary disc valve induction
        "powervalve": False,  # none on RG500 (unlike RD500LC)
        "gears": 6,
        "gear_ratios": [2.428, 1.681, 1.300, 1.080, 0.960, 0.866],
        "front_sprocket": 16,
        "rear_sprocket": 40,
        "chain_pitch": "530",
        "dry_mass_kg": 154.0,
        "wheelbase_mm": 1425.0,
        "front_tire_size": "110/80-18",
        "rear_tire_size": "130/80-18",
        "cd": 0.60,
        "frontal_area_m2": 0.48,
    },
    source_name="spec_sheet",
)

SUZUKI_GT750_1975 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "GT750 'Water Buffalo'",
        "model_code": "GT750",
        "year_from": 1971,
        "year_to": 1977,
        "category": "sport",
        "displacement_cc": 738.0,
        "bore_mm": 70.0,
        "stroke_mm": 64.0,
        "compression_ratio": 6.7,
        "cylinders": 3,  # inline-triple
        "peak_power_hp": 70.0,
        "peak_power_rpm": 6500,
        "peak_torque_nm": 78.0,
        "peak_torque_rpm": 5500,
        "fuel_system": "carb",
        "cooling": "liquid",
        "valve_config": "2T_piston",
        "stroke_type": 2,
        "tuned_rpm": 6500,
        "expansion_chamber": True,
        "reed_valve": False,
        "powervalve": False,
        "gears": 5,
        "gear_ratios": [2.437, 1.571, 1.187, 0.961, 0.821],
        "front_sprocket": 16,
        "rear_sprocket": 41,
        "chain_pitch": "530",
        "dry_mass_kg": 230.0,
        "wheelbase_mm": 1470.0,
        "front_tire_size": "3.25-19",
        "rear_tire_size": "4.00-18",
        "cd": 0.65,
        "frontal_area_m2": 0.53,
    },
    source_name="spec_sheet",
)

KAWASAKI_KR1S_1990 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "KR-1S",
        "model_code": "KR250C",
        "year_from": 1990,
        "year_to": 1992,
        "category": "sport",
        "displacement_cc": 249.0,
        "bore_mm": 56.0,
        "stroke_mm": 50.6,
        "compression_ratio": 7.4,
        "cylinders": 2,  # parallel-twin (not V-twin)
        "peak_power_hp": 55.0,  # full-power; UK spec
        "peak_power_rpm": 10500,
        "peak_torque_nm": 38.0,
        "peak_torque_rpm": 9500,
        "fuel_system": "carb",
        "cooling": "liquid",
        "valve_config": "2T_reed",
        "stroke_type": 2,
        "tuned_rpm": 10500,
        "expansion_chamber": True,
        "reed_valve": True,
        "powervalve": True,  # KIPS
        "gears": 6,
        "gear_ratios": [2.571, 1.777, 1.388, 1.125, 0.961, 0.851],
        "front_sprocket": 14,
        "rear_sprocket": 42,
        "chain_pitch": "520",
        "dry_mass_kg": 128.0,
        "wheelbase_mm": 1375.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "140/60-17",
        "cd": 0.58,
        "frontal_area_m2": 0.45,
    },
    source_name="spec_sheet",
)

KAWASAKI_H2_MACH_IV_1973 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "750 H2 Mach IV",
        "model_code": "H2",
        "year_from": 1972,
        "year_to": 1975,
        "category": "sport",
        "displacement_cc": 748.0,
        "bore_mm": 71.0,
        "stroke_mm": 63.0,
        "compression_ratio": 6.8,
        "cylinders": 3,  # inline-triple
        "peak_power_hp": 74.0,
        "peak_power_rpm": 6800,
        "peak_torque_nm": 78.0,
        "peak_torque_rpm": 6500,
        "fuel_system": "carb",
        "cooling": "air",
        "valve_config": "2T_piston",
        "stroke_type": 2,
        "tuned_rpm": 6800,
        "expansion_chamber": True,
        "reed_valve": False,
        "powervalve": False,
        "gears": 5,
        "gear_ratios": [2.352, 1.631, 1.210, 0.961, 0.791],
        # 2026-10 epoch round 2: no primary was set (Tier-2 1.9 -> overall
        # 1st 11.6:1, 5th 3.9:1). Period road-test OVERALL ratios
        # (motorcyclespecs H2 750 Mach IV —
        # https://www.motorcyclespecs.co.za/model/kawasaki/kawasaki_h2.htm):
        # 1st 12.75 2nd 8.64 3rd 6.53 4th 5.42 5th 4.76:1. primary = 12.75 /
        # (2.352 x 39/15) = 2.085 reproduces 1st-3rd within 2.5 % (12.75 /
        # 8.84 / 6.56); 4th / 5th stay 4 % / 10 % taller than published (5.21
        # / 4.29) — the cassette's top two ratios are unverified (open).
        # Derived, not a published primary figure.
        "primary_ratio": 2.085,
        "front_sprocket": 15,
        "rear_sprocket": 39,
        "chain_pitch": "530",
        "dry_mass_kg": 192.0,
        "wheelbase_mm": 1410.0,
        "front_tire_size": "3.25-19",
        "rear_tire_size": "4.00-18",
        "cd": 0.66,
        "frontal_area_m2": 0.52,
    },
    source_name="spec_sheet",
)

HONDA_NSR250R_MC21_1991 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "NSR250R SP",
        "model_code": "MC21",
        "year_from": 1990,
        "year_to": 1993,
        "category": "sport",
        "displacement_cc": 249.0,
        "bore_mm": 54.0,
        "stroke_mm": 54.5,
        "compression_ratio": 7.4,
        "cylinders": 2,  # V-twin
        "peak_power_hp": 45.0,  # Japan 45 HP limit; de-restricted ~65 HP
        "peak_power_rpm": 9500,
        "peak_torque_nm": 38.0,
        "peak_torque_rpm": 8500,
        "fuel_system": "carb",
        "cooling": "liquid",
        "valve_config": "2T_reed",
        "stroke_type": 2,
        "tuned_rpm": 9500,
        "expansion_chamber": True,
        "reed_valve": True,
        "powervalve": True,  # HPP (Honda Power Port / RC Valve)
        "gears": 6,
        "gear_ratios": [2.533, 1.684, 1.318, 1.095, 0.956, 0.863],
        "front_sprocket": 15,
        "rear_sprocket": 41,
        "chain_pitch": "520",
        "dry_mass_kg": 139.0,
        "wheelbase_mm": 1340.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "150/60-17",
        "cd": 0.58,
        "frontal_area_m2": 0.45,
    },
    source_name="spec_sheet",
)

APRILIA_RS250_1998 = spec_from_dict(
    {
        "manufacturer": "Aprilia",
        "model_name": "RS250",
        "model_code": "LDA",
        "year_from": 1995,
        "year_to": 2002,
        "category": "sport",
        "displacement_cc": 249.0,
        "bore_mm": 56.0,
        "stroke_mm": 50.6,
        "compression_ratio": 7.5,
        "cylinders": 2,  # V-twin — uses Suzuki RGV250 engine
        "peak_power_hp": 70.0,  # Italian/UK full-power spec
        "peak_power_rpm": 11000,
        "peak_torque_nm": 45.0,
        "peak_torque_rpm": 10000,
        "fuel_system": "carb",
        "cooling": "liquid",
        "valve_config": "2T_reed",
        "stroke_type": 2,
        "tuned_rpm": 11000,
        "expansion_chamber": True,
        "reed_valve": True,
        "powervalve": True,  # AETC (Suzuki-supplied RGV250 engine)
        "gears": 6,
        "gear_ratios": [2.250, 1.588, 1.238, 1.045, 0.913, 0.821],
        "front_sprocket": 14,
        "rear_sprocket": 42,
        "chain_pitch": "520",
        # Kerb weight: MOTORRAD (motorradonline.de) road test 'Test Aprilia RS
        # 250 - Apriliafrische', 25.02.1998 prints "die vollgetankt 162
        # Kilogramm leichte RS 250". Replaces the 140 kg this entry stored as
        # dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 162.0,
        "wheelbase_mm": 1360.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "150/60-17",
        "cd": 0.58,
        "frontal_area_m2": 0.45,
    },
    source_name="spec_sheet",
)

APRILIA_RS125_2006 = spec_from_dict(
    {
        "manufacturer": "Aprilia",
        "model_name": "RS125",
        "model_code": "RM",
        "year_from": 1995,
        "year_to": 2012,
        "category": "sport",
        "displacement_cc": 124.0,
        "bore_mm": 54.0,
        "stroke_mm": 54.4,
        "compression_ratio": 7.8,  # corrected; measured ~12.5:1
        "cylinders": 1,
        "peak_power_hp": 33.0,  # unrestricted; UK A1-restricted to 14.8 HP
        "peak_power_rpm": 11000,
        "peak_torque_nm": 22.0,
        "peak_torque_rpm": 10000,
        "fuel_system": "carb",
        "cooling": "liquid",
        "valve_config": "2T_reed",
        "stroke_type": 2,
        "tuned_rpm": 11000,
        "expansion_chamber": True,
        "reed_valve": True,
        "powervalve": True,  # Rotax RAVE powervalve
        "gears": 6,
        "gear_ratios": [2.500, 1.750, 1.333, 1.090, 0.928, 0.821],
        "front_sprocket": 16,
        "rear_sprocket": 40,
        "chain_pitch": "520",
        # Kerb weight: MOTORRAD (motorradonline.de) test 'Test Aprilia RS 125 -
        # Gross in Form', 12.04.2006, technical data block prints "Gewicht
        # vollgetankt* 141 kg, Zuladung* 176 kg, Tankinhalt/Reserve 14,0/3,5
        # Liter.". Replaces the 118 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 141.0,
        "wheelbase_mm": 1345.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "150/60-17",
        "cd": 0.58,
        "frontal_area_m2": 0.44,
    },
    source_name="spec_sheet",
)

KTM_300_EXC_2020 = spec_from_dict(
    {
        "manufacturer": "KTM",
        "model_name": "300 EXC TPI",
        "model_code": "300 EXC",
        "year_from": 2018,
        "year_to": 2024,
        "category": "adventure",
        "displacement_cc": 293.0,
        "bore_mm": 72.0,
        "stroke_mm": 72.0,
        "compression_ratio": 7.6,
        "cylinders": 1,
        "peak_power_hp": 48.0,
        "peak_power_rpm": 8000,
        "peak_torque_nm": 44.0,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",  # TPI = Transfer Port Injection (from 2018)
        "cooling": "liquid",
        "valve_config": "2T_reed",
        "stroke_type": 2,
        "tuned_rpm": 8000,
        "expansion_chamber": True,
        "reed_valve": True,
        "powervalve": True,  # KTM mechanical powervalve
        "gears": 6,
        "gear_ratios": [2.285, 1.777, 1.411, 1.125, 0.961, 0.826],
        "front_sprocket": 14,
        "rear_sprocket": 50,
        "chain_pitch": "520",
        "dry_mass_kg": 104.0,
        "wheelbase_mm": 1482.0,
        "front_tire_size": "90/90-21",
        "rear_tire_size": "140/80-18",
        "cd": 0.82,
        "frontal_area_m2": 0.55,
    },
    source_name="spec_sheet",
)

KTM_250_SX_2022 = spec_from_dict(
    {
        "manufacturer": "KTM",
        "model_name": "250 SX",
        "model_code": "250 SX",
        "year_from": 2020,
        "year_to": 2024,
        "category": "adventure",
        "displacement_cc": 249.0,
        "bore_mm": 66.4,
        "stroke_mm": 72.0,
        "compression_ratio": 7.5,
        "cylinders": 1,
        "peak_power_hp": 48.0,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 42.0,
        "peak_torque_rpm": 7500,
        "fuel_system": "carb",
        "cooling": "liquid",
        "valve_config": "2T_reed",
        "stroke_type": 2,
        "tuned_rpm": 8500,
        "expansion_chamber": True,
        "reed_valve": True,
        "powervalve": True,
        "gears": 5,  # motocross 5-speed
        "gear_ratios": [2.090, 1.555, 1.263, 1.045, 0.913],
        "front_sprocket": 14,
        "rear_sprocket": 50,
        "chain_pitch": "520",
        "dry_mass_kg": 94.5,
        "wheelbase_mm": 1485.0,
        "front_tire_size": "80/100-21",
        "rear_tire_size": "110/90-19",
        "cd": 0.82,
        "frontal_area_m2": 0.55,
    },
    source_name="spec_sheet",
)

HONDA_CR500R_1996 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CR500R",
        "model_code": "CR500R",
        "year_from": 1989,
        "year_to": 2001,
        "category": "adventure",
        "displacement_cc": 491.0,
        "bore_mm": 89.0,
        "stroke_mm": 79.0,
        "compression_ratio": 6.9,
        "cylinders": 1,
        "peak_power_hp": 65.0,
        "peak_power_rpm": 7000,
        "peak_torque_nm": 66.0,
        "peak_torque_rpm": 6000,
        "fuel_system": "carb",
        "cooling": "liquid",
        "valve_config": "2T_reed",
        "stroke_type": 2,
        "tuned_rpm": 7000,
        "expansion_chamber": True,
        "reed_valve": True,
        "powervalve": True,  # ATAC (Auto-controlled Torque Amplification Chamber)
        "gears": 5,
        "gear_ratios": [2.153, 1.625, 1.272, 1.047, 0.886],
        "front_sprocket": 14,
        "rear_sprocket": 51,
        "chain_pitch": "520",
        "dry_mass_kg": 102.0,
        "wheelbase_mm": 1480.0,
        "front_tire_size": "80/100-21",
        "rear_tire_size": "110/90-19",
        "cd": 0.82,
        "frontal_area_m2": 0.55,
    },
    source_name="spec_sheet",
)

YEZDI_250_CLASSIC_1990 = spec_from_dict(
    {
        "manufacturer": "Yezdi",
        "model_name": "250 Classic",
        "model_code": "250 CL",
        "year_from": 1978,
        "year_to": 1996,
        "category": "naked",
        "displacement_cc": 246.0,
        "bore_mm": 58.0,
        "stroke_mm": 65.0,  # within 30-120 bound
        "compression_ratio": 6.4,  # just below lower 6.0 bound; set to 6.5
        # 2026-12 geometry pass: cylinders was 2 and power 17 hp / 22 Nm. The Yezdi
        # Classic is a 250 cc single-cylinder two-stroke (twin exhaust pipes, one
        # cylinder) of 13 bhp and 20 Nm (CarToq "10 forgotten Jawa & Yezdi
        # motorcycles"; maxabout Yezdi Classic 250: 1 cylinder, 13 bhp, 2 kgm). The
        # rpm figures are kept: maxabout prints two different ones. Bore and stroke
        # (58 x 65 mm, the 350 twin's) are unsourced; see scripts/check_engine_geometry.py.
        "cylinders": 1,
        "peak_power_hp": 13.0,
        "peak_power_rpm": 5500,
        "peak_torque_nm": 20.0,
        "peak_torque_rpm": 4750,
        "fuel_system": "carb",
        "cooling": "air",
        "valve_config": "2T_piston",
        "stroke_type": 2,
        "tuned_rpm": 5500,
        "expansion_chamber": False,  # stock Yezdi has no tuned pipe; off-pipe always
        "reed_valve": False,
        "powervalve": False,
        "gears": 4,
        "gear_ratios": [2.833, 1.823, 1.315, 1.000],
        "front_sprocket": 15,
        "rear_sprocket": 50,
        "chain_pitch": "520",
        "dry_mass_kg": 148.0,
        "wheelbase_mm": 1320.0,
        "front_tire_size": "3.25-18",
        "rear_tire_size": "3.25-18",
        "cd": 0.72,
        "frontal_area_m2": 0.54,
    },
    source_name="spec_sheet",
)

# ────────────────────────────────────────────────────────
# Catalogue: all known bikes as a list for batch import
# ────────────────────────────────────────────────────────

# ── WS-A Additions: April 27, 2026 ── 45 new bikes across recent flagships, Indian market, and vintage icons
# Recent 2024-2026 Flagships (14 bikes)
HONDA_CBR1000RR_R_FIREBLADE_SP_2024 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CBR1000RR-R Fireblade SP",
        "model_code": "8BL",
        "year_from": 2024,
        "year_to": 2025,
        "category": "sport",
        "displacement_cc": 999,
        "bore_mm": 81.0,
        "stroke_mm": 48.4,
        "compression_ratio": 13.0,
        "cylinders": 4,
        # 2026-12 litre-sport 195+ audit: was 215 hp @ 14,500, torque @ 12,500 (the 2020
        # rpm). The 2024 update moved both peaks 500 rpm down: 160 kW @ 14,000, 113 Nm @
        # 12,000 (MCNews ?p=453506; Honda UK Fireblade SP spec '160kW/14,000rpm',
        # '113Nm/12,000rpm'). 160 kW = 214.6 hp.
        "peak_power_hp": 214.6,
        "peak_power_rpm": 14000,
        "peak_torque_nm": 113.0,
        "peak_torque_rpm": 12000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.461, 1.928, 1.571, 1.310, 1.138, 1.000],
        "front_sprocket": 17,
        "rear_sprocket": 43,
        "chain_pitch": "530",
        # EPOCH 2026-11-10: 201 kg is Honda's published KERB figure; it was stored
        # as dry mass (double-counting fluids). Recorded as wet; the importer
        # derives dry = wet less its fluid payload.
        "wet_mass_kg": 201.0,
        "wheelbase_mm": 1455.0,  # Honda UK 2024 SP specification (was 1405)
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.58,
        "frontal_area_m2": 0.45,
    },
    source_name="spec_sheet",
)

# ── Ducati Panigale V4 (2025-2026, sixth generation) ────────────────────────
# 2026-12 data audit: every drivetrain and mass value below was re-checked
# against the published spec; the previous entry carried unsourced gearing
# (17/42, a cassette that is not Ducati's), a 198 kg "dry" mass, a 1408 mm
# wheelbase and a 190/50 rear tyre, none of which match the 2025 bike.
# Sources:
#   - motorcyclespecs.co.za "Ducati Panigale V4 / V4S 2025": 1103 cc, 81 x
#     53.5 mm, 14.0:1, 158.9 kW (216 hp) @ 13,500 rpm, 120.9 Nm @ 11,250 rpm;
#     gearbox 36/15, 34/17, 33/19, 32/21, 30/22, 27/22; primary 1.80:1;
#     520 chain F16 / R41; wheelbase 1485 mm; 120/70 ZR17 / 200/60 ZR17;
#     "Curb weight without fuel" 191 kg (V4) / 187 kg (V4 S)
#   - Cycle News "2025 Ducati Panigale V4 and V4 S First Look and Specs"
#     (Jul 2024): same weights, 17-litre aluminium tank, 216 hp (209 hp US)
DUCATI_PANIGALE_V4_2025 = spec_from_dict(
    {
        "manufacturer": "Ducati",
        "model_name": "Panigale V4",
        "year_from": 2025,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 1103,
        "bore_mm": 81.0,
        "stroke_mm": 53.5,
        "compression_ratio": 14.0,
        "cylinders": 4,
        # 2026-12 power-unit pass: was 216. Ducati's 216 hp is metric: 158.9 kW (entry's
        # figure; Cycle News 2025 first look prints 216 hp non-US) = 213.1 hp.
        "peak_power_hp": 213.1,
        "peak_power_rpm": 13500,
        "peak_torque_nm": 120.9,
        "peak_torque_rpm": 11250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # 36/15, 34/17, 33/19, 32/21, 30/22, 27/22
        "gear_ratios": [2.4, 2.0, 1.737, 1.524, 1.364, 1.227],
        "primary_ratio": 1.8,
        "front_sprocket": 16,
        "rear_sprocket": 41,
        "chain_pitch": "520",
        # Base V4: 191 kg without fuel + 17 L x 0.74 kg/L = 203.6 kg kerb.
        "wet_mass_kg": 203.6,
        "fuel_capacity_l": 17.0,
        "wheelbase_mm": 1485.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/60ZR17",
        "cd": 0.61,
        "frontal_area_m2": 0.46,
    },
    source_name="spec_sheet",
)

DUCATI_STREETFIGHTER_V4S_2024 = spec_from_dict(
    {
        "manufacturer": "Ducati",
        "model_name": "Streetfighter V4S",
        "year_from": 2024,
        "year_to": 2025,
        "category": "naked",
        "displacement_cc": 1103,
        "bore_mm": 81.0,
        "stroke_mm": 53.5,
        "compression_ratio": 14.0,
        "cylinders": 4,
        # 2026-12 litre-sport 195+ audit: was 208 (Ducati's 208 CV). 153 kW @ 13,000
        # rpm, 123 Nm @ 9,500 (MCNews ?p=403515; moto-data SF V4 S 2023 the same). 153
        # kW = 205.2 hp.
        "peak_power_hp": 205.2,
        "peak_power_rpm": 13000,
        "peak_torque_nm": 123.0,
        "peak_torque_rpm": 9500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.357, 1.894, 1.531, 1.286, 1.118, 0.981],
        "front_sprocket": 17,
        "rear_sprocket": 42,
        "chain_pitch": "525",
        # Kerb weight: Motorcycle.com spec database, 2024 Ducati Streetfighter
        # V4 S prints "Wet Weight (lbs/kg) 434 / 197.5". Replaces the 198 kg
        # this entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 197.5,
        "wheelbase_mm": 1418.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.75,
        "frontal_area_m2": 0.48,
    },
    source_name="spec_sheet",
)

YAMAHA_YZF_R9_2025 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "YZF-R9",
        "year_from": 2025,
        "year_to": 2025,
        "category": "sport",
        "displacement_cc": 889,
        "bore_mm": 78.0,
        # 2026-12 engine-platform pass: stroke was 58.6 (the 847 cc CP3's is 59.0). Yamaha prints
        # 78.0 x 62.1 mm (yamahamotorsports.com 25 YZF-R9 specs; young-machine.com JP sheet 78.0 x 62.0).
        "stroke_mm": 62.1,
        "compression_ratio": 13.2,
        "cylinders": 3,
        "rated_power": {
            "kw": 87.5,
            "reads": [
                "motorcyclespecs R9 2025: '117.4 hp / 119PS / 87.5 kW @ 10000 rpm'",
                "Bennetts BikeSocial R9 2025 review spec table: '117.3bhp (87.5kW) @ 10,000rpm'",
            ],
        },
        "peak_power_hp": 117.3,
        # 2026-10 epoch: rpm points were 12,500 / 11,500 — 93 Nm @ 11,500
        # is 150 hp, 1.28x the rated power. Yamaha rating 87.5 kW (119 PS,
        # 117.4 hp) @ 10,000 rpm / 93 Nm @ 7,000 rpm (Wikipedia Yamaha YZF-R9
        # spec box; Rider Magazine 2025 R9 review "117 hp @ 10,000 / 69 lb-ft
        # @ 7,000") — the MT-09 CP3 figures.
        "peak_power_rpm": 10000,
        "peak_torque_nm": 93.0,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.583, 2.083, 1.684, 1.409, 1.207, 1.054],
        "front_sprocket": 17,
        "rear_sprocket": 43,
        "chain_pitch": "525",
        # Kerb weight: Yamaha Motor USA, 2025 YZF-R9 specifications page prints
        # "Wet Weight*** 430 lb". Replaces the 184 kg this entry stored as dry
        # mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 195.0,
        "wheelbase_mm": 1410.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.62,
        "frontal_area_m2": 0.44,
    },
    source_name="spec_sheet",
)

BMW_M1000RR_2025 = spec_from_dict(
    {
        "manufacturer": "BMW",
        "model_name": "M 1000 RR",
        "year_from": 2025,
        "year_to": 2025,
        "category": "sport",
        "displacement_cc": 998,
        "bore_mm": 80.0,
        "stroke_mm": 49.7,
        "compression_ratio": 13.5,
        "cylinders": 4,
        # 2026-12 litre-sport 195+ audit: was 212 hp / torque @ 12,500 (the 2021 figure
        # and an rpm no source prints). BMW Motorrad AU/UK technical data '160 kW (218
        # hp) at 14,500 rpm', '113 Nm at 11,100 rpm'; motorcyclespecs and moto-data 160
        # kW @ 14,500, 113 Nm @ 11,000. 160 kW = 214.6 hp; torque rpm per BMW.
        "peak_power_hp": 214.6,
        "peak_power_rpm": 14500,
        "peak_torque_nm": 113.0,
        "peak_torque_rpm": 11100,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.529, 1.968, 1.546, 1.262, 1.071, 0.927],
        "front_sprocket": 17,
        "rear_sprocket": 43,
        "chain_pitch": "530",
        # Kerb weight: BMW Motorrad UK, M 1000 RR data and equipment (current
        # 2025 model, 218 hp, Winglets 3.0) prints "Unladen weight, road ready,
        # fully fuelled 194 kg 1)" plus 1.2 kg of fuel to fill the 16.5 L tank.
        # Replaces the 207 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 195.2,
        "wheelbase_mm": 1420.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.59,
        "frontal_area_m2": 0.46,
    },
    source_name="spec_sheet",
)

APRILIA_RS660_FACTORY_2025 = spec_from_dict(
    {
        "manufacturer": "Aprilia",
        "model_name": "RS 660 Factory",
        "year_from": 2025,
        "year_to": 2025,
        "category": "sport",
        "displacement_cc": 659,
        "bore_mm": 81.0,
        "stroke_mm": 63.9,
        "compression_ratio": 11.5,
        "cylinders": 2,
        "peak_power_hp": 105.0,
        "peak_power_rpm": 10500,
        "peak_torque_nm": 70.0,
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.727, 2.000, 1.421, 1.069, 0.852, 0.695],
        "front_sprocket": 17,
        "rear_sprocket": 46,
        "chain_pitch": "520",
        # Kerb weight: Motorcycle.com spec database, 2025 Aprilia RS 660
        # Factory prints "Wet Weight (lbs/kg) 403.4 / 183". Replaces the 190 kg
        # this entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 183.0,
        "wheelbase_mm": 1380.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.72,
        "frontal_area_m2": 0.40,
    },
    source_name="spec_sheet",
)

KTM_990_RC_R_2025 = spec_from_dict(
    {
        "manufacturer": "KTM",
        "model_name": "990 RC R",
        "year_from": 2025,
        "year_to": 2025,
        # 2026-12-10: the row carried 889 cc / 121 hp / 99 Nm figures and a
        # naked category; the 990 RC R is KTM's 947 cc supersport. KTM's own
        # 990 RC R technical-specifications page prints "947 cm³",
        # "127.84 PS" (126.1 hp) and "103 Nm"
        # (https://www.ktm.com/en-us/models/supersport/2026-ktm-990-rc-r/technical-specifications.html).
        # Bore x stroke 92.5 x 70.4 mm and 126 bhp @ 10,300 rpm from the
        # Bennetts BikeSocial 2025 technical review spec table; KTM prints no
        # torque rpm, so the row's 7100 is kept.
        "category": "sport",
        "displacement_cc": 947,
        "bore_mm": 92.5,
        "stroke_mm": 70.4,
        "compression_ratio": 10.5,
        "cylinders": 2,
        # Motorrad & Reisen rates 9,500 rpm and 103 Nm at 6,750 rpm (its 2026 block
        # prints 130 PS / 95.7 kW); the stored 10,300 / 7,100 rpm are left for the
        # rated-rpm pass.
        "rated_power": {
            "kw": 94.0,
            "reads": [
                "KTM 2026 990 RC R technical specifications (ktm.com, en-CA): 'Power 127.84 PS' (= 94.0 kW)",
                "Motorrad & Reisen 990 RC R 2027: '127,8 PS ( 94 kW ) bei 9.500 U/min'",
            ],
        },
        "peak_power_hp": 126.1,
        "peak_power_rpm": 10300,
        "peak_torque_nm": 103.0,
        "peak_torque_rpm": 7100,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [3.055, 2.222, 1.632, 1.313, 1.125, 1.000],
        "front_sprocket": 17,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        "dry_mass_kg": 189.0,
        "wheelbase_mm": 1430.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.78,
        "frontal_area_m2": 0.50,
    },
    source_name="spec_sheet",
)

KAWASAKI_ZX6R_2024 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "ZX-6R",
        "year_from": 2024,
        "year_to": 2025,
        "category": "sport",
        "displacement_cc": 636,
        # 2026-12 geometry pass: was 74.0 x 73.2 mm, which gives 1,259 cc. The 636 cc
        # engine is 67.0 x 45.1 mm (motorcyclespecs Kawasaki ZX-6R 2024; Cycle News
        # 2024 ZX-6R review spec table).
        "bore_mm": 67.0,
        "stroke_mm": 45.1,
        "compression_ratio": 12.8,
        "cylinders": 4,
        "rated_power": {
            "kw": 91.0,
            "reads": [
                "Kawasaki UK Ninja ZX-6R (2025 page, 2024-on engine): 'Maximum power 91.0 kW {124 PS} / 13,000 rpm'; with RAM air '95.2 kW {129 PS}'",
                "Bennetts BikeSocial 2024 ZX-6R review spec table: '122bhp (91KW) @ 13,000rpm'",
            ],
        },
        "peak_power_hp": 122.0,
        "peak_power_rpm": 13500,
        "peak_torque_nm": 71.8,
        "peak_torque_rpm": 11500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.846, 2.136, 1.636, 1.306, 1.088, 0.933],
        "front_sprocket": 17,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # 2026-12 data audit: the 140.0 kg previously stored as dry mass had
        # no source. Published kerb (wet, full tank) weight:
        # Kawasaki US 2024 Ninja ZX-6R spec sheet: "Curb Weight 432.2 lb (non-ABS)" (196.0 kg). The old 140 kg had no source and was below even the dry weight.
        "wet_mass_kg": 196.0,
        "wheelbase_mm": 1370.0,
        "front_tire_size": "120/65ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.68,
        "frontal_area_m2": 0.38,
    },
    source_name="spec_sheet",
)

KAWASAKI_Z_H2_SE_2024 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Z H2 SE",
        "year_from": 2024,
        "year_to": 2025,
        "category": "sport",
        "displacement_cc": 998,
        "bore_mm": 77.0,
        "stroke_mm": 53.4,
        "compression_ratio": 10.8,
        "cylinders": 4,
        "peak_power_hp": 197.3,
        "peak_power_rpm": 11000,
        "peak_torque_nm": 137.0,
        "peak_torque_rpm": 8500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.421, 1.909, 1.533, 1.275, 1.105, 0.966],
        "front_sprocket": 17,
        "rear_sprocket": 43,
        "chain_pitch": "530",
        # 2026-12 kerb-weight fix: the 239 kg previously stored as dry mass is the
        # published kerb figure. Source: Kawasaki Motors Corp. USA spec sheet, 2024 Z H2
        # SE ABS "Curb Weight 531.4 lb*"
        # (https://kawasaki.com/en-us/products/ProductSpecSheetPDF/2024-z-h2-se-abs).
        # 531.4 lb = 241 kg; Kawasaki's curb weight includes all fluids and a full tank.
        "wet_mass_kg": 241.0,
        "wheelbase_mm": 1400.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/50ZR17",
        "cd": 0.62,
        "frontal_area_m2": 0.48,
    },
    source_name="spec_sheet",
)

SUZUKI_HAYABUSA_25TH_ANNIVERSARY_2024 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "Hayabusa 25th Anniversary",
        "year_from": 2024,
        "year_to": 2024,
        "category": "sport",
        "displacement_cc": 1340,
        # 2026-12 data audit: bore/stroke, wheelbase and front tyre were not
        # the Gen3's (83 x 77 mm is 1,666 cc on four cylinders, and Suzuki
        # never fitted an 18-inch front). Set to the Gen3 spec the edition
        # shares: 81.0 x 65.0 mm, 1,480 mm wheelbase, 120/70ZR17 front
        # (suzukicycles.org GSX1300R Hayabusa 3; globalsuzuki.com 2021 launch).
        "bore_mm": 81.0,
        "stroke_mm": 65.0,
        "compression_ratio": 12.5,
        "cylinders": 4,
        # 2026-12 data audit: the 25th Anniversary is a Gen3 livery/trim
        # edition with the unchanged engine, 140 kW (187.7 hp) @ 9,700 rpm
        # (suzukicycles.org GSX1300R Hayabusa 3). The old 199 hp had no
        # source and put the bike in a different physics class from the
        # identical base Gen3.
        "peak_power_hp": 187.7,
        "peak_power_rpm": 9700,
        "peak_torque_nm": 150.0,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Gen3 platform — identical box to the base Gen3 Hayabusa (2026-08-08
        # fix; the previous cassette was not a Suzuki box): 34/13..24/23,
        # primary 83/52 = 1.596, final 18/43 = 2.389.
        "gear_ratios": [2.615, 1.937, 1.526, 1.285, 1.136, 1.043],
        "primary_ratio": 1.596,
        "front_sprocket": 18,
        "rear_sprocket": 43,
        "chain_pitch": "530",
        # 2026-12 data audit: the 221.0 kg previously stored as dry mass had
        # no source. Published kerb (wet, full tank) weight:
        # Gen3 Hayabusa, "Curb Weight 264 kg" (suzukicycles.org GSX1300R Hayabusa 3, 2021-2024 listings).
        "wet_mass_kg": 264.0,
        "wheelbase_mm": 1480.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.60,
        "frontal_area_m2": 0.50,
        # 299 km/h limiter — Gen3 platform (scripts/topspeed_sweep.py July-13
        # note: 25th Anniversary "312.1" scrape figure REJECTED, Gen3 is
        # 299-limited like the existing Hayabusa rows)
        "speed_limiter_kmh": 299.0,
    },
    source_name="spec_sheet",
)

TRIUMPH_DAYTONA_660_2024 = spec_from_dict(
    {
        "manufacturer": "Triumph",
        "model_name": "Daytona 660",
        "year_from": 2024,
        "year_to": 2025,
        "category": "sport",
        # Engine figures from Triumph's specification pages for the Daytona
        # 660 (triumphmotorcycles.com and triumphmotorcycles.co.uk, read
        # separately, 15 Dec 2026): 660 cc, bore 74.04 mm, stroke 51.1 mm,
        # compression 12.05:1, "70 kW (95PS) at 11,250 rpm", "69 Nm @ 8,250
        # rpm", wheelbase 1425.6 mm. The entry carried another engine's bore
        # and stroke (88 x 59.4), 12.5:1, peak power at 10,250 rpm (the
        # Trident 660's), peak torque at 7,100 rpm and a 1,380 mm wheelbase.
        # Cycle World's Dynojet run (2025 dyno test: 85.1 hp at 11,330 rpm,
        # 44.7 lb-ft at 8,360 rpm) peaks where Triumph says.
        "displacement_cc": 660,
        "bore_mm": 74.04,
        "stroke_mm": 51.1,
        "compression_ratio": 12.05,
        "cylinders": 3,
        "rated_power": {
            "kw": 70.0,
            "reads": [
                "Triumph New Zealand Daytona 660 specification: 'Max Power EC 70 kW (95PS) at 11,250 rpm'",
                "Motorrad & Reisen Daytona 660 2024: '95 PS ( 69,9 kW ) bei 11.250 U/min'",
            ],
        },
        # 95 PS = 93.7 hp
        "peak_power_hp": 93.9,
        "peak_power_rpm": 11250,
        "peak_torque_nm": 69.0,
        "peak_torque_rpm": 8250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.533, 1.857, 1.423, 1.147, 0.966, 0.839],
        "front_sprocket": 17,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 189 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Triumph Motorcycles
        # USA "Wet Weight 443 lbs"
        # (https://www.triumphmotorcycles.com/motorcycles/sport/daytona-660/specification).
        # 443 lb = 200.9 kg.
        "wet_mass_kg": 200.9,
        "wheelbase_mm": 1425.6,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.73,
        "frontal_area_m2": 0.41,
    },
    source_name="spec_sheet",
)

MV_AGUSTA_SUPERVELOCE_1000_SERIE_ORO_2025 = spec_from_dict(
    {
        "manufacturer": "MV Agusta",
        "model_name": "Superveloce 1000 Serie Oro",
        "year_from": 2025,
        "year_to": 2025,
        "category": "sport",
        "displacement_cc": 998,
        "bore_mm": 79.0,
        "stroke_mm": 50.9,
        "compression_ratio": 13.0,
        # 2026-12 geometry pass: cylinders was 3 (79 x 50.9 mm x 3 = 749 cc). The 998 cc
        # engine is the inline four of the F4/Brutale 1000 RR. MV Agusta MY25
        # technical sheet: 153.0 kW (printed as 208 hp) @ 13,000 rpm, 116.5 Nm @
        # 11,000 rpm; motorcyclespecs Superveloce 1000 Serie Oro agrees. 208 is the
        # metric (CV) figure: 153.0 kW = 205.2 hp. Torque was 116 Nm @ 10,100.
        "cylinders": 4,
        "peak_power_hp": 205.2,
        "peak_power_rpm": 13000,
        "peak_torque_nm": 116.5,
        "peak_torque_rpm": 11000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.462, 1.846, 1.448, 1.177, 0.982, 0.837],
        "front_sprocket": 17,
        "rear_sprocket": 43,
        "chain_pitch": "525",
        # Kerb weight: MV Agusta technical sheet 'SUPERVELOCE 1000 SERIE ORO MY
        # 2024' (Italian), hosted by Moto.it price list prints "Massa in ordine
        # di marcia (senza carburante) 209 kg" plus 11.8 kg of fuel to fill the
        # 16 L tank. Replaces the 207 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 220.8,
        "wheelbase_mm": 1400.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.63,
        "frontal_area_m2": 0.45,
    },
    source_name="spec_sheet",
)

INDIAN_PURSUIT_DARK_HORSE_2024 = spec_from_dict(
    {
        "manufacturer": "Indian Motorcycle",
        "model_name": "Pursuit Dark Horse",
        "year_from": 2024,
        "year_to": 2025,
        "category": "cruiser",
        "displacement_cc": 1768,
        "bore_mm": 100.0,
        "stroke_mm": 113.0,
        "compression_ratio": 10.0,
        "cylinders": 2,
        "peak_power_hp": 122.0,
        "peak_power_rpm": 5400,
        "peak_torque_nm": 174.0,
        "peak_torque_rpm": 3800,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [3.333, 2.000, 1.400, 1.053, 0.857, 0.727],
        # 2026-10 epoch: was a 17/46 "530" CHAIN — the Pursuit (Challenger
        # platform) is BELT final drive, 2.379:1 (indianmotorcycle.in 2024
        # Pursuit Dark Horse spec "final drive 2.379:1"; motorcycle.com 2024
        # spec 2.38; totalmotorcycle "belt, 152 teeth"). 0/0 = the shaft/belt
        # sentinel; the importer resolves 2.379 from _SHAFT_BELT_FINAL_DRIVE.
        "front_sprocket": 0,
        "rear_sprocket": 0,
        "chain_pitch": "belt",
        # Kerb weight: Motorcycle.com spec database, 2024 Indian Pursuit Dark
        # Horse prints "Wet Weight (lbs/kg) 917 / 416". Replaces the 290 kg
        # this entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 416.0,
        "wheelbase_mm": 1660.0,
        "front_tire_size": "130/90B16",
        "rear_tire_size": "150/90B16",
        "cd": 0.88,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)

HUSQVARNA_NORDEN_901_EXPEDITION_2025 = spec_from_dict(
    {
        "manufacturer": "Husqvarna",
        "model_name": "Norden 901 Expedition",
        "year_from": 2025,
        "year_to": 2025,
        "category": "adventure",
        "displacement_cc": 889,
        # 2026-12 engine-platform pass: was 88.0 x 91.3. Husqvarna prints 90.7 x 68.8 mm
        # (husqvarna-motorcycles.com NZ 2024 Norden 901 Expedition technical details; 1000PS model
        # page). Read twice.
        "bore_mm": 90.7,
        "stroke_mm": 68.8,
        "compression_ratio": 10.5,
        "cylinders": 2,
        "peak_power_hp": 105.0,
        "peak_power_rpm": 8000,
        "peak_torque_nm": 92.0,
        "peak_torque_rpm": 6800,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [3.357, 2.438, 1.796, 1.398, 1.164, 1.000],
        "front_sprocket": 17,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # Kerb weight: Motorcycle.com, 2025 Husqvarna Norden 901 Expedition
        # new-model preview (Husqvarna claim) prints "Husqvarna claims a wet
        # weight of 473 pounds, not including fuel in the 5.0-gallon tank."
        # plus 14.1 kg of fuel to fill the 19 L tank. Replaces the 210 kg this
        # entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 228.6,
        "wheelbase_mm": 1520.0,
        "front_tire_size": "110/80R19",
        "rear_tire_size": "150/70R17",
        "cd": 0.82,
        "frontal_area_m2": 0.54,
    },
    source_name="spec_sheet",
)

# Indian-market gap-fill (14 bikes)
BAJAJ_PULSAR_N160_2023 = spec_from_dict(
    {
        "manufacturer": "Bajaj",
        "model_name": "Pulsar N160",
        "year_from": 2023,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 164.82,
        # 2026-12 geometry pass: was 62.0 x 66.0 mm, which gives 199 cc. BikeDekho
        # prints 58 x 62.38 mm, whose product is the 164.82 cc that Bajaj (bajajauto.com
        # Pulsar N160) and 91wheels print, to 0.01 cc.
        "bore_mm": 58.0,
        "stroke_mm": 62.38,
        "compression_ratio": 9.8,
        "cylinders": 1,
        "peak_power_hp": 16.2,
        "peak_power_rpm": 8000,
        "peak_torque_nm": 14.8,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [3.286, 2.142, 1.600, 1.300, 1.058],
        "front_sprocket": 17,
        "rear_sprocket": 46,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 145 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: BikeDekho Pulsar
        # N160 specifications page "Kerb Weight | 151 kg"
        # (https://bikedekho.com/bajaj/pulsar-n160/specifications).
        "wet_mass_kg": 151.0,
        "wheelbase_mm": 1330.0,
        "front_tire_size": "110/70R17",
        "rear_tire_size": "140/70R17",
        "cd": 0.75,
        "frontal_area_m2": 0.36,
    },
    source_name="spec_sheet",
)

BAJAJ_PULSAR_P150_2023 = spec_from_dict(
    {
        "manufacturer": "Bajaj",
        "model_name": "Pulsar P150",
        "year_from": 2023,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 149,
        "bore_mm": 62.0,
        "stroke_mm": 49.0,
        "compression_ratio": 9.6,
        "cylinders": 1,
        "peak_power_hp": 14.0,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 13.5,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [3.455, 2.272, 1.600, 1.200, 0.974],
        "front_sprocket": 16,
        "rear_sprocket": 48,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: the 139 kg previously stored as dry mass is the
        # published kerb figure. Source: Bajaj Auto press release, 22 Nov 2022 launch of
        # the Pulsar P150 "Kerb weight 140 kg (Pulsar 150 SD - Single Seat)"
        # (https://www.bajajauto.com/news-media/press-releases/bajaj-auto-launches-the-all-new-pulsar-p150-re-imagined-and-re-engineered).
        # The twin-disc split-seat variant is 141 kg.
        "wet_mass_kg": 140.0,
        "wheelbase_mm": 1320.0,
        "front_tire_size": "110/70R17",
        "rear_tire_size": "130/70R17",
        "cd": 0.76,
        "frontal_area_m2": 0.35,
    },
    source_name="spec_sheet",
)

# EPOCH 2026-11-10 (duplicate adjudication): the 2022-2024 Raider 125 entry (52.5 x 57 mm, 1300 mm
# wheelbase, 110/70 + 130/70 radials - none of which match TVS's specification) was removed;
# TVS_RAIDER_125_2021 in known_bikes_extended.py is the single row.


TVS_APACHE_RTR_310_2024 = spec_from_dict(
    {
        "manufacturer": "TVS",
        "model_name": "Apache RTR 310",
        "year_from": 2024,
        "year_to": 2025,
        "category": "sport",
        "displacement_cc": 313,
        "bore_mm": 72.0,
        "stroke_mm": 76.8,
        "compression_ratio": 11.0,
        "cylinders": 1,
        "peak_power_hp": 35.2,
        "peak_power_rpm": 9100,
        "peak_torque_nm": 27.9,
        "peak_torque_rpm": 6100,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",
        "gears": 6,
        "gear_ratios": [3.142, 2.230, 1.636, 1.286, 1.048, 0.875],
        "front_sprocket": 17,
        "rear_sprocket": 42,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 176 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Autocar India spec
        # page, TVS Apache RTR 310 (2026) "Kerb Weight 169 kg"
        # (https://www.autocarindia.com/bikes/tvs/apache-rtr-310/specifications).
        # Current-model page.
        "wet_mass_kg": 169.0,
        "wheelbase_mm": 1330.0,
        "front_tire_size": "110/70R17",
        "rear_tire_size": "140/70R17",
        "cd": 0.70,
        "frontal_area_m2": 0.38,
    },
    source_name="spec_sheet",
)

# ── Hero Karizma XMR 250 (2024-2025) — REMOVED 2026-12-01 ───────────────────
# This entry was removed: not on sale. Hero showed the bike in 2024,
# but it had not gone on sale as of October 2026. Re-add it from Hero's
# published specification once it does.
# Removed with the other entries that have no real bike behind them, on the
# owner's decision of 2026-12-01 (see reports/kerb_weights_2026_12.md);
# scripts/patch_2026_12_01_remove_phantoms.py removes the database row.

ROYAL_ENFIELD_CLASSIC_350_HALCYON_2024 = spec_from_dict(
    {
        "manufacturer": "Royal Enfield",
        "model_name": "Classic 350 Halcyon",
        "year_from": 2024,
        "year_to": 2025,
        "category": "cruiser",
        "displacement_cc": 349,
        "bore_mm": 78.0,
        "stroke_mm": 72.0,
        "compression_ratio": 9.2,
        "cylinders": 1,
        "peak_power_hp": 20.0,
        "peak_power_rpm": 6100,
        "peak_torque_nm": 28.0,
        "peak_torque_rpm": 4000,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [4.133, 2.435, 1.818, 1.280, 0.974],
        "front_sprocket": 14,
        "rear_sprocket": 48,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 202 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Royal Enfield India
        # Classic 350 technical specifications (PDF) "KERB WEIGHT 195 KG (WITH 90% FUEL
        # & OIL)"
        # (https://www.royalenfield.com/content/dam/open-pdf/royal-enfield-classic-350-technical-speifications-india.pdf).
        # General Classic 350 sheet (2025); Halcyon is a Classic 350 trim and is not
        # named separately.
        "wet_mass_kg": 195.0,
        "wheelbase_mm": 1400.0,
        "front_tire_size": "100/90-19",
        "rear_tire_size": "130/90-16",
        "cd": 0.84,
        "frontal_area_m2": 0.42,
    },
    source_name="spec_sheet",
)

ROYAL_ENFIELD_BEAR_650_2024 = spec_from_dict(
    {
        "manufacturer": "Royal Enfield",
        "model_name": "Bear 650",
        "year_from": 2024,
        "year_to": 2025,
        "category": "adventure",
        "displacement_cc": 648,
        # 2026-12 geometry pass: was 88.0 x 105.8 mm, which gives 1,287 cc. The 648 cc
        # twin is 78 x 67.8 mm (motorcyclespecs Royal Enfield Bear 650 2025; BikeDekho
        # Bear 650).
        "bore_mm": 78.0,
        "stroke_mm": 67.8,
        "compression_ratio": 9.0,
        "cylinders": 2,
        # Royal Enfield prints torque 56.5 Nm at 5,150 rpm (stored 5,250): left for
        # the rated-rpm pass.
        "rated_power": {
            "kw": 34.9,
            "reads": [
                "Royal Enfield UK Bear 650 tech specs: 'Max power 47.4 PS (34.9 kW) @ 7150 rpm'",
                "Motorrad & Reisen Bear 650 2025: '47 PS ( 34,6 kW ) bei 7.150 U/min' (within 0.9 %)",
            ],
        },
        "peak_power_hp": 46.8,
        "peak_power_rpm": 7250,
        "peak_torque_nm": 56.5,
        "peak_torque_rpm": 5250,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 6,
        "gear_ratios": [3.909, 2.304, 1.615, 1.214, 0.951, 0.776],
        "front_sprocket": 15,
        "rear_sprocket": 47,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 252 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Royal Enfield Bear
        # 650 technical specification (English) PDF "Kerb Weight (90% Fuel + Oil) 214
        # kg"
        # (https://royalenfield.com/content/dam/open-pdf/royal-enfield-bear-650-technical-specification_english.pdf).
        # Stored 252 kg matched no published figure.
        "wet_mass_kg": 214.0,
        "wheelbase_mm": 1495.0,
        "front_tire_size": "90/90-21",
        "rear_tire_size": "120/90-17",
        # 2026-12 drag-order pass: was cd 0.83 x 0.52 m2 = 0.432 m2. With its real
        # bore and stroke the Bear 650 joins the 650 twin platform, where a scrambler
        # had less drag area than the naked Interceptor 650. No measured test of this
        # bike: the Interceptor 650's values (same engine and frame, upright bars, no
        # screen).
        "cd": 0.86,
        "frontal_area_m2": 0.53,
    },
    source_name="spec_sheet",
)

ROYAL_ENFIELD_GOAN_CLASSIC_350_2024 = spec_from_dict(
    {
        "manufacturer": "Royal Enfield",
        "model_name": "Goan Classic 350",
        "year_from": 2024,
        "year_to": 2025,
        "category": "cruiser",
        "displacement_cc": 349,
        "bore_mm": 78.0,
        "stroke_mm": 72.0,
        "compression_ratio": 9.2,
        "cylinders": 1,
        "peak_power_hp": 20.0,
        "peak_power_rpm": 6100,
        "peak_torque_nm": 28.0,
        "peak_torque_rpm": 4000,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [4.133, 2.435, 1.818, 1.280, 0.974],
        "front_sprocket": 14,
        "rear_sprocket": 48,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 202 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Royal Enfield UK
        # Goan Classic 350 tech specs PDF "Kerb Weight 197 kg (with 90% fuel & oil)"
        # (https://www.royalenfield.com/content/dam/royal-enfield/united-kingdom/motorcycles/technical-specifications/royal-enfield-goan-classic-350-tech-specs-uk-english.pdf).
        "wet_mass_kg": 197.0,
        "wheelbase_mm": 1400.0,
        "front_tire_size": "100/90-19",
        "rear_tire_size": "130/90-16",
        "cd": 0.84,
        "frontal_area_m2": 0.42,
    },
    source_name="spec_sheet",
)

HONDA_SP_160_2024 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "SP 160",
        "year_from": 2024,
        "year_to": 2025,
        "category": "naked",
        # 2026-12 geometry pass: was 160 cc (the badge) and 59.5 x 71.7 mm, which gives
        # 199 cc. 91wheels and BikeDekho print 162.71 cc; BikeDekho prints 57.3 x
        # 63.09 mm, whose product is that 162.71 cc to 0.01 cc.
        "displacement_cc": 162.71,
        "bore_mm": 57.3,
        "stroke_mm": 63.09,
        "compression_ratio": 9.9,
        "cylinders": 1,
        "peak_power_hp": 14.5,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 13.9,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [3.357, 2.210, 1.636, 1.286, 1.048],
        "front_sprocket": 17,
        "rear_sprocket": 44,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 130 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: BikeWale (India)
        # Honda SP160 spec table "Kerb Weight (kg) | 138 | 140"
        # (https://bikewale.com/honda-bikes/sp160). Single-disc model; dual disc 140 kg.
        "wet_mass_kg": 138.0,
        "wheelbase_mm": 1310.0,
        "front_tire_size": "110/70R17",
        "rear_tire_size": "130/70R17",
        "cd": 0.75,
        "frontal_area_m2": 0.35,
    },
    source_name="spec_sheet",
)

# EPOCH 2026-11-10 (duplicate adjudication): the 2024-2025 Hornet 2.0 entry that lived here was the
# same 184.4 cc bike as HONDA_HORNET_2_0_2020 (now 2020-2026) and was removed. Its
# cassette / F17-R44 / 428 chain / tyres disagreed with the surviving row and neither set is
# sourced; the surviving row is the one backed by the Tier-1 gear table.


YAMAHA_FZS_25_2023 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "FZS 25",
        "year_from": 2023,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 249,
        "bore_mm": 67.0,
        "stroke_mm": 71.0,
        "compression_ratio": 10.1,
        "cylinders": 1,
        "peak_power_hp": 20.3,
        "peak_power_rpm": 8000,
        "peak_torque_nm": 20.8,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [3.142, 2.054, 1.530, 1.222, 1.000],
        "front_sprocket": 17,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 155 kg previously stored as dry mass is the
        # published kerb figure. Source: BikeDekho spec page "Kerb Weight | 154 kg"
        # (https://www.bikedekho.com/yamaha/fzs-25/specifications).
        "wet_mass_kg": 154.0,
        "wheelbase_mm": 1310.0,
        "front_tire_size": "110/70R17",
        "rear_tire_size": "140/70R17",
        "cd": 0.76,
        "frontal_area_m2": 0.37,
    },
    source_name="spec_sheet",
)

# EPOCH 2026-11-10 (duplicate adjudication): the 2022-2024 V-Strom SX 250 entry (167 kg KERB stored as
# dry mass) was removed; the 2022-2026 entry in known_bikes_extended.py is the single row.


KTM_390_ADVENTURE_SW_2024 = spec_from_dict(
    {
        "manufacturer": "KTM",
        "model_name": "390 Adventure SW",
        "year_from": 2024,
        "year_to": 2025,
        "category": "adventure",
        "displacement_cc": 373,
        "bore_mm": 89.0,
        "stroke_mm": 59.9,
        "compression_ratio": 11.4,
        "cylinders": 1,
        "peak_power_hp": 42.3,
        "peak_power_rpm": 9500,
        "peak_torque_nm": 35.5,
        "peak_torque_rpm": 7500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [3.769, 2.448, 1.727, 1.273, 0.989, 0.824],
        "front_sprocket": 17,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # Kerb weight: KTM UK, 2024 KTM 390 ADVENTURE SW technical
        # specifications prints "Weight (without fuel) 159 kg" plus 10.7 kg of
        # fuel to fill the 14.5 L tank. Replaces the 180 kg this entry stored
        # as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 169.7,
        "wheelbase_mm": 1370.0,
        "front_tire_size": "110/80R19",
        "rear_tire_size": "150/70R17",
        # 2026-12 drag-order pass: was cd 0.81 x 0.50 m2 = 0.405 m2. An
        # adventure body had less drag area than the naked Duke 390 on its
        # engine. No measured test of this bike: the 390 Adventure's values,
        # same bodywork.
        "cd": 0.82,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)

BMW_G310RR_2024 = spec_from_dict(
    {
        "manufacturer": "BMW",
        "model_name": "G 310 RR",
        "year_from": 2024,
        "year_to": 2025,
        "category": "sport",
        "displacement_cc": 313,
        "bore_mm": 72.0,
        "stroke_mm": 76.8,
        "compression_ratio": 11.0,
        "cylinders": 1,
        "peak_power_hp": 34.4,
        "peak_power_rpm": 9250,
        "peak_torque_nm": 28.0,
        "peak_torque_rpm": 7100,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",
        "gears": 6,
        "gear_ratios": [3.142, 2.230, 1.636, 1.286, 1.048, 0.875],
        "front_sprocket": 17,
        "rear_sprocket": 42,
        "chain_pitch": "520",
        # Kerb weight: BMW Motorrad India, G 310 RR technical data prints
        # "Unladen weight, road ready, fully fuelled 174 kg 1)" plus 0.8 kg of
        # fuel to fill the 11 L tank. Replaces the 168 kg this entry stored as
        # dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 174.8,
        "wheelbase_mm": 1330.0,
        "front_tire_size": "110/70R17",
        "rear_tire_size": "140/70R17",
        "cd": 0.70,
        "frontal_area_m2": 0.38,
    },
    source_name="spec_sheet",
)

# Vintage/classic icons (8 bikes)
HONDA_CBR900RR_FIREBLADE_1992 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CBR900RR Fireblade",
        "model_code": "SC28",
        "year_from": 1992,
        "year_to": 1995,
        "category": "sport",
        "displacement_cc": 893,
        "bore_mm": 70.0,
        "stroke_mm": 57.8,
        "compression_ratio": 10.2,
        "cylinders": 4,
        "peak_power_hp": 124.0,
        "peak_power_rpm": 10500,
        "peak_torque_nm": 90.0,
        "peak_torque_rpm": 8500,
        "fuel_system": "carb",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.750, 2.090, 1.630, 1.296, 1.084, 0.931],
        "front_sprocket": 17,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        "dry_mass_kg": 185.0,
        "wheelbase_mm": 1385.0,
        "front_tire_size": "120/60R17",
        "rear_tire_size": "160/60R17",
        "cd": 0.72,
        "frontal_area_m2": 0.41,
    },
    source_name="spec_sheet",
)

HONDA_CBR900RR_1998 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CBR900RR",
        "model_code": "SC33",
        "year_from": 1998,
        "year_to": 1999,
        "category": "sport",
        "displacement_cc": 918.5,
        # 2026-12 geometry pass: was 70.0 x 57.8 mm (the 893 cc 1992 engine). The 1998
        # SC33 is 71 x 58 mm, 918.5 cc (Wikipedia Honda CBR900RR; motorcyclespecs
        # CBR900RR 1998).
        "bore_mm": 71.0,
        "stroke_mm": 58.0,
        "compression_ratio": 10.2,
        "cylinders": 4,
        "rated_power": {
            "kw": 94.1,
            "reads": [
                "motorcyclespecs CBR900RR 1998: '94.1 kW / 128 hp @ 10500rpm'",
                "Motorrad & Reisen CBR900RR 1998: '130 PS (94,9 kW) bei 10.500 U/min' (kW within 0.9 %; its 130 PS does not match its own kW)",
            ],
        },
        "peak_power_hp": 126.2,
        "peak_power_rpm": 11500,
        "peak_torque_nm": 99.0,
        "peak_torque_rpm": 9500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.615, 1.952, 1.526, 1.222, 1.023, 0.880],
        "front_sprocket": 17,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # Measured kerb weight: Sport Rider put its CBR900RR '98 test bike
        # (issue 6/98) on a scale with a full tank, 448 lb. Replaces the 189 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 203.2,
        "wheelbase_mm": 1390.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "160/60ZR17",
        "cd": 0.70,
        "frontal_area_m2": 0.41,
    },
    source_name="spec_sheet",
)

SUZUKI_GSXR750_1985 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "GSX-R 750",
        "year_from": 1985,
        "year_to": 1987,
        "category": "sport",
        "displacement_cc": 750,
        # 2026-12 geometry pass: was 71.0 x 59.6 mm, which gives 944 cc. The 1985
        # GSX-R750 is 70 x 48.7 mm, 749 cc (Wikipedia Suzuki GSX-R750; bikez 1985
        # GSX-R 750).
        "bore_mm": 70.0,
        "stroke_mm": 48.7,
        "compression_ratio": 11.0,
        "cylinders": 4,
        "peak_power_hp": 108.0,
        "peak_power_rpm": 10500,
        "peak_torque_nm": 71.0,
        "peak_torque_rpm": 8500,
        "fuel_system": "carb",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.687, 2.000, 1.538, 1.231, 1.000, 0.848],
        "front_sprocket": 17,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        "dry_mass_kg": 180.0,
        "wheelbase_mm": 1385.0,
        "front_tire_size": "120/70R16",
        "rear_tire_size": "150/70R16",
        "cd": 0.76,
        "frontal_area_m2": 0.42,
    },
    source_name="spec_sheet",
)

YAMAHA_FZR1000_EXUP_1989 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "FZR1000 EXUP",
        "year_from": 1989,
        "year_to": 1995,
        "category": "sport",
        "displacement_cc": 1002,
        "bore_mm": 75.0,
        "stroke_mm": 56.5,
        "compression_ratio": 11.5,
        "cylinders": 4,
        "rated_power": {
            "kw": 106.0,
            "reads": [
                "Motorrad & Reisen FZR 1000 1989: '144 PS ( 106 kW ) bei 10.000 U/min'",
                "motorcyclespecs FZR1000 1989: '145 hp / 105.7 kW @ 10000 rpm'",
            ],
        },
        "peak_power_hp": 142.1,
        "peak_power_rpm": 10000,
        "peak_torque_nm": 107.5,
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.615, 1.947, 1.526, 1.222, 1.023, 0.880],
        "front_sprocket": 17,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        "dry_mass_kg": 214.0,
        "wheelbase_mm": 1420.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "160/60ZR17",
        "cd": 0.68,
        "frontal_area_m2": 0.44,
    },
    source_name="spec_sheet",
)

KAWASAKI_ZX9R_NINJA_1994 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "ZX-9R Ninja",
        "model_code": "B",
        "year_from": 1994,
        "year_to": 1997,
        "category": "sport",
        "displacement_cc": 899,
        "bore_mm": 73.0,
        "stroke_mm": 54.0,
        "compression_ratio": 11.5,
        "cylinders": 4,
        "peak_power_hp": 147.0,
        "peak_power_rpm": 11000,
        "peak_torque_nm": 100.0,
        "peak_torque_rpm": 9000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.692, 2.000, 1.526, 1.216, 1.000, 0.857],
        "front_sprocket": 17,
        "rear_sprocket": 43,
        "chain_pitch": "530",
        # Measured kerb weight: Sport Rider put its ZX-9R '97 test bike
        # (issue 10/97) on a scale with a full tank, 533 lb. Replaces the 213 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 241.8,
        "wheelbase_mm": 1405.0,
        "front_tire_size": "120/70R17",
        "rear_tire_size": "160/60R17",
        "cd": 0.69,
        "frontal_area_m2": 0.44,
    },
    source_name="spec_sheet",
)

HONDA_RC30_VFR750R_1988 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "RC30 (VFR750R)",
        "year_from": 1988,
        "year_to": 1992,
        "category": "sport",
        "displacement_cc": 748,
        "bore_mm": 70.0,
        "stroke_mm": 48.6,
        "compression_ratio": 11.0,
        "cylinders": 4,
        "peak_power_hp": 118.0,
        "peak_power_rpm": 11500,
        "peak_torque_nm": 76.0,
        "peak_torque_rpm": 9500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.750, 2.058, 1.615, 1.296, 1.084, 0.931],
        "front_sprocket": 17,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        "dry_mass_kg": 185.0,
        "wheelbase_mm": 1405.0,
        "front_tire_size": "120/70ZR16",
        "rear_tire_size": "150/70ZR16",
        "cd": 0.74,
        "frontal_area_m2": 0.41,
    },
    source_name="spec_sheet",
)

TRIUMPH_DAYTONA_955I_2002 = spec_from_dict(
    {
        "manufacturer": "Triumph",
        "model_name": "Daytona 955i",
        "year_from": 2002,
        "year_to": 2005,
        "category": "sport",
        "displacement_cc": 955,
        # 2026-10 epoch: was 80.0 x 63.5 / CR 11.3. Triumph 955i triple:
        # 79 x 65 mm, CR 12.0:1 (motorcyclespecs.co.za Daytona 955i 2002).
        "bore_mm": 79.0,
        "stroke_mm": 65.0,
        "compression_ratio": 12.0,
        "cylinders": 3,
        "peak_power_hp": 147.0,
        # 2026-10 epoch: was 147 hp @ 9000 / 107 Nm @ 7500 (inconsistent:
        # needs 116 Nm at the power peak). 2002 redesign: 147 crankshaft hp @
        # 10,700 rpm (Cycle World 5/2001 "Triumph launches '02 road rocket";
        # motorcycle.com and totalmotorcycle quote the 149 hp claim at the
        # same rpm) and 100 Nm @ 8,200 rpm (motodealers.co.uk +
        # totalmotorcycle 2002 Daytona 955i specs).
        "peak_power_rpm": 10700,
        "peak_torque_nm": 100.0,
        "peak_torque_rpm": 8200,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.545, 1.912, 1.466, 1.170, 0.970, 0.828],
        "front_sprocket": 17,
        "rear_sprocket": 43,
        "chain_pitch": "525",
        # Measured kerb weight: Sport Rider put its Daytona ('02) test bike
        # (issue 2/02) on a scale with a full tank, 486 lb. Replaces the 199 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 220.4,
        "wheelbase_mm": 1405.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "160/60ZR17",
        "cd": 0.71,
        "frontal_area_m2": 0.43,
    },
    source_name="spec_sheet",
)

YAMAHA_SR400_2014 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "SR400",
        "year_from": 2014,
        "year_to": 2020,
        "category": "cruiser",
        "displacement_cc": 399,
        "bore_mm": 88.0,
        "stroke_mm": 65.0,
        "compression_ratio": 8.5,
        "cylinders": 1,
        # Rating: Yamaha Motor Italia SR400 brochure "17,1 kW (23,2CV) @ 6.500
        # giri/min", "27,4 Nm (2,8 kg-m) @ 3.000 giri/min"; inSella's 2016 test
        # prints the same 23,2 CV at 6500. The entry carried 20 hp @ 5,500 and
        # 33 Nm @ 4,000, which no Yamaha figure prints and which put torque at
        # the power peak at 0.79 of peak torque (reports/engine_ratings_2026_12.md).
        "peak_power_hp": 22.9,
        "peak_power_rpm": 6500,
        "peak_torque_nm": 27.4,
        "peak_torque_rpm": 3000,
        "fuel_system": "carb",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [3.166, 1.893, 1.353, 1.043, 0.821],
        "front_sprocket": 15,
        "rear_sprocket": 48,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 178 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Bikesales Australia
        # first ride (spec table) "Claimed wet weight: 174kg"
        # (https://www.bikesales.com.au/editorial/details/first-ride-2014-yamaha-sr400-44505/).
        "wet_mass_kg": 174.0,
        "wheelbase_mm": 1390.0,
        "front_tire_size": "100/100-18",
        "rear_tire_size": "130/80-17",
        "cd": 0.80,
        "frontal_area_m2": 0.40,
    },
    source_name="spec_sheet",
)

BIMOTA_TESI_1D_1991 = spec_from_dict(
    {
        "manufacturer": "Bimota",
        "model_name": "Tesi 1D",
        "year_from": 1991,
        "year_to": 1995,
        "category": "sport",
        # 2026-10 epoch: the previous engine block (998 cc, 93 x 73, 155 hp
        # @ 8500, 95 Nm @ 7000, 220 kg) matched no Tesi variant and was
        # physically impossible (95 Nm @ 7000 = 93 hp vs 155 rated, 1.37x).
        # The Tesi 1D carries the Ducati 851 8-valve L-twin: 851 cc, 92 x 64
        # mm, CR 10.4:1, 102 hp @ 9,500 rpm (Wikipedia "Bimota Tesi"),
        # 103 hp @ 9,500 / 83 Nm @ 8,500 rpm, 188 kg dry, 1410 mm wheelbase
        # (bikerwiki.ru "Tesi ID 851" spec sheet). The later 904 cc 1D 906SR
        # (113 hp claim, autoevolution) is not modelled separately.
        "displacement_cc": 851,
        "bore_mm": 92.0,
        "stroke_mm": 64.0,
        "compression_ratio": 10.4,
        "cylinders": 2,
        "peak_power_hp": 102.0,
        "peak_power_rpm": 9500,
        "peak_torque_nm": 83.0,
        "peak_torque_rpm": 8500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.611, 1.902, 1.442, 1.152, 0.949, 0.790],
        # Final drive is a CHAIN (Ducati 851 platform; the hub-centre front
        # end does not change the rear). The 0/0 sprocket sentinel is kept
        # so the importer's ESTIMATED 851-platform 15/39 = 2.6 ratio
        # (_SHAFT_BELT_FINAL_DRIVE "tesi") still applies; the old
        # chain_pitch "shaft" was wrong and now would mis-type the drive.
        "front_sprocket": 0,
        "rear_sprocket": 0,
        "chain_pitch": None,
        "final_drive": "chain",
        "dry_mass_kg": 188.0,
        "wheelbase_mm": 1410.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/50ZR17",
        "cd": 0.68,
        "frontal_area_m2": 0.45,
    },
    source_name="spec_sheet",
)


ALL_KNOWN_BIKES = [
    # ── Suzuki ──────────────────────────────────────────
    SUZUKI_GSXR600_K6,
    SUZUKI_GSXR750_K8,
    SUZUKI_GSXR1000_K1,
    SUZUKI_GSXR1000_K3,
    SUZUKI_GSXR1000_K7,
    SUZUKI_GSXR1000_K9,
    SUZUKI_GSXR1000_L7,
    SUZUKI_HAYABUSA_GEN2,
    SUZUKI_HAYABUSA_GEN3,
    SUZUKI_TL1000R,
    SUZUKI_GSX_S1000_2021,
    # ── Yamaha ──────────────────────────────────────────
    YAMAHA_R1_2002,
    YAMAHA_R1_2004,
    YAMAHA_R1_2007,
    YAMAHA_R1_2009,
    YAMAHA_R1_2015,
    YAMAHA_R1M_2015,
    YAMAHA_R6_2006,
    YAMAHA_R6_2017,
    YAMAHA_MT10_2016,
    YAMAHA_MT09_2021,
    YAMAHA_MT07_2018,
    # ── Honda ───────────────────────────────────────────
    HONDA_CBR1000RR_2004,
    HONDA_CBR1000RR_2008,
    HONDA_CBR1000RR_2017,
    HONDA_CBR1000RR_R_2020,
    HONDA_CBR600RR_2007,
    HONDA_CBR650R_2019,
    HONDA_CB1000R_2021,
    # ── Kawasaki ────────────────────────────────────────
    KAWASAKI_ZX6R_636_2003,
    KAWASAKI_ZX6R_2009,
    KAWASAKI_ZX6R_2019,
    KAWASAKI_ZX9R,
    KAWASAKI_ZX10R_2004,
    KAWASAKI_ZX10R_2006,
    KAWASAKI_ZX10R_2008,
    KAWASAKI_ZX10R_2011,
    KAWASAKI_ZX10R_2021,
    KAWASAKI_ZX10RR_2021,
    KAWASAKI_ZX14R_2012,
    KAWASAKI_ZZR1400_2006,
    KAWASAKI_H2_2015,
    KAWASAKI_H2R_2015,
    KAWASAKI_Z1000_2014,
    KAWASAKI_Z900_2020,
    KAWASAKI_NINJA_650,
    # ── BMW ─────────────────────────────────────────────
    BMW_S1000RR_2015,
    BMW_S1000RR_2023,
    BMW_M1000RR_2021,
    BMW_S1000R_2021,
    # ── Ducati ──────────────────────────────────────────
    DUCATI_848,
    DUCATI_1098,
    DUCATI_959_PANIGALE,
    DUCATI_1199_PANIGALE,
    DUCATI_1299_PANIGALE,
    DUCATI_PANIGALE_V4,
    DUCATI_PANIGALE_V2,
    DUCATI_STREETFIGHTER_V4,
    DUCATI_MONSTER_1200,
    DUCATI_MONSTER_1200_2017,
    # ── Aprilia ─────────────────────────────────────────
    APRILIA_RSV4_2009,
    APRILIA_RSV4_2022,
    APRILIA_TUONO_V4_1100,
    # ── KTM ──────────────────────────────────────────
    KTM_DUKE_200_2017,
    KTM_DUKE_390_2017,
    KTM_RC_390_2022,
    KTM_DUKE_250_2017,
    KTM_RC_200_2022,
    # ── Bajaj ───────────────────────────────────────────
    BAJAJ_PULSAR_NS200_2017,
    BAJAJ_PULSAR_RS200_2015,
    BAJAJ_DOMINAR_400_2019,
    BAJAJ_DOMINAR_250_2020,
    BAJAJ_PULSAR_220F_2007,
    # ── TVS ──────────────────────────────────────────
    TVS_APACHE_RR_310_2018,
    TVS_APACHE_RTR_200_4V_2016,
    TVS_APACHE_RTR_160_4V_2018,
    # ── Royal Enfield ───────────────────────────────
    ROYAL_ENFIELD_CONTINENTAL_GT_650_2018,
    ROYAL_ENFIELD_INTERCEPTOR_650_2018,
    ROYAL_ENFIELD_HIMALAYAN_450_2024,
    # ── Yamaha (Indian market) ───────────────────────
    YAMAHA_R15_V4_2021,
    YAMAHA_MT15_V2_2021,
    YAMAHA_MT15_INDONESIA_2019,
    YAMAHA_FZ_X_2021,
    # ── Honda (Indian market) ────────────────────────
    HONDA_CBR250R_2011,
    HONDA_CB300R_2019,
    HONDA_HORNET_2_0_2020,
    # ── Kawasaki (Indian market) ─────────────────────
    KAWASAKI_NINJA_300_2013,
    KAWASAKI_NINJA_400_2018,
    KAWASAKI_Z650_2017,
    # ── Triumph ──────────────────────────────────────
    TRIUMPH_SPEED_400_2023,
    TRIUMPH_SPEED_TWIN_900_2019,
    # ── Husqvarna ────────────────────────────────────
    HUSQVARNA_SVARTPILEN_401_2020,
    HUSQVARNA_VITPILEN_401_2020,
    # ── Hero ─────────────────────────────────────────
    HERO_XTREME_160R_2020,
    # ── Triumph ─────────────────────────────────
    TRIUMPH_DAYTONA_675,
    TRIUMPH_STREET_TRIPLE_765_RS,
    TRIUMPH_SPEED_TRIPLE_1200_RS,
    # ── MV Agusta ───────────────────────────────
    MV_AGUSTA_BRUTALE_1000_RR,
    # ── Royal Enfield ───────────────────────────
    # ── Harley-Davidson ─────────────────────────
    HARLEY_SPORTSTER_S,
    HARLEY_VROD_MUSCLE,
    # ── Indian Motorcycle ───────────────────────
    INDIAN_SCOUT,
    INDIAN_FTR1200,
    # TVS_APACHE_RR310 — removed, duplicate of TVS_APACHE_RR_310_2018
    # BAJAJ_DOMINAR_400 — removed, duplicate of BAJAJ_DOMINAR_400_2019
    # ── KTM ──────────────────────────────────────
    KTM_890_DUKE_R,
    KTM_RC8R,
    KTM_1290_SUPERDUKE_R,
    # ── International Expansion (April 2026) ─────────
    # Yamaha
    YAMAHA_R7_2022,
    YAMAHA_XSR900_2022,
    YAMAHA_VMAX_2009,
    # Honda
    HONDA_CB650R_2021,
    HONDA_CBR500R_2022,
    HONDA_REBEL_1100_2021,
    # Kawasaki
    KAWASAKI_ZX4RR_2023,
    KAWASAKI_Z_H2_2020,
    KAWASAKI_VULCAN_S_2015,
    # Suzuki
    SUZUKI_SV650_2016,
    SUZUKI_GSX8S_2023,
    SUZUKI_KATANA_2019,
    # Ducati
    DUCATI_PANIGALE_V4R_2019,
    DUCATI_DIAVEL_V4_2023,
    DUCATI_SCRAMBLER_1100_2018,
    # Triumph
    TRIUMPH_ROCKET_3_2020,
    TRIUMPH_TRIDENT_660_2021,
    TRIUMPH_TIGER_900_2020,
    # BMW
    BMW_R1250GS_2019,
    BMW_M1000R_2023,
    # Aprilia
    APRILIA_RS660_2021,
    APRILIA_TUONO_660_2021,
    # MV Agusta
    MV_AGUSTA_F3_800_2014,
    # Harley-Davidson
    HARLEY_LOW_RIDER_ST_2022,
    HARLEY_ROAD_GLIDE_2023,
    # CFMoto
    CFMOTO_700CL_X_2022,
    # Benelli
    BENELLI_TNT_600I_2014,
    BENELLI_LEONCINO_500_2018,
    # QJ Motor
    QJ_MOTOR_SRK_400_2022,
    # ── Phase 4+ Indian Market Expansion (April 2026) ─────────────────
    # Bajaj
    BAJAJ_PULSAR_200_2007,
    BAJAJ_PULSAR_NS200_2012,
    BAJAJ_AVENGER_CRUISE_220_2015,
    BAJAJ_AVENGER_STREET_220_2015,
    BAJAJ_PULSAR_N250_2021,
    BAJAJ_PULSAR_F250_2021,
    BAJAJ_PULSAR_NS400Z_2024,
    # TVS
    TVS_RONIN_225_2022,
    # Yamaha (India)
    YAMAHA_FZ25_2017,
    YAMAHA_R15_V1_2008,
    YAMAHA_R15_V2_2011,
    YAMAHA_R15_V3_2017,
    YAMAHA_R3_2015,
    YAMAHA_MT03_2020,
    # Honda (India)
    HONDA_CB350_HNESS_2020,
    HONDA_CB350RS_2021,
    HONDA_CB300F_2022,
    # Suzuki (India)
    SUZUKI_GIXXER_SF_250_2019,
    SUZUKI_GIXXER_250_2019,
    # Mahindra
    MAHINDRA_MOJO_XT300_2015,
    # Hyosung
    HYOSUNG_GT250R_2008,
    HYOSUNG_GT650R_2010,
    # Hero
    HERO_KARIZMA_R_2003,
    HERO_KARIZMA_XMR_210_2023,
    HERO_XPULSE_200_2019,
    # Royal Enfield (India)
    RE_CLASSIC_350_J_2021,
    RE_METEOR_350_2020,
    RE_HUNTER_350_2022,
    RE_THUNDERBIRD_350_2012,
    RE_BULLET_500_2008,
    RE_HIMALAYAN_411_2016,
    RE_SCRAM_411_2022,
    RE_SHOTGUN_650_2024,
    RE_GUERRILLA_450_2024,
    # Jawa / Yezdi
    JAWA_42_2018,
    JAWA_PERAK_2020,
    YEZDI_ROADSTER_2022,
    YEZDI_SCRAMBLER_2022,
    YEZDI_ADVENTURE_2022,
    # Benelli (India)
    BENELLI_302R_2017,
    BENELLI_TNT_300_2018,
    BENELLI_IMPERIALE_400_2019,
    BENELLI_502C_2020,
    # CFMoto (India)
    CFMOTO_300NK_2024,
    CFMOTO_450NK_2024,
    CFMOTO_650NK_2023,
    CFMOTO_300SR_2024,
    # BMW (India)
    BMW_G310R_2017,
    BMW_G310GS_2017,
    BMW_G310RR_2021,
    # Harley-Davidson (India)
    HARLEY_X440_2023,
    # Aprilia (India)
    APRILIA_RS457_2024,
    # Triumph (India)
    TRIUMPH_SCRAMBLER_400X_2023,
    # KTM (India)
    KTM_DUKE_390_2013,
    KTM_390_ADVENTURE_2020,
    # ── Phase 4+ Worldwide 300cc+ Expansion (April 2026) ──────────────
    # Honda (worldwide)
    HONDA_CBR929RR_2000,
    HONDA_CBR954RR_2002,
    HONDA_VTR1000_SP2_2002,
    HONDA_VFR800_2014,
    HONDA_CB500F_2019,
    HONDA_AFRICA_TWIN_1100_2020,
    HONDA_CB1100_2013,
    # Yamaha (worldwide)
    YAMAHA_R6_2003,
    YAMAHA_R6_2008,
    YAMAHA_FZ1_2006,
    YAMAHA_FZ6_2004,
    YAMAHA_FJR1300_2013,
    YAMAHA_MT01_2005,
    YAMAHA_SUPER_TENERE_1200_2014,
    # Kawasaki (worldwide)
    KAWASAKI_ZX7R_2003,
    KAWASAKI_Z750_2007,
    KAWASAKI_Z800_2013,
    KAWASAKI_VERSYS_650_2015,
    KAWASAKI_VERSYS_650_2021,
    KAWASAKI_VERSYS_1000_2019,
    KAWASAKI_NINJA_1000_2011,
    KAWASAKI_W800_2019,
    KAWASAKI_Z400_2019,
    # Suzuki (worldwide)
    SUZUKI_BANDIT_1250_2007,
    SUZUKI_VSTROM_650_2012,
    SUZUKI_VSTROM_650_2017,
    SUZUKI_VSTROM_1050_2020,
    SUZUKI_VSTROM_1050_2023,
    SUZUKI_BKING_2008,
    SUZUKI_GSXR750_K5,
    # BMW (worldwide)
    BMW_K1300S_2008,
    BMW_R1200GS_2013,
    BMW_RNINET_2014,
    BMW_F900R_2020,
    BMW_F850GS_2018,
    BMW_S1000XR_2020,
    # Ducati (worldwide)
    DUCATI_999_2003,
    DUCATI_848_EVO_2011,
    DUCATI_HYPERMOTARD_950_2019,
    DUCATI_MULTISTRADA_V4_2021,
    DUCATI_MONSTER_821_2017,
    DUCATI_MONSTER_937_2021,
    DUCATI_SCRAMBLER_800_2015,
    # Aprilia (worldwide)
    APRILIA_RSV_MILLE_2001,
    APRILIA_TUONO_1000_V2_2006,
    # Triumph (worldwide)
    TRIUMPH_SPRINT_ST_955_2003,
    TRIUMPH_BONNEVILLE_T120_2016,
    TRIUMPH_THRUXTON_1200_2016,
    TRIUMPH_SPEED_TWIN_1200_2019,
    TRIUMPH_SPEED_TWIN_1200_2021,
    TRIUMPH_SPEED_TWIN_1200_2025,
    TRIUMPH_TIGER_1200_2022,
    # MV Agusta (worldwide)
    MV_AGUSTA_F4_1000_2010,
    MV_AGUSTA_BRUTALE_800_2016,
    # Harley-Davidson (worldwide)
    HARLEY_VROD_2002,
    HARLEY_PAN_AMERICA_2021,
    # Indian Motorcycle (worldwide)
    INDIAN_CHIEF_2022,
    # KTM (worldwide)
    KTM_690_DUKE_2012,
    KTM_790_DUKE_2018,
    KTM_1290_SUPER_ADV_R_2021,
    # Moto Guzzi
    MOTO_GUZZI_V85_TT_2019,
    # Husqvarna (worldwide)
    HUSQVARNA_NORDEN_901_2022,
    HUSQVARNA_VITPILEN_701_2018,
    # Buell
    BUELL_1125R_2008,
    # ── Phase 4+ SE Asia Small-cc Enthusiast/Drag Bikes (April 2026) ──
    # Honda SE Asia underbones / small sports
    HONDA_RS150R_2017,
    HONDA_WINNER_X_2019,
    HONDA_SUPRA_GTR150_2016,
    HONDA_SUPRA_GTR150_2019,
    HONDA_SONIC_150R_2015,
    HONDA_CB150R_STREETFIRE_2017,
    HONDA_CBR150R_2021,
    HONDA_CBR250RR_2017,
    HONDA_CBR250RR_SP_2020,
    HONDA_CBR250RR_SP_2023,
    # Yamaha SE Asia underbones / small sports
    YAMAHA_Y15ZR_2015,
    YAMAHA_Y15ZR_V2_2021,
    YAMAHA_EXCITER_150_2015,
    YAMAHA_EXCITER_155_VVA_2021,
    YAMAHA_AEROX_155_2020,
    YAMAHA_R25_2014,
    # Kawasaki SE Asia small sports
    KAWASAKI_ZX25R_2020,
    KAWASAKI_NINJA_RR_MONO_2014,
    # ── 2-stroke drag / enthusiast catalog (April 20, 2026) ────────────────
    # Yamaha 2T
    YAMAHA_RD350_1974,
    YAMAHA_RD400_1978,
    YAMAHA_RD500LC_1984,
    YAMAHA_RZV500R_1984,
    YAMAHA_RX100_1985,
    YAMAHA_RX135_1997,
    YAMAHA_RXZ135_1990,
    YAMAHA_TZR250_3MA_1990,
    # Suzuki 2T
    SUZUKI_RGV250_VJ22_1992,
    SUZUKI_RG500_GAMMA_1986,
    SUZUKI_GT750_1975,
    # Kawasaki 2T
    KAWASAKI_KR1S_1990,
    KAWASAKI_H2_MACH_IV_1973,
    # Honda 2T
    HONDA_NSR250R_MC21_1991,
    HONDA_CR500R_1996,
    # Aprilia 2T
    APRILIA_RS250_1998,
    APRILIA_RS125_2006,
    # KTM 2T
    KTM_300_EXC_2020,
    KTM_250_SX_2022,
    # Indian 2T
    YEZDI_250_CLASSIC_1990,
    # ── WS-A Additions: April 27, 2026 ──
    # Recent 2024-2026 Flagships
    HONDA_CBR1000RR_R_FIREBLADE_SP_2024,
    DUCATI_PANIGALE_V4_2025,
    DUCATI_STREETFIGHTER_V4S_2024,
    YAMAHA_YZF_R9_2025,
    BMW_M1000RR_2025,
    APRILIA_RS660_FACTORY_2025,
    KTM_990_RC_R_2025,
    KAWASAKI_ZX6R_2024,
    KAWASAKI_Z_H2_SE_2024,
    SUZUKI_HAYABUSA_25TH_ANNIVERSARY_2024,
    TRIUMPH_DAYTONA_660_2024,
    MV_AGUSTA_SUPERVELOCE_1000_SERIE_ORO_2025,
    INDIAN_PURSUIT_DARK_HORSE_2024,
    HUSQVARNA_NORDEN_901_EXPEDITION_2025,
    # Indian-market gap-fill
    BAJAJ_PULSAR_N160_2023,
    BAJAJ_PULSAR_P150_2023,
    TVS_APACHE_RTR_310_2024,
    ROYAL_ENFIELD_CLASSIC_350_HALCYON_2024,
    ROYAL_ENFIELD_BEAR_650_2024,
    ROYAL_ENFIELD_GOAN_CLASSIC_350_2024,
    HONDA_SP_160_2024,
    YAMAHA_FZS_25_2023,
    KTM_390_ADVENTURE_SW_2024,
    BMW_G310RR_2024,
    # Vintage/classic icons
    HONDA_CBR900RR_FIREBLADE_1992,
    HONDA_CBR900RR_1998,
    SUZUKI_GSXR750_1985,
    YAMAHA_FZR1000_EXUP_1989,
    KAWASAKI_ZX9R_NINJA_1994,
    HONDA_RC30_VFR750R_1988,
    TRIUMPH_DAYTONA_955I_2002,
    YAMAHA_SR400_2014,
    BIMOTA_TESI_1D_1991,
]
# ────────────────────────────────────────────────────────────
# Extended catalogue — high-power / homologation specials
# (kept in a sibling module to avoid file-write-tool truncation
# on this 12k-line file)
# ────────────────────────────────────────────────────────────
from .known_bikes_extended import EXTENDED_BIKES  # noqa: E402

ALL_KNOWN_BIKES.extend(EXTENDED_BIKES)

# ────────────────────────────────────────────────────────────
# July 2026 international commercial-release expansion —
# three sibling modules (US drag icons / JP legends + EU depth /
# China + current-year + SE Asia), each carrying its own
# instrumented ET_BENCHMARKS + TOPSPEED_BENCHMARKS lists that
# scripts/validation_sweep.py and scripts/topspeed_sweep.py merge.
# ────────────────────────────────────────────────────────────
from .known_bikes_2026_china import CHINA_EXPANSION_BIKES  # noqa: E402
from .known_bikes_2026_jpeu import JPEU_EXPANSION_BIKES  # noqa: E402
from .known_bikes_2026_us import US_EXPANSION_BIKES  # noqa: E402
from .known_bikes_2026_world import WORLD_EXPANSION_BIKES  # noqa: E402

ALL_KNOWN_BIKES.extend(US_EXPANSION_BIKES)
ALL_KNOWN_BIKES.extend(JPEU_EXPANSION_BIKES)
ALL_KNOWN_BIKES.extend(WORLD_EXPANSION_BIKES)
# July 2026 GAP-1: six China-brand additions (Kove 800X / Kove 450 Rally /
# QJ SRK 921 / Zontes 703F / Benda Chinchilla 500 / CFMoto 800MT Sport).
ALL_KNOWN_BIKES.extend(CHINA_EXPANSION_BIKES)

# December 2026 current-year expansion (2025-2026 models; no ET rows yet).
from .known_bikes_2026_dec import DEC2026_EXPANSION_BIKES  # noqa: E402

ALL_KNOWN_BIKES.extend(DEC2026_EXPANSION_BIKES)
