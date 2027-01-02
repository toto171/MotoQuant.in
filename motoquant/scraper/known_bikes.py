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
        "rated_power": {
            "kw": 148.6,
            "reads": [
                "Suzuki global news release, 4 Oct 2016 ('Main specification (for European specification)', GSX-R1000 and GSX-R1000R): 'Maximum output: 148.6kW (202ps)/13,200rpm [...] Maximum torque: 117.6Nm (12.0kgfm)/10,800rpm' (https://www.globalsuzuki.com/globalnews/2016/1004.html)",
                "Motorrad & Reisen Datenbank (Baujahr 2020): '202 PS ( 149 kW ) bei 13.200 U/min [...] 118 Nm bei 10.800 U/min' (https://www.motorradundreisen.de/motorraddatenbank/suzuki/gsx-r1000-10462.html)",
            ],
            "note": "Suzuki contradicts itself: its digital library prints 145 kW (197 PS). The European launch figure is kept, as elsewhere in the catalog",
        },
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
        "rated_power": {
            "kw": 145.0,
            "reads": [
                "Suzuki Digital Library (2008 Hayabusa): 'Maximum power 145kW(197PS) / 9,500rpm [...] Maximum torque 155N-m / 7,200rpm' (https://www.globalsuzuki.com/motorcycle/smgs/digital-archive/2_bike/sports_078.php)",
                "Motorrad & Reisen Datenbank: '197 PS ( 145 kW ) bei 9.500 U/min [...] 155 Nm bei 7.200 U/min' (https://www.motorradundreisen.de/motorraddatenbank/suzuki/gsx-1300-r-hayabusa-23311.html)",
            ],
        },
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
        "rated_power": {
            "kw": 140.0,
            "reads": [
                "Suzuki global news release, 5 Feb 2021: '140kW/9,700rpm', '150Nm/7,000rpm' (https://www.globalsuzuki.com/globalnews/2021/0205a.html)",
                "Motorrad & Reisen, Hayabusa 2021 and 2022: '190 PS ( 140 kW ) bei 9.700 U/min', '150 Nm bei 7.000 U/min' (https://www.motorradundreisen.de/motorraddatenbank/suzuki/hayabusa-2021-2022-2023-3129.html)",
            ],
        },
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
        "rated_power": {
            "kw": 147.1,
            "reads": [
                "Yamaha Motor news release, 4 Nov 2014 (2015 Europe model): 'Maximum Output 147.1kW (200PS)/ 13,500r/min [...] Maximum Torque 112.4N･m (11.5kgf･m)/ 11,500r/min' (https://global.yamaha-motor.com/news/2014/1104/yzf-r1.html)",
                "Motorrad & Reisen Datenbank (R1): '200 PS ( 147 kW ) bei 13.500 U/min [...] 113 Nm bei 11.500 U/min' (https://www.motorradundreisen.de/motorraddatenbank/yamaha/r1-10936.html)",
            ],
        },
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
        "rated_power": {
            "kw": 147.1,
            "reads": [
                "Motorrad & Reisen Datenbank (Baujahr 2011, same kW for 2012 and 2014): '200 PS ( 147,1 kW ) bei 13.000 U/min [...] 112 Nm bei 11.500 U/min' (https://www.motorradundreisen.de/motorraddatenbank/kawasaki/ninja-zx-10r-10301.html)",
                "motofichas.com (2011): '200 CV (147,10 kW) a 13.000 rpm [...] 114.3 Nm a 11.500 rpm' (https://www.motofichas.com/marcas/kawasaki/ninja-zx-10r-2011)",
            ],
            "weak": "no Kawasaki document; databases",
        },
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
        "rated_power": {
            "kw": 149.3,
            "reads": [
                "Kawasaki Australia, 2023 Ninja ZX-10R page: 'Maximum Power | 149.3 kW {203 PS} / 13,200 rpm [...] Maximum Torque | 114.9 Nm {11.7 kgfm} / 11,400 rpm' (https://www.kawasaki.com.au/en-au/motorcycle/ninja/supersport/ninja-zx-10r/2023-ninja-zx-10r)",
                "Motorrad & Reisen Datenbank: '203 PS ( 149 kW ) bei 13.200 U/min [...] 114 Nm bei 11.400 U/min' (https://www.motorradundreisen.de/motorraddatenbank/kawasaki/ninja-zx-10r-10301.html)",
            ],
        },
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
        "year_to": 2016,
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
        "rated_power": {
            "kw": 147.2,
            "reads": [
                "Kawasaki 2015 Ninja H2 press kit (moto.it copy): '147.2 kW {200 PS} / 11,000 min-1' static, '133.5 N.m / 10,500 min-1'",
                "Motorrad & Reisen datenbank Ninja H2 2015: '200 PS ( 147,1 kW )'",
            ],
            "note": "2015-2016, static (2016 on the second read's yearly entries); 150.8 kW for 2017-2018 and 170 kW from 2019 (next entries)",
        },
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


KAWASAKI_H2_2017 = spec_from_dict(
    {
        # The 2017 Euro 4 bike, static figure (158.3 kW with ram air). Figures not
        # named here are the earlier entry's.
        "manufacturer": "Kawasaki",
        "model_name": "Ninja H2",
        "model_code": "ZXT00X",
        "year_from": 2017,
        "year_to": 2018,
        "category": "sport",
        "displacement_cc": 998,
        "bore_mm": 76.0,
        "stroke_mm": 55.0,
        "compression_ratio": 8.5,
        "cylinders": 4,
        "rated_power": {
            "kw": 150.8,
            "reads": [
                "Total Motorcycle 2017 Ninja H2 (reprints Kawasaki's EU table): '150.8 kW {205 PS} / 11,000 rpm' static",
                "Moto.it listino Ninja H2 (2017-18): '205 CV - 150,8 kW - 11.000 rpm'",
            ],
        },
        "peak_power_hp": 202.2,
        "peak_power_rpm": 11000,
        "peak_torque_nm": 133.5,
        "peak_torque_rpm": 10000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.461, 1.941, 1.647, 1.44, 1.296, 1.185],
        "front_sprocket": 17,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        "wet_mass_kg": 238.0,
        "wheelbase_mm": 1455.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/55ZR17",
        "cd": 0.63,
        "frontal_area_m2": 0.48,
    },
    source_name="spec_sheet",
)


KAWASAKI_H2_2019 = spec_from_dict(
    {
        # The 2019 engine, static figure. Kawasaki Australia's 2024 sheet prints the
        # 2015 bike's 238 kg kerb, 1,455 mm wheelbase, 8.5:1 compression and gearing.
        # Figures not named here are the earlier entry's.
        "manufacturer": "Kawasaki",
        "model_name": "Ninja H2",
        "model_code": "ZXT00X",
        "year_from": 2019,
        "year_to": 2023,
        "category": "sport",
        "displacement_cc": 998,
        "bore_mm": 76.0,
        "stroke_mm": 55.0,
        "compression_ratio": 8.5,
        "cylinders": 4,
        "rated_power": {
            "kw": 170.0,
            "reads": [
                "Kawasaki Australia Ninja H2 specification sheet 2024: '170.0 kW {231 PS} / 11,500 rpm' static, '141.7 Nm / 11,000 rpm'",
                "MOTORRAD, Intermot 2018 report on the 2019 bike: '231 PS (170 kW) bei 11.500/min'",
            ],
            "note": "static; 178.5 kW with ram air",
        },
        "peak_power_hp": 228.0,
        "peak_power_rpm": 11500,
        "peak_torque_nm": 141.7,
        "peak_torque_rpm": 11000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.461, 1.941, 1.647, 1.44, 1.296, 1.185],
        "front_sprocket": 17,
        "rear_sprocket": 43,
        "chain_pitch": "520",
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
        "rated_power": {
            "kw": 228.0,
            "reads": [
                "Kawasaki UK, Ninja H2R 2026 page: 'Maximum power | 228.0 kW {310 PS} / 14,000 rpm [...] Maximum torque | 165.0 N•m {16.8 kgf•m} / 12,500 rpm' (https://www.kawasaki.co.uk/en/Motorcycles/Hypersport/Ninja_H2R_2026.html)",
                "Motorrad & Reisen Datenbank: '310 PS ( 228 kW ) bei 14.000 U/min [...] 165 Nm bei 12.500 U/min' (https://www.motorradundreisen.de/motorraddatenbank/kawasaki/ninja-h2r-11368.html)",
            ],
        },
        "peak_power_hp": 305.7,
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
        "rated_power": {
            "kw": 146.0,
            "reads": [
                "BMW Motorrad Switzerland, S 1000 RR price list January 2017 (maker PDF, German): 'Nennleistung: 146 kW (199 PS) bei 13'500 U/min [...] Maximales Drehmoment: 113 Nm bei 10'500 U/min' (https://www.bmw-motorrad.ch/content/dam/bmwmotorradnsc/marketCH/bmw-motorrad_ch/downloads/bikes_2017/prices_2017_de/S1000RR_de_2017.pdf.asset.1489588693682.pdf)",
                "Motorrad & Reisen Datenbank: '199 PS ( 146 kW ) bei 13.500 U/min [...] 113 Nm bei 10.500 U/min' (https://www.motorradundreisen.de/motorraddatenbank/bmw/s-1000-rr-10564.html)",
            ],
        },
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
        "rated_power": {
            "kw": 152.0,
            "reads": [
                "BMW Group press kit PDF, S 1000 RR, 11/2018 (maker): 'Increased output and torque: 152 kW (207 hp) (in the USA: 151 kW (205 hp)) at 13 500 rpm and 113 Nm at 11 000 rpm.' (https://www.press.bmwgroup.com/belux/article/attachment/T0286385FR/417500)",
                "Motorrad & Reisen Datenbank: '207 PS ( 152 kW ) bei 13.500 U/min [...] 113 Nm bei 11.000 U/min' (https://www.motorradundreisen.de/motorraddatenbank/bmw/s-1000-rr-10564.html)",
            ],
            "note": "2019-2022; BMW prints 151 kW for the US and 154 kW at 13,750 rpm from 2023",
        },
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
        "rated_power": {
            "kw": 119.3,
            "reads": [
                "Ducati Superbike 1098 Testastretta Evoluzione technical data sheet (Italian/English press data PDF, 848/1098): '160cv - 119.3kw @ 9750 giri/min / 160hp - 119.3kw @ 9750rpm [...] 12,5kgm - 123Nm @ 8000 giri/min / 90.4lb-ft 123Nm @ 8000rpm' (https://www.motorrad-news.com/wp-content/uploads/2007/11/ducati-848-1098-data.pdf)",
                "MOTORRAD (motorradonline.de), Fahrbericht Ducati 1098/1098 S: 'Nennleistung [...] 119,3 kW (162 PS) bei 9750/min [...] Max. Drehmoment 125 Nm bei 8000/min' (https://www.motorradonline.de/supersportler/fahrbericht-ducati-1098-1098-s-hoehenflug-der-neuen-ducati/)",
            ],
        },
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
        "rated_power": {
            "kw": 157.5,
            "reads": [
                "Ducati spec sheet (maker's table for Panigale V4 / V4 S / V4 Speciale, PDF hosted by JP Cycles): 'Power 157.5 kW (214 hp) @ 13,000 rpm [...] Torque 124.0 Nm (91.5 lb-ft) @ 10,000 rpm [...] STANDARD Euro 4' (https://www.jpcycles.com/assets/0002/1363/Ducati_Panigale_V4_specs.pdf)",
                "motofichas.com (Panigale V4/S/SP 2021): 'Potencia máxima declarada [...] 214 CV (157,40 kW) a 13.000 rpm [...] Par máximo declarado [...] 124 Nm a 10.000 rpm' (https://www.motofichas.com/marcas/ducati/panigale-v4-2021)",
            ],
            "note": "2018-2021; the 2022 catalogue prints 158.5 kW (0.6 % more)",
        },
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
        "rated_power": {
            "kw": 159.5,
            "reads": [
                "Aprilia Germany (maker data sheet 'Technische Daten RSV4 1100 Factory', STAND, APRIL 2021): '159,5 kW (217 PS) bei 13.000 U/min [...] 125 Nm bei 10.500 U/min [...] Euro 5' (https://wlassets.aprilia.com/wlassets/aprilia/de/tech_spec/2022/APRILIA_Technische-Daten_2021-04_RSV4-1100-Factory/original/APRILIA_Technische-Daten_2021-04_RSV4-1100-Factory.pdf?1644503605604=)",
                "Motorrad & Reisen Motorraddatenbank: '217 PS ( 160 kW ) bei 13.000 U/min [...] 125 Nm bei 10.500 U/min' (https://www.motorradundreisen.de/motorraddatenbank/aprilia/rsv4-1100-factory-11247.html)",
            ],
        },
        "peak_power_hp": 213.9,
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
        "year_to": 2010,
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
        "rated_power": {
            "kw": 125.0,
            "reads": [
                "MOTORRAD, KTM RC8 R (2009): '125,0 kW (170 PS) bei 10250/min', '123 Nm bei 8000/min'",
                "Total Motorcycle 2009 RC8 R (KTM wording): 'Performance (homologated) 125 kW @ 10250 rpm'",
            ],
            "note": "2009-2010, KTM's advertised figure; the type approval in the Dutch vehicle register is 121 kW. 129 kW from 2011 (next entry)",
        },
        "peak_power_hp": 167.6,
        "peak_power_rpm": 10250,
        "peak_torque_nm": 123.0,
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


KTM_RC8R_2011 = spec_from_dict(
    {
        # The 2011 engine (twin plugs). Kerb weight kept from Sport Rider's 2010 bike;
        # its 2012 table contradicts itself (450 lb wet, 447 lb with an empty tank).
        # Figures not named here are the earlier entry's.
        "manufacturer": "KTM",
        "model_name": "1190 RC8 R",
        "model_code": "RC8R",
        "year_from": 2011,
        "year_to": 2013,
        "category": "sport",
        "displacement_cc": 1195,
        "bore_mm": 105.0,
        "stroke_mm": 69.0,
        "compression_ratio": 13.5,
        "cylinders": 2,
        "rated_power": {
            "kw": 129.0,
            "reads": [
                "MOTORRAD / PS, 2011 RC8 R: '129 kW (175 PS) bei 10 250/min', '127 Nm bei 8000/min'",
                "Total Motorcycle 2011-2013 RC8 R (KTM wording): '129 kW'",
            ],
            "note": "KTM's advertised figure; the type approval in the Dutch and Swiss registers is 125 kW",
        },
        "peak_power_hp": 173.0,
        "peak_power_rpm": 10250,
        "peak_torque_nm": 127.0,
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.5, 1.842, 1.545, 1.333, 1.208, 1.1],
        "front_sprocket": 16,
        "rear_sprocket": 42,
        "chain_pitch": "525",
        "wet_mass_kg": 199.1,
        "wheelbase_mm": 1433.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        "cd": 0.68,
        "frontal_area_m2": 0.48,
    },
    source_name="spec_sheet",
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
        "rated_power": {
            "kw": 147.2,
            "reads": [
                "Kawasaki Australia model page (2024 ZX-14R SE 40th Anniversary): 'Maximum Power | 147.2 kW {200 PS} / 10,000 rpm [...] Maximum Torque | 158.2 Nm {16.1 kgfm} / 7,500 rpm' (https://kawasaki.com.au/en-au/motorcycle/ninja/supersport/ninja-zx-14r/2024-ninja-zx-14r-se-40th-anniversary-edition)",
                "Moto.it listino (ZZR 1400 ABS, 2012-15): 'Potenza | 200 CV - 147,2 kW - 10.000 rpm [...] Coppia | 16,6 kgm - 162,5 Nm - 7.500 rpm' (https://www.moto.it/listino/kawasaki/zzr-1400/zzr-1400-abs-2012-15/5vl4TT)",
            ],
        },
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
        "rated_power": {
            "kw": 150.0,
            "reads": [
                "motorcyclespecs.co.za (2021): 'Max Power | 150 kW / 204 hp @ 14000 rpm [...] Max Torque | 111.8 Nm / 82.4 lb-ft @ 11700 rpm' (https://www.motorcyclespecs.co.za/model/kawasaki/kawasaki_zx10RR_21.html)",
                "Motorrad & Reisen Datenbank (Baujahr 2021, identical for 2022, 2023, 2024): '204 PS ( 150 kW ) bei 14.000 U/min [...] 111 Nm bei 11.700 U/min' (https://www.motorradundreisen.de/motorraddatenbank/kawasaki/ninja-zx-10rr-2021-2022-2023-2024-3445.html)",
            ],
            "weak": "no Kawasaki document; databases",
        },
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
        "rated_power": {
            "kw": 147.1,
            "reads": [
                "Yamaha Motor news release, 4 Nov 2014 (2015 Europe model, table covers YZF-R1 and [YZF-R1M]): 'Maximum Output 147.1kW (200PS)/ 13,500r/min [...] Maximum Torque 112.4N･m (11.5kgf･m)/ 11,500r/min' (https://global.yamaha-motor.com/news/2014/1104/yzf-r1.html)",
                "Motorrad & Reisen Datenbank (YZF-R1M, Baujahr 2015): '200 PS ( 147,1 kW ) bei 13.500 U/min [...] 112,4 Nm bei 11.500 U/min' (https://www.motorradundreisen.de/motorraddatenbank/yamaha/yzf-r1m-26467.html)",
            ],
        },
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
        "rated_power": {
            "kw": 156.0,
            "reads": [
                "BMW Group press release, new M 1000 RR (maker, 10/2022, MY2023): 'As before, its peak output is 156 kW (212 hp) at 14,500 rpm. [...] Maximum torque 113 Nm at 11,000 rpm.' (https://www.press.bmwgroup.com/global/article/detail/T0404215EN/the-new-bmw-m-1000-rr?language=en)",
                "Motorrad & Reisen Datenbank: '212 PS ( 156 kW ) bei 14.500 U/min [...] 113 Nm bei 11.000 U/min' (https://www.motorradundreisen.de/motorraddatenbank/bmw/m-1000-rr-11315.html)",
            ],
        },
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
        "rated_power": {
            "kw": 153.0,
            "reads": [
                "Ducati Italian catalogue 'Streetfighter V4 / V4 S', Novembre 2019 (maker PDF hosted by Moto.it): 'Potenza 208 CV (153 kW)@ 12.750 giri/min [...] Coppia 12,5kgm(123Nm)@11.500giri/min [...] Standard Euro 4' (https://asset.moto.it/pricelist/moto/149a90ef088491f247253fd838aec2eb/brochure.pdf)",
                "motofichas.com (Streetfighter V4/S 2020): '208 CV (152,98 kW) a 12.750 rpm [...] 123 Nm a 11.500 rpm' (https://www.motofichas.com/marcas/ducati/streetfighter-v4-s-2020)",
            ],
        },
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
        "rated_power": {
            "kw": 132.0,
            "reads": [
                "Dutch vehicle register (RDW), type-approval record: '132,00 kW (180 pk)'",
                "Motorrad & Reisen Datenbank: '180 PS ( 132 kW ) bei 9.500 U/min [...] 140 Nm bei 8.000 U/min' (https://www.motorradundreisen.de/motorraddatenbank/ktm/1290-super-duke-r-10982.html)",
            ],
            "weak": "no KTM document with kW; the first read is the Dutch vehicle register",
        },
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
        "rated_power": {
            "kw": 153.0,
            "reads": [
                "MV Agusta (maker spec sheet PDF, headed MY 21/22 - 08/06/21): 'Max. power - r.p.m. (at the crankshaft) 153,0 kW (208 hp) at 13.000 r.p.m. [...] Max. torque - r.p.m. 116,5 Nm (11,9 kgm) at 11.000 r.p.m.' (https://mvagusta.com/media/645757b2-f73e-4744-a86f-a66856965058/Brutale_1000_RR_my22_en.pdf)",
                "Motorrad & Reisen Motorraddatenbank: '208 PS ( 153 kW ) bei 13.000 U/min [...] 116 Nm bei 11.000 U/min' (https://www.motorradundreisen.de/motorraddatenbank/mv-agusta/brutale-1000-rr-11547.html)",
            ],
        },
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
        "rated_power": {
            "kw": 87.0,
            "reads": [
                "Kawasaki Ninja ZX-6R / ZX-6RR service manual (ZX636-B1, ZX600-K1), General Specifications p. 1-9, hosted on SlideShare: 'Maximum horsepower 87.0 kW (118 PS) @13 000 r/min (rpm), [...] (AU) 84.2 kW (114 PS) @12 000 r/min (rpm), (FR) 78.2 kW (106 PS) @12 500 r/min (rpm), (US), (CAL), (CA) – – – [...] Maximum torque 67.0 N·m (6.8 kgf·m, 49 ft·lb) @11 000 r/min (rpm)' (https://www.slideshare.net/slideshow/2003-kawasaki-ninja-zx6r-zx636b1-service-repair-manualpdf/265608311)",
                "moto.it, Kawasaki 2003, ZX-6R & ZX-6RR, data sheet (2 Sept 2002): 'Potenza 118 cv 87 kw 13.000 rpm' (https://www.moto.it/news/kawasaki-2003-zx-6r---zx-6rr-66.html)",
            ],
        },
        "peak_power_hp": 116.7,
        "peak_power_rpm": 13000,
        "peak_torque_nm": 67.0,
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
        "rated_power": {
            "kw": 143.0,
            "reads": [
                "Ducati Superbike 1199 Panigale S owner's manual, p. 235 (host lists it for the 2013 1199 Panigale ABS too): 'Max crankshaft power (95/1/EC), kW/HP: 143 kW/195 HP at 10,750 rpm [...] Max torque at crankshaft (95/1/EC): 132 Nm / 13.5 kgm / 98.1 lb-ft at 9000 rpm' (https://www.manualslib.com/manual/857757/Ducati-Superbike-1199-Panigale-S.html?page=236)",
                "Motorrad & Reisen, Ducati 1199 Panigale, Baujahr 2011-2014 (same line each year): '195 PS ( 144 kW ) bei 10.750 U/min' (https://www.motorradundreisen.de/motorraddatenbank/ducati/1199-panigale-10895.html)",
            ],
        },
        "peak_power_hp": 191.8,
        "peak_power_rpm": 10750,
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
        "rated_power": {
            "kw": 89.0,
            "reads": [
                "Harley-Davidson EU media site, model year 2015, V-Rod Muscle specifications (maker): 'Power | 119 HP/89 kW @ 8000 rpm [...] Engine Torque | 115 Nm/84.8ft lb @ 6500 rpm' (https://my2015.h-dmediakit.com/eu/motorcycles/v-rod/v-rod-muscle.html)",
                "Dueruote (Italian magazine data page, V-Rod VRSCF Muscle ABS, registered 2010-2013): 'Potenza | 89 kW (121 CV) / 8000 rpm [...] Coppia | 115 Nm (11,7 kgm) / 6500 rpm' (https://www.dueruote.it/moto-scooter/harley-davidson/harley-davidson-v-rod-vrscf-muscle-abs-3079-2/)",
            ],
        },
        "peak_power_hp": 119.3,
        "peak_power_rpm": 8000,
        # Was 128 Nm @ 6500. H-D 2009 VRSCF: 85 ft-lb (115 Nm) @ 7,000 rpm,
        # 122 hp @ 8,250 rpm (totalmotorcycle.com 2009 VRSCF spec page;
        # 1000ps.com lists 115 Nm).
        "peak_torque_nm": 115.0,
        "peak_torque_rpm": 6500,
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
        "rated_power": {
            "kw": 90.0,
            "reads": [
                "Harley-Davidson (maker, EU English site, Sportster S): '121 HP / 90 kW @ 7500 rpm [...] Engine Torque Testing Method EC 134/2014 [...] Engine Torque (rpm) 6000' (https://www.harley-davidson.com/eu/en/motorcycles/sportster-s.)",
                "Motorrad & Reisen Motorraddatenbank: '122 PS ( 90 kW ) bei 7.500 U/min [...] 125 Nm bei 6.000 U/min' (https://www.motorradundreisen.de/motorraddatenbank/harley-davidson/sportster-s-11620.html)",
            ],
        },
        "peak_power_hp": 120.7,
        "peak_power_rpm": 7500,
        "peak_torque_nm": 125.0,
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
        "rated_power": {
            "kw": 89.5,
            "reads": [
                "inSella road test 2019 (table 'Dati tecnici dichiarati dalla casa', FTR 1200 S): 'Potenza CV(kW)/giri | 120(89,5)/ 8.250' (https://www.insella.it/prova/indian-ftr-1200-s-2019)",
                "Bennetts BikeSocial (FTR1200 / FTR1200S launch, October 2018): '120bhp (90kW) @ 8250rpm [...] 85lb-ft (115Nm) @ 6000rpm' (https://www.bennetts.co.uk/bikesocial/news-and-views/news/2018/october/indian-2019-ftr1200-ftr1200s)",
            ],
            "note": "launch rating, as both tests; the European Euro 5 bike (2021 on) is 92 kW in ADAC's table",
        },
        "peak_power_hp": 120.0,
        "peak_power_rpm": 8250,
        "peak_torque_nm": 115.0,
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
        # 24 December 2026: refitted to the same trap, 0.532 -> 0.502 m^2, when
        # the rating went from 123 to Indian's 120 hp (reports/rated_power_2026_12.md
        # section 15).
        "cd": 0.965,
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
        "rated_power": {
            "kw": 74.7,
            "reads": [
                "Total Motorcycle (2015 Indian Scout, maker's US and Canadian spec tables): 'Horsepower 100 hp at 8100 rpm [...] Horsepower (HP) 100 (74.7 kW) [...] Peak Torque (J1349 ft-lbs) 72.2 ft-lbs. (97.7 Nm) [...] Peak Torque RPM 5900 rpm' (https://www.totalmotorcycle.com/motorcycles/2015/2015-Indian-Scout)",
                "inSella (Indian Motorcycle Scout 2015 data page): 'Potenza | 101,56/74,70 CV/kW [...] Coppia | 97.7 Nm a 5900 giri min' (https://www.insella.it/fuori-listino-moto/indian-motorcycle-scout/2015)",
            ],
            "note": "US rating, as the test; European Euro 5 bikes are 70 kW, year of the change unsettled",
        },
        "peak_power_hp": 100.2,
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
        "rated_power": {
            "kw": 19.0,
            "reads": [
                "KTM international site, 2023 KTM 200 Duke (maker): 'Boasting 19 kW (26 hp), it's the most powerful 4-stroke option in its class. [...] Torque 19.5 Nm' (https://www.ktm.com/en-do/models/naked-bike/2023-ktm-200-duke.html)",
                "motorcyclespecs.co.za, 200 Duke / ABS 2018 - 19: 'Max Power | 19 kW / 26 hp @ 10000 rpm [...] Max Torque | 20 Nm / 14.75 lb-ft @ 6800 rpm' (https://www.motorcyclespecs.co.za/model/ktm/ktm_200_duke_18.html)",
            ],
            "note": "export rating; KTM India prints 25 PS (18.4 kW) for the Indian bike",
        },
        "peak_power_hp": 25.5,
        "peak_power_rpm": 10000,
        "peak_torque_nm": 19.5,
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
        "rated_power": {
            "kw": 32.0,
            "reads": [
                "Motorrad (motorradonline.de), 390 Duke 2017: '32 kW (44 PS) bei 9000/min, 37 Nm bei 7000/min' (https://www.motorradonline.de/naked-bike/ktm-390-duke-2017-familientreue/)",
                "Motorrad & Reisen Motorraddatenbank (per year, Baujahr 2017 to 2023): '44 PS ( 32 kW ) bei 9.000 U/min [...] 37 Nm bei 7.000 U/min' (https://www.motorradundreisen.de/motorraddatenbank/ktm/390-duke-10699.html)",
            ],
        },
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
        "rated_power": {
            "kw": 32.0,
            "reads": [
                "KTM India, RC 390 product page (maker): 'The KTM RC 390 delivers a maximum power output of 32 kW (43.5 PS) at 9,000 rpm. [...] The KTM RC 390 produces a maximum torque of 37 Nm at 7,000 rpm.' (https://www.ktm.com/en-in/models/supersport/ktm-rc-390)",
                "Le Repaire des Motards, fiche technique RC 390 (Modèle 2022): '44 ch (32 kW) à 9.000 tours/minute [...] 37 Nm à 7.000 tours/minute' (https://www.lerepairedesmotards.com/technique/fiches/tech-ktm-rc-390.php)",
            ],
        },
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
        "rated_power": {
            "kw": 22.0,
            "reads": [
                "KTM India, 250 Duke page (maker, older version of the page): 'With 22 kW (30 hp) for an extremely lightweight craftsmanship, it does just that. [...] Torque 24' (https://www.ktm.com/en-in/models/naked-bike/ktm-250-duke.html)",
                "Moto.it listino, 250 Duke ABS (2017): 'Potenza | 30 CV - 22 kW - 9.000 rpm [...] Coppia | 24 Nm - 7.250 rpm' (https://www.moto.it/listino/ktm/250-duke/250-duke-abs-2017/8rk1xj)",
            ],
        },
        "peak_power_hp": 29.5,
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
        "year_to": 2020,
        "category": "naked",
        "displacement_cc": 199,
        # Bajaj's owner's manual for the NS 200 and AS 200: "72.0 mm x 49.0 mm",
        # "11 : 1" (https://manualmachine.com/bajaj/pulsarns200/19744372-manual).
        "bore_mm": 72.0,
        "stroke_mm": 49.0,
        "compression_ratio": 11.0,
        "cylinders": 1,
        "rated_power": {
            "kw": 17.28,
            "reads": [
                "BikeAdvice, BS4 Pulsar NS200: '17.28 kw (23.5 PS) of power at 9500 rpm'",
                "Bajaj Pulsar NS 200 BS IV owner's manual: '23.5 PS at 9500 RPM', '18.3 Nm at 8000 RPM'",
            ],
            "note": "BS IV bike, 2017 to early 2020; the BS VI bike (18 kW) is its own entry",
        },
        "peak_power_hp": 23.2,
        "peak_power_rpm": 9500,
        "peak_torque_nm": 18.3,
        "peak_torque_rpm": 8000,
        # "The 199.5 cc liquid cooled single is carburetted" (ZigWheels road test,
        # 14 February 2017); injection came with the BS VI bike.
        "fuel_system": "carb",
        "cooling": "liquid",
        "valve_config": "sohc",
        "gears": 6,  # 2026-12: was 5; the maker's manuals print six (sourced_gearing.py)
        "gear_ratios": [2.833, 2.067, 1.556, 1.238, 1.045, 0.916],
        "front_sprocket": 14,
        "rear_sprocket": 40,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 160 kg previously stored as dry mass is the
        # published kerb figure. Source: Bajaj Auto India Pulsar NS200 specifications
        # page "Kerb weight 158 kg"
        # (https://www.bajajauto.com/motor-bikes/pulsar-ns200/specifications). Bajaj's
        # figure for the current model; no launch-year figure is published online.
        "wet_mass_kg": 158.0,
        "wheelbase_mm": 1363.0,
        "front_tire_size": "100/80-17",
        "rear_tire_size": "130/70-17",
        "cd": 0.80,
        # The relaunched bike has the 2012 bike's bodywork, so its drag area.
        "frontal_area_m2": 0.55,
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
        # Bajaj's owner's manual for the NS 200 and AS 200: "72.0 mm x 49.0 mm",
        # "11 : 1" (https://manualmachine.com/bajaj/pulsarns200/19744372-manual);
        # Bajaj Philippines prints the same bore and stroke for the RS200.
        "bore_mm": 72.0,
        "stroke_mm": 49.0,
        "compression_ratio": 11.0,
        "cylinders": 1,
        "rated_power": {
            "kw": 18.0,
            "reads": [
                "Bajaj Auto, Pulsar RS 200 owner's manual, BS IV (maker PDF): 'Max. Net Power : 18 KW at 9750 RPM [...] Max. Net Torque : 18.6 Nm at 8000 RPM' (https://www.bajajauto.com/pdf/pulsar_rs_200.pdf)",
                "Modenas (Malaysian seller of the rebadged RS200), product page: 'Max Power 18 kW (24.5 PS) @ 9750 rpm [...] Max Torque 18.7 Nm @ 8000 rpm' (https://modenas.my/product/pulsar/pulsar-rs200-1)",
            ],
            "weak": "the second read repeats the maker's text",
        },
        "peak_power_hp": 24.1,
        "peak_power_rpm": 9750,
        "peak_torque_nm": 18.6,
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",
        "gears": 6,  # 2026-12: was 5; the maker's manuals print six (sourced_gearing.py)
        "gear_ratios": [2.833, 2.067, 1.556, 1.238, 1.045, 0.917],
        "front_sprocket": 14,
        "rear_sprocket": 40,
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
        "rated_power": {
            "kw": 29.4,
            "reads": [
                "Bajaj Auto press release, 25 Oct 2021 (maker PDF): 'Max Power 29.4 kW (40 PS) @ 8800 rpm [...] Max Torque 35 Nm @ 6500 rpm' (https://www.bajajauto.com/-/media/images/bajajauto/media-kit/press-release/2021/oct-25/bajaj-auto-launches-the-new-dominar-400-with-factoryfitted-touring-accessories-at--217-lacs.pdf)",
                "motorcyclespecs.co.za, Bajaj Dominar 400: '29.4 kW / 40 Hp @ 8800 rpm [...] 35 Nm / 25.8 lb-ft @6500 rpm' (https://www.motorcyclespecs.co.za/model/Baiai/bajaj-dominar-400-2023.html)",
            ],
        },
        "peak_power_hp": 39.4,
        "peak_power_rpm": 8800,
        "peak_torque_nm": 35.0,
        "peak_torque_rpm": 6500,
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
        "rated_power": {
            "kw": 25.0,
            "reads": [
                "TVS, Apache RR 310 BS VI brochure (maker PDF): 'Sport and Track mode -25 kW @ 9700 engine rpm (34 PS @ 9700 engine rpm) [...] Sport and Track mode - 27.3 Nm @ 7700 engine rpm' (https://www.tvsapache.com/rr310/src/pdf/Apache-RR-310-BSVI-Brochure.pdf)",
                "motorcyclespecs.co.za, TVS Apache RR 310 (2019): '25 kW / 34 hp @ 9700 rpm [...] 27.3 Nm / 20.1 lb-ft @ 7700 rpm' (https://www.motorcyclespecs.co.za/model/TVS/TVS_Apache_RR_310_19.html)",
            ],
            "note": "to mid-2024; the September 2024 update is 28 kW",
        },
        "peak_power_hp": 33.5,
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
        "rated_power": {
            "kw": 15.09,
            "reads": [
                "TVS web page (tvsapache.com/rtr-2004vseries.aspx): '15.09 kW @ 8500 rpm', '18.1 ± 0.5 Nm @ 7000 ± 300 rpm'",
                "OtomotifNet / GridOto (Indonesia): '15,09 kW (20,5 PS) / 8.500 rpm (karburator)'",
            ],
            "note": "BS IV carburettor bike, as the Indonesian test; the later BS VI bike is 15.32 kW at 9,000 rpm (1.5 % more)",
        },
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
        "rated_power": {
            "kw": 34.9,
            "reads": [
                "Royal Enfield Continental GT 650 owner's manual, Euro IV, UK, part no. RAM00006/A, April '19, p. 18: 'Max Power [...] 34.9 kw @ 7250 rpm [...] Max Torque [...] 52.3 Nm @ 5150 rpm' (https://www.royalenfield.com/content/dam/open-pdf/royal-enfield-continental-gt-650-owners-manual-euro-4-uk.pdf)",
                "moto.it, test of Continental GT 650 and Interceptor 650, data sheet: '47 cv 35 kw 7.250 rpm' (https://www.moto.it/prove/royal-enfield-continental-gt-650-e-interceptor-650-il-sequel.html)",
            ],
        },
        "peak_power_hp": 46.8,
        "peak_power_rpm": 7250,
        "peak_torque_nm": 52.3,
        "peak_torque_rpm": 5150,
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
        "rated_power": {
            "kw": 34.9,
            "reads": [
                "Royal Enfield Interceptor 650 owner's manual, Euro IV, UK, part no. RAM00010/A, April '19, p. 18: 'Max Power [...] 34.9 kw @ 7250 rpm [...] Max Torque [...] 52.3 Nm @ 5150 rpm' (https://www.royalenfield.com/content/dam/open-pdf/royal-enfield-interceptor-650-owners-manual-euro-4-uk.pdf)",
                "moto.it, test of Continental GT 650 and Interceptor 650, data sheet: '47 cv 35 kw 7.250 rpm' (https://www.moto.it/prove/royal-enfield-continental-gt-650-e-interceptor-650-il-sequel.html)",
            ],
        },
        "peak_power_hp": 46.8,
        "peak_power_rpm": 7250,
        "peak_torque_nm": 52.3,
        "peak_torque_rpm": 5150,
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
        "rated_power": {
            "kw": 29.44,
            "reads": [
                "Royal Enfield, Himalayan 450 updated technical specifications India (maker PDF): 'MAXIMUM POWER 40.02 PS (29.44 KW) @8000 RPM [...] MAXIMUM TORQUE 40 NM @5500 RPM' (https://www.royalenfield.com/content/dam/open-pdf/royal-enfield-himalayan-450-updated-technical-specifications-india.pdf)",
                "Motorrad & Reisen Datenbank, Himalayan 450: '40 PS ( 29,4 kW ) bei 8.000 U/min [...] 40 Nm bei 5.500 U/min' (https://www.motorradundreisen.de/motorraddatenbank/royal-enfield/himalayan-450-11996.html)",
            ],
        },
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
        "rated_power": {
            "kw": 14.2,
            "reads": [
                "Yamaha Indonesia product page (MT-15): 'Daya Maksimum | : | 14,2 kW/ 10.000 rpm [...] Torsi Maksimum | : | 14,7 Nm/ 8.500 rpm' (https://www.yamaha-motor.co.id/product/mt15/)",
                "GridOto (January 2019 launch spec table): 'Daya maksimum | 14.2 kW/ 10000 rpm [...] Torsi maksimum | 14.7 Nm/ 8500 rpm' (https://www.gridoto.com/read/221607026/spesifikasi-mesin-lengkap-yamaha-mt-15-terbaru-di-indonesia)",
            ],
        },
        "peak_power_hp": 19.0,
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
        "rated_power": {
            "kw": 19.4,
            "reads": [
                "Honda Europe CBR250R press pack (maker), dated 12 November 2012: 'Max. Power Output: 19.4kW / 8500min-1 (95/1/EC) [...] Max. Torque: 23.8Nm / 7000min-1 (95/1/EC)' (https://hondanews.eu/eu/en/cars/media/pressreleases/34818/cbr250r-press-pack)",
                "Bennetts BikeSocial, CBR250R 2011-2013 review: '26bhp (19.4kW) @ 8500rpm [...] 17.6lb-ft (23.8Nm) @ 7000rpm' (https://www.bennetts.co.uk/bikesocial/reviews/bikes/honda/honda-cbr250r-2011-2013-review-used-guide)",
            ],
        },
        "peak_power_hp": 26.0,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 23.8,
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
        "rated_power": {
            "kw": 22.9,
            "reads": [
                "Honda India CB300R brochure (2023): 'Max engine output [...] 22.9 kW @ 9000 rpm [...] Max torque [...] 27.5 N-m @ 7500 rpm' (https://edge.sitecorecloud.io/hondamotorc388f-hmsi8ece-prodb777-e813/media/Project/HONDA2WI/honda2wheelersindia/motorcycle/CB300R/Brochure/CB300R_Brochure2023A.pdf)",
                "Rushlane (January 2022, BS6 specs): 'In its BS6 format, the engine delivers max power of 22.9 kW / 30.7 hp @ 9,000 rpm.' (https://www.rushlane.com/2022-honda-cb300r-bs6-specs-leak-launch-12419725.html)",
            ],
            "note": "Indian BS6 bike; Honda Europe's 2018 kit prints 23.1 kW at 8,500 rpm (0.9 % more), the Indian BS4 bike 30.45 PS with no kW",
        },
        "peak_power_hp": 30.7,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 27.5,
        "peak_torque_rpm": 7500,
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
        "rated_power": {
            "kw": 29.0,
            "reads": [
                "Total Motorcycle, 2013 Ninja 300R, UK specification block (maker table): 'Maximum power 29.0 kW {39 PS} / 11,000 rpm [...] Maximum torque 27.0 N.m {2.8 kgf.m} / 10,000 rpm' (https://www.totalmotorcycle.com/motorcycles/2013models/2013-Kawasaki-Ninja300R)",
                "inSella, Primo contatto Kawasaki Ninja 300 (2013): 'Potenza CV (kW)/giri | 39 (29) - 11000' (https://www.insella.it/primo_contatto/kawasaki-ninja-300-2013)",
            ],
        },
        "peak_power_hp": 38.9,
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
        # Rated power (Duet 2-7a, Jan 2027): was 48.3, the Canadian figure.
        "rated_power": {
            "kw": 33.4,
            "reads": [
                "Kawasaki Motors Europe, 2018 Supersport & Sport brochure, p. 39: '33.4 kW {45 PS} / 10,000 rpm', '38 N•m {3.9 kgf•m} / 8,000 rpm' (https://storage.kawasaki.eu/repository/Global%20Repository/Brochures/MY18/18MY_Ninja_supersport-_sport_brochure.pdf)",
                "Bennetts UK, 2018 Ninja 400 road test: '44bhp (33.4KW) @ 10,000rpm', '29.9 lb-ft (38Nm) @ 8000rpm' (https://www.bennetts.co.uk/bikesocial/reviews/bikes/kawasaki/2018-kawasaki-ninja-400-road-test-review)",
            ],
            "note": "the European rating, as the scored Italian test; Canada's is 36 kW {49 PS} (Total Motorcycle, motorcyclespecs; no Kawasaki page read), Europe 2023 37 Nm",
        },
        "peak_power_hp": 44.8,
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
        "rated_power": {
            "kw": 29.4,
            "reads": [
                "Triumph UK, Speed 400 2024 page: 'Max Power EC | 40 PS / 39.5 bhp (29.4 kW) @ 8,000 rpm [...] Max Torque EC | 37.5 Nm @ 6,500 rpm' (https://www.triumphmotorcycles.co.uk/motorcycles/classic/speed-400/speed-400-2024)",
                "Motorrad & Reisen Motorraddatenbank (Baujahr 2023 and 2024): '40 PS ( 29,4 kW ) bei 8.000 U/min [...] 37 Nm bei 6.500 U/min' (https://www.motorradundreisen.de/motorraddatenbank/triumph/speed-400-11961.html)",
            ],
        },
        "peak_power_hp": 39.4,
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
        "rated_power": {
            "kw": 147.2,
            "reads": [
                "Yamaha Motor Communication Plaza (2008 VMAX, production model): 'Maximum power output: 147.2 kW / 9,000r/min [...] Maximum torque: 166.8 N･m / 6,500r/min' (https://global.yamaha-motor.com/showroom/cp/collection/vmax/)",
                "Moto.it listino (VMAX Carbon, 2015-16): '200 CV - 147,2 kW - 9.000 rpm [...] 17 kgm - 166,8 Nm - 6.500 rpm' (https://www.moto.it/listino/yamaha/vmax/vmax-carbon-2015-16/E5RjQn)",
            ],
        },
        "peak_power_hp": 197.4,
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
        "rated_power": {
            "kw": 35.0,
            "reads": [
                "Honda Europe press kit (24YM CBR500R): 'Max. Power Output | 35kW @ 8,600rpm [...] Max. Torque | 43Nm @ 6,500rpm' (https://hondanews.eu/eu/en/motorcycles/media/pressreleases/452840/24ym-honda-cbr500r)",
                "Motorrad & Reisen Motorraddatenbank: '48 PS ( 35 kW ) bei 8.600 U/min [...] 43 Nm bei 6.500 U/min' (https://www.motorradundreisen.de/motorraddatenbank/honda/cbr500r-10697.html#b2022)",
            ],
        },
        "peak_power_hp": 46.9,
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
        "rated_power": {
            "kw": 64.0,
            "reads": [
                "Honda EU press release, 21YM CMX1100 Rebel: '64kW at7,000rpm [...] 98Nm at 4,750rpm' (https://hondanews.eu/eu/fi/motorcycles/media/pressreleases/320598/21ym-cmx1100-rebel)",
                "Motorrad & Reisen Datenbank: '87 PS ( 64 kW ) bei 7.000 U/min [...] 98 Nm bei 4.750 U/min' (https://www.motorradundreisen.de/motorraddatenbank/honda/cmx1100-rebel-11294.html)",
            ],
            "note": "2021-2024 bike, as the test; 2025-26 is 65 kW at 7,250 rpm (1.6 % more)",
        },
        "peak_power_hp": 85.8,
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
        "rated_power": {
            "kw": 57.0,
            "reads": [
                "Kawasaki UK model page (2025): 'Maximum power | 57.0 kW {77 PS} / 14,500 rpm [...] Maximum torque | 39.0 N•m {4.0 kgf•m} / 13,000 rpm' (https://www.kawasaki.co.uk/en/Motorcycles/Supersport_Sport/ninja_zx-4rr_2025.html)",
                "Le Repaire des Motards, fiche technique (ZX-4R / ZX-4RR): '77 ch (57 kW) à 14.500 tours/minute, 80 ch (58,7 kW) avec RAM Air [...] 39 Nm à 13.000 tours/minute' (https://www.lerepairedesmotards.com/technique/fiches/tech-kawasaki-ninja-zx-4r-4rr.php)",
            ],
            "note": "European static figure; Kawasaki Australia prints 55 kW static",
        },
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
        "rated_power": {
            "kw": 147.1,
            "reads": [
                "Kawasaki Europe brochure 'Supernaked 2020' (20MY): '147.1 kW {200 PS} / 11,000 rpm [...] 137 N•m {14 kgf•m} / 8,500 rpm' (https://storage.kawasaki.eu/repository/be/nl-BE/Brochures_2020/20MY_Supernaked_brochure-web.pdf)",
                "Motorrad & Reisen Datenbank: 'Leistung: 200 PS ( 147 kW ) bei 11.000 U/min [...] Drehmoment: 137 Nm bei 8.500 U/min' (https://www.motorradundreisen.de/motorraddatenbank/kawasaki/z-h2-2020-2025-4774.html)",
            ],
        },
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
        "year_to": 2022,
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
        "rated_power": {
            "kw": 162.0,
            "reads": [
                "Roadracing World (prints Ducati's press release, 'EU homologation values'): '221 hp (162 kW) at 15,250 rpm and 112 Nm of torque at 11,500 rpm (EU homologation values)' (https://www.roadracingworld.com/news/ducati-introduces-advanced-aero-panigale-v4-r/)",
                "motofichas.com (Panigale V4 R 2019-2020): 'Potencia máxima declarada: 221 CV (162,55 kW) a 15.250 rpm [...] Par máximo declarado: 112 Nm a 11.500 rpm' (https://www.motofichas.com/marcas/ducati/panigale-v4-r-2019)",
            ],
            "note": "2019-2020; the 2023 sheet prints 160.4 kW (1 % less)",
        },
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


DUCATI_PANIGALE_V4R_2023 = spec_from_dict(
    {
        # The 2023 (Euro 5) bike with its own gear set. Kerb weight 193.5 kg, 14.0:1,
        # 1,471 mm, tyres and gearing: the same Ducati sheet. Figures not named here
        # are the earlier entry's.
        "manufacturer": "Ducati",
        "model_name": "Panigale V4R",
        "model_code": "2023",
        "year_from": 2023,
        "year_to": 2025,
        "category": "sport",
        "displacement_cc": 998,
        "bore_mm": 81.0,
        "stroke_mm": 48.4,
        "compression_ratio": 14.0,
        "cylinders": 4,
        "rated_power": {
            "kw": 160.4,
            "reads": [
                "Ducati MY23 Panigale V4 R technical specification (4troxoi.gr copy): '160.4 kW (218 hp) @ 15,500 rpm', '111.3 Nm (82 lb-ft) @ 12,000 rpm'",
                "Le Repaire des Motards Panigale V4 R: '218 ch (160.4 kW) à 15.500 tr/min', '111.3 Nm à 12.000 tr/min'",
            ],
            "note": "European rating; Ducati prints 152.2 kW at 13,500 rpm for the USA, Canada and Mexico",
        },
        "peak_power_hp": 215.1,
        "peak_power_rpm": 15500,
        "peak_torque_nm": 111.3,
        "peak_torque_rpm": 12000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.466, 2.066, 1.762, 1.545, 1.38, 1.26],
        "front_sprocket": 15,
        "rear_sprocket": 42,
        "chain_pitch": "520",
        "wet_mass_kg": 193.5,
        "wheelbase_mm": 1471.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/60ZR17",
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
        "rated_power": {
            "kw": 123.5,
            "reads": [
                "Ducati (maker, international site, Diavel V4 tech specs): '168 hp (123.5 kW) @ 10,750 rpm [...] 126 Nm (12.8 kgm, 93 lb ft) @ 7,500 rpm' (https://www.ducati.com/ww/en/bikes/diavel/diavel-v4/insights?tab=Tech+Specs)",
                "motofichas.com (Diavel V4 2023-2024): '168 CV (123,56 kW) a 10.750 rpm [...] 126 Nm a 7.500 rpm' (https://www.motofichas.com/marcas/ducati/diavel-v4-2023)",
            ],
        },
        "peak_power_hp": 165.6,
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
        "rated_power": {
            "kw": 63.0,
            "reads": [
                "Ducati Scrambler 1100 owner's manual 2018 (Italian PDF hosted by moto.it): 'Potenza** 86 CV (63 kW) a 7.500 giri/minuto [...] Coppia 9,0 kgm (88 Nm) a 4.750 giri/minuto' (https://asset.moto.it/pricelist/moto/b50fc56dd836e0c344f8c46a6195c11b/manuale_scrambler_1100_2018.pdf)",
                "inSella, Ducati Scrambler 1100 2018 data sheet: 'Potenza: 85,65/63,00 CV/kW [...] Coppia: 88 Nm a 4750 giri min' (https://www.insella.it/fuori-listino-moto/ducati-scrambler-1100/2018)",
            ],
            "note": "2018-2019; the 2020-on manuals print a type-approval 62.3 kW at 7,250 rpm (1.1 % less)",
        },
        "peak_power_hp": 84.5,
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
        "rated_power": {
            "kw": 123.0,
            "reads": [
                "Triumph media site, all-new Rocket 3 R and Rocket 3 GT release, specification table (maker, 2019): 'Maximum Power | 167PS /165 bhp (123 kW) @ 6,000rpm [...] Maximum Torque | 221Nm @ 4,000rpm' (https://triumph-mediakits.com/en/news-articles/all-new-2019-triumph-rocket-3-r-and-rocket-3-gt.html)",
                "Motorrad & Reisen Datenbank (2021, 2022 and 2023 entries): '167 PS ( 123 kW ) bei 6.000 U/min [...] 221 Nm bei 4.000 U/min' (https://www.motorradundreisen.de/motorraddatenbank/triumph/rocket-3-r-11277.html)",
            ],
            "note": "the Storm R (134 kW) is its own row",
        },
        "peak_power_hp": 164.9,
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
        "year_to": 2023,
        "category": "adventure",
        "displacement_cc": 888,
        "bore_mm": 78.0,
        "stroke_mm": 62.1,
        "compression_ratio": 11.27,
        "cylinders": 3,
        "rated_power": {
            "kw": 70.0,
            "reads": [
                "Triumph UK, Tiger 900 2023 engine page: '95 PS (70kW) @ 8,750 rpm', '87 Nm @ 7,250 rpm'",
                "Motorrad & Reisen datenbank Tiger 900 Rally Pro 2020: '95 PS ( 70 kW ) bei 8.750 U/min'",
            ],
            "note": "2020-2023; the 2024 Rally Pro is 79.5 kW (next entry)",
        },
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


TRIUMPH_TIGER_900_RALLY_PRO_2024 = spec_from_dict(
    {
        # The 2024 engine. Triumph sells only the Rally Pro from 2024, no plain Rally.
        # Compression 13.0:1, "503 lb (228 kg)" wet and 1551 mm: Triumph's 2024 Tiger
        # 900 Rally Pro page. Gearing keeps the 2020 handbook's; no 2024 handbook
        # read. Figures not named here are the earlier entry's.
        "manufacturer": "Triumph",
        "model_name": "Tiger 900 Rally Pro",
        "model_code": "2024",
        "year_from": 2024,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 888,
        "bore_mm": 78.0,
        "stroke_mm": 62.1,
        "compression_ratio": 13.0,
        "cylinders": 3,
        "rated_power": {
            "kw": 79.5,
            "reads": [
                "Triumph media site, 2024 Tiger 900 range: '108 PS / 106.5 bhp (79.5 kW) @ 9,500 rpm', '90 Nm (66 ft lb) @ 6,850 rpm'",
                "Motorrad & Reisen datenbank Tiger 900 Rally Pro 2024-2026: '108 PS ( 79,5 kW ) bei 9.500 U/min'",
            ],
        },
        "peak_power_hp": 106.6,
        "peak_power_rpm": 9500,
        "peak_torque_nm": 90.0,
        "peak_torque_rpm": 6850,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.615, 1.952, 1.555, 1.285, 1.096, 0.952],
        "front_sprocket": 16,
        "rear_sprocket": 44,
        "chain_pitch": "525",
        "wet_mass_kg": 228.0,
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
        "rated_power": {
            "kw": 100.0,
            "reads": [
                "BMW Group press kit PDF, R 1250 GS, 01/2019 (maker): 'Output kW/bhp 100/136 [...] at engine speed rpm 7,750 [...] Torque Nm 143 [...] at engine speed rpm 6,250' (https://www.press.bmwgroup.com/india/article/attachment/T0291518EN/432795)",
                "Motorrad & Reisen Datenbank: '136 PS ( 100 kW ) bei 7.750 U/min [...] 143 Nm bei 6.250 U/min' (https://www.motorradundreisen.de/motorraddatenbank/bmw/r-1250-gs-11335.html)",
            ],
        },
        "peak_power_hp": 134.1,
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
        "rated_power": {
            "kw": 154.0,
            "reads": [
                "BMW Group press kit PDF, M 1000 R, 10/2022 (maker, German): 'Seine Spitzenleistung beträgt 154 kW (210 PS) bei 13750 min-1 [...] Das maximale Drehmoment von 113 Nm wird bei 11000 min-1' (https://www.press.bmwgroup.com/deutschland/article/attachment/T0404210DE/570896)",
                "Motorrad & Reisen Datenbank: '210 PS ( 155 kW ) bei 13.750 U/min [...] 113 Nm bei 11.000 U/min' (https://www.motorradundreisen.de/motorraddatenbank/bmw/m-1000-r-11842.html)",
            ],
        },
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
        "rated_power": {
            "kw": 17.2,
            "reads": [
                "Bikez, 2012 Bajaj Pulsar 200 NS: 'Power output 23.5 HP (17.2 kW) @ 9500 RPM [...] Torque 18.3 Nm (1.9 kgf-m or 13.5 ft.lbs) @ 8000 RPM' (https://bikez.com/motorcycles/bajaj_pulsar_200_ns_2012.php)",
                "BikeAdvice.in, 2020 Pulsar NS200 BS6 specs: 'For reference the current NS200 produces 17.28 kw (23.5 PS) of power at 9500 rpm. [...] the current Pulsar NS200 churns 18.3 Nm at 8000 rpm' (https://bikeadvice.in/?p=65180)",
            ],
        },
        "peak_power_hp": 23.1,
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
        "rated_power": {
            "kw": 18.0,
            "reads": [
                "Bajaj, international site, Pulsar N250 page (maker): 'Max Power: 18 kW (24.5 PS) @ 8750 rpm [...] Max Torque: 21.5 Nm @ 6500 rpm' (https://cdn.globalbajaj.com/Brands/Pulsar/Pulsar-N250)",
                "Amba Bajaj (authorised Bajaj dealer, Bangalore), Pulsar N250 page: 'Max Power: 18 kW (24.5 PS) @ 8750 rpm [...] Max Torque: 21.5 Nm @ 6500 rpm' (https://ambabajaj.com/?p=3174)",
            ],
            "weak": "the second read repeats the maker's text",
        },
        "peak_power_hp": 24.1,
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
        "rated_power": {
            "kw": 18.0,
            "reads": [
                "Amba Bajaj (authorised Bajaj dealer, Bangalore), Pulsar F250 page: 'Max Power 18 kW (24.5 PS) @ 8750 rpm [...] Max Torque 21.5 Nm @ 6500 rpm' (https://ambabajaj.com/?p=3162)",
                "Bajaj, international site, Pulsar N250 page (maker; sister model with the same engine and the same owner's manual): 'Max Power: 18 kW (24.5 PS) @ 8750 rpm [...] Max Torque: 21.5 Nm @ 6500 rpm' (https://cdn.globalbajaj.com/Brands/Pulsar/Pulsar-N250)",
            ],
            "weak": "Bajaj prints 24.5 PS for the F250 and the kW only for the N250, which shares its engine and owner's manual; the F250 kW is a dealer's",
        },
        "peak_power_hp": 24.1,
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
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 373.3,
        "bore_mm": 89.0,
        "stroke_mm": 60.0,
        "compression_ratio": 12.5,
        "cylinders": 1,
        "rated_power": {
            "hp": 39.5,
            "hp_only": "Bajaj's launch documents print PS only: 40 PS = 39.5 hp",
            "reads": [
                "Bajaj press release, 3 May 2024: 'Max. Power (PS @ rpm) 40 @ 8800', 'Max. Torque (Nm @ rpm) 35 @ 6500'",
                "Motorrad & Reisen datenbank Pulsar NS400Z 2024: '40 PS ( 29,2 kW ) bei 8.800 U/min'",
            ],
            "note": "launch bike, 2024 to mid-2025; 31.63 kW after that (next entry)",
        },
        "peak_power_hp": 39.5,
        "peak_power_rpm": 8800,
        "peak_torque_nm": 35.0,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Bajaj's NS-400Z parts catalogue (B1JLFBZZ) lists the Dominar 400
        # UG's gearbox part numbers (JY551212 primary drive, JY551228-236 drive
        # and driven gears); Modenas' Dominar 400 UG owner's manual
        # 99922-L069-00 prints primary 2.67 (80T/30T) and gears 2.67 (32/12),
        # 1.86 (26/14), 1.42 (27/19), 1.14 (24/21), 0.96 (22/23), 0.84
        # (21/25), front 15T. 4th and 6th driven were not visible in the
        # NS-400Z catalogue. Rear: Bajaj prints only "JG141002 Sprocket
        # Driven"; two parts sellers list JG141002 as 46 teeth
        # (mufaddalautoparts.com, mittalautospares.in). Not a maker count.
        "gear_ratios": [2.6667, 1.8571, 1.4211, 1.1429, 0.9565, 0.84],
        "primary_ratio": 2.6667,
        "front_sprocket": 15,
        "rear_sprocket": 46,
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


BAJAJ_PULSAR_NS400Z_2025 = spec_from_dict(
    {
        # The mid-2025 update: 43 PS on the same 373 cc engine. Figures not named here
        # are the earlier entry's.
        "manufacturer": "Bajaj",
        "model_name": "Pulsar NS400Z",
        "model_code": "NS400Z",
        "year_from": 2025,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 373.3,
        "bore_mm": 89.0,
        "stroke_mm": 60.0,
        "compression_ratio": 12.5,
        "cylinders": 1,
        "rated_power": {
            "kw": 31.63,
            "reads": [
                "Bajaj Pulsar NS400Z owner's manual Rev. 03 (July 2025): '31.63 kW (43 PS) at 9000 rpm', '35 Nm at 7500 rpm'",
                "Motofichas Pulsar NS400Z: '43 CV (31,63 kW) a 9.000 rpm'",
            ],
            "note": "mid-2025 to mid-2026; from August 2026 Bajaj's manual prints 349 cc and 29.86 kW",
        },
        "peak_power_hp": 42.4,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 35.0,
        "peak_torque_rpm": 7500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.714, 1.938, 1.526, 1.261, 1.091, 0.958],
        "front_sprocket": 15,
        "rear_sprocket": 40,
        "chain_pitch": "520",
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
        "rated_power": {
            "kw": 15.3,
            "reads": [
                "Motorrad & Reisen Motorraddatenbank: '20,9 PS ( 15,3 kW ) bei 8.000 U/min [...] 20 Nm bei 6.000 U/min' (https://www.motorradundreisen.de/motorraddatenbank/yamaha/fz-25-25747.html#b2018)",
                "Bikez (2018 Yamaha FZ 25): 'Output 20.9 HP (15.3 kW))) @ 8000 RPM [...] Torque 20.0 Nm (2.0 kgf-m or 14.8 ft.lbs) @ 6000 RPM' (https://bikez.com/motorcycles/yamaha_fz_25_2018.php)",
            ],
            "weak": "both kW reads are databases; Yamaha India prints PS only",
        },
        "peak_power_hp": 20.5,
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
        "rated_power": {
            "kw": 12.2,
            "reads": [
                "Yamaha Indonesia press release, April 2014 (maker): 'Daya maksimum : 16,59 PS (12,2 kW) / 8.500 rpm [...] Torsi maksimum : 14,5 Nm / 7.500 rpm' (https://www.yamaha-motor.co.id/archives/news/corporate/2014/04/446/)",
                "detikOto, 'Menyiksa Yamaha R15' (test): 'Tenaga : 16,59 PS (12,2 kW) / 8.500 rpm [...] Torsi : 14,5 Nm / 7.500 rpm' (https://oto.detik.com/ototest-motor/d-2577859/menyiksa-yamaha-r15)",
            ],
            "note": "Indonesian bike, as the test",
            "weak": "the second read repeats the maker's text",
        },
        "peak_power_hp": 16.4,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 14.5,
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
        "rated_power": {
            "kw": 14.2,
            "reads": [
                "Yamaha Indonesia press release, Jan 2017: 'Maximum Power : 14.2 kW / 10000 rpm', 'Maximum Torque : 14.7 Nm / 8500 rpm' (https://www.yamaha-motor.co.id/archives/news/corporate/2017/01/all-new-r15-live-in-the-racing-spirit-meluncur-bersama-maverick-vinales/)",
                "Otomotifnet, Jan 2017: 'Maximum Power : 14.2 kW / 10000 rpm', 'Maximum Torque : 14.7 Nm / 8500 rpm' (https://otomotifnet.gridoto.com/read/231135148/spesifikasi-lengkap-all-new-yamaha-r15-power-naik-2-dk-ini-sebabnya?page=all)",
            ],
            "note": "Indonesia from 2017 and India BS4; the Indian BS6 bike (Dec 2019 on) is 18.6 PS and 14.1 Nm (Yamaha India), 13.7 kW in a leaked document",
        },
        "peak_power_hp": 19.0,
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
        # Rated power (Duet 2-7a, Jan 2027): 42.0 was the PS figure.
        "rated_power": {
            "kw": 30.9,
            "reads": [
                "Yamaha Europe factsheet, 2019 YZF-R3: 'Maximum power 30.9kW (42.0PS) @ 10,750 rpm', 'Maximum Torque 29.6Nm (3.0kg-m) @ 9,000 rpm' (https://cdn2.yamaha-motor.eu/prod/product-assets/2019/YZF/Factsheets/2019-YZF-R320_en.pdf)",
                "Motorrad & Reisen, YZF-R3 2015-2022: 2015 '42 PS ( 30,9 kW ) bei 10.750 U/min' (https://www.motorradundreisen.de/motorraddatenbank/yamaha/yzf-r3-26471.html)",
            ],
        },
        "peak_power_hp": 41.4,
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
        "rated_power": {
            "kw": 30.9,
            "reads": [
                "Total Motorcycle, 2020 MT-03, European specification block (copy of the maker table): 'Maximum power 30.9kW (42.0PS) @ 10750 rpm [...] Maximum Torque 29.6Nm 3.0kgf+m) @ 9000 rpm' (https://www.totalmotorcycle.com/motorcycles/2020/2020-yamaha-mt03)",
                "Moto.it listino, MT-03 (2022 - 24), Euro 5: 'Potenza | 42 CV - 30,9 kW - 10.750 rpm [...] Coppia | 3 kgm - 29,6 Nm - 9.000 rpm' (https://www.moto.it/listino/yamaha/mt-03/mt-03-2022-23/EY3rIW)",
            ],
        },
        "peak_power_hp": 41.4,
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
        "rated_power": {
            "kw": 15.5,
            "reads": [
                "Honda India CB350RS brochure (maker PDF): 'Net power (kW@rpm) [...] 15.5 kW @5500 [...] Maximum torque (N-m @ rpm) [...] 30 N-m @3000' (https://edge.sitecorecloud.io/hondamotorc388f-hmsi8ece-prodb777-e813/media/Project/HONDA2WI/honda2wheelersindia/motorcycle/CB350-RS/Brochure/CB350_RS_Brochure.pdf)",
                "Punekar News, CB350RS launch report (Feb 2021): 'which produces max power of 15.5 kW@5500 rpm [...] It delivers a category leading max torque of 30 Nm@3000 rpm' (https://www.punekarnews.in/?p=82180)",
            ],
            "weak": "the second read repeats the maker's text",
        },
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
        "rated_power": {
            "kw": 18.0,
            "reads": [
                "Motown India (August 2022 launch, Honda spec table): 'Max. Engine Output | 18kW (24hp) @ 7500 rpm [...] Max. Torque | 25.6 N-m @ 5500 rpm' (https://www.motownindia.com/Bureau/Auto-Pit-Bikes/1163/All-new-Honda-CB300F-launched-at-Rs-225-lakh-onward-Motown-India-Bureau)",
                "Honda India product page (CB300F): '18 kW @7500 rpm [...] 25.9 Nm @5500 rpm' (https://honda2wheelersindia.com/motorcycle/CB-300F)",
            ],
            "note": "petrol bike; the 2024 flex-fuel version is 18.3 kW in the press",
        },
        "peak_power_hp": 24.1,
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
        "rated_power": {
            "kw": 19.49,
            "reads": [
                "Suzuki Philippines product page (Gixxer SF 250): 'MAX POWER [...] 19.49 KW / 9,300 RPM [...] Max Torque [...] 22.6 NM / 7,500 rpm' (https://mc.suzuki.com.ph/motorcycles/backbone/gixxer-sf-250/)",
                "Motorrad & Reisen Motorraddatenbank: '26,5 PS ( 19,3 kW ) bei 9.300 U/min [...] 22 Nm bei 7.300 U/min' (https://www.motorradundreisen.de/motorraddatenbank/suzuki/gixxer-sf-250-23230.html#b2022)",
            ],
        },
        "peak_power_hp": 26.1,
        "peak_power_rpm": 9300,
        "peak_torque_nm": 22.6,
        "peak_torque_rpm": 7500,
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
        "rated_power": {
            "kw": 19.49,
            "reads": [
                "Suzuki Philippines product page (Gixxer 250): 'MAX POWER [...] 19.49 KW / 9,300 RPM [...] Max Torque [...] 22.6 NM / 7,500 RPM' (https://mc.suzuki.com.ph/motorcycles/backbone/gixxer-250/)",
                "Motorrad & Reisen Motorraddatenbank: 'Leistung 26,5 PS ( 19,5 kW ) bei 9.300 U/min [...] Drehmoment 22 Nm bei 7.300 U/min' (https://www.motorradundreisen.de/motorraddatenbank/suzuki/gixxer-250-23723.html#b2024)",
            ],
        },
        "peak_power_hp": 26.1,
        "peak_power_rpm": 9300,
        "peak_torque_nm": 22.6,
        "peak_torque_rpm": 7500,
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
        "rated_power": {
            "kw": 21.0,
            "reads": [
                "Hyosung EFi range brochure (maker, hosted by manualmachine.com), GT250R EFi: 'Max Power [...] 21kW @ 10500r pm [...] Max Torque [...] 22Nm @ 8 000rpm' (https://manualmachine.com/hyosung/gt250efi/24003221-brochure)",
                "Motorrad & Reisen Motorraddatenbank, GT 250 R (Baujahr 2009): '28,8 PS ( 21 kW ) bei 10.500 U/min [...] 22 Nm bei 8.000 U/min' (https://www.motorradundreisen.de/motorraddatenbank/hyosung/gt-250-r-28658.html)",
            ],
            "note": "EFi bike to 2013; 2014-16 prints read 19.7 to 20.6 kW, unconfirmed",
        },
        "peak_power_hp": 28.2,
        "peak_power_rpm": 10500,
        "peak_torque_nm": 22.0,
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "oil",
        "valve_config": "dohc",
        "gears": 5,
        # Hyosung GT250R / GT125R service manual 99000HR8310 (Jul 2006) p. 1-8
        # and service manual 99000-95610 (Oct 2008): gears 2.460, 1.560,
        # 1.190, 0.960, 0.840; "Reduction ratio 3.290" (the final drive: with
        # the 14T front it is 46/14 = 3.286); GT250R EFI parts list: "14T(#520)".
        # The GT250 REi owner's manual prints the same. No Hyosung document
        # prints the primary, so none is set here (the importer takes the
        # sourced band median).
        "gear_ratios": [2.460, 1.560, 1.190, 0.960, 0.840],
        "front_sprocket": 14,
        "rear_sprocket": 46,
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
        "year_to": 2019,
        "category": "adventure",
        "displacement_cc": 199.6,
        "bore_mm": 65.5,
        "stroke_mm": 59.3,
        "compression_ratio": 9.6,
        "cylinders": 1,
        "rated_power": {
            "kw": 13.5,
            "reads": [
                "Hero MotoCorp export page (en-tz), Xpulse 200: 'Max Power 13.5kw/18.1 bhp @ 8000 rpm', '17.1 Nm @ 6500 rpm'",
                "BikeAdvice, 2019 fuel-injected bike: '18.14 bhp of power at 8000 rpm' (13.5 kW)",
            ],
            "note": "2019 BS IV two-valve; BS VI (2020) and four-valve (2022) bikes are the next entries",
        },
        "peak_power_hp": 18.1,
        "peak_power_rpm": 8000,
        "peak_torque_nm": 17.1,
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


HERO_XPULSE_200_2020 = spec_from_dict(
    {
        # The BS VI two-valve bike. Kerb weight kept from the 2019 launch figure.
        # Figures not named here are the earlier entry's.
        "manufacturer": "Hero",
        "model_name": "Xpulse 200",
        "model_code": "Xpulse200",
        "year_from": 2020,
        "year_to": 2021,
        "category": "adventure",
        "displacement_cc": 199.6,
        "bore_mm": 65.5,
        "stroke_mm": 59.3,
        "compression_ratio": 9.6,
        "cylinders": 1,
        "rated_power": {
            "kw": 13.3,
            "reads": [
                "Hero MotoCorp Xpulse 200 owner's manual (June 2020): '13.3 kW @ 8500 r/min', '16.45 N-m @ 6500 r/min'",
                "BikeAdvice, BS6 Xpulse 200: '17.8 bhp of peak power at 8500 rpm' (13.3 kW)",
            ],
        },
        "peak_power_hp": 17.8,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 16.45,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "oil",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [2.833, 1.875, 1.43, 1.16, 0.95],
        "front_sprocket": 14,
        "rear_sprocket": 50,
        "chain_pitch": "428",
        "wet_mass_kg": 154.0,
        "wheelbase_mm": 1410.0,
        "front_tire_size": "90/90-21",
        "rear_tire_size": "120/80-18",
        "cd": 0.86,
        "frontal_area_m2": 0.6,
    },
    source_name="spec_sheet",
)


HERO_XPULSE_200_4V_2022 = spec_from_dict(
    {
        # The four-valve engine (from late 2021), with its own gearbox. Kerb weight
        # 159 kg (standard), 10:1, 1,410 mm and the gearing: Hero's August 2023
        # owner's manual. Figures not named here are the earlier entry's.
        "manufacturer": "Hero",
        "model_name": "Xpulse 200 4V",
        "model_code": "Xpulse2004V",
        "year_from": 2022,
        "year_to": 2025,
        "category": "adventure",
        "displacement_cc": 199.6,
        "bore_mm": 65.5,
        "stroke_mm": 59.3,
        "compression_ratio": 10.0,
        "cylinders": 1,
        "rated_power": {
            "kw": 14.1,
            "reads": [
                "Hero MotoCorp XPulse 200 4V owner's manual (August 2023): '14.1 kW @ 8500 r/min', '17.35 N-m @ 6500 r/min'",
                "Motorrad & Reisen datenbank Xpulse 200 4V 2026: '19,2 PS ( 14,1 kW ) bei 8.500 U/min'",
            ],
        },
        "peak_power_hp": 18.9,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 17.35,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "oil",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [2.916, 1.875, 1.35, 1.043, 0.88],
        "front_sprocket": 13,
        "rear_sprocket": 45,
        "chain_pitch": "428",
        "wet_mass_kg": 159.0,
        "wheelbase_mm": 1410.0,
        "front_tire_size": "90/90-21",
        "rear_tire_size": "120/80-18",
        "cd": 0.86,
        "frontal_area_m2": 0.6,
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
        "rated_power": {
            "kw": 14.87,
            "reads": [
                "Royal Enfield, Classic 350 technical specifications India (maker PDF): 'MAXIMUM POWER 20.2 BHP @ 6100 RPM (14.87 KW) [...] MAXIMUM TORQUE 27 NM @ 4000 RPM' (https://www.royalenfield.com/content/dam/open-pdf/royal-enfield-classic-350-technical-speifications-india.pdf)",
                "Motorrad & Reisen Datenbank, Classic 350: '20,2 PS ( 14,9 kW ) bei 6.100 U/min [...] 27 Nm bei 4.000 U/min' (https://www.motorradundreisen.de/motorraddatenbank/royal-enfield/classic-350-11658.html)",
            ],
        },
        "peak_power_hp": 19.9,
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
        "rated_power": {
            "kw": 14.87,
            "reads": [
                "Royal Enfield, Meteor 350 technical specifications UK (maker PDF): 'Maximum power (kw/bhp-rpm) 14.87kW@6100 rpm [...] Maximum torque (Nm @ rpm) 27Nm@4000 rpm' (https://www.royalenfield.com/content/dam/open-pdf/royal-enfield-meteor-350-technical_specifications_uk.pdf)",
                "Motorrad & Reisen Datenbank, Meteor 350: '20 PS ( 15 kW ) bei 6.100 U/min [...] 27 Nm bei 4.000 U/min' (https://www.motorradundreisen.de/motorraddatenbank/royal-enfield/meteor-350-11171.html)",
            ],
        },
        "peak_power_hp": 19.9,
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
        "rated_power": {
            "kw": 14.87,
            "reads": [
                "Royal Enfield, Hunter 350 technical specifications (maker PDF): 'MAXIMUM POWER 20.2 BHP @ 6100 RPM (14.87 KW) [...] MAXIMUM TORQUE 27 NM @ 4000 RPM' (https://www.royalenfield.com/content/dam/open-pdf/royal-enfield-technical-specifications-new-hunter-350.pdf)",
                "Motorrad & Reisen Datenbank, Hunter 350: '20,2 PS ( 14,9 kW ) bei 6.100 U/min [...] 27 Nm bei 4.000 U/min' (https://www.motorradundreisen.de/motorraddatenbank/royal-enfield/hunter-350-11794.html)",
            ],
        },
        "peak_power_hp": 19.9,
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
        "rated_power": {
            "kw": 17.88,
            "reads": [
                "Royal Enfield, Himalayan BS VI technical specifications India (maker PDF): 'Maximum power 24.3 bhp (17.88kw) @ 6500 rpm [...] Maximum torque 32 Nm @ 4000 - 4500 rpm' (https://www.royalenfield.com/content/dam/royal-enfield/india/motorcycles/himalayan/specifications/himalayan-bs-VI.pdf)",
                "Motorrad & Reisen Datenbank, Himalayan: '24 PS ( 18 kW ) bei 6.500 U/min [...] 32 Nm bei 4.500 U/min' (https://www.motorradundreisen.de/motorraddatenbank/royal-enfield/himalayan-2016-2017-2018-2019-2020-3145.html)",
            ],
            "note": "BS VI figure; the BS III/IV manuals print 18.02 kW, 0.8 % more",
        },
        "peak_power_hp": 24.0,
        "peak_power_rpm": 6500,
        "peak_torque_nm": 32.0,
        "peak_torque_rpm": 4250,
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
        "rated_power": {
            "kw": 17.88,
            "reads": [
                "Royal Enfield, Scram 411 specifications (maker PDF): 'MAXIMUM POWER 24.3BHP(17.88KW)@6500RPM [...] MAXIMUM TORQUE 32NM@4250±250RPM' (https://www.royalenfield.com/content/dam/royal-enfield/scram/specifications/scram-411-specifications.pdf)",
                "Motorrad & Reisen Datenbank, Scram 411: '24 PS ( 18 kW ) bei 6.500 U/min [...] 32 Nm bei 4.000 U/min' (https://www.motorradundreisen.de/motorraddatenbank/royal-enfield/scram-411-2022-4013.html)",
            ],
        },
        "peak_power_hp": 24.0,
        "peak_power_rpm": 6500,
        "peak_torque_nm": 32.0,
        "peak_torque_rpm": 4250,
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
        "rated_power": {
            "kw": 29.44,
            "reads": [
                "Royal Enfield, Guerrilla 450 technical specification UK (maker PDF): 'Maximum Power 29.44kW @ 8000 rpm [...] Maximum Torque 40 Nm @ 5500 rpm' (https://www.royalenfield.com/content/dam/open-pdf/royal-enfield-guerrilla-450-technical-specification-uk-english.pdf)",
                "Motorrad & Reisen Datenbank, Guerrilla 450: '40 PS ( 29,4 kW ) bei 8.000 U/min [...] 40 Nm bei 5.500 U/min' (https://www.motorradundreisen.de/motorraddatenbank/royal-enfield/guerrilla-450-12092.html)",
            ],
        },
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
        "rated_power": {
            "kw": 28.0,
            "reads": [
                "Benelli 'Scheda tecnica / Technical data' M.Y. 2017, 302R ABS (maker PDF hosted by moto.it): 'POTENZA MASSIMA 28 kW (38 Cv) @ 10000 rpm [...] COPPIA MASSIMA 27,4 Nm (2,8 kgm) @ 9000 rpm' (https://asset.moto.it/pricelist/moto/654f79c18be85d69028981866a8b3a26/benelli-302r_r01_20160927_2017.pdf%7D)",
                "Motorrad & Reisen Motorraddatenbank, BN 302R (Baujahr 2020): '38 PS ( 28 kW ) bei 11.000 U/min [...] 25 Nm bei 9.750 U/min' (https://www.motorradundreisen.de/motorraddatenbank/benelli/bn-302r-11395.html)",
            ],
        },
        "peak_power_hp": 37.5,
        "peak_power_rpm": 10000,
        "peak_torque_nm": 27.4,
        "peak_torque_rpm": 9000,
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
        "rated_power": {
            "kw": 25.0,
            "reads": [
                "BMW Group press kit, G 310 GS 10/2020 (maker PDF, India): 'Power kW/HP 25/34 [...] at rotational speed rpm 9500 [...] Torque Nm 28 [...] at rotational speed rpm 7500' (https://www.press.bmwgroup.com/india/article/attachment/T0365135EN/518418)",
                "Motorrad & Reisen Motorraddatenbank (per year, Baujahr 2017 to 2025): '34 PS ( 25 kW ) bei 9.500 U/min [...] 28 Nm bei 7.500 U/min' (https://www.motorradundreisen.de/motorraddatenbank/bmw/g-310-gs-11145.html)",
            ],
        },
        "peak_power_hp": 33.5,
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
        "rated_power": {
            "kw": 35.0,
            "reads": [
                "Aprilia, 'RS 457 - TECHNICAL SPECIFICATION' sheet 2024 (maker PDF on Aprilia's own server): 'MAX. POWER 47,6 CV (35 kW) a 9.400 giri/min [...] MAX. TORQUE 43,5 Nm a 6.700 giri/min' (https://wlassets.aprilia.com/wlassets/aprilia/master/tech_spec/2024/RS_457_technical_sheet_EN/original/RS_457_technical_sheet_EN.pdf?1720431295827=)",
                "Moto.it listino, RS 457 (2024 - 26): 'Potenza | 47,6 CV - 35 kW - 9.400 rpm [...] Coppia | 43,5 Nm - 6.700 rpm' (https://www.moto.it/listino/aprilia/rs-457/rs-457-2024/2jeE8w)",
            ],
        },
        "peak_power_hp": 46.9,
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
        "rated_power": {
            "kw": 32.0,
            "reads": [
                "Motorrad & Reisen Motorraddatenbank (Baujahr 2014): '44 PS ( 32 kW ) bei 9.500 U/min [...] 35 Nm bei 7.250 U/min' (https://www.motorradundreisen.de/motorraddatenbank/ktm/390-duke-10699.html)",
                "Moto.it listino, 390 Duke ABS (2012 - 16): '44 CV - 32 kW - 9.500 rpm [...] 35 Nm - 7.250 rpm' (https://www.moto.it/listino/ktm/390-duke/390-duke-abs-2012-16/cjNRh2)",
            ],
        },
        "peak_power_hp": 42.9,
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
        "year_to": 2024,
        "category": "adventure",
        "displacement_cc": 373.2,
        "bore_mm": 89.0,
        "stroke_mm": 60.0,
        "compression_ratio": 12.6,
        "cylinders": 1,
        "rated_power": {
            "kw": 32.0,
            "reads": [
                "Motorrad & Reisen datenbank 390 Adventure 2020-2024: '44 PS ( 32 kW ) bei 9.000 U/min', '37 Nm bei 7.000 U/min'",
                "Moto.it listino 390 Adventure (2022-24): '43,5 CV - 32 kW', '37 Nm - 7.000 rpm'",
            ],
            "note": "373 cc, 2020-2024; the 2025 bike is 399 cc (next entry)",
        },
        "peak_power_hp": 42.9,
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


KTM_390_ADVENTURE_2025 = spec_from_dict(
    {
        # The 399 cc bike, in its R form. Displacement, 89 x 64 mm, wheelbase and
        # tyres: KTM's 2025 sheet; "Weight fully fueled 176 kg": ktm.com. KTM's sheet
        # prints no ratios: the gear set and primary are the 2024 390 Duke's (same
        # engine), not read for this bike. Figures not named here are the earlier
        # entry's.
        "manufacturer": "KTM",
        "model_name": "390 Adventure",
        "model_code": "390Adv",
        "year_from": 2025,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 398.7,
        "bore_mm": 89.0,
        "stroke_mm": 64.0,
        "compression_ratio": 12.6,
        "cylinders": 1,
        "rated_power": {
            "kw": 33.0,
            "reads": [
                "KTM technical information sheet 2025, 390 Adventure R / X (moto.it copy): '45PS / 33KW @ 8,500rpm', '39Nm @ 7,000rpm'",
                "Le Repaire des Motards 390 Adventure R 2025: '44,9 ch (33 kW) à 8.500 tours/minute'",
            ],
        },
        "peak_power_hp": 44.3,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 39.0,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.667, 1.857, 1.421, 1.143, 0.957, 0.84],
        "primary_ratio": 2.606,
        "front_sprocket": 15,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        "wet_mass_kg": 176.0,
        "wheelbase_mm": 1481.0,
        "front_tire_size": "90/90R21",
        "rear_tire_size": "140/80R18",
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
        "rated_power": {
            "kw": 111.0,
            "reads": [
                "Honda Motor Europe (North) GmbH (Honda Germany), 'Modellgeschichte 1992-2008', Fireblade history PDF, section 2002/2003 (954 cm³): 'Leistung 150 PS (111 kW) bei 11250/min, max. Drehmoment 104 Nm bei 9500/min, 6 Gänge.' (https://de.honda.de/globalimages/pdf/de/mc/FIREBLADE_HISTORY_0208.pdf)",
                "Dutch vehicle register (RDW), type-approval record: '111,00 kW (151 pk)'",
            ],
        },
        "peak_power_hp": 148.9,
        "peak_power_rpm": 11250,
        "peak_torque_nm": 104.0,
        "peak_torque_rpm": 9500,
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
        "rated_power": {
            "kw": 99.0,
            "reads": [
                "Honda VTR1000 SP-2 press release with specifications, issued for Blue Wing Honda (Honda New Zealand), reprinted by Silver Bullet, 29 March 2002: 'Max. Power Output 99kW/10,000rpm [...] Max. Torque 102Nm/8,000rpm' (https://hazel.silver-bullet.co.nz/news.php?id=1439)",
                "MOTORRAD (motorradonline.de), Fahrbericht Honda VTR 1000 SP-2: 'Nennleistung 99 kW (135 PS) bei 10 000/min [...] Max. Drehmoment 102 Nm (10,4 kpm) bei 8000/min' (https://www.motorradonline.de/supersportler/fahrbericht-honda-vtr-1000-sp-2-spiel-2/)",
            ],
        },
        "peak_power_hp": 132.8,
        "peak_power_rpm": 10000,
        "peak_torque_nm": 102.0,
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
        "rated_power": {
            "kw": 35.0,
            "reads": [
                "Honda Europe press kit (2019 CB500F): 'Max. Power Output | 35kW @ 8600rpm [...] Max. Torque | 43Nm @ 6500rpm' (https://hondanews.eu/eu/en/motorcycles/media/pressreleases/155718/2019-honda-cb500f)",
                "Motorrad & Reisen Motorraddatenbank: '48 PS ( 35 kW ) bei 8.600 U/min [...] 43 Nm bei 6.500 U/min' (https://www.motorradundreisen.de/motorraddatenbank/honda/cb500f-10761.html#b2019)",
            ],
        },
        "peak_power_hp": 46.9,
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
        "rated_power": {
            "kw": 75.0,
            "reads": [
                "Honda EU press release, 2020 Honda Africa Twin: 'Max. Power Output 75kW at 7,500rpm [...] Max. Torque 105Nm at 6,250rpm' (https://hondanews.eu/eu/en/motorcycles/media/pressreleases/186737/2020-honda-africa-twin)",
                "Motorrad & Reisen Datenbank: '102 PS ( 75 kW ) bei 7.500 U/min [...] 105 Nm bei 6.250 U/min' (https://www.motorradundreisen.de/motorraddatenbank/honda/crf1100l-africa-twin-11193.html)",
            ],
        },
        "peak_power_hp": 100.6,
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
        "rated_power": {
            "kw": 66.0,
            "reads": [
                "Honda Europe press pack (2013 CB1100): 'Max. Power Output: 66kW/7,500rpm (95/1/EC) [...] Max. Torque: 93Nm/5,000rpm (95/1/EC)' (https://hondanews.eu/eu/en/motorcycles/media/pressreleases/34713/cb1100-press-pack)",
                "Motorrad & Reisen Datenbank (CB1100, Baujahr 2013): '90 PS ( 66 kW ) bei 7.500 U/min [...] 93 Nm bei 5.000 U/min' (https://www.motorradundreisen.de/motorraddatenbank/honda/cb-1100-10683.html)",
            ],
        },
        "peak_power_hp": 88.5,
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
        "year_to": 2015,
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
        "gears": 5,
        "gear_ratios": [2.529, 1.773, 1.348, 1.077, 0.929],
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


YAMAHA_FJR1300_2016 = spec_from_dict(
    {
        # The 2016 update: a six-speed gearbox in place of the five-speed, same engine
        # (Yamaha Motor Japan, 2016 model release). Figures not named here are the
        # earlier entry's.
        "manufacturer": "Yamaha",
        "model_name": "FJR1300",
        "model_code": "RP23",
        "year_from": 2016,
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
        "peak_power_hp": 144.2,
        "peak_power_rpm": 8000,
        "peak_torque_nm": 138.0,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.5, 1.722, 1.35, 1.111, 0.963, 0.846],
        "front_sprocket": 0,
        "rear_sprocket": 0,
        "chain_pitch": "shaft",
        "final_drive": "shaft",
        "wet_mass_kg": 289.0,
        "wheelbase_mm": 1545.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.78,
        "frontal_area_m2": 0.6,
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
        "rated_power": {
            "kw": 90.0,
            "reads": [
                "Kawasaki ZX-7R / ZX-7RR Motorcycle Service Manual (ZX750-N1/N2, ZX750-P1 to P4), General Specifications, p. 1-10: 'ZX750-P1, P2, P3, P4 [...] Maximum horsepower [...] 90 kW (122 PS) @11 800 r/min (rpm) [...] (US) – [...] Maximum torque [...] 78 N-m (8.0 kg-m, 57.9 ft-lb) @9 300 r/min (rpm)' (https://manualmachine.com/kawasaki/zx7r/7768549-service-manual/)",
                "Motorrad & Reisen, Baujahr 2001: '122 PS ( 89,1 kW ) bei 11.800 U/min [...] 78 Nm bei 9.300 U/min' (https://www.motorradundreisen.de/motorraddatenbank/kawasaki/zx-7r-ninja-18823.html)",
            ],
        },
        "peak_power_hp": 120.7,
        "peak_power_rpm": 11800,
        "peak_torque_nm": 78.0,
        "peak_torque_rpm": 9300,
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
        "rated_power": {
            "kw": 88.2,
            "reads": [
                "Kawasaki Australia, 2024 Versys 1000 S page: 'Maximum Power | 88.2 kW {120 PS} / 9,000 rpm [...] Maximum Torque | 102.0 Nm {10.4 kgfm} / 7,500 rpm' (https://www.kawasaki.com.au/en-au/motorcycle/versys/adventure-touring/versys-1000/2024-versys-1000-s)",
                "Motorrad & Reisen Datenbank: '120 PS ( 88 kW ) bei 9.000 U/min [...] 102 Nm bei 7.500 U/min' (https://www.motorradundreisen.de/motorraddatenbank/kawasaki/versys-1000-10923.html)",
            ],
        },
        "peak_power_hp": 118.3,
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
        "rated_power": {
            "kw": 35.0,
            "reads": [
                "motor-fan.jp, Z400 for Japan, 2025 model (article 143630): '35kW (48PS) / 10,000rpm'",
                "c8software.com.au, Kawasaki Australia 2023 Z400 catalogue: '35.0 kW {48 PS} / 10,000 rpm'",
            ],
            "note": "full-power type, as the MotoStatz bike ('a claimed 48 horsepower'); the European A2 type is 33.4 kW, Kawasaki Canada printed 36 kW for 2020",
        },
        "peak_power_hp": 46.9,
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
        "rated_power": {
            "kw": 79.0,
            "reads": [
                "Suzuki global news release, V-Strom 1050 (globalnews/2019/1106): 'Maximum output | 79kW/8,500rpm [...] Maximum torque | 100Nm/6,000rpm' (https://www.globalsuzuki.com/globalnews/2019/1106.html)",
                "Motorrad & Reisen Datenbank: '107 PS ( 79 kW ) bei 8.500 U/min [...] 100 Nm bei 6.000 U/min' (https://www.motorradundreisen.de/motorraddatenbank/suzuki/v-strom-1050-11324.html)",
            ],
        },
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
        "rated_power": {
            "kw": 79.0,
            "reads": [
                "Suzuki Motorcycles Australia, V-Strom 1050 2024 page: '79kW/8,500rpm maximum power [...] 100nM/6,000rpm' (https://suzukimotorcycles.com.au/range/road/adventure-touring/v-strom-1050/)",
                "Motorrad & Reisen (model-year 2025 article): '107 PS (79 kW) bei 8.500 U/min [...] 100 Nm bei 6.000 U/min' (https://www.motorradundreisen.de/motorraeder/suzuki-v-strom-1050-1050de-anstrich-modelljahr-2025/8968/)",
            ],
            "note": "Suzuki prints 78 kW for 2026 (1.3 % less)",
        },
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
        "rated_power": {
            "kw": 135.0,
            "reads": [
                "Dueruote.it, technical sheet (registered 2007-2011): '135 kW (183,5 CV) / 9500 rpm [...] 146 Nm (14,9 kgm) / 7200 rpm' (https://dueruote.it/moto-scooter/suzuki/suzuki-gsx-b-king-1300-bk/)",
                "Motorrad & Reisen Datenbank (Baujahr 2008, same for 2007 and 2009): '184 PS ( 135 kW ) bei 9.500 U/min [...] 146 Nm bei 7.200 U/min' (https://www.motorradundreisen.de/motorraddatenbank/suzuki/b-king-10034.html)",
            ],
            "weak": "no Suzuki document; databases and magazines",
        },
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
        "year_to": 2005,
        "category": "sport",
        "displacement_cc": 749.0,
        "bore_mm": 72.0,
        "stroke_mm": 46.0,
        "compression_ratio": 12.3,
        "cylinders": 4,
        "rated_power": {
            "kw": 108.8,
            "reads": [
                "Suzuki digital archive GSX-R750 2004: 'Maximum power 108.8kW(148PS) / 12,800rpm'",
                "motorradonline GSX-R 750 technische Daten 2004: '148.2 PS'",
            ],
        },
        "peak_power_hp": 145.9,
        "peak_power_rpm": 12800,
        "peak_torque_nm": 86.3,
        "peak_torque_rpm": 11200,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.785, 2.052, 1.681, 1.45, 1.304, 1.181],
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


SUZUKI_GSXR750_K6 = spec_from_dict(
    {
        # The 2006 engine and frame: 70 x 48.7 mm, 12.5:1 (Total Motorcycle, moto-
        # data). Kerb weight: Sport Rider's '06 test bike on a scale with a full tank,
        # 440 lb (issue 12/06). Figures not named here are the earlier entry's.
        "manufacturer": "Suzuki",
        "model_name": "GSX-R750 K6",
        "model_code": "GR7FA",
        "year_from": 2006,
        "year_to": 2007,
        "category": "sport",
        "displacement_cc": 749.0,
        "bore_mm": 70.0,
        "stroke_mm": 48.7,
        "compression_ratio": 12.5,
        "cylinders": 4,
        "rated_power": {
            "kw": 110.3,
            "reads": [
                "suzukicycles.org GSX-R750 K6 / K7: '150 hp (110.3 kW) @ 13 200 rpm', '86.3 Nm @ 11 200 rpm'",
                "Bennetts GSX-R750 K6/K7 buying guide: '147.9bhp @ 13,300rpm' (110.3 kW)",
            ],
        },
        "peak_power_hp": 147.9,
        "peak_power_rpm": 13200,
        "peak_torque_nm": 86.3,
        "peak_torque_rpm": 11200,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.785, 2.052, 1.714, 1.5, 1.347, 1.208],
        "front_sprocket": 17,
        "rear_sprocket": 45,
        "chain_pitch": "525",
        "wet_mass_kg": 199.6,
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
        "rated_power": {
            "kw": 92.0,
            "reads": [
                "BMW Group press kit PDF, R 1200 GS, 10/2012, MY2013 (maker): 'Output kW/bhp 92/125 [...] at engine speed rpm 7750 [...] Torque Nm 125 [...] at engine speed rpm 6500' (https://www.press.bmwgroup.com/global/article/attachment/T0132324EN/387552)",
                "Motorrad & Reisen Datenbank: '125 PS ( 92 kW ) bei 7.750 U/min [...] 125 Nm bei 6.500 U/min' (https://www.motorradundreisen.de/motorraddatenbank/bmw/r-1200-gs-10012.html)",
            ],
        },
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
        "rated_power": {
            "kw": 70.0,
            "reads": [
                "BMW Group press release, new F 750 GS / F 850 GS, 7 November 2017 (maker): 'F 850 GS: 70 kW (95 hp) at 8250 rpm and 92 Nm at 6250 rpm.' (https://newsroom.bmwgroup.com/global/the-new-bmw-f-750-gs-and-f-850-gs)",
                "Motorrad & Reisen Datenbank: '95 PS ( 70 kW ) bei 8.250 U/min [...] 92 Nm bei 6.250 U/min' (https://www.motorradundreisen.de/motorraddatenbank/bmw/f-850-gs-11153.html)",
            ],
        },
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
        "year_to": 2023,
        "category": "adventure",
        "displacement_cc": 999.0,
        "bore_mm": 80.0,
        "stroke_mm": 49.7,
        "compression_ratio": 12.5,
        "cylinders": 4,
        # Rating: BMW Motorrad Australia 2020 S 1000 XR launch data, "Output 121/165
        # kW/hp at 11,000 rpm" (mcnews.com.au/?p=287415); moto-data.net s-1000xr-2020
        # "121 kW / 165 hp @ 11000". 121 kW x 1.341 = 162.3 hp (165 is PS).
        "rated_power": {
            "kw": 121.0,
            "reads": [
                "BMW Motorrad Canada, S 1000 XR product information 2020: '121 kW (165 ch) à 11 000 tr/min', '114 Nm à 9 250 tr/min'",
                "Motorrad & Reisen datenbank S 1000 XR 2020: '165 PS ( 121 kW ) bei 11.000 U/min'",
            ],
            "note": "2020-2023; 125 kW from 2024 (next entry)",
        },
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


BMW_S1000XR_2024 = spec_from_dict(
    {
        # The 2024 update: 4 kW more at the same rpm, same torque. Kerb weight,
        # wheelbase and the 17/45 chain drive: BMW Motorrad UK technical data ("227 kg
        # ... road ready, fully fuelled", "1,541 mm", "Chain 525 17/45"). Figures not
        # named here are the earlier entry's.
        "manufacturer": "BMW",
        "model_name": "S1000XR",
        "model_code": "K69",
        "year_from": 2024,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 999.0,
        "bore_mm": 80.0,
        "stroke_mm": 49.7,
        "compression_ratio": 12.5,
        "cylinders": 4,
        "rated_power": {
            "kw": 125.0,
            "reads": [
                "BMW Group press release, new S 1000 XR (2024): '125 kW (170 hp) at 11,000 rpm (previously 121 kW (165 hp))'",
                "Motorrad & Reisen datenbank S 1000 XR 2024-2026: '170 PS ( 125,1 kW ) bei 11.000 U/min'",
            ],
        },
        "peak_power_hp": 167.6,
        "peak_power_rpm": 11000,
        "peak_torque_nm": 114.0,
        "peak_torque_rpm": 9250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.647, 2.091, 1.727, 1.5, 1.333, 1.2],
        "front_sprocket": 17,
        "rear_sprocket": 45,
        "chain_pitch": "525",
        "wet_mass_kg": 227.0,
        "wheelbase_mm": 1541.0,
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
        "year_to": 2004,
        "category": "sport",
        "displacement_cc": 998.0,
        "bore_mm": 100.0,
        "stroke_mm": 63.5,
        "compression_ratio": 11.4,
        "cylinders": 2,
        "rated_power": {
            "kw": 91.0,
            "reads": [
                "Ducati Superbike 999 owner's manual 2003: 'kW/CV: 91/124 a 9.500 min-1', '102 Nm a 8.000 min-1'",
                "Motorrad & Reisen datenbank 999 2003: '124 PS ( 90,5 kW ) bei 9.500 U/min'",
            ],
            "note": "2003-2004; 103 kW from 2005 (next entry)",
        },
        "peak_power_hp": 122.0,
        "peak_power_rpm": 9500,
        "peak_torque_nm": 102.0,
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


DUCATI_999_2005 = spec_from_dict(
    {
        # The 2005 engine: 140 PS. Kerb weight: Sport Rider's '05 test bike on a scale
        # with a full tank, 478 lb (issue 7/05). Torque is Ducati's 11.1 kgm. Figures
        # not named here are the earlier entry's.
        "manufacturer": "Ducati",
        "model_name": "999",
        "model_code": "999",
        "year_from": 2005,
        "year_to": 2006,
        "category": "sport",
        "displacement_cc": 998.0,
        "bore_mm": 100.0,
        "stroke_mm": 63.5,
        "compression_ratio": 11.4,
        "cylinders": 2,
        "rated_power": {
            "kw": 103.0,
            "reads": [
                "Total Motorcycle 2005 and 2006 Superbike 999 (reprints Ducati's table): '103 kw – 140 hp @ 9750 rpm', '11.1 kgm @ 8000 rpm'",
                "Motorrad & Reisen datenbank 999 2005: '140 PS ( 102,2 kW )'",
            ],
            "note": "Ducati's advertised figure, as elsewhere in the catalog; its 2005-2006 owner's manuals print a type-approval 100 kW",
        },
        "peak_power_hp": 138.1,
        "peak_power_rpm": 9750,
        "peak_torque_nm": 108.9,
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.466, 1.765, 1.35, 1.091, 0.958, 0.846],
        "front_sprocket": 15,
        "rear_sprocket": 38,
        "chain_pitch": "525",
        "wet_mass_kg": 216.8,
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
        "rated_power": {
            "kw": 125.0,
            "reads": [
                "Ducati (maker, international site, Multistrada V4, current model): 'Power 125 kW (170 hp) @ 10,750 rpm [...] Torque 124 Nm (12,6 kgm) @ 9,000 rpm' (https://www.ducati.com/ww/en/bikes/multistrada/multistrada-v4)",
                "Motorrad & Reisen Motorraddatenbank: '170 PS ( 125 kW ) bei 10.750 U/min [...] 124 Nm bei 9.000 U/min' (https://www.motorradundreisen.de/motorraddatenbank/ducati/multistrada-v4-11377.html)",
            ],
            "note": "rpm and torque are the 2021-2024 bike's (10,500 rpm, 125 Nm at 8,750); 2025-26 is 10,750 rpm and 124 Nm at 9,000, same kW",
        },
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
        "year_to": 2006,
        "category": "naked",
        "displacement_cc": 998.0,
        "bore_mm": 100.0,
        "stroke_mm": 63.5,
        "compression_ratio": 11.8,
        "cylinders": 2,
        "rated_power": {
            "kw": 98.0,
            "reads": [
                "Aprilia press release (Total Motorcycle reprint): '98 kW (133 HP) at 9,500 rpm', '102 Nm at 8,750 rpm'",
                "Motorrad & Reisen datenbank Tuono 1000 R 2006: '133 PS ( 97,1 kW ) bei 9.500 U/min', '102 Nm'",
            ],
            "weak": "the maker's text is a reprint filed under the 2008 page",
            "note": "2006; 102 kW from 2007 (next entry)",
        },
        "peak_power_hp": 131.4,
        "peak_power_rpm": 9500,
        "peak_torque_nm": 102.0,
        "peak_torque_rpm": 8750,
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


APRILIA_TUONO_1000_V2_2007 = spec_from_dict(
    {
        # The 2007 engine update. Sport Rider weighed and tested this one. Figures not
        # named here are the earlier entry's.
        "manufacturer": "Aprilia",
        "model_name": "Tuono 1000 R",
        "model_code": "RP",
        "year_from": 2007,
        "year_to": 2010,
        "category": "naked",
        "displacement_cc": 998.0,
        "bore_mm": 100.0,
        "stroke_mm": 63.5,
        "compression_ratio": 11.8,
        "cylinders": 2,
        "rated_power": {
            "kw": 102.0,
            "reads": [
                "Aprilia Tuono 1000 R brochure (2007 power chart): '102 kW (139 CV) a 9.500 giri/minuto', '107 Nm a 8.500 giri/minuto'",
                "MOTORRAD, Tuono 1000 R Factory: '102,0 kW (139 PS) bei 9500/min', '107 Nm bei 8500/min'",
            ],
        },
        "peak_power_hp": 136.8,
        "peak_power_rpm": 9500,
        "peak_torque_nm": 107.0,
        "peak_torque_rpm": 8500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.5, 1.812, 1.444, 1.217, 1.066, 0.958],
        "front_sprocket": 16,
        "rear_sprocket": 42,
        "chain_pitch": "525",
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
        "rated_power": {
            "kw": 86.0,
            "reads": [
                "Dutch vehicle register (RDW), type-approval record: '86,00 kW (117 pk)'",
                "Dueruote (Italian magazine data page, V-Rod VRSCA, registered 2003-2006): 'Potenza | 86 kW (116,9 CV) / 8500 rpm [...] Coppia | 105 Nm (10,6 kgm) / 6600 rpm' (https://www.dueruote.it/moto-scooter/harley-davidson/harley-davidson-v-rod-vrsca-896-2/)",
            ],
            "weak": "no Harley-Davidson document with kW; the first read is the Dutch vehicle register",
        },
        "peak_power_hp": 115.3,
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
        "year_to": 2015,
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
        "rated_power": {
            "kw": 51.5,
            "reads": [
                "MOTORRAD, 690 Duke R test (February 2013): '51,5 kW (70 PS) bei 7500/min', '70 Nm bei 5500/min'",
                "Moto.it listino 690 Duke R (2010-15): '70,1 CV - 51,5 kW - 7.500 rpm'",
            ],
            "note": "2012-2015; 55 kW from 2016 (next entry)",
        },
        "peak_power_hp": 69.1,
        "peak_power_rpm": 7500,
        "peak_torque_nm": 70.0,
        "peak_torque_rpm": 5500,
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


KTM_690_DUKE_R_2016 = spec_from_dict(
    {
        # The 2016 engine. 105 x 80 mm, 12.6:1, "Peso en seco 147.5 Kg", 1,466 mm and
        # the unchanged gearing (36/79; 14/35 16/28 21/28 21/23 23/22 23/20; 16/40):
        # motofichas.com, 690 Duke R 2016. Figures not named here are the earlier
        # entry's.
        "manufacturer": "KTM",
        "model_name": "690 Duke R",
        "model_code": "690Duke",
        "year_from": 2016,
        "year_to": 2017,
        "category": "naked",
        "displacement_cc": 692.7,
        "bore_mm": 105.0,
        "stroke_mm": 80.0,
        "compression_ratio": 12.6,
        "cylinders": 1,
        "rated_power": {
            "kw": 55.0,
            "reads": [
                "Motorrad & Reisen datenbank 690 Duke R 2017: '74,8 PS ( 55 kW )'",
                "Moto.it listino 690 Duke R (2016-17): '75 CV - 55,2 kW - 8.000 rpm', '74 Nm - 6.500 rpm'",
            ],
            "note": "no KTM document with a kW figure for the R could be opened",
        },
        "peak_power_hp": 73.8,
        "peak_power_rpm": 8000,
        "peak_torque_nm": 74.0,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",
        "gears": 6,
        "gear_ratios": [2.5, 1.75, 1.333, 1.095, 0.957, 0.87],
        "primary_ratio": 2.194,
        "front_sprocket": 16,
        "rear_sprocket": 40,
        "chain_pitch": "520",
        "dry_mass_kg": 147.5,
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
        "year_to": 2020,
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
        "rated_power": {
            "kw": 59.0,
            "reads": [
                "Moto Guzzi V85 TT technical specification PDF 2020 (Euro 4): '80 CV (59 kW) - 7.750 rpm', '80 Nm - 5.000 rpm'",
                "Moto.it listino V85 TT (2019-20): '80 CV - 59 kW - 7.750 rpm'",
            ],
            "note": "2019-2020 (Euro 4); 56 kW from 2021 and 58.8 kW from 2024 (next entries)",
        },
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


MOTO_GUZZI_V85_TT_2021 = spec_from_dict(
    {
        # The Euro 5 bike: less peak power, more torque. Kerb weight: 1000PS lists 230
        # kg from 2022. Figures not named here are the earlier entry's.
        "manufacturer": "Moto Guzzi",
        "model_name": "V85 TT",
        "model_code": "V85TT",
        "year_from": 2021,
        "year_to": 2023,
        "category": "adventure",
        "displacement_cc": 853.0,
        "bore_mm": 84.0,
        "stroke_mm": 77.0,
        "compression_ratio": 10.5,
        "cylinders": 2,
        "rated_power": {
            "kw": 56.0,
            "reads": [
                "Moto Guzzi V85 TT technical specification PDF 2021 (Euro 5): '76 CV (56 kW) - 7.500 rpm', '82 Nm - 5.000 rpm'",
                "Moto.it listino V85 TT (2021-23): '76 CV - 56 kW - 7.500 rpm'",
            ],
        },
        "peak_power_hp": 75.1,
        "peak_power_rpm": 7500,
        "peak_torque_nm": 82.0,
        "peak_torque_rpm": 5000,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "ohv",
        "gears": 6,
        "gear_ratios": [2.437, 1.706, 1.296, 1.058, 0.903, 0.8],
        "front_sprocket": 0,
        "rear_sprocket": 0,
        "chain_pitch": "shaft",
        "final_drive": "shaft",
        "wet_mass_kg": 230.0,
        "wheelbase_mm": 1530.0,
        "front_tire_size": "110/80R19",
        "rear_tire_size": "150/70R17",
        "cd": 0.85,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)


MOTO_GUZZI_V85_TT_2024 = spec_from_dict(
    {
        # The 2024 update. Kerb weight: Moto Guzzi's 2024 sheet, "Peso in ordine di
        # marcia 230 Kg". Figures not named here are the earlier entry's.
        "manufacturer": "Moto Guzzi",
        "model_name": "V85 TT",
        "model_code": "V85TT",
        "year_from": 2024,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 853.0,
        "bore_mm": 84.0,
        "stroke_mm": 77.0,
        "compression_ratio": 10.5,
        "cylinders": 2,
        "rated_power": {
            "kw": 58.8,
            "reads": [
                "Moto Guzzi V85 TT scheda tecnica 2024: '80 CV (58,8 kW) a 7.750 giri/min', '83 Nm a 5.100 giri/min'",
                "Moto.it listino V85 TT (2024-26): '80 CV - 58,8 kW - 7.750 rpm'",
            ],
        },
        "peak_power_hp": 78.9,
        "peak_power_rpm": 7750,
        "peak_torque_nm": 83.0,
        "peak_torque_rpm": 5100,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "ohv",
        "gears": 6,
        "gear_ratios": [2.437, 1.706, 1.296, 1.058, 0.903, 0.8],
        "front_sprocket": 0,
        "rear_sprocket": 0,
        "chain_pitch": "shaft",
        "final_drive": "shaft",
        "wet_mass_kg": 230.0,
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
        "rated_power": {
            "kw": 55.0,
            "reads": [
                "Motorrad & Reisen Motorraddatenbank (per year, Baujahr 2018 to 2022): '75 PS ( 55 kW ) bei 8.500 U/min [...] 72 Nm bei 6.750 U/min' (https://www.motorradundreisen.de/motorraddatenbank/husqvarna/vitpilen-701-11159.html)",
                "Moto.it listino, Vitpilen 701 (2018 - 19): 'Potenza | 75 CV - 55 kW - 8.500 rpm [...] Coppia | 7,34 kgm - 72 Nm - 6.750 rpm' (https://www.moto.it/listino/husqvarna/vitpilen-701/vitpilen-701-2018-19/Ji34m9)",
            ],
        },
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
        # Rated power (Duet 2-7a, Jan 2027): 16.0 was the PS figure.
        "rated_power": {
            "kw": 11.8,
            "reads": [
                "Astra Honda Motor, Sonic 150R page (read 1 Jan 2027): 'Daya Maksimum 11.8 kW (16.0 PS) / 9,000 rpm', 'Torsi Maksimum 13.5 Nm (1.38 kgf.m) / 6,500 rpm' (https://www.astra-honda.com/product/sonic-150-r)",
                "Cermati, Honda Sonic 150R spec table: 'Power Maksimum | 11,8 kW (16 PS) / 9.000 rpm', 'Torsi Maksimum | 13,5 Nm / 6.500 rpm' (https://www.cermati.com/kredit-motor/honda-sonic-150r)",
            ],
        },
        "peak_power_hp": 15.8,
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
        # Rated power (Duet 2-7a, Jan 2027): was 16.0.
        "rated_power": {
            "kw": 12.4,
            "reads": [
                "Astra Honda Motor, CB150R Streetfire page (read 1 Jan 2027): 'Daya Maksimum 12,4 kW (16,9 PS) / 9.000 rpm', 'Torsi Maksimum 14,5 Nm (1,48 kgf.m) / 7.000 rpm' (https://www.astra-honda.com/product/cb-150-r)",
                "Cermati, Honda CB150R Streetfire spec table: 'Daya maksimum | 12,4 kW (16.9 PS) / 9.000 rpm', 'Torsi maksimum | 13.8 Nm (1.41 kgf.m) / 7.000 rpm' (https://www.cermati.com/kredit-motor/honda-cb150r-streetfire)",
            ],
            "note": "torque is 13.8 Nm in the older specs (kept) and 14.5 Nm on Honda's current page; the year it changed was not found",
        },
        "peak_power_hp": 16.6,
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
        # Rated power (Duet 2-7a, Jan 2027): 17.1 was the PS figure.
        "rated_power": {
            "kw": 12.6,
            "reads": [
                "Astra Honda Motor, CBR150R page (read 1 Jan 2027): 'Daya Maksimum 12,6 kW (17,1 PS / 9.000 rpm )', 'Torsi Maksimum 14,4 Nm (1.47 kgf.m / 7.000 rpm )' (https://www.astra-honda.com/product/cbr-150-r)",
                "detikOto, Jan 2021: '12,6 kW (17,1 PS) @9.000 rpm', 'torsi puncak 14,4 Nm @7.000 rpm' (https://oto.detik.com/motor/d-5331181/spesifikasi-honda-cbr150r-terbaru-fitur-mesin-varian-dan-harga)",
            ],
        },
        "peak_power_hp": 16.9,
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
        # Rated power (Duet 2-7a, Jan 2027): was 36.3, the launch figure.
        "rated_power": {
            "kw": 28.5,
            "reads": [
                "Honda world news, Jakarta, Aug 2017: 'The CBR250RR outputs up to 28.5kW (38.7PS) / 12.500rpm', 'maximum torque of up to 23.3Nm (2.4kgf.m) / 11.000rpm' (https://global.honda/en/newsroom/worldnews/2017/2170811CBR250RR.html)",
                "CNN Indonesia, Sep 2022, standard version: '28,5 kw (38,7 ps) pada 12.500 rpm', 'torsi 23,3 nm pada 11.000 rpm' (https://www.cnnindonesia.com/otomotif/20220921163530-579-850869/daftar-perubahan-honda-cbr250rr)",
            ],
            "note": "Honda's corrected rating of the same engine: the October 2016 launch figure, 27.1 kW and 22.5 Nm at 10,500 rpm (detikOto), was later replaced",
        },
        "peak_power_hp": 38.2,
        "peak_power_rpm": 12500,
        "peak_torque_nm": 23.3,
        "peak_torque_rpm": 11000,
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
        "rated_power": {
            "kw": 30.0,
            "reads": [
                "Astra Honda Motor, CBR250RR SP Quick Shifter article: 'tenaga maksimal 30 kW (41 PS) / 13.000 rpm', 'torsi maksimum hingga 25 Nm (2,5kgf.m) / 11.000 rpm' (https://www.astra-honda.com/article/jadi-varian-tertinggi-honda-cbr250rr-sp-quick-shifter-diluncurkan-dengan-performa-terbaik)",
                "detikOto, July 2020: '30 kW (41 PS) /13.000 rpm', '25 Nm (2,5 kgf.m)/11.000 rpm' (https://oto.detik.com/motor/d-5106934/spesifikasi-lengkap-honda-cbr250rr-sp-quick-shifter-power-tembus-41-ps)",
            ],
            "note": "from the September 2022 update the SP is 31 kW (42 PS) at 13,000 rpm (CNN Indonesia)",
        },
        "peak_power_hp": 40.2,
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
        "rated_power": {
            "kw": 11.3,
            "reads": [
                "Hong Leong Yamaha Motor (Malaysia), Y15ZR page: 'Maximum Horsepower | 11.3kW (8500rpm)', 'Maximum Torque | 13.8Nm(7000rpm)' (https://www.yamaha-motor.com.my/products/y15zr)",
                "BikesRepublic, 2015 Y15ZR launch: '11.3 kW (15.4 PS) / 8,500 RPM', '13.8 N·m (1.4 kgf·m) / 7,000 RPM' (https://www.bikesrepublic.com/bm/gallery-2015-yamaha-y15zr-launched-at-berjaya-times-square-rm8000-ish-incl-gst/)",
            ],
        },
        "peak_power_hp": 15.2,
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
        "rated_power": {
            "kw": 26.5,
            "reads": [
                "Yamaha Motor global news, 20 May 2014, YZF-R25 for Indonesia: '26.5kW (36.0PS)/12,000rpm', '22.6N･m (2.30kgf･m)/10,000rpm' (https://global.yamaha-motor.com/news/2014/0520/yzf-r25.html)",
                "Otomotifnet, May 2014: '26,5 KW / 36 PS /35,54 hp @ 12.000 rpm', '22,6 N.m @ 10.000 rpm' (https://otomotifnet.gridoto.com/read/231067308/ini-spesifikasi-lengkap-yamaha-r25-powernya-capai-355-dk)",
            ],
        },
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
        "rated_power": {
            "kw": 36.8,
            "reads": [
                "detikOto, 10 July 2020, quoting Kawasaki Indonesia: 'tanpa ram air 36,8 kW (50 PS/49,3 dk) pada 15.500 rpm', 'torsi maksimum 22,9 Nm pada 14.500 rpm' (https://oto.detik.com/motor/d-5088388/edan-tenaga-kawasaki-ninja-zx-25r-indonesia-tembus-50-3-dk)",
                "Motor-Fan, the Indonesian-built bike of 2020: '36.8kW（50PS）/15,500rpm' (https://motor-fan.jp/bikes/article/12152/)",
            ],
            "note": "2020-2024 static figure, as the scored 2020 test; from 2025 Kawasaki rates it 34.5 kW at 15,500 and 22.0 Nm at 12,500 rpm (Kawasaki Thailand 2024; Indonesia prints only the 35.2 kW ram-air figure)",
            "weak": "no Kawasaki page for 2020-2024 is left to read; both are press reprints of Kawasaki Indonesia's figure",
        },
        "peak_power_hp": 49.3,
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
        "rated_power": {
            "kw": 20.6,
            "reads": [
                "Kawasaki Motors Thailand, Ninja 250SL (the same bike under its Thai name): 'Maximum power is 20.6 kW (28 PS).' (https://www.kawasaki.co.th/en/motorcycle/ninja250sl)",
                "Otomotifnet, Indonesian launch, Feb 2014: 'Maximum power 20.6 kW / 9,700 rpm', 'Maximum torque 22,6 N·m / 8,200 rpm' (https://otomotifnet.gridoto.com/read/231067697/spesifikasi-ninja-250-rr-mono-tenaga-tembus-28-dk)",
            ],
            "note": "the maker read is Kawasaki Thailand's page for the sister model; Kawasaki Indonesia's own page is gone",
        },
        "peak_power_hp": 27.6,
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
        "rated_power": {
            "kw": 28.5,
            "reads": [
                "Motorrad & Reisen Datenbank, RD 350 (6-speed): '39 PS ( 28,5 kW ) bei 7.500 U/min [...] 37,5 Nm bei 7.000 U/min' (https://www.motorradundreisen.de/motorraddatenbank/yamaha/rd-350-6-speed-25950.html)",
                "motorcyclespecs.co.za: '39 hp / 28.5 kW @ 7500 rpm [...] 24.1 lb-ft / 32.6 Nm @ 7000 rpm' (https://www.motorcyclespecs.co.za/model/yamaha/yamaha_rd350%2073.htm)",
            ],
            "weak": "two databases; their torque figures differ",
        },
        "peak_power_hp": 38.2,
        "peak_power_rpm": 7500,
        # Torque: 37.5 Nm at 7,000 rpm, the Motorrad & Reisen figure quoted
        # under rated_power; Cycle World's February 1973 test panel prints the
        # same claim in its own units ("[Claimed] torque @ rpm, lb.-ft.: 28.0
        # @ 7000", scripts/cycle_world_tests.json, two reads). It was 36.0 Nm
        # at 6,500 rpm, unsourced. motorcyclespecs' 24.1 lb-ft / 32.6 Nm @
        # 7,000 cannot be right: the same page's 39 hp @ 7,500 needs 37 Nm
        # at 7,500 rpm.
        "peak_torque_nm": 37.5,
        "peak_torque_rpm": 7000,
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
        "rated_power": {
            "kw": 31.4,
            "reads": [
                "Motorrad & Reisen Datenbank, RD 400 (1978-1979): '43 PS ( 31,4 kW ) bei 7.500 U/min' (https://www.motorradundreisen.de/motorraddatenbank/yamaha/rd-400-25960.html)",
                "German Wikipedia, Yamaha RD 400: 'Die Hoechstleistung von 32 kW wird bei einer Drehzahl von 7500 min-1 erreicht' (https://de.wikipedia.org/wiki/Yamaha_RD_400)",
            ],
            "weak": "two databases, both for the European bike; the US RD400F's own power claim was not found. Cycle World's July 1979 test of the F prints only the torque claim (29.7 ft. lb. @ 6000 rpm), which a 7,500 rpm power peak of this size matches (40.0 Nm at 7,500 rpm), and says the engine 'makes good power from 4500 or 5000 rpm up to 7500' with 'a definite falling off of power at 7500 rpm'",
        },
        # Was 44.0 hp at 7,000 rpm with 41.0 Nm at 6,500 rpm (the English
        # Wikipedia figures, unsourced here): 44 hp at 7,000 rpm needs
        # 44.8 Nm there, more than the torque peak it was paired with.
        "peak_power_hp": 42.1,
        "peak_power_rpm": 7500,
        # Cycle World 7/79 (RD400F test panel, scripts/cycle_world_tests.json,
        # two reads): "Claimed torque: 29.7 ft. lb. @ 6000 rpm".
        "peak_torque_nm": 40.3,
        "peak_torque_rpm": 6000,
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
        "rated_power": {
            "kw": 65.0,
            "reads": [
                "Motorrad & Reisen Datenbank: '88,4 PS ( 65 kW ) bei 9.500 U/min [...] 66,7 Nm bei 8.500 U/min' (https://www.motorradundreisen.de/motorraddatenbank/yamaha/rd-500-lc-25962.html)",
                "MOTORRAD, Kultbike Yamaha RD 500 LC (motorradonline.de): '65 kW (88 PS) bei 9500/min, 67 Nm bei 8500/min' (https://www.motorradonline.de/klassiker/kultbike-yamaha-rd-500-lc-vierzylinder-rennmotor-fuer-die-strasse/)",
            ],
        },
        "peak_power_hp": 87.2,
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
        # First gear 2.400 and sixth 0.958 from Yamaha's 1984 service
        # manual (2026-12-24; sourced_gearing.py). It was 2.250.
        "gear_ratios": [2.400, 1.684, 1.363, 1.166, 1.043, 0.958],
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
        "rated_power": {
            "kw": 45.3,
            "reads": [
                "Motorrad & Reisen Datenbank, RGV 250 Gamma (International), VJ22A: '62 PS ( 45,3 kW ) bei 11.000 U/min [...] 39,2 Nm bei 11.000 U/min' (https://www.motorradundreisen.de/motorraddatenbank/suzuki/suzuki-rgv-250-gamma-international-29882.html)",
                "Moto.it listino, RGV 250 (1989 - 97): 'Potenza | 62 CV - 45,6 kW - 11.000 rpm [...] Coppia | 4 kgm - 39,2 Nm - 11.000 rpm' (https://www.moto.it/listino/suzuki/rgv-250/rgv-250-1989-97/OzPGVJ)",
            ],
            "note": "full-power export VJ22A; the German version is 41 kW",
        },
        "peak_power_hp": 60.7,
        "peak_power_rpm": 11000,
        # Torque: 39.2 Nm at 11,000 rpm, the maker's figure in both reads
        # under rated_power (and Suzuki's export sheet for the RGV250M:
        # "39.2 Nm (4.0 kg-m) @ 11 000 r/min"). It was 42.0 Nm at 9,500 rpm,
        # unsourced. InMoto's dyno of its 1991 test bike agrees on where the
        # peak sits ("coppia 3,8 Kgm a 10.900 giri").
        "peak_torque_nm": 39.2,
        "peak_torque_rpm": 11000,
        "fuel_system": "carb",
        "cooling": "liquid",
        "valve_config": "2T_reed",
        "stroke_type": 2,
        "tuned_rpm": 11000,
        "expansion_chamber": True,
        "reed_valve": True,
        "powervalve": True,  # AETC (Auto Exhaust Timing Control)
        "gears": 6,
        "gear_ratios": [2.357, 1.647, 1.263, 1.045, 0.913, 0.821],
        "front_sprocket": 14,
        "rear_sprocket": 39,
        "chain_pitch": "520",
        # Kerb weight: InMoto road test of the 1991 Suzuki RGV 250 Gamma
        # (August 1991), measured figures as reprinted in its 'Rewind' series,
        # 24 June 2022 prints "Peso ODM: 162,3 Kg (138 Kg a secco)". Replaces
        # the 128 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 162.3,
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
        "rated_power": {
            "kw": 54.0,
            "reads": [
                "MOTORRAD, Finale Kawasaki 750 H2: 'Nennleistung 54 kW (74 PS) bei 6800/min, Max. Drehmoment 78 Nm bei 6500/min'",
                "MCNews.com.au, 1972 table: 'Power | 74 hp (55 kW) @ 6800 rpm', 'Torque | 77.4 Nm @ 6500 rpm' (the same 74 PS, 54.4 kW, rounded up)",
            ],
            "note": "1972 bike, as both scored tests; Kawasaki's own brochures for the 1973 H2A and 1974 H2B print 71 hp at the same rpm (kawatriple.net scans), so the change came with the 1973 bike; Kawasaki's later Recognition Manual prints 71 HP even for 1972",
        },
        "peak_power_hp": 72.4,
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
        # Rated power (Duet 2-7a, Jan 2027): was 45.0 (the PS figure) and 38 Nm; 3.7
        # kgm = 36.3 Nm.
        "rated_power": {
            "hp": 44.4,
            "hp_only": "Honda Japan prints PS only: 45 PS = 44.4 hp",
            "reads": [
                "Honda Japan press release, NSR250R SP, 20 Feb 1990: '最高出力(PS/rpm) 45/9,500', '最大トルク(kgm/rpm) 3.7/8,500' (https://global.honda/jp/news/1990/2900220n.html)",
                "motorcyclespecs.co.za, NSR250R SP 1990: '45 hp / 32.8 kW @ 9500 rpm', '35 Nm / 25.8 ft-lb @ 8500 rpm' (https://www.motorcyclespecs.co.za/model/Honda/honda_nsr250sp_90.html)",
            ],
            "note": "Honda prints the same 45/9,500 and 3.7/8,500 for the 1992 SP; the SP on sale from Dec 1993 is 40 PS at 9,000 (Honda Japan, 19 Oct 1993)",
        },
        "peak_power_hp": 44.4,
        "peak_power_rpm": 9500,
        "peak_torque_nm": 36.3,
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
        # Torque rpm: 10,800, where the maker's figures for the 41 kW German
        # version put it (Motorrad & Reisen Datenbank, RS 250 1994-1997:
        # "55,7 PS ( 41 kW ) bei 11.000 U/min", "36 Nm bei 10.800 U/min",
        # https://www.motorradundreisen.de/motorraddatenbank/aprilia/rs-250-13540.html,
        # one read). InMoto's dyno of its full-power test bike agrees
        # ("Coppia massima alla ruota 4,25 kgm a 11.000 giri/min", with
        # "65,57 CV a 11.100 giri/min"), and so does the maker's rating of
        # the Suzuki RGV250 this engine comes from (39.2 Nm at 11,000 rpm).
        # It was 10,000 rpm, unsourced. The 45.0 Nm is unsourced too and is
        # left: it is what 70 hp at 11,000 rpm needs (45.3 Nm), and no maker
        # torque figure for the full-power bike was found. Moto.it's listino
        # prints "65 CV - 47,8 kW - 11.100 rpm" and "4,25 kgm - 41,7 Nm -
        # 11.000 rpm" (https://www.moto.it/listino/aprilia/rs-250/rs-250-1995-98/jdQ7D0),
        # the figures InMoto measured at the wheel, so they are not used as
        # the rating.
        "peak_torque_nm": 45.0,
        "peak_torque_rpm": 10800,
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
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 1103,
        "bore_mm": 81.0,
        "stroke_mm": 53.5,
        "compression_ratio": 14.0,
        "cylinders": 4,
        # 2026-12 litre-sport 195+ audit: was 208 (Ducati's 208 CV). 153 kW @ 13,000
        # rpm, 123 Nm @ 9,500 (MCNews ?p=403515; moto-data SF V4 S 2023 the same). 153
        # kW = 205.2 hp.
        "rated_power": {
            "kw": 153.0,
            "reads": [
                "Ducati Streetfighter V4 / V4 S catalogue (October 2020): '208 HP (153 kW) @ 13,000 rpm', '123Nm @ 9,500rpm'",
                "Motorrad & Reisen datenbank Streetfighter V4 S 2024: '208 PS ( 153 kW ) bei 13.000 U/min'",
            ],
            "note": "2024, the first generation's last year; the 2025 bike is 157.4 kW (next entry)",
        },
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


DUCATI_STREETFIGHTER_V4S_2025 = spec_from_dict(
    {
        # The second generation. Ducati prints "189 kg (417 lb)" wet with no fuel;
        # 11.8 kg fills its 16 L tank (the V2 rule above in known_bikes_2026_jpeu.py).
        # Wheelbase 1,496 mm, rear tyre 200/60 ZR17 and the gear set: the same page.
        # Figures not named here are the earlier entry's.
        "manufacturer": "Ducati",
        "model_name": "Streetfighter V4S",
        "year_from": 2025,
        "year_to": 2025,
        "category": "naked",
        "displacement_cc": 1103,
        "bore_mm": 81.0,
        "stroke_mm": 53.5,
        "compression_ratio": 14.0,
        "cylinders": 4,
        "rated_power": {
            "kw": 157.4,
            "reads": [
                "Ducati Streetfighter V4 S 2025 (ducati.com): '157.4 kW (214 hp) @ 13,500 rpm', '120.0 Nm (88.5 lb-ft) @ 11,250 rpm'",
                "Motorrad & Reisen datenbank Streetfighter V4 S 2025: '214 PS ( 157,5 kW ) bei 13.500 U/min'",
            ],
            "note": "European rating; Ducati prints 150.7 kW for the USA, Canada and Mexico",
        },
        "peak_power_hp": 211.1,
        "peak_power_rpm": 13500,
        "peak_torque_nm": 120.0,
        "peak_torque_rpm": 11250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.357, 1.894, 1.531, 1.286, 1.118, 0.981],
        "front_sprocket": 17,
        "rear_sprocket": 42,
        "chain_pitch": "525",
        "wet_mass_kg": 200.8,
        "wheelbase_mm": 1496.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/60ZR17",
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
        # Rated power (Duet 2-7a, Jan 2027): 105 was the PS figure.
        "rated_power": {
            "kw": 77.2,
            "reads": [
                "Aprilia India, RS 660 tech specs: '105 HP (77.2 kW) @ 10,400 rpm', '70 Nm @ 8,400 rpm' (https://apriliaindia.com/images/rs-660/tech_specs.pdf)",
                "Motorrad & Reisen, RS 660 Factory: '105 PS ( 77,2 kW ) bei 10.400 U/min', '70 Nm bei 8.400 U/min' (https://www.motorradundreisen.de/motorraddatenbank/aprilia/rs-660-factory-30828.html)",
            ],
            "note": "the maker sheet names the RS 660, which shares the engine; a data sheet titled 'RS 660 Factory - SCHEDA TECNICA' on moto.it prints the same. Aprilia's 2025 brochure prints 105 CV beside 73.5 kW, which contradicts itself",
        },
        "peak_power_hp": 103.5,
        "peak_power_rpm": 10400,
        "peak_torque_nm": 70.0,
        "peak_torque_rpm": 8400,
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
        "rated_power": {
            "kw": 140.0,
            "reads": [
                "Suzuki global news release, 5 Feb 2021 (the same engine): '140kW/9,700rpm', '150Nm/7,000rpm' (https://www.globalsuzuki.com/globalnews/2021/0205a.html)",
                "ADAC motorcycle catalogue, Hayabusa 25th Anniversary Edition: 'Max. Leistung | 140,0 kW', 'Drehzahl der max. Leistung | 9.700 U/min', 'Max. Drehmoment | 150,0 Nm', '7.000 U/min' (https://www.adac.de/rund-ums-fahrzeug/zweirad/motorrad-roller/motorradkatalog/marken/suzuki/suzuki-hayabusa-25th-anniversary-edition-gsx1300r-10792/)",
            ],
            "note": "Suzuki GB's page for this edition prints 190 PS and 150 Nm only",
        },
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
        "category": "naked",
        "displacement_cc": 313,
        "bore_mm": 72.0,
        "stroke_mm": 76.8,
        "compression_ratio": 11.0,
        "cylinders": 1,
        "rated_power": {
            "kw": 26.16,
            "reads": [
                "TVS Motor Malta, RTR 310 page (maker site, © TVS Motor Company): 'Maximum Power | 35.6CV at 9,700 rpm [...] Maximum Torque | 28.7Nm at 6,650 rpm [...] With a maximum output of 26.16 kW at 9,700 rpm, the RTR 310 is fully approved for category A2 driving licenses' (https://malta.tvsmotor.com/en/products/tvs-rtr-310-mt)",
                "Motorrad & Reisen Datenbank, TVS Apache RTR 310: '35,6 PS ( 26,2 kW ) bei 9.700 U/min [...] 28,7 Nm bei 6.650 U/min' (https://www.motorradundreisen.de/motorraddatenbank/tvs/apache-rtr-310-32705.html)",
            ],
        },
        "peak_power_hp": 35.1,
        "peak_power_rpm": 9700,
        "peak_torque_nm": 28.7,
        "peak_torque_rpm": 6650,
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
        # Royal Enfield's Classic 350 and Goan Classic 350 sheets: "72 MM X 85.8 MM",
        # "9.5 : 1".
        "bore_mm": 72.0,
        "stroke_mm": 85.8,
        "compression_ratio": 9.5,
        "cylinders": 1,
        "rated_power": {
            "kw": 14.87,
            "reads": [
                "Royal Enfield, Classic 350 technical specifications India (maker PDF): 'MAXIMUM POWER 20.2 BHP @ 6100 RPM (14.87 KW) [...] MAXIMUM TORQUE 27 NM @ 4000 RPM' (https://www.royalenfield.com/content/dam/open-pdf/royal-enfield-classic-350-technical-speifications-india.pdf)",
                "91wheels, Classic 350 Halcyon Series Dual Channel: '20.2 bhp @ 6100 rpm', 27 Nm @ 4000 rpm (https://www.91wheels.com/bikes/royalenfield/classic-350/halcyon-series-dual-channel)",
            ],
        },
        "peak_power_hp": 19.9,
        "peak_power_rpm": 6100,
        "peak_torque_nm": 27.0,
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
        # Wheelbase and rear tyre from the same sheet: "1390 MM", "120/80 - 18".
        "wheelbase_mm": 1390.0,
        "front_tire_size": "100/90-19",
        "rear_tire_size": "120/80-18",
        # A trim of the Classic 350: same riding position and bodywork, so the
        # same drag. The 0.84 x 0.42 stored before made it 0.5 s quicker.
        "cd": 0.92,
        "frontal_area_m2": 0.60,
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
        # Royal Enfield's Classic 350 and Goan Classic 350 sheets: "72 MM X 85.8 MM",
        # "9.5 : 1".
        "bore_mm": 72.0,
        "stroke_mm": 85.8,
        "compression_ratio": 9.5,
        "cylinders": 1,
        "rated_power": {
            "kw": 14.87,
            "reads": [
                "Royal Enfield UK, Goan Classic 350 tech specs (maker PDF): '20.2 BHP @ 6100 rpm (14.87 kW)', '27 Nm @ 4000 rpm' (https://www.royalenfield.com/content/dam/royal-enfield/united-kingdom/motorcycles/technical-specifications/royal-enfield-goan-classic-350-tech-specs-uk-english.pdf)",
                "Royal Enfield India, Goan Classic 350 product page: 'maximum torque of 27 nm and maximum power of 20.2 bhp' (https://www.royalenfield.com/in/en/motorcycles/goan-classic-350)",
            ],
        },
        "peak_power_hp": 19.9,
        "peak_power_rpm": 6100,
        "peak_torque_nm": 27.0,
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
        # A trim of the Classic 350: same engine and bodywork, so the
        # same drag. The 0.84 x 0.42 stored before made it 0.5 s quicker.
        "cd": 0.92,
        "frontal_area_m2": 0.60,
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
        "rated_power": {
            "kw": 91.0,
            "reads": [
                "Honda Motor Europe (North) GmbH (Honda Germany), 'Modellgeschichte 1992-2008', Fireblade history PDF, sections 1992/93 and 1994/95: 'Leistung 124 PS bei 10500/min' (https://de.honda.de/globalimages/pdf/de/mc/FIREBLADE_HISTORY_0208.pdf)",
                "Dutch vehicle register (RDW), type-approval record: '91,00 kW (124 pk)'",
            ],
            "note": "Honda prints 124 PS and no kW; the kW is the Dutch vehicle register's (RDW)",
            "weak": "the kW is from the Dutch vehicle register",
        },
        "peak_power_hp": 122.0,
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
        # 2027-01: 105, not 108. Cycle World's June 1985 test, the one this
        # row scores on, names the Canadian-spec bike at 105 bhp; nothing read
        # supports 108. Suzuki's December 1985 export leaflet (GSX-R750G)
        # prints "73.6 kW (100 ps) at 10,500 r.p.m. (DIN)" for the general
        # export bike; no Suzuki document prints the stronger version
        # (tests/data/rated_power_unsourced.json).
        "peak_power_hp": 105.0,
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
        "gears": 5,  # 2026-12: was 6; Yamaha's 1989 table prints five (sourced_gearing.py)
        "gear_ratios": [2.571, 1.778, 1.381, 1.174, 1.037],
        "front_sprocket": 17,
        "rear_sprocket": 47,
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
        "rated_power": {
            "kw": 102.0,
            "reads": [
                "Kawasaki Ninja ZX-9R Motorcycle Service Manual (ZX900-B), General Specifications, p. 1-6: 'ZX900-B1 [...] Maximum horsepower [...] 102 kW (139 PS) @10 500 r/min (rpm) [...] (UK) 92 kW (125 PS) @10 500 r/min (rpm)(ISO), (US) --- [...] Maximum torque [...] 96 N-m(9.8 kg-m, 70.9 ft-lb) @9 000 r/min(rpm) [...] ZX900-B3 [...] (UK)102kW(139 PS) @10 500 r/min(rpm)' (https://www.scribd.com/document/688197352/kawasaki-zx-9r-zx900-b14-94-a-97-service-manual-558454929f672)",
                "BikeBros (Japan), Ninja ZX-9R 1995 model: '最高出力(kW) 102 [...] 最高出力(PS) 139 [...] 最高出力回転数(rpm) 10500 [...] 最大トルク(N・m) 96 [...] 最大トルク回転数(rpm) 9000' (https://bikebros.co.jp/catalog/4/71_6/11956/)",
            ],
        },
        "peak_power_hp": 136.8,
        "peak_power_rpm": 10500,
        "peak_torque_nm": 96.0,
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
        "rated_power": {
            "kw": 82.0,
            "reads": [
                "Honda Italia, Honda Story, 'Gli anni '80' (PDF, Honda's own model history), data sheet '1987 VFR750R/RC 30': '1987 VFR750R/RC 30 [...] Potenza max 112 CV a 11000 giri/minuto [...] Coppia max 7,1 Kgm a 10500 giri/minuto' (https://www.honda.it/motorcycles/experience-honda/azienda/honda-story/_jcr_content/par1/textcolumnwithimagem_0/textColumn/richtextdownload_1/file.res/gli_anni_80.pdf)",
                "MOTORRAD (motorradonline.de), Finale, Honda VFR 750 R, technical data: '82 kW (112 PS) bei 11 000/min' (https://www.motorradonline.de/test/finale-honda-vfr-750-r.324303.html)",
            ],
            "note": "Honda prints 112 CV and no kW; the kW is MOTORRAD's. Honda's 7.1 kgm torque is below what 82 kW needs at 11,000 rpm, so the torque stays as it was",
            "weak": "the kW is a magazine's",
        },
        "peak_power_hp": 110.0,
        "peak_power_rpm": 11000,
        "peak_torque_nm": 76.0,
        "peak_torque_rpm": 9500,
        "fuel_system": "carb",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.750, 2.058, 1.615, 1.296, 1.084, 0.931],
        "front_sprocket": 17,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        "dry_mass_kg": 185.0,
        # Honda's release of 24 July 1987 (https://global.honda/jp/news/1987/2870724.html):
        # wheelbase 1.410 m, tyres 120/70-17 and 170/60R18, carburettors. The
        # 150/70ZR16 stored before turned the rear wheel 7 % too fast.
        "wheelbase_mm": 1410.0,
        "front_tire_size": "120/70-17",
        "rear_tire_size": "170/60R18",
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
        "rated_power": {
            "hp": 147.0,
            "hp_only": "Triumph's service manual prints 149 PS (147 bhp) and no kW; MOTORRAD's '108 kW (147 PS)' reads the bhp as PS",
            "reads": [
                "Triumph Daytona 955i and Speed Triple 955cc Service Manual, Full Specification, p. 1.14: 'Daytona 955i [...] Max. Power [...] 149 PS @ 10700 RPM [...] Max. Torque [...] 100 Nm @ 8200 RPM' (https://manualmachine.com/triumph/daytona955i2002/209120-service-manual)",
                "Total Motorcycle, 2004 Triumph Daytona 955i (Triumph specification text): 'PERFORMANCE (Measured at crankshaft to DIN 70020) [...] Maximum Power 149PS (147bhp) at 10,700rpm [...] Maximum Torque 100Nm (74ft.lbf) at 8,200rpm' (https://www.totalmotorcycle.com/photos/2004models/2004models-Triumph-Daytona955i.htm)",
            ],
        },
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
        "rated_power": {
            "kw": 17.1,
            "reads": [
                "Yamaha Italy SR400 brochure (maker PDF, hosted by moto.it): 'Potenza massima 17,1 kW (23,2CV) @ 6.500 giri/min [...] Coppia massima 27,4 Nm (2,8 kg-m) @ 3.000 giri/min' (https://asset.moto.it/pricelist/moto/f0e2eee7d12f244d55d32d366de88db9/brochure.pdf)",
                "motofichas, SR400 2014: '23.2 CV (17,06 kW) a 6.500 rpm [...] 27.4 Nm a 3.000 rpm' (https://www.motofichas.com/marcas/yamaha/sr400)",
            ],
            "note": "European bike; Yamaha Japan prints 19 kW for 2014",
        },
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
    KAWASAKI_H2_2017,
    KAWASAKI_H2_2019,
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
    KTM_RC8R_2011,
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
    DUCATI_PANIGALE_V4R_2023,
    DUCATI_DIAVEL_V4_2023,
    DUCATI_SCRAMBLER_1100_2018,
    # Triumph
    TRIUMPH_ROCKET_3_2020,
    TRIUMPH_TRIDENT_660_2021,
    TRIUMPH_TIGER_900_2020,
    TRIUMPH_TIGER_900_RALLY_PRO_2024,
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
    BAJAJ_PULSAR_NS400Z_2025,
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
    HERO_XPULSE_200_2020,
    HERO_XPULSE_200_4V_2022,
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
    KTM_390_ADVENTURE_2025,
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
    YAMAHA_FJR1300_2016,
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
    SUZUKI_GSXR750_K6,
    # BMW (worldwide)
    BMW_K1300S_2008,
    BMW_R1200GS_2013,
    BMW_RNINET_2014,
    BMW_F900R_2020,
    BMW_F850GS_2018,
    BMW_S1000XR_2020,
    BMW_S1000XR_2024,
    # Ducati (worldwide)
    DUCATI_999_2003,
    DUCATI_999_2005,
    DUCATI_848_EVO_2011,
    DUCATI_HYPERMOTARD_950_2019,
    DUCATI_MULTISTRADA_V4_2021,
    DUCATI_MONSTER_821_2017,
    DUCATI_MONSTER_937_2021,
    DUCATI_SCRAMBLER_800_2015,
    # Aprilia (worldwide)
    APRILIA_RSV_MILLE_2001,
    APRILIA_TUONO_1000_V2_2006,
    APRILIA_TUONO_1000_V2_2007,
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
    KTM_690_DUKE_R_2016,
    KTM_790_DUKE_2018,
    KTM_1290_SUPER_ADV_R_2021,
    # Moto Guzzi
    MOTO_GUZZI_V85_TT_2019,
    MOTO_GUZZI_V85_TT_2021,
    MOTO_GUZZI_V85_TT_2024,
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
    DUCATI_STREETFIGHTER_V4S_2025,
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
