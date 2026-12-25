"""
MotoQuant — sourced rev limits
==============================
The rpm a catalog engine can be revved to, read from a manufacturer
document or a magazine test of that bike, for bikes whose derived redline
was wrong.

Without an entry the importer derives the redline from the rated
peak-power rpm and a factor per engine class (``importer._build_engine_
from_spec``: 1.10 for four-strokes from 700 cc, 1.16 for cruisers and
tourers from 1,200 cc, 1.15 and 1.08 for singles and twins under 500 and
700 cc, each calibrated on the entries below).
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
evidence "two_sources"   — two independent documents print the figure
         "oem_document"  — one manufacturer document
         "magazine"      — one magazine test of that bike
         "same_platform" — the printed figure of the catalog bike named in
                           ``platform_of``, which shares this bike's engine
                           (same maker, bore, stroke, cylinders, rated power
                           within 2 %); used when the bike's own document
                           could not be read
platform_of  (same_platform only) the catalog key the figure belongs to
sibling_of   (optional) the catalog key of an entry whose engine and
             printed figure this bike shares although it has its own
             document; the class median counts that engine once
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
    # Big bikes from 700 cc (Dec 2026, reports/rev_limits_big_bikes_2026_12.md).
    # Read to check the derived factor (1.10 x rated peak-power rpm) by
    # layout: owner's-manual red zones where the maker prints one (Yamaha,
    # Suzuki's RPM-set range), else a limiter or redline from a magazine test
    # of that bike. Modern superbikes stop 1.03-1.05 x their rated peak,
    # road engines tuned for midrange 1.09-1.27 x.
    {
        "bikes": [("Yamaha", "MT-10", 2016)],
        "rpm": 11800,
        "kind": "red_zone",
        "source": "Yamaha MTN1000 (MT-10) owner's manual, Yamaha Motor Europe, 1st edition January 2016 (B67-28199-E0), Tachometer",
        "url": "https://cdn2.yamaha-motor.eu/prod/owner-manuals/Motorcycles/PB6728199E0E.PDF",
        "quote": "Red zone: 11800 r/min and above",
        "evidence": "oem_document",
        "note": "The June 2017 edition (B67-28199-E2, pieces-yam.com copy) prints the same red zone.",
    },
    {
        "bikes": [("Yamaha", "YZF-R1", 2015), ("Yamaha", "YZF-R1M", 2015)],
        "rpm": 14000,
        "kind": "red_zone",
        "source": "Yamaha YZF-R1 / YZF-R1M owner's manual, 1st edition December 2014 (2CR-28199-E0), Tachometer (manualmachine.com copy)",
        "url": "https://manualmachine.com/yamaha/yzfr1m2015/15771486-user-manual",
        "quote": "Red zone: 14000 r/min and above",
        "evidence": "oem_document",
        "note": "One manual covers both bikes.",
    },
    {
        "bikes": [("Yamaha", "YZF-R1", 2009)],
        "rpm": 13750,
        "kind": "red_zone",
        "source": "Yamaha YZF-R1Y owner's manual, 1st edition December 2008 (14B-28199-20), Tachometer (manualmachine.com copy)",
        "url": "https://manualmachine.com/yamaha/yzfr1y2009/1185037-owners-manual",
        "quote": "Red zone: 13750 r/min and above",
        "evidence": "oem_document",
    },
    {
        "bikes": [("Yamaha", "FZ1 Fazer", 2006)],
        "rpm": 12000,
        "kind": "red_zone",
        "source": "Yamaha FZ1-S / FZ1-SA owner's manual, 1st edition June 2007 (3C3-28199-E2), Tachometer (manualmachine.com copy)",
        "url": "https://manualmachine.com/yamaha/fz1s/10593274-user-manual",
        "quote": "Red zone: 12000 r/min and above",
        "evidence": "oem_document",
        "note": "Read on the 2008 FZ1-S, inside the catalog entry's 2006-2015 span with the same 150 PS rating; the FZ1-SX manual of October 2007 (3C3-28199-22) prints the same. The 2006 manual itself was not read.",
    },
    {
        "bikes": [("Yamaha", "FJR1300", 2013), ("Yamaha", "FJR1300", 2016)],
        "rpm": 9000,
        "kind": "red_zone",
        "source": "Yamaha FJR1300AE owner's manual, 1st edition April 2015 (2PD-28199-EH), Tachometer (manualmachine.com copy)",
        "url": "https://manualmachine.com/yamaha/fjr1300ae/10878834-user-manual",
        "quote": "Red zone: 9000 r/min and above",
        "evidence": "oem_document",
        "note": "Read on the 2016 FJR1300AE; the 2013-2015 five-speed bike has the same engine and 146 PS rating; the first FJR1300 manual of July 2004 prints the same red zone.",
    },
    {
        "bikes": [("Yamaha", "MT-01", 2005)],
        "rpm": 5500,
        "kind": "red_zone",
        "source": "Yamaha MT-01T owner's manual, 1st edition November 2004 (5YU-28199-20), Tachometer (manualmachine.com copy)",
        "url": "https://manualmachine.com/yamaha/mt01y2005/1185417-owners-manual",
        "quote": "Red zone: 5500 r/min and above",
        "evidence": "oem_document",
    },
    {
        "bikes": [("Yamaha", "Super Tenere XT1200Z", 2014)],
        "rpm": 7750,
        "kind": "red_zone",
        "source": "Yamaha XT1200Z owner's manual, 1st edition September 2013 (2BS-28199-E0), Tachometer (manualmachine.com copy)",
        "url": "https://manualmachine.com/yamaha/xt1200z/10880007-user-manual",
        "quote": "High-rpm zone: 7750 r/min and above",
        "evidence": "oem_document",
        "note": "The first XT1200Z manual of February 2010 (23P-28199-E0, cdn2.yamaha-motor.eu) prints 'Red zone: 7750 r/min and above'.",
    },
    {
        "bikes": [("Suzuki", "GSX-S1000GT", 2022)],
        "rpm": 11750,
        "kind": "red_zone",
        "source": "Suzuki GSX-S1000GT owner's manual 99011-48K00-01A (M2), Suzuki Australia, RPM SET",
        "url": "https://suzukimotorcycles.com.au/wp-content/uploads/2021/09/Web99011-48K00-01A-GSX-S1000GT-M2-min.pdf",
        "quote": "from 4000 r/min to 11750 r/min (RPM at which the red zone starts) in increments of 250 r/min",
        "evidence": "oem_document",
    },
    {
        "bikes": [("Kawasaki", "Ninja ZX-10R", 2011)],
        "rpm": 13500,
        "kind": "rev_limiter",
        "source": "Cycle World, May 2011, 2011 Kawasaki ZX-10R test (dyno section)",
        "url": "https://issues.cycleworld.com/article/2011/5/1/2011-kawasaki-zx-10r",
        "quote": "about 10 fewer ponies at the 13,500-rpm rev limiter",
        "evidence": "magazine",
    },
    {
        "bikes": [("BMW", "S 1000 RR", 2015)],
        "rpm": 14200,
        "kind": "rev_limiter",
        "source": "Ultimate Motorcycling, 17 March 2015, 2015 BMW S1000RR review at Circuit of the Americas",
        "url": "https://ultimatemotorcycling.com/2015/03/17/2015-bmw-s1000rr-review-forgiveness-at-cota/",
        "quote": "For those who like screamers, the engine still has a rev limiter set at a lofty 14,200 rpm.",
        "evidence": "magazine",
    },
    {
        "bikes": [("Ducati", "Panigale V4", 2018)],
        "rpm": 14500,
        "kind": "redline",
        "source": "Cycle News, February 2018, 2018 Ducati Panigale V4S full test; second source Motorcycle.com, 2018 Panigale V4 first ride",
        "url": "https://cyclenews.com/2018/02/article/2018-ducati-panigale-v4s-full-test",
        "quote": "rocketing from 6500 rpm to a redline of 14,500 rpm so fast it'll make your head spin",
        "second_url": "https://www.motorcycle.com/manufacturer/ducati/2018-ducati-panigale-v4-first-ride-review-10-things-you-need-to-know.html",
        "second_quote": "letting the potent motor climb up to its 14,500-rpm redline reveals a roaring howl",
        "evidence": "two_sources",
        "note": "The tested bikes are the V4 S, same engine and 214 hp rating as the catalog's Panigale V4.",
    },
    {
        "bikes": [("Ducati", "Streetfighter V4", 2020)],
        "rpm": 14500,
        "kind": "redline",
        "source": "Motorcycle.com, 2020 Ducati Streetfighter V4 S first ride review",
        "url": "https://www.motorcycle.com/features/2020-ducati-streetfighter-v4s-review-first-ride.html",
        "quote": "the Desmosedici Stradale inside the 2020 Ducati Streetfighter V4S I'm piloting shows an (indicated) redline of 14,500 rpm",
        "evidence": "magazine",
        "note": "The tested bike is the V4 S, same engine and 208 hp rating as the catalog's Streetfighter V4.",
    },
    {
        "bikes": [("Triumph", "Speed Triple 1050 (2005-2010)", 2005)],
        "rpm": 10000,
        "kind": "rev_limiter",
        "source": "Cycle World, June 2005, Triumph Speed Triple riding impression",
        "url": "https://issues.cycleworld.com/article/2005/6/1/speed-triple",
        "quote": "In fact, it's really easy to smack into the 10,000-rpm rev-limiter.",
        "evidence": "magazine",
    },
    {
        "bikes": [("Buell", "1125R", 2008)],
        "rpm": 10500,
        "kind": "redline",
        "source": "Cycle World, June 2008, Buell 1125R vs Ducati 848 ('Black & White')",
        "url": "https://magazine.cycleworld.com/article/2008/6/1/black-white",
        "quote": "maintains a 15-20 horsepower edge from 5000 rpm to its 10,500-rpm redline",
        "evidence": "magazine",
    },
    # Cruisers and tourers from 1,200 cc (same pass). The derived factor for
    # these was 1.22 (1,200-1,400 cc) and 1.30 (from 1,400 cc); the printed
    # and tested limits sit 1.09-1.27 x the rated peak, median 1.16.
    {
        "bikes": [("Indian", "Challenger (2020-2026)", 2020)],
        "rpm": 6500,
        "kind": "redline",
        "source": "Rider Magazine, 29 October 2019, 2020 Indian Challenger Limited road test (dyno section)",
        "url": "https://ridermagazine.com/2019/10/29/2020-indian-challenger-limited-road-test-review/",
        "quote": "with redline at 6,500 rpm (see chart below)",
        "evidence": "magazine",
        "note": "Rider's 2022 Pursuit Limited test (same PowerPlus 108) prints the same 6,500 rpm redline.",
    },
    {
        "bikes": [("BMW", "R 18", 2020)],
        "rpm": 5500,
        "kind": "max_engine_speed",
        "source": "Cycle World, September 2020, 2021 BMW R 18 test ('Berlin-built, American soul')",
        "url": "https://issues.cycleworld.com/article/2020/9/1/berlin-built-american-soul",
        "quote": "Maximum engine speed is a stated 5,500 rpm",
        "evidence": "magazine",
    },
    {
        "bikes": [("Harley-Davidson", "Low Rider S 117 (2022-2026)", 2022)],
        "rpm": 5500,
        "kind": "redline",
        "source": "Rider Magazine, 2023 Harley-Davidson Low Rider S vs Indian Sport Chief",
        "url": "https://ridermagazine.com/harley-davidson-low-rider-s-vs-indian-sport-chief/",
        "quote": "continues surging with a strong pull on the way to its 5,500-rpm redline",
        "evidence": "magazine",
        "note": "Read on the 2023 bike, inside the catalog entry's 2022-2026 span with the same Milwaukee-Eight 117.",
    },
    {
        "bikes": [
            ("Indian", "Scout Bobber", 2025),
            ("Indian", "101 Scout (2025-2026)", 2025),
        ],
        "rpm": 8500,
        "kind": "rev_limiter",
        "source": "Rider Magazine, 2025 Indian Scout first ride (Bobber, Classic, Super Scout, Sport Scout and 101 Scout, all SpeedPlus 1250)",
        "url": "https://ridermagazine.com/2025-indian-scout-review-first-ride/",
        "quote": "long before the 8,500-rpm rev limiter kicks in",
        "evidence": "magazine",
        "note": "The limiter is given for the SpeedPlus 1250 that every 2025 Scout uses; the 101 Scout's tune raises its power, not its stated limit.",
    },
    # Same-platform fallbacks: a trim or sibling whose own document was not
    # readable takes the printed figure of the catalog bike it shares its
    # engine with (same maker, bore, stroke and cylinders, rated power within
    # 2 %), labelled so. The url and quote are the sibling's; ``platform_of``
    # names it. Not counted when a class factor is calibrated.
    {
        "bikes": [("Yamaha", "MT-09 SP", 2021)],
        "rpm": 10600,
        "kind": "red_zone",
        "source": "Same platform as the MT-09 (2021): Yamaha MTN890 (MT-09) owner's manual, 1st edition August 2020 (B7N-28199-E0), Tachometer",
        "url": "https://cdn2.yamaha-motor.eu/prod/owner-manuals/Motorcycles/PB7N28199E0E.PDF",
        "quote": "Red zone: 10600 r/min and above",
        "evidence": "same_platform",
        "platform_of": ("Yamaha", "MT-09", 2021),
        "note": "The SP is the MT-09 with other suspension and trim; its own US manual (MT09SPM, October 2020) did not load.",
    },
    {
        "bikes": [("Yamaha", "YZF-R9", 2025)],
        "rpm": 10500,
        "kind": "red_zone",
        "source": "Same platform as the XSR900 GP (2024 engine): Yamaha MTM890D (XSR900 GP) owner's manual, 1st edition December 2023 (BMG-28199-E0), Tachometer",
        "url": "https://cdn2.yamaha-motor.eu/prod/owner-manuals/Motorcycles/PBMG28199E0E_1.pdf",
        "quote": "Red zone: 10500 r/min and above",
        "evidence": "same_platform",
        "platform_of": ("Yamaha", "XSR900 GP", 2024),
        "note": "The R9's own manual is only on manualslib, which refuses direct requests. Every 2024-engine manual read prints 10,500 (MT-09 BME-28199-20, XSR900 GP, Tracer 9 GT+).",
    },
    {
        "bikes": [("Yamaha", "MT-09 Y-AMT (2024-2026)", 2024)],
        "rpm": 10500,
        "kind": "red_zone",
        "source": "Same platform as the XSR900 GP (2024 engine): Yamaha MTM890D (XSR900 GP) owner's manual, 1st edition December 2023 (BMG-28199-E0), Tachometer",
        "url": "https://cdn2.yamaha-motor.eu/prod/owner-manuals/Motorcycles/PBMG28199E0E_1.pdf",
        "quote": "Red zone: 10500 r/min and above",
        "evidence": "same_platform",
        "platform_of": ("Yamaha", "XSR900 GP", 2024),
        "note": "The manual-gearbox 2024 MT-09 (MTN890R, BME-28199-20, yamahacity.com.au) prints the same 'Red zone: 10500 r/min and above'; the Y-AMT's own manual was not found.",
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
        "bikes": [("Honda", "Supra GTR 150 (Indonesia)", 2016)],
        "rpm": 10300,
        "kind": "rev_limiter",
        "source": "Otomotif, 30 June 2016, dyno comparison of the Sonic 150R, CB150R, CBR150R and Supra GTR 150 (Dynojet 250i, Sportisi Motorsport, RON 92)",
        "url": "https://otomotifnet.gridoto.com/read/231127235/komparasi-dyno-sonic-150r-cb150r-cbr150r-dan-supra-gtr-150-beda-karakter",
        "quote": "Limiter sama dengan Sonic di 10.300 rpm.",
        "evidence": "magazine",
        "note": "Read on the 2016 launch bike (FS150FG), the catalog's 2016-2018 entry. The 2019-2024 entry is rated 3.4 % higher (12.0 kW against 11.6), outside the same_platform rule's 2 %, so it keeps the derived redline. Same run: 14.41 dk at 8,600 rpm, the wheel power already held as the Otomotif test row's condition.",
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
        "source": "Yamaha XTZ690 (Tenere 700) owner's manual BYC-F8199-30, 1st edition January 2024 (Malaysia)",
        "url": "https://www.yamaha-motor.com.my/wp-content/uploads/2020/11/BYC_T700_EN.pdf",
        "quote": "Red zone: 9400 r/min and above",
        "evidence": "oem_document",
        "note": "The catalog's tests are of 2022 and 2023 bikes (inSella). The World Raid's 2022 manual prints the same 9,400 (entry below). The European 2019 manual BW3-F8199-E0 (July 2019, https://www.parts-yamaha.com.ua/thumbs/y/pdf/pbw3f8199e0e.pdf) prints 'High-r/min zone: 10000 r/min and above', so the figure changed after the first model year; the entry follows the tested bikes. Until December 2026 this entry cited the World Raid's manual (XTZ690D, 23 L in two tanks) as the standard bike's.",
    },
    # The other 689 cc CP2 bikes (Dec 2026, reports/rev_limits_big_bikes_
    # 2026_12.md section 9). Each has its own document, but its engine and
    # printed figure are those of the MT-07 or Tenere 700 entry it names in
    # ``sibling_of``, so the class median counts that engine once.
    {
        "bikes": [("Yamaha", "YZF-R7", 2022)],
        "rpm": 10000,
        "kind": "red_zone",
        "source": "Yamaha YZF660N / YZF690N (YZF-R7) owner's manual BEB-28199-20, 1st edition September 2021 (Australia)",
        "url": "https://www.yamahacity.com.au/pub/4a02c700/editor-uploaded-file/BEB-28199-20.pdf",
        "quote": "Red zone: 10000 r/min and above",
        "evidence": "oem_document",
        "sibling_of": ("Yamaha", "MT-07", 2018),
    },
    {
        "bikes": [("Yamaha", "XSR700", 2018), ("Yamaha", "XSR700", 2021)],
        "rpm": 10000,
        "kind": "red_zone",
        "source": "Yamaha XSR700M / XSR700MC owner's manual B2G-28199-13, 1st edition July 2020 (US 2021 model); second source MTM690 owner's manual B34-F8199-E1, 1st edition July 2015 (Europe)",
        "url": "https://maintenanceschedule.com/wp-content/uploads/2023/01/2021-Yamaha-XSR700-manual-US.pdf",
        "quote": "High-r/min zone: 10000 r/min and above",
        "second_url": "https://www.bike-parts-yam.com/thumbs/y/pdf/pb34f8199e1e_1.pdf",
        "second_quote": "Red zone: 10000 r/min and above",
        "evidence": "two_sources",
        "sibling_of": ("Yamaha", "MT-07", 2018),
        "note": "The US manual is a copy on a third-party site; the European one (MTM690 is the XSR700's model name) is a parts dealer's copy of Yamaha's file. Not used: the Australian BEE-28199-20, which is the 655 cc MTM660N.",
    },
    {
        "bikes": [("Yamaha", "Tracer 7", 2020)],
        "rpm": 10000,
        "kind": "red_zone",
        "source": "Yamaha MTT690 (TRACER 700) owner's manual B4T-F8199-E1, 1st edition March 2020 (Europe); second source MTT690 (TRACER 7) owner's manual B4T-F8199-EA, 1st edition November 2021",
        "url": "https://cdn2.yamaha-motor.eu/prod/owner-manuals/Motorcycles/PB4TF8199E1E.pdf",
        "quote": "Red zone: 10000 r/min and above",
        "second_url": "https://cdn2.yamaha-motor.eu/prod/owner-manuals/Motorcycles/PB4TF8199EAE.pdf",
        "second_quote": "Red zone: 10000 r/min and above",
        "evidence": "two_sources",
        "sibling_of": ("Yamaha", "MT-07", 2018),
    },
    {
        "bikes": [("Yamaha", "Tenere 700 World Raid (2022-2026)", 2022)],
        "rpm": 9400,
        "kind": "red_zone",
        "source": "Yamaha XTZ690D (TENERE 700, World Raid: 23 L in left and right tanks, Raid display theme) owner's manual BAG-F8199-E0, 1st edition April 2022 (Europe)",
        "url": "https://cdn2.yamaha-motor.eu/prod/owner-manuals/Motorcycles/BAG-F8199-E0.pdf",
        "quote": "Red zone: 9400 r/min and above",
        "evidence": "oem_document",
        "sibling_of": ("Yamaha", "Tenere 700", 2019),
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
        "bikes": [
            ("Suzuki", "SV650", 2016),
            ("Suzuki", "SV650X", 2018),
            ("Suzuki", "SV650X", 2021),
        ],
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
        "bikes": [("Yamaha", "MT-15 (Indonesia)", 2019)],
        "rpm": 11500,
        "kind": "red_zone",
        "source": "Yamaha MTN155 (MT-15) owner's manual BHM-F8199-30, 1st edition June 2020 (Malaysia)",
        "url": "https://www.yamaha-motor.com.my/wp-content/uploads/2020/10/BHM1-MTN155-FULL.pdf",
        "quote": "High-r/min zone: 11500 r/min and above",
        "evidence": "oem_document",
        "note": "The Malaysian manual of the bike Yamaha Indonesia sells as the MT-15 (same 14.2 kW rating, gearbox and sprockets). Equal to the derived 1.15 x 10,000 rpm.",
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
    {
        "bikes": [("Honda", "X-ADV 750", 2021)],
        "rpm": 7000,
        "kind": "redline",
        "source": "Honda Motor Europe, 21YM Honda X-ADV press kit; second source Bennetts BikeSocial, New Honda X-ADV 2021 (November 2020)",
        "url": "https://hondanews.eu/eu/en/motorcycles/media/pressreleases/312518/21ym-honda-x-adv",
        "quote": "the engine makes more power and revs harder for longer to an increased 7,000rpm redline.",
        "second_url": "https://www.bennetts.co.uk/bikesocial/news-and-views/news/2020/november/new-honda-x-adv-2021",
        "second_quote": "The redline rises by 600rpm to 7000rpm, and that max power comes just below it at 6750rpm.",
        "evidence": "two_sources",
        "note": "The derived limit was 7,425 rpm (6,750 x 1.10). The press kit's UK edition (pressreleases/316374) prints the same sentence; it is the same document. The scored test is inSella's 2025 bike, whose engine and rating (43.1 kW at 6,750 rpm) are unchanged.",
    },
    {
        "bikes": [("Honda", "NC750X", 2021)],
        "rpm": 7000,
        "kind": "redline",
        "source": "Honda Motor Europe, 21YM Honda NC750X press kit (dealer copy, Padgetts Motorcycles); second source Motorcycle.com, 2021 Honda NC750X First Look",
        "url": "https://www.padgettsmotorcycles.com/honda/21ym-honda-nc750x",
        "quote": "the engine makes more power and revs harder for longer to the new 7,000rpm redline.",
        "second_url": "https://www.motorcycle.com/mini-features/2021-honda-nc750x-first-look.html",
        "second_quote": "the engine makes more power and revs harder for longer to the new 7,000rpm redline.",
        "evidence": "two_sources",
        "sibling_of": ("Honda", "X-ADV 750", 2021),
        "note": "Same 745 cc twin and rating (43.1 kW at 6,750 rpm) as the X-ADV, with its own press kit. Motorcycle.com reprints Honda's sentence.",
    },
    {
        "bikes": [("Yamaha", "MT-07 (2025-2026)", 2025)],
        "rpm": 10500,
        "kind": "red_zone",
        "source": "Yamaha Motor Europe, MT-07 owner's manual D66-F8199-E0, 1st edition September 2024 (MTN690 and MTN690-U), Tachometer",
        "url": "https://cdn2.yamaha-motor.eu/prod/owner-manuals/Motorcycles/PD66F8199E0E.pdf",
        "quote": "Red zone: 10500 r/min and above",
        "evidence": "oem_document",
        "note": "The start of the red zone, not the fuel cut, which BikeReview (Australia) puts at 'around 11,000rpm'. European manual of the 2025 bike; no 2026 manual was found. The earlier MT-07 prints 10,000.",
    },
    {
        "bikes": [("Aprilia", "RS250", 1995)],
        "rpm": 12000,
        "kind": "redline",
        "source": "Cycle World, February 1995, 'Stroke of Genius' (Aprilia RS250 riding impression)",
        "url": "https://issues.cycleworld.com/article/1995/2/1/stroke-of-genius",
        "quote": "Drop to 8000 rpm and the resultant waiting period seems never-ending, while the engine stops dead at its 12,000-rpm redline.",
        "evidence": "magazine",
        "note": "A two-stroke: the derived redline was 13,860 rpm (1.26 x the rated 11,000). InMoto's measured top speed of 209,3 km/h is 12,000 rpm in sixth gear on this bike's gearing. The Suzuki RGV250 has the same engine but another maker and rating, so it keeps the derived figure until its own is read.",
    },
]

# Found and not used.
HELD: list[dict] = [
    {
        "bike": ("Moto Guzzi", "V85 TT", 2019),
        "found": "Rider Magazine, 2019 V85 TT first ride (4 April 2019): 'At the other end of the rev scale is a 7,800-rpm limiter'",
        "why": "Contradicted by tests of the same 2019 bike: Cycle World's dyno run peaks at 7,980 rpm (66.71 hp) and inSella, whose test the entry is scored on, writes that it pulls 'almeno fino agli 8.000'. A reader of the Rider page says the limit is set low until the first service. The derived 8,525 rpm stays until a maker document prints the figure.",
    },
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
        "bike": ("Aprilia", "RSV4 1000", 2009),
        "found": "Cycle World 12/2009 RSV4 Factory test: peak power 'a tick shy of the 12,900rpm rev-limiter', which 'allows an additional 500 rpm of over-rev in fifth and sixth gears' (13,400)",
        "why": "No single rev limit: the limiter depends on the gear, and the sim has one limiter for every gear.",
    },
    {
        "bike": ("Aprilia", "RSV Mille", 2001),
        "found": "Cycle World 4/2000 RSV Mille test: 'all the way to the 10,500 revlimiter'",
        "why": "Read on the 2000 bike, before the 2001 update the catalog entry starts with.",
    },
    {
        "bike": ("KTM", "1190 RC8 R", 2011),
        "found": "Cycle World 7/2012 RC8 R test: its '10,500-rpm rev limit'",
        "why": "Read on the 2012 bike, which has its own entry since the row was split at KTM's 2011 re-rating (24 December 2026). Only 250 rpm above the rated 10,250; it waits for a second read with a link to the page.",
    },
    {
        "bike": ("Triumph", "Rocket 3 Storm R (2024-2026)", 2024),
        "found": "Common Tread 2024 first ride: 'the redline is raised by 500 rpm to 8,000 rpm'; Triumph's 2024 media kit prints no red line",
        "why": "One source, and it contradicts Triumph's own 2020 media kit (red line 7,000, the Rocket 3 R entry): 7,000 + 500 is not 8,000.",
    },
    {
        "bike": ("Indian Motorcycle", "Pursuit Dark Horse", 2024),
        "found": "Rider Magazine 2022 Pursuit Limited test (PowerPlus 108): redline 6,500 rpm",
        "why": "Read on the 2022 Pursuit Limited; the catalog entry is the 2024 Dark Horse.",
    },
    {
        "bike": ("Yamaha", "YZF-R15 V3", 2017),
        "found": "Otomotif 14 March 2017 dyno comparison (231139701): 'Limiter ada di 11.200 rpm' on the Indonesian All New R15; Malaysian YZF155 owner's manual B2S-F8199-30 (June 2018): 'High-r/min zone: 11500 r/min and above'",
        "why": "Read on the Indonesian-market bike, which the entry covers since its band moved to 2017 (16 December 2026), but the two documents disagree: a limiter 300 rpm below the start of the manual's red zone. Not applied until a source settles it.",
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
