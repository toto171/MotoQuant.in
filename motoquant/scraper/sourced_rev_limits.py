"""
MotoQuant — sourced rev limits
==============================
The rpm a catalog engine can be revved to, read from a manufacturer
document or a magazine test of that bike, for bikes whose derived redline
was wrong.

Without an entry the importer derives the redline from the rated
peak-power rpm and a factor per engine class (``importer._build_engine_
from_spec``: 1.10 for big four-strokes, 1.22 or 1.30 for big cruisers,
1.15 and 1.08 for singles and twins under 500 and 700 cc, the last two
calibrated on the entries below).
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
    # 2026-12-15 survey of 150-700 cc singles and twins (the figures that
    # recalibrated importer.SMALL_4T_REDLINE_FACTOR / MID_TWIN_REDLINE_FACTOR;
    # reports/rev_limits_small_bikes_2026_12.md). Each read blind a second time.
    {
        "bikes": [("Honda", "CBR250RR (Indonesia)", 2017)],
        "rpm": 14100,
        "kind": "rev_limiter",
        "source": "Otomotif (Indonesia), dyno test of the All New CBR250RR, 19 November 2016 (Dynojet 250i, Sportisi Motorsport)",
        "url": "https://otomotifnet.gridoto.com/read/231133980/hasil-dyno-cbr250rr-versi-otomotif-edan-tembus-31-dk-",
        "quote": "di mesin dyno asal Amerika ini tercatat 14.100 rpm.",
        "evidence": "magazine",
        "note": "The limiter read at wide-open throttle on the dyno ('ternyata enggak 14.000 rpm'); peak power on the same runs at 12,800-13,300 rpm.",
    },
    {
        "bikes": [("Kawasaki", "Ninja RR Mono 250 (Indonesia)", 2014)],
        "rpm": 10500,
        "kind": "rev_limiter",
        "source": "Otomotif (Indonesia), Ninja RR Mono test ride, 16 February 2014",
        "url": "https://otomotifnet.gridoto.com/read/231043302/test-ride-kawasaki-ninja-rr-mono-dimanja-akselerasi",
        "quote": "jangan sampai kebablasan karena limiter di set di 10.500 rpm.",
        "evidence": "magazine",
    },
    {
        "bikes": [("Yamaha", "YZF-R25 (Indonesia)", 2014)],
        "rpm": 14000,
        "kind": "red_zone",
        "source": "Yamaha YZF-R25 owner's manual, 1st edition March 2015 (Yamaha Motor Malaysia download)",
        "url": "https://www.yamaha-motor.com.my/wp-content/uploads/2019/01/2YD-R25-EN.pdf",
        "quote": "Red zone: 14000 r/min and above",
        "evidence": "oem_document",
    },
    {
        "bikes": [("Yamaha", "Y15ZR (Malaysia)", 2015)],
        "rpm": 10000,
        "kind": "red_zone",
        "source": "Yamaha T150 (Y15ZR) owner's manual B17-F8199-30, 1st edition July 2015",
        "url": "https://www.yamaha-motor.com.my/wp-content/uploads/2019/01/B17-Y15ZR-FULL.pdf",
        "quote": "Red zone: 10000 r/min and above",
        "evidence": "oem_document",
    },
    {
        "bikes": [("Yamaha", "MT-07", 2018)],
        "rpm": 10000,
        "kind": "red_zone",
        "source": "Yamaha MT-07 owner's manual B7S-F8199-30, 1st edition November 2017 (Malaysia); second source MT-07 owner's manual 1WS-28199-E2, 1st edition September 2014 (Europe)",
        "url": "https://www.yamaha-motor.com.my/wp-content/uploads/2019/01/B7S-MT07-EN.pdf",
        "quote": "Red zone: 10000 r/min and above",
        "second_url": "https://cdn.yamaha-motor.eu/owner-manuals/Motorcycles/P1WS28199E2E.PDF",
        "second_quote": "Red zone: 10000 r/min and above",
        "evidence": "two_sources",
    },
    {
        "bikes": [("Yamaha", "Tenere 700", 2019)],
        "rpm": 9400,
        "kind": "red_zone",
        "source": "Yamaha Tenere 700 owner's manual BAG-F8199-E0, 1st edition April 2022 (Europe); second source BYC-F8199-30, 1st edition January 2024 (Malaysia)",
        "url": "https://cdn2.yamaha-motor.eu/prod/owner-manuals/Motorcycles/BAG-F8199-E0.pdf",
        "quote": "Red zone: 9400 r/min and above",
        "second_url": "https://www.yamaha-motor.com.my/wp-content/uploads/2020/11/BYC_T700_EN.pdf",
        "second_quote": "Red zone: 9400 r/min and above",
        "evidence": "two_sources",
        "note": "No 2019 manual was read; the 2022 and 2024 manuals agree and the engine is unchanged over the catalog's 2019-2026 entry.",
    },
    {
        "bikes": [("KTM", "Duke 390", 2017)],
        "rpm": 10400,
        "kind": "rev_limiter",
        "source": "Otomotif (Indonesia), KTM Duke 390 dyno test, 2 October 2017 (Dynojet 250i, Sportisi Motorsport)",
        "url": "https://otomotifnet.gridoto.com/read/231148236/ktm-duke-390-dites-dyno-tenaga-dan-torsinya-gokil",
        "quote": "Dari hasil dyno juga terlihat jika putaran mesin dibatasi mendekati 10.400 rpm saja.",
        "evidence": "magazine",
        "note": "The page prints KTM's claim as 42.85 dk at 9,000 rpm; the catalog rates this entry's peak at 8,000 rpm (a lead for the catalog, not changed here).",
    },
    {
        "bikes": [("KTM", "Duke 250", 2017)],
        "rpm": 10400,
        "kind": "rev_limiter",
        "source": "Otomotif (Indonesia), New KTM Duke 250 test, 26 November 2021",
        "url": "https://otomotifnet.gridoto.com/read/233015152/segini-konsumsi-bensin-new-ktm-duke-250-lari-0-100-kmjam-cuma-86-detik?page=all",
        "quote": "Tenaga pun terus mengisi hingga menyentuh limiter pada 10.400 rpm.",
        "evidence": "magazine",
    },
    {
        "bikes": [("Bajaj", "Pulsar NS200", 2012)],
        "rpm": 10700,
        "kind": "rev_limiter",
        "source": "Otomotif (Indonesia), Kawasaki Pulsar 200NS CDI test, 23 April 2015 (the Bajaj-built bike sold under Kawasaki's name in Indonesia)",
        "url": "https://otomotifnet.gridoto.com/read/231043762/aplikasi-2-cdi-di-kawasaki-pulsar-200ns-sukses-buka-limiter-mesin",
        "quote": "Putaran mesin Kawasaki Pulsar 200NS di-limiter di sekitar 10.700 rpm.",
        "evidence": "magazine",
        "note": "Otomotif's 14 August 2013 comparison with the Duke 200 (231043357) states the limiter at 11,000 rpm in its riding impressions, without saying how it was read; the 2015 article, written about the limiter itself, is used.",
    },
    {
        "bikes": [("BMW", "G310R", 2017), ("BMW", "G310GS", 2017)],
        "rpm": 10800,
        "kind": "max_engine_speed",
        "source": "BMW Motorrad G 310 R rider's manual, Technical data and Riding; second source G 310 GS rider's manual (US model)",
        "url": "https://manuals.bmw-motorrad.com/manuals/BA-Extern/IN/BA-INTERNET-COM/PDF/G_0G01_RM_1016_01.pdf",
        "quote": "Maximum engine speed max 10800 min-1",
        "second_url": "https://manuals.bmw-motorrad.com/manuals/BA-Extern/IN/BA-INTERNET-COM/PDF/G_0G33_RM_0320_07.pdf",
        "second_quote": "Maximum engine speed max 10800 min-1",
        "evidence": "two_sources",
        "note": "Both manuals light the rpm warning above 10,000. The US G 310 GS manual rates 25 kW at 9,250 rpm, the G 310 R manual at 9,500.",
    },
    {
        "bikes": [("Suzuki", "SV650", 2016), ("Suzuki", "SV650X", 2018)],
        "rpm": 10000,
        "kind": "max_engine_speed",
        "source": "Suzuki SV650/SV650X owner's manual 99011-18K55-01A (Europe and Oceania), maximum engine speed recommendation",
        "url": "https://suzukimotorcycles.com.au/wp-content/uploads/2021/11/99011-18K55-01A_SV650M2.pdf",
        "quote": "Over 1600 km (1000 miles) Below 10000 r/min",
        "evidence": "oem_document",
        "note": "The last row of the break-in table, the permanent limit; the manual prints no red-zone figure.",
    },
    {
        "bikes": [
            ("Royal Enfield", "Interceptor 650", 2018),
            ("Royal Enfield", "Continental GT 650", 2018),
        ],
        "rpm": 7500,
        "kind": "redline",
        "source": "Rider Magazine (Greg Drevenstedt), 2019 Royal Enfield INT650 and Continental GT road test, 5 October 2018",
        "url": "https://ridermagazine.com/2018/10/05/2019-royal-enfield-interceptor-650-and-continental-gt-road-test-review/",
        "quote": "Claimed output is 47 horsepower at 7,250 rpm (redline is 7,500)",
        "evidence": "magazine",
    },
    {
        "bikes": [("Honda", "CB150R StreetFire (Indonesia)", 2017)],
        "rpm": 10800,
        "kind": "rev_limiter",
        "source": "Otomotif (Indonesia), All New CB150R StreetFire (2021) vs MT-15 comparison, 21 May 2021, the test the catalog entry is scored on",
        "url": "https://otomotifnet.gridoto.com/read/232703667/adu-akselerasi-dan-top-speed-all-new-cb150r-dan-mt-15-menang-mana?page=all",
        "quote": "dan kemudian seperti hampa serta bergetar sampai limiter di 10.800 rpm.",
        "evidence": "magazine",
        "note": "Otomotif's 30 June 2016 dyno comparison (231127235) printed the same 10,800 rpm limiter for the 2015-generation bike.",
    },
    {
        "bikes": [("Yamaha", "XSR155", 2019)],
        "rpm": 11000,
        "kind": "red_zone",
        "source": "Yamaha MTM155 (XSR155) owner's manual B1V-F8199-E0, 1st edition July 2019 (Thailand)",
        "url": "https://www.yamaha-motor.co.th/docs/owner-manual/commuter/en/xsr155-en.pdf?Status=Master&sfvrsn=c457f53f_2",
        "quote": "Red zone: 11000 r/min and above",
        "evidence": "oem_document",
        "note": "Replaces 10,500 rpm, the limiter GridOto's test of 30 March 2020 (222076771, the test the entry is scored on) names: \"hingga menyentuh limiter mesin yang dipatok diangka 10.500 rpm.\" A limiter 500 rpm below the maker's own red-zone start cannot both be right, and the maker's document outranks a remark in a road test. The Thai manual is for the same 2019 model with the same gearbox and curb weight (134 kg). The R15 V3 and MT-15 manuals print an 11,500 high-rpm zone for the same 155 cc engine.",
    },
    {
        "bikes": [("Suzuki", "Gixxer SF 250", 2019), ("Suzuki", "Gixxer 250", 2019)],
        "rpm": 9800,
        "kind": "rev_limiter",
        "source": "GridOto (Indonesia), Suzuki Gixxer SF 250 test, 31 May 2022, the test the Gixxer SF 250 entry is scored on",
        "url": "https://www.gridoto.com/read/223304900/gak-kencang-tapi-bikin-betah-suzuki-gixxer-sf-250-ternyata-irit-banget-cbr250rr-kalah-jauh?page=all",
        "quote": "Getaran baru terasa di sekitar 7.000 rpm ke atas, hingga kena limiter di 9.800 rpm.",
        "evidence": "magazine",
        "note": "Read on the faired SF; the naked Gixxer 250 has the same 249 cc engine and rating (26.5 PS at 9,300 rpm).",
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
        "bike": ("Yamaha", "YZF-R15 V3", 2018),
        "found": "Otomotif 14 March 2017 dyno comparison (231139701): 'Limiter ada di 11.200 rpm' on the Indonesian All New R15; Malaysian YZF155 owner's manual B2S-F8199-30 (June 2018): 'High-r/min zone: 11500 r/min and above'",
        "why": "Read on the Indonesian-market bike; the catalog entry is the Indian 2018 V3. Not applied to a sibling market without its own source.",
    },
    {
        "bike": ("Yamaha", "YZF-R3", 2015),
        "found": "Yamaha R3 owner's manual B02-F8199-EY, July 2017 (Thailand download): 'Red zone: 12500 r/min and above'; YZF320-A manual B2X-F8199-E0, December 2021 (Europe): 'Red zone: 12000 r/min and above'",
        "why": "Two Yamaha manuals for the catalog's one 2015-2022 entry disagree by 500 rpm; neither is applied and the class factor (x1.15, 12,362 rpm) sits between them.",
    },
    {
        "bike": ("Yamaha", "MT-25", 2014),
        "found": "Yamaha YZF-R25 owner's manual, March 2015: 'Red zone: 14000 r/min and above'",
        "why": "The manual is the YZF-R25's; the MT-25 shares the engine but no MT-25 document was read.",
    },
    {
        "bike": ("Yamaha", "MT-15 V2", 2021),
        "found": "Yamaha MTN155 owner's manual BHM-F8199-30-DI, June 2020 (Malaysia): 'High-r/min zone: 11500 r/min and above'",
        "why": "Malaysian-market bike; the catalog entry is the Indian MT-15 V2. Not applied to a sibling market without its own source.",
    },
    {
        "bike": ("TVS", "Apache RR 310", 2018),
        "found": "TVS Apache RR 310 owner's manual, Rev 2 (30 September 2026 onwards): 'Engine speed is limited to 10800 rpm' (Track mode); red band from 10,500 rpm with the engine warm",
        "why": "The manual is for the current bike; the catalog entry is the 2018 bike with a different power rating.",
    },
    {
        "bike": ("Honda", "CBR 250R", 2011),
        "found": "Otomotif 26 May 2014 dyno test of the All New CBR250R (231043255): more power than the old model from 7,700 rpm up to a 10,500 rpm limiter (read as a paraphrase only)",
        "why": "Read on the 2014 facelift, not the 2011 bike the catalog entry starts with, and no quotable sentence was recorded.",
    },
    {
        "bike": ("Kawasaki", "Z 650", 2017),
        "found": "Otomotif 12 September 2017 Z650 test ride (02196287): 'akan kena limiter di 10.500 rpm'; Rider Magazine 28 January 2017, 2017 Ninja 650 first ride (same engine): 'redline has been lowered from 10,500 rpm to 9,500 rpm'",
        "why": "Two sources for the 2017 engine disagree by 1,000 rpm (a limiter of 10,500 against a redline lowered to 9,500); neither is applied.",
    },
    {
        "bike": ("Kawasaki", "Ninja 650", 2020),
        "found": "Rider Magazine 28 January 2017, 2017 Ninja 650 first ride: redline 9,500 rpm; Otomotif read the Z650's limiter at 10,500 rpm",
        "why": "Read on the 2017 bike, not the 2020 update the catalog entry is, and the two figures for the engine disagree (see the Z 650 row).",
    },
    {
        "bike": ("Royal Enfield", "Himalayan 411", 2016),
        "found": "Otomotif 23 October 2020 Himalayan test (232395876): 'jangan heran redline mesinnya relatif rendah, hanya 6.500 rpm'",
        "why": "Not above the catalog's rated peak-power rpm (24.3 hp at 6,500 rpm), so it cannot be the limit; the page prints no limiter.",
    },
    {
        "bike": ("KTM", "Duke 200", 2017),
        "found": "Otomotif 14 August 2013 Pulsar 200NS vs Duke 200 comparison (231043357): 'bar takometer di panel indikator menyentuh redline 10.500 rpm'",
        "why": "A tachometer marking read on the 2013 bike; the catalog entry runs 2017-2023, into the 2020 second generation, and no limiter is printed.",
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
