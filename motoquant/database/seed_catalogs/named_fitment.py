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

Section 76 narrows **Rapid Bike's EVO fuel controller** (``RB-EVO-UNIV``,
every four-stroke from 300 cc: 403 bikes) to the models Dimsport's Rapid
Bike application list names: 242 bikes. Dimsport sells its add-on modules
per model (an EVO, EVO 2 or Easy kit, by bike) and lists them by make and
model without years, so a listed model keeps every catalog generation that
is fuel injected. The list has no Harley-Davidson, Indian or Indian
commuter make; Royal Enfield's page names only the Continental GT 500 and
Suzuki's has no Hayabusa. Seven 249-296 cc bikes the list names (the
Indonesian 250s, Ninja 300, CRF300L Rally) join the row, which they reached
before only through the EVO's two duplicate rows, removed in the same
section (``phantom_parts.py``). Sibling and ambiguous
names ("Thruxton/Scrambler", "GB 350", "CMX 1100 REBEL DCT", Factory and SE
variants) are marked unverified (``fit_checks.py``).

Section 77 fits **Dynojet's Power Commander 6** (``DJ-PC6``, which reached
108 four- and V4-cylinder sport and naked bikes of 400-1100 cc) to the bikes
Dynojet sells it for. Its two made-up "PCVI Stage 1/2" copies, which reached
every four-stroke from 400 cc, are removed (``phantom_parts.py``), and the
row takes their bikes, less the makes absent from Dynojet's own brand list
(QJ Motor, Norton, Benda, Hero, BSA, Zontes) and the carburetted bikes (the
Power Commander 6 is a fuel-injection tuner): 336 bikes. Dynojet sells the
PC6 per bike; a bike named by a sampled dealer page is checked, the rest of
each listed make is extrapolated and marked unverified (``fit_checks.py``).

Section 78 fits **K&N's replacement air filter** (``KN-DROP``, every bike
from 300 cc: 412 bikes) to the makes K&N lists. Its two copies (a "Cruiser
Air Filter" on every cruiser and an "Indian 150-400" filter) are removed
(``phantom_parts.py``), and the row takes the bikes of all three, less the
makes absent from K&N's manufacturer list (Benelli, Hero, Hyosung, Jawa,
Kove, Mahindra, MV Agusta, QJ Motor, TVS, Yezdi, Zontes, Benda, BSA, Bimota,
EBR) and the bikes a bike-named K&N row already fits: 441 bikes. A model both
readers of K&N's make pages found is checked; the rest are unverified, since
a summarised read of a make page of several hundred models is not proof of
absence (``fit_checks.py``).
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

# section 76: the models Dimsport's Rapid Bike application list names (by
# maker page, no years printed); fit_checks.py marks the sibling and
# ambiguous names unverified
_RAPID_BIKE_EVO_BIKES = [
    # Aprilia
    "RS 457 (2024-2026)",
    "RS 660 (2021-2026)",
    "RS 660 Extrema (2024-2025)",
    "RS 660 Factory (2025)",
    "RSV4 1100 Factory FW1A (2025-2026)",
    "RSV4 Factory (2021-2024)",
    "Shiver 900 (2017-2024)",
    "Tuareg 660 (2022-2026)",
    "Tuono 660 (2021-2026)",
    "Tuono 660 Factory (2022-2026)",
    "Tuono V4 1100 (2021-2024)",
    "Tuono V4 Factory (2025-2026)",
    # BMW
    "F 900 GS (2024-2026)",
    "F 900 XR (2020-2026)",
    "F850GS (2018-2026)",
    "F900R (2020-2026)",
    "G 310 RR (2024-2025)",
    "G310GS (2017-2026)",
    "G310R (2017-2026)",
    "G310RR (2021-2026)",
    "K1300S (2008-2016)",
    "M 1000 R (2023-2026)",
    "M 1000 RR (2025)",
    "M 1000 XR (2024-2026)",
    "M1000RR (2021-2024)",
    "R 12 nineT (2024-2026)",
    "R 1250 GS (2019-2025)",
    "R 1250 RT (2021-2024)",
    "R 1300 GS (2024-2026)",
    "R 1300 R (2025-2026)",
    "R 18 (2020-2026)",
    "R nineT (2014-2023)",
    "R1200GS (2013-2018)",
    "S 1000 RR (2015-2018)",
    "S 1000 RR (2019-2024)",
    "S1000R (2021-2024)",
    "S1000XR (2020-2026)",
    # Benelli
    "Leoncino 500 (2018-2026)",
    "TRK 502 (2017-2024)",
    # Buell
    "XB12R Firebolt (2004-2010)",
    # CFMoto
    "450MT (2024-2026)",
    "450NK (2024-2026)",
    "450SR (2022-2026)",
    "800MT Sport (2022-2026)",
    # Ducati
    "1098 (2007-2008)",
    "1199 Panigale (2012-2014)",
    "1299 Panigale (2015-2017)",
    "848 (2008-2010)",
    "848 EVO (2011-2013)",
    "959 Panigale (2016-2019)",
    "DesertX (2022-2026)",
    "Hypermotard 698 Mono (2024-2026)",
    "Hypermotard 950 (2019-2026)",
    "Monster 1200 (2014-2016)",
    "Monster 1200 (2017-2021)",
    "Monster 821 (2017-2020)",
    "Monster 937 (2021-2026)",
    "Multistrada V2 S (2022-2026)",
    "Multistrada V4 (2021-2026)",
    "Multistrada V4 RS (2024-2026)",
    "Panigale V2 (2020-2024)",
    "Panigale V2 (2025-2026)",
    "Panigale V4 (2018-2024)",
    "Panigale V4 (2025)",
    "Scrambler Icon 800 (2015-2022)",
    # Honda
    "CB1000 Hornet (2025-2026)",
    "CB1000 Hornet SP (2025-2026)",
    "CB1000R (2021-2024)",
    "CB500F (2019-2026)",
    "CB500X (2019-2024)",
    "CB650F (2014-2016)",
    "CB650F (2017-2018)",
    "CB650R (2021-2025)",
    "CB750 Hornet (2023-2026)",
    "CBR 1000RR Fireblade (2004-2007)",
    "CBR 1000RR Fireblade SP (2017-2019)",
    "CBR 600RR (2007-2012)",
    "CBR 600RR (2013-2020)",
    "CBR1000RR (2008-2012)",
    "CBR1000RR-R Fireblade SP (2020-2023)",
    "CBR1000RR-R Fireblade SP (2024-2025)",
    "CBR250RR (Indonesia) (2017-2019)",
    "CBR250RR SP (Indonesia) (2020-2022)",
    "CBR250RR SP (Indonesia) (2023-2026)",
    "CBR500R (2022-2026)",
    "CBR600RR (2024-2026)",
    "CBR650R (2019-2024)",
    "CBR650R E-Clutch (2024-2026)",
    "CL500 (2023-2026)",
    "CMX500 Rebel (2017-2026)",
    "CRF1100L Africa Twin (2020-2026)",
    "CRF1100L Africa Twin Adventure Sports (2020-2026)",
    "CRF300L Rally (2021-2026)",
    "H'ness CB350 (2020-2025)",
    "NC750X (2021-2026)",
    "NT1100 (2022-2026)",
    "NX500 (2024-2026)",
    "Rebel 1100 (2021-2026)",
    "X-ADV 750 (2021-2026)",
    "XL750 Transalp (2023-2026)",
    # Husqvarna
    "701 Supermoto (2016-2023)",
    "Norden 901 (2022-2026)",
    "Norden 901 Expedition (2025)",
    "Svartpilen 401 (2020-2024)",
    "Vitpilen 401 (2020-2024)",
    "Vitpilen 701 (2018-2022)",
    # KTM
    "1290 Super Adventure R (2021-2026)",
    "1290 Super Duke R (2022-2024)",
    "1390 Super Duke R EVO (2024-2026)",
    "390 Adventure (2020-2026)",
    "390 Adventure SW (2024-2025)",
    "390 Duke Gen 3 (2024-2026)",
    "690 Duke R (2012-2017)",
    "690 SMC R (2019-2024)",
    "790 Adventure (2019-2022)",
    "790 Duke (2018-2022)",
    "890 Adventure R (2021-2024)",
    "890 Duke (2020-2023)",
    "890 Duke R (2020-2024)",
    "890 SMT (2023-2026)",
    "990 Duke (2024-2026)",
    "990 RC R (2025)",
    "Duke 390 (2013-2016)",
    "Duke 390 (2017-2023)",
    "RC 390 (2022-2024)",
    "RC 390 Gen 3 (2024-2026)",
    # Kawasaki
    "Ninja 1000 (Z1000SX) (2011-2019)",
    "Ninja 1000SX (2020-2026)",
    "Ninja 300 (2013-2024)",
    "Ninja 400 (2018-2024)",
    "Ninja 650 (2020-2024)",
    "Ninja ZX-10R (2004-2005)",
    "Ninja ZX-10R (2006-2007)",
    "Ninja ZX-10R (2008-2010)",
    "Ninja ZX-10R (2011-2015)",
    "Ninja ZX-10R (2021-2024)",
    "Ninja ZX-10RR (2021-2024)",
    "Ninja ZX-14R (2012-2023)",
    "Ninja ZX-25R (Indonesia) (2020-2026)",
    "Ninja ZX-4R (2024-2026)",
    "Ninja ZX-4RR (2023-2026)",
    "Ninja ZX-6R (2003-2004)",
    "Ninja ZX-6R (2009-2012)",
    "Ninja ZX-6R (2019-2024)",
    "Versys 1000 (2019-2024)",
    "Versys 1000 SE (2022-2024)",
    "Versys 650 (2015-2020)",
    "Versys 650 (2021-2024)",
    "W800 (2019-2026)",
    "Z 650 (2017-2024)",
    "Z1000 (2014-2021)",
    "Z400 (2019-2026)",
    "Z500 (2024-2026)",
    "Z750 (2007-2012)",
    "Z800 (2013-2016)",
    "Z900 (2020-2024)",
    "Z900 (2025-2026)",
    "Z900RS (2018-2026)",
    "ZX-6R (2024-2025)",
    "ZZR1400 (2006-2011)",
    # Kove
    "450 Rally (2023-2026)",
    "800X (2023-2026)",
    # Moto Guzzi
    "V100 Mandello S (2022-2026)",
    "V85 TT (2019-2026)",
    # Suzuki
    "GSX-8R (2024-2026)",
    "GSX-8S (2023-2026)",
    "GSX-8T (2025-2026)",
    "GSX-R 1000 (2001-2002)",
    "GSX-R 1000 (2003-2004)",
    "GSX-R 1000 (2007-2008)",
    "GSX-R 1000 (2009-2011)",
    "GSX-R 1000 (2017-2023)",
    "GSX-R 1000 K5/K6",
    "GSX-R 600 (2006-2007)",
    "GSX-R 600 (2008-2010)",
    "GSX-R 600 (2011-2024)",
    "GSX-R 750 (2008-2010)",
    "GSX-R 750 (2011-2024)",
    "GSX-R1000R (2026)",
    "GSX-R750 K5 (2005-2006)",
    "GSX-S1000 (2021-2024)",
    "GSX-S750 (2015-2021)",
    "SV650 (2016-2026)",
    "SV650X (2018-2024)",
    "V-Strom 1050 (2020-2022)",
    "V-Strom 1050 (2023-2026)",
    "V-Strom 650 (DL650) (2012-2016)",
    "V-Strom 650 (DL650) (2017-2023)",
    # Triumph
    "Bonneville T100 (2017-2020)",
    "Bonneville T100 (2021-2026)",
    "Bonneville T120 (2016-2026)",
    "Daytona 660 (2024-2025)",
    "Daytona 675 (2013-2017)",
    "Scrambler 1200 XE (2023-2026)",
    "Speed Triple 1050 (2005-2010)",
    "Speed Triple 1050 (2011-2015)",
    "Speed Triple 1200 RR (2022-2026)",
    "Speed Triple 1200 RS (2021-2024)",
    "Street Triple 675 (2007-2012)",
    "Street Triple 765 R (2023-2026)",
    "Street Triple 765 RS (2020-2024)",
    "Thruxton 1200 R (2016-2022)",
    "Tiger 1200 GT Pro (2022-2026)",
    "Tiger 900 GT Pro (2024-2026)",
    "Tiger 900 Rally (2020-2026)",
    "Tiger Sport 660 (2022-2026)",
    "Trident 660 (2021-2026)",
    # Yamaha
    "FJR1300 (2013-2022)",
    "FZ1 Fazer (2006-2015)",
    "FZ6 Fazer (2004-2009)",
    "MT-03 (2020-2025)",
    "MT-07 (2018-2024)",
    "MT-07 (2025-2026)",
    "MT-09 (2021-2024)",
    "MT-09 SP (2021-2024)",
    "MT-09 Y-AMT (2024-2026)",
    "MT-10 (2016-2021)",
    "MT-10 SP (2022-2026)",
    "SR400 (2014-2020)",
    "Tenere 700 (2019-2026)",
    "Tenere 700 World Raid (2022-2026)",
    "Tracer 7 (2020-2026)",
    "Tracer 9 GT (2021-2026)",
    "VMAX 1700 (2009-2020)",
    "XSR700 (2018-2020)",
    "XSR700 (2021-2024)",
    "XSR900 (2022-2026)",
    "YZF-R1 (2002-2003)",
    "YZF-R1 (2004-2006)",
    "YZF-R1 (2007-2008)",
    "YZF-R1 (2009-2014)",
    "YZF-R1 (2015-2019)",
    "YZF-R1 4C8",
    "YZF-R1M (2015-2023)",
    "YZF-R25 (Indonesia) (2014-2018)",
    "YZF-R3 (2015-2022)",
    "YZF-R6 (13S) (2008-2016)",
    "YZF-R6 (2006-2007)",
    "YZF-R6 (2017-2022)",
    "YZF-R6 (5SL) (2003-2005)",
    "YZF-R7 (2022-2026)",
    "YZF-R9 (2025)",
]

# part_number -> what the family match gains ("add"), match keys it loses with
# the value the row was written with ("drop", optional), the product's
# fitment as the maker's list states it ("fits"), and the pages read ("urls").
_DYNOJET_PC6_BIKES = [
    # Aprilia
    "RS 457 (2024-2026)",
    "RS 660 (2021-2026)",
    "RS 660 Extrema (2024-2025)",
    "RS 660 Factory (2025)",
    "RSV Mille (2001-2004)",
    "RSV4 1000 (2009-2014)",
    "RSV4 1100 Factory FW1A (2025-2026)",
    "RSV4 Factory (2021-2024)",
    "Shiver 900 (2017-2024)",
    "Tuareg 660 (2022-2026)",
    "Tuono 1000 R (2006-2010)",
    "Tuono 457 (2025-2026)",
    "Tuono 660 (2021-2026)",
    "Tuono 660 Factory (2022-2026)",
    "Tuono V4 1100 (2021-2024)",
    "Tuono V4 Factory (2025-2026)",
    # BMW
    "F 900 GS (2024-2026)",
    "F 900 XR (2020-2026)",
    "F850GS (2018-2026)",
    "F900R (2020-2026)",
    "HP4 Race (2017-2018)",
    "K1300S (2008-2016)",
    "K1600 GT (2022-2026)",
    "M 1000 R (2023-2026)",
    "M 1000 RR (2025)",
    "M 1000 XR (2024-2026)",
    "M1000RR (2021-2024)",
    "R 12 nineT (2024-2026)",
    "R 1250 GS (2019-2025)",
    "R 1250 RT (2021-2024)",
    "R 1300 GS (2024-2026)",
    "R 1300 R (2025-2026)",
    "R 18 (2020-2026)",
    "R nineT (2014-2023)",
    "R1200GS (2013-2018)",
    "S 1000 RR (2015-2018)",
    "S 1000 RR (2019-2024)",
    "S1000R (2021-2024)",
    "S1000XR (2020-2026)",
    # Benelli
    "502C (2020-2025)",
    "Leoncino 500 (2018-2026)",
    "TNT 600i (2014-2024)",
    "TRK 502 (2017-2024)",
    # Bimota
    "Tesi 1D (1991-1995)",
    "Tesi H2 (2021-2026)",
    # Buell
    "1125R (2008-2010)",
    "XB12R Firebolt (2004-2010)",
    # CFMoto
    "1250TR-G (2021-2026)",
    "450MT (2024-2026)",
    "450NK (2024-2026)",
    "450SR (2022-2026)",
    "650NK (2023-2026)",
    "675SR-R (2024-2026)",
    "700CL-X Sport (2022-2026)",
    "800MT Sport (2022-2026)",
    "800NK (2023-2026)",
    # Ducati
    "1098 (2007-2008)",
    "1199 Panigale (2012-2014)",
    "1299 Panigale (2015-2017)",
    "848 (2008-2010)",
    "848 EVO (2011-2013)",
    "959 Panigale (2016-2019)",
    "996 Biposto (1999-2001)",
    "999 (2003-2006)",
    "DesertX (2022-2026)",
    "Diavel 1260 S (2019-2022)",
    "Diavel V4 (2023-2026)",
    "Hypermotard 698 Mono (2024-2026)",
    "Hypermotard 950 (2019-2026)",
    "Monster 1200 (2014-2016)",
    "Monster 1200 (2017-2021)",
    "Monster 821 (2017-2020)",
    "Monster 937 (2021-2026)",
    "Multistrada V2 S (2022-2026)",
    "Multistrada V4 (2021-2026)",
    "Multistrada V4 RS (2024-2026)",
    "Panigale V2 (2020-2024)",
    "Panigale V2 (2025-2026)",
    "Panigale V4 (2018-2024)",
    "Panigale V4 (2025)",
    "Panigale V4R (2019-2025)",
    "Scrambler 1100 (2018-2024)",
    "Scrambler Icon 800 (2015-2022)",
    "Streetfighter V2 (2022-2025)",
    "Streetfighter V4 (2020-2024)",
    "Streetfighter V4 SP (2022-2024)",
    "Streetfighter V4S (2024-2025)",
    # EBR
    "1190RX (2014-2016)",
    # Harley-Davidson
    "Breakout 117 (2023-2026)",
    "Fat Bob 114 (2018-2026)",
    "Forty-Eight (2016-2022)",
    "Iron 883 (2016-2022)",
    "Low Rider S 117 (2022-2026)",
    "Low Rider ST (2022-2026)",
    "Nightster (2022-2026)",
    "Pan America 1250 (2021-2026)",
    "Road Glide (2023-2026)",
    "Sportster S (2021-2024)",
    "Street Bob 114 (2021-2026)",
    "V-Rod Muscle (2009-2017)",
    "VRSCA V-Rod (2002-2006)",
    "X440 (2023-2026)",
    # Honda
    "CB1000 Hornet (2025-2026)",
    "CB1000 Hornet SP (2025-2026)",
    "CB1000R (2021-2024)",
    "CB1100 (2013-2020)",
    "CB500F (2019-2026)",
    "CB500X (2019-2024)",
    "CB650F (2014-2016)",
    "CB650F (2017-2018)",
    "CB650R (2021-2025)",
    "CB750 Hornet (2023-2026)",
    "CBR 1000RR Fireblade (2004-2007)",
    "CBR 1000RR Fireblade SP (2017-2019)",
    "CBR 600RR (2007-2012)",
    "CBR 600RR (2013-2020)",
    "CBR1000RR (2008-2012)",
    "CBR1000RR-R Fireblade SP (2020-2023)",
    "CBR1000RR-R Fireblade SP (2024-2025)",
    "CBR500R (2022-2026)",
    "CBR600RR (2024-2026)",
    "CBR650R (2019-2024)",
    "CBR650R E-Clutch (2024-2026)",
    "CBR929RR Fireblade (2000-2001)",
    "CBR954RR Fireblade (2002-2003)",
    "CL500 (2023-2026)",
    "CMX500 Rebel (2017-2026)",
    "CRF1100L Africa Twin (2020-2026)",
    "CRF1100L Africa Twin Adventure Sports (2020-2026)",
    "NC750X (2021-2026)",
    "NT1100 (2022-2026)",
    "NX500 (2024-2026)",
    "RC213V-S (2015-2016)",
    "Rebel 1100 (2021-2026)",
    "VFR800F Interceptor (2014-2021)",
    "VTR1000 SP2 (RC51) (2002-2006)",
    "X-ADV 750 (2021-2026)",
    "XL750 Transalp (2023-2026)",
    # Husqvarna
    "701 Supermoto (2016-2023)",
    "Norden 901 (2022-2026)",
    "Norden 901 Expedition (2025)",
    "Vitpilen 701 (2018-2022)",
    # Hyosung
    "GT650R (2010-2017)",
    # Indian
    "101 Scout (2025-2026)",
    "Challenger (2020-2026)",
    "Chief Bobber Dark Horse (2022-2026)",
    "Chief Dark Horse (2022-2026)",
    "Chieftain Dark Horse (2023-2026)",
    "FTR 1200 S (2019-2024)",
    "Pursuit Dark Horse (2024-2025)",
    "Scout (2015-2024)",
    "Scout Bobber (2025-2026)",
    "Sport Chief (2023-2026)",
    # KTM
    "1190 RC8 R (2009-2013)",
    "1290 Super Adventure R (2021-2026)",
    "1290 Super Duke R (2022-2024)",
    "1390 Super Duke R EVO (2024-2026)",
    "690 Duke R (2012-2017)",
    "690 SMC R (2019-2024)",
    "790 Adventure (2019-2022)",
    "790 Duke (2018-2022)",
    "890 Adventure R (2021-2024)",
    "890 Duke (2020-2023)",
    "890 Duke R (2020-2024)",
    "890 SMT (2023-2026)",
    "990 Duke (2024-2026)",
    "990 RC R (2025)",
    # Kawasaki
    "Eliminator 450 (2024-2026)",
    "KLR 650 (2022-2024)",
    "Ninja 1000 (Z1000SX) (2011-2019)",
    "Ninja 1000SX (2020-2026)",
    "Ninja 1100SX (2025-2026)",
    "Ninja 500 (2024-2026)",
    "Ninja 650 (2020-2024)",
    "Ninja H2 (2015-2023)",
    "Ninja H2 SX (2018-2023)",
    "Ninja H2 SX SE+ (2024-2026)",
    "Ninja H2R (2015-2026)",
    "Ninja ZX-10R (2004-2005)",
    "Ninja ZX-10R (2006-2007)",
    "Ninja ZX-10R (2008-2010)",
    "Ninja ZX-10R (2011-2015)",
    "Ninja ZX-10R (2021-2024)",
    "Ninja ZX-10RR (2021-2024)",
    "Ninja ZX-12R (2000-2006)",
    "Ninja ZX-14R (2012-2023)",
    "Ninja ZX-6R (2003-2004)",
    "Ninja ZX-6R (2009-2012)",
    "Ninja ZX-6R (2019-2024)",
    "Versys 1000 (2019-2024)",
    "Versys 1000 SE (2022-2024)",
    "Versys 650 (2015-2020)",
    "Versys 650 (2021-2024)",
    "Vulcan S (2015-2026)",
    "W800 (2019-2026)",
    "Z 650 (2017-2024)",
    "Z H2 (2020-2025)",
    "Z H2 SE (2024-2025)",
    "Z1000 (2014-2021)",
    "Z500 (2024-2026)",
    "Z650RS (2022-2026)",
    "Z750 (2007-2012)",
    "Z800 (2013-2016)",
    "Z900 (2020-2024)",
    "Z900 (2025-2026)",
    "Z900RS (2018-2026)",
    "ZX-6R (2024-2025)",
    "ZZR1400 (2006-2011)",
    # Kove
    "450 Rally (2023-2026)",
    "450RR (2023-2026)",
    "800X (2023-2026)",
    # MV Agusta
    "Brutale 1000 RR (2019-2024)",
    "Brutale 1000 RR Assen (2024-2025)",
    "Brutale 800 Dragster (2016-2023)",
    "Dragster 800 RR (2018-2026)",
    "F3 800 (2014-2025)",
    "F3 RR (2024-2026)",
    "F4 1000 R (2010-2018)",
    "F4 RC (2017-2019)",
    "Superveloce 1000 Serie Oro (2025)",
    # Moto Guzzi
    "V100 Mandello S (2022-2026)",
    "V85 TT (2019-2026)",
    # Royal Enfield
    "Bear 650 (2024-2025)",
    "Bullet 500 (2008-2020)",
    "Classic 650 (2025-2026)",
    "Continental GT 650 (2018-2024)",
    "Guerrilla 450 (2024-2026)",
    "Himalayan 411 (2016-2023)",
    "Himalayan 450 (2024)",
    "Interceptor 650 (2018-2024)",
    "Scram 411 (2022-2026)",
    "Scram 440 (2025-2026)",
    "Shotgun 650 (2024-2026)",
    "Super Meteor 650 (2023-2026)",
    # Suzuki
    "B-King (2008-2012)",
    "GSF1250 Bandit (2007-2016)",
    "GSX-8R (2024-2026)",
    "GSX-8S (2023-2026)",
    "GSX-8T (2025-2026)",
    "GSX-R 1000 (2001-2002)",
    "GSX-R 1000 (2003-2004)",
    "GSX-R 1000 (2007-2008)",
    "GSX-R 1000 (2009-2011)",
    "GSX-R 1000 (2017-2023)",
    "GSX-R 1000 K5/K6",
    "GSX-R 600 (2006-2007)",
    "GSX-R 600 (2008-2010)",
    "GSX-R 600 (2011-2024)",
    "GSX-R 750 (2008-2010)",
    "GSX-R 750 (2011-2024)",
    "GSX-R1000R (2026)",
    "GSX-R750 K5 (2005-2006)",
    "GSX-S1000 (2021-2024)",
    "GSX-S1000GT (2022-2026)",
    "GSX-S1000GX (2024-2026)",
    "GSX-S750 (2015-2021)",
    "GSX-S950 (2022-2026)",
    "GSX1400 (2001-2008)",
    "Hayabusa (2008-2012)",
    "Hayabusa (2021-2024)",
    "Hayabusa 25th Anniversary (2024)",
    "Hayabusa GSX1300R Gen1",
    "Katana (2019-2024)",
    "SV650 (2016-2026)",
    "SV650X (2018-2024)",
    "TL1000R (1998-2003)",
    "V-Strom 1050 (2020-2022)",
    "V-Strom 1050 (2023-2026)",
    "V-Strom 650 (DL650) (2012-2016)",
    "V-Strom 650 (DL650) (2017-2023)",
    "V-Strom 800DE (2023-2026)",
    # Triumph
    "Bonneville Bobber (2017-2024)",
    "Bonneville T100 (2017-2020)",
    "Bonneville T100 (2021-2026)",
    "Bonneville T120 (2016-2026)",
    "Daytona 660 (2024-2025)",
    "Daytona 675 (2013-2017)",
    "Daytona 955i (2002-2005)",
    "Rocket 3 R (2020-2026)",
    "Rocket 3 Storm R (2024-2026)",
    "Scrambler 1200 XE (2023-2026)",
    "Speed Triple 1050 (2005-2010)",
    "Speed Triple 1050 (2011-2015)",
    "Speed Triple 1200 RR (2022-2026)",
    "Speed Triple 1200 RS (2021-2024)",
    "Speed Twin 1200 (2019-2020)",
    "Speed Twin 1200 (2021-2024)",
    "Speed Twin 1200 (2025-2026)",
    "Speed Twin 1200 RS (2024-2026)",
    "Speed Twin 900 (2019-2024)",
    "Sprint ST 955i (2003-2004)",
    "Street Triple 675 (2007-2012)",
    "Street Triple 765 R (2023-2026)",
    "Street Triple 765 RS (2020-2024)",
    "Thruxton 1200 R (2016-2022)",
    "Tiger 1200 GT Pro (2022-2026)",
    "Tiger 900 GT Pro (2024-2026)",
    "Tiger 900 Rally (2020-2026)",
    "Tiger Sport 660 (2022-2026)",
    "Tiger Sport 800 (2025-2026)",
    "Trident 660 (2021-2026)",
    "Trident 800 (2026)",
    # Yamaha
    "FJR1300 (2013-2022)",
    "FZ1 Fazer (2006-2015)",
    "FZ6 Fazer (2004-2009)",
    "MT-01 (2005-2012)",
    "MT-07 (2018-2024)",
    "MT-07 (2025-2026)",
    "MT-09 (2021-2024)",
    "MT-09 SP (2021-2024)",
    "MT-09 Y-AMT (2024-2026)",
    "MT-10 (2016-2021)",
    "MT-10 SP (2022-2026)",
    "Super Tenere XT1200Z (2014-2021)",
    "Tenere 700 (2019-2026)",
    "Tenere 700 World Raid (2022-2026)",
    "Tracer 7 (2020-2026)",
    "Tracer 9 GT (2021-2026)",
    "VMAX 1700 (2009-2020)",
    "XSR700 (2018-2020)",
    "XSR700 (2021-2024)",
    "XSR900 (2022-2026)",
    "XSR900 GP (2024-2026)",
    "YZF-R1 (2002-2003)",
    "YZF-R1 (2004-2006)",
    "YZF-R1 (2007-2008)",
    "YZF-R1 (2009-2014)",
    "YZF-R1 (2015-2019)",
    "YZF-R1 4C8",
    "YZF-R1M (2015-2023)",
    "YZF-R6 (13S) (2008-2016)",
    "YZF-R6 (2006-2007)",
    "YZF-R6 (2017-2022)",
    "YZF-R6 (5SL) (2003-2005)",
    "YZF-R7 (2022-2026)",
    "YZF-R9 (2025)",
]


_KN_REPLACEMENT_FILTER_BIKES = [
    # Aprilia
    "RS 457 (2024-2026)",
    "RS 660 (2021-2026)",
    "RS 660 Extrema (2024-2025)",
    "RS 660 Factory (2025)",
    "RSV Mille (2001-2004)",
    "RSV4 1000 (2009-2014)",
    "RSV4 1100 Factory FW1A (2025-2026)",
    "RSV4 Factory (2021-2024)",
    "Shiver 900 (2017-2024)",
    "Tuareg 660 (2022-2026)",
    "Tuono 1000 R (2006-2010)",
    "Tuono 457 (2025-2026)",
    "Tuono 660 (2021-2026)",
    "Tuono 660 Factory (2022-2026)",
    "Tuono V4 1100 (2021-2024)",
    "Tuono V4 Factory (2025-2026)",
    # BMW
    "F 900 GS (2024-2026)",
    "F 900 XR (2020-2026)",
    "F850GS (2018-2026)",
    "F900R (2020-2026)",
    "G 310 RR (2024-2025)",
    "G310GS (2017-2026)",
    "G310R (2017-2026)",
    "G310RR (2021-2026)",
    "HP4 Race (2017-2018)",
    "K1300S (2008-2016)",
    "K1600 GT (2022-2026)",
    "M 1000 R (2023-2026)",
    "M 1000 RR (2025)",
    "M 1000 XR (2024-2026)",
    "M1000RR (2021-2024)",
    "R 12 nineT (2024-2026)",
    "R 1250 GS (2019-2025)",
    "R 1250 RT (2021-2024)",
    "R 1300 GS (2024-2026)",
    "R 1300 R (2025-2026)",
    "R 18 (2020-2026)",
    "R nineT (2014-2023)",
    "R1200GS (2013-2018)",
    "S 1000 RR (2015-2018)",
    "S 1000 RR (2019-2024)",
    "S1000R (2021-2024)",
    "S1000XR (2020-2026)",
    # Bajaj
    "Avenger Cruise 220 (2015-2024)",
    "Avenger Street 160 (2016-2020)",
    "Avenger Street 220 (2015-2024)",
    "Dominar 250 (2020-2024)",
    "Dominar 400 (2019-2024)",
    "Pulsar 150 (2009-2023)",
    "Pulsar 200 (2007-2012)",
    "Pulsar 220F (2007-2024)",
    "Pulsar F250 (2021-2024)",
    "Pulsar N150 (2022-2026)",
    "Pulsar N160 (2023-2024)",
    "Pulsar N250 (2021-2024)",
    "Pulsar NS 200 (2017-2024)",
    "Pulsar NS160 (2017-2024)",
    "Pulsar NS200 (2012-2016)",
    "Pulsar NS200 BS6 (2020-2026)",
    "Pulsar NS400Z (2024-2026)",
    "Pulsar P150 (2023-2024)",
    "Pulsar RS 200 (2015-2024)",
    # Buell
    "1125R (2008-2010)",
    "XB12R Firebolt (2004-2010)",
    # CFMoto
    "1250TR-G (2021-2026)",
    "300NK (2024-2026)",
    "300SR (2024-2026)",
    "450MT (2024-2026)",
    "450NK (2024-2026)",
    "450SR (2022-2026)",
    "650NK (2023-2026)",
    "675SR-R (2024-2026)",
    "700CL-X Sport (2022-2026)",
    "800MT Sport (2022-2026)",
    "800NK (2023-2026)",
    # Ducati
    "1098 (2007-2008)",
    "1199 Panigale (2012-2014)",
    "1299 Panigale (2015-2017)",
    "848 (2008-2010)",
    "848 EVO (2011-2013)",
    "959 Panigale (2016-2019)",
    "996 Biposto (1999-2001)",
    "999 (2003-2006)",
    "DesertX (2022-2026)",
    "Diavel 1260 S (2019-2022)",
    "Diavel V4 (2023-2026)",
    "Hypermotard 698 Mono (2024-2026)",
    "Hypermotard 950 (2019-2026)",
    "Monster 1200 (2014-2016)",
    "Monster 1200 (2017-2021)",
    "Monster 821 (2017-2020)",
    "Monster 937 (2021-2026)",
    "Multistrada V2 S (2022-2026)",
    "Multistrada V4 (2021-2026)",
    "Multistrada V4 RS (2024-2026)",
    "Panigale V2 (2020-2024)",
    "Panigale V2 (2025-2026)",
    "Panigale V4 (2018-2024)",
    "Panigale V4 (2025)",
    "Panigale V4R (2019-2025)",
    "Scrambler 1100 (2018-2024)",
    "Scrambler Icon 800 (2015-2022)",
    "Streetfighter V2 (2022-2025)",
    "Streetfighter V4 (2020-2024)",
    "Streetfighter V4 SP (2022-2024)",
    "Streetfighter V4S (2024-2025)",
    # Harley-Davidson
    "Breakout 117 (2023-2026)",
    "Fat Bob 114 (2018-2026)",
    "Forty-Eight (2016-2022)",
    "Iron 883 (2016-2022)",
    "Low Rider S 117 (2022-2026)",
    "Low Rider ST (2022-2026)",
    "Nightster (2022-2026)",
    "Pan America 1250 (2021-2026)",
    "Road Glide (2023-2026)",
    "Sportster S (2021-2024)",
    "Street Bob 114 (2021-2026)",
    "V-Rod Muscle (2009-2017)",
    "VRSCA V-Rod (2002-2006)",
    "X440 (2023-2026)",
    # Honda
    "CB Hornet 160R (2016-2022)",
    "CB1000 Hornet (2025-2026)",
    "CB1000 Hornet SP (2025-2026)",
    "CB1000R (2021-2024)",
    "CB1100 (2013-2020)",
    "CB150R StreetFire (Indonesia) (2017-2024)",
    "CB200X (2022-2026)",
    "CB300F (2022-2025)",
    "CB350RS (2021-2025)",
    "CB400X (2023-2026)",
    "CB500F (2019-2026)",
    "CB500X (2019-2024)",
    "CB650F (2014-2016)",
    "CB650F (2017-2018)",
    "CB650R (2021-2025)",
    "CB750 Hornet (2023-2026)",
    "CBR 1000RR Fireblade (2004-2007)",
    "CBR 1000RR Fireblade SP (2017-2019)",
    "CBR 250R (2011-2019)",
    "CBR 600RR (2007-2012)",
    "CBR 600RR (2013-2020)",
    "CBR1000RR (2008-2012)",
    "CBR1000RR-R Fireblade SP (2020-2023)",
    "CBR1000RR-R Fireblade SP (2024-2025)",
    "CBR1100XX Super Blackbird (1997-1998)",
    "CBR150R (Indonesia) (2021-2026)",
    "CBR250RR (Indonesia) (2017-2019)",
    "CBR250RR SP (Indonesia) (2020-2022)",
    "CBR250RR SP (Indonesia) (2023-2026)",
    "CBR300R (2014-2018)",
    "CBR500R (2022-2026)",
    "CBR600RR (2024-2026)",
    "CBR650R (2019-2024)",
    "CBR650R E-Clutch (2024-2026)",
    "CBR900RR (1998-1999)",
    "CBR900RR Fireblade (1992-1995)",
    "CBR929RR Fireblade (2000-2001)",
    "CBR954RR Fireblade (2002-2003)",
    "CL250 (2023-2026)",
    "CL500 (2023-2026)",
    "CMX500 Rebel (2017-2026)",
    "CR500R (1989-2001)",
    "CRF1100L Africa Twin (2020-2026)",
    "CRF1100L Africa Twin Adventure Sports (2020-2026)",
    "CRF250L (2021-2024)",
    "CRF300L Rally (2021-2026)",
    "H'ness CB350 (2020-2025)",
    "Hornet 2.0 (2020-2026)",
    "NC750X (2021-2026)",
    "NS400R (1985-1987)",
    "NT1100 (2022-2026)",
    "NX500 (2024-2026)",
    "RC213V-S (2015-2016)",
    "RC30 (VFR750R) (1988-1992)",
    "RS150R (Malaysia) (2017-2026)",
    "Rebel 1100 (2021-2026)",
    "SP 160 (2024-2025)",
    "SP160 (2023-2026)",
    "Sonic 150R (Indonesia) (2015-2022)",
    "Supra GTR 150 (Indonesia) (2016-2018)",
    "Supra GTR 150 (Indonesia) (2019-2024)",
    "Unicorn (2020-2026)",
    "VFR800F Interceptor (2014-2021)",
    "VTR1000 SP2 (RC51) (2002-2006)",
    "Winner X (Vietnam) (2019-2026)",
    "X-ADV 750 (2021-2026)",
    "X-Blade 160 (2018-2024)",
    "XL750 Transalp (2023-2026)",
    # Husqvarna
    "701 Supermoto (2016-2023)",
    "Norden 901 (2022-2026)",
    "Norden 901 Expedition (2025)",
    "Svartpilen 250 (2024-2026)",
    "Svartpilen 401 (2020-2024)",
    "Vitpilen 401 (2020-2024)",
    "Vitpilen 701 (2018-2022)",
    # Indian
    "101 Scout (2025-2026)",
    "Challenger (2020-2026)",
    "Chief Bobber Dark Horse (2022-2026)",
    "Chief Dark Horse (2022-2026)",
    "Chieftain Dark Horse (2023-2026)",
    "FTR 1200 S (2019-2024)",
    "Pursuit Dark Horse (2024-2025)",
    "Scout (2015-2024)",
    "Scout Bobber (2025-2026)",
    "Sport Chief (2023-2026)",
    # KTM
    "1190 RC8 R (2009-2013)",
    "1290 Super Adventure R (2021-2026)",
    "1290 Super Duke R (2022-2024)",
    "1390 Super Duke R EVO (2024-2026)",
    "160 Duke (2025-2026)",
    "250 Adventure (2020-2026)",
    "390 Adventure (2020-2026)",
    "390 Adventure SW (2024-2025)",
    "390 Duke Gen 3 (2024-2026)",
    "690 Duke R (2012-2017)",
    "690 SMC R (2019-2024)",
    "790 Adventure (2019-2022)",
    "790 Duke (2018-2022)",
    "890 Adventure R (2021-2024)",
    "890 Duke (2020-2023)",
    "890 Duke R (2020-2024)",
    "890 SMT (2023-2026)",
    "990 Duke (2024-2026)",
    "990 RC R (2025)",
    "Duke 200 (2017-2023)",
    "Duke 250 (2017-2023)",
    "Duke 390 (2013-2016)",
    "Duke 390 (2017-2023)",
    "RC 200 (2022-2024)",
    "RC 390 (2022-2024)",
    "RC 390 Gen 3 (2024-2026)",
    # Kawasaki
    "750 H2 Mach IV (1972-1975)",
    "Eliminator 450 (2024-2026)",
    "KLR 650 (2022-2024)",
    "KLX 230 (2020-2026)",
    "KLX300 (2021-2026)",
    "Ninja 1000 (Z1000SX) (2011-2019)",
    "Ninja 1000SX (2020-2026)",
    "Ninja 1100SX (2025-2026)",
    "Ninja 300 (2013-2024)",
    "Ninja 400 (2018-2024)",
    "Ninja 500 (2024-2026)",
    "Ninja 650 (2020-2024)",
    "Ninja H2 (2015-2023)",
    "Ninja H2 SX (2018-2023)",
    "Ninja H2 SX SE+ (2024-2026)",
    "Ninja H2R (2015-2026)",
    "Ninja RR Mono 250 (Indonesia) (2014-2017)",
    "Ninja ZX-12R (2000-2006)",
    "Ninja ZX-14R (2012-2023)",
    "Ninja ZX-25R (Indonesia) (2020-2026)",
    "Ninja ZX-4R (2024-2026)",
    "Ninja ZX-4RR (2023-2026)",
    "Ninja ZX-6R (2003-2004)",
    "Ninja ZX-6R (2009-2012)",
    "Ninja ZX-6R (2019-2024)",
    "Ninja ZX-7R (2000-2003)",
    "Ninja ZX-9R (2000-2003)",
    "Versys 1000 (2019-2024)",
    "Versys 1000 SE (2022-2024)",
    "Versys 650 (2015-2020)",
    "Versys 650 (2021-2024)",
    "Versys-X 300 (2017-2024)",
    "Vulcan S (2015-2026)",
    "W230 (2024-2026)",
    "W800 (2019-2026)",
    "Z 650 (2017-2024)",
    "Z H2 (2020-2025)",
    "Z H2 SE (2024-2025)",
    "Z1000 (2014-2021)",
    "Z400 (2019-2026)",
    "Z500 (2024-2026)",
    "Z650RS (2022-2026)",
    "Z750 (2007-2012)",
    "Z800 (2013-2016)",
    "Z900 (2020-2024)",
    "Z900 (2025-2026)",
    "Z900RS (2018-2026)",
    "ZRX1200R (2001-2008)",
    "ZX-6R (2024-2025)",
    "ZX-9R Ninja (1994-1997)",
    "ZZR1400 (2006-2011)",
    # Moto Guzzi
    "V100 Mandello S (2022-2026)",
    "V85 TT (2019-2026)",
    # Norton
    "Commando 961 SP (2023-2026)",
    "V4SV (2022-2026)",
    # Royal Enfield
    "Bullet 350 (2023-2026)",
    "Bullet 500 (2008-2020)",
    "Classic 350 (2021-2026)",
    "Classic 350 Halcyon (2024-2025)",
    "Classic 650 (2025-2026)",
    "Goan Classic 350 (2024-2025)",
    "Guerrilla 450 (2024-2026)",
    "Himalayan 411 (2016-2023)",
    "Himalayan 450 (2024)",
    "Hunter 350 (2022-2026)",
    "Meteor 350 (2020-2026)",
    "Scram 411 (2022-2026)",
    "Scram 440 (2025-2026)",
    "Shotgun 650 (2024-2026)",
    "Super Meteor 650 (2023-2026)",
    "Thunderbird 350 (2012-2019)",
    # Suzuki
    "B-King (2008-2012)",
    "GSF1250 Bandit (2007-2016)",
    "GSX-8R (2024-2026)",
    "GSX-8S (2023-2026)",
    "GSX-8T (2025-2026)",
    "GSX-R 1000 (2001-2002)",
    "GSX-R 1000 (2003-2004)",
    "GSX-R 1000 (2007-2008)",
    "GSX-R 1000 (2009-2011)",
    "GSX-R 1000 (2017-2023)",
    "GSX-R 1000 K5/K6",
    "GSX-R 600 (2006-2007)",
    "GSX-R 600 (2008-2010)",
    "GSX-R 600 (2011-2024)",
    "GSX-R 750 (1985-1987)",
    "GSX-R 750 (2008-2010)",
    "GSX-R 750 (2011-2024)",
    "GSX-R1000R (2026)",
    "GSX-R750 K5 (2005-2006)",
    "GSX-S1000 (2021-2024)",
    "GSX-S1000GT (2022-2026)",
    "GSX-S1000GX (2024-2026)",
    "GSX-S750 (2015-2021)",
    "GSX-S950 (2022-2026)",
    "GSX1400 (2001-2008)",
    "GT750 'Water Buffalo' (1971-1977)",
    "Gixxer 155 (2014-2024)",
    "Gixxer 250 (2019-2025)",
    "Gixxer SF 150 (2019-2026)",
    "Gixxer SF 250 (2019-2025)",
    "Hayabusa (2008-2012)",
    "Hayabusa (2021-2024)",
    "Hayabusa 25th Anniversary (2024)",
    "Hayabusa GSX1300R Gen1",
    "Katana (2019-2024)",
    "RG500 Gamma (1985-1987)",
    "Raider R150 Fi (2017-2026)",
    "SV650 (2016-2026)",
    "SV650X (2018-2024)",
    "TL1000R (1998-2003)",
    "V-Strom 1050 (2020-2022)",
    "V-Strom 1050 (2023-2026)",
    "V-Strom 650 (DL650) (2012-2016)",
    "V-Strom 650 (DL650) (2017-2023)",
    "V-Strom 800DE (2023-2026)",
    "V-Strom SX 250 (2022-2026)",
    # Triumph
    "Bonneville Bobber (2017-2024)",
    "Bonneville T100 (2017-2020)",
    "Bonneville T100 (2021-2026)",
    "Bonneville T120 (2016-2026)",
    "Daytona 660 (2024-2025)",
    "Daytona 675 (2013-2017)",
    "Daytona 955i (2002-2005)",
    "Rocket 3 R (2020-2026)",
    "Rocket 3 Storm R (2024-2026)",
    "Scrambler 1200 XE (2023-2026)",
    "Scrambler 400X (2023-2026)",
    "Speed 400 (2023-2024)",
    "Speed T4 (2024-2026)",
    "Speed Triple 1050 (2005-2010)",
    "Speed Triple 1050 (2011-2015)",
    "Speed Triple 1200 RR (2022-2026)",
    "Speed Triple 1200 RS (2021-2024)",
    "Speed Twin 1200 (2019-2020)",
    "Speed Twin 1200 (2021-2024)",
    "Speed Twin 1200 (2025-2026)",
    "Speed Twin 1200 RS (2024-2026)",
    "Speed Twin 900 (2019-2024)",
    "Sprint ST 955i (2003-2004)",
    "Street Triple 675 (2007-2012)",
    "Street Triple 765 R (2023-2026)",
    "Street Triple 765 RS (2020-2024)",
    "Thruxton 1200 R (2016-2022)",
    "Tiger 1200 GT Pro (2022-2026)",
    "Tiger 900 GT Pro (2024-2026)",
    "Tiger 900 Rally (2020-2026)",
    "Tiger Sport 660 (2022-2026)",
    "Tiger Sport 800 (2025-2026)",
    "Trident 660 (2021-2026)",
    "Trident 800 (2026)",
    # Yamaha
    "Aerox 155 (SE Asia) (2020-2026)",
    "Exciter 150 (Vietnam) (2015-2020)",
    "FJR1300 (2013-2022)",
    "FZ-S FI V3 (2019-2026)",
    "FZ-X (2021-2024)",
    "FZ1 Fazer (2006-2015)",
    "FZ25 (2017-2023)",
    "FZ6 Fazer (2004-2009)",
    "FZR1000 EXUP (1989-1995)",
    "FZS 25 (2023-2024)",
    "MT-01 (2005-2012)",
    "MT-03 (2020-2025)",
    "MT-07 (2018-2024)",
    "MT-07 (2025-2026)",
    "MT-09 (2021-2024)",
    "MT-09 SP (2021-2024)",
    "MT-09 Y-AMT (2024-2026)",
    "MT-10 (2016-2021)",
    "MT-10 SP (2022-2026)",
    "MT-15 (Indonesia) (2019-2024)",
    "MT-15 V1 (2019-2020)",
    "MT-15 V2 (2021-2024)",
    "MT-25 (2014-2026)",
    "RD350 (1973-1975)",
    "RD400 Daytona (1976-1979)",
    "RD500LC (1984-1986)",
    "RZV500R (Japan) (1984-1986)",
    "SR400 (2014-2020)",
    "Super Tenere XT1200Z (2014-2021)",
    "Tenere 700 (2019-2026)",
    "Tenere 700 World Raid (2022-2026)",
    "Tracer 7 (2020-2026)",
    "Tracer 9 GT (2021-2026)",
    "VMAX 1200 (1985-2007)",
    "VMAX 1700 (2009-2020)",
    "XSR155 (2019-2026)",
    "XSR700 (2018-2020)",
    "XSR700 (2021-2024)",
    "XSR900 (2022-2026)",
    "XSR900 GP (2024-2026)",
    "Y15ZR (Malaysia) (2015-2020)",
    "Y15ZR V2 (Malaysia) (2021-2026)",
    "YZF-R1 (2002-2003)",
    "YZF-R1 (2004-2006)",
    "YZF-R1 (2007-2008)",
    "YZF-R1 (2009-2014)",
    "YZF-R1 (2015-2019)",
    "YZF-R1 4C8",
    "YZF-R15 V1 (2008-2011)",
    "YZF-R15 V2 (2011-2017)",
    "YZF-R1M (2015-2023)",
    "YZF-R25 (Indonesia) (2014-2018)",
    "YZF-R3 (2015-2022)",
    "YZF-R6 (13S) (2008-2016)",
    "YZF-R6 (2006-2007)",
    "YZF-R6 (2017-2022)",
    "YZF-R6 (5SL) (2003-2005)",
    "YZF-R7 (2022-2026)",
    "YZF-R9 (2025)",
]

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
    # section 76: Rapid Bike's add-on modules are sold per model; Dimsport's
    # application list names the makes and models (no Harley-Davidson,
    # Indian, Bajaj, Hero, TVS or other Indian or Chinese make bar CFMoto,
    # Benelli and Kove)
    "RB-EVO-UNIV": {
        "add": {"models": _RAPID_BIKE_EVO_BIKES},
        "drop": {"displacement_min_cc": 300},
        "fits": (
            "Rapid Bike EVO fuel controller (Dimsport; EVO, EVO 2 or Easy kit "
            "by bike): the models Dimsport's Rapid Bike application list names "
            "under 31 makes, without years. None for Harley-Davidson, Indian, "
            "Bajaj, Hero, TVS, Jawa, Yezdi, Hyosung, Mahindra, QJ Motor, "
            "Zontes, Benda, Bimota, Norton, BSA or EBR; Royal Enfield's list "
            "names the Continental GT 500 only, MV Agusta's the Brutale 990 "
            "and 1090 only, Suzuki's no Hayabusa, B-King, GSX1400, Katana or "
            "Gixxer; carburetted bikes (GSX-R 750 1985-87, VMAX 1200) take "
            "no injector module"
        ),
        "urls": [
            "https://www.dimsport.it/en/applications-list/rapidbike/bike/",
            "https://www.dimsport.it/en/applications-list/rapidbike/bike/aprilia/",
            "https://www.dimsport.it/en/applications-list/rapidbike/bike/benelli/",
            "https://www.dimsport.it/en/applications-list/rapidbike/bike/bmw-motorrad/",
            "https://www.dimsport.it/en/applications-list/rapidbike/bike/buell/",
            "https://www.dimsport.it/en/applications-list/rapidbike/bike/cfmoto/",
            "https://www.dimsport.it/en/applications-list/rapidbike/bike/ducati/",
            "https://www.dimsport.it/en/applications-list/rapidbike/bike/honda-motorcycles/",
            "https://www.dimsport.it/en/applications-list/rapidbike/bike/husqvarna/",
            "https://www.dimsport.it/en/applications-list/rapidbike/bike/kawasaki/",
            "https://www.dimsport.it/en/applications-list/rapidbike/bike/kove/",
            "https://www.dimsport.it/en/applications-list/rapidbike/bike/ktm/",
            "https://www.dimsport.it/en/applications-list/rapidbike/bike/moto-guzzi/",
            "https://www.dimsport.it/en/applications-list/rapidbike/bike/mv-agusta/",
            "https://www.dimsport.it/en/applications-list/rapidbike/bike/royal-enfield/",
            "https://www.dimsport.it/en/applications-list/rapidbike/bike/suzuki-motorcycles/",
            "https://www.dimsport.it/en/applications-list/rapidbike/bike/triumph/",
            "https://www.dimsport.it/en/applications-list/rapidbike/bike/yamaha-motorcycles/",
            "https://www.dimsport.it/en/rapid-bike/rapid-bike-evo/",
        ],
    },
    # section 77: Dynojet sells the Power Commander 6 per bike, for the makes
    # on its brand list; the PCVI Stage 1/2 rows were copies of it
    "DJ-PC6": {
        "add": {"models": _DYNOJET_PC6_BIKES},
        "drop": {
            "engine_configs": ["I4", "V4"],
            "displacement_min_cc": 400,
            "displacement_max_cc": 1100,
            "categories": ["sport", "naked"],
        },
        "fits": (
            "Dynojet Power Commander 6 fuel-injection tuner, sold per bike: "
            "the fuel-injected four-strokes from 400 cc of the makes on "
            "Dynojet's brand list (dealer PC6 pages sampled by make). None "
            "for QJ Motor, Norton, Benda, Hero, BSA or Zontes (not on "
            "Dynojet's brand list); carburetted bikes (CBR900RR 1992-99, "
            "RC30, CBR1100XX 1997-98, ZX-7R, ZX-9R, ZRX1200R, FZR1000 EXUP, "
            "VMAX 1200, GSX-R 750 1985-87) take no fuel-injection tuner"
        ),
        "urls": [
            "https://www.dynojet.com/parts/",
            "https://fortnine.ca/en/dynojet-power-commander-6",
            "https://www.revzilla.com/motorcycle/dynojet-power-commander-6",
        ],
    },
    # section 78: K&N sells a replacement filter per bike for the makes on its
    # manufacturer list; the cruiser and Indian 150-400 rows were copies
    "KN-DROP": {
        "add": {"models": _KN_REPLACEMENT_FILTER_BIKES},
        "drop": {"displacement_min_cc": 300},
        "fits": (
            "K&N replacement (drop-in) air filter, sold per bike: the bikes of "
            "the makes on K&N's manufacturer list that the three generic K&N "
            "rows reached. None for Benelli, Hero, Hyosung, Jawa, Kove, "
            "Mahindra, MV Agusta, QJ Motor, TVS, Yezdi, Zontes, Benda, BSA, "
            "Bimota or EBR (not on K&N's list); bikes with a bike-named K&N "
            "row (R15 V4, RE 650s, CB300R, ZX-10R) take that row"
        ),
        "urls": [
            "https://www.knfilters.com/air-filters/search-by-manufacturer/",
            "https://www.knfilters.com/air-filters/aprilia",
            "https://www.knfilters.com/air-filters/bajaj",
            "https://www.knfilters.com/air-filters/bmw",
            "https://www.knfilters.com/air-filters/buell",
            "https://www.knfilters.com/air-filters/cfmoto",
            "https://www.knfilters.com/air-filters/ducati",
            "https://www.knfilters.com/air-filters/harley-davidson",
            "https://www.knfilters.com/air-filters/honda",
            "https://www.knfilters.com/air-filters/husqvarna",
            "https://www.knfilters.com/air-filters/indian",
            "https://www.knfilters.com/air-filters/kawasaki",
            "https://www.knfilters.com/air-filters/ktm",
            "https://www.knfilters.com/air-filters/moto-guzzi",
            "https://www.knfilters.com/air-filters/norton",
            "https://www.knfilters.com/air-filters/royal-enfield",
            "https://www.knfilters.com/air-filters/suzuki",
            "https://www.knfilters.com/air-filters/triumph",
            "https://www.knfilters.com/air-filters/yamaha",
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
