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
        "source": "Hero Xtreme 160R Programmed FI owner's manual; Hunk 160R manuals (2V engine)",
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
