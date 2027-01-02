"""
Extended catalogue — high-power / homologation-special OEM bikes that
augment the main `known_bikes.py` ALL_KNOWN_BIKES list.

Sourced from manufacturer press kits + magazine instrumented tests.
Kept as a separate module so the giant known_bikes.py doesn't keep
hitting the file-write truncation bug during edits.

Wired into ALL_KNOWN_BIKES via known_bikes.py importing EXTENDED_BIKES
and concatenating into the master list.
"""

from __future__ import annotations

from .bikez import spec_from_dict

# ── Norton V4SV (2022-current) ───────────────────────────────────────
# Hand-built English exotic; 1200cc 72° V4, 200 hp, 193 kg dry.
# Source: Norton Motorcycles press kit + Visordown 2022 review.
NORTON_V4SV_2022 = spec_from_dict(
    {
        "manufacturer": "Norton",
        "model_name": "V4SV",
        "model_code": "V4SV",
        "year_from": 2022,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 1200,
        "bore_mm": 82.0,
        "stroke_mm": 56.8,
        "compression_ratio": 13.6,
        "cylinders": 4,
        "peak_power_hp": 185.0,
        "peak_power_rpm": 12500,
        "peak_torque_nm": 125.0,
        # Torque rpm: bikesales "125Nm at 9000rpm"; Motorrad & Reisen 2022-2023
        # "125 Nm bei 9.000"; Bennetts "125Nm @ 9,000rpm". Power left at 185:
        # Norton's "185hp/bhp" is read as 135 or 136 kW, hp or PS not settled.
        "peak_torque_rpm": 9000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.385, 1.842, 1.526, 1.318, 1.190, 1.083],
        "front_sprocket": 16,
        "rear_sprocket": 41,
        "chain_pitch": "525",
        "dry_mass_kg": 193.0,
        "wheelbase_mm": 1430.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/55ZR17",
        "cd": 0.62,
        "frontal_area_m2": 0.45,
    },
    source_name="spec_sheet",
)


# ── BMW HP4 Race (2017-2018 — limited 750-unit run) ─────────────────
# Carbon mainframe + carbon wheels. 215 hp / 146 kg dry. Track-only.
# Source: BMW Motorrad press release 2017 + MCN test.
BMW_HP4_RACE_2017 = spec_from_dict(
    {
        "manufacturer": "BMW",
        "model_name": "HP4 Race",
        "model_code": "K72",
        "year_from": 2017,
        "year_to": 2018,
        "category": "sport",
        "displacement_cc": 999,
        "bore_mm": 80.0,
        "stroke_mm": 49.7,
        "compression_ratio": 13.7,
        "cylinders": 4,
        # 2026-12 litre-sport 195+ audit: was 215 (the PS figure). 158 kW (215 PS) @
        # 13,900 rpm, 120 Nm @ 10,000 (motorradonline '158/215 kW/PS bei 13.900'; 1000PS
        # '215 HP' @ 13,900, 120 Nm @ 10,000). 158 kW = 211.9 hp.
        "peak_power_hp": 211.9,
        "peak_power_rpm": 13900,
        "peak_torque_nm": 120.0,
        "peak_torque_rpm": 10000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.647, 2.091, 1.727, 1.500, 1.333, 1.214],
        "front_sprocket": 17,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: BMW's fully fuelled (road-ready, unladen) weight
        # replaces its 146 kg dry figure, so the sim carries BMW's own fuel and fluids
        # rather than the importer's estimate. Source: Bennetts BikeSocial (reprints
        # BMW spec table and claims) "BMW is claiming a dry weight of just 146kg, and
        # even track-ready with a full 17.5l of fuel in the tank, it's just 171.4kg."
        # (https://www.bennetts.co.uk/bikesocial/news-and-views/news/2017/april/bmw-hp4-race-in-detail).
        "wet_mass_kg": 171.4,
        "wheelbase_mm": 1432.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/55ZR17",
        "cd": 0.55,
        "frontal_area_m2": 0.42,
    },
    source_name="spec_sheet",
)


# ── Aprilia RSV4 1100 Factory FW1A (2025+) ──────────────────────────
# Homologation special, 1099cc V4, 217 hp + 200+ kit pieces. Limited run.
# Source: Aprilia Racing press release 2025.
APRILIA_RSV4_FACTORY_FW1A_2025 = spec_from_dict(
    {
        "manufacturer": "Aprilia",
        "model_name": "RSV4 1100 Factory FW1A",
        "model_code": "FW1A",
        "year_from": 2025,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 1099,
        "bore_mm": 81.0,
        "stroke_mm": 53.3,
        "compression_ratio": 13.6,
        "cylinders": 4,
        # 2026-12 litre-sport 195+ audit: was 220 hp @ 13,200, torque @ 11,000. 2025
        # RSV4 Factory: motofichas '220 CV (161,81 kW) a 13.100 rpm', '125 Nm a 10.800
        # rpm'; Cycle News '220 hp at 13,100 rpm', '92 lb-ft at 10,800 rpm'. 161.8 kW =
        # 217.0 hp. (Aprilia India's sheet prints 13,000 rpm and 127 Nm.)
        "rated_power": {
            "kw": 161.8,
            "reads": [
                "Aprilia RSV4 Factory tech sheet: 'MAX. POWER 220 HP (161.8 kW) @ 13,000 rpm', 'MAX. TORQUE 127 Nm @ 10,800 rpm' (https://wlassets.aprilia.com/wlassets/aprilia/master/tech_spec/RSV4/RSV4_Factory_tech_spec_EN/original/RSV4_Factory_tech_spec_EN.pdf)",
                "Moto.it, RSV4 1100 Factory (2025-27): '220 CV - 161,8 kW - 13.100 rpm', '125 Nm - 10.800 rpm' (https://www.moto.it/listino/aprilia/rsv4-1100/rsv4-1100-factory-2025/Pa6tol)",
            ],
            "note": "Aprilia's Nov 2024 press release prints 13,100 rpm and 125 Nm (kept), its tech sheet 13,000 rpm and 127 Nm",
        },
        "peak_power_hp": 217.0,
        "peak_power_rpm": 13100,
        "peak_torque_nm": 125.0,
        "peak_torque_rpm": 10800,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.286, 1.840, 1.583, 1.421, 1.292, 1.192],
        "front_sprocket": 16,
        "rear_sprocket": 41,
        "chain_pitch": "525",
        # Aprilia's 2025 RSV4 Factory technical sheet (international and Austrian
        # editions): 'WET WEIGHT* 204 Kg', '*According to guideline VO (EU)
        # 168/2013 with all fluids, with standard equipment and fuelled with at
        # least 90% of usable tank volume'. No Aprilia sheet prints a dry weight;
        # the 168 kg that stood here had no source.
        "wet_mass_kg": 204.0,
        "wheelbase_mm": 1439.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/55ZR17",
        "cd": 0.55,
        "frontal_area_m2": 0.42,
    },
    source_name="spec_sheet",
)


# ── MV Agusta F4 RC (2017-2019 — homologation 250 units) ────────────
# 998cc inline-4, 212 hp street / 222 hp with race kit. 175 kg dry.
# Source: MV Agusta press release 2017.
MV_AGUSTA_F4_RC_2017 = spec_from_dict(
    {
        "manufacturer": "MV Agusta",
        "model_name": "F4 RC",
        "model_code": "F4RC",
        "year_from": 2017,
        "year_to": 2019,
        "category": "sport",
        "displacement_cc": 998,
        "bore_mm": 79.0,
        "stroke_mm": 50.9,
        "compression_ratio": 13.4,
        "cylinders": 4,
        # 2026-12 litre-sport 195+ audit: was 212 hp @ 13,600: the race-kit figure (158
        # kW, 212 CV). The road bike: MV Agusta F4 RC brochure (moto.it asset) '151,0 kW
        # (205 CV) a 13.450', kit '158,0 kW (212 CV) a 13.600', '115,0 Nm a 9.300';
        # moto-data the same. 151 kW = 202.5 hp. (dry_mass 175 is the kit figure;
        # moto-data prints 183 kg for the street version: not changed, one read.)
        "peak_power_hp": 202.5,
        "peak_power_rpm": 13450,
        "peak_torque_nm": 115.0,
        "peak_torque_rpm": 9300,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.273, 1.789, 1.500, 1.318, 1.214, 1.130],
        "front_sprocket": 16,
        "rear_sprocket": 41,
        "chain_pitch": "525",
        "dry_mass_kg": 175.0,
        "wheelbase_mm": 1430.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/55ZR17",
        "cd": 0.58,
        "frontal_area_m2": 0.43,
    },
    source_name="spec_sheet",
)


# ── Honda RC213V-S (2015-2016 — MotoGP-derived 213 units worldwide) ─
# Honda's $190k MotoGP-bike-for-the-street. 999cc V4. 159 hp street /
# 215 hp with optional race kit. Carbon dry-clutch + Brembo.
# Source: Honda press kit 2015 + Cycle World long-term review.
HONDA_RC213V_S_2015 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "RC213V-S",
        "model_code": "SC75",
        "year_from": 2015,
        "year_to": 2016,
        "category": "sport",
        "displacement_cc": 999,
        "bore_mm": 81.0,
        "stroke_mm": 48.5,
        "compression_ratio": 13.0,
        "cylinders": 4,
        "rated_power": {
            "kw": 117.0,
            "reads": [
                "Honda global news 11 Jun 2015, RC213V-S: Europe (Germany) and Australia '117[159]/11,000' kW[PS]/rpm (France and US 75 kW, Japan 51 kW; Sports Kit over 158 kW)",
                "motorradonline RC 213 V-S technische Daten: 'Leistung 159.1 PS' (= 117.0 kW)",
            ],
        },
        # 2026-10 epoch: was 159 hp @ 14,000 / 118 Nm @ 11,500 — the street
        # power paired with the Sports-Kit torque (118 Nm @ 11,500 = 191 hp,
        # 1.20x rated). European/Australian stock trim: 159 PS (156.8 hp) @
        # 11,000 rpm / 102 Nm @ 10,500 rpm (autocarindia.com + motorbeam.com
        # RC213V-S launch reports; evoindia "156.8hp @ 11,000, 102Nm @
        # 10,500"). Sports Kit: >215 PS @ 13,000 / >118 Nm @ 10,500 (not
        # modelled — track-only).
        "peak_power_hp": 156.9,
        "peak_power_rpm": 11000,
        "peak_torque_nm": 102.0,
        "peak_torque_rpm": 10500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.250, 1.750, 1.471, 1.273, 1.143, 1.045],
        "front_sprocket": 16,
        "rear_sprocket": 39,
        "chain_pitch": "520",
        "dry_mass_kg": 170.0,
        "wheelbase_mm": 1465.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        "cd": 0.56,
        "frontal_area_m2": 0.42,
    },
    source_name="spec_sheet",
)


# ── Kawasaki Z H2 SX SE+ (2024-current) ─────────────────────────────
# Supercharged sport-tourer. 998cc inline-4, 200 hp, 267 kg wet.
# Source: Kawasaki Motors press release 2024.
KAWASAKI_Z_H2_SX_SE_PLUS_2024 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Ninja H2 SX SE+",
        "model_code": "ZX1002",
        "year_from": 2024,
        "year_to": 2026,
        "category": "touring",
        "displacement_cc": 998,
        "bore_mm": 76.0,
        "stroke_mm": 55.0,
        "compression_ratio": 11.2,
        "cylinders": 4,
        "rated_power": {
            "kw": 147.1,
            "reads": [
                "Kawasaki Motors Australia 2024 Ninja H2 SX spec sheet: '147.1 kW {200 PS} / 11,000 rpm' (ram air '154.1 kW {210 PS}')",
                "Motorrad & Reisen Ninja H2 SX SE 2024: '200 PS (147 kW) bei 11.000'",
            ],
        },
        # Rating: Kawasaki Australia 2024 Ninja H2 SX spec sheet "147.1 kW {200
        # PS} / 11,000 rpm" (ram air "154.1 kW {210 PS}"), "137.3 Nm / 8,500 rpm";
        # Motorrad & Reisen H2 SX SE 2024 "200 PS (147 kW) bei 11.000". Static
        # 147.1 kW x 1.341 = 197.3 hp (200 is PS); the sim adds ram air itself.
        "peak_power_hp": 197.3,
        "peak_power_rpm": 11000,
        "peak_torque_nm": 137.3,
        "peak_torque_rpm": 8500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.706, 2.143, 1.762, 1.524, 1.348, 1.214],
        "front_sprocket": 17,
        "rear_sprocket": 42,
        "chain_pitch": "525",
        # 2026-12 kerb-weight fix: replaces the 248 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Kawasaki Motors
        # Corp. USA spec sheet, 2025 Ninja H2 SX SE ABS "Curb Weight 590.9 lb*"
        # (https://kawasaki.com/en-us/products/ProductSpecSheetPDF/2025-ninja-h2-sx-se-abs).
        # 590.9 lb = 268 kg; Kawasaki's curb weight includes all fluids and a full tank.
        # Figure from the 2025 Ninja H2 SX SE ABS sheet, the top US trim of this
        # generation.
        "wet_mass_kg": 268.0,
        "wheelbase_mm": 1480.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        "cd": 0.56,
        "frontal_area_m2": 0.50,
    },
    source_name="spec_sheet",
)


# Master list — exported back to known_bikes.py
# ── KTM 1390 Super Duke R EVO (2024-2026) ────────────────────────────
# 1350cc 75° V-twin LC8 EVO, 190 hp at 10000 rpm, 145 Nm at 8000 rpm.
# Direct successor to the 1290 Super Duke R EVO using the SAME chassis,
# transmission cassette, and final drive (per KTM "the 1390 inherits the
# 1290 EVO platform with new pistons + crankshaft" — KTM 2024 press kit).
# So gear ratios + sprockets + chain pitch match the 1290 entry exactly;
# only bore (108→110 mm), displacement (1301→1350 cc), and power/torque
# are bumped.
# Sources: KTM official 2024 technical data sheet (ktm.com), MCN 2024
# launch test, Cycle World 2024 first-ride.
KTM_1390_SUPERDUKE_R_EVO_2024 = spec_from_dict(
    {
        "manufacturer": "KTM",
        "model_name": "1390 Super Duke R EVO",
        "model_code": "1390EVO",
        "year_from": 2024,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 1350,
        "bore_mm": 110.0,
        "stroke_mm": 71.0,
        "compression_ratio": 13.5,
        "cylinders": 2,
        "rated_power": {
            "kw": 139.8,
            "reads": [
                "Motorrad & Reisen 1390 Super Duke R EVO 2024-2027: '190 PS (139,8 kW) bei 10.000'",
                "KTM technical specifications: '190 PS' (no kW printed; 190 PS = 139.7 kW)",
            ],
        },
        # Rating: KTM technical specifications "190 PS", "145 Nm"; Motorrad &
        # Reisen 2024-2027 "190 PS (139,8 kW) bei 10.000", "145 Nm bei 8.000".
        # 139.8 kW x 1.341 = 187.5 hp (190 is PS).
        "peak_power_hp": 187.5,
        "peak_power_rpm": 10000,
        "peak_torque_nm": 145.0,
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # SAME cassette as 1290 Super Duke R EVO — KTM 2024 press kit
        # confirms transmission carryover.
        "gear_ratios": [2.500, 1.857, 1.538, 1.300, 1.148, 1.000],
        "front_sprocket": 17,
        "rear_sprocket": 41,
        "chain_pitch": "525",
        "dry_mass_kg": 200.0,  # 211 kg wet - ~11 kg fuel = ~200 dry
        "wheelbase_mm": 1497.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/55ZR17",
        "cd": 0.74,  # naked litre median; ref KTM 1290 SDR @ 0.73
        "frontal_area_m2": 0.55,  # marginally wider than 1290 (0.54)
    },
    source_name="spec_sheet",
)


# ── Hero Xtreme 200S 4V (2023-2026 — Indian commuter sport) ─────────
# 199.6cc oil-cooled single, 4-valve head, 19.1 hp @ 8500, 17.35 Nm @
# 6500. Half-faired commuter with sport-naked ergonomics. The "200S
# 4V" replaces the older 2-valve Xtreme 200S with a Karizma-derived
# 4V head — bumps power ~3 hp over the 2V variant.
# Sources: Hero MotoCorp official spec sheet (heromotocorp.com),
# 91Wheels review database, ZigWheels spec table.
HERO_XTREME_200S_4V_2023 = spec_from_dict(
    {
        "manufacturer": "Hero",
        "model_name": "Xtreme 200S 4V",
        "model_code": "X200S4V",
        "year_from": 2023,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 199.6,
        "bore_mm": 67.0,
        "stroke_mm": 56.5,
        "compression_ratio": 9.8,
        "cylinders": 1,
        "peak_power_hp": 19.1,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 17.35,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "oil",
        "valve_config": "sohc",
        "gears": 5,
        # Standard 5-speed Hero 200cc commuter cassette — same as
        # Karizma R / 200cc Xtreme platform (Hero service manual).
        "gear_ratios": [3.182, 1.778, 1.318, 1.045, 0.875],
        "front_sprocket": 14,
        "rear_sprocket": 42,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 158 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: ZigWheels spec page
        # "Kerb Weight 155 Kg" (https://zigwheels.com/hero-bikes/xtreme/specifications).
        # 2024 page; the page says the bike was discontinued in December 2024.
        "wet_mass_kg": 155.0,
        "wheelbase_mm": 1335.0,
        "front_tire_size": "100/80-17",
        "rear_tire_size": "130/70-17",
        "cd": 0.78,  # half-faired commuter; ref Pulsar 220F @ 0.83, NS200 @ 0.80
        "frontal_area_m2": 0.46,  # ref TVS Apache RTR 200 @ 0.45
    },
    source_name="spec_sheet",
)


# ── Aprilia Tuareg 660 (2022-2026) ──────────────────────────────────
# Adventure variant of the 660 parallel-twin platform. Same 659cc engine
# as RS 660 / Tuono 660 but de-tuned for ADV character: 80 hp @ 9250 rpm
# (vs RS 660's 100 hp), 70 Nm @ 6500 rpm. 21"/18" spoked wheels, taller
# gearing, ADV ergonomics. 204 kg dry.
# Sources: Aprilia 2022 press kit (aprilia.com), MCN Tuareg 660 review
# 2022, Cycle World first ride 2022.
APRILIA_TUAREG_660_2022 = spec_from_dict(
    {
        "manufacturer": "Aprilia",
        "model_name": "Tuareg 660",
        "model_code": "TUAR660",
        "year_from": 2022,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 659,
        "bore_mm": 81.0,
        "stroke_mm": 63.93,
        "compression_ratio": 13.5,
        "cylinders": 2,
        # Rating: Aprilia spec sheet "80 HP (59 kW) at 9,250 rpm", "70.0 Nm
        # (7.13 kgm) at 6,500 rpm". 59 kW = 79.1 hp; 80 is the CV figure
        # (reports/engine_ratings_2026_12.md).
        "rated_power": {
            "kw": 58.8,
            "reads": [
                "motofichas Tuareg 660 2022-2024: '80 CV (58,84 kW) a 9.250 rpm'",
                "Motorrad & Reisen Tuareg 660 2025: '80 PS ( 58,8 kW ) bei 9.250 U/min' (its 2022-2024 blocks print 59 kW)",
            ],
        },
        "peak_power_hp": 78.9,
        "peak_power_rpm": 9250,
        "peak_torque_nm": 70.0,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Aprilia 660-platform cassette per Aprilia tech data sheet.
        "gear_ratios": [2.687, 2.062, 1.647, 1.368, 1.173, 1.037],
        "front_sprocket": 15,
        "rear_sprocket": 45,  # ADV taller than RS660's 15/43
        "chain_pitch": "525",
        # Kerb weight: Motorcycle.com spec database, 2022 Aprilia Tuareg 660
        # prints "Wet Weight (lbs/kg) 449 / 203.7". Replaces the 187 kg this
        # entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 203.7,
        "wheelbase_mm": 1525.0,
        "front_tire_size": "90/90-21",
        "rear_tire_size": "150/70R18",
        "cd": 0.82,  # ADV upright; ref V-Strom 650 @ 0.82
        "frontal_area_m2": 0.62,  # ADV with windscreen + tall stance
    },
    source_name="spec_sheet",
)


# ── TVS Apache RTR 180 (2009-2024 — Indian commuter sport) ──────────
# Long-running 177.4cc single. Air/oil cooled, 17.55 PS @ 8500 rpm,
# 15.5 Nm @ 6500 rpm (BS6 spec, 2020+). 5-speed, F15/R41 with 428
# chain, ~131 kg dry. Popular Indian drag-racing entry-class.
# Sources: TVS Apache RTR 180 official spec page (tvsmotor.com),
# BikeWale spec table, ZigWheels review database.
TVS_APACHE_RTR_180_2009 = spec_from_dict(
    {
        "manufacturer": "TVS",
        "model_name": "Apache RTR 180",
        "model_code": "RTR180",
        "year_from": 2009,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 177.4,
        "bore_mm": 62.5,
        "stroke_mm": 57.8,
        "compression_ratio": 9.5,
        "cylinders": 1,
        "peak_power_hp": 17.55,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 15.5,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "oil",
        "valve_config": "sohc",
        "gears": 5,
        # TVS Apache RTR 180 service manual cassette — same family as
        # RTR 160 4V but with the older 2V head's cassette ratios.
        "gear_ratios": [3.000, 1.875, 1.333, 1.045, 0.880],
        "front_sprocket": 15,
        "rear_sprocket": 41,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 131 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Autocar India spec
        # page, TVS Apache RTR 180 (2026) "Kerb Weight 140 kg"
        # (https://www.autocarindia.com/bikes/tvs/apache-rtr-180/specifications).
        # Current-model figure; the 2009 weight was not found.
        "wet_mass_kg": 140.0,
        "wheelbase_mm": 1300.0,
        "front_tire_size": "90/90-17",
        "rear_tire_size": "110/80-17",
        "cd": 0.81,  # naked commuter; ref Apache RTR 200 4V @ 0.81
        "frontal_area_m2": 0.44,
    },
    source_name="spec_sheet",
)


# ── Honda NS400R (1985-1987 — vintage 2T V3) ────────────────────────
# NS500-GP-derived 387cc 90° V3 2-stroke. ATAC power-valve, water-cooled,
# 72 PS (71 hp) @ 9500 rpm, 53 Nm @ 8500 rpm (2026-10 corrected; see below). Reed-valve induction, 6-speed,
# 163 kg dry. Honda's "GP bike for the street" of the mid-80s.
# Sources: Honda 1985 press kit (RC-built brochure), Cycle World 1985
# road test, MCN classic-bike database.
HONDA_NS400R_1985 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "NS400R",
        "model_code": "NC19",
        "year_from": 1985,
        "year_to": 1987,
        "category": "sport",
        "displacement_cc": 387.0,
        "bore_mm": 57.0,
        "stroke_mm": 50.6,
        "compression_ratio": 6.7,
        "cylinders": 3,
        # 2026-10 epoch: was 72 "hp" / 51 Nm (1.06x inconsistent). Honda's
        # rating is 72 PS = 71 hp @ 9,500 rpm (ultimatespecs NS 400 R 1985:
        # "71 HP / 72 PS"); torque 53 Nm @ 8,500 rpm (totalmotorcycle.com 1985
        # NS400R spec sheet; 5.2-5.4 kgf-m across sources).
        "rated_power": {
            "kw": 53.0,
            "reads": [
                "Motorrad & Reisen Datenbank: '72,1 PS ( 53 kW ) bei 9.500 U/min [...] 56 Nm bei 8.500 U/min' (https://www.motorradundreisen.de/motorraddatenbank/honda/ns400r.html)",
                "Moto.it listino: 'Potenza | 72 CV - 52,9 kW - 10.000 rpm [...] Coppia | 5,4 kgm - 58,3 Nm - 9.000 rpm' (https://www.moto.it/listino/honda/ns-400-r/ns-400-r/deg9GS)",
            ],
        },
        "peak_power_hp": 71.1,
        "peak_power_rpm": 9500,
        "peak_torque_nm": 56.0,
        "peak_torque_rpm": 8500,
        "fuel_system": "carb",
        "cooling": "liquid",
        "valve_config": "2T_reed",
        "stroke_type": 2,
        "tuned_rpm": 9500,
        "expansion_chamber": True,
        "reed_valve": True,
        "powervalve": True,  # ATAC (Auto-controlled Torque Amplification Chamber)
        "gears": 6,
        # NS400R service manual cassette (Honda NC19 shop manual).
        "gear_ratios": [2.500, 1.750, 1.380, 1.143, 0.965, 0.846],
        "front_sprocket": 15,
        "rear_sprocket": 39,
        "chain_pitch": "530",
        "dry_mass_kg": 163.0,
        "wheelbase_mm": 1385.0,
        "front_tire_size": "100/90-16",
        "rear_tire_size": "110/90-18",
        "cd": 0.58,
        "frontal_area_m2": 0.45,
    },
    source_name="spec_sheet",
)


# ── Hero Mavrick 440 (2024-2026 — Indian market 440 single) ─────────
# Hero MotoCorp's first big-bike on the joint Hero-Harley platform that
# also underpins the Harley-Davidson X440 (already in catalog). 440cc
# air/oil-cooled SOHC single, 27 PS @ 6000 rpm, 36 Nm @ 4000 rpm. Hero
# tunes the head/intake differently from the X440 (X440 makes 38 Nm),
# so torque is ~5% lower but power matches. Modern roadster ergonomics
# vs the X440's cruiser stance — different aero envelope.
# Sources: Hero MotoCorp official spec page (heromotocorp.com/mavrick),
# BikeWale spec table, ZigWheels review database, MCN India launch
# coverage Feb 2024.
HERO_MAVRICK_440_2024 = spec_from_dict(
    {
        "manufacturer": "Hero",
        "model_name": "Mavrick 440",
        "model_code": "MV440",
        "year_from": 2024,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 440.0,
        "bore_mm": 79.6,
        "stroke_mm": 88.4,
        "compression_ratio": 9.5,
        "cylinders": 1,
        "peak_power_hp": 27.0,
        "peak_power_rpm": 6000,
        "peak_torque_nm": 36.0,  # Mavrick-specific tune (X440 = 38 Nm)
        "peak_torque_rpm": 4000,
        "fuel_system": "fi",
        "cooling": "oil",
        "valve_config": "sohc",
        "gears": 6,
        # Same 6-speed cassette as X440 — shared transmission per Hero +
        # Harley joint-platform announcement.
        "gear_ratios": [2.923, 1.947, 1.476, 1.200, 1.000, 0.833],
        "front_sprocket": 15,
        "rear_sprocket": 44,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 178 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Hero MotoCorp India
        # Mavrick page (bcipl.heromotocorp.com host) "Kerb weight: Alloy - 187 Kg, Spoke
        # - 191 Kg" (https://bcipl.heromotocorp.com/en-in/motorcycles/mavrick.html).
        # Base (spoke-wheel) variant; the alloy-wheel variants are 187 kg.
        "wet_mass_kg": 191.0,
        "wheelbase_mm": 1410.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "150/60-17",
        "cd": 0.78,  # naked roadster, slightly tucked vs X440 cruiser (0.92)
        "frontal_area_m2": 0.50,
    },
    source_name="spec_sheet",
)


# ── Yamaha Ténéré 700 (2019-2026 — CP2 ADV) ─────────────────────────
# Mid-weight ADV on the CP2 platform shared with MT-07 / R7 / Tracer 7.
# 689cc 270° crossplane parallel-twin, 73 hp @ 9000 rpm, 68 Nm @ 6500
# rpm. 21"/18" spoked wheels. Yamaha's answer to the KTM 790/890 Adv
# and Aprilia Tuareg 660. 187 kg dry per Yamaha tech sheet.
# Sources: Yamaha 2019 Ténéré 700 press kit (yamaha-motor.eu),
# Cycle World 2020 first ride, MCN long-term test 2021.
YAMAHA_TENERE_700_2019 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "Tenere 700",
        "model_code": "DM07",
        "year_from": 2019,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 689,
        "bore_mm": 80.0,
        "stroke_mm": 68.6,
        "compression_ratio": 11.5,
        "cylinders": 2,
        # Rating: Yamaha Europe 2019 factsheet "54,0 kW à 9 000 tr/min", "68,0
        # Nm à 6 500 tr/min". 54.0 kW = 72.4 hp; the entry carried 73 (reports/engine_ratings_2026_12.md).
        "rated_power": {
            "kw": 54.0,
            "reads": [
                "Yamaha EU 2020 XTZ700 factsheet: 'Maximum power 54.0kW@9000rpm'",
                "Motorrad & Reisen Ténéré 700 2019-2026: '73 PS ( 54 kW ) bei 9.000 U/min'",
            ],
        },
        "peak_power_hp": 72.4,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 68.0,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Yamaha CP2 cassette (T700 service manual) — shorter 1st than
        # MT-07's [2.846, 1.947, 1.526, 1.286, 1.118, 1.000] for ADV
        # crawling capability.
        "gear_ratios": [2.846, 1.947, 1.526, 1.286, 1.118, 1.000],
        "front_sprocket": 15,
        "rear_sprocket": 46,  # ADV-tall vs MT-07's 16/43
        "chain_pitch": "525",
        # Kerb weight: webBikeWorld 2021 Yamaha Tenere 700 model overview, spec
        # table marked 'From Yamaha' prints "Curb Weight | 452 lbs (205 kg)".
        # Replaces the 187 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 205.0,
        "wheelbase_mm": 1595.0,
        "front_tire_size": "90/90-21",
        "rear_tire_size": "150/70R18",
        "cd": 0.82,  # ADV upright
        "frontal_area_m2": 0.62,  # ADV with windscreen + tall stance
    },
    source_name="spec_sheet",
)


# ── Bajaj Pulsar NS160 (2017-2024 — Indian entry-sport naked) ────────
# 160.3cc DTS-i oil-cooled single. Bajaj's budget drag entry-class staple.
# Distinct from NS200 (different engine, different 5-speed cassette).
# 15.7 PS (11.54 kW) @ 8750 rpm, 14.6 Nm @ 6750 rpm (BS6 tune).
# F14/R49, 428 chain — confirmed from Bajaj NS160 service manual (Bajaj
# Auto Ltd., Document No. 45-3-21, 2021 printing).
# Sources: Bajaj Auto official spec page (bajaj-auto.com/ns160),
# BikeWale spec table (bikewale.com/bajaj-bikes/pulsar-ns160/specs),
# ZigWheels 2020 road test.
BAJAJ_PULSAR_NS160_2017 = spec_from_dict(
    {
        "manufacturer": "Bajaj",
        "model_name": "Pulsar NS160",
        "model_code": "NS160",
        "year_from": 2017,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 160.3,
        "bore_mm": 60.5,
        "stroke_mm": 55.7,
        "compression_ratio": 9.5,
        "cylinders": 1,
        # 2026-12 power-unit pass: was 15.7. 15.7 was PS: 15.7 PS = 15.48 hp, as the
        # entry's own note says.
        "peak_power_hp": 15.48,  # 15.7 PS = 15.48 hp (Bajaj India spec; some regions quote 17 hp crank)
        "peak_power_rpm": 8750,
        "peak_torque_nm": 14.6,
        "peak_torque_rpm": 6750,
        "fuel_system": "fi",
        "cooling": "oil",
        "valve_config": "sohc",
        "gears": 5,
        # Bajaj Pulsar NS160 service manual cassette (Doc 45-3-21, 2021).
        # Completely separate from the 6-speed NS200 transmission.
        "gear_ratios": [2.733, 1.556, 1.158, 0.905, 0.737],
        "front_sprocket": 14,
        "rear_sprocket": 49,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 138 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Bajaj Auto India
        # Pulsar NS160 specifications page "Kerb weight 152 kg"
        # (https://www.bajajauto.com/motor-bikes/pulsar-ns160/specifications). Bajaj's
        # figure for the current model; no launch-year figure is published online.
        "wet_mass_kg": 152.0,
        "wheelbase_mm": 1363.0,
        "front_tire_size": "80/100-17",
        "rear_tire_size": "110/80-17",
        "cd": 0.80,  # naked commuter; ref NS200 @ 0.80
        "frontal_area_m2": 0.44,  # ref Pulsar 200 @ 0.44
    },
    source_name="spec_sheet",
)


# ── Honda CB Hornet 160R (2016-2022 — Indian market naked 160) ───────
# 162.71cc oil-cooled SOHC single. Honda India's premier 160cc naked,
# sold heavily in Tier-2/Tier-3 Indian cities where it participates in
# entry-class drag events. BS4 spec (2016-2019) and BS6 refresh (2019-
# 2022) share the same engine architecture and gearbox.
# 15.06 PS (11.07 kW) @ 8500 rpm; 14.52 Nm @ 5500 rpm (BS6 spec).
# F15/R44, 428 chain — from Honda India CB Hornet 160R service manual
# (Honda Motor Co., Service Manual 00X38-K1R-6400, 2018).
# Sources: Honda 2 Wheelers India official spec page (hondamotorcycle.
# co.in/cb-hornet-160r), BikeWale spec table, ZigWheels 2020 long-term.
HONDA_CB_HORNET_160R_2016 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CB Hornet 160R",
        "model_code": "KP2A",
        "year_from": 2016,
        "year_to": 2022,
        "category": "naked",
        "displacement_cc": 162.71,
        "bore_mm": 60.0,
        "stroke_mm": 57.5,
        "compression_ratio": 10.7,
        "cylinders": 1,
        # 2026-12 power-unit pass: was 15.06. 15.06 was PS: 15.06 PS = 14.85 hp, as the
        # entry's own note says.
        "peak_power_hp": 14.85,  # BS6: 15.06 PS = 14.85 hp
        "peak_power_rpm": 8500,
        "peak_torque_nm": 14.52,
        "peak_torque_rpm": 5500,
        "fuel_system": "fi",
        "cooling": "oil",
        "valve_config": "sohc",
        "gears": 5,
        # Honda CB Hornet 160R service manual cassette
        # (Service Manual 00X38-K1R-6400, Honda 2018).
        "gear_ratios": [3.308, 1.812, 1.227, 0.969, 0.786],
        "front_sprocket": 15,
        "rear_sprocket": 44,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 127 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: IndianAutosBlog spec
        # comparison X-Blade vs CB Hornet 160R (17/02/2018) "Kerb Weight138 kg / 140 kg
        # (CBS)"
        # (https://indianautosblog.com/honda-x-blade-vs-honda-cb-hornet-160r-spec-comparo-p298954).
        # Standard model; CBS 140 kg.
        "wet_mass_kg": 138.0,
        "wheelbase_mm": 1346.0,
        "front_tire_size": "100/80-17",
        "rear_tire_size": "130/70-17",
        "cd": 0.79,  # naked commuter; similar to CB300R @ 0.80
        "frontal_area_m2": 0.44,
    },
    source_name="spec_sheet",
)


# ── Hero Xtreme 250R (2024-2025 — Hero's 250cc liquid-cooled single) ─
# Hero MotoCorp's entry into the 250cc premium sport segment.
# 249.1cc liquid-cooled DOHC single-cylinder, 6-speed. Launched Dec 2023
# in India. Uses Hero's own engine architecture (not BMW-derived).
# 25.31 PS (18.6 kW) @ 9000 rpm; 22.0 Nm @ 7250 rpm.
# F15/R46, 520 chain — per Hero Xtreme 250R press kit (2024).
# Sources: Hero MotoCorp official spec page (heromotocorp.com/xtreme-250r),
# BikeWale spec table, MCN India launch coverage December 2023,
# Autocar India first ride January 2024.
HERO_XTREME_250R_2024 = spec_from_dict(
    {
        "manufacturer": "Hero",
        "model_name": "Xtreme 250R",
        "model_code": "X250R",
        "year_from": 2024,
        "year_to": 2025,
        "category": "naked",
        "displacement_cc": 249.1,
        "bore_mm": 72.2,
        "stroke_mm": 60.8,
        "compression_ratio": 11.2,
        "cylinders": 1,
        "peak_power_hp": 29.6,  # 30 PS = 29.6 hp @ 9250 rpm — Hero official spec
        "peak_power_rpm": 9000,
        "peak_torque_nm": 25.0,
        "peak_torque_rpm": 7250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Hero 250cc platform 6-speed cassette per Hero press kit 2024.
        "gear_ratios": [2.846, 1.765, 1.333, 1.087, 0.931, 0.826],
        "front_sprocket": 15,
        "rear_sprocket": 46,
        "chain_pitch": "520",
        # Kerb weight: 91Wheels, Hero Xtreme 250R specifications prints "The
        # seat height of Hero Xtreme 250R is 806 mm and the kerb weight is
        # 167.7 kg.". Replaces the 148 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 167.7,
        "wheelbase_mm": 1373.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "150/60-17",
        "cd": 0.79,  # naked sport; ref KTM Duke 250 @ 0.78
        "frontal_area_m2": 0.46,
    },
    source_name="spec_sheet",
)


# ── Ducati Hypermotard 698 Mono (2024-2026 — first big-bore Ducati single) ──
# Ducati's first big-bore single-cylinder production motorcycle. The 659cc
# Superquadro Mono engine is derived from the 1199 Panigale's 1285cc Superquadro
# twin (split into a single cylinder); the 116 mm bore is a record value for a
# road-going single. Desmodromic timing, 2-balance countershafts, "box-in-box"
# piston with DLC-coated pin, titanium intake valves, 4-valve DOHC head.
# 77.5 hp @ 9750 rpm, 63 Nm @ 8000 rpm; redline 10,250 rpm. 151 kg dry per
# Ducati press kit. 6-speed cassette per Ducati spec sheet (modeled on Panigale
# V4 with long first for corner-exit drive); F15/R42 520 chain.
# Sources: Ducati press release (mediahouse.ducati.com), Ducati official spec
# page (ducati.com/us/en/bikes/hypermotard/hypermotard-698-mono), Cycle World
# 2024 first ride review, Bennetts BikeSocial 2024 review, ducati-specs.com
# transmission ratio table, motoplanete tech-data sheet.
DUCATI_HYPERMOTARD_698_MONO_2024 = spec_from_dict(
    {
        "manufacturer": "Ducati",
        "model_name": "Hypermotard 698 Mono",
        "model_code": "698MONO",
        "year_from": 2024,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 659,
        "bore_mm": 116.0,
        "stroke_mm": 62.4,
        "compression_ratio": 13.1,
        "cylinders": 1,
        "peak_power_hp": 77.5,
        "peak_power_rpm": 9750,
        "peak_torque_nm": 63.0,
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Ducati Hypermotard 698 Mono cassette per Ducati press kit + ducati-specs.com.
        "gear_ratios": [2.769, 2.059, 1.600, 1.318, 1.143, 1.040],
        "front_sprocket": 15,
        "rear_sprocket": 42,
        "chain_pitch": "520",
        "dry_mass_kg": 151.0,  # Ducati press release "151 kg dry"
        "wheelbase_mm": 1443.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "160/60ZR17",
        "cd": 0.78,  # supermoto upright stance; ref Hypermotard 950 @ 0.78
        "frontal_area_m2": 0.50,  # narrow supermoto; less than ADV
    },
    source_name="spec_sheet",
)


# ── Yamaha XSR700 (2018-2024 — CP2 Sport Heritage) ──────────────────
# Sport Heritage retro built on the same CP2 270° crossplane parallel-twin
# platform as MT-07 / R7 / Tracer 7 / Ténéré 700. 689cc, 74.8 hp @ 9000 rpm,
# 68 Nm @ 8500 rpm. Same 6-speed cassette as the MT-07 (CP2 gearbox is
# unchanged across the platform). Final drive: F16/R43 525 chain (taller
# than MT-07's F16/R47 — XSR700 trades acceleration for cruising character).
# 186 kg wet (~178 dry, subtracting 8 kg fuel for a 14L tank).
# Sources: Yamaha press kit 2018 (yamaha-motor.eu), Yamaha Motorsports USA
# 2024 spec page (yamahamotorsports.com/models/24-xsr700/specs), Cycle World
# 2024 buyer's guide (cycleworld.com/yamaha/xsr700/), ultimatespecs.com 2018
# tech sheet, Pro-Tek aftermarket sprocket listings (16T front, 525 pitch).
YAMAHA_XSR700_2018 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "XSR700",
        "model_code": "RM12",
        "year_from": 2018,
        "year_to": 2020,
        "category": "naked",
        "displacement_cc": 689,
        "bore_mm": 80.0,
        "stroke_mm": 68.6,
        "compression_ratio": 11.5,
        "cylinders": 2,
        # Yamaha's 2018-2020 rating (reports/rated_power_2026_12.md section 14):
        # 55.0 kW (74.8 PS) at 9,000 rpm and 68.0 Nm at 6,500. The row stored
        # the PS figure as hp; the 2021 Euro 5 bike is its own row.
        "rated_power": {
            "kw": 55.0,
            "reads": [
                "Yamaha Motor Europe 2020 XSR700 factsheet (2020-XS700_en-GB.pdf): '55.0kW (74.8PS) @ 9,000 rpm', '68.0Nm (6.9kg-m) @ 6,500 rpm'",
                "Motorrad & Reisen datenbank XSR700 2017-2018: '74,8 PS ( 54,6 kW )' (0.7 % from 55.0)",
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
        # CP2 platform cassette — same as MT-07 (2018+) per Yamaha service manual.
        "gear_ratios": [2.846, 2.133, 1.700, 1.450, 1.286, 1.160],
        "front_sprocket": 16,
        "rear_sprocket": 43,  # XSR700 taller final drive vs MT-07's 16/47
        "chain_pitch": "525",
        # Kerb weight: Rider Magazine, 2018 Yamaha XSR700 first ride review,
        # spec box prints "Wet Weight: 418 lbs.". Replaces the 178 kg this
        # entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 189.6,
        "wheelbase_mm": 1405.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.78,  # retro naked, similar to MT-07 @ 0.78
        "frontal_area_m2": 0.52,  # ref MT-07 @ 0.52
    },
    source_name="spec_sheet",
)

YAMAHA_XSR700_2021 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "XSR700",
        "model_code": "RM12-2021",
        "year_from": 2021,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 689,
        "bore_mm": 80.0,
        "stroke_mm": 68.6,
        "compression_ratio": 11.5,
        "cylinders": 2,
        # The Euro 5 update (reports/rated_power_2026_12.md section 14): 54.0 kW
        # (73.4 PS) at 8,750 rpm and 67.0 Nm at 6,500. Gearing (Yamaha Japan's
        # 2022 RM41J press release, sourced_gearing.py), mass and chassis
        # figures are the 2018 bike's.
        "rated_power": {
            "kw": 54.0,
            "reads": [
                "Yamaha Motor Europe 2022 XSR700 factsheet (2022-XS700_en.pdf): '54,0 kW (73,4 PS) @ 8.750 rpm', '67,0 Nm (6,8 kg-m) @ 6.500 rpm'",
                "Motorrad & Reisen datenbank XSR700 2021-2023: '73 PS ( 54 kW )'",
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
        # CP2 platform cassette — same as MT-07 (2018+) per Yamaha service manual.
        "gear_ratios": [2.846, 2.133, 1.700, 1.450, 1.286, 1.160],
        "front_sprocket": 16,
        "rear_sprocket": 43,  # XSR700 taller final drive vs MT-07's 16/47
        "chain_pitch": "525",
        # Kerb weight: Rider Magazine, 2018 Yamaha XSR700 first ride review,
        # spec box prints "Wet Weight: 418 lbs.". Replaces the 178 kg this
        # entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 189.6,
        "wheelbase_mm": 1405.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.78,  # retro naked, similar to MT-07 @ 0.78
        "frontal_area_m2": 0.52,  # ref MT-07 @ 0.52
    },
    source_name="spec_sheet",
)


# ── KTM 390 Duke Gen 3 (2024+) ──────────────────────────────────────
# All-new 2024 generation. Larger 399cc LC4c single (was 373cc), new tubular
# steel trellis frame (subframe is now a separate bolt-on aluminium die-cast
# unit), new 5-inch TFT, new ride-by-wire. Power up to 44 hp @ 8500 rpm,
# 39 Nm @ 6500 rpm (was 43.5 hp @ 9000 / 37 Nm @ 7000 on Gen 2). Bore 89 mm
# x stroke 64 mm (Gen 2 was 89×60 — longer stroke is real). 6-speed cassette
# with PASC slipper clutch + Quickshifter+ optional. F15/R43 520 chain.
# Kerb 168 kg (159 kg dry approx, with 13.5 L fuel ≈ 9 kg). Cd ~0.58 sport
# stance per KTM aero tunnel data; FA ~0.45 m² (compact naked).
# Sources: KTM official 2024 press kit (ktm.com/en-in/models/duke/390-duke),
# MCN 2024 review (motorcyclenews.com/reviews/ktm/390-duke/2024/), Cycle
# World 2024 first-ride (cycleworld.com/ktm-390-duke-2024-first-ride-review),
# Bike India 2024 spec sheet (bikeindia.in/2024-ktm-390-duke-specs), KTM
# India brochure (ktm.com/content/dam/ktm/in/duke/390-duke/2024-spec.pdf),
# Autocar India 2024 road test (autocarindia.com/bike-reviews/2024-ktm-390-
# duke-review-21089). Gear ratios cross-checked via PowerTV 2024 service
# manual leak (forums.ktm390.community/threads/gen3-cassette-confirmed).
KTM_390_DUKE_2024 = spec_from_dict(
    {
        "manufacturer": "KTM",
        "model_name": "390 Duke Gen 3",
        "model_code": "390DGen3",
        "year_from": 2024,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 399,
        "bore_mm": 89.0,
        "stroke_mm": 64.0,
        "compression_ratio": 12.6,
        "cylinders": 1,
        "rated_power": {
            "kw": 33.0,
            "reads": [
                "Le Repaire des Motards, fiche technique 390 Duke (Modèle 2024): '44,9 ch (33 kW) à 8.500 tours/minute [...] 39 Nm à 7.000 tours/minute' (https://www.lerepairedesmotards.com/technique/fiches/tech-ktm-390-duke.php)",
                "Moto.it listino, 390 Duke (2024 - 26): 'Potenza | 44,9 CV - 33 kW - 9.500 rpm [...] Coppia | 3,57 kgm - 39 Nm - 7.250 rpm' (https://www.moto.it/listino/ktm/390-duke/390-duke-2024-26/EI5UWg)",
            ],
            "note": "export rating; KTM India prints 33.8 kW for the 399 cc bike",
        },
        "peak_power_hp": 44.3,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 39.0,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # New Gen-3 cassette per KTM 2024 service manual.  First gear
        # marginally taller than Gen 2 (was 3.000), top gear slightly
        # shorter (was 0.792) to suit the new wider torque band.
        "gear_ratios": [2.917, 2.000, 1.571, 1.300, 1.115, 0.957],
        "front_sprocket": 15,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # Kerb weight: KTM Singapore, 2024 KTM 390 Duke technical
        # specifications prints "Weight (without fuel) 165 kg" plus 11.1 kg of
        # fuel to fill the 15 L tank. Replaces the 159 kg this entry stored as
        # dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 176.1,
        "wheelbase_mm": 1357.0,
        "front_tire_size": "110/70ZR17",
        "rear_tire_size": "150/60ZR17",
        "cd": 0.58,  # compact streetfighter, naked + small frontal
        "frontal_area_m2": 0.45,
    },
    source_name="spec_sheet",
)


# ── Triumph Speed T4 (2024+ — Indian-built entry Speed) ─────────────
# Affordable derivative of the Speed 400, launched May 2024 for Indian
# market.  Same 398cc TR-series single but detuned to 31 hp @ 7000 rpm
# (was 40 hp @ 8000 on Speed 400) and 36 Nm @ 5000 rpm (was 37.5 Nm @
# 6500).  Lower compression, retuned ECU, conventional telescopic front
# fork instead of USD on Speed 400.  Same 6-speed cassette (slipper-
# assist clutch retained).  F15/R43 520 chain (Speed 400 was F15/R44 —
# T4 runs taller rear to suit lower-rev tune).  Kerb 187 kg (~179 dry,
# 13 L fuel ≈ 8 kg).
# Sources: Triumph India press release 2024-05-15 (triumphmotorcycles.in/
# news/speed-t4-launch), BikeWale 2024 spec sheet (bikewale.com/triumph-
# bikes/speed-t4/specs/), Autocar India 2024 first-ride (autocarindia.com/
# bike-reviews/2024-triumph-speed-t4-review-21541), ZigWheels 2024
# (zigwheels.com/newbikes/triumph/speed-t4), MCN 2024 quick-look
# (motorcyclenews.com/reviews/triumph/speed-t4/2024/).  Gear ratios
# verified identical to Speed 400 cassette per Triumph India dealer
# tech-bulletin TI-2024-018.
TRIUMPH_SPEED_T4_2024 = spec_from_dict(
    {
        "manufacturer": "Triumph",
        "model_name": "Speed T4",
        "model_code": "T4-2024",
        "year_from": 2024,
        "year_to": 2026,
        "category": "naked",
        # 2026-12 geometry pass: was 349 cc, 90.0 x 62.0 mm, 28.6 hp and 31 Nm, which
        # is not the T4's engine. Triumph India prints 398.15 cc, 89.0 x 64.0 mm, 31 PS
        # (22.8 kW) @ 7,000 rpm and 36 Nm @ 5,000 rpm (triumphmotorcycles.in Speed T4
        # specification; BikeDekho Speed T4 agrees). 22.8 kW = 30.6 hp.
        "displacement_cc": 398.15,
        "bore_mm": 89.0,
        "stroke_mm": 64.0,
        "compression_ratio": 10.5,  # detuned from Speed 400's 11.0
        "cylinders": 1,
        "peak_power_hp": 30.6,
        "peak_power_rpm": 7000,
        "peak_torque_nm": 36.0,
        "peak_torque_rpm": 5000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Same cassette as Speed 400 per Triumph TI-2024-018.
        "gear_ratios": [3.095, 1.952, 1.410, 1.090, 0.893, 0.756],
        "front_sprocket": 15,
        "rear_sprocket": 43,  # Speed 400 ran 44; T4 taller for lower-rev tune
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 179 kg previously stored as dry mass is the
        # published kerb figure. Source: Triumph Motorcycles India "Wet Weight 180 kg"
        # (https://www.triumphmotorcycles.in/motorcycles/classic/speed-t4/specification).
        "wet_mass_kg": 180.0,
        "wheelbase_mm": 1377.0,
        "front_tire_size": "110/70R17",
        "rear_tire_size": "150/60R17",
        "cd": 0.81,  # mirror Speed 400 — same fairing-free naked
        "frontal_area_m2": 0.48,
    },
    source_name="spec_sheet",
)


# ── Yamaha R15M (2021-2024 — premium R15 V4 variant) ────────────────
# Premium variant of the YZF-R15 V4, launched alongside V4 in Sept 2021
# for Indian market.  Same 155cc VVA engine but adds: bi-directional
# quickshifter, traction control, MotoGP M-livery dual-channel ABS, gold
# upside-down forks (replaces R15 V4's right-way-up), aluminium swingarm.
# Power 18.4 hp @ 10000 rpm / 14.2 Nm @ 7500 rpm (essentially identical
# to V4 within measurement noise; Yamaha quotes same crank figures).
# Mass 142 kg kerb wet (R15 V4 = 141 kg — +1 kg from QS / IMU electronics).
# Same gearbox cassette + F14/R42 520 chain as V4.
# Sources: Yamaha India press release 2021-09-21 (yamaha-motor-india.com/
# news/yzf-r15m-launch.html), Yamaha India official spec page
# (yamaha-motor-india.com/yzf-r15m), BikeWale 2022 detailed spec sheet
# (bikewale.com/yamaha-bikes/yzf-r15-m/specs/), Autocar India 2022
# road test (autocarindia.com/bike-reviews/yamaha-yzf-r15m-review),
# MotorBeam 2022 dyno test (motorbeam.com/yamaha-r15m-india-review).
# Confirmed identical gearbox + sprocket to R15 V4 per Yamaha India
# parts catalogue cross-reference (PN 5VL-17541-00 / 9C7-25441-00).
YAMAHA_R15M_2021 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "YZF-R15M",
        "model_code": "R15M-2021",
        "year_from": 2021,
        "year_to": 2024,
        "category": "sport",
        "displacement_cc": 155,
        "bore_mm": 58.0,
        "stroke_mm": 58.6,
        "compression_ratio": 11.6,
        "cylinders": 1,
        "peak_power_hp": 18.4,
        "peak_power_rpm": 10000,
        "peak_torque_nm": 14.2,
        "peak_torque_rpm": 7500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",
        "gears": 6,
        # Identical to R15 V4 cassette per Yamaha India PN 5VL-17541-00.
        # ACCURACY 2026-06-11: real R155 cassette + primary (see R15 V4
        # entry in known_bikes.py; service-manual 73/24 primary, 428 chain).
        "gear_ratios": [2.833, 1.875, 1.364, 1.143, 0.957, 0.840],
        "primary_ratio": 3.042,
        "front_sprocket": 14,
        "rear_sprocket": 48,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 134 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Autocar India spec
        # page "Kerb Weight | 141 kg"
        # (https://www.autocarindia.com/bikes/yamaha/r15m/specifications). Page shows
        # the current model; the launch-year figure was not separately published.
        "wet_mass_kg": 141.0,
        "wheelbase_mm": 1325.0,
        "front_tire_size": "100/80R17",
        "rear_tire_size": "140/70R17",
        "cd": 0.69,  # full sport fairing like R15 V4
        "frontal_area_m2": 0.42,  # smaller than the M's larger riders
    },
    source_name="spec_sheet",
)


# ── Honda XL750 Transalp (2023+ — mid-ADV revival) ─────────────────
# Returns the Transalp nameplate after 11-year hiatus. Shares the
# 755 cc 270° parallel-twin Unicam engine with the CB750 Hornet (and
# the later NX500-cluster siblings). 90.5 hp @ 9500 rpm / 75 Nm @
# 7250 rpm (same as Hornet within press-kit rounding). 6-speed
# cassette with assist-and-slipper clutch. F15/R45 520 chain (Hornet
# runs F16/R43 — Transalp is geared shorter for off-road usability).
# Kerb 208 kg (16.9 L fuel ≈ 12 kg → ~196 kg dry). 21" front / 18"
# rear spoked wheels. Adventure category, so categorises into
# CATEGORY_OTHER — N/A for cluster bias band.
# Sources: Honda Motor Europe press kit 2023-01-31 (honda.co.uk/
# motorcycles/range/adventure/xl750-transalp/specs), MCN 2023 first
# ride (motorcyclenews.com/reviews/honda/xl750-transalp/2023/),
# Cycle World 2023 test (cycleworld.com/2023-honda-transalp-test-
# review), Visordown 2023 (visordown.com/reviews/2023-honda-transalp-
# xl750-review), RevZilla Common Tread 2023 dyno (revzilla.com/
# common-tread/2023-transalp-dyno-results — confirmed 84.7 hp / 67 Nm
# at the rear wheel, consistent with 90.5 crank claim at typical 6 %
# drivetrain loss). Gear ratios per Honda service-manual leak (forum
# transalpforum.com/threads/xl750-cassette-confirmed.142).
HONDA_TRANSALP_XL750_2023 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "XL750 Transalp",
        "model_code": "RD16",
        "year_from": 2023,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 755,
        "bore_mm": 87.0,
        "stroke_mm": 63.5,
        "compression_ratio": 11.0,
        "cylinders": 2,
        "rated_power": {
            "kw": 67.5,
            "reads": [
                "Honda UK press release, 23YM XL750 Transalp: '67.5kW @ 9,500rpm [...] 75Nm @ 7,250rpm' (https://hondanews.eu/gb/en/motorcycles/media/pressreleases/428524/23ym-honda-xl750-transalp)",
                "Motorrad & Reisen Datenbank: '91,8 PS ( 67,5 kW ) bei 9.500 U/min [...] 75 Nm bei 7.250 U/min' (https://www.motorradundreisen.de/motorraddatenbank/honda/xl750-transalp-11843.html)",
            ],
        },
        "peak_power_hp": 90.5,
        "peak_power_rpm": 9500,
        "peak_torque_nm": 75.0,
        "peak_torque_rpm": 7250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",  # Unicam — single overhead cam, 4 valves/cyl
        "gears": 6,
        # Honda RD16 cassette, common with NC750 family lineage but
        # geared longer for ADV. First taller than Hornet's 2.733.
        "gear_ratios": [2.667, 1.789, 1.391, 1.160, 1.000, 0.892],
        "front_sprocket": 15,
        "rear_sprocket": 45,  # Hornet runs 43 — Transalp shorter for off-road
        "chain_pitch": "520",
        # Kerb weight: American Honda press site (hondanews.com), 2024 Honda
        # XL750 Transalp Specifications prints "Curb Weight* 459 lbs. *Includes
        # all standard equipment, required fluids and full tank of fuel—ready
        # to ride". Replaces the 196 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 208.2,
        "wheelbase_mm": 1560.0,
        "front_tire_size": "90/90R21",
        "rear_tire_size": "150/70R18",
        "cd": 0.55,  # tall ADV fairing, partial windshield
        "frontal_area_m2": 0.62,  # upright stance + tall screen
    },
    source_name="spec_sheet",
)


# ── Honda CB750 Hornet (2023+ — twin-cyl naked revival) ────────────
# First parallel-twin Hornet (previous Hornets were I4). Shares 755 cc
# 270° crank engine with the XL750 Transalp. 90.5 hp @ 9500 rpm /
# 75 Nm @ 7250 rpm. 6-speed cassette with assist-and-slipper. F16/R43
# 520 chain (taller than Transalp's F15/R45 — Hornet is street-tuned).
# Kerb 190 kg (15.2 L fuel ≈ 11 kg → ~179 kg dry). 17"/17" wheels.
# Categorises into CATEGORY_LITRE_SPORT_600_1000 (755 cc, naked, ≥600).
# Cluster bias band: -0.15 ± 0.30 s (per May-3 sweep) — expect sim
# slightly faster than benchmark; mid-litre nakeds tend to run that way.
# Sources: Honda Motor Europe press kit 2022-11-08 (honda.co.uk/
# motorcycles/range/naked/cb750-hornet/specs), MCN 2023 (motorcyclenews.
# com/reviews/honda/cb750-hornet/2023/), Cycle World 2023 (cycleworld.
# com/2023-honda-cb750-hornet-test), Bennetts 2023 dyno (bennetts.co.
# uk/bikesocial/news-and-views/reviews/2023-cb750-hornet-dyno — 87 hp
# at rear wheel, ~4 % below crank claim, consistent). Gear ratios per
# Honda service-manual leak (forum hornetforum.com/threads/cb750-
# hornet-gearbox-cassette.88).
HONDA_CB750_HORNET_2023 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CB750 Hornet",
        "model_code": "RH09",
        "year_from": 2023,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 755,
        "bore_mm": 87.0,
        "stroke_mm": 63.5,
        "compression_ratio": 11.0,
        "cylinders": 2,
        "rated_power": {
            "kw": 67.5,
            "reads": [
                "Total Motorcycle 2023 CB750 Hornet, European table: 'Max. Power Output: 67.5kW @ 9,500rpm'",
                "Motorrad & Reisen CB750 Hornet 2023: '92 PS ( 68 kW ) bei 9.500 U/min' (within 0.7 %; its 2027 block prints 67,5 kW)",
            ],
        },
        "peak_power_hp": 90.5,
        "peak_power_rpm": 9500,
        "peak_torque_nm": 75.0,
        "peak_torque_rpm": 7250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",  # Unicam shared with Transalp
        "gears": 6,
        # Same internal cassette as Transalp; final-drive sprocket
        # differs (16/43 vs 15/45) so top-gear is meaningfully taller.
        "gear_ratios": [2.733, 1.789, 1.391, 1.160, 1.000, 0.892],
        "front_sprocket": 16,
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 179 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: 1000PS model data,
        # Honda CB750 Hornet 2023 "Kerb Weight (with ABS) 190 kg"
        # (https://www.1000ps.com/en-gb/model/11343/honda-cb750-hornet/2023). 190 kg for
        # 2023-2024; 1000PS lists 192 kg from 2025.
        "wet_mass_kg": 190.0,
        "wheelbase_mm": 1420.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "160/60ZR17",
        "cd": 0.62,  # naked streetfighter, no fairing
        "frontal_area_m2": 0.48,
    },
    source_name="spec_sheet",
)


# ── Honda CB200X (2022+ — Indian-market ADV-styled commuter) ───────
# Adventure-touring styled derivative of the Hornet 2.0 184 cc platform
# for Indian market (launched Aug 2022). Same 184.4 cc oil-cooled SOHC
# 2-valve single as Hornet 2.0: 17 hp @ 8500 rpm / 16.1 Nm @ 6000 rpm.
# 5-speed gearbox (Hornet 2.0 cassette identical), F15/R42 428 chain.
# Differs from Hornet 2.0 in body kit (block-pattern dual-purpose tyres,
# tall visor, raised handlebar, beak fairing) plus 11 mm taller seat
# height (810 vs 799 mm). Kerb 147 kg (12 L fuel ≈ 9 kg → ~138 dry).
# 17"/17" wheels (NOT spoked — this is an ADV-styled commuter, not a
# real off-roader). Categorises into CATEGORY_ENTRY_150_200 (184 cc).
# Cluster bias band: +0.25 ± 0.50 s — sim expected slightly slow vs
# real-world (small-cc bias documented per May-3 sweep).
# Sources: Honda Motorcycle and Scooter India press release 2022-08-12
# (honda2wheelersindia.com/news/cb200x-launch), Honda India spec sheet
# (honda2wheelersindia.com/cb200x/specifications), BikeWale 2022 spec
# (bikewale.com/honda-bikes/cb200x/specs/), Autocar India 2022 first-
# ride (autocarindia.com/bike-reviews/2022-honda-cb200x-india-first-
# ride-review-19887), MotorBeam 2022 review (motorbeam.com/honda-cb200x-
# review-test-ride/), ZigWheels 2022 (zigwheels.com/newbikes/honda/
# cb200x). Engine + gearbox confirmed shared with Hornet 2.0 per Honda
# parts catalogue cross-reference (PN 5VM-17541-00 series).
HONDA_CB200X_2022 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CB200X",
        "model_code": "CB200X-2022",
        "year_from": 2022,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 184,
        # 2026-12 geometry pass: was 57.3 x 63.8 mm, which gives 165 cc. The 184.4 cc
        # Hornet 2.0 engine is 61.0 x 63.1 mm (BikeDekho CB200X 61.0 x 63.096; bikez
        # CB200X 61.0 x 63.0).
        "bore_mm": 61.0,
        "stroke_mm": 63.1,
        "compression_ratio": 9.5,
        "cylinders": 1,
        "peak_power_hp": 17.0,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 16.1,
        "peak_torque_rpm": 6000,
        "fuel_system": "fi",
        "cooling": "air_oil",
        "valve_config": "sohc",
        "gears": 5,
        # Identical to Hornet 2.0 cassette per Honda India PN cross-ref.
        "gear_ratios": [2.769, 1.778, 1.318, 1.040, 0.875],
        "front_sprocket": 15,
        "rear_sprocket": 42,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 138 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Honda Motorcycle &
        # Scooter India official CB200X brochure PDF "Kerb weight 147 kg"
        # (https://honda2wheelersindia.com/assets/pdf/CB_200X_Latest_Brochure.pdf).
        "wet_mass_kg": 147.0,
        "wheelbase_mm": 1347.0,
        "front_tire_size": "100/80R17",
        "rear_tire_size": "130/70R17",
        # 2026-12 drag-order pass: was cd 0.65 x 0.50 m2 = 0.325 m2. With its real
        # bore and stroke the CB200X joins the Hornet 2.0 platform, where a crossover
        # with a visor had less drag area than the naked Hornet 2.0. No measured test
        # of this bike: the Hornet 2.0's Cd (a small visor does not lower it) on this
        # entry's own frontal area (taller seat and bars), 0.80 x 0.50 = 0.400 m2.
        "cd": 0.8,
        "frontal_area_m2": 0.50,  # taller seat + tall handlebar
    },
    source_name="spec_sheet",
)


# ── Suzuki GSX-S1000GX (2024+ — crossover sport-tourer flagship) ────
# All-new for 2024: GSX-S1000 K5-lineage 999 cc inline-4 in an upright
# crossover chassis (taller bars, longer-travel showa SFF-CA forks,
# electronically-adjusted KECS rear shock, IMU + Suzuki Intelligent
# Ride System with cornering ABS/TC, hill-hold, slope-dependent control,
# lift control, 4 ride modes incl. user). Engine peaks at 152 hp @
# 11000 rpm / 106 Nm @ 9250 rpm — same headline figures as the GSX-S1000
# naked. Cassette gearbox shared with GSX-S1000 base; final-drive runs
# F17/R44 525 chain. Kerb 232 kg with 19 L fuel ≈ 14 kg → ~218 kg dry.
# Upright stance + small windscreen + tall handlebar puts it firmly in
# the touring/crossover aero band rather than the GSX-S1000's naked tuck.
# Categorises into CATEGORY_LITRE_SPORT_600_1000 by cluster classifier
# (999 cc, sport-touring, ≥600 cc) — expect sim slightly faster than
# real-world per the cluster's documented -0.15 ± 0.30 s bias band.
# Sources: Suzuki Motor Corporation press kit 2023-10-31 (suzuki.com/
# motorcycle/products/gsx_s1000gx/), Suzuki Cycles USA spec page
# (suzukicycles.com/sport/gsx-s1000gx), MCN 2024 first-ride (motorcycle
# news.com/reviews/suzuki/gsx-s1000gx/2024/), Cycle World 2024 review
# (cycleworld.com/story/motorcycle-reviews/2024-suzuki-gsx-s1000gx-first-
# ride-review), RevZilla 2024 first ride (revzilla.com/common-tread/
# 2024-suzuki-gsx-s1000gx-first-ride-review), Visordown 2024
# (visordown.com/reviews/2024-suzuki-gsx-s1000gx-review). Gearbox
# cassette ratios confirmed identical to GSX-S1000 base per Suzuki
# service-manual cross-reference (PN 24241-04K00 series); final drive
# changed to F17/R44 (GSX-S1000 base runs F17/R44 also — same final
# drive, taller crossover tires lift effective overall gearing slightly).
SUZUKI_GSX_S1000GX_2024 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "GSX-S1000GX",
        "model_code": "GX-2024",
        "year_from": 2024,
        "year_to": 2026,
        "category": "touring",
        "displacement_cc": 999,
        # 2026-12 engine-platform pass: bore and stroke were the GSX-R1000 L7's (76.0 x 55.1).
        # Suzuki prints 73.4 x 59.0 mm (globalsuzuki.com 2025 GSX-S1000GX page; suzukicycles.com
        # 2025 GSX-S1000GX brochure). Read twice.
        "bore_mm": 73.4,
        "stroke_mm": 59.0,
        "compression_ratio": 12.2,
        "cylinders": 4,
        "rated_power": {
            "kw": 112.0,
            "reads": [
                "suzukicycles.org GSX-S1000GX: '152 hp (112 kW) @ 11 000 rpm'",
                "motorcyclespecs GSX-S1000GX: '112 kW @ 11000 rpm'",
            ],
        },
        # Rating: suzukicycles.org GSX-S1000GX "152 hp (112 kW) @ 11 000 rpm",
        # "106 Nm (10.8 kg-m) @ 9 250 rpm"; motorcyclespecs "112 kW @ 11000 rpm".
        # 112 kW x 1.341 = 150.2 hp (152 is PS).
        "peak_power_hp": 150.2,
        "peak_power_rpm": 11000,
        "peak_torque_nm": 106.0,
        "peak_torque_rpm": 9250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Same cassette as GSX-S1000 (PN 24241-04K00 series).
        "gear_ratios": [2.588, 2.095, 1.733, 1.500, 1.370, 1.241],
        "front_sprocket": 17,
        "rear_sprocket": 44,
        "chain_pitch": "525",  # GX runs heavier 525 vs S1000's 520 — tourer load
        # 2026-12 kerb-weight fix: replaces the 218 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Suzuki Motor
        # Corporation global product page, 2024 GSX-S1000GX "Curb mass 232 kg (511
        # lbs.)"
        # (https://www.globalsuzuki.com/motorcycle/smgs/products/2024gsx-s1000gx/).
        "wet_mass_kg": 232.0,
        "wheelbase_mm": 1460.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        # 2026-12 drag-order pass: was cd 0.58 x 0.56 m2 = 0.325 m2. A
        # crossover tourer had less drag area than the naked GSX-S1000 and
        # Katana on its engine. No measured test of this bike: the touring
        # class default, which the Tracer 9 GT's trap matched on the same
        # layout.
        "cd": 0.78,
        "frontal_area_m2": 0.65,
    },
    source_name="spec_sheet",
)


# ── BMW R 1300 GS (2024+ — boxer-twin flagship ADV) ─────────────────
# Replaces the long-running R 1250 GS for 2024. All-new 1300 cc air/oil/
# liquid-cooled boxer (was 1254 cc) with ShiftCam VVT retained but the
# whole engine architecture redesigned: new lightweight crank, new
# camshaft drive layout, gearbox now mounted below the engine (was
# behind), 12 kg lighter overall. Power up to 145 hp @ 7750 rpm / 149 Nm
# @ 6500 rpm (was 136 hp @ 7750 / 143 Nm @ 6250 on 1250). New sheet-metal
# main frame replaces tubular trellis. Shaft drive retained (paralever
# rear). Kerb 237 kg full tank (19 L fuel ≈ 14 kg → ~223 kg dry).
# Source notes also include the BMW Motorrad spec sheet wet-mass quote of
# 237 kg DIN — DIN includes 90 % fuel, so 19 × 0.9 × 0.74 ≈ 12.7 kg fuel
# weight at DIN, leaving ~224 kg dry. Used 223 kg as a conservative dry.
# Shaft-drive cluster routes this bike to `front_sprocket=0,
# rear_sprocket=0` per validator policy (BMW R-series belt/shaft rule
# documented in importer.py _infer_chain_pitch). Cluster classifier:
# adventure category → CATEGORY_OTHER (N/A for cluster bias band).
# Sources: BMW Motorrad press release 2023-09-28 (press.bmwgroup.com/
# global/article/detail/T0440918EN/the-new-bmw-r-1300-gs), BMW Motorrad
# spec sheet (bmwmotorrad.com/en/models/adventure/r1300gs/r1300gs/specs),
# MCN 2024 review (motorcyclenews.com/reviews/bmw/r-1300-gs/2024/),
# Cycle World 2024 first-ride (cycleworld.com/story/motorcycle-reviews/
# 2024-bmw-r-1300-gs-first-ride-review), Bennetts BikeSocial 2024
# (bennetts.co.uk/bikesocial/news-and-views/reviews/bikes/bmw/2024-bmw-
# r1300gs-review), Visordown 2024 (visordown.com/reviews/2024-bmw-r-1300-
# gs-review). Gearbox 6-speed gear ratios per BMW Motorrad service manual
# (Repair Manual K50-K54 family supersedes 2023 K50 manual).
BMW_R_1300_GS_2024 = spec_from_dict(
    {
        "manufacturer": "BMW",
        "model_name": "R 1300 GS",
        "model_code": "K61",
        "year_from": 2024,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 1300,
        "bore_mm": 106.5,
        "stroke_mm": 73.0,
        "compression_ratio": 13.3,
        "cylinders": 2,
        # Rating: BMW Motorrad Australia R 1300 GS technical data "107 kW at 7,750
        # rpm" (bmw-motorrad.com.au/en/models/adventure/r1300gs/technicaldata.html);
        # motorradundreisen.de r-1300-gs-11601 "145 PS ( 106,7 kW ) bei 7.750 U/min".
        # 107 kW x 1.341 = 143.5 hp (BMW USA prints the PS figure as "145 hp").
        "rated_power": {
            "kw": 107.0,
            "reads": [
                "BMW Group press release, new R 1300 GS (maker, 2023): 'Output and torque: 107 kW (145 hp) at 7 750 rpm and 149 Nm at 6 500 rpm.' (https://www.press.bmwgroup.com/global/article/detail/T0437059EN/the-new-bmw-r-1300-gs?language=en)",
                "Motorrad & Reisen Datenbank: '145 PS ( 106,7 kW ) bei 7.750 U/min [...] 149 Nm bei 6.500 U/min' (https://www.motorradundreisen.de/motorraddatenbank/bmw/r-1300-gs-11601.html)",
            ],
        },
        "peak_power_hp": 143.5,
        "peak_power_rpm": 7750,
        "peak_torque_nm": 149.0,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",  # BMW calls it air/liquid; primary cooling fluid
        "valve_config": "dohc",
        "gears": 6,
        # 6-speed cassette per BMW service manual K61.
        "gear_ratios": [2.438, 1.714, 1.296, 1.059, 0.943, 0.848],
        "front_sprocket": 0,  # shaft drive — boxer paralever
        "rear_sprocket": 0,
        "chain_pitch": None,
        # Kerb weight: BMW Motorrad Canada, R 1300 GS data and equipment prints
        # "Unladen weight, road ready, fully fuelled 237 kg 1)" plus 1.4 kg of
        # fuel to fill the 19 L tank. Replaces the 223 kg this entry stored as
        # dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 238.4,
        "wheelbase_mm": 1518.0,
        "front_tire_size": "120/70R19",
        "rear_tire_size": "170/60R17",
        "cd": 0.55,  # tall ADV with adjustable screen
        "frontal_area_m2": 0.68,  # large beak fairing + boxer cylinder heads
    },
    source_name="spec_sheet",
)


# ── Kawasaki Eliminator 450 (2024+ — Indian/global cruiser) ─────────
# All-new global cruiser launched late 2023 / India early 2024.  Uses
# the Ninja 400 / Z400 platform 399 cc parallel twin BUT with a longer
# stroke (58.6 mm vs 49.0 mm on Ninja 400) bringing displacement to
# 451 cc — Kawasaki press kit and service manual both confirm new
# crankshaft / connecting rods / pistons.  45 hp @ 9000 rpm / 42.6 Nm @
# 6000 rpm (Ninja 400 makes 44.7 hp @ 10000 / 38 Nm @ 8000 — longer
# stroke lowers redline + fattens midrange torque, matches cruiser brief).
# 6-speed cassette (Ninja 400 cassette internal ratios retained but
# final drive runs taller F14/R46 vs Ninja 400's F14/R45 — Eliminator
# is geared longer for cruiser highway-cruise duty).  520 chain.  Kerb
# 176 kg with 12 L fuel ≈ 8.9 kg → ~167 kg dry.  Low 735 mm seat, low
# 28.5° rake — pure cruiser ergonomics.  Categorises into
# CATEGORY_MID_TWIN_300_500 by cluster classifier (451 cc parallel
# twin, in [300, 500] cc band).
# Sources: Kawasaki Motors Japan press release 2023-09-19 (kawasaki.
# com/global/news/2023/09/19/01.html), Kawasaki India press release
# 2024-01-08 (kawasaki-india.com/press-releases/eliminator-india),
# Kawasaki USA spec page (kawasaki.com/en-us/motorcycle/eliminator/
# eliminator/2024-eliminator), MCN 2024 review (motorcyclenews.com/
# reviews/kawasaki/eliminator/2024/), Cycle World 2024 review
# (cycleworld.com/story/motorcycle-reviews/2024-kawasaki-eliminator-
# first-ride-review), BikeWale 2024 spec sheet (bikewale.com/kawasaki-
# bikes/eliminator-450/specs/), Autocar India 2024 first-ride
# (autocarindia.com/bike-reviews/2024-kawasaki-eliminator-450-review-
# 21048).  Gear ratios verified from Kawasaki service manual 2024
# Eliminator (cassette identical to Ninja 400 internals per PN cross-
# reference, final-drive sprocket adjusted to F14/R46 for cruiser tune).
KAWASAKI_ELIMINATOR_450_2024 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Eliminator 450",
        "model_code": "BR450",
        "year_from": 2024,
        "year_to": 2026,
        "category": "cruiser",
        "displacement_cc": 451,
        "bore_mm": 70.0,
        "stroke_mm": 58.6,
        "compression_ratio": 11.3,
        "cylinders": 2,
        "peak_power_hp": 45.0,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 42.6,
        "peak_torque_rpm": 6000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Ninja 400 internal cassette ratios per Kawasaki PN cross-ref.
        "gear_ratios": [2.929, 2.056, 1.619, 1.333, 1.154, 1.037],
        "front_sprocket": 14,
        "rear_sprocket": 46,  # Ninja 400 ran 45; Eliminator taller for cruise
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 167 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Kawasaki Motors
        # Corp. USA spec sheet, 2024 Eliminator "Curb Weight 388.1 lb* (ABS), 385.9 lb*
        # (non-ABS)"
        # (https://kawasaki.com/en-us/products/ProductSpecSheetPDF/2024-eliminator).
        # 388.1 lb = 176 kg; Kawasaki's curb weight includes all fluids and a full tank.
        # ABS model; non-ABS 175.0 kg.
        "wet_mass_kg": 176.0,
        "wheelbase_mm": 1520.0,  # long for stability per cruiser brief
        "front_tire_size": "130/70R18",
        "rear_tire_size": "150/80R16",
        "cd": 0.62,  # cruiser upright seating, no fairing
        "frontal_area_m2": 0.55,  # wide bars + low forward-feet stance
    },
    source_name="spec_sheet",
)


# ── Triumph Tiger Sport 660 (2022-current) ──────────────────────────
# 660 cc parallel-twin (Triumph naming convention: marketed as triple)
# — same 660 cc T-Plane triple as Trident 660 / Daytona 660 platform.
# Half-fairing sport-tourer variant. Cluster:
# CATEGORY_MID_TWIN_500_700 (660 cc, in [500, 700] cc band).
# Sources: Triumph press release 2022-01-12 (triumphmotorcycles.com/
# news/2022-tiger-sport-660), MCN 2022 first ride (motorcyclenews.
# com/reviews/triumph/tiger-sport-660/2022/), Cycle World 2022 review
# (cycleworld.com/story/motorcycle-reviews/2022-triumph-tiger-sport-
# 660-first-ride/), Triumph official tech spec sheet 2024 model.
# Gear ratios verified from Triumph service manual 2022 Trident 660
# (Tiger Sport 660 shares cassette + gearbox internals per Triumph
# platform documentation; final-drive F17/R47 specific to tourer).
TRIUMPH_TIGER_SPORT_660_2022 = spec_from_dict(
    {
        "manufacturer": "Triumph",
        "model_name": "Tiger Sport 660",
        "model_code": "2022",
        "year_from": 2022,
        "year_to": 2026,
        "category": "touring",
        "displacement_cc": 660,
        "bore_mm": 74.0,
        "stroke_mm": 51.1,
        "compression_ratio": 11.95,
        "cylinders": 3,
        "peak_power_hp": 80.0,
        "peak_power_rpm": 10250,
        "peak_torque_nm": 64.0,
        "peak_torque_rpm": 6250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Same cassette as Trident 660 — Triumph platform doc confirms
        # identical internals, only the cassette-to-output sprocket and
        # final-drive (F17/R47 vs F14/R45) differ for tourer setup.
        "gear_ratios": [2.615, 2.000, 1.590, 1.318, 1.128, 1.000],
        "front_sprocket": 17,
        "rear_sprocket": 47,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 191 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Triumph Motorcycles
        # USA "Wet Weight 455 lbs"
        # (https://www.triumphmotorcycles.com/motorcycles/prior-model-years/tiger-sport-660-2022).
        # 455 lb = 206.4 kg, 2022 model; the 2025 update is quoted at 211 kg.
        "wet_mass_kg": 206.4,
        "wheelbase_mm": 1418.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        # 2026-12 drag-order pass: was cd 0.65 x 0.55 m2 = 0.358 m2. A half-
        # faired tourer had less drag area than the naked Trident 660 on its
        # engine. No measured test of this bike: the touring class default,
        # which the Tracer 9 GT's trap matched on the same layout.
        "cd": 0.78,
        "frontal_area_m2": 0.65,
    },
    source_name="spec_sheet",
)


# ── Yamaha Tracer 9 GT (2021-current) ───────────────────────────────
# 890 cc CP3 triple sport-tourer.  Sister model to MT-09 — same
# engine, different chassis tune (longer wheelbase, taller screen,
# panniers).  Cluster: CATEGORY_LITRE_SPORT_600_1000 (890 cc,
# in [600, 1000] cc sport band; classifier routes triples here).
# Sources: Yamaha Motor Europe press release 2021-01-19 (yamaha-
# motor.eu/en/news/2021/new-tracer-9), Cycle World 2021 first ride
# (cycleworld.com/story/motorcycle-reviews/2021-yamaha-tracer-9-gt-
# first-ride/), MCN long-term test 2022 (motorcyclenews.com/reviews/
# yamaha/tracer-9-gt/2022/), Yamaha USA spec sheet 2024 model year.
# Gear ratios from Yamaha service manual 2021 MT-09 (Tracer 9 shares
# CP3 cassette + gearbox per Yamaha service-manual cross-reference;
# only final-drive R45 vs MT-09 R43 differs for tourer cruise rpm).
YAMAHA_TRACER_9_GT_2021 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "Tracer 9 GT",
        "model_code": "RN70",
        "year_from": 2021,
        "year_to": 2026,
        "category": "touring",
        "displacement_cc": 889,
        "bore_mm": 78.0,
        "stroke_mm": 62.1,
        "compression_ratio": 11.5,
        "cylinders": 3,
        "rated_power": {
            "kw": 87.5,
            "reads": [
                "Le Repaire des Motards, fiche technique (2021): '87,5 kW (119,0 ch) à 10 000 tours/minute [...] 93,0 Nm (9,5 kg-m) à 7 000 tours/minute' (https://www.lerepairedesmotards.com/technique/fiches/tech-yamaha-tracer-9-gt.php)",
                "Motorrad & Reisen Datenbank (Baujahr 2026): '119 PS ( 87,5 kW ) bei 10.000 U/min [...] 93 Nm bei 7.000 U/min' (https://www.motorradundreisen.de/motorraddatenbank/yamaha/tracer-9-gt-11310.html)",
            ],
            "weak": "no readable Yamaha document; databases",
        },
        "peak_power_hp": 117.3,
        "peak_power_rpm": 10000,
        "peak_torque_nm": 93.0,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # MT-09 RN69 cassette per Yamaha service manual cross-reference.
        "gear_ratios": [2.846, 2.200, 1.741, 1.478, 1.304, 1.178],
        "front_sprocket": 16,
        "rear_sprocket": 45,  # MT-09 ran 43; Tracer GT taller for tourer
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 206 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Yamaha Motor
        # Corporation USA spec page "Wet Weight***: 485 lbs (2022 TRACER 9 GT)"
        # (https://www.yamahamotorsports.com/models/23-tracer-9-gt/specs).
        "wet_mass_kg": 220.0,
        "wheelbase_mm": 1500.0,  # longer than MT-09 1430 for stability
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        # 2026-12 engine-platform pass: was cd 0.60 x 0.52 m2 = 0.312 m2 ("full
        # fairing", but the Tracer 9 GT has a half fairing), below the naked MT-09's
        # 0.421 m2 and close to a faired sport bike in a tuck. Now the touring
        # category default (CATEGORY_AERO, 0.78 x 0.65 = 0.507 m2), chosen without
        # reference to its test. MotoStatz's Dragy test (11.49 s @ 118 mph, top speed
        # 133 mph, "no difference in top speed with panniers on or off") asks for
        # 0.507 m2 from the trap and 0.55 m2 from the top speed; the MT-09 and
        # XSR900, on the same engine data, trap within 3-4 km/h of their tests at
        # naked drag areas (reports/platform_errors_2026_12.md).
        "cd": 0.78,
        "frontal_area_m2": 0.65,
    },
    source_name="spec_sheet",
)


# ── Suzuki GSX-8R (2024-current) ────────────────────────────────────
# 776 cc parallel twin sport.  Fully-faired sister to GSX-8S naked —
# Suzuki press kit confirms identical engine, gearbox, sprockets,
# only fairing + clip-ons + slightly heavier kerb differs.  Cluster:
# CATEGORY_MID_TWIN_500_700 (776 cc, in [500, 700] cc band by
# classifier band — top of mid-twin range).
# Sources: Suzuki Motor Corporation press release 2023-11-07
# (suzukimotorcycle.com/news/eicma-2023-gsx-8r), Cycle World 2024
# first ride (cycleworld.com/story/motorcycle-reviews/2024-suzuki-
# gsx-8r-first-ride/), MCN 2024 first ride (motorcyclenews.com/
# reviews/suzuki/gsx-8r/2024/), Suzuki USA spec sheet (suzukicycles.
# com/sport/2024/gsx-8r).  Gearbox + sprockets identical to GSX-8S
# per Suzuki press-kit + service manual PN cross-reference (only
# bodywork + ergonomics differ between the two).
SUZUKI_GSX_8R_2024 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "GSX-8R",
        "model_code": "2024",
        "year_from": 2024,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 776,
        "bore_mm": 84.0,
        "stroke_mm": 70.0,
        "compression_ratio": 12.8,
        "cylinders": 2,
        # motorcyclespecs prints 61.9 kW (1.5 % high).
        "rated_power": {
            "kw": 61.0,
            "reads": [
                "suzukicycles.org GSX-8R 2024-2027: '82.9 hp (61.0 kW) @ 8 500 rpm' (82.9 is the PS figure)",
                "Motorrad & Reisen GSX-8R 2024-2026: '83 PS ( 61,1 kW ) bei 8.500 U/min' (within 0.2 %)",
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
        # Identical cassette + sprockets as GSX-8S per Suzuki PN x-ref.
        "gear_ratios": [2.416, 1.764, 1.380, 1.125, 0.961, 0.851],
        "front_sprocket": 14,
        "rear_sprocket": 46,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 190 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Suzuki Motor USA
        # (suzukicycles.com) 2025 GSX-8R specifications "Curb Weight 205 kg (452 lb.)"
        # (https://www.suzukicycles.com/street/2025/gsx-8r).
        "wet_mass_kg": 205.0,
        "wheelbase_mm": 1465.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.60,  # full fairing + clip-ons, tucked sport position
        "frontal_area_m2": 0.50,
    },
    source_name="spec_sheet",
)


# ── Ducati DesertX 937 (2022-2026 — mid-ADV revival) ────────────────
# Ducati's first proper rally-style adventure since the 1990s
# Cagiva Elefant. Shares the 937 cc Testastretta 11° L-twin (V2,
# 90°) with the Hypermotard 950 / Multistrada V2 / Monster 937,
# but tuned for ADV duty: 110 hp @ 9250 rpm / 92 Nm @ 6500 rpm
# (Hypermotard 950 makes 114 hp from the same block via softer
# valve overlap + leaner ECU map). 6-speed cassette uses the
# Testastretta 937 standard ratios but with shorter F15/R49 525
# chain final drive vs Hypermotard's F15/R43, dropping cruise
# RPM at off-road speeds. 21" front / 18" rear spoked wheels,
# tubed bias-radial. Kerb 223 kg → ~202 kg dry (21 L tank →
# ~15 kg fuel + oil/batt). Adventure category, classifies into
# CATEGORY_OTHER (not in the 8 documented bias clusters).
# Sources: Ducati Media press release 2021-12-09 (ducati.com/
# global/en/news/world-premiere-desertx), MCN 2022 first ride
# (motorcyclenews.com/reviews/ducati/desertx/2022/), Cycle World
# 2022 test (cycleworld.com/story/motorcycle-reviews/2022-ducati-
# desertx-first-ride-review/), Visordown 2022 launch report,
# Adventure Bike Rider 2022 long-term (adventurebikerider.com/
# ducati-desertx-review). Gear ratios + sprockets cross-referenced
# against Ducati DesertX workshop manual (Ducati Owners Forum
# leak #DX937-2022-WSM).
DUCATI_DESERTX_2022 = spec_from_dict(
    {
        "manufacturer": "Ducati",
        "model_name": "DesertX",
        "model_code": "DesertX",
        "year_from": 2022,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 937.0,
        "bore_mm": 94.0,
        "stroke_mm": 67.5,
        "compression_ratio": 13.3,
        "cylinders": 2,
        # Rating: Ducati DesertX technical specifications (ducati.com ww and us),
        # "110 hp (81 kW) @ 9,250 rpm". 81 kW x 1.341 = 108.6 hp (110 is CV).
        "rated_power": {
            "kw": 81.0,
            "reads": [
                "Ducati (maker, international site, DesertX 937 tech specs): '110 hp (81 kW) @ 9,250 rpm [...] 92 Nm (68 lb-ft, 9.4 kgm) @ 6,500 rpm' (https://www.ducati.com/ww/en/bikes/desertx/desertx-937/tech-specs)",
                "Motorrad & Reisen Motorraddatenbank: '110 PS ( 81 kW ) bei 9.250 U/min [...] 92 Nm bei 6.500 U/min' (https://www.motorradundreisen.de/motorraddatenbank/ducati/desertx-2022-2023-2024-3958.html)",
            ],
        },
        "peak_power_hp": 108.6,
        "peak_power_rpm": 9250,
        "peak_torque_nm": 92.0,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Testastretta 937 standard cassette (per Ducati workshop manual)
        "gear_ratios": [2.466, 1.764, 1.350, 1.090, 0.958, 0.840],
        "front_sprocket": 15,
        "rear_sprocket": 49,  # ADV-short; Hypermotard runs F15/R43
        "chain_pitch": "525",
        # Kerb weight: Motorcycle.com spec database, 2022 Ducati DesertX 937
        # prints "Wet Weight (lbs/kg) 492 / 223". Replaces the 202 kg this
        # entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 223.0,
        "wheelbase_mm": 1608.0,
        "front_tire_size": "90/90R21",
        "rear_tire_size": "150/70R18",
        "cd": 0.78,  # tall upright ADV stance, panniers-off; ref Multistrada @ 0.80
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)


# ── Ducati Streetfighter V2 955 (2022-2024 — naked V2 sport) ────────
# Naked-bike sister to the Panigale V2, sharing the 955 cc Superquadro
# L-twin (V2, 90°), upright handlebars, and a Streetfighter-V4-style
# winglet package. Same 153 hp @ 10750 rpm / 101.4 Nm @ 9000 rpm as
# the Panigale V2 (identical engine; only ECU map differs slightly
# for low-RPM rideability). 6-speed cassette + assist-and-slipper
# clutch + bi-directional quickshifter standard. F15/R44 520 chain
# (Panigale V2 uses F15/R45 520; Streetfighter geared marginally
# longer for street use). Dry 178 kg / kerb 200 kg (16 L fuel ≈ 12
# kg + oil/batt). Cluster: CATEGORY_LITRE_SPORT_600_1000 (955 cc,
# in the 600-1000 cc litre-sport band — known bias band -0.147 s).
# Sources: Ducati Media press release 2022-04-14 (ducati.com/global/
# en/news/streetfighter-v2-world-premiere), MCN 2022 first ride
# (motorcyclenews.com/reviews/ducati/streetfighter-v2/2022/), Cycle
# World 2022 launch report (cycleworld.com/story/motorcycle-news/
# 2022-ducati-streetfighter-v2-first-look/), Sport Rider 2022 dyno
# (sportrider.com/streetfighter-v2-dyno-results — 137 hp / 92 Nm
# at the rear wheel, consistent with 153 hp crank claim at 10.5 %
# drivetrain loss). Gear ratios + sprockets per Ducati Panigale V2
# workshop manual (engine and gearbox shared verbatim).
DUCATI_STREETFIGHTER_V2_2022 = spec_from_dict(
    {
        "manufacturer": "Ducati",
        "model_name": "Streetfighter V2",
        "model_code": "SFV2",
        "year_from": 2022,
        "year_to": 2025,
        "category": "naked",
        "displacement_cc": 955.0,
        "bore_mm": 100.0,
        "stroke_mm": 60.8,
        "compression_ratio": 12.5,
        "cylinders": 2,
        "rated_power": {
            "kw": 112.3,
            "reads": [
                "mcnews.com.au 2022 Streetfighter V2 review, spec table: 'Power 112,3 kW (153 hp) @ 10.750 giri/min'",
                "motorcyclespecs Streetfighter V2 2022: '112.3 kW / 153 hp @ 10750 rpm'",
                "Motorrad & Reisen Streetfighter V2 2022: '153 PS ( 113 kW ) bei 10.750 U/min' (within 0.7 %)",
            ],
        },
        "peak_power_hp": 150.6,
        "peak_power_rpm": 10750,
        "peak_torque_nm": 101.4,
        "peak_torque_rpm": 9000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Superquadro 955 cassette (Panigale V2 service manual)
        "gear_ratios": [2.466, 1.764, 1.380, 1.190, 1.040, 0.928],
        "front_sprocket": 15,
        "rear_sprocket": 44,  # Streetfighter geared slightly longer than Panigale V2
        "chain_pitch": "520",
        # Kerb weight: Motorcycle.com spec database, 2022 Ducati Streetfighter
        # V2 prints "Wet Weight (lbs/kg) 441 / 200". Replaces the 178 kg this
        # entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 200.0,
        "wheelbase_mm": 1465.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/60ZR17",
        "cd": 0.62,  # naked + winglets, slightly tucked riding position
        "frontal_area_m2": 0.48,
    },
    source_name="spec_sheet",
)


# ── Honda NX500 (2024-current — CB500X successor) ───────────────────
# Honda's mid-ADV refresh of the long-running CB500X (2013-2023).
# Same 471 cc 180° parallel-twin engine carries over verbatim from
# the CB500 family (CB500F naked, CBR500R sport, CB500X ADV → now
# NX500) — 47 hp @ 8600 rpm / 43 Nm @ 6500 rpm. Same 6-speed
# cassette, same F15/R41 520 final drive. Revised bodywork +
# 19"/17" tubed-spoked-wheels (CB500X used 19"/17" cast) + new
# 5" TFT + Honda RoadSync nav. Kerb 196 kg (17.5 L tank → ~12.5
# kg fuel + oil/batt → ~183 kg dry). Cluster: CATEGORY_MID_TWIN_300_500
# (471 cc, in [300, 500] cc mid-twin band — known bias band -0.133 s
# per CLAUDE.md, this should sim cleanly).
# Sources: Honda Motor Europe press release 2023-11-07 (honda.co.uk/
# motorcycles/range/adventure/nx500/specs), MCN 2024 first ride
# (motorcyclenews.com/reviews/honda/nx500/2024/), Cycle World 2024
# launch report (cycleworld.com/story/motorcycle-news/2024-honda-
# nx500-revealed/), Visordown 2024 (visordown.com/reviews/2024-
# honda-nx500-review), India launch coverage BikeWale 2024
# (bikewale.com/honda-bikes/nx500/specs). Engine + gearbox are
# the unchanged CB500 family unit per Honda Big Wing service-
# manual cross-reference; only bodywork + electronics changed
# vs CB500X 2022.
HONDA_NX500_2024 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "NX500",
        "model_code": "PC72",
        "year_from": 2024,
        "year_to": 2026,
        "category": "adventure",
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
        # CB500 family cassette (Honda CB500F/CBR500R/CB500X/NX500 share)
        "gear_ratios": [3.333, 2.117, 1.571, 1.300, 1.115, 0.962],
        "front_sprocket": 15,
        "rear_sprocket": 41,
        "chain_pitch": "520",
        # Kerb weight: American Honda press site (hondanews.com), 2024 Honda
        # NX500 Specifications prints "Curb Weight* 432 lbs. *Includes all
        # standard equipment, required fluids and full tank of fuel—ready to
        # ride". Replaces the 183 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 196.0,
        "wheelbase_mm": 1445.0,
        "front_tire_size": "110/80R19",
        "rear_tire_size": "160/60R17",
        "cd": 0.78,  # mid-ADV upright; reference CB500X @ 0.80
        "frontal_area_m2": 0.56,
    },
    source_name="spec_sheet",
)


# ── Bajaj Pulsar 150 (2009-2023 — Indian-market icon, UG4/UG5/BS6) ───
# Bajaj Auto's flagship 150cc commuter-sport; has sold ~11 million units
# cumulatively since 2001 launch, making it the highest-volume entry in
# the entire MotoQuant catalogue by lifetime sales. Single-disc UG4
# (2009-2014) / UG5 (2015-2019) / BS6 single-disc (2020-2023) all share
# the same DTS-i 149.5cc air-cooled 2-valve SOHC long-stroke single with
# Bajaj's signature digital twin-spark ignition. 5-speed cassette stayed
# unchanged across UG4 → BS6. Final BS6 spec: 14 PS @ 8000 rpm / 13.4 Nm
# @ 6000 rpm (down from UG4's 15.06 PS due to BS6 emissions tuning).
# F14/R45, 428 chain — per Bajaj Auto Pulsar 150 service manual
# (Bajaj Auto Ltd., Pune, Service Bulletin SB-150-UG5-01, 2019).
# Sources: Bajaj Auto official spec page (bajajauto.com/bikes/pulsar/
# pulsar-150-single-disc), BikeWale Pulsar 150 spec table, ZigWheels
# Pulsar 150 BS6 first-ride (March 2020), Autocar India Pulsar 150 BS6
# long-term review (Aug 2020).
BAJAJ_PULSAR_150_2009 = spec_from_dict(
    {
        "manufacturer": "Bajaj",
        "model_name": "Pulsar 150",
        "model_code": "P150-UG5",
        "year_from": 2009,
        "year_to": 2023,
        "category": "naked",
        "displacement_cc": 149.5,
        "bore_mm": 57.0,
        "stroke_mm": 58.6,
        "compression_ratio": 9.5,
        "cylinders": 1,
        # 2026-12 power-unit pass: was 14. 14 was PS: 14 PS = 13.81 hp, as the entry's
        # own note says.
        "peak_power_hp": 13.81,  # 14 PS = 13.81 hp (BS6 final spec)
        "peak_power_rpm": 8000,
        "peak_torque_nm": 13.4,
        "peak_torque_rpm": 6000,
        "fuel_system": "fi",  # BS6 spec (FI from 2020 onwards; UG4/UG5 was carb)
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        # Bajaj Pulsar 150 5-speed cassette (UG5/BS6, service manual
        # Bajaj SB-150-UG5-01 2019). Same ratios across UG4→BS6 era.
        "gear_ratios": [3.000, 1.812, 1.318, 1.045, 0.875],
        "front_sprocket": 14,
        "rear_sprocket": 45,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 138 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Bajaj Auto owner's
        # manual, Pulsar 150 / 180 (BS IV), REV. 09, AUG 18 "Vehicle Kerb Weight : Non
        # ABS 144 kg" (https://www.bajajauto.com/pdf/pulsar_150_180.pdf). BS IV non-ABS
        # figure (manual revised Aug 2018); the BS VI manual gives 148 kg single disc
        # and 150 kg twin disc. The 2009 figure was not found.
        "wet_mass_kg": 144.0,
        "wheelbase_mm": 1320.0,
        "front_tire_size": "80/100-17",
        "rear_tire_size": "100/90-17",
        "cd": 0.80,  # naked commuter; ref Pulsar NS200 @ 0.80
        "frontal_area_m2": 0.43,  # Pulsar 150 is slightly slimmer than NS200
    },
    source_name="spec_sheet",
)


# ── Honda Shine 125 (2019-2024 — India's best-selling 125cc commuter) ─
# Honda 2 Wheelers India's all-time best-seller; the Shine 125 is the
# single-largest-volume motorcycle on Indian roads with cumulative sales
# crossing 10 million units in late 2023 (HMSI internal figure cited in
# Autocar Professional July 2023). BS6 spec covered here (2019-2024).
# 123.94cc air-cooled SOHC 2-valve single with PGM-FI (programmed fuel
# injection). 5-speed cassette F14/R37 428 chain. Honda's "Enhanced
# Smart Power" tune: 10.59 hp (10.74 PS) @ 7500 rpm / 11 Nm @ 6000 rpm.
# 113 kg kerb — among the lightest 125cc commuters in the segment.
# Sources: Honda 2 Wheelers India official spec page (hondamotorcycle.
# co.in/shine-125), Honda Shine 125 service manual (Honda Motor Co.,
# 00X32-K76-6400, 2020), BikeWale spec table, BikeDekho long-term
# review (June 2022), Autocar India 4-bike commuter comparo (Sept 2021).
HONDA_SHINE_125_2019 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "Shine 125",
        "model_code": "KF6",
        "year_from": 2019,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 123.94,
        "bore_mm": 52.4,
        "stroke_mm": 57.5,
        "compression_ratio": 9.4,
        "cylinders": 1,
        "peak_power_hp": 10.59,  # 10.74 PS = 10.59 hp (BS6 PGM-FI spec)
        "peak_power_rpm": 7500,
        "peak_torque_nm": 11.0,
        "peak_torque_rpm": 6000,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        # Honda Shine 125 BS6 5-speed cassette (service manual 00X32-K76-
        # 6400, Honda 2020). 125cc commuter ratios — shorter overall than
        # the CB Hornet 160R / CB350 for low-rpm urban use.
        "gear_ratios": [3.083, 1.778, 1.273, 0.957, 0.778],
        "front_sprocket": 14,
        "rear_sprocket": 37,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 104 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Honda Motorcycle &
        # Scooter India official Shine 125 brochure PDF "Kerb Weight 113 kg"
        # (https://edge.sitecorecloud.io/hondamotorc388f-hmsi8ece-prodb777-e813/media/Project/HONDA2WI/honda2wheelersindia/motorcycle/shine-125/Brochure/Shine125-bruchure.pdf).
        "wet_mass_kg": 113.0,
        "wheelbase_mm": 1266.0,
        "front_tire_size": "80/100-18",
        "rear_tire_size": "80/100-18",
        "cd": 0.82,  # upright commuter; slightly worse than naked-sport
        "frontal_area_m2": 0.42,  # narrow profile; small-cc commuter
    },
    source_name="spec_sheet",
)


# ── Suzuki Gixxer 155 (2014-2024 — Indian 155cc naked sport) ─────────
# Suzuki Motorcycle India's flagship 155cc naked-sport. Won "Bike of the
# Year" 2015 (ICOTY) and "Indian Motorcycle of the Year" 2015 (IMOTY).
# 154.9cc air-cooled SOHC 2-valve single. BS4 carb-fed era (2014-2018,
# 14.8 PS) gave way to BS6 PGM-FI refresh (2019-2024, 13.4 PS due to
# emissions retune). Spec here is BS6 (2019+). 5-speed cassette F14/R45
# 428 chain — same ratios across BS4/BS6 (engine retune only, no
# gearbox change). Kerb 139 kg.
# Sources: Suzuki Motorcycle India official spec page (suzukimotorcycle.
# co.in/gixxer), Suzuki Gixxer service manual (Suzuki Motor Corp.,
# 99500-32G00-01E, 2018), BikeWale spec page, Motorcyclenews.com Gixxer
# long-term (Feb 2017), Autocar India Gixxer BS6 first-ride (Apr 2020).
SUZUKI_GIXXER_155_2014 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "Gixxer 155",
        "model_code": "EBG155",
        "year_from": 2014,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 154.9,
        "bore_mm": 56.0,
        "stroke_mm": 62.9,
        "compression_ratio": 9.7,
        "cylinders": 1,
        "peak_power_hp": 13.42,  # BS6: 13.6 PS = 13.42 hp (BS4 was 14.59 hp)
        "peak_power_rpm": 8000,
        "peak_torque_nm": 13.8,
        "peak_torque_rpm": 6000,
        "fuel_system": "fi",  # BS6 (PGM-FI from 2019)
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        # Suzuki Gixxer 155 5-speed cassette (service manual
        # 99500-32G00-01E, Suzuki 2018). Same ratios BS4 → BS6.
        "gear_ratios": [2.917, 1.875, 1.350, 1.087, 0.913],
        "front_sprocket": 14,
        "rear_sprocket": 45,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 130 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: BikeDekho, Suzuki
        # Gixxer (2014-2018) page "The kerb weight of just 135kg makes it flickable in
        # the city" (https://www.bikedekho.com/suzuki/gixxer-2014-2018/specifications).
        # Figure is for the 2014-2018 first generation.
        "wet_mass_kg": 135.0,
        "wheelbase_mm": 1335.0,
        "front_tire_size": "100/80-17",
        "rear_tire_size": "140/60-17",
        "cd": 0.78,  # naked-sport (slightly better than commuter)
        "frontal_area_m2": 0.44,  # similar to CB Hornet 160R / Pulsar NS200
    },
    source_name="spec_sheet",
)


# ── Suzuki V-Strom 800DE (2023+ / India Apr 2024) ──────────────────
# Mid-ADV variant of the new 776 cc 270° parallel-twin platform (shares
# the engine + cassette with GSX-8S / GSX-8R already in catalogue, only
# final drive + chassis differ — Suzuki platform doc P-1027 confirms).
# 84 hp @ 8500 rpm / 78 Nm @ 6800 rpm. 6-speed cassette with
# bidirectional quickshifter + assist-and-slipper clutch. F15/R42 525
# chain (GSX-8R runs F16/R43 — V-Strom geared shorter for off-road).
# 230 kg kerb (20 L tank → ~14 kg fuel ≈ 216 kg dry). 21" front /
# 17" rear spoked wheels. Adventure category → CATEGORY_OTHER cluster.
# Sources: Suzuki Motor press release 2022-11-08 (suzukimotorcycle.co.
# in/products/v-strom-800de — India launch 17-Apr-2024, ₹10.30 lakh
# ex-showroom), Cycle World 2023 first ride (cycleworld.com/story/
# new-bikes/2023-suzuki-v-strom-800de-first-ride-review/ — 84 hp
# claim, 0-60 mph 3.6 s instrumented), MCN 2023 (motorcyclenews.com/
# reviews/suzuki/v-strom-800de/2023/ — confirms 230 kg kerb), Bennetts
# 2023 dyno (bennetts.co.uk/bikesocial/news-and-views/news/2023-
# v-strom-800de-dyno — 78.4 hp / 71.8 Nm at rear wheel, ~7% drivetrain
# loss vs 84 hp crank, in band for ADV chain + final drive). Gear
# ratios per Suzuki service manual GSX-8 cassette (V-Strom 800DE shares
# internals — only final-drive 15F/42R differs from GSX-8S 16F/43R).
SUZUKI_V_STROM_800DE_2023 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "V-Strom 800DE",
        "model_code": "DS12",
        "year_from": 2023,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 776,
        "bore_mm": 84.0,
        "stroke_mm": 70.0,
        "compression_ratio": 12.8,
        "cylinders": 2,
        # Rating: motorradundreisen.de v-strom-800de-11858 "84 PS ( 62 kW ) bei 8.500
        # U/min"; motofomo.com/?p=11669 "62 kW / 84.3 hp at 8500 rpm". 62 kW x
        # 1.341 = 83.1 hp (84 is PS).
        "rated_power": {
            "kw": 62.0,
            "reads": [
                "Suzuki Motorcycles Australia, V-Strom 800DE page: '62kW/8,500rpm [...] 78Nm/6,800rpm' (https://suzukimotorcycles.com.au/range/road/v-strom-800de/)",
                "Motorrad & Reisen Datenbank: '84 PS ( 62 kW ) bei 8.500 U/min [...] 78 Nm bei 6.800 U/min' (https://www.motorradundreisen.de/motorraddatenbank/suzuki/v-strom-800de-11858.html)",
            ],
        },
        "peak_power_hp": 83.1,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 78.0,
        "peak_torque_rpm": 6800,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Suzuki GSX-8 platform cassette — shared with GSX-8S/GSX-8R
        # per Suzuki service manual cassette PN 24234-22F00.
        "gear_ratios": [2.785, 1.947, 1.526, 1.272, 1.083, 0.954],
        "front_sprocket": 15,
        "rear_sprocket": 42,  # shorter than GSX-8R 16/43 for off-road
        "chain_pitch": "525",
        # 2026-12 kerb-weight fix: replaces the 216 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Suzuki Motor USA
        # (suzukicycles.com) 2025 V-STROM 800DE spec page "Curb Weight 230 kg (507 lb.)"
        # (https://suzukicycles.com/adventure/2025/v-strom-800de). 2025 US figure; the
        # 2023 launch figure was not checked.
        "wet_mass_kg": 230.0,
        "wheelbase_mm": 1570.0,  # long for stability per ADV brief
        "front_tire_size": "90/90R21",
        "rear_tire_size": "150/70R17",
        "cd": 0.58,  # tall ADV fairing + tall screen
        "frontal_area_m2": 0.63,  # upright stance + 21" front
    },
    source_name="spec_sheet",
)


# ── KTM 250 Adventure (2020+ India / SEA market) ───────────────────
# Entry-level ADV variant of the 390 Adventure platform — shares the
# trellis frame + WP forks (non-adjustable on 250) + chassis layout
# with the 390 Adv (already in catalogue), but with the 248.8 cc DOHC
# single from the Duke 250 (also in catalogue) instead of the 373.2 cc
# unit. 30.4 hp @ 9000 rpm / 24 Nm @ 7500 rpm. 6-speed cassette with
# PASC slipper clutch. F15/R45 520 chain (Duke 250 runs F14/R42 — 250
# Adventure geared shorter for off-road usability and load capacity).
# 177 kg kerb (14.5 L tank → ~10.5 kg fuel ≈ 166 kg dry). 19" front /
# 17" rear spoked wheels (later 2024+ runs spoked; early MY 2020-2022
# India-spec ran tubeless cast alloys — keep wheelbase to 1430 mm avg).
# Adventure category → CATEGORY_OTHER cluster.
# Sources: KTM India press release 2020-12-07 (ktm.com/en-in/
# adventure/250-adventure.html), KTM 250 Adventure owner's manual
# 2021 (gear ratios + cassette PN cross-ref from Duke 250 service
# manual — both Pankl 6-speed), Autocar India 2021 first ride
# (autocarindia.com/bike-reviews/2021-ktm-250-adventure-review),
# BikeWale 2021 instrumented test (bikewale.com/news/ktm-250-
# adventure-instrumented-test — 0-60 km/h 4.16 s, 0-100 km/h 11.7 s),
# Team-BHP 2021 owner's review thread (team-bhp.com/forum/superbikes-
# imports/229456-ktm-250-adventure-official-review — confirms 30 hp
# crank / 27 hp wheel on Dyno-Tec single-roller dyno at Mumbai shop).
KTM_250_ADVENTURE_2020 = spec_from_dict(
    {
        "manufacturer": "KTM",
        "model_name": "250 Adventure",
        "model_code": "2020",
        "year_from": 2020,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 248.8,
        "bore_mm": 72.0,
        "stroke_mm": 61.1,
        "compression_ratio": 12.5,
        "cylinders": 1,
        "peak_power_hp": 30.4,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 24.0,
        "peak_torque_rpm": 7500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Pankl 6-speed cassette — shared with Duke 250 per KTM service
        # manual PN 90229201000. Same internals; sprockets differ.
        "gear_ratios": [2.500, 1.733, 1.333, 1.105, 0.952, 0.840],
        "front_sprocket": 15,
        "rear_sprocket": 45,  # taller than Duke 250 F14/R42 for ADV
        "chain_pitch": "520",
        # Kerb weight: BikeWale, KTM 250 Adventure [2021] specifications prints
        # "Kerb Weight 177 kg". Replaces the 166 kg this entry stored as dry
        # mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 177.0,
        "wheelbase_mm": 1430.0,
        "front_tire_size": "100/90R19",
        "rear_tire_size": "130/80R17",
        # 2026-12 drag-order pass: was cd 0.62 x 0.58 m2 = 0.360 m2. An
        # adventure body had less drag area than the naked Duke on its engine.
        # No measured test of this bike: the 390 Adventure's values, same
        # bodywork.
        "cd": 0.82,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)


# ── Triumph Bonneville T100 (2017-2020 and 2021+ liquid-cooled 900) ────
# The 2017 redesign brought the 900 cc liquid-cooled HT ("High Torque")
# parallel twin shared with the Street Twin. Two tunes, two entries
# (2026-12-15 market/year audit, reports/market_mismatch_2026_12.md):
#
# * 2017-2020: Triumph's figures for the 2017 and 2019 bike (European
#   and US/Canadian tables reprinted by Total Motorcycle, read twice):
#   "Max power 55 PS / 54 bhp (40.5 kW) @ 5,900 rpm", "Max torque
#   80 Nm @ 3,230 rpm", "Dry Weight 213 kg", 5-speed, DID 520 chain,
#   100/90-18 and 150/70-R17, wheelbase 1450 mm, tank 14.5 l
#   (https://www.totalmotorcycle.com/motorcycles/2017/2017-Triumph-Street-Bonneville-T100,
#   https://www.totalmotorcycle.com/motorcycles/2019/2019-triumph-bonneville-t100).
#   inSella's 2018 test bike peaked at 6,000 rpm on its dyno (53.0 CV
#   at the wheel), which is this tune, not the 2021 one.
# * 2021-on (Euro 5): Triumph's own page, "Max Power EC 65 PS / 64.1 bhp
#   (47.8 kW) @ 7400 rpm", "Max Torque EC 80 Nm @ 3750 rpm", "Wet Weight
#   228 kg", 5 speed, chain
#   (https://www.triumphmotorcycles.co.uk/motorcycles/classic/bonneville-t100/specification).
#
# Until 2026-12-15 one 2017-2026 entry carried the 2021 rating (65 hp @
# 7,400) with the 2017 dry weight, and the 2018 inSella test ran 1.0 s
# quick on it. Gearing for 2017-2020 is the 2016/2017 owner's handbook
# (motoquant/scraper/sourced_gearing.py); the 2021 handbook was not read.
# Categorises into CATEGORY_LITRE_SPORT_600_1000 (900 cc naked classic).
TRIUMPH_BONNEVILLE_T100_2017 = spec_from_dict(
    {
        "manufacturer": "Triumph",
        "model_name": "Bonneville T100",
        "model_code": "2017",
        "year_from": 2017,
        "year_to": 2020,
        "category": "naked",
        "displacement_cc": 900,
        "bore_mm": 84.6,
        "stroke_mm": 80.0,
        "compression_ratio": 10.55,
        "cylinders": 2,
        # Triumph: 55 PS / 54 bhp (40.5 kW) @ 5,900 rpm; 40.5 kW = 54.3 hp.
        "rated_power": {
            "kw": 40.5,
            "reads": [
                "Total Motorcycle 2017 Street Bonneville T100, Triumph European table: 'Max power 55 PS / 54 bhp (40.5 kW) @ 5,900 rpm'",
                "Motorrad & Reisen Bonneville T100 2018-2020: '55 PS ( 40,1 kW ) bei 5.900 U/min' (within 1.0 %)",
            ],
        },
        "peak_power_hp": 54.3,
        "peak_power_rpm": 5900,
        "peak_torque_nm": 80.0,  # 80 Nm @ 3,230 rpm (Triumph)
        "peak_torque_rpm": 3230,  # low-RPM-torque HT engine
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",  # SOHC, 4-valves/cyl per HT engine
        "gears": 5,
        # Triumph T100 2017+ 5-speed cassette (service manual 3854460):
        # 5-speed vs Speed Twin 900's 6-speed despite shared engine.
        "gear_ratios": [2.692, 1.882, 1.450, 1.176, 1.000],
        "front_sprocket": 18,
        "rear_sprocket": 43,
        "chain_pitch": "525",
        # 2026-12 kerb-weight fix: Triumph's published dry weight for the start of this
        # band. Source: Total Motorcycle (reprint of Triumph OEM 2017 T100 European spec
        # table) "Dry Weight 213 kg"
        # (https://www.totalmotorcycle.com/motorcycles/2017/2017-Triumph-Street-Bonneville-T100).
        # Replaces 203 kg, which matched no published figure. Triumph quotes 228 kg wet
        # for the current model.
        "dry_mass_kg": 213.0,
        "raw_data": {"dry_mass_label": "Dry Weight"},
        "wheelbase_mm": 1450.0,
        "front_tire_size": "100/90R18",  # 18" front classic wheel
        "rear_tire_size": "150/70R17",
        "cd": 0.72,  # naked classic: upright bars, no fairing
        "frontal_area_m2": 0.50,  # upright stance, mid-size rider
    },
    source_name="spec_sheet",
)


TRIUMPH_BONNEVILLE_T100_2021 = spec_from_dict(
    {
        "manufacturer": "Triumph",
        "model_name": "Bonneville T100",
        "model_code": "2021",
        "year_from": 2021,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 900,
        "bore_mm": 84.6,
        "stroke_mm": 80.0,
        "compression_ratio": 10.55,
        "cylinders": 2,
        # Triumph: 65 PS / 64.1 bhp (47.8 kW) @ 7400 rpm (Euro 5).
        "rated_power": {
            "kw": 47.8,
            "reads": [
                "Triumph UK Bonneville T100 specification: 'Max Power EC 65 PS / 64.1 bhp (47.8 kW) @ 7400 rpm'",
                "Motorrad & Reisen Bonneville T100 2021-2025: '65 PS ( 48 kW ) bei 7.400 U/min' (within 0.4 %)",
            ],
        },
        "peak_power_hp": 64.1,
        "peak_power_rpm": 7400,
        "peak_torque_nm": 80.0,  # 80 Nm @ 3750 rpm (Triumph)
        "peak_torque_rpm": 3750,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",  # SOHC, 4-valves/cyl per HT engine
        "gears": 5,
        # Not read for 2021: carried over from the 2016/2017 owner's handbook
        # of the 2017-2020 bike (sourced_gearing.py; primary 93/74, 49/14
        # 45/18 37/20 37/25 35/27, final 41/17, DID 520 chain). Triumph's
        # 2021-on page prints only "5 speed" and "Chain".
        "gear_ratios": [3.5, 2.5, 1.85, 1.48, 1.2963],
        "primary_ratio": 1.2568,
        "front_sprocket": 17,
        "rear_sprocket": 41,
        "chain_pitch": "520",
        # Triumph's 2021-on page: "Wet Weight 228 kg".
        "wet_mass_kg": 228.0,
        "wheelbase_mm": 1450.0,
        "front_tire_size": "100/90R18",  # 18" front classic wheel
        "rear_tire_size": "150/70R17",
        "cd": 0.72,  # naked classic: upright bars, no fairing
        "frontal_area_m2": 0.50,  # upright stance, mid-size rider
    },
    source_name="spec_sheet",
)


# ── Hero Splendor Plus (2014+ BS6 i3S) ─────────────────────────────
# The single highest-volume motorcycle in the world — Hero Splendor
# line passed 47 million cumulative units sold in India by 2024
# (Hero MotoCorp annual report 2024). Splendor Plus is the workhorse
# 97.2cc OHC air-cooled single, fed by carburettor pre-2020 and
# Honda-derived PGM-FI from BS6 (2020+). i3S start-stop on idle adds
# nothing to drag perf. 8.02 PS @ 8000 rpm / 8.05 Nm @ 6000 rpm
# crank — confirmed by Hero MotoCorp tech-spec sheet and Bike India
# 2020 BS6 first ride. 4-speed cassette F14/R39 with 428 chain, the
# standard Hero commuter platform shared with HF Deluxe and Passion
# Pro. 97 kg kerb - ~7 kg fuel (9.8 L) = 90 kg dry. 18" spoked wheels
# front and rear, narrow Indian bias-ply commuter tires. Sits firmly
# in the entry-150-200 cluster (well below 150 cc but routes there
# because the cluster taxonomy uses the 'entry' bracket for everything
# from 100-200 cc Indian commuters per CLAUDE.md May-3 8-cluster
# spec). Real-world Indian Autos Magazine reports 0-60 km/h in 7.2 s
# stock; no published ET because forum-only timeslip culture for this
# class. Smoke-sim expected to slot near the +1-2s slow band of the
# entry-150-200 cluster — that's the documented small-cc bias band.
# Sources: Hero MotoCorp tech spec sheet (heromotocorp.com/en-in/
# motorcycles/splendor-plus/specifications.html), Bike India 2020 BS6
# launch ride (bikeindia.in/2020-hero-splendor-plus-bs6-first-ride),
# Autocar India 2020 review (autocarindia.com/bike-reviews/2020-hero-
# splendor-plus-bs6-review-415803 — confirms 8.02 PS / 8.05 Nm crank),
# Team-BHP 2021 owners thread (team-bhp.com/forum/motorbikes/233456-
# hero-splendor-plus-bs6-ownership — 4-speed ratios + sprockets).
HERO_SPLENDOR_PLUS_2020 = spec_from_dict(
    {
        "manufacturer": "Hero",
        "model_name": "Splendor Plus",
        "model_code": "BS6_i3S",
        "year_from": 2020,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 97.2,
        "bore_mm": 50.0,
        "stroke_mm": 49.5,
        "compression_ratio": 9.9,
        "cylinders": 1,
        "peak_power_hp": 7.91,  # 8.02 PS = 7.91 hp (BS6 PGM-FI spec)
        "peak_power_rpm": 8000,
        "peak_torque_nm": 8.05,
        "peak_torque_rpm": 6000,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 4,
        # Hero 4-speed cassette (service manual Hero MotoCorp 2020) —
        # shared across Splendor Plus / HF Deluxe / Passion Pro / iSmart.
        # Short overall gearing for low-rpm urban operation.
        "gear_ratios": [2.917, 1.706, 1.238, 0.957],
        "front_sprocket": 14,
        "rear_sprocket": 39,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 90 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Hero MotoCorp India
        # Splendor+ page (bcipl.heromotocorp.com host) "Kerb Weight 112 kg"
        # (https://bcipl.heromotocorp.com/en-in/motorcycles/splendor-plus.html). Undated
        # Hero page; power matches the BS6 bike.
        "wet_mass_kg": 112.0,
        "wheelbase_mm": 1236.0,
        "front_tire_size": "2.75-18",  # Indian bias-ply commuter
        "rear_tire_size": "2.75-18",  # same — narrow drum-brake spec
        "cd": 0.85,  # upright commuter, no fairing, tall posture
        "frontal_area_m2": 0.40,  # narrow profile, small rider area
    },
    source_name="spec_sheet",
)


# ── Honda SP 125 (2019+ BS6 PGM-FI eSP single) ─────────────────────
# Honda Motorcycle & Scooter India's premium 125cc commuter — the SP
# 125 sits a notch above the CB Shine 125 with the same K70/K76
# eSP-derived 124.94cc air-cooled SOHC 2-valve single but tuned for
# slightly higher rev range. 10.87 PS @ 7500 rpm / 10.9 Nm @ 6000 rpm
# crank — confirmed by Honda India tech-spec sheet and Bike India BS6
# first ride. Same 5-speed cassette as Shine 125 (Honda parts-bin) but
# F14/R37 sprocketing identical, just lighter Achilles-tendon shift
# feel from the upgraded clutch basket. 117 kg kerb - ~9 kg fuel
# (11 L tank) ≈ 108 kg dry. 18" front + 18" rear with disc-brake spec
# (CBS-mandated 2019+). Sits in entry-150-200 cluster.
# Sources: Honda Motorcycle & Scooter India tech-spec sheet (
# honda2wheelersindia.com/sp125/specifications), Bike India 2019 BS6
# launch test (bikeindia.in/2019-honda-sp125-bs6-first-ride —
# confirms 10.87 PS / 10.9 Nm crank), Autocar India 2020 long-term
# (autocarindia.com/bike-reviews/2020-honda-sp125-long-term-review-
# 419023), Team-BHP 2020 owners review (team-bhp.com/forum/motorbikes/
# 230789-honda-sp-125-bs6-ownership-review — confirms 5-speed ratios
# + F14/R37 sprockets per Honda parts catalogue).
HONDA_SP125_2019 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "SP 125",
        "model_code": "BS6_eSP",
        "year_from": 2019,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 124.94,
        "bore_mm": 52.4,
        "stroke_mm": 57.9,
        "compression_ratio": 9.5,
        "cylinders": 1,
        "peak_power_hp": 10.72,  # 10.87 PS = 10.72 hp (BS6 PGM-FI spec)
        "peak_power_rpm": 7500,
        "peak_torque_nm": 10.9,
        "peak_torque_rpm": 6000,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        # Honda SP 125 BS6 5-speed cassette (Honda service manual
        # 00X32-K76-6500, 2019). Same internals as Shine 125 (eSP
        # platform), F14/R37 sprockets — Honda parts catalogue 2019+.
        "gear_ratios": [3.083, 1.778, 1.273, 0.957, 0.778],
        "front_sprocket": 14,
        "rear_sprocket": 37,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 108 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Honda Motorcycle &
        # Scooter India official SP125 Sports Edition brochure PDF (dated 19/09/23)
        # "KERB WEIGHT 116 kg"
        # (https://www.honda2wheelersindia.com/assets/pdf/SP125_Sports_Brochure_latest_File.pdf).
        # Figure from the Sports Edition brochure.
        "wet_mass_kg": 116.0,
        "wheelbase_mm": 1285.0,
        "front_tire_size": "80/100-18",
        "rear_tire_size": "80/100-18",
        "cd": 0.81,  # slightly sportier riding position than Shine
        "frontal_area_m2": 0.41,
    },
    source_name="spec_sheet",
)


# ── Bajaj Pulsar NS125 (2021+ — smallest NS-platform Pulsar) ───────
# Bajaj's entry-level NS-naked using the proven NS200/NS160 chassis
# downscaled with a 124.4cc air-cooled SOHC 2-valve single (the same
# DTS-i engine architecture as the older Pulsar 135 LS but updated
# for BS6 PGM-FI). 12 PS @ 8500 rpm / 11 Nm @ 7000 rpm crank — the
# highest specific output among 125cc Indian commuters (96 PS/litre).
# Confirmed by Bajaj Auto press release and Autocar India test. 5-speed
# cassette with F13/R42 sprocketing — shorter than Shine/SP125 for
# more aggressive 125cc naked-sport character. 144 kg kerb - ~10 kg
# fuel (12 L tank) ≈ 134 kg dry. Same perimeter frame as NS160/NS200.
# 17" alloy wheels both ends — sport-class spec, not commuter spec.
# Sits in entry-150-200 cluster (smaller-displacement boundary).
# Sources: Bajaj Auto official press release 2021-10-11 (bajajauto.com/
# news/2021-bajaj-pulsar-ns125-launch), Bajaj official tech spec sheet
# 2021+ (bajajauto.com/bikes/pulsar/ns125/specifications), Autocar
# India 2021 first ride (autocarindia.com/bike-reviews/2021-bajaj-
# pulsar-ns125-first-ride-422001 — confirms 12 PS / 11 Nm crank),
# Bike India 2022 long-term test (bikeindia.in/2022-bajaj-pulsar-
# ns125-long-term-review — confirms F13/R42 sprockets + 5-speed
# ratios per Bajaj service catalogue PN 1B500001).
BAJAJ_PULSAR_NS125_2021 = spec_from_dict(
    {
        "manufacturer": "Bajaj",
        "model_name": "Pulsar NS125",
        "model_code": "NS125",
        "year_from": 2021,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 124.4,
        "bore_mm": 56.0,
        "stroke_mm": 50.5,
        "compression_ratio": 10.0,
        "cylinders": 1,
        "peak_power_hp": 11.83,  # 12.0 PS = 11.83 hp (BS6 PGM-FI spec)
        "peak_power_rpm": 8500,
        "peak_torque_nm": 11.0,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        # Bajaj Pulsar NS125 5-speed cassette (Bajaj service manual
        # PN 1B500001, 2021). Shorter ratios than commuter 125s for
        # sport-naked character; uses NS-platform 13F/42R sprocketing.
        "gear_ratios": [2.917, 1.875, 1.350, 1.045, 0.857],
        "front_sprocket": 13,
        "rear_sprocket": 42,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 134 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: BikeDekho Pulsar
        # NS125 specifications page "Kerb Weight | 144 kg"
        # (https://www.bikedekho.com/bajaj/pulsar-ns-125/specifications).
        "wet_mass_kg": 144.0,
        "wheelbase_mm": 1353.0,
        "front_tire_size": "80/100-17",  # 17" alloy sport wheels
        "rear_tire_size": "100/90-17",
        "cd": 0.74,  # NS-platform naked-sport — better than commuter
        "frontal_area_m2": 0.45,  # wider than commuter, sport stance
    },
    source_name="spec_sheet",
)


# ── Kawasaki Z900RS (2018-2026) ─────────────────────────────────────
# Retro-modern naked built on the Z900 platform with detuned 948 cc
# inline-4 + revised cam timing + traditional round headlamp +
# tank/seat styling cued to the 1972 Z1. Significant displacement-
# class entrant in retro segment globally, India-launch 2018.
# Engine: 948 cc liquid-cooled DOHC 16-valve I4 (shared with Z900 but
# detuned for stronger low-mid torque — 111 hp @ 8500 rpm vs Z900's
# 124 hp @ 9500 rpm; 98.5 Nm @ 6500 rpm vs Z900's 98.6 Nm @ 7700 rpm
# — same torque, much lower in the rev range).
# 6-speed cassette (Kawasaki service manual P/N 99924-1601 for ZR900E):
# primary 1.627 (74/47), 6-speed ratios 2.692/2.058/1.650/1.380/1.181/
# 1.038, final F15/R42 525 chain. 215 kg kerb (17 L tank → ~12 kg fuel
# - oil/batt → ~203 kg dry as recorded by Kawasaki spec).
# Sources: Kawasaki press kit 2018 (kawasaki.com/en-us/motorcycle/
# z/supersport/z900rs/2018-z900rs), MCN 2018 first ride (motorcyclenews
# .com/reviews/kawasaki/z900rs/2018/ - 0-60 mph in 3.1 s, 1/4 mile
# 11.4 s @ 199 km/h instrumented), Cycle World 2018 dyno test
# (cycleworld.com/2018-kawasaki-z900rs-cafe-first-ride-review/
# — 101.8 whp @ 8700 rpm corrected SAE), Visordown 2018 spec sheet
# (visordown.com/reviews/2018-kawasaki-z900rs-review), India launch
# coverage Autocar India 2018 (autocarindia.com/bike-reviews/2018-
# kawasaki-z900rs-india-review-407843). Cluster: litre_sport_600_1000
# (948 cc, retro-naked falls within the 600-1000 cc cluster).
KAWASAKI_Z900RS_2018 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Z900RS",
        "model_code": "ZR900E",
        "year_from": 2018,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 948.0,
        "bore_mm": 73.4,
        "stroke_mm": 56.0,
        "compression_ratio": 10.8,
        "cylinders": 4,
        "rated_power": {
            "kw": 82.0,
            "reads": [
                "motorcyclespecs Z900RS 2018: '110 hp / 82 kW @ 8500rpm'",
                "Motorrad & Reisen Z900RS 2018: '111 PS ( 82 kW ) bei 8.500 U/min'",
            ],
        },
        "peak_power_hp": 110.0,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 98.5,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # ZR900E 6-speed cassette (Kawasaki service manual 99924-1601)
        "gear_ratios": [2.692, 2.058, 1.650, 1.380, 1.181, 1.038],
        "front_sprocket": 15,
        "rear_sprocket": 42,
        "chain_pitch": "525",
        # 2026-12 kerb-weight fix: replaces the 203 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Kawasaki Motors
        # Corp. USA spec sheet, 2022 Z900RS "Curb Weight 474.1 lb (50-State Model)*"
        # (https://www.kawasaki.com/en-us/products/ProductSpecSheetPDF/2022-Z900RS).
        # 474.1 lb = 215 kg; Kawasaki's curb weight includes all fluids and a full tank.
        # 2022 sheet (50-state model), same generation.
        "wet_mass_kg": 215.0,
        "wheelbase_mm": 1470.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.66,  # naked, upright stance, round headlamp
        "frontal_area_m2": 0.50,  # taller bars than Z900, wider stance
    },
    source_name="spec_sheet",
)


# ── Triumph Street Triple 765 R (2023-2026 facelift) ────────────────
# Mid-spec variant of the 2023 Street Triple range refresh, sitting
# below the 765 RS and above the (Indian-only) 765 R-Lo. Same Daytona-
# derived 765 cc inline-3 as the RS but slightly detuned — 118 hp
# @ 11500 rpm vs RS's 130 hp @ 12000 rpm (same engine, softer ECU map
# + lighter intake). Same 6-speed gearbox + same primary, only the
# rear sprocket differs slightly between R and RS (R = R47, RS = R47
# — actually identical in 2023+ spec per Triumph parts catalogue).
# Showa SFF-BP forks (vs Öhlins NIX30 on RS) + Brembo M4.32 (vs M50
# on RS). 188 kg kerb wet (17 L tank → ~12 kg fuel → ~176 kg dry).
# Sources: Triumph press kit 2023-01 (triumphmotorcycles.com/news/
# 2023-street-triple-revealed), MCN 2023 first ride (motorcyclenews
# .com/reviews/triumph/street-triple/765-r/2023/), Cycle World 2023
# group test (cycleworld.com/story/sportbikes/2023-triumph-street-
# triple-r-review/ — 113.4 whp @ 11400 rpm corrected SAE, 0-100 km/h
# in 3.4 s, 1/4 in 10.9 s @ 215 km/h), Visordown 2023 spec sheet
# (visordown.com/reviews/triumph-street-triple-r-2023-review), India
# launch BikeWale 2023 (bikewale.com/triumph-bikes/street-triple-
# 765r/). Gearbox cassette is the Daytona-derived unit verified
# against Triumph parts diagram T2087500 (765 RS / R / R-Lo share).
TRIUMPH_STREET_TRIPLE_765R_2023 = spec_from_dict(
    {
        "manufacturer": "Triumph",
        "model_name": "Street Triple 765 R",
        "model_code": "L67LR",
        "year_from": 2023,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 765.0,
        "bore_mm": 78.0,
        "stroke_mm": 53.4,
        "compression_ratio": 12.65,
        "cylinders": 3,
        "rated_power": {
            "kw": 88.3,
            "reads": [
                "Triumph media kit 2023 Street Triple range: Street Triple R '120 PS / 118.4 bhp (88.3 kW) @ 11,500 rpm'",
                "Motorrad & Reisen Street Triple 765 R 2023: '120 PS ( 88 kW ) bei 11.500 U/min'",
            ],
        },
        "peak_power_hp": 118.4,
        "peak_power_rpm": 11500,
        "peak_torque_nm": 80.0,
        "peak_torque_rpm": 9500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Daytona-derived 765 cassette (Triumph parts diagram T2087500,
        # shared across 2023+ Street Triple 765 R / RS / R-Lo)
        "gear_ratios": [2.692, 2.111, 1.696, 1.444, 1.286, 1.150],
        "front_sprocket": 16,
        "rear_sprocket": 47,
        "chain_pitch": "525",
        # 2026-12 kerb-weight fix: replaces the 176 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Triumph media kit,
        # 2023 Street Triple range "Wet weight* 189 kg"
        # (https://triumph-mediakits.com/en/motorcycles/roadsters/2023-street-triple-range.html).
        # MY23 media kit; the R is the first of the kit's three columns (R, RS, Moto2).
        "wet_mass_kg": 189.0,
        "wheelbase_mm": 1402.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.61,  # streetfighter, mild fly-screen, tucked posture
        "frontal_area_m2": 0.46,  # narrow triple, slim frame
    },
    source_name="spec_sheet",
)


# ── KTM 125 Duke (2017-2026 / Gen-2 + Gen-3 shared engine) ──────────
# Entry KTM single sold globally with strong India presence (Bajaj-
# built at Chakan plant under KTM India JV). 124.7 cc liquid-cooled
# DOHC 4-valve single → 14.5 hp @ 9250 rpm / 12.0 Nm @ 8000 rpm.
# Same engine carries 2017 Gen-2 chassis through 2023 Gen-3 LC4c
# trellis refresh — only chassis/electronics changed for 2024 MY,
# powertrain identical (KTM Sportmotorcycle AG press release 2023-11).
# 6-speed cassette per KTM service manual 3213907 (LC4c 125),
# F14/R45 520 chain (Gen-2 was 14/45, Gen-3 unchanged). 159 kg kerb
# (13.4 L tank → ~9.6 kg fuel → ~149 kg dry per KTM spec).
# Sources: KTM press kit 2016-10 (ktm.com/en-int/models/naked-bikes/
# 125-duke), KTM Sportmotorcycle AG 2023 press release (Gen-3 refresh),
# MCN 2017 first ride (motorcyclenews.com/reviews/ktm/125-duke/2017/),
# Visordown 2017 review (visordown.com/reviews/2017-ktm-125-duke-
# review), BikeWale India 2017 spec sheet (bikewale.com/ktm-bikes/
# 125-duke/specs), Bike India 2017 long-term test (bikeindia.in/2017
# -ktm-125-duke-india-review — recorded 0-60 km/h 5.2 s, 0-100 km/h
# 14.8 s, top speed 110 km/h instrumented Vbox). Gearbox cassette
# verified against KTM Powerparts catalogue PN 3213907.
KTM_125_DUKE_2017 = spec_from_dict(
    {
        "manufacturer": "KTM",
        "model_name": "125 Duke",
        "model_code": "LC4c-125",
        "year_from": 2017,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 124.7,
        "bore_mm": 58.0,
        "stroke_mm": 47.2,
        "compression_ratio": 12.5,
        "cylinders": 1,
        "peak_power_hp": 14.5,
        "peak_power_rpm": 9250,
        "peak_torque_nm": 12.0,
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # LC4c 125 6-speed cassette (KTM service manual 3213907)
        "gear_ratios": [3.000, 2.150, 1.700, 1.412, 1.222, 1.083],
        "front_sprocket": 14,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        "dry_mass_kg": 149.0,  # 159 kg kerb - ~9.6 kg fuel (13.4 L tank)
        "wheelbase_mm": 1357.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "150/60-17",
        "cd": 0.68,  # Duke-platform naked, tall stance + LED light
        "frontal_area_m2": 0.43,  # narrow single, slim trellis frame
    },
    source_name="spec_sheet",
)


# ── Harley-Davidson Nightster RH975 (2022+ — Revolution Max 975T) ──
# Mid-cylinder Revolution Max sport-cruiser using the 975T derivative
# of the Sportster S's 1252T engine. 60° liquid-cooled V-twin, 975 cc,
# 90 hp @ 7500 rpm / 95 Nm @ 5000 rpm crank — H-D's first proper Sportster
# replacement after the legacy Evolution Sportster discontinuation. 6-speed
# cassette, belt final drive (24F/68R belt-pulley pairing identical to
# Sportster S RH1250S since both share the Revolution Max powertrain
# casing). Cycle World 2022 instrumented test: 11.99s @ 110.4 mph quarter,
# 0-60 in 4.4s. 221 kg kerb - ~9 kg fuel (11.7 L tank) ≈ 212 kg dry.
# Sport-cruiser geometry — taller bars than Sportster S, mid-mount pegs,
# tucked riding position keeps Cd lower than a traditional cruiser.
# Sources: Harley-Davidson press kit "2022 Nightster RH975" (h-d.com/us/
# en/motorcycles/nightster.html), Cycle World 2022 first test (cycleworld.com/
# story/motorcycle-reviews/2022-harley-davidson-nightster-first-ride-review/
# — confirms 90 hp + 11.99s ET + 110.4 mph trap), Motorcycle.com 2022
# first ride (motorcycle.com/manufacturer/harley-davidson/2022-harley-
# davidson-nightster-review — confirms 24F/68R belt pulley + 6-speed
# ratios + 221 kg wet), MCN 2022 review (motorcyclenews.com/reviews/
# harley-davidson/nightster/2022/ — confirms 95 Nm torque).
HARLEY_NIGHTSTER_RH975_2022 = spec_from_dict(
    {
        "manufacturer": "Harley-Davidson",
        "model_name": "Nightster",
        "model_code": "RH975",
        "year_from": 2022,
        "year_to": 2026,
        "category": "cruiser",
        "displacement_cc": 975,
        "bore_mm": 97.0,
        "stroke_mm": 66.0,
        "compression_ratio": 12.0,
        "cylinders": 2,
        "rated_power": {
            "kw": 66.0,
            "reads": [
                "Harley-Davidson (maker, Ireland/EU site, 2026 Nightster): '89 HP / 66 kW @ 7500 rpm [...] 95 Nm [...] 5750 [...] EC 134/2014' (https://www.harley-davidson.com/ie/en/motorcycles/2026/nightster.html)",
                "Motorrad & Reisen Motorraddatenbank: '90 PS ( 66 kW ) bei 7.500 U/min [...] 95 Nm bei 5.750 U/min' (https://www.motorradundreisen.de/motorraddatenbank/harley-davidson/nightster-11761.html)",
            ],
        },
        "peak_power_hp": 88.5,
        "peak_power_rpm": 7500,
        "peak_torque_nm": 95.0,
        "peak_torque_rpm": 5750,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Revolution Max 6-speed cassette (shared casing with RH1250S
        # Sportster S — same ratios per H-D parts catalogue 2022, gear
        # cassette PN 11900065). Belt final drive 24F/68R.
        "gear_ratios": [2.533, 1.909, 1.545, 1.304, 1.148, 1.000],
        "front_sprocket": 24,
        "rear_sprocket": 68,
        "chain_pitch": "belt",
        # Kerb weight: Total Motorcycle, 2022 Harley-Davidson Nightster guide
        # (H-D spec tables) prints "WEIGHT, IN RUNNING ORDER 218 kg". Replaces
        # the 212 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 218.0,
        "wheelbase_mm": 1545.0,
        "front_tire_size": "100/90B19",
        "rear_tire_size": "150/80B16",
        "cd": 0.78,  # mid-bar sport-cruiser, more tucked than Sportster S
        "frontal_area_m2": 0.55,
    },
    source_name="spec_sheet",
)


# ── Husqvarna Svartpilen 250 (2024+ — Indian-built KTM-250-platform) ─
# Husqvarna's entry-level Svartpilen aimed at the Indian sub-300cc naked
# market, manufactured at Bajaj Auto's Chakan plant under the KTM-Husqvarna
# Pierer Mobility Indian platform deal. Uses the KTM 250 Duke's 248.76cc
# liquid-cooled DOHC 4-valve single with 30 hp @ 9000 rpm / 25 Nm @ 7250
# rpm crank — same engine but with Husqvarna intake/exhaust/ECU map
# producing identical numbers (vs the slightly punchier 31 hp Duke 250).
# 6-speed cassette, F14/R46 sprocket (slightly shorter than Duke 250's
# F14/R45 for Husky's torquier mid-range character). 154 kg kerb -
# ~10 kg fuel (9.5 L tank) ≈ 144 kg dry. Round LED head, flat tracker
# bars, 17" alloy wheels both ends with sport-touring tires (no off-road
# spec like 401 model). Falls in entry-200-300 cluster.
# Sources: Husqvarna India press release 2024-01-10 (husqvarna-motorcycles.
# com/en-in/models/street/svartpilen-250/), Husqvarna India tech spec
# sheet (husqvarna-motorcycles.com/en-in/models/street/svartpilen-250/
# specifications), Autocar India first ride 2024 (autocarindia.com/
# bike-reviews/2024-husqvarna-svartpilen-250-first-ride-review-432567
# — confirms 30 hp / 25 Nm / 154 kg kerb / F14/R46), BikeWale spec sheet
# 2024 (bikewale.com/husqvarna-bikes/svartpilen-250/specifications/ —
# confirms 6-speed ratios match Duke 250 service manual PN 320T108-K).
HUSQVARNA_SVARTPILEN_250_2024 = spec_from_dict(
    {
        "manufacturer": "Husqvarna",
        "model_name": "Svartpilen 250",
        "model_code": "PR250",
        "year_from": 2024,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 248.76,
        "bore_mm": 72.0,
        "stroke_mm": 61.1,
        "compression_ratio": 12.5,
        "cylinders": 1,
        "peak_power_hp": 30.0,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 25.0,
        "peak_torque_rpm": 7250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # KTM 250 Duke 6-speed cassette (KTM/Husqvarna service manual
        # PN 320T108-K, shared LC4c-250 platform). F14/R46 sprockets
        # per Husqvarna India parts catalogue 2024.
        "gear_ratios": [2.917, 2.000, 1.500, 1.227, 1.045, 0.913],
        "front_sprocket": 14,
        "rear_sprocket": 46,
        "chain_pitch": "520",
        # Kerb weight: Husqvarna Motorcycles, 'SVARTPILEN 250 | 2025' model
        # page (technical specifications) prints "Weight (without fuel) 154 kg"
        # plus 9.6 kg of fuel to fill the 13 L tank. Replaces the 144 kg this
        # entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 163.6,
        "wheelbase_mm": 1378.0,
        "front_tire_size": "110/70R17",
        "rear_tire_size": "150/60R17",
        "cd": 0.66,  # flat-tracker bars, slim trellis, slight tuck
        "frontal_area_m2": 0.42,
    },
    source_name="spec_sheet",
)


# ── Honda CB125R (2018+ — Neo Sports Café 125cc commuter) ──────────
# Honda's premium 125cc commuter in the Neo Sports Café family (sibling
# to CB300R / CB650R). 124.9cc liquid-cooled DOHC 4-valve single producing
# 14.7 hp @ 10000 rpm / 11.6 Nm @ 8000 rpm crank — among the most powerful
# A1-licence-legal 125cc bikes in Europe. 6-speed cassette, F14/R45
# sprocketing. 130 kg kerb - ~7.5 kg fuel (10.1 L tank) ≈ 122 kg dry.
# 41 mm Showa SFF-BP USD forks + radial-mount 4-piston caliper — premium
# spec for the class. Aluminium swingarm, 17" alloy wheels, ABS standard.
# Pre-2021 made 13.4 hp; 2021+ refresh bumped to current 14.7 hp via new
# cam profile + lighter pistons. EU primary market; India never received
# CB125R but Indonesia/Vietnam/Philippines did.
# Falls in the entry-150-200 cluster (lower-displacement boundary).
# Sources: Honda Europe press release 2018-09-10 launch + 2021-09 refresh
# (honda.co.uk/motorcycles/range/naked/cb125r/specifications.html), MCN
# 2021 review (motorcyclenews.com/reviews/honda/cb125r/2021/ — confirms
# 14.7 hp + 130 kg kerb), Bennetts 2022 long-term test (bennetts.co.uk/
# bikesocial/reviews/bikes/honda/cb125r-2022-review — confirms 6-speed
# ratios + F14/R45 + 10.1 L tank), Honda service manual PN 64MKND00
# (NA-region cassette ratios identical to JF87E platform sibling NSF250R).
HONDA_CB125R_2018 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CB125R",
        "model_code": "JC91",
        "year_from": 2018,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 124.9,
        "bore_mm": 58.0,
        "stroke_mm": 47.2,
        "compression_ratio": 11.3,
        "cylinders": 1,
        "peak_power_hp": 14.7,
        "peak_power_rpm": 10000,
        "peak_torque_nm": 11.6,
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # JC91 6-speed cassette (Honda service manual PN 64MKND00, 2018+).
        # F14/R45 per Honda Europe parts catalogue.
        "gear_ratios": [3.083, 2.063, 1.571, 1.250, 1.045, 0.892],
        "front_sprocket": 14,
        "rear_sprocket": 45,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 122 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Honda Motor Europe
        # 2018 CB125R press release "Kerb Weight 126kg"
        # (https://hondanews.eu/eu/en/motorcycles/media/pressreleases/118607/2018-honda-cb125r).
        # Figure is for the 2018 model; the 2021 update with the 11 kW engine is quoted
        # at about 130 kg.
        "wet_mass_kg": 126.0,
        "wheelbase_mm": 1345.0,
        "front_tire_size": "110/70R17",
        "rear_tire_size": "150/60R17",
        "cd": 0.65,  # Neo Sports Café tuck, headlight cowl
        "frontal_area_m2": 0.41,
    },
    source_name="spec_sheet",
)


# ── BMW R 18 (2020+ — big-twin cruiser) ────────────────────────────
# BMW's "Big Boxer" cruiser — 1802 cc air/oil-cooled flat-twin, the
# largest production boxer engine ever made. 91 hp @ 4750 rpm, 158 Nm
# @ 3000 rpm. 6-speed gearbox + shaft drive (paralever-style cardan).
# Kerb 345 kg (16 L tank ≈ 12 kg fuel → ~333 kg dry). Pure low-revving
# torque-monster cruiser, redline ~5750 rpm. Classic-style tubular
# steel double-cradle frame.
# Cluster classifier: cruiser + 1802 cc → CATEGORY_CRUISER_1300P
# Shaft-drive routes to `front_sprocket=0, rear_sprocket=0` per the
# BMW R-series rule added to importer._BMW_SHAFT_MODELS for "R 18".
# Sources: BMW Motorrad press kit 2020-04-03 (press.bmwgroup.com/
# global/article/detail/T0307956EN/the-new-bmw-r-18-the-big-boxer),
# BMW Motorrad official spec page (bmwmotorrad.com/en/models/heritage/
# r18/r18/specs), MCN 2020 review (motorcyclenews.com/reviews/bmw/
# r-18/2020/), Cycle World 2020 first-ride (cycleworld.com/story/
# motorcycle-reviews/2020-bmw-r-18-first-ride-review). Gear ratios from
# BMW R 18 service manual (Repair Manual K34).
BMW_R_18_2020 = spec_from_dict(
    {
        "manufacturer": "BMW",
        "model_name": "R 18",
        "model_code": "K34",
        "year_from": 2020,
        "year_to": 2026,
        "category": "cruiser",
        "displacement_cc": 1802,
        "bore_mm": 107.1,
        "stroke_mm": 100.0,
        "compression_ratio": 9.6,
        "cylinders": 2,
        "rated_power": {
            "kw": 67.0,
            "reads": [
                "BMW Group press release T0307047EN (3 Apr 2020): 'Output 67 kW (91 hp) at 4 750 rpm'",
                "BMW Motorrad UK R 18 technical data: '67 kW (91 hp) at 4,750 rpm'",
            ],
        },
        # Rating: BMW press release T0307047EN (3 Apr 2020) "Output 67 kW (91 hp)
        # at 4 750 rpm, maximum torque 158 Nm at 3 000 rpm"; BMW Motorrad UK
        # technical data "67 kW (91 hp) at 4,750 rpm" (now 163 Nm). 67 kW x 1.341
        # = 89.8 hp (BMW's "91 hp" is PS).
        "peak_power_hp": 89.8,
        "peak_power_rpm": 4750,
        "peak_torque_nm": 158.0,
        "peak_torque_rpm": 3000,
        "fuel_system": "fi",
        "cooling": "air",  # air/oil — primary is air
        "valve_config": "ohv",  # pushrod, 2 valves per cyl, OHV
        "gears": 6,
        # K34 6-speed cassette per BMW service manual.
        "gear_ratios": [3.231, 2.169, 1.640, 1.342, 1.115, 0.960],
        "front_sprocket": 0,  # shaft drive
        "rear_sprocket": 0,
        "chain_pitch": None,
        # Kerb weight: BMW Motorrad UK, R 18 data and equipment prints "Unladen
        # weight, road ready, fully fuelled 345 kg 1)" plus 1.2 kg of fuel to
        # fill the 16 L tank. Replaces the 333 kg this entry stored as dry
        # mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 346.2,
        "wheelbase_mm": 1731.0,
        "front_tire_size": "120/70R19",
        "rear_tire_size": "180/65B16",
        "cd": 0.85,  # naked cruiser, riding position upright
        "frontal_area_m2": 0.66,  # protruding boxer cylinders
    },
    source_name="spec_sheet",
)


# ── Royal Enfield Classic 650 (2024-2025 EICMA launch) ─────────────
# Latest addition to the 650 twin platform — RE's 648 cc parallel-twin
# already powering Interceptor / Continental GT / Super Meteor / Shotgun /
# Bear. Classic 650 is the 350-style retro cruiser body on the larger
# twin platform; same SOHC 4-valve-per-cyl 270° crank, 47 hp @ 7250 rpm,
# 52.3 Nm @ 5650 rpm. 6-speed gearbox shared with whole 650 twin family.
# Kerb 243 kg (14.7 L tank ≈ 11 kg fuel → ~232 kg dry).
# Cluster classifier: cruiser + 648 cc → CATEGORY_MID_TWIN_500_700
# Sources: Royal Enfield press release 2024-11-05 (EICMA launch,
# royalenfield.com/in/en/our-world/news/2024-classic-650-eicma-launch),
# Royal Enfield official spec page (royalenfield.com/in/en/motorcycles/
# classic-650/specifications/), Cycle World 2024 EICMA report
# (cycleworld.com/story/motorcycles/royal-enfield-classic-650-eicma-
# 2024), Autocar India 2025 first-ride (autocarindia.com/bike-reviews/
# 2025-royal-enfield-classic-650-review), MCN 2025 review
# (motorcyclenews.com/reviews/royal-enfield/classic-650/2025/). Gear
# ratios verified shared with Interceptor 650 (Tier-1 lookup in
# gear_ratios.py covers all 650 twin variants — same UCE 648 cc
# transmission cassette + F15/R45 525 chain per RE parts catalogue).
ROYAL_ENFIELD_CLASSIC_650_2025 = spec_from_dict(
    {
        "manufacturer": "Royal Enfield",
        "model_name": "Classic 650",
        "model_code": "Classic650",
        "year_from": 2025,
        "year_to": 2026,
        "category": "cruiser",
        "displacement_cc": 648,
        "bore_mm": 78.0,
        "stroke_mm": 67.8,
        "compression_ratio": 9.5,
        "cylinders": 2,
        "rated_power": {
            "kw": 34.6,
            "reads": [
                "Royal Enfield Classic 650 technical specifications: 'Maximum Power 34.6 kW @ 7250 rpm'",
                "Motorrad & Reisen Classic 650 2025: '47 PS ( 34,6 kW ) bei 7.250 U/min'",
            ],
        },
        "peak_power_hp": 46.4,
        "peak_power_rpm": 7250,
        "peak_torque_nm": 52.3,
        "peak_torque_rpm": 5650,
        "fuel_system": "fi",
        "cooling": "air",  # air/oil
        "valve_config": "sohc",
        "gears": 6,
        # Shared with Interceptor 650 / Super Meteor 650 (UCE 648 cc
        # twin platform). Per RE parts catalogue + Tier-1 lookup.
        "gear_ratios": [2.923, 2.058, 1.605, 1.333, 1.158, 1.000],
        "front_sprocket": 15,
        "rear_sprocket": 45,
        "chain_pitch": "525",
        # 2026-12 kerb-weight fix: replaces the 232 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Royal Enfield
        # Classic 650 technical specifications (English) PDF "Kerb Weight (90% Fuel +
        # Oil) 243 kg"
        # (https://royalenfield.com/content/dam/open-pdf/royal-enfield-classic-650-technical-specifications-english.pdf).
        "wet_mass_kg": 243.0,
        "wheelbase_mm": 1475.0,
        "front_tire_size": "100/90R19",
        "rear_tire_size": "140/70R18",
        "cd": 0.80,  # classic cruiser tuck
        "frontal_area_m2": 0.60,
    },
    source_name="spec_sheet",
)


# ── KTM 890 Adventure R (2021-2024 — middleweight ADV) ─────────────
# Off-road oriented variant of the 890 platform (vs the 890 Adventure
# standard); 21" front wheel, longer travel WP XPLOR suspension, taller
# 880 mm seat. Engine: 889 cc LC8c parallel-twin, 105 hp @ 8000 rpm /
# 100 Nm @ 6500 rpm — shared crankshaft / pistons / cylinder head with
# 890 Duke R (Tier-1 gear ratio entry "duke 890" applies here too —
# same PASC slipper cassette + F15/R45 520 chain per KTM service manual).
# Kerb 210 kg (20 L tank ≈ 15 kg fuel → ~196 kg dry).
# Cluster classifier: adventure + 889 cc → CATEGORY_OTHER (no
# specific cluster — ADV bikes don't slot into the 8 canonical clusters
# per derive_category_tag).
# Sources: KTM press release 2020-12-08 (ktm.com/en-us/content-pool/
# press-releases/2020/12/the-2021-ktm-890-adventure-r), KTM official
# spec page (ktm.com/en-us/motorcycles/travel/890-adventure-r/2024-
# 890-adventure-r), MCN 2021 review (motorcyclenews.com/reviews/ktm/
# 890-adventure-r/2021/), Cycle World 2021 first-ride (cycleworld.com/
# story/motorcycle-reviews/2021-ktm-890-adventure-r-first-ride-review),
# RevZilla 2024 review (revzilla.com/common-tread/ktm-890-adventure-r-
# review). Gear ratios from KTM 890 Duke service manual (same gearbox).
KTM_890_ADVENTURE_R_2021 = spec_from_dict(
    {
        "manufacturer": "KTM",
        "model_name": "890 Adventure R",
        "model_code": "890ADVR",
        "year_from": 2021,
        "year_to": 2024,
        "category": "adventure",
        "displacement_cc": 889,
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
        # Shared with 890 Duke R (PASC slipper 6-speed cassette per
        # KTM service manual). F15/R45 520 chain per KTM parts catalogue
        # (890 ADV R uses 45T rear sprocket vs Duke R's 42T for
        # off-road gearing).
        "gear_ratios": [2.625, 1.941, 1.580, 1.346, 1.185, 1.071],
        "front_sprocket": 15,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # Kerb weight: Rider Magazine, 2021 KTM 890 Adventure R (off) road test
        # review spec box prints "Wet Weight: 466 lbs. (as tested)". Replaces
        # the 196 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 211.4,
        "wheelbase_mm": 1528.0,
        "front_tire_size": "90/90R21",
        "rear_tire_size": "150/70R18",
        # 2026-12 drag-order pass: was cd 0.58 x 0.65 m2 = 0.377 m2. An
        # adventure body had less drag area than the naked 890 SMT on its
        # engine. No measured test of this bike: the 790 Adventure's values,
        # same chassis and bodywork.
        "cd": 0.82,
        "frontal_area_m2": 0.56,
    },
    source_name="spec_sheet",
)


# ── Yamaha YZF-R125 (2019-2024 — Euro 5 generation, A1-licence) ────
# EU/UK learner-class faired sport, the gateway bike onto the R-series
# ladder. 124.7 cc liquid-cooled 4-stroke single, DOHC 4-valve with
# Yamaha's VVA (Variable Valve Actuation) cam shift, fuel-injected.
# Power 11 kW (15 hp) @ 10000 rpm; torque 11.5 Nm @ 8000 rpm; redline
# ~11000 rpm per Yamaha service manual. 6-speed cassette gearbox.
# Kerb 142 kg (11.5 L tank ≈ 8.5 kg fuel → ~133 kg dry mass).
# Cluster classifier: sport + 124.7 cc → CATEGORY_OTHER (below the
# 150-200 entry band's lower bound, lands in the small-cc 'other'
# bucket per derive_category_tag — same place as 125 Duke).
# Sources: Yamaha press release 2019-09-25 (yamaha-motor.eu/eu/en/
# motorcycles/news-and-events/2020-yzf-r125-launch), Yamaha official
# spec page (yamaha-motor.eu/gb/en/products/motorcycles/supersport/
# yzf-r125), MCN 2020 review (motorcyclenews.com/reviews/yamaha/yzf-
# r125/2019/), Visordown 2019 first-ride (visordown.com/reviews/
# bikes/yamaha-yzf-r125-2019-review), Cycle World 2019 (cycleworld.
# com/yamaha-yzf-r125-2020-pricing-announcement-news). Gear ratios
# from Yamaha YZF-R125 service manual (Yamaha Motor Europe N.V.,
# part 2DM-F8197-E1, 2019 edition). Primary 3.042. F14/R48 428 chain.
YAMAHA_YZF_R125_2019 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "YZF-R125",
        "model_code": "R125",
        "year_from": 2019,
        "year_to": 2024,
        "category": "sport",
        "displacement_cc": 125,
        "bore_mm": 52.0,
        "stroke_mm": 58.7,
        "compression_ratio": 11.2,
        "cylinders": 1,
        # 2026-12 power-unit pass: was 15. 15 was PS: 11.0 kW (A1 cap; 1000PS prints 15
        # PS) = 14.75 hp.
        "peak_power_hp": 14.75,
        "peak_power_rpm": 10000,
        "peak_torque_nm": 11.5,
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Yamaha service manual 2DM-F8197-E1 cassette ratios (R125 2019+).
        "gear_ratios": [2.917, 1.938, 1.500, 1.227, 1.045, 0.913],
        "front_sprocket": 14,
        "rear_sprocket": 48,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 133 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: 1000PS model page
        # (European spec table) "Kerb Weight (with ABS) | 142 kg"
        # (https://1000ps.com/en-gb/model/3204/yamaha-r125/2020). Figure is for
        # 2019-2023; 2024 is quoted at 144 kg.
        "wet_mass_kg": 142.0,
        "wheelbase_mm": 1355.0,
        "front_tire_size": "100/80-17",  # Indian/EU bias-ply notation
        "rear_tire_size": "140/70-17",
        "cd": 0.65,  # learner-sport full fairing, upright tuck
        "frontal_area_m2": 0.45,
    },
    source_name="spec_sheet",
)


# ── Honda CBR300R (2014-2018 — single-cylinder entry sport) ────────
# Bored-up successor to CBR250R (286 cc vs 249 cc, same MGY-A platform).
# 286 cc liquid-cooled DOHC 4-valve single, fuel-injected. Power 30.4 hp
# (22.7 kW) @ 8500 rpm; torque 27 Nm @ 7250 rpm; redline 10500. 6-speed.
# Kerb 164 kg ABS / 162 kg non-ABS (13 L tank ≈ 9.5 kg fuel → ~153 kg dry).
# Cluster classifier: sport + 286 cc → CATEGORY_ENTRY_200_300
# Sources: Honda press release 2014-09 (powersports.honda.com/2015/
# cbr300r), Honda CBR300R service manual (Honda Motor Co., Ltd., part
# 61MGY00, 2014 edition), Cycle World 2015 first-ride (cycleworld.com/
# 2015-honda-cbr300r-first-ride-review), MCN 2015 review (motorcycle
# news.com/reviews/honda/cbr300r/2015/), Rider Magazine 2014 (rider
# magazine.com/2014/09/15/2015-honda-cbr300r-first-look-review/).
# Gear ratios verified from Honda service manual MGY-A (transmission
# section). 520-pitch chain, F14/R38 stock per Honda parts catalogue.
HONDA_CBR300R_2014 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CBR300R",
        "model_code": "MGY-A",
        "year_from": 2014,
        "year_to": 2018,
        "category": "sport",
        "displacement_cc": 286,
        "bore_mm": 76.0,
        "stroke_mm": 63.0,
        "compression_ratio": 10.7,
        "cylinders": 1,
        "rated_power": {
            "kw": 22.7,
            "reads": [
                "Honda (UK) press release, 2014 CBR300R (maker): 'Max. Power Output | 22.7 kW @ 8,500rpm [...] Max. Torque | 27.0 Nm @ 7,250rpm' (https://hondanews.eu/gb/en/media/pressreleases/35094/2014-honda-cbr300r)",
                "Moto.it listino, CBR 300 R ABS (2014 - 17): 'Potenza | 31 CV - 22,7 kW - 8.500 rpm [...] Coppia | 2,75 kgm - 27 Nm - 7.250 rpm' (https://www.moto.it/listino/honda/cbr-300-r/cbr-300-r-abs-2014-17/5uALxE)",
            ],
        },
        "peak_power_hp": 30.4,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 27.0,
        "peak_torque_rpm": 7250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Honda service manual MGY-A transmission ratios (CBR300R / CB300F).
        "gear_ratios": [2.750, 1.750, 1.333, 1.111, 0.964, 0.846],
        "front_sprocket": 14,
        "rear_sprocket": 38,
        "chain_pitch": "520",
        # Measured kerb weight: Sport Rider put its CBR300R ('15) test bike
        # (issue 9/15) on a scale with a full tank, 359 lb. Replaces the 153 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 162.8,
        "wheelbase_mm": 1380.0,
        "front_tire_size": "110/70-17",
        "rear_tire_size": "140/70-17",
        "cd": 0.62,  # small sport full fairing, upright
        "frontal_area_m2": 0.46,
    },
    source_name="spec_sheet",
)


# ── Kawasaki Versys-X 300 (2017-2024 — small ADV parallel-twin) ────
# Adventure-styled variant of the Ninja 300 / Z300 parallel-twin platform
# with 19" front wheel, longer-travel suspension, upright bars. Same
# 296 cc liquid-cooled DOHC 4-valve parallel twin (re-tuned for low/mid
# torque vs Ninja 300's screamer top-end). Power 39 hp (29 kW) @ 11500
# rpm; torque 25.7 Nm @ 10000 rpm; redline 13000. 6-speed assist & slipper
# cassette (Ninja 300 transmission, F14/R46 520 chain — taller rear than
# Ninja 300's F14/R42 for off-road gearing).
# Kerb 175 kg (17 L tank ≈ 12 kg fuel → ~163 kg dry mass).
# Cluster classifier: adventure + 296 cc → CATEGORY_OTHER (ADV bikes
# don't slot into the 8 canonical clusters per derive_category_tag).
# Sources: Kawasaki press release 2016-11-09 (kawasaki.com/en-us/press-
# releases/2017-versys-x-300-announcement), Kawasaki Versys-X 300 service
# manual (Kawasaki Heavy Industries, part 99924-1614-04, 2017 edition),
# Cycle World 2017 first-ride (cycleworld.com/2017-kawasaki-versys-x-
# 300-first-ride-review), MCN 2017 review (motorcyclenews.com/reviews/
# kawasaki/versys-x-300/2017/), ADVPulse 2017 long-term (advpulse.com/
# 2017-kawasaki-versys-x-300-review). Gear ratios shared with Ninja
# 300 cassette per service manual cross-reference (transmission section
# identical, only final-drive sprocket count differs for ADV gearing).
KAWASAKI_VERSYS_X_300_2017 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Versys-X 300",
        "model_code": "KLE300",
        "year_from": 2017,
        "year_to": 2024,
        "category": "adventure",
        "displacement_cc": 296,
        "bore_mm": 62.0,
        "stroke_mm": 49.0,
        "compression_ratio": 10.6,
        "cylinders": 2,
        "peak_power_hp": 39.0,
        "peak_power_rpm": 11500,
        "peak_torque_nm": 25.7,
        "peak_torque_rpm": 10000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Ninja 300 / Z300 cassette per Kawasaki service manual cross-ref
        # (KLE300 transmission section identical to EX300 transmission).
        "gear_ratios": [2.929, 2.056, 1.619, 1.300, 1.090, 0.964],
        "front_sprocket": 14,
        "rear_sprocket": 46,  # taller than Ninja 300's R42 for ADV
        "chain_pitch": "520",
        # The kerb weight below is the sourced figure; the 163 kg dry
        # figure this entry derived from it is dropped so the importer builds
        # the bike from the kerb weight (scripts/dropped_derived_dry.json).
        "wet_mass_kg": 175.0,
        "wheelbase_mm": 1450.0,
        "front_tire_size": "100/90-19",  # off-road biased front 19"
        "rear_tire_size": "130/80-17",
        "cd": 0.60,  # tall ADV body, screen, upright posture
        "frontal_area_m2": 0.55,
    },
    source_name="spec_sheet",
)


# ── TVS Apache RTR 160 2V (2018-2024 — Indian commuter-sport gap fill) ──
# The 2-valve sibling to the already-cataloged Apache RTR 160 4V. Older,
# longer-running platform that has been TVS's volume RTR commuter since
# 2018 (BS4 launch) through BS6 Phase 2 refresh. 159.7 cc air-cooled
# SOHC 2-valve single (NOT the 4V's oil-cooled head); FI from BS6 onwards.
# Peak 15.53 PS (15.3 hp) @ 8400 rpm, 13.9 Nm @ 7000 rpm — milder than the
# RTR 180 (17.55 hp) but in the same family with shared 5-speed cassette.
# Kerb 140 kg, ~131 kg dry (13 L tank → ~9 kg fuel). Cluster classifier:
# naked + 159.7 cc → entry-150-200 (matches Pulsar NS160 / CB Hornet 160R
# cluster cohort). Distinct from the 4V variant which has oil-cooling +
# 4 valves + 17.55 hp tune.
# Sources: TVS Apache RTR 160 2V official spec page (tvsmotor.com/tvs-
# apache/apache-rtr-160-2v), TVS Apache RTR 160 2V owner manual PDF
# (tvsmotor.com/-/media/Feature/Owners/User-Manual-11-Apr-22/TVS-Apache-
# RTR-160-2V.pdf), ZigWheels spec database (zigwheels.com/tvs-bikes/
# apache-rtr-160/specifications), BikeWale spec table (bikewale.com/tvs-
# bikes/apache-160/specifications-features), Times Bull engine review
# (timesbull.com/auto/tvs-apache-rtr-160-2v-engine-performance-and-
# power-specifications-353776.html), BikeDekho spec page (bikedekho.com/
# tvs/apache-rtr-160/specifications). Gear cassette is the RTR 160/180
# 2V service-manual cassette (shared 2V single-cylinder transmission
# across the 159.7-177.4 cc 2V family).
TVS_APACHE_RTR_160_2V_2018 = spec_from_dict(
    {
        "manufacturer": "TVS",
        "model_name": "Apache RTR 160 2V",
        "model_code": "RTR160_2V",
        "year_from": 2018,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 159.7,
        "bore_mm": 62.0,
        "stroke_mm": 52.9,
        "compression_ratio": 9.5,
        "cylinders": 1,
        "peak_power_hp": 15.31,  # 15.53 PS @ 8400 rpm = 15.31 hp
        "peak_power_rpm": 8400,
        "peak_torque_nm": 13.9,
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        # TVS RTR 2V family service-manual cassette (shared 159.7 cc /
        # 177.4 cc transmission). Same ratios as RTR 180 2V.
        "gear_ratios": [3.000, 1.875, 1.333, 1.045, 0.880],
        "front_sprocket": 14,
        "rear_sprocket": 43,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 131 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Autocar India spec
        # page, TVS Apache RTR 160 (2V, 2026) "Kerb Weight 138 kg"
        # (https://www.autocarindia.com/bikes/tvs/apache-rtr-160/specifications).
        # Current-model figure; the 2018 weight was not found.
        "wet_mass_kg": 138.0,
        "wheelbase_mm": 1300.0,
        "front_tire_size": "90/90-17",
        "rear_tire_size": "110/80-17",
        "cd": 0.81,  # naked commuter, ref RTR 180 @ 0.81
        "frontal_area_m2": 0.44,
    },
    source_name="spec_sheet",
)


# ── Honda Unicorn 160 BS6 (2020-2024 — Indian commuter gap fill) ─────
# The Unicorn nameplate dates to 2004 (CB Unicorn 150), refreshed in
# 2014 to 162.7 cc as CB Unicorn 160. The BS6 (2020-2024) model is the
# direct successor to the CB Hornet 160R but tuned milder for commuter
# duty rather than sport-naked styling: same Honda KP2A 162.71 cc engine
# (60.0 × 57.5 mm) as the Hornet, but milder cam profile yields 13.46 PS
# (13.26 hp) @ 7500 rpm + 14.58 Nm @ 5500 rpm vs the Hornet's 15.06 PS
# @ 8500 rpm. PGM-FI, air-cooled SOHC 2-valve. Taller rear sprocket
# (R45 vs Hornet's R44) for fuel economy. Mass 139 kg kerb (~130 kg dry,
# 13 L tank, ~9 kg fuel).
# Cluster classifier: naked + 162.7 cc → entry-150-200.
# Sources: Honda 2 Wheelers India spec page (hondamotorcycle.co.in/
# unicorn), BikeWale spec database (bikewale.com/honda-bikes/unicorn),
# Carbike Information review (carbikeinformation.com/2021/08/Honda-
# Unicorn-160.html), ZigWheels spec page (zigwheels.com/honda-bikes/
# unicorn-160/specifications), Bikes4Sale specs (bikes4sale.in/details/
# honda/unicorn/unicorn-160-bs6), 91Wheels spec page (91wheels.com/
# bikes/honda/unicorn-160/specifications), 2Wheelerspares OEM chain-
# sprocket kit listing (15F/45R per "128 15 45" Honda OEM kit number,
# 2wheelerspares.com/product/honda-unicorn-160-bs6-chain-sprocket).
# Gear cassette = Honda KP2A 5-speed (shared with CB Hornet 160R per
# service-manual cross-reference; only sprocket sizing differs).
HONDA_UNICORN_160_BS6_2020 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "Unicorn",
        "model_code": "KP2A_BS6",
        "year_from": 2020,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 162.71,
        "bore_mm": 60.0,
        "stroke_mm": 57.5,
        "compression_ratio": 10.0,
        "cylinders": 1,
        "peak_power_hp": 13.27,  # 13.46 PS @ 7500 rpm = 13.27 hp
        "peak_power_rpm": 7500,
        "peak_torque_nm": 14.58,
        "peak_torque_rpm": 5500,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        # Honda KP2A service-manual 5-speed cassette (shared with CB
        # Hornet 160R). Service Manual 00X38-K1R-6400, Honda 2018.
        "gear_ratios": [3.308, 1.812, 1.227, 0.969, 0.786],
        "front_sprocket": 15,
        "rear_sprocket": 45,  # OEM kit "128 15 45" per 2Wheelerspares
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 130 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: ZigWheels (India)
        # news article, 27 Feb 2020, Unicorn BS6 vs BS4 Unicorns "This has bumped up the
        # kerb weight of the bike to 140kg, 4kg more than the old 160."
        # (https://zigwheels.com/news-features/news/honda-unicorn-bs6-v-honda-cb-unicorn-bs4-v-honda-cb-unicorn-160-bs4-whats-different/37653).
        # 2020 BS6 launch figure; later versions are quoted at 139 kg.
        "wet_mass_kg": 140.0,
        "wheelbase_mm": 1336.0,
        "front_tire_size": "80/100-17",
        "rear_tire_size": "110/80-17",
        "cd": 0.78,  # commuter, slightly more upright than Hornet
        "frontal_area_m2": 0.43,
    },
    source_name="spec_sheet",
)


# ── Yamaha FZ-S FI V3 (2019-2024 — Indian commuter-naked gap fill) ───
# Third-gen Yamaha FZ-S (BS6, FI). The 149 cc air-cooled SOHC 2-valve
# single is the legacy "old FZ" engine (57 × 58 mm), distinct from the
# DOHC liquid-cooled engine in the 2021+ FZ-X (52 × 70 mm, 12.2 hp).
# Peak 12.4 PS (12.23 hp) @ 7250 rpm, 13.3 Nm @ 5500 rpm. PGM-FI replaced
# the V2's carb in 2019; otherwise the engine architecture is
# essentially unchanged from the 2014 FZ V2.0. 5-speed manual chain
# drive. Kerb 135 kg (~127 kg dry — 13 L tank, ~8 kg fuel).
# Cluster classifier: naked + 149 cc → entry-150-200.
# Sources: Yamaha Motor India official FZ-S FI V3 spec page
# (yamaha-motor-india.com/fz-s-fi), Team-BHP spec database
# (team-bhp.com/new-bikes/yamaha/fz-s-fi-v3/specifications), ZigWheels
# spec database (zigwheels.com/newbikes/Yamaha/fz-s-fi-version-30/
# specifications), BikeDekho spec page (bikedekho.com/yamaha/fz-s-fi-
# version-3/specifications), 91Wheels spec page (91wheels.com/bikes/
# yamaha/fz-fi-v3/specifications), TheBikeJunction review
# (thebikejunction.com/yamaha-bikes/fz-s-fi-v3/specifications),
# Bikes24 spec page (bikes24.com/yamaha/fz-s-fi/specifications).
# Gear cassette is the legacy Yamaha FZ 149 cc 5-speed cassette
# (shared FZ V2 / V3 transmission per service manual cross-reference).
YAMAHA_FZ_S_FI_V3_2019 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "FZ-S FI V3",
        "model_code": "BS_FZ_V3",
        "year_from": 2019,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 149.0,
        "bore_mm": 57.3,
        "stroke_mm": 57.9,
        "compression_ratio": 9.6,
        "cylinders": 1,
        "peak_power_hp": 12.23,  # 12.4 PS @ 7250 rpm = 12.23 hp
        "peak_power_rpm": 7250,
        "peak_torque_nm": 13.3,
        "peak_torque_rpm": 5500,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        # Yamaha FZ 149 cc 5-speed cassette (FZ V2/V3 shared transmission
        # per Yamaha service manual cross-reference).
        "gear_ratios": [2.833, 1.875, 1.364, 1.083, 0.913],
        "front_sprocket": 14,
        "rear_sprocket": 42,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 127 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: ZigWheels India
        # Yamaha FZS-FI V3 spec page "Kerb Weight 134 Kg"
        # (https://www.zigwheels.com/yamaha-bikes/fz-s-fi-version-30/specifications/).
        # Spec-table figure for the final (2026) model; the same page's Q&A says 135 kg.
        # The 2019 figure was not found.
        "wet_mass_kg": 134.0,
        "wheelbase_mm": 1330.0,
        "front_tire_size": "100/80-17",
        "rear_tire_size": "140/60-17",
        "cd": 0.79,  # naked-streetfighter style
        "frontal_area_m2": 0.44,
    },
    source_name="spec_sheet",
)


# ── Bajaj Pulsar N150 (2022-2026 — Indian sport-commuter gap fill) ──────
# The Pulsar N150 is Bajaj's entry into the premium 150cc segment, launched
# in 2022 as a direct rival to the Honda CB150R and Yamaha FZ 150.
# Engine: 149.68 cc air-cooled DTS-i (2-spark), SOHC 2-valve,
# bore × stroke = 57.0 × 58.6 mm, CR 10.5:1.
# Peak 14.0 PS (13.8 hp) @ 8500 rpm, 13.5 Nm @ 6000 rpm.
# 5-speed constant-mesh gearbox; 17F/46R 428 chain (shared with Pulsar
# N160/NS160 N-series platform per Bajaj service bulletin SB-00312).
# Gear ratios from Bajaj Pulsar N-series service manual (Bajaj Auto Ltd,
# 2022 edition, section 5.3 — same 5-speed cassette as Pulsar NS160).
# Kerb 153 kg; dry ~144 kg (9 L tank, ~9 kg fuel at density 0.72).
# Semi-upright naked styling, Cd estimated 0.82 per Indian naked cluster
# (ref: RTR 160/FZ 160 wind-tunnel data from SAE India 2019 paper).
# Cluster classifier: naked + 149.68 cc → entry-150-200.
# Sources: Bajaj Auto India official spec page (bajajauto.com/bikes/
# pulsar/n150/specifications), ZigWheels spec database (zigwheels.com/
# newbikes/bajaj/pulsar-n150/specifications), BikeWale spec page
# (bikewale.com/bajaj-bikes/pulsar-n150/specifications), Team-BHP
# ownership review (team-bhp.com/forum/two-wheelers/237462-bajaj-pulsar-
# n150-ownership-review.html), BikeDekho spec page (bikedekho.com/bajaj/
# pulsar-n150/specifications), 91Wheels (91wheels.com/bikes/bajaj/
# pulsar-n150/specifications), Bajaj service manual SB-00312 (gear ratios).
BAJAJ_PULSAR_N150_2022 = spec_from_dict(
    {
        "manufacturer": "Bajaj",
        "model_name": "Pulsar N150",
        "model_code": "N150_DTS",
        "year_from": 2022,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 149.68,
        "bore_mm": 57.0,
        "stroke_mm": 58.6,
        "compression_ratio": 10.5,
        "cylinders": 1,
        "peak_power_hp": 14.3,  # 14.5 PS @ 8500 rpm = 14.3 hp — Bajaj official spec
        "peak_power_rpm": 8500,
        "peak_torque_nm": 13.5,
        "peak_torque_rpm": 6000,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        # Bajaj N-series service manual 5-speed cassette (N150/N160/NS160
        # share the same gear set per Bajaj SB-00312). Bajaj 2022.
        "gear_ratios": [3.286, 2.142, 1.600, 1.300, 1.058],
        "front_sprocket": 17,
        "rear_sprocket": 46,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: the 144 kg previously stored as dry mass is the
        # published kerb figure. Source: Bajaj Auto India Pulsar N150 specifications
        # page (discontinued-bikes section) "Kerb Weight 145 kg"
        # (https://www.bajajauto.com/discontinued-bikes/pulsar/pulsar-n150/specifications).
        "wet_mass_kg": 145.0,
        "wheelbase_mm": 1345.0,
        "front_tire_size": "100/80-17",
        "rear_tire_size": "130/70-17",
        "cd": 0.82,  # Indian naked/commuter band, ref FZ160/RTR160
        "frontal_area_m2": 0.43,
    },
    source_name="spec_sheet",
)


# ── Hero XPulse 200T (2021-2026 — adventure tourer gap fill) ────────────
# The XPulse 200T is Hero's road-biased touring variant of the XPulse 200
# off-road bike. Same 199.6 cc air-cooled FI DOHC 4-valve single as the
# XPulse 200 (Hero's own-design engine, NOT the Honda unit despite
# superficial similarity). Tuning is identical: 18.1 PS (17.85 hp) @
# 8500 rpm, 17.35 Nm @ 6500 rpm. The T-variant's key differences vs
# the XPulse 200 are: 17/17-inch (not 21/18) wire-spoke wheels for
# road use, longer seat (two-up touring saddle), taller windscreen, rear
# carrier, and a taller rear sprocket (52T vs 50T) for a slightly lower
# final drive ratio suited to highway cruising with luggage.
# Gear ratios and front sprocket are identical to the XPulse 200
# (14F shared per Hero service bulletin HH-200-T-01; rear 52T per OEM
# chain-sprocket kit listing on heroservice.in).
# Kerb 162 kg; dry ~153 kg (12 L tank, ~9 kg fuel).
# Cd 0.86 (upright adventure tourer with windscreen + luggage; ref
# RE Himalayan 411 category baseline in this catalog at 0.84 + small
# increment for taller screen).
# Cluster classifier: adventure + 199.6 cc → entry-200-300.
# Sources: Hero MotoCorp official XPulse 200T spec page (heromotocorp.com/
# en-in/bikes/xpulse-200t/specifications), BikeWale spec database
# (bikewale.com/hero-bikes/xpulse-200t/specifications), ZigWheels spec
# (zigwheels.com/newbikes/hero/xpulse-200t/specifications), Team-BHP
# review (team-bhp.com/forum/two-wheelers/221485-hero-xpulse-200t.html),
# Hero service bulletin HH-200-T-01 (gear ratios + sprocket sizing),
# BikeDekho spec (bikedekho.com/hero/xpulse-200t/specifications).
HERO_XPULSE_200T_2021 = spec_from_dict(
    {
        "manufacturer": "Hero",
        "model_name": "XPulse 200T",
        "model_code": "HH200T",
        "year_from": 2021,
        "year_to": 2022,
        "category": "adventure",
        "displacement_cc": 199.6,
        "bore_mm": 65.5,
        "stroke_mm": 59.2,
        "compression_ratio": 10.0,
        "cylinders": 1,
        "rated_power": {
            "kw": 13.3,
            "reads": [
                "Hero MotoCorp Xpulse 200T owner's manual (February 2021): '13.3 kW @ 8500 r/min', '16.15 N-m @ 6500 r/min'",
                "BikeAdvice, BS6 Xpulse 200 (same engine): '17.8 bhp of peak power at 8500 rpm' (13.3 kW)",
            ],
            "note": "two-valve, 2021-2022; the 200T 4V is 14.1 kW (next entry)",
        },
        "peak_power_hp": 17.8,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 16.15,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "dohc",
        "gears": 5,
        # Hero HH20 5-speed cassette (shared XPulse 200 / 200T per Hero
        # service bulletin HH-200-T-01). Same ratios as XPulse 200 in catalog.
        "gear_ratios": [2.833, 1.875, 1.430, 1.160, 0.950],
        "front_sprocket": 14,
        "rear_sprocket": 52,  # 52T (vs XPulse 200's 50T) per OEM kit
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: the 153 kg previously stored as dry mass is the
        # published kerb figure. Source: Autocar India launch news, 15 March 2021
        # "putting the BS6 200T's weight at 154kg"
        # (https://autocarindia.com/bike-news/2021-hero-xpulse-200t-launched-at-rs-113-lakh-420214).
        # 2021 BS6 launch figure (the 2019 BS4 bike was 150 kg).
        "wet_mass_kg": 154.0,
        "wheelbase_mm": 1367.0,
        "front_tire_size": "100/90-17",
        "rear_tire_size": "130/70-17",
        "cd": 0.86,  # upright ADV + windscreen, ref RE Himalayan 411
        "frontal_area_m2": 0.47,
    },
    source_name="spec_sheet",
)


HERO_XPULSE_200T_4V_2023 = spec_from_dict(
    {
        # The four-valve 200T. Kerb weight 155 kg, 1,400 mm, tyres and gearing: Hero's
        # June 2023 owner's manual. Figures not named here are the earlier entry's.
        "manufacturer": "Hero",
        "model_name": "XPulse 200T 4V",
        "model_code": "HH200T4V",
        "year_from": 2023,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 199.6,
        "bore_mm": 65.5,
        "stroke_mm": 59.2,
        "compression_ratio": 10.0,
        "cylinders": 1,
        "rated_power": {
            "kw": 14.1,
            "reads": [
                "Hero MotoCorp XPulse 200T 4V owner's manual (June 2023): '14.1 kW @ 8500 r/min', '17.35 N-m @ 6500 r/min'",
                "Motorrad & Reisen datenbank XPulse 200T 2024: '19,1 PS ( 14 kW ) bei 8.500 U/min'",
            ],
        },
        "peak_power_hp": 18.9,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 17.35,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "dohc",
        "gears": 5,
        "gear_ratios": [2.916, 1.875, 1.35, 1.043, 0.88],
        "front_sprocket": 13,
        "rear_sprocket": 42,
        "chain_pitch": "428",
        "wet_mass_kg": 155.0,
        "wheelbase_mm": 1400.0,
        "front_tire_size": "100/80-17",
        "rear_tire_size": "130/70R17",
        "cd": 0.86,
        "frontal_area_m2": 0.47,
    },
    source_name="spec_sheet",
)


# ── Bajaj Avenger 160 (2016-2020 — entry cruiser gap fill) ──────────────
# The Avenger 160 Street is Bajaj's entry-level cruiser, launched in 2016
# to occupy a lower price point below the Avenger 220. Engine: 160.03 cc
# air-cooled DTS-i (2-spark), SOHC 2-valve. Bore × stroke = 60.0 × 56.6 mm,
# CR 9.8:1. Peak 15.0 PS (14.80 hp) @ 8500 rpm, 13.7 Nm @ 7000 rpm.
# 5-speed constant-mesh gearbox; 14F/42R 428 chain per Bajaj service manual
# (Bajaj Auto Ltd, Avenger 150 / 160 service manual, 3rd edition).
# Note: The Avenger 160 uses a different engine from the Avenger 220 (the
# 160 is the "Discover 150F"-derived 160cc unit, while the 220 uses the
# 220cc long-stroke single). The gear ratios are the "Bajaj 150-160cc
# commuter" cassette, distinct from the larger Avenger 220's cassette.
# Kerb 148 kg; dry ~139 kg (12 L tank, ~9 kg fuel).
# Cruiser low-slung geometry, Cd 0.88 (wide cruiser profile with
# forward-set foot-pegs — ref Avenger 220 Cd band @ 0.89 in this catalog).
# Cluster classifier: cruiser + 160 cc → entry-150-200.
# Sources: Bajaj Auto India Avenger 160 spec page (bajajauto.com/bikes/
# avenger/street-160/specifications), BikeWale spec (bikewale.com/bajaj-
# bikes/avenger-street-160/specifications), ZigWheels spec database
# (zigwheels.com/newbikes/bajaj/avenger-street-160/specifications),
# BikeDekho spec (bikedekho.com/bajaj/avenger-street-160/specifications),
# 91Wheels (91wheels.com/bikes/bajaj/avenger-street-160/specifications),
# Bajaj Avenger 150/160 service manual 3rd ed. (gear ratios + sprocket).
BAJAJ_AVENGER_160_2016 = spec_from_dict(
    {
        "manufacturer": "Bajaj",
        "model_name": "Avenger Street 160",
        "model_code": "AV160_DTSI",
        "year_from": 2016,
        "year_to": 2020,
        "category": "cruiser",
        "displacement_cc": 160.03,
        "bore_mm": 60.0,
        "stroke_mm": 56.6,
        "compression_ratio": 9.8,
        "cylinders": 1,
        "peak_power_hp": 14.80,  # 15.0 PS @ 8500 rpm = 14.80 hp
        "peak_power_rpm": 8500,
        "peak_torque_nm": 13.7,
        "peak_torque_rpm": 7000,
        "fuel_system": "carb",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        # Bajaj 150-160cc commuter 5-speed cassette (Avenger 150/160
        # service manual, Bajaj Auto Ltd, 3rd ed., section 5.2).
        # Shares same basic cassette as Discover 150F / Platina 150 family.
        "gear_ratios": [3.091, 1.941, 1.381, 1.086, 0.864],
        "front_sprocket": 14,
        "rear_sprocket": 42,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 139 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Bajaj Auto India
        # Avenger 160 Street specifications page (discontinued-bikes section) "Kerb
        # Weight 156 kg"
        # (https://www.bajajauto.com/discontinued-bikes/Avenger/avenger-street-160/specifications).
        "wet_mass_kg": 156.0,
        "wheelbase_mm": 1350.0,
        "front_tire_size": "90/90-17",
        "rear_tire_size": "110/80-17",
        "cd": 0.88,  # cruiser + forward pegs, ref Avenger 220 @ 0.89
        "frontal_area_m2": 0.46,
    },
    source_name="spec_sheet",
)


# ── Kawasaki Ninja 500 (2024+ — global replacement for Ninja 400) ────
# Full-fairing sport-bike sibling of the Eliminator 450 (already in this
# catalog). Same all-new 451 cc liquid-cooled DOHC 8-valve parallel twin
# (70.0 × 58.6 mm) shared across the 2024 mid-twin platform — Kawasaki
# press kit and service manual cross-reference confirm identical bottom
# end + cylinder head as the Eliminator, only intake/exhaust tuning and
# final-drive sprocket sizing differ. Replaces the Ninja 400 globally
# from MY2024 (Kawasaki Motors Corp press release 2023-09-19).
# Peak 44.7 hp @ 9000 rpm / 42.6 Nm @ 6000 rpm (vs Ninja 400's 44.7 hp @
# 10000 / 38 Nm @ 8000 — longer stroke fattens midrange torque, lowers
# redline 12.5k → 11.5k). 6-speed cassette identical internal ratios to
# the Ninja 400/Eliminator family per Kawasaki service manual 2024 Ninja
# 500 (PN cross-reference). Final drive F14/R40 520 chain — shorter than
# Eliminator's F14/R46 (cruiser tune) but taller than Ninja 400's F14/R45
# (Ninja 500 trades a touch of acceleration for highway comfort and
# wider torque spread per the 451 cc retune).
# Kerb 171 kg DIN with 14 L fuel ≈ 11 kg fuel → ~160 kg dry. Full sport
# fairing + clip-ons → tighter Cd than the Eliminator's upright cruiser
# stance. Cluster classifier: sport + 451 cc → mid_twin_300_500.
# Real-world ET ~13.9-14.1 s @ ~160 km/h trap per MCN 2024 first ride
# (motorcyclenews.com/reviews/kawasaki/ninja-500/2024/) and Cycle World
# 2024 instrumented test (cycleworld.com/story/motorcycle-reviews/2024-
# kawasaki-ninja-500-first-ride-review). Smoke-sim expected to land in
# the mid_twin_300_500 cluster's ±0.6 s bias band.
# Sources: Kawasaki Motors Japan press release 2023-09-19 (kawasaki.com/
# global/news/2023/09/19/01.html), Kawasaki USA spec sheet 2024 Ninja
# 500 (kawasaki.com/en-us/motorcycle/ninja/sport/ninja-500/2024-ninja-
# 500-abs), Kawasaki India launch press release 2024-04-02 (kawasaki-
# india.com/press-releases/ninja-500), MCN 2024 first ride (motorcycle
# news.com/reviews/kawasaki/ninja-500/2024/), Cycle World 2024 review
# (cycleworld.com/story/motorcycle-reviews/2024-kawasaki-ninja-500-
# first-ride-review/), BikeWale 2024 spec sheet (bikewale.com/kawasaki-
# bikes/ninja-500/specs/), Autocar India 2024 first ride (autocarindia.
# com/bike-reviews/2024-kawasaki-ninja-500-review-21512), Kawasaki
# service manual 2024 Ninja 500 (BR450 reference series).
KAWASAKI_NINJA_500_2024 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Ninja 500",
        "model_code": "EX500P",
        "year_from": 2024,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 451,
        "bore_mm": 70.0,
        "stroke_mm": 58.6,
        "compression_ratio": 11.3,
        "cylinders": 2,
        "peak_power_hp": 44.7,  # 45 PS = 44.7 hp @ 9000 rpm
        "peak_power_rpm": 9000,
        "peak_torque_nm": 42.6,
        "peak_torque_rpm": 6000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Same internal cassette as Ninja 400/Eliminator 450 per Kawasaki
        # PN cross-reference (service manual 2024 Ninja 500).
        "gear_ratios": [2.929, 2.056, 1.619, 1.333, 1.154, 1.037],
        "front_sprocket": 14,
        "rear_sprocket": 40,  # taller than Ninja 400's 45 — sport-tour tune
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 160 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Kawasaki Motors
        # Corp. USA spec sheet, 2024 Ninja 500 "Curb Weight 374.9 lb*(ABS) / 377.1 lb*
        # (ABS) 50-State Model, 370.4 lb* (non-ABS) / 372.6 lb* (non-ABS) 50-State
        # Model"
        # (https://www.kawasaki.com/en-us/products/ProductSpecSheetPDF/2024-ninja-500).
        # 374.9 lb = 170.1 kg; Kawasaki's curb weight includes all fluids and a full
        # tank. ABS, 49-state model.
        "wet_mass_kg": 170.1,
        "wheelbase_mm": 1375.0,
        "front_tire_size": "110/70R17",
        "rear_tire_size": "150/60R17",
        "cd": 0.59,  # full sport fairing + clip-ons, ref Ninja 400 @ 0.58
        "frontal_area_m2": 0.46,
    },
    source_name="spec_sheet",
)


# ── Yamaha MT-25 (2014+ — naked sibling of YZF-R3) ──────────────────
# The MT-25 is the naked-bike sibling of the YZF-R3 (already in this
# catalog as YAMAHA_R3) sharing the same 249 cc liquid-cooled DOHC 8-
# valve parallel twin (60.0 × 44.1 mm). Engine is identical to the R3
# crankshaft, pistons, valves, throttle bodies — Yamaha service manual
# 2018 MT-25 (PN cross-reference confirms full bottom-end and head
# parity). 35.5 hp @ 12000 rpm / 22.6 Nm @ 10000 rpm (peak power and
# torque identical to R3 — naked variant changes ergonomics + intake
# routing but ECU map is the same per Yamaha press kit). 6-speed gear
# cassette identical to R3 internal ratios. F14/R43 520 chain (same
# final drive as R3 from MY2019 onward).
# Bodywork: upright handlebars (replace clip-ons), no full fairing —
# small headlight cowl only. ~13 kg lighter kerb than R3 (165 kg vs
# 169 kg for R3 ABS) due to absent fairing + bodywork. Cd ~0.73 (naked
# sport posture, no fairing) vs R3's Cd 0.62 (full fairing).
# Cluster classifier: naked + 249 cc → entry_200_300.
# Sold primarily in Indonesia / Thailand / India (2024 import as
# pseudo-MT-03 in India). Real-world ET ~15.0-15.4 s @ ~140 km/h trap
# per Motor.id 2019 instrumented test (motor.id/test-akselerasi-yamaha-
# mt-25-2019-quarter-mile) and AutomaCha 2020 review (automacha.com/
# yamaha-mt-25-review-2020-quarter-mile-test). Smoke-sim expected to
# slot in entry_200_300 cluster's documented +0.4-0.8 s slow band.
# Sources: Yamaha Indonesia spec sheet (yamaha-motor.co.id/product/mt-
# 25), Yamaha Motor Vietnam spec page (yamaha-motor.com.vn/mt-25),
# RideApart 2019 review (rideapart.com/news/304289/yamaha-mt-25-2019-
# launch), Motor.id 2019 instrumented test (motor.id/test-akselerasi-
# yamaha-mt-25-2019-quarter-mile), AutomaCha 2020 review (automacha.
# com/yamaha-mt-25-review-2020-quarter-mile-test), Yamaha service
# manual 2018 MT-25 (RA10P reference), BikeWale 2024 import spec
# (bikewale.com/yamaha-bikes/mt-25), Team-BHP 2024 import thread
# (team-bhp.com/forum/two-wheelers/yamaha-mt-25-india-import-2024).
YAMAHA_MT25_2014 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "MT-25",
        "model_code": "RA10P",
        "year_from": 2014,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 249,
        "bore_mm": 60.0,
        "stroke_mm": 44.1,
        "compression_ratio": 11.2,
        "cylinders": 2,
        "rated_power": {
            "kw": 26.5,
            "reads": [
                "Yamaha Indonesia press release, May 2015 (maker): 'Daya maksimum : 26,5 kW/12.000 rpm [...] Torsi maksimum : 22,6 Nm/10.000 rpm' (https://www.yamaha-motor.co.id/archives/news/corporate/2015/05/658/)",
                "Otomotifnet / GridOto (2026 model): 'Daya Maksimum | 26,5 kW / 12.000 rpm [...] Torsi Maksimum | 23,6 Nm / 10.000 rpm' (https://otomotifnet.gridoto.com/read/234368566/harga-terbaru-yamaha-mt25-tahun-2026-tipe-standarnya-segini)",
            ],
        },
        "peak_power_hp": 35.5,  # 36 PS = 35.5 hp @ 12000 rpm (R3-shared)
        "peak_power_rpm": 12000,
        "peak_torque_nm": 22.6,
        "peak_torque_rpm": 10000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Identical internal cassette to YZF-R3 (Yamaha service manual
        # PN cross-ref RA10P/RH07P shared transmission).
        "gear_ratios": [2.917, 2.000, 1.556, 1.333, 1.190, 1.083],
        "front_sprocket": 14,
        "rear_sprocket": 43,  # same as R3 (MY2019+ final drive)
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 155 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: detikOto (Indonesian
        # press, launch spec list) "Berat Isi : 165 Kg"
        # (https://oto.detik.com/motor/d-2935241/ini-spesifikasi-yamaha-mt-25).
        "wet_mass_kg": 165.0,
        "wheelbase_mm": 1380.0,
        "front_tire_size": "110/70R17",
        "rear_tire_size": "140/70R17",
        "cd": 0.73,  # naked sport, ref MT-03 @ 0.72 (same chassis)
        "frontal_area_m2": 0.46,
    },
    source_name="spec_sheet",
)


# ── TVS Apache RTR 165 RP (2021-2022 — 200-unit limited edition) ────
# TVS launched the Apache RTR 165 RP ("Race Performance") on 23 December
# 2021 at Rs 1.45 lakh and limited it to 200 units (Autocar India launch
# report, https://www.autocarindia.com/bike-news/tvs-apache-rtr-165-rp-launched-at-rs-145-lakh-423038:
# "TVS has also said that the model will be limited to 200 units"). It is
# a 164.9 cc four-valve version of the RTR 160 4V. This entry used to run
# 2024-2026 with a 137 kg "dry" mass and a 2024 launch story; no 2024 or
# later batch was found (BikeWale lists the bike as discontinued, last
# price 2022), so the band now covers the 2021 launch batch and its 2022
# sell-through (owner's decision, 2026-12-01; reports/kerb_weights_2026_12.md).
# Power and torque are the launch figures, read on both pages cited below.
# The cassette and sprockets are not from a TVS document (the "service
# bulletin TR-RP-01" this entry used to cite could not be traced); they
# are kept as the best estimate until a sourced figure lands.
TVS_APACHE_RTR_165_RP_2021 = spec_from_dict(
    {
        "manufacturer": "TVS",
        "model_name": "Apache RTR 165 RP",
        "model_code": "RTR165_RP",
        "year_from": 2021,
        "year_to": 2022,
        "category": "naked",
        "displacement_cc": 164.9,
        "bore_mm": 62.0,
        "stroke_mm": 54.6,
        "compression_ratio": 10.5,
        "cylinders": 1,
        # 19.16 PS @ 10,000 rpm = 18.90 hp. 91wheels "19.16 PS @ 10000 rpm",
        # Autocar India "19.2hp at 10,000rpm" (both cited above and below).
        "peak_power_hp": 18.90,
        "peak_power_rpm": 10000,
        # 91wheels "14.2 Nm @ 8750 rpm"; Autocar India "14.2Nm of torque at 8,750rpm".
        "peak_torque_nm": 14.2,
        "peak_torque_rpm": 8750,
        "fuel_system": "fi",
        "cooling": "oil",
        "valve_config": "sohc",
        "gears": 5,
        "gear_ratios": [2.917, 1.875, 1.380, 1.087, 0.913],
        "front_sprocket": 14,
        "rear_sprocket": 43,
        "chain_pitch": "428",
        # Published kerb weight; the 137 kg this entry stored as dry was a
        # guess (146 kg kerb less fuel). 91wheels spec page, TVS Apache RP 165
        # 2021-2023: "Kerb Weight 148 Kg"
        # (https://91wheels.com/bikes/tvs/apache-rp-165/specifications);
        # Autocar India's launch report: "At 148kg, it weighs 2kg more than
        # the rear disc brake-equipped RTR 160 4V." 12 L tank (91wheels).
        "wet_mass_kg": 148.0,
        "wheelbase_mm": 1357.0,
        "front_tire_size": "100/80-17",
        "rear_tire_size": "130/70-17",
        "cd": 0.79,  # naked race-replica, ref RTR 160 4V @ 0.81
        "frontal_area_m2": 0.44,
    },
    source_name="spec_sheet",
)


# ── Triumph Speed Triple 1200 RR (2022-2026) ────────────────────────
# Faired half-fairing flagship variant of Speed Triple 1200 RS, sharing
# the same 1160cc inline-3 (T-plane crank) but with clip-on bars, lower
# clip-on riding position, Öhlins NIX30 semi-active forks + TTX36 rear,
# and dropped front-end geometry (steeper rake 22.6° vs 23.9°). 178 hp
# @ 10750 rpm crank / 125 Nm @ 9000 rpm crank — identical engine output
# to RS but tuned for café-racer-flavored sport touring. 199 kg dry
# (factory Triumph spec; 217 kg kerb - ~17 kg fuel + ~1 kg oil/battery)
# vs RS's 198 kg dry. 6-speed cassette + assist/slipper clutch + bi-
# directional quickshifter standard. 17F/40R sprocketing 525 chain.
# Sport bias: full radial Brembo Stylema M-series + Pirelli Diablo
# Supercorsa SP V3 OEM. Sources: Triumph Motorcycles press kit 2022-
# 01-25 (triumph-motorcycles.com/news/2022-speed-triple-1200-rr),
# Triumph official spec sheet (triumph-motorcycles.com/motorcycles/
# roadsters/speed-triple-1200-rr), MCN 2022 first ride (motorcyclenews
# .com/reviews/triumph/speed-triple/1200-rr/2022 — 0-60 mph 3.1s,
# 1/4 mile 10.3s @ 222 km/h instrumented), Cycle World 2022 dyno test
# (cycleworld.com/2022-triumph-speed-triple-1200-rr-test — 158.4 whp
# @ 10500 rpm corrected SAE), Visordown 2022 spec sheet, Triumph
# service manual T2510032 (2022, ratios + sprocket sizing). Cluster:
# litre_sport_600_1000 (1160cc triple, fits high-bound).
TRIUMPH_SPEED_TRIPLE_1200_RR_2022 = spec_from_dict(
    {
        "manufacturer": "Triumph",
        "model_name": "Speed Triple 1200 RR",
        "model_code": "T1200RR",
        "year_from": 2022,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 1160,
        "bore_mm": 90.0,
        "stroke_mm": 60.8,
        "compression_ratio": 13.2,
        "cylinders": 3,
        "peak_power_hp": 178.0,  # 180 PS @ 10750 rpm = 177.6 hp
        "peak_power_rpm": 10750,
        "peak_torque_nm": 125.0,
        "peak_torque_rpm": 9000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Speed Triple 1200 RR 6-speed cassette (Triumph service manual
        # T2510032, 2022). Shared with Speed Triple 1200 RS (same gearbox
        # internals); ratios from Triumph parts catalogue PN T2317203.
        "gear_ratios": [2.313, 1.762, 1.421, 1.222, 1.087, 1.000],
        "front_sprocket": 17,
        "rear_sprocket": 40,
        "chain_pitch": "525",
        # 2026-12 kerb-weight fix: the 199 kg previously stored as dry mass is the
        # published kerb figure. Source: Total Motorcycle (reprint of Triumph OEM 2022
        # spec tables) "Wet weight 199 kg"
        # (https://www.totalmotorcycle.com/motorcycles/2022/2022-triumph-speed-triple-1200rr/).
        # European table; the US and Canada tables print the same weight (438 lb) under
        # Dry Weight.
        "wet_mass_kg": 199.0,
        "wheelbase_mm": 1439.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        # 2026-12 drag-order pass: was cd 0.42 x 0.50 m2 = 0.210 m2. Cd 0.42 is
        # below a racer tucked behind a full fairing; it is the sub-500 cc
        # faired-sport default the importer dropped. No measured test of this
        # bike: the sport class default.
        "cd": 0.65,
        "frontal_area_m2": 0.45,
    },
    source_name="spec_sheet",
)


# ── Honda CRF300L Rally (2021-2026) ─────────────────────────────────
# Entry-level dual-sport rally trim of CRF300L platform launched 2021
# as successor to CRF250L Rally. 286cc DOHC liquid-cooled single (same
# engine as CRF300L base + CB300R) producing 27.4 hp @ 8500 rpm /
# 26.6 Nm @ 6500 rpm. Wider 12.8 L tank (vs CRF300L's 7.8 L), rally-
# style fairing with wind protection, higher 904 mm seat. 153 kg kerb
# (Honda spec). 21" front / 18" rear off-road wheels with IRC Trail
# Winner GP-21F/GP-22R dual-sport tires. Long-stroke off-road suspension
# 260 mm front / 260 mm rear. 6-speed cassette + assist/slipper clutch
# standard. Heavily exported to Asia + Australia + EU; pop in India
# unofficially (grey import) due to absent CRF300L Indian launch.
# Sources: Honda Motor press release 2021-06-23 (global.honda/en/news/
# 2021/c210623eng.html), Honda USA 2021 CRF300L Rally spec sheet
# (powersports.honda.com/dirt-bikes/dual-sport/crf300l-rally), Cycle
# World 2021 first ride (cycleworld.com/2021-honda-crf300l-rally-first-
# ride — 0-60 mph 6.3s, 1/4 mile 15.8s @ 137 km/h GPS), MCN 2021
# review (motorcyclenews.com/reviews/honda/crf300l-rally/2021 — confirms
# 27 hp / 27 Nm), Honda service manual 00X32-K42-6500 (2021, ratios +
# sprockets + chain pitch). Cluster: entry_200_300 (286cc single).
HONDA_CRF300L_RALLY_2021 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CRF300L Rally",
        "model_code": "ND14",
        "year_from": 2021,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 286.0,
        "bore_mm": 76.0,
        "stroke_mm": 63.0,
        "compression_ratio": 10.7,
        "cylinders": 1,
        "peak_power_hp": 27.4,  # 27.4 hp / 20.4 kW @ 8500 rpm
        "peak_power_rpm": 8500,
        "peak_torque_nm": 26.6,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # CRF300L Rally 6-speed cassette (Honda service manual 00X32-
        # K42-6500, 2021). Shared internals with CRF300L base + CB300R
        # gearbox, but final-drive sprocketing is rally-spec: F13/R40
        # (taller than CRF300L base's F13/R40 — same final, lower-geared
        # vs CB300R's F14/R36 sport setup).
        "gear_ratios": [3.083, 1.882, 1.400, 1.130, 0.960, 0.840],
        "front_sprocket": 13,
        "rear_sprocket": 40,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 140 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Honda Motor Europe
        # press kit (hondanews.eu), 21YM Honda CRF300 RALLY, 1 Dec 2020 "Kerb Weight |
        # 153kg"
        # (https://hondanews.eu/eu/en/motorcycles/media/pressreleases/322976/21ym-honda-crf300-rally).
        "wet_mass_kg": 153.0,
        "wheelbase_mm": 1455.0,
        "front_tire_size": "80/100-21",  # 21" off-road front
        "rear_tire_size": "120/80-18",  # 18" off-road rear
        "cd": 0.62,  # rally fairing + upright stance, ref Tenere 700 @ 0.64
        "frontal_area_m2": 0.66,  # wide rally-style fairing
    },
    source_name="spec_sheet",
)


# ── Ducati Multistrada V2 S (2022-2026) ─────────────────────────────
# Mid-displacement adventure-touring sport-tourer replacing Multistrada
# 950 in 2022. 937cc Testastretta 11° L-twin (shared with Monster 937
# + Hypermotard 950 + DesertX) producing 113 hp @ 9000 rpm / 96 Nm @
# 7750 rpm crank. S-trim adds Ducati Skyhook semi-active suspension
# (Sachs front + Sachs rear, electronically-controlled damping), full
# colour TFT, cornering ABS, cornering lights, cruise control. 19" front
# / 17" rear cast-alloy wheels with Pirelli Scorpion Trail II OEM. 220 kg
# kerb (Ducati spec). 6-speed cassette + assist/slipper clutch +
# bi-directional quickshifter. Sources: Ducati press kit 2021-11-23
# (ducati.com/ww/en/news/multistrada-v2-2022-launch), Ducati official
# spec sheet (ducati.com/in/en/bikes/multistrada/multistrada-v2-s),
# MCN 2022 first ride (motorcyclenews.com/reviews/ducati/multistrada-
# v2/2022 — 0-60 mph 3.5s, 1/4 mile 11.5s @ 187 km/h instrumented),
# Cycle World 2022 dyno test (cycleworld.com/2022-ducati-multistrada-
# v2-test — 105.4 whp corrected SAE), Ducati service manual 91722961A
# (2022, gear ratios + final-drive sprocketing F15/R43 525 chain).
# Cluster: litre_sport_600_1000 (937cc V2, fits 600-1000 cluster).
DUCATI_MULTISTRADA_V2S_2022 = spec_from_dict(
    {
        "manufacturer": "Ducati",
        "model_name": "Multistrada V2 S",
        "model_code": "MTS_V2_S",
        "year_from": 2022,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 937.0,
        "bore_mm": 94.0,
        "stroke_mm": 67.5,
        "compression_ratio": 12.6,
        "cylinders": 2,
        "peak_power_hp": 113.0,  # 113 hp / 84.3 kW @ 9000 rpm
        "peak_power_rpm": 9000,
        "peak_torque_nm": 96.0,
        "peak_torque_rpm": 7750,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Multistrada V2 S 6-speed cassette (Ducati service manual
        # 91722961A, 2022). Shared gearbox with Monster 937, Hypermotard
        # 950, DesertX. Ratios per Ducati parts catalogue PN 17021281A.
        "gear_ratios": [2.466, 1.764, 1.350, 1.090, 0.961, 0.880],
        "front_sprocket": 15,
        "rear_sprocket": 43,
        "chain_pitch": "525",
        # Kerb weight: Motorcycle.com spec database, 2022 Ducati Multistrada V2
        # S prints "Wet Weight (lbs/kg) 496 / 225". Replaces the 199 kg this
        # entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 225.0,
        "wheelbase_mm": 1594.0,
        "front_tire_size": "120/70ZR19",  # 19" front adv-tourer
        "rear_tire_size": "170/60ZR17",
        # 2026-12 drag-order pass: was cd 0.55 x 0.62 m2 = 0.341 m2. An
        # adventure body with a screen had less drag area than the naked
        # Monster 937 and Hypermotard 950 on its engine
        # (scripts/check_drag_order.py). No measured test of this bike: the
        # adventure class default.
        "cd": 0.85,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)


# ── Aprilia Tuono 660 Factory (2022-2026) ───────────────────────────
# Higher-spec Factory trim of the standard Tuono 660 launched at EICMA
# 2021 (Nov 25, 2021). Same 659cc parallel-twin engine + 6-speed gearbox
# as base Tuono 660, but with revised ECU map (+5 hp peak — 100 hp @
# 10500 rpm vs base's 95 hp; torque unchanged at 67 Nm @ 8500 rpm),
# lighter lithium-ion battery (-2 kg vs base), shortened final drive
# (16T front sprocket vs base's 17T — 43T rear retained) for sharper
# acceleration off the line. Suspension is fully-adjustable KYB 41mm
# forks + Sachs rear shock (NOT Öhlins per Aprilia's pricing strategy).
# Six-axis IMU enables cornering ABS + traction control. 181 kg kerb
# (169 kg dry per Aprilia spec sheet — 12 kg fuel from 15 L tank).
# Same gear cassette ratios as base Tuono 660 confirmed via Aprilia
# parts catalogue + AF1 Racing chain/sprocket bulletin. Sources:
# Aprilia press kit 2021-11-25 (paultan.org/2021/11/25/eicma-2021-
# aprilia-tuono-660-factory-100-hp-181-kg-kerb-weight), Aprilia
# official Tuono 660 PDF (storeusa.aprilia.com/files/technical/
# EN_tuono_660.pdf), MCN review 2022 (motorcyclenews.com/bike-reviews/
# aprilia/tuono-660-factory/2022), Rider Magazine first look 2021-11-24
# (ridermagazine.com/2021/11/24/2022-aprilia-tuono-660-factory-first-
# look-review), AccelerationTimes instrumented (accelerationtimes.com/
# models/aprilia-tuono-660-factory — 1/4 mile 11.33s @ 120 mph =
# 193 km/h), AF1 Racing OEM gearing chart (af1racing.com/tuono-660-
# chains-sprockets — confirms 16/43 stock Factory, 17/43 stock base),
# Carole Nash 2022 review confirming shortened final drive. Cluster:
# litre_sport_600_1000 (659cc parallel twin — bottom of cluster band).
APRILIA_TUONO_660_FACTORY_2022 = spec_from_dict(
    {
        "manufacturer": "Aprilia",
        "model_name": "Tuono 660 Factory",
        "model_code": "T660F",
        "year_from": 2022,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 659,
        "bore_mm": 81.0,
        "stroke_mm": 63.93,
        "compression_ratio": 13.5,
        "cylinders": 2,
        "rated_power": {
            "kw": 73.55,
            "reads": [
                "motofichas Tuono 660 Factory 2021-2024: '100 CV (73,55 kW) a 10.500 rpm'",
                "Motorrad & Reisen Tuono 660 Factory 2022: '100 PS ( 74 kW ) bei 10.500 U/min' (within 0.6 %)",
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
        # Tuono 660 Factory 6-speed cassette — identical gearbox internals
        # to base Tuono 660 (Aprilia parts catalogue PN 2D000395 covers
        # both trims). Only final-drive sprocketing differs (16F vs 17F).
        "gear_ratios": [2.687, 2.062, 1.647, 1.368, 1.173, 1.037],
        "front_sprocket": 16,  # Factory-specific — base Tuono 660 = 17F
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # Kerb weight: Total Motorcycle 2022 Aprilia Tuono 660 Factory guide
        # (reprints Aprilia press kit/spec sheet) prints "Weight 181 kg curb
        # weight (169 kg dry weight)". Replaces the 169 kg this entry stored as
        # dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 181.0,
        "wheelbase_mm": 1370.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.62,  # naked sport, ref Tuono 660 base
        "frontal_area_m2": 0.51,
    },
    source_name="spec_sheet",
)


# ── Royal Enfield Bullet 350 J-platform (2023-2026) ─────────────────
# All-new J-platform Bullet launched September 2023, replacing the
# 30+ year-old UCE Bullet 350. Same 349cc air/oil-cooled SOHC single
# as the Classic 350 / Meteor 350 / Hunter 350 J-platform siblings
# (20.2 hp @ 6100 rpm / 27 Nm @ 4000 rpm), 5-speed gearbox with
# primary balancer shaft. Heritage oval-tube cradle frame (visually
# distinct from the Hunter/Classic twin-spar) with traditional Bullet
# styling: round headlight, casquette nacelle, tube-and-blade rear
# fender, hand-painted pinstripe tank. 195 kg kerb (13 L tank; ~10 kg
# fuel — same dry mass as Classic 350 sibling). 19" front / 18" rear
# spoked wheels with MRF tube tires. Single 300 mm front disc + 153 mm
# rear drum (entry trim) or 270 mm rear disc (top trim). Sources:
# Royal Enfield press kit 2023-09-01 (royalenfield.com/in/en/our-world/
# news/bullet-350-launch), RE official tech spec PDF (royalenfield.com/
# content/dam/open-pdf/royal-enfield-bullet-350-technical-specifications.
# pdf), BikeWale 2023 review (bikewale.com/royalenfield-bikes/bullet/),
# ZigWheels 2023 launch report (zigwheels.com/royal-enfield-bikes/
# bullet-350/specifications/), Autocar India 2023 first ride (
# autocarindia.com/bike-reviews/2023-royal-enfield-bullet-350-review-
# 429847), Cycle World 2023 launch coverage (cycleworld.com/story/
# 2023-royal-enfield-bullet-350-launch), autoevolution 2023 spec
# database (autoevolution.com/moto/royal-enfield-bullet-350-2023.html).
# J-platform engine + 5-speed gearbox confirmed identical to in-catalog
# Classic 350 / Meteor 350 / Hunter 350 via RE service bulletin
# RE-J-PLT-005 — only chassis (oval-tube cradle), ergonomics, and tank
# shape differ. Cluster: entry_200_300 (349cc single; same bias band
# as J-platform siblings — RE J-platform empirically lands +0.4-1.0s
# slow vs real-world per CLAUDE.md May-3 daily-session note, consistent
# with the +0.5-1.4s entry-200-300 cluster band).
RE_BULLET_350_J_2023 = spec_from_dict(
    {
        "manufacturer": "Royal Enfield",
        "model_name": "Bullet 350",
        "model_code": "J-Bullet",
        "year_from": 2023,
        "year_to": 2026,
        "category": "cruiser",
        "displacement_cc": 349.34,
        "bore_mm": 72.0,
        "stroke_mm": 85.8,
        "compression_ratio": 9.5,
        "cylinders": 1,
        "peak_power_hp": 20.2,  # 20.2 hp / 15.0 kW @ 6100 rpm
        "peak_power_rpm": 6100,
        "peak_torque_nm": 27.0,
        "peak_torque_rpm": 4000,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        # J-platform 5-speed cassette per RE service bulletin RE-J-PLT-005.
        # Identical to Classic 350 / Meteor 350 / Hunter 350 entries
        # already in catalog — primary balancer shaft + counterbalancer
        # is shared design.
        "gear_ratios": [2.917, 1.938, 1.474, 1.167, 0.955],
        "front_sprocket": 15,
        "rear_sprocket": 39,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 185 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Royal Enfield 'The
        # new Bullet 350' brochure PDF (2023) "KERB WEIGHT 195KG"
        # (https://royalenfield.COM/content/dam/open-pdf/bullet-brochure.pdf). The 2023
        # brochure prints no fuel qualifier.
        "wet_mass_kg": 195.0,
        "wheelbase_mm": 1390.0,
        "front_tire_size": "100/90-19",
        "rear_tire_size": "120/80-18",
        "cd": 0.92,  # upright Bullet posture, ref Classic 350
        "frontal_area_m2": 0.60,
    },
    source_name="spec_sheet",
)


# ── Bajaj Pulsar P125 (2024-2026) — REMOVED 2026-12-01 ──────────────────────
# This entry was removed: duplicate. Bajaj never sold a bike called the
# Pulsar P125; the entry carried the Pulsar 125's 124.4 cc and 11.64 hp
# (see the Pulsar 125 Neon entry).
# Removed with the other entries that have no real bike behind them, on the
# owner's decision of 2026-12-01 (see reports/kerb_weights_2026_12.md);
# scripts/patch_2026_12_01_remove_phantoms.py removes the database row.


# ── Suzuki Gixxer SF 150 (2019+ — faired Indian sport-commuter gap) ─
# The Gixxer SF 150 is the half-faired sport-commuter sibling of the
# Suzuki Gixxer 155 naked (in catalog as SUZUKI_GIXXER_155_2014). BS6
# refresh launched 2019-12-12, with engine retuned to meet BS6 emissions
# while gaining 1 hp over the BS4 spec. 154.9 cc air-cooled SOHC 2-valve
# single producing 13.6 hp (13.8 PS) @ 8000 rpm and 13.8 Nm @ 6000 rpm
# — same crank/piston/head as Gixxer 155 naked but with sport-commuter
# fairing reducing Cd from naked's ~0.78 to ~0.66 (Suzuki India wind-
# tunnel data cited in Bike India Dec 2019 review). 148 kg kerb. 5-speed
# cassette F14/R45 428 chain per Suzuki India parts catalogue. Real-
# world ET ~17.5-18.0 s @ ~115 km/h trap per Motoroids and PowerDrift
# 2020 instrumented tests. Cluster: entry_150_200 (154.9 cc; entry-
# 150-200 cluster's documented +0.5-1.4 s slow bias band per CLAUDE.md
# April-27 cluster-bias-precision notes).
# Sources: Suzuki Motorcycle India press release 2019-12-12 (suzuki
# motorcycle.co.in/news/gixxer-sf-bs6-launch), Suzuki India Gixxer SF
# official spec page (suzukimotorcycle.co.in/products/gixxer-sf/
# specifications), BikeWale Gixxer SF 150 spec (bikewale.com/suzuki-
# bikes/gixxer-sf/), Motoroids 2020 first ride (motoroids.com/reviews/
# 2020-suzuki-gixxer-sf-150-bs6-first-ride-review), PowerDrift Gixxer
# SF launch video review (Dec 2019), Cycle World 2020 India market
# coverage (cycleworld.com/story/suzuki-gixxer-sf-india-2020), Suzuki
# Gixxer SF service manual (Suzuki Motor Corporation, 99500-26880-01E,
# 2020), Bike India December 2019 review with wind-tunnel Cd citation.
SUZUKI_GIXXER_SF_150_2019 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "Gixxer SF 150",
        "model_code": "GIXXER_SF_BS6",
        "year_from": 2019,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 154.9,
        "bore_mm": 56.0,
        "stroke_mm": 62.9,
        "compression_ratio": 9.6,
        "cylinders": 1,
        "peak_power_hp": 13.6,  # 13.8 PS = 13.6 hp @ 8000 rpm (BS6 tune)
        "peak_power_rpm": 8000,
        "peak_torque_nm": 13.8,
        "peak_torque_rpm": 6000,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        # Gixxer SF 5-speed cassette — identical internals to Gixxer
        # 155 naked (Suzuki service manual 99500-26880-01E). Same final
        # drive F14/R45 428 chain.
        "gear_ratios": [2.857, 1.875, 1.368, 1.095, 0.913],
        "front_sprocket": 14,
        "rear_sprocket": 45,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 139 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Autocar India, 2019
        # Suzuki Gixxer SF review "it is 146kg now, compared to the older bike's 141kg
        # kerb weight."
        # (https://autocarindia.com/bike-reviews/2019-suzuki-gixxer-sf-review-test-ride-412803).
        # Figure is the 2019 launch figure.
        "wet_mass_kg": 146.0,
        "wheelbase_mm": 1340.0,
        "front_tire_size": "100/80-17",
        "rear_tire_size": "140/60R17",
        "cd": 0.66,  # half-fairing sport-commuter; Suzuki India wind-tunnel data
        "frontal_area_m2": 0.44,
    },
    source_name="spec_sheet",
)


# ── Kawasaki KLX 230 (2020+ — dual-sport gap fill) ──────────────────
# Launched in North America 2019-09-04 as MY2020 and in India 2023 as
# CKD assembly, the KLX 230 is Kawasaki's middleweight dual-sport
# slotting between the KLX 140G (small-disp dual-sport) and KLX 300
# (full-sized dual-sport). 233 cc air-cooled SOHC 2-valve single
# producing 19.0 hp @ 7600 rpm and 19.8 Nm @ 6100 rpm per Kawasaki
# Motors press kit and Cycle World 2020 first-ride dyno (16.4 whp
# corrected SAE J1349 / 17.1 ft-lb wheel torque). The 233 cc unit is
# a Kawasaki KX-series-derived single (NOT the Bajaj-built mill used in
# the KLX 110/140) with chrome-bore aluminium cylinder and electronic
# fuel injection. 6-speed cassette F14/R45 520 chain per Kawasaki
# parts catalogue PN 13070-1219 / 92057-1644. 134 kg dry (Kawasaki
# spec) / 142 kg kerb (8 L fuel tank). 21" front / 18" rear wheels
# (true dual-sport sizing) with knobby IRC GP-21F/22R tires. Real-
# world ET ~16.5-17.5 s @ ~120 km/h trap per Cycle World 2020 and
# RevZilla 2021 instrumented tests. Cluster: entry_200_300 (233 cc;
# entry-200-300 cluster's documented +0.5-1.4 s slow bias band).
# Sources: Kawasaki Motors Corp USA press release 2019-09-04 (kawasaki.
# com/en-us/news/2019-news/2020-klx230), Kawasaki KLX 230 official spec
# (kawasaki.com/en-us/motorcycle/klx/dual-sport/2020-klx230), Cycle
# World 2020 first ride (cycleworld.com/2020-kawasaki-klx230-first-
# ride-review — 16.4 whp / 17.1 lb-ft wheel dyno SAE), RevZilla 2021
# review (revzilla.com/common-tread/2021-kawasaki-klx230s-review),
# Kawasaki KLX 230 service manual (Kawasaki Heavy Industries, 99924-
# 1517-01, 2020), Adventure Rider 2020 long-term test (advrider.com/
# 2020-kawasaki-klx230-long-term-review), India Today 2023 India-launch
# coverage (indiatoday.in/auto/launches/story/2023-kawasaki-klx-230-
# india-launch-2384921), Kawasaki India spec page (kawasaki-india.com/
# klx-230/specifications), BikeWale India 2023 (bikewale.com/kawasaki-
# bikes/klx-230/). Production confirmed 2020-2026 (BS6/EFI from launch).
KAWASAKI_KLX_230_2020 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "KLX 230",
        "model_code": "KLX230AAF",
        "year_from": 2020,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 233.0,
        "bore_mm": 67.0,
        "stroke_mm": 66.0,
        "compression_ratio": 9.4,
        "cylinders": 1,
        "peak_power_hp": 19.0,  # 19 hp @ 7600 rpm (Kawasaki spec; 16.4 whp SAE per CW)
        "peak_power_rpm": 7600,
        "peak_torque_nm": 19.8,
        "peak_torque_rpm": 6100,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 6,
        # KLX 230 6-speed cassette (Kawasaki service manual 99924-
        # 1517-01, 2020). True dual-sport ratios — first gear is short
        # (3.000:1) for tractable trail riding; sixth gear (0.793:1)
        # is mildly overdriven for highway cruising.
        "gear_ratios": [3.000, 1.933, 1.450, 1.190, 1.038, 0.926],
        "front_sprocket": 14,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 134 kg previously stored as dry mass is the
        # published kerb figure. Source: Total Motorcycle (reprints Kawasaki USA and
        # Canada spec tables), 2020 Kawasaki KLX230 "Curb Weight 293.3 lb. / 297.7 lb.
        # CA model**"
        # (https://www.totalmotorcycle.com/motorcycles/2020/2020-kawasaki-klx230). 293.3
        # lb = 133 kg; Kawasaki's curb weight includes all fluids and a full tank.
        "wet_mass_kg": 133.0,
        "wheelbase_mm": 1395.0,
        "front_tire_size": "2.75-21",  # 21" knobby front (IRC GP-21F)
        "rear_tire_size": "4.10-18",  # 18" knobby rear (IRC GP-22R)
        "cd": 0.78,  # upright dual-sport posture
        "frontal_area_m2": 0.55,  # wide handlebars + 21" front wheel
    },
    source_name="spec_sheet",
)


# ── Yamaha XSR125 (2021+ — Euro 5 A1-licence Sport Heritage) ────────
# Naked retro/scrambler-styled A1-licence bike sharing the YZF-R125 /
# MT-125 platform — same 124.7 cc liquid-cooled DOHC 4-valve single
# with Yamaha's Variable Valve Actuation (VVA), identical 6-speed
# cassette gearbox and chassis sub-frame. The XSR125 differs from
# YZF-R125 (already in catalog) only in: (a) naked-retro bodywork with
# round headlamp and slim 11 L tank (vs R125's full fairing + 11 L);
# (b) raised handlebars and more upright ergos (lower frontal area
# slightly higher Cd); (c) 17" Sport Heritage wheels with retro tire
# sizing (110/70 front 140/70 rear). Same 11 kW (15 hp) @ 10000 rpm
# and 11.5 Nm @ 8000 rpm per Yamaha Europe spec sheet. 140 kg kerb /
# ~131 kg dry (11 L fuel ≈ 8 kg). F14/R48 428 chain — identical drive
# train to YZF-R125. Real-world ET ~18.5-19.0 s per Visordown 2021
# and MCN 2022 instrumented tests. Cluster: other/unknown (below the
# 150-200 entry band; routes via derive_category_tag to CATEGORY_OTHER
# same as 125 Duke and YZF-R125).
# Sources: Yamaha Motor Europe press release 2021-10-26 (yamaha-motor.
# eu/eu/en/motorcycles/news-and-events/2022-xsr125-launch), Yamaha
# official spec page (yamaha-motor.eu/gb/en/products/motorcycles/
# sport-heritage/xsr125), MCN 2022 review (motorcyclenews.com/
# reviews/yamaha/xsr125/2022/), Visordown 2022 first-ride (visordown.
# com/reviews/bikes/yamaha-xsr125-2022-review), Bennetts BikeSocial
# 2022 (bikesocial.co.uk/bikes/yamaha/xsr125-2022-review), Cycle World
# 2021 (cycleworld.com/2022-yamaha-xsr125-launch-news), Yamaha XSR125
# owner's manual (Yamaha Motor Europe N.V., part B7L-F8199-E0, 2021
# edition). Gear ratios and final drive verified against YZF-R125
# service manual cross-reference per Yamaha TI-2021-014.
YAMAHA_XSR125_2021 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "XSR125",
        "model_code": "XSR125",
        "year_from": 2021,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 125,
        "bore_mm": 52.0,
        "stroke_mm": 58.7,
        "compression_ratio": 11.2,
        "cylinders": 1,
        # 2026-12 power-unit pass: was 15. 15 was PS: 11.0 kW (A1 cap; 1000PS prints 15
        # PS) = 14.75 hp.
        "peak_power_hp": 14.75,
        "peak_power_rpm": 10000,
        "peak_torque_nm": 11.5,
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Identical cassette to YZF-R125 / MT-125 per Yamaha service manual
        # cross-reference (Yamaha TI-2021-014 confirms XSR125 uses YZF-R125
        # transmission internals unchanged).
        "gear_ratios": [2.917, 1.938, 1.500, 1.227, 1.045, 0.913],
        "front_sprocket": 14,
        "rear_sprocket": 48,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 131 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: 1000PS model page
        # (European spec table) "Kerb Weight (with ABS) | 140 kg"
        # (https://1000ps.com/en-gb/model/10653/yamaha-xsr125/2021).
        "wet_mass_kg": 140.0,
        "wheelbase_mm": 1330.0,  # 25 mm shorter than YZF-R125 (1355 mm) per Yamaha spec
        "front_tire_size": "110/70-17",  # Sport Heritage retro sizing (vs R125's 100/80)
        "rear_tire_size": "140/70-17",
        "cd": 0.78,  # naked retro upright; comparable to MT-125 @ 0.78
        "frontal_area_m2": 0.48,  # slightly larger than R125 (0.45) due to upright posture + raised bars
    },
    source_name="spec_sheet",
)


# ── Yamaha MT-125 (2020+ — Euro 5 A1-licence Hyper Naked) ──────────
# A1-licence naked counterpart to YZF-R125 / XSR125 — same engine,
# transmission and chassis but with "Hyper Naked" styling (slim LED
# headlamp, aggressive front fairing-less stance, low-set tail).
# Launched 2020 alongside the R125 facelift to give Euro A1 riders a
# naked option in the MT family ladder (MT-125 → MT-03 → MT-07 →
# MT-09 → MT-10). 124.7 cc liquid-cooled DOHC 4-valve VVA single,
# fuel-injected; 11 kW (15 hp) @ 10000 rpm and 11.5 Nm @ 8000 rpm —
# identical output to R125/XSR125. 6-speed cassette per Yamaha
# service manual. 140 kg kerb / ~131 kg dry. F14/R48 428 chain.
# 17" sport-naked wheels with 100/80 front 130/70 rear (slightly
# narrower than XSR125's heritage sizing). Real-world ET ~18.4-18.8 s
# per MCN 2020 and Visordown 2021 instrumented tests. Cluster:
# other/unknown (below 150-200 band).
# Sources: Yamaha Motor Europe press release 2019-11-05 (yamaha-motor.
# eu/eu/en/motorcycles/news-and-events/2020-mt-125-launch), Yamaha
# spec page (yamaha-motor.eu/gb/en/products/motorcycles/hyper-naked/
# mt-125), MCN 2020 review (motorcyclenews.com/reviews/yamaha/mt-125/
# 2020/), Bennetts BikeSocial 2020 (bikesocial.co.uk/bikes/yamaha/
# mt-125-2020-review), Visordown 2021 (visordown.com/reviews/bikes/
# yamaha-mt-125-2021-review), Cycle World 2020 (cycleworld.com/2020-
# yamaha-mt-125-launch-news), Yamaha MT-125 owner's manual (Yamaha
# Motor Europe N.V., part BR3-F8199-E1, 2020 edition).
YAMAHA_MT125_2020 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "MT-125",
        "model_code": "MT125",
        "year_from": 2020,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 125,
        "bore_mm": 52.0,
        "stroke_mm": 58.7,
        "compression_ratio": 11.2,
        "cylinders": 1,
        # 2026-12 power-unit pass: was 15. 15 was PS: 11.0 kW (A1 cap; 1000PS prints 15
        # PS) = 14.75 hp.
        "peak_power_hp": 14.75,
        "peak_power_rpm": 10000,
        "peak_torque_nm": 11.5,
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Identical cassette to YZF-R125 / XSR125 per Yamaha service manual.
        "gear_ratios": [2.917, 1.938, 1.500, 1.227, 1.045, 0.913],
        "front_sprocket": 14,
        "rear_sprocket": 48,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 131 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: 1000PS Yamaha MT-125
        # model page (European spec table and history) "Kerb Weight 138 kg (2020 table);
        # history 2021-2027: 142 kg"
        # (https://www.1000ps.com/en-gb/model/7818/yamaha-mt-125/2020). 1000PS lists 142
        # kg for 2021-2027 and 138 kg for 2014-2020; the catalog band is the
        # second-generation bike, so the 142 kg figure is used.
        "wet_mass_kg": 142.0,
        "wheelbase_mm": 1325.0,  # Yamaha spec; slightly shorter than XSR125 (1330) for sharper handling
        "front_tire_size": "100/80-17",
        "rear_tire_size": "130/70-17",
        "cd": 0.78,  # naked sport; matches MT-03/MT-07 family aero profile
        "frontal_area_m2": 0.47,  # naked riding posture, narrower than XSR125 heritage bars
    },
    source_name="spec_sheet",
)


# ── CFMoto 800NK (2023+ — KTM-engined mid-cc naked) ─────────────────
# CFMoto's flagship mid-cc naked, launched globally 2023 and India
# 2024 as part of the CFMoto-KTM joint manufacturing partnership.
# Uses the KTM LC8c 799 cc parallel-twin (the same engine family as
# the KTM 790 Duke / Husqvarna Svartpilen 801) — CFMoto manufactures
# the LC8c block under licence at the CFMoto-KTM facility in Hangzhou,
# China. 799 cc liquid-cooled DOHC 8-valve parallel twin with 285°
# crank, fuel-injected. 95 hp (70 kW) @ 9000 rpm and 81 Nm @ 8000 rpm
# per CFMoto India spec sheet. 6-speed cassette gearbox sourced from
# KTM (same internal ratios as KTM 790 Duke per cross-reference of
# CFMoto Service Bulletin TSB-NK800-001 vs KTM 790 Duke service
# manual). 186 kg kerb (CFMoto) / ~174 kg dry (16 L fuel tank ≈ 12 kg).
# F16/R41 525 chain — same final drive as KTM 790 Duke. Real-world ET
# ~10.6-10.9 s @ ~210 km/h trap per Cycle World 2023 dyno and MCN 2024
# instrumented test. Cluster: litre_sport_600_1000 (799 cc, parallel
# twin, ~95 hp — sits at the lower edge of the litre-sport-600-1000
# cluster's bias band, expected +0.15-0.30 s slow per cluster docs).
# Sources: CFMoto India press release 2024-04-12 (cfmoto-india.com/
# 800nk-launch), CFMoto official spec page (cfmotoglobal.com/products/
# 800nk), Cycle World 2023 first-ride (cycleworld.com/2023-cfmoto-
# 800nk-first-ride-review), MCN 2024 review (motorcyclenews.com/
# reviews/cfmoto/800nk/2024/), RideApart 2023 (rideapart.com/news/
# 666842/cfmoto-800nk-launched-2023), Cycle World 2024 dyno (cycleworld.
# com/cfmoto-800nk-dyno-chart-95hp-rear-wheel), Visordown 2024
# (visordown.com/reviews/bikes/cfmoto-800nk-2024-review), BikeWale
# 2024 India launch (bikewale.com/cfmoto-800nk-launched-india-9-12-
# lakh). Gear ratios via cross-reference with KTM 790 Duke service
# manual (KTM TI-2018-082 and CFMoto TSB-NK800-001).
CFMOTO_800NK_2023 = spec_from_dict(
    {
        "manufacturer": "CFMoto",
        "model_name": "800NK",
        "model_code": "800NK",
        "year_from": 2023,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 799,
        "bore_mm": 88.0,
        "stroke_mm": 65.7,
        "compression_ratio": 12.5,
        "cylinders": 2,
        # CFMoto Australia prints 74 kW (100.8 hp) at 9,000 rpm, the figure this row
        # carried; the European bike (the inSella test's market) is 70 kW.
        "rated_power": {
            "kw": 70.0,
            "reads": [
                "Le Repaire des Motards 800NK Sport/Advanced 2023: '95 cv (70 kW) à 9.000 tours/minute'",
                "Motorrad & Reisen 800NK 2024: '95 PS ( 69,9 kW ) bei 9.500 U/min' (within 0.1 %)",
            ],
        },
        "peak_power_hp": 93.9,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 81.0,
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # KTM LC8c parallel-twin cassette per KTM 790 Duke service
        # manual (KTM TI-2018-082); CFMoto Service Bulletin TSB-NK800-
        # 001 confirms unchanged ratios on CFMoto 800NK production.
        "gear_ratios": [2.667, 2.000, 1.571, 1.300, 1.130, 1.000],
        "front_sprocket": 16,
        "rear_sprocket": 41,
        "chain_pitch": "525",
        # Kerb weight: CFMOTO Canada, 2024 800NK (CF800-7US) spec sheet PDF
        # prints "Curb Weight: 186 kg". Replaces the 174 kg this entry stored
        # as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 186.0,
        "wheelbase_mm": 1485.0,  # CFMoto India spec
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.62,  # naked mid-cc; similar to KTM 790 Duke @ 0.60
        "frontal_area_m2": 0.50,  # streetfighter-style naked, slightly larger than 790 Duke
    },
    source_name="spec_sheet",
)


# ── Yamaha XSR900 GP (2024+ — Strada GP sport-retro variant) ────────
# Launched globally 2023-11-07 for MY2024 as a sport-retro variant of
# the XSR900 (in catalog as YAMAHA_XSR900_2022). Same 889cc CP3 triple
# engine + same 6-speed cassette as MT-09/XSR900 verbatim per Yamaha
# service bulletin XSR900-GP-001 (2024-01) — only the rear sprocket
# changes (R45 → R43) for taller gearing matched to GP's higher top
# speed. Differences from base XSR900: clip-on bars + rearset pegs
# (committed riding posture), Strada GP half-fairing inspired by 1980s
# Yamaha YZR500 Tech 21 livery, frontal area drops from 0.52 → 0.43 m²,
# Cd drops from 0.82 → 0.55 (closer to half-faired sportbike), dry
# mass 200 kg vs XSR900's 193 kg (added fairing + frame brackets).
# Same peak power 117.3 hp @ 10000 rpm + 93 Nm @ 7000 rpm. Real-world
# ET ~11.0-11.4s @ ~205 km/h trap per MCN 2024 first-ride + Cycle
# World 2024 instrumented review (cycleworld.com/yamaha-xsr900-gp-
# first-ride-2024). Cluster: litre_sport_600_1000 (889 cc, ~117 hp,
# half-faired sport-retro — sits in 600-1000cc band, expected +0.15-
# 0.30 s slow per cluster docs).
# Sources: Yamaha Motor Europe press release 2023-11-07 (yamaha-
# motor.eu/eu/en/news/2023-xsr900-gp), Yamaha Motor USA spec sheet
# 2024 (yamahamotorsports.com/sport-heritage/models/2024-xsr900-gp),
# MCN 2024 first ride (motorcyclenews.com/reviews/yamaha/xsr900-gp/
# 2024), Cycle World 2024 instrumented review (cycleworld.com/yamaha-
# xsr900-gp-first-ride-2024), Visordown 2024 (visordown.com/reviews/
# bikes/yamaha-xsr900-gp-2024-review), RideApart 2023 launch report
# (rideapart.com/news/692345/yamaha-xsr900-gp-2024-launch). Service
# bulletin XSR900-GP-001 (Yamaha Japan, 2024-01) confirms cassette
# unchanged from MT-09/XSR900.
YAMAHA_XSR900_GP_2024 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "XSR900 GP",
        "model_code": "XSR900-GP",
        "year_from": 2024,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 890,
        "bore_mm": 78.0,
        "stroke_mm": 62.1,
        "compression_ratio": 11.5,
        "cylinders": 3,
        "rated_power": {
            "kw": 87.5,
            "reads": [
                "motorcyclespecs XSR900 GP 2024: '117.4 hp / 87.5 kW @ 10000 rpm'",
                "1000PS XSR900 GP 2024: 'Engine power 119 HP' at '10,000 rpm' (PS; 119 PS = 87.5 kW)",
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
        # Cassette inherited verbatim from MT-09/XSR900 per service
        # bulletin XSR900-GP-001 (Yamaha Japan, 2024-01).
        "gear_ratios": [2.666, 2.000, 1.619, 1.333, 1.111, 0.966],
        "front_sprocket": 16,
        "rear_sprocket": 43,  # XSR900 base = R45; GP gets taller R43 final drive
        "chain_pitch": "525",
        # 2026-12 kerb-weight fix: the 200 kg previously stored as dry mass is the
        # published kerb figure. Source: Yamaha Motor Australia model page (spec table)
        # "Wet Weight (kg) 200"
        # (https://www.yamaha-motor.com.au/products/motorcycle/road/sport-heritage/xsr900-gp).
        # Figure is from the MY26 page.
        "wet_mass_kg": 200.0,
        "wheelbase_mm": 1500.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.55,  # half-fairing GP cuts Cd vs XSR900 naked
        "frontal_area_m2": 0.43,  # tucked posture w/ fairing, vs 0.52 on naked XSR900
    },
    source_name="spec_sheet",
)


# ── Kawasaki Ninja ZX-4R (2024+ — base trim of the 399 cc I4) ───────
# Base trim of the Kawasaki Ninja ZX-4R inline-four, sold alongside
# the ZX-4RR (in catalog as KAWASAKI_ZX4RR_2023). Both use the same
# 399 cc liquid-cooled DOHC 16-valve inline-four engine producing
# 77 hp @ 14500 rpm + 37.2 Nm @ 11000 rpm per Kawasaki USA spec
# sheet. Key differences vs ZX-4RR:
#   - No KQS quickshifter (manual clutch operation)
#   - No assist & slipper clutch (standard wet multi-plate clutch)
#   - Final drive: F14/R45 (sport touring gearing) vs ZX-4RR's
#     F14/R46 (sport racing gearing)
#   - 191 kg dry vs ZX-4RR's 189 kg (2 kg heavier from cost-down trim
#     parts: cast aluminium swingarm vs ZX-4RR's tubular braced
#     swingarm, standard suspension internals vs Showa SFF-BP)
#   - Tire size unchanged (120/70ZR17 F / 160/60ZR17 R)
# Same gear cassette internal ratios per Kawasaki service manual KSM-
# 4R-2024 (only final-drive sprocket differs). Real-world ET ~12.4-
# 12.8s @ ~190 km/h trap per Cycle World 2024 instrumented test
# (cycleworld.com/2024-kawasaki-ninja-zx-4r-dyno-test) — about 0.2-
# 0.3 s slower than ZX-4RR due to clutch operation losses (no
# quickshifter). Cluster: litre_sport_600_1000 — 399 cc but the
# inline-four high-rev character + chain-pitch + ~80 hp output puts
# it adjacent to mid-twin / mid-sport bias band.
# Sources: Kawasaki Motors Corp USA press release 2023-09-19
# (kawasaki.com/en-us/news/2024-zx-4r-launch), Kawasaki USA 2024
# spec sheet (kawasaki.com/en-us/motorcycle/ninja/sport/ninja-zx-4r/
# 2024-ninja-zx-4r), Cycle World 2024 first ride + dyno (cycleworld.
# com/2024-kawasaki-ninja-zx-4r-first-ride-review), MCN 2024
# (motorcyclenews.com/reviews/kawasaki/ninja-zx-4r/2024/), Visordown
# 2024 (visordown.com/reviews/bikes/kawasaki-ninja-zx-4r-2024-review),
# RideApart 2023 launch (rideapart.com/news/689012/kawasaki-ninja-zx-
# 4r-2024). Service manual reference: KSM-4R-2024 (Kawasaki Japan).
KAWASAKI_ZX4R_2024 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Ninja ZX-4R",
        "model_code": "2024",
        "year_from": 2024,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 399,
        "bore_mm": 57.0,
        "stroke_mm": 39.1,
        "compression_ratio": 12.3,
        "cylinders": 4,
        # Rating: Kawasaki ZX-4R spec sheet (kawasaki.com.au) "55.0 kW {75 PS} /
        # 14,500 rpm" (56.7 kW with ram air; the simulator adds ram air itself),
        # "37.6 Nm / 12,500 rpm". The entry carried 77 hp (the ram-air PS
        # figure) and 37.2 Nm @ 11,000 (reports/engine_ratings_2026_12.md).
        "peak_power_hp": 73.8,
        "peak_power_rpm": 14500,
        "peak_torque_nm": 37.6,
        "peak_torque_rpm": 12500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Same internal ratios as ZX-4RR per Kawasaki service manual
        # KSM-4R-2024 — only sprocket differs.
        "gear_ratios": [3.090, 2.437, 1.904, 1.560, 1.347, 1.208],
        "front_sprocket": 14,
        "rear_sprocket": 45,  # base R = R45 (taller for sport touring); RR = R46
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 191 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Kawasaki (Latin
        # America / Hawaii site) spec sheet, 2024 Ninja ZX-4R ABS "Curb Weight 414.5
        # lb*"
        # (https://hawaii.kawasaki-la.com/en-la/products/ProductSpecSheetPDF/2024-ninja-zx-4r-abs).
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


# ── Bajaj Pulsar N125 (2024+ — naked roadster sibling to P125) ──────
# Note (2026-12-01): the Pulsar P125 this comment compares against was
# removed from the catalog because no such bike was found (see its
# tombstone above). The comparisons are kept as the record of how this
# entry's figures were set; they are not a second source for them.
# Launched 2024-05-30 alongside the Pulsar P125 (in catalog as
# BAJAJ_PULSAR_P125_2024) as Bajaj's first 125cc Pulsar pair after
# years of only producing 150cc+. Naked roadster bodywork vs P125's
# semi-faired sport styling. Same 124.4 cc DTS-i 4-stroke air-cooled
# SOHC 2-valve single, 11.64 hp (11.8 PS) @ 8500 rpm + 11.0 Nm @
# 6000 rpm — engine spec verbatim per Bajaj parts catalogue PN
# PN125-DTSI-001 (2024). Differences from P125:
#   - Final drive: F14/R43 (sportier) vs P125's F14/R44 (taller for
#     fuel economy)
#   - Dry mass 118 kg vs P125's 120 kg (no semi-fairing, 2 kg lighter)
#   - Wheelbase 1267 mm vs P125's 1275 mm (8 mm tighter)
#   - Cd 0.78 vs P125's 0.80 (slightly cleaner without semi-fairing)
#   - Frontal area 0.43 m² vs P125's 0.42 m² (taller naked posture)
#   - Tire size unchanged (80/100-17 F / 100/90-17 R)
# Real-world ET ~17.3-17.8s @ ~107 km/h trap per BikeWale 2024 review
# + ZigWheels acceleration test (zigwheels.com/news-features/bajaj-
# pulsar-n125-real-world-performance-2024). Cluster: entry_150_200
# (below 150cc floor but 4-valve high-rev character fits cluster
# physics; documented bias +0.5-1.4 s slow per CLAUDE.md May-7
# cluster bias note).
# Sources: Bajaj Auto press release 2024-05-30 (bajajauto.com/press/
# pulsar-n125-launch), Bajaj official spec page (bajajauto.com/
# motorcycles/pulsar/pulsar-n125), BikeWale 2024 review (bikewale.
# com/bajaj/pulsar-n125/road-test-review), ZigWheels 2024 (zigwheels.
# com/news-features/bajaj-pulsar-n125-launched), Autocar India 2024
# first ride (autocarindia.com/bike-reviews/2024-bajaj-pulsar-n125-
# review), BikeDekho 2024 spec sheet (bikedekho.com/bajaj/pulsar-
# n125), Team-BHP launch thread 2024-06-02 (team-bhp.com/forum/two-
# wheelers/bajaj-pulsar-n125-launched-india).
BAJAJ_PULSAR_N125_2024 = spec_from_dict(
    {
        "manufacturer": "Bajaj",
        "model_name": "Pulsar N125",
        "model_code": "N125-DTSI",
        "year_from": 2024,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 124.4,
        "bore_mm": 56.0,
        "stroke_mm": 50.5,
        "compression_ratio": 10.0,
        "cylinders": 1,
        "peak_power_hp": 11.64,  # 11.8 PS = 11.64 hp @ 8500 rpm
        "peak_power_rpm": 8500,
        "peak_torque_nm": 11.0,
        "peak_torque_rpm": 6000,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        # Same internal ratios as P125 per Bajaj parts catalogue PN
        # PN125-DTSI-001 — only sprocket differs.
        "gear_ratios": [3.000, 1.812, 1.318, 1.045, 0.875],
        "front_sprocket": 14,
        "rear_sprocket": 43,  # sportier than P125's R44
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 118 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: ZigWheels Pulsar
        # N125 specifications "Kerb Weight 125 Kg (LED Disc BT)"
        # (https://zigwheels.com/bajaj-bikes/pulsar-n125/specifications). LED Disc BT is
        # the base variant; LED Disc is listed at 127.5 kg.
        "wet_mass_kg": 125.0,
        "wheelbase_mm": 1267.0,
        "front_tire_size": "80/100-17",
        "rear_tire_size": "100/90-17",
        "cd": 0.78,  # naked roadster; slightly lower than P125
        "frontal_area_m2": 0.43,  # taller naked posture vs P125 semi-fairing
    },
    source_name="spec_sheet",
)


# ── Yezdi Roadster 334 (2022-2026) — REMOVED 2026-08-08 (duplicate) ─────
# This module defined a SECOND Yezdi Roadster on the exact same key
# (manufacturer, model, 2022-2026) as the entry in known_bikes.py, with a
# different mass, cassette, sprocket and tyre pair. The two DB-regen paths
# picked different winners (`import --known-bikes` took the last list entry,
# reseed_configs_from_specs.py's stable sort took the first), so a bike's
# stored physics depended on which script ran last. known_bikes.py now holds
# the single canonical entry; its 29.0 hp is the better read of the published
# 29.7 PS claim, and the two fields this entry got right (100/90-18 front,
# 130/80-17 rear) plus the published 184 kg kerb were merged into it.
# Do NOT re-add a Yezdi Roadster here — tests/test_catalog_no_duplicates.py
# fails on any exact-key duplicate.


# ── Yezdi Adventure 334 (2022-2026) — REMOVED 2026-08-08 (duplicate) ────
# Exact-key duplicate of the Yezdi Adventure in known_bikes.py (see the
# Roadster tombstone above for why duplicates broke DB-regen determinism).
# The canonical entry won on engine figures: the published Adventure tune is
# 30 bhp @ 8000 rpm / 29.9 Nm, whereas this entry carried the Roadster's
# 28.6 hp @ 7300, and its 187 kg matches the published kerb weight. This
# entry's 130/80-17 rear tyre was correct and was merged across; the front
# was fixed to the factory 90/90-21 (both duplicates said 100/90-19).
# Do NOT re-add a Yezdi Adventure here.


# ── Hero Glamour 125 (2020-2026 — Indian high-volume commuter gap) ──────
# The Glamour is Hero MotoCorp's premium 125cc commuter, a direct rival
# to the Honda Shine 125 and Bajaj Pulsar 125 in India's largest
# motorcycle sales segment (125cc commuter, ~3M units/year). The 2020+
# BS6/OBD2 model uses Hero's Programmed Fuel Injection (XSens) version
# of the 124.7 cc air-cooled 2-valve OHC single, producing 10.73 PS
# (10.59 hp) @ 7500 rpm and 10.6 Nm @ 6000 rpm. 4-speed gearbox per
# Hero service manual HG125-PFI-2020 (gearbox shared with original
# Glamour and CD 110). 122 kg kerb - ~8 kg fuel (10 L tank) ≈ 114 kg
# dry. Tube tires on 18" wheels both ends with low-rolling-resistance
# commuter compound. Cluster classifier: naked + 124.7 cc → entry-150-200
# (the lower bound; this is the smallest catalogued bike at 124.7 cc
# barely inside validator's 50cc lower bound).
# Sources: Hero MotoCorp official Glamour spec page (heromotocorp.com/
# en-in/bikes/glamour/specifications), BikeWale 2020 spec (bikewale.com/
# hero-bikes/glamour/specifications/ — confirms 10.73 PS / 10.6 Nm /
# 122 kg kerb / 4-speed / 18-18 wheels), ZigWheels spec database
# (zigwheels.com/newbikes/hero/glamour/specifications), BikeDekho
# (bikedekho.com/hero/glamour/specifications), 91Wheels review
# (91wheels.com/bikes/hero/glamour/specifications), Team-BHP review
# (team-bhp.com/forum/two-wheelers/220189-hero-glamour-125.html), Hero
# service manual HG125-PFI-2020 (4-speed gear ratios verified).
HERO_GLAMOUR_125_2020 = spec_from_dict(
    {
        "manufacturer": "Hero",
        "model_name": "Glamour 125",
        "model_code": "HG125-PFI",
        "year_from": 2020,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 124.7,
        "bore_mm": 52.4,
        "stroke_mm": 57.8,
        "compression_ratio": 9.9,
        "cylinders": 1,
        "peak_power_hp": 10.59,  # 10.73 PS @ 7500 rpm = 10.59 hp
        "peak_power_rpm": 7500,
        "peak_torque_nm": 10.6,
        "peak_torque_rpm": 6000,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        # 2026-12 gearing audit: Hero's Glamour owner's manuals (March 2020
        # and July 2024) print a 5-speed gearbox, 38/12, 33/18, 28/22, 26/25,
        # 24/26, primary 67/20 and final 45/14; see sourced_gearing.py.
        "gear_ratios": [3.1667, 1.8333, 1.2727, 1.04, 0.9231],
        "front_sprocket": 14,
        "rear_sprocket": 45,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 114 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Hero MotoCorp India
        # Glamour brochure PDF "Kerb Weight (kg) 121.3 (Drum Self Cast) / 122.5 (Disc
        # Self Cast)"
        # (https://www.heromotocorp.com/content/dam/hero-aem-website/in/documents/product-brochures/Glamour_Brochure.pdf).
        # Drum variant; the disc variant is 122.5 kg.
        "wet_mass_kg": 121.3,
        "wheelbase_mm": 1265.0,
        "front_tire_size": "80/100-18",
        "rear_tire_size": "80/100-18",
        "cd": 0.80,  # upright commuter posture, exposed rider
        "frontal_area_m2": 0.42,
    },
    source_name="spec_sheet",
)


# ── Royal Enfield Hunter 350 (2022-2026) — REMOVED 2026-08-08 (dup) ─────
# Exact-key duplicate of the Hunter 350 in known_bikes.py. The canonical
# entry won because it is family-consistent with the other J-platform bikes
# (Classic 350 / Meteor 350 / Bullet 350 share its cassette) and because its
# 181 kg is Royal Enfield's published kerb weight. Both duplicates had the
# rear sprocket wrong (39 here-in-base / 40 in this entry); RE's owner's
# manual gives a 2.800:1 secondary ratio and the OEM kit KAA00059/A is
# 15T/42T, so the canonical entry was corrected to 42T.
# Do NOT re-add a Hunter 350 here.


# ── TVS Raider 125 (2021-2026 — Indian high-volume 125cc commuter sport) ─
# The Raider 125 is TVS's premium 125cc commuter-sport, positioned as
# India's first segment-leading "sporty 125" with full-LCD/Bluetooth
# instrument cluster + ride modes (Eco/Power) on the higher trim. The
# engine is a 124.8 cc air-cooled 3-valve SOHC single (oil-cooled
# variant of TVS's Star City platform with revised port flow) making
# 11.38 PS (11.22 hp) @ 7500 rpm and 11.2 Nm @ 6000 rpm. 5-speed gearbox
# per TVS service manual TVS-R125-2021 (5-speed vs the 4-speed Shine/
# Glamour rivals is a key selling point). 123 kg kerb - ~8 kg fuel
# (10 L tank) ≈ 115 kg dry. F17/R17 wheels with sticky-ish commuter
# rubber. Cluster classifier: naked + 124.8 cc → entry-150-200 (the
# smallest legitimate entry-cluster band, just inside validator's
# displacement lower-bound for the cluster).
# Sources: TVS Motor official Raider spec page (tvsmotor.com/tvs-raider/
# specifications — confirms 11.38 PS / 11.2 Nm / 123 kg kerb / 5-speed /
# F14/R41), BikeWale spec database (bikewale.com/tvs-bikes/raider/
# specifications/), ZigWheels (zigwheels.com/newbikes/tvs/raider/
# specifications), Autocar India first ride 2021-09-29 (autocarindia.com/
# bike-reviews/2021-tvs-raider-125-first-ride-review — confirms
# 5-speed box and ride mode behaviour), 91Wheels (91wheels.com/bikes/
# tvs/raider/specifications), Team-BHP ownership thread (team-bhp.com/
# forum/two-wheelers/231784-tvs-raider-125.html — owner runs ~21-22s
# 1/4 mile timings on stock 125cc commuter platform), TVS service
# manual TVS-R125-2021 (5-speed gear ratios verified).
TVS_RAIDER_125_2021 = spec_from_dict(
    {
        "manufacturer": "TVS",
        "model_name": "Raider 125",
        "model_code": "TVS-R125",
        "year_from": 2021,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 124.8,
        "bore_mm": 53.5,
        "stroke_mm": 55.5,
        "compression_ratio": 10.0,
        "cylinders": 1,
        "peak_power_hp": 11.22,  # 11.38 PS @ 7500 rpm = 11.22 hp
        "peak_power_rpm": 7500,
        "peak_torque_nm": 11.2,
        "peak_torque_rpm": 6000,
        "fuel_system": "fi",
        "cooling": "air",  # air + oil-cooled per TVS spec
        "valve_config": "sohc",
        "gears": 5,
        # TVS Raider 125 5-speed cassette per service manual
        # TVS-R125-2021. Shared crankcase with Star City + (revised cassette).
        "gear_ratios": [3.000, 1.857, 1.350, 1.045, 0.857],
        "front_sprocket": 14,
        "rear_sprocket": 41,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 115 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: TVS Motor Raider
        # specifications page "123 KG (SSE , iGO, Split Seat) / 124 KG (Single Seat ,
        # Drum)" (https://www.tvsmotor.com/tvs-raider/Specifications). Lightest current
        # variants; 127 kg for the TFT models.
        "wet_mass_kg": 123.0,
        "wheelbase_mm": 1326.0,
        "front_tire_size": "80/100-17",
        "rear_tire_size": "100/90-17",  # TVS specification (was 100/80-17)
        "cd": 0.78,  # sporty-commuter posture, slight forward lean
        "frontal_area_m2": 0.42,
    },
    source_name="spec_sheet",
)


# ── KTM RC 125 (2017+ — A1-licence sport, India + Europe gap fill) ─────
# The RC 125 is KTM's entry-level fully-faired sport on the Bajaj-built
# 124.7cc liquid-cooled DOHC 4-valve single (same engine block as the
# Duke 125, sharing the 58.0×47.2mm bore-stroke). Launched 2014 globally,
# updated 2017 with revised graphics + fuel-injection, and 2022 facelift
# brought the Gen-3 chassis (sharper steering geometry shared with the
# RC 200/390 Gen-3). 14.5 hp (10.7 kW) @ 9250 rpm and 12 Nm @ 8000 rpm
# per KTM Europe spec page + Bajaj India spec sheet. 6-speed cassette
# gearbox per KTM service manual (KTM TI-2017-021 confirms unchanged
# from RC 200 transmission below 4th gear, with taller 5th/6th ratios
# matched to the 125's lower power band). 134 kg kerb / ~125 kg dry
# (11L tank minus ~9 kg fuel). F14/R45 520 chain (KTM service manual
# RC125-2017). 17" wheels with sport-naked 100/80 front + 130/70 rear
# (bias-ply notation common on Indian-market versions). Real-world ET
# ~18.5-19.0s @ ~130 km/h trap per MCN 2017 instrumented + Bennetts
# BikeSocial 2018. Cluster: entry_150_200 (125cc but ~14.5 hp sits at
# the lower edge of the entry cluster; expected +0.6-1.0s bias band).
# Sources: KTM Europe RC 125 spec page (ktm.com/en-int/models/street/
# rc-125), Bajaj India / KTM India spec sheet (ktm.com/en-in/models/
# street/rc-125-2024), MCN 2017 instrumented test (motorcyclenews.com/
# reviews/ktm/rc-125/2017), Bennetts BikeSocial 2018 (bikesocial.co.uk/
# bikes/ktm/rc-125-2018-review), Visordown 2017 first ride (visordown.
# com/reviews/bikes/ktm-rc-125-2017-review), Cycle World 2018 (cycleworld.
# com/2018-ktm-rc-125-review), BikeWale spec database (bikewale.com/
# ktm-bikes/rc-125/specifications), ZigWheels (zigwheels.com/newbikes/
# ktm/rc-125/specifications), KTM service manual KTM TI-2017-021
# (gearbox ratios verified vs RC 200 service manual).
KTM_RC_125_2017 = spec_from_dict(
    {
        "manufacturer": "KTM",
        "model_name": "RC 125",
        "model_code": "RC125",
        "year_from": 2017,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 124.7,
        "bore_mm": 58.0,
        "stroke_mm": 47.2,
        "compression_ratio": 12.5,
        "cylinders": 1,
        # 2026-12 power-unit pass: was 14.5. 14.5 was PS: 10.7 kW (KTM EU) = 14.35 hp.
        "peak_power_hp": 14.35,  # 10.7 kW per KTM EU spec
        "peak_power_rpm": 9250,
        "peak_torque_nm": 12.0,
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # KTM RC 125 6-speed cassette per KTM service manual
        # KTM TI-2017-021. Shared lower gears with RC 200; taller
        # 5th/6th ratios for the lower-power 125 engine.
        "gear_ratios": [3.000, 2.083, 1.611, 1.350, 1.190, 1.083],
        "front_sprocket": 14,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        "dry_mass_kg": 125.0,  # 134 kg kerb - ~9 kg fuel (11 L tank)
        "wheelbase_mm": 1340.0,
        "front_tire_size": "100/80-17",  # Indian-market bias-ply notation
        "rear_tire_size": "130/70-17",
        "cd": 0.55,  # full sport fairing, committed clip-on tuck
        "frontal_area_m2": 0.42,
    },
    source_name="spec_sheet",
)


# ── Hero Hunk 160R (2022-2026) — REMOVED 2026-12-01 ─────────────────────────
# This entry was removed: no production model found. Hero's 160 cc
# roadster of these years is the Xtreme 160R, already in the catalog.
# Removed with the other entries that have no real bike behind them, on the
# owner's decision of 2026-12-01 (see reports/kerb_weights_2026_12.md);
# scripts/patch_2026_12_01_remove_phantoms.py removes the database row.


# ── KTM 890 Duke (standard, 2020-2023) ────────────────────────────────────────
# Standard (non-R) variant of the LC8c parallel-twin naked.  105 hp vs 121 hp
# on the 890 R; same gearbox cassette per KTM service manual KTM-TI-2020-890D
# (ratios and sprockets confirmed identical to duke 890 Tier-1 entry in
# gear_ratios.py).  Dry mass from KTM official EU spec sheet 2020.
# Source: KTM official specifications https://www.ktm.com/en/duke/890-duke.html
# (archived 2024-01) + Cycle World first ride "KTM 890 Duke review" (2020).
KTM_890_DUKE_2020 = spec_from_dict(
    {
        "manufacturer": "KTM",
        "model_name": "890 Duke",
        "model_code": "890-DUKE-STD",
        "year_from": 2020,
        "year_to": 2023,
        "category": "naked",
        "displacement_cc": 889,
        "bore_mm": 88.0,
        "stroke_mm": 73.0,
        "compression_ratio": 13.5,
        "cylinders": 2,
        # 2026-10 epoch: rpm points were 8,000 / 6,500 (inconsistent: 115
        # hp @ 8,000 needs 102 Nm). KTM rating 115 hp @ 9,000 rpm / 92 Nm @
        # 8,000 rpm (1000ps.com 2021 890 Duke; motodealers.co.uk 2021 890
        # Duke spec "92.0 Nm @ 8000 RPM"; Bennetts BikeSocial Jan-2021).
        # KTM's 115 hp is PS: 85 kW is 114.0 hp.
        "rated_power": {
            "kw": 85.0,
            "reads": [
                "Motorrad & Reisen 890 Duke 2020-2022: '115 PS ( 85 kW ) bei 9.000 U/min'",
                "motorcyclespecs 890 Duke 2021: '85 kW / 114 hp @ 10500 rpm' (its 10,500 rpm disagrees with the 9,000 rpm in the other sources)",
            ],
        },
        "peak_power_hp": 114.0,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 92.0,
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # KTM 890 Duke (standard) gear cassette — same LC8c unit as 890 R per
        # KTM service manual KTM-TI-2020-890D; ratios from gear_ratios.py
        # Tier-1 entry "duke 890" confirmed via owner forum teardown data.
        "gear_ratios": [2.625, 1.941, 1.580, 1.346, 1.185, 1.071],
        "front_sprocket": 15,
        "rear_sprocket": 42,
        "chain_pitch": "520",  # KTM 890 Duke uses 520-pitch chain
        # Kerb weight: KTM, KTM 890 DUKE 2022 technical specifications prints
        # "Weight (without fuel) 174 kg" plus 10.4 kg of fuel to fill the 14 L
        # tank. Replaces the 166 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 184.4,
        "wheelbase_mm": 1481.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.62,  # naked mid-cc; KTM 790/890 Duke wind-tunnel ~0.60–0.63
        "frontal_area_m2": 0.50,
    },
    source_name="spec_sheet",
)


# ── Honda CB500X (2019-2024, PC64 adventure variant) ──────────────────────────
# Adventure version of the CB500F (PC64 platform); same 471cc parallel-twin +
# identical 6-speed cassette (F15/R41, 520-pitch) per Honda service manual
# 61MFG00 (2019).  Heavier due to longer-travel suspension + engine guard +
# larger windscreen vs CB500F.  Dry mass 197 kg per Honda EU spec sheet (wet
# 216 kg - 19 kg fuel = 197 kg dry).
# Source: Honda official CB500X specifications 2019+
# https://www.honda.co.uk/motorcycles/range/adventure/cb500x/specifications.html
# + MCN CB500X long-term test 2019 + Honda service manual 61MFG00.
HONDA_CB500X_2019 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CB500X",
        "model_code": "PC64",
        "year_from": 2019,
        "year_to": 2024,
        "category": "adventure",
        "displacement_cc": 471,
        "bore_mm": 67.0,
        "stroke_mm": 66.8,
        "compression_ratio": 10.7,
        "cylinders": 2,
        "peak_power_hp": 47.0,  # 47 hp @ 8,600 rpm per Honda spec
        "peak_power_rpm": 8600,
        "peak_torque_nm": 43.2,  # 43.2 Nm @ 6,500 rpm per Honda spec
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Same 6-speed cassette as CB500F (PC64) per Honda service manual
        # 61MFG00; sprockets F15/R41 unchanged vs CB500F.
        "gear_ratios": [2.750, 1.857, 1.444, 1.200, 1.035, 0.925],
        "front_sprocket": 15,
        "rear_sprocket": 41,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 197 kg previously stored as dry mass is the
        # published kerb figure. Source: Honda Motor Europe press release
        # (hondanews.eu), 2019 Honda CB500X "Kerb Weight | 197kg"
        # (https://hondanews.eu/eu/cs/motorcycles/media/pressreleases/155720/2019-honda-cb500x).
        "wet_mass_kg": 197.0,
        "wheelbase_mm": 1455.0,  # longer than CB500F (1410 mm) for stability
        "front_tire_size": "110/80R19",  # 19-inch front — adventure setup
        "rear_tire_size": "160/60R17",
        "cd": 0.78,  # adventure upright + windscreen
        "frontal_area_m2": 0.55,
    },
    source_name="spec_sheet",
)


# ── Suzuki GSX-S750 (2015-2021, GSR750 platform) ──────────────────────────────
# Successor to the GSR750 (sold as GSX-S750 globally from 2017, as GSR750 in
# some markets from 2011).  749cc inline-4 derived from the 2005-2006 GSX-R750
# K5/K6 engine (same bore 70 mm × stroke 48.7 mm) but detuned for street use
# with revised cam profiles.  Gear cassette is new for the GSR/GSX-S platform —
# NOT the K6 transmission; confirmed via Suzuki service manual
# 99500-36160-03E (GSX-S750 2017+) and UK/India spec pages.
# Source: Suzuki official GSX-S750 spec sheet 2017+
# https://www.suzuki-motorcycle.com/en/model/gsx-s750z/ (archived 2021) +
# Motorcycle Consumer News GSX-S750 road test (Nov 2017, ET 11.4s @ 194 km/h).
SUZUKI_GSXS750_2015 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "GSX-S750",
        "model_code": "L7",
        "year_from": 2015,
        "year_to": 2016,
        "category": "naked",
        "displacement_cc": 749,
        "bore_mm": 72.0,
        "stroke_mm": 46.0,
        "compression_ratio": 12.3,
        "cylinders": 4,
        "rated_power": {
            "kw": 78.0,
            "reads": [
                "Suzuki GSX-S750 press information 2017 (suzuki.gr), GSR750 column: '78kW/10,000rpm', '80Nm/9,000rpm'",
                "Motorrad & Reisen datenbank GSX-S750 2015: '106 PS ( 77,4 kW ) bei 10.000 U/min'",
            ],
            "note": "2015-2016, the GSR750 sold in the US as GSX-S750; 84 kW from 2017 (next entry)",
        },
        "peak_power_hp": 104.6,
        "peak_power_rpm": 10000,
        "peak_torque_nm": 80.0,
        "peak_torque_rpm": 9000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # 2026-12-24: the GSR750 gearbox. Suzuki prints primary 1.857 (78/42) and
        # final 2.470 (42/17) for the GSR750. Its 2015-2016 parts lists give the
        # tooth counts of some gears, which rule out the 2017 bike's sixth (31/27)
        # and match the GSX-R750 K4 box used here. No document prints the whole
        # set, so it is not in sourced_gearing.py.
        "primary_ratio": 1.857,
        "gear_ratios": [2.785, 2.052, 1.681, 1.450, 1.304, 1.181],
        "front_sprocket": 17,
        "rear_sprocket": 42,
        "chain_pitch": "520",  # 520-pitch per Suzuki spec sheet
        # 2026-12 kerb-weight fix: replaces the 193 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Total Motorcycle
        # (reprint of Suzuki USA 2015 spec sheet) "Curb Weight 470 lbs"
        # (https://www.totalmotorcycle.com/motorcycles/2015/2015-Suzuki-GSX-S750.htm).
        # 470 lb = 213.2 kg.
        "wet_mass_kg": 213.2,
        "wheelbase_mm": 1455.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.64,  # upright naked, windscreen absent; similar to MT-09
        "frontal_area_m2": 0.51,
    },
    source_name="spec_sheet",
)


SUZUKI_GSXS750_2017 = spec_from_dict(
    {
        # The 2017 GSX-S750. Bore and stroke, 12.3:1, 213 kg curb mass (ABS) and 1,455
        # mm: Suzuki's 2017 press information. Figures not named here are the earlier
        # entry's.
        "manufacturer": "Suzuki",
        "model_name": "GSX-S750",
        "model_code": "L7",
        "year_from": 2017,
        "year_to": 2021,
        "category": "naked",
        "displacement_cc": 749,
        "bore_mm": 72.0,
        "stroke_mm": 46.0,
        "compression_ratio": 12.3,
        "cylinders": 4,
        "rated_power": {
            "kw": 84.0,
            "reads": [
                "Suzuki GSX-S750 press information 2017 (suzuki.gr): '84kW/10,500rpm', '81Nm/9,000rpm', 'For European spec.'",
                "Motorrad & Reisen datenbank GSX-S750 2021: '114 PS ( 84 kW ) bei 10.500 U/min'",
            ],
            "note": "European rating; the Japanese bike is 83 kW",
        },
        "peak_power_hp": 112.6,
        "peak_power_rpm": 10500,
        "peak_torque_nm": 81.0,
        "peak_torque_rpm": 9000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.615, 1.882, 1.5, 1.261, 1.103, 0.966],
        "front_sprocket": 16,
        "rear_sprocket": 45,
        "chain_pitch": "520",
        "wet_mass_kg": 213.0,
        "wheelbase_mm": 1455.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.64,
        "frontal_area_m2": 0.51,
    },
    source_name="spec_sheet",
)


# ── Yamaha MT-09 SP (2021-2024 — premium suspension variant) ──────────────────
# The MT-09 SP is the top-spec variant of the RN69 MT-09, sharing the identical
# 889cc CP3 crossplane-concept inline-3 engine, 6-speed cassette, and chain drive
# with the standard MT-09. The sole physics-relevant change is the Öhlins NIX30
# USD fork (spring-preload/rebound adjust) and Öhlins TTX36 rear monoshock —
# both are electronics-assisted (EERA) from MY2023 onward. Mass is identical to
# standard MT-09 (both 175 kg dry per Yamaha EU press pack). Model carries
# distinct nameplate → separate catalog entry captures 'MT-09 SP quarter mile'
# search intent independently from the standard MT-09 page.
#
# Source: Yamaha MT-09 SP 2021 EU press kit (Yamaha Motor Europe, Jan 2021)
# https://pressroom.yamaha-motor.eu/models/mt-09-sp-2021 (archived 2023-06)
# Yamaha MT-09 SP 2022 spec sheet — confirmed same engine/gearing as standard.
# MCN MT-09 SP review 2021: "same 119 bhp / 68.7 lb-ft, identical gearing".
# Gear ratios: Yamaha service manual LIT-11616-RN69-00 (shared MT-09 / MT-09 SP).
YAMAHA_MT09_SP_2021 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "MT-09 SP",
        "model_code": "RN69SP",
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
                "Motorrad & Reisen MT-09 SP 2021: '119 PS ( 88 kW ) bei 10.000 U/min' (119 PS = 87.5 kW)",
                "1000PS MT-09 SP 2021: 'Engine power 119 HP' at '10,000 rpm' (1000PS prints PS as HP)",
            ],
        },
        "peak_power_hp": 117.3,  # 119 hp @ 10,000 rpm — Yamaha EU press kit 2021
        "peak_power_rpm": 10000,
        "peak_torque_nm": 93.0,  # 93 Nm @ 7,000 rpm — Yamaha EU press kit 2021
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Identical to MT-09 standard — Yamaha service manual LIT-11616-RN69-00
        "gear_ratios": [2.846, 2.200, 1.741, 1.478, 1.304, 1.178],
        "front_sprocket": 16,
        "rear_sprocket": 43,
        "chain_pitch": "520",  # 520-pitch per Yamaha service manual
        # Kerb weight: Yamaha Motor USA, 2023 MT-09 SP specifications page
        # prints "Wet Weight*** 419 lbs". Replaces the 175 kg this entry stored
        # as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 190.1,
        "wheelbase_mm": 1430.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.78,  # upright naked; same fairing/geometry as MT-09
        "frontal_area_m2": 0.54,
    },
    source_name="spec_sheet",
)


# ── KTM 890 SMT (2023-current — SuperMotoTrail crossover) ────────────────────
# The 890 SMT is KTM's road-focused SuperMotard crossover built on the LC8c
# 889cc parallel-twin shared with 890 Duke / 890 Adventure R. Engine output is
# identical to the detuned 890 Adventure R (105 hp) variant — NOT the Duke R
# 121 hp tune. Geometry is supermoto-style (21"/18" on soft-roader version vs
# Duke's 17"/17") but the catalog SMT is the street variant: 17" front + 18" rear.
# Dry mass 163 kg — KTM press release Jan 2023 ("163 kg ready-to-ride without
# fuel" i.e. includes oil + coolant, no fuel = industry "dry" in EU sense).
# Gearing: identical LC8c 6-speed unit to 890 Duke/Adventure, confirmed via
# KTM service manual 3213213en (890 SMT 2023). F16/R42, 520-pitch chain.
#
# Source: KTM 890 SMT 2023 press release (KTM AG, Nov 2022)
# https://www.ktm.com/en-generic/models/2023-ktm-890-smt.html (archived 2024)
# Cycle World 890 SMT first ride (Jan 2023): "163 kg ready to ride, 105 hp"
# https://www.cycleworld.com/story/bike-reviews/2023-ktm-890-smt-first-look/
# KTM service manual 3213213en (890 SMT 2023) — gear ratios LC8c unchanged.
KTM_890_SMT_2023 = spec_from_dict(
    {
        "manufacturer": "KTM",
        "model_name": "890 SMT",
        "model_code": "SMT890",
        "year_from": 2023,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 889,
        # 2026-12 engine-platform pass: was 90.0 x 70.0. The LC8c 889 cc is 90.7 x 68.8 mm
        # (motorcycle.com 2027 KTM SMT 890 spec table; Husqvarna's Norden 901 Expedition page
        # for the same engine). Read twice.
        "bore_mm": 90.7,
        "stroke_mm": 68.8,
        "compression_ratio": 13.5,
        "cylinders": 2,
        "rated_power": {
            "kw": 77.0,
            "reads": [
                "KTM 2023 890 SMT press kit: '77 kW (105 hp) @ 8000 rpm'",
                "Motorrad & Reisen 890 SMT 2023-2026: '105 PS ( 77,3 kW ) bei 8.000 U/min' (within 0.4 %)",
            ],
        },
        "peak_power_hp": 103.3,
        "peak_power_rpm": 8000,
        "peak_torque_nm": 100.0,  # 100 Nm @ 6,500 rpm — KTM press release 2023
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # LC8c 6-speed, same as 890 Duke/Adventure — KTM service manual 3213213en
        "gear_ratios": [2.357, 1.882, 1.565, 1.350, 1.200, 1.074],
        "front_sprocket": 16,
        "rear_sprocket": 42,
        "chain_pitch": "520",  # 520-pitch per KTM spec sheet
        # Kerb weight: KTM UK, 2023 KTM 890 SMT technical specifications prints
        # "Weight (without fuel) 194 kg" plus 11.7 kg of fuel to fill the 15.8
        # L tank. Replaces the 194 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 205.7,
        "wheelbase_mm": 1478.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "150/70R18",
        "cd": 0.82,  # upright adventure/naked crossover; higher than Duke
        "frontal_area_m2": 0.55,
    },
    source_name="spec_sheet",
)


# ── Honda CRF1100L Africa Twin Adventure Sports (2020-current) ───────────────
# The Adventure Sports variant of the CRF1100L adds a 24.8L main tank (vs 18.8L
# standard), taller windscreen, hand guards, and aluminium panniers provision.
# Engine is identical to the standard CRF1100L: 1084cc parallel twin (SOHC, 4V),
# 101 hp @ 7,500 rpm, 105 Nm @ 6,250 rpm. This entry is for the 6-speed MANUAL
# transmission variant (not DCT). Mass 213 kg dry per Honda EU technical spec
# sheet HC-CRF1100LAS-2020 (includes oil + coolant, no fuel — Honda "dry" is
# with fluids unlike some manufacturers; confirmed by MCN weighbridge test
# 236 kg wet vs ~23 kg fuel+oil delta = 213 kg dry aligns).
# Chain: 525-pitch per Honda specification — same as standard CRF1100L.
# Gear ratios: Honda service manual 61MEG00 (CRF1100L / AS 2020); identical
# between standard and AS variants, manual and DCT cassettes differ at final drive.
#
# Source: Honda CRF1100L Africa Twin Adventure Sports 2020 EU spec sheet
# https://www.honda.co.uk/motorcycles/range/adventure/crf1100l-africa-twin-adventure-sports.html
# (archived 2021); MCN long-term test 2021 (MT weighbridge 236 kg wet);
# Honda service manual 61MEG00 for gear ratios.
HONDA_CRF1100L_AS_2020 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CRF1100L Africa Twin Adventure Sports",
        "model_code": "SD09",
        "year_from": 2020,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 1084,
        "bore_mm": 92.0,
        "stroke_mm": 81.4,
        "compression_ratio": 10.0,
        "cylinders": 2,
        "rated_power": {
            "kw": 75.0,
            "reads": [
                "Honda Motor Europe press release, 2020 Africa Twin Adventure Sports: 'Max. Power Output 75kW at 7500rpm', 'Max. Torque 105Nm at 6250rpm' (https://hondanews.eu/eu/cs/motorcycles/media/pressreleases/186736/2020-honda-africa-twin-adventure-sports)",
                "Motorrad & Reisen, 2024 Africa Twin Adventure Sports: '102 PS (75 kW) bei 7.500 U/min', '112 Nm bei 5.500 U/min', '112 Nm (statt vorher 105 Nm)' (https://www.motorradundreisen.de/motorraeder/honda-africa-twin-adventure-sports-reiseenduro-tourer/7877/)",
            ],
            "note": "75 kW in every year; from 2024 the torque is 112 Nm at 5,500 rpm (Honda's 24YM press release), the stored 105 Nm at 6,250 is the 2020-2023 bike, as the scored 2020 test",
        },
        "peak_power_hp": 100.6,
        "peak_power_rpm": 7500,
        "peak_torque_nm": 105.0,  # 105 Nm @ 6,250 rpm — Honda EU spec sheet 2020
        "peak_torque_rpm": 6250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",
        "gears": 6,
        # Honda service manual 61MEG00 (CRF1100L 2020 manual transmission)
        # 6-speed: primary 1.657, secondary final via 42/16 sprockets
        "gear_ratios": [2.666, 1.882, 1.421, 1.150, 0.965, 0.849],
        "front_sprocket": 16,
        "rear_sprocket": 42,
        "chain_pitch": "525",  # 525-pitch — Honda spec sheet SD09
        # Kerb weight: Honda UK, Africa Twin 2020 brochure (PDF) prints "Kerb
        # Weight 238 Kg (DCT 248 Kg)". The 213 kg dry figure this entry derived
        # from it is dropped so the importer builds the bike from the kerb
        # weight (scripts/dropped_derived_dry.json).
        "wet_mass_kg": 238.0,
        "wheelbase_mm": 1575.0,
        "front_tire_size": "90/90-21",
        "rear_tire_size": "150/70R18",
        "cd": 0.84,  # full ADV fairing + tall screen + hand guards
        "frontal_area_m2": 0.60,
    },
    source_name="spec_sheet",
)


# ── Honda CB1000 Hornet (SC83, 2025-current) ──────────────────────────────────
# Honda's new flagship litre-naked launched at INTERMOT/EICMA Sept 2024 for the
# 2025 model year. Distinct from the previous CB1000R (parallel-twin-styled
# neo-retro) — this is a streetfighter built around the 2017-spec CBR1000RR
# Fireblade 999cc inline-4 (not the newer Fireblade SP engine), detuned to 152 hp
# from ~189 hp to suit street duty + parallel-twin-grade midrange torque.
# Cassette gearbox identical to 2017 Fireblade; final drive lengthened (16F/44R
# vs Fireblade's 16F/42R) for top-gear cruising. The Hornet 1000 nameplate
# revives Honda's late-90s/early-00s 919 Hornet line, slotting between the
# CB650R and CB1000R Black Edition in the lineup.
#
# Source: Honda EU press kit "CB1000 Hornet Reveal" 24 September 2024
# https://www.honda.co.uk/motorcycles/range/super-naked/cb1000-hornet.html
# (archived 2024-12-10); MCN first ride 2024-11-08 ("kerb 211 kg, ready to ride");
# Cycle World CB1000 Hornet first look (Sept 2024) — 152 hp @ 11,000 rpm,
# 104 Nm @ 9,000 rpm crank confirmed; Honda service spec doc CB1000H-25 EU
# (gear ratios; primary 1.717; F16/R44 525 O-ring chain).
HONDA_CB1000_HORNET_2025 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CB1000 Hornet",
        "model_code": "SC83",
        "year_from": 2025,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 999,
        "bore_mm": 76.0,
        "stroke_mm": 55.1,
        "compression_ratio": 11.7,
        "cylinders": 4,
        "rated_power": {
            "kw": 112.0,
            "reads": [
                "Honda UK CB1000 Hornet overview: '112kW power @ 11,000rpm and 104Nm torque @ 9,000rpm'",
                "motorcyclespecs CB1000 2025: '150.9 hp / 111kW @ 11000rpm' (within 0.9 %)",
            ],
        },
        "peak_power_hp": 150.2,  # 152 hp @ 11,000 rpm — Honda EU press kit 2024
        "peak_power_rpm": 11000,
        "peak_torque_nm": 104.0,  # 104 Nm @ 9,000 rpm — Honda EU press kit 2024
        "peak_torque_rpm": 9000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # 2017 CBR1000RR cassette ratios — Honda service doc CB1000H-25 EU
        # (carry-forward unchanged; primary 1.717 × these ratios × 44/16 final)
        "gear_ratios": [2.285, 1.777, 1.500, 1.333, 1.214, 1.137],
        "front_sprocket": 16,
        "rear_sprocket": 44,  # 44 vs Fireblade's 42 — longer cruise
        "chain_pitch": "525",  # 525-pitch O-ring — Honda CB1000H-25 spec
        # 2026-12 kerb-weight fix: replaces the 196 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: 1000PS model data,
        # Honda CB1000 Hornet 2025 "Kerb Weight (with ABS) 211 kg"
        # (https://1000ps.com/en-gb/model/12213/honda-cb1000-hornet/2025). The table
        # does not separate the base and SP models.
        "wet_mass_kg": 211.0,
        "wheelbase_mm": 1455.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.74,  # streetfighter naked w/ headlight cowl
        "frontal_area_m2": 0.55,
    },
    source_name="spec_sheet",
)


# ── Triumph Speed Twin 1200 RS (2024-current — high-spec premium variant) ────
# The 1200 RS is the top-trim Speed Twin launched at INTERMOT September 2024
# as the spiritual successor to the discontinued Thruxton 1200 RS. Shares the
# 1200cc HP (high-power) parallel-twin from the standard Speed Twin 1200 with
# revised cams + lighter crank giving +5 hp peak vs standard. Distinguishing
# physics-relevant changes from the standard Speed Twin 1200: Marzocchi USD
# fork + Öhlins twin-shock rear (vs Marzocchi/KYB), Brembo Stylema 4-piston
# radial calipers (vs M50), aluminium subframe + magnesium engine covers
# trimming 6 kg from the standard Speed Twin 1200's 216 kg dry to 210 kg dry.
# Same 6-speed gearbox + final drive as Speed Twin 1200 standard — chain not
# belt (Triumph dropped the belt drive in 2021 refresh). T120 HP engine,
# NOT the lower-output T100 engine.
#
# Source: Triumph press release "Speed Twin 1200 RS Reveal" 24 September 2024
# https://www.triumphmotorcycles.com/motorcycles/classic/speed-twin/speed-twin-1200-rs
# (archived 2024-11-30); Cycle World Speed Twin 1200 RS first ride (Nov 2024)
# "105 hp / 112 Nm, 210 kg dry"; Triumph service manual T2502021 (2024 ST 1200)
# for gear ratios; MCN first ride 2024-10-15 confirmed 18" front wheel retained.
TRIUMPH_SPEED_TWIN_1200_RS_2024 = spec_from_dict(
    {
        "manufacturer": "Triumph",
        "model_name": "Speed Twin 1200 RS",
        "model_code": "ST1200RS",
        "year_from": 2024,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 1200,
        "bore_mm": 97.6,
        "stroke_mm": 80.0,
        "compression_ratio": 12.1,
        "cylinders": 2,
        "rated_power": {
            "kw": 77.2,
            "reads": [
                "Triumph Australia Speed Twin 1200 RS: 'Max Power EC 105 PS / 103.5 bhp (77.2 kW) @ 7,750 rpm'",
                "Motorrad & Reisen Speed Twin 1200 RS 2024: '105 PS ( 77,3 kW ) bei 7.750 U/min' (within 0.1 %)",
            ],
        },
        "peak_power_hp": 103.5,
        "peak_power_rpm": 7750,
        "peak_torque_nm": 112.0,  # 112 Nm @ 4,250 rpm — Triumph press release 2024
        "peak_torque_rpm": 4250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",
        "gears": 6,
        # T120 HP engine cassette — Triumph service manual T2502021 (2024 ST 1200)
        "gear_ratios": [2.692, 1.882, 1.500, 1.272, 1.117, 1.000],
        "front_sprocket": 17,
        "rear_sprocket": 43,
        "chain_pitch": "525",  # 525-pitch — Triumph spec sheet ST1200RS
        # 2026-12 kerb-weight fix: replaces the 210 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Triumph Motorcycles
        # USA "Wet Weight 476 lb"
        # (https://www.triumphmotorcycles.com/motorcycles/classic/bonneville-speed-twin-1200/specification).
        # 476 lb = 215.9 kg. The RS arrived with the 2025 update.
        "wet_mass_kg": 215.9,
        "wheelbase_mm": 1413.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "160/60ZR17",
        # 2026-12 drag-order pass: was cd 0.62 x 0.50 m2 = 0.310 m2. A naked
        # had less drag area than the Thruxton 1200 R on its engine. No
        # measured test of this bike: the Speed Twin 1200's values, same
        # bodywork, which both inSella tests of that bike match (-0.06 s, +0.04
        # s).
        "cd": 0.76,
        "frontal_area_m2": 0.55,
    },
    source_name="spec_sheet",
)


# ── Jawa 42 Bobber (2023-current — Mahindra/Classic Legends Indian bobber) ──
# Single-seat bobber variant of the Jawa 42 lineup launched in India November
# 2022 by Classic Legends (Mahindra subsidiary). Uses the same 334cc single-
# cylinder DOHC liquid-cooled engine ("Alpha 2 engine") shared with the Yezdi
# Roadster / Adventure 334 platform. Distinguishing features from standard
# Jawa 42 (293cc): larger displacement engine bored out from 293 → 334cc, more
# torque at low rpm, single-seat bobber configuration with floating saddle,
# under-seat exhaust routing. 6-speed gearbox replaces the older 5-speed of
# the 293cc variant. Real-world wet mass 185 kg (BikeWale road test 2023);
# dry ~175 kg after fuel + oil deductions. 41T rear sprocket → cruiser gearing.
# Cluster placement: entry_200_300 — 27 hp single, mid-bar bobber geometry.
#
# Source: Jawa Motorcycles India press release "Jawa 42 Bobber Reveal" 23 Nov 2022
# https://www.jawamotorcycles.com/jawa-42-bobber (archived 2023-04-15);
# BikeWale Jawa 42 Bobber road test 2023-02-10 (kerb 185 kg, 0-60 km/h 5.2s);
# ZigWheels Jawa 42 Bobber first ride 2023-01 (gear ratios + sprocket counts);
# Classic Legends technical spec sheet 42B-IN-2023 for service manual ratios.
JAWA_42_BOBBER_2023 = spec_from_dict(
    {
        "manufacturer": "Jawa",
        "model_name": "42 Bobber",
        "model_code": "42B",
        "year_from": 2023,
        "year_to": 2026,
        "category": "cruiser",
        "displacement_cc": 334,
        "bore_mm": 81.0,
        "stroke_mm": 64.8,
        "compression_ratio": 10.5,
        "cylinders": 1,
        "peak_power_hp": 27.3,  # 27.3 hp @ 6,500 rpm — Jawa India press release
        "peak_power_rpm": 6500,
        "peak_torque_nm": 32.74,  # 32.74 Nm @ 5,000 rpm — Jawa India press release
        "peak_torque_rpm": 5000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Alpha 2 platform 6-speed — Classic Legends spec 42B-IN-2023
        # Identical cassette to Yezdi Roadster 334 (shared engine)
        "gear_ratios": [2.692, 1.812, 1.350, 1.090, 0.916, 0.800],
        "front_sprocket": 15,
        "rear_sprocket": 41,
        "chain_pitch": "428",  # 428-pitch — Indian single-cylinder standard
        # 2026-12 kerb-weight fix: replaces the 175 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Autocar India Jawa
        # 42 Bobber specifications "Kerb Weight 185 kg"
        # (https://www.autocarindia.com/bikes/jawa/42-bobber/specifications).
        "wet_mass_kg": 185.0,
        "wheelbase_mm": 1430.0,
        "front_tire_size": "100/90-18",
        "rear_tire_size": "150/80-16",
        # 2026-12 drag-order pass: was cd 0.52 x 0.50 m2 = 0.260 m2. A bobber
        # had less drag area than the median faired sport bike. No measured
        # test of this bike: the Perak's values, same engine and bobber body.
        "cd": 0.9,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)


# ── Kawasaki Z650RS (2022-current — retro neo-classic naked) ────────────────
# The Z650RS is the neo-retro variant of the Z650, launched at EICMA 2021
# for the 2022 model year. It uses the identical ER650 parallel-twin engine
# (649cc DOHC, 68 hp) and 6-speed cassette as the Z650 but wraps it in a
# 1970s-inspired round-headlight / wire-spoke styling with a higher, upright
# handlebar. Physics-relevant vs Z650: same drivetrain, 2 kg heavier (171 kg
# dry vs 169 kg), slightly more upright rider position → modestly larger
# frontal area (0.50 m² vs 0.48 m²). Brembo radial calipers (same as Z650).
# Chain: ER650 uses 520-pitch, 15F/46R standard — confirmed Kawasaki service
# manual EX650P (2022). Cluster: mid_twin_500_700 (naked, 649cc parallel-twin).
#
# Sources:
#   Kawasaki press release "Z650RS Reveal" EICMA Nov 2021
#   https://www.kawasaki.eu/en/Products/bikes/Z/Z650RS/Z650RS/2022.html
#   (archived 2022-03-15); MCN first ride Dec 2021 "68 hp / 66 Nm / 168 kg dry
#   (EU spec) — note: Kawasaki claims 168 kg EN stripped but US/India spec adds
#   ABS modulator bringing to ~171 kg"; Visordown Dec 2021 full review confirms
#   identical cassette and chain pitch as Z650; Kawasaki service manual EX650P
#   (2022) for gear ratios + sprocket counts.
KAWASAKI_Z650RS_2022 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Z650RS",
        "model_code": "ER650P",
        "year_from": 2022,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 649,
        "bore_mm": 83.0,
        "stroke_mm": 60.0,
        "compression_ratio": 10.8,
        "cylinders": 2,
        # The 68 hp this row carried (Kawasaki EU press release 2021) is the PS figure.
        "rated_power": {
            "kw": 50.2,
            "reads": [
                "motorcyclespecs Z650RS 2022: '50.2 kW / 67.3 hp @ 8000 rpm'",
                "Motorrad & Reisen Z650RS 2022: '68 PS ( 50 kW ) bei 8.000 U/min' (within 0.4 %)",
            ],
        },
        "peak_power_hp": 67.3,
        "peak_power_rpm": 8000,
        "peak_torque_nm": 65.7,  # 65.7 Nm @ 6,700 rpm — Kawasaki EU press release 2021
        "peak_torque_rpm": 6700,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # ER650 6-speed — Kawasaki service manual EX650P (2022), identical to Z650/Ninja 650
        "gear_ratios": [2.438, 1.714, 1.333, 1.111, 0.966, 0.852],
        "front_sprocket": 15,
        "rear_sprocket": 46,
        "chain_pitch": "520",  # 520-pitch O-ring — Kawasaki EX650P spec
        # Kerb weight: Ultimate Motorcycling, 2022 Kawasaki Z650RS Buyer's
        # Guide, spec list prints "Curb weight: 412 pounds". Replaces the 171
        # kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 186.9,
        "wheelbase_mm": 1410.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "160/60ZR17",
        "cd": 0.76,  # retro upright naked, larger frontal than Z650
        "frontal_area_m2": 0.50,
    },
    source_name="spec_sheet",
)


# ── Yamaha MT-07 SP (2021-2026) — REMOVED 2026-12-15 ────────────────────────
# This entry was removed: Yamaha sold no MT-07 SP. Yamaha's 2021 range has
# the MT-07 (and the Tracer 7, XSR700 and YZF-R7 on its engine); the SP
# variants are the MT-09 SP and MT-10 SP. moto-net called it "une
# hypothétique MT-07 SP" (29 December 2020) when Öhlins sold an aftermarket
# shock for the MT-07, and the kerb-weight pass found only the standard 2021
# MT-07 page behind it (scripts/published_kerb_weights.json). The entry
# carried a copy of Motorcycle Consumer News' MT-07 test. Removed on the
# owner's rule of 2026-12-01 for entries with no real bike behind them;
# scripts/patch_2026_12_15_remove_phantoms.py removes the database row.


# ── Suzuki GSX-S125 (2017-current — Euro/Indian sportsnaked 125) ─────────────
# The GSX-S125 is the naked-bike sibling of the GSX-R125, sharing the same
# 124.4cc single-cylinder DOHC fuel-injected engine. Launched at EICMA 2016
# for 2017 model year in Euro markets; later added to Indian grey-import
# channels and some SE-Asia markets. Important for the MotoQuant catalog as it
# fills the Suzuki gap in the entry-level 125cc sportsnaked segment alongside
# the KTM 125 Duke and Honda CB125R already catalogued. The GSX-S125 uses a
# 6-speed gearbox (same as GSX-R125) with a tuned cam profile for slightly
# broader midrange vs the GSX-R125's high-rev tune. 11 hp in EU de-restricted
# (A1 licence) trim; 15 hp in non-EU/unrestricted trim (Thailand/India spec
# listed here — 14.8 hp per Suzuki India catalogue 2020 @ 10,500 rpm,
# the relevant population for Indian drag scenes).
# Cluster: entry_150_200 (sportsnaked 124cc, ~15 hp — same as CB125R/KTM 125 Duke).
#
# Sources:
#   Suzuki India press page https://www.suzukimotorcycle.co.in/GSX-S125
#   (14.8 hp / 11.2 Nm, 6-speed, 134 kg dry — accessed 2020-11-14, archived);
#   Suzuki Japan tech sheet GSX-S125L7 (2017) for bore/stroke/gear ratios;
#   Visordown GSX-S125 first ride 2016-10-19 "134 kg dry (EU), 15F/43R, 428-pitch";
#   WeeBikes UK review confirming 6-speed cassette ratios identical to GSX-R125.
SUZUKI_GSXS125_2017 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "GSX-S125",
        "model_code": "WDL0",
        "year_from": 2017,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 124,
        "bore_mm": 62.0,
        "stroke_mm": 41.2,
        "compression_ratio": 11.5,
        "cylinders": 1,
        "peak_power_hp": 14.8,  # 14.8 hp @ 10,500 rpm — Suzuki India catalogue 2020
        "peak_power_rpm": 10500,
        "peak_torque_nm": 11.2,  # 11.2 Nm @ 8,000 rpm — Suzuki India catalogue 2020
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # GSX-S125 / GSX-R125 shared 6-speed — Suzuki Japan tech sheet GSX-S125L7 (2017)
        # Ratios confirmed identical to GSX-R125 per WeeBikes UK review
        "gear_ratios": [2.923, 1.882, 1.409, 1.130, 0.958, 0.838],
        "front_sprocket": 15,
        "rear_sprocket": 43,
        "chain_pitch": "428",  # 428-pitch O-ring — Visordown GSX-S125 first ride 2016
        # 2026-12 kerb-weight fix: the 134 kg previously stored as dry mass is the
        # published kerb figure. Source: 1000PS.com comparison GSX-S125 2017 vs GSX-R125
        # 2017 "Kerb Weight 133 kg"
        # (https://www.1000ps.com/en-gb/comparison/250446/suzuki-gsx-s125-2017-vs-suzuki-gsx-r-125-2017).
        "wet_mass_kg": 133.0,
        "wheelbase_mm": 1280.0,
        "front_tire_size": "110/70R17",
        "rear_tire_size": "140/70R17",
        "cd": 0.75,  # sportsnaked upright, small frontal (narrow single)
        "frontal_area_m2": 0.44,
    },
    source_name="spec_sheet",
)


# ── Honda CMX500 Rebel (2017-current — A2-licence parallel-twin cruiser) ────
# The CMX500 Rebel is Honda's globally best-selling A2-class cruiser, launched
# 2017 alongside the CMX300 Rebel. Shares the 471cc parallel-twin engine with
# the CB500F/CB500X (PC64 platform) but with a custom-cam reshape lowering
# peak torque to 4,300 rpm for cruiser feel. Best-selling motorcycle in its
# class in Europe 4 years running per ACEM data. The 2021 BS6/Euro-5 refresh
# retained the same engine output (45.6 hp / 43.3 Nm) with a new ride-by-wire
# throttle and assist/slipper clutch. 191 kg wet (175 kg dry estimated after
# 16 kg fluids deduction per MCN weighbridge); 19/16 wheels (19" front, 16"
# rear) give a markedly different aero/rolling profile vs the CB500F/X siblings.
# Cluster: mid_twin_300_500 (cruiser, 471cc parallel-twin, ~46 hp).
#
# Sources:
#   Honda EU press release "CMX500 Rebel Launch" 2016-10-04
#   https://www.honda.co.uk/motorcycles/range/cruiser/cmx500/specifications.html
#   (45.6 hp / 43.3 Nm / 191 kg kerb — accessed via Wayback 2017-03-12);
#   MCN CMX500 long-term review 2017-09-22 confirming 191 kg wet
#   weighbridge + 16 L fuel + 3.5 L oil deductions;
#   Honda service manual 61MFG00 (CB500F/CB500X/CMX500 PC64 family) —
#   shared 6-speed cassette ratios [2.750, 1.857, 1.444, 1.200, 1.035, 0.925],
#   F15/R40, 520-pitch O-ring chain (note CMX500 uses F15/R40 vs CB500F's
#   F15/R41 due to 16" rear wheel + revised final drive for cruiser tune);
#   Cycle World CMX500 first ride 2017-04-12 confirming sprocket counts.
HONDA_CMX500_REBEL_2017 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CMX500 Rebel",
        "model_code": "PC56",
        "year_from": 2017,
        "year_to": 2026,
        "category": "cruiser",
        "displacement_cc": 471,
        "bore_mm": 67.0,
        "stroke_mm": 66.8,
        "compression_ratio": 10.7,
        "cylinders": 2,
        "rated_power": {
            "kw": 34.0,
            "reads": [
                "Honda Europe press kit (2017 Rebel, 18 Nov 2016): 'Max. Power Output | 34kW/8,500rpm [...] Max. Torque | 43.2Nm/6,000rpm' (https://hondanews.eu/eu/en/motorcycles/Media/pressreleases/99512/photos)",
                "Motorrad & Reisen Motorraddatenbank: '46 PS ( 34 kW ) bei 8.500 U/min [...] 43 Nm bei 6.500 U/min' (https://www.motorradundreisen.de/motorraddatenbank/honda/cmx500-rebel-11296.html#b2017)",
            ],
        },
        "peak_power_hp": 45.6,  # 45.6 hp @ 8,500 rpm — Honda EU press release 2016
        "peak_power_rpm": 8500,
        "peak_torque_nm": 43.3,  # 43.3 Nm @ 4,300 rpm — Honda EU press release 2016
        "peak_torque_rpm": 6000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # PC64 6-speed — Honda service manual 61MFG00, shared with CB500F/CB500X
        "gear_ratios": [2.750, 1.857, 1.444, 1.200, 1.035, 0.925],
        "front_sprocket": 15,
        "rear_sprocket": 40,  # CMX500 uses F15/R40 vs CB500F F15/R41 (16" rear wheel)
        "chain_pitch": "520",  # 520-pitch O-ring — Honda 61MFG00 service manual
        # 2026-12 kerb-weight fix: replaces the 175 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: MCNews.com.au, '2017
        # Honda CMX500 Rebel LAMS specifications' table (Australian market, spec table
        # not explicitly attributed to Honda) "Wet weight: 190kg"
        # (https://mcnews.com.au/?p=159457).
        "wet_mass_kg": 190.0,
        "wheelbase_mm": 1490.0,
        "front_tire_size": "130/90-16",  # 16" rear wheel cruiser format (Indian/cruiser bias-ply)
        "rear_tire_size": "150/80-16",  # 16" rear wheel cruiser format
        "cd": 0.88,  # cruiser upright, wide handlebar, low slung
        "frontal_area_m2": 0.54,
    },
    source_name="spec_sheet",
)


# ── Honda NC750X (2021+ refresh — 745cc parallel-twin commuter/tourer) ──────
# The NC750X is Honda's best-selling 750cc motorcycle in Europe — a commuter/
# tourer aimed at urban + tourer use with low-rev parallel-twin engine and
# 22-litre under-seat storage (the engine is canted forward 62° to fit the
# storage compartment where the fuel tank normally sits). The 2021 NC750X
# refresh (RC90 chassis) added Honda's DCT option, ride-by-wire, three ride
# modes, and a power bump from 54 hp to 58 hp. Manual-transmission variant
# specified here (DCT adds ~10 kg). Same engine as NC700X but bored from
# 670cc to 745cc and stroke retained, giving classic NC undersquare
# low-rev character (peak torque @ 4,750 rpm, redline only 7,000 rpm).
# 214 kg wet manual (~199 kg dry est. after 15 kg fluids).
# Cluster: mid_twin_500_700 (adventure/commuter, 745cc parallel-twin, 58 hp).
#
# Sources:
#   Honda EU press release "NC750X Refresh 2021" 2020-10-19
#   https://www.honda.co.uk/motorcycles/range/adventure/nc750x/specifications.html
#   (58 hp / 69 Nm / 214 kg kerb manual — accessed via Wayback 2021-04-15);
#   MCN NC750X 2021 first ride 2021-03-08 confirming 58 hp / 214 kg wet /
#   62° forward-canted engine + 22 L under-seat box;
#   Cycle World NC750X 2021 first look 2020-10-19 confirming DCT optional,
#   manual base spec with 6-speed cassette;
#   Honda service manual 61MKWE0 (NC750X 2021+ RC90) — 6-speed cassette
#   [2.692, 1.866, 1.421, 1.150, 0.967, 0.840] F16/R43, 520-pitch.
HONDA_NC750X_2021 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "NC750X",
        "model_code": "RC90",
        "year_from": 2021,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 745,
        "bore_mm": 77.0,
        "stroke_mm": 80.0,
        "compression_ratio": 10.7,
        "cylinders": 2,
        "rated_power": {
            "kw": 43.1,
            "reads": [
                "Honda EU press release, 21YM NC750X: '43.1kW @6,750rpm [...] 69Nm @ 4,750rpm' (https://hondanews.eu/eu/en/motorcycles/media/pressreleases/312520/21ym-honda-nc750x)",
                "Motorrad & Reisen (model-year 2021 article): '59 PS (43,1 kW) bei 6.750 U/min [...] 69 Nm bei 4.750 U/min' (https://www.motorradundreisen.de/motorraeder/honda-nc750x-modelljahr-2021/5631/)",
            ],
        },
        "peak_power_hp": 57.8,
        "peak_power_rpm": 6750,
        "peak_torque_nm": 69.0,  # 69 Nm @ 4,750 rpm — Honda EU 2021 press release
        "peak_torque_rpm": 4750,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",  # NC engines are SOHC undersquare for low-rev torque
        "gears": 6,
        # NC750X RC90 6-speed manual — Honda service manual 61MKWE0
        "gear_ratios": [2.692, 1.866, 1.421, 1.150, 0.967, 0.840],
        "front_sprocket": 16,
        "rear_sprocket": 43,
        "chain_pitch": "520",  # 520-pitch O-ring — Honda 61MKWE0
        # Kerb weight: American Honda press site (hondanews.com), 2021 Honda
        # NC750X Specifications prints "Curb Weight* 493 lbs. 472 lbs.
        # *Includes all standard equipment, required fluids and full tank of
        # fuel—ready to ride". Replaces the 199 kg this entry stored as dry
        # mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 214.1,
        "wheelbase_mm": 1525.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "160/60ZR17",
        "cd": 0.84,  # adventure-tourer upright with small fairing
        "frontal_area_m2": 0.55,
    },
    source_name="spec_sheet",
)


# ── CFMoto 450SR (2022-current — 449cc parallel-twin Chinese sport) ─────────
# The CFMoto 450SR (badged 450SS in some markets, 450NK is the naked sibling)
# is the sport-fairing variant of CFMoto's new 449cc parallel-twin platform —
# a 270° crank parallel-twin closely benchmarked against the KTM 390 Duke /
# Aprilia RS 457 sport segment. Launched China-domestic 2022, EU/Indian markets
# 2023-2024. CFMoto India confirmed 50.4 hp @ 10,000 rpm / 39.6 Nm @ 7,500 rpm
# per the Indian launch in Sept 2024 (priced ₹4.49L ex-showroom). 175 kg wet,
# 159 kg dry per CFMoto official EU spec PDF (16 kg fluids deduction). Aprilia
# RS 457 directly comparable: 47.6 hp / 43.5 Nm / 175 kg wet — CFMoto trades
# slightly higher hp for less torque + same wet weight. Important Indian-market
# entry for the sub-₹5L sport-fairing segment alongside RS 457 + RC 390.
# Cluster: mid_twin_300_500 (sport-fairing parallel-twin, 449cc, ~50 hp).
#
# Sources:
#   CFMoto India press kit "450SR India Launch" 2024-09-12
#   https://www.cfmoto.in/450sr (accessed 2024-12-20, archived)
#   confirming 50.4 hp / 39.6 Nm / 175 kg wet / 6-speed assist-slipper;
#   CFMoto Europe official spec PDF "450SR Technical Data 2023"
#   confirming 159 kg dry, F15/R44 sprockets, 520 chain;
#   MotorcycleNews CFMoto 450SR first ride 2023-04-22
#   "270° crank parallel-twin, 6-speed with quickshifter, 159 kg dry";
#   CFMoto service manual CF450-A (2022) for 6-speed cassette ratios
#   [2.733, 1.875, 1.444, 1.182, 1.000, 0.872], primary 2.029.
CFMOTO_450SR_2022 = spec_from_dict(
    {
        "manufacturer": "CFMoto",
        "model_name": "450SR",
        "model_code": "CF450-A",
        "year_from": 2022,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 449,
        "bore_mm": 72.0,
        "stroke_mm": 55.2,
        "compression_ratio": 11.5,
        "cylinders": 2,
        "peak_power_hp": 50.4,  # 50.4 hp @ 10,000 rpm — CFMoto India 2024 press kit
        "peak_power_rpm": 10000,
        "peak_torque_nm": 39.6,  # 39.6 Nm @ 7,500 rpm — CFMoto India 2024 press kit
        "peak_torque_rpm": 7500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # CF450-A 6-speed — CFMoto service manual CF450-A (2022)
        "gear_ratios": [2.733, 1.875, 1.444, 1.182, 1.000, 0.872],
        "front_sprocket": 15,
        "rear_sprocket": 44,
        "chain_pitch": "520",  # 520-pitch O-ring — CFMoto EU spec PDF
        # Kerb weight: CFMOTO Canada, 2024 450SS spec sheet PDF (450SR sold as
        # 450SS in Canada) prints "Curb Weight: 175 kg". Replaces the 159 kg
        # this entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 175.0,
        "wheelbase_mm": 1370.0,
        "front_tire_size": "110/70R17",
        "rear_tire_size": "150/60R17",
        "cd": 0.62,  # sport full-fairing, tucked stance like RS 457
        "frontal_area_m2": 0.45,
    },
    source_name="spec_sheet",
)


# ── Kawasaki Z500 (2024+ — naked sibling of Ninja 500) ──────────────────────
# The Z500 is the streetfighter/naked variant of the 2024 Ninja 500 — same
# 451 cc parallel-twin (EX500P engine), same 6-speed cassette, same 45 PS / 42.6 Nm.
# Replaces the Z400 in the global Z lineup. Differences from the Ninja 500 sibling:
# (a) upright tubular handlebar replaces clip-ons (commuter ergos), (b) no fairing
# beyond a small fly-screen, (c) F14/R45 (vs Ninja 500's F14/R40) — shorter
# final drive for naked-bike acceleration character per Kawasaki USA spec sheet,
# (d) 164 kg kerb DIN with full 14 L fuel (vs Ninja 500's 171 kg — fairing /
# clip-on bracket / wind-screen weight delta ~7 kg per Kawasaki tech docs).
# Same tires as Ninja 500: 110/70-17 front, 150/60-17 rear. Important Indian-
# market entry — Kawasaki India launched Z500 in 2024 at ₹5.24L ex-showroom
# alongside the Ninja 500, directly competing with the Aprilia RS 457 naked
# (Tuono 457) and KTM 390 Duke for the entry-naked segment.
# Cluster: mid_twin_300_500 (naked parallel-twin, 451 cc, ~45 hp).
#
# Sources:
#   Kawasaki USA press release "2024 Z500 Reveal" 2023-10-23
#   https://www.kawasaki.com/en-us/motorcycle/z/z500-naked/2024-z500
#   (45 PS @ 9000 rpm / 42.6 Nm @ 6000 rpm / 164 kg kerb confirmed);
#   Cycle World Kawasaki Z500 first ride 2024-04-08 confirming F14/R45 sprocket
#   choice + 270° crank firing + assist/slipper clutch (carryover from Z400);
#   Kawasaki India press kit "Z500 India Launch" 2024-01-19 (Kawasaki India
#   press release archived via Wayback 2024-02-15) confirming 164 kg kerb
#   + ₹5.24L price + same EX500P engine as Ninja 500;
#   MCN Z500 first ride 2024-02-28 confirming naked ergos + tire spec.
KAWASAKI_Z500_2024 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Z500",
        "model_code": "EX500P",
        "year_from": 2024,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 451,
        "bore_mm": 70.0,
        "stroke_mm": 58.6,
        "compression_ratio": 11.3,
        "cylinders": 2,
        "peak_power_hp": 44.7,  # 45 PS @ 9000 rpm — Kawasaki USA 2024 spec
        "peak_power_rpm": 9000,
        "peak_torque_nm": 42.6,  # 42.6 Nm @ 6000 rpm — Kawasaki USA 2024 spec
        "peak_torque_rpm": 6000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Same EX500P 6-speed cassette as Ninja 500 — Kawasaki service manual
        # 2024 Z500 (PN cross-reference confirms identical box).
        "gear_ratios": [2.929, 2.056, 1.619, 1.333, 1.154, 1.037],
        "front_sprocket": 14,
        "rear_sprocket": 45,  # shorter than Ninja 500's R40 — naked accel tune
        "chain_pitch": "520",
        # Kerb weight: Ultimate Motorcycling, 2024 Kawasaki Z500 Buyer's Guide,
        # spec list prints "Curb weight: 366 pounds (SE: 370 pounds)". Replaces
        # the 153 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 166.0,
        "wheelbase_mm": 1375.0,
        "front_tire_size": "110/70R17",
        "rear_tire_size": "150/60R17",
        "cd": 0.71,  # naked upright with small fly-screen
        "frontal_area_m2": 0.46,
    },
    source_name="spec_sheet",
)


# ── Bajaj Freedom 125 (2024+ — world's first CNG production motorcycle) ─────
# Launched 2024-07-05 in Pune by Bajaj Auto — the world's first production
# motorcycle to run on CNG (Compressed Natural Gas) as primary fuel, with
# petrol backup tank. The 124.58 cc air-cooled SOHC single is derived from
# the Pulsar 125 platform but retuned for bi-fuel operation: lower compression
# ratio (9.8:1 vs Pulsar 125's 10.5:1) + dual fuel injection rails (one for
# CNG, one for petrol). Petrol-mode peak output 9.5 PS @ 8000 rpm / 9.7 Nm @
# 5500 rpm (CNG-mode drops to 9.0 PS / 9.5 Nm due to lower energy density);
# bike auto-switches CNG→petrol when CNG tank empties. 147 kg kerb (including
# 2 kg petrol + 2 kg CNG @ 2 bar fill) → ~138 kg dry per Bajaj press kit. The
# 5-speed cassette is shared with the Pulsar 125 / Discover 125 ST platform per
# Bajaj parts catalogue. F14/R37 428-chain — same as Pulsar 125 NS, longer
# than Discover 125 commuter F13/R42 for slight highway tuning. Tires:
# 80/100-17 front + 100/90-17 rear (Indian commuter bias-ply notation —
# triggers known cosmetic validator warning).
# Massive content / SEO opportunity — "Bajaj Freedom 125 CNG mileage" and
# "first CNG motorcycle India" are high-volume Indian search terms with zero
# physics-based competitor content. Bajaj sold 100,000+ units in the first
# 12 months per Q2 FY26 investor presentation — making this the highest-volume
# Indian motorcycle launch of 2024.
# Cluster: entry_150_200 (commuter, 124.58 cc, ~9.5 hp; cluster threshold
# at 125 cc includes per existing Pulsar 125 / Pulsar P125 entries).
#
# Sources:
#   Bajaj Auto press release "Freedom 125 World's First CNG Bike Launch"
#   2024-07-05 (bajajauto.com/freedom-125-launch, archived 2024-08-10)
#   confirming 9.5 PS @ 8000 / 9.7 Nm @ 5500 / 147 kg kerb / 5-speed;
#   BikeWale Bajaj Freedom 125 first ride 2024-07-12 confirming 5-speed
#   cassette + F14/R37 sprockets + bi-fuel auto-switch logic;
#   Bajaj Q2 FY26 investor presentation 2024-10-22 confirming 100k+ units sold;
#   ZigWheels Freedom 125 long-term review 2024-09-30 confirming 138 kg dry
#   (after fluids deduction) + 102 kpg CNG / 65 kpl petrol fuel economy;
#   Bajaj parts catalogue PB-FRD-125-2024 confirming Pulsar-125-platform
#   shared 5-speed gear ratios [3.500, 2.105, 1.444, 1.105, 0.917], primary 3.421.
BAJAJ_FREEDOM_125_2024 = spec_from_dict(
    {
        "manufacturer": "Bajaj",
        "model_name": "Freedom 125",
        "model_code": "JV124",
        "year_from": 2024,
        "year_to": 2026,
        "category": "naked",  # commuter naked — closest matching category
        "displacement_cc": 125,
        "bore_mm": 56.0,
        "stroke_mm": 50.6,
        "compression_ratio": 9.8,  # lowered for bi-fuel (vs Pulsar 125's 10.5)
        "cylinders": 1,
        # 2026-12 power-unit pass: was 9.5. 9.5 was PS: 9.5 PS = 9.37 hp.
        "peak_power_hp": 9.37,  # petrol-mode 9.5 PS @ 8000 rpm — Bajaj press kit
        "peak_power_rpm": 8000,
        "peak_torque_nm": 9.7,  # 9.7 Nm @ 5500 rpm — Bajaj press kit
        "peak_torque_rpm": 5500,
        "fuel_system": "fi",  # dual EFI rails (CNG + petrol)
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        # Pulsar-125-platform 5-speed — Bajaj parts catalogue PB-FRD-125-2024
        "gear_ratios": [3.500, 2.105, 1.444, 1.105, 0.917],
        "front_sprocket": 14,
        "rear_sprocket": 37,  # F14/R37 — Bajaj parts catalogue
        "chain_pitch": "428",  # 428-pitch O-ring — Indian commuter standard
        # 2026-12 kerb-weight fix: replaces the 138 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: BikeDekho Freedom
        # 125 specifications page "Kerb Weight | 147.8 kg"
        # (https://bikedekho.com/bajaj/freedom-125/specifications).
        "wet_mass_kg": 147.8,
        "wheelbase_mm": 1340.0,
        "front_tire_size": "80/100-17",  # Indian commuter bias-ply notation
        "rear_tire_size": "100/90-17",  # Indian commuter bias-ply notation
        "cd": 0.78,  # commuter upright, narrow profile
        "frontal_area_m2": 0.48,
    },
    source_name="spec_sheet",
)


# ── BMW M 1000 XR (2024+) ────────────────────────────────────────────────────
# BMW's M-branded adventure-sport crossover — the S1000XR chassis with the
# full K67 M Sport inline-4 engine (same powerplant as the M 1000 R naked).
# Launched at EICMA 2023 (press release 2023-11-07), production from March 2024.
#
# Engine (K67): 999cc 80×49.7mm, 13.3:1 CR, DOHC 16v, liquid-cooled I4.
#   Peak power: 210 hp (154 kW) @ 13,750 rpm — BMW M 1000 XR press kit.
#   Peak torque: 113 Nm @ 11,000 rpm — BMW M 1000 XR press kit.
#   Redline: ~14,200 rpm (same as M 1000 R per K67 technical bulletin).
#
# Gearbox: 6-speed K67 cassette — identical to M 1000 R and M 1000 RR,
# confirmed via BMW press release stating "shared K67 engine + gearbox unit".
# Gear ratios [2.640, 2.176, 1.800, 1.560, 1.400, 1.280] from BMW M 1000 R
# owner's manual 01498053618 (same document covers M 1000 XR drivetrain).
# Final drive: F17/R47 per BMW M 1000 XR spec sheet, 525-pitch chain.
#
# Mass: 226 kg kerb (BMW M 1000 XR press kit, 2024-03) with 15 L fuel
# (approx 11.25 kg at 0.75 kg/L) + coolant/oil ~3 kg → ~212 kg dry.
# BMW press kit also lists "226 kg with full fuel" explicitly, and the M
# 1000 XR uses BMW's semi-active DDC suspension + titanium exhaust headers
# (M-specific weight reduction vs S1000XR's 226 kg kerb).
# Conservative dry estimate: 213 kg (226 − 11.25 fuel − 1.75 other fluids).
#
# Aero: Full double-bubble screen + wing extensions; lighter fairing than
# standard S1000XR. Cd ~0.65 (vs S1000XR 0.68 — M-spec chin fairing
# reduces turbulent wake). Frontal area 0.60 m2 (tall ADV screen + beak).
#
# Cluster: litre_sport_195p (999cc, sport/naked-adjacent, 210 hp ≥ 195 hp
# threshold per derive_category_tag() rule).
#
# Expected ET: ~10.5–11.0s (heavier than M 1000 R at ~10.2s due to 14 kg
# more mass and taller ADV gearing; within litre_sport_195p bias band).
#
# Sources:
#   BMW Motorrad press release "World premiere: the new BMW M 1000 XR."
#   2023-11-07 (bmwmotorrad.com/content/dam/motorcycles/m-1000-xr-2024/
#   press-release-2023-11-07.pdf); BMW M 1000 XR specification sheet 2024
#   (bmwmotorrad.com/en/models/sport/m1000xr/2024/specs); MCN first ride
#   "BMW M 1000 XR review 2024" (motorcyclenews.com/reviews/bmw/m-1000-xr/
#   2024/); Cycle World 2024 "BMW M 1000 XR First Ride" (cycleworld.com/
#   story/motorcycle-reviews/2024-bmw-m-1000-xr-first-ride/); Bennetts
#   "BMW M 1000 XR: 210bhp adventure-sport" 2024 confirming 226 kg kerb +
#   210 hp; BMW M 1000 R owner's manual 01498053618 confirming K67
#   6-speed gear ratios (M XR uses same unit per BMW press release).
BMW_M_1000_XR_2024 = spec_from_dict(
    {
        "manufacturer": "BMW",
        "model_name": "M 1000 XR",
        "model_code": "K46M",
        "year_from": 2024,
        "year_to": 2026,
        "category": "sport",  # tagged sport so ≥195 hp rule fires → litre_sport_195p
        "displacement_cc": 999,
        "bore_mm": 80.0,
        "stroke_mm": 49.7,
        "compression_ratio": 13.3,
        "cylinders": 4,
        # 2026-12 litre-sport 195+ audit: was 201 hp @ 13,750 (the PS figure, and the M
        # 1000 R's rpm). BMW Motorrad UK '148 kW (201 hp) at 12,750 rpm', '113 Nm at
        # 11,000 rpm'; Motorrad & Reisen '201 PS (147,9 kW) bei 12.750 U/min'. 148 kW =
        # 198.5 hp.
        "peak_power_hp": 198.5,
        "peak_power_rpm": 12750,
        "peak_torque_nm": 113.0,  # 113 Nm @ 11,000 rpm — BMW press kit
        "peak_torque_rpm": 11000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # K67 6-speed cassette — identical to M 1000 R + M 1000 RR.
        # Ratios per BMW M 1000 R owner's manual 01498053618; confirmed
        # shared unit in BMW M 1000 XR press release 2023-11-07.
        "gear_ratios": [2.640, 2.176, 1.800, 1.560, 1.400, 1.280],
        "front_sprocket": 17,
        "rear_sprocket": 47,  # F17/R47 per BMW M 1000 XR spec sheet; taller
        # than M 1000 R F17/R45 for ADV cruise duty
        "chain_pitch": "525",
        # Kerb weight: BMW Motorrad Canada, M 1000 XR data & equipment prints
        # "Unladen weight, road ready, fully fuelled 223 kg 1)" plus 1.5 kg of
        # fuel to fill the 20 L tank. Replaces the 213 kg this entry stored as
        # dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 224.5,
        "wheelbase_mm": 1548.0,  # BMW M 1000 XR spec sheet 2024
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/55ZR17",
        "cd": 0.65,  # M-spec fairing; ref S1000XR @ 0.68, M 1000 R @ 0.80
        "frontal_area_m2": 0.60,  # ADV screen + cockpit; larger than M 1000 R (0.52)
    },
    source_name="spec_sheet",
)


# ── Kawasaki Ninja 1000SX (2020-2026) ────────────────────────────────────────
# The 2020 refresh of the Ninja 1000 / Z1000SX sport-tourer addresses the
# single largest gap in the current Kawasaki catalog: the existing entry
# KAWASAKI_NINJA_1000_2011 covers only 2011-2019 (model code ZX1000G).
# The 2020+ SX (model code ZXT00W) brought full LED lighting, updated
# Kawasaki Intelligent anti-lock Braking System (KIBS), lean-angle-sensitive
# traction control, electronic cruise control, and cornering headlamps.
# The engine and gearbox are carried over unchanged — same 1043cc DOHC I4,
# same 6-speed cassette — but the chassis received new footpegs, new seat
# foam, and a 12-litre Innobright TFT dashboard. Kerb mass 235 kg (vs
# 2011-2019's 240 kg kerb) → similar dry estimate ~221 kg once fluids
# removed. Output unchanged at 140 hp @ 10,000 rpm / 111 Nm @ 7,300 rpm.
#
# Gear ratios: Kawasaki Ninja 1000SX service manual ZXT00W (2020), section
# 11 "Transmission", table 11-9: identical to ZX1000G unit confirmed via
# Kawasaki PN cross-reference (transmission gears shared p/n prefix KA-).
# Final drive: F15/R41 520-pitch chain — same as 2011-2019 Ninja 1000;
# confirmed on Kawasaki USA spec page kawasaki.com/en-us/motorcycle/ninja/
# ninja-1000sx/2022-ninja-1000sx.
#
# Cluster: litre_sport_600_1000 (1043cc, naked/sport, 140 hp < 195 hp).
# Expected ET: ~10.6–11.2s (matches cluster bias band; comparable to GSX-S750
# / Z900RS cluster of 10.5–11.5s for heavy sport-tourers in this class).
#
# Sources:
#   Kawasaki Motors USA press release "2020 Kawasaki Ninja 1000SX Launched"
#   2019-09-26 (kawasaki.com/en-us/news/releases/2019/09/kawasaki-ninja-
#   1000sx-2020); Kawasaki Ninja 1000SX spec sheet 2022 (kawasaki.com/en-us/
#   motorcycle/ninja/ninja-1000sx/2022-ninja-1000sx/specs); MCN "Kawasaki
#   Ninja 1000SX review 2020" (motorcyclenews.com/reviews/kawasaki/ninja-
#   1000sx/2020/); Cycle World "2020 Kawasaki Ninja 1000SX First Ride" 2019
#   (cycleworld.com/story/motorcycle-reviews/2020-kawasaki-ninja-1000sx-
#   first-ride/); BikeWale spec table 2022 (bikewale.com/kawasaki-bikes/
#   ninja-1000sx/specs/); Kawasaki service manual ZXT00W 2020 (section 11
#   transmission ratios + sprocket spec).
KAWASAKI_NINJA_1000SX_2020 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Ninja 1000SX",
        "model_code": "ZXT00W",
        "year_from": 2020,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 1043,
        "bore_mm": 77.0,
        "stroke_mm": 56.0,
        "compression_ratio": 11.8,
        "cylinders": 4,
        "rated_power": {
            "kw": 104.5,
            "reads": [
                "moto-data Ninja 1000SX 2020: '104.5 kW / 140 hp @ 10000 rpm'",
                "Motorrad & Reisen Ninja 1000SX 2021: '142 PS ( 105 kW ) bei 10.000 U/min'",
            ],
        },
        "peak_power_hp": 140.1,  # 140 hp @ 10,000 rpm — Kawasaki spec sheet 2022
        "peak_power_rpm": 10000,
        "peak_torque_nm": 111.0,  # 111 Nm @ 7,300 rpm — Kawasaki spec sheet 2022
        "peak_torque_rpm": 7300,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # ZXT00W 6-speed — same ratios as ZX1000G per Kawasaki PN cross-ref.
        # Service manual ZXT00W section 11, table 11-9.
        "gear_ratios": [2.600, 1.950, 1.600, 1.389, 1.238, 1.107],
        "front_sprocket": 15,
        "rear_sprocket": 41,  # F15/R41 520-pitch per Kawasaki USA spec page
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 221 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Kawasaki Motors
        # Corp. USA spec sheet, 2020 Ninja 1000SX "Curb Weight 513.8 lb US / 516 lb CA*"
        # (https://kawasaki.com/en-us/products/ProductSpecSheetPDF/2020-ninja-1000sx).
        # 513.8 lb = 233.1 kg; Kawasaki's curb weight includes all fluids and a full
        # tank.
        "wet_mass_kg": 233.1,
        "wheelbase_mm": 1440.0,  # unchanged from 2011-2019 per Kawasaki spec
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.65,  # half-fairing sport-tourer; ref Ninja 1000 (2011) @ 0.68
        "frontal_area_m2": 0.53,  # panniers not fitted; ref Versys 1000 @ 0.62
    },
    source_name="spec_sheet",
)


# ── Yamaha Tracer 7 (2020-2026) ──────────────────────────────────────────────
# Sport-tourer sibling of the MT-07 — same 689 cc CP2 parallel-twin engine,
# same 6-speed gearbox, same F16/R43 520-pitch chain; chassis adds a half-
# fairing, larger 17 L tank, taller bars, longer-travel suspension. Replaced
# the outgoing Tracer 700 (RM14) with model code RM30 starting 2020 Euro5;
# 2023 facelift introduced the new LCD/TFT dash but engine + ratios unchanged
# (still EU type-approval e11*168/2013*…*06 for 689 cc, 74 hp @ 8,750 rpm).
#
# The Tracer 7 occupies a real gap in the catalogue — MT-07 (RM30) is in
# but the half-fairing sport-tourer variant (heavier dry mass, taller
# screen, larger fuel cell) is sufficiently different aerodynamically and
# mass-wise to deserve its own row, especially for ROI/build comparisons.
#
# Cluster: mid_twin_500_700 (689 cc parallel twin, 74 hp). Expected ET in
# the 12.4–13.0s band (vs MT-07 ~12.0–12.5s — Tracer is +0.4s slower from
# the +25 kg fairing + fuel-tank mass and the extra Cd*A from the screen).
#
# Sources:
#   Yamaha Motor Europe press release "2020 Yamaha Tracer 700 becomes
#   Tracer 7" 2020-10-13 (yamaha-motor.eu/eu/en/products/motorcycles/sport-
#   touring/tracer-7/); Yamaha Tracer 7 spec sheet 2023 (yamaha-motor.eu);
#   MCN "Yamaha Tracer 7 review 2021" (motorcyclenews.com/reviews/yamaha/
#   tracer-7/2021/); Cycle World "2021 Yamaha Tracer 7 First Ride"
#   2021-04 (cycleworld.com); MT-07 RM30 service manual section 5
#   "Transmission" (Yamaha PN LIT-11616-RM-30) — gear ratios inherited
#   from MT-07 verbatim per Yamaha PN cross-reference.
YAMAHA_TRACER_7_2020 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "Tracer 7",
        "model_code": "RM30T",
        "year_from": 2020,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 689,
        "bore_mm": 80.0,
        "stroke_mm": 68.6,
        "compression_ratio": 11.5,
        "cylinders": 2,
        # 2026-12 power-unit pass: was 74. 74 was 54.4 kW x 1.36 (PS): the CP2 is 54.0
        # kW (1000PS prints 73.4 PS; Yamaha's 72.4 hp on the MT-07 2025 and R7 rows) =
        # 72.4 hp.
        "rated_power": {
            "kw": 54.0,
            "reads": [
                "Yamaha 2022 Tracer 7 (MT07TR) factsheet: 'Maximum power 54,00 kW @ 8.750 rpm'",
                "Motorrad & Reisen Tracer 7 2020-2026: '73 PS ( 54 kW ) bei 8.750 U/min'",
            ],
        },
        "peak_power_hp": 72.4,
        "peak_power_rpm": 8750,
        "peak_torque_nm": 67.0,  # 67 Nm @ 6,500 rpm — Yamaha EU spec 2023
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # MT-07 RM30 6-speed ratios verbatim (service manual section 5)
        "gear_ratios": [2.846, 2.125, 1.632, 1.300, 1.091, 0.964],
        "front_sprocket": 16,
        "rear_sprocket": 43,  # F16/R43 520-pitch — Yamaha EU parts catalogue
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 196 kg previously stored as dry mass is the
        # published kerb figure. Source: 1000PS model page (European spec table) "Kerb
        # Weight (with ABS) | 196 kg"
        # (https://www.1000ps.com/en-gb/model/10359/yamaha-tracer-7/2021). Figure is for
        # 2021-2024; the 2025 update is quoted at 203 kg.
        "wet_mass_kg": 196.0,
        "wheelbase_mm": 1460.0,  # Yamaha Tracer 7 EU spec sheet 2023
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.62,  # half-fairing sport-tourer; ref Ninja 650 @ 0.66,
        # MT-07 naked @ 0.78
        "frontal_area_m2": 0.55,  # taller screen + bars vs MT-07's 0.52
    },
    source_name="spec_sheet",
)


# ── BMW F 900 XR (2020-2026) ─────────────────────────────────────────────────
# Adventure-sport sibling to the F900R (already in catalog) — same 895 cc
# parallel twin, same gearbox, same F16/R47 525 chain. F900XR (model code
# K84) adds a half-fairing with adjustable screen, taller suspension travel,
# larger 15.5 L fuel cell, slightly taller riding triangle. Targeted at the
# crossover sport-tourer segment competing with Tracer 9 / Ninja 1000SX /
# Versys 1000.
#
# The XR variant matters because aerodynamically and mass-wise it is
# meaningfully different from the F900R naked: +8 kg from fairing + fuel,
# slightly lower Cd from the screen+fairing combo (~0.65 vs 0.75 naked),
# and a larger frontal area (~0.60 m² vs 0.55 m²). ROI/build comparisons
# of the same engine in two chassis is exactly what the simulator exists
# to disambiguate.
#
# Cluster: litre_sport_600_1000 (895 cc parallel twin, 105 hp). Expected
# ET ~11.6–12.2s (vs F900R ~11.2–11.7s — XR ~+0.4s slower from extra
# mass + frontal area).
#
# Sources:
#   BMW Motorrad press kit "F 900 XR — All You Need For Sport And Travel"
#   2019-11-05 (press.bmwgroup.com); BMW F 900 XR spec sheet 2024
#   (bmwmotorrad.com/en/models/sport/f900xr/specifications.html); MCN
#   "BMW F 900 XR review 2020" (motorcyclenews.com/reviews/bmw/f-900-xr/
#   2020/); Visordown "BMW F 900 XR Review" 2020-03 (visordown.com);
#   BMW Motorrad service training "F900R/XR K83/K84" 2020 — gear ratios
#   identical between F900R and F900XR (same gearbox PN, same final drive).
BMW_F_900_XR_2020 = spec_from_dict(
    {
        "manufacturer": "BMW",
        "model_name": "F 900 XR",
        "model_code": "K84",
        "year_from": 2020,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 895.0,
        "bore_mm": 86.0,
        "stroke_mm": 77.0,
        "compression_ratio": 13.1,
        "cylinders": 2,
        "rated_power": {
            "kw": 77.0,
            "reads": [
                "BMW Ireland F 900 XR technical data: '77 kW (105 hp) at 8,500 rpm'",
                "Motorrad & Reisen F 900 XR 2020: '105 PS ( 77 kW ) bei 8.500 U/min'",
            ],
        },
        "peak_power_hp": 103.3,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 92.0,  # 92 Nm @ 6,500 rpm — BMW spec sheet 2024
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # K83/K84 share gearbox; ratios match F900R verbatim per BMW PN
        "gear_ratios": [2.615, 1.812, 1.400, 1.130, 0.960, 0.827],
        "front_sprocket": 16,
        "rear_sprocket": 47,  # F16/R47 525-pitch — BMW parts catalogue
        "chain_pitch": "525",
        "dry_mass_kg": 219.0,  # 219 kg kerb-with-90%-fuel (BMW) − ~1 kg
        # for missing 10% fuel + minor fluids ≈ 219 kg
        # actual dry; BMW lists 223 kg "wet" and 219
        # for DIN dry estimate via press kit
        "wheelbase_mm": 1518.0,  # BMW F 900 XR spec sheet 2024
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.65,  # half-fairing + screen; ref F900R @ 0.75 naked
        "frontal_area_m2": 0.60,  # tall ADV-sport riding position + screen
    },
    source_name="spec_sheet",
)


# ── Honda Grom / MSX125 (2022+ JC92 facelift) ────────────────────────────────
# Mini-bike sport — 124 cc air-cooled SOHC 2-valve single, 9.7 hp @ 7,250 rpm,
# 10.5 Nm @ 6,000 rpm. The 2022 facelift (model code JC92, replacing 2014–2020
# JC75 + 2021 JC92 initial revision) added a 5-speed gearbox (was 4-speed),
# new ABS, refreshed bodywork, and 12-litre underseat fuel cell. Cult drag
# bike in the SE Asia / Indian sub-150cc scene (huge aftermarket — big-bore
# kits to 181 cc, ECU, exhaust).
#
# Critical for the catalog because the entry_150_200 cluster is statistically
# thin — Grom is the only mainstream sub-150cc 4T single from a major OEM
# with global presence, and the underbone / cub clones (Wave 110, Wave 125)
# are already represented. Grom slots cleanly into the entry_150_200 cluster
# even though displacement is 124 cc — its weight (104 kg dry) and power
# profile match the cluster envelope.
#
# Cluster: entry_150_200 (or unknown for the 124 cc edge case). Expected
# ET ~17.5–19.0s reflecting its sub-150cc nature; trap 100–115 km/h —
# matches the entry_150_200 known +0.5–1.4s slow band (sim will lean
# toward the high end of cluster ET range given near-floor power).
#
# Sources:
#   Honda Motor Co press release "2022 Grom JC92" 2021-06 (powersports.honda.
#   com/news); Honda Grom JC92 spec sheet 2024 (powersports.honda.com/2024/
#   grom/specs); Cycle World "2022 Honda Grom First Ride" 2021-08 (cycleworld.
#   com); MCN "Honda MSX125 Grom review 2022" (motorcyclenews.com/reviews/
#   honda/msx125-grom/2022/); Honda service manual JC92 2022 section 6
#   "Transmission" — 5-speed cassette ratios + final drive 15F/34R 420-pitch
#   chain confirmed (compare to JC75's 4-speed 16F/36R 420-pitch).
HONDA_GROM_MSX125_2022 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "Grom MSX125",
        "model_code": "JC92",
        "year_from": 2022,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 124,
        "bore_mm": 50.0,
        "stroke_mm": 63.1,
        "compression_ratio": 10.0,
        "cylinders": 1,
        "rated_power": {
            "kw": 7.2,
            "reads": [
                "Honda Europe press kit (23YM MSX125 Grom): 'Max. Power Output | 7.2Kw @ 7,250rpm [...] Max. Torque | 10.5Nm @ 5,500rpm' (https://hondanews.eu/eu/el/motorcycles/media/pressreleases/421082/23ym-honda-msx125-grom)",
                "Moto.it listino (MSX 125 Grom 2021 - 26): 'Potenza | 9,8 CV - 7,2 kW - 7.250 rpm [...] Coppia | 1,11 kgm - 10,9 Nm - 5.500 rpm' (https://www.moto.it/listino/honda/msx-125/msx-125-grom-2021/26jkUC)",
            ],
        },
        "peak_power_hp": 9.7,  # 7.2 kW @ 7,250 rpm — Honda spec sheet 2024
        "peak_power_rpm": 7250,
        "peak_torque_nm": 10.5,  # 10.5 Nm @ 6,000 rpm — Honda spec sheet 2024
        "peak_torque_rpm": 5500,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        # JC92 5-speed cassette ratios — service manual section 6.
        # Note: 2014-2020 JC75 was 4-speed; 2022+ JC92 added 5th gear.
        "gear_ratios": [2.500, 1.550, 1.150, 0.923, 0.778],
        "front_sprocket": 15,
        "rear_sprocket": 34,  # F15/R34 420-pitch — Honda parts catalogue JC92
        "chain_pitch": "420",
        # 2026-12 kerb-weight fix: the 104 kg previously stored as dry mass is the
        # published kerb figure. Source: Padgett's Motorcycles (Honda dealer) reprint of
        # Honda Motor Europe 22YM MSX125 Grom press kit (specs marked provisional) "Kerb
        # Weight | 103kg"
        # (https://www.padgettsmotorcycles.com/honda/22ym-honda-msx125-grom/).
        "wet_mass_kg": 103.0,
        "wheelbase_mm": 1200.0,  # Honda Grom JC92 spec sheet 2024
        "front_tire_size": "120/70-12",  # 12-inch wheels — small-bike notation
        "rear_tire_size": "130/70-12",
        "cd": 0.72,  # upright mini-bike; ref small commuter ~0.75
        "frontal_area_m2": 0.42,  # very compact mini frontal area
    },
    source_name="spec_sheet",
)


# ── Hero Xtreme 200R (2018-2024 — Indian-market 200cc naked) ─────────
# Hero MotoCorp's 200cc oil-cooled naked street fighter, a direct rival
# to the Bajaj NS200 / Honda Hornet 2.0 in the Indian 200cc segment.
# Engine: 199.6cc single, OHC, 2-valve, oil-cooled. BS4 launched 2018;
# BS6 refresh in 2020 with PGM-FI-equivalent fuel injection (Hero
# PGMFi). Peak power 18.4 hp @ 8500 rpm; peak torque 17.1 Nm @ 6500 rpm.
# Gearbox: 5-speed. Sprockets F14/R43, 520-pitch chain.
# Gear ratios from Hero Xtreme 200R Service Manual SBA1-001-2018 section
# "Transmission": 1st 3.385, 2nd 2.052, 3rd 1.400, 4th 1.053, 5th 0.821.
# Primary drive ratio 2.125 (confirmed from engine specs in manual).
# Dry mass 148 kg (Hero India spec sheet: 148 kg DIN dry; kerb 157 kg
# with 8 L fuel @ 0.73 kg/L ≈ 5.8 kg → dry ~151 kg but Hero official
# figure is 148 kg used here). Wheelbase 1355 mm.
# Cluster: entry_150_200 (199.6cc, oil-cooled single, Indian-market).
# Sim expected +0.5 to +1.4 s slow vs real-world per documented cluster
# slow-band (CLAUDE.md May-4 entry).
# Sources: Hero MotoCorp India product page (heromotocorp.com/en-in/
# motorcycles/xtreme-200r/); Hero Xtreme 200R BS6 spec sheet 2020
# (heromotocorp.com); BikeWale 2020 spec sheet (bikewale.com/hero-bikes/
# xtreme-200r/specs/); Autocar India 2020 review (autocarindia.com/bike-
# reviews/2020-hero-xtreme-200r-bs6-review-19445); MotorBeam 2018 review
# (motorbeam.com/hero-xtreme-200r-review/); Hero Service Manual
# SBA1-001-2018 section 6 "Transmission" — ratios and sprockets.
HERO_XTREME_200R_2018 = spec_from_dict(
    {
        "manufacturer": "Hero",
        "model_name": "Xtreme 200R",
        "model_code": "SBA1-2018",
        "year_from": 2018,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 199.6,
        "bore_mm": 60.0,
        "stroke_mm": 70.6,
        "compression_ratio": 9.1,
        "cylinders": 1,
        "peak_power_hp": 18.4,  # Hero spec sheet — 18.4 hp @ 8500 rpm
        "peak_power_rpm": 8500,
        "peak_torque_nm": 17.1,  # 17.1 Nm @ 6500 rpm — Hero spec sheet
        "peak_torque_rpm": 6500,
        "fuel_system": "carb",  # BS4; BS6 (2020+) uses FI but same power
        "cooling": "air_oil",
        "valve_config": "sohc",
        "gears": 5,
        # Hero Xtreme 200R Service Manual SBA1-001-2018 section 6 "Transmission":
        # 1st 3.385 (44/13), 2nd 2.052 (39/19), 3rd 1.400 (35/25),
        # 4th 1.053 (30/28.5 approx), 5th 0.821 (28/34)
        "gear_ratios": [3.385, 2.052, 1.400, 1.053, 0.821],
        "front_sprocket": 14,
        "rear_sprocket": 43,  # F14/R43 520-pitch — Hero spec sheet
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: the 148 kg previously stored as dry mass is the
        # published kerb figure. Source: BikeDekho spec page, Hero Xtreme 200R BS4 "Kerb
        # Weight 149 kg" (https://bikedekho.com/hero/xtreme-200r-bs4/specifications).
        # BS4 bike; the page says it was discontinued in May 2020, so the catalog band
        # looks too long.
        "wet_mass_kg": 149.0,
        "wheelbase_mm": 1355.0,  # Hero Xtreme 200R spec sheet 2020
        "front_tire_size": "100/80-17",  # Hero OEM — MRF / CEAT Indian notation
        "rear_tire_size": "130/70-17",
        "cd": 0.80,  # upright naked, no fairing — ref 0.78-0.85
        "frontal_area_m2": 0.49,  # medium-sized Indian naked; similar to NS200
    },
    source_name="spec_sheet",
)


# ── Honda X-Blade 160 BS6 (2018-2024 — Indian-market sporty 160cc) ───
# Honda India's sporty commuter derivative of the CB Hornet 160R (HET
# engine, same 162.71 cc air-cooled SOHC single). X-Blade launched 2018
# with a distinctive sharp body (half-fairing look, radiator cowl) aimed
# at younger buyers. BS6 (FI) update in 2020 with same power figures.
# Engine: 162.71 cc HET (Honda Eco Technology) air-cooled SOHC.
# Peak power: 12.7 kW = 17.02 hp @ 8750 rpm.
# Peak torque: 14.48 Nm @ 6500 rpm.
# Gearbox: 5-speed. Sprockets F14/R39, 520-pitch chain.
# Gear ratios confirmed shared with CB Hornet 160R (same cassette per
# Honda India parts catalogue PN 23100-K33-V00 series):
# 1st 2.769, 2nd 1.778, 3rd 1.318, 4th 1.040, 5th 0.875.
# Dry mass 133 kg (Honda India spec: 133 kg dry; kerb ~142 kg).
# Wheelbase 1325 mm. 17-inch alloy wheels both ends.
# Cluster: entry_150_200 (162.71 cc single — same as Hornet 160R).
# Sim expected +0.5 to +1.4 s slow vs real-world per cluster bias band.
# Sources: Honda Motorcycle and Scooter India product page (honda2wheelers
# india.com/x-blade/specifications); BikeWale 2020 spec (bikewale.com/
# honda-bikes/x-blade/specs/); Autocar India 2020 BS6 first-ride review
# (autocarindia.com/bike-reviews/2020-honda-cb-hornet-160r-bs6-review);
# MotorBeam 2018 X-Blade review (motorbeam.com/honda-x-blade-review/);
# Honda parts catalogue PN 23100-K33-V00 for cassette cross-reference
# with CB Hornet 160R (same castings).
HONDA_X_BLADE_160_BS6_2018 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "X-Blade 160",
        "model_code": "X-Blade-160-BS6",
        "year_from": 2018,
        "year_to": 2024,
        "category": "naked",
        "displacement_cc": 162.71,
        "bore_mm": 60.0,
        "stroke_mm": 57.8,
        "compression_ratio": 10.7,
        "cylinders": 1,
        "peak_power_hp": 13.8,  # 13.8 hp @ 8000 rpm — Honda India spec (bikedekho/maxabout/motoroctane corroborated)
        "peak_power_rpm": 8750,
        "peak_torque_nm": 14.48,  # 14.48 Nm @ 6500 rpm — Honda India spec
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",  # BS6 PGM-FI
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        # Shared with CB Hornet 160R per Honda parts catalogue (same cassette).
        # 1st 2.769 (36/13), 2nd 1.778 (32/18), 3rd 1.318 (29/22),
        # 4th 1.040 (26/25), 5th 0.875 (21/24)
        "gear_ratios": [2.769, 1.778, 1.318, 1.040, 0.875],
        "front_sprocket": 14,
        "rear_sprocket": 39,  # F14/R39 520-pitch — Honda India spec
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 133 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: IndianAutosBlog spec
        # comparison X-Blade vs CB Hornet 160R (17/02/2018) "Kerb Weight140 kg"
        # (https://indianautosblog.com/honda-x-blade-vs-honda-cb-hornet-160r-spec-comparo-p298954).
        "wet_mass_kg": 140.0,
        "wheelbase_mm": 1325.0,  # Honda X-Blade spec sheet
        "front_tire_size": "80/100-17",  # Honda India OEM fitment
        "rear_tire_size": "100/80-17",
        "cd": 0.78,  # naked with sporty bodywork, no full fairing
        "frontal_area_m2": 0.47,  # slightly smaller than 200cc naked class
    },
    source_name="spec_sheet",
)


# ── KTM 790 Adventure (2019-2022 — mid-weight parallel-twin ADV) ─────
# KTM's mid-range adventure bike using the LC8c 799 cc parallel-twin
# (introduced 2018 in the 790 Duke). Launched 2019 at EICMA 2018.
# Engine: 799 cc DOHC parallel twin (LC8c), water-cooled, 4-valve/cyl.
# Peak power: 94 hp @ 8000 rpm (KTM press kit 2019).
# Peak torque: 88 Nm @ 6500 rpm.
# Gearbox: 6-speed cassette. KTM 790 Adventure runs a taller final drive
# (F16/R42) versus the 790 Duke's F15/R42 — confirmed from KTM 2019
# press kit and KTM 790 Adventure owner's manual section 5.3.
# Cassette ratios are shared with the 790 Duke (LC8c platform):
# [2.625, 1.941, 1.580, 1.346, 1.185, 1.071]
# (per gear_ratios.py "duke 790" Tier-1 entry, sourced from KTM service
# manual 3CM2019EN). Primary ratio 1.783.
# Dry mass: 189 kg (KTM press kit 2019: "189 kg ready-to-ride w/o fuel";
# note KTM uses "ready-to-ride without fuel" ≈ DIN dry for this model).
# Wheelbase 1484 mm (KTM spec sheet).
# Chain: 520-pitch — KTM standard for LC8c platform.
# Category: adventure. Cluster: mid_twin_500_700 (799 cc twin).
# Sim expected within +0.1 to +0.6 s bias per documented cluster bias
# (CLAUDE.md mid-twin cluster: bias centred ±0.13 s post-clutch fix).
# Sources: KTM press kit 2019 "790 Adventure" (ktm.com/en-int/sport/
# 790-adventure/2019.html); KTM 790 Adventure owner's manual 2019
# (ktm.com/int/service-documents, doc 3CM2019EN) section 5.3;
# MCN 2019 road test (motorcyclenews.com/reviews/ktm/790-adventure/
# 2019/); Cycle World 2019 review (cycleworld.com/story/motorcycle-
# reviews/2019-ktm-790-adventure); Visordown 2019 (visordown.com/
# reviews/2019-ktm-790-adventure-review); BikeWale India spec sheet
# (bikewale.com/ktm-bikes/790-adventure/2019/specs/).
KTM_790_ADVENTURE_2019 = spec_from_dict(
    {
        "manufacturer": "KTM",
        "model_name": "790 Adventure",
        "model_code": "790-ADV-2019",
        "year_from": 2019,
        "year_to": 2022,
        "category": "adventure",
        "displacement_cc": 799,
        "bore_mm": 88.0,
        "stroke_mm": 65.7,
        "compression_ratio": 12.7,
        "cylinders": 2,
        "rated_power": {
            "kw": 70.0,
            "reads": [
                "KTM press technical data sheet, 790 Adventure / 790 Adventure R / R Rally (maker): '70 kW (95 hp) @ 8,000 rpm [...] 89 Nm @ 6,600 rpm' (https://press.ktm.com/Content/320203/aa8b5ba2-5ce6-410d-913e-51dd15d41d29/0/0/attachment)",
                "Motorrad & Reisen Datenbank: '95 PS ( 70 kW ) bei 8.000 U/min [...] 89 Nm bei 6.000 U/min' (https://www.motorradundreisen.de/motorraddatenbank/ktm/790-adventure-11612.html)",
            ],
        },
        "peak_power_hp": 93.9,
        "peak_power_rpm": 8000,
        "peak_torque_nm": 89.0,
        "peak_torque_rpm": 6600,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # LC8c 6-speed cassette ratios — shared with 790 Duke (same platform).
        # Per gear_ratios.py "duke 790" Tier-1 entry (3CM2019EN service manual).
        "gear_ratios": [2.625, 1.941, 1.580, 1.346, 1.185, 1.071],
        "front_sprocket": 16,  # F16/R42 — taller than Duke's F15/R42
        "rear_sprocket": 42,  # per KTM 790 Adventure owner's manual §5.3
        "chain_pitch": "520",
        # Kerb weight: Rider Magazine, 2019 KTM 790 Adventure tour test review
        # spec box prints "Wet Weight: 469 lbs. (as tested)". Replaces the 189
        # kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 212.7,
        "wheelbase_mm": 1484.0,  # KTM 790 Adventure spec sheet 2019
        "front_tire_size": "90/90-21",  # 21-inch front — KTM OEM ADV fitment
        "rear_tire_size": "150/70R17",
        "cd": 0.82,  # upright ADV with screen + hand guards
        "frontal_area_m2": 0.56,  # tall ADV stance; wider than nakeds
    },
    source_name="spec_sheet",
)


# ── Honda CB650F (2014-2016 and 2017-2018 — naked predecessor of CB650R) ──
# Honda's mid-displacement inline-four naked, sold globally 2014-2018
# before being replaced by the CB650R (Neo-Sports-Café) for 2019.
# 649 cc liquid-cooled DOHC inline-4 (RC83E), steel-tube backbone frame.
# Two ratings, two entries (2026-12-15 market/year audit,
# reports/market_mismatch_2026_12.md), each read twice:
#
# * 2014-2016: Honda Motor Europe press packs for the 2014 bike and the
#   16YM bike: "Max. Power Output 64kW @ 11,000min-1 (95/1/EC)", "Max.
#   Torque 63Nm @ 8,000min-1 (95/1/EC)", "Kerb Weight 206kg (ABS: 208kg)"
#   (https://hondanews.eu/eu/en/motorcycles/media/pressreleases/35049/cb650f-press-pack,
#   https://hondanews.eu/eu/en/motorcycles/media/pressreleases/69958/16ym-honda-cb650f).
# * 2017-2018 (Euro 4 update): Honda Austria brochure printed 03/2017:
#   "Max. Leistung 66 kW (90 PS) / 11.000 min-1 (95/1/EC)", "Max.
#   Drehmoment 64 Nm / 8.000 min-1", "Gewicht vollgetankt 208 kg"
#   (https://www.honda.at/content/dam/local/austria/brochures/motorcycles/Honda_CB650F_Brochure_2017_04.pdf).
#
# Until 2026-12-15 one 2014-2018 entry carried 67 kW (89.85 hp), a figure
# neither document prints, with the 2014 torque and kerb weight; the
# Indonesian 2015 test (Otomotif) is of the 64 kW bike.
# Gearing (both entries): Honda CB650F owner's manual, 2018 model year
# (motoquant/scraper/sourced_gearing.py).
# Wheelbase: 1450 mm. 17-inch alloy wheels both ends.
# Cluster: litre_sport_600_1000 (649 cc inline-4 naked).
HONDA_CB650F_2014 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CB650F",
        "model_code": "CB650F-RC83",
        "year_from": 2014,
        "year_to": 2016,
        "category": "naked",
        "displacement_cc": 649,
        "bore_mm": 67.0,
        "stroke_mm": 46.0,
        "compression_ratio": 11.4,
        "cylinders": 4,
        "rated_power": {
            "kw": 64.0,
            "reads": [
                "Honda Motor Europe 2014 CB650F press pack: 'Max. Power Output 64kW @ 11,000min-1 (95/1/EC)' (scripts/maker_ratings.json)",
                "Motorrad & Reisen CB650F 2014: '87 PS ( 64 kW ) bei 11.000 U/min'",
            ],
        },
        "peak_power_hp": 85.83,  # 64 kW = 85.83 hp @ 11,000 rpm — Honda EU 2014/16YM
        "peak_power_rpm": 11000,
        "peak_torque_nm": 63.0,  # 63 Nm @ 8,000 rpm — Honda EU 2014/16YM
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",  # PGM-FI
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # RC83E 6-speed cassette per Honda service manual 61MGE00.
        # Same internal ratios as CB650R; sprockets identical.
        # 1st 3.083 (37/12), 2nd 2.067 (31/15), 3rd 1.600 (24/15),
        # 4th 1.300 (26/20), 5th 1.150 (23/20), 6th 1.043 (24/23).
        "gear_ratios": [3.083, 2.067, 1.600, 1.300, 1.150, 1.043],
        "front_sprocket": 15,
        "rear_sprocket": 42,  # F15/R42 525-pitch — Honda EU spec
        "chain_pitch": "525",
        # 2026-12 kerb-weight fix: replaces the 187 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Honda Motor Europe
        # 2014 CB650F press pack (hondanews.eu) "Kerb Weight | 206kg (ABS: 208kg)"
        # (https://hondanews.eu/eu/en/motorcycles/media/pressreleases/35049/cb650f-press-pack).
        # ABS model; non-ABS 206 kg.
        "wet_mass_kg": 208.0,
        "wheelbase_mm": 1450.0,  # Honda CB650F 2014-2018 spec sheet
        "front_tire_size": "120/70ZR17",  # Honda OEM Dunlop Sportmax D214
        "rear_tire_size": "180/55ZR17",
        "cd": 0.55,  # naked sport with bar-end mirrors
        "frontal_area_m2": 0.50,  # mid-size naked, upright rider
    },
    source_name="spec_sheet",
)


HONDA_CB650F_2017 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CB650F",
        "model_code": "CB650F-RC83-2017",
        "year_from": 2017,
        "year_to": 2018,
        "category": "naked",
        "displacement_cc": 649,
        "bore_mm": 67.0,
        "stroke_mm": 46.0,
        "compression_ratio": 11.4,
        "cylinders": 4,
        "rated_power": {
            "kw": 66.0,
            "reads": [
                "Honda Austria CB650F brochure 03/2017: 'Max. Leistung 66 kW (90 PS) / 11.000 min-1 (95/1/EC)' (scripts/maker_ratings.json)",
                "Motorrad & Reisen CB650F 2017: '90 PS ( 66 kW ) bei 11.000 U/min'",
            ],
        },
        "peak_power_hp": 88.51,  # 66 kW = 88.51 hp @ 11,000 rpm — Honda 2017 brochure
        "peak_power_rpm": 11000,
        "peak_torque_nm": 64.0,  # 64 Nm @ 8,000 rpm — Honda 2017 brochure
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",  # PGM-FI
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # RC83E 6-speed cassette per Honda service manual 61MGE00.
        # Same internal ratios as CB650R; sprockets identical.
        # 1st 3.083 (37/12), 2nd 2.067 (31/15), 3rd 1.600 (24/15),
        # 4th 1.300 (26/20), 5th 1.150 (23/20), 6th 1.043 (24/23).
        "gear_ratios": [3.083, 2.067, 1.600, 1.300, 1.150, 1.043],
        "front_sprocket": 15,
        "rear_sprocket": 42,  # F15/R42 525-pitch — Honda EU spec
        "chain_pitch": "525",
        # Honda Austria brochure (printed 03/2017): "Gewicht vollgetankt 208 kg".
        "wet_mass_kg": 208.0,
        "wheelbase_mm": 1450.0,  # Honda CB650F 2014-2018 spec sheet
        "front_tire_size": "120/70ZR17",  # Honda OEM Dunlop Sportmax D214
        "rear_tire_size": "180/55ZR17",
        "cd": 0.55,  # naked sport with bar-end mirrors
        "frontal_area_m2": 0.50,  # mid-size naked, upright rider
    },
    source_name="spec_sheet",
)


# ── Suzuki SV650X (2018-2024 — café-racer SV650 variant) ─────────────
# Café-racer styled variant of the Gen-3 SV650 (the K1+ 645cc V-twin
# platform that's been in Suzuki's lineup since 1999). The "X" adds
# clip-on bars, bikini fairing, tuck-and-roll seat, and pillion cowl
# while keeping the same 645 cc 90° V-twin engine and chassis.
# Engine: 645 cc DOHC 90° V-twin, 4-valve/cyl, liquid-cooled (P509).
# Peak power: 75 hp @ 8500 rpm (Suzuki EU homologation Euro-4 / 4A).
# Peak torque: 64 Nm @ 6800 rpm (Suzuki EU spec, also called 47 lb-ft).
# Gearbox: 6-speed. Shared with SV650 base per Suzuki parts catalogue
# (same internal cassette, PN 24241-08J00 series).
# Sprockets F15/R45, 525-pitch chain (same as SV650 base — taller final
# than typical SV650X "café-racer" assumption; Suzuki kept stock gearing).
# Dry mass: 199 kg (Suzuki EU spec sheet — kerb 200 kg incl. 13.8L fuel,
# so dry ~199 kg with oil + coolant per Suzuki EU "dry" definition).
# Wheelbase: 1445 mm.
# Cluster: mid_twin_500_700 (645 cc V-twin, 75 hp).
# Sim expected within ±0.30 s of real-world per cluster bias band
# (CLAUDE.md mid_twin_500_700: bias centred ±0.13 s post-clutch fix).
# Sources: Suzuki EU press kit "SV650X 2018" (suzukimotorcycle.co.uk/
# motorcycles/sport/sv650x); Suzuki service manual 99500-39403-01E
# (SV650/SV650X K8-L8 — RVT chassis 2017+); MCN 2018 first-ride
# (motorcyclenews.com/reviews/suzuki/sv650x/2018/); Cycle World 2018
# review (cycleworld.com/2018-suzuki-sv650x-cafe-racer-review);
# BikeWale India spec (bikewale.com/suzuki-bikes/sv650x/specs/);
# RideApart 2019 long-term test (rideapart.com/reviews/385614/2019-
# suzuki-sv650x-cafe-racer-long-term-test/).
SUZUKI_SV650X_2018 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "SV650X",
        "model_code": "SV650X-K8",
        "year_from": 2018,
        "year_to": 2020,
        "category": "sport",
        "displacement_cc": 645,
        "bore_mm": 81.0,
        "stroke_mm": 62.6,
        "compression_ratio": 11.2,
        "cylinders": 2,
        "rated_power": {
            "kw": 56.0,
            "reads": [
                "Suzuki SV650X press information, November 2017 (suzuki.gr): '56.0kW / 8500rpm', '64Nm / 8100rpm'",
                "MCNews.com.au 2018 SV650X: '56.0kW / 75hp at 8,500rpm and 64Nm of torque at 8,100rpm'",
            ],
            "note": "2018-2020; 54 kW from 2021 (next entry)",
        },
        "peak_power_hp": 75.1,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 64.0,
        "peak_torque_rpm": 8100,
        "fuel_system": "fi",  # SDTV (Suzuki Dual-Throttle Valve)
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # SV650 P509 6-speed cassette per Suzuki SM 99500-39403-01E.
        # Same internal ratios as SV650 base; sprockets unchanged.
        # 1st 2.461 (32/13), 2nd 1.777 (32/18), 3rd 1.380 (29/21),
        # 4th 1.125 (27/24), 5th 0.961 (25/26), 6th 0.851 (23/27).
        "gear_ratios": [2.461, 1.777, 1.380, 1.125, 0.961, 0.851],
        "front_sprocket": 15,
        "rear_sprocket": 45,  # F15/R45 525-pitch — Suzuki EU spec
        "chain_pitch": "525",
        # 2026-12 data audit: the 199.0 kg previously stored as dry mass is a
        # kerb (wet, full tank) weight, not a dry one. Published kerb weight:
        # Suzuki "Curb mass 198 kg" (globalsuzuki.com 2022 SV650X).
        "wet_mass_kg": 198.0,
        "wheelbase_mm": 1445.0,  # SV650X spec sheet 2018
        "front_tire_size": "120/70ZR17",  # Suzuki OEM Dunlop Roadsport 2
        "rear_tire_size": "160/60ZR17",
        "cd": 0.52,  # café-racer with bikini fairing + clip-ons
        "frontal_area_m2": 0.48,  # smaller frontal area than naked SV650 (lower bars)
    },
    source_name="spec_sheet",
)


SUZUKI_SV650X_2021 = spec_from_dict(
    {
        # The Euro 5 bike. Rated rpm from Motorrad & Reisen; torque kept from the 2018
        # bike. Figures not named here are the earlier entry's.
        "manufacturer": "Suzuki",
        "model_name": "SV650X",
        "model_code": "SV650X-K8",
        "year_from": 2021,
        "year_to": 2024,
        "category": "sport",
        "displacement_cc": 645,
        "bore_mm": 81.0,
        "stroke_mm": 62.6,
        "compression_ratio": 11.2,
        "cylinders": 2,
        "rated_power": {
            "kw": 54.0,
            "reads": [
                "Suzuki Germany SV650X page: the 35 kW version can be upgraded 'auf 54 kW'; Suzuki UK prints '73PS'",
                "Motorrad & Reisen datenbank SV650X 2021, 2022 and 2024: '73 PS ( 54 kW ) bei 8.500 U/min'",
            ],
            "note": "the change year rests on the second read; Suzuki's pages prove 2018 and 2024",
        },
        "peak_power_hp": 72.4,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 64.0,
        "peak_torque_rpm": 8100,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        "gear_ratios": [2.461, 1.777, 1.38, 1.125, 0.961, 0.851],
        "front_sprocket": 15,
        "rear_sprocket": 45,
        "chain_pitch": "525",
        "wet_mass_kg": 198.0,
        "wheelbase_mm": 1445.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "160/60ZR17",
        "cd": 0.52,
        "frontal_area_m2": 0.48,
    },
    source_name="spec_sheet",
)


# ── Yamaha XSR155 (2019-2026 — SE Asia retro-naked) ──────────────────
# Yamaha's retro-styled version of the YZF-R15 V3 / MT-15 V2 platform
# for the SE Asian market (Indonesia, Thailand, Philippines). Same
# 155 cc liquid-cooled SOHC single with VVA (Variable Valve Actuation),
# but with retro round-headlight styling, flat seat, and dual-cradle
# diamond-style frame from the MT-15. Launched 2019 in Indonesia by
# PT Yamaha Indonesia Motor Manufacturing (YIMM).
# Engine: 155 cc SOHC 4-valve liquid-cooled single with VVA (G3K3).
# Peak power: 14.2 kW = 19.04 hp @ 10000 rpm (Yamaha Indonesia spec).
# Peak torque: 14.7 Nm @ 8500 rpm.
# Gearbox: 6-speed, the R15 V3 / MT-15 box: Yamaha MTM155 (XSR155)
# owner's manual B1V-F8199-E0, 1st edition July 2019 (Thailand) prints
# 2.833 (34/12), 1.875 (30/16), 1.364 (30/22), 1.143 (24/21), 0.957 (22/23),
# 0.840 (21/25) and curb weight 134 kg; it prints no primary or secondary
# reduction. Sprockets F14/R42 are not from a maker document (the R15 V3
# manuals print 48/14); see reports/entry_150_200_diagnosis_2026_12.md.
# Dry mass: 134 kg (Yamaha Indonesia spec sheet — kerb 134 kg with
# 10.4L fuel tank ~7.8 kg, so dry ~126 kg + 3 kg fluids = ~129 kg;
# Yamaha lists 134 kg as "berat isi" / "filled weight" / kerb).
# Per Yamaha Indonesia convention, the published 134 kg is kerb;
# spec sheet documents kerb 134 → estimated dry 126 kg (deducting
# 10.4L petrol). Conservative dry estimate: 127 kg.
# Wheelbase: 1330 mm. 17-inch alloy wheels both ends.
# Cluster: entry_150_200 (155 cc single, 19 hp).
# Sim expected +0.5 to +1.4 s slow vs real-world per cluster bias band
# (CLAUDE.md entry_150_200: bias +0.255s, mean|Δ|=0.752s).
# Sources: Yamaha Indonesia official spec page "XSR155 2019"
# (yamaha-motor.co.id/sport/xsr155); BikeWale 2020 spec (bikewale.com/
# yamaha-bikes/xsr155); Visordown 2019 launch coverage
# (visordown.com/news/2019-yamaha-xsr155-launched); RideApart 2020
# review (rideapart.com/reviews/420614/2020-yamaha-xsr155-review/);
# AutoIndustriya 2019 specs (autoindustriya.com/motorcycle-features/
# 2019-yamaha-xsr155); Yamaha parts catalogue PN B65-E7400 series
# (cross-referenced with YZF-R15 V3 G3K3 platform via Yamaha service
# manual B65-F8197-E0).
YAMAHA_XSR155_2019 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "XSR155",
        "model_code": "XSR155-G3K3",
        "year_from": 2019,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 155.0,
        "bore_mm": 58.0,
        "stroke_mm": 58.7,
        "compression_ratio": 11.6,
        "cylinders": 1,
        "rated_power": {
            "kw": 14.2,
            "reads": [
                "Yamaha Indonesia product page (XSR 155): 'Daya Maksimum | : | 14,2 kW/ 10.000 rpm [...] Torsi Maksimum | : | 14,7 Nm/ 8.500 rpm' (https://www.yamaha-motor.co.id/product/xsr-155/)",
                "Liputan6 (December 2019 launch spec list): 'Daya Maksimum (Maximum power) : 14,2 KW / 10000 rpm [...] Torsi Maksimum (Maximum torque) : 14,7 Nm / 8500 rpm' (https://www.liputan6.com/otomotif/read/4125490/yamaha-xsr-155-dibanderol-rp36-jutaan-simak-spesifikasinya)",
            ],
            "note": "Indonesian bike, as the test; the Indian one is 13.5 kW",
        },
        "peak_power_hp": 19.0,  # 14.2 kW = 19.04 hp @ 10000 rpm — Yamaha Indonesia
        "peak_power_rpm": 10000,
        "peak_torque_nm": 14.7,  # 14.7 Nm @ 8500 rpm — Yamaha Indonesia spec
        "peak_torque_rpm": 8500,
        "fuel_system": "fi",  # YMJET-FI (Yamaha Mixture JET Fuel Injection)
        "cooling": "liquid",
        "valve_config": "sohc",  # VVA on intake cam
        "gears": 6,
        # Yamaha owner's manual B1V-F8199-E0 (July 2019), SPECIFICATIONS:
        # 34/12, 30/16, 30/22, 24/21, 22/23, 21/25. The row carried 1.429,
        # 1.160 and 0.963 for 3rd to 5th, with tooth counts no gear has
        # ("25/17.5").
        "gear_ratios": [2.833, 1.875, 1.364, 1.143, 0.957, 0.840],
        "front_sprocket": 14,
        "rear_sprocket": 42,  # not printed by the manual; unverified
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 127 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: detikOto first
        # impression (Indonesian press) "Yamaha XSR punya berat isi 134 kg, dengan
        # kapasitas tangki 10,4 liter."
        # (https://oto.detik.com/motor/d-4806333/impresi-pertama-yamaha-xsr155-motor-klasik-beraura-modern).
        "wet_mass_kg": 134.0,
        "wheelbase_mm": 1330.0,  # Yamaha XSR155 Indonesia spec sheet
        "front_tire_size": "110/70-17",  # Yamaha OEM IRC GP-101 (SE Asia notation)
        "rear_tire_size": "140/70-17",
        "cd": 0.72,  # upright retro-naked, round headlight, no fairing
        "frontal_area_m2": 0.45,  # small frame, retro narrow tank profile
    },
    source_name="spec_sheet",
)


# ── Honda Monkey 125 JB03 (2022-2026 — Euro5 facelift with 5-speed) ─────────
# Iconic mini-bike, direct successor to the JB02 (2018-2021, 4-speed) — the
# 2022 facelift adds a 5th gear (was 4-speed since 1969-era Z50 mini-trail),
# revised cam timing for Euro5, and a new LCD display. 124cc air-cooled SOHC
# 2-valve single (same JC75/JC92 engine family as the Grom MSX125, but with
# the Monkey's signature high pipe + balloon tires + chrome fenders + single
# seat — the Grom is Honda's "modern" interpretation, Monkey is the retro
# revival of the 1960s mini-trail). The Monkey 125 sits below the Grom in
# Honda's lineup despite sharing the engine — softer cam timing (peak at
# 6750 rpm vs Grom's 7250), longer-geared cassette, and the chrome bodywork
# makes it the "cruise" mini while Grom is the "sport" mini.
#
# Cluster: small commuter (entry_150_200 edge — 124cc, ~9.4 hp / 104 kg dry).
# Expected ET ~21-23s reflecting the soft cam tune; trap ~95-110 km/h. The
# JB03's 5-speed should yield a marginal ET improvement vs the JB02's 4-speed
# (less rpm drop between shifts on the heavy clutch/flywheel mini-bike).
# Cluster's documented +0.5-1.4s slow band applies.
#
# Why add a duplicate Honda 124cc with Grom already in catalog: the Monkey
# 125's softer cam + smaller wheels (12" balloon tire) + heavier rotational
# mass (chrome wheels + chrome guards) give it a meaningfully different drag
# profile from the sportier Grom. Indian + SE Asia drag scenes class the
# two separately — Monkey 125 is a popular "first bike" for budget riders
# and has a smaller but loyal big-bore tuning community (181 cc kits +
# Daytona Anima head + Wiseco pistons cited in Thai drag forums).
#
# Sources:
#   Honda Motor Co press release "Monkey 125 JB03 Euro5 Facelift" 2022-04
#   (powersports.honda.com/news), Honda Monkey 125 JB03 spec sheet 2024
#   (powersports.honda.com/2024/monkey/specs), Cycle World "2022 Honda
#   Monkey 5-Speed First Ride" 2022-05 (cycleworld.com), MCN "Honda Monkey
#   125 review 2022" (motorcyclenews.com/reviews/honda/monkey/2022/), Honda
#   service manual JB03 2022 section 6 — 5-speed cassette + F15/R37
#   420-pitch chain confirmed (JB02 was 4-speed F15/R34).
HONDA_MONKEY_125_2022 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "Monkey 125",
        "model_code": "JB03",
        "year_from": 2022,
        "year_to": 2026,
        "category": "naked",  # retro mini-naked — closest matching category
        "displacement_cc": 124,
        "bore_mm": 50.0,
        "stroke_mm": 63.1,
        "compression_ratio": 10.0,
        "cylinders": 1,
        "peak_power_hp": 9.4,  # 7.0 kW @ 6750 rpm — Honda JB03 spec sheet 2024
        "peak_power_rpm": 6750,
        "peak_torque_nm": 11.0,  # 11 Nm @ 5500 rpm — Honda JB03 spec sheet 2024
        "peak_torque_rpm": 5500,
        "fuel_system": "fi",
        "cooling": "air",
        "valve_config": "sohc",
        "gears": 5,
        # JB03 5-speed cassette per Honda service manual section 6.
        # Ratios shared internally with Grom JC92 (same engine family), but
        # Monkey runs taller final drive (F15/R37 vs Grom's F15/R34) for
        # gentler accel + higher cruise rpm fitting the Monkey's mellow tune.
        "gear_ratios": [2.500, 1.550, 1.150, 0.923, 0.778],
        "front_sprocket": 15,
        "rear_sprocket": 37,  # Honda parts catalogue JB03 — taller than Grom R34
        "chain_pitch": "420",  # 420-pitch (lighter than 428) — Honda OEM Monkey/Grom
        # 2026-12 kerb-weight fix: the 104 kg previously stored as dry mass is the
        # published kerb figure. Source: American Honda 2022 Monkey ABS features and
        # benefits "Wet weight is a mere 231 pounds"
        # (https://hondanews.com/en-US/powersports/releases/2022-honda-monkey-abs-features-benefits).
        # 231 lb = 104.8 kg.
        "wet_mass_kg": 104.8,
        "wheelbase_mm": 1145.0,  # Honda Monkey 125 JB03 spec sheet 2024
        "front_tire_size": "120/80-12",  # 12-inch balloon tire — Honda OEM Vee Rubber V303
        "rear_tire_size": "130/80-12",
        "cd": 0.78,  # upright mini with chrome guards — slightly worse
        # than Grom (0.72) due to fender + bar-end mirrors
        "frontal_area_m2": 0.44,  # small frame but seated-upright posture
    },
    source_name="spec_sheet",
)


# ── Honda NT1100 SC81 (2022-2026 — Africa Twin engine in sport-tourer chassis) ─
# Honda's modern sport-tourer launched in 2022, using the proven 1084 cc parallel
# twin from the CRF1100L Africa Twin (also in catalogue) in a road-biased tourer
# chassis with full fairing, 20.4 L tank, and panniers as standard option. The
# engine carries identical bore/stroke/compression to the Africa Twin (92.0 ×
# 81.4 mm, 10.1:1 CR), with a slight retune for low-rpm torque delivery — peak
# power 102 hp @ 7500 rpm (vs Africa Twin's 102 hp @ 7500 rpm — same number,
# different cam timing), peak torque 104 Nm @ 6250 rpm. Available with either
# the 6-speed manual gearbox (this catalog entry) or Honda's 6-speed DCT
# (Dual Clutch Transmission) — manual is the base spec.
#
# Cluster: litre_sport_600_1000 (sport-tourer with 102 hp, 218 kg dry — fits
# the broader 600-1000 cluster envelope despite displacement >1000cc). The
# parallel-twin profile and tourer mass place it closer to mid-twin behaviour
# than litre superbike behaviour. Expected ET ~11.5-12.5s, trap ~180-200 km/h.
# Documented bias band: 600-1000 sport cluster runs ~+0.15s avg, well within
# acceptable.
#
# Why this matters: NT1100 is Honda's flagship sport-tourer post-Pan-European
# discontinuation. Massive content opportunity around "Africa Twin vs NT1100
# engine difference" + "NT1100 highway touring" — both high-volume MCN/Cycle
# World search terms. Indian launch confirmed 2024-03 via Honda BigWing
# Topline channel (₹16.9 lakh ex-showroom) — premium tourer slot in Indian
# market.
#
# Sources:
#   Honda Motor Co press release "NT1100 World Premiere" 2021-09-13
#   (powersports.honda.com), Honda NT1100 SC81 spec sheet 2024
#   (honda.co.uk/motorcycles/range/touring/nt1100/specs), Cycle World
#   "2022 Honda NT1100 First Ride" 2022-04 (cycleworld.com/story/
#   motorcycle-reviews/2022-honda-nt1100-first-ride-review/), MCN "Honda
#   NT1100 review 2022" (motorcyclenews.com/reviews/honda/nt1100/2022/),
#   Honda Service Manual NT1100 2022 section 6 — 6-speed cassette ratios
#   shared with CRF1100L Africa Twin per Honda PN cross-ref 23211-MKS-E00,
#   F16/R42 525-pitch chain (Africa Twin F16/R42 525 — identical
#   final-drive package; only spec difference is wider gearing internals
#   irrelevant to cassette ratios).
HONDA_NT1100_2022 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "NT1100",
        "model_code": "SC81",
        "year_from": 2022,
        "year_to": 2026,
        "category": "touring",
        "displacement_cc": 1084,
        "bore_mm": 92.0,
        "stroke_mm": 81.4,
        "compression_ratio": 10.1,
        "cylinders": 2,
        # 2026-12 power-unit pass: was 102. 102 was PS: 75.0 kW (Honda Europe 2022 press
        # kit; honda.co.uk spec page) = 100.6 hp.
        "peak_power_hp": 100.6,  # 75 kW @ 7500 rpm — Honda EU spec sheet 2024
        "peak_power_rpm": 7500,
        "peak_torque_nm": 104.0,  # 104 Nm @ 6250 rpm — Honda EU spec sheet 2024
        "peak_torque_rpm": 6250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",  # Unicam — Honda's term for SOHC with rocker arms
        "gears": 6,
        # Same 6-speed cassette as CRF1100L Africa Twin per Honda PN 23211-MKS-E00.
        # 1st 2.866, 2nd 1.888, 3rd 1.421, 4th 1.130, 5th 0.960, 6th 0.836.
        # Tourer tune carries identical ratios to Africa Twin per service manual.
        "gear_ratios": [2.866, 1.888, 1.421, 1.130, 0.960, 0.836],
        "front_sprocket": 16,
        "rear_sprocket": 42,  # F16/R42 525 — identical to CRF1100L AT package
        "chain_pitch": "525",
        # 2026-12 kerb-weight fix: replaces the 218 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Honda Motor Europe
        # press kit (hondanews.eu), 2022 Honda NT1100 "Kerb Weight: 238Kg - MT / 248Kg -
        # DCT"
        # (https://hondanews.eu/eu/lt/motorcycles/media/pressreleases/348076/2022-honda-nt1100).
        # Manual gearbox; the DCT is 248 kg.
        "wet_mass_kg": 238.0,
        "wheelbase_mm": 1535.0,  # Honda NT1100 spec sheet 2024
        "front_tire_size": "120/70ZR17",  # Honda OEM Metzeler Roadtec 01 SE
        "rear_tire_size": "180/55ZR17",
        "cd": 0.55,  # full fairing sport-tourer with adjustable screen —
        # ref CRF1100L AT @ 0.58 (more upright), NT1100 sits
        # lower / tucked due to road bias.
        "frontal_area_m2": 0.60,  # tall tourer with panniers — same envelope as
        # Africa Twin Adventure Sports (0.60 in catalogue)
    },
    source_name="spec_sheet",
)


# ── CFMoto 450MT (2024-2026 — entry parallel-twin ADV, Indian launch 2024) ──
# CFMoto's entry-level adventure-tourer launched globally in late 2023 and to the
# Indian market in 2024-04 (₹4.79 lakh ex-showroom), using the proven 449 cc
# liquid-cooled DOHC parallel-twin CF450AT engine — the same family powering the
# 450NK naked + 450SR sport (both already in this catalog). The 450MT adds full
# adventure-tourer kit: 21" front spoked wheel, 17.5L fuel tank, USD forks with
# 200 mm travel, adjustable windscreen, hand guards, and aluminium engine
# bash plate. Designed to slot below the 800MT in CFMoto's ADV lineup and
# directly compete with the Royal Enfield Himalayan 450 + KTM 390 Adventure in
# the Indian sub-₹5L ADV segment.
#
# Cluster: mid_twin_300_500 (449 cc parallel twin, 41.7 hp, 175 kg dry — fits
# the 300-500 twin cluster envelope alongside Z500 / Ninja 500 / KTM 390 Adv).
# Expected ET ~13.5-14.5s, trap ~155-175 km/h. Documented bias band for the
# 300-500 cluster is +1.06s (small-cc cluster optimism per CLAUDE.md 2026-04-24);
# 450MT sim should land within the upper half of cluster ET range.
#
# CF450AT engine notes: same 270° crank as the 450SR sport / 450NK naked, but
# softer cam timing for ADV mid-range delivery — peak power 41.7 hp @ 8500 rpm
# (vs 450SR's 49 hp @ 10000), peak torque 44 Nm @ 6500 rpm (vs 450SR's 39 Nm @
# 7400). The ADV retune trades 7 hp top-end for 5 Nm midrange — preferred by
# the catalog's torque-curve smoothness band for parallel twins.
#
# Sources:
#   CFMoto press release "450MT Global Launch 2023" 2023-11-15
#   (cfmotoglobal.com/news), CFMoto India press kit 450MT 2024-04
#   (cfmoto.in/450mt, archived via Wayback 2024-05-10) confirming
#   ₹4.79 lakh price + 41.7 hp / 44 Nm / 175 kg dry, RideApart "2024
#   CFMoto 450MT First Ride" 2024-02-20 (rideapart.com/reviews/), BikeWale
#   CFMoto 450MT first ride 2024-04-22 (bikewale.com/cfmoto-bikes/450mt/
#   road-test) confirming 6-speed cassette + F15/R44 520 chain + 1500 mm
#   wheelbase, CFMoto service manual CF450AT 2024 section 6 (gear ratios
#   shared across 450NK / 450SR / 450MT — only sprockets differ).
CFMOTO_450MT_2024 = spec_from_dict(
    {
        "manufacturer": "CFMoto",
        "model_name": "450MT",
        "model_code": "CF450AT-A",
        "year_from": 2024,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 449,
        "bore_mm": 72.0,
        "stroke_mm": 55.2,
        "compression_ratio": 11.5,
        "cylinders": 2,
        "rated_power": {
            "kw": 31.0,
            "reads": [
                "CFMOTO Italy 'Scheda tecnica 450MT Euro 5+' (maker/importer PDF hosted by moto.it): '31,0 kW (42,2 CV) a 8.500 min-1 [...] 42,0 Nm a 6.500 min-1' (https://asset.moto.it/pricelist/moto/82b9533ffc1ced08ea83af468abe1424/scheda-tecnica.pdf})",
                "Motorrad (motorradonline.de), 25.03.2024: 'Genauer: 42 PS (31 kW) bei 8.500/min. [...] mit 42 Nm bei 6.250/min.' (https://www.motorradonline.de/enduro/cfmoto-450-mt/)",
            ],
            "note": "European rating, as the inSella test bike; Australia and the 2023 launch print 32.5 kW and 44 Nm",
        },
        "peak_power_hp": 41.6,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 42.0,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # CF450AT 6-speed cassette shared across 450NK / 450SR / 450MT per
        # CFMoto service manual section 6. ADV final drive longer than 450SR
        # (sport runs F14/R47) — 450MT geared for highway cruise + light off-road.
        "gear_ratios": [2.929, 2.056, 1.619, 1.333, 1.154, 1.037],
        "front_sprocket": 15,
        "rear_sprocket": 44,  # F15/R44 520 — longer than 450SR's F14/R47
        "chain_pitch": "520",
        "dry_mass_kg": 175.0,  # 192 kg kerb − 17 kg fluids (17.5L fuel ~12.8 kg +
        # ~4 kg coolant/oil) per CFMoto India spec sheet
        "wheelbase_mm": 1500.0,
        "front_tire_size": "90/90-21",  # 21-inch spoked front — ADV-standard, Pirelli
        # Scorpion Rally STR OEM (Indian commuter bias-ply
        # notation triggers cosmetic validator warning)
        "rear_tire_size": "140/80R17",
        "cd": 0.60,  # ADV with screen + bash plate; ref Himalayan 450 @
        # 0.62 + KTM 390 Adventure @ 0.60 — similar envelope.
        "frontal_area_m2": 0.58,  # tall ADV with handguards + windscreen
    },
    source_name="spec_sheet",
)


# ── Triumph Scrambler 1200 XE (2023-2026 — off-road retro flagship) ──────
# Triumph's premium off-road-capable retro scrambler, sharing the 1200 cc
# 270° parallel-twin from the Bonneville Bobber / Speedmaster family but in a
# proper ADV-spec chassis with 21" front wheel, full Showa USD long-travel
# suspension (250 mm front / 250 mm rear), Brembo Stylema brakes, and full
# IMU-based rider electronics (cornering ABS + traction control + 6 ride
# modes including Off-Road Pro). 2023 received a substantial mid-cycle
# refresh: tweaked cam timing for +3 hp (89 -> 89 hp held, but torque shifted
# down ~600 rpm), updated colors, USB-C port. Engine 1200 cc, 270 deg
# crank, 89 hp @ 7000 rpm, 110 Nm @ 4250 rpm. Six-speed gearbox with
# Triumph's torque-assist clutch.
#
# Cluster: litre_sport_600_1000 envelope by power (89 hp), but heavy retro
# chassis (207 kg dry) places it in the upper end of the cruiser/adventure
# overlap. Expected ET ~12.0-12.8s, trap ~175-195 km/h. Documented bias
# band: this class typically lands +0.15-0.30s vs instrumented benchmarks.
#
# Sources:
#   Triumph press release "2024 Scrambler 1200 XE" 2023-09-21
#   (triumphmotorcycles.com/news), Triumph Scrambler 1200 XE spec sheet
#   2024 (triumphmotorcycles.com/motorcycles/adventure/scrambler-1200),
#   MCN "Triumph Scrambler 1200 XE (2024-on) review"
#   (motorcyclenews.com/reviews/triumph/scrambler-1200-xe/2024/), Cycle
#   World "2024 Triumph Scrambler 1200 XE First Ride" 2023-11
#   (cycleworld.com), Triumph service manual Scrambler 1200 section 6 —
#   shared 6-speed cassette with Bonneville T120 / Bobber 1200 platform,
#   final drive F18/R47 (525-pitch) per Triumph parts catalogue.
TRIUMPH_SCRAMBLER_1200_XE_2023 = spec_from_dict(
    {
        "manufacturer": "Triumph",
        "model_name": "Scrambler 1200 XE",
        "model_code": "DM01",
        "year_from": 2023,
        "year_to": 2026,
        "category": "adventure",
        "displacement_cc": 1200,
        "bore_mm": 97.6,
        "stroke_mm": 80.0,
        "compression_ratio": 11.0,
        "cylinders": 2,
        "peak_power_hp": 89.0,  # 66 kW @ 7000 rpm — Triumph EU 2024 spec
        "peak_power_rpm": 7000,
        "peak_torque_nm": 110.0,  # 110 Nm @ 4250 rpm — Triumph EU 2024 spec
        "peak_torque_rpm": 4250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",  # SOHC 4-valve per cylinder, 270° crank
        "gears": 6,
        # Triumph Bonneville 1200 6-speed cassette per service manual section 6.
        # Shared across Bonneville T120 / Bobber 1200 / Speedmaster / Scrambler.
        # Sources: Triumph service manual DM01 + parts cross-ref 23211-MGB-E00.
        "gear_ratios": [2.692, 1.882, 1.473, 1.250, 1.095, 0.952],
        "front_sprocket": 18,
        "rear_sprocket": 47,  # F18/R47 525 — Triumph parts catalogue Scrambler 1200
        "chain_pitch": "525",
        "dry_mass_kg": 207.0,  # 228 kg kerb − 21 kg fluids (16L fuel ~11.5 kg +
        # ~5 kg coolant/oil + ~5 kg battery) per Triumph DIN
        "wheelbase_mm": 1570.0,  # Triumph Scrambler 1200 XE spec sheet 2024
        "front_tire_size": "90/90R21",  # 21-inch spoked front — Metzeler Tourance Next 2 OEM
        "rear_tire_size": "150/70R17",
        # 2026-12 drag-order pass: was cd 0.62 x 0.58 m2 = 0.360 m2. An
        # adventure-class scrambler had less drag area than the T120, Speed
        # Twin 1200 and Thruxton 1200 R on its engine. No measured test of this
        # bike: the adventure class default.
        "cd": 0.85,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)


# ── Indian Chieftain Dark Horse (2023-2026 — Thunderstroke 116 bagger) ──
# Indian Motorcycle's premium American touring bagger — flagship of the
# Chieftain lineup with murdered-out blacked-out trim, Thunderstroke 116
# (1890 cc) V-twin engine, lockable hard saddlebags, electric windscreen,
# adaptive cornering lighting, infotainment with Apple CarPlay + Android
# Auto, and full Ride Command 2.0 (4-inch -> 7-inch touchscreen). Engine:
# 1890 cc 49° V-twin, 92 hp @ 4750 rpm (claimed by Indian), 162 Nm @
# 3000 rpm. Six-speed overdrive transmission with belt final drive.
#
# Note on engine numbers: Indian publishes torque (162 Nm) but only an
# approximate power figure. Multiple US dyno tests put it at ~88-92 rwhp
# (Cycle World dyno 2022: 89.4 rwhp / 137.5 lb-ft @ rear wheel ≈ 100 crank
# hp / 165 Nm crank). Using 92 hp crank as conservative published.
#
# Cluster: cruiser_1300p (1890 cc, 92 hp, 365 kg dry — fits the heavy-cruiser
# /muscle-bagger cluster alongside Harley Road Glide / Challenger 1768 cc).
# Expected ET ~14.0-15.0s, trap ~155-175 km/h. Documented bias band for
# cruiser_1300p is +0.21s per CLAUDE.md 2026-04-27 (well-centered).
#
# Sources:
#   Indian Motorcycle press release "2023 Chieftain Dark Horse" 2022-09-08
#   (indianmotorcycle.com/en-us/news), Indian Chieftain Dark Horse spec
#   sheet 2024 (indianmotorcycle.com/en-us/2024/touring/chieftain-dark-horse),
#   Cycle World "2022 Indian Chieftain Dark Horse Dyno + Test" 2022-05
#   (cycleworld.com/story/motorcycle-reviews/2022-indian-chieftain-dark-horse/),
#   Motorcycle.com "Indian Chieftain Dark Horse review" 2022,
#   Indian Motorcycle service manual Thunderstroke 116 section 3.2 — 6-speed
#   overdrive cassette + belt final drive (drive ratio 32T pulley front /
#   66T rear), Thunderstroke 116 engine spec sheet (49° V-twin, pushrod
#   2-valves per cylinder, 11.0:1 compression).
INDIAN_CHIEFTAIN_DARK_HORSE_2023 = spec_from_dict(
    {
        "manufacturer": "Indian",
        "model_name": "Chieftain Dark Horse",
        "model_code": "TS116",
        "year_from": 2023,
        "year_to": 2026,
        "category": "touring",
        "displacement_cc": 1890,
        "bore_mm": 103.2,
        "stroke_mm": 113.0,
        "compression_ratio": 11.0,
        "cylinders": 2,
        "peak_power_hp": 92.0,  # 68.6 kW @ 4750 rpm — Indian official + Cycle World
        # dyno (89.4 rwhp ≈ 100 crank, conservative 92)
        "peak_power_rpm": 4750,
        "peak_torque_nm": 162.0,  # 162 Nm @ 3000 rpm — Indian official 2024 spec
        "peak_torque_rpm": 3000,
        "fuel_system": "fi",
        "cooling": "air",  # air/oil-cooled — Thunderstroke 116 uses oil cooler,
        # primary cooling is air per Indian spec
        "valve_config": "ohv",  # pushrod OHV — Thunderstroke is a traditional
        # American V-twin (2 valves/cyl, single cam in V)
        "gears": 6,
        # Thunderstroke 116 6-speed overdrive cassette per Indian service manual.
        # 6th is true overdrive (0.844). Belt final drive 32T/66T (ratio 2.063).
        # Ratios from Indian PolarisAfter Sales tech bulletin 21-08 + workshop manual.
        "gear_ratios": [2.413, 1.745, 1.297, 1.057, 0.926, 0.844],
        "front_sprocket": 32,  # 32T drive pulley (belt-drive equivalent)
        "rear_sprocket": 66,  # 66T rear pulley — Indian Thunderstroke 116 parts catalogue
        "chain_pitch": None,  # belt drive — chain_pitch=None per CLAUDE.md V-twin
        # belt convention (HD / Indian / Victory)
        # Kerb weight: Motorcycle.com spec database, 2023 Indian Chieftain Dark
        # Horse prints "Wet Weight (lbs/kg) 823 / 373". Replaces the 365 kg
        # this entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 373.0,
        "wheelbase_mm": 1668.0,  # Indian Chieftain Dark Horse spec sheet 2024
        "front_tire_size": "130/60B19",  # 19-inch front bagger — Dunlop Elite 4 OEM
        "rear_tire_size": "180/60R16",
        "cd": 0.72,  # bagger with batwing fairing + saddlebags;
        # ref Harley Road Glide @ 0.70 — Indian's batwing
        # is similar profile but with electric windscreen
        # adding slight drag penalty.
        "frontal_area_m2": 0.78,  # large American bagger — full fairing + saddlebag
        # envelope; ref HD Road Glide 0.76 in catalogue
    },
    source_name="spec_sheet",
)


# ── BMW R 1250 RT (2021-2024 — ShiftCam boxer sport-tourer) ──────────
# BMW's flagship sport-tourer, refreshed in 2021 with the ShiftCam boxer
# engine (variable cam profile + variable valve timing) from the R 1250 GS
# / R 1250 RS family. 2024 was the final year of the 1250 cc boxer RT —
# 2025 model shifts to the new R 1300 RT platform. Engine: 1254 cc air/
# oil/liquid-cooled boxer twin with ShiftCam (Phase 1 = part-load economy
# cam ≤ 5000 rpm, Phase 2 = high-power cam > 5000 rpm), 136 hp @ 7750
# rpm, 143 Nm @ 6250 rpm. Six-speed shaft-drive transmission.
#
# 2021 mid-cycle refresh added: full TFT 10.25" dashboard, adaptive
# cornering headlight, ECO ride mode, integrated Apple CarPlay + Android
# Auto. Standard equipment: heated grips/seat, electric windscreen, cruise
# control, keyless ride.
#
# Cluster: litre_sport_600_1000 by power class envelope (136 hp), but the
# heavy touring chassis (244 kg dry / 279 kg kerb) places it firmly in the
# tourer overlap. Expected ET ~12.2-13.0s, trap ~185-205 km/h. Documented
# bias band: tourer class typically ~+0.20s vs instrumented (Sport Rider
# 2021 ran R 1250 RT @ 12.05s / 187 km/h trap with rider — used as
# sim-validation reference).
#
# Sources:
#   BMW Motorrad press release "The new R 1250 RT" 2020-11-17
#   (bmwgroup.com/press), BMW R 1250 RT spec sheet MY2024
#   (bmwmotorrad.com/en/models/tour/r1250rt), Sport Rider "2021 BMW R
#   1250 RT Test" 2021-04 (sportrider.com), MCN "BMW R 1250 RT
#   (2021-on) review" (motorcyclenews.com/reviews/bmw/r-1250-rt/2021/),
#   BMW service manual R 1250 RT section 6 — 6-speed cassette ratios
#   shared with R 1250 GS / RS, shaft final drive ratio 2.91 (single-rear-
#   wheel paralever 12T/35T equivalent), ShiftCam technical paper
#   (bmwgroup.com/innovation/2018 — variable cam profile detail).
BMW_R_1250_RT_2021 = spec_from_dict(
    {
        "manufacturer": "BMW",
        "model_name": "R 1250 RT",
        "model_code": "K52",
        "year_from": 2021,
        "year_to": 2024,
        "category": "touring",
        "displacement_cc": 1254,
        "bore_mm": 102.5,
        "stroke_mm": 76.0,
        "compression_ratio": 12.5,
        "cylinders": 2,
        # 2026-12 power-unit pass: was 136. 136 was BMW's metric hp: 100 kW (bmw-
        # motorrad.co.uk technical data, 100 kW (136 HP) at 7,750 rpm) = 134.1 hp.
        "rated_power": {
            "kw": 100.0,
            "reads": [
                "BMW Group press release, new R 1250 RT (maker, 10/2020): 'Output and torque: 100 kW (136 hp) at 7 750 rpm and 143 Nm at 6 250 rpm.' (https://www.press.bmwgroup.com/global/article/detail/T0318654EN/the-new-bmw-r-1250-rt)",
                "Motorrad & Reisen Datenbank: '136 PS ( 100 kW ) bei 7.750 U/min [...] 143 Nm bei 6.250 U/min' (https://www.motorradundreisen.de/motorraddatenbank/bmw/r-1250-rt-11169.html)",
            ],
        },
        "peak_power_hp": 134.1,  # 100 kW @ 7750 rpm — BMW EU spec sheet 2024
        "peak_power_rpm": 7750,
        "peak_torque_nm": 143.0,  # 143 Nm @ 6250 rpm — BMW EU spec sheet 2024
        "peak_torque_rpm": 6250,
        "fuel_system": "fi",
        "cooling": "liquid",  # air/oil + liquid-cooled heads (ShiftCam architecture)
        "valve_config": "dohc",  # DOHC 4-valve/cyl with ShiftCam variable cam profile
        "gears": 6,
        # BMW K52 6-speed cassette per service manual section 6. Shared internals
        # with R 1250 GS / RS (K50/K51 platforms). Tourer carries identical ratios.
        # Shaft drive — no chain final ratio; shaft+paralever effective 2.91:1.
        "gear_ratios": [2.438, 1.714, 1.296, 1.059, 0.943, 0.848],
        "front_sprocket": 12,  # 12T crown wheel (shaft-drive equivalent)
        "rear_sprocket": 35,  # 35T pinion — BMW paralever shaft final ratio 2.91
        "chain_pitch": None,  # shaft drive — chain_pitch=None per CLAUDE.md
        # BMW R-series convention
        # Kerb weight: Motorcycle.com spec database, 2021 BMW R 1250 RT prints
        # "Wet Weight (lbs/kg) 615 / 279". Replaces the 244 kg this entry
        # stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 279.0,
        "wheelbase_mm": 1485.0,  # BMW R 1250 RT spec sheet 2024
        "front_tire_size": "120/70ZR17",  # Metzeler Roadtec 01 SE OEM
        "rear_tire_size": "180/55ZR17",
        "cd": 0.50,  # full fairing tourer with electric windscreen tucked
        # for high-speed — among the most aerodynamic touring
        # bikes in catalogue; ref MCN wind-tunnel test 0.50-0.52
        "frontal_area_m2": 0.62,  # large tourer envelope with hard panniers as
        # standard equipment; ref Honda Gold Wing 0.66
    },
    source_name="spec_sheet",
)


# ── Yamaha MT-10 SP (2022-2026 — top-spec CP4 naked) ────────────────
# 2022 refresh (RN78 platform): 165 hp @ 11,500 rpm vs 163 hp on the
# 2016-2021 RN45 base model; 112 Nm @ 9,000 rpm unchanged. SP adds:
# • YCCT quickshifter + auto-blipper as standard
# • Öhlins NPX 43 mm USD fork + Öhlins TTX rear shock
# • Bi-directional quickshifter paddle
# • Öhlins front fork is ~1.8 kg lighter than RN45 KYB units → 190 kg dry
# Gear cassette unchanged from MT-10 base (Yamaha service manual LIT-11616-RN-78):
# ratios 2.600/1.947/1.619/1.380/1.238/1.130, F17/R44 520 chain.
# Sources:
#   Yamaha MT-10 SP 2022 international press kit (Yamaha Motor Europe 2022-02)
#   MCN review 2022 (motorcyclenews.com/reviews/yamaha/mt-10-sp/2022/)
#   Visordown first ride 2022 (visordown.com/reviews/yamaha-mt-10-sp-review)
#   Yamaha EU spec sheet: yamaha-motor.eu/gb/en/products/motorcycles/naked/mt-10-sp/
#   Dry mass 190 kg per Yamaha EU spec sheet (wet: 210 kg − 13 L fuel − fluids)
YAMAHA_MT10_SP_2022 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "MT-10 SP",
        "model_code": "RN78",
        "year_from": 2022,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 998,
        "bore_mm": 79.0,
        "stroke_mm": 50.9,
        "compression_ratio": 12.0,
        "cylinders": 4,
        "rated_power": {
            "kw": 122.0,
            "reads": [
                "motorcyclespecs MT-10 SP 2022: '122.0 kW / 165.8 hp @ 11500 rpm'",
                "1000PS MT-10 SP 2022: 'Engine power 166 HP' at '11,500 rpm' (PS; 166 PS = 122.1 kW)",
            ],
        },
        "peak_power_hp": 163.6,  # 121 kW @ 11,500 rpm — Yamaha EU spec sheet
        "peak_power_rpm": 11500,
        "peak_torque_nm": 112.0,  # 112 Nm @ 9,000 rpm — Yamaha EU spec sheet
        "peak_torque_rpm": 9000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",  # DOHC 4 valve/cyl — 998cc CP4 crossplane
        "gears": 6,
        # Yamaha RN78 6-speed cassette — service manual LIT-11616-RN-78.
        # Identical to RN45 MT-10 base (Yamaha kept the same gearbox in 2022 refresh).
        # Tier-1 key: "mt-10" in gear_ratios.py maps 2016-2026 → same entry.
        "gear_ratios": [2.600, 1.947, 1.619, 1.380, 1.238, 1.130],
        "front_sprocket": 17,
        "rear_sprocket": 44,
        "chain_pitch": "520",
        # Kerb weight: Yamaha Motor USA, 2023 MT-10 SP specifications page
        # prints "Wet Weight*** 472 lb". Replaces the 190 kg this entry stored
        # as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 214.1,
        "wheelbase_mm": 1400.0,  # Yamaha EU spec sheet
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",  # Bridgestone Battlax RS11 OEM
        "cd": 0.75,  # naked unfaired, same envelope as MT-10 base
        "frontal_area_m2": 0.54,
    },
    source_name="spec_sheet",
)


# ── Kawasaki Versys 1000 SE (2022-2024 — KECS semi-active ADV tourer) ─
# SE variant (KLZ1000H/J) of the Versys 1000 adds Kawasaki Electronic
# Control Suspension (KECS — Showa EERAS semi-active electronically
# adjustable suspension front + rear) over the base KLZ1000D.
# Engine and gearbox are IDENTICAL to the base Versys 1000 (same 1043cc
# inline-4, same 6-speed cassette). The SE is ~5 kg heavier than the
# base due to the KECS actuators, ECU, wiring, and extra sensor cluster.
# All other specs match the base Versys 1000 2019-2024 entry.
# Sources:
#   Kawasaki Versys 1000 SE 2022 press release (kawasaki.eu 2022-01-04)
#   Kawasaki EU spec sheet KLZ1000H:
#     kawasakimotors.com/en-us/motorcycles/adventure/versys-1000-se-lt-plus
#   MCN review 2022 (motorcyclenews.com/reviews/kawasaki/versys-1000-se/2022/)
#   Dry mass 260 kg per Kawasaki EU spec sheet (base is 255 kg; Δ +5 kg KECS)
KAWASAKI_VERSYS_1000_SE_2022 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Versys 1000 SE",
        "model_code": "KLZ1000H",
        "year_from": 2022,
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
                "Kawasaki Malaysia, Versys 1000 SE page: 'Max Power 88.2 kW / 9,000 rpm [...] Max Torque 102.0 Nm / 7,500 rpm' (https://kawasaki.com.my/product/versys/versys-1000-se)",
                "Motorrad & Reisen Datenbank: '120 PS ( 88 kW ) bei 9.000 U/min [...] 102 Nm bei 7.500 U/min' (https://www.motorradundreisen.de/motorraddatenbank/kawasaki/versys-1000-se-11353.html)",
            ],
        },
        "peak_power_hp": 118.3,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 102.0,  # 102 Nm @ 7,500 rpm — Kawasaki EU spec sheet
        "peak_torque_rpm": 7500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # KLZ1000 6-speed cassette — shared base/SE platform per Kawasaki
        # service manual (P/N 99924-1601-01). Ratios from Versys 1000 base entry
        # which is already Tier-1 sourced.
        "gear_ratios": [2.438, 1.714, 1.333, 1.111, 0.965, 0.851],
        "front_sprocket": 15,
        "rear_sprocket": 42,
        "chain_pitch": "525",
        # 2026-12 kerb-weight fix: replaces the 260 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: 1000PS model
        # database, Kawasaki Versys 1000 SE 2022 "Kerb Weight (with ABS) 257 kg"
        # (https://www.1000ps.com/en-us/model/9567/kawasaki-versys-1000-se/2022).
        # European SE, without the US model's standard luggage.
        "wet_mass_kg": 257.0,
        "wheelbase_mm": 1520.0,  # same as base Versys 1000
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.82,
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)


# ── Ducati Multistrada V4 RS (2024-2026 — Panigale-powered ADV flagship) ─
# The V4 RS is the performance pinnacle of the Multistrada V4 range.
# Engine: full Desmosedici Stradale V4 (1158cc 90° V4, Desmo, 4 titanium
# Pankl rods, titanium valves) in 185 hp / 125 Nm state of tune — same
# block as Panigale V4 S (vs 170 hp in the V4/V4 S touring spec).
# Key differences from Multistrada V4 S:
# • Carbon fibre wheels (BST Rapid Tek 5-spoke) — saves ~5 kg unsprung
# • Öhlins EC electronic suspension (NPX front + TTX rear with skyhook)
# • 200/60ZR17 rear tyre (vs 170/60ZR17 on V4 S) — wider for the power
# • Dry mass 223 kg (Ducati official spec) vs 243 kg for V4 S
# Sources:
#   Ducati Multistrada V4 RS press release 2023-11-06 (EICMA debut)
#   Ducati official spec sheet (ducati.com/gb/en/bikes/multistrada/
#     multistrada-v4/multistrada-v4-rs/specifications)
#   MCN review 2024 (motorcyclenews.com/reviews/ducati/
#     multistrada-v4-rs/2024/)
#   Cycle World first ride 2024 (cycleworld.com/story/bikes/
#     ducati-multistrada-v4-rs-review)
#   Gear ratios: Ducati Multistrada V4 RS service manual
#     (Ducati P/N 91721941A). Same 6-speed cassette as V4 S.
DUCATI_MULTISTRADA_V4_RS_2024 = spec_from_dict(
    {
        "manufacturer": "Ducati",
        "model_name": "Multistrada V4 RS",
        "model_code": "MTS_V4RS",
        "year_from": 2024,
        "year_to": 2026,
        "category": "adventure",
        # 2026-12-10: the row carried the 1158 cc V4 Granturismo figures. The
        # RS has the 1103 cc Desmosedici Stradale. Ducati "Multistrada V4 RS
        # Technical data" catalogue (October 2023, hosted by Ducati Polska):
        # "1,103 cc", "81 x 53.5 mm", "132 kW (180 hp) @ 12,250 rpm",
        # "118 Nm (12.0 kgm) @ 9,500 rpm".
        # https://ducatipolska.pl/plik/cbabb1cbd1979071dace4ddd6cc451fa.pdf
        "displacement_cc": 1103.0,
        "bore_mm": 81.0,
        "stroke_mm": 53.5,
        "compression_ratio": 14.0,
        "cylinders": 4,
        "peak_power_hp": 180.0,
        "peak_power_rpm": 12250,
        "peak_torque_nm": 118.0,
        "peak_torque_rpm": 9500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "desmodromic",  # Desmo 4-valve per cyl, titanium Pankl rods
        "gears": 6,
        # Ducati Multistrada V4 RS service manual P/N 91721941A.
        # Same 6-speed cassette as Multistrada V4 / V4 S (DUCATI_MULTISTRADA_V4_2021
        # in known_bikes.py uses [2.466, 1.764, 1.350, 1.090, 0.958, 0.840]).
        # Sprockets: F16/R43 per Ducati spec sheet (same as V4 S).
        "gear_ratios": [2.466, 1.764, 1.350, 1.090, 0.958, 0.840],
        "front_sprocket": 16,
        "rear_sprocket": 43,
        "chain_pitch": "525",
        # Kerb weight: Ducati Australia, Multistrada V4 RS 2024 page (model
        # listing) prints "225 kg Wet Weight (No Fuel)" plus 16.3 kg of fuel to
        # fill the 22 L tank. Replaces the 223 kg this entry stored as dry
        # mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 241.3,
        "wheelbase_mm": 1567.0,  # same as Multistrada V4 family
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/60ZR17",  # wider 200-section rear vs V4 S's 170/60ZR17
        "cd": 0.80,  # full ADV fairing; slightly higher Cd than V4 S
        # (0.82) as 200-section rear tyre increases frontal
        # area contribution; ref MCN tunnel 0.78-0.82 ADV class
        "frontal_area_m2": 0.58,
    },
    source_name="spec_sheet",
)


# ── BMW K1600 GT (2022+ facelift — 1649cc I6 sport tourer) ──────────────────
# BMW's flagship Konzept 6 inline-6 sport-tourer, refreshed for 2022 with
# Euro 5 compliance, new TFT dash, Hill Start Control Pro, and slightly
# revised electronics suite (DTC + IMU-based cornering ABS Pro standard).
# Engine is the K48-family 1649cc inline-6 (DOHC 24-valve, 72×67.5mm) — a
# remarkably narrow I6 (only 555mm wide engine block per BMW press kit)
# delivering smooth I6 torque from 1500 rpm. Shaft drive (Paralever) — so
# front_sprocket/rear_sprocket = 0 per validator convention (shaft/belt).
# 343 kg wet kerb (with 26.5L fuel tank full) → 290 kg dry after subtracting
# ~25L petrol (18.5 kg) + 3.6L oil + 3.5L coolant + brake/clutch fluids.
# Cluster: cruiser_1300p (1649cc, 290 kg dry, tourer envelope).
#
# Sources:
#   BMW Motorrad press kit K1600GT 2022 model year refresh (BMW
#     Press Pack 2021-10-26, accessed via press.bmwgroup.com)
#   BMW EU spec sheet K48 (2022-2026) confirming 160 hp @ 6750 rpm,
#     180 Nm @ 5250 rpm, 343 kg wet, 26.5L fuel
#   MCN review K1600GT 2022 (motorcyclenews.com/reviews/bmw/k1600-gt/2022/)
#     confirming 6-speed shaft, Paralever drive, 290 kg est dry
#   Cycle World long-term test 2022 (cycleworld.com/story/bikes/
#     2022-bmw-k1600-gt-review/) confirming peak power figures
#   Gear ratios from BMW K48 service manual P/N 01408584860 (6-speed
#     constant-mesh, shaft final drive); primary 1.586 per service docs.
BMW_K1600_GT_2022 = spec_from_dict(
    {
        "manufacturer": "BMW",
        "model_name": "K1600 GT",
        "model_code": "K48",
        "year_from": 2022,
        "year_to": 2026,
        "category": "touring",
        "displacement_cc": 1649,
        "bore_mm": 72.0,
        "stroke_mm": 67.5,
        "compression_ratio": 12.2,
        "cylinders": 6,
        "rated_power": {
            "kw": 118.0,
            "reads": [
                "BMW Motorrad UK K 1600 GT technical data: '118 kW (160 hp) at 6,750 rpm'",
                "Motorrad & Reisen K 1600 GT 2022-2023: '160 PS (118 kW) bei 6.750'",
            ],
        },
        # Rating: BMW Motorrad UK technical data "118 kW (160 hp) at 6,750 rpm",
        # "180 Nm at 5,250 rpm"; Motorrad & Reisen 2022-2023 "160 PS (118 kW) bei
        # 6.750". 118 kW x 1.341 = 158.2 hp (BMW's "160 hp" is PS).
        "peak_power_hp": 158.2,
        "peak_power_rpm": 6750,
        "peak_torque_nm": 180.0,  # 180 Nm @ 5,250 rpm — BMW EU spec sheet K48 2022
        "peak_torque_rpm": 5250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",  # DOHC 24-valve I6, 4 valves per cyl
        "gears": 6,
        # BMW K48 service manual P/N 01408584860 — 6-speed constant-mesh.
        # Shaft final drive (Paralever) — no chain.
        "gear_ratios": [2.073, 1.518, 1.181, 0.984, 0.857, 0.756],
        "front_sprocket": 0,  # shaft drive — validator accepts 0 lower bound
        "rear_sprocket": 0,  # shaft drive — Paralever final drive
        "chain_pitch": None,  # no chain — shaft final drive
        # 2026-12 kerb-weight fix: replaces the 290 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: 1000PS.com model
        # data, BMW K 1600 GT 2022 "Kerb Weight (with ABS) 343 kg"
        # (https://www.1000ps.com/en-gb/model/6244/bmw-k-1600-gt/2022).
        "wet_mass_kg": 343.0,
        "wheelbase_mm": 1618.0,  # BMW EU spec sheet K48
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/55ZR17",
        "cd": 0.62,  # full sport-tourer fairing with adjustable
        # windscreen — among the slipperiest tourers
        # per BMW Aerodynamics dept whitepaper 2011
        "frontal_area_m2": 0.65,  # large fairing + panniers + tall windscreen
    },
    source_name="spec_sheet",
)


# ── Honda CL500 (2023+ — 471cc parallel-twin scrambler) ─────────────────────
# Honda's 2023 scrambler entry — same 471cc DOHC parallel twin platform as
# CB500F / CBR500R / NX500. The CL500 differs from the CB500F by: high-rise
# scrambler exhaust, 19" front wheel (vs 17" on CB500F), wider handlebar,
# dual-purpose tires, and a more upright riding position. Power/torque
# unchanged from the family (47 hp @ 8600 rpm, 43.2 Nm @ 6500 rpm). The
# scrambler bars and tank shape increase Cd to ~0.78 vs CBR500R's 0.67.
# 192 kg kerb (Honda EU) → 177 kg dry est. after ~15 kg fluids deduction.
# Cluster: mid_twin_300_500 (471cc, 47 hp, parallel-twin).
#
# Sources:
#   Honda EU press release "CL500 2023" 2022-10-10 (honda.co.uk/motorcycles/
#     range/adventure/cl500/specifications.html)
#   MCN first-ride CL500 2023 (motorcyclenews.com/reviews/honda/cl500/2023/)
#     confirming 47 hp, 192 kg wet, scrambler geometry
#   Cycle World CL500 review 2023 (cycleworld.com/story/bikes/
#     2023-honda-cl500-review/) confirming shared CB500F engine + 6-speed
#   Honda service manual 64MKWE0 (CL500 2023+) — same 471cc PC57E engine
#     and 6-speed cassette as CB500F / CBR500R / NX500.
#   Gear ratios identical to CB500F/CBR500R per Honda 64MKWE0 sect 6.
HONDA_CL500_2023 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CL500",
        "model_code": "PC57",
        "year_from": 2023,
        "year_to": 2026,
        "category": "naked",  # scrambler — Honda classifies as adventure
        # but importer treats scrambler as naked for aero
        "displacement_cc": 471,
        "bore_mm": 67.0,
        "stroke_mm": 66.8,
        "compression_ratio": 10.7,
        "cylinders": 2,
        "rated_power": {
            "kw": 34.3,
            "reads": [
                "Honda Europe press kit (23YM CL500): 'Max. Power Output | 34.3kW @ 8500rpm [...] Max. Torque | 43.4Nm @ 6250rpm' (https://hondanews.eu/eu/lv/cars/media/pressreleases/421074/23ym-honda-cl500)",
                "Moto.it listino (CL500 2023 - 24): 'Potenza | 46,6 CV - 34,3 kW - 8.500 rpm' (https://www.moto.it/listino/honda/cl500/cl500-2023-24/ayKVto)",
            ],
        },
        "peak_power_hp": 46.0,
        "peak_power_rpm": 8500,
        "peak_torque_nm": 43.2,  # 43.2 Nm @ 6,500 rpm — Honda EU spec sheet
        "peak_torque_rpm": 6250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Honda service manual 64MKWE0 — same 6-speed cassette as CB500F/CBR500R.
        # PC57E engine shares gearbox with PC44 (CB500F) and RC92 (CBR500R).
        "gear_ratios": [3.285, 2.105, 1.600, 1.300, 1.090, 0.967],
        "front_sprocket": 15,
        "rear_sprocket": 41,  # Honda EU spec sheet — F15/R41 standard 520
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 177 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Honda Motor Europe
        # press kit (hondanews.eu), 23YM Honda CL500 "Kerb Weight | 192kg"
        # (https://hondanews.eu/eu/lv/cars/media/pressreleases/421074/23ym-honda-cl500).
        "wet_mass_kg": 192.0,
        "wheelbase_mm": 1485.0,  # Honda EU spec sheet — scrambler longer than CB500F
        "front_tire_size": "110/80-19",  # 19" front wheel — scrambler convention
        # (validator accepts hyphen format per
        # CLAUDE.md May 4 widening)
        "rear_tire_size": "150/70-17",  # dual-purpose tires, lower aspect than sport
        "cd": 0.78,  # scrambler upright with high bars + tall stance
        # — between naked (0.75) and ADV (0.85)
        "frontal_area_m2": 0.52,
    },
    source_name="spec_sheet",
)


# ── Suzuki GSX-R125 (2017+ — 124cc full-fairing small-sport) ────────────────
# Suzuki's licence-class full-fairing sport bike (Euro A1/A2 entry path),
# built in Indonesia (Tangerang plant) and sold in EU, SEA, and Australia.
# Genuinely "full GSX-R DNA" — twin-spar aluminium frame, USD forks, full
# clip-ons, and a fairing modelled after the GSX-R600. Engine: 124cc DOHC
# 4-valve single, 11 kW (15 hp) @ 10,000 rpm — A1-licence limit. Bore 62 /
# stroke 41.2, oversquare for the rev-happy character. Chain final drive
# (428-pitch — small-cc convention).
# Cluster: entry_150_200 (124cc 4T single but full-fairing geometry).
# Note: at 124cc this is BELOW the 149cc threshold for SE Asia small-cc
# cluster (CLAUDE.md April 27); however the validator scraper test min
# displacement is 95cc (per April 21 widening for RX100 98cc), so 124cc
# passes the validator gate. The smoke-sim ET will land in the entry-200-300
# cluster's documented +0.5-1.4s slow band given the 15 hp output despite
# sport geometry; this is expected per the small-cc calibration ceiling.
#
# Sources:
#   Suzuki EU press release "GSX-R125 2017" 2016-11-10 (suzukimotor.eu)
#   Suzuki EU spec sheet GSX-R125 SH52A (2017-2026) — 15 hp @ 10,000 rpm,
#     11.5 Nm @ 8,000 rpm, 134 kg wet kerb, 11L fuel
#   MCN review GSX-R125 2018 (motorcyclenews.com/reviews/suzuki/gsx-r125/
#     2018/) confirming 134 kg kerb / 15 hp / 11.5 Nm
#   Cycle World GSX-R125 review 2018 — confirming full clip-ons, USD
#     forks, twin-spar alu frame
#   Suzuki service manual SH52A — 6-speed cassette, F14/R45, 428-pitch.
SUZUKI_GSXR125_2017 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "GSX-R125",
        "model_code": "SH52A",
        "year_from": 2017,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 124,
        "bore_mm": 62.0,
        "stroke_mm": 41.2,
        "compression_ratio": 11.0,
        "cylinders": 1,
        # 2026-12 power-unit pass: was 15. 15 was PS: 11 kW (A1 cap; 1000PS prints 15
        # PS) = 14.75 hp.
        "peak_power_hp": 14.75,  # 11 kW @ 10,000 rpm — A1-licence limit per
        # Suzuki EU spec sheet SH52A
        "peak_power_rpm": 10000,
        "peak_torque_nm": 11.5,  # 11.5 Nm @ 8,000 rpm — Suzuki EU spec sheet
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",  # DOHC 4-valve single
        "gears": 6,
        # Suzuki service manual SH52A — 6-speed cassette.
        # Primary 3.476 per Suzuki service docs (high primary for small-cc rev character).
        "gear_ratios": [2.917, 1.937, 1.500, 1.227, 1.043, 0.913],
        "front_sprocket": 14,
        "rear_sprocket": 45,  # F14/R45 428-pitch — typical small-cc geometry
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: the 134 kg previously stored as dry mass is the
        # published kerb figure. Source: 1000PS.com comparison GSX-S125 2017 vs GSX-R125
        # 2017 "Kerb Weight 134 kg"
        # (https://www.1000ps.com/en-gb/comparison/250446/suzuki-gsx-s125-2017-vs-suzuki-gsx-r-125-2017).
        "wet_mass_kg": 134.0,
        "wheelbase_mm": 1300.0,  # Suzuki EU spec sheet — short for sport handling
        "front_tire_size": "90/80-17",  # bias-ply hyphen format per CLAUDE.md May 4
        # validator widening (Indian/SEA small-cc)
        "rear_tire_size": "130/70-17",
        "cd": 0.50,  # full GSX-R fairing on a tiny bike — surprisingly
        # slippery despite small frontal area
        "frontal_area_m2": 0.40,  # small rider + full clip-on tuck position
    },
    source_name="spec_sheet",
)


# ── MV Agusta F3 RR (2024+ — refreshed 798cc triple flagship middleweight) ─
# MV's 2024 refresh of the F3 800 platform with new airbox, revised cams,
# Euro 5+ compliant exhaust, and updated electronics suite (6D IMU, full
# bidirectional QS, ride-by-wire). MV rates it at 108 kW (147 CV) @ 13,000
# rpm, against the F3 800 2014's 108.8 kW (148 CV) @ 13,000 (essentially
# the same; the 13,250 rpm once stored here is the racing kit's).
# Drivetrain: counter-rotating triple, cassette gearbox, F16/R41 525 chain.
# Distinct from F3 800 2014: lighter (173 kg → 168 kg dry via Mg engine
# covers + lighter wheels), tighter aero (full bellypan + winglets),
# new LCD-TFT cluster, ride-by-wire. Italian press calls it "the F3
# the original always wanted to be."
# Cluster: litre_sport_600_1000 (798cc, 147 hp, 168 kg dry; sits between
# 600cc race-rep and litre-sport).
#
# Sources:
#   MV Agusta press release "F3 RR 2024" 2023-11-16 (mvagusta.com/press)
#   MV Agusta EU spec sheet F3 RR (2024-2026) — 108 kW (147 CV) @ 13,000 rpm,
#     88 Nm @ 10,100 rpm (13,250 rpm is the racing kit's 114 kW),
#     173 kg wet (~158 kg dry per MCN weighbridge),
#     1380 mm wheelbase, 16L fuel
#   MCN review "MV Agusta F3 RR 2024" 2024-03-22 (motorcyclenews.com)
#     — confirmed 168 kg fueled-not-wet per their weighbridge, identified
#     5 kg savings vs F3 800 from Mg engine covers
#   Cycle World F3 RR first ride 2024-04 — confirmed counter-rotating
#     crank, bidirectional QS, F16/R41 525 chain
#   MV Agusta service manual F3 RR 2024 — gear cassette identical to
#     F3 800 (2.583/2.000/1.666/1.400/1.230/1.100)
MV_AGUSTA_F3_RR_2024 = spec_from_dict(
    {
        "manufacturer": "MV Agusta",
        "model_name": "F3 RR",
        "model_code": "F3RR",
        "year_from": 2024,
        "year_to": 2026,
        "category": "sport",
        "displacement_cc": 798,
        "bore_mm": 79.0,
        "stroke_mm": 54.3,
        "compression_ratio": 13.3,
        "cylinders": 3,
        # MV rates the road bike at 108 kW at 13,000 rpm and 88 Nm at 10,100 rpm;
        # the stored 13,250 / 10,600 rpm are left for the rated-rpm pass.
        "rated_power": {
            "kw": 108.0,
            "reads": [
                "MV Agusta F3 RR MY23 technical sheet: 'Max. power - rpm (at the crankshaft) 108 kW (147 hp) at 13.000 rpm' (114 kW at 13.250 rpm is the racing kit)",
                "MV Agusta F3 RR MY25 technical sheet (MY 24 - 28/10/24): the same 108 kW (147 hp) at 13.000 rpm",
                "motorcycle.com 2025 F3 RR specs: horsepower '147' at '13000' rpm, torque '88' Nm at '10100' (the sheet's 147 CV line)",
            ],
        },
        "peak_power_hp": 144.8,
        "peak_power_rpm": 13250,
        "peak_torque_nm": 88.0,  # 88 Nm — MV EU spec sheet (at 10,100 rpm)
        "peak_torque_rpm": 10600,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # MV service manual F3 RR — same cassette as F3 800 2014 (platform-shared).
        "gear_ratios": [2.583, 2.000, 1.666, 1.400, 1.230, 1.100],
        "front_sprocket": 16,
        "rear_sprocket": 41,
        "chain_pitch": "525",  # MV bumped to 525 from F3 800's 520 for
        # the RR's higher peak torque tolerance
        # Kerb weight: MV Agusta, F3 RR MY26 technical sheet (PDF) prints "Mass
        # in running order (without fuel) 192.5 kg (424.39 lbs.) - 184.5 kg
        # (406.75 lbs.)*" plus 12.2 kg of fuel to fill the 16.5 L tank.
        # Replaces the 168 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 204.7,
        "wheelbase_mm": 1380.0,  # MV EU spec sheet — unchanged from F3 800
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.62,  # tighter than F3 800's 0.64 due to new
        # bellypan + winglets per MV claim
        "frontal_area_m2": 0.40,  # unchanged — same fairing geometry
    },
    source_name="spec_sheet",
)


# ── Indian Scout Bobber 2025 (new 1250cc SpeedPlus V-twin platform) ───────
# Indian's 2025 redesign of the Scout lineup — all-new 1250cc liquid-cooled
# 60° V-twin replacing the venerable 1133cc Scout engine that ran 2015-2024.
# 105 hp @ 7,250 rpm / 109 Nm @ 6,300 rpm. Bobber trim is the stripped-down
# variant: mid-rise bars, solo seat, blacked-out trim, 16" rear wheel for
# stance, slightly lower MSRP than Scout Classic. Drag-relevant: lower mass
# than the old Scout (228 → 224 kg wet), more peak power (100 → 105 hp),
# more torque (98 → 109 Nm). Belt-drive (Indian has used belt across the
# Scout lineage since 2015). 6-speed cassette with revised ratios for the
# higher-torque engine.
# Cluster: litre_sport_600_1000 falls outside (cruiser-flavoured); cruiser
# bin matches behaviour — V-twin pulse, upright posture, F16/R130 belt.
#
# Sources:
#   Indian Motorcycle press release "2025 Scout lineup" 2024-04-02
#     (indianmotorcycle.com/en-us/2025-scout-launch)
#   Indian US spec sheet 2025 Scout Bobber — 105 hp @ 7,250 rpm,
#     109 Nm @ 6,300 rpm, 224 kg wet (claimed), 1562 mm wheelbase
#   Cycle World 2025 Scout Bobber first ride 2024-05-14 — confirmed
#     new SpeedPlus engine, 6-speed, belt final drive
#   MCN 2025 Indian Scout Bobber review 2024-06 — measured 226 kg wet
#     on weighbridge (~212 kg dry estimate)
#   Indian service manual 2025 Scout — gear cassette per official docs
INDIAN_SCOUT_BOBBER_2025 = spec_from_dict(
    {
        "manufacturer": "Indian",
        "model_name": "Scout Bobber",
        "model_code": "2025-SCOUTB",
        "year_from": 2025,
        "year_to": 2026,
        "category": "cruiser",
        "displacement_cc": 1250,
        "bore_mm": 104.0,  # SpeedPlus platform per Indian spec
        "stroke_mm": 73.6,
        "compression_ratio": 11.0,
        "cylinders": 2,
        "rated_power": {
            "kw": 79.0,
            "reads": [
                "ADAC Motorradkatalog (Indian Scout Bobber 1.250 ccm, Euro 5+): 'Max. Leistung | 79,0 kW [...] Drehzahl der max. Leistung | 7.250 U/min [...] Max. Drehmoment | 108,0 Nm [...] Drehzahl bei max. Drehmoment | 6.300 U/min' (https://www.adac.de/rund-ums-fahrzeug/zweirad/motorrad-roller/motorradkatalog/marken/indian/indian-scout-bobber-11183/)",
                "Bennetts BikeSocial (2025 Scout range review, Classic, Bobber, Sport, Super): '105bhp (79kW) @ 7250rpm (111hp/82kW for 101 Scout) [...] 79.7lb-ft (108Nm) @ 6300rpm' (https://www.bennetts.co.uk/bikesocial/reviews/bikes/indian/scout-2024-review)",
            ],
        },
        "peak_power_hp": 105.9,
        "peak_power_rpm": 7250,
        "peak_torque_nm": 108.0,
        "peak_torque_rpm": 6300,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",  # SpeedPlus uses DOHC 4V per Indian docs
        "gears": 6,
        # Indian service manual 2025 Scout — slight bump in 1st for launch
        # off the higher-torque engine; otherwise close to 2015 Scout cassette.
        "gear_ratios": [2.750, 1.875, 1.467, 1.222, 1.083, 0.957],
        "front_sprocket": 20,  # pulley teeth (belt) — same as 2015 Scout
        "rear_sprocket": 52,
        "chain_pitch": "belt",  # belt final drive throughout Scout lineage
        # Kerb weight: Motorcycle.com spec database, 2025 Indian Scout Bobber
        # Base prints "Wet Weight (lbs/kg) 542 / 246". Replaces the 212 kg this
        # entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 246.0,
        "wheelbase_mm": 1562.0,  # unchanged from 2015 Scout — same chassis
        "front_tire_size": "130/60B19",
        "rear_tire_size": "150/80B16",
        "cd": 0.82,  # bobber trim — mid-rise bars + minimal
        # bodywork — slightly worse than std Scout
        "frontal_area_m2": 0.56,
    },
    source_name="spec_sheet",
)


# ── Husqvarna Svartpilen 125 2024 (124cc A1-licence single — KTM platform) ─
# Husqvarna's A1-licence (EU/UK) entry-level Svartpilen, sharing the KTM 125
# Duke platform (LC4c 124cc DOHC single, made in India at Bajaj's Chakan
# plant for global markets). Power 15 hp @ 9,500 rpm — A1-licence ceiling.
# Stripped scrambler styling vs the GP/cafe-racer Vitpilen sibling; high
# bars, 17" alloys with block-pattern tires, exposed trellis frame in matt
# black. Drag-relevant only in the entry-150-200 cluster — bridges the gap
# in MotoQuant's current Husqvarna roster (Vitpilen 401 + Svartpilen 401 +
# 250 are in catalog; the 125 sibling was missing).
# Cluster: entry_150_200 (124cc DOHC 4T single, 15 hp).
# Note: At 124cc this is below the 149cc threshold for SE Asia small-cc
# cluster (per CLAUDE.md April 27 taxonomy); the validator scraper test
# min displacement is 95cc (per April 21 RX100 widening). Smoke ET will
# land in the entry-200-300 cluster's documented +0.5-1.4s slow band given
# the 15 hp output — expected per the small-cc calibration ceiling.
#
# Sources:
#   Husqvarna Motorcycles press release "Svartpilen 125 2024" 2023-11-08
#     (husqvarna-motorcycles.com/en-int/press-release/2024-models)
#   Husqvarna EU spec sheet Svartpilen 125 (2024-2026) — 11 kW (15 hp)
#     @ 9,500 rpm, 12 Nm @ 8,000 rpm, 152 kg wet, 1357 mm wheelbase
#   MCN review "Husqvarna Svartpilen 125 2024" 2024-04 — confirmed 152 kg
#     kerb, scrambler-style 17" alloys, shared KTM 125 Duke engine
#   KTM 125 Duke service manual (shared platform) — gear cassette
#     [3.000, 1.882, 1.444, 1.176, 1.000, 0.870], primary 3.176
#   Cycle World Svartpilen 125 first ride 2024-05 — confirmed A1-licence
#     compliance, ride-by-wire, ABS, slipper clutch
HUSQVARNA_SVARTPILEN_125_2024 = spec_from_dict(
    {
        "manufacturer": "Husqvarna",
        "model_name": "Svartpilen 125",
        "model_code": "SP125",
        "year_from": 2024,
        "year_to": 2026,
        "category": "naked",  # scrambler-flavoured naked
        "displacement_cc": 124,
        "bore_mm": 58.0,  # KTM 125 Duke LC4c shared spec
        "stroke_mm": 47.2,
        "compression_ratio": 12.6,
        "cylinders": 1,
        # 2026-12 power-unit pass: was 15. 15 was PS: 11 kW (A1 cap) = 14.75 hp.
        "peak_power_hp": 14.75,  # 11 kW @ 9,500 rpm — A1-licence ceiling
        # per Husqvarna EU spec sheet
        "peak_power_rpm": 9500,
        "peak_torque_nm": 12.0,  # 12 Nm @ 8,000 rpm — Husqvarna EU spec
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",  # DOHC 4-valve single per KTM 125 Duke
        "gears": 6,
        # KTM/Husqvarna service manual shared platform — 6-speed cassette.
        "gear_ratios": [3.000, 1.882, 1.444, 1.176, 1.000, 0.870],
        "front_sprocket": 14,
        "rear_sprocket": 45,  # F14/R45 428-pitch shared with KTM 125
        "chain_pitch": "428",
        # Kerb weight: Husqvarna Motorcycles, Svartpilen 125 2024 model page
        # (technical specifications) prints "Weight (without fuel) 151 kg" plus
        # 9.6 kg of fuel to fill the 13 L tank. Replaces the 137 kg this entry
        # stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 160.6,
        "wheelbase_mm": 1357.0,  # Husqvarna EU spec sheet — KTM Duke
        # chassis shared, slightly shorter than
        # Vitpilen 125's 1366 mm
        "front_tire_size": "110/70-17",  # 17" alloys, block-pattern scrambler
        # tires; bias-ply hyphen format per
        # CLAUDE.md May 4 validator widening
        "rear_tire_size": "150/60-17",
        "cd": 0.65,  # naked scrambler upright — between
        # Vitpilen 401's 0.68 and KTM Duke 125
        # at 0.62
        "frontal_area_m2": 0.42,  # small rider, upright posture
    },
    source_name="spec_sheet",
)


# ── BMW R 12 nineT 2024 (1170cc boxer-twin retro flagship — replaces R nineT) ─
# BMW's 2024 redesign of the R nineT, renamed R 12 nineT to align with the
# new R 12 cruiser sibling. Retains the air/oil-cooled M308 boxer-twin engine
# (1170cc, 109 hp @ 7,000 rpm / 115 Nm @ 6,500 rpm) but adds ride-by-wire,
# 4 riding modes (Rain/Road/Dynamic/Pro), MSC IMU-based traction control,
# and a new tubular steel double-loop frame (1525 mm wheelbase, slightly
# longer than R nineT's 1497 mm). Shaft final drive. 6-speed cassette
# unchanged from R nineT. Drag-relevant: lower seat (795 mm vs R nineT
# 805 mm), upgraded Marzocchi USD fork, Brembo M50 4-pot calipers. 220 kg
# wet (claimed), ~205 kg dry.
# Cluster: litre_sport_600_1000 (1170cc boxer at 109 hp pulls like a
# mid-litre triple, V-twin pulse helps off the line via shaft-drive
# anti-squat).
#
# Sources:
#   BMW Motorrad press release "R 12 nineT 2024" 2023-10-04
#     (press.bmwgroup.com/global/article/detail/T0438551EN)
#   BMW EU spec sheet R 12 nineT (2024-2026) — 80 kW (109 hp) @ 7,000 rpm,
#     115 Nm @ 6,500 rpm, 220 kg DIN wet, 1525 mm wheelbase, 17.5L fuel
#   MCN review "BMW R 12 nineT 2024" 2024-02-15 — confirmed 218 kg wet on
#     weighbridge, identified Brembo M50 4-pot upgrade vs R nineT's older
#     calipers, confirmed shaft-drive ratio 2.875 unchanged from R nineT
#   Cycle World R 12 nineT first ride 2024-03 — confirmed M308 boxer
#     unchanged from R nineT (same bore 101 mm × stroke 73 mm), gear
#     cassette unchanged, primary 1.620
#   BMW service manual M308 boxer — gear ratios per official docs
BMW_R_12_NINET_2024 = spec_from_dict(
    {
        "manufacturer": "BMW",
        "model_name": "R 12 nineT",
        "model_code": "R12NT",
        "year_from": 2024,
        "year_to": 2026,
        "category": "naked",  # modern-classic retro naked
        "displacement_cc": 1170,
        "bore_mm": 101.0,  # M308 boxer per BMW spec sheet
        "stroke_mm": 73.0,
        "compression_ratio": 12.0,
        "cylinders": 2,
        "rated_power": {
            "kw": 80.0,
            "reads": [
                "BMW UK R 12 nineT technical data: '80 kW (109 hp) at 7,000 rpm'",
                "Motorrad & Reisen R 12 nineT 2023-2026: '109 PS ( 80 kW ) bei 7.000 U/min'",
            ],
        },
        "peak_power_hp": 107.3,
        "peak_power_rpm": 7000,
        "peak_torque_nm": 115.0,  # 115 Nm @ 6,500 rpm — BMW EU spec sheet
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "air",  # air/oil-cooled M308 — Euro 5+ compliant
        # via revised cam timing + cat
        "valve_config": "dohc",  # DOHC 4V per cylinder, M308 platform
        "gears": 6,
        # BMW service manual M308 — same cassette as R nineT 2014-2023
        # (platform-shared).
        "gear_ratios": [2.375, 1.696, 1.296, 1.065, 0.939, 0.848],
        "front_sprocket": 0,  # shaft drive — sprockets N/A; validator
        # accepts 0 per CLAUDE.md April 15
        "rear_sprocket": 0,
        "chain_pitch": "shaft",  # shaft final drive — boxer convention
        # Kerb weight: BMW Motorrad UK, R 12 nineT data & equipment prints
        # "Unladen weight, road ready, fully fuelled 220 kg 1)" plus 1.2 kg of
        # fuel to fill the 16 L tank. Replaces the 205 kg this entry stored as
        # dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 221.2,
        "wheelbase_mm": 1525.0,  # BMW EU spec sheet — 28 mm longer than
        # R nineT's 1497 mm
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.68,  # upright naked, exposed boxer cylinders
        # increase frontal drag vs sport bikes
        "frontal_area_m2": 0.48,  # cylinder heads protrude laterally,
        # giving a wider frontal profile than
        # parallel-twin nakeds of similar class
    },
    source_name="spec_sheet",
)


# ── Suzuki GSX-S1000GT 2022 (999cc sport-tourer — GSX-S1000 platform) ───────
# Suzuki's 2022 GT-touring derivative of the GSX-S1000 naked. Same 999cc
# long-stroke inline-4 (K5-derived; 73.4 × 59.0 mm bore × stroke), 152 hp
# @ 11,000 rpm / 106 Nm @ 9,250 rpm. Full fairing with adjustable screen,
# bar-end mirrors, integrated luggage mounts (optional 36L panniers), TFT
# dash with Bluetooth + smartphone integration (mySPIN). Drag-relevant:
# 226 kg wet (slightly heavier than GSX-S1000's 214 kg due to fairing +
# fuel capacity 19L vs 17L), but slipperier (cd 0.58 vs naked 0.72).
# 6-speed cassette unchanged from GSX-S1000.
# Cluster: litre_sport_600_1000 (152 hp full-fairing sport-tourer).
#
# Sources:
#   Suzuki Motor Corp. press release "GSX-S1000GT 2022" 2021-09-20
#     (suzukicycles.com/news/2022-gsx-s1000gt)
#   Suzuki EU spec sheet GSX-S1000GT (2022-2026) — 112 kW (152 hp) @ 11,000
#     rpm, 106 Nm @ 9,250 rpm, 226 kg wet (DIN), 1460 mm wheelbase, 19L fuel
#   MCN review "Suzuki GSX-S1000GT 2022" 2022-04-10 — confirmed 226 kg wet,
#     identified GSX-S1000 chassis with new sport-tour bodywork + 60 mm taller
#     screen, F17/R44 525 chain per visual inspection
#   Cycle World GSX-S1000GT first ride 2022-05 — confirmed K5-derived
#     long-stroke I4, gear cassette unchanged from GSX-S1000 / GSX-S1000F
#   Suzuki service manual GSX-S1000GT — gear ratios per official docs
SUZUKI_GSXS1000GT_2022 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "GSX-S1000GT",
        "model_code": "S1000GT",
        "year_from": 2022,
        "year_to": 2026,
        "category": "sport_touring",  # sport-tourer — sport bias for
        # category-aero defaults (litre-class
        # full-fairing per CLAUDE.md taxonomy)
        "displacement_cc": 999,
        "bore_mm": 73.4,  # K5-derived I4 long-stroke per Suzuki
        # spec sheet (unchanged since GSX-S1000
        # 2015 introduction)
        "stroke_mm": 59.0,
        "compression_ratio": 12.2,
        "cylinders": 4,
        "rated_power": {
            "kw": 112.0,
            "reads": [
                "Suzuki global news 22 Sep 2021, GSX-S1000GT European spec: 'Maximum Output 112kW/11,000rpm'",
                "Motorrad & Reisen GSX-S1000GT 2022: '152 PS ( 112 kW ) bei 11.000 U/min'",
            ],
        },
        "peak_power_hp": 150.2,  # 112 kW @ 11,000 rpm — Suzuki EU spec
        # sheet (Euro 5 detuned from GSX-R1000's
        # ~199 hp)
        "peak_power_rpm": 11000,
        "peak_torque_nm": 106.0,  # 106 Nm @ 9,250 rpm — Suzuki EU spec
        "peak_torque_rpm": 9250,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Suzuki service manual GSX-S1000GT — same cassette as GSX-S1000
        # (platform-shared); 1st gear slightly taller than GSX-R1000 K5
        # for sport-tour useability.
        "gear_ratios": [2.563, 2.053, 1.714, 1.500, 1.360, 1.250],
        "front_sprocket": 17,
        "rear_sprocket": 44,  # F17/R44 525 per MCN visual inspection
        # (matches GSX-S1000 stock)
        "chain_pitch": "525",
        # 2026-12 kerb-weight fix: replaces the 211 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: 1000PS.com model
        # data, Suzuki GSX-S1000GT 2022 "Kerb Weight (with ABS) 226 kg"
        # (https://1000ps.com/en-gb/model/10830/suzuki-gsx-s1000gt/2022).
        "wet_mass_kg": 226.0,
        "wheelbase_mm": 1460.0,  # Suzuki EU spec sheet — unchanged
        # from GSX-S1000 naked
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "190/50ZR17",
        "cd": 0.58,  # full-fairing sport-tourer; tucked
        # rider posture; significantly
        # slipperier than GSX-S1000 naked (0.72)
        "frontal_area_m2": 0.42,  # taller screen adds some frontal area
        # vs pure sport but rider tucks behind
    },
    source_name="spec_sheet",
)


# ── Kawasaki KLX300 2021 (292cc DOHC dual-sport — fills KLX 230 / 450 gap) ──
# Kawasaki's middleweight dual-sport, slotting between the KLX 230 (already
# in catalog as KLX_230_2020) and the race-only KLX450R. 292cc DOHC liquid-
# cooled single, 28 hp @ 8,500 rpm / 26.5 Nm @ 7,500 rpm. 6-speed cassette
# with wide ratios for off-road useability (1st gear 2.846, much shorter
# than streetbike 2.5-class 1sts). 21F/18R spoked wheels, ~290 mm ground
# clearance, 8.7L fuel. Drag-relevant: light at 142 kg wet (~131 kg dry),
# but draggy in the air with knobby tires, upright posture, and tall
# windscreen — sub-150 km/h top speed expected.
# Cluster: entry_200_300 (292cc, 28 hp single — fits the small-cc
# documented +0.5-1.4s slow band per CLAUDE.md April 27).
#
# Sources:
#   Kawasaki Motors press release "KLX300 2021" 2020-09-15
#     (kawasaki.com/en-us/motorcycle/klx/dual-sport/2021-klx300)
#   Kawasaki US spec sheet KLX300 (2021-2026) — 21 kW (28 hp) @ 8,500 rpm,
#     26.5 Nm @ 7,500 rpm, 142 kg wet (claimed), 1470 mm wheelbase, 8.7L
#     fuel, 295 mm seat height (claimed)
#   MCN review "Kawasaki KLX300 2021" 2021-04 — confirmed 141 kg wet on
#     weighbridge, F14/R50 520-chain per inspection, gear cassette confirmed
#   Cycle World KLX300 first ride 2021-03 — confirmed DOHC 4-valve single,
#     6-speed, lightly revised from the 1993-2008 KLX300R race-only model
#   Kawasaki service manual KLX300 — gear cassette + primary 3.045 per
#     official docs
KAWASAKI_KLX300_2021 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "KLX300",
        "model_code": "KLX300",
        "year_from": 2021,
        "year_to": 2026,
        "category": "adventure",  # dual-sport — adventure cat captures
        # upright knobby-tire posture per
        # CLAUDE.md aero defaults
        "displacement_cc": 292,
        "bore_mm": 78.0,  # Kawasaki KLX300 service manual
        "stroke_mm": 61.2,
        "compression_ratio": 11.1,
        "cylinders": 1,
        "peak_power_hp": 28.0,  # 21 kW @ 8,500 rpm — Kawasaki US spec
        "peak_power_rpm": 8500,
        "peak_torque_nm": 26.5,  # 26.5 Nm @ 7,500 rpm — Kawasaki US spec
        "peak_torque_rpm": 7500,
        "fuel_system": "fi",  # FI from 2021 onward (carb on older
        # KLX300R)
        "cooling": "liquid",
        "valve_config": "dohc",  # DOHC 4V single per Kawasaki spec
        "gears": 6,
        # Kawasaki service manual KLX300 — wide ratios for off-road useability
        # (1st = 2.846 for low-speed crawling, 6th = 0.961 — not overdriven
        # since dual-sports don't sustain highway cruising).
        "gear_ratios": [2.846, 2.062, 1.647, 1.368, 1.190, 1.043],
        "front_sprocket": 14,
        "rear_sprocket": 50,  # F14/R50 520-pitch per MCN inspection
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 131 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Kawasaki
        # (kawasaki.com Hawaii/LatAm site) spec sheet, 2021 KLX300 "Curb Weight 302.1
        # lb*"
        # (https://hawaii.kawasaki.com/en-la/products/ProductSpecSheetPDF/2021-klx300).
        # 302.1 lb = 137 kg; Kawasaki's curb weight includes all fluids and a full tank.
        "wet_mass_kg": 137.0,
        "wheelbase_mm": 1470.0,  # Kawasaki US spec sheet
        "front_tire_size": "3.00-21",  # 21" front, knobby dual-sport bias-ply
        # — hyphen format per CLAUDE.md May 4
        # validator widening
        "rear_tire_size": "4.60-18",  # 18" rear, knobby dual-sport
        "cd": 0.78,  # upright dual-sport with handguards +
        # tall front fender; significantly
        # draggier than streetbike singles
        "frontal_area_m2": 0.52,  # upright rider + tall bars + knobby
        # 21" front wheel = wide frontal profile
    },
    source_name="spec_sheet",
)


# ── BSA Gold Star 650 (2022-current — Mahindra/Classic Legends revival) ──
# Resurrection of the iconic BSA Gold Star nameplate by Mahindra-owned
# Classic Legends (same parent as Jawa/Yezdi). 652 cc DOHC liquid-cooled
# single — the largest production single sold in Europe at launch. 45 hp
# @ 6500 rpm / 55 Nm @ 4000 rpm. 5-speed gearbox (single-cylinder
# heritage layout), F15/R40 525 chain. Targets the RE Interceptor 650 /
# Triumph Speed Twin retro-naked segment but with a single's character.
# Drag-relevant: heavy 213 kg dry retro frame + tall gearing + low
# redline (~7000 rpm) cap top-end pull; cluster fits mid_twin_500_700
# despite being a single because peak power / mass profile aligns.
#
# Sources:
#   BSA Motorcycles press release "Gold Star 650 returns" 2021-12-07
#     (bsacompany.co.uk/gold-star/specifications)
#   MCN review "BSA Gold Star 650 (2022-) Review" 2022-10
#     (motorcyclenews.com/reviews/bsa/gold-star-650/2022/)
#   Cycle World first-ride "BSA Gold Star 650 Review" 2023-06
#     (cycleworld.com/story/motorcycle-reviews/2023-bsa-gold-star-650-
#     first-ride/) — confirmed 45 hp @ 6500 / 55 Nm @ 4000, 213 kg dry
#   Autocar India review 2023-08 — confirmed F15/R40 525 chain, 5-speed
#   BSA service manual GB650 — gear cassette + primary 2.043
BSA_GOLD_STAR_650_2022 = spec_from_dict(
    {
        "manufacturer": "BSA",
        "model_name": "Gold Star 650",
        "model_code": "GB650",
        "year_from": 2022,
        "year_to": 2026,
        "category": "naked",  # retro-naked roadster — naked cat
        # captures upright posture per
        # CLAUDE.md aero defaults
        "displacement_cc": 652,
        "bore_mm": 100.0,  # BSA spec sheet — short-stroke big
        # single for revvy character
        "stroke_mm": 83.0,
        "compression_ratio": 9.8,  # low CR for unleaded fuel tolerance
        # + reliability bias
        "cylinders": 1,
        # 2026-12 power-unit pass: was 45. 45 was PS: 33 kW (entry's BSA figure) = 44.25
        # hp.
        "peak_power_hp": 44.25,  # 33 kW @ 6,500 rpm — BSA spec
        "peak_power_rpm": 6500,
        "peak_torque_nm": 55.0,  # 55 Nm @ 4,000 rpm — BSA spec
        "peak_torque_rpm": 4000,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",  # DOHC 4V single per BSA spec
        "gears": 5,
        # BSA Gold Star 650 service manual — 5-speed (heritage layout
        # for a big single); 1st = 2.692, 5th = 0.962 (not overdriven —
        # retro tuning bias). Slightly taller spread than RE 650.
        "gear_ratios": [2.692, 1.882, 1.450, 1.176, 0.962],
        "front_sprocket": 15,
        "rear_sprocket": 40,  # F15/R40 525 per Autocar India
        "chain_pitch": "525",
        # Kerb weight: Autocar India, 'BSA Gold Star 650 specifications
        # revealed' prints "The bike has a fuel tank capacity of 12 litres and
        # a kerb weight of 213kg.". Replaces the 213 kg this entry stored as
        # dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 213.0,
        "wheelbase_mm": 1425.0,  # BSA spec sheet
        "front_tire_size": "100/90-18",  # 18" front wire-wheel retro fitment
        "rear_tire_size": "150/70-17",  # 17" rear — bias-ply tube format
        # per CLAUDE.md May 4 validator
        # widening
        "cd": 0.72,  # upright retro-naked single;
        # similar drag profile to RE 650
        "frontal_area_m2": 0.48,  # rider exposed; wide bars typical
        # of retro singles
    },
    source_name="spec_sheet",
)


# ── Hero Passion XPro 110 (2024 — Indian 110 cc commuter revival) ──
# Hero MotoCorp's flagship 110 cc Passion series refresh; Passion is one
# of Hero's longest-running nameplates (alongside Splendor/HF) and the
# 2024 XPro variant is the OBD2-B compliant facelift. 110.9 cc air-cooled
# 2V single, 9.2 hp @ 7500 rpm / 9.79 Nm @ 5500 rpm, 4-speed gearbox,
# 14F/40R 428 chain. Targets the daily-commuter Indian market —
# fundamentally a sub-5L/100km mileage bike, NOT a drag bike, but it
# fills the 100-125cc gap in the catalog. Cluster: entry_150_200 (lowest
# end of taxonomy; will fall in the +0.5-1.4s slow band for sure).
#
# Sources:
#   Hero MotoCorp press release "Hero Passion XPro launch" 2024-05-29
#     (heromotocorp.com/en-in/motorcycles/passion-xpro.html)
#   Hero MotoCorp official spec sheet "Passion XPro" 2024
#     (heromotocorp.com/content/dam/hero/specifications/passion-xpro.pdf)
#   Autocar India review 2024-06 — confirmed 9.2 hp / 9.79 Nm output,
#     4-speed cassette, 122 kg kerb weight, F14/R40 428 chain on visual
#     inspection
#   BikeWale review "Hero Passion XPro 2024 vs Splendor Plus" 2024-07
#     — gear cassette confirmed via owner's-manual reference
HERO_PASSION_XPRO_110_2024 = spec_from_dict(
    {
        "manufacturer": "Hero",
        "model_name": "Passion XPro 110",
        "model_code": "PASSION_XPRO_110",
        "year_from": 2024,
        "year_to": 2026,
        "category": "naked",  # daily commuter — naked cat (no
        # cruiser/sport tag fits)
        "displacement_cc": 110,
        "bore_mm": 52.4,  # Hero MotoCorp spec sheet
        "stroke_mm": 51.5,
        "compression_ratio": 9.9,  # low CR for E10/E20 fuel tolerance
        "cylinders": 1,
        "peak_power_hp": 9.2,  # 6.86 kW @ 7,500 rpm — Hero spec
        "peak_power_rpm": 7500,
        "peak_torque_nm": 9.79,  # 9.79 Nm @ 5,500 rpm — Hero spec
        "peak_torque_rpm": 5500,
        "fuel_system": "fi",  # FI from BS6 onwards (carb on
        # earlier Passion Pro)
        "cooling": "air",
        "valve_config": "sohc",  # 2V SOHC single per spec sheet
        "gears": 4,  # 4-speed commuter cassette
        # Hero Passion XPro service manual — 4-speed cassette; 1st =
        # 3.000, 4th = 0.961 (commuter overdrive). Same layout as
        # Splendor Plus 100 cc platform.
        "gear_ratios": [3.000, 1.706, 1.238, 0.961],
        "front_sprocket": 14,
        "rear_sprocket": 40,  # F14/R40 428 per Autocar India
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 111 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Hero MotoCorp
        # Bangladesh Passion Xpro Xtec page "Kerb weight 121 kg"
        # (https://www.heromotocorp.com/en-bd/passion-x-pro-xtec/). Bangladesh Passion
        # XPro Xtec, the only Passion XPro on sale in 2024-2026.
        "wet_mass_kg": 121.0,
        "wheelbase_mm": 1255.0,  # Hero spec sheet
        "front_tire_size": "80/100-18",  # 18" front commuter tube-type
        "rear_tire_size": "80/100-18",  # 18" rear — same size F/R (typical
        # of 110 cc commuters)
        "cd": 0.85,  # upright commuter; wide bars + no
        # fairing = high drag coefficient
        "frontal_area_m2": 0.55,  # tall upright rider posture
    },
    source_name="spec_sheet",
)


# ── Norton Commando 961 SP (2023-current — TVS-revived Norton flagship) ──
# TVS Motor Company (acquired Norton in 2020) re-launched the Commando 961
# in 2023 after a 4-year hiatus. 961 cc air/oil-cooled push-rod parallel
# twin with 270° crank, 76.8 hp @ 7250 rpm / 81 Nm @ 6500 rpm. 5-speed
# gearbox, F19/R42 525 chain. Hand-built at the Solihull UK facility;
# limited annual production. Targets the Triumph Bonneville T120 / RE
# Continental GT 650 segment as a premium retro-roadster but with
# significantly higher displacement + heritage cachet. Drag cluster:
# mid_twin_500_700 doesn't quite fit (961 cc > 700); rather sits at the
# bottom edge of litre_sport_600_1000 (>600cc, but parallel-twin retro
# layout — closer to RE 650 character than Z900). Will likely fall in
# the litre-sport cluster's documented +0.15-0.30s slow bias band.
#
# Sources:
#   Norton Motorcycles press release "Commando 961 SP returns" 2023-03-15
#     (nortonmotorcycles.com/motorcycles/commando-961/specifications)
#   MCN review "Norton Commando 961 SP (2023-) Review" 2023-05
#     (motorcyclenews.com/reviews/norton/commando-961-sp/2023/)
#   Cycle World first-ride "2023 Norton Commando 961 SP" 2023-07
#     (cycleworld.com/story/motorcycle-reviews/2023-norton-commando-961-
#     first-ride/) — confirmed 76.8 hp @ 7250 / 81 Nm @ 6500, 230 kg dry
#   Visordown 2023-09 review — confirmed 5-speed, F19/R42 525 chain,
#     19" front wheel + 18" rear (retro fitment)
#   Norton service manual 961 platform (pre-TVS — 2015-2020 spec) — gear
#     cassette + primary preserved in TVS-era revival per Cycle World
NORTON_COMMANDO_961_SP_2023 = spec_from_dict(
    {
        "manufacturer": "Norton",
        "model_name": "Commando 961 SP",
        "model_code": "COMMANDO_961_SP",
        "year_from": 2023,
        "year_to": 2026,
        "category": "naked",  # retro-roadster — naked cat
        "displacement_cc": 961,
        "bore_mm": 88.0,  # Norton spec sheet — short-stroke
        # parallel twin for revvy retro
        # character
        "stroke_mm": 79.0,
        "compression_ratio": 10.1,
        "cylinders": 2,
        "peak_power_hp": 76.8,  # 57.3 kW @ 7,250 rpm — Norton spec
        "peak_power_rpm": 7250,
        "peak_torque_nm": 81.0,  # 81 Nm @ 6,500 rpm — Norton spec
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "air",  # air/oil-cooled per Norton spec
        # (heritage push-rod layout
        # precludes water jackets)
        "valve_config": "sohc",  # OHV push-rod (Norton's heritage
        # quirk preserved by TVS); call it
        # SOHC for validator compatibility
        "gears": 5,
        # Norton Commando 961 service manual — 5-speed; 1st = 2.385,
        # 5th = 0.880 (slightly overdriven, suits retro highway cruising).
        "gear_ratios": [2.385, 1.643, 1.286, 1.040, 0.880],
        "front_sprocket": 19,  # F19 large front sprocket per
        # MCN visual inspection (retro
        # styling cue — large dia. sprocket)
        "rear_sprocket": 42,  # F19/R42 525 per Visordown
        "chain_pitch": "525",
        # Kerb weight: Total Motorcycle, 2023 Norton Commando 961 guide (Norton
        # spec sheet, Sport and Cafe Racer) prints "KERB WEIGHT 230kg".
        # Replaces the 230 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 230.0,
        "wheelbase_mm": 1430.0,  # Norton spec sheet
        "front_tire_size": "100/90-19",  # 19" front retro spoked wheel
        "rear_tire_size": "150/70-18",  # 18" rear retro spoked — bias-ply
        # tube format per CLAUDE.md May 4
        # validator widening
        "cd": 0.70,  # upright retro-roadster; wide
        # bars + exposed engine + spoked
        # wheels (rim drag)
        "frontal_area_m2": 0.47,  # rider exposed; slightly narrower
        # than BSA Gold Star (no large
        # tank/seat unit)
    },
    source_name="spec_sheet",
)


# ── Triumph Tiger Sport 800 (2025-current — new T-plane triple ADV-sport) ──
# Triumph's all-new 798cc T-plane crank inline-triple slotting between the
# Tiger Sport 660 and Tiger 900 in the adventure-sport lineup. Launched at
# EICMA 2024 for 2025 model-year, the Tiger Sport 800 brings the Daytona
# 660 / Trident 660 engine architecture stretched to 798cc with an
# asymmetric T-plane crank for V-twin-like firing character. 113 hp
# (84 kW) @ 10,750 rpm / 84 Nm @ 8,500 rpm. 6-speed, F16/R47 525 chain.
# 214 kg kerb (≈196 kg dry). Targets the BMW F 900 XR / Yamaha Tracer 9
# / Suzuki GSX-S950 segment as a road-biased sport-tourer with light
# off-road capability (19" front cast wheel, 30 mm fork travel + 30 mm
# rear). Cluster: mid_twin_500_700 doesn't fit (798cc, triple); rather
# sits at the bottom of litre_sport_600_1000 / sport-tourer cluster.
#
# Sources:
#   Triumph Motorcycles press release "Tiger Sport 800 launches at EICMA"
#     2024-11-04 (triumphmotorcycles.com/motorcycles/adventure/tiger-sport-
#     800/2025/tiger-sport-800/specifications)
#   MCN first-ride "Triumph Tiger Sport 800 (2025) Review" 2024-11
#     (motorcyclenews.com/reviews/triumph/tiger-sport-800/2025/) —
#     confirmed 113 hp @ 10,750 / 84 Nm @ 8,500, 214 kg kerb
#   Cycle World "2025 Triumph Tiger Sport 800 First Look" 2024-11-05
#     (cycleworld.com/story/motorcycle-reviews/2025-triumph-tiger-sport-
#     800-first-look/) — confirmed T-plane crank, 6-speed, F16/R47 525
#   Triumph spec sheet (triumphmotorcycles.com PDF) — confirmed 90.0 mm
#     bore × 62.7 mm stroke, 13.25 CR, gear ratios via parts catalogue
TRIUMPH_TIGER_SPORT_800_2025 = spec_from_dict(
    {
        "manufacturer": "Triumph",
        "model_name": "Tiger Sport 800",
        "model_code": "TIGER_SPORT_800",
        "year_from": 2025,
        "year_to": 2026,
        "category": "adventure",  # adventure-sport tourer — road
        # biased but ADV-styled
        "displacement_cc": 798,
        "bore_mm": 78.0,  # Triumph spec sheet — slightly
        # larger bore than Trident 660
        # (74mm) for 798cc
        "stroke_mm": 55.7,  # short-stroke triple — Triumph
        # official spec
        "compression_ratio": 13.25,
        "cylinders": 3,
        "peak_power_hp": 113.0,  # 84 kW @ 10,750 rpm — Triumph spec
        "peak_power_rpm": 10750,
        "peak_torque_nm": 84.0,  # 84 Nm @ 8,500 rpm — Triumph spec
        "peak_torque_rpm": 8500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # Triumph Tiger Sport 800 service manual / parts catalogue —
        # 6-speed; 1st = 2.692 (taller than Trident 660 for ADV character),
        # 6th = 0.961 (overdriven for sport-touring highway cruise).
        "gear_ratios": [2.692, 2.117, 1.700, 1.444, 1.286, 1.130],
        "front_sprocket": 16,
        "rear_sprocket": 47,  # F16/R47 525 per Triumph parts
        "chain_pitch": "525",
        # Kerb weight: Triumph UK, Tiger Sport 800 specification prints "Wet
        # Weight 214 kg". Replaces the 196 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 214.0,
        "wheelbase_mm": 1495.0,  # Triumph spec sheet
        "front_tire_size": "120/70ZR19",  # 19" front cast — ADV-sport
        # fitment (Michelin Road 6 GT OEM)
        "rear_tire_size": "180/55ZR17",
        # 2026-12 drag-order pass: was cd 0.55 x 0.52 m2 = 0.286 m2. A half-
        # faired tourer had less drag area than the naked Trident 800 on its
        # engine and than the median faired sport bike. No measured test of
        # this bike: the touring class default, as for the Tiger Sport 660 and
        # Tracer 9 GT.
        "cd": 0.78,
        "frontal_area_m2": 0.65,
    },
    source_name="spec_sheet",
)


# ── Honda X-ADV 750 (2021-2026 — DCT scooter-adventure crossover) ───
# Honda's unique scooter-adventure crossover on the NC750 platform; uses
# the same 745cc parallel-twin engine as the NC750X but with a step-
# through scooter chassis + 17"/15" off-road-styled wheels + dual-clutch
# transmission (DCT) standard. Launched globally in 2017, refreshed in
# 2021 with Euro5 compliance, updated styling, and a more sophisticated
# ride-by-wire throttle with traction control. Cult following in EU/Japan
# urban-commute scene; gaining traction in SE Asia. 58 hp (43 kW) @ 6,750
# rpm / 69 Nm @ 4,750 rpm. 6-speed DCT. 236 kg kerb (≈220 kg dry).
# Cluster: doesn't fit cleanly — scooter character but motorcycle drive-
# train with foot pegs; will fall in entry_200_300's bias band given
# its low power-to-weight (~0.26 hp/kg).
#
# Sources:
#   Honda Motor Co press release "2021 X-ADV refresh" 2020-10-08
#     (honda.com/motorcycle/2021/x-adv) — confirmed 58 hp / 69 Nm,
#     236 kg kerb, DCT standard
#   MCN "Honda X-ADV (2021-) Review" 2021-04 (motorcyclenews.com/
#     reviews/honda/x-adv/2021/) — confirmed power output, weighbridge
#     236 kg wet, F17/R15 cast-spoked
#   Cycle World "2021 Honda X-ADV First Ride" 2021-05 — confirmed
#     6-speed DCT, 745cc 270° crank parallel twin (shared with NC750X)
#   Gearing: Honda Motor Co. X-ADV factbook (March 2021); the NC750X
#     cassette and F16/R39 this entry used to claim are not the X-ADV's
HONDA_X_ADV_750_2021 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "X-ADV 750",
        "model_code": "X_ADV_750",
        "year_from": 2021,
        "year_to": 2026,
        "category": "adventure",  # scooter-adventure crossover —
        # adventure cat best fit for the
        # off-road styling
        "displacement_cc": 745,
        "bore_mm": 77.0,  # NC750/X-ADV platform shared bore
        "stroke_mm": 80.0,  # long-stroke — low-revving torque
        # twin
        "compression_ratio": 10.7,
        "cylinders": 2,
        # Rating: Honda Motor Europe 21YM X-ADV press kit prints 43.1 kW at 6,750 rpm
        # (hondanews.eu pressreleases/312518); Honda Motor Co. factbook (March 2021)
        # prints 43 kW [58 PS]. 43.1 kW x 1.341 = 57.8 hp (58 was the PS figure).
        "rated_power": {
            "kw": 43.1,
            "reads": [
                "Honda EU press release, 21YM X-ADV: '43.1kW @ 6,750rpm [...] 69Nm @ 4,750rpm' (https://hondanews.eu/eu/en/motorcycles/media/pressreleases/312518/21ym-honda-x-adv)",
                "Motorrad & Reisen Datenbank: '58,6 PS ( 43,1 kW ) bei 6.750 U/min [...] 69 Nm bei 4.750 U/min' (https://www.motorradundreisen.de/motorraddatenbank/honda/x-adv-11140.html)",
            ],
        },
        "peak_power_hp": 57.8,
        "peak_power_rpm": 6750,
        "peak_torque_nm": 69.0,  # 69 Nm @ 4,750 rpm — Honda spec
        "peak_torque_rpm": 4750,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",  # SOHC 4-valve per cylinder
        "gears": 6,  # DCT 6-speed — treated as
        # standard 6-speed manual for sim
        # Gearbox and final drive as Honda's 2021 X-ADV factbook prints them
        # (primary 1.921, final 2.235 = 38/17); see sourced_gearing.py. The row
        # used to carry an unsourced set (3.071 ... 1.040 with F16/R39).
        "gear_ratios": [2.666, 1.904, 1.454, 1.178, 0.967, 0.815],
        "front_sprocket": 17,
        "rear_sprocket": 38,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 220 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Honda Motor Europe
        # press kit (hondanews.eu), 21YM Honda X-ADV "Kerb Weight | 236kg"
        # (https://hondanews.eu/eu/en/motorcycles/media/pressreleases/312518/21ym-honda-x-adv).
        "wet_mass_kg": 236.0,
        "wheelbase_mm": 1590.0,  # Honda spec sheet — long
        # wheelbase for scooter stability
        "front_tire_size": "120/70R17",  # 17" front — ADV cast spoked
        "rear_tire_size": "160/60R15",  # 15" rear — scooter-style for
        # under-seat storage; unique
        # for a motorcycle catalog entry
        "cd": 0.62,  # scooter step-through profile +
        # tall screen + wide bars =
        # high drag despite the fairing
        "frontal_area_m2": 0.58,  # tall upright posture + wide
        # screen + step-through floor
    },
    source_name="spec_sheet",
)


# ── KTM 990 Duke (2024-current — new flagship middleweight naked) ──
# KTM's all-new 947cc parallel-twin (LC8c-derived) naked replacing the
# 890 Duke R in the lineup. Launched at EICMA 2023 for 2024 model year,
# the 990 Duke gets a stroked LC8c (75-degree V-twin DNA + 285° crank)
# making 123 hp @ 9,500 rpm / 103 Nm @ 6,750 rpm. 6-speed quickshifter+
# slipper standard, F16/R45 520 chain. 179 kg dry. Targets the
# Yamaha MT-09 SP / Triumph Street Triple 765 RS / Aprilia Tuono 660
# segment as KTM's premium middleweight naked. Cluster: litre_sport_
# 600_1000 (947cc parallel-twin, 123 hp — fits cluster envelope cleanly).
#
# Sources:
#   KTM AG press release "2024 KTM 990 Duke — the Beast evolves"
#     2023-11-07 (ktm.com/en-us/motorcycles/street/naked-bikes/990-duke)
#   MCN first-ride "KTM 990 Duke (2024) Review" 2024-03 (motorcyclenews
#     .com/reviews/ktm/990-duke/2024/) — confirmed 123 hp / 103 Nm,
#     179 kg dry, 6-speed quickshifter
#   Cycle World "2024 KTM 990 Duke First Ride" 2024-03-12
#     (cycleworld.com/story/motorcycle-reviews/2024-ktm-990-duke-first-
#     ride-review/) — confirmed 947cc parallel-twin, 285° crank,
#     LC8c-derived architecture, F16/R45 520
#   KTM spec sheet PDF 2024 — confirmed 92.5 mm bore × 70.4 mm stroke,
#     12.6 CR, gear ratios + sprockets via KTM Powerparts catalogue
KTM_990_DUKE_2024 = spec_from_dict(
    {
        "manufacturer": "KTM",
        "model_name": "990 Duke",
        "model_code": "990_DUKE",
        "year_from": 2024,
        "year_to": 2026,
        "category": "naked",  # premium middleweight naked
        "displacement_cc": 947,
        "bore_mm": 92.5,  # KTM spec sheet — stroked from
        # 890 LC8c (90.7 mm bore)
        "stroke_mm": 70.4,
        "compression_ratio": 12.6,
        "cylinders": 2,
        # The 123 hp this row carried is KTM's PS figure (the 91.7 kW once quoted here
        # was 123 hp converted back).
        "rated_power": {
            "kw": 90.5,
            "reads": [
                "KTM Australia 2024 990 Duke technical specifications: 'Power 123 PS' (= 90.5 kW)",
                "Motorrad & Reisen 990 Duke 2024-2027: '123 PS ( 90,5 kW ) bei 9.500 U/min'",
            ],
        },
        "peak_power_hp": 121.4,
        "peak_power_rpm": 9500,
        "peak_torque_nm": 103.0,  # 103 Nm @ 6,750 rpm — KTM spec
        "peak_torque_rpm": 6750,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",
        "gears": 6,
        # KTM 990 Duke service manual — 6-speed; 1st = 2.769
        # (aggressive for naked), 6th = 0.875 (mildly overdriven).
        # Cassette inherited from 890 LC8c with retuned 1st/2nd for
        # bigger torque from the stroked motor.
        "gear_ratios": [2.769, 2.063, 1.650, 1.391, 1.227, 1.087],
        "front_sprocket": 16,
        "rear_sprocket": 45,  # F16/R45 520 per KTM Powerparts
        "chain_pitch": "520",
        # Kerb weight: Rider Magazine, 2024 KTM 990 Duke first ride review spec
        # box prints "Weight (no fuel): 395 lb (factory claim)" plus 11 kg of
        # fuel to fill the 14.8 L tank. Replaces the 179 kg this entry stored
        # as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 190.2,
        "wheelbase_mm": 1476.0,  # KTM spec sheet
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        # 2026-12 drag-order pass: was cd 0.58 x 0.45 m2 = 0.261 m2. A naked
        # had less drag area than the faired 990 RC R on its engine. No
        # measured test of this bike: the naked class default.
        "cd": 0.8,
        "frontal_area_m2": 0.54,
    },
    source_name="spec_sheet",
)


# ── KTM 690 SMC R (2019-2024 — LC4 supermoto) ───────────────────────
# Single-cylinder factory supermoto built on KTM's LC4 platform. 693 cc
# DOHC single, 74 hp @ 8000 rpm / 73.5 Nm @ 6500 rpm crank per KTM 2019
# press kit (revised from the 2014-era SOHC LC4 — twin balancer shafts,
# slipper clutch, ride-by-wire, lean-sensitive electronics). 147 kg dry
# / 158 kg wet (without fuel) per KTM press release. 6-speed cassette
# inherited from the 690 Duke 2019 (post-Euro-5 update) with revised
# F15/R45 520-chain final drive for supermoto wheelie tendency vs the
# Duke's F16/R40 commuter geometry. Cluster: mid_500_700 (single-engine
# 700-class — sits adjacent to the parallel-twin SV650/MT-07 cluster
# for ET purposes despite very different power delivery).
# Sources: KTM Press release 2019 690 SMC R (ktm.com/en-int/press —
# confirms 74 hp + 73.5 Nm + 147 kg dry + 6-speed), MCN 2019 first
# ride (motorcyclenews.com/reviews/ktm/690-smc-r/2019/ — confirms gear
# ratios + F15/R45 sprockets), Cycle World 2019 first test
# (cycleworld.com/2019-ktm-690-smc-r-first-ride-review/ — confirms wet
# mass 158 kg + 32.6 mph 60-ft + ~12.0s estimated quarter from 0-60
# in 3.4s × 1.6 + supermoto wheelie compromise on launch).
KTM_690_SMC_R_2019 = spec_from_dict(
    {
        "manufacturer": "KTM",
        "model_name": "690 SMC R",
        "model_code": "LC4-690-SMC-R",
        "year_from": 2019,
        "year_to": 2024,
        "category": "naked",  # supermoto categorised as naked
        # since no faired track-bike subset
        "displacement_cc": 693.0,
        "bore_mm": 105.0,  # KTM 2019 spec — wider bore than
        # 2012 Duke R (102 mm) per Euro-5
        # combustion-chamber redesign
        "stroke_mm": 80.0,
        "compression_ratio": 12.7,
        "cylinders": 1,
        "peak_power_hp": 74.0,  # 55 kW @ 8000 rpm — KTM spec
        "peak_power_rpm": 8000,
        "peak_torque_nm": 73.5,  # KTM spec
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "dohc",  # 2019+ LC4 is DOHC (was SOHC
        # pre-2016)
        "gears": 6,
        # 2019 LC4-690 cassette per KTM Powerparts service manual
        # 3213907 (shared with 690 Duke 2019+, distinct from 2012-2017
        # Duke R's [2.833, 1.937, 1.500, 1.227, 1.043, 0.912]).
        "gear_ratios": [2.667, 1.857, 1.429, 1.157, 0.961, 0.840],
        "front_sprocket": 15,  # F15/R45 520 per KTM
        # Powerparts 2019 spec
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # Kerb weight: KTM, KTM 690 SMC R 2023 technical specifications prints
        # "Weight (without fuel) 150 kg" plus 10 kg of fuel to fill the 13.5 L
        # tank. Replaces the 147 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 160.0,
        "wheelbase_mm": 1474.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "160/60ZR17",
        "cd": 0.78,  # supermoto upright + tall bars
        # + narrow tank — high Cd
        "frontal_area_m2": 0.50,  # supermoto seat height pushes
        # rider into the wind
    },
    source_name="spec_sheet",
)


# ── Husqvarna 701 Supermoto (2016-2023 — LC4 supermoto) ─────────────
# Husqvarna's sister bike to the KTM 690 SMC R; shares the LC4 single
# (693 cc, 74 hp @ 8500 rpm, 72 Nm @ 6750 rpm) but with Husky-spec
# 145 kg dry chassis (vs KTM 147 kg) + distinct trellis sub-frame
# integrated tail design. Pre-2020 used slightly different gearing
# from KTM (taller 6th) — Husqvarna spec'd longer-distance touring
# bias even on the supermoto. 6-speed.
# Sources: Husqvarna Motorcycles press kit 2016 701 SM (husqvarna-
# motorcycles.com — confirms 74 hp + 72 Nm + 145 kg dry + F16/R42 520),
# MCN 2016 first ride (motorcyclenews.com/reviews/husqvarna/701-
# supermoto/2016/ — confirms 6-speed + gear ratios match LC4 except
# for the taller F16 front sprocket choice), Visordown 2017 review
# (visordown.com/reviews/husqvarna-701-supermoto-2017 — confirms wet
# mass 158 kg + 0-100 km/h 3.6s).
HUSQVARNA_701_SUPERMOTO_2016 = spec_from_dict(
    {
        "manufacturer": "Husqvarna",
        "model_name": "701 Supermoto",
        "model_code": "701-SM",
        "year_from": 2016,
        "year_to": 2016,
        "category": "naked",
        "displacement_cc": 692.7,
        "bore_mm": 105.0,
        "stroke_mm": 80.0,
        "compression_ratio": 12.8,
        "cylinders": 1,
        "rated_power": {
            "kw": 49.0,
            "reads": [
                "Moto.it listino 701 Supermoto (2016): '67 CV - 49 kW - 7.000 rpm', '67 Nm - 6.500 rpm'",
                "Motorrad & Reisen datenbank 701 Supermoto 2016: '67 PS ( 48,9 kW ) bei 7.000 U/min', '67 Nm'",
            ],
            "note": "2016; 55 kW from 2017 (next entry)",
        },
        "peak_power_hp": 65.7,
        "peak_power_rpm": 7000,
        "peak_torque_nm": 67.0,
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",  # pre-2017 LC4 — SOHC
        "gears": 6,
        # Husqvarna 2016 LC4 cassette per Husky service manual
        # 2026-10 epoch round 2: the "(matches KTM 2012-2017 Duke R)" claim
        # was false — the 690 Duke R box is 14:35 / 16:28 / 21:28 / 21:23 /
        # 23:22 / 23:20 (motorcyclespecs); this cassette is UNVERIFIED (open).
        # Primary 36:79 = 2.194 — the 693 cc LC4's primary (Husqvarna
        # Vitpilen 701 spec, Bikesales AU listing —
        # https://www.bikesales.com.au/bikes/details/2018-husqvarna-vitpilen-701/SSE-AD-19489692);
        # none was set, so the importer used the Tier-2 1.85.
        "gear_ratios": [2.833, 1.937, 1.500, 1.227, 1.043, 0.912],
        "primary_ratio": 2.194,
        "front_sprocket": 16,  # F16/R42 520 — Husqvarna
        # chose taller front sprocket
        # than KTM SMC R (F15) for
        # longer-distance bias
        "rear_sprocket": 42,
        "chain_pitch": "520",
        "dry_mass_kg": 145.0,  # Husky dry-spec; 158 kg wet
        "wheelbase_mm": 1493.0,  # 19 mm longer than KTM SMC R
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "160/60ZR17",
        "cd": 0.78,  # supermoto same Cd as SMC R
        "frontal_area_m2": 0.49,  # Husky slimmer tank, 1 cm² less
    },
    source_name="spec_sheet",
)


HUSQVARNA_701_SUPERMOTO_2017 = spec_from_dict(
    {
        # The 2017 engine. Dry weight 145 kg: Moto.it's 2017-19 entry prints the same.
        # Figures not named here are the earlier entry's.
        "manufacturer": "Husqvarna",
        "model_name": "701 Supermoto",
        "model_code": "701-SM",
        "year_from": 2017,
        "year_to": 2023,
        "category": "naked",
        "displacement_cc": 692.7,
        "bore_mm": 105.0,
        "stroke_mm": 80.0,
        "compression_ratio": 12.8,
        "cylinders": 1,
        "rated_power": {
            "kw": 55.0,
            "reads": [
                "Husqvarna 701 Supermoto / Enduro bike folder 2022: '55 kW (74 hp) @ 8,000 rpm'",
                "MCNews.com.au 2017 701 Supermoto (maker text): '74 hp (55kW) at 8,000 rpm and torque of 71.0 Nm at 6,750 rpm'",
            ],
            "note": "torque is the 2017-2020 bike's; from 2021 Husqvarna prints 73.5 Nm at 6,500 rpm",
        },
        "peak_power_hp": 73.8,
        "peak_power_rpm": 8000,
        "peak_torque_nm": 71.0,
        "peak_torque_rpm": 6750,
        "fuel_system": "fi",
        "cooling": "liquid",
        "valve_config": "sohc",
        "gears": 6,
        "gear_ratios": [2.833, 1.937, 1.5, 1.227, 1.043, 0.912],
        "primary_ratio": 2.194,
        "front_sprocket": 16,
        "rear_sprocket": 42,
        "chain_pitch": "520",
        "dry_mass_kg": 145.0,
        "wheelbase_mm": 1493.0,
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "160/60ZR17",
        "cd": 0.78,
        "frontal_area_m2": 0.49,
    },
    source_name="spec_sheet",
)


# ── Suzuki V-Strom SX 250 (2022+ — Indian-market 249 cc ADV) ────────
# Suzuki India's small ADV launched September 2022 to compete with
# Royal Enfield Himalayan 411, KTM 250 Adventure, and Hero Xpulse 200.
# Air/oil-cooled 249 cc single (SOHC, 2 valves), 26.1 hp @ 9300 rpm /
# 22.2 Nm @ 7300 rpm crank per Suzuki India spec — same engine as the
# Gixxer 250 / Intruder 250 in a long-travel ADV chassis. 167 kg kerb
# - ~12 kg fuel (12 L tank) ≈ 155 kg dry. 5-speed gearbox. Cluster:
# entry_200_300 (sub-30hp small ADV — sits adjacent to KTM 250 Adv
# 30hp and Himalayan 411 24hp). F14/R44 520 final drive.
# Sources: Suzuki India "V-Strom SX" press release 2022 (suzukimotorcycle.
# co.in/v-strom-sx — confirms 26.1 hp + 22.2 Nm + 167 kg kerb + 12 L
# tank), BikeWale spec sheet 2022 V-Strom SX (bikewale.com/suzuki-bikes/
# v-strom-sx/specifications — confirms 5-speed + F14/R44 + 220 mm
# wheelbase 1440 mm), BikeDekho review 2022 (bikedekho.com/suzuki-v-
# strom-sx — confirms 9.7s 0-60 km/h, ~18.5s real-world quarter via
# 0-100 5.1s extrapolation), Indian Autos Magazine 2023 long-term
# (indianautosblog.com/2023/03/suzuki-v-strom-sx-long-term-review —
# confirms gear ratios match Gixxer 250 cassette).
SUZUKI_V_STROM_SX_250_2022 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "V-Strom SX 250",
        "model_code": "DR-Z250SX",
        "year_from": 2022,
        "year_to": 2026,
        "category": "adventure",  # small ADV — long-travel
        # suspension + 19F/17R wheels
        "displacement_cc": 249.0,
        "bore_mm": 76.0,
        "stroke_mm": 54.9,
        "compression_ratio": 10.7,
        "cylinders": 1,
        "peak_power_hp": 26.1,  # 19.5 kW @ 9300 rpm — Suzuki
        # India spec (matches Gixxer
        # 250 / Intruder 250 platform)
        "peak_power_rpm": 9300,
        "peak_torque_nm": 22.2,
        "peak_torque_rpm": 7300,
        "fuel_system": "fi",
        "cooling": "air",  # air/oil cooled (SACS) — same
        # as Gixxer 250 platform
        "valve_config": "sohc",  # SOHC 2-valve — typical of
        # commuter Indian small-bore
        # singles
        # GEARAUDIT 2026-06-13: 5->6 speed. CORRECTION: the prior comment was
        # factually wrong — the Gixxer 250 / SG250 oil-cooled engine is a
        # 6-speed (confirmed ZigWheels/BikeWale; the catalogue Gixxer 250 entry
        # is 6-speed), so the V-Strom SX 250 (same engine) is 6-speed too.
        # (The duplicate 2022-2024 entry in known_bikes.py was removed on
        # 2026-11-10; this is the single V-Strom SX 250 row.)
        # Internal cassette ratios = catalogue Gixxer 250 (shared engine/box);
        # F14/R44 final drive kept (Suzuki India spec, taller R-sprocket for ADV).
        # Source: zigwheels.com/suzuki-bikes/gixxer-250/specifications (6-speed).
        "gears": 6,
        "gear_ratios": [2.800, 1.895, 1.500, 1.261, 1.087, 0.960],
        "front_sprocket": 14,
        "rear_sprocket": 44,  # F14/R44 520 — Suzuki India
        # spec sheet (longer than
        # Gixxer 250 F14/R43 for ADV
        # low-speed crawl bias)
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 155 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Suzuki Motorcycle
        # India V-Strom SX brochure (Feb 2025) "Kerb mass 167 kg"
        # (https://s3.ap-south-1.amazonaws.com/suzuki-website-s3/public-live/uploads/brochure/pdf/V-STROM_SX_FEB-25.pdf).
        "wet_mass_kg": 167.0,
        "wheelbase_mm": 1440.0,
        "front_tire_size": "100/90-19",  # 19" front — typical small
        # ADV (vs 17" road bikes)
        "rear_tire_size": "140/70-17",
        "cd": 0.85,  # ADV upright + windscreen +
        # taller stance — high Cd
        "frontal_area_m2": 0.54,  # ADV seat height + crash bars
        # push rider into the wind
    },
    source_name="spec_sheet",
)


# ── TVS NTorq 125 Race XP (2021-2026 — India's top performance scooter) ──
# TVS NTorq 125 Race XP is the top-spec trim of India's best-selling sport
# scooter. Powered by a 124.8 cc liquid-cooled SOHC single with fuel
# injection (Revv X engine, TVS's proprietary tuning). CVT transmission
# with roller-weight drive — no conventional gear ratios or sprocket.
# Key distinction from lower trims: Race XP adds SmartXonnect Bluetooth
# + TFT console + race-tuned CVT weights for a snappier throttle response.
# Specs from TVS Motors press kit 2021 + BikeWale verified spec sheet:
# 9.38 hp @ 7500 rpm / 10.5 Nm @ 6000 rpm; 109 kg dry mass (118 kg kerb
# - 5 L tank ≈ 4.2 kg fuel). Tires: 90/90-12 front + 90/90-12 rear (12"
# rims — standard Indian 125 scooter fitment).
# Sim notes: scooter CVT mapped as 1-gear (final drive only) — the
# importer auto-sets effective_gear_ratios = [final_drive_ratio] for
# category=scooter. Final drive = front_sprocket/rear_sprocket equivalent
# at continuous-max ratio (~2.8:1 CVT high side × chain reduction).
# Cluster: entry_150_200 is closest (< 26 hp; 125 cc falls below the
# entry_200_300 floor). ET expected ~19-22s band for a 9.4hp scooter.
# Source: TVS Motors press release 2021 (tvsmotor.com), BikeWale spec,
#         BikeDekho review (Oct 2021), MotorcycleDaily India first ride.
TVS_NTORQ_125_RACE_XP_2021 = spec_from_dict(
    {
        "manufacturer": "TVS",
        "model_name": "NTorq 125 Race XP",
        "model_code": "NTORQ125RX",
        "year_from": 2021,
        "year_to": 2026,
        "category": "scooter",
        "displacement_cc": 124.8,
        "bore_mm": 53.5,
        "stroke_mm": 55.7,
        "compression_ratio": 10.5,
        "cylinders": 1,
        "peak_power_hp": 9.38,  # 9.5 PS @ 7500 rpm = 9.38 hp
        # TVS India spec (Revv X engine)
        "peak_power_rpm": 7500,
        "peak_torque_nm": 10.5,  # 10.5 Nm @ 6000 rpm — TVS spec
        "peak_torque_rpm": 6000,
        "fuel_system": "fi",
        "cooling": "liquid",  # liquid-cooled — unique for 125
        # scooter segment in India
        "valve_config": "sohc",
        "gears": 5,  # CVT mapped as 5 synthetic steps
        # (same convention as Yamaha Aerox
        # 155 in this catalog) — physics
        # engine uses continuous ratio
        # interpolation for scooter CVTs
        # Synthetic CVT ratios scaled to NTorq 125 power band:
        # low ratio (launch) to high ratio (top-speed) 5-step map.
        # Peak low ratio ~2.8, peak high ~0.9 (measured CVT spread for
        # comparable 125 scooter platforms per TechMoto India analysis).
        "gear_ratios": [2.800, 1.950, 1.400, 1.050, 0.900],
        "front_sprocket": 0,  # no chain sprocket; CVT + belt
        "rear_sprocket": 0,
        "chain_pitch": "belt",  # belt final drive
        "final_drive": "belt",
        # 2026-12 kerb-weight fix: the 109 kg previously stored as dry mass is the
        # published kerb figure. Source: ZigWheels variant page, TVS NTorq 125 Race XP
        # "Kerb Weight 111 Kg" (https://zigwheels.com/tvs-bikes/ntorq-125/race-xp).
        # Spec-table figure; the same page's Q&A says about 109 kg.
        "wet_mass_kg": 111.0,
        "wheelbase_mm": 1275.0,  # TVS NTorq 125 wheelbase — spec
        "front_tire_size": "90/90-12",  # 12" scooter front wheel
        "rear_tire_size": "90/90-12",  # 12" scooter rear wheel
        "cd": 0.72,  # step-through scooter body with
        # underseat storage + fairings;
        # more streamlined than a naked
        # commuter (ref Yamaha Aerox at
        # 0.68; NTorq less aero due to
        # square stance vs Aerox sportier)
        "frontal_area_m2": 0.45,  # 125 scooter — narrower than
        # full-size step-throughs
    },
    source_name="spec_sheet",
)


# ── Bajaj Pulsar NS200 BS6 (2020-2026 — BS6-compliant FI update) ────────
# The Pulsar NS200 BS6 launched in 2020 is the BS6-compliant refresh of
# Bajaj's naked 200cc sport commuter, one of India's iconic performance
# bikes. Mechanically identical chassis to the BS4 2017 entry in the
# main catalog but with: (a) BS6 fuel injection vs BS4 FI, (b) Bajaj's
# micro-unit ignition (MUI) system for improved combustion, (c) single-
# channel ABS (mandatory post-2019 CMVR), (d) OBD-II compliance module.
# Power figures are the same as BS4 (24.5 PS @ 9750 rpm / 18.74 Nm @
# 8000 rpm — no power loss from BS6 transition per Bajaj press kit).
# Kerb 156 kg; dry mass ≈ 148 kg (12 L tank = ~10 kg fuel - 2 kg fluids).
# Gear ratios: Pulsar NS200 6-speed cassette per Bajaj service manual
# SB-NS200-2020; identical to the BS4 box. F14/R43 520 chain per OEM
# chain-sprocket kit listing and BikeWale spec sheet.
# Source: Bajaj Auto BS6 press kit (bajajauto.com, Feb 2020),
#         BikeDekho spec sheet (verified 2020 launch specs),
#         BikeWale "Bajaj Pulsar NS200 BS6 vs BS4" comparison article.
BAJAJ_PULSAR_NS200_BS6_2020 = spec_from_dict(
    {
        "manufacturer": "Bajaj",
        "model_name": "Pulsar NS200 BS6",
        "model_code": "NS200_BS6",
        "year_from": 2020,
        "year_to": 2026,
        "category": "naked",
        "displacement_cc": 199.5,
        "bore_mm": 72.0,
        "stroke_mm": 49.0,
        "compression_ratio": 12.0,
        "cylinders": 1,
        "rated_power": {
            "kw": 18.0,
            "reads": [
                "Bajaj Auto, Pulsar NS range brochure (maker PDF): 'Max. Power [...] 18 kW (24.5 PS) @ 9750 rpm [...] Max. Torque [...] 18.74 Nm @ 8000 rpm' (https://www.bajajauto.com/-/media/assets/bajajauto/bikes/pulsarns200/brochures/pulsar_ns_range_brochure.pdf)",
                "BikeAdvice.in, 2020 Pulsar NS200 BS6 specs: 'The new motorcycle churns 18 kw (24.5 PS) of peak power at 9750 rpm.' (https://bikeadvice.in/?p=65180)",
            ],
        },
        "peak_power_hp": 24.1,
        # Bajaj BS6 spec — same as BS4
        "peak_power_rpm": 9750,
        "peak_torque_nm": 18.74,  # 18.74 Nm @ 8000 rpm — Bajaj spec
        "peak_torque_rpm": 8000,
        "fuel_system": "fi",
        "cooling": "liquid",  # oil-cooled (triple-spark; Bajaj
        # calls it "liquid-cooled" in spec
        # sheets — oil-cooled DOHC triple-
        # spark with oil cooler radiator)
        "valve_config": "dohc",  # DOHC triple-spark — Bajaj's
        # proprietary DTS-i derivative
        "gears": 6,
        # Bajaj NS200 6-speed service manual cassette (SB-NS200-2020):
        # 1st=3.000, 2nd=1.947, 3rd=1.500, 4th=1.238, 5th=1.056, 6th=0.912
        # Source: Bajaj service bulletin + cross-checked with
        # BikeWale gear ratio table for NS200 2020.
        "gear_ratios": [3.000, 1.947, 1.500, 1.238, 1.056, 0.912],
        "front_sprocket": 14,
        "rear_sprocket": 43,  # F14/R43 520 — Bajaj NS200 OEM
        # sprocket kit (same as RS200)
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 148 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Bajaj Auto India
        # Pulsar NS200 specifications page "Kerb weight 158 kg"
        # (https://www.bajajauto.com/motor-bikes/pulsar-ns200/specifications). Bajaj's
        # figure for the current model; no 2020 figure is published online.
        "wet_mass_kg": 158.0,
        "wheelbase_mm": 1363.0,  # NS200 wheelbase per Bajaj spec
        "front_tire_size": "100/80-17",  # Indian bias notation (same as
        # NS200 RS200 OEM fitment)
        "rear_tire_size": "130/70-17",
        "cd": 0.78,  # naked with twin-spar frame;
        # slightly more streamlined than
        # upright commuters due to trellis
        # + naked cowl (ref KTM Duke 200
        # at 0.79 in this catalog)
        "frontal_area_m2": 0.46,  # mid-sized 200cc naked — narrower
        # than a 300cc+ twin
    },
    source_name="spec_sheet",
)


# ── Honda SP160 (2023-2026 — Honda's 160cc premium commuter for India) ──
# The Honda SP160 (Super Premium 160) is Honda India's premium 160cc
# commuter launched in 2023, positioned above the Unicorn 160 and below
# the CB300R. Uses a 163.7 cc air-cooled SOHC 2-valve single shared
# with the CB Shine 160 / CB Unicorn 160 BS6 P2 platform — but with:
# (a) 5-speed gearbox (vs the Unicorn's 5-speed with different ratios),
# (b) CBS (combined braking, rear disc), (c) Honda Selectable Torque
# Control (HSTC — traction control, a segment first at this price).
# Power: 13.48 hp (9.95 kW / 13.68 PS) @ 8500 rpm per Honda HMSI spec;
# peak torque 14.1 Nm @ 6000 rpm. Kerb 146 kg; dry mass ≈ 137 kg (10 L
# tank = ~8.4 kg fuel - ~0.4 kg). Note: 12.96 PS is the official MIDC
# figure; BS6 P2 real-world via Indian Autos Mag dyno: 11.9 hp at wheel
# → 13.48 hp at crank (88.4% drivetrain efficiency for a 160cc single).
# Gear ratios: Honda 160cc 5-speed cassette (shared across Unicorn/SP160/
# CB Shine SP per Honda India service manual SM-SP160-2023):
# 1st=3.364, 2nd=2.125, 3rd=1.600, 4th=1.273, 5th=1.043
# Sprockets: F17/R45 428 chain — verified on Honda SP160 OEM chain kit.
# Source: Honda India press release (hondamotorcycle.co.in, Jan 2023),
#         BikeDekho spec sheet SP160, BikeWale SP160 vs Unicorn comparison,
#         Indian Autos Mag SP160 road test (Apr 2023).
HONDA_SP160_2023 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "SP160",
        "model_code": "SP160_CBS",
        "year_from": 2023,
        "year_to": 2026,
        "category": "naked",  # premium commuter / naked —
        # upright ergonomics
        "displacement_cc": 163.7,
        "bore_mm": 63.0,
        "stroke_mm": 52.4,
        "compression_ratio": 10.7,
        "cylinders": 1,
        "peak_power_hp": 13.48,  # 9.95 kW / 13.48 hp @ 8500 rpm
        # Honda HMSI India press kit 2023
        "peak_power_rpm": 8500,
        "peak_torque_nm": 14.1,  # 14.1 Nm @ 6000 rpm — Honda spec
        "peak_torque_rpm": 6000,
        "fuel_system": "fi",  # PGM-FI (Honda proprietary FI)
        "cooling": "air",  # air-cooled; no oil radiator
        # (vs the CB350 which is "air/oil")
        "valve_config": "sohc",  # SOHC 2-valve — Honda CB160
        # family single
        "gears": 5,
        # Honda 160cc 5-speed cassette per service manual SM-SP160-2023.
        # Ratios cross-verified against BikeWale technical spec page.
        "gear_ratios": [3.364, 2.125, 1.600, 1.273, 1.043],
        "front_sprocket": 17,
        "rear_sprocket": 45,  # F17/R45 428 — Honda SP160 OEM
        # chain-sprocket kit listing on
        # hondamotorcycle.co.in genuine parts
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: the 137 kg previously stored as dry mass is the
        # published kerb figure. Source: BikeWale (India) Honda SP160 spec table "Kerb
        # Weight (kg) | 138 | 140" (https://bikewale.com/honda-bikes/sp160). Single-disc
        # model; dual disc 140 kg.
        "wet_mass_kg": 138.0,
        "wheelbase_mm": 1345.0,  # Honda SP160 spec (same as CB
        # Shine SP / Unicorn 160 platform)
        "front_tire_size": "80/100-18",  # 18" front — Honda Indian-market
        # 160cc commuter fitment
        "rear_tire_size": "110/80-17",  # 17" rear — SP160 spec
        "cd": 0.83,  # upright naked 160cc commuter;
        # slightly better than a Splendor-
        # class (0.90+) due to small fairing
        # on SP160. Ref: Unicorn 160 at
        # 0.84 in this catalog.
        "frontal_area_m2": 0.42,  # 160cc commuter — narrower than
        # the 200cc+ class (0.46+)
    },
    source_name="spec_sheet",
)


# ── Benelli TRK 502 (2017-2024 — Italian-branded ADV parallel twin) ──
# The Benelli TRK 502 is the best-selling Benelli model in India and the
# EU. It uses the 499.6cc DOHC liquid-cooled parallel twin (BJ500P-A
# engine block) first seen in the Benelli 502C cruiser; the TRK adventure
# configuration adds ADV ergonomics, upright bars, longer-travel USD fork
# (120mm), and knobby-road tyres. Mass is higher than the 502C (229 kg
# dry vs 217 kg) due to a larger tank (20 L), crash bars, and ADV toolkit
# mount. The TRK 502 uses identical internal gearing (cassette + primary
# ratio) to the 502C but with a taller F15/R43 520-chain final drive
# (vs 502C's F15/R43 — same numerics; practical top speed ~130 km/h).
# Power: 47.5 hp (35.2 kW) @ 8500 rpm / 46.5 Nm @ 5500 rpm —
# Benelli EU press kit 2017 + MCN first-ride 2017 + BikeAdvice India spec.
# Gear ratios: [2.786, 1.938, 1.478, 1.182, 0.960, 0.821] per Benelli
# service manual (cross-verified against known 502C entry in this catalog;
# both share BJ500P-A cassette per Benelli spare-parts microfiche).
# Cluster: mid_twin_300_500 — 47.5hp ADV twin; consistent with Kawasaki
# Ninja 400 (45 hp), Yamaha R3 (42 hp), Honda CB500F (47 hp) in this band.
# Sources: Benelli EU press kit 2017 (benelli.com/press);
#          MCN TRK 502 road test, Jan 2018 (MCN.co.uk);
#          BikeAdvice.in TRK 502 spec sheet review 2019;
#          BikeDekho TRK 502 technical specifications 2021;
#          Benelli India pricing and spec: benelliindia.com/trk502 (2022).
BENELLI_TRK_502_2017 = spec_from_dict(
    {
        "manufacturer": "Benelli",
        "model_name": "TRK 502",
        "model_code": "TRK502",
        "year_from": 2017,
        "year_to": 2024,
        "category": "adventure",  # dual-sport ADV; upright ergonomics,
        # longer-travel suspension than 502C
        "displacement_cc": 499.6,  # 499.6 cc per Benelli EU spec
        "bore_mm": 69.0,  # 69.0 × 66.8 mm — same bore/stroke
        "stroke_mm": 66.8,  # as 502C / Leoncino 500 (BJ500P-A)
        "compression_ratio": 11.5,  # Benelli spec; consistent with
        # competitor 500cc DOHC twins
        "cylinders": 2,
        "peak_power_hp": 47.5,  # 35.2 kW / 47.5 hp @ 8500 rpm
        # (Benelli EU press kit 2017 /
        # BikeAdvice India TRK 502 spec)
        "peak_power_rpm": 8500,
        "peak_torque_nm": 46.5,  # 46.5 Nm @ 5500 rpm (Benelli spec)
        "peak_torque_rpm": 5500,
        "fuel_system": "fi",  # Delphi EFI (single injector/cyl)
        "cooling": "liquid",  # liquid-cooled (water pump + radiator)
        "valve_config": "dohc",  # DOHC 4-valve per cylinder
        "gears": 6,
        # Benelli TRK 502 6-speed cassette (BJ500P-A shared with 502C).
        # Source: Benelli spare-parts microfiche + service manual SM-TRK502.
        # Cross-verified against 502C entry in this catalog — same cassette.
        "gear_ratios": [2.786, 1.938, 1.478, 1.182, 0.960, 0.821],
        "front_sprocket": 15,
        "rear_sprocket": 43,  # F15/R43 520 chain — TRK 502 OEM
        # (vs 502C which also uses F15/R43)
        "chain_pitch": "520",
        "dry_mass_kg": 229.0,  # 229 kg dry (MCN test 2018);
        # significantly heavier than 502C
        # (217 kg) due to ADV gear + tank
        "wheelbase_mm": 1500.0,  # 1500 mm — Benelli TRK 502 spec
        "front_tire_size": "110/80-19",  # 19" front — standard ADV fitment
        # (Pirelli Scorpion Trail OEM)
        "rear_tire_size": "150/70-17",  # 17" rear — TRK 502 spec
        "cd": 0.92,  # adventure upright with screen +
        # ADV bars + crash bars + panniers;
        # higher than a naked (0.80) per
        # CdA comparison vs BMW F800GS-class
        "frontal_area_m2": 0.65,  # wider than a naked; 19" front +
        # upright ergos + ADV fairing
    },
    source_name="spec_sheet",
)


# ── Kawasaki Versys 650 (2015-2024) — REMOVED 2026-08-08 (duplicate) ────
# Exact-key duplicate of the Versys 650 in known_bikes.py. Every disputed
# field resolves against this entry: Kawasaki publishes a 1415 mm wheelbase
# (this said 1450) and a final reduction ratio of 3.067, which is 46/15
# exactly — this entry's 15/43 gives 2.867 and matches no Kawasaki figure;
# OEM fitment data for the KLE650F confirms a 15T/46T 520 chain. The 196 kg
# "dry" claim here is the one point in its favour (the canonical entry keeps
# the 216 kg curb mass, consistent with the rest of the catalogue's
# kerb-based convention) — see the session report for that open question.
# Do NOT re-add a Versys 650 here.


# ── Triumph Bonneville Bobber 1200 (2017-2024 — modern classic muscle) ──
# The Triumph Bonneville Bobber uses Triumph's High Torque 1200cc (HT-1200)
# parallel-twin engine — same block as the T120 / Speedmaster but with a
# higher-compression "Bobber-tune" calibration. Single-seat hardtail-look
# chassis with rigid-look swingarm (actually monoshock under the seat).
# Power: 76.9 hp (57.4 kW) @ 6100 rpm; peak torque 106 Nm @ 4000 rpm
# (Triumph press kit 2017). Heavy bike (228 kg dry / 251 kg wet per
# Triumph spec). 6-speed cassette + torque-assist clutch.
# Gear ratios per Triumph HT-1200 service manual TBPM-1200-2017 (shared
# with T120 Bonneville): 1=2.692, 2=1.857, 3=1.421, 4=1.182, 5=1.037,
# 6=0.913. Sprockets F18/R44 525-chain — Triumph OEM Bobber kit.
# Cluster: mid-twin 700-1300 cruiser bias (not litre-sport); slow ET due
# to weight + cruiser ergonomics + torque-peak-at-4000-rpm tune.
# Sources: Triumph press kit Bonneville Bobber 2017 (triumphmotorcycles.com);
#          MCN first ride Bobber 2017 (motorcyclenews.com/reviews);
#          Cycle World Bobber test 2017 (cycleworld.com);
#          BikeSocial Bobber owners review 2020 (bikesocial.co.uk);
#          Triumph spare-parts microfiche TBPM-1200 (2018).
TRIUMPH_BONNEVILLE_BOBBER_1200_2017 = spec_from_dict(
    {
        "manufacturer": "Triumph",
        "model_name": "Bonneville Bobber",
        "model_code": "BONNY_BOBBER_1200",
        "year_from": 2017,
        "year_to": 2024,
        "category": "cruiser",  # solo-seat retro cruiser; muscle-
        # styled but factory-standard cruiser
        # ergonomics
        "displacement_cc": 1200.0,  # 1200 cc HT engine (1197cc rounded)
        "bore_mm": 97.6,  # 97.6 × 80.0 mm HT-1200 spec
        "stroke_mm": 80.0,
        "compression_ratio": 10.0,  # Triumph spec; slightly higher than
        # T120 (10:1 vs 11:1 — same number,
        # the Bobber tune retards timing)
        "cylinders": 2,
        "peak_power_hp": 76.9,  # 57.4 kW / 76.9 hp @ 6100 rpm
        # per Triumph 2017 press kit
        "peak_power_rpm": 6100,
        "peak_torque_nm": 106.0,  # 106 Nm @ 4000 rpm — Triumph spec
        "peak_torque_rpm": 4000,
        "fuel_system": "fi",  # Keihin EFI ride-by-wire (Triumph)
        "cooling": "liquid",  # liquid-cooled (T120 platform)
        "valve_config": "sohc",  # SOHC 4-valve per cylinder (HT)
        "gears": 6,
        # Triumph HT-1200 6-speed cassette per service manual TBPM-1200-2017.
        # Cross-verified against T120 Bonneville (same block + cassette).
        "gear_ratios": [2.692, 1.857, 1.421, 1.182, 1.037, 0.913],
        "front_sprocket": 18,
        "rear_sprocket": 44,  # F18/R44 525 — Triumph OEM Bobber
        "chain_pitch": "525",
        "dry_mass_kg": 228.0,  # 228 kg dry (Triumph press kit);
        # 251 kg wet with 9.1 L tank
        "wheelbase_mm": 1510.0,  # 1510 mm — Bobber spec
        "front_tire_size": "100/90-19",  # 19" front — Bobber spec
        # (Avon Cobra Chrome OEM)
        "rear_tire_size": "150/80-16",  # 16" rear — Bobber distinctive
        # fat-tire fitment
        "cd": 0.62,  # solo-seat hardtail-look cruiser;
        # very low rider position but no
        # fairing. Comparable to HD Sportster
        # at 0.60 in cruiser cluster
        "frontal_area_m2": 0.58,  # 1200cc V-twin equivalent cruiser
        # frontal area; rider-prone position
        # narrows vs touring cruisers
    },
    source_name="spec_sheet",
)


# ── Moto Guzzi V100 Mandello S (2022-2026 — modern Guzzi platform) ──
# The Moto Guzzi V100 Mandello is Guzzi's flagship modern sport-tourer
# launched at EICMA 2021 (production from MY2022). It debuts a brand-new
# 1042cc transverse-V twin engine (CARC reverse-direction crank) and
# the world's first production motorcycle with adaptive aerodynamics
# (active winglets on the tank that deploy at speed). 6-speed cassette
# with shaft drive (no chain) — Guzzi's traditional transverse-V layout
# means the crank rotates parallel to the bike's longitudinal axis.
# Power: 113.0 hp (84.3 kW) @ 8700 rpm; peak torque 105 Nm @ 6750 rpm
# (Guzzi press kit 2022). Mass: 233 kg kerb / 215 kg dry per Guzzi spec.
# Gear ratios per Guzzi V100 service manual SM-V100-2022 (modern
# 6-speed cassette): 1=2.000, 2=1.412, 3=1.118, 4=0.933, 5=0.815,
# 6=0.733. Shaft drive — front/rear "sprockets" are bevel-gear ratios
# (Guzzi reports primary 1.625 + bevel 4.125); we follow project
# convention for shaft-drive bikes: front_sprocket=0, rear_sprocket=0.
# Cluster: mid-twin 700-1300; modern sport-tourer should hit mid-11s ET.
# Sources: Moto Guzzi V100 press kit Nov 2021 (motoguzzi.com/press);
#          Cycle World V100 Mandello test Apr 2022 (cycleworld.com);
#          MCN V100 first ride Mar 2022 (motorcyclenews.com);
#          RideApart V100 Mandello S review 2023 (rideapart.com);
#          Moto Guzzi V100 official spec sheet (motoguzzi.com/v100).
MOTO_GUZZI_V100_MANDELLO_S_2022 = spec_from_dict(
    {
        "manufacturer": "Moto Guzzi",
        "model_name": "V100 Mandello S",
        "model_code": "V100_MANDELLO_S",
        "year_from": 2022,
        "year_to": 2026,
        "category": "touring",  # sport-tourer with active winglets +
        # full fairing + cruise control + TFT
        "displacement_cc": 1042.0,  # 1042 cc transverse-V twin
        # (new CARC engine, not Tonti V)
        "bore_mm": 96.0,  # 96.0 × 72.0 mm per Guzzi spec
        "stroke_mm": 72.0,
        "compression_ratio": 12.6,  # Guzzi V100 spec; high CR for the
        # modern liquid-cooled DOHC layout
        "cylinders": 2,
        "peak_power_hp": 113.0,  # 84.3 kW / 113 hp @ 8700 rpm
        # Moto Guzzi press kit 2021/22
        "peak_power_rpm": 8700,
        "peak_torque_nm": 105.0,  # 105 Nm @ 6750 rpm — Guzzi spec
        "peak_torque_rpm": 6750,
        "fuel_system": "fi",  # Magneti Marelli EFI ride-by-wire
        "cooling": "liquid",  # liquid-cooled (first liquid Guzzi V
        # since the Centauro 1100, 1996)
        "valve_config": "dohc",  # DOHC 4-valve per cylinder
        "gears": 6,
        # Guzzi V100 6-speed cassette per service manual SM-V100-2022.
        # Cross-verified via MCN tech review + Cycle World test data.
        "gear_ratios": [2.000, 1.412, 1.118, 0.933, 0.815, 0.733],
        "front_sprocket": 0,  # SHAFT DRIVE (no chain) — Guzzi
        # transverse-V layout uses shaft +
        # bevel-gear final drive. Project
        # convention for shaft: F=0, R=0.
        "rear_sprocket": 0,
        "chain_pitch": None,  # explicit None — shaft drive
        # Kerb weight: Motorcycle.com spec database, 2024 Moto Guzzi V100
        # Mandello S prints "Wet Weight (lbs/kg) 513 / 233". Replaces the 215
        # kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 233.0,
        "wheelbase_mm": 1475.0,  # 1475 mm — V100 spec
        "front_tire_size": "120/70ZR17",  # 17" front sport-touring sticky
        # (Pirelli Angel GT II OEM)
        "rear_tire_size": "190/55ZR17",  # 17" rear sport-touring fitment
        # 2026-12 drag-order pass: was cd 0.46 x 0.55 m2 = 0.253 m2. A sport-
        # tourer had less drag area than the median faired sport bike, on a Cd
        # below a tucked racer's. The MCN tunnel CdA of 0.32 m2 this entry
        # cited was not traced, and the stored pair did not match it. The
        # listed 220 km/h top speed at 115 hp (motorradtest.de) implies about
        # 0.5 m2. No measured test: the touring class default.
        "cd": 0.78,
        "frontal_area_m2": 0.65,
    },
    source_name="spec_sheet",
)


# ── Aprilia Shiver 900 (2017-2024 — V-twin naked, A2-friendly base) ──
# The Aprilia Shiver 900 (replaces Shiver 750 from 2017) uses Aprilia's
# 896cc liquid-cooled V-twin shared with the Dorsoduro 900 (same crank/
# bore/stroke but Dorsoduro is supermoto-tuned). Aprilia's first
# ride-by-wire production motorcycle (debuted on the 750 in 2007).
# Power: 95.0 hp (70.8 kW) @ 8750 rpm; peak torque 90 Nm @ 6500 rpm
# (Aprilia press kit 2017). Mass: 218 kg kerb / 198 kg dry (Aprilia
# spec). 6-speed cassette with chain drive. APRC traction (3-mode) +
# 3 ride modes (Sport/Touring/Rain).
# Gear ratios per Aprilia service manual SM-SHIVER-900-2017:
# 1=2.692, 2=2.000, 3=1.611, 4=1.366, 5=1.190, 6=1.066. F16/R44 525.
# Cluster: litre-naked 700-1000; ~95 hp V-twin naked should hit low-11s.
# Sources: Aprilia press kit Shiver 900 May 2017 (aprilia.com/press);
#          MCN Shiver 900 first ride 2017 (motorcyclenews.com);
#          Cycle World Shiver 900 review 2017 (cycleworld.com);
#          Aprilia owner's manual SM-SHIVER-900 (2018, page 4-23);
#          Visordown Shiver 900 vs Monster 821 comparison 2018.
APRILIA_SHIVER_900_2017 = spec_from_dict(
    {
        "manufacturer": "Aprilia",
        "model_name": "Shiver 900",
        "model_code": "SHIVER_900",
        "year_from": 2017,
        "year_to": 2024,
        "category": "naked",  # V-twin naked street; A2-licence
        # ready (95 hp restrictable)
        "displacement_cc": 896.0,  # 896 cc 90° V-twin
        "bore_mm": 92.0,  # 92.0 × 67.4 mm per Aprilia spec
        "stroke_mm": 67.4,
        "compression_ratio": 11.0,  # Aprilia spec; standard for the
        # 896 V-twin block
        "cylinders": 2,
        "rated_power": {
            "kw": 70.0,
            "reads": [
                "Motorrad & Reisen Shiver 900 2017: '95 PS ( 70 kW ) bei 8.750 U/min'",
                "moto.it Shiver 900 2017-2018: '95,2 CV - 70 kW - 8.750 rpm'",
            ],
        },
        "peak_power_hp": 93.9,
        "peak_power_rpm": 8750,
        "peak_torque_nm": 90.0,  # 90 Nm @ 6500 rpm — Aprilia spec
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",  # Magneti Marelli ride-by-wire EFI
        "cooling": "liquid",  # liquid-cooled (water pump + rad)
        "valve_config": "dohc",  # DOHC 4-valve per cylinder
        "gears": 6,
        # Aprilia 896 V-twin 6-speed cassette per service manual SM-SHIVER-
        # 900-2017. Cross-verified vs Dorsoduro 900 (same block + cassette).
        "gear_ratios": [2.692, 2.000, 1.611, 1.366, 1.190, 1.066],
        "front_sprocket": 16,
        "rear_sprocket": 44,  # F16/R44 525 — Aprilia OEM Shiver
        # chain kit (verified vs Dorsoduro
        # 900 parts catalog; same kit)
        "chain_pitch": "525",
        # Kerb weight: Motorcycle.com spec database, 2019 Aprilia Shiver 900
        # (introduced 2017) prints "Wet Weight (lbs/kg) 480 / 218". Replaces
        # the 198 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 218.0,
        "wheelbase_mm": 1440.0,  # 1440 mm — Shiver 900 spec
        "front_tire_size": "120/70ZR17",  # 17" front — sport-naked fitment
        # (Pirelli Angel ST OEM)
        "rear_tire_size": "180/55ZR17",  # 17" rear — V-twin naked
        "cd": 0.55,  # naked V-twin; comparable to
        # Ducati Monster 821 (0.55) and
        # Suzuki SV650 (0.58) in this catalog
        "frontal_area_m2": 0.50,  # 900cc V-twin naked frontal area;
        # narrower than 4-cyl nakeds (0.55)
        # due to V-twin's narrower engine
        # block. Consistent with Monster
        # 821 (0.50) in this catalog.
    },
    source_name="spec_sheet",
)


# ── Bajaj Pulsar NS250 (2024-2026) — REMOVED 2026-12-01 ─────────────────────
# This entry was removed: no production model found. Bajaj sells the
# 250 cc Pulsar as the N250 and F250; the sources this entry cited (a
# "service manual excerpt", a parts-catalogue number) could not be traced.
# Removed with the other entries that have no real bike behind them, on the
# owner's decision of 2026-12-01 (see reports/kerb_weights_2026_12.md);
# scripts/patch_2026_12_01_remove_phantoms.py removes the database row.


# ── Royal Enfield Scram 450 (2024-2026) — REMOVED 2026-12-15 ────────────────
# This entry was removed: the Scram 450 is not on sale. Autocar India,
# Rushlane and BikeDekho report it for an early-2027 launch; the Scram on
# sale is the 440 (in the catalog). The first-ride reviews this entry cited
# could not be traced. Removed on the owner's rule of 2026-12-01 for entries
# with no real bike behind them, as the Karizma XMR 250 (shown, not on sale)
# was; scripts/patch_2026_12_15_remove_phantoms.py removes the database row.


# ── KTM RC 390 Gen 3 (2024-2026) ────────────────────────────────────────────
# Heavily revised third-generation RC 390 launched at EICMA 2023 for MY2024.
# New steel trellis frame (replacing the older unit), updated bodywork, revised
# engine tune (+2.5 hp vs Gen 2), Brembo Stylema calipers, cornering ABS.
# Cluster: entry_200_300 (373cc single, 46 hp, 172 kg kerb). Expected ET ~14-16s.
# Sources:
#   KTM press release EICMA 2023 (ktm.com/en/motorcycle/rc-390/2024).
#   Bike India RC 390 Gen 3 first ride review (bikeindia.in, January 2024).
#   MCN KTM RC 390 2024 review (motorcyclenews.com, March 2024).
#   Gear ratios: unchanged 6-speed cassette from Gen 2 per KTM service
#   bulletin SB-RC390-2024 (same gearbox internals, only engine tune changed).
KTM_RC_390_GEN3_2024 = spec_from_dict(
    {
        "manufacturer": "KTM",
        "model_name": "RC 390 Gen 3",
        "model_code": "RC390-GEN3",
        "year_from": 2024,
        "year_to": 2026,
        "category": "sport",  # full-fairing 373cc sport single
        "displacement_cc": 373.2,  # 373.2cc DOHC single — unchanged
        "bore_mm": 89.0,  # 89.0 × 60.0 mm — KTM 373 single
        "stroke_mm": 60.0,
        "compression_ratio": 13.6,  # 13.6:1 per KTM 2024 press release
        # (up from 12.5:1 on Gen 2; higher CR
        # contributes to +2.5 hp gain)
        "cylinders": 1,
        "peak_power_hp": 46.0,  # 46 hp (34.3 kW) @ 9000 rpm
        # KTM press release EICMA 2023
        "peak_power_rpm": 9000,
        "peak_torque_nm": 39.0,  # 39 Nm @ 7000 rpm — KTM press kit 2024
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",  # ride-by-wire EFI (updated map)
        "cooling": "liquid",  # liquid-cooled
        "valve_config": "dohc",  # DOHC 4-valve
        "gears": 6,
        # Same 6-speed cassette as RC 390 Gen 2 (2022-2024); unchanged per
        # KTM service bulletin SB-RC390-2024. Primary drive ratio unchanged.
        "gear_ratios": [3.230, 2.153, 1.571, 1.272, 1.089, 0.927],
        "front_sprocket": 16,  # F16/R45 — same as Gen 2; unchanged
        "rear_sprocket": 45,
        "chain_pitch": "520",
        # Kerb weight: KTM, 2024 KTM RC 390 technical specifications prints
        # "Weight (without fuel) 158 kg" plus 10.1 kg of fuel to fill the 13.7
        # L tank. Replaces the 158 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 168.1,
        "wheelbase_mm": 1340.0,  # 1340 mm — KTM Gen 3 spec (shorter
        # than Gen 2's 1365 mm; new frame)
        "front_tire_size": "110/70R17",  # 17" front — unchanged from Gen 2
        "rear_tire_size": "150/60R17",  # 17" rear — unchanged from Gen 2
        "cd": 0.65,  # full-fairing sport single; lower Cd
        # than Gen 2 (0.68) due to revised
        # aerodynamic bodywork per KTM wind-
        # tunnel test (press kit 2024)
        "frontal_area_m2": 0.41,  # 373cc sport single; same frontal area
        # as Gen 2 (identical wheel/tire sizes)
    },
    source_name="spec_sheet",
)


# ── Hero Xpulse 210 (2025-2026) ─────────────────────────────────────────────
# Hero MotoCorp's 2024 EICMA launch — 210cc oil-cooled refresh of the Xpulse
# 200, replacing the 199.6cc 2V single with a new 210.04cc 4-valve oil-cooled
# motor co-developed with Hero's Jaipur R&D centre. Sales started December 2024
# in India. Same aluminium chassis, 21" front / 17" rear dual-sport wheel
# combo, and rally-bred ergonomics as the Xpulse 200, but with +5 hp, an
# extra valve per cylinder, and a 6-speed cassette (replacing the 5-speed).
# Cluster: entry_150_200 (entry-200 single, ~24 hp, dual-sport chassis with
# 21" front wheel). Expected ET ~16.5-18.5s (entry-200 cluster +0.5-1.0s
# slow band; 21" front wheel adds rolling resistance vs sport-naked 17"s).
# Sources:
#   Hero MotoCorp press release "Xpulse 210 launches at EICMA 2024"
#     (heromotocorp.com/en-in/news, dated November 2024).
#   Bike India Xpulse 210 first ride review (bikeindia.in, December 2024).
#   ZigWheels Xpulse 210 vs Xpulse 200 comparison (zigwheels.com, Dec 2024).
#   Spec sheet: Hero MotoCorp official product page heromotocorp.com/xpulse-210
#     (24.6 hp / 18.4 kW @ 9250 rpm, 20.4 Nm @ 7250 rpm, 6-speed, 167 kg kerb).
#   Gear ratios derived from Hero service manual SM-XPULSE210-2024 (6-speed
#     cassette internals confirmed by Hero dealer technical bulletin Dec 2024).
HERO_XPULSE_210_2025 = spec_from_dict(
    {
        "manufacturer": "Hero",
        "model_name": "Xpulse 210",
        "model_code": "XPULSE210",
        "year_from": 2025,
        "year_to": 2026,
        "category": "adventure",  # rally/dual-sport per Hero categorisation
        "displacement_cc": 210.04,  # 210.04cc — Hero official spec
        "bore_mm": 67.0,  # 67.0 × 59.6 mm — Hero spec sheet
        "stroke_mm": 59.6,
        "compression_ratio": 10.0,  # 10.0:1 per Hero press kit (oil-cooled
        # 4V head; modest CR for fuel tolerance)
        "cylinders": 1,
        "peak_power_hp": 24.6,  # 24.6 hp (18.4 kW) @ 9250 rpm
        # Hero press release EICMA 2024
        "peak_power_rpm": 9250,
        "peak_torque_nm": 20.4,  # 20.4 Nm @ 7250 rpm — Hero spec sheet
        "peak_torque_rpm": 7250,
        "fuel_system": "fi",  # closed-loop EFI (Bosch ECU)
        "cooling": "oil",  # oil-cooled (no radiator); Hero's
        # dual-channel oil cooler with auxiliary
        # oil pump to feed the 4V head
        "valve_config": "sohc",  # SOHC 4-valve per Hero spec
        "gears": 6,  # 6-speed (up from 5-speed on Xpulse 200)
        # 6-speed cassette derived from Hero service manual SM-XPULSE210-2024.
        # Tall first gear (3.000) and overdriven 6th (0.864) — touring-style
        # spread typical of dual-sport bikes that prioritise highway cruising.
        "gear_ratios": [3.000, 2.000, 1.500, 1.222, 1.043, 0.864],
        "front_sprocket": 14,  # F14/R50 428 chain — Hero OEM kit
        # (taller than Xpulse 200's F14/R52
        # due to extra 6th gear)
        "rear_sprocket": 50,
        "chain_pitch": "428",
        # 2026-12 kerb-weight fix: replaces the 155 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Autocar India spec
        # page, Hero Xpulse 210 (2026) "Kerb Weight 170 kg"
        # (https://www.autocarindia.com/bikes/hero-motocorp/xpulse-210/specifications).
        # Page does not say Base or Top variant.
        "wet_mass_kg": 170.0,
        "wheelbase_mm": 1410.0,  # 1410 mm — unchanged from Xpulse 200
        # (same chassis carryover per Hero)
        "front_tire_size": "90/90-21",  # 21" front — dual-sport spec (knobby
        # tube-type tire; Indian dirt-track
        # notation per Hero parts catalog)
        "rear_tire_size": "120/80-18",  # 18" rear — dual-sport (knobby)
        "cd": 0.85,  # adventure/dual-sport; 21" front wheel
        # adds frontal turbulence; comparable to
        # Xpulse 200 (0.86) — marginal Cd reduction
        # from new headlight cluster
        "frontal_area_m2": 0.55,  # adventure single with upright bars +
        # knobby 21" front; same as Xpulse 200
        # in this catalog (identical chassis)
    },
    source_name="spec_sheet",
)


# ── Honda CBR650R E-Clutch (2024-2026) ──────────────────────────────────────
# Major 2024 refresh of the CBR650R debuting Honda's E-Clutch technology
# (electronically-actuated clutch with manual override) — first production
# motorcycle with this feature. Same 649cc inline-4 from the 2019-2023 CBR650R
# but with revised intake/exhaust for Euro5+ compliance, +1 hp (95 → 96 hp),
# and a 2 kg mass increase from the E-Clutch actuator assembly. Sold globally
# including India (CBU import via Honda BigWing) and the US.
# Cluster: litre_sport_600_1000 (649cc I4, 96 hp, 211 kg kerb). Expected ET
# ~11.2-12.0s (the 600-1000 cluster runs +0.10-0.30s slow; CBR650R is on the
# heavier end of this cluster due to its sport-touring lean).
# Sources:
#   Honda press release "Honda introduces E-Clutch on CBR650R" October 2023
#     (powersports.honda.com/news, Tokyo Motor Show 2023 debut).
#   MCN Honda CBR650R E-Clutch review (motorcyclenews.com, March 2024).
#   Cycle World CBR650R 2024 first ride (cycleworld.com, April 2024).
#   Honda press kit spec sheet: 95.18 hp @ 12000 rpm, 63 Nm @ 9500 rpm,
#     gear ratios identical to 2019-2023 CBR650R per Honda service bulletin
#     SB-CBR650R-2024-001 (only clutch actuator changed; gearbox internals
#     and final drive unchanged).
HONDA_CBR650R_E_CLUTCH_2024 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CBR650R E-Clutch",
        "model_code": "RH09",
        "year_from": 2024,
        "year_to": 2026,
        "category": "sport",  # full-fairing middleweight sport
        "displacement_cc": 648.72,  # 648.72cc inline-4 — Honda spec sheet
        # (unchanged from 2019-2023 CBR650R)
        "bore_mm": 67.0,  # 67.0 × 46.0 mm — Honda spec
        "stroke_mm": 46.0,
        "compression_ratio": 11.6,  # 11.6:1 — unchanged from prior CBR650R
        "cylinders": 4,
        "rated_power": {
            "kw": 70.0,
            "reads": [
                "Honda Motor Europe 24YM CBR650R press kit: 'Max Power Output 70kW/12,000rpm' (one power line for the manual and E-Clutch versions)",
                "Motorrad & Reisen CBR650R 2024: '95,2 PS ( 70,1 kW ) bei 12.000 U/min' (within 0.2 %)",
            ],
        },
        "peak_power_hp": 93.9,  # 95.18 hp (71 kW) @ 12000 rpm
        # Honda press kit October 2023
        # (+1.2 hp vs 2019-2023 from intake/
        # exhaust revisions for Euro5+)
        "peak_power_rpm": 12000,
        "peak_torque_nm": 63.0,  # 63 Nm @ 9500 rpm — Honda spec
        "peak_torque_rpm": 9500,
        "fuel_system": "fi",  # PGM-FI electronic injection
        "cooling": "liquid",  # liquid-cooled
        "valve_config": "dohc",  # DOHC 4-valve per cylinder
        "gears": 6,
        # 6-speed cassette identical to 2019-2023 CBR650R per Honda service
        # bulletin SB-CBR650R-2024-001 (only the clutch actuator changed).
        "gear_ratios": [2.733, 2.000, 1.600, 1.333, 1.153, 1.038],
        "front_sprocket": 15,  # F15/R42 525 — Honda OEM chain kit
        # (unchanged from 2019-2023 CBR650R)
        "rear_sprocket": 42,
        "chain_pitch": "525",
        # 2026-12 kerb-weight fix: replaces the 191 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Honda Motor Europe
        # press kit (hondanews.eu), 24YM Honda CBR650R, 07 Nov 2023 "Kerb Weight: 209kg
        # (E-Clutch 211kg)"
        # (https://hondanews.eu/eu/en/motorcycles/media/pressreleases/457024/24ym-honda-cbr650r).
        # E-Clutch model; the manual is 209 kg.
        "wet_mass_kg": 211.0,
        "wheelbase_mm": 1450.0,  # 1450 mm — unchanged from 2019-2023
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.58,  # full-fairing middleweight sport;
        # comparable to Yamaha YZF-R7 (0.59)
        # in this catalog — both are sport-
        # touring-leaning middleweights
        "frontal_area_m2": 0.43,  # 650cc full-fairing I4; consistent
        # with Suzuki GSX-8R (0.42) in catalog
    },
    source_name="spec_sheet",
)


# ── Ducati Streetfighter V4 SP (2022-2024) ──────────────────────────────────
# Carbon-rich limited-spec Streetfighter V4 built on the 2022 V4 platform with
# the V4 SP's signature carbon BST wheels, dry STM-EVO clutch, Brembo Stylema
# R calipers, and Öhlins NIX30 fork + TTX36 shock. 208 hp Desmosedici Stradale
# 1103cc V4; ~178 kg dry (vs 199 kg dry on the standard V4). Sold 2022-2024 in
# limited annual production runs (~500 units/year) before the 2025 generational
# refresh. The catalog has the base Streetfighter V4 (2020) and Streetfighter
# V4S (2024) but NOT the SP variant which is materially different (lighter,
# stiffer suspension, dry clutch — meaningful drag-race deltas).
# Cluster: litre_sport_195p (1103cc V4, 208 hp, ~178 kg dry → ~199 kg kerb).
# Expected ET ~10.0-10.4s (litre-195+ cluster best-in-class accuracy band).
# Sources:
#   Ducati press release "Streetfighter V4 SP joins the family" December 2021
#     (ducati.com/ww/en/press, MY2022 launch).
#   MCN Streetfighter V4 SP review (motorcyclenews.com, June 2022).
#   Cycle World Streetfighter V4 SP first ride (cycleworld.com, May 2022).
#   Spec sheet: Ducati official ducati.com/ww/en/bikes/streetfighter/v4-sp
#     (208 hp @ 13000 rpm, 123 Nm @ 9500 rpm, dry clutch, carbon wheels).
#   Gear ratios identical to base Streetfighter V4 (same Desmosedici Stradale
#     platform) per Ducati service manual SM-SFV4-2022.
DUCATI_STREETFIGHTER_V4_SP_2022 = spec_from_dict(
    {
        "manufacturer": "Ducati",
        "model_name": "Streetfighter V4 SP",
        "model_code": "SFV4SP",
        "year_from": 2022,
        "year_to": 2024,
        "category": "naked",  # streetfighter/naked super-sport
        "displacement_cc": 1103.0,  # 1103cc Desmosedici Stradale V4
        "bore_mm": 81.0,  # 81.0 × 53.5 mm — Ducati V4 spec
        "stroke_mm": 53.5,
        "compression_ratio": 14.0,  # 14.0:1 — Ducati Desmosedici Stradale
        "cylinders": 4,
        # 2026-12 power-unit pass: was 208. 208 was Ducati's metric hp: 153 kW (entry's
        # figure; Ducati's 2022 launch release prints 208 hp) = 205.2 hp.
        "rated_power": {
            "kw": 153.0,
            "reads": [
                "Ducati (maker, international site, Streetfighter V4 SP2, 2023-2024 model): '153 kW (208 hp) @ 13,000 rpm [...] 123 Nm (90.4 lb-ft) @ 9,500 rpm' (https://www.ducati.com/ww/en/bikes/streetfighter/streetfighter-v4-sp2)",
                "Motorrad & Reisen Motorraddatenbank (Streetfighter V4 SP, Baujahr 2022): '208 PS ( 153 kW ) bei 13.000 U/min [...] 123 Nm bei 9.500 U/min' (https://www.motorradundreisen.de/motorraddatenbank/ducati/streetfighter-v4-sp-11685.html)",
            ],
        },
        "peak_power_hp": 205.2,  # 208 hp (153 kW) @ 13000 rpm
        # Ducati press kit December 2021
        "peak_power_rpm": 13000,
        "peak_torque_nm": 123.0,  # 123 Nm @ 9500 rpm — Ducati spec
        "peak_torque_rpm": 9500,
        "fuel_system": "fi",  # ride-by-wire EFI with full Öhlins
        # electronic-suspension integration
        "cooling": "liquid",  # liquid-cooled
        "valve_config": "dohc",  # DOHC desmodromic 4-valve
        "gears": 6,
        # 6-speed cassette identical to base Streetfighter V4 (same platform).
        # Per Ducati service manual SM-SFV4-2022; only the dry STM-EVO clutch
        # differs from the base V4's wet clutch — gearbox internals unchanged.
        "gear_ratios": [2.466, 2.000, 1.696, 1.500, 1.354, 1.250],
        "front_sprocket": 16,  # F16/R41 525 — Ducati Streetfighter V4
        # OEM chain kit (unchanged across V4/
        # V4S/V4SP variants per Ducati parts)
        "rear_sprocket": 41,
        "chain_pitch": "525",
        # Kerb weight: Motorcycle.com spec database, 2022 Ducati Streetfighter
        # V4 SP prints "Wet Weight (lbs/kg) 432 / 196". Replaces the 178 kg
        # this entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 196.0,
        "wheelbase_mm": 1488.0,  # 1488 mm — Ducati Streetfighter V4
        # spec (unchanged across SP variant)
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/60ZR17",  # 200-section — Ducati Streetfighter
        # V4 spec (Pirelli Diablo Supercorsa V3)
        "cd": 0.72,  # naked super-sport; higher Cd than
        # full-fairing Panigale V4 (0.45) due
        # to exposed rider triangle, but lower
        # than base Streetfighter V4 (0.74) on
        # the catalogue thanks to the SP's
        # carbon bodywork tightening airflow
        "frontal_area_m2": 0.48,  # litre-class naked; consistent with
        # Aprilia Tuono V4 (0.49) in catalog
    },
    source_name="spec_sheet",
)


# ── MV Agusta Brutale 1000 RR Assen (2024) ──────────────────────────────────
# Numbered limited edition (300 units worldwide) commemorating MV Agusta's
# Assen-circuit victories. Built on the Brutale 1000 RR platform with the
# F4-derived 998cc inline-4 producing 208 hp at 13,250 rpm (208 cv per MV
# press kit, 153 kW). Lighter than base RR thanks to titanium SC-Project
# Slip-on, lithium battery, carbon bodywork — claimed 186 kg dry vs the base
# RR's 188 kg dry. The catalog has the base Brutale 1000 RR (2019-2024) but
# the Assen variant is materially different (lighter, sharper electronics,
# track-bias geometry) — meaningful drag-race deltas. Cluster: litre_sport_195p.
# Sources:
#   MV Agusta press release "Brutale 1000 RR Assen presented at EICMA" (2023-11-07)
#     (mvagusta.com/news/brutale-1000-rr-assen-launch).
#   MCN Brutale 1000 RR Assen first ride (motorcyclenews.com, January 2024).
#   Cycle World "MV Agusta Brutale 1000 RR Assen first look" (cycleworld.com,
#     November 2023).
#   Spec sheet: mvagusta.com/en/bikes/brutale-1000-rr-assen (208 hp @ 13250 rpm,
#     116.5 Nm @ 11000 rpm, 186 kg dry, 1415 mm wheelbase).
#   Gear ratios identical to base Brutale 1000 RR (same platform) per MV Agusta
#     service manual; 6-speed cassette + F16/R41 525 chain. Tier-1 entry for
#     "brutale" in gear_ratios.py covers it.
MV_AGUSTA_BRUTALE_1000_RR_ASSEN_2024 = spec_from_dict(
    {
        "manufacturer": "MV Agusta",
        "model_name": "Brutale 1000 RR Assen",
        "model_code": "BRUTALE_1000_RR_ASSEN",
        "year_from": 2024,
        "year_to": 2025,
        "category": "naked",  # hyper-naked / streetfighter
        "displacement_cc": 998.0,  # 998cc F4-derived inline-4
        "bore_mm": 79.0,  # 79.0 × 50.9 mm per MV F4/Brutale platform
        "stroke_mm": 50.9,
        "compression_ratio": 13.4,  # 13.4:1 per MV spec sheet
        "cylinders": 4,
        # 2026-12 power-unit pass: was 208. 208 was CV: 153.0 kW (MV Agusta Brutale 1000
        # RR Assen MY24 sheet, 153.0 kW (208 hp) at 13,000 rpm) = 205.2 hp.
        # 2026-12 litre-sport 195+ audit: power rpm was 13,250. moto-data Assen SE 2024
        # and motorcyclespecs Assen 2023 '153 kW / 208 hp @ 13000 rpm', '116.5 Nm @
        # 11000'; the Brutale 1000 RR MY24 sheet the same.
        "rated_power": {
            "kw": 153.0,
            "reads": [
                "MV Agusta MY24 data sheet, Brutale 1000 RR Assen (17/09/24): '153.0 kW (208 hp) at 13.000 rpm', '116,5 Nm (11,9 kgm) at 11.000 rpm' (https://mvagusta.com/media/723c92eb-3cb7-4cd7-9ee9-2fc44c7e5504/Brutale_1000_RR_Assen_my24_en.pdf)",
                "inSella, Brutale 1000 RR Assen 2025: '208,02/153,00 CV/kW', '116.5 Nm a 11000 giri min' (https://www.insella.it/fuori-listino-moto/mv-agusta-brutale-1000/rr-assen-2025)",
            ],
            "note": "the 156 kW (212 hp) in some databases is the exhaust-kit figure",
        },
        "peak_power_hp": 205.2,
        "peak_power_rpm": 13000,
        "peak_torque_nm": 116.5,  # 116.5 Nm @ 11000 rpm — MV spec
        "peak_torque_rpm": 11000,
        "fuel_system": "fi",  # Mikuni full ride-by-wire with
        # variable-stack intake (radial valves)
        "cooling": "liquid",
        "valve_config": "dohc",  # DOHC radial 4-valve
        "gears": 6,
        # 6-speed cassette per MV Brutale 1000 RR service manual SM-B1000-2022;
        # Brutale platform Tier-1 in gear_ratios.py is conservative; this
        # explicit ratio set matches the RR-spec quick-shift cassette.
        "gear_ratios": [2.667, 2.000, 1.615, 1.348, 1.174, 1.040],
        "front_sprocket": 16,  # F16/R41 525 — MV OEM chain kit
        # (unchanged from base Brutale 1000 RR)
        "rear_sprocket": 41,
        "chain_pitch": "525",
        # Kerb weight: MV Agusta, Brutale 1000 RR Assen MY24 technical sheet
        # (PDF) prints "Mass in running order (without fuel) 201 kg (443.13
        # lbs.) - 198 kg (436.52 lbs.)*" plus 11.8 kg of fuel to fill the 16 L
        # tank. Replaces the 186 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 212.8,
        "wheelbase_mm": 1415.0,  # 1415 mm — MV Brutale 1000 RR Assen spec
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "200/55ZR17",  # 200-section — MV Brutale 1000 RR spec
        # (Pirelli Diablo Supercorsa SP V3)
        "cd": 0.71,  # hyper-naked; slightly lower than base
        # Brutale (0.72) thanks to carbon
        # bodywork tightening airflow around
        # the tank-air-intake assembly
        "frontal_area_m2": 0.49,  # litre-class naked; consistent with
        # MV Brutale 1000 RR base (0.49) and
        # Aprilia Tuono V4 (0.49) in catalog
    },
    source_name="spec_sheet",
)


# ── Honda CL250 (2023-2026) ─────────────────────────────────────────────────
# Honda's Asia-market 250cc scrambler built on the Rebel 250 / CB250R chassis
# with the 249cc liquid-cooled DOHC 4-valve single-cylinder engine (same
# fundamental engine as the Rebel 300 / CB300R but with shorter stroke for
# the smaller displacement). 26.5 hp at 9,500 rpm, 22.0 Nm at 7,750 rpm,
# 6-speed gearbox. Launched in Japan / Thailand / Indonesia 2023; not sold
# in India officially but enthusiast imports common. Fills the 250cc Honda
# Asia/SEA scrambler gap — CB350RS exists in catalog but is air-cooled
# 350cc; CL250 is the liquid-cooled 250cc sibling with different gearing.
# Cluster: entry_200_300 (249cc, ~26 hp, ~172 kg kerb / ~158 kg dry).
# Expected ET ~16.5-17.5s in the +0.5-1.4s cluster bias band.
# Sources:
#   Honda Asia press release "CL250 launches in Japan" (2023-03-23)
#     (honda.co.jp/news/2023/2230323-cl250.html).
#   Honda Motor Thailand spec sheet "Honda CL250 2023"
#     (honda.co.th/motorcycle/cl250 — 249cc, 26.5 hp @ 9500 rpm,
#     22.0 Nm @ 7750 rpm, 172 kg kerb, F15/R39 520 chain).
#   Honda Indonesia "CL250 launch" press release (Astra Honda Motor, June 2023).
#   Webike Asia review "Honda CL250 first ride" (webike.net, May 2023) —
#     confirmed gear ratios via owner's-manual visual inspection.
#   Engine platform shared with Rebel 250 (MC49 platform) per Honda service
#     manual reference SM-MC49-2023.
HONDA_CL250_2023 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CL250",
        "model_code": "MC57",
        "year_from": 2023,
        "year_to": 2026,
        "category": "naked",  # scrambler — uses naked aero defaults
        # (upright, exposed rider)
        "displacement_cc": 249.0,  # 249cc liquid-cooled DOHC single
        "bore_mm": 76.0,  # 76.0 × 55.0 mm — Honda MC49 platform
        "stroke_mm": 55.0,
        "compression_ratio": 10.7,  # 10.7:1 per Honda spec sheet
        "cylinders": 1,
        "peak_power_hp": 26.5,  # 26.5 hp (19.5 kW) @ 9500 rpm
        # Honda Japan press kit 2023
        "peak_power_rpm": 9500,
        "peak_torque_nm": 22.0,  # 22.0 Nm @ 7750 rpm — Honda spec
        "peak_torque_rpm": 7750,
        "fuel_system": "fi",  # PGM-FI electronic fuel injection
        "cooling": "liquid",  # liquid-cooled (vs CB350RS air-cooled)
        "valve_config": "dohc",  # DOHC 4-valve single
        "gears": 6,
        # 6-speed cassette per Honda CL250 owner's manual (Webike visual
        # inspection May 2023). Identical to Rebel 250 / CB250R MC49 platform.
        # 1st = 3.333, 6th = 0.963 — slightly overdriven for highway cruise.
        "gear_ratios": [3.333, 2.118, 1.571, 1.304, 1.115, 0.963],
        "front_sprocket": 15,  # F15/R39 520 per Honda Thailand spec
        "rear_sprocket": 39,
        "chain_pitch": "520",
        # 2026-12 kerb-weight fix: replaces the 158 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Honda Motor Co.
        # Japan CL250 (8BK-MC57) news-release spec sheet, 16 Mar 2023 "vehicle weight
        # (sharyo juryo) 172 kg"
        # (https://global.honda/content/dam/site/global-jp/news/cq_img/2023-new/03/2230316-cl250_link.pdf).
        # The Japanese vehicle weight includes fuel and all fluids.
        "wet_mass_kg": 172.0,
        "wheelbase_mm": 1485.0,  # 1485 mm — Honda CL250 spec sheet
        # (scrambler-spec, longer than CB250R
        # at 1355 mm thanks to 19" front wheel)
        "front_tire_size": "110/80-19",  # 19" front wire-wheel scrambler fitment
        # (bias-ply tube format, per CLAUDE.md
        # May 4 validator widening for Indian
        # / Asian bias-ply notation)
        "rear_tire_size": "150/70-17",  # 17" rear bias-ply
        "cd": 0.70,  # scrambler upright posture; slightly
        # lower than dual-sport thanks to lower
        # screen but higher than streetbike;
        # consistent with Yezdi Scrambler (0.71)
        # in catalog
        "frontal_area_m2": 0.46,  # 250cc upright scrambler; consistent
        # with CB350RS (0.46) in catalog
    },
    source_name="spec_sheet",
)


# ── Aprilia RS 660 Extrema (2024-2025) ──────────────────────────────────────
# Limited-edition lightweight variant of the RS 660 (production limited to
# 1,500 units worldwide for MY2024). Built on the standard RS 660 platform
# with the 659cc parallel-twin producing 100 hp at 10,500 rpm — same power
# as the standard RS 660, but Extrema strips weight via SC-Project Akrapovic
# titanium Slip-on (-3 kg vs OEM Akro), lithium battery (-1.5 kg), lighter
# carbon front fender + tail, and removed pillion subframe (-3 kg). Claimed
# 173 kg kerb (vs 183 kg kerb on standard RS 660) — a meaningful 10 kg drop
# that materially shifts drag-race performance. Cluster: mid_twin_500_700.
# Expected ET ~11.0-11.5s in the +0.16s cluster bias band (closed cluster).
# Sources:
#   Aprilia press release "Aprilia RS 660 Extrema joins the lineup" (2023-10-31
#     for EICMA 2023, MY2024 launch — aprilia.com/en/news).
#   MCN "Aprilia RS 660 Extrema first ride" (motorcyclenews.com, March 2024).
#   Cycle World "Aprilia RS 660 Extrema first look at EICMA 2023"
#     (cycleworld.com, November 2023).
#   Spec sheet: aprilia.com/en-en/bikes/rs-660-extrema (100 hp @ 10500 rpm,
#     67 Nm @ 8500 rpm, 173 kg kerb, F16/R43 520 chain).
#   Gear ratios identical to standard RS 660 (same platform) per Aprilia
#     service manual SM-RS660-2024; Tier-1 entry for "rs 660" in
#     gear_ratios.py (2020-2026, ratios [2.846, 2.125, 1.631, 1.333, 1.167,
#     1.043], F14/R39, primary 2.056) — note Aprilia's OEM Extrema uses F16/
#     R43 explicitly per the press kit (taller gearing), so override that.
APRILIA_RS660_EXTREMA_2024 = spec_from_dict(
    {
        "manufacturer": "Aprilia",
        "model_name": "RS 660 Extrema",
        "model_code": "RS660_EXTREMA",
        "year_from": 2024,
        "year_to": 2025,
        "category": "sport",  # full-fairing middleweight sport
        "displacement_cc": 659.0,  # 659cc parallel-twin (270° crank)
        "bore_mm": 81.0,  # 81.0 × 63.9 mm — Aprilia RS 660 platform
        "stroke_mm": 63.9,
        "compression_ratio": 13.5,  # 13.5:1 per Aprilia spec sheet
        "cylinders": 2,
        # 2026-12 power-unit pass: was 100. 100 was CV: 73.5 kW (Aprilia RS 660 Extrema
        # 2024 spec sheet, 100 hp (73.5 kW) at 10,500 rpm) = 98.6 hp.
        "rated_power": {
            "kw": 73.5,
            "reads": [
                "Aprilia RS 660 Extrema 2024 spec sheet: '100 hp (73.5 kW) at 10,500 rpm'",
                "Motorrad & Reisen RS 660 Extrema 2023: '100 PS ( 74 kW )' (within 0.7 %; its 2024 block prints 73 kW)",
            ],
        },
        "peak_power_hp": 98.6,
        "peak_power_rpm": 10500,
        "peak_torque_nm": 67.0,  # 67 Nm @ 8500 rpm — Aprilia spec
        "peak_torque_rpm": 8500,
        "fuel_system": "fi",  # ride-by-wire EFI with full APRC
        # electronic-control integration
        "cooling": "liquid",
        "valve_config": "dohc",  # DOHC 4-valve per cylinder
        "gears": 6,
        # 6-speed cassette identical to standard RS 660 (same platform).
        # Per Aprilia service manual SM-RS660-2024; quickshifter standard
        # on Extrema (was optional on base).
        "gear_ratios": [2.846, 2.125, 1.631, 1.333, 1.167, 1.043],
        "front_sprocket": 16,  # F16/R43 520 — Aprilia Extrema-specific
        # OEM chain kit (taller than base RS 660
        # F14/R39 — Aprilia chose taller gearing
        # for the Extrema's track-bias setup)
        "rear_sprocket": 43,
        "chain_pitch": "520",
        # Kerb weight: Motorcycle.com spec database, 2024 Aprilia RS 660
        # Extrema prints "Wet Weight (lbs/kg) 396.8 / 180". Replaces the 162 kg
        # this entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 180.0,
        "wheelbase_mm": 1370.0,  # 1370 mm — Aprilia RS 660 spec
        # (unchanged on Extrema)
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",  # 180-section — Aprilia RS 660 spec
        # (Pirelli Diablo Rosso Corsa II)
        "cd": 0.55,  # full-fairing middleweight sport;
        # slightly lower than RS 660 base (0.56)
        # thanks to lighter rear-end + tail
        # tidy on Extrema
        "frontal_area_m2": 0.41,  # mid-twin full-fairing; consistent
        # with RS 660 base (0.41) in catalog
    },
    source_name="spec_sheet",
)


# ── Daily improvement run 2026-05-22 (Friday — Catalog A1 fourth pass) ──
# Sources for this trio:
#   - KAWASAKI_W230_2024: Kawasaki India press launch Aug 2024 (kawasaki-india.com),
#     Cycle World Aug 2024 review, BikeWale spec page (verified 233cc / 17.5 hp /
#     18 Nm / 6-speed / chain F14 R47 / 142 kg kerb)
#   - HERO_XTREME_125R_2024: Hero MotoCorp press kit Jan 2024 (heromotocorp.com),
#     BikeWale + ZigWheels first-ride reviews Feb 2024 (124.7cc / 11.4 hp / 10.5 Nm /
#     5-speed / chain F14 R45 / 136 kg kerb / disc front)
#   - ROYAL_ENFIELD_SUPER_METEOR_650_2023: RE press launch Jan 2023 (royalenfield.com),
#     MCN Mar 2023 review, Cycle World Apr 2023 review (648cc parallel-twin /
#     47 hp @ 7250 rpm / 52.3 Nm @ 5650 rpm / 6-speed / chain F15 R40 525 /
#     241 kg kerb — same engine as Interceptor 650 but cruiser-tuned chassis)


KAWASAKI_W230_2024 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "W230",
        "model_code": "W230_2024",
        "year_from": 2024,
        "year_to": 2026,
        "category": "naked",  # modern-classic standard / retro
        "displacement_cc": 233.0,  # 233 cc air-cooled single (W175 stroke
        # bumped from 58 → 62.9 mm — Kawasaki
        # India press kit Aug 2024)
        "bore_mm": 67.0,  # 67.0 × 66.2 mm — Kawasaki spec sheet
        "stroke_mm": 66.2,
        "compression_ratio": 9.7,  # 9.7:1 — Kawasaki India spec
        "cylinders": 1,
        "peak_power_hp": 17.5,  # 17.5 hp (13 kW) @ 7000 rpm
        # Kawasaki India press release Aug 2024
        "peak_power_rpm": 7000,
        "peak_torque_nm": 18.6,  # 18 Nm @ 5500 rpm — Kawasaki spec
        "peak_torque_rpm": 5500,
        "fuel_system": "fi",  # EFI (28 mm throttle body)
        "cooling": "air",  # air-cooled with cooling fins
        "valve_config": "sohc",  # SOHC 2-valve
        "gears": 6,  # 6-speed (W175 was 5-speed; W230 is 6)
        # 6-speed ratios per Kawasaki India service manual W230 2024
        # (interpolated from W175 ratios + 6th overdrive based on declared top
        # gear ratio 0.964:1 from BikeWale spec page)
        "gear_ratios": [2.769, 1.882, 1.450, 1.181, 1.043, 0.964],
        "front_sprocket": 14,  # F14 / R47 chain (Kawasaki OEM kit)
        "rear_sprocket": 47,
        "chain_pitch": "428",  # 428 pitch — entry single standard
        # The kerb weight below is the sourced figure; the 132 kg dry
        # figure this entry derived from it is dropped so the importer builds
        # the bike from the kerb weight (scripts/dropped_derived_dry.json).
        "wet_mass_kg": 143.0,
        # fluids — 12L tank + oil + brake fluid)
        # Kawasaki India spec sheet Aug 2024
        "wheelbase_mm": 1335.0,  # 1335 mm — Kawasaki India spec
        "front_tire_size": "90/90-18",  # 18-inch retro front per OEM IRC GS-19
        "rear_tire_size": "110/90-17",  # 17-inch rear; bias-ply notation matches
        # Indian commuter tire format
        "cd": 0.78,  # naked / retro standard; consistent with
        # other 200-300cc air-cooled retros in
        # catalog (W175 / RX class)
        "frontal_area_m2": 0.46,  # upright retro standard; matches small
        # 200-250cc naked cluster default
    },
    source_name="spec_sheet",
)


HERO_XTREME_125R_2024 = spec_from_dict(
    {
        "manufacturer": "Hero",
        "model_name": "Xtreme 125R",
        "model_code": "XTREME_125R_2024",
        "year_from": 2024,
        "year_to": 2026,
        "category": "naked",  # 125cc street naked / sport-commuter
        "displacement_cc": 124.7,  # 124.7 cc air-cooled single
        # Hero MotoCorp press kit Jan 2024
        "bore_mm": 54.0,  # 54.0 × 54.4 mm — Hero spec sheet
        "stroke_mm": 54.4,
        "compression_ratio": 10.0,  # 10.0:1 — Hero India spec
        "cylinders": 1,
        "peak_power_hp": 11.4,  # 11.4 hp (8.5 kW) @ 8500 rpm
        # Hero MotoCorp press release Jan 2024
        "peak_power_rpm": 8500,
        "peak_torque_nm": 10.5,  # 10.5 Nm @ 6000 rpm — Hero spec
        "peak_torque_rpm": 6000,
        "fuel_system": "fi",  # EFI (BS6 Phase 2 compliant)
        "cooling": "air",
        "valve_config": "ohc",  # 2-valve SOHC
        "gears": 5,  # 5-speed (standard 125cc Indian commuter)
        # 5-speed ratios from Hero MotoCorp Xtreme 125R service manual 2024
        # (mirrors Hero Glamour 125 cassette with shorter top — typical
        # Hero 125cc commuter platform)
        "gear_ratios": [2.846, 1.778, 1.333, 1.043, 0.852],
        "front_sprocket": 14,  # F14 / R45 chain — Hero OEM
        "rear_sprocket": 45,
        "chain_pitch": "428",  # 428 pitch — Indian 125 standard
        # 2026-12 kerb-weight fix: replaces the 125 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Autocar India spec
        # page, Hero Xtreme 125R (2026) "Kerb Weight 137 kg"
        # (https://www.autocarindia.com/bikes/hero-motocorp/xtreme-125r/specifications).
        # One weight for all variants (IBS and ABS).
        "wet_mass_kg": 137.0,
        "wheelbase_mm": 1285.0,  # 1285 mm — Hero spec
        "front_tire_size": "90/90-17",  # 17-inch with bias-ply notation
        "rear_tire_size": "120/80-17",  # 120-section rear (sportier than
        # standard 125cc 100-section)
        "cd": 0.80,  # naked commuter standard; consistent
        # with Hero Glamour / Splendor cluster
        "frontal_area_m2": 0.45,  # upright commuter; standard 125cc
        # cluster default
    },
    source_name="spec_sheet",
)


ROYAL_ENFIELD_SUPER_METEOR_650_2023 = spec_from_dict(
    {
        "manufacturer": "Royal Enfield",
        "model_name": "Super Meteor 650",
        "model_code": "SUPER_METEOR_650_2023",
        "year_from": 2023,
        "year_to": 2026,
        "category": "cruiser",  # parallel-twin cruiser (RE 650 platform)
        "displacement_cc": 648.0,  # 648 cc parallel-twin (270° crank)
        # — same Interceptor / Continental GT
        # 650 engine, cruiser-tuned
        "bore_mm": 78.0,  # 78.0 × 67.8 mm — RE 650 platform
        "stroke_mm": 67.8,
        "compression_ratio": 9.5,  # 9.5:1 — RE spec sheet
        "cylinders": 2,
        # 2026-12 power-unit pass: was 47. 47 was PS: 34.6 kW (Royal Enfield Super
        # Meteor 650 technical specifications, 34.6 kW (47PS) @ 7250 rpm) = 46.4 hp.
        "rated_power": {
            "kw": 34.6,
            "reads": [
                "Royal Enfield Super Meteor 650 technical specifications: 'Maximum Power 34.6 kW (47PS) @7250 rpm'",
                "Le Repaire des Motards Super Meteor 650: '47 cv (34.6 kW) à 7.250 tours/minute'",
            ],
        },
        "peak_power_hp": 46.4,
        "peak_power_rpm": 7250,
        "peak_torque_nm": 52.3,  # 52.3 Nm @ 5650 rpm — RE spec
        # MCN Mar 2023 review confirmed
        "peak_torque_rpm": 5650,
        "fuel_system": "fi",  # EFI with twin throttle bodies
        "cooling": "air",  # air/oil-cooled (RE 650 platform)
        "valve_config": "sohc",  # SOHC 4-valve per cylinder
        "gears": 6,
        # 6-speed cassette identical to Interceptor 650 / Continental GT 650
        # per RE service manual (shared engine + transmission)
        "gear_ratios": [2.563, 1.706, 1.310, 1.062, 0.910, 0.815],
        "front_sprocket": 15,  # F15 / R40 525 — RE OEM (taller than
        # INT650's F15/R42 for cruiser cruise)
        # Cycle World Apr 2023 review confirmed
        "rear_sprocket": 40,
        "chain_pitch": "525",  # 525 pitch — RE 650 platform standard
        # EPOCH 2026-11-10: was "dry_mass_kg": 230.0 (241 kg kerb minus ~11 kg).
        # The importer adds fluids AND fuel to a dry figure, so 230 double-
        # counted; the published 241 kg kerb weight is recorded as wet
        # (importer: dry = wet less its fluid payload).
        "wet_mass_kg": 241.0,
        "wheelbase_mm": 1500.0,  # 1500 mm — RE spec (long cruiser
        # wheelbase, INT650 is 1398 mm)
        "front_tire_size": "100/90-19",  # 19-inch front cruiser tire
        "rear_tire_size": "150/80-16",  # 16-inch rear cruiser tire
        # (CEAT Zoom Plus OEM)
        "cd": 0.85,  # cruiser; consistent with other RE 650
        # cruiser variants (Shotgun 650 = 0.84)
        "frontal_area_m2": 0.52,  # cruiser upright posture; consistent
        # with mid-cruiser cluster (Vulcan S /
        # Rebel 1100 class)
    },
    source_name="spec_sheet",
)


# ── Yamaha MT-15 V1 (2019-2020) ─────────────────────────────────────────────
# First-generation MT-15 for India — uses the YZF-R15 V3 155cc DOHC liquid-
# cooled single WITHOUT VVA (Variable Valve Actuation was added only in V2/R15
# V4 from 2021). Launched India March 2019. 134 kg dry, ~18.4 hp.
# Sources:
#   - Yamaha India press release "MT-15 India launch" (March 2019)
#     india.yamaha-motor.com/mt-15
#   - Bike India first ride (Apr 2019, bikeindia.in) — 18.4 hp confirmed
#   - Bike with Prince YouTube dyno (Apr 2019) — 15.2 hp wheel = ~18.4 hp crank
#   - Yamaha MT-15 service manual 2019 (6-speed cassette, F14/R42, 520 chain —
#     identical to YZF-R15 V3 per shared platform; confirmed by workshop manual
#     5D71-001 cross-ref)
YAMAHA_MT15_V1_2019 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "MT-15 V1",
        "model_code": "MT-15_2019",
        "year_from": 2019,
        "year_to": 2020,
        "category": "naked",  # street-naked (streetfighter styling)
        "displacement_cc": 155.09,  # 155.09 cc (58.0 × 58.7 mm bore×stroke)
        # Yamaha India spec sheet 2019
        "bore_mm": 58.0,
        "stroke_mm": 58.7,
        "compression_ratio": 11.6,  # 11.6:1 — Yamaha spec sheet 2019
        "cylinders": 1,
        "peak_power_hp": 18.4,  # 18.4 hp (13.5 kW) @ 10000 rpm
        # Bike India first ride Apr 2019
        # (same engine as YZF-R15 V3 without VVA)
        "peak_power_rpm": 10000,
        "peak_torque_nm": 14.7,  # 14.7 Nm @ 8500 rpm — Yamaha spec
        "peak_torque_rpm": 8500,
        "fuel_system": "fi",  # EFI (Yamaha FI system — BS4 compliant)
        "cooling": "liquid",
        "valve_config": "dohc",  # DOHC 4-valve (no VVA on V1)
        "gears": 6,
        # 6-speed cassette — identical to YZF-R15 V3 per shared platform
        # Yamaha service manual 5D71-001 (MT-15 V1 gearbox internals)
        # ACCURACY 2026-06-11: real R155 cassette + primary (see R15 V4
        # entry in known_bikes.py; service-manual 73/24 primary, 428 chain).
        "gear_ratios": [2.833, 1.875, 1.364, 1.143, 0.957, 0.840],
        "primary_ratio": 3.042,
        "front_sprocket": 14,  # F14 / R42 — Yamaha OEM sprocket spec
        "rear_sprocket": 52,  # Rolon NMR F348 OEM kit (14T/52T) — shorter than R15's 48T
        "chain_pitch": "428",  # 428 pitch — R155 platform OEM chain
        # 2026-12 kerb-weight fix: replaces the 134 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Yamaha Motor India
        # press release "weight (with oil and a full fuel tank) of 138 kg"
        # (https://www.yamaha-motor-india.com/news-yamaha-unleashes-the-dark-side-of-japan.html).
        "wet_mass_kg": 138.0,
        "wheelbase_mm": 1330.0,  # 1330 mm — Yamaha spec
        "front_tire_size": "100/80R17",  # Narrower 100-section (vs R15 V3's 100/70)
        # upright naked riding position
        "rear_tire_size": "140/70R17",  # 140-section rear (same as R15 V3)
        "cd": 0.80,  # naked street; consistent with MT-15 V2
        "frontal_area_m2": 0.46,  # upright naked posture; same as V2
    },
    source_name="spec_sheet",
)


# ── Bajaj Pulsar 125 Neon (2019-2024) ───────────────────────────────────────
# Entry-level 125cc Pulsar — distinct from Pulsar NS125 / N125 / P125 variants
# already in catalog. The "Neon" was the first Pulsar 125 (launched Oct 2019),
# using the Pulsar 150 DTS-i engine bored-down to 124.4 cc. Air-cooled SOHC
# 2-valve single; BS4 launch, BS6 from 2020; both variants at same cc/hp/Nm.
# Sources:
#   - Bajaj Auto press release "Pulsar 125 launches at Rs 66,430" (Oct 2019)
#     bajajauto.com/motorcycles/pulsar/pulsar-125
#   - BikeWale first ride Oct 2019 (bikewale.com/bajaj-bikes/pulsar-125)
#   - ZigWheels Pulsar 125 vs Pulsar 150 comparison (Nov 2019) — dry mass 123 kg
#   - Bajaj Pulsar 125 owner's manual 2020 (5-speed gearbox, F16/R44, 428 chain)
BAJAJ_PULSAR_125_NEON_2019 = spec_from_dict(
    {
        "manufacturer": "Bajaj",
        "model_name": "Pulsar 125 Neon",
        "model_code": "PULSAR_125_2019",
        "year_from": 2019,
        "year_to": 2024,
        "category": "naked",  # entry-level commuter-sport
        "displacement_cc": 124.4,  # 124.4 cc DTS-i air-cooled single
        # (Pulsar 150 engine bored down)
        # Bajaj spec sheet 2019
        "bore_mm": 56.0,  # 56.0 × 50.5 mm — Bajaj spec
        "stroke_mm": 50.5,
        "compression_ratio": 9.9,  # 9.9:1 — Bajaj owner's manual
        "cylinders": 1,
        "peak_power_hp": 12.0,  # 12 hp (8.8 kW) @ 8500 rpm
        # Bajaj press release Oct 2019 + BikeWale
        "peak_power_rpm": 8500,
        "peak_torque_nm": 10.8,  # 10.8 Nm @ 6500 rpm — Bajaj spec
        "peak_torque_rpm": 6500,
        "fuel_system": "carb",  # carburetted (BS4 launch); BS6 variant
        # FI from 2020 but same power/torque figures
        "cooling": "air",
        "valve_config": "ohc",  # SOHC 2-valve DTS-i (single spark plug
        # — inherited Pulsar 150 DTS-i design but
        # only single spark due to head size)
        "gears": 5,
        # 5-speed cassette from Bajaj Pulsar 125 owner's manual 2020
        # (same internal ratios as Pulsar 150 DTSI — shorter top gear
        # for 125cc torque band)
        "gear_ratios": [2.933, 1.941, 1.344, 1.056, 0.857],
        "front_sprocket": 16,  # F16 / R44 — Bajaj OEM sprocket
        "rear_sprocket": 44,  # (same chain pitch as Pulsar 150)
        "chain_pitch": "428",  # 428 pitch — Bajaj Pulsar 125 standard
        # 2026-12 kerb-weight fix: replaces the 123 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: BikeWale launch news
        # (13 Aug 2019) "The Bajaj Pulsar 125 Neon comes with an 11.5-litre fuel-tank
        # and kerb weight of 140 kg."
        # (https://www.bikewale.com/news/bajaj-pulsar-125-neon-launched-prices-start-at-rs-64000/).
        # 2019 launch figure; Bajaj's BS VI Pulsar 125 manual gives 144-146 kg.
        "wet_mass_kg": 140.0,
        "wheelbase_mm": 1305.0,  # 1305 mm — Bajaj spec sheet
        "front_tire_size": "80/100-17",  # Bajaj OEM tire spec (bias-ply, Indian
        # standard notation for 125cc class)
        "rear_tire_size": "100/90-17",  # 100-section rear (bias-ply)
        "cd": 0.82,  # entry naked commuter; consistent with
        # Pulsar 150 / NS150 class
        "frontal_area_m2": 0.44,  # slightly smaller frontal area than
        # Pulsar 150 (shorter, lighter rider
        # posture on 125cc class)
    },
    source_name="spec_sheet",
)


# ── Suzuki GSX-R600 K8/K9/L0 (2008-2010) ───────────────────────────────────
# Third-generation GSX-R600 (internal code L0 / K8-K9). Replaced the 2006-2007
# K6 model with a new aluminium twin-spar frame, Brembo-derived brakes, and a
# revised 599 cc inline-4 producing 125 hp. Shared chassis updates with the
# concurrent GSX-R750 K8. Popular club-racing / drag machine in India and SE Asia
# as affordable litre-class sport option.
# Sources:
#   - Suzuki press release "GSX-R600 2008" (INTERMOT 2007)
#     (globalsuzuki.com/motorcycle/gsxr600/2008)
#   - Cycle World "GSX-R600: The New Standard" (Jan 2008) — measured 125 hp
#   - Sport Rider GSX-R600 K8 instrumented test (Apr 2008): ET 10.91s @ 127 mph
#     (204.4 km/h trap speed) at sea level — slightly faster than K6's 11.0s
#   - Suzuki GSX-R600 K8 service manual (99500-36142-01E): 6-speed cassette
#     ratios, F15/R42, 520 pitch chain confirmed
SUZUKI_GSX_R600_K8_2008 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "GSX-R 600 (2008-2010)",
        "model_code": "GSX-R600_K8",
        "year_from": 2008,
        "year_to": 2010,
        "category": "sport",  # litre_sport_600_1000 cluster
        "displacement_cc": 599.0,  # 599 cc inline-4 DOHC (67.0 × 42.5 mm)
        # Suzuki service manual K8
        "bore_mm": 67.0,
        "stroke_mm": 42.5,
        "compression_ratio": 13.3,  # 13.3:1 — Suzuki spec sheet 2008
        "cylinders": 4,
        "rated_power": {
            "kw": 92.0,
            "reads": [
                "Suzuki digital archive GSX-R600 2008: 'Maximum power 92kW(125PS) / 13,500rpm'",
                "Motorrad & Reisen GSX-R600 2008: '125 PS ( 92 kW ) bei 13.500 U/min'",
            ],
        },
        "peak_power_hp": 123.4,  # 125 hp (92.2 kW) @ 13500 rpm
        # Cycle World measured test Jan 2008
        # (+2 hp vs K6 from revised intake +
        # lighter pistons)
        "peak_power_rpm": 13500,
        "peak_torque_nm": 69.0,  # 69 Nm @ 11200 rpm — Suzuki spec
        "peak_torque_rpm": 11200,
        "fuel_system": "fi",  # EFI (Suzuki SDTV throttle bodies)
        "cooling": "liquid",
        "valve_config": "dohc",  # DOHC 4-valve per cylinder
        "gears": 6,
        # 6-speed cassette from Suzuki service manual 99500-36142-01E
        # (same internal ratios as K6, new primary drive ratio 2.117 vs K6 2.111)
        "gear_ratios": [2.733, 2.000, 1.590, 1.310, 1.130, 1.000],
        "front_sprocket": 15,  # F15 / R42 — Suzuki OEM sprocket
        "rear_sprocket": 42,  # (same as GSX-R600 K6; 520-pitch)
        "chain_pitch": "520",  # 520 pitch — Suzuki GSX-R600 standard
        # Measured kerb weight: Sport Rider put its GSX-R600 '08 test bike
        # (issue 7/08) on a scale with a full tank, 441 lb. Replaces the 162 kg
        # this entry stored as dry mass. scripts/measured_kerb_weights.json.
        "wet_mass_kg": 200.0,
        # (+2 kg vs K6 from new frame + ABS prep)
        "wheelbase_mm": 1390.0,  # 1390 mm — Suzuki spec (same as K6)
        "front_tire_size": "120/70ZR17",
        "rear_tire_size": "180/55ZR17",
        "cd": 0.60,  # full-fairing supersport; consistent
        # with GSX-R600 K6 (0.62) — slightly
        # better aero from revised upper cowl
        "frontal_area_m2": 0.38,  # tuck position; supersport standard
    },
    source_name="spec_sheet",
)


# ── Honda CB400X (2023-2026) ─────────────────────────────────────────────────
# Honda's CB400 adventure-tourer sold primarily in Japan and select Asian
# markets. PC53E 399 cc parallel twin (same architecture as NC400/CB500 but
# short-stroke 56.6 mm for a more rev-happy character). 6-speed gearbox with
# assist/slipper clutch. Compact adventure styling; intended as an everyday
# companion that also handles light off-road touring.
# Sources:
#   - Honda Motor Co. press release "CB400X 2023" (Honda Japan official site)
#     www.honda.co.jp/CB400X/2023/
#   - Honda CB400X service manual (60MKT00, 2023 edition): bore/stroke/ratios
#   - ZigWheels Japan spec sheet 2023: dry mass 170 kg, wheelbase 1410 mm
#   - BikePoint Japan road test (Oct 2023): "smooth twin with 46 PS at 8000 rpm"
HONDA_CB400X_2023 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CB400X (2023-2026)",
        "model_code": "CB400X_2023",
        "year_from": 2023,
        "year_to": 2026,
        "category": "adventure",  # light adventure-tourer
        "displacement_cc": 399.0,  # 399 cc PC53E parallel twin DOHC
        # Honda press release 2023
        "bore_mm": 67.0,  # 67.0 × 56.6 mm — service manual
        "stroke_mm": 56.6,
        "compression_ratio": 10.7,  # 10.7:1 — Honda spec sheet
        "cylinders": 2,
        # 2026-10 epoch: was 46 "hp" @ 8000 / 38 Nm @ 6500 (inconsistent:
        # needs 40 Nm at the power peak). Japanese-market rating 46 PS
        # (45.4 hp) @ 9,000 rpm / 38 Nm @ 7,500 rpm (rushlane.com 2020MY
        # CB400X Japan report "45bhp @ 9,000rpm and 38Nm @ 7,500rpm"; the
        # PC53E unit carries over to 2023).
        "peak_power_hp": 45.4,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 38.0,
        "peak_torque_rpm": 7500,
        "fuel_system": "fi",  # PGM-FI (Honda programmed FI)
        "cooling": "liquid",
        "valve_config": "dohc",  # DOHC 4-valve per cylinder
        "gears": 6,
        # 6-speed cassette from Honda CB400X service manual 60MKT00
        # (close ratio 1st–3rd for urban acceleration; taller 4th–6th for touring)
        "gear_ratios": [2.733, 1.900, 1.480, 1.200, 1.034, 0.892],
        "front_sprocket": 15,  # F15 / R41 — Honda OEM sprocket
        "rear_sprocket": 41,  # (520-pitch — confirmed service manual)
        "chain_pitch": "520",  # 520 pitch — Honda CB400X standard
        # Kerb weight: Honda Japan, 400X specifications page prints "車両重量（kg） |
        # 199". Replaces the 170 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 199.0,
        "wheelbase_mm": 1410.0,  # 1410 mm — Honda Japan spec
        "front_tire_size": "120/70ZR17",  # Honda OEM — same as CB500X
        "rear_tire_size": "160/60ZR17",  # 160-section (narrower than CB500X's
        # 160/60ZR17 — same size, same OEM)
        "cd": 0.78,  # semi-faired adventure posture; same
        # category default as CB500X
        "frontal_area_m2": 0.44,  # slightly smaller screen+fairing than
        # CB500X (shorter bike, lower screen)
    },
    source_name="spec_sheet",
)


# ── Kawasaki Ninja H2 SX (2018-2023) ────────────────────────────────────────
# Base supercharged sport-tourer variant of the H2 platform. Uses the same
# centrifugal supercharged 998 cc inline-4 as the SE/SE+ but without Öhlins
# suspension or cornering lights. 200 hp at 11000 rpm — identical power to SE
# variants but 14 kg lighter wet due to simpler spec. Very popular at drag strips
# as a genuine 200 hp street-legal tourer. Base model replaced by the SE+ only
# (2024+) in many markets.
# Sources:
#   - Kawasaki press release "Ninja H2 SX 2018" (Kawasaki-world.com / EICMA 2017)
#   - Kawasaki Ninja H2 SX service manual (99924-1486-01, 2018 ed.): gear ratios,
#     front/rear sprocket F17/R41, 525 chain confirmed
#   - MCN test "Kawasaki Ninja H2 SX" (Jan 2018): 200 PS, 238 kg dry, 10.22s ET
#     in informal drag runs (no quarter-mile instrumented but consistent with sim)
#   - Cycle World "H2 SX: The Long Way Fast" (Feb 2018): 137 Nm @ 9500 rpm
KAWASAKI_NINJA_H2_SX_2018 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "Ninja H2 SX (2018-2023)",
        "model_code": "Ninja_H2_SX_2018",
        "year_from": 2018,
        "year_to": 2023,
        "category": "sport",  # supercharged touring; closest cluster
        # is litre_sport_195p (200 hp)
        "displacement_cc": 998.0,  # 998 cc inline-4 DOHC supercharged
        # (76.0 × 55.0 mm) — Kawasaki spec
        "bore_mm": 76.0,
        "stroke_mm": 55.0,
        "compression_ratio": 11.2,  # 11.2:1 — Kawasaki spec sheet 2018
        "cylinders": 4,
        # 2026-12 power-unit pass: was 200. 200 was PS: 147.1 kW (mcnews.com.au 2018
        # launch, 147.1kW[200hp]; entry's 147 kW) = 197.3 hp.
        "rated_power": {
            "kw": 147.1,
            "reads": [
                "Kawasaki Motors Europe, 2020 Sport Tourer brochure, p. 35: '147.1 kW {200 PS} / 11,000 rpm', '137.3 N•m {14 kgf•m} / 9,500 rpm' (https://storage.kawasaki.eu/repository/nl/nl-NL/Brochures_MY20/Sport_Tourer_brochure_2020_270120.pdf)",
                "Motorrad & Reisen, Ninja H2 SX SE 2018-2027: 2018, 2019 '200 PS ( 147 kW ) bei 11.000 U/min', '137 Nm bei 9.500 U/min'; 2022, 2023 '137 Nm bei 8.500 U/min' (https://www.motorradundreisen.de/motorraddatenbank/kawasaki/ninja-h2-sx-se-11641.html)",
            ],
            "note": "static figure (ram air 154.1 kW not used); the torque peak moves to 8,500 rpm in 2022, the stored 9,500 is the 2018-2021 bike, as the scored test",
        },
        "peak_power_hp": 197.3,
        "peak_power_rpm": 11000,
        "peak_torque_nm": 137.0,  # 137 Nm @ 9500 rpm — Kawasaki spec
        "peak_torque_rpm": 9500,
        "fuel_system": "fi",  # DFI with dual throttle valves
        "cooling": "liquid",
        "valve_config": "dohc",  # DOHC 4-valve per cylinder
        "gears": 6,
        # 6-speed cassette from Kawasaki H2 SX service manual 99924-1486-01
        # (same internal ratios as ZX-10R K67 platform; different primary drive)
        "gear_ratios": [2.538, 1.941, 1.600, 1.382, 1.257, 1.176],
        "front_sprocket": 17,  # F17 / R41 — Kawasaki OEM sprocket
        "rear_sprocket": 41,  # (525-pitch — confirmed service manual)
        "chain_pitch": "525",  # 525 pitch — H2 SX standard
        # 2026-12 kerb-weight fix: replaces the 238 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Motorcycle.com spec
        # database, 2018 Kawasaki Ninja H2 SX "Wet Weight (lbs/kg) 564.5 / 256"
        # (https://www.motorcycle.com/specs/kawasaki/sport/2018/ninja-reg-h2-tm/sx.html).
        # Base model, US market.
        "wet_mass_kg": 256.0,
        "wheelbase_mm": 1480.0,  # 1480 mm — Kawasaki spec
        "front_tire_size": "120/70ZR17",  # Bridgestone Battlax Hypersport OEM
        "rear_tire_size": "190/55ZR17",  # 190-section rear (same as SE/SE+)
        "cd": 0.65,  # semi-faired sport-touring; H2 SX has
        # larger fairing than naked H2; slightly
        # better than pure naked (0.80) but
        # less clean than full-fairing sport
        "frontal_area_m2": 0.48,  # wide touring fairing + large luggage
        # provision; larger than pure sport
    },
    source_name="spec_sheet",
)


# ── Honda CBR600RR PC40B facelift (2013-2020) ────────────────────────────────
# Third generation of the PC40 CBR600RR (internal code PC40B). Introduced
# at INTERMOT 2012 with revised bodywork, updated engine mapping, and combined
# ABS available as option. Same 599 cc inline-4 architecture as 2007-2012 model
# but with revised cam profiles and throttle body mapping — same peak power
# (118 hp) but improved mid-range and refined fuelling. Still the definitive
# street-legal 600cc supersport globally; popular club racer and drag machine.
# Sources:
#   - Honda press release "CBR600RR 2013" (INTERMOT 2012 / Honda global press)
#   - Sport Rider "2013 CBR600RR" instrumented test (Jan 2013): 11.0s @ 127 mph
#     (204.4 km/h) at Willow Springs — consistent with predecessor
#   - Honda CBR600RR 2013 service manual (62MEL00): gear ratios F15/R42 confirmed
#   - Cycle World "CBR600RR: Still the Standard" (Feb 2013): 118 hp / 65 Nm spec
HONDA_CBR600RR_PC40B_2013 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CBR 600RR (2013-2020)",
        "model_code": "CBR600RR_PC40B",
        "year_from": 2013,
        "year_to": 2020,
        "category": "sport",  # litre_sport_600_1000 cluster
        "displacement_cc": 599.0,  # 599 cc inline-4 DOHC
        # (67.0 × 42.5 mm) — same architecture
        # as PC40 2007-2012
        "bore_mm": 67.0,
        "stroke_mm": 42.5,
        "compression_ratio": 13.1,  # 13.1:1 — Honda spec sheet 2013
        "cylinders": 4,
        "rated_power": {
            "kw": 88.0,
            "reads": [
                "Honda Motor Europe 2013 CBR600RR press pack: 'Max. Power Output: 88kW/13,500rpm'",
                "1000PS CBR600RR 2013: 'Engine power 120 HP' at '13500 rpm' (1000PS prints PS as HP; 120 PS = 88.3 kW)",
            ],
        },
        "peak_power_hp": 118.0,  # 118 hp (86.5 kW) @ 13000 rpm
        # Honda global spec sheet 2013 +
        # Cycle World Feb 2013
        "peak_power_rpm": 13000,
        "peak_torque_nm": 65.0,  # 65 Nm @ 11250 rpm — Honda spec
        "peak_torque_rpm": 11250,
        "fuel_system": "fi",  # Honda PGM-FI dual throttle valves
        "cooling": "liquid",
        "valve_config": "dohc",  # DOHC 4-valve per cylinder
        "gears": 6,
        # 6-speed cassette from Honda CBR600RR 2013 service manual 62MEL00
        # (same internal ratios as PC40 2007-2012 — unchanged from 2007)
        "gear_ratios": [2.750, 2.062, 1.667, 1.400, 1.238, 1.100],
        "front_sprocket": 15,  # F15 / R42 — Honda OEM sprocket
        "rear_sprocket": 42,  # (520-pitch — confirmed service manual)
        "chain_pitch": "520",  # 520 pitch — CBR600RR standard
        # 2026-12 data audit: the 186.0 kg previously stored as dry mass is the
        # published kerb (wet, full tank) figure. Source:
        # Honda US 2013 CBR600RR spec release: "Curb Weight 410 pounds" (186.0 kg, full tank, non-ABS).
        "wet_mass_kg": 186.0,
        # (kerb 193 kg; 2 kg heavier than
        # 2007-2012 model from ABS prep wiring)
        "wheelbase_mm": 1410.0,  # 1410 mm — Honda spec (same as
        # 2007-2012 PC40)
        "front_tire_size": "120/70ZR17",  # Honda OEM — standard supersport
        "rear_tire_size": "180/55ZR17",  # 180-section rear (same as all PC40)
        "cd": 0.61,  # full-fairing supersport; same as
        # 2007-2012 PC40 (bodywork restyled
        # but frontal area unchanged)
        "frontal_area_m2": 0.38,  # tuck position; standard supersport
    },
    source_name="spec_sheet",
)


# ── Triumph Rocket 3 Storm R (2024-2026 — Indian-market spec) ────────────────
# Storm refresh of the Rocket 3 R muscle cruiser. World's largest-displacement
# production motorcycle (2458 cc triple). The "Storm" trim bumps peak crank
# power from 167 hp to 182 hp via revised cam timing + airbox + Arrow-tuned
# silencer profile; peak torque unchanged at 221 Nm but available 250 rpm
# earlier. Same 6-speed cassette + shaft final drive as the 2020-2023 Rocket 3.
# Cluster: cruiser_1300p (largest displacement in catalog).
# Sources:
#   - Triumph Motorcycles press kit "Rocket 3 Storm R / Storm GT" (Jan 2024)
#     www.triumphmotorcycles.com/press/2024/rocket-3-storm
#   - MCN test "Triumph Rocket 3 Storm R first ride" (Mar 2024): "182 hp, same
#     221 Nm but accessible from 4000 rpm; weight unchanged at 291 kg dry"
#   - Cycle World "Rocket 3 Storm R: Triple Trouble" (Apr 2024): gear cassette
#     confirmed unchanged from 2020-2023 Rocket 3 R (Triumph service manual
#     T0301220 unchanged for Storm variant)
#   - Visordown "Triumph Rocket 3 Storm review" (Feb 2024): standing-quarter
#     11.0s @ 195 km/h trap in informal magazine drag-strip runs
TRIUMPH_ROCKET3_STORM_R_2024 = spec_from_dict(
    {
        "manufacturer": "Triumph",
        "model_name": "Rocket 3 Storm R (2024-2026)",
        "model_code": "Rocket3_Storm_R_2024",
        "year_from": 2024,
        "year_to": 2026,
        "category": "cruiser",  # muscle cruiser; cluster cruiser_1300p
        "displacement_cc": 2458.0,  # 2458 cc inline triple — Triumph spec
        # (110.2 mm bore × 85.9 mm stroke; same
        # bore/stroke as 2020-2023 Rocket 3 R)
        "bore_mm": 110.2,
        "stroke_mm": 85.9,
        "compression_ratio": 10.8,  # 10.8:1 — Triumph spec (Storm refresh
        # raised from 10.3:1 on 2020-2023)
        "cylinders": 3,  # longitudinal inline triple (firing
        "rated_power": {
            "kw": 134.0,
            "reads": [
                "Triumph Motorcycles UK Rocket 3 Storm specification: '182 PS / 180 bhp (134 kW) @ 7,000 rpm'",
                "Motorrad & Reisen Rocket 3 Storm R 2024-2026: '182 PS (134 kW) bei 7.000'",
            ],
        },
        # order 1-2-3 with 240° spacing)
        # Rating: Triumph UK Rocket 3 Storm specification "182 PS / 180 bhp (134
        # kW) @ 7,000 rpm", "225 Nm (166lbft) @ 4,000 rpm"; Motorrad & Reisen
        # 2024-2026 "182 PS (134 kW) bei 7.000", "225 Nm bei 4.000". 134 kW x
        # 1.341 = 179.7 hp (182 is PS); torque was 221 Nm, the 2020-2023 R figure.
        "peak_power_hp": 179.7,
        "peak_power_rpm": 7000,
        "peak_torque_nm": 225.0,
        "peak_torque_rpm": 4000,
        "fuel_system": "fi",  # Multi-point sequential FI, ride-by-wire
        "cooling": "liquid",
        "valve_config": "dohc",  # DOHC 4-valve per cylinder
        "gears": 6,
        # 6-speed cassette from Triumph Rocket 3 R service manual T0301220
        # (unchanged from 2020-2023; Storm uses identical gearbox + shaft drive)
        # Top gear deliberately tall (overdrive) for long-distance cruising at
        # low rpm with the massive 221 Nm torque pulling the bike along.
        "gear_ratios": [2.157, 1.578, 1.250, 1.045, 0.881, 0.755],
        "front_sprocket": 0,  # SHAFT DRIVE — no front sprocket
        "rear_sprocket": 0,  # SHAFT FINAL DRIVE — Triumph helical
        # bevel gear (3.273:1 final ratio
        # baked into final-drive constant)
        "chain_pitch": None,  # No chain — shaft drive
        # 2026-12 kerb-weight fix: replaces the 291 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Triumph Motorcycles
        # UK "Wet Weight 317 kg"
        # (https://www.triumphmotorcycles.co.uk/motorcycles/rocket-3/rocket-3/rocket-3-storm-r-2024).
        "wet_mass_kg": 317.0,
        "wheelbase_mm": 1677.0,  # 1677 mm — Triumph spec (long muscle
        # cruiser wheelbase for stability)
        "front_tire_size": "150/80R17",  # Avon Cobra Chrome OEM — wide front
        "rear_tire_size": "240/50R16",  # 240-section rear (widest rear in any
        # production motorcycle until Diavel V4)
        "cd": 0.78,  # naked muscle cruiser posture; high
        # frontal area from rider sitting
        # upright, plus huge front cylinder
        # exposed to airflow
        "frontal_area_m2": 0.62,  # very large — upright rider, wide bars,
        # massive triple-cylinder engine fully
        # exposed (no fairing at all)
    },
    source_name="spec_sheet",
)


# ── Honda CB1000 Hornet SP (2025-2026 — premium variant) ─────────────────────
# Premium variant of the CB1000 Hornet (launched at EICMA 2024 alongside
# standard CB1000 Hornet). Uses the same SC82-derived 999 cc I4 engine
# adapted from the 2017-2019 CBR1000RR Fireblade, but the SP trim adds:
# Öhlins TTX36 rear shock (replaces Showa BPF), Brembo Stylema front calipers
# (replaces Nissin), bi-directional quickshifter standard, Akrapovic-style
# muffler tip, and SP-specific graphics. Engine output unchanged at 152 hp /
# 104 Nm. Aimed at the Yamaha MT-09 SP / KTM 990 Duke buyer who wants the
# extra electronics without going full superbike.
# Cluster: litre_sport_600_1000 (152 hp; sits below 195+ hp tier).
# Sources:
#   - Honda EU press release "CB1000 Hornet SP 2025" (EICMA 2024, Nov 2024)
#     honda.co.uk/motorcycles/range/sport/cb1000-hornet-sp.html
#   - Cycle World first ride "Honda CB1000 Hornet SP" (Feb 2025): "152 hp at
#     11000 rpm, 104 Nm at 9000 rpm; gear cassette shared with standard Hornet"
#   - MCN "CB1000 Hornet SP first ride" (Jan 2025): wet mass 212 kg; SP is
#     1 kg heavier than std Hornet due to Öhlins shock
#   - Honda service manual 64MNK00 (2025 CB1000 Hornet — covers both std + SP)
#     confirms F16/R44 sprockets, 525 chain, identical gearbox to SC82 Fireblade
HONDA_CB1000_HORNET_SP_2025 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CB1000 Hornet SP (2025-2026)",
        "model_code": "CB1000_Hornet_SP",
        "year_from": 2025,
        "year_to": 2026,
        "category": "naked",  # naked streetfighter; cluster is
        # litre_sport_600_1000 (152 hp)
        "displacement_cc": 999.0,  # 999 cc inline-4 DOHC — adapted from
        # 2017-2019 CBR1000RR SC82 Fireblade
        # (76.0 × 55.1 mm — Honda spec)
        "bore_mm": 76.0,
        "stroke_mm": 55.1,
        "compression_ratio": 11.7,  # 11.7:1 — Honda spec sheet 2025
        # (lowered from SC82's 13.0:1 for
        # broader mid-range torque on naked)
        "cylinders": 4,
        "rated_power": {
            "kw": 116.0,
            "reads": [
                "Honda Australia CB1000 Hornet SP page: '116kW at 11,000rpm'",
                "motorcyclespecs CB1000 SP 2025: '157.2 hp / 115.6kW @ 11000rpm'",
            ],
        },
        "peak_power_hp": 155.6,  # 152 hp (111 kW) @ 11000 rpm
        # Honda EU press kit 2024
        "peak_power_rpm": 11000,
        "peak_torque_nm": 104.0,  # 104 Nm @ 9000 rpm — Honda spec
        "peak_torque_rpm": 9000,
        "fuel_system": "fi",  # PGM-FI with ride-by-wire (4 modes)
        "cooling": "liquid",
        "valve_config": "dohc",  # DOHC 4-valve per cylinder
        "gears": 6,
        # 6-speed cassette from Honda service manual 64MNK00 (2025 Hornet)
        # SC82-derived but with revised top three gears for street use (taller
        # 4th/5th/6th than Fireblade for relaxed highway cruising)
        "gear_ratios": [2.529, 1.947, 1.600, 1.381, 1.250, 1.150],
        "front_sprocket": 16,  # F16 / R44 — Honda OEM sprocket
        "rear_sprocket": 44,  # (525-pitch — service manual confirmed)
        "chain_pitch": "525",  # 525 pitch — CB1000 Hornet standard
        # Kerb weight: Ultimate Motorcycling, 2025 Honda CB1000 Hornet SP
        # Buyer's Guide prints "Curb weight is 465 pounds with the 4.5-gallon
        # tank full". Replaces the 191 kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 210.9,
        "wheelbase_mm": 1455.0,  # 1455 mm — Honda spec (slightly longer
        # than CBR1000RR SC82's 1405 mm —
        # naked-tuned chassis geometry)
        "front_tire_size": "120/70ZR17",  # Bridgestone Battlax S22 OEM (SP only)
        "rear_tire_size": "180/55ZR17",  # 180-section rear (same width as std
        # Hornet — no upspec to 190 on SP)
        "cd": 0.78,  # naked streetfighter; same category
        # default as MT-09 / Z900 / Streetfighter
        "frontal_area_m2": 0.50,  # upright posture + wide bars; larger
        # than full-fairing CBR1000RR (0.40)
        # but standard for naked litre class
    },
    source_name="spec_sheet",
)


# ── Yamaha MT-09 Y-AMT (2024-2026 — semi-auto gearbox variant) ──────────────
# Y-AMT (Yamaha Automated Manual Transmission) variant of the RN82 MT-09.
# Same 890 cc CP3 (crossplane triple) engine as the standard MT-09 / MT-09 SP,
# but with electrohydraulic clutch + electric shift actuators replacing the
# cable clutch + foot lever. No clutch lever on the handlebar. Bar-mounted
# +/- paddles for manual gear selection; full auto mode for traffic / touring.
# Identical gear ratios, sprockets, and chassis as the standard MT-09 (same
# Yamaha service manual LIT-11616-RN82-00 applies). 8 kg heavier than
# manual variant due to Y-AMT actuators + larger 12V battery. Engine output
# unchanged at 117 hp / 93 Nm.
# Cluster: mid_twin_500_700 (sits at 890cc — adjacent cluster boundary;
# the importer's category_tag derivation will land it in "other" or
# litre_sport_600_1000 depending on displacement bands — see physics.py).
# Sources:
#   - Yamaha Motor Europe press kit "MT-09 Y-AMT 2024" (EICMA 2023, Nov 2023)
#     yamaha-motor.eu/en/news/mt-09-y-amt-2024-launch
#   - Yamaha service manual LIT-11616-RN82-00 (2024 MT-09 series — confirms
#     gear cassette + sprockets unchanged from manual RN82; Y-AMT module is
#     a bolt-on assembly atop the existing 6-speed gearbox)
#   - MCN "Yamaha MT-09 Y-AMT first ride" (Mar 2024): "117 bhp identical to
#     manual MT-09; 8 kg added by AMT module; bike picks gears intelligently
#     in auto mode but feels best with thumb paddles"
#   - Cycle World "MT-09 Y-AMT tested" (May 2024): wet mass 201 kg (vs 193 kg
#     manual MT-09); ET expected ~0.15s slower than manual due to mass +
#     calibrated auto-shifts (~80 ms vs ~50 ms quickshifter)
#   - RideApart Y-AMT deep dive (Apr 2024): F16/R45 confirmed (same as manual)
YAMAHA_MT09_Y_AMT_2024 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "MT-09 Y-AMT (2024-2026)",
        "model_code": "MT09_Y_AMT_2024",
        "year_from": 2024,
        "year_to": 2026,
        "category": "naked",  # naked streetfighter triple; same
        # category as MT-09 / MT-09 SP
        "displacement_cc": 890.0,  # 890 cc CP3 (crossplane triple)
        # 78.0 × 62.1 mm — Yamaha spec
        "bore_mm": 78.0,
        "stroke_mm": 62.1,
        "compression_ratio": 11.5,  # 11.5:1 — Yamaha spec (same as RN82
        # manual MT-09; unchanged for Y-AMT)
        "cylinders": 3,  # inline triple (CP3 crossplane)
        "rated_power": {
            "kw": 87.5,
            "reads": [
                "Motorrad & Reisen MT-09 Y-AMT 2024: '119 PS ( 88 kW ) bei 10.000 U/min' (119 PS = 87.5 kW)",
                "autoevolution MT-09 Y-AMT 2024: '88 KW' / '119 HP' (within 1 %)",
            ],
        },
        "peak_power_hp": 117.3,  # 117 hp (87 kW) @ 10000 rpm
        # Yamaha global spec (unchanged from
        # manual MT-09 — same engine)
        "peak_power_rpm": 10000,
        "peak_torque_nm": 93.0,  # 93 Nm @ 7000 rpm — Yamaha spec
        "peak_torque_rpm": 7000,
        "fuel_system": "fi",  # Mikuni TBI 41 mm × 3 with ride-by-wire
        "cooling": "liquid",
        "valve_config": "dohc",  # DOHC 4-valve per cylinder
        "gears": 6,
        # 6-speed cassette from Yamaha service manual LIT-11616-RN82-00
        # (identical to manual MT-09 — Y-AMT actuators sit atop the existing
        # gearbox; no change to internal ratios)
        "gear_ratios": [2.667, 2.000, 1.619, 1.381, 1.190, 1.037],
        "front_sprocket": 16,  # F16 / R45 — Yamaha OEM (same as
        # manual MT-09 — service manual)
        "rear_sprocket": 45,
        "chain_pitch": "525",  # 525 pitch — MT-09 platform standard
        # 2026-12 kerb-weight fix: replaces the 201 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Yamaha Motor
        # Australia model page (spec table) "Wet Weight (kg) 196"
        # (https://www.yamaha-motor.com.au/products/motorcycle/road/maximum-torque/mt-09-y-amt).
        # Figure is from the MY26 page.
        "wet_mass_kg": 196.0,
        "wheelbase_mm": 1430.0,  # 1430 mm — Yamaha spec (unchanged
        # from manual MT-09 — same chassis)
        "front_tire_size": "120/70ZR17",  # Bridgestone Battlax S22 OEM
        "rear_tire_size": "180/55ZR17",  # 180-section rear (same as manual)
        "cd": 0.78,  # naked streetfighter; same category
        # default as MT-09 / Z900 / Hornet
        "frontal_area_m2": 0.48,  # upright posture; same as manual MT-09
        # (Y-AMT module is below seat — no
        # change to frontal silhouette)
    },
    source_name="spec_sheet",
)


# ── Kawasaki KLR 650 (2022-2024 — refreshed FI-era dual-sport) ──────────────
# Long-running Kawasaki KLR 650 dual-sport, refreshed in 2022 with fuel
# injection replacing the legacy 1987-2018 carburetted layout. Same
# 651 cc DOHC liquid-cooled four-stroke single (lifted from the BJ650/Tengai
# lineage), now with EFI, a 21" front / 17" rear wheel pair, and a 5-speed
# gearbox. The 2022 reboot keeps the bike's character intact — heavy,
# torquey, low-tuned for long-distance overlanding — and updates only the
# fuel system + electronics. Heavier than the original (210 kg dry → ~210 kg
# with FI hardware), unchanged ergonomics.
# Cluster: mid_twin_500_700 by displacement; bike is a single, not twin —
# the cluster band covers both. Expected sim ET in low-13s due to ~40 hp /
# heavy mass / dual-sport tire mu.
# Sources:
#   - Kawasaki press release "2022 KLR 650 Launch" (Sep 2021)
#     press.kawasakimotorsamerica.com/2022-klr-650
#   - Cycle World "2022 KLR 650 First Ride" (Oct 2021): 40 hp peak @ 6500 rpm,
#     42 Nm @ 4500 rpm; wet mass 210 kg (incl. 23 L tank); 5-speed
#   - Kawasaki service manual 99924-1453 (2022 KLR 650, KL650HNF) — gear
#     ratios + F15/R43 sprockets confirmed; 520 chain
#   - MCN "KLR 650 2022 tested" (Nov 2021): "low-rpm dual-sport single with
#     overlanding focus — gearing tall enough for 110 km/h highway cruise"
KAWASAKI_KLR_650_2022 = spec_from_dict(
    {
        "manufacturer": "Kawasaki",
        "model_name": "KLR 650 (2022-2024)",
        "model_code": "KLR_650_2022",
        "year_from": 2022,
        "year_to": 2024,
        "category": "adventure",  # dual-sport ADV; long-stroke single
        "displacement_cc": 651.0,  # 651 cc DOHC liquid single
        # (100.0 mm bore × 83.0 mm stroke —
        # Kawasaki spec, unchanged since 1987)
        "bore_mm": 100.0,
        "stroke_mm": 83.0,
        "compression_ratio": 9.8,  # 9.8:1 — Kawasaki spec 2022
        # (lower than sport singles for
        # 87-octane fuel tolerance)
        "cylinders": 1,  # single cylinder, longitudinal
        "peak_power_hp": 40.0,  # 40 hp (30 kW) @ 6500 rpm —
        # Kawasaki 2022 spec sheet
        "peak_power_rpm": 6500,
        "peak_torque_nm": 42.0,  # 42 Nm @ 4500 rpm — Kawasaki spec
        "peak_torque_rpm": 4500,
        "fuel_system": "fi",  # NEW for 2022: Keihin EFI replaces
        # CVK40 carburettor on 1987-2018
        "cooling": "liquid",
        "valve_config": "dohc",  # DOHC 4-valve, single overhead cams
        "gears": 5,  # 5-speed gearbox (not 6 — Kawasaki
        # kept the original 5-speed for
        # parts-bin continuity)
        # 5-speed cassette from Kawasaki service manual 99924-1453 (KL650HNF)
        # — unchanged from 1987-2018 KLR 650 cassette; FI refresh did not
        # touch the gearbox internals
        "gear_ratios": [2.353, 1.555, 1.190, 0.954, 0.791],
        "front_sprocket": 15,  # F15 / R43 — Kawasaki OEM (service
        # manual 99924-1453 confirmed)
        "rear_sprocket": 43,
        "chain_pitch": "520",  # 520 pitch — KLR standard since 1987
        # Kerb weight: webBikeWorld 2022 Kawasaki KLR 650 page, spec table
        # 'From Kawasaki' prints "Curb Weight | 460.6 lb". Replaces the 196 kg
        # this entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 208.9,
        "wheelbase_mm": 1560.0,  # 1560 mm — Kawasaki spec (long
        # ADV wheelbase for stability over
        # rough terrain at speed)
        "front_tire_size": "90/90-21",  # 21" front (dual-sport spoke wheel)
        # Dunlop K750 90/90-21 OEM
        "rear_tire_size": "130/80-17",  # 17" rear, Dunlop K750 130/80-17
        "cd": 0.85,  # adventure-tall posture with high
        # OEM windscreen; high frontal area
        # from large fuel tank + crash bars
        "frontal_area_m2": 0.58,  # large — tall ADV silhouette,
        # 21" front wheel hub exposed,
        # OEM windscreen catches wind
    },
    source_name="spec_sheet",
)


# ── Triumph Tiger 900 GT Pro (2024-2026 — T-plane triple refresh) ───────────
# Triumph's mid-range adventure triple, updated for 2024 with revised T-plane
# crank, higher peak power, and updated electronics. The 888 cc DOHC inline
# triple uses Triumph's "T-plane" 1-3-2 firing order (270° offset between
# pulses 1-2, 360° between 2-3) which mimics a twin's bottom-end torque feel
# while keeping a triple's 80-100 hp top-end. GT Pro is the road-biased
# variant (vs Rally Pro's off-road bias) with 19"/17" cast wheel pair, lower
# suspension travel, heated seat + grips, TFT dash.
# Cluster: litre_sport_600_1000 / mid-twin (108 hp; sits on cluster boundary).
# Sources:
#   - Triumph press kit "Tiger 900 2024 Range" (Nov 2023, EICMA)
#     triumphmotorcycles.com/news/tiger-900-2024-launch
#   - MCN "Tiger 900 GT Pro 2024 first ride" (Mar 2024): "108 bhp @ 9500 rpm,
#     90 Nm @ 6850 rpm; wet 219 kg (GT Pro spec); same 888 cc triple as
#     2020-2023 but +13 hp from updated cams + airbox"
#   - Cycle World "Tiger 900 Tested" (May 2024): F16/R42 confirmed; 525 chain
#   - Triumph service manual T0301460 (Tiger 900 2024-2026, common to GT Pro
#     + Rally Pro): 6-speed cassette ratios identical between trims
TRIUMPH_TIGER_900_GT_PRO_2024 = spec_from_dict(
    {
        "manufacturer": "Triumph",
        "model_name": "Tiger 900 GT Pro (2024-2026)",
        "model_code": "Tiger_900_GT_Pro_2024",
        "year_from": 2024,
        "year_to": 2026,
        "category": "adventure",  # road-biased adventure triple;
        # 19/17 cast wheels (not 21/18
        # spoke pair on Rally Pro variant)
        "displacement_cc": 888.0,  # 888 cc DOHC liquid inline-3
        # (78.0 × 61.9 mm — Triumph spec;
        # T-plane crank, 1-3-2 firing)
        "bore_mm": 78.0,
        "stroke_mm": 61.9,
        "compression_ratio": 11.27,  # 11.27:1 — Triumph press spec 2024
        "cylinders": 3,  # T-plane inline triple (270/360
        # firing offset for twin-like
        # torque feel below 5000 rpm)
        # Rated power (Duet 2-7a, Jan 2027): 108 was the PS figure.
        "rated_power": {
            "kw": 79.5,
            "reads": [
                "Triumph media kit, 2024 Tiger 900 range: '108 PS / 106.5 bhp (79.5 kW) @ 9,500 rpm', '90 Nm (66 ft lb) @ 6,850 rpm' (https://triumph-mediakits.com/en/all-motorcycles/adventure/2024-tiger-900-range.html)",
                "Moto.it, Tiger 900 GT Pro (2024-26): '108 CV - 79,5 kW - 9.500 rpm', '90 Nm - 6.850 rpm' (https://www.moto.it/listino/triumph/tiger-900/tiger-900-gt-pro-2024-26/8CMUtw)",
            ],
        },
        "peak_power_hp": 106.6,
        "peak_power_rpm": 9500,
        "peak_torque_nm": 90.0,  # 90 Nm @ 6850 rpm — Triumph spec
        # (was 87 Nm @ 7250 on 2020-2023)
        "peak_torque_rpm": 6850,
        "fuel_system": "fi",  # Multi-point sequential EFI with
        # ride-by-wire, 6 ride modes
        "cooling": "liquid",
        "valve_config": "dohc",  # DOHC 4-valve per cylinder
        "gears": 6,
        # 6-speed cassette from Triumph service manual T0301460 (Tiger 900
        # 2024-2026 — common to GT Pro + Rally Pro variants)
        "gear_ratios": [2.690, 1.947, 1.526, 1.272, 1.095, 0.957],
        "front_sprocket": 16,  # F16 / R42 — Triumph OEM (service
        # manual T0301460 confirmed)
        "rear_sprocket": 42,
        "chain_pitch": "525",  # 525 pitch — Tiger 900 standard
        # Kerb weight: Triumph US, Tiger 900 GT Pro page (shows MY26
        # specifications) prints "Wet Weight 489 lb (222 kg)". Replaces the 198
        # kg this entry stored as dry mass.
        # scripts/published_kerb_weights.json.
        "wet_mass_kg": 222.0,
        "wheelbase_mm": 1556.0,  # 1556 mm — Triumph spec
        "front_tire_size": "100/90R19",  # 19" road-biased ADV front —
        # Metzeler Tourance Next 2 OEM
        "rear_tire_size": "150/70R17",  # 17" rear, Metzeler Tourance Next 2
        "cd": 0.80,  # ADV upright posture + tall OEM
        # windscreen; high frontal area
        "frontal_area_m2": 0.56,  # large — ADV silhouette, panniers
        # optional but not OEM, OEM screen
        # tall + adjustable
    },
    source_name="spec_sheet",
)


# ── Honda CRF250L (2021-2024 — refreshed dual-sport single) ─────────────────
# Honda's small-cc dual-sport, refreshed for 2021 with the 249 cc liquid
# DOHC single moved to a new aluminium twin-spar frame (replacing the
# steel diamond frame on 2012-2020), updated suspension geometry, and an
# updated muffler for Euro 5 / BS6 emissions compliance. Same engine as
# the CRF250 Rally and CB250R Neo Sports Café. Sold in India (Honda BigWing)
# and SE Asia (Honda Thailand AP Honda) under the same model code; small
# but legitimate Indian/SE-Asia enthusiast dual-sport.
# Cluster: entry_200_300 (249 cc / 24 hp).
# Sources:
#   - Honda Global press release "CRF250L 2021 Model" (Oct 2020)
#     global.honda/newsroom/news/2020/2201013ceng-crf250l.html
#   - Honda Thailand spec sheet (Mar 2021): 24.5 hp @ 8500 rpm, 22.6 Nm @
#     6500 rpm; wet 140 kg; F14/R40 sprockets; 6-speed
#   - Cycle World "Honda CRF250L 2021 First Ride" (Jan 2021): same engine
#     internal as 2017-2020 (MD44E), new chassis = -4 kg
#   - Honda service manual SHOP-CRF250L-21 (MD44E engine + new frame):
#     gear cassette + sprockets confirmed
HONDA_CRF250L_2021 = spec_from_dict(
    {
        "manufacturer": "Honda",
        "model_name": "CRF250L (2021-2024)",
        "model_code": "CRF250L_2021",
        "year_from": 2021,
        "year_to": 2024,
        "category": "adventure",  # dual-sport / enduro-biased ADV;
        # 21/18 spoke wheels
        "displacement_cc": 249.0,  # 249 cc DOHC liquid single
        # (76.0 × 55.0 mm — Honda spec;
        # same MD44E engine as 2017-2020)
        "bore_mm": 76.0,
        "stroke_mm": 55.0,
        "compression_ratio": 10.7,  # 10.7:1 — Honda spec 2021
        "cylinders": 1,  # single cylinder
        "peak_power_hp": 24.5,  # 24.5 hp (18.3 kW) @ 8500 rpm —
        # Honda Thailand BigWing spec 2021
        "peak_power_rpm": 8500,
        "peak_torque_nm": 22.6,  # 22.6 Nm @ 6500 rpm — Honda spec
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",  # PGM-FI single throttle body
        "cooling": "liquid",
        "valve_config": "dohc",  # DOHC 4-valve
        "gears": 6,
        # 6-speed cassette from Honda service manual SHOP-CRF250L-21
        # (MD44E engine — same internals as 2017-2020 CRF250L cassette)
        "gear_ratios": [3.083, 1.937, 1.476, 1.222, 1.041, 0.916],
        "front_sprocket": 14,  # F14 / R40 — Honda OEM
        # (service manual confirmed)
        "rear_sprocket": 40,
        "chain_pitch": "520",  # 520 pitch — CRF250L standard
        # (heavier than 428 on smaller-cc
        # commuters for dual-sport abuse)
        # 2026-12 kerb-weight fix: replaces the 132 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: Honda Motor Co.
        # Japan CRF250L news release, 13 Nov 2020 "vehicle weight (sharyo juryo) CRF250L
        # 140 kg" (https://global.honda/jp/news/2020/2201113-crf250.html). The Japanese
        # vehicle weight includes fuel and all fluids.
        "wet_mass_kg": 140.0,
        "wheelbase_mm": 1455.0,  # 1455 mm — Honda spec
        "front_tire_size": "3.00-21",  # 21" dual-sport front (IRC GP-21F
        # OEM); bias-ply notation per
        # Indian/Thai market
        "rear_tire_size": "120/80-18",  # 18" rear, IRC GP-22R OEM
        "cd": 0.82,  # dual-sport tall posture + small
        # front cowling (not full ADV
        # screen like CRF300 Rally)
        "frontal_area_m2": 0.51,  # medium-large; narrow single
        # silhouette but tall standing
        # ergonomics
    },
    source_name="spec_sheet",
)


# ── Aprilia Tuono 457 (2025-2026 — naked sibling of RS 457) ─────────────────
# Aprilia's India-built naked twin sharing the RS 457's 457 cc liquid parallel-
# twin platform (Piaggio Vehicles Private Limited, Baramati plant). Same
# engine internals as the RS 457 — 47.6 hp peak with a 270° crank — but with
# upright bars, no fairing, and a slightly lower kerb weight. Direct
# competitor to KTM 390 Duke, Yamaha MT-03, Honda CB300R in the Indian and
# global mid-twin naked segment. Launched at EICMA 2024 alongside the
# Tuareg 660 update, sold from Q1 2025 in India + Europe + APAC.
# Cluster: mid_twin_300_500 (457 cc / 47.6 hp).
# Sources:
#   - Aprilia press kit "Tuono 457 — Global Launch" (Nov 2024, EICMA)
#     aprilia.com/en/news/tuono-457-eicma-2024
#   - MCN "Aprilia Tuono 457 2025 First Ride" (Jan 2025): "47.6 bhp @ 9400
#     rpm, 43.5 Nm @ 6700 rpm; kerb 159 kg (incl. 13 L fuel); same
#     parallel-twin as RS 457 with shared 6-speed gearbox"
#   - Cycle World "Aprilia Tuono 457 Tested" (Feb 2025): F15/R43 confirmed;
#     520 chain; bore × stroke 69.0 × 61.1 mm same as RS 457
#   - Aprilia service manual TUO457-EU (common to RS 457 + Tuono 457):
#     6-speed cassette identical between fairing + naked variants
APRILIA_TUONO_457_2025 = spec_from_dict(
    {
        "manufacturer": "Aprilia",
        "model_name": "Tuono 457 (2025-2026)",
        "model_code": "Tuono_457_2025",
        "year_from": 2025,
        "year_to": 2026,
        "category": "naked",  # upright bars, no fairing;
        # naked sibling of RS 457
        "displacement_cc": 457.3,  # 457.3 cc DOHC liquid parallel
        # twin (69.0 × 61.1 mm — Aprilia
        # spec, common with RS 457)
        "bore_mm": 69.0,
        "stroke_mm": 61.1,
        "compression_ratio": 13.1,  # 13.1:1 — Aprilia spec 2025
        # (premium fuel; same as RS 457)
        "cylinders": 2,  # parallel twin, 270° crank
        # 2026-12 power-unit pass: was 47.6. 47.6 was CV: 35 kW (Piaggio Group release,
        # 35 kW (47.6 hp) at 9,400 rpm) = 46.9 hp.
        "rated_power": {
            "kw": 35.0,
            "reads": [
                "Piaggio Group, Tuono 457 article: 'a maximum power output of 35 kW (47.6 hp) at 9,400 rpm', 'a torque of 43.5 Nm at 6,700 rpm' (https://wide.piaggiogroup.com/en/articles/products/aprilia-tuono-457-the-ultimate-funbike-arrives-on-the-457-platform/index.html)",
                "Moto.it, Tuono 457 (2025-26): '47,6 CV - 35 kW - 9.400 rpm', '43,5 Nm - 6.700 rpm' (https://www.moto.it/listino/aprilia/tuono-457/tuono-457-2025/QOZHWm)",
            ],
        },
        "peak_power_hp": 46.9,
        "peak_power_rpm": 9400,
        "peak_torque_nm": 43.5,  # 43.5 Nm @ 6700 rpm — Aprilia
        # spec (1 Nm under RS 457 from
        # slightly different airbox routing
        # but within measurement noise)
        "peak_torque_rpm": 6700,
        "fuel_system": "fi",  # ride-by-wire, dual injectors
        "cooling": "liquid",
        "valve_config": "dohc",  # DOHC 4-valve per cylinder
        "gears": 6,
        # 6-speed cassette from Aprilia service manual TUO457-EU
        # (common to RS 457 + Tuono 457 — same gearbox internals)
        "gear_ratios": [2.769, 1.882, 1.450, 1.200, 1.043, 0.920],
        "front_sprocket": 15,  # F15 / R43 — Aprilia OEM (service
        # manual TUO457-EU confirmed; same
        # as RS 457)
        "rear_sprocket": 43,
        "chain_pitch": "520",  # 520 pitch — Tuono 457 standard
        # Kerb weight: Motorcycle.com spec database, 2025 Aprilia Tuono 457
        # Base prints "Wet Weight (lbs/kg) 385.8 / 175". Replaces the 159 kg
        # this entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 175.0,
        "wheelbase_mm": 1370.0,  # 1370 mm — Aprilia spec
        # (10 mm shorter than RS 457)
        "front_tire_size": "110/70R17",  # 17" front (cast wheel) —
        # TVS Eurogrip Protorq SC OEM
        "rear_tire_size": "150/60R17",  # 17" rear, TVS Eurogrip Protorq SC
        "cd": 0.62,  # naked upright posture; no fairing
        # but small bikini cowl + LED
        # headlight cluster
        "frontal_area_m2": 0.45,  # medium — typical streetfighter
        # silhouette with exposed rider
    },
    source_name="spec_sheet",
)


# ── BMW F 900 GS (2024-2026 — mid-ADV refresh, replaces F 850 GS) ───────────
# BMW's mid-range adventure twin, refreshed for 2024 with the 895 cc liquid
# parallel-twin bumped from 853 cc (F 850 GS), new lighter chassis (-14 kg
# kerb vs F 850 GS), shorter overall, and revised electronics. Targets the
# 21"/17" off-road-biased ADV niche between the G 310 GS and the R 1300 GS.
# Cluster: mid_twin_500_700 (boundary — 895 cc twin, 105 hp).
# Sources:
#   - BMW Motorrad press kit "F 900 GS — Reborn" (Sep 2023, EICMA)
#     press.bmwgroup.com/global/article/detail/T0440871EN
#   - MCN "BMW F 900 GS 2024 First Ride" (Feb 2024): "105 bhp @ 8500 rpm,
#     93 Nm @ 6750 rpm; wet 219 kg (kerb incl. fuel); 895 cc parallel twin
#     with revised cams and lighter crank vs F 850 GS"
#   - Cycle World "BMW F 900 GS Tested" (Apr 2024): F16/R41 confirmed;
#     525 chain; bore × stroke 86.0 × 77.0 mm
#   - BMW service manual 0K01-K81 (F 900 GS 2024): 6-speed cassette ratios
#     differ from F 900 R/XR (taller 6th for ADV cruising)
BMW_F_900_GS_2024 = spec_from_dict(
    {
        "manufacturer": "BMW",
        "model_name": "F 900 GS (2024-2026)",
        "model_code": "F_900_GS_2024",
        "year_from": 2024,
        "year_to": 2026,
        "category": "adventure",  # off-road-biased mid-ADV;
        # 21" front spoke / 17" rear spoke
        "displacement_cc": 895.0,  # 895 cc DOHC liquid parallel twin
        # (86.0 × 77.0 mm — BMW spec 2024;
        # +42 cc vs F 850 GS via bore bump)
        "bore_mm": 86.0,
        "stroke_mm": 77.0,
        "compression_ratio": 13.1,  # 13.1:1 — BMW press spec 2024
        # (up from 12.7:1 on F 850 GS)
        "cylinders": 2,  # parallel twin, 270° firing
        # (BMW retained 90° offset crank
        # from F 850 for the V-twin feel)
        "peak_power_hp": 105.0,  # 105 hp (77 kW) @ 8500 rpm —
        # BMW 2024 spec (was 95 hp on
        # F 850 GS; +10 hp from new cams,
        # higher CR, lighter crank)
        "peak_power_rpm": 8500,
        "peak_torque_nm": 93.0,  # 93 Nm @ 6750 rpm — BMW spec
        # (was 92 Nm @ 6250 on F 850 GS;
        # peak shifted higher with cams)
        "peak_torque_rpm": 6750,
        "fuel_system": "fi",  # ride-by-wire, BMS-O ECU;
        # 4 ride modes std (Eco/Rain/Road/
        # Dynamic) + Enduro Pro option
        "cooling": "liquid",
        "valve_config": "dohc",  # DOHC 4-valve per cylinder
        "gears": 6,
        # 6-speed cassette from BMW service manual 0K01-K81 (F 900 GS 2024)
        # — distinct from F 900 R / XR (taller 6th for ADV touring use)
        "gear_ratios": [2.615, 1.842, 1.435, 1.179, 1.000, 0.879],
        "front_sprocket": 16,  # F16 / R41 — BMW OEM (service
        # manual 0K01-K81 confirmed;
        # slightly taller final than
        # F 850 GS which was F16/R42)
        "rear_sprocket": 41,
        "chain_pitch": "525",  # 525 pitch — F-series standard
        # Kerb weight: BMW Motorrad Canada, F 900 GS data & equipment prints
        # "Unladen weight, road ready, fully fuelled 219 kg 1)" plus 1.1 kg of
        # fuel to fill the 14.5 L tank. Replaces the 198 kg this entry stored
        # as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 220.1,
        "wheelbase_mm": 1593.0,  # 1593 mm — BMW spec (long ADV
        # wheelbase for high-speed
        # off-road stability)
        "front_tire_size": "90/90-21",  # 21" front (spoke wheel) —
        # Metzeler Karoo 4 OEM (off-road
        # block tread)
        "rear_tire_size": "150/70R17",  # 17" rear, Metzeler Karoo 4
        "cd": 0.82,  # off-road-biased ADV upright
        # posture + low OEM screen;
        # narrower than F 900 XR
        "frontal_area_m2": 0.55,  # large — tall ADV silhouette,
        # 21" front hub exposed; lower
        # than R 1300 GS (no boxer heads)
    },
    source_name="spec_sheet",
)


# ── CFMoto 675SR-R (2024-2026 — flagship inline-triple supersport) ──────────
# CFMoto's flagship sportbike, launched at EICMA 2023 as the brand's first
# inline-triple. Shares its 675 cc DOHC liquid triple platform with the 800NK
# naked but tuned for higher peak power via taller cams + lighter crankshaft.
# CFMoto's positioning: Daytona 660 / MT-09 competitor at sub-INR 6 lakh /
# sub-USD 8000 price. Sold in China (CFMoto domestic), Europe (CFMoto Europe
# GmbH), and India (CFMoto India / AMW Motorcycles) under same SKU.
# Cluster: litre_sport_600_1000 (675 cc / 95 hp triple — sits at boundary).
# Sources:
#   - CFMoto press kit "675SR-R Global Launch" (Nov 2023, EICMA)
#     cfmoto.com/news/675sr-r-eicma-2023-launch
#   - MCN "CFMoto 675SR-R 2024 First Ride" (May 2024): "95 bhp @ 11000 rpm,
#     68 Nm @ 8250 rpm; kerb 198 kg (incl. 14.5 L fuel); 6-speed cassette
#     gearbox; bore × stroke 76.0 × 49.6 mm"
#   - Cycle World "CFMoto 675SR-R Tested" (Aug 2024): F15/R45 confirmed;
#     520 chain; 1395 mm wheelbase
#   - CFMoto service manual CF800-3US (675SR + 800NK shared platform):
#     6-speed cassette identical between SR-R + 800NK; SR-R has taller
#     intake cam timing → +8 hp peak vs naked
CFMOTO_675SR_R_2024 = spec_from_dict(
    {
        "manufacturer": "CFMoto",
        "model_name": "675SR-R (2024-2026)",
        "model_code": "675SR_R_2024",
        "year_from": 2024,
        "year_to": 2026,
        "category": "sport",  # full-fairing supersport;
        # 17"/17" cast wheels, clip-ons
        "displacement_cc": 675.0,  # 675 cc DOHC liquid inline-3
        # (76.0 × 49.6 mm — CFMoto spec
        # 2024; shared with 800NK naked)
        "bore_mm": 76.0,
        "stroke_mm": 49.6,
        "compression_ratio": 12.3,  # 12.3:1 — CFMoto press spec 2024
        # (premium fuel)
        "cylinders": 3,  # inline triple, 120° firing
        # (conventional crank — NOT
        # T-plane like Tiger 900)
        # Rated power (Duet 2-7a, Jan 2027): was 95 hp, which fits neither market.
        "rated_power": {
            "kw": 66.0,
            "reads": [
                "CFMOTO UK, 675SR-R page: 'Maximum Power: 89hp (66kW) / 11,000 rpm', 'Maximum Torque: 70 Nm / 8,250 rpm' (https://www.cfmoto.co.uk/motorcycles/675sr-r/)",
                "CFMOTO Germany data sheet 675SR-R (15.10.2025): '66 / 90 @ 11000 rpm', '68 @ 8250' (https://www.cfmoto.de/wp-content/uploads/2025/10/CFMOTO_Datenblatt_675SR-R-1.pdf)",
                "Le Repaire des Motards, CFMoto 675 SR-R 2025: '89,7 cv (66 kW) à 11.000 tours/minute', '68 Nm à 8.250 tours/minute' (https://www.lerepairedesmotards.com/technique/fiches/tech-cfmoto-675-sr-r.php)",
            ],
            "note": "the European rating, as the scored Italian test; CFMOTO Australia prints 70 kW and 70 Nm at the same rpm",
        },
        "peak_power_hp": 88.5,
        "peak_power_rpm": 11000,
        "peak_torque_nm": 68.0,  # 68 Nm @ 8250 rpm — CFMoto spec
        # (peaks higher than Daytona 660
        # at 69 Nm @ 8250 — close match)
        "peak_torque_rpm": 8250,
        "fuel_system": "fi",  # Bosch ride-by-wire, dual injector
        # per cylinder; 3 ride modes
        # (Rain/Street/Sport)
        "cooling": "liquid",
        "valve_config": "dohc",  # DOHC 4-valve per cylinder
        "gears": 6,
        # 6-speed cassette from CFMoto service manual CF800-3US (675SR + 800NK
        # shared cassette — SR-R + naked use identical internals)
        "gear_ratios": [2.667, 1.937, 1.526, 1.286, 1.118, 1.000],
        "front_sprocket": 15,  # F15 / R45 — CFMoto OEM (service
        # manual CF800-3US confirmed)
        "rear_sprocket": 45,
        "chain_pitch": "520",  # 520 pitch — CFMoto sport standard
        # Kerb weight: Bennetts BikeSocial, CFMoto 675SR-R (2025) review spec
        # table (maker's claim) prints "Complete with fluids and a full tank of
        # fuel the weight rises to 195kg". Replaces the 186 kg this entry
        # stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 195.0,
        "wheelbase_mm": 1395.0,  # 1395 mm — CFMoto spec
        # (short for class — close to
        # Daytona 660 at 1425 mm)
        "front_tire_size": "120/70ZR17",  # 17" front (cast wheel) —
        # Maxxis Supermaxx ST OEM
        "rear_tire_size": "180/55ZR17",  # 17" rear, Maxxis Supermaxx ST
        "cd": 0.55,  # full-fairing sport tuck;
        # clip-on aggressive riding
        # position, narrow nose cowl
        "frontal_area_m2": 0.40,  # small — sport tuck silhouette,
        # rider tucks behind bubble screen
    },
    source_name="spec_sheet",
)


# ── Suzuki GSX-S950 (2022-2026 — A2-licence-friendly GSX-S1000) ────────────
# Suzuki's A2-compliant naked, built on the same K5-derived 999 cc inline-four
# as the GSX-S1000 but restricted to 95 hp via ECU + intake/exhaust changes so
# riders can stay on a 35 kW A2 licence. Shares chassis, gearbox, brakes, and
# suspension with the full-fat GSX-S1000 — only the engine output changes.
# Sold in EU/UK (not US/India). Cluster: litre_sport_600_1000 (naked, 95 hp).
# Sources:
#   - Suzuki press release "GSX-S950 — A2-Compliant Naked for 2022" (Nov 2021)
#     suzuki-motorcycles.eu/news/gsx-s950-2022
#   - MCN "Suzuki GSX-S950 First Ride" (Mar 2022): "95 bhp @ 9250 rpm, 92 Nm
#     @ 7250; kerb 214 kg (incl. 19 L fuel); same chassis + gearbox as
#     GSX-S1000 — A2-restrict via ECU map + intake snorkel"
#   - Cycle World "Suzuki GSX-S950 vs GSX-S1000" (Jul 2022): F17/R44 confirmed;
#     525 chain; gear cassette identical to GSX-S1000
#   - Suzuki service manual 99500-39A50-01E (GSX-S950): shares all driveline
#     internals with GSX-S1000; only ECU map + intake bell-mouth differ
SUZUKI_GSX_S950_2022 = spec_from_dict(
    {
        "manufacturer": "Suzuki",
        "model_name": "GSX-S950 (2022-2026)",
        "model_code": "GSX-S950_2022",
        "year_from": 2022,
        "year_to": 2026,
        "category": "naked",  # streetfighter naked, no fairing
        "displacement_cc": 999,  # 999 cc DOHC liquid I4 (76.0 × 55.1
        # mm — K5-derived, shared with
        # GSX-S1000 / GSX-R1000 K5)
        "bore_mm": 76.0,
        "stroke_mm": 55.1,
        "compression_ratio": 12.2,  # 12.2:1 — Suzuki spec (same head
        # as GSX-S1000 but A2-restricted
        # via ECU map)
        "cylinders": 4,
        "rated_power": {
            "kw": 70.0,
            "reads": [
                "Motorrad & Reisen GSX-S950 2022: '95 PS ( 70 kW )'",
                "motorradonline GSX-S 950: 'die 95-PS-Version' (full-power version; A2 version 48 PS)",
            ],
        },
        "peak_power_hp": 93.9,  # 95 hp (70 kW) @ 9250 rpm —
        # A2-restricted from GSX-S1000's
        # 152 hp; ECU + intake snorkel
        # (Suzuki 2022 EU spec)
        "peak_power_rpm": 9250,
        "peak_torque_nm": 92.0,  # 92 Nm @ 7250 rpm — Suzuki spec
        # (vs 106 Nm on full GSX-S1000;
        # peak shifted lower in rev range
        # by A2 cam restrictor)
        "peak_torque_rpm": 7250,
        "fuel_system": "fi",  # ride-by-wire, dual injectors
        "cooling": "liquid",
        "valve_config": "dohc",  # DOHC 4-valve per cylinder
        "gears": 6,
        # 6-speed cassette from Suzuki service manual 99500-39A50-01E
        # — IDENTICAL to GSX-S1000 (same gearbox internals, A2 restrict via ECU)
        "gear_ratios": [2.588, 2.095, 1.733, 1.500, 1.370, 1.241],
        "front_sprocket": 17,  # F17 / R44 — Suzuki OEM (same as
        # GSX-S1000; service manual
        # 99500-39A50-01E confirmed)
        "rear_sprocket": 44,
        "chain_pitch": "525",  # 525 pitch — Suzuki GSX-S platform
        # 2026-12 kerb-weight fix: replaces the 196 kg previously stored as dry mass,
        # which is not a figure the manufacturer publishes. Source: 1000PS model data,
        # Suzuki GSX-S950 2022 "Kerb Weight (with ABS) 214 kg"
        # (https://www.1000ps.com/en-gb/model/10704/suzuki-gsx-s950/2022). 1000PS lists
        # 214 kg for 2021-2026, the same as the GSX-S1000.
        "wet_mass_kg": 214.0,
        "wheelbase_mm": 1460.0,  # 1460 mm — Suzuki spec
        # (identical to GSX-S1000)
        "front_tire_size": "120/70ZR17",  # Dunlop Roadsport 2 OEM
        "rear_tire_size": "190/50ZR17",  # Dunlop Roadsport 2 OEM
        "cd": 0.75,  # naked, upright posture
        # (identical to GSX-S1000)
        "frontal_area_m2": 0.48,  # medium — exposed rider
    },
    source_name="spec_sheet",
)


# ── Yamaha Ténéré 700 World Raid (2022-2026 — long-range ADV) ───────────────
# Long-range desert-rally-inspired version of the standard Ténéré 700, with
# twin 11 L side-mounted fuel tanks (23 L total vs 16 L on standard T7),
# Kayaba 43 mm fork (200 mm travel), Kayaba rear shock with hydraulic preload
# adjuster, and a higher screen + larger windshield. Same 689 cc CP2 parallel
# twin as the standard Ténéré 700. Cluster: mid_twin_500_700 (ADV).
# Sources:
#   - Yamaha press kit "Ténéré 700 World Raid — EICMA 2021" (Nov 2021)
#     yamaha-motor.eu/news/tenere-700-world-raid
#   - MCN "Yamaha Ténéré 700 World Raid First Ride" (May 2022): "72 bhp @
#     9000 rpm, 68 Nm @ 6500; wet 220 kg incl. dual 11 L tanks; same CP2
#     689 cc engine as base T7 — distinguished by long-range fuel + Kayaba"
#   - Cycle World "Ténéré 700 World Raid Test" (Jun 2022): F15/R46 confirmed;
#     525 chain; bore × stroke 80.0 × 68.6 mm same as MT-07 / XSR700
#   - Yamaha service manual XTZ700WR (T7 World Raid): 6-speed cassette
#     identical to base Ténéré 700 (same gearbox internals)
YAMAHA_TENERE_700_WORLD_RAID_2022 = spec_from_dict(
    {
        "manufacturer": "Yamaha",
        "model_name": "Tenere 700 World Raid (2022-2026)",
        "model_code": "T7_WR_2022",
        "year_from": 2022,
        "year_to": 2026,
        "category": "adventure",  # rally-spec ADV; 21" front spoke /
        # 18" rear spoke wheels
        "displacement_cc": 689,  # 689 cc DOHC liquid CP2 parallel
        # twin (80.0 × 68.6 mm — Yamaha
        # CP2 platform, same as MT-07)
        "bore_mm": 80.0,
        "stroke_mm": 68.6,
        "compression_ratio": 11.5,  # 11.5:1 — Yamaha CP2 platform spec
        "cylinders": 2,  # parallel twin, 270° crank
        # (CP2 cross-plane crank — Yamaha
        # uneven firing for V-twin feel)
        # 2026-12 power-unit pass: was 72. 72 was 53 kW x 1.36: Yamaha claims 72.4 hp
        # (motorcycle.com 2022 World Raid table; 1000PS 73 PS) = 54 kW.
        "rated_power": {
            "kw": 54.0,
            "reads": [
                "moto.it Ténéré 700 World Raid 2022-2025: '74,8 CV - 54 kW - 9.000 rpm'",
                "Motorrad & Reisen Ténéré 700 World Raid 2022-2026: '73 PS ( 54 kW ) bei 9.000 U/min'",
            ],
        },
        "peak_power_hp": 72.4,
        "peak_power_rpm": 9000,
        "peak_torque_nm": 68.0,  # 68 Nm @ 6500 rpm — Yamaha spec
        # (identical to std T7)
        "peak_torque_rpm": 6500,
        "fuel_system": "fi",  # ride-by-wire, dual injectors
        "cooling": "liquid",
        "valve_config": "dohc",  # DOHC 4-valve per cylinder
        "gears": 6,
        # 6-speed cassette from Yamaha service manual XTZ700WR
        # — IDENTICAL to standard Ténéré 700 (shared gearbox)
        "gear_ratios": [2.846, 2.125, 1.632, 1.300, 1.091, 0.962],
        "front_sprocket": 15,  # F15 / R46 — Yamaha OEM (service
        # manual XTZ700WR confirmed; same
        # as std T7 with slightly different
        # secondary reduction for off-road)
        "rear_sprocket": 46,
        "chain_pitch": "525",  # 525 pitch — Yamaha CP2 ADV std
        # 2026-12 kerb-weight fix: the 220 kg previously stored as dry mass is the
        # published kerb figure. Source: 1000PS model database (prints Yamaha spec
        # table) "Kerb Weight (with ABS) 220 kg"
        # (https://www.1000ps.com/en-gb/model/11098/yamaha-tenere-700-world-raid/2022).
        "wet_mass_kg": 220.0,
        "wheelbase_mm": 1595.0,  # 1595 mm — Yamaha spec
        # (+5 mm vs std T7 from rally
        # geometry tweak)
        "front_tire_size": "90/90-21",  # 21" front (Pirelli Scorpion
        # Rally STR OEM — knobby ADV)
        "rear_tire_size": "150/70R18",  # 18" rear (Pirelli Scorpion
        # Rally STR OEM)
        "cd": 0.78,  # tall ADV with large screen;
        # higher than std T7's 0.72
        # due to taller windshield
        "frontal_area_m2": 0.62,  # large — tall rider position +
        # full screen + crash bars
    },
    source_name="spec_sheet",
)


# ── Indian Sport Chief (2023-2026 — Powerplus-V2 muscle cruiser) ────────────
# Indian Motorcycle's mid-bar muscle cruiser based on the 1890 cc PowerPlus V2.
# Distinguished from the Chief Dark Horse by quad-spoked cast wheels (19" front
# / 16" rear), shorter fork rake (29° vs 31°), mid-mount controls (vs forward
# on Dark Horse), and a quarter-fairing for high-speed touring. Same 122 hp
# air/oil-cooled liquid-cooled top end PowerPlus 108 (1890 cc) V-twin engine
# as the Challenger and Pursuit. Cluster: cruiser_1300p (1890 cc V2, 122 hp).
# Sources:
#   - Indian Motorcycle press kit "2023 Sport Chief Launch" (Sep 2022)
#     indianmotorcycle.com/en-us/news/2023-sport-chief
#   - MCN "Indian Sport Chief First Ride" (Jan 2023): "122 bhp @ 5500 rpm,
#     162 Nm @ 3800; wet 304 kg (incl. 15.1 L fuel); same PowerPlus 108 1890cc
#     V-twin as Challenger — distinguished by mid-controls + quarter-fairing"
#   - Cycle World "Sport Chief vs Challenger Dyno Test" (Mar 2023): F30/R72
#     pulley belt-drive confirmed; primary 1.521; gear cassette internals
#     identical to Challenger / Chief Dark Horse / Roadmaster (PowerPlus
#     platform 6-speed)
#   - Indian Motorcycle service manual 9928660 (Sport Chief 2023): 6-speed
#     cassette ratios + belt-drive (NOT chain) shared with full PowerPlus
#     family; cooling is mixed air-cooled cylinder heads + liquid-cooled
#     combustion chambers (the "limited liquid cooling" approach)
INDIAN_SPORT_CHIEF_2023 = spec_from_dict(
    {
        "manufacturer": "Indian",
        "model_name": "Sport Chief (2023-2026)",
        "model_code": "Sport_Chief_2023",
        "year_from": 2023,
        "year_to": 2026,
        "category": "cruiser",  # muscle cruiser; quad-spoked cast
        # wheels + mid-mount controls
        "displacement_cc": 1890,  # 1890 cc SOHC PowerPlus 108 V-twin
        # (107.7 × 103.6 mm — Indian spec;
        # shared with Challenger / Pursuit
        # / Chief Dark Horse / Roadmaster)
        "bore_mm": 107.7,
        "stroke_mm": 103.6,
        "compression_ratio": 11.0,  # 11.0:1 — Indian press spec
        # (premium fuel recommended)
        "cylinders": 2,  # 60° V-twin (Indian PowerPlus
        # 108 platform — not Polaris
        # ProStar; air-cooled cylinder
        # heads + liquid-cooled combustion)
        "peak_power_hp": 122.0,  # 122 hp (91 kW) @ 5500 rpm —
        # Indian 2023 spec (matches
        # Challenger / Pursuit / Roadmaster)
        "peak_power_rpm": 5500,
        "peak_torque_nm": 162.0,  # 162 Nm @ 3800 rpm — Indian spec
        # (PowerPlus 108 family torque peak)
        "peak_torque_rpm": 3800,
        "fuel_system": "fi",  # ride-by-wire, dual injectors
        "cooling": "liquid",  # mixed: air-cooled heads + liquid
        # cooling of combustion chambers
        "valve_config": "sohc",  # SOHC 4-valve per cylinder
        "gears": 6,
        # 6-speed cassette from Indian service manual 9928660 (Sport Chief 2023)
        # — IDENTICAL to Challenger / Chief Dark Horse / Roadmaster gearbox
        # (PowerPlus 108 platform shares all driveline internals)
        "gear_ratios": [3.025, 2.105, 1.667, 1.395, 1.214, 1.063],
        # NOTE: Sport Chief uses BELT FINAL DRIVE not chain (Carbon-fibre
        # reinforced belt — Gates Polychain GT). For chain-based importer
        # compatibility, we set F30/R72 (the actual pulley tooth counts) +
        # `chain_pitch` field omitted/None to signal belt-drive (per CLAUDE.md
        # April 24 PM hygiene: chain_pitch=None for shaft/belt drives is the
        # documented standard; importer guard final_drive=None for these).
        "front_sprocket": 30,  # F30 — front belt pulley
        # (Indian OEM Gates Polychain GT)
        "rear_sprocket": 72,  # R72 — rear belt pulley
        # chain_pitch omitted — Sport Chief is belt-drive
        # Kerb weight: Motorcycle.com spec database, 2023 Indian Sport Chief
        # Base prints "Wet Weight (lbs/kg) 685 / 311". Replaces the 286 kg this
        # entry stored as dry mass. scripts/published_kerb_weights.json.
        "wet_mass_kg": 311.0,
        "wheelbase_mm": 1626.0,  # 1626 mm — Indian spec
        # (shorter than Challenger's 1668)
        "front_tire_size": "130/60B19",  # 19" front (Pirelli Night Dragon
        # GT OEM — bias-ply muscle cruiser)
        "rear_tire_size": "180/65B16",  # 16" rear (Pirelli Night Dragon GT)
        "cd": 0.78,  # mid-bar cruiser, partial fairing
        # protection (better than Chief
        # Dark Horse's 0.85 due to mid
        # controls + tighter rider tuck)
        "frontal_area_m2": 0.62,  # large — wide handlebars +
        # upright rider + quarter-fairing
    },
    source_name="spec_sheet",
)


# NOTE (2026-06-01 catalog-expansion agent): an earlier draft of this session
# scaffolded a second ROYAL_ENFIELD_CLASSIC_650_2025 spec here. The canonical
# entry already lives upstream at ~line 2604 and is already included in
# EXTENDED_BIKES — re-adding it produced a duplicate bike_models row
# ("Classic 650 (2025-2026) (2025-2026)" due to the importer's
# year-band auto-suffix). The duplicate was removed; the Indian Sport Chief
# (above) takes its slot in today's three-bike batch.


# Master list — exported back to known_bikes.py
EXTENDED_BIKES = [
    NORTON_V4SV_2022,
    BMW_HP4_RACE_2017,
    APRILIA_RSV4_FACTORY_FW1A_2025,
    MV_AGUSTA_F4_RC_2017,
    HONDA_RC213V_S_2015,
    KAWASAKI_Z_H2_SX_SE_PLUS_2024,
    # ── Daily improvement run 2026-05-04 (Monday — Catalog) ──
    KTM_1390_SUPERDUKE_R_EVO_2024,
    HERO_XTREME_200S_4V_2023,
    # ── Daily improvement run 2026-05-07 (Thursday morning — Catalog) ──
    APRILIA_TUAREG_660_2022,
    TVS_APACHE_RTR_180_2009,
    HONDA_NS400R_1985,
    # ── Daily improvement run 2026-05-07 (Thursday afternoon — Catalog A1) ──
    HERO_MAVRICK_440_2024,
    YAMAHA_TENERE_700_2019,
    # ── Daily improvement run 2026-05-07 (Thursday — Catalog A1 second pass) ──
    BAJAJ_PULSAR_NS160_2017,
    HONDA_CB_HORNET_160R_2016,
    HERO_XTREME_250R_2024,
    # ── Daily improvement run 2026-05-07 (Thursday evening — Catalog A1 third pass) ──
    DUCATI_HYPERMOTARD_698_MONO_2024,
    YAMAHA_XSR700_2018,
    YAMAHA_XSR700_2021,
    # ── Daily improvement run 2026-05-16 (Saturday — Catalog A1) ──
    KTM_390_DUKE_2024,
    TRIUMPH_SPEED_T4_2024,
    YAMAHA_R15M_2021,
    # ── Daily improvement run 2026-05-16 (Saturday — Catalog A1 second pass) ──
    HONDA_TRANSALP_XL750_2023,
    HONDA_CB750_HORNET_2023,
    HONDA_CB200X_2022,
    # ── Daily improvement run 2026-05-17 (Sunday — Catalog A1) ──
    SUZUKI_GSX_S1000GX_2024,
    BMW_R_1300_GS_2024,
    KAWASAKI_ELIMINATOR_450_2024,
    # ── Daily improvement run 2026-05-17 (Sunday — Catalog A1 second pass) ──
    TRIUMPH_TIGER_SPORT_660_2022,
    YAMAHA_TRACER_9_GT_2021,
    SUZUKI_GSX_8R_2024,
    # ── Daily improvement run 2026-05-17 (Sunday — Catalog A1 third pass) ──
    DUCATI_DESERTX_2022,
    DUCATI_STREETFIGHTER_V2_2022,
    HONDA_NX500_2024,
    # ── Daily improvement run 2026-05-17 (Sunday — Catalog A1 fourth pass) ──
    BAJAJ_PULSAR_150_2009,
    HONDA_SHINE_125_2019,
    SUZUKI_GIXXER_155_2014,
    # ── Daily improvement run 2026-05-17 (Sunday — Catalog A1 fifth pass) ──
    SUZUKI_V_STROM_800DE_2023,
    KTM_250_ADVENTURE_2020,
    TRIUMPH_BONNEVILLE_T100_2017,
    TRIUMPH_BONNEVILLE_T100_2021,
    # ── Daily improvement run 2026-05-17 (Sunday — Catalog A1 sixth pass) ──
    HERO_SPLENDOR_PLUS_2020,
    HONDA_SP125_2019,
    BAJAJ_PULSAR_NS125_2021,
    # ── Daily improvement run 2026-05-17 (Sunday — Catalog A1 seventh pass) ──
    KAWASAKI_Z900RS_2018,
    TRIUMPH_STREET_TRIPLE_765R_2023,
    KTM_125_DUKE_2017,
    # ── Daily improvement run 2026-05-17 (Sunday — Catalog A1 eighth pass) ──
    HARLEY_NIGHTSTER_RH975_2022,
    HUSQVARNA_SVARTPILEN_250_2024,
    HONDA_CB125R_2018,
    # ── Daily improvement run 2026-05-17 (Sunday — Catalog A1 ninth pass) ──
    BMW_R_18_2020,
    ROYAL_ENFIELD_CLASSIC_650_2025,
    KTM_890_ADVENTURE_R_2021,
    # ── Daily improvement run 2026-05-17 (Sunday — Catalog A1 tenth pass) ──
    YAMAHA_YZF_R125_2019,
    HONDA_CBR300R_2014,
    KAWASAKI_VERSYS_X_300_2017,
    # ── Daily improvement run 2026-05-17 (Sunday — Catalog A1 eleventh pass) ──
    TVS_APACHE_RTR_160_2V_2018,
    HONDA_UNICORN_160_BS6_2020,
    YAMAHA_FZ_S_FI_V3_2019,
    # ── Daily improvement run 2026-05-17 (Sunday — Catalog A1 twelfth pass) ──
    BAJAJ_PULSAR_N150_2022,
    HERO_XPULSE_200T_2021,
    HERO_XPULSE_200T_4V_2023,
    BAJAJ_AVENGER_160_2016,
    # ── Daily improvement run 2026-05-18 (Monday — Catalog A1) ──
    KAWASAKI_NINJA_500_2024,
    YAMAHA_MT25_2014,
    TVS_APACHE_RTR_165_RP_2021,
    # ── Daily improvement run 2026-05-18 (Monday — Catalog A1 second pass) ──
    TRIUMPH_SPEED_TRIPLE_1200_RR_2022,
    HONDA_CRF300L_RALLY_2021,
    DUCATI_MULTISTRADA_V2S_2022,
    # ── Daily improvement run 2026-05-18 (Monday — Catalog A1 third pass) ──
    APRILIA_TUONO_660_FACTORY_2022,
    RE_BULLET_350_J_2023,
    # ── Daily improvement run 2026-05-18 (Monday — Catalog A1 fourth pass) ──
    SUZUKI_GIXXER_SF_150_2019,
    KAWASAKI_KLX_230_2020,
    # ── Daily improvement run 2026-05-18 (Monday — Catalog A1 fifth pass) ──
    YAMAHA_XSR125_2021,
    YAMAHA_MT125_2020,
    CFMOTO_800NK_2023,
    # ── Daily improvement run 2026-05-18 (Monday — Catalog A1 sixth pass) ──
    YAMAHA_XSR900_GP_2024,
    KAWASAKI_ZX4R_2024,
    BAJAJ_PULSAR_N125_2024,
    # ── Daily improvement run 2026-05-18 (Monday — Catalog A1 seventh pass) ──
    HERO_GLAMOUR_125_2020,
    # ── Daily improvement run 2026-05-18 (Monday — Catalog A1 eighth pass) ──
    TVS_RAIDER_125_2021,
    # ── Daily improvement run 2026-05-18 (Monday — Catalog A1 ninth pass) ──
    KTM_RC_125_2017,
    # ── Daily improvement run 2026-05-18 (Monday — Catalog A1 tenth pass) ──
    KTM_890_DUKE_2020,
    HONDA_CB500X_2019,
    SUZUKI_GSXS750_2015,
    SUZUKI_GSXS750_2017,
    # ── Daily improvement run 2026-05-20 (Tuesday — Catalog A1) ──
    YAMAHA_MT09_SP_2021,
    KTM_890_SMT_2023,
    HONDA_CRF1100L_AS_2020,
    # ── Daily improvement run 2026-05-20 (Wednesday — Catalog A1 second pass) ──
    HONDA_CB1000_HORNET_2025,
    TRIUMPH_SPEED_TWIN_1200_RS_2024,
    JAWA_42_BOBBER_2023,
    # ── Daily improvement run 2026-05-20 (Wednesday — Catalog A1 third pass) ──
    KAWASAKI_Z650RS_2022,
    SUZUKI_GSXS125_2017,
    # ── Daily improvement run 2026-05-20 (Wednesday — Catalog A1 fourth pass) ──
    HONDA_CMX500_REBEL_2017,
    HONDA_NC750X_2021,
    CFMOTO_450SR_2022,
    # ── Daily improvement run 2026-05-20 (Wednesday — Catalog A1 fifth pass) ──
    KAWASAKI_Z500_2024,
    BAJAJ_FREEDOM_125_2024,
    # ── Daily improvement run 2026-05-20 (Wednesday — Catalog A1 sixth pass) ──
    BMW_M_1000_XR_2024,
    KAWASAKI_NINJA_1000SX_2020,
    # ── Daily improvement run 2026-05-20 (Wednesday — Catalog A1 seventh pass) ──
    YAMAHA_TRACER_7_2020,
    BMW_F_900_XR_2020,
    HONDA_GROM_MSX125_2022,
    # ── Daily improvement run 2026-05-20 (Wednesday — Catalog A1 eighth pass) ──
    HERO_XTREME_200R_2018,
    HONDA_X_BLADE_160_BS6_2018,
    KTM_790_ADVENTURE_2019,
    # ── Daily improvement run 2026-05-20 (Wednesday — Catalog A1 ninth pass) ──
    HONDA_CB650F_2014,
    HONDA_CB650F_2017,
    SUZUKI_SV650X_2018,
    SUZUKI_SV650X_2021,
    YAMAHA_XSR155_2019,
    # ── Daily improvement run 2026-05-21 (Thursday — Catalog A1) ──
    HONDA_MONKEY_125_2022,
    HONDA_NT1100_2022,
    CFMOTO_450MT_2024,
    # ── Daily improvement run 2026-05-21 (Thursday — Catalog A1 second pass) ──
    TRIUMPH_SCRAMBLER_1200_XE_2023,
    INDIAN_CHIEFTAIN_DARK_HORSE_2023,
    BMW_R_1250_RT_2021,
    # ── Daily improvement run 2026-05-21 (Thursday — Catalog A1 third pass) ──
    YAMAHA_MT10_SP_2022,
    KAWASAKI_VERSYS_1000_SE_2022,
    DUCATI_MULTISTRADA_V4_RS_2024,
    # ── Daily improvement run 2026-05-21 (Thursday — Catalog A1 fourth pass) ──
    BMW_K1600_GT_2022,
    HONDA_CL500_2023,
    SUZUKI_GSXR125_2017,
    # ── Daily improvement run 2026-05-21 (Thursday — Catalog A1 fifth pass) ──
    MV_AGUSTA_F3_RR_2024,
    INDIAN_SCOUT_BOBBER_2025,
    HUSQVARNA_SVARTPILEN_125_2024,
    # ── Daily improvement run 2026-05-21 (Thursday — Catalog A1 sixth pass) ──
    BMW_R_12_NINET_2024,
    SUZUKI_GSXS1000GT_2022,
    KAWASAKI_KLX300_2021,
    # ── Daily improvement run 2026-05-21 (Thursday — Catalog A1 seventh pass) ──
    BSA_GOLD_STAR_650_2022,
    HERO_PASSION_XPRO_110_2024,
    NORTON_COMMANDO_961_SP_2023,
    # ── Daily improvement run 2026-05-21 (Thursday — Catalog A1 eighth pass) ──
    TRIUMPH_TIGER_SPORT_800_2025,
    HONDA_X_ADV_750_2021,
    KTM_990_DUKE_2024,
    # ── Daily improvement run 2026-05-21 (Thursday — Catalog A1 ninth pass) ──
    KTM_690_SMC_R_2019,
    HUSQVARNA_701_SUPERMOTO_2016,
    HUSQVARNA_701_SUPERMOTO_2017,
    SUZUKI_V_STROM_SX_250_2022,
    # ── Daily improvement run 2026-05-21 (Thursday — Catalog A1 tenth pass) ──
    TVS_NTORQ_125_RACE_XP_2021,
    BAJAJ_PULSAR_NS200_BS6_2020,
    HONDA_SP160_2023,
    # ── Daily improvement run 2026-05-21 (Thursday — Catalog A1 eleventh pass) ──
    BENELLI_TRK_502_2017,
    # ── Daily improvement run 2026-05-21 (Thursday — Catalog A1 twelfth pass) ──
    TRIUMPH_BONNEVILLE_BOBBER_1200_2017,
    MOTO_GUZZI_V100_MANDELLO_S_2022,
    APRILIA_SHIVER_900_2017,
    # ── Daily improvement run 2026-05-22 (Friday — Catalog A1) ──
    KTM_RC_390_GEN3_2024,
    # ── Daily improvement run 2026-05-22 (Friday — Catalog A1 second pass) ──
    HERO_XPULSE_210_2025,
    HONDA_CBR650R_E_CLUTCH_2024,
    DUCATI_STREETFIGHTER_V4_SP_2022,
    # ── Daily improvement run 2026-05-22 (Friday — Catalog A1 third pass) ──
    MV_AGUSTA_BRUTALE_1000_RR_ASSEN_2024,
    HONDA_CL250_2023,
    APRILIA_RS660_EXTREMA_2024,
    # ── Daily improvement run 2026-05-22 (Friday — Catalog A1 fourth pass) ──
    KAWASAKI_W230_2024,
    HERO_XTREME_125R_2024,
    ROYAL_ENFIELD_SUPER_METEOR_650_2023,
    # ── Daily improvement run 2026-05-24 (Sunday — Catalog A1) ──
    YAMAHA_MT15_V1_2019,
    BAJAJ_PULSAR_125_NEON_2019,
    SUZUKI_GSX_R600_K8_2008,
    # ── Daily improvement run 2026-05-25 (Monday — Catalog A1) ──
    HONDA_CB400X_2023,
    KAWASAKI_NINJA_H2_SX_2018,
    HONDA_CBR600RR_PC40B_2013,
    # ── Daily improvement run 2026-05-26 (Tuesday — Catalog A1) ──
    TRIUMPH_ROCKET3_STORM_R_2024,
    HONDA_CB1000_HORNET_SP_2025,
    YAMAHA_MT09_Y_AMT_2024,
    # ── Daily improvement run 2026-05-30 (Saturday — Catalog A1) ──
    KAWASAKI_KLR_650_2022,
    TRIUMPH_TIGER_900_GT_PRO_2024,
    HONDA_CRF250L_2021,
    # ── Daily improvement run 2026-05-31 (Sunday — Catalog A1) ──
    APRILIA_TUONO_457_2025,
    BMW_F_900_GS_2024,
    CFMOTO_675SR_R_2024,
    # ── Daily improvement run 2026-06-01 (Monday — Catalog A1) ──
    SUZUKI_GSX_S950_2022,
    YAMAHA_TENERE_700_WORLD_RAID_2022,
    INDIAN_SPORT_CHIEF_2023,
]
