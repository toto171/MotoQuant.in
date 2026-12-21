"""
MotoQuant — bike-named parts fit the bikes they are sold for (Dec 2026)
=====================================================================

Many catalog rows are named for one bike ("Slip-On BMW R1250GS", "Air Filter
BMW M1000RR") but fit by a family rule of maker, engine layout and
displacement, which also reaches other models with the same engine size. The
December 2026 mod audit (``reports/mod_audit_2026_12.md``, sections 8, 19 and 22)
listed those fits; this module narrows the rows whose maker's fitment list
could be read.

The rule: a row keeps the bikes it is named for, and the bikes the maker's
fitment list for that product names. It loses a bike that neither names, and
a named bike for which the maker sells a different part number. Every list
was read twice, the second time by a reader that had only the urls
(``scripts/mod_evidence_2026_12.json``, "named_fitment").

* **S&S Grand National and Vance & Hines Hi-Output 2-into-1** cruiser
  systems (V-twin cruisers and tourers from 800 cc) also fitted the Ducati
  Diavel 1260 S and the Moto Guzzi V100 Mandello S. S&S lists Grand National
  systems for Harley-Davidson and Indian only, Vance & Hines sells the
  Hi-Output 2-into-1 "for Harley", and the rows' own rule text names
  Harley-Davidson and Indian.
* **SC-Project YZF-R1 full system** also fitted the FZ1 Fazer, for which
  SC-Project sells its own silencers (Y03A-01C, Y03A-01T, Y03A-21A).
* **Remus R 1250 GS slip-on** also fitted the R 1250 RT: Remus lists the GS
  silencer for the R 1200 GS / R 1250 GS / Adventure and sells the RT its
  own (64583 088119).
* **DNA M 1000 RR air filter** (DNA P-BM10S20-0R fits the S 1000 RR from
  2019, the M 1000 RR 2021-24 and the M 1000 XR) also fitted the 2015-18
  S 1000 RR and the 2025 M 1000 RR, which take other DNA filters, and the
  HP4 Race, which no list names.
* **Arrow S 1000 RR Pro-Race full system** (Arrow 71204CP, S 1000 RR from
  2019) also fitted the M 1000 RR, the HP4 Race and the M 1000 XR.
* **BMC Pulsar NS200 air filter** (BMC FM828/20: Pulsar 200 NS / AS,
  2012-2019) also fitted the Pulsar RS 200 and the air-cooled Pulsar 200 of
  2007-12.
* **KustomHub Pulsar NS200 full system** also fitted the 2007-12 Pulsar 200,
  an air-cooled two-valve engine no NS200 system lists (an NS200 system is
  sold for the RS 200 too, so that fit stays).
* **GPR Himalayan 411 / 450 slip-on** also fitted the Scram 411, 440 and
  450; GPR sells the Scram 411 its own silencers and lists none for the
  Scram 440 or 450.

Section 22 adds three rows whose lists were read later:

* **BMC Hayabusa race filter** (BMC FM529/04RACE: Hayabusa 1300, 2008-2020)
  also fitted the 1999-2007 and 2021-on Hayabusas and the B-King, for which
  BMC sells FM204/11, FM01131RACE and FM530/04.
* **Dynojet Power Commander V for the RE 650s** (Dynojet 27-003: Interceptor
  650 and Continental GT 650) also fitted the Shotgun 650, Bear 650,
  Classic 650 and Super Meteor 650.
* **K&N RE 650 air filter** (K&N RO-6518: Interceptor 650, Continental GT
  650, Bear 650) also fitted the Shotgun 650, Classic 650 and Super Meteor
  650.

Section 26 adds a row whose family rule missed the bikes it is named for:

* **MWR KTM 390 / Husqvarna 401 filter** fitted KTM and Husqvarna singles of
  375-410 cc, which leaves out every 373 cc KTM 390 and both Husqvarna 401s
  and reaches only the 399 cc 2024 390 Duke. MWR lists its KTM 390 elements
  for the Duke 390 from 2012 and the RC 390 from 2015 to 2024 (MC-050-15,
  MC-050-17-R); the row's name adds the Svartpilen and Vitpilen 401. The
  displacement floor goes (``drop``) and the rule names those models. No
  MWR list names the 390 Adventure, so it stays out.

Section 40 adds two SC-Project rows for MV Agusta's 800 cc triples, read on
SC-Project's own shop:

* **SC-Project SC1-R carbon M08B-91C** fitted every MV Agusta triple of
  670-805 cc, the two Dragsters included. SC-Project lists the SC1-R for the
  F3 800 (2017-2024) only and sells the Dragster 800 the CR-T M08D-LT36T.
  The rule names the F3 800 and the F3 RR, which SC-Project's F3 800 year
  range covers without naming (``fit_checks.py`` marks it unverified).
* **SC-Project CR-T titanium M08D-LT36T** keeps its two Dragsters; the rule
  names them, so a Brutale 800 added to the catalog does not take it
  (SC-Project sells the Brutale its own CR-T, M08C-LT36T).

Section 53 adds a Zard row read on Zard's own Royal Enfield list:

* **Zard "Conical" slip-on** (ZRE533S10SSR) fitted every Royal Enfield
  single of 340-400 cc. Zard lists the Conical for the Bullet 350 / 500 of
  2006-2009 only, and sells the Meteor 350 and HNTR 350 their own slip-ons
  (``small_single_exhausts.py``); it lists nothing for the Classic 350,
  Thunderbird 350, Goan Classic 350, Classic 350 Halcyon or the 2023 Bullet
  350. The rule names the catalog's Bullet 500 (2008-2020), whose years
  overlap Zard's, and the displacement window goes.

Section 54 adds S&S's Royal Enfield 650 slip-ons, read on S&S's and Royal
Enfield's own pages:

* **S&S tapered cone slip-on mufflers** (1740024/B, the row once called
  "Grand National") fitted every Royal Enfield twin of 640-660 cc. S&S sells
  them for the "650 Twins" of 2019-2022, and Royal Enfield, which sells them
  as accessory 1990462, names the Interceptor 650 and Continental GT 650.
  S&S lists nothing for the Super Meteor 650, Shotgun 650, Bear 650 or
  Classic 650. The rule names the two bikes, and the displacement window
  goes.

Section 55 narrows S&S's Grand National slip-on, read on S&S's product pages
and Indian lists and on dealers' fitment lists:

* **S&S Grand National slip-on** (``SS-GN-RE``) fitted every Harley-Davidson
  and Indian V-twin from 800 cc. S&S sells it per model family: the 2014-on
  Sportster, the Nightster, Sportster S, the M8 Softail Street Bob, Low Rider
  S / ST, Breakout and Fat Bob, the 2017-on M8 Touring and the Indian Scout
  (2015-2024 and every 2025 Scout). The rule names those 13 catalog bikes and
  the 800 cc floor goes. S&S sells the Pan America its own slip-on, lists no
  Grand National for the V-Rods, the Indian Chief, Challenger, Chieftain or
  Pursuit, and the FTR 1200 S's Grand National is its own row
  (``SS-FTR1200-SLIP``).

Section 56 narrows S&S's Grand National full system:

* **S&S Grand National full system** (``SS-GN-CRUISE``) fitted every
  Harley-Davidson and Indian V-twin cruiser and tourer from 800 cc. S&S's
  Grand National systems are the 2-2 for the M8 Softail (S&S's page: 2018-19
  Street Bob, Low Rider, Slim, Fat Bob and Deluxe; dealers list the Fat Bob
  114 to 2023, the Low Rider S 2020-2024 and the Street Bob to 2024-2026) and
  the 2-1 for the Indian Scout 2015-2023, which is its own row
  (``SS-SCOUT-GN``). The rule names the Fat Bob 114, Street Bob 114 and Low
  Rider S 117; the 800 cc floor goes. S&S sells Touring, Sportster, Indian
  Chief and Challenger owners other full systems (Sidewinder, SuperStreet,
  Qualifier) and lists none for the Nightster, V-Rod or 2025 Scouts.

Section 57 narrows Vance & Hines's two cruiser rows, read on Vance & Hines's
product pages, exhaust lists and 2018 catalogue and on J&P's fitment lists:

* **Vance & Hines Hi-Output 2-into-1** (``VH-HO-2IN1``) fitted every
  Harley-Davidson and Indian V-twin cruiser and tourer from 800 cc. Vance &
  Hines's Hi-Output 2-into-1s are the Stainless 2-1 Hi-Output (27331 /
  47331), "developed exclusively for the Milwaukee-Eight Softail platform",
  and the Hi-Output RR for M8 Touring (section 58); the earlier Hi-Output
  2-into-1 Short fitted 1986-2017 Softails and 2006-2017 Dynas. The rule
  names the five M8 Softails on its list (Fat Bob 114, Street Bob 114, Low
  Rider S 117, Low Rider ST, Breakout 117) and, since section 58, the Road
  Glide; the 800 cc floor goes. Vance & Hines sells no 2-into-1 called
  Hi-Output for the Sportster, Nightster, V-Rod or any Indian.
* **Vance & Hines PowerDual 2-into-1** (``VH-PD-2IN1``) fitted every
  Harley-Davidson and Indian V-twin from 800 cc as a slip-on. Vance & Hines's
  Power Duals are head pipes for Harley-Davidson Touring (16371 / 46371 for
  2017-2025, mufflers not included; ``exhaust_identity.py`` renames the
  row). The rule names the Road Glide (Vance & Hines lists the Road Glide to
  2023, the Road Glide Limited to 2024).

Section 58 corrects section 57 and names the Scout row's product:

* **Vance & Hines Hi-Output 2-into-1** (``VH-HO-2IN1``) fits the Road Glide
  again: Vance & Hines's Hi-Output RR (27321 / 47321, sold as the "2-into-1
  Hi-Output RR"), one collector into a mid-length megaphone, is listed for
  the 2017-2023 Road Glide and the Road Glide Limited to 2024. Section 57
  had read only the Softail system.
* **Vance & Hines Hi-Output, Indian Scout** (``VAH-SCOUT-HIO``) is Vance &
  Hines's Hi-Output Grenades 2-into-2 (18554 / 18654), listed for the
  2015-2019 Scout (``exhaust_identity.py`` renames it). The rule already
  reached the Scout (2015-2024) only; it now names it.

Section 59 names the product of S&S's "Low Rider ST" slip-on row:

* **S&S slip-on, Low Rider ST** (``SAS-LRST-SLP``) is S&S's Slash Cut
  50-state slip-ons (550-0752B black, 550-0753B chrome), its street-legal
  slip-on for the M8 Softail besides the Grand National (row ``SS-GN-RE``),
  which already fits the same bikes. ARH Custom lists the Slash Cut for the
  Low Rider ST 117 and Low Rider S 117 2022-2024 and the Breakout 117
  2023-2026 (``exhaust_identity.py`` renames it). The rule already reached
  those three 117 cu in Softails only; it now names them.

``models`` in a family rule is the exact catalog model name
(``parts/compatibility.py``). ``drop`` names match keys the maker's list
makes wrong, with the value the row was written with. Rows named for one
bike whose maker list could not be read keep their rule and are listed in
the report as leads.

Section 66 narrows **Trask's "Turbo System Harley / Indian V-Twin"** (a
maker-line row fitting every Harley-Davidson and Indian V-twin from 800 to
1,950 cc) to the bikes Trask's turbo systems are listed for: the M8
Softails and Road Glide, the Evo Sportsters and the V-Rods. It loses the
Revolution Max Sportster S, Nightster and Pan America, which Trask's list
of the engines its systems fit (Twin Cam, Milwaukee 8, 2007-2022 Evo
Sportster) leaves out. Its Indian bikes and the Iron 883 stay, marked
unverified (``fit_checks.py``): no Indian turbo kit was found but Trask's
Indian collection could not be read, and the Sportster kit is "designed for
1200cc or larger" on one Trask page and "2007+ Sportster" on another.
"""

from __future__ import annotations

import json

_CRUISER_MAKERS = ["Harley-Davidson", "Indian"]
_RE_INTERCEPTOR = "Interceptor 650 (2018-2024)"
_RE_GT = "Continental GT 650 (2018-2024)"
# section 55: the bikes S&S lists a Grand National slip-on for (by family and
# year overlap)
_GN_SLIP_ON_BIKES = [
    "Iron 883 (2016-2022)",
    "Forty-Eight (2016-2022)",
    "Nightster (2022-2026)",
    "Sportster S (2021-2024)",
    "Street Bob 114 (2021-2026)",
    "Low Rider S 117 (2022-2026)",
    "Low Rider ST (2022-2026)",
    "Breakout 117 (2023-2026)",
    "Fat Bob 114 (2018-2026)",
    "Road Glide (2023-2026)",
    "Scout (2015-2024)",
    "Scout Bobber (2025-2026)",
    "101 Scout (2025-2026)",
]
_NS200 = [
    "Pulsar NS200 (2012-2016)",
    "Pulsar NS 200 (2017-2024)",
    "Pulsar NS200 BS6 (2020-2026)",
]

# section 66: the bikes Trask's turbo systems are listed for (M8, Evo
# Sportster, V-Rod), and the Indian bikes kept unverified (fit_checks.py)
_TRASK_TURBO_BIKES = [
    "Fat Bob 114 (2018-2026)",
    "Street Bob 114 (2021-2026)",
    "Low Rider S 117 (2022-2026)",
    "Low Rider ST (2022-2026)",
    "Breakout 117 (2023-2026)",
    "Road Glide (2023-2026)",
    "Forty-Eight (2016-2022)",
    "Iron 883 (2016-2022)",
    "VRSCA V-Rod (2002-2006)",
    "V-Rod Muscle (2009-2017)",
    "Scout (2015-2024)",
    "Scout Bobber (2025-2026)",
    "101 Scout (2025-2026)",
    "FTR 1200 S (2019-2024)",
    "Chief Dark Horse (2022-2026)",
    "Chief Bobber Dark Horse (2022-2026)",
    "Sport Chief (2023-2026)",
    "Chieftain Dark Horse (2023-2026)",
    "Pursuit Dark Horse (2024-2025)",
    "Challenger (2020-2026)",
]

# part_number -> what the family match gains ("add"), match keys it loses with
# the value the row was written with ("drop", optional), the product's
# fitment as the maker's list states it ("fits"), and the pages read ("urls").
NAMED_FITMENT: dict[str, dict] = {
    # section 56: the 2-2 system is an M8 Softail part; the Scout's 2-1 is
    # its own row, SS-SCOUT-GN (fit_checks.py marks the later-year Softails)
    "SS-GN-CRUISE": {
        "add": {
            "manufacturers": _CRUISER_MAKERS,
            "models": [
                "Fat Bob 114 (2018-2026)",
                "Street Bob 114 (2021-2026)",
                "Low Rider S 117 (2022-2026)",
            ],
        },
        "drop": {"displacement_min_cc": 800},
        "fits": (
            "S&S Grand National full systems: the 2-2 for M8 Softails "
            "(550-0815A / 550-0816A; S&S: 2018-19 Street Bob, Low Rider, Slim, "
            "Fat Bob and Deluxe; dealers list later years and the Low Rider S) "
            "and the 2-1 for the Indian Scout 2015-2023 (4111-266, row "
            "SS-SCOUT-GN). None for Touring, Sportster, Nightster, V-Rod, the "
            "2025 Scouts or the Indian Chief, Challenger, Chieftain and Pursuit"
        ),
        "urls": [
            "https://partsgiant.com/p359341-s-and-s-grand-national-2-into-2-"
            "exhaust-system?r=b-31964",
            "https://www.partsgiant.com/p419502-s-and-s-grand-national-2-into-1-"
            "exhaust-system",
            "https://www.sscycle.com/products/grand-national-2-2-for-m8-softail-"
            "reg-models-chrome",
            "https://americanclassicmotors.com/products/550-0816a",
            "https://speed-kingscycle.com/products/s-s-cycle-grand-national-2-2-"
            "50-state-exhaust-system-for-2018-19-hd-softail-fat-bob-m8-models",
        ],
    },
    # section 57: the Hi-Output 2-into-1 is an M8 Softail system
    # (fit_checks.py marks the Breakout 117, which a dealer's list excludes)
    "VH-HO-2IN1": {
        "add": {
            "manufacturers": _CRUISER_MAKERS,
            "models": [
                "Fat Bob 114 (2018-2026)",
                "Street Bob 114 (2021-2026)",
                "Low Rider S 117 (2022-2026)",
                "Low Rider ST (2022-2026)",
                "Breakout 117 (2023-2026)",
                "Road Glide (2023-2026)",
            ],
        },
        "drop": {"displacement_min_cc": 800},
        "fits": (
            "Vance & Hines Stainless 2-1 Hi-Output (27331 / 47331), made for "
            "the M8 Softail: Fat Bob 114 2018-2024, Street Bob 114 2021-2024, "
            "Low Rider S 2020-2024, Low Rider ST 2022-2024 and Breakout 2018-19 "
            "and 2023-24 (J&P: will not fit Breakout); and the Hi-Output RR "
            "2-into-1 (27321 / 47321) for M8 Touring: Road Glide 2017-2023, "
            "Road Glide Limited 2020-2024. The earlier Hi-Output 2-into-1 Short "
            "fitted 1986-2017 Softails and 2006-2017 Dynas. None for the "
            "Sportster, Nightster, Sportster S, V-Rod, Pan America or any Indian"
        ),
        "urls": [
            "https://www.vanceandhines.com/product/59/stainless-2-1-hi-output",
            "https://www.jpcycles.com/product/vance-hines-pcx-hi-output-21-"
            "stainless-exhaust-system-for-harley-softail-2018-2022",
            "https://images.carid.com/vance-and-hines/items/pdf/vance-and-"
            "hines-product-catalog.pdf",
            "https://www.vanceandhines.com/category/10/exhaust/harley-davidson",
            "https://www.vanceandhines.com/category/13/exhaust/indian",
            "https://www.revzilla.com/motorcycle/vance-hines-stainless-hi-"
            "output-2-into-1-exhaust-for-harley",
            "https://www.vanceandhines.com/product/23/hi-output-rr",
            "https://fortnine.ca/en/vance-and-hines-2-into-1-hi-output-rr-pcx-"
            "exhaust-system-27321",
        ],
    },
    # section 58: the row is Vance & Hines's Hi-Output Grenades for the Scout
    # (exhaust_identity.py renames it)
    "VAH-SCOUT-HIO": {
        "add": {"models": ["Scout (2015-2024)"]},
        "fits": (
            "Vance & Hines Hi-Output Grenades 2-into-2 (18554 / 18654; head "
            "pipes and two Grenade mufflers): Indian Scout 2015-2019. Vance & "
            "Hines sells no 2-into-1 for the Scout; its other Scout exhausts "
            "are the Twin Slash 3 in. slip-ons (2015-2024) and, for the 2025 "
            "Scouts, the Hi-Output slip-on"
        ),
        "urls": [
            "https://lionparts.com/products/vance-hines-18554-hi-output-"
            "grenades-2-into-2-exhaust-chrome-for-indian-scout",
            "https://cdn.shopify.com/s/files/1/0531/8252/9723/files/18654.pdf",
            "https://www.vanceandhines.com/product/73/twin-slash-3-slip-ons-scout",
            "https://www.vanceandhines.com/product/24/hi-output-slip-on-scout",
        ],
    },
    # section 59: the row is S&S's Slash Cut 50-state slip-ons for the M8
    # Softail (exhaust_identity.py renames it)
    "SAS-LRST-SLP": {
        "add": {
            "models": [
                "Low Rider ST (2022-2026)",
                "Low Rider S 117 (2022-2026)",
                "Breakout 117 (2023-2026)",
            ]
        },
        "fits": (
            "S&S Slash Cut 50-state slip-ons (550-0752B black, 550-0753B "
            "chrome) for the M8 Softail: S&S lists 2018-2022 Street Bob, Low "
            "Rider, Slim, Fat Boy and Breakout (not Fat Bob, Sport Glide or "
            "FXDR); ARH Custom lists Low Rider ST 117 and Low Rider S 117 "
            "2022-2024 and Breakout 117 2023-2026. S&S's other street slip-on "
            "for these bikes, the Grand National, is row SS-GN-RE; the Slash "
            "Cut Race (550-0735) is race-only and not listed for the Low "
            "Rider ST"
        ),
        "urls": [
            "https://www.sscycle.com/products/slash-cut-slip-ons-for-m8-softail-"
            "models-black",
            "https://sscycle.com/products/slash-cut-slip-ons-for-m8-softail-"
            "models-chrome",
            "https://www.arhcustom.com/product/s-s-cycles-slash-cut-slip-on-"
            "mufflers-in-black-for-harley-davidson-2018-2024-m8-softail-models-"
            "550-0752b",
            "https://biohazardcycles.com/s-s-550-0753-chrome-slash-cut-mufflers-"
            "m8-softail-breakout-fatboy/",
            "https://www.arhcustom.com/product/s-s-cycles-grand-national-slip-on-"
            "mufflers-in-black-for-harley-davidson-2018-2024-m8-softail-models-"
            "550-0754b",
            "https://www.jpcycles.com/product/305-2807/s-s-cycle-slash-cut-race-"
            "black-slip-on-mufflers",
        ],
    },
    # section 57: Power Duals is Vance & Hines's Touring head pipe
    # (exhaust_identity.py renames the row)
    "VH-PD-2IN1": {
        "add": {
            "manufacturers": ["Harley-Davidson"],
            "models": ["Road Glide (2023-2026)"],
        },
        "drop": {"displacement_min_cc": 800},
        "fits": (
            "Vance & Hines Power Duals head pipe, Harley-Davidson Touring: "
            "16332 for 2009-2016, 16371 / 46371 for 2017-2025 (Road Glide and "
            "Road Glide Special 2017-2023, Road Glide ST 2022-2023, Road Glide "
            "Limited 2020-2024; not the 2023 CVO 121 VVT or Trikes). None for "
            "the Softail, Sportster, V-Rod, Pan America or any Indian"
        ),
        "urls": [
            "https://www.vanceandhines.com/product/41/power-duals",
            "https://www.jpcycles.com/product/vance-hines-pcx-power-duals-"
            "headers-for-harley-touring-2017-2025",
            "https://images.carid.com/vance-and-hines/items/pdf/vance-and-"
            "hines-product-catalog.pdf",
            "https://www.revzilla.com/motorcycle/vance-hines-power-duals-"
            "headers-for-harley-touring",
        ],
    },
    # section 31: the row is SC-Project's Oval pair Y09A-12C, listed for the
    # 2009-2014 R1 only (exhaust_identity.py); section 19 had kept every R1
    "SCP-R1-FULL": {
        "add": {"models": ["YZF-R1 (2009-2014)"]},
        "fits": (
            "SC-Project Oval slip-on pair Y09A-12C: YZF-R1 2009-2014 only "
            "(no SC-Project exhaust for earlier R1s; the FZ1 Fazer has its own)"
        ),
        "urls": [
            "https://shop.sc-project.com/en/brands/yamaha/yzf-r1-2009-2014/"
            "y09a-12c-pair-of-oval-carbon-exhaust",
            "https://dealer.sc-project.com/en/brands/yamaha/yzf-r1-2009-2014/"
            "y09a-12t-pair-of-oval-titanium-exhaust",
            "https://dealer.sc-project.com/en/brands/yamaha/fz1-fazer-2006-2016",
        ],
    },
    # section 40: SC-Project's MV Agusta 800 triples (fit_checks.py marks the
    # bikes the maker's list covers without naming)
    "SCP-SC1R-MV-B3": {
        "add": {"models": ["F3 800 (2014-2025)", "F3 RR (2024-2026)"]},
        "fits": (
            "SC-Project SC1-R carbon M08B-91C: MV Agusta F3 800 (2017-2024), "
            "and the F3 RR the range covers (SC-Project sells the Dragster 800 "
            "the CR-T M08D-LT36T)"
        ),
        "urls": [
            "https://shop.sc-project.com/en/brands/mv-agusta/f3-800-2017-2023-"
            "eas-abs-rc/m08b-91c-sc1-r-carbon-exhaust",
            "https://shop.sc-project.com/en/brands/mv-agusta",
        ],
    },
    "SCP-M02-38C": {
        "add": {
            "models": [
                "Brutale 800 Dragster (2016-2023)",
                "Dragster 800 RR (2018-2026)",
            ]
        },
        "fits": (
            "SC-Project CR-T titanium M08D-LT36T: MV Agusta Dragster 800 (no "
            "model years printed; the Brutale 800 has its own M08C-LT36T)"
        ),
        "urls": [
            "https://shop.sc-project.com/en/brands/mv-agusta/dragster-800/"
            "m08d-lt36t-cr-t-titanium-exhaust-with-welded-sector-link-pipe",
            "https://shop.sc-project.com/en/brands/mv-agusta/brutale-2016-2023-"
            "2024-675-800-rr",
        ],
    },
    "REM-R1250GS-SLP": {
        "add": {"models": ["R 1250 GS (2019-2025)"]},
        "fits": "Remus R 1250 GS slip-on: R 1200 GS / R 1250 GS / Adventure",
        "urls": [
            "https://www.revzilla.com/motorcycle/remus-hexacone-slip-on-exhaust-"
            "bmw-r1200gs-r1250gs-adventure-2013-2022",
            "https://www.happy-trail.com/remus-2019-bmw-r-1250-rt-black-hawk-"
            "stainless-steel-race-slip-on-64583-088119.html",
        ],
    },
    "DNA-M1KRR-AF": {
        "add": {
            "models": [
                "S 1000 RR (2019-2024)",
                "M1000RR (2021-2024)",
                "M 1000 XR (2024-2026)",
            ]
        },
        "fits": (
            "DNA P-BM10S20-0R: S 1000 RR 2019 on, M 1000 RR 2021-2024, "
            "M 1000 XR 2024 on (also S 1000 R, M 1000 R, S 1000 XR)"
        ),
        "urls": [
            "https://www.cyclegear.com/parts/dna-air-filter-bmw-s1000rr-s1000r-"
            "m1000rr-m1000xr-s1000xr-2019-2025",
            "https://bt-moto.com/product/19-26-bmw-s1000rrrxr-dna-high-flow-air-filter",
        ],
    },
    "AR-S1KRR-PR": {
        "add": {"models": ["S 1000 RR (2015-2018)", "S 1000 RR (2019-2024)"]},
        "fits": "Arrow S 1000 RR Pro-Race full system (71204CP: S 1000 RR 2019-2024)",
        "urls": ["https://www.hurtlegear.com.au/71204CP"],
    },
    "BMC-NS200-AF": {
        "add": {"models": list(_NS200)},
        "fits": "BMC FM828/20: Pulsar 200 NS / AS, 2012-2019",
        "urls": [
            "https://www.bmcairfilters.com/en/products/engine-filter/bike/panel/"
            "fm828-20",
            "https://underthehood.co.in/products/bmc-air-filter-fm828-20-bajaj-"
            "pulsar-ns200-bs3-bs4-as200-jl581009",
        ],
    },
    "KH-EX-NS200-FULL": {
        "add": {"models": [*_NS200, "Pulsar RS 200 (2015-2024)"]},
        "fits": "Pulsar NS 200 full system: Pulsar NS 200 and RS 200",
        "urls": ["https://lrlmotors.com/products/rogue-for-pulsar-200-ns-rs"],
    },
    "GPR-EVO4-HIM": {
        "add": {"models": ["Himalayan 411 (2016-2023)", "Himalayan 450 (2024)"]},
        "fits": "GPR Himalayan slip-on: Himalayan 411 / 450 (Scram 411 has its own)",
        "urls": [
            "https://www.brixiamoto.com/en/gpr-motorcycle-exhaust-silencer-e5-"
            "roy-9-cat-albe5-1598474.html",
        ],
    },
    "BMC-RFD180-GSXR": {
        "add": {"models": ["Hayabusa (2008-2012)"]},
        "fits": (
            "BMC FM529/04RACE: Suzuki Hayabusa 1300, 2008-2020 (BMC sells "
            "FM204/11 for 1999-2007, FM01131RACE for 2021 on, FM530/04 for "
            "the B-King)"
        ),
        "urls": [
            "https://www.bmcairfilters.com/en/esp/race-bike-filters/"
            "fm529-04race/708/art",
            "https://fidanza.com/bmc-07-12-suzuki-b-king-1300-replacement-"
            "air-filter-fm530-04",
            "https://www.mpartz.com/airfilter-bmc-suzuki-king-08-p-19082",
        ],
    },
    "PCV-RE650": {
        "add": {"models": [_RE_INTERCEPTOR, _RE_GT]},
        "fits": (
            "Dynojet 27-003 Power Commander V: Royal Enfield Interceptor 650 "
            "and Continental GT 650"
        ),
        "urls": [
            "https://royalenfield.arhcustom.co.uk/product/dynojet-power-"
            "commander-v-for-2019-royal-enfield-650-twins-27-003",
            "https://www.happy-trail.com/power-commander-6-pc6-27003.html",
        ],
    },
    "KAN-RE650-RF": {
        "add": {"models": [_RE_INTERCEPTOR, _RE_GT, "Bear 650 (2024-2025)"]},
        "fits": (
            "K&N RO-6518: Royal Enfield Interceptor 650, Continental GT 650 "
            "and Bear 650"
        ),
        "urls": ["https://www.cyclegear.com/parts/kn-air-filter-ro-6518"],
    },
    "ZRD-CONICAL-RE": {
        "add": {"models": ["Bullet 500 (2008-2020)"]},
        "drop": {"displacement_min_cc": 340, "displacement_max_cc": 400},
        "fits": (
            "Zard 'Conical' slip-on ZRE533S10SSR: Royal Enfield Bullet 350 / 500 "
            "2006-2009 (the catalog's Bullet 500 2008-2020 overlaps; Zard sells "
            "the Meteor 350 and HNTR 350 their own slip-ons)"
        ),
        "urls": [
            "https://officineitalianezard.it/en/bullet-350-500/147-bullet-350-500-"
            "exhaust-slip-on-2006-2009.html",
            "https://officineitalianezard.it/en/99-royal-enfield",
        ],
    },
    # section 54
    "SS-GN-RE650-V2": {
        "add": {
            "models": ["Interceptor 650 (2018-2024)", "Continental GT 650 (2018-2024)"]
        },
        "drop": {"displacement_min_cc": 640, "displacement_max_cc": 660},
        "fits": (
            "S&S tapered cone slip-on muffler set 1740024/B: Royal Enfield 650 "
            "Twins 2019-2022, i.e. the Interceptor 650 and Continental GT 650 "
            "(Royal Enfield accessory 1990462: INT 650, Continental GT 650); S&S "
            "lists no exhaust for the Super Meteor, Shotgun, Bear or Classic 650"
        ),
        "urls": [
            "https://sscycle.com/products/50-state-legal-stainless-muffler-set-"
            "for-royal-enfield-650-twins",
            "https://www.royalenfield.com/us/en/gma/sands-exhaust-slip-on-"
            "silencers-pair-1990462",
        ],
    },
    "MWR-PRO-KTM390": {
        "add": {
            "models": [
                "Duke 390 (2013-2016)",
                "Duke 390 (2017-2023)",
                "390 Duke Gen 3 (2024-2026)",
                "RC 390 (2022-2024)",
                "RC 390 Gen 3 (2024-2026)",
                "Svartpilen 401 (2020-2024)",
                "Vitpilen 401 (2020-2024)",
            ]
        },
        "drop": {"displacement_min_cc": 375},
        "fits": (
            "MWR KTM 390 filters: Duke 390 2012-2024 and RC 390 2015-2024 "
            "(MC-050-15, MC-050-17-R), and the Husqvarna 401s the row names"
        ),
        "urls": [
            "https://www.motopoto.com/collections/mwr-air-filters/products/mc-050-15",
            "https://moto-parts.ch/en/ktm/26714-mwr-full-race-airfilters-ktm-"
            "duke-125-200-390-2017-rc-125-250-390-2022-.html",
        ],
    },
    # section 55: S&S Grand National slip-ons are sold per model family; the
    # FTR 1200 S's (550-0854) is its own row, SS-FTR1200-SLIP
    "SS-GN-RE": {
        "add": {"models": _GN_SLIP_ON_BIKES},
        "drop": {"displacement_min_cc": 800},
        "fits": (
            "S&S Grand National slip-on mufflers: Harley-Davidson Sportster "
            "2014-on (550-1001), Nightster 2022-2024 (550-1074), Sportster S "
            "2021-2024 (550-1111), M8 Softail Street Bob, Low Rider S / ST and "
            "Breakout (550-0754B, 550-1159), Fat Bob 2018-2023, M8 Touring "
            "2017-on (550-0693); Indian Scout 2019-2024 and every 2025 Scout "
            "(550-1121). None for the Pan America, V-Rod, or Indian Chief, "
            "Challenger, Chieftain and Pursuit"
        ),
        "urls": [
            "https://www.sscycle.com/products/grand-national-ece-slip-on-mufflers-"
            "black-with-black-end-cap-for-2014-up-h-d-sportster-models",
            "https://www.sscycle.com/products/grand-national-nightster-black-4-5-"
            "slip-on-muffler-for-2022-nightster/",
            "https://shop.lifestylecycles.com/products/s-s-cycle-4-grand-national-"
            "slip-on-muffler-stainless-steel-sportster-s-550-1111",
            "https://www.arhcustom.com/product/s-s-cycles-grand-national-slip-on-"
            "mufflers-in-black-for-harley-davidson-2018-2024-m8-softail-models-"
            "550-0754b",
            "https://www.jpcycles.com/product/ss-cycle-muffler-grand-national-4-"
            "slip-on-for-harley-softail-2025",
            "https://www.revzilla.com/motorcycle/ss-grand-national-slip-on-"
            "mufflers-for-harley-softail-fat-bob-2018-2020",
            "https://www.sscycle.com/feature/grand-national-touring-slip-on-mufflers",
            "https://www.revzilla.com/motorcycle/ss-cycle-grand-national-slip-on-"
            "mufflers-for-indian-scout-2019-2023",
            "https://www.sscycle.com/products/grand-national-slip-on-muffler-for-"
            "2025-indian-scout-black/",
            "https://www.sscycle.com/shop-my-ride/2025/indian",
        ],
    },
    # section 66: Trask's turbo systems are for Twin Cam, M8 and 2007-2022
    # Evo Sportster Harley-Davidsons, and the V-Rod
    "TRASK-VT-TURBO": {
        "add": {
            "manufacturers": ["Harley-Davidson", "Indian"],
            "models": _TRASK_TURBO_BIKES,
        },
        "fits": (
            "Trask turbo systems: Stage 1 for 88-114 cu in and 1200 cc motors, "
            "Stage 2 for 117 cu in and larger, 'all Delphi EFI H-D models "
            "including 2002-2017 Twin Cams, 2017-2026 Milwaukee 8s, 2007-2022 "
            "Evo Sportsters' (Sportster kit 'designed for 1200cc or larger', "
            "product page '2007+ Sportster'); a V-Rod turbo kit page. None "
            "named for the Revolution Max Sportster S, Nightster or Pan "
            "America; no Indian turbo kit found"
        ),
        "urls": [
            "https://traskperformance.com/pages/trask-turbo-systems",
            "https://traskperformance.com/products/trask-sportster-turbo",
            "https://traskperformance.com/pages/sportster-turbo-kits",
            "https://www.traskperformance.com/pages/v-rod-turbo-kits",
        ],
    },
}


def _loads(v):
    if not v:
        return {}
    return json.loads(v) if isinstance(v, str) else dict(v)


def named_fitment(part_number: str, rules: dict | None) -> dict | None:
    """The row's family rule with the maker's list applied.

    The family match is kept, gains the keys in ``add`` and loses the keys in
    ``drop``; the description states the maker's fitment. A row whose rules
    are not a family match is returned unchanged.
    """
    f = NAMED_FITMENT[part_number]
    if not rules or rules.get("tier") != "family":
        return rules
    out = json.loads(json.dumps(rules))
    match = out.setdefault("match", {})
    for key, value in f["add"].items():
        match[key] = list(value)
    for key in f.get("drop", {}):
        match.pop(key, None)
    out["description"] = f"{f['fits']} (the maker's fitment)"
    return out


def apply_named_fitment(conn, *, min_id: int = 0, dry_run: bool = False) -> dict:
    """Narrow the rows in ``NAMED_FITMENT`` to the maker's fitment.

    Only rows with ``id > min_id`` are touched. Idempotent. Returns
    ``{"changed", "unchanged", "missing"}`` (part numbers).
    """
    changed, unchanged, missing = [], [], []
    for pn in NAMED_FITMENT:
        rows = conn.execute(
            "SELECT id, fitment_rules FROM parts WHERE part_number = ?", (pn,)
        ).fetchall()
        if not rows:
            missing.append(pn)
            continue
        for row_id, rules_json in rows:
            if row_id <= min_id:
                continue
            before = _loads(rules_json)
            after = named_fitment(pn, before)
            if after == before:
                unchanged.append(pn)
                continue
            changed.append(pn)
            if not dry_run:
                conn.execute(
                    "UPDATE parts SET fitment_rules=?, "
                    "updated_at=CURRENT_TIMESTAMP WHERE id=?",
                    (json.dumps(after), row_id),
                )
    if not dry_run:
        conn.commit()
    return {"changed": changed, "unchanged": unchanged, "missing": missing}
