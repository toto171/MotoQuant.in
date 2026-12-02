"""
MotoQuant — sourced gearing (manufacturer documents)
=====================================================
Gearing read from owner's manuals, service manuals, official parts
catalogues and manufacturer spec sheets, one entry per gearbox/final-drive
combination, each naming the document it came from.

An entry here OVERRIDES every other gearing input for the catalog bikes it
lists (the spec's own ``gear_ratios`` / ``primary_ratio`` / sprockets and the
Tier-1/Tier-2 tables in ``gear_ratios.py``): see
``importer._build_drivetrain_from_spec``. Bikes are matched on the exact
catalog key ``(manufacturer, model_name, year_from)``, never on a substring,
so an entry cannot leak onto a sibling model.

Fields
------
bikes      list of (manufacturer, model_name, year_from) catalog keys
primary    primary (crank → gearbox input) reduction
ratios     internal gearbox ratios, 1st first
drive      "belt" for a toothed-belt final drive (optional; chain when absent,
           shaft when front = rear = 0)
front/rear final-drive sprocket (or belt pulley) teeth. Where the document
           prints only the final ratio, the pair reproduces that ratio
           exactly and ``note`` says so. Shaft drive: front = rear = 0 and
           ``final_ratio`` carries the printed final reduction.
final_ratio  (shaft drive only) total final reduction
source     the document(s) the figures were read from
url        where the primary document was read (optional)
evidence   "two_sources"  — primary document plus an independent second one
           "oem_document" — one manufacturer document, no contradiction
note       caveats (optional)

How to add an entry: read the figures from a manufacturer document, never
from a forum or an aggregator alone; list every catalog bike that shares the
same gearbox AND final drive; then run ``tests/test_sourced_gearing.py``
and the weighted sweep (see reports/gearing_sourcing_2026_12.md).

The 2026-11-10 research that produced the first 32 entries is in
``reports/gearing_research_2026_11_10.json`` (per-family quotes, URLs and
verdicts).
"""

from __future__ import annotations

SOURCED_GEARING: list[dict] = [
    {
        "bikes": [
            ("KTM", "Duke 390", 2013),
            ("KTM", "Duke 390", 2017),
            ("KTM", "390 Adventure", 2020),
        ],
        "primary": 2.6667,
        "ratios": [2.6667, 1.8571, 1.4211, 1.1429, 0.9565, 0.84],
        "front": 15,
        "rear": 45,
        "source": "KTM owner's manuals 390 Duke 2015/2016/2018/2019, 390 Adventure 2020-2022",
        "evidence": "two_sources",
    },
    {
        "bikes": [
            ("KTM", "RC 390", 2022),
        ],
        "primary": 2.6667,
        "ratios": [2.6667, 1.8571, 1.4211, 1.1429, 0.9565, 0.84],
        "front": 15,
        "rear": 44,
        "source": "KTM owner's manual RC 390 2022",
        "evidence": "two_sources",
    },
    {
        "bikes": [
            ("KTM", "390 Duke Gen 3", 2024),
        ],
        "primary": 2.6061,
        "ratios": [2.6667, 1.8571, 1.4211, 1.1429, 0.9565, 0.84],
        "front": 15,
        "rear": 45,
        "source": "KTM owner's manual 390 DUKE 2024 (399 cc engine)",
        "evidence": "two_sources",
    },
    {
        "bikes": [
            ("KTM", "Duke 250", 2017),
            ("KTM", "250 Adventure", 2020),
        ],
        "primary": 2.6667,
        "ratios": [2.6667, 1.8571, 1.4211, 1.1429, 0.9565, 0.84],
        "front": 15,
        "rear": 46,
        "source": "KTM owner's manuals 250 Duke 2017/2018/2021/2023, 250 Adventure 2020-2022",
        "evidence": "oem_document",
    },
    {
        "bikes": [
            ("KTM", "Duke 200", 2017),
            ("KTM", "RC 200", 2022),
        ],
        "primary": 3.2727,
        "ratios": [2.8333, 2.0667, 1.5556, 1.2381, 1.0455, 0.9167],
        "front": 14,
        "rear": 42,
        "source": "KTM owner's manuals 200 Duke 2015-2024, RC 200 2016/2022",
        "evidence": "two_sources",
    },
    {
        "bikes": [
            ("KTM", "125 Duke", 2017),
            ("KTM", "RC 125", 2017),
        ],
        "primary": 3.2727,
        "ratios": [2.8333, 2.0667, 1.5556, 1.2381, 1.0455, 0.9167],
        "front": 14,
        "rear": 45,
        "source": "KTM owner's manuals 125 Duke 2015-2023, RC 125 2016-2024",
        "evidence": "two_sources",
        "note": "2017-2023 engine; the 2024 125 Duke has a new engine and gearbox.",
    },
    {
        "bikes": [
            ("Honda", "CBR 250R", 2011),
        ],
        "primary": 2.808,
        "ratios": [3.333, 2.117, 1.571, 1.304, 1.115, 0.962],
        "front": 14,
        "rear": 38,
        "source": "Honda CBR250R owner's manuals 2012 and 2013 (MC41)",
        "evidence": "two_sources",
    },
    {
        "bikes": [
            ("Honda", "CBR300R", 2014),
            ("Honda", "CB 300R", 2019),
        ],
        "primary": 2.807,
        "ratios": [3.416, 2.25, 1.65, 1.35, 1.166, 1.038],
        "front": 14,
        "rear": 36,
        "source": "Honda CBR300R owner's manuals 2015/2017; CB300R 2024 owner's manual",
        "evidence": "two_sources",
    },
    {
        "bikes": [
            ("Honda", "CB500F", 2019),
            ("Honda", "CB500X", 2019),
            ("Honda", "CBR500R", 2022),
            ("Honda", "NX500", 2024),
        ],
        "primary": 2.029,
        "ratios": [3.285, 2.105, 1.6, 1.3, 1.15, 1.043],
        "front": 15,
        "rear": 41,
        "source": "Honda owner's manuals CB500F 2017/2019, CB500X 2019, 2025 US CB500F/CBR500R/NX500",
        "evidence": "two_sources",
    },
    {
        "bikes": [
            ("Honda", "CMX500 Rebel", 2017),
        ],
        "primary": 2.029,
        "ratios": [3.285, 2.105, 1.6, 1.3, 1.15, 1.043],
        "front": 15,
        "rear": 40,
        "source": "Honda CMX500 owner's manual 2023-24 (EU)",
        "evidence": "two_sources",
    },
    {
        "bikes": [
            ("Honda", "Grom MSX125", 2022),
        ],
        "primary": 3.04,
        "ratios": [2.846, 1.777, 1.315, 1.034, 0.843],
        "front": 15,
        "rear": 38,
        "source": "Honda Europe MSX125A owner's manual 2021; Honda Japan JC92 press release 2021",
        "evidence": "two_sources",
    },
    {
        "bikes": [
            ("Kawasaki", "Z400", 2019),
        ],
        "primary": 2.2188,
        "ratios": [2.9286, 2.0556, 1.619, 1.3333, 1.1538, 1.037],
        "front": 14,
        "rear": 41,
        "source": "Kawasaki Motors Japan 2026 spec sheet (Z400 / Ninja 400)",
        "evidence": "two_sources",
    },
    {
        "bikes": [
            ("Kawasaki", "Ninja 300", 2013),
        ],
        "primary": 3.087,
        "ratios": [2.7143, 1.7895, 1.4091, 1.16, 1.0, 0.8571],
        "front": 14,
        "rear": 42,
        "source": "Kawasaki India Ninja 300 model page",
        "evidence": "two_sources",
    },
    {
        "bikes": [
            ("Royal Enfield", "Classic 350", 2021),
            ("Royal Enfield", "Meteor 350", 2020),
            ("Royal Enfield", "Hunter 350", 2022),
            ("Royal Enfield", "Bullet 350", 2023),
            ("Royal Enfield", "Goan Classic 350", 2024),
            ("Royal Enfield", "Classic 350 Halcyon", 2024),
        ],
        "primary": 2.313,
        "ratios": [2.615, 1.706, 1.3, 1.04, 0.875],
        "front": 15,
        "rear": 42,
        "source": "Royal Enfield owner's manuals Classic 350, Meteor 350, Hunter 350, Bullet 350, Goan Classic 350",
        "evidence": "oem_document",
    },
    {
        "bikes": [
            ("Royal Enfield", "Himalayan 411", 2016),
            ("Royal Enfield", "Scram 411", 2022),
        ],
        "primary": 2.312,
        "ratios": [2.916, 1.833, 1.428, 1.173, 1.0],
        "front": 15,
        "rear": 38,
        "source": "Royal Enfield owner's manuals Himalayan (BS4, BS6) and Scram 411",
        "evidence": "oem_document",
    },
    {
        "bikes": [
            ("Royal Enfield", "Himalayan 450", 2024),
        ],
        "primary": 2.028,
        "ratios": [3.083, 2.059, 1.6, 1.286, 1.087, 0.958],
        "front": 15,
        "rear": 47,
        "source": "Royal Enfield Himalayan 450 owner's manual",
        "evidence": "oem_document",
    },
    {
        "bikes": [
            ("Royal Enfield", "Guerrilla 450", 2024),
        ],
        "primary": 2.028,
        "ratios": [3.083, 2.059, 1.6, 1.286, 1.087, 0.958],
        "front": 15,
        "rear": 45,
        "source": "Royal Enfield Guerrilla 450 owner's manual",
        "evidence": "oem_document",
    },
    {
        "bikes": [
            ("Suzuki", "Gixxer 250", 2019),
            ("Suzuki", "Gixxer SF 250", 2019),
            ("Suzuki", "V-Strom SX 250", 2022),
        ],
        "primary": 3.086,
        "ratios": [2.5, 1.687, 1.315, 1.111, 0.954, 0.826],
        "front": 13,
        "rear": 40,
        "source": "Suzuki Japan official spec pages, Gixxer 250 / SF 250 (8BK-ED22Y), V-Strom 250SX (8BK-EL11L)",
        "evidence": "oem_document",
        "note": "Suzuki prints the final ratio 3.076 but no sprocket teeth; 40/13 gives that ratio.",
    },
    {
        "bikes": [
            ("Suzuki", "Gixxer 155", 2014),
            ("Suzuki", "Gixxer SF 150", 2019),
        ],
        "primary": 3.1818,
        "ratios": [2.75, 1.75, 1.3, 1.0455, 0.875],
        "front": 15,
        "rear": 45,
        "source": "Suzuki GSX150FZA owner's manual; Suzuki Japan Gixxer 150 (8BK-ED131)",
        "evidence": "two_sources",
        "note": "Documented for the fuel-injected engine; the 2014-2018 carburettor model was not separately documented.",
    },
    {
        "bikes": [
            ("Yamaha", "FZ25", 2017),
            ("Yamaha", "FZS 25", 2023),
        ],
        "primary": 3.0833,
        "ratios": [2.5714, 1.6842, 1.2727, 1.04, 0.8519],
        "front": 15,
        "rear": 46,
        "source": "Yamaha India FZN250 supplementary service manual, July 2020",
        "evidence": "oem_document",
        "note": "Documented for the 2020-on BS-VI engine; the 2017-2019 manual could not be read.",
    },
    {
        "bikes": [
            ("Yamaha", "YZF-R3", 2015),
            ("Yamaha", "MT-03", 2020),
        ],
        "primary": 3.0435,
        "ratios": [2.5, 1.8235, 1.3478, 1.087, 0.92, 0.8],
        "front": 14,
        "rear": 43,
        "source": "Yamaha YZF-R3 owner's manual 2015; MT-03 service manual 2016; Yamaha Japan data",
        "evidence": "two_sources",
    },
    {
        "bikes": [
            ("Yamaha", "YZF-R25 (Indonesia)", 2014),
            ("Yamaha", "MT-25", 2014),
        ],
        "primary": 3.0435,
        "ratios": [2.6667, 1.8824, 1.4545, 1.2, 1.037, 0.92],
        "front": 14,
        "rear": 43,
        "source": "Yamaha R25 service manual (1WD1); Yamaha Japan MT-25 data",
        "evidence": "two_sources",
    },
    {
        "bikes": [
            ("Triumph", "Speed 400", 2023),
        ],
        "primary": 2.8387,
        "ratios": [2.8333, 1.9333, 1.4211, 1.1429, 0.9565, 0.84],
        "front": 15,
        "rear": 43,
        "source": "Triumph Speed 400 owner's handbook (09.2023, 12.2025)",
        "evidence": "oem_document",
    },
    {
        "bikes": [
            ("Triumph", "Scrambler 400X", 2023),
        ],
        "primary": 2.8387,
        "ratios": [2.8333, 1.9333, 1.4211, 1.1429, 0.9565, 0.84],
        "front": 14,
        "rear": 43,
        "source": "Triumph Scrambler 400 X owner's handbook (09.2023, 12.2025)",
        "evidence": "oem_document",
    },
    {
        "bikes": [
            ("TVS", "Apache RTR 160 4V", 2018),
        ],
        "primary": 3.095,
        "ratios": [2.917, 1.857, 1.333, 1.05, 0.88],
        "front": 13,
        "rear": 45,
        "source": "TVS Apache RTR 160 4V owner's manuals (BS-IV, BS-VI, OBD-IIB)",
        "evidence": "oem_document",
    },
    {
        "bikes": [
            ("TVS", "Apache RTR 160 2V", 2018),
        ],
        "primary": 3.095,
        "ratios": [2.917, 1.857, 1.333, 1.05, 0.88],
        "front": 13,
        "rear": 44,
        "source": "TVS Apache RTR 160 2V BS-VI owner's manual (final reduction 3.385)",
        "evidence": "oem_document",
    },
    {
        "bikes": [
            ("TVS", "Apache RTR 180", 2009),
        ],
        "primary": 3.095,
        "ratios": [2.917, 1.857, 1.333, 1.05, 0.88],
        "front": 14,
        "rear": 46,
        "source": "TVS Apache RTR 180 service information manual",
        "evidence": "oem_document",
    },
    {
        "bikes": [
            ("TVS", "Apache RTR 200 4V", 2016),
        ],
        "primary": 2.818,
        "ratios": [2.917, 1.857, 1.333, 1.05, 0.88],
        "front": 13,
        "rear": 45,
        "source": "TVS Apache RTR 200 4V service manual, training handbook and BS-VI owner's manual",
        "evidence": "oem_document",
    },
    {
        "bikes": [
            ("TVS", "Raider 125", 2021),
        ],
        "primary": 3.25,
        "ratios": [2.917, 1.857, 1.333, 1.05, 0.88],
        "front": 14,
        "rear": 46,
        "source": "TVS Raider 125 BS-VI owner's manual",
        "evidence": "oem_document",
        "note": "TVS prints the secondary reduction 3.285 but no sprocket teeth; 46/14 gives that ratio.",
    },
    {
        "bikes": [
            ("Hero", "Xtreme 160R", 2020),
        ],
        "primary": 3.1364,
        "ratios": [3.0769, 1.7895, 1.3043, 1.1, 0.9583],
        "front": 13,
        "rear": 40,
        "source": "Hero Xtreme 160R Programmed FI owner's manual",
        "evidence": "oem_document",
    },
    {
        "bikes": [
            ("Hero", "Splendor Plus", 2020),
        ],
        "primary": 3.7222,
        "ratios": [3.1818, 1.7059, 1.2381, 0.9583],
        "front": 14,
        "rear": 44,
        "source": "Hero Splendor+ owner's manuals (carburettor, Programmed FI, XTEC)",
        "evidence": "oem_document",
    },
    {
        "bikes": [
            ("Bajaj", "Pulsar 150", 2009),
        ],
        "primary": 3.4737,
        "ratios": [2.7692, 1.8824, 1.381, 1.0833, 0.9231],
        "front": 15,
        "rear": 44,
        "source": "Bajaj Pulsar 150/180 DTS-i Service Station Manual, doc 71110987 Rev 03 (2016)",
        "evidence": "oem_document",
    },
    # --- Batch 2 (2026-12-01 research, each figure re-read by an independent
    # checker on the cited page) ---
    {
        "bikes": [
            ("Ducati", "Multistrada V4", 2021),
        ],
        "primary": 1.8,
        "ratios": [3.0769, 2.25, 1.7895, 1.4762, 1.2609, 1.08],
        "front": 16,
        "rear": 42,
        "source": "Ducati Multistrada V4 MY2024 engine/technical specifications page "
        "(ducati.com): primary 1.8:1, 1=40/13 2=36/16 3=34/19 4=31/21 5=29/23 "
        "6=27/25, sprockets z16/z42",
        "url": "https://www.ducati.com/au/en/bikes/multistrada/multistrada-v4-2024/engine",
        "evidence": "oem_document",
        "note": "MY2024 page; 2021-2023 and 2025-2026 not separately read.",
    },
    {
        "bikes": [
            ("Ducati", "Monster 1200", 2014),
        ],
        "primary": 1.84,
        "ratios": [2.4667, 1.7647, 1.35, 1.0909, 0.9583, 0.88],
        "front": 15,
        "rear": 41,
        "source": "Ducati MY17 Monster technical specifications (EN), Monster 1200/1200 S/"
        "1200 R: primary 1.84:1, 1=37/15 2=30/17 3=27/20 4=24/22 5=23/24 6=22/25, "
        "sprockets Z15/Z41",
        "url": "https://www.moto4.ru/downloads/my17_ducati_monster_tech_spec_en.pdf",
        "evidence": "oem_document",
        "note": "Ducati's spec sheet, dealer-hosted; MY17 from the file name. The "
        "2014-2016 pre-Euro 4 Monster 1200 is not separately read.",
    },
    {
        "bikes": [
            ("Ducati", "Scrambler 1100", 2018),
        ],
        "primary": 1.85,
        "ratios": [2.4667, 1.7647, 1.4, 1.1818, 1.0435, 0.9583],
        "front": 15,
        "rear": 39,
        "source": "Ducati Scrambler 1100 / 1100 Special / 1100 Sport technical data "
        "(Italian, 2018): primary 1,85:1, 1=37/15 2=30/17 3=28/20 4=26/22 5=24/23 "
        "6=23/24, pignone 15, corona 39",
        "url": "https://asset.moto.it/pricelist/moto/b50fc56dd836e0c344f8c46a6195c11b/"
        "manuale_scrambler_1100_2018.pdf",
        "evidence": "oem_document",
        "note": "Ducati's technical-data text hosted by moto.it; the file names no "
        "publisher, so manufacturer provenance is inferred from its content.",
    },
    {
        "bikes": [
            ("Ducati", "999", 2003),
        ],
        "primary": 1.8438,
        "ratios": [2.4667, 1.7647, 1.4, 1.1818, 1.0435, 0.9583],
        "front": 15,
        "rear": 36,
        "source": "Ducati Superbike 999/999S owner's manual 2004, technical data p.188: "
        "primary 32/59, gears 15/37 17/30 20/28 22/26 23/24 24/23, final 15/36",
        "url": "https://manualowl.com/am/Ducati/2004-Superbike%20999/Manual/10468?page=188",
        "evidence": "oem_document",
        "note": "MY2004 manual; 2003 and 2005-2006 not separately read.",
    },
    {
        "bikes": [
            ("Ducati", "1199 Panigale", 2012),
        ],
        "primary": 1.7667,
        "ratios": [2.4667, 1.875, 1.5, 1.25, 1.0909, 0.9583],
        "front": 15,
        "rear": 39,
        "source": "Ducati Superbike 1199 Panigale owner's manual 2014, technical data "
        "p.288: primary 30/53, gears 15/37 16/30 18/27 20/25 22/24 24/23, final 15/39",
        "url": "https://www.manualowl.com/am/Ducati/2014-Superbike%201199%20Panigale/"
        "Manual/10291?page=288",
        "evidence": "oem_document",
        "note": "MY2014 manual; 2012-2013 not separately read.",
    },
    {
        "bikes": [
            ("MV Agusta", "Brutale 1000 RR", 2019),
        ],
        "primary": 1.7083,
        "ratios": [2.6429, 2.0625, 1.7222, 1.5, 1.3182, 1.1905],
        "front": 15,
        "rear": 41,
        "source": "MV Agusta Brutale 1000 RR technical specifications MY21/22 (dated "
        "08/06/21): primary 48/82, gears 14/37 16/33 18/31 20/30 22/29 21/25, "
        "final 15/41",
        "url": "https://mvagusta.com/media/645757b2-f73e-4744-a86f-a66856965058/"
        "Brutale_1000_RR_my22_en.pdf",
        "evidence": "oem_document",
        "note": "MY21/22 sheet; 2019-2020 and 2023-2024 not separately read.",
    },
    {
        "bikes": [
            ("Honda", "NT1100", 2022),
        ],
        "primary": 1.863,
        "ratios": [2.562, 1.761, 1.375, 1.133, 0.972, 0.882],
        "front": 16,
        "rear": 40,
        "source": "Honda Japan press release 2021-12-17, NT1100 (8BL-SC84) 主要諸元: "
        "変速比 2.562/1.761/1.375/1.133/0.972/0.882, 減速比 1次/2次 1.863/2.500",
        "url": "https://global.honda/jp/news/2021/2211217-nt1100.html",
        "evidence": "two_sources",
        "note": "Export check: the Honda Europe NT1100 owner's manual MLF250 prints the same DCT figures and 16T/40T sprockets (https://webom.hondamotopub.com/webom/HMEE/MLF250/html/GSP002001.html). "
        "Japan sells the NT1100 with DCT only, so these are the DCT figures. "
        "Only the final ratio 2.500 is printed; 16/40 reproduces it.",
    },
    {
        "bikes": [
            ("Honda", "CL250", 2023),
        ],
        "primary": 2.807,
        "ratios": [3.416, 2.25, 1.65, 1.35, 1.166, 1.038],
        "front": 14,
        "rear": 37,
        "source": "Honda Japan press releases, CL250 (8BK-MC57) 主要諸元, 2025-09-19 "
        "(read by the checker) and 2023-03-16 (read by the researcher): 減速比 "
        "2.807/2.642, 変速比 3.416/2.250/1.650/1.350/1.166/1.038",
        "url": "https://global.honda/jp/news/2025/2250919-cl250.html",
        "evidence": "two_sources",
        "note": "Only the final ratio 2.642 is printed; 37/14 = 2.643 is the tooth pair "
        "that truncates to it.",
    },
    {
        "bikes": [
            ("Kawasaki", "Ninja ZX-14R", 2012),
        ],
        "primary": 1.556,
        "ratios": [2.611, 1.947, 1.545, 1.333, 1.154, 1.036],
        "front": 17,
        "rear": 42,
        "source": "Kawasaki Ninja ZX-14R / ZX-14R ABS (ZX1400E/F) owner's manual, 2013: "
        "primary 1.556 (84/54), gears 47/18 37/19 34/22 32/24 30/26 29/28, "
        "final 2.471 (42/17)",
        "url": "https://www.cyclechaos.com/images/1/19/"
        "2013_Kawasaki_Ninja_ZX-14R_ABS_owners_manual.pdf",
        "evidence": "oem_document",
        "note": "Third-party copy of the Kawasaki manual; MY2013 of the generation "
        "that started in 2012. Later years not separately read.",
    },
    {
        "bikes": [
            ("Kawasaki", "Z900RS", 2018),
        ],
        "primary": 1.627,
        "ratios": [2.917, 2.059, 1.65, 1.409, 1.222, 0.967],
        "front": 15,
        "rear": 42,
        "source": "Kawasaki Australia Z900RS spec sheet (ZR900CSFBN, MY2025): primary "
        "1.627 (83/51), gears 35/12 35/17 33/20 31/22 33/27 29/30, final 2.800 (42/15)",
        "url": "https://www.kawasaki.com.au/en-au/products/ProductSpecSheetPDF/2025-z900rs",
        "evidence": "oem_document",
        "note": "Later model year of the same ZR900C generation; 2018 not separately read.",
    },
    {
        "bikes": [
            ("Kawasaki", "Z H2", 2020),
        ],
        "primary": 1.48,
        "ratios": [3.077, 2.471, 2.045, 1.727, 1.524, 1.348],
        "front": 18,
        "rear": 46,
        "source": "Kawasaki Australia Z H2 spec sheet (ZR1000KSFAN, MY2025): primary "
        "1.480 (74/50), gears 40/13 42/17 45/22 38/22 32/21 31/23, final 2.556 (46/18)",
        "url": "https://www.kawasaki.com.au/en-au/products/ProductSpecSheetPDF/2025-z-h2",
        "evidence": "oem_document",
        "note": "Later model year of the single Z H2 generation; 2020 not separately read.",
    },
    {
        "bikes": [
            ("Kawasaki", "Z900", 2020),
        ],
        "primary": 1.627,
        "ratios": [2.692, 2.059, 1.65, 1.409, 1.222, 1.034],
        "front": 15,
        "rear": 44,
        "source": "Kawasaki Australia Z900 spec sheet (ZR900FRFBN, MY2024): primary "
        "1.627 (83/51), gears 35/13 35/17 33/20 31/22 33/27 30/29, final 2.933 (44/15)",
        "url": "https://www.kawasaki.com.au/en-au/products/ProductSpecSheetPDF/2024-z900",
        "evidence": "oem_document",
        "note": "MY2024 of the 2020-2024 generation; 2020 not separately read.",
    },
    {
        "bikes": [
            ("Yamaha", "VMAX 1700", 2009),
        ],
        "primary": 1.508,
        "ratios": [2.375, 1.81, 1.4, 1.115, 0.935],
        "front": 0,
        "rear": 0,
        "final_ratio": 3.082,
        "source": "Yamaha Motor Japan press releases, VMAX (EBL-RP22J) 2009-03-10 and "
        "2011-06-09: 1次/2次減速比 1.508/3.082, 変速比 2.375/1.810/1.400/1.115/0.935",
        "url": "https://global.yamaha-motor.com/jp/news/2009/0310/vmax.html",
        "evidence": "two_sources",
        "note": "Export check: the US 2009 VMX17Y(C) owner's manual prints the same primary 86/57 (1.509 rounded), gears and secondary 3.082 (https://www.manualsdir.com/manuals/227315/yamaha-vmx17yc.html?page=100). "
        "Shaft drive: 3.082 is the printed secondary (middle gear and bevel "
        "combined). Japanese-market model of the same generation.",
    },
    {
        "bikes": [
            ("Yamaha", "MT-10", 2016),
        ],
        "primary": 1.634,
        "ratios": [2.6, 2.176, 1.842, 1.578, 1.38, 1.25],
        "front": 16,
        "rear": 43,
        "source": "Yamaha Motor Japan press release 2017-03-10, MT-10 / MT-10 SP "
        "(2BL-RN50J): 1次/2次減速比 1.634 (67/41) / 2.687 (43/16), 変速比 "
        "2.600/2.176/1.842/1.578/1.380/1.250",
        "url": "https://global.yamaha-motor.com/jp/news/2017/0310/mt-10.html",
        "evidence": "two_sources",
        "note": "Export check: the export MTN1000 owner's manual prints the same primary 67/41, gears and 43/16 final (https://manualslib.com/manual/1287441/Yamaha-Mt-10.html?page=103). "
        "Japanese release of the first generation (sold in Europe from 2016).",
    },
    {
        "bikes": [
            ("Yamaha", "FZ1 Fazer", 2006),
        ],
        "primary": 1.512,
        "ratios": [2.533, 2.063, 1.762, 1.522, 1.35, 1.208],
        "front": 17,
        "rear": 45,
        "source": "Yamaha FZ1-S Fazer owner's manual (2006/2007), specifications "
        "pp.89-90: primary 65/43, secondary 45/17, gears 38/15 33/16 37/21 35/23 "
        "27/20 29/24",
        "url": "https://www.manualslib.com/manual/1161587/Yamaha-Fz1-S.html?page=89",
        "evidence": "oem_document",
    },
    {
        "bikes": [
            ("Yamaha", "FZ6 Fazer", 2004),
        ],
        "primary": 1.955,
        "ratios": [2.846, 1.947, 1.556, 1.333, 1.19, 1.083],
        "front": 16,
        "rear": 46,
        "source": "Yamaha Fazer FZ6-SHG / FZ6-SAHG owner's manual, specifications "
        "pp.92-93: primary 86/44, secondary 46/16, gears 37/13 37/19 28/18 32/24 "
        "25/21 26/24",
        "url": "https://www.manualslib.com/manual/611183/Yamaha-Fz6-Shg.html?page=92",
        "evidence": "oem_document",
        "note": "2007-on S2 manual of the 2004-2009 generation; the 2004 manual was "
        "not read.",
    },
    {
        "bikes": [
            ("Yamaha", "MT-07", 2018),
        ],
        "primary": 1.925,
        "ratios": [2.846, 2.125, 1.631, 1.3, 1.09, 0.964],
        "front": 16,
        "rear": 43,
        "source": "Yamaha Motor Japan press release 2018-03-09, MT-07 ABS (2BL-RM19J): "
        "1次/2次減速比 1.925 (77/40) / 2.687 (43/16), 変速比 "
        "2.846/2.125/1.631/1.300/1.090/0.964",
        "url": "https://global.yamaha-motor.com/jp/news/2018/0309/mt-07.html",
        "evidence": "oem_document",
    },
    {
        "bikes": [
            ("Yamaha", "YZF-R7", 2022),
        ],
        "primary": 1.925,
        "ratios": [2.846, 2.125, 1.631, 1.3, 1.09, 0.964],
        "front": 16,
        "rear": 42,
        "source": "Yamaha Motor Japan press release 2021-12-16, YZF-R7 ABS (8BL-RM39J): "
        "1次/2次減速比 1.925 (77/40) / 2.625 (42/16), 変速比 "
        "2.846/2.125/1.631/1.300/1.090/0.964",
        "url": "https://global.yamaha-motor.com/jp/news/2021/1216/yzf-r7.html",
        "evidence": "oem_document",
    },
    {
        "bikes": [
            ("Honda", "CRF1100L Africa Twin", 2020),
            ("Honda", "CRF1100L Africa Twin Adventure Sports", 2020),
            ("Honda", "Rebel 1100", 2021),
        ],
        "primary": 1.717,
        "ratios": [2.866, 1.888, 1.48, 1.23, 1.064, 0.972],
        "front": 16,
        "rear": 42,
        "source": "Honda Japan press releases, CRF1100L Africa Twin / Adventure Sports "
        "(2BL-SD10) 2019-10-23 and Rebel 1100 (8BL-SC83) 2020-12-18: manual gearbox "
        "変速比 2.866/1.888/1.480/1.230/1.064/0.972, 減速比 1.717/2.625",
        "url": "https://global.honda/jp/news/2019/2191023-crf1100l.html",
        "evidence": "two_sources",
        "note": "Export check: the European CRF1100 owner's manual prints the same manual-gearbox ratios and 1.717 / 2.625 (https://www.manualslib.com/manual/2804522/Honda-Crf1100.html?page=366); it does not cover the Rebel 1100. "
        "Manual-gearbox figures (DCT differs). Only the final ratio 2.625 is "
        "printed; 16/42 reproduces it.",
    },
    {
        "bikes": [
            ("Honda", "CBR1000RR-R Fireblade SP", 2020),
        ],
        "primary": 1.63,
        "ratios": [2.615, 2.058, 1.7, 1.478, 1.333, 1.214],
        "front": 16,
        "rear": 43,
        "source": "Honda Japan press release 2022-02-25, CBR1000RR-R FIREBLADE / SP "
        "(8BL-SC82): 変速比 2.615/2.058/1.700/1.478/1.333/1.214, 1次減速比 1.630; "
        "American Honda 2021 CBR1000RR-R Fireblade SP specifications: Final Drive "
        "16T/43T",
        "url": "https://hondanews.com/en-US/releases/release-47ef5ef525f391ae783334075a03521c-2021-honda-cbr1000rr-r-fireblade-sp-specifications",
        "evidence": "oem_document",
        "note": "US final drive (the benchmark is a Cycle World test). The Japanese "
        "and European 2020-21 bikes ran 16/40 (the 2022 Japanese release says the "
        "rear grew from 40 to 43 teeth); the US bike ran 16/43 from its first year.",
    },
    {
        "bikes": [
            ("Honda", "CBR1000RR-R Fireblade SP", 2024),
        ],
        "primary": 1.687,
        "ratios": [2.461, 1.947, 1.65, 1.454, 1.291, 1.16],
        "front": 16,
        "rear": 44,
        "source": "Honda Japan press release 2024-02-22, CBR1000RR-R FIREBLADE / SP "
        "(8BL-SC82): 変速比 2.461/1.947/1.650/1.454/1.291/1.160, 減速比 1.687/2.750",
        "url": "https://global.honda/jp/news/2024/2240222-cbr1000rrr.html",
        "evidence": "two_sources",
        "note": "Export check: the Honda Europe owner's manual MKR241 prints the same primary, gears and final with 16T/44T sprockets (https://webom.hondamotopub.com/webom/HMEE/MKR241/html/GSP002001.html). "
        "Only the final ratio 2.750 is printed; 16/44 reproduces it.",
    },
    {
        "bikes": [
            ("Suzuki", "GSX1400 (2001-2008)", 2001),
        ],
        "primary": 1.509,
        "ratios": [2.916, 1.937, 1.526, 1.285, 1.136, 1.0],
        "front": 18,
        "rear": 41,
        "source": "Suzuki Digital Library spec sheet, GSX1400 (BC-GY71A), every year "
        "2001-2009: 一次減速比 1.509, 変速比 2.916/1.937/1.526/1.285/1.136/1.000, "
        "二次減速比 2.277",
        "url": "https://www.suzuki.co.jp/suzuki_digital_library/pdf/2_moto/ss4/028.pdf",
        "evidence": "two_sources",
        "note": "Export check: the UK/EU/AU GSX1400 service manual prints the same figures and the 41/18 sprockets (https://www.manualslib.com/manual/1142073/Suzuki-Gsx1400.html?page=10). "
        "Japanese domestic sheet. No teeth printed: 41/18 = 2.2778 is the pair "
        "Suzuki truncates to 2.277.",
    },
    {
        "bikes": [
            ("KTM", "890 Duke R", 2020),
        ],
        "primary": 1.9231,
        "ratios": [2.8462, 2.0, 1.55, 1.2727, 1.0833, 0.9565],
        "front": 16,
        "rear": 41,
        "source": "KTM 890 DUKE R owner's manual, technical data pp.127/131: primary "
        "39:75, gears 13:37 17:34 20:31 22:28 24:26 23:22, secondary 16:41",
        "url": "https://www.manualslib.com/manual/3105336/Ktm-890-Duke-R.html?page=127",
        "evidence": "oem_document",
        "note": "Manual of the same generation (researcher dates it MY2022); 2020 not "
        "separately read.",
    },
    {
        "bikes": [
            ("Husqvarna", "701 Supermoto", 2016),
        ],
        "primary": 2.1944,
        "ratios": [2.5, 1.75, 1.3333, 1.0952, 0.9565, 0.8696],
        "front": 16,
        "rear": 42,
        "source": "Husqvarna 701 Supermoto 2016 owner's manual, technical data: primary "
        "36:79, gears 14:35 16:28 21:28 21:23 23:22 23:20, secondary 16:42",
        "url": "https://manualslib.com/manual/1459618/Husqvarna-701-Supermoto-2016.html"
        "?page=188",
        "evidence": "oem_document",
        "note": "MY2016 (catalog year_from); 2017-2023 not separately read.",
    },
    {
        "bikes": [
            ("MV Agusta", "Brutale 1000 RR Assen", 2024),
        ],
        "primary": 1.7083,
        "ratios": [2.6429, 2.0625, 1.7222, 1.5, 1.3182, 1.1905],
        "front": 15,
        "rear": 41,
        "source": "MV Agusta Brutale 1000 RR Assen technical specifications (MY 24 - "
        "17/09/24): primary 48/82, gears 14/37 16/33 18/31 20/30 22/29 21/25, "
        "final 15/41",
        "url": "https://mvagusta.com/media/723c92eb-3cb7-4cd7-9ee9-2fc44c7e5504/"
        "Brutale_1000_RR_Assen_my24_en.pdf",
        "evidence": "oem_document",
    },
    {
        "bikes": [
            ("Ducati", "Streetfighter V4", 2020),
            ("Ducati", "Streetfighter V4S", 2024),
        ],
        "primary": 1.8,
        "ratios": [2.714, 2.118, 1.737, 1.524, 1.364, 1.25],
        "front": 15,
        "rear": 42,
        "source": "Ducati official website tech specs, Streetfighter V4 / V4 S MY24 (US), ducati.com",
        "url": "https://www.ducati.com/us/en/bikes/streetfighter/streetfighter-v4-my24",
        "evidence": "two_sources",
        "note": "MY24 page (first generation) for the 2020 key; the MY25 AU page prints the same gearing for the V4 S.",
    },
    {
        "bikes": [
            ("MV Agusta", "Superveloce 1000 Serie Oro", 2025),
            ("MV Agusta", "F4 RC", 2017),
        ],
        "primary": 1.708,
        "ratios": [2.643, 2.063, 1.722, 1.5, 1.318, 1.19],
        "front": 15,
        "rear": 41,
        "source": "MV Agusta Superveloce 1000 Serie Oro MY2024 technical data (MY 24_01/07/24); MV Agusta F4 RC 2015 technical specification, street version",
        "url": "https://asset.moto.it/pricelist/moto/4734be4166309f17f7696de76550d9e0/scheda-tecnica.pdf",
        "evidence": "oem_document",
        "note": "Superveloce: MY2024 sheet for the 2025 key. F4 RC: 2015 street-version sheet for the 2017 key. Same generation in both.",
    },
    {
        "bikes": [
            ("Kawasaki", "ZZR1400", 2006),
        ],
        "primary": 1.541,
        "ratios": [2.625, 1.947, 1.545, 1.333, 1.154, 1.036],
        "front": 17,
        "rear": 41,
        "source": "Kawasaki ZZR1400 / Ninja ZX-14 Service Manual, 2006 (ZX1400A6F / ZX1400B6F), General Specifications",
        "url": "https://issuu.com/163615/docs/2006_kawasaki_zx1400b6f_service_rep",
        "evidence": "oem_document",
        "note": "2006 A6F/B6F figures (year_from). The 2008-2011 service manual prints the same gearbox and final but a 1.556 (84/54) primary.",
    },
    {
        "bikes": [
            ("Yamaha", "MT-01", 2005),
        ],
        "primary": 1.479,
        "ratios": [2.375, 1.579, 1.16, 0.96, 0.8],
        "front": 17,
        "rear": 39,
        "source": "Yamaha MT-01 Owner's Manual 5YU-28199-E1, 1st edition September 2005 (EU/English), Specifications ch. 8",
        "url": "https://www.manualslib.com/manual/1161728/Yamaha-Mt-01.html?page=80",
        "evidence": "two_sources",
        "note": "Yamaha's 2004-09-15 release for the 2005 European MT-01 confirms the 39/17 secondary.",
    },
    {
        "bikes": [
            ("Honda", "CBR650R", 2019),
            ("Honda", "CB650R", 2021),
            ("Honda", "CBR650R E-Clutch", 2024),
        ],
        "primary": 1.69,
        "ratios": [3.071, 2.352, 1.888, 1.56, 1.37, 1.214],
        "front": 15,
        "rear": 42,
        "source": "Honda Japan press releases: CBR650R 2019; CB650R and CBR650R 2021 (2BL-RH03); CB650R and CBR650R 2024 including E-Clutch (8BL-RH17); also the honda.co.jp CBR650R_SPEC_SP.pdf",
        "url": "https://global.honda/jp/news/2019/2190121-cbr650r.html",
        "evidence": "two_sources",
        "note": "Export check: the US 2019 CBR650R owner's manual prints the same ratios and 1.690 / 2.800, and American Honda's 2024 CBR650R sheet prints 15T/42T. "
        "Only the final ratio 2.800 is printed; 15/42 reproduces it. E-Clutch shares the table.",
    },
    {
        "bikes": [
            ("Suzuki", "GSF1250 Bandit", 2007),
        ],
        "primary": 1.537,
        "ratios": [3.076, 2.058, 1.55, 1.304, 1.16, 1.071],
        "front": 18,
        "rear": 41,
        "source": "Suzuki Digital Library (Suzuki Motor Corp. official archive) spec history sheet, GSF1200/Bandit 1200/Bandit 1250 series, model code EBL-GW72A (Bandit 1250/1250S/1250F), Japanese domestic market",
        "url": "https://www.suzuki.co.jp/suzuki_digital_library/pdf/2_moto/ss4/029.pdf",
        "evidence": "oem_document",
        "note": "Japanese domestic sheet. No teeth printed: 41/18 = 2.2778 is the pair Suzuki truncates to 2.277.",
    },
    {
        "bikes": [
            ("Ducati", "Panigale V4", 2018),
        ],
        "primary": 1.8,
        "ratios": [2.714, 2.118, 1.737, 1.524, 1.364, 1.25],
        "front": 16,
        "rear": 41,
        "source": "Ducati Panigale V4 / V4 S / V4 Speciale technical specifications sheet (Ducati spec sheet, launch model, hosted by a dealer, J&P Cycles)",
        "url": "https://www.jpcycles.com/assets/0002/1363/Ducati_Panigale_V4_specs.pdf",
        "evidence": "oem_document",
        "note": "Undated dealer-hosted copy of Ducati's launch sheet (V4 / V4 S / Speciale).",
    },
    {
        "bikes": [
            ("Kawasaki", "Ninja ZX-12R (2000-2006)", 2000),
        ],
        "primary": 1.596,
        "ratios": [2.429, 1.824, 1.44, 1.25, 1.13, 1.033],
        "front": 18,
        "rear": 46,
        "source": "Kawasaki Ninja ZX-12R Service Manual (ZX1200-B1 to B6F), General Specifications: 2004 edition (issuu) and 4th edition Mar. 5, 2004 (manualmachine)",
        "url": "https://issuu.com/1632410/docs/2004_kawasaki_zx1200b3_ninja_zx-12r",
        "evidence": "two_sources",
        "note": "Covers the 2002-2006 B models; the 2000-2001 A1/A2 are not in either document.",
    },
    {
        "bikes": [
            ("Ducati", "1098", 2007),
        ],
        "primary": 1.844,
        "ratios": [2.467, 1.765, 1.4, 1.182, 1.043, 0.958],
        "front": 15,
        "rear": 38,
        "source": "2007 Ducati Superbike 1098 S Tricolore Owner's Manual, technical data p.102 (manualowl.com page viewer)",
        "url": "https://www.manualowl.com/am/Ducati/2007-Superbike%201098%20S%20Tricolore/Manual/10411?page=102",
        "evidence": "oem_document",
        "note": "Manual of the 1098 S Tricolore, same engine and gearbox as the base 1098.",
    },
    {
        "bikes": [
            ("Kawasaki", "Z900 (2025-2026)", 2025),
        ],
        "primary": 1.627,
        "ratios": [2.6, 1.95, 1.6, 1.389, 1.217, 1.069],
        "front": 15,
        "rear": 44,
        "source": "Kawasaki Australia spec sheet, 2025 Z900 (ZR900SSFAN)",
        "url": "https://www.kawasaki.com.au/en-au/products/ProductSpecSheetPDF/2025-z900",
        "evidence": "two_sources",
    },
    {
        "bikes": [
            ("Yamaha", "YZF-R1", 2009),
        ],
        "primary": 1.511,
        "ratios": [2.533, 2.062, 1.761, 1.521, 1.363, 1.269],
        "front": 17,
        "rear": 47,
        "source": "Yamaha Motor Japan press releases 2011-03-04 and 2013-01-11, YZF-R1 (RN24J / N521E) Japanese-market model, 主要仕様諸元",
        "url": "https://global.yamaha-motor.com/jp/news/2011/0304/yzf-r1.html",
        "evidence": "two_sources",
        "note": "Export check: the US 2009 YZFR1Y(C) owner's manual prints the same primary 65/43, gears and 47/17 final (https://www.manualsdir.com/manuals/229927/yamaha-yzfr1yc.html?page=105). "
        "Japanese-market 2011 and 2013 models of the 2009-2014 crossplane generation.",
    },
    {
        "bikes": [
            ("Kawasaki", "Ninja 1100SX (2025-2026)", 2025),
        ],
        "primary": 1.528,
        "ratios": [2.6, 1.95, 1.6, 1.389, 1.217, 1.069],
        "front": 15,
        "rear": 42,
        "source": "Kawasaki Australia spec sheet, 2025 Ninja 1100SX (ZX1100HSFNN)",
        "url": "https://www.kawasaki.com.au/en-au/products/ProductSpecSheetPDF/2025-ninja-1100sx",
        "evidence": "oem_document",
    },
    {
        "bikes": [
            ("Yamaha", "YZF-R1", 2015),
            ("Yamaha", "YZF-R1M", 2015),
        ],
        "primary": 1.634,
        "ratios": [2.6, 2.176, 1.842, 1.578, 1.38, 1.25],
        "front": 16,
        "rear": 41,
        "source": "Yamaha Motor Japan press release 2020-05-28, YZF-R1 / YZF-R1M (RN65J / N534E), 主要仕様諸元",
        "url": "https://global.yamaha-motor.com/jp/news/2020/0528/yzf-r1.html",
        "evidence": "oem_document",
        "note": "2020 Japanese-market model (RN65J) of the 2015-on generation; the R1M shares the table.",
    },
    {
        "bikes": [
            ("Kawasaki", "Ninja H2R", 2015),
        ],
        "primary": 1.551,
        "ratios": [3.188, 2.526, 2.045, 1.727, 1.524, 1.348],
        "front": 18,
        "rear": 42,
        "source": "Kawasaki Australia spec sheet, 2024 Ninja H2R (ZX1000YRFNN)",
        "url": "https://www.kawasaki.com.au/en-au/products/ProductSpecSheetPDF/2024-ninja-h2r",
        "evidence": "oem_document",
        "note": "MY2024 sheet of the 2015-on H2R.",
    },
    {
        "bikes": [
            ("Yamaha", "XSR700", 2018),
        ],
        "primary": 1.925,
        "ratios": [2.846, 2.125, 1.631, 1.3, 1.09, 0.964],
        "front": 16,
        "rear": 43,
        "source": "Yamaha Motor Japan press releases: MT-07 2018 (RM19J) and 2021 (RM33J); XSR700 2020 (RM22J) and 2022 (RM41J), 主要仕様諸元",
        "url": "https://global.yamaha-motor.com/jp/news/2018/0309/mt-07.html",
        "evidence": "two_sources",
        "note": "Export check: the US 2018 XSR700 owner's manual prints the same primary 77/40, gears and 43/16 final (https://www.manualslib.com/manual/3658296/Yamaha-Xsr700-2017.html?page=91). "
        "2020 XSR700 (RM22J), same M410E engine and gearing as the 2018 MT-07.",
    },
    {
        "bikes": [
            ("Kawasaki", "Versys 650", 2015),
        ],
        "primary": 2.095,
        "ratios": [2.438, 1.714, 1.333, 1.111, 0.966, 0.852],
        "front": 15,
        "rear": 46,
        "source": "Kawasaki Australia official spec sheet, 2024 Versys 650 (KLE650HRFAW), AU market",
        "url": "https://www.kawasaki.com.au/en-au/products/ProductSpecSheetPDF/2024-versys-650",
        "evidence": "oem_document",
        "note": "MY2024 sheet of the 2015-on generation.",
    },
    {
        "bikes": [
            ("Kawasaki", "ZX-6R", 2024),
        ],
        "primary": 1.9,
        "ratios": [2.846, 2.2, 1.85, 1.6, 1.421, 1.3],
        "front": 15,
        "rear": 43,
        "source": "Kawasaki Australia official spec sheet, 2026 Ninja ZX-6R (ZX636JTFAN), AU market",
        "url": "https://www.kawasaki.com.au/en-au/products/ProductSpecSheetPDF/2026-ninja-zx-6r",
        "evidence": "oem_document",
        "note": "MY2026 sheet of the same ZX636J generation; the 2024 sheet was not reachable.",
    },
    {
        "bikes": [
            ("Yamaha", "MT-09", 2021),
            ("Yamaha", "MT-09 SP", 2021),
            ("Yamaha", "XSR900", 2022),
        ],
        "primary": 1.68,
        "ratios": [2.571, 1.947, 1.619, 1.38, 1.19, 1.037],
        "front": 16,
        "rear": 45,
        "source": "Yamaha Motor Japan press releases: MT-09 / MT-09 SP 2021-06-22 (RN69J / N718E) and XSR900 2022-05-25 (RN80J / N718E), 主要仕様諸元",
        "url": "https://global.yamaha-motor.com/jp/news/2021/0622/mt-09.html",
        "evidence": "oem_document",
        "note": "Same N718E engine; the MT-09 SP shares the MT-09 table.",
    },
    {
        "bikes": [
            ("Kawasaki", "Ninja H2", 2015),
        ],
        "primary": 1.551,
        "ratios": [3.188, 2.526, 2.045, 1.727, 1.524, 1.348],
        "front": 18,
        "rear": 44,
        "source": "Kawasaki Heavy Industries 2015MY Ninja H2 press information (specifications); 2024 ZX1002J spec sheet prints the same gearing",
        "url": "https://asset.moto.it/pricelist/moto/af2988c76bda4343bcfbc4cab4afc019/presskit-kawasaki-h2-2015.pdf",
        "evidence": "two_sources",
        "note": "Primary 76/49, final 44/18. The 2015 press kit and the 2024 sheet agree, so the gearing held through the 2015-2023 run.",
    },
    {
        "bikes": [
            ("Kawasaki", "Ninja 1000SX", 2020),
        ],
        "primary": 1.627,
        "ratios": [2.6, 1.95, 1.6, 1.389, 1.238, 1.107],
        "front": 15,
        "rear": 41,
        "source": "Kawasaki Motors Australia model specs, Ninja 1000SX 40th Anniversary Edition (ZX1002KRFBN)",
        "url": "https://kawasaki.com.au/en-au/motorcycle/ninja/sport/ninja-1000sx/2024-ninja-1000sx-40th-anniversary-edition",
        "evidence": "oem_document",
        "note": "The 40th Anniversary Edition is a paint edition of the 2020-on Ninja 1000SX; its gearing is applied to the 2020 base key.",
    },
    {
        "bikes": [
            ("Aprilia", "RS 660", 2021),
        ],
        "primary": 2.0513,
        "ratios": [2.7059, 2.0625, 1.625, 1.3684, 1.1905, 1.0455],
        "front": 17,
        "rear": 43,
        "source": "Aprilia RS 660 use and maintenance manual (2020 issue), Technical data, drive ratios table pp. 182-183",
        "url": "https://www.manualslib.com/manual/2510707/Aprilia-Rs-660-2020.html?page=182",
        "evidence": "oem_document",
        "note": "Tooth pairs printed: primary 39/80, gears 17/46, 16/33, 24/39, 19/26, 21/25, 22/23, final 17/43.",
    },
    {
        "bikes": [
            ("Ducati", "848 EVO", 2008),
            ("Ducati", "848 EVO", 2011),
        ],
        "primary": 1.848,
        "ratios": [2.4667, 1.7647, 1.4, 1.1818, 1.0435, 0.9583],
        "front": 15,
        "rear": 39,
        "source": "Ducati Superbike 848 EVO 2012-2013 owner's manual, Technical data (Transmission); Ducati Superbike 848 2008 owner's manual p. 96",
        "url": "https://maintenanceschedule.com/wp-content/uploads/2020/05/DUCATI-SUPERBIKE-848-EVO-2012-2013-Owners-Manual.pdf",
        "evidence": "two_sources",
        "note": "Primary 33/61; gears 15/37, 17/30, 20/28, 22/26, 23/24, 24/23; final 15/39. The 2008 and 2012-2013 manuals print identical figures.",
    },
    {
        "bikes": [
            ("Ducati", "DesertX", 2022),
        ],
        "primary": 1.85,
        "ratios": [2.7143, 1.8235, 1.4, 1.1818, 1.0435, 0.9583],
        "front": 15,
        "rear": 49,
        "source": "Ducati DesertX 937 tech specs, ducati.com (US)",
        "url": "https://www.ducati.com/us/en/bikes/desertx/desertx-937/tech-specs",
        "evidence": "oem_document",
        "note": "Current DesertX 937 page applied to the 2022 key (same 937 Testastretta generation). Gears 38/14, 31/17, 28/20, 26/22, 24/23, 23/24.",
    },
    {
        "bikes": [
            ("BMW", "K1300S", 2008),
        ],
        "primary": 1.559,
        "ratios": [2.294, 1.789, 1.458, 1.24, 1.094, 0.971],
        "front": 0,
        "rear": 0,
        "final_ratio": 2.946,
        "source": "BMW Motorrad K 1300 S rider's manual, Technical data pp. 145-146",
        "url": "https://www.manualsdir.com/manuals/51612/bmw-motorrad-k1300s.html?page=145",
        "evidence": "oem_document",
        "note": "Shaft drive. Final = angle drive 1.045 (23:22) x rear bevel 2.82 (31:11) = 2.946. Primary 92:59.",
    },
    {
        "bikes": [
            ("Harley-Davidson", "Fat Bob 114 (2018-2026)", 2018),
        ],
        "primary": 1.3529,
        "ratios": [3.337, 2.313, 1.718, 1.391, 1.185, 1.0],
        "drive": "belt",
        "front": 32,
        "rear": 66,
        "source": "Harley-Davidson MY19 Softail model specifications, FXFBS Fat Bob 114",
        "url": "https://ridermagazine.com/wp-content/uploads/2026/08/MY19-Specs.pdf",
        "evidence": "oem_document",
        "note": "Belt final drive, pulley teeth 32/66; primary chain 34/46. H-D prints overall ratios (9.311 ... 2.79), converted to internal by dividing by 46/34 x 66/32 = 2.790; 6th is direct (2.79 / 2.790).",
    },
    {
        "bikes": [
            ("MV Agusta", "F4 1000 R", 2010),
        ],
        "primary": 1.58,
        "ratios": [2.923, 2.125, 1.778, 1.5, 1.318, 1.211],
        "front": 15,
        "rear": 41,
        "source": "MV Agusta F4 1000 R MY2010 technical specification (rev. 27/10/09)",
        "url": "https://www.autoevolution.com/pdf/news_attachements/2010-mv-agusta-f4-full-specs-and-photo-gallery-13082.pdf",
        "evidence": "oem_document",
        "note": "Primary 50/79; gears 13/38, 16/34, 18/32, 20/30, 22/29, 19/23; final 15x41. MY2010 figures for the year_from key.",
    },
    {
        "bikes": [
            ("MV Agusta", "F3 800", 2014),
        ],
        "primary": 1.895,
        "ratios": [2.846, 2.125, 1.778, 1.579, 1.429, 1.318],
        "front": 17,
        "rear": 41,
        "source": "MV Agusta F3 800 owner's manual (French edition), technical data pp. 163-164",
        "url": "https://manualslib.fr/manual/431859/Mv-Agusta-F3-800.html?page=164",
        "evidence": "oem_document",
        "note": "First-generation F3 800 (primary 19/36). Printed overall 1st 13.006 = 2.846 x 1.895 x 41/17 cross-checks the figures.",
    },
    {
        "bikes": [
            ("MV Agusta", "F3 RR", 2024),
        ],
        "primary": 1.864,
        "ratios": [2.846, 2.125, 1.778, 1.579, 1.429, 1.318],
        "front": 17,
        "rear": 43,
        "source": "MV Agusta F3 RR MY25 specifications, mvagusta.com",
        "url": "https://mvagusta.com/media/22db994a-95fc-499b-b43d-ef67ffd0dcbd/F3_RR_my25_en.pdf",
        "evidence": "oem_document",
        "note": "Primary 22/41; gears 13/37, 16/34, 18/32, 19/30, 21/30, 22/29; final 17/43. MY25 sheet for the 2024 key.",
    },
    {
        "bikes": [
            ("Indian", "Scout", 2015),
        ],
        "primary": 1.674,
        "ratios": [2.769, 1.882, 1.5, 1.273, 1.125, 0.966],
        "drive": "belt",
        "front": 28,
        "rear": 66,
        "source": "Indian Scout / Scout Sixty owner's manual 2022 (Polaris P/N 9940042), Specifications",
        "url": "https://publications.polaris.com/owner/owners-manuals/0000746625.xml/$/0000771059",
        "evidence": "oem_document",
        "note": "Belt final drive, sprockets 28/66. Primary 77/46 (printed '1:674:1'). 2022 manual for the 1133 cc 2015-2024 generation.",
    },
    {
        "bikes": [
            ("Indian", "Scout Bobber", 2025),
        ],
        "primary": 1.674,
        "ratios": [2.769, 1.882, 1.5, 1.273, 1.125, 0.966],
        "drive": "belt",
        "front": 29,
        "rear": 66,
        "source": "Indian Scout owner's manual 2025 (Polaris P/N 9941836), Specifications - Scout Bobber",
        "url": "https://publications.polaris.com/owner/owners-manuals/0000952936.XML.xml/$/0000911731",
        "evidence": "oem_document",
        "note": "Belt final drive, sprockets 29/66. Primary 77/46 (printed '1:674:1').",
    },
    {
        "bikes": [
            ("Buell", "1125R", 2008),
        ],
        "primary": 1.8056,
        "ratios": [2.462, 1.75, 1.381, 1.174, 1.042, 0.96],
        "drive": "belt",
        "front": 27,
        "rear": 70,
        "source": "Harley-Davidson Service Information Portal, Specifications: 2008 Buell 1125R models (doc 333832); 2009 Buell 1125 models (doc 333915)",
        "url": "https://serviceinfo.harley-davidson.com/sip/service/procedure/333832/BLAISE/428625/en_US?uid=428625&nid=4318",
        "evidence": "two_sources",
        "note": "Belt final drive, sprockets 27/70; primary 36/65. Gear ratios are internal (mainshaft per output sprocket revolution).",
    },
    {
        "bikes": [
            ("Benelli", "TNT 600i", 2014),
        ],
        "primary": 1.864,
        "ratios": [2.846, 1.947, 1.556, 1.333, 1.19, 1.083],
        "front": 14,
        "rear": 46,
        "source": "Benelli Q.J. 2014 BN600 service manual, ch. 2 Specifications",
        "url": "https://manualmachine.com/benelli/2014bn600/19734324-service-manual",
        "evidence": "oem_document",
        "note": "BN600 is the export name of the TNT 600i. Primary 44:82; gears 13-37, 19-37, 18-28, 24-32, 21-25, 24-26; final 14:46.",
    },
    {
        "bikes": [
            ("Royal Enfield", "Continental GT 650", 2018),
            ("Royal Enfield", "Interceptor 650", 2018),
        ],
        "primary": 2.051,
        "ratios": [2.615, 1.813, 1.429, 1.19, 1.04, 0.962],
        "front": 15,
        "rear": 38,
        "source": "Royal Enfield technical specification sheets, Continental GT 650 and Interceptor 650 (royalenfield.com)",
        "url": "https://royalenfield.com/content/dam/open-pdf/royal-enfield-continental-gt-650-technical-specification.pdf",
        "evidence": "two_sources",
        "note": "Teeth not printed: 15/38 reproduces the printed secondary ratio 2.533 exactly. Both sheets print identical figures.",
    },
    {
        "bikes": [
            ("Royal Enfield", "Shotgun 650", 2024),
        ],
        "primary": 2.05,
        "ratios": [2.615, 1.813, 1.429, 1.19, 1.04, 0.962],
        "front": 15,
        "rear": 40,
        "source": "Royal Enfield Shotgun 650 technical specifications (Indonesia), royalenfield.com",
        "url": "https://www.royalenfield.com/content/dam/open-pdf/royal-enfield-shotgun-650-technical-specifications-indonesia.pdf",
        "evidence": "oem_document",
        "note": "Teeth not printed: 15/40 reproduces the printed secondary ratio 2.667 exactly. Primary printed rounded as 2.05.",
    },
    {
        "bikes": [
            ("Hero", "Xpulse 200", 2019),
        ],
        "primary": 3.35,
        "ratios": [3.0769, 1.7895, 1.5, 1.1, 0.9583],
        "front": 13,
        "rear": 38,
        "source": "Hero MotoCorp owner's manual, Xpulse 200 Programmed FI (June 2020), Vehicle Specification",
        "url": "https://www.heromotocorp.com/content/dam/hero-aem-website/in/service-owner-manual/Xpluse_200_FI_(June_2020).pdf",
        "evidence": "oem_document",
        "note": "Two-valve Xpulse 200 (the 2019 launch generation). Primary 67/20; gears 40/13, 34/19, 30/20, 22/20, 23/24; final 38/13. The 4-valve update (late 2021) is not covered.",
    },
    {
        "bikes": [
            ("Hero", "XPulse 200T", 2021),
        ],
        "primary": 3.35,
        "ratios": [3.0769, 1.7895, 1.304, 1.1, 0.9583],
        "front": 13,
        "rear": 37,
        "source": "Hero MotoCorp owner's manual, Xpulse 200T Programmed FI (Feb 2021), Vehicle Specification",
        "url": "https://www.heromotocorp.com/content/dam/hero-aem-website/in/service-owner-manual/Xpulse_200T_FI_(Feb_2021).pdf",
        "evidence": "oem_document",
        "note": "Two-valve 200T. Primary 67/20; gears 40/13, 34/19, 30/23, 22/20, 23/24; final 37/13. 3rd differs from the Xpulse 200 manual (30/20) as printed in each.",
    },
    {
        "bikes": [
            ("Kawasaki", "Ninja ZX-10R", 2006),
        ],
        "primary": 1.611,
        "ratios": [2.533, 2.053, 1.737, 1.524, 1.381, 1.304],
        "front": 17,
        "rear": 40,
        "source": "Kawasaki Ninja ZX-10R service manual, General Specifications, ZX1000D6F",
        "url": "https://fitness.manualsonline.com/manuals/mfg/kawasaki/zx10r_3.html?p=20",
        "evidence": "oem_document",
        "note": "2006 D6F. Primary 87/54; gears 38/15, 39/19, 33/19, 32/21, 29/21, 30/23; final 40/17; printed overall top 4.945 cross-checks.",
    },
    {
        "bikes": [
            ("Kawasaki", "Ninja ZX-10R", 2008),
        ],
        "primary": 1.611,
        "ratios": [2.6, 2.053, 1.737, 1.55, 1.4, 1.304],
        "front": 17,
        "rear": 41,
        "source": "Kawasaki Ninja ZX-10R service manual 99924-1388-03 (ZX1000E8F, E9F, FAF), General Specifications",
        "url": "https://issuu.com/163215/docs/2008_kawasaki_ninja_zx1000e8f_servi",
        "evidence": "oem_document",
        "note": "Covers 2008-2010. Primary 87/54; gears 39/15, 39/19, 33/19, 31/20, 28/20, 30/23; final 41/17; printed overall top 5.068 cross-checks.",
    },
    {
        "bikes": [
            ("Honda", "CBR929RR Fireblade", 2000),
        ],
        "primary": 1.521,
        "ratios": [2.692, 1.933, 1.6, 1.4, 1.286, 1.19],
        "front": 16,
        "rear": 43,
        "source": "Honda CBR929RR service manual, General Information, Drive Train",
        "url": "https://www.moto4.ru/downloads/Honda_CBR929RR_Service_manual.pdf",
        "evidence": "oem_document",
        "note": "Primary 73/48; gears 35/13, 29/15, 32/20, 28/20, 27/21, 25/21; final 43/16. The CBR954RR has its own entry with the same gearbox.",
    },
    {
        "bikes": [
            ("Honda", "VTR1000 SP2 (RC51)", 2002),
        ],
        "primary": 1.7,
        "ratios": [2.461, 1.812, 1.428, 1.24, 1.08, 0.962],
        "front": 16,
        "rear": 40,
        "source": "Honda VTR1000SP owner's manual (31MCF660), specifications p. 211, Power Transmission",
        "url": "https://www.bike-parts.fr/thumbs/pdf_url/img/owner_manuals/VTR1000SP6/2500_2500/0211.pdf",
        "evidence": "oem_document",
        "note": "2006 manual of the SP2 (2002-2006). Drive sprocket 16, driven 40, final 2.500 printed.",
    },
    {
        "bikes": [
            ("Ducati", "Monster 937", 2021),
        ],
        "primary": 1.85,
        "ratios": [2.467, 1.765, 1.4, 1.182, 1.043, 0.958],
        "front": 15,
        "rear": 43,
        "source": "Ducati Thailand official model page, Monster / Monster+ (2021) technical specifications",
        "url": "https://www.ducati.com/th/th/bikes/2021-monster",
        "evidence": "oem_document",
        "note": "Gears 37/15, 30/17, 28/20, 26/22, 24/23, 23/24; primary printed as 1.85:1 only.",
    },
    {
        "bikes": [
            ("Ducati", "Panigale V2", 2020),
        ],
        "primary": 1.77,
        "ratios": [2.467, 1.875, 1.5, 1.25, 1.091, 0.958],
        "front": 15,
        "rear": 43,
        "source": "Ducati Thailand official model page, Panigale V2 2020 (955 cc), technical specifications",
        "url": "https://www.ducati.com/th/th/bikes/panigale-v2-2020",
        "evidence": "oem_document",
        "note": "955 cc generation (2020-2024). Gears 37/15, 30/16, 27/18, 25/20, 24/22, 23/24; primary printed as 1.77:1 only.",
    },
    {
        "bikes": [
            ("BMW", "S 1000 RR", 2015),
            ("BMW", "S 1000 RR", 2019),
        ],
        "primary": 1.652,
        "ratios": [2.647, 2.091, 1.727, 1.5, 1.36, 1.261],
        "front": 17,
        "rear": 45,
        "source": "BMW Motorrad Media Information 09/2014, The new BMW S 1000 RR; BMW Motorrad Medieninformation 11/2018, Die neue BMW S 1000 RR",
        "url": "https://www.press.bmwgroup.com/global/article/attachment/T0193176EN/285026",
        "evidence": "oem_document",
        "note": "Both launch kits print the same primary, gears and 2.647 final. Teeth not printed: 17/45 reproduces 2.647 (the M 1000 RR kit prints 17/46 on the same gearbox). 2018 kit: https://www.press.bmwgroup.com/switzerland/article/attachment/T0286640DE/417970",
    },
    {
        "bikes": [
            ("BMW", "M1000RR", 2021),
        ],
        "primary": 1.652,
        "ratios": [2.647, 2.091, 1.727, 1.5, 1.36, 1.261],
        "front": 17,
        "rear": 46,
        "source": "BMW Motorrad Media Information 10/2020, The new BMW M 1000 RR, technical data",
        "url": "https://www.press.bmwgroup.com/latin-america-caribbean/article/attachment/T0317593EN/461290",
        "evidence": "oem_document",
        "note": "Final drive printed as chain 17/46 (2.706).",
    },
    {
        "bikes": [
            ("BMW", "R1200GS", 2013),
        ],
        "primary": 1.65,
        "ratios": [2.438, 1.714, 1.296, 1.059, 0.943, 0.848],
        "front": 0,
        "rear": 0,
        "final_ratio": 2.91,
        "source": "BMW Motorrad Media Information 10/2012, The new BMW R 1200 GS, technical data",
        "url": "https://www.baworak.cz/images/news/2012/BMW_Motorrad_R_1200_GS_EN.pdf",
        "evidence": "oem_document",
        "note": "Water-cooled R 1200 GS launch kit (dealer-hosted copy). Shaft drive, rear wheel ratio 2.91 printed.",
    },
    {
        "bikes": [
            ("Triumph", "Trident 660", 2021),
        ],
        "primary": 1.854,
        "ratios": [2.867, 2.053, 1.565, 1.286, 1.107, 0.967],
        "front": 16,
        "rear": 51,
        "source": "Triumph Trident owner's handbook, Specifications, p. 140",
        "url": "https://manualslib.com/manual/2012269/Triumph-Trident.html?page=140",
        "evidence": "oem_document",
        "note": "Primary 41/76; gears 15/43, 19/39, 23/36, 21/27, 28/31, 30/29; final 16/51.",
    },
    {
        "bikes": [
            ("Yamaha", "YZF-R6 (5SL)", 2003),
        ],
        "primary": 1.955,
        "ratios": [2.846, 1.947, 1.556, 1.333, 1.19, 1.083],
        "front": 16,
        "rear": 48,
        "source": "Yamaha YZF-R6T(C) owner's manual (2005), Specifications pp. 8-1/8-2",
        "url": "https://www.manualsdir.com/manuals/229320/yamaha-yzf-r6tc.html?page=96",
        "evidence": "oem_document",
        "note": "2005 manual of the 5SL generation (2003-2005). Primary 86/44; gears 37/13, 37/19, 28/18, 32/24, 25/21, 26/24; final 48/16.",
    },
    {
        "bikes": [
            ("Yamaha", "YZF-R6", 2006),
        ],
        "primary": 2.073,
        "ratios": [2.583, 2.0, 1.667, 1.444, 1.286, 1.15],
        "front": 16,
        "rear": 45,
        "source": "Yamaha YZF-R6V(C) owner's manual (2006), Specifications pp. 8-1/8-2",
        "url": "https://www.manualsdir.com/manuals/227608/yamaha-yzfr6vc.html?page=101",
        "evidence": "oem_document",
        "note": "Primary 85/41; gears 31/12, 32/16, 30/18, 26/18, 27/21, 23/20; final 45/16.",
    },
    {
        "bikes": [
            ("Honda", "CBR 1000RR Fireblade SP", 2017),
        ],
        "primary": 1.717,
        "ratios": [2.285, 1.777, 1.5, 1.333, 1.214, 1.137],
        "front": 16,
        "rear": 43,
        "source": "Honda Japan news release 2017-03-16, CBR1000RR / SP; American Honda 2017 CBR1000RR specifications (16T/43T); Honda owner's manual CBR1000RR/SP 2018 (export, p. 225)",
        "url": "https://global.honda/jp/news/2017/2170316-cbr1000rr.html",
        "evidence": "two_sources",
        "note": "Export documents print the same primary, gears and final as the Japanese release, so the Japanese-market figures hold for the export bike. US sheet: https://hondanews.com/en-US/powersports/releases/release-78e5848b968e454588fa0e1bb9a1058a-2017-honda-cbr1000rr-specifications",
    },
    {
        "bikes": [
            ("Honda", "CBR 1000RR Fireblade", 2004),
        ],
        "primary": 1.604,
        "ratios": [2.538, 1.941, 1.579, 1.381, 1.25, 1.16],
        "front": 16,
        "rear": 41,
        "source": "American Honda press specifications, CBR1000RR (2004 US model, hondanews.com)",
        "url": "https://hondanews.com/en-US/releases/release-caee410d5c0e0e06788726004c34c453-cbr1000rr-specifications",
        "evidence": "oem_document",
        "note": "Export figures: primary 48/77, final 16x41. The Japanese BC-SC57 factbook prints the same gearbox but a 2.500 final, so the Japanese sheet is not used.",
    },
    {
        "bikes": [
            ("Honda", "CBR1000RR", 2008),
        ],
        "primary": 1.717,
        "ratios": [2.285, 1.777, 1.5, 1.333, 1.214, 1.137],
        "front": 16,
        "rear": 42,
        "source": "Honda owner's manual CBR1000RR / CBR1000RR ABS (SC59, 2012 export edition), specifications p. 139",
        "url": "https://www.bike-parts.fr/thumbs/pdf_url/img/owner_manuals/owner_CBR1000RRC_EN/2500_2500/0139.pdf",
        "evidence": "oem_document",
        "note": "Export SC59 figures (2012 manual, same 2008-2012 generation). Teeth not printed: 16/42 reproduces the 2.625 final. The Japanese EBL-SC59 factbook prints a different gearbox (2nd-6th) and final 2.562, so it is not used.",
    },
    {
        "bikes": [
            ("Ducati", "Streetfighter V4 SP", 2022),
        ],
        "primary": 1.8,
        "ratios": [2.714, 2.118, 1.737, 1.524, 1.364, 1.25],
        "front": 15,
        "rear": 42,
        "source": "Ducati Streetfighter V4 range brochure (December 2021); Ducati Canada Streetfighter V4 SP2 tech specs",
        "url": "https://ducatipolska.pl/plik/45514f5419f3bec8cbf4d40989dc22c8.pdf",
        "evidence": "two_sources",
        "note": "Same gearing as the Streetfighter V4 / V4 S entry. SP2 page: https://www.ducati.com/ca/en/bikes/streetfighter/streetfighter-v4-sp2",
    },
    {
        "bikes": [
            ("Honda", "CBR 600RR (2013-2020)", 2013),
        ],
        "primary": 2.111,
        "ratios": [2.75, 2.0, 1.666, 1.444, 1.304, 1.208],
        "front": 16,
        "rear": 42,
        "source": "American Honda owner's manual 31MJC620, 2015 CBR600RR/CBR600RA (Type PC40), Specifications: gears 2.750/2.000/1.666/1.444/1.304/1.208, reduction ratios (primary / final) 2.111 / 2.625, engine sprocket 16T, rear wheel sprocket 42T; the 2016 CBR600RRG/RAG owner's manual prints the same ratios",
        "url": "https://cdn.powersports.honda.com/documentum/MWOM/ml.remawmom.2015_31mjc620_cbr600rr.pdf",
        "evidence": "two_sources",
        "note": "US/Canada figures (the benchmark is a US test). The Japanese EBL-PC40 sheet prints final 2.500 and the general-export (E type) manual 2.562; primary and gearbox are the same in all three. 2015 manual, same 2013-2020 generation.",
    },
    {
        "bikes": [
            ("Honda", "CB1100", 2013),
        ],
        "primary": 1.652,
        "ratios": [3.166, 2.062, 1.545, 1.25, 1.111],
        "front": 18,
        "rear": 39,
        "source": "American Honda 2013 CB1100/A owner's manual 31MGC600, Specifications: reduction ratios (primary / final) 1.652 / 2.166, gears 3.166/2.062/1.545/1.250/1.111, engine sprocket 18T, rear wheel sprocket 39T; Honda Europe 2013 CB1100 press pack: primary 1.652 (76/46), 1st-4th 38/12, 33/16, 34/22, 25/20, final 2.166 (39/18)",
        "url": "https://cdn.powersports.honda.com/documentum/MWOM/ml.remawmom.2013_31mgc600_cb1100.pdf",
        "evidence": "two_sources",
        "note": "2013 five-speed. The EU press pack prints 5th as (30/29), a misprint; 5th 1.111 is from the US manual. Matches the Japanese EBL-SC65 sheet. Later six-speed CB1100 versions are not covered.",
    },
    {
        "bikes": [
            ("Honda", "VFR800F Interceptor", 2014),
        ],
        "primary": 1.939,
        "ratios": [2.846, 2.062, 1.578, 1.291, 1.111, 0.965],
        "front": 16,
        "rear": 43,
        "source": "Honda VFR800F / Interceptor owner's manual (US edition, Type RC79), Specifications: gears 2.846/2.062/1.578/1.291/1.111/0.965, reduction ratios (primary / final) 1.939 / 2.687",
        "url": "https://www.manualslib.com/manual/3878735/Honda-Vfr800f.html?page=143",
        "evidence": "oem_document",
        "note": "Teeth not printed: 43/16 = 2.6875 is the pair Honda truncates to 2.687. Same figures as the Japanese RC79 sheet.",
    },
    {
        "bikes": [
            ("Honda", "NS400R", 1985),
        ],
        "primary": 2.481,
        "ratios": [2.5, 1.714, 1.333, 1.111, 0.965, 0.866],
        "front": 16,
        "rear": 40,
        "source": "Honda Italia 'Engine Room' NS400R page (72 CV export model): primary 2,481; gears 2,500 (40/16), 1,714 (36/21), 1,333 (32/24), 1,111 (30/27), 0,965 (28/29), 0,866; final chain 2,5; overall 15,506 ... 5,371",
        "url": "https://www.honda.it/motorcycles/engine-room/honda-ns400r/index.html",
        "evidence": "two_sources",
        "note": "Manufacturer heritage page; agrees with the Japanese NC19 figures. Final printed as a ratio only: 40/16 reproduces 2.5. The page's sixth-gear pair (36/20) is a typo; the printed ratio 0,866 is confirmed by the printed overall 5,371.",
    },
    {
        "bikes": [
            ("Honda", "CBR954RR Fireblade", 2002),
        ],
        "primary": 1.521,
        "ratios": [2.692, 1.933, 1.6, 1.4, 1.286, 1.19],
        "front": 16,
        "rear": 43,
        "source": "Honda CBR954RR service manual (export), General Information: primary 1.520 (73/48), final 2.687 (43/16), gears 35/13, 29/15, 32/20, 28/20, 25/21; Honda Fact Book CBR954RR (BC-SC50) 主要諸元: 変速比 2.692/1.933/1.600/1.400/1.285/1.190",
        "url": "https://www.manualslib.com/manual/1203455/Honda-954.html?page=7",
        "evidence": "two_sources",
        "note": "5th (1.285 printed, 27/21) comes from the Japanese Fact Book of the same SC50 gearbox; the Japanese final 2.562 (41/16) differs and the export 43/16 is used. Same gearbox as the CBR929RR entry.",
    },
    {
        "bikes": [
            ("Ducati", "Diavel V4", 2023),
        ],
        "primary": 1.8,
        "ratios": [3.0769, 2.25, 1.7895, 1.4762, 1.2609, 1.08],
        "front": 16,
        "rear": 43,
        "source": "Ducati Diavel V4 technical specifications, MY23 global English press sheet: primary 1.80:1; ratios 40/13, 36/16, 34/19, 31/21, 29/23, 27/25; final chain z16/z43",
        "url": "https://motograndprix.gr/gmcms/media/_2022/Νέα Αγοράς/Ducati/MY23_DiavelV4_techspec_ENG _GLOBAL__UC450549_Mid.pdf",
        "evidence": "two_sources",
        "note": "Base Diavel V4 (the V4 RS has 3rd 36/20 and a z15 front). The MY27 Ducati page prints the same figures. The sheet is hosted by a press site; the model year comes from its file name.",
    },
    {
        "bikes": [
            ("KTM", "690 Duke R", 2012),
        ],
        "primary": 2.1944,
        "ratios": [2.5, 1.75, 1.3333, 1.0952, 0.9565, 0.8696],
        "front": 16,
        "rear": 40,
        "source": "KTM 690 Duke / 690 Duke R owner's manual MY2015 (EU), technical data: primary 36:79; gears 14:35, 16:28, 21:28, 21:23, 23:22, 23:20; secondary drive ratio 16:40",
        "url": "https://www.manualslib.com/manual/1044031/Ktm-690-Duke.html?page=167",
        "evidence": "oem_document",
        "note": "2015 manual of the 2012-2015 generation; it covers the Duke and Duke R with one gearing table. The 5th/6th pairs are assigned by printed order.",
    },
    {
        "bikes": [
            ("Kawasaki", "Z1000", 2014),
        ],
        "primary": 1.627,
        "ratios": [2.6, 1.95, 1.6, 1.389, 1.238, 1.107],
        "front": 15,
        "rear": 43,
        "source": "Kawasaki Z1000 ABS owner's manual (US, ZR1000F/G, 2014 print), Specifications: primary 1.627 (83/51); gears 39/15, 39/20, 24/15, 25/18, 26/21, 31/28; final 2.867 (43/15); Kawasaki Australia 2025 Z1000 spec sheet prints the same",
        "url": "https://www.cyclechaos.com/images/1/1b/2015_Kawasaki_Z1000_ABS_owners.pdf",
        "evidence": "two_sources",
        "note": "Covers the 2014-on ZR1000F/G generation; the 2025 ZR1000H sheet shows the gearing unchanged. Printed overall top 5.165 cross-checks.",
    },
    {
        "bikes": [
            ("Yamaha", "VMAX 1200 (1985-2007)", 1985),
        ],
        "primary": 1.775,
        "ratios": [2.529, 1.772, 1.347, 1.076, 0.928],
        "front": 0,
        "rear": 0,
        "final_ratio": 2.851,
        "source": "Yamaha 2002 VMAX owner's manual (US), Specifications: primary 1.775, secondary (shaft) 2.851, gears 2.529/1.772/1.347/1.076/0.928",
        "url": "https://manualowl.com/am/Yamaha%20Motorsports/2002-VMAX/Manual/11151?page=109",
        "evidence": "oem_document",
        "note": "Shaft drive: 2.851 is the printed secondary reduction. 2002 manual of the first-generation VMX12 (1985-2007); no 1985 document was read.",
    },
    {
        "bikes": [
            ("Yamaha", "YZF-R1", 2004),
        ],
        "primary": 1.512,
        "ratios": [2.533, 2.063, 1.762, 1.522, 1.364, 1.269],
        "front": 17,
        "rear": 45,
        "source": "Yamaha YZF-R1S (2004) owner's manual, Specifications: primary 65/43 (1.512), secondary 45/17 (2.647); gears 38/15, 33/16, 37/21, 35/23, 30/22, 33/26",
        "url": "https://www.manualslib.com/manual/612283/Yamaha-Yzf-R1s.html?page=98",
        "evidence": "oem_document",
        "note": "S suffix = 2004 model year (5VY); the R1S / R1SC naming suggests the US edition.",
    },
    {
        "bikes": [
            ("Yamaha", "SR400", 2014),
        ],
        "primary": 2.567,
        "ratios": [2.357, 1.556, 1.19, 0.917, 0.778],
        "front": 19,
        "rear": 56,
        "source": "Yamaha SR400 owner's manual (English, fuel-injected 2RD), Specifications: primary 2.567 (77/30), secondary 2.947 (56/19); gears 33/14, 28/18, 25/21, 22/24, 21/27",
        "url": "https://www.manualslib.com/manual/1162896/Yamaha-Sr400.html?page=87",
        "evidence": "oem_document",
        "note": "The page prints throttle-body ID 2RD1, the 2014-on fuel-injected SR400; its model year is not printed.",
    },
    {
        "bikes": [
            ("Kawasaki", "W800", 2019),
        ],
        "primary": 2.095,
        "ratios": [2.353, 1.591, 1.24, 1.0, 0.852],
        "front": 15,
        "rear": 37,
        "source": "Kawasaki Australia 2022 W800 Street specifications (EJ800BNFNN): primary 2.095 (88/42); gears 40/17, 35/22, 31/25, 28/28, 23/27; final 2.467 (37/15)",
        "url": "https://www.kawasaki.com.au/en-au/motorcycle/w/retro-classic/w800/2022-w800-street",
        "evidence": "oem_document",
        "note": "2022 model year of the 773 cc W800 generation launched for 2019.",
    },
    {
        "bikes": [
            ("Suzuki", "Hayabusa", 2008),
        ],
        "primary": 1.596,
        "ratios": [2.615, 1.937, 1.526, 1.285, 1.136, 1.043],
        "front": 18,
        "rear": 43,
        "source": "Suzuki export catalogue Hayabusa 1300 (GSX1300R) 99999-A0021-181 JUN.'07: primary 1.596 (83/52), final 2.388 (43/18); Suzuki Digital Library spec sheet 隼 (EBL-GX72B, 2014-2018): 一次減速比 1.596, 変速比 2.615/1.937/1.526/1.285/1.136/1.043, 二次減速比 2.388",
        "url": "https://www.globalsuzuki.com/motorcycle/smgs/products/2024hayabusa_25thanniversary/docs/Hayabusa_ProductCatalogue_2nd.pdf",
        "evidence": "two_sources",
        "note": "The export 2008 catalogue confirms primary and final drive with teeth; the six gear ratios are printed only on the Japanese sheet of the same 2008-2020 generation.",
    },
    {
        "bikes": [
            ("Honda", "CB1000R", 2021),
        ],
        "primary": 1.604,
        "ratios": [2.538, 1.941, 1.578, 1.363, 1.217, 1.115],
        "front": 15,
        "rear": 44,
        "source": "Honda Japan press release 2021-02-05, CB1000R (8BL-SC80): 減速比 1.604/2.933, 変速比 2.538/1.941/1.578/1.363/1.217/1.115; American Honda 2021 CB1000R Black Edition and 2024 CB1000R specifications: Final Drive 15T/44T",
        "url": "https://global.honda/jp/news/2021/2210205-cb1000r.html",
        "evidence": "two_sources",
        "note": "Export documents confirm the 15/44 final drive; primary and gears are printed only in the Japanese release.",
    },
    {
        "bikes": [
            ("Honda", "CB750 Hornet", 2023),
        ],
        "primary": 1.777,
        "ratios": [3.0, 2.187, 1.65, 1.32, 1.096, 0.939],
        "front": 16,
        "rear": 45,
        "source": "Honda Japan CB750 HORNET main specifications (8BL-RH24, January 2025): 減速比 1.777/2.812, 変速比 3.000/2.187/1.650/1.320/1.096/0.939; American Honda 2025 CB750 Hornet brochure: Final Drive 16T/45T",
        "url": "https://www.honda.co.jp/CB750/assets/files/CB750_SPEC_SP.pdf",
        "evidence": "two_sources",
        "note": "Export documents confirm the 16/45 final drive; primary and gears are printed only on the Japanese sheet. Same generation as the 2023 launch.",
    },
    {
        "bikes": [
            ("BMW", "R 1300 GS", 2024),
        ],
        "primary": 1.479,
        "ratios": [2.438, 1.714, 1.296, 1.059, 0.906, 0.794],
        "front": 0,
        "rear": 0,
        "final_ratio": 2.91,
        "source": "BMW Group PressClub USA, 'The new 2024 BMW R 1300 GS' (28 Sep 2023), technical specifications: primary ratio 1.479; transmission ratios 2.438/1.714/1.296/1.059/0.906/0.794; rear wheel drive (universal shaft) ratio 2.910",
        "url": "https://www.press.bmwgroup.com/usa/article/detail/T0437355EN_US/the-new-2024-bmw-r-1300-gs",
        "evidence": "oem_document",
        "note": "Shaft drive: 2.910 is the printed rear-wheel-drive ratio.",
    },
    {
        "bikes": [
            ("Kawasaki", "Ninja ZX-10R", 2021),
        ],
        "primary": 1.681,
        "ratios": [2.6, 2.158, 1.882, 1.65, 1.476, 1.304],
        "front": 17,
        "rear": 41,
        "source": "Kawasaki Australia 2024 Ninja ZX-10R specifications (ZX1002LRFAN): primary 1.681 (79/47); gears 39/15, 41/19, 32/17, 33/20, 31/21, 30/23; final 2.412 (41/17)",
        "url": "https://www.kawasaki.com.au/en-au/motorcycle/ninja/supersport/ninja-zx-10r/2024-ninja-zx-10r",
        "evidence": "oem_document",
        "note": "2024 model year of the 2021-on ZX1002L generation; no 2021 sheet was read.",
    },
    {
        "bikes": [
            ("Kawasaki", "ZRX1200R (2001-2008)", 2001),
        ],
        "primary": 1.637,
        "ratios": [2.733, 1.947, 1.478, 1.192, 1.035],
        "front": 17,
        "rear": 42,
        "source": "Kawasaki ZRX1200R/S owner's manual (EU, German, 2005), Technische Daten: Primärübersetzung 1,637 (95/58); Gänge 41/15, 37/19, 34/23, 31/26, 29/28; Sekundärübersetzung 2,470 (42/17); Gesamtübersetzung 4,191",
        "url": "https://www.manualslib.de/manual/475724/Kawasaki-Zrx1200R.html",
        "evidence": "oem_document",
        "note": "2005 manual of the ZR1200A generation (2001-2008). Kawasaki truncates: 95/58 = 1.638, 29/28 = 1.036.",
    },
    {
        "bikes": [
            ("Kawasaki", "Ninja 400", 2018),
        ],
        "primary": 2.219,
        "ratios": [2.929, 2.056, 1.619, 1.333, 1.154, 1.037],
        "front": 14,
        "rear": 41,
        "source": "Kawasaki Ninja 400 (EX400G/H) owner's manual, US, April 2018, Specifications: primary 2.219 (71/32); gears 41/14, 37/18, 34/21, 32/24, 30/26, 28/27; final 2.929 (41/14); overall top 6.738",
        "url": "https://maintenanceschedule.com/wp-content/uploads/2023/01/Kawasaki-Ninja-400-manual.pdf",
        "evidence": "oem_document",
        "note": "Same figures as the catalog spec's epoch-2 correction.",
    },
    {
        "bikes": [
            ("Kawasaki", "Ninja 650", 2020),
        ],
        "primary": 2.095,
        "ratios": [2.438, 1.714, 1.333, 1.111, 0.966, 0.852],
        "front": 15,
        "rear": 46,
        "source": "Kawasaki Australia 2025 Ninja 650 specifications (EX650SSFNN): primary 2.095 (88/42); gears 39/16, 36/21, 32/24, 30/27, 28/29, 23/27; final 3.067 (46/15)",
        "url": "https://www.kawasaki.com.au/en-au/motorcycle/ninja/sport/ninja-650/2025-ninja-650-full-power",
        "evidence": "two_sources",
        "note": "2025 model year of the 2017-on EX650 platform; Kawasaki's 2020 Z650 Model Information prints the same engine gearing.",
    },
    {
        "bikes": [
            ("Kawasaki", "Z 650", 2017),
            ("Kawasaki", "Z650RS", 2022),
        ],
        "primary": 2.095,
        "ratios": [2.438, 1.714, 1.333, 1.111, 0.966, 0.852],
        "front": 15,
        "rear": 46,
        "source": "Kawasaki 2020 Z650 Model Information (ER650K/L, 5 Nov 2019; EUR/USA/CAN/AUS): primary 2.095 (88/42); gears 39/16, 36/21, 32/24, 30/27, 28/29, 23/27; final 3.067 (46/15); Kawasaki Australia Z650RS specifications (ER650R) print the same",
        "url": "https://www.moto4.ru/downloads/20_Z650_Model-Information.pdf",
        "evidence": "two_sources",
        "note": "The 2020 document lists its changes from the 2017 model (emissions, tyres, seat, styling, TFT) with no gearing change, so the 2017-2019 Z650 shares these figures.",
    },
    {
        "bikes": [
            ("Kawasaki", "Versys 1000", 2019),
        ],
        "primary": 1.627,
        "ratios": [2.692, 1.95, 1.529, 1.304, 1.136, 0.958],
        "front": 15,
        "rear": 43,
        "source": "Kawasaki Australia 2024 Versys 1000 S specifications (KLZ1000ERFNN): primary 1.627 (83/51); gears 35/13, 39/20, 26/17, 30/23, 25/22, 23/24; final 2.867 (43/15)",
        "url": "https://www.kawasaki.com.au/en-au/motorcycle/versys/adventure-touring/versys-1000/2024-versys-1000-s",
        "evidence": "oem_document",
        "note": "2024 model year of the generation updated for 2019; the SE variant is a separate catalog key and is not covered.",
    },
    {
        "bikes": [
            ("Kawasaki", "Ninja ZX-4RR", 2023),
        ],
        "primary": 2.029,
        "ratios": [2.929, 2.056, 1.619, 1.333, 1.154, 1.037],
        "front": 14,
        "rear": 48,
        "source": "Kawasaki Australia 2025 Ninja ZX-4RR specifications (ZX400SSFAN): primary 2.029 (69/34); gears 41/14, 37/18, 34/21, 32/24, 30/26, 28/27; final 3.429 (48/14)",
        "url": "https://www.kawasaki.com.au/en-au/motorcycle/ninja/supersport/ninja-zx-4r/2025-ninja-zx-4rr",
        "evidence": "oem_document",
        "note": "2025 model year of the ZX400S generation launched for 2023.",
    },
    {
        "bikes": [
            ("Honda", "NC750X", 2021),
        ],
        "primary": 1.731,
        "ratios": [2.666, 1.904, 1.454, 1.178, 0.967, 0.815],
        "front": 16,
        "rear": 43,
        "source": "Honda Motor Europe NC750XA/XD owner's manual MKW250, Specifications: gears 2.666/1.904/1.454/1.178/0.967/0.815; NC750XA reduction ratios (primary / final) 1.731 / 2.687, sprockets 16T/43T; American Honda 2021 NC750X specifications: Final Drive 16T/43T",
        "url": "https://webom.hondamotopub.com/webom/HMEE/MKW250/html/GSP002001.html",
        "evidence": "two_sources",
        "note": "Manual-gearbox NC750X (2021-on RH09). The DCT version runs primary 1.921 and 17/41 in Europe and is not covered.",
    },
    # --- Batch 8 (2026-12-01 research waves 1-2, every figure re-read on its
    # cited page by an independent checker) ---
    {
        "bikes": [
            ("BMW", "R nineT", 2014),
        ],
        "primary": 1.737,
        "ratios": [2.375, 1.696, 1.296, 1.065, 0.939, 0.848],
        "front": 0,
        "rear": 0,
        "final_ratio": 2.91,
        "source": "BMW R nineT Rider's Manual (US edition), Technical data p.118 'Transmission; Rear-Wheel Drive': primary 1.737; gears 38:16, 39:23, 35:27, 33:31, 31:33, 28:33; final drive (bevel) 2.910 (32/11)",
        "url": "https://www.manualslib.com/manual/1081477/Bmw-R-Ninet.html?page=118",
        "evidence": "oem_document",
        "note": "Shaft drive: 2.910 is the printed bevel ratio. First-generation (EU3, 2014-2016) manual; later Euro4/Euro5 years not read.",
    },
    {
        "bikes": [
            ("Ducati", "959 Panigale", 2016),
        ],
        "primary": 1.77,
        "ratios": [2.4667, 1.875, 1.5, 1.25, 1.0909, 0.9583],
        "front": 15,
        "rear": 43,
        "source": "Ducati Motor Holding MY2016 Superbike range catalogue (Italian, printed November 2015), 959 Panigale: primaria 1,77:1; rapporti 37/15, 30/16, 27/18, 25/20, 24/22, 23/24; pignone 15, corona 43",
        "url": "https://asset.moto.it/pricelist/moto/5deab81aa84f9eec3f244d783e1e9e1d/ducati_my2016_sbk.pdf",
        "evidence": "oem_document",
        "note": "European (Italian) Ducati document; no US document with ratios could be read. Ratios computed from the printed teeth.",
    },
    {
        "bikes": [
            ("Ducati", "1299 Panigale", 2015),
        ],
        "primary": 1.77,
        "ratios": [2.4667, 1.875, 1.5, 1.25, 1.0909, 0.9583],
        "front": 15,
        "rear": 39,
        "source": "Ducati Motor Holding MY2016 Superbike range catalogue (Italian, printed November 2015), 1299 Panigale: primaria 1,77:1; rapporti 37/15, 30/16, 27/18, 25/20, 24/22, 23/24; pignone 15, corona 39",
        "url": "https://asset.moto.it/pricelist/moto/5deab81aa84f9eec3f244d783e1e9e1d/ducati_my2016_sbk.pdf",
        "evidence": "two_sources",
        "note": "Ducati's January 2015 1299 catalogue (asset.moto.it .../brochure_1299_paginale_it.pdf) prints the same primary, teeth and 15/39 for the launch year. European documents; no US document with ratios could be read.",
    },
    {
        "bikes": [
            ("Honda", "CBR 600RR", 2007),
        ],
        "primary": 2.111,
        "ratios": [2.75, 2.0, 1.666, 1.444, 1.304, 1.208],
        "front": 16,
        "rear": 42,
        "source": "Honda CBR600RR/CBR600RA owner's manual (PC40, EU/AU edition), Specifications: gears 2.750/2.000/1.666/1.444/1.304/1.208, primary 2.111; American Honda 2007 CBR600RR press release: rear sprocket 'changed from 43 teeth to 42 teeth'",
        "url": "https://www.manualslib.com/manual/945131/Honda-Cbr600rr.html?page=117",
        "evidence": "two_sources",
        "note": "US final drive: the export manual prints 2.562 (16/41), but American Honda's 2007 release (hondanews.com) gives the US bike a 42T rear, and the 2013 US PC40 manual prints 16/42 with the same gear set and primary. The benchmark is a US magazine test, so the US 16/42 is used.",
    },
    {
        "bikes": [
            ("Indian", "FTR 1200 S", 2019),
        ],
        "primary": 1.674,
        "ratios": [2.769, 1.882, 1.5, 1.273, 1.125, 1.036],
        "front": 17,
        "rear": 49,
        "source": "Indian Motorcycle 2019 FTR 1200 S specifications (en-us): gears 2.769/1.882/1.500/1.273/1.125/1.036, final drive 2.882; primary 1.674 (crank 46T / clutch 77T) from the 2022 Indian FTR owner's manual (Polaris P/N 9931166)",
        "url": "https://www.indianmotorcycle.com/en-us/2019/ftr-1200/ftr-1200-s/ftr-1200-s-race-replica-2019-ind/",
        "evidence": "two_sources",
        "note": "Sprocket teeth not printed; 17/49 reproduces 2.882. Primary from a later manual of the same engine. Figures are the 2019-2021 gearing; the 2023 spec page implies a different final drive (2.647), not used here.",
    },
    {
        "bikes": [
            ("Kawasaki", "Vulcan S", 2015),
        ],
        "primary": 2.095,
        "ratios": [2.438, 1.714, 1.333, 1.111, 0.966, 0.852],
        "front": 15,
        "rear": 46,
        "source": "Kawasaki Australia 2025 Vulcan S full-power (EN650DSFNN) and LAMS (EN650DSFNW) specifications: primary 2.095 (88/42); gears 39/16, 36/21, 32/24, 30/27, 28/29, 23/27; final 3.067 (46/15)",
        "url": "https://kawasaki.com.au/en-au/motorcycle/vulcan/sport-cruiser/vulcan-s/2025-vulcan-s-full-power",
        "evidence": "oem_document",
        "note": "2025 model year of the 2015-on EN650 generation; earlier years not read. LAMS and full-power pages print identical gearing.",
    },
    {
        "bikes": [
            ("Kawasaki", "Ninja 1000 (Z1000SX)", 2011),
        ],
        "primary": 1.627,
        "ratios": [2.6, 1.95, 1.6, 1.389, 1.238, 1.136],
        "front": 15,
        "rear": 41,
        "source": "Kawasaki 2011 Ninja 1000 owner's manual (US), Specifications: gears 39/15, 39/20, 24/15, 25/18, 26/21, 25/22; final 2.733 (41/15); overall 5.055 in top. Primary 1.627 (83/51) from the 2015 Ninja 1000 ABS owner's manual",
        "url": "https://www.manualowl.com/am/Kawasaki/2011-NINJA%201000/Manual/10573",
        "evidence": "two_sources",
        "note": "The 2011 primary line is illegible on the page; 83/51 x 25/22 x 41/15 = 5.055 reproduces the 2011 printed overall ratio. These are 2011-2013 figures: later manuals print a taller 6th (31/28).",
    },
    {
        "bikes": [
            ("Suzuki", "GSX-R 600", 2006),
        ],
        "primary": 1.974,
        "ratios": [2.785, 2.052, 1.714, 1.5, 1.347, 1.208],
        "front": 16,
        "rear": 43,
        "source": "Suzuki GSX-R600K6 service manual 99500-35100-01E, Drive train: primary 1.974 (77/39); gears 39/14, 39/19, 36/21, 36/24, 31/23, 29/24; final 2.687 (43/16)",
        "url": "https://manualmachine.com/suzuki/gsxr6002006/2709549-user-manual",
        "evidence": "oem_document",
        "note": "Export manual covering E-03 (USA); one final drive printed for all markets. Suzuki truncates (39/14 = 2.786). K6 only; the K7 is the same generation.",
    },
    {
        "bikes": [
            ("Suzuki", "GSX-R 1000", 2003),
        ],
        "primary": 1.553,
        "ratios": [2.687, 2.052, 1.681, 1.45, 1.304, 1.208],
        "front": 17,
        "rear": 42,
        "source": "Suzuki GSX-R1000K3 ('03-model) service manual, Specifications - Drive train: primary 1.553 (73/47); gears 43/16, 39/19, 37/22, 29/20, 30/23, 29/24; final 2.470 (42/17)",
        "url": "https://www.manualslib.com/manual/799139/Suzuki-Gsx-R1000.html?page=17",
        "evidence": "oem_document",
        "note": "Export manual covering E-03 (USA); one final drive printed for all markets. K3/K4 generation only, not the 2001-2002 K1/K2.",
    },
    {
        "bikes": [
            ("Triumph", "Street Triple 765 RS", 2020),
        ],
        "primary": 1.854,
        "ratios": [2.615, 1.95, 1.565, 1.35, 1.238, 1.136],
        "front": 16,
        "rear": 46,
        "source": "Triumph Street Triple owner's handbook (S 660 / R / R LRH / RS), Specifications, Street Triple RS: primary 76/41; gears 34/13, 39/20, 36/23, 27/20, 26/21, 25/22; final 46/16",
        "url": "https://www.manualslib.com/manual/1995765/Triumph-Street-Triple-S-660-Cc.html?page=200",
        "evidence": "oem_document",
        "note": "2020-on handbook (inferred from the model line-up). Ratios computed from the printed teeth; the 2023-on update was not checked.",
    },
    {
        "bikes": [
            ("Yamaha", "YZF-R6 (13S)", 2008),
        ],
        "primary": 2.073,
        "ratios": [2.583, 2.0, 1.667, 1.444, 1.286, 1.15],
        "front": 16,
        "rear": 45,
        "source": "Yamaha YZF-R6Y (2009, US) owner's manual, Specifications pp.101-102: primary 85/41; gears 31/12, 32/16, 30/18, 26/18, 27/21, 23/20; secondary 45/16",
        "url": "https://www.manualslib.com/manual/457409/Yamaha-Yzfr6y.html?page=101",
        "evidence": "oem_document",
        "note": "2009 manual of the 2008-on 13S generation; the 2008 manual was not read.",
    },
    {
        "bikes": [
            ("Aprilia", "RSV4 1000", 2009),
        ],
        "primary": 1.6591,
        "ratios": [2.6, 2.0625, 1.7, 1.4545, 1.3077, 1.2222],
        "front": 16,
        "rear": 40,
        "source": "Aprilia RSV4 Factory 2009 service station manual, Characteristics - Transmission: primary 44/73; gears 15/39, 16/33, 20/34, 22/32, 26/34, 27/33; final 16/40",
        "url": "https://manualmachine.com/aprilia/rsv4factory2009/18248582-service-manual",
        "evidence": "oem_document",
        "note": "16/40 with the 108-link chain is the standard road setting; the manual also lists an optional 16/42. 2009 Factory only; later RSV4 R/APRC years not checked.",
    },
    {
        "bikes": [
            ("Aprilia", "RSV4 Factory", 2021),
        ],
        "primary": 1.6591,
        "ratios": [2.6, 2.0625, 1.7, 1.4762, 1.3077, 1.2222],
        "front": 16,
        "rear": 41,
        "source": "Aprilia RSV4 1100 Factory 2021 service station manual, Characteristics - Transmission: primary 44/73; gears 15/39, 16/33, 20/34, 21/31, 26/34, 27/33; final 16/41",
        "url": "https://www.manualslib.com/manual/2510687/Aprilia-Rsv4-1100-Factory-2021.html?page=18",
        "evidence": "oem_document",
        "note": "Labels and values were matched by printed order; the tooth pairs fix the pairing.",
    },
    {
        "bikes": [
            ("BMW", "S1000XR", 2020),
        ],
        "primary": 1.652,
        "ratios": [2.647, 2.091, 1.727, 1.476, 1.304, 1.167],
        "front": 17,
        "rear": 45,
        "source": "BMW Motorrad S 1000 XR (2020) rider's manual, Technical data pp.206-207: primary 1.652 (76:46); gears 45:17, 46:22, 38:22, 31:21, 30:23, 28:24; chain 17/45 (2.647)",
        "url": "https://www.manualslib.com/manual/2707473/Bmw-Motorrad-S-1000xr-2020.html?page=206",
        "evidence": "oem_document",
        "note": "K69 generation; the earlier K49 XR has a different 4th-6th set. The 2024/25 update was not checked.",
    },
    {
        "bikes": [
            ("Kawasaki", "Ninja ZX-10R", 2011),
        ],
        "primary": 1.681,
        "ratios": [2.6, 2.053, 1.737, 1.571, 1.444, 1.348],
        "front": 17,
        "rear": 39,
        "source": "Kawasaki 2013 Ninja ZX-10R / ZX-10R ABS owner's manual (ZX1000J/K, US), Specifications: primary 1.681 (79/47); gears 39/15, 39/19, 33/19, 33/21, 26/18, 31/23; final 2.294 (39/17); overall 5.197 in top",
        "url": "https://www.cyclechaos.com/images/3/3d/2013_Kawasaki_Ninja_ZX-10R_ABS_owners_manual.pdf",
        "evidence": "oem_document",
        "note": "2013 manual of the 2011-2015 ZX1000J/K generation; the printed overall 5.197 matches the product of primary, 6th and final.",
    },
    {
        "bikes": [
            ("Suzuki", "GSX-R 1000", 2017),
        ],
        "primary": 1.652,
        "ratios": [2.562, 2.052, 1.714, 1.5, 1.36, 1.269],
        "front": 17,
        "rear": 45,
        "source": "Suzuki Digital Library spec sheet, GSX-R1000R 2BL-DM11G (2017-2020): gears 2.562/2.052/1.714/1.500/1.360/1.269, primary 1.652, final 2.647; Global Suzuki 2022 GSX-R1000 export page: primary 1.652 (76/46), final 2.647 (45/17)",
        "url": "https://www.globalsuzuki.com/motorcycle/smgs/products/2022gsx-r1000/",
        "evidence": "two_sources",
        "note": "Gear set from the Japanese sheet; the export page prints the same primary and final but no gear ratios, and no export document contradicts the gears.",
    },
    {
        "bikes": [
            ("Triumph", "Speed Triple 1050 (2005-2010)", 2005),
        ],
        "primary": 1.75,
        "ratios": [2.733, 1.947, 1.545, 1.292, 1.154, 1.074],
        "front": 18,
        "rear": 42,
        "source": "Triumph Speed Triple 1050 service manual T3856080 (03.2005): primary 1.750 (60/105), 4th 1.292, 6th 1.074, final 2.333 (18/42); Triumph Speed Triple owner's handbook (German): gears 15/41, 19/37, 22/34, 24/31, 26/30, 27/29",
        "url": "https://manualmachine.com/triumph/speedtriple1050/7768977-service-manual/",
        "evidence": "two_sources",
        "note": "The service manual's OCR drops 1st, 2nd, 3rd and 5th; the handbook (manualslib.de 179218 p.111) supplies them and matches every value the service manual shows.",
    },
    {
        "bikes": [
            ("Hyosung", "GT650R", 2010),
        ],
        "primary": 2.088,
        "ratios": [2.462, 1.6, 1.318, 1.125, 0.962, 0.852],
        "front": 15,
        "rear": 44,
        "source": "Hyosung GT 650 service manual, service data (transmission and drive chain): primary 2.09 (71/34); gears 32/13, 32/20, 29/22, 27/24, 25/26, 23/27; final 2.93 (44/15). Hyosung GT650/GT650R EFI owner's manual: same gears and 2.93 final",
        "url": "https://manualslib.com/manual/1177055/Hyosung-Gt-650.html?page=196",
        "evidence": "two_sources",
        "note": "The primary and sprocket teeth are printed only in the earlier service manual; the EFI manual (manualslib 810064 p.99) prints identical gears, final and chain.",
    },
    {
        "bikes": [
            ("Aprilia", "RS250", 1995),
        ],
        "primary": 2.565,
        "ratios": [2.454, 1.625, 1.235, 1.045, 0.916, 0.84],
        "front": 14,
        "rear": 42,
        "source": "Aprilia RS 250 workshop manual (Spanish/English), technical data: primary 23/59 (2.565); gears 2.454, 1.625, 1.235, 1.045, 0.916, 0.840; secondary 14/42 (3.000); total 6.464",
        "url": "https://manualslib.es/manual/208033/Aprilia-Rs-250.html?page=18",
        "evidence": "oem_document",
        "note": "Suzuki-engined RS 250 (1995-2002); the manual is undated, so the 1998 facelift is not separately confirmed.",
    },
    {
        "bikes": [
            ("Triumph", "Tiger 900 Rally", 2020),
        ],
        "primary": 1.652,
        "ratios": [2.615, 1.857, 1.5, 1.286, 1.107, 0.967],
        "front": 16,
        "rear": 50,
        "source": "Triumph Tiger 900 Series owner's handbook (2020), Specifications, Tiger 900 Rally / Rally Pro: primary 76/46; gears 34/13, 39/21, 36/24, 27/21, 31/28, 29/30; final 50/16",
        "url": "https://www.manualslib.com/manual/1995278/Triumph-Tiger-900-Series.html?page=194",
        "evidence": "oem_document",
        "note": "Rally / Rally Pro figures only; not carried to the GT.",
    },
    # --- Batch 9 (2026-12-01 research waves 3-4, every figure re-read on its
    # cited page by an independent checker) ---
    {
        "bikes": [
            ("Harley-Davidson", "Sportster S", 2021),
        ],
        "primary": 1.8163,
        "ratios": [2.857, 2.111, 1.6365, 1.3199, 1.107, 0.9666],
        "drive": "belt",
        "front": 34,
        "rear": 80,
        "source": "Harley-Davidson MY2021 spec sheet 'RH1250S Sportster S', Drivetrain: primary drive gear 49/89 ratio; final drive belt 80/34 ratio; 6-speed; overall gear ratios 12.21 / 9.022 / 6.994 / 5.641 / 4.731 / 4.131. Second source: harley-davidson.com/eu Sportster S specs (same primary and overall ratios)",
        "url": "https://www.h-dmediakit.com/assets/documents/my21-spec/oukN61bPkHcK/sportster-s.pdf",
        "evidence": "two_sources",
        "note": "Belt final drive. H-D prints overall ratios; internal ratios are overall / (89/49 x 80/34 = 4.2737). The EU page confirms primary and overall ratios but not the final drive, which rests on the 2021 sheet alone.",
    },
    {
        "bikes": [
            ("Honda", "NSR250R SP", 1990),
        ],
        "primary": 2.36,
        "ratios": [2.846, 2.0, 1.578, 1.333, 1.19, 1.083],
        "front": 15,
        "rear": 40,
        "source": "Honda Motor Co. news release 1990-02-20, NSR250R SP (MC21) spec table: 6-speed, 2.846 / 2.000 / 1.578 / 1.333 / 1.190 / 1.083; reduction (primary/secondary) 2.360 / 2.666. Standard NSR250R release 1990-01-19 prints the same",
        "url": "https://global.honda/jp/news/1990/2900220n.html",
        "evidence": "two_sources",
        "note": "Japan-only model, so the Japanese release is the market document. Teeth not printed; 40/15 = 2.6667 reproduces the printed 2.666. Launch-year (1990) figures; 1991-1993 SP years not read.",
    },
    {
        "bikes": [
            ("Triumph", "Tiger 900 GT Pro (2024-2026)", 2024),
        ],
        "primary": 1.652,
        "ratios": [2.615, 1.857, 1.5, 1.286, 1.107, 0.967],
        "front": 16,
        "rear": 50,
        "source": "Triumph Tiger 900 GT / GT Pro / Rally Pro Owner's Handbook (2024), Specifications p.214, 'Tiger 900 GT and Tiger 900 GT Pro': primary 1.652:1 (76/46); gears 34/13, 39/21, 36/24, 27/21, 31/28, 29/30; final 3.125:1 (50/16)",
        "url": "https://www.manualslib.com/manual/3472913/Triumph-Tiger-900-Gt-2024.html?page=214",
        "evidence": "oem_document",
        "note": "2024 handbook for the 2024-on generation; 2025-2026 assumed unchanged.",
    },
    {
        "bikes": [
            ("Triumph", "Daytona 660", 2024),
        ],
        "primary": 1.854,
        "ratios": [2.3125, 1.857, 1.5, 1.286, 1.136, 1.043],
        "front": 15,
        "rear": 51,
        "source": "Triumph owner's handbook (Daytona 660 section), Specifications p.225: primary 1.854:1 (76/41); gears 37/16, 39/21, 36/24, 27/21, 25/22, 24/23; final 3.40:1 (51/15)",
        "url": "https://www.manualslib.com/manual/3936114/Triumph-Daytona-660-2023.html?page=225",
        "evidence": "oem_document",
        "note": "Ratios computed from the printed teeth (the page prints them to 2 decimals). ManualsLib's '2023' label is a listing title; the Daytona 660 launched for 2024.",
    },
    {
        "bikes": [
            ("Royal Enfield", "Classic 650", 2025),
        ],
        "primary": 2.051,
        "ratios": [2.615, 1.813, 1.429, 1.19, 1.04, 0.962],
        "front": 15,
        "rear": 42,
        "source": "Royal Enfield Classic 650 Twin Owner's Manual (UK English, Euro 5+), technical specifications: primary ratio 2.051:1; 6-speed 2.615 / 1.813 / 1.429 / 1.190 / 1.040 / 0.962; secondary ratio 2.800:1",
        "url": "https://www.royalenfield.com/content/dam/open-pdf/royal-enfield-classic-650-owners-manual-uk-english.pdf",
        "evidence": "oem_document",
        "note": "Teeth not printed; 15/42 reproduces the printed 2.800:1.",
    },
    # --- Batch 10 (2026-12-01 research wave 5, every figure re-read on its
    # cited page by an independent checker) ---
    {
        "bikes": [
            ("BMW", "M 1000 XR", 2024),
        ],
        "primary": 1.652,
        "ratios": [2.647, 2.091, 1.727, 1.5, 1.36, 1.261],
        "front": 17,
        "rear": 47,
        "source": "BMW Media information 10/2023 'The new BMW M 1000 XR', technical specifications: primary 1.652; gears 2.647 / 2.091 / 1.727 / 1.500 / 1.360 / 1.261; secondary 2.765, chain; body text: 'a sprocket with now 47 teeth'",
        "url": "https://motorsport-passion.com/wp-content/uploads/2024/05/The_new_BMW_M_1000_XR.pdf",
        "evidence": "oem_document",
        "note": "BMW's international launch press kit (copy hosted by a third party). Rear 47 printed in the text; front 17 inferred (47/17 = 2.7647 reproduces 2.765).",
    },
    {
        "bikes": [
            ("BMW", "R 1300 R (2025-2026)", 2025),
        ],
        "primary": 1.479,
        "ratios": [2.438, 1.714, 1.296, 1.059, 0.906, 0.794],
        "front": 0,
        "rear": 0,
        "final_ratio": 2.909,
        "source": "BMW Media information 4/2025 'The new BMW R 1300 R' (BMW Group PressClub Canada), technical data: primary 1.479; gears 2.438 / 1.714 / 1.296 / 1.059 / 0.906 / 0.794; secondary drive cardan, ratio 2.909",
        "url": "https://www.press.bmwgroup.com/canada/article/attachment/T0449530EN/630647",
        "evidence": "oem_document",
        "note": "Shaft drive: 2.909 is the printed secondary ratio.",
    },
    {
        "bikes": [
            ("BMW", "R 12 nineT", 2024),
        ],
        "primary": 1.737,
        "ratios": [2.375, 1.696, 1.296, 1.065, 0.939, 0.848],
        "front": 0,
        "rear": 0,
        "final_ratio": 2.91,
        "source": "BMW Group Americas newsroom 'The new 2024 BMW R 12 nineT and R 12', technical data: primary 1.737; gears 2.375 / 1.696 / 1.296 / 1.065 / 0.939 / 0.848; rear wheel drive universal shaft, ratio 2.910",
        "url": "https://newsroom.bmwgroup.com/americas/the-new-2024-bmw-r-12-ninet-and-r-12",
        "evidence": "oem_document",
        "note": "Shaft drive. The transmission rows are printed once for the R 12 and R 12 nineT (the catalog has no R 12 row). Same gearbox and bevel as the first-generation R nineT entry.",
    },
    {
        "bikes": [
            ("BSA", "Gold Star 650", 2022),
        ],
        "primary": 1.946,
        "ratios": [2.75, 1.75, 1.313, 1.045, 0.875],
        "front": 16,
        "rear": 47,
        "source": "BSA Gold Star owner's manual, export edition (German), Technische Spezifikationen: Primärübersetzung 1:1,946; Getriebe 1:2,75 / 1:1,75 / 1:1,313 / 1:1,045 / 1:0,875; Endübersetzung 1:2,938; Ritzel 16, Kettenrad 47",
        "url": "https://www.bsacompany.co.uk/wp-content/themes/grandprix/assets/img/BSA_Owners%20manual_Export_DE.pdf",
        "evidence": "oem_document",
        "note": "Export manual from BSA's UK site; it prints no model year, so 2022-on coverage rests on this being the only generation of the 652 cc Gold Star.",
    },
    {
        "bikes": [
            ("Bimota", "Tesi H2 (2021-2026)", 2021),
        ],
        "primary": 1.551,
        "ratios": [3.1875, 2.5263, 2.0455, 1.7273, 1.5238, 1.3478],
        "front": 18,
        "rear": 44,
        "source": "Bimota Tesi H2 owner's manual, specifications pp.21-22: primary 1.551 (76/49); final 2.444 (44/18); overall top gear 5.110; gears 51/16, 48/19, 45/22, 38/22, 32/21, 31/23",
        "url": "https://www.manualslib.com/manual/3017307/Bimota-Tesih2.html?page=21",
        "evidence": "oem_document",
        "note": "English edition with US-gallon units. Ratios computed from the printed teeth; 1.551 x 1.348 x 2.444 reproduces the printed 5.110.",
    },
    {
        "bikes": [
            ("CFMoto", "450NK", 2024),
        ],
        "primary": 2.088,
        "ratios": [2.929, 2.056, 1.579, 1.333, 1.154, 1.037],
        "front": 14,
        "rear": 41,
        "source": "CFMOTO 450NK owner's manual (US units), specifications p.16: primary reduction 2.088; final reduction 2.929; gears 2.929 / 2.056 / 1.579 / 1.333 / 1.154 / 1.037",
        "url": "https://www.manualslib.com/manual/3282779/Cf-Moto-450nk.html?page=16",
        "evidence": "oem_document",
        "note": "Teeth not printed; 41/14 reproduces 2.929. Decimal points garbled in the page text; values read in label order (strictly descending gears).",
    },
    {
        "bikes": [
            ("CFMoto", "450SR", 2022),
        ],
        "primary": 2.088,
        "ratios": [2.929, 2.056, 1.579, 1.333, 1.154, 1.037],
        "front": 14,
        "rear": 41,
        "source": "CFMOTO 450SR owner's manual, specifications p.14: primary reduction 2.088; final reduction 2.929; gears 2.929 / 2.056 / 1.579 / 1.333 / 1.154 / 1.037",
        "url": "https://www.manualslib.com/manual/3154763/Cf-Moto-450sr.html?page=14",
        "evidence": "oem_document",
        "note": "Teeth not printed; 41/14 reproduces 2.929. Read from its own manual, separately from the 450NK, which prints the same figures.",
    },
    {
        "bikes": [
            ("CFMoto", "300NK", 2024),
            ("CFMoto", "300SR", 2024),
        ],
        "primary": 2.8,
        "ratios": [3.333, 2.118, 1.571, 1.304, 1.115, 0.963],
        "front": 14,
        "rear": 41,
        "source": "CFMOTO 300NK owner's manual (Cf300-us) and 300SR owner's manual, specifications p.16 of each: primary reduction 2.800; final reduction 2.929; gears 3.333 / 2.118 / 1.571 / 1.304 / 1.115 / 0.963",
        "url": "https://manualslib.com/manual/2557170/Cf-Moto-300nk.html?page=16",
        "evidence": "oem_document",
        "note": "Each manual prints the same figures (300SR: https://www.manualslib.com/manual/3920831/Cf-Moto-300sr.html?page=16). Teeth not printed; 41/14 reproduces 2.929. Neither page prints a model year; same 292 cc generation assumed.",
    },
    {
        "bikes": [
            ("CFMoto", "800NK", 2023),
        ],
        "primary": 1.923,
        "ratios": [2.846, 2.0, 1.55, 1.273, 1.083, 0.957],
        "front": 16,
        "rear": 45,
        "source": "CFMOTO 800NK 2024 owner's manual (French edition), specifications p.191: primary reduction 1.923; final reduction 2.813; gears 2.846 / 2.000 / 1.550 / 1.273 / 1.083 / 0.957",
        "url": "https://manualslib.fr/manual/773592/Cf-Moto-800Nk-2024.html?page=191",
        "evidence": "oem_document",
        "note": "2024 manual of the same generation as the 2023 catalog row. Teeth not printed; 45/16 = 2.8125 reproduces 2.813.",
    },
    {
        "bikes": [
            ("CFMoto", "800MT Sport (2022-2026)", 2022),
        ],
        "primary": 1.923,
        "ratios": [2.846, 2.0, 1.55, 1.273, 1.083, 0.957],
        "front": 16,
        "rear": 45,
        "source": "CFMOTO 800MT owner's manual (North American edition), specifications p.17: primary reduction 1.923; final reduction 2.813; gears 2.846 / 2.000 / 1.550 / 1.273 / 1.083 / 0.957",
        "url": "https://www.manualslib.com/manual/3154679/Cf-Moto-800mt.html?page=17",
        "evidence": "oem_document",
        "note": "The manual says only '800MT'; the Sport shares the drivetrain. Teeth not printed; 45/16 = 2.8125 reproduces 2.813.",
    },
    # --- Batch 11 (2026-12-02 research wave 6, every figure re-read on its
    # cited page by an independent checker) ---
    {
        "bikes": [
            ("Ducati", "Hypermotard 950", 2019),
        ],
        "primary": 1.85,
        "ratios": [2.4667, 1.7647, 1.4, 1.1818, 1.0435, 0.9583],
        "front": 15,
        "rear": 43,
        "source": "Ducati USA Hypermotard 950 tech specs: primary 1.85:1; gears 37/15, 30/17, 28/20, 26/22, 24/23, 23/24; chain, front 15, rear 43",
        "url": "https://www.ducati.com/us/en/bikes/hypermotard/hypermotard-950/tech-specs",
        "evidence": "oem_document",
        "note": "Current (MY24) page of the 937 cc generation launched for 2019; no 2019-dated document read.",
    },
    {
        "bikes": [
            ("Ducati", "Monster 821", 2017),
        ],
        "primary": 1.85,
        "ratios": [2.4667, 1.7647, 1.4, 1.1818, 1.0435, 0.9583],
        "front": 15,
        "rear": 46,
        "source": "Ducati MY17 Monster range technical specification (EN), Monster 821 column: primary 1.85:1; gears 37/15, 30/17, 28/20, 26/22, 24/23, 23/24; chain, front 15, rear 46",
        "url": "https://www.moto4.ru/downloads/my17_ducati_monster_tech_spec_en.pdf",
        "evidence": "oem_document",
        "note": "Ducati sheet hosted by a dealer; MY17 from the file name. The 2018-2020 years of the generation were not read separately.",
    },
    {
        "bikes": [
            ("Ducati", "Scrambler Icon 800", 2015),
        ],
        "primary": 1.85,
        "ratios": [2.4615, 1.6667, 1.3333, 1.1304, 1.0, 0.9231],
        "front": 15,
        "rear": 46,
        "source": "Ducati MY19 Scrambler technical specification (media.ducati.com): primary 1.85:1; gears 32/13, 30/18, 28/21, 26/23, 22/22, 24/26; chain, front 15, rear 46. Ducati's MY15 Scrambler specification prints the same",
        "url": "https://media.ducati.com/dam/MY19%20Ducati%20Scrambler%20Tech%20Spec%20ENG_UC67331.pdf",
        "evidence": "two_sources",
        "note": "MY15 copy read at https://autoentusiastas.com.br/ae/wp-content/uploads/2015/01/MY15_Scrambler_tech_spec_EN.pdf (third-party host of Ducati's sheet).",
    },
    {
        "bikes": [
            ("Ducati", "Panigale V4", 2025),
        ],
        "primary": 1.8,
        "ratios": [2.4, 2.0, 1.7368, 1.5238, 1.3636, 1.2273],
        "front": 16,
        "rear": 41,
        "source": "2025 Ducati Panigale V4 / V4 S specification table (Ducati launch sheet as reproduced by MCNews): primary 1.80:1; gears 36/15, 34/17, 33/19, 32/21, 30/22, 27/22; chain 520, front 16, rear 41. Ducati Canada's MY27 page prints the same primary and gears and calls 16/41 the previous final drive",
        "url": "https://mcnews.com.au/?p=495885",
        "evidence": "two_sources",
        "note": "MY27 changes the final drive (Ducati's MY27 page: '17/42 vs the previous 16/41'), so 2027 needs its own row. MY26 assumed equal to MY25.",
    },
    {
        "bikes": [
            ("Ducati", "Hypermotard 698 Mono", 2024),
        ],
        "primary": 1.968,
        "ratios": [2.7692, 2.0588, 1.6, 1.3182, 1.1429, 1.04],
        "front": 15,
        "rear": 42,
        "source": "Ducati USA Hypermotard 698 Mono page, technical specifications: primary 1.968:1; gears 36/13, 35/17, 32/20, 29/22, 24/21, 26/25; chain 520, front 15, rear 42",
        "url": "https://www.ducati.com/us/en/bikes/motard/hypermotard-698-mono",
        "evidence": "oem_document",
        "note": "Standard and RVE share the figures.",
    },
    {
        "bikes": [
            ("Ducati", "Streetfighter V2", 2022),
        ],
        "primary": 1.77,
        "ratios": [2.4667, 1.875, 1.5, 1.25, 1.0909, 0.9583],
        "front": 15,
        "rear": 45,
        "source": "Ducati Streetfighter V2 catalogue (English, December 2021), technical data: primary 1.77:1; gears 37/15, 30/16, 27/18, 25/20, 24/22, 23/24; chain, front 15, rear 45; 955 cc",
        "url": "https://ducatipolska.pl/plik/cf8bd6d5404843bb4b6ed0f4928a78b0.pdf",
        "evidence": "oem_document",
        "note": "Covers the 955 cc bikes (2022-2024). The 2025 Streetfighter V2 is the new 890 cc generation and is not covered; the catalog row runs to 2025.",
    },
    {
        "bikes": [
            ("Ducati", "Multistrada V2 S", 2022),
        ],
        "primary": 1.84,
        "ratios": [2.4667, 1.7647, 1.4, 1.1818, 1.0435, 0.9583],
        "front": 15,
        "rear": 43,
        "source": "Ducati Multistrada V2 / V2 S catalogue (English, November 2021), technical data: primary 1.84:1; gears 37/15, 30/17, 28/20, 26/22, 24/23, 23/24; chain, front 15, rear 43; 937 cc",
        "url": "https://ducatipolska.pl/plik/1691856f53e8429d66854d84870cd5a6.pdf",
        "evidence": "oem_document",
        "note": "Covers the 937 cc bikes (2022-2024). The 2025-on Multistrada V2 S is the new 890 cc generation and is not covered; the catalog row runs to 2026.",
    },
    {
        "bikes": [
            ("Ducati", "Panigale V2 (2025-2026)", 2025),
        ],
        "primary": 1.84,
        "ratios": [2.7143, 2.0, 1.6, 1.3182, 1.1429, 1.04],
        "front": 15,
        "rear": 42,
        "source": "Ducati Panigale V2 MY25 page (ducati.com India), technical specifications: primary 1.84:1; gears 38/14, 34/17, 32/20, 29/22, 24/21, 26/25; chain 520, front 15, rear 42",
        "url": "https://www.ducati.com/in/en/bikes/panigale/panigale-v2-2025",
        "evidence": "oem_document",
        "note": "890 cc generation; V2 and V2 S share the figures. Ducati's global spec page for the Indian market (export, not domestic).",
    },
    {
        "bikes": [
            ("EBR", "1190RX (2014-2016)", 2014),
        ],
        "primary": 1.8056,
        "ratios": [2.462, 1.75, 1.381, 1.174, 1.042, 0.96],
        "front": 16,
        "rear": 41,
        "source": "EBR 2014 1190 RX/SX owner's manual, specifications p.29: sprocket teeth engine 36, clutch 65, front 16, rear 41; gear ratios 2.462 / 1.750 / 1.381 / 1.174 / 1.042 / .960",
        "url": "https://www.manualslib.com/manual/827607/Ebr-1190-Sx.html?page=29",
        "evidence": "oem_document",
        "note": "US owner's manual covering the RX and SX. Primary from the printed teeth (65/36).",
    },
    {
        "bikes": [
            ("Harley-Davidson", "Iron 883 (2016-2022)", 2016),
        ],
        "primary": 1.6765,
        "ratios": [2.6482, 1.8916, 1.407, 1.1661, 1.0],
        "drive": "belt",
        "front": 29,
        "rear": 68,
        "source": "Harley-Davidson MY2021 spec sheet '2021 XL 883N Iron 883': primary chain 34/57; final belt 29/68; 5-speed; overall ratios 10.41 / 7.436 / 5.531 / 4.584 / 3.931",
        "url": "https://www.h-dmediakit.com/assets/documents/my21-spec/7q2RV2pyM7a7bDmM/iron-883.pdf",
        "evidence": "oem_document",
        "note": "Belt final drive. Internal ratios are overall / (57/34 x 68/29 = 3.9310); 5th is direct. MY2021 sheet of the 2016-2022 generation; earlier years not read.",
    },
    {
        "bikes": [
            ("Harley-Davidson", "Forty-Eight (2016-2022)", 2016),
        ],
        "primary": 1.5,
        "ratios": [2.6484, 1.8915, 1.4068, 1.1663, 1.0],
        "drive": "belt",
        "front": 29,
        "rear": 68,
        "source": "Harley-Davidson MY2021 spec sheet '2021 XL 1200X Forty-Eight': primary chain 38/57; final belt 29/68; 5-speed; overall ratios 9.315 / 6.653 / 4.948 / 4.102 / 3.517",
        "url": "https://www.h-dmediakit.com/assets/documents/my21-spec/7q2RV2pyM7a7bDmM/forty-eight.pdf",
        "evidence": "oem_document",
        "note": "Belt final drive. Internal ratios are overall / (57/38 x 68/29 = 3.5172); 5th is direct. Same gearbox as the Iron 883 with a taller primary. MY2021 sheet; earlier years not read.",
    },
    {
        "bikes": [
            ("Hero", "Karizma R", 2003),
        ],
        "primary": 3.0909,
        "ratios": [2.7692, 1.7222, 1.2632, 1.0, 0.8148],
        "front": 13,
        "rear": 40,
        "source": "Hero Karizma owner's manual, specifications p.6: primary 3.0909 (68/22); final 3.0769 (40/13); gears 36/13, 31/18, 24/19, 22/22, 22/27",
        "url": "https://www.manualslib.com/manual/2319916/Hero-Karizma.html?page=6",
        "evidence": "oem_document",
        "note": "Indian model, Indian manual. The manual is the later facelifted Karizma (tubeless 18-inch tyres, LED tail lamp) with the same 223 cc engine; the 2003 launch manual was not read.",
    },
    {
        "bikes": [
            ("Hero", "Glamour 125", 2020),
        ],
        "primary": 3.35,
        "ratios": [3.1667, 1.8333, 1.2727, 1.04, 0.9231],
        "front": 14,
        "rear": 45,
        "source": "Hero MotoCorp Glamour owner's manuals (Programmed FI, March 2020; Glamour, July 2024), vehicle specification: 5-speed; 3.214 (45/14), 3.35 (67/20), 3.17 (38/12), 1.83 (33/18), 1.272 (28/22), 1.04 (26/25), 0.923 (24/26)",
        "url": "https://www.heromotocorp.com/content/dam/hero-aem-website/in/service-owner-manual/Glamour_FI_(Mar_2020).pdf",
        "evidence": "two_sources",
        "note": "Indian model. The extracted table lost its labels; primary 67/20 and final 45/14 follow the labelled Xtreme 125R manual of the same Hero 125 cc engine family, which prints primary 3.35 (67/20) and final 3.214 (45/14). The catalog's 4-speed gearbox is corrected to the manual's 5 speeds. 2024 manual: https://heromotocorp.com/content/dam/hero-aem-website/in/service-owner-manual/Glamour_Jul_2024.pdf",
    },
    {
        "bikes": [
            ("Hero", "Xtreme 125R", 2024),
        ],
        "primary": 3.35,
        "ratios": [3.4545, 1.9412, 1.3182, 1.04, 0.9231],
        "front": 14,
        "rear": 45,
        "source": "Hero MotoCorp Xtreme 125R owner's manual (February 2024), specifications: primary 3.35 (67/20); 5-speed 38/11, 33/17, 29/22, 26/25, 24/26; final 3.214 (45/14)",
        "url": "https://heromotocorp.com/content/dam/hero-aem-website/in/service-owner-manual/Xtreme-125R-Feb-2024.pdf",
        "evidence": "oem_document",
        "note": "Indian model, Indian manual.",
    },
    {
        "bikes": [
            ("Honda", "RC213V-S", 2015),
        ],
        "primary": 1.933,
        "ratios": [2.125, 1.647, 1.368, 1.217, 1.1, 1.032],
        "front": 17,
        "rear": 42,
        "source": "Honda Motor Co. news release 2015-06-11, RC213V-S specification tables for Europe, France, Japan, the US and Australia: 6-speed 2.125 / 1.647 / 1.368 / 1.217 / 1.100 / 1.032; reduction (primary/secondary) 1.933 / 2.471",
        "url": "https://global.honda/jp/news/2015/2150611-rc213v-s.html",
        "evidence": "oem_document",
        "note": "Every market table prints the same gearbox. Teeth not printed; 42/17 = 2.4706 reproduces 2.471. Road gearing, not the sports kit.",
    },
    {
        "bikes": [
            ("Honda", "XL750 Transalp", 2023),
        ],
        "primary": 1.777,
        "ratios": [3.0, 2.187, 1.65, 1.32, 1.096, 0.939],
        "front": 16,
        "rear": 45,
        "source": "Honda Motor Co. news release 2023-03-16, XL750 Transalp (RD16): 6-speed 3.000 / 2.187 / 1.650 / 1.320 / 1.096 / 0.939; reduction 1.777 / 2.812. Honda's English Transalp (XL750) owner's manual prints the same; American Honda's 2024 specifications print 16T/45T",
        "url": "https://global.honda/jp/news/2023/2230316-xl750.html",
        "evidence": "two_sources",
        "note": "Export owner's manual read on manualslib (Specifications p.186); its model year is not printed.",
    },
    {
        "bikes": [
            ("Honda", "CB1000 Hornet", 2025),
            ("Honda", "CB1000 Hornet SP (2025-2026)", 2025),
        ],
        "primary": 1.717,
        "ratios": [2.285, 1.777, 1.5, 1.333, 1.137, 0.967],
        "front": 15,
        "rear": 45,
        "source": "Honda Motor Co. news release 2024-12-12, CB1000 Hornet / Hornet SP (SC86): 6-speed 2.285 / 1.777 / 1.500 / 1.333 / 1.137 / 0.967; reduction 1.717 / 3.000. Honda Motor Europe CB1000/SP owner's manual prints the same with 15T/45T; American Honda's 2025 Hornet SP specifications print 15T/45T",
        "url": "https://global.honda/jp/news/2024/2241212-cb1000.html",
        "evidence": "two_sources",
        "note": "One set of transmission figures for the standard and SP. European owner's manual: webom.hondamotopub.com (MLL250).",
    },
    {
        "bikes": [
            ("Honda", "CL500", 2023),
        ],
        "primary": 2.029,
        "ratios": [3.285, 2.105, 1.6, 1.3, 1.15, 1.043],
        "front": 15,
        "rear": 41,
        "source": "Honda Motor Co. news release 2023-03-23, CL500 (PC68): 6-speed 3.285 / 2.105 / 1.600 / 1.300 / 1.150 / 1.043; reduction 2.029 / 2.733. Honda's European CL500 owner's manual prints the same with 15T/41T",
        "url": "https://global.honda/content/dam/site/global-jp/news/cq_img/2023-new/03/2230323-cl500_link.pdf",
        "evidence": "two_sources",
        "note": "European manual (CL500A, 26YM) read on honda-moto.ro; a later year of the same generation.",
    },
    {
        "bikes": [
            ("Honda", "Monkey 125", 2022),
        ],
        "primary": 3.04,
        "ratios": [2.846, 1.777, 1.315, 1.034, 0.843],
        "front": 14,
        "rear": 37,
        "source": "American Honda 2024 Monkey owner's manual: 5-speed 2.846 / 1.777 / 1.315 / 1.034 / 0.843; reduction 3.040 / 2.642; sprockets 14T / 37T. Honda Japan's 2021-09-16 release of the 5-speed Monkey 125 prints the same ratios",
        "url": "https://global.honda/jp/news/2021/2210916-monkey125.html",
        "evidence": "two_sources",
        "note": "American Honda's 2022 Monkey specifications print 5 speeds and 14T/37T.",
    },
]


def _key(manufacturer: str, model_name: str, year_from: int | None) -> tuple:
    return (manufacturer.strip().lower(), model_name.strip().lower(), year_from)


_INDEX: dict[tuple, dict] = {}
for _entry in SOURCED_GEARING:
    for _mfr, _model, _year in _entry["bikes"]:
        _k = _key(_mfr, _model, _year)
        if _k in _INDEX:
            raise ValueError(f"sourced gearing: duplicate catalog key {_k}")
        _INDEX[_k] = _entry


def sourced_gearing_for(
    manufacturer: str, model_name: str, year_from: int | None
) -> dict | None:
    """The sourced-gearing entry for this exact catalog bike, or None."""
    return _INDEX.get(_key(manufacturer, model_name, year_from))
