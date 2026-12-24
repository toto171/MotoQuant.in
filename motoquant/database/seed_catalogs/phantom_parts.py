"""
MotoQuant — parts rows with no real product behind them (Dec 2026)
=================================================================

The December 2026 mod audit (``reports/mod_audit_2026_12.md``, sections 27
to 29, 31, 33 to 39, 41, 50, 53, 61, 63, 67, 68, 69, 74, 76, 77, 78, 81 and 83) found catalog rows that name a product its maker
does not sell.
Each was looked for twice, the second time by a fresh reader given only the maker,
product and bike (``scripts/mod_evidence_2026_12.json``, "phantom_parts");
neither search found the product. Following the owner's rule for catalog
bikes with no real bike behind them (``scripts/patch_2026_12_01_remove_phantoms.py``),
these rows are removed: the seed sources carry a tombstone comment where each
row was, and ``scripts/patch_2026_12_15_remove_phantom_parts.py`` deletes them
from an existing database. To restore one, put its seed entry back from git
history and drop it from ``REMOVED_PARTS``.

Rows whose maker does sell the product under another name or part number
are renamed to it instead (``exhaust_identity.py``). Two-stroke chamber
rows whose maker sells no chamber for the bike take the chamber another maker
sells for it, where a page names the bike (``chamber_makers.py``). A related product that
fits no catalog bike the row fits is no such rename: the H'ness CB350 row is
removed, because Akrapovic's slip-on on that platform is listed for the
Japanese GB350S only. A universal part named for one bike stays, renamed as
the universal part, where the bike can take it and its size suits the
engine (``two_stroke_renames.py``); otherwise it is removed here.

From section 51 a row is removed only where a source that would show the
product, such as the maker's own catalogue or a dealer's list of the maker's
parts, could be read and does not show it. Where the channels such a seller
uses (its own site, marketplaces, social media) could not be read, the row
stays, marked unverified (``unverified_parts.py``); section 51 restored five
rows removed in sections 49 and 50 on that rule. Section 52 applied it to
the 26 removals of sections 29 and 33: twenty stay removed, because the
maker's own range or model list was read and lacks the product; four come
back unverified (Two Brothers' VMAX 1700 system, Moto Tassinari's RGV250 /
NSR250 reed cage, Barikit's and RD Stuff's RX parts); two come back as the
real product their maker sells (HPI's RS 125 ignition kit, Zeeltronic's
NSR250 ignition and power-valve unit).

Section 53 removes HP Corse's "Hydroform RE 350 Series": HP Corse's own
Royal Enfield list (its model menu) and its dealers name the Himalayan 410
and 450 and the Guerrilla 450 only, and its Hydroform silencers are sold for
other makers' bikes.

Section 61 removes four turbo and supercharger kits whose makers sell no
motorcycle kit: HKS's "GT Turbo Kit 10 PSI" (every four-stroke from 600 cc)
and "Turbo Kit Yamaha R1 / MT-10", Vortech's "V3 Supercharger Moto Kit" and
The Blower Shop's "500+ HP Supercharger". HKS's own turbo and supercharger
ranges, Vortech's own shop and site search, and The Blower Shop's own site
and two dealers' lists of its blowers were read: car, truck and marine kits
only. Kraftwerks' "C-1" row stays, marked unverified (``unverified_parts.py``):
Kraftwerks did make a Harley-Davidson Big Twin kit, and its own site could
not be read.

Section 63 removes two more turbo kits named for one bike. "ORP Twin-Turbo
Hayabusa Drag Kit": no maker called ORP turns up, and the Hayabusa turbo
kits that do (RCC's Stage 1 and 2, HTP's "HyperBusa") are single-turbo
kits from other makers. "Garrett G25 Turbo Ducati Panigale V4": Garrett's
own performance catalogue lists turbochargers, intercoolers, wastegates and
car kits, and Garrett's own article on a turbo Hayabusa names HTP as the
kit's maker, Garrett as the turbo's; no Panigale V4 turbo kit from anyone
was found.

Section 67 removes "TTS Supercharger BMW S1000RR". TTS Performance
(Silverstone, UK) is real and sells Rotrex centrifugal supercharger kits for
motorcycles, but its own shop and Rotrex's list of its motorcycle kits name
Harley-Davidson, Honda, Kawasaki, Suzuki, Triumph and Yamaha bikes only: no
BMW, and no screw-type blower as the row claimed. A fresh reader found no
S 1000 RR supercharger or turbo kit from any maker.

Section 68 removes "Holley Sniper 75-Shot Hayabusa Direct". Holley sells
nitrous under its NOS brand, and NOS's "Sniper" kits are car kits: plates for
four-barrel carburettors and multi-fit EFI kits for eight-cylinder engines.
NOS's motorcycle kit for four-cylinder four-strokes over 700 cc (03008NOS, a
wet fogger kit) is the kind row NOS-WET-60-LITRE already stands for on the
Hayabusa.

Section 69 removes two more nitrous kits named for a bike or a market.
"Nitrous Express Wet 50-Shot R1 Kit": Nitrous Express's own motorcycle pages
name only the 2008-on Hayabusa, the ZX-14 and the Harley Softail; its kits for
other bikes are sold by cylinder count, and two of those (NX-20-WET,
NX-40-DRY) already fit every R1. "Schnitz Racing NX 50-Shot Indian Market
Kit": Schnitz Racing's own store lists thirteen nitrous kits, all from Nitrous
Express or MPS, and none for the Royal Enfield, Yamaha or other bikes the row
fitted.

Section 74 reads Nitrous Express's whole motorcycle category (two pages, 36
kits) and removes four rows. Three name kits NX does not sell: a "20 HP Wet
Kit", a "Micro Bottle 15 HP Kit" and a "Dual-Stage 60 HP Kit"; NX's
sportbike kits are sold by cylinder count (Proton, Mainline, Piranha, SSV
and the 62000 dry kit, which takes the row NX-40-DRY). The fourth,
"NX V-Twin Piranha Wet Nitrous Kit" (60022P), is real but printed as a
single-nozzle kit "for 2-cylinder engines with a single carburetor", and
every bike the row fitted is fuel injected.

Section 83 goes through the 81 product leads of the Duet reads. 35 rows go:
the maker's own list, catalogue or product menu was read and lacks the
product (Translogic, Bonamici, Barnett, Hinson, Carbonin, HP Corse, K-Tech,
KYB, Showa, Aeromotive, Bosch Motorsport, Galfer, Radium, DNA, Brock's), or
the product is one another row already stands for (Translogic's Intellishift,
Dynojet's quick shifter module, HealTech's iQSE). Three are rows sections 52
and 54 had left unverified: Arrow's brand list, Barikit's catalogue and Moto
Tassinari's model pages could now be read. Rows whose maker sells the real
product for the same bikes are renamed (``product_names.py``).
"""

from __future__ import annotations

# part_number -> (what the row claimed, why it goes)
REMOVED_PARTS: dict[str, tuple[str, str]] = {
    "AKR-RE650-SLP": (
        "Akrapovic slip-on, Royal Enfield Interceptor 650 (and the other 650 twins)",
        "no Akrapovic exhaust for any Royal Enfield 650 found; RE 650 slip-ons "
        "are sold by S&S (Royal Enfield's partner), LeoVince, SC-Project, GPR",
    ),
    "AKR-SO-AEROX": (
        "Akrapovic race slip-on, Yamaha Aerox 155",
        "no Akrapovic exhaust for the Aerox / NVX 155 found (Akrapovic's Yamaha "
        "scooter line is X-MAX, TMAX, Tricity); only unbranded 'Akrapovic' copies",
    ),
    "AKR-CB350-FULL": (
        "Akrapovic full system, Honda H'ness CB350 (and CB350RS)",
        "no Akrapovic exhaust for the H'ness CB350 or CB350RS found; Akrapovic's "
        "only product on this platform is the Slip-On Line (SS) S-H3SO12-HBFGSS, "
        "listed for the Honda GB350S (2025-26) only, a bike not in the catalog "
        "(section 28)",
    ),
    # section 29: the ADV / cruiser exhaust catalog (adv_cruiser_exhausts.py);
    # TBR-VMAX1700-M1FS restored in section 52 (unverified_parts.py)
    "SCP-CRM-VS650-FS": (
        "SC-Project 'CR-M' carbon full system, Suzuki V-Strom 650",
        "SC-Project lists no exhaust for the V-Strom 650 (its Suzuki pages are "
        "the V-Strom 800 DE / SE, 1000 and 1050) and has no CR-M line",
    ),
    "SCP-CRT-VER1K-FS": (
        "SC-Project 'CR-T' titanium full system, Kawasaki Versys 1000",
        "SC-Project's only Versys page is the 2007-2011 Versys 650 (Oval "
        "silencer); its CR-T is a slip-on line",
    ),
    "SCP-CRM-F850GS-FS": (
        "SC-Project 'CR-M' carbon full system, BMW F 850 GS",
        "SC-Project lists the F 650 / 800 / 900 GS, not the F 850 GS, and has no "
        "CR-M line",
    ),
    "LCE-VMAX1700-DRAG": (
        "'LCE Racing' drag exhaust, Yamaha VMAX 1700",
        "no LCE Racing maker and no such VMAX 1700 exhaust found (VMAX 1700 "
        "exhausts: Hindle, Akrapovic, Voodoo)",
    ),
    "AP-ROCKET3-FS": (
        "Agency Power full system, Triumph Rocket 3 (2020 on)",
        "Agency Power makes car and UTV exhausts; nothing for any motorcycle",
    ),
    "TOCE-ROCKET3-SLIP": (
        "Toce slip-on, Triumph Rocket 3 (2020 on)",
        "Toce's Triumph page lists only the Street Triple 765 and Daytona "
        "675 / Moto2 765",
    ),
    "FMF-502C-SLIP": (
        "FMF Powercore IV slip-on, Benelli 502C",
        "FMF makes off-road exhausts; Benelli 502C exhausts come from MIVV and GPR",
    ),
    "VH-FTR1200-2IN1": (
        "Vance & Hines 2-into-1 full system, Indian FTR 1200",
        "no Vance & Hines FTR exhaust found (its Indian line is Scout "
        "slip-ons); FTR full systems come from S&S, Akrapovic, Toce, Zard",
    ),
    "COBRA-SCOUT-SLIP": (
        "Cobra 'Speedster' slip-on, Indian Scout",
        "Cobra's own Scout (2015-22) page lists no exhaust, and its Speedsters "
        "are Harley parts",
    ),
    "KN-RC2910-R1": (
        "K&N 'Power Kit RC-2910', Yamaha YZF-R1",
        "no K&N part RC-2910 found; K&N's RC numbers are universal clamp-on "
        "filters and its R1 elements are YA- numbers (YA-1004, YA-1007, YA-1015)",
    ),
    "PRM-HAYABUSA-INT": (
        "'ProRam' intake system, Suzuki Hayabusa",
        "no ProRam Hayabusa intake and no ProRam / Pro-Ram intake brand found",
    ),
    "SS-STEALTH-X440": (
        "S&S Stealth air cleaner, Harley-Davidson X440",
        "S&S lists Stealth air cleaners for Harley Big Twins, Sportsters, Street "
        "500/750 and Milwaukee-Eight only; nothing for the X440",
    ),
    # section 31: SC-Project rows checked against SC-Project's own site
    "SC-SC1R-KTM": (
        "SC-Project SC1-R slip-on, KTM / Husqvarna / Bajaj 200-400 cc",
        "SC-Project lists no exhaust for the KTM 390 / 250 Duke or RC 390 and "
        "none for any Bajaj; its SC1-R KTM codes are for the 790 / 890 / 990 "
        "Duke, 790 Adventure and 1290 / 1390 Super Duke; 'SC Project style' "
        "cans sold in India are other makers' replicas",
    ),
    "SCP-CRM-1K": (
        "SC-Project 'CR-M' full system, generic 1000 cc superbikes",
        "SC-Project has no CR-M line, and its GSX-R1000 and YZF-R1 pages list "
        "slip-ons only",
    ),
    "SCP-1K-GP-C": (
        "SC-Project 'GP' full carbon full system, generic 1000 cc superbikes",
        "SC-Project sells no full system for the GSX-R1000 or YZF-R1; its only "
        "GP item there is the GP70-R titanium silencer (GSX-R1000 2017-2020)",
    ),
    # section 33: the two-stroke catalog (two_stroke.py); MT-VF3-GP250,
    # BAR-REED-RX, HPI-STATOR-RS-GP, RDS-JET-RX and ZT-PPV-RCV-MC21 restored
    # in section 52 (unverified_parts.py)
    "NOVA-SAPC-RGV-VJ22": (
        "Nova SAPC Powervalve Controller RGV250 VJ22",
        "Nova Racing makes gearboxes, no SAPC; the VJ22 controller found is Zeeltronic's PDCI-20V",
    ),
    "MILL-KTM-300-HEAD": (
        "Millennium Technologies Mill-Tek Race Head KTM 300",
        "Millennium Technologies plates cylinders and makes no 'Mill-Tek' head",
    ),
    "WIS-HEAD-RD-350": (
        "Wiseco High-Comp Head Insert RD350",
        "Wiseco sells RD350 pistons and gaskets, no head insert",
    ),
    "ATH-CR500-HEAD": (
        "Athena Big-Bore Head CR500R",
        "Athena sells CR500R gaskets, no big-bore head",
    ),
    "TM-RGV250-HEAD": (
        "TM Race Head RGV250",
        "TM Racing makes its own bikes' parts, nothing for the RGV250",
    ),
    "REX-CR500-IGN": (
        "Rex's Ignition Upgrade CR500R",
        "Rex's Speedshop lists no CR500R ignition (the CR500 ignition found is HPI's)",
    ),
    "VAPE-RX-CDI": (
        "Vape CDI Ignition RX100 / RX135",
        "Vape lists RD, R5, DS7 and DT ignitions, none for the RX100 / RX135",
    ),
    "DJ-2T-RD-400": (
        "Dynojet Stage 2 Jet Kit RD350 / RD400",
        "Dynojet lists no RD350 / RD400 kit (its two-stroke Yamaha kit is for the RZ350)",
    ),
    "DJ-2T-RGV-250": (
        "Dynojet Stage 3 Jet Kit RGV250",
        "Dynojet lists no RGV250 kit",
    ),
    "DJ-2T-RS125": (
        "Dynojet Stage 2 Jet Kit Aprilia RS125",
        "Dynojet lists no RS125 kit",
    ),
    # section 34: a two-stroke chamber row with no chamber from any maker
    "JM-YEZDI-250": (
        "Jolly Moto expansion chambers, Yezdi 250 Classic",
        "JollyMoto (JL Exhausts) sells no Jawa or Yezdi exhaust, and no chamber "
        "for the Yezdi 250 Classic was found from any maker",
    ),
    # section 36: carburettor rows with no carb the bike could take
    "KEI-PWK-38-KTM": (
        "Keihin PWK 38 carburettor, KTM 300 EXC (fits the 300 EXC TPI and 250 SX)",
        "the catalog bikes have no carburettor to replace (the 300 EXC TPI and "
        "2023-24 250 SX are injected) or carry a Mikuni TMX 38 (2020-22 250 SX); "
        "the PWK 38 is listed for the 1996-99 KTMs and Honda/Suzuki ATVs",
    ),
    "MIK-VM-34-RD500": (
        "Mikuni VM 34 twin carbs, Yamaha RD500LC / RZV500R",
        "Mikuni's VM34 is a single universal carb listed for small engines; no "
        "VM34 set exists for the RD500 / RZV500R V4, which runs four 26 mm Mikunis",
    ),
    # section 37: the last chamber row with no chamber behind it
    "TYGA-NS400R-EX": (
        "Tyga expansion chambers, Honda NS400R",
        "Tyga sells only silencers for the NS400R (EXPS-0169), and no chamber "
        "for the bike was found from any maker",
    ),
    # section 38: the last pod-filter row, under the universal-part rule
    "KOSO-CONE-SEA": (
        "KOSO cone intake filter for 'SE Asia 150' bikes (fit every catalog bike "
        "up to 165 cc on a 428 chain: 58 bikes)",
        "KOSO sells no cone filter for 125-165 cc motorcycles; its universal pod is "
        "a 35 mm angled scooter pod for 12-21 mm carbs, a size for no fitted bike, "
        "and most fitted bikes are injected",
    ),
    # section 39: generic class rows whose maker sells no universal product
    # of that kind
    "AU-RACE-300": (
        "Austin Racing 'Racing Slip-On 300cc+' for every four-stroke single "
        "280-450 cc (53 bikes)",
        "Austin Racing sells no universal slip-on: its range is bike-specific "
        "exhausts (KTM Duke 390 the only fitted bike it lists), dB killers and "
        "tuning devices",
    ),
    "AR-IND400": (
        "Arrow 'Indian 400cc Street Full System' for every single 380-450 cc "
        "(11 bikes)",
        "Arrow sells no universal full system and no full system for any fitted "
        "bike; it lists bike-specific slip-ons for the Speed 400 / Scrambler 400 "
        "X, the 2024 Duke 390 and the Kove 450 Rally (with a mid-pipe), and a "
        "universal silencer only, not a full system",
    ),
    # section 41: generic exhaust rows whose maker does not exist, or sells
    # that kind of exhaust for none or almost none of the bikes they fit
    # (the coordinator's maker-line rule, 15 Dec 2026)
    "ASH-RACE-1K": (
        "Asheville 'Race Slip-On 1000cc' for every 990-1050 cc sport inline four "
        "(42 bikes)",
        "no motorcycle exhaust maker called Asheville exists (Asheville is a "
        "city in North Carolina)",
    ),
    "MIV-600-FS": (
        "MivaCorp 'Full System 600cc' for every 550-650 cc sport inline four "
        "(16 bikes)",
        "no exhaust maker called MivaCorp exists (Miva is e-commerce software; "
        "Mivv is a different company, not named by the row)",
    ),
    "YOSH-R77-600": (
        "'Yosh' R-77 600cc slip-on for every 550-650 cc sport inline four "
        "(16 bikes), Rs 2,800 from an IndiaMART wholesaler",
        "the listing is an unbranded 'R-77 Yoshimura' can (1 kg, no fitment, no "
        "size, no claim to be genuine) at Rs 2,800; Yoshimura's own R-77D "
        "slip-on for the GSX-R600/750 is USD 719, so the row names no product "
        "Yoshimura sells at that price, and the can's fit on any bike is unknown",
    ),
    "AU-250-RACE": (
        "Austin Racing 'Racing 250cc Slip-On' for every four-stroke of 240-320 cc "
        "(42 bikes)",
        "Austin Racing sells no universal slip-on; of the 42 bikes its catalogue "
        "lists only the Ninja ZX-25R (and the 2024 on Duke 250, not the "
        "catalog's 2017-2023 bike), so it sells the kind for almost none",
    ),
    "FMF-300-FULL": (
        "FMF 'Powercore 300cc Full' system for every four-stroke single of "
        "280-370 cc (30 road bikes)",
        "FMF sells no full system for any fitted bike; its catalogue is "
        "off-road, and its only parts near these bikes are slip-ons for the "
        "KLX300R and CRF250F/300F dirt bikes",
    ),
    # section 49: RB-SHORTY-IN, restored in section 51 (unverified_parts.py)
    # section 50: the small-bike exhausts of the Indian retailer catalog
    # (indian_retailer_depth.py); section 51 restored the other four as
    # unverified (unverified_parts.py)
    "RRP-EX-R15V4-SLP": (
        "Red Rooster Performance slip-on, Yamaha R15 V4 (fitted the R15 V3, "
        "R15 V4, R15M and Exciter 155), Rs 17,500",
        "Red Rooster Performance is real, but its catalogue (230 items) and "
        "three dealers' Red Rooster lists (67, 14 and 12 items) show no exhaust "
        "for any R15, R15M, MT-15 or Exciter; its only Yamaha product is the "
        "Aerox 155 'Luna' (a 2013 article on its R15 V1/V2 turbo kit project "
        "mentions a custom exhaust; the row fitted the R15 V3 and later)",
    ),
    # section 53: the Royal Enfield 350 slip-ons of seed.py
    "HPC-HYDRO-RE350": (
        "HP Corse 'Hydroform RE 350 Series' slip-on (fitted the Classic 350, "
        "Meteor 350, Hunter 350, Thunderbird 350, Bullet 350, Goan Classic 350 "
        "and Classic 350 Halcyon), Rs 28,500",
        "HP Corse's own Royal Enfield list names the Himalayan 410, Himalayan "
        "450 and Guerrilla 450 only; its dealers (WRS, Sixrace) list the same; "
        "HP Corse's Hydroform silencers are for other makers' bikes",
    ),
    # section 61: generic turbo / supercharger kits (seed.py, drag_specific.py)
    "HKS-GT-10": (
        "HKS 'GT Turbo Kit 10 PSI' (fitted every four-stroke from 600 cc, 304 "
        "catalog bikes), Rs 2,80,000",
        "HKS's own turbo range (Sports Turbine, Full Turbine, Bolt On and GT "
        "kits) and its supercharger kits are for cars; hksusa.com lists car "
        "products only; no HKS motorcycle kit found",
    ),
    "HKS-R1-TURBO": (
        "HKS 'Turbo Kit Yamaha R1 / MT-10' (fitted the 2015-on R1, R1M, MT-10 "
        "and MT-10 SP), Rs 3,20,000",
        "HKS's own turbo and supercharger ranges are for cars only; the R1 / "
        "MT-10 turbo kits found are other makers'",
    ),
    "VOR-V3-MOTO": (
        "Vortech 'V3 Supercharger Moto Kit' (fitted every bike from 1000 cc, "
        "103 catalog bikes), Rs 2,50,000",
        "Vortech's own site (home page, shop page 2 of 13, site search for "
        "'motorcycle') shows car, truck and head-unit products only; Summit "
        "Racing's Vortech kits are cars",
    ),
    "BS-500HP-SC": (
        "The Blower Shop '500+ HP Supercharger' (fitted every bike from 1200 "
        "cc, 54 catalog bikes), Rs 3,20,000",
        "The Blower Shop's own home page and its dealers' lists (Hardin "
        "Marine's blower kits, JEGS) show Roots blowers and parts for car and "
        "marine V8s; no motorcycle kit",
    ),
    # section 63: turbo kits named for one bike (drag_specific.py)
    "ORP-TT-GSXR-DRAG": (
        "ORP 'Twin-Turbo Hayabusa Drag Kit' (fitted the Hayabusa Gen1, "
        "2008-2012, 2021-2024 and 25th Anniversary), Rs 8,00,000",
        "no maker called ORP found by two searches; the Hayabusa turbo kits "
        "found are RCC's Stage 1 and 2 (turbokits.com) and HTP's HyperBusa "
        "(Garrett's article), all single-turbo",
    ),
    "GARRETT-G25-PANI-V4": (
        "Garrett 'G25 Turbo Ducati Panigale V4' (fitted the Panigale V4 "
        "2018-2024 and 2025), Rs 4,00,000",
        "Garrett's own performance catalogue lists turbochargers, "
        "intercoolers, wastegates and car kits, no motorcycle kit; Garrett's "
        "own turbo Hayabusa article names HTP as the kit maker; no Panigale "
        "V4 turbo kit from any maker found",
    ),
    # section 67: supercharger kit named for one bike (drag_specific.py)
    "TTS-SC-S1000RR": (
        "TTS Supercharger 'BMW S1000RR' (fitted the S 1000 RR 2015-2018 and "
        "2019-2024, M1000RR, HP4 Race and M 1000 XR), Rs 4,50,000",
        "TTS Performance's own shop and Rotrex's list of TTS motorcycle kits "
        "name Harley-Davidson, Honda, Kawasaki, Suzuki, Triumph and Yamaha "
        "bikes, all Rotrex centrifugal, no BMW; no S 1000 RR supercharger or "
        "turbo kit from any maker found",
    ),
    # section 68: nitrous kit named for one bike (drag_specific.py)
    "HOLLEY-SNIPER-75-GSXR": (
        "Holley 'Sniper 75-Shot Hayabusa Direct' (fitted the Hayabusa Gen1, "
        "2008-2012, 2021-2024 and 25th Anniversary), Rs 65,000",
        "NOS (Holley's nitrous brand) Sniper kits are car kits: square-bore "
        "4-barrel carburettor plates (07001NOS) and 8-cylinder multi-fit EFI "
        "kits (07006NOS); NOS's motorcycle kit for 4-cylinder 4-strokes over "
        "700 cc is the 03008NOS wet fogger, row NOS-WET-60-LITRE's kind; no "
        "Holley or NOS Hayabusa kit found",
    ),
    # section 69: nitrous kits named for a bike or a market (drag_specific.py)
    "NX-WET-50-R1": (
        "Nitrous Express 'Wet 50-Shot R1 Kit' (fitted the YZF-R1 1998-2019 "
        "and R1M), Rs 42,000",
        "Nitrous Express's own motorcycle pages name only the 2008-on "
        "Hayabusa, ZX-14 and Harley Softail; its other kits are sold by "
        "cylinder count (rows NX-20-WET and NX-40-DRY already fit the R1); "
        "no R1 kit found by two searches",
    ),
    "SCHNITZ-NX-50-INDIA": (
        "Schnitz Racing 'NX 50-Shot Indian Market Kit' (fitted the Royal "
        "Enfield 650 twins, YZF-R3, MT-03, RD350 and RD400), Rs 38,000",
        "Schnitz Racing's own store (store.schnitzracing.com/nitrous/"
        "nitrous-kits) lists thirteen kits, all Nitrous Express or MPS, none "
        "for these bikes or the Indian market",
    ),
    # section 74: Nitrous Express's motorcycle category read whole (36 kits)
    "NX-20-WET": (
        "Nitrous Express 'NX Motorcycle 20 HP Wet Kit' (fitted 114 sport rows "
        "from 600 cc), Rs 45,000",
        "Nitrous Express's motorcycle category (nitrousexpress.com, both "
        "pages, 36 kits) sells wet kits by cylinder count (Proton, Mainline, "
        "Piranha, SSV); none is a 20 hp kit; no such kit found by a second "
        "search",
    ),
    "NX-MICRO-15": (
        "Nitrous Express 'NX Micro Bottle 15 HP Kit' (fitted 114 sport rows "
        "from 600 cc), Rs 35,000",
        "no micro-bottle kit in Nitrous Express's motorcycle category (both "
        "pages, 36 kits) or by a second search",
    ),
    "NX-DUAL-60": (
        "Nitrous Express 'NX Dual-Stage 60 HP Kit' (fitted 19 sport rows from "
        "1100 cc), Rs 95,000",
        "no dual-stage kit in Nitrous Express's motorcycle category (both "
        "pages, 36 kits) or by a second search",
    ),
    "NX-60022P": (
        "Nitrous Express 'NX V-Twin Piranha Wet Nitrous Kit' 60022P (fitted 22 "
        "Harley-Davidson and Indian V-twins from 800 cc), USD 993.77",
        "60022P is NX's Two Cylinder Piranha single-nozzle kit, printed "
        "'for 2-cylinder engines with a single carburetor' (summitracing.com, "
        "jets 15/25/35/50); every bike the row fitted is fuel injected, so it "
        "fits none of them",
    ),
    # section 76: two more rows for Rapid Bike's EVO, which RB-EVO-UNIV is
    "RB-EVO-EFI": (
        "Rapid Bike 'EVO EFI Tuning Module' (fitted 414 four-strokes from "
        "250 cc), Rs 48,500, the same price and BikeGear page as RB-EVO-UNIV",
        "Dimsport sells no module of that name: 'EVO EFI tuning module' is a "
        "dealer's description of the Rapid Bike EVO, which row RB-EVO-UNIV "
        "is; one row per product per bike",
    ),
    "RB-EVO": (
        "Rapid Bike 'Evo Piggyback' with fuel and ignition maps, "
        "'traction_control_ready' (fitted 33 sport singles, twins and fours "
        "of 150-400 cc), Rs 48,500",
        "Dimsport's EVO acts on the injectors only (no ignition map, no "
        "traction control; those are the Rapid Bike Racing's), and no "
        "'Evo Piggyback' is sold; the EVO is row RB-EVO-UNIV, which keeps "
        "the bikes Dimsport lists",
    ),
    # section 77: Dynojet's Power Commander 6 under two made-up stage names
    "DJ-PCVI-S1": (
        "Dynojet 'Power Commander PCVI Stage 1 Universal' (fitted 357 "
        "four-strokes from 400 cc), Rs 17,800, a PCV dealer page",
        "Dynojet sells no PCVI and no Power Commander stages: its current "
        "fuel controller is the Power Commander 6, sold per bike, which row "
        "DJ-PC6 is; one row per product per bike",
    ),
    "DJ-PCVI-S2": (
        "Dynojet 'Power Commander PCVI Stage 2 Universal' (fitted the same "
        "357 four-strokes from 400 cc), Rs 17,800, the same PCV dealer page",
        "no Stage 2 Power Commander is sold; the same x1.038 map-device "
        "factor as the Stage 1 row, so a second copy of the Power Commander "
        "6 (row DJ-PC6)",
    ),
    # section 78: K&N's replacement air filter under two more names
    "KN-CRUISE": (
        "K&N 'Cruiser Air Filter' (fitted every cruiser, 48 bikes), Rs 7,200",
        "K&N sells no cruiser filter of its own: its motorcycle filters are "
        "'Replacement Air Filters', one per bike, which row KN-DROP is; one "
        "row per product per bike",
    ),
    "AF-KN-SM": (
        "K&N 'Replacement Air Filter Indian 150-400' (fitted 147 four-strokes "
        "of 145-400 cc), Rs 4,300",
        "the same K&N replacement filter as row KN-DROP, which keeps the "
        "bikes K&N lists; no Indian-market range of that name is sold",
    ),
    # section 81: Amaron sells no lithium two-wheeler battery
    "AM-LIION-HI": (
        "Amaron 'Li-Ion Hi-Performance' battery (fitted 134 bikes), Rs 10,000",
        "Amaron's two-wheeler page names one range, PRO RIDER, a 'VRLA "
        "two-wheeler battery'; no lithium battery there or in a second search",
    ),
    "AMR-LFP-IN-SM": (
        "Amaron 'Lithium LFP Battery 150-400cc Indian' (fitted 140 bikes), Rs 7,200",
        "Amaron's two-wheeler page names one range, PRO RIDER, a 'VRLA "
        "two-wheeler battery'; the 3.5 kg it took off is also more than the "
        "1.6-2.6 kg batteries of these bikes weigh",
    ),
    # section 83: the Duet reads' product leads, each searched twice; where a
    # source that would show the product could not be read, the row stays
    # (unverified_parts.py)
    "TRG-M1KRR-QS": (
        "Translogic 'Quickshifter BMW M1000RR' (fitted 6 BMW fours), USD 484",
        "Translogic's own fitment list (translogicuk.com/quickshifters.php) has one S "
        "1000 RR kit, for 2008-2016, and no M 1000 RR",
    ),
    "TRG-R1-QS": (
        "Translogic 'Quickshifter Yamaha YZF-R1' (fitted 7 R1 rows), USD 484",
        "Translogic sells one quickshifter, the Intellishift, per bike; row "
        "TL-INTELLI-I4 is that product and fits the R1s on Translogic's list; one row "
        "per product per bike",
    ),
    "TL-INT-SEA": (
        "Translogic 'Intellishift SE Asia 150cc' (fitted 38 bikes of 140-165 cc), USD "
        "484",
        "Translogic's own fitment list has no 150 cc bike; its smallest entries are "
        "the Duke / RC 125-390, CBR250R and Ninja 250R",
    ),
    "TL-QS3-BD": (
        "Translogic 'QS Pro III Bidirectional' (fitted 332 bikes from 500 cc), Rs "
        "38,000",
        "Translogic has no QS Pro III ('QS PRO' is Annitori's); its one quickshifter "
        "is the Intellishift, which row TL-INTELLI-I4 is, with Translogic's own "
        "fitment list",
    ),
    "QS-BON-10": (
        "Bonamici 'Racing Quick Shifter' (fitted 56 bikes), USD 130",
        "Bonamici Racing's own product menu lists rearsets, protections, levers, "
        "clip-ons and mirrors, no electronic quickshifter",
    ),
    "DJ-QEM-ENTRY": (
        "Dynojet 'QEM Entry Twins 300-500' (fitted 27 twins), USD 125",
        "Dynojet's quickshifter modules are sold per bike, all for sport fours of 600 "
        "cc and up; none for a 300-500 cc twin",
    ),
    "DJ-QEM-I4": (
        "Dynojet 'QEM Quickshifter Universal I4' (fitted 86 inline fours), USD 125",
        "no universal QEM is sold; the module is Dynojet's Power Commander quick "
        "shifter expansion module, which row DJ-PCQS is and which fits every bike this"
        " row did; one row per product per bike",
    ),
    "HT-IO-HAYABUSA-QS": (
        "HealTech 'iO Quickshifter Suzuki Hayabusa' (fitted the Hayabusa Gen1), USD "
        "340",
        "HealTech has no 'iO'; its quickshifter is the QuickShifter easy (iQSE), which"
        " row HEALTECH-IQSE1-I4 is and which fits the same bike; one row per product "
        "per bike",
    ),
    "BAR-PANIV4R-SIN": (
        "Barnett 'Sintered Clutch Kit Ducati Panigale V4R' (fitted the Panigale V4 "
        "rows), Rs 14,200",
        "Barnett's own Panigale V4 page has a Kevlar plate kit and a spring kit for "
        "the V4 / V4S, no sintered kit and no V4 R",
    ),
    "EBC-CARBON": (
        "EBC 'Pro-Lite Carbon Clutch Kit' (fitted 412 bikes from 300 cc), USD 150",
        "EBC's own clutch pages: its carbon-fibre kit is the off-road DRCF; its street"
        " kits are CK, SRC (Kevlar) and SRK",
    ),
    "HINSON-BTL-KTM-390": (
        "Hinson 'BTL Slipper KTM 390 / Husqvarna 401' (fitted the 390 Duke Gen 3), USD"
        " 1,150",
        "Hinson's product catalogue lists the BTL slipper for off-road bikes only, no "
        "KTM 390 or Husqvarna 401",
    ),
    "HN-BILLET-1K": (
        "Hinson 'Billet Clutch Cover Kit 1000cc+' with a slipper ratio (fitted 22 "
        "bikes), USD 200",
        "Hinson's Billetproof cover list is off-road only (85-500 cc); a cover also "
        "has no slipper mechanism",
    ),
    "CBN-CF-RC390": (
        "Carbonin 'Carbon Fiber Race Fairing KTM RC 390' (fitted 2 RC 390s), Rs 48,000",
        "Carbonin's own shop lists nine makes and no KTM",
    ),
    "HPC-M1KRR-SLP": (
        "HP Corse 'Slip-On BMW M1000RR' (fitted 6 BMW fours), Rs 1,55,000",
        "HP Corse's own BMW model list has no M 1000 RR; its only S 1000 RR entry is "
        "2009-2014",
    ),
    "VH-ELIM-X440": (
        "Vance & Hines 'Eliminator Slip-On HD X440', Rs 22,000",
        "Vance & Hines's Eliminator 300 page lists Milwaukee-Eight Softails only; no "
        "exhaust for the X440",
    ),
    "BYB-HAYABUSA-330": (
        "ByBre 'Sintered Brake Rotors 330mm Suzuki Hayabusa', Rs 8,500",
        "ByBre is Brembo's brand for bikes and scooters under 600 cc, and the "
        "Hayabusa's front discs are 320 mm; 'sintered' describes pads",
    ),
    "GLF-M1KRR-280": (
        "Goldfren 'Brake Rotor 280mm BMW M1000RR' (fitted 6 BMW fours), Rs 7,200",
        "BMW's data sheet gives the M 1000 RR 320 mm front and 220 mm rear discs, so a"
        " 280 mm rotor fits neither end; none listed by Goldfren",
    ),
    "AND-PANIV4R-REAR": (
        "Andreani 'Rear Shock Ducati Panigale V4R' (fitted the Panigale V4 rows), Rs "
        "78,000",
        "Andreani's own Panigale V4 shock list has three shocks, all Öhlins; it makes "
        "none",
    ),
    "KT-35R-COIL": (
        "K-Tech '35R Coilover Kit' (fitted 319 bikes from 600 cc), Rs 65,000",
        "K-Tech's own rear-suspension range lists TRDS, DDS and Razor shocks, no 35R "
        "and no coilover kit",
    ),
    "KYB-GSXR1K-REAR": (
        "KYB 'Rear Shock Suzuki GSX-R1000' (fitted 7 GSX-R1000s), Rs 42,000",
        "KYB Europe's 2026 motorcycle catalogue names the GSX-R1000 for fork seals "
        "only, no rear shock",
    ),
    "SHW-RE650-REAR": (
        "Showa 'Rear Shock Royal Enfield Interceptor 650' (fitted 6 bikes), Rs 18,500",
        "Showa's own aftermarket pages list rear shocks for the Kawasaki Z900 and "
        "Z900RS only",
    ),
    "ARO-GSXR1K-RAIL": (
        "Aeromotive 'EFI Fuel Rail Kit Suzuki GSX-R1000' (fitted 7 GSX-R1000s), Rs "
        "18,500",
        "Aeromotive's own fuel-rail list is for car engines (GM LS, Mitsubishi 4G63, "
        "Acura); no motorcycle",
    ),
    "BSH-PANIV4R-PUMP": (
        "Bosch 'High-Flow Fuel Pump Ducati Panigale V4R' (fitted the Panigale V4 "
        "rows), Rs 8,500",
        "Bosch Motorsport's fuel-pump page lists six pumps, for outside the tank, and "
        "names no motorcycle",
    ),
    "BSH-R1-PUMP": (
        "Bosch 'High-Flow Fuel Pump Yamaha YZF-R1' (fitted 7 R1 rows), Rs 8,200",
        "Bosch Motorsport's fuel-pump page lists six pumps, for outside the tank, and "
        "names no motorcycle",
    ),
    "GF-LOWER-KIT": (
        "Galfer 'Lowering Kit Rear' (fitted 78 sport fours), Rs 35,000",
        "Galfer makes brake parts only (pads, discs, lines); its own site lists no "
        "suspension part",
    ),
    "IRC-520-120-PS": (
        "IRC '520 Chain Pro Street 120L' (fitted 268 bikes), Rs 8,500",
        "IRC (Inoue Rubber) makes tyres and tubes, no chains; 'Pro-Street' is D.I.D's "
        "name for its VX chains",
    ),
    "RAD-HAYABUSA-REG": (
        "Radium Engineering 'Fuel Pressure Regulator Suzuki Hayabusa', Rs 12,500",
        "Radium's own regulator page (20-1100) is a universal car regulator and names "
        "no motorcycle",
    ),
    "RAD-M1KRR-REG": (
        "Radium Engineering 'Fuel Pressure Regulator BMW M1000RR' (fitted 6 BMW "
        "fours), Rs 12,800",
        "Radium's own regulator page (20-1100) is a universal car regulator and names "
        "no motorcycle",
    ),
    "DNA-STAGE2-I4": (
        "DNA 'Stage 2 Intake Kit I4 600+' (fitted 86 inline fours), Rs 6,800",
        "DNA's Stage 2 kits are sold per bike, and its own Stage 2 & 3 lists have no "
        "GSX-R, R6 or R1; no Stage 2 kit for a 600 cc or larger inline four was found",
    ),
    "BR-DRAG-14": (
        "Brock's 'Drag Bar 14-inch' wheelie bar (fitted 4 Hayabusas), Rs 75,000",
        "Brock's Performance buyers guide lists no wheelie or drag bar",
    ),
    "SCH-WB-6IN": (
        "Schnitzer '6 inch Competition Wheelie Bar' (fitted 26 bikes), Rs 38,000",
        "AC Schnitzer sells BMW accessories; Schnitz Racing's own store lists thirty "
        "categories and no wheelie bar",
    ),
    "VD-WB-4IN": (
        "Voodoo Industries '4 inch Wheelie Bar Kit' (fitted 80 bikes), Rs 28,000",
        "the 47 Voodoo Industries products MotoSport lists (exhausts, triple trees, "
        "rearsets, wheels) include no wheelie bar",
    ),
    "AR-RE650-FS": (
        "Arrow 'RE 650 Full System' (fitted 6 Royal Enfield 650 twins), Rs 62,000",
        "Arrow's own brand list has 47 makes and no Royal Enfield; its one Royal "
        "Enfield product is the Himalayan 450 Rally silencer it made with Royal "
        "Enfield",
    ),
    "BAR-REED-RX": (
        "Barikit 'Reed Kit RX100 / RX135' (fitted 3 bikes), Rs 3,500",
        "Barikit's 2023 catalogue: the whole reed section (pages 245-249) has no RX100"
        " or RX135",
    ),
    "MT-VF3-GP250": (
        "Moto Tassinari 'VForce 3 Reed Cage RGV250 / NSR250' (fitted 2 bikes)",
        "all 18 of Moto Tassinari's VForce3 pages for Honda and Suzuki were opened; "
        "none lists the NSR250 or RGV250",
    ),
}


def remove_phantom_parts(conn, *, dry_run: bool = False) -> dict:
    """Delete the rows in ``REMOVED_PARTS`` and their price records.

    Rows are found by part number, so a fresh seed (which no longer carries
    them) finds nothing. Idempotent. Returns ``{"removed", "absent",
    "prices_deleted"}``.
    """
    removed, absent, prices = [], [], 0
    for pn in REMOVED_PARTS:
        ids = [
            r[0]
            for r in conn.execute("SELECT id FROM parts WHERE part_number = ?", (pn,))
        ]
        if not ids:
            absent.append(pn)
            continue
        removed.append(pn)
        if dry_run:
            continue
        for pid in ids:
            prices += conn.execute(
                "DELETE FROM part_prices WHERE part_id = ?", (pid,)
            ).rowcount
            conn.execute(
                "DELETE FROM data_provenance WHERE entity_type = 'part' "
                "AND entity_id = ?",
                (pid,),
            )
            conn.execute("DELETE FROM parts WHERE id = ?", (pid,))
    if not dry_run:
        conn.commit()
    return {"removed": removed, "absent": absent, "prices_deleted": prices}
