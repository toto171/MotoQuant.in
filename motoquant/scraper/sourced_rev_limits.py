"""
MotoQuant — sourced rev limits
==============================
The rpm a catalog engine can be revved to, read from a manufacturer
document or a magazine test of that bike, for bikes whose derived redline
was wrong.

Without an entry the importer derives the redline from the rated
peak-power rpm and a factor per engine class (``importer._build_engine_
from_spec``: 1.10 for big four-strokes, 1.22 or 1.30 for big cruisers).
That factor is a class average. Big-bore road and cruiser engines spread
far around it: the Bandit 1250 makes its rated power at 7,500 rpm and
revs to 9,500 (factor 1.27), the V-Rod Muscle peaks at 8,250 and stops at
9,000 (1.09, the class factor gave it 10,065). The redline sets where the
synthetic torque curve ends, where the simulated rider shifts and where
the rev limiter cuts, so a wrong one moves the trap speed of a quarter
mile by several km/h. See reports/rev_limits_2026_12.md.

An entry here REPLACES the derived redline for the catalog bikes it lists.
Bikes are matched on the exact catalog key ``(manufacturer, model_name,
year_from)``, never on a substring, so an entry cannot leak onto a sibling
model.

Fields
------
bikes    list of (manufacturer, model_name, year_from) catalog keys
rpm      the engine's rev limit in the sim: the rev limiter (fuel or
         ignition cut) where the source prints one, else the printed
         redline, red-zone start or maximum engine speed
kind     what the source prints: "rev_limiter", "redline", "red_zone",
         "max_engine_speed" (an owner's manual "never exceed" figure) or
         "revs_to" (a press kit's "it revs to")
source   the document the figure was read from
url      where it was read
quote    the sentence that carries the figure, as printed
evidence "two_sources"  — two independent documents print the figure
         "oem_document" — one manufacturer document
         "magazine"     — one magazine test of that bike
note     caveats (optional)

Every figure was read three times: once when found, once blind by a
second reader given only the url and the model, and once more to record
the quote. A figure goes in only if it is above the catalog's rated
peak-power rpm; ``HELD`` lists what was found and not used, with the
reason. Checked by tests/test_sourced_rev_limits.py.
"""

from __future__ import annotations

SOURCED_REV_LIMITS: list[dict] = [
    {
        "bikes": [("Suzuki", "GSF1250 Bandit", 2007)],
        "rpm": 9500,
        "kind": "max_engine_speed",
        "source": "Suzuki GSF1250/S/A/SA owner's manual (2007 model), break-in; second source Rider Magazine 2007 Bandit 1250S road test",
        "url": "https://www.manualmachine.com/suzuki/gsf1250bandit/7075612-user-manual/",
        "quote": "However, do not exceed 9 500 r/ min at any time.",
        "second_url": "https://ridermagazine.com/2007/07/03/2007-suzuki-bandit-1250s-road-test/",
        "second_quote": "Acceleration is sprightly and smooth, right up to the bike's 9,500-rpm redline",
        "evidence": "two_sources",
    },
    {
        "bikes": [("Honda", "CB1100", 2013)],
        "rpm": 8500,
        "kind": "revs_to",
        "source": "Honda Motor Europe, CB1100 press pack",
        "url": "https://hondanews.eu/eu/en/motorcycles/media/pressreleases/34713/cb1100-press-pack",
        "quote": "It revs to 8,500rpm and features a compression ratio of 9.5:1.",
        "evidence": "oem_document",
    },
    {
        "bikes": [("BMW", "K1300S", 2008)],
        "rpm": 11000,
        "kind": "max_engine_speed",
        "source": "BMW Motorrad K 1300 S rider's manual, Technical data (engine)",
        "url": "https://www.manualsdir.com/manuals/51612/bmw-motorrad-k1300s.html?page=143",
        "quote": "Maximum engine speed: max 11000 min-1",
        "evidence": "oem_document",
    },
    {
        "bikes": [("Kawasaki", "Ninja ZX-12R (2000-2006)", 2000)],
        "rpm": 12200,
        "kind": "rev_limiter",
        "source": "Cycle World, June 2000, Kawasaki ZX-12R road test",
        "url": "https://issues.cycleworld.com/article/2000/6/1/zx-12r",
        "quote": "as does the 11,500-rpm redline (electronic cutout occurs at 12,200).",
        "evidence": "magazine",
        "note": "Tachometer redline 11,500; the sim's redline is where the limiter cuts, so the printed cutout is used.",
    },
    {
        "bikes": [("Kawasaki", "ZRX1200R (2001-2008)", 2001)],
        "rpm": 10500,
        "kind": "redline",
        "source": "Motorcycle.com, 2001 Kawasaki ZRX1200S first ride",
        "url": "https://www.motorcycle.com/manufacturer/2001-kawasaki-zrx1200s-15106.html",
        "quote": "The surge of power keeps building all the way to the redline at 10,500 rpm.",
        "evidence": "magazine",
        "note": "Read on the half-faired ZRX1200S; it shares the ZRX1200R engine.",
    },
    {
        "bikes": [("Yamaha", "VMAX 1700", 2009)],
        "rpm": 9500,
        "kind": "red_zone",
        "source": "Yamaha 2009 VMAX owner's manual, tachometer",
        "url": "https://www.manualowl.com/am/Yamaha%20Motorsports/2009-VMAX/Manual/11040?page=20",
        "quote": "Red zone: 9500 r/min and above",
        "evidence": "oem_document",
    },
    {
        "bikes": [("Triumph", "Rocket 3 R", 2020)],
        "rpm": 7000,
        "kind": "redline",
        "source": "Triumph media kit, 2020 Rocket 3 R and Rocket 3 GT",
        "url": "https://triumph-mediakits.com/en/all-motorcycles/rocket-3/2020-rocket-3-r-and-rocket-3-gt.html",
        "quote": "all the way up to a higher red line of 7,000rpm",
        "evidence": "oem_document",
    },
    {
        "bikes": [("Harley-Davidson", "VRSCA V-Rod", 2002)],
        "rpm": 9000,
        "kind": "rev_limiter",
        "source": "Cycle World, November 2001, Harley-Davidson V-Rod road test",
        "url": "https://issues.cycleworld.com/article/2001/11/1/harley-davidson-v-rod",
        "quote": "zinging toward the 9000-rpm redline, ... at which point the rev-limiter kicks in.",
        "evidence": "magazine",
    },
    {
        "bikes": [("Harley-Davidson", "V-Rod Muscle", 2009)],
        "rpm": 9000,
        "kind": "redline",
        "source": "RevZilla Common Tread, Harley-Davidson V-Rod Muscle review",
        "url": "https://www.revzilla.com/common-tread/harley-davidson-v-rod-muscle-review",
        "quote": "Sky-high compression, dual overhead cams, liquid cooling, fuel injection, and a 9,000 rpm redline",
        "evidence": "magazine",
        "note": "Same Revolution engine family as the 2002 VRSCA, whose 9,000 rpm limiter Cycle World printed.",
    },
    {
        "bikes": [("Harley-Davidson", "Sportster S", 2021)],
        "rpm": 9500,
        "kind": "rev_limiter",
        "source": "RideApart, 2021 Harley-Davidson Sportster S review",
        "url": "https://www.rideapart.com/reviews/521922/2021-harley-sportster-s-review/",
        "quote": "power is accessible all the way up to the 9,500-rpm rev limit.",
        "evidence": "magazine",
    },
    {
        "bikes": [("Harley-Davidson", "Nightster", 2022)],
        "rpm": 8500,
        "kind": "redline",
        "source": "Cycle World, 2022 Harley-Davidson Nightster dyno test",
        "url": "https://www.cycleworld.com/story/bikes/harley-davidson-nightster-dyno-test-2022/",
        "quote": "It's quick revving too, hitting its 8,500 rpm redline shortly after peak power.",
        "evidence": "magazine",
    },
    {
        "bikes": [("Indian", "Scout", 2015)],
        "rpm": 9000,
        "kind": "redline",
        "source": "Cycle World, November 2014, Indian Scout ('Revival of the fittest')",
        "url": "https://issues.cycleworld.com/article/2014/11/1/revival-of-the-fittest",
        "quote": "It's a semi-dry sump design with a 9,000-rpm redline.",
        "evidence": "magazine",
    },
    # Yamaha's 890 cc CP3 triple (Dec 2026, reports/rev_limits_2026_12.md,
    # "Yamaha's 890 cc triple"). The class factor 1.10 put every 890 at
    # 11,000 rpm; each owner's manual starts the red zone at 10,600 (2021-23
    # bikes) or 10,500 (the 2024 engine), 1.05-1.06 x the rated 10,000.
    {
        "bikes": [("Yamaha", "MT-09", 2021)],
        "rpm": 10600,
        "kind": "red_zone",
        "source": "Yamaha MTN890 (MT-09) owner's manual, Yamaha Motor Europe, 1st edition August 2020 (B7N-28199-E0), Tachometer",
        "url": "https://cdn2.yamaha-motor.eu/prod/owner-manuals/Motorcycles/PB7N28199E0E.PDF",
        "quote": "Red zone: 10600 r/min and above",
        "evidence": "oem_document",
        "note": "The manual covers the MTN890 only, not the MT-09 SP (see HELD).",
    },
    {
        "bikes": [("Yamaha", "XSR900", 2022)],
        "rpm": 10600,
        "kind": "red_zone",
        "source": "Yamaha MTM890N (XSR900) owner's manual, 1st edition December 2021 (BEA-28199-20), Australian edition, Tachometer",
        "url": "https://www.yamahacity.com.au/pub/4a02c700/editor-uploaded-file/BEA-28199-20.pdf",
        "quote": "Red zone: 10600 r/min and above",
        "evidence": "oem_document",
    },
    {
        "bikes": [("Yamaha", "Tracer 9 GT", 2021)],
        "rpm": 10600,
        "kind": "red_zone",
        "source": "Yamaha MTT890D (Tracer 9 GT) Bedienungsanleitung, Yamaha Motor Europe, 1. Auflage November 2020, Drehzahlmesser",
        "url": "https://cdn2.yamaha-motor.eu/prod/owner-manuals/Motorcycles/PBAP28199G0G_1.PDF",
        "quote": "Roter Bereich: 10600 U/min und darüber",
        "evidence": "oem_document",
        "note": "Read on the 2021 bike, the catalog entry's first year. The Tracer 9 GT+ manual of January 2023 (MTT890D-K) prints 10,500 (see HELD), so later years may carry the 2024 figure.",
    },
    {
        "bikes": [("Yamaha", "XSR900 GP", 2024)],
        "rpm": 10500,
        "kind": "red_zone",
        "source": "Yamaha MTM890D (XSR900 GP) owner's manual, Yamaha Motor Europe, 1st edition December 2023 (BMG-28199-E0), Tachometer",
        "url": "https://cdn2.yamaha-motor.eu/prod/owner-manuals/Motorcycles/PBMG28199E0E_1.pdf",
        "quote": "Red zone: 10500 r/min and above",
        "evidence": "oem_document",
    },
    # Indonesian and Indian 150 cc singles (commuter diagnosis, Dec 2026,
    # reports/commuter_bias_2026_12.md). The class factor 1.30 gave these
    # engines 11,050-11,700 rpm; the limiters measured on a chassis dyno sit
    # 1.14-1.18 x the rated peak-power rpm. Otomotif prints "." as the
    # thousands separator.
    {
        "bikes": [("Honda", "Sonic 150R (Indonesia)", 2015)],
        "rpm": 10300,
        "kind": "rev_limiter",
        "source": "Otomotif, 30 June 2016, dyno comparison of the Sonic 150R, CB150R, CBR150R and Supra GTR 150 (Dynojet 250i, Sportisi Motorsport, RON 92)",
        "url": "https://otomotifnet.gridoto.com/read/231127235/komparasi-dyno-sonic-150r-cb150r-cbr150r-dan-supra-gtr-150-beda-karakter",
        "quote": "Limiter berada di 10.300 rpm.",
        "evidence": "magazine",
        "note": "Same run: 14.18 dk at the wheel at 8,600 rpm.",
    },
    {
        "bikes": [("Honda", "Supra GTR 150 (Indonesia)", 2018)],
        "rpm": 10300,
        "kind": "rev_limiter",
        "source": "Otomotif, 30 June 2016, dyno comparison of the Sonic 150R, CB150R, CBR150R and Supra GTR 150 (Dynojet 250i, Sportisi Motorsport, RON 92)",
        "url": "https://otomotifnet.gridoto.com/read/231127235/komparasi-dyno-sonic-150r-cb150r-cbr150r-dan-supra-gtr-150-beda-karakter",
        "quote": "Limiter sama dengan Sonic di 10.300 rpm.",
        "evidence": "magazine",
        "note": "Read on the 2016 launch bike (FS150FG), the machine the catalog's 2018 entry is built from (gearing from the same year's parts catalogue). Same run: 14.41 dk at 8,600 rpm, the wheel power already held as the Otomotif test row's condition.",
    },
    {
        "bikes": [("Honda", "CBR150R (Indonesia)", 2021)],
        "rpm": 10600,
        "kind": "rev_limiter",
        "source": "Otomotif, 31 January 2021, All New Honda CBR150R on the Dynojet 250i at Sportisi Motorsport",
        "url": "https://otomotifnet.gridoto.com/read/232535641/all-new-honda-cbr150r-dites-dyno-ternyata-tenaga-on-wheel-segini",
        "quote": "Satu lagi yang terungkap adalah limiter, yang berada di kisaran 10.600 rpm.",
        "evidence": "magazine",
        "note": "Printed as 'about' (kisaran) 10,600. Same run: 15.10 dk at 9,040 rpm. The previous generation read 10,800 on the same dyno in 2016.",
    },
    {
        "bikes": [("Yamaha", "YZF-R15 V2", 2011)],
        "rpm": 10000,
        "kind": "rev_limiter",
        "source": "Autocar India (Rishad Cooper), Yamaha R15 version 2.0 review, carried by Motorcycle.com on 1 April 2012",
        "url": "https://www.motorcycle.com/manufacturer/yamaha/2012-yamaha-yzfr15-review-91164.htm",
        "quote": "The bike revs cleanly to its 10,000-rpm limiter.",
        "evidence": "magazine",
    },
]

# Found and not used.
HELD: list[dict] = [
    {
        "bike": ("Suzuki", "B-King", 2008),
        "found": "Cycle World 2/2008: an '11,000-rpm rev range' and a gear-dependent limiter (9,300 rpm in fifth, 8,600 in sixth)",
        "why": "No single rev limit: the phrase may describe the tachometer, and the sim has one limiter for every gear.",
    },
    {
        "bike": ("Yamaha", "VMAX 1200 (1985-2007)", 1985),
        "found": "2002 US owner's manual, red zone 8,500 r/min (manualowl, 2002-VMAX page 24)",
        "why": "Below the catalog's rated peak-power rpm (9,000): the manual and the catalog rating disagree, so neither is changed.",
    },
    {
        "bike": ("Yamaha", "MT-09 SP", 2021),
        "found": "Its own US owner's manual (MT09SPM/MT09SPMC, 1st edition October 2020) is on manuals.online, but the page carrying the tachometer did not load; manualshive's copy is behind bot protection",
        "why": "The MT-09 manual that prints 10,600 covers the MTN890 only, and an entry is not carried to a sibling model without its own document.",
    },
    {
        "bike": ("Yamaha", "MT-09 Y-AMT (2024-2026)", 2024),
        "found": "2024 MT-09 owner's manual, MTN890R, 1st edition December 2023 (BME-28199-20, yamahacity.com.au): 'Red zone: 10500 r/min and above'; Common Tread's 2024 MT-09 first ride: 'its 10,500-rpm redline'",
        "why": "Both are the manual-gearbox MT-09; the Y-AMT's own manual was not found.",
    },
    {
        "bike": ("Yamaha", "YZF-R9", 2025),
        "found": "No owner's manual readable from this environment (the copies found are on manualslib, which refuses direct requests)",
        "why": "No document for this bike.",
    },
    {
        "bike": ("Honda", "CB150R StreetFire (Indonesia)", 2017),
        "found": "Otomotif 30 June 2016 dyno comparison (231127235): 'Limiter sama mentok di 10.800 rpm' on the 2015-generation All New CB150R",
        "why": "The catalog entry runs 2017-2024 and is scored on Otomotif's 2021 test of the facelifted bike, whose limiter is not printed.",
    },
    {
        "bike": ("Yamaha", "YZF-R15 V3", 2018),
        "found": "Otomotif 14 March 2017 dyno comparison (231139701): 'Limiter ada di 11.200 rpm' on the Indonesian All New R15",
        "why": "Read on the Indonesian-market bike; the catalog entry is the Indian 2018 V3. Not applied to a sibling market without its own source.",
    },
]


def _key(manufacturer: str, model_name: str, year_from: int | None) -> tuple:
    return (manufacturer.strip().lower(), model_name.strip().lower(), year_from)


_INDEX: dict[tuple, dict] = {}
for _entry in SOURCED_REV_LIMITS:
    for _mfr, _model, _year in _entry["bikes"]:
        _k = _key(_mfr, _model, _year)
        if _k in _INDEX:
            raise ValueError(f"sourced rev limits: duplicate catalog key {_k}")
        _INDEX[_k] = _entry


def sourced_rev_limit_for(
    manufacturer: str, model_name: str, year_from: int | None
) -> int | None:
    """The sourced rev limit (rpm) for this exact catalog bike, or None."""
    entry = _INDEX.get(_key(manufacturer, model_name, year_from))
    return None if entry is None else int(entry["rpm"])
