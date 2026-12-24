"""
MotoQuant — which fitted bikes the maker's own list was read for (Dec 2026)
==========================================================================

The December 2026 mod audit (``reports/mod_audit_2026_12.md``, section 40
on) narrows a row's fit to the bikes its maker's catalogue lists for the
product (``named_fitment.py``). A maker's list does not always settle every
bike a row keeps: a page may print no model years, or a year range that
covers a later model it does not name. Such a fit is kept and marked, so a
later pass can tell it from a checked one.

Each entry gives the catalog model names the maker's list was read for
(``checked``), the fitted bikes it was not read for (``unverified``), the
list that was read (``basis``), and why an unverified bike is kept
(``unverified_why``). The row then carries ``specifications["fit_check"]``::

    {"checked": [...], "unverified": [...], "basis": "...",
     "unverified_why": "..."}

Together the two lists are exactly the bikes the row fits on the shipped
catalog. ``tests/test_fit_checks.py`` holds them to the row's fit, so a
change to the fit, or a catalog bike the rule starts to catch, fails until
the bike is listed as checked or unverified.

* **SC-Project SC1-R carbon M08B-91C** (``SCP-SC1R-MV-B3``, section 40).
  SC-Project lists it for the "F3 800 (2017 - 2024) - EAS ABS - RC" only.
  It has no F3 RR entry; MV Agusta's 2022-on F3 800 is sold as the F3 RR,
  inside that year range, so the F3 RR stays and is unverified.
* **SC-Project CR-T titanium M08D-LT36T** (``SCP-M02-38C``, section 31,
  marked in section 40). The page is filed under "DRAGSTER 800" with no
  model years and names no RR, so the Dragster 800 RR is unverified.
* **SC-Project Rally Raid titanium H36A-101T / H49A-101T**
  (``SCP-AFTATWIN-SLIP``, section 40). SC-Project lists them for the
  "CRF1100L AFRICA TWIN (2020 - 2023) - ADVENTURE" and "(2024 - 2026) -
  ADVENTURE", which name both catalog models.

* **S&S Grand National 2-2** (``SS-GN-CRUISE``, section 56). S&S names
  the 2018-19 Fat Bob; the Low Rider S and Street Bob 114, which came
  later, are named only by dealers, so they are unverified.
* **Vance & Hines Stainless 2-1 Hi-Output** (``VH-HO-2IN1``, section 57).
  Vance & Hines and J&P both name the Fat Bob 114, Street Bob 114, Low
  Rider S and Low Rider ST; Vance & Hines names the Road Glide for its
  Hi-Output RR (section 58). Vance & Hines's table also names the Breakout,
  which J&P's page says it will not fit, so the Breakout 117 is unverified.
* **S&S Slash Cut 50-state slip-ons** (``SAS-LRST-SLP``, section 59). S&S
  lists 2018-2022 Low Riders, which in 2022 are the Low Rider S and ST, and
  ARH and Biohazard name both 117s. S&S's page stops at 2022; only dealers
  name the 2023-on Breakout 117, so it is unverified.
* **Termignoni Ducati full system** (``TERM-TI-FS``, section 60). The row
  fits every Ducati from 800 cc. Dealer pages for Termignoni's complete
  systems name 19 of its 29 bikes. For the other ten only slip-ons, or
  nothing, turned up; Termignoni's own catalogue (about 30 pages, no brand
  filter) was not read through, so they stay, unverified.

* **Rapid Bike EVO fuel controller** (``RB-EVO-UNIV``, section 76).
  Dimsport's Rapid Bike application list names a model with no years, so a
  bike it names is checked. A bike it names only by a sibling or a market
  name ("GB 350" for the H'ness CB350, "Z 1000 SX Ninja" for the Ninja
  1000SX, "CMX 1100 REBEL DCT", "Thruxton/Scrambler", Factory, SE, SP and
  World Raid variants) is unverified.

* **Dynojet Power Commander 6** (``DJ-PC6``, section 77). Dynojet sells the
  PC6 per bike. A bike is checked where a sampled dealer PC6 page names it
  with years overlapping the catalog row; the other bikes of each make on
  Dynojet's brand list are extrapolated and unverified.

* **K&N replacement air filter** (``KN-DROP``, section 78). A model both
  readers found on K&N's make page is checked; a model one or both missed,
  or found only as a sibling, is unverified.

Section 80 read every bike sections 60, 66 and 76-78 had left unverified
again (``scripts/mod_fitment_reads_2026_12.json``): it is checked, dropped
from the rule, or kept unverified for the reason given beside it.

Section 42 adds the 600 cc maker-line exhaust rows (``maker_lines.py``
builds their entries): a bike is checked where a maker or dealer page names
it, and unverified where the listing a read reported could not be found
again or names the bike only by a sibling model.
"""

from __future__ import annotations

import json

from .maker_lines import fit_checks as maker_line_fit_checks
from .named_fitment import NAMED_FITMENT

KEY = "fit_check"

# part_number -> the catalog bikes the maker's list was read for, the fitted
# bikes it was not, the list read, and why an unverified bike is kept.
FIT_CHECKS: dict[str, dict] = {
    "SCP-SC1R-MV-B3": {
        "checked": ("F3 800 (2014-2025)",),
        "unverified": ("F3 RR (2024-2026)",),
        "basis": (
            "SC-Project lists the SC1-R carbon M08B-91C for the F3 800 "
            "(2017 - 2024) - EAS ABS - RC (mod audit section 40)"
        ),
        "unverified_why": (
            "SC-Project has no F3 RR entry; its F3 800 entry runs to 2024, "
            "when MV Agusta sold the F3 800 as the F3 RR, but does not name it"
        ),
    },
    "SCP-M02-38C": {
        "checked": ("Brutale 800 Dragster (2016-2023)",),
        "unverified": ("Dragster 800 RR (2018-2026)",),
        "basis": (
            "SC-Project lists the CR-T titanium M08D-LT36T for the Dragster "
            "800, with no model years (mod audit sections 31 and 40)"
        ),
        "unverified_why": (
            "SC-Project's Dragster 800 page prints no model years and names no RR"
        ),
    },
    "SCP-AFTATWIN-SLIP": {
        "checked": (
            "CRF1100L Africa Twin (2020-2026)",
            "CRF1100L Africa Twin Adventure Sports (2020-2026)",
        ),
        "unverified": (),
        "basis": (
            "SC-Project lists the Rally Raid titanium H36A-101T for the "
            "CRF1100L Africa Twin (2020 - 2023) - Adventure and H49A-101T for "
            "the CRF1100L Africa Twin (2024 - 2026) - Adventure (mod audit "
            "section 40)"
        ),
        "unverified_why": "",
    },
    "SS-GN-CRUISE": {
        "checked": ("Fat Bob 114 (2018-2026)",),
        "unverified": ("Low Rider S 117 (2022-2026)", "Street Bob 114 (2021-2026)"),
        "basis": (
            "S&S lists its Grand National 2-2 (550-0815A / 550-0816A) for the "
            "2018-19 Street Bob, Low Rider, Slim, Fat Bob and Deluxe and its "
            "Fat Bob version 550-0781A for the 2018-19 Fat Bob (mod audit "
            "section 56)"
        ),
        "unverified_why": (
            "S&S's own page and its CARB EO K-010-7 cover 2018-19 Softails; "
            "the 2020-on Low Rider S and 2021-on Street Bob 114 are named only "
            "by dealers' lists (PartsGiant FXLRS 2020-2024; 'Street Bob' "
            "2018-2026 at American Classic Motors)"
        ),
    },
    "VH-HO-2IN1": {
        "checked": (
            "Fat Bob 114 (2018-2026)",
            "Low Rider S 117 (2022-2026)",
            "Low Rider ST (2022-2026)",
            "Road Glide (2023-2026)",
            "Street Bob 114 (2021-2026)",
        ),
        "unverified": ("Breakout 117 (2023-2026)",),
        "basis": (
            "Vance & Hines lists its Stainless 2-1 Hi-Output 27331 / 47331 "
            "for the M8 Softail Fat Bob 114 2018-2024, Street Bob 114 "
            "2021-2024, Low Rider S 2020-2024 and Low Rider ST 2022-2024, and "
            "J&P's page for the same part numbers lists the same four (mod "
            "audit section 57); its Hi-Output RR 2-into-1 27321 / 47321 for "
            "the Road Glide 2017-2023 (mod audit section 58)"
        ),
        "unverified_why": (
            "Vance & Hines's table names the Breakout 2018-19 and 2023-24, but "
            "J&P's page for 27331 / 47331 says it 'will not fit Fat Boy or "
            "Breakout models'"
        ),
    },
    "SAS-LRST-SLP": {
        "checked": ("Low Rider S 117 (2022-2026)", "Low Rider ST (2022-2026)"),
        "unverified": ("Breakout 117 (2023-2026)",),
        "basis": (
            "S&S lists its Slash Cut 50-state slip-ons 550-0752B / 550-0753B "
            "for 2018-2022 Softail Low Riders (in 2022 the Low Rider S and "
            "ST), and ARH Custom (Low Rider S 117 and Low Rider ST 117 "
            "2022-2024) and Biohazard Cycles (2022-2023) name both (mod audit "
            "section 59)"
        ),
        "unverified_why": (
            "S&S's page covers 2018-2022 Softails (the Breakout 114); the "
            "2023-on Breakout 117 is named only by dealers' lists (ARH Custom "
            "FXBR 2023-2026, Biohazard Cycles FXBR 2023)"
        ),
    },
    "TERM-TI-FS": {
        "checked": (
            "1199 Panigale (2012-2014)",
            "1299 Panigale (2015-2017)",
            "848 (2008-2010)",
            "848 EVO (2011-2013)",
            "959 Panigale (2016-2019)",
            "DesertX (2022-2026)",
            "Diavel 1260 S (2019-2022)",
            "Diavel V4 (2023-2026)",
            "Hypermotard 950 (2019-2026)",
            "Monster 1200 (2014-2016)",
            "Monster 1200 (2017-2021)",
            "Multistrada V2 S (2022-2026)",
            "Multistrada V4 (2021-2026)",
            "Panigale V2 (2020-2024)",
            "Panigale V2 (2025-2026)",
            "Panigale V4 (2018-2024)",
            "Panigale V4 (2025)",
            "Panigale V4R (2019-2022)",
            "Panigale V4R (2023-2025)",
            "Scrambler Icon 800 (2015-2022)",
            "Streetfighter V2 (2022-2025)",
            "Streetfighter V4 (2020-2024)",
            "Streetfighter V4S (2024)",
            "Streetfighter V4S (2025)",
        ),
        "unverified": (
            "1098 (2007-2008)",
            "996 Biposto (1999-2001)",
            "999 (2003-2004)",
            "999 (2005-2006)",
            "Streetfighter V4 SP (2022-2024)",
        ),
        "basis": (
            "dealer pages for Termignoni complete systems (and Ducati "
            "Performance's, made by Termignoni): 848 / EVO (96031010B + "
            "96198709B), 959 / 1199 / 1299 Panigale (D155COLLT, D17009400ITC), "
            "Panigale V2, Streetfighter V2 and Multistrada V2 2021-2024 "
            "(D22009400TNC), Panigale V4 / R 2018-2024 (D20009400TNT, "
            "D18209401ITX), Panigale V4 2025 (D23109400ITC), Streetfighter V4 "
            "2020-2024 (D20509400TNT), Monster 1200 (96481211A), Scrambler 800 "
            "2015-2020 (96480691A), Hypermotard 950 2019-2023 (96481601A), "
            "Multistrada V4 2020-2024 (D21109440ITC), Diavel V4 2023-on "
            "(D22209440ITI, semi-full) and Diavel 1260 2020-2022 (96481862AA) "
            "(mod audit section 60); DesertX 2023-2025 (96482052AA, Ducati's "
            "'Racing complete exhaust system', made by Termignoni) and Panigale "
            "V2 2025 (96482461BA) (mod audit section 80)"
        ),
        "unverified_why": (
            "1098 (2007-2008), 996 Biposto (1999-2001), 999 (2003-2004) and "
            "999 (2005-2006): older than Termignoni's current list of 16 "
            "Ducati models, and no archive list could be read; Streetfighter V4 "
            "SP (2022-2024): the Streetfighter V4 is listed, the SP is not named"
        ),
    },
    "TRASK-VT-TURBO": {
        "checked": (
            "Breakout 117 (2023-2026)",
            "Fat Bob 114 (2018-2026)",
            "Forty-Eight (2016-2022)",
            "Low Rider S 117 (2022-2026)",
            "Low Rider ST (2022-2026)",
            "Road Glide (2023-2026)",
            "Street Bob 114 (2021-2026)",
            "V-Rod Muscle (2009-2017)",
            "VRSCA V-Rod (2002-2006)",
        ),
        "unverified": (),
        "basis": (
            "Trask's turbo systems page: Stage 1 for 88-114 cu in and 1200 cc "
            "motors, Stage 2 for 117 cu in and larger, all Delphi EFI H-D "
            "models including 2017-2026 Milwaukee 8s and 2007-2022 Evo "
            "Sportsters; the Sportster kit TM-SP2207 ('2007+ Sportster', "
            "'designed for 1200cc or larger'); Trask's V-Rod turbo kit page "
            "(mod audit sections 66 and 80)"
        ),
        "unverified_why": "",
    },
}


# section 76: Dimsport's Rapid Bike list names these only by the plain model;
# section 80 found the EVO listed for the plain model's same years
_RB_EVO_UNVERIFIED = {
    "MT-09 Y-AMT (2024-2026)": "the MT-09 is listed, not its Y-AMT",
    "MT-10 SP (2022-2026)": "'MT-10 / FZ-10', not the SP",
    "Tenere 700 World Raid (2022-2026)": "'Tenere 700', not the World Raid",
    "RS 660 Extrema (2024-2025)": "'RS 660', not the Extrema",
    "Versys 1000 SE (2022-2024)": "'Versys 1000', not the SE",
    "Norden 901 Expedition (2025)": "'NORDEN 901', not the Expedition",
}
_RB_EVO_BIKES = NAMED_FITMENT["RB-EVO-UNIV"]["add"]["models"]
FIT_CHECKS["RB-EVO-UNIV"] = {
    "checked": tuple(sorted(set(_RB_EVO_BIKES) - set(_RB_EVO_UNVERIFIED))),
    "unverified": tuple(sorted(_RB_EVO_UNVERIFIED)),
    "basis": (
        "Dimsport's Rapid Bike application list (add-on modules by make and "
        "model), read twice (mod audit section 76); the Ninja 1000SX and Tuono "
        "660 Factory are named by dealers' EVO pages (mod audit section 80)"
    ),
    "unverified_why": "; ".join(
        f"{bike}: {why}" for bike, why in sorted(_RB_EVO_UNVERIFIED.items())
    ),
}
assert set(_RB_EVO_UNVERIFIED) <= set(_RB_EVO_BIKES)

# section 77: the Power Commander 6, sampled by make
_PC6_CHECKED = (
    "1190 RC8 R (2009-2010)",
    "1190 RC8 R (2011-2013)",
    "1199 Panigale (2012-2014)",
    "1299 Panigale (2015-2017)",
    "450 Rally (2023-2026)",
    "450MT (2024-2026)",
    "450SR (2022-2026)",
    "675SR-R (2024-2026)",
    "690 Duke R (2012-2015)",
    "690 Duke R (2016-2017)",
    "690 SMC R (2019-2024)",
    "701 Supermoto (2016)",
    "701 Supermoto (2017-2023)",
    "790 Adventure (2019-2022)",
    "790 Duke (2018-2022)",
    "800X (2023-2026)",
    "848 (2008-2010)",
    "848 EVO (2011-2013)",
    "890 Duke (2020-2023)",
    "890 SMT (2023-2026)",
    "959 Panigale (2016-2019)",
    "996 Biposto (1999-2001)",
    "Bonneville Bobber (2017-2024)",
    "Bonneville T100 (2017-2020)",
    "Bonneville T120 (2016-2026)",
    "Breakout 117 (2023-2026)",
    "Bullet 500 (2008-2020)",
    "CB1100 (2013-2020)",
    "CB500F (2019-2026)",
    "CB500X (2019-2024)",
    "CB650F (2014-2016)",
    "CB650F (2017-2018)",
    "CBR 1000RR Fireblade (2004-2007)",
    "CBR 1000RR Fireblade SP (2017-2019)",
    "CBR 600RR (2007-2012)",
    "CBR 600RR (2013-2020)",
    "CBR1000RR (2008-2012)",
    "CBR600RR (2024-2026)",
    "CBR650R (2019-2024)",
    "CBR929RR Fireblade (2000-2001)",
    "CBR954RR Fireblade (2002-2003)",
    "CRF1100L Africa Twin (2020-2026)",
    "CRF1100L Africa Twin Adventure Sports (2020-2026)",
    "Challenger (2020-2026)",
    "Chief Bobber Dark Horse (2022-2026)",
    "Chief Dark Horse (2022-2026)",
    "Chieftain Dark Horse (2023-2026)",
    "Continental GT 650 (2018-2024)",
    "Daytona 675 (2013-2017)",
    "Diavel 1260 S (2019-2022)",
    "Eliminator 450 (2024-2026)",
    "F850GS (2018-2026)",
    "FJR1300 (2013-2015)",
    "FJR1300 (2016-2022)",
    "FZ1 Fazer (2006-2015)",
    "FZ6 Fazer (2004-2009)",
    "Fat Bob 114 (2018-2026)",
    "Forty-Eight (2016-2022)",
    "GSF1250 Bandit (2007-2016)",
    "GSX-8R (2024-2026)",
    "GSX-8S (2023-2026)",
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
    "GSX-R750 K5 (2005)",
    "GSX-R750 K6 (2006-2007)",
    "GSX-S750 (2015-2016)",
    "GSX-S750 (2017-2021)",
    "GSX1400 (2001-2008)",
    "Hayabusa (2008-2012)",
    "Hayabusa (2021-2024)",
    "Hayabusa 25th Anniversary (2024)",
    "Hayabusa GSX1300R Gen1",
    "Himalayan 411 (2016-2023)",
    "Hypermotard 950 (2019-2026)",
    "Interceptor 650 (2018-2024)",
    "Iron 883 (2016-2022)",
    "K1300S (2008-2016)",
    "KLR 650 (2022-2024)",
    "Katana (2019-2024)",
    "Leoncino 500 (2018-2026)",
    "Low Rider S 117 (2022-2026)",
    "Low Rider ST (2022-2026)",
    "MT-01 (2005-2012)",
    "MT-07 (2018-2024)",
    "MT-07 (2025-2026)",
    "MT-09 (2021-2024)",
    "MT-09 SP (2021-2024)",
    "MT-09 Y-AMT (2024-2026)",
    "MT-10 (2016-2021)",
    "Monster 1200 (2014-2016)",
    "Monster 821 (2017-2020)",
    "Ninja 1000 (Z1000SX) (2011-2019)",
    "Ninja 1000SX (2020-2026)",
    "Ninja 500 (2024-2026)",
    "Ninja 650 (2020-2024)",
    "Ninja H2 (2015-2016)",
    "Ninja H2 (2017-2018)",
    "Ninja H2 (2019-2023)",
    "Ninja H2 SX (2018-2023)",
    "Ninja H2R (2015-2026)",
    "Ninja ZX-10R (2004-2005)",
    "Ninja ZX-10R (2006-2007)",
    "Ninja ZX-10R (2008-2010)",
    "Ninja ZX-10R (2011-2015)",
    "Ninja ZX-10R (2021-2024)",
    "Ninja ZX-10RR (2021-2024)",
    "Ninja ZX-12R (2000-2006)",
    "Ninja ZX-14R (2012-2023)",
    "Ninja ZX-6R (2009-2012)",
    "Ninja ZX-6R (2019-2024)",
    "Norden 901 (2022-2026)",
    "Panigale V2 (2020-2024)",
    "Pursuit Dark Horse (2024-2025)",
    "R nineT (2014-2023)",
    "R1200GS (2013-2018)",
    "RS 660 (2021-2026)",
    "RS 660 Extrema (2024-2025)",
    "RS 660 Factory (2025)",
    "RSV Mille (2001-2004)",
    "Rebel 1100 (2021-2026)",
    "Road Glide (2023-2026)",
    "Rocket 3 R (2020-2026)",
    "S 1000 RR (2015-2018)",
    "SV650 (2016-2026)",
    "SV650X (2018-2020)",
    "SV650X (2021-2024)",
    "Scout (2015-2024)",
    "Scrambler 1100 (2018-2024)",
    "Scrambler Icon 800 (2015-2022)",
    "Speed Triple 1050 (2005-2010)",
    "Speed Triple 1050 (2011-2015)",
    "Speed Triple 1200 RS (2021-2024)",
    "Speed Twin 1200 (2019-2020)",
    "Speed Twin 1200 (2021-2024)",
    "Speed Twin 900 (2019-2024)",
    "Street Triple 675 (2007-2012)",
    "Street Triple 765 R (2023-2026)",
    "Street Triple 765 RS (2020-2024)",
    "Super Tenere XT1200Z (2014-2021)",
    "TL1000R (1998-2003)",
    "TRK 502 (2017-2024)",
    "Tenere 700 (2019-2026)",
    "Tenere 700 World Raid (2022-2026)",
    "Thruxton 1200 R (2016-2022)",
    "Tiger 900 Rally (2020-2023)",
    "Tiger 900 Rally Pro (2024-2026)",
    "Tiger Sport 660 (2022-2026)",
    "Trident 660 (2021-2026)",
    "Tuareg 660 (2022-2026)",
    "Tuono 1000 R (2006)",
    "Tuono 1000 R (2007-2010)",
    "Tuono 660 (2021-2026)",
    "Tuono 660 Factory (2022-2026)",
    "V-Rod Muscle (2009-2017)",
    "V-Strom 1050 (2020-2022)",
    "V-Strom 650 (DL650) (2012-2016)",
    "V-Strom 650 (DL650) (2017-2023)",
    "V-Strom 800DE (2023-2026)",
    "VFR800F Interceptor (2014-2021)",
    "VMAX 1700 (2009-2020)",
    "VRSCA V-Rod (2002-2006)",
    "VTR1000 SP2 (RC51) (2002-2006)",
    "Versys 1000 (2019-2024)",
    "Versys 1000 SE (2022-2024)",
    "Versys 650 (2015-2020)",
    "Versys 650 (2021-2024)",
    "Vitpilen 701 (2018-2022)",
    "Vulcan S (2015-2026)",
    "W800 (2019-2026)",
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
    "YZF-R6 (13S) (2008-2016)",
    "YZF-R6 (2006-2007)",
    "YZF-R6 (2017-2022)",
    "YZF-R6 (5SL) (2003-2005)",
    "YZF-R7 (2022-2026)",
    "YZF-R9 (2025)",
    "Z 650 (2017-2024)",
    "Z H2 (2020-2025)",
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
)
# section 80: fitted, not named by the list that was read
_PC6_UNVERIFIED = {
    "890 Adventure R (2021-2024)": "dealers name the 890 Adventure, not the R",
    "890 Duke R (2020-2024)": "dealers name the 890 Duke, not the R",
    "Norden 901 Expedition (2025)": "a dealer names the Norden, not the Expedition",
    "Speed Twin 1200 RS (2024-2026)": "Dynojet lists the Speed Twin 1200, not the RS",
    "XSR900 GP (2024-2026)": "Dynojet lists the XSR900 to 2024, not the GP",
    "Z H2 SE (2024-2025)": "Dynojet lists the SE 2021-2023, the Z H2 to 2024",
    "Bear 650 (2024-2025)": "one dealer against Dynojet's Royal Enfield list",
    "Shotgun 650 (2024-2026)": "a dealer's Power Commander, V or 6 not said",
    "Super Meteor 650 (2023-2026)": "a dealer's Power Commander, V or 6 not said",
    "RSV4 1000 (2009-2014)": "a dealer against Dynojet's Aprilia list",
    "F4 1000 R (2010-2018)": "a dealer against Dynojet's MV Agusta list",
    "S1000R (2021-2024)": (
        "one dealer's 2020-2024 title for the part Dynojet lists for 2017-18"
    ),
    "Scout Bobber (2025-2026)": "a dealer; Dynojet lists the Scout Bobber 2018-2024",
    "Street Bob 114 (2021-2026)": "a dealer; Dynojet lists a Power Vision for it",
    "Scrambler 1200 XE (2023-2026)": "a dealer; Dynojet lists the XE 2019-2022",
    "Tracer 7 (2020-2026)": "a dealer; Dynojet lists the Tracer 700 2017-2019",
    "V-Strom 1050 (2023-2026)": "a dealer; Dynojet lists the V-Strom 1050 to 2022",
    "Ninja ZX-6R (2003-2004)": (
        "Dynojet's 2003 and 2004 pages count three products that did not load"
    ),
}
_PC6_BIKES = NAMED_FITMENT["DJ-PC6"]["add"]["models"]
FIT_CHECKS["DJ-PC6"] = {
    "checked": tuple(sorted(_PC6_CHECKED)),
    "unverified": tuple(sorted(_PC6_UNVERIFIED)),
    "basis": (
        "a dealer Power Commander 6 page for the bike (RevZilla, J&P Cycles "
        "or Cycle Gear 'dynojet-power-commander-6-<make>-<model>-<years>'; "
        "years overlapping the catalog row; mod audit section 77), or "
        "Dynojet's own US or UK page, a dealer's page or a dealer's fitment "
        "list naming it (mod audit section 80)"
    ),
    "unverified_why": "; ".join(
        f"{bike}: {why}" for bike, why in sorted(_PC6_UNVERIFIED.items())
    ),
}
assert set(_PC6_CHECKED) | set(_PC6_UNVERIFIED) == set(_PC6_BIKES)

# section 78: K&N's replacement filter, read from K&N's make pages
_KN_CHECKED = (
    "101 Scout (2025-2026)",
    "1098 (2007-2008)",
    "1125R (2008-2010)",
    "1190 RC8 R (2009-2010)",
    "1190 RC8 R (2011-2013)",
    "1199 Panigale (2012-2014)",
    "1290 Super Adventure R (2021-2026)",
    "1290 Super Duke R (2022-2024)",
    "1299 Panigale (2015-2017)",
    "1390 Super Duke R EVO (2024-2026)",
    "250 Adventure (2020-2026)",
    "300NK (2024-2026)",
    "300SR (2024-2026)",
    "390 Adventure (2020-2024)",
    "390 Adventure (2025-2026)",
    "390 Duke Gen 3 (2024-2026)",
    "450MT (2024-2026)",
    "450NK (2024-2026)",
    "450SR (2022-2026)",
    "650NK (2023-2026)",
    "675SR-R (2024-2026)",
    "690 Duke R (2012-2015)",
    "690 Duke R (2016-2017)",
    "690 SMC R (2019-2024)",
    "700CL-X Sport (2022-2026)",
    "701 Supermoto (2016)",
    "701 Supermoto (2017-2023)",
    "750 H2 Mach IV (1972-1975)",
    "790 Adventure (2019-2022)",
    "790 Duke (2018-2022)",
    "800MT Sport (2022-2026)",
    "800NK (2023-2026)",
    "848 (2008-2010)",
    "848 EVO (2011-2013)",
    "890 Adventure R (2021-2024)",
    "890 Duke (2020-2023)",
    "890 Duke R (2020-2024)",
    "890 SMT (2023-2026)",
    "959 Panigale (2016-2019)",
    "990 Duke (2024-2026)",
    "B-King (2008-2012)",
    "Bonneville T100 (2017-2020)",
    "Bonneville T100 (2021-2026)",
    "Bonneville T120 (2016-2026)",
    "Bullet 350 (2023-2026)",
    "Bullet 500 (2008-2020)",
    "CB1000 Hornet (2025-2026)",
    "CB1000 Hornet SP (2025-2026)",
    "CB1000R (2021-2024)",
    "CB1100 (2013-2020)",
    "CB300F (2022-2025)",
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
    "CBR300R (2014-2018)",
    "CBR500R (2022-2026)",
    "CBR600RR (2024-2026)",
    "CBR650R (2019-2024)",
    "CBR650R E-Clutch (2024-2026)",
    "CBR900RR (1998-1999)",
    "CBR900RR Fireblade (1992-1995)",
    "CBR929RR Fireblade (2000-2001)",
    "CBR954RR Fireblade (2002-2003)",
    "CL500 (2023-2026)",
    "CMX500 Rebel (2017-2026)",
    "CR500R (1989-2001)",
    "CRF1100L Africa Twin (2020-2026)",
    "CRF1100L Africa Twin Adventure Sports (2020-2026)",
    "CRF250L (2021-2024)",
    "CRF300L Rally (2021-2026)",
    "Challenger (2020-2026)",
    "Chief Bobber Dark Horse (2022-2026)",
    "Chief Dark Horse (2022-2026)",
    "Chieftain Dark Horse (2023-2026)",
    "Classic 350 (2021-2026)",
    "Classic 350 Halcyon (2024-2025)",
    "Daytona 675 (2013-2017)",
    "Daytona 955i (2002-2005)",
    "DesertX (2022-2026)",
    "Diavel 1260 S (2019-2022)",
    "Diavel V4 (2023-2026)",
    "Dominar 400 (2019-2024)",
    "Duke 200 (2017-2023)",
    "Duke 250 (2017-2023)",
    "Duke 390 (2013-2016)",
    "Duke 390 (2017-2023)",
    "Eliminator 450 (2024-2026)",
    "Exciter 150 (Vietnam) (2015-2020)",
    "F 900 GS (2024-2026)",
    "F 900 XR (2020-2026)",
    "F850GS (2018-2026)",
    "F900R (2020-2026)",
    "FJR1300 (2013-2015)",
    "FJR1300 (2016-2022)",
    "FTR 1200 S (2019-2024)",
    "FZ1 Fazer (2006-2015)",
    "FZ6 Fazer (2004-2009)",
    "FZR1000 EXUP (1989-1995)",
    "Fat Bob 114 (2018-2026)",
    "Forty-Eight (2016-2022)",
    "G 310 RR (2024-2025)",
    "G310GS (2017-2026)",
    "G310R (2017-2026)",
    "G310RR (2021-2026)",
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
    "GSX-R750 K5 (2005)",
    "GSX-R750 K6 (2006-2007)",
    "GSX-S1000 (2021-2024)",
    "GSX-S1000GT (2022-2026)",
    "GSX-S1000GX (2024-2026)",
    "GSX-S750 (2015-2016)",
    "GSX-S750 (2017-2021)",
    "GSX-S950 (2022-2026)",
    "GT750 'Water Buffalo' (1971-1977)",
    "Goan Classic 350 (2024-2025)",
    "HP4 Race (2017-2018)",
    "Hayabusa (2008-2012)",
    "Hayabusa (2021-2024)",
    "Hayabusa 25th Anniversary (2024)",
    "Hayabusa GSX1300R Gen1",
    "Himalayan 411 (2016-2023)",
    "Hunter 350 (2022-2026)",
    "Hypermotard 698 Mono (2024-2026)",
    "Hypermotard 950 (2019-2026)",
    "Iron 883 (2016-2022)",
    "K1300S (2008-2016)",
    "K1600 GT (2022-2026)",
    "KLR 650 (2022-2024)",
    "KLX300 (2021-2026)",
    "Katana (2019-2024)",
    "M 1000 R (2023-2026)",
    "M 1000 RR (2025)",
    "M 1000 XR (2024-2026)",
    "M1000RR (2021-2024)",
    "MT-01 (2005-2012)",
    "MT-03 (2020-2025)",
    "MT-07 (2018-2024)",
    "MT-07 (2025-2026)",
    "MT-09 (2021-2024)",
    "MT-09 SP (2021-2024)",
    "MT-09 Y-AMT (2024-2026)",
    "MT-10 (2016-2021)",
    "MT-10 SP (2022-2026)",
    "Meteor 350 (2020-2026)",
    "Monster 1200 (2014-2016)",
    "Monster 1200 (2017-2021)",
    "Monster 821 (2017-2020)",
    "Monster 937 (2021-2026)",
    "Multistrada V2 S (2022-2026)",
    "Multistrada V4 (2021-2026)",
    "Multistrada V4 RS (2024-2026)",
    "NC750X (2021-2026)",
    "NT1100 (2022-2026)",
    "NX500 (2024-2026)",
    "Ninja 1000 (Z1000SX) (2011-2019)",
    "Ninja 1000SX (2020-2026)",
    "Ninja 1100SX (2025-2026)",
    "Ninja 300 (2013-2024)",
    "Ninja 400 (2018-2024)",
    "Ninja 500 (2024-2026)",
    "Ninja 650 (2020-2024)",
    "Ninja H2 (2015-2016)",
    "Ninja H2 (2017-2018)",
    "Ninja H2 (2019-2023)",
    "Ninja H2 SX (2018-2023)",
    "Ninja H2 SX SE+ (2024-2026)",
    "Ninja RR Mono 250 (Indonesia) (2014-2017)",
    "Ninja ZX-12R (2000-2006)",
    "Ninja ZX-14R (2012-2023)",
    "Ninja ZX-4R (2024-2026)",
    "Ninja ZX-4RR (2023-2026)",
    "Ninja ZX-6R (2003-2004)",
    "Ninja ZX-6R (2009-2012)",
    "Ninja ZX-6R (2019-2024)",
    "Ninja ZX-7R (2000-2003)",
    "Ninja ZX-9R (2000-2003)",
    "Norden 901 (2022-2026)",
    "Norden 901 Expedition (2025)",
    "Panigale V2 (2020-2024)",
    "Panigale V2 (2025-2026)",
    "Panigale V4 (2018-2024)",
    "Panigale V4 (2025)",
    "Panigale V4R (2019-2022)",
    "Panigale V4R (2023-2025)",
    "Pulsar 150 (2009-2023)",
    "Pulsar 200 (2007-2012)",
    "Pulsar 220F (2007-2024)",
    "Pulsar NS 200 (2017-2020)",
    "Pulsar NS200 (2012-2016)",
    "Pulsar NS200 BS6 (2020-2026)",
    "Pursuit Dark Horse (2024-2025)",
    "R 12 nineT (2024-2026)",
    "R 1250 GS (2019-2025)",
    "R 1250 RT (2021-2024)",
    "R 1300 GS (2024-2026)",
    "R 1300 R (2025-2026)",
    "R 18 (2020-2026)",
    "R nineT (2014-2023)",
    "R1200GS (2013-2018)",
    "RC 200 (2022-2024)",
    "RC 390 (2022-2024)",
    "RC 390 Gen 3 (2024-2026)",
    "RD350 (1973-1975)",
    "RS 457 (2024-2026)",
    "RS 660 (2021-2026)",
    "RS 660 Extrema (2024-2025)",
    "RS 660 Factory (2025)",
    "RSV Mille (2001-2004)",
    "RSV4 1000 (2009-2014)",
    "RSV4 1100 Factory FW1A (2025-2026)",
    "RSV4 Factory (2021-2024)",
    "Raider R150 Fi (2017-2026)",
    "Rebel 1100 (2021-2026)",
    "Road Glide (2023-2026)",
    "S 1000 RR (2015-2018)",
    "S 1000 RR (2019-2024)",
    "S1000R (2021-2024)",
    "S1000XR (2020-2023)",
    "S1000XR (2024-2026)",
    "SR400 (2014-2020)",
    "SV650 (2016-2026)",
    "SV650X (2018-2020)",
    "SV650X (2021-2024)",
    "Scout (2015-2024)",
    "Scout Bobber (2025-2026)",
    "Scram 411 (2022-2026)",
    "Scrambler 1100 (2018-2024)",
    "Scrambler 1200 XE (2023-2026)",
    "Scrambler 400X (2023-2026)",
    "Scrambler Icon 800 (2015-2022)",
    "Speed 400 (2023-2024)",
    "Speed Triple 1050 (2005-2010)",
    "Speed Triple 1050 (2011-2015)",
    "Speed Triple 1200 RR (2022-2026)",
    "Speed Triple 1200 RS (2021-2024)",
    "Speed Twin 1200 (2019-2020)",
    "Speed Twin 1200 (2021-2024)",
    "Speed Twin 1200 (2025-2026)",
    "Speed Twin 1200 RS (2024-2026)",
    "Speed Twin 900 (2019-2024)",
    "Sport Chief (2023-2026)",
    "Sprint ST 955i (2003-2004)",
    "Street Triple 675 (2007-2012)",
    "Street Triple 765 R (2023-2026)",
    "Street Triple 765 RS (2020-2024)",
    "Streetfighter V2 (2022-2025)",
    "Streetfighter V4 (2020-2024)",
    "Streetfighter V4 SP (2022-2024)",
    "Streetfighter V4S (2024)",
    "Streetfighter V4S (2025)",
    "Super Tenere XT1200Z (2014-2021)",
    "Svartpilen 250 (2024-2026)",
    "Svartpilen 401 (2020-2024)",
    "TL1000R (1998-2003)",
    "Tenere 700 (2019-2026)",
    "Tenere 700 World Raid (2022-2026)",
    "Thruxton 1200 R (2016-2022)",
    "Tiger 900 GT Pro (2024-2026)",
    "Tiger 900 Rally (2020-2023)",
    "Tiger 900 Rally Pro (2024-2026)",
    "Tiger Sport 660 (2022-2026)",
    "Tiger Sport 800 (2025-2026)",
    "Tracer 7 (2020-2026)",
    "Tracer 9 GT (2021-2026)",
    "Trident 660 (2021-2026)",
    "Trident 800 (2026)",
    "Tuareg 660 (2022-2026)",
    "Tuono 1000 R (2006)",
    "Tuono 1000 R (2007-2010)",
    "Tuono 457 (2025-2026)",
    "Tuono 660 (2021-2026)",
    "Tuono 660 Factory (2022-2026)",
    "Tuono V4 1100 (2021-2024)",
    "Tuono V4 Factory (2025-2026)",
    "V-Rod Muscle (2009-2017)",
    "V-Strom 1050 (2020-2022)",
    "V-Strom 1050 (2023-2026)",
    "V-Strom 650 (DL650) (2012-2016)",
    "V-Strom 650 (DL650) (2017-2023)",
    "V-Strom 800DE (2023-2026)",
    "V85 TT (2019-2020)",
    "V85 TT (2021-2023)",
    "V85 TT (2024-2026)",
    "VFR800F Interceptor (2014-2021)",
    "VMAX 1200 (1985-2007)",
    "VMAX 1700 (2009-2020)",
    "VRSCA V-Rod (2002-2006)",
    "VTR1000 SP2 (RC51) (2002-2006)",
    "Versys 1000 (2019-2024)",
    "Versys 1000 SE (2022-2024)",
    "Versys 650 (2015-2020)",
    "Versys 650 (2021-2024)",
    "Vitpilen 401 (2020-2024)",
    "Vitpilen 701 (2018-2022)",
    "Vulcan S (2015-2026)",
    "X-ADV 750 (2021-2026)",
    "XB12R Firebolt (2004-2010)",
    "XL750 Transalp (2023-2026)",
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
    "Z 650 (2017-2024)",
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
)
# section 80: a dealer names a K&N filter for these; K&N's lists do not
_KN_UNVERIFIED = {
    "390 Adventure SW (2024-2025)": "a dealer's KT-1217 list, seen once; not on K&N's",
    "Bonneville Bobber (2017-2024)": "one dealer's TB-9016 page (2016-20)",
    "Pulsar RS 200 (2015-2024)": "two Indian dealers' titles (BA-3717)",
    "Street Bob 114 (2021-2026)": "K&N lists the 107 and the 117; a dealer a 2021 one",
    "Thunderbird 350 (2012-2019)": "Indian dealers' titles (RO-5010)",
    "X440 (2023-2026)": "one Indian dealer (KT-1217)",
}
_KN_BIKES = NAMED_FITMENT["KN-DROP"]["add"]["models"]
FIT_CHECKS["KN-DROP"] = {
    "checked": tuple(sorted(_KN_CHECKED)),
    "unverified": tuple(sorted(_KN_UNVERIFIED)),
    "basis": (
        "K&N's make pages (knfilters.com/air-filters/<make>, model links "
        "without years), read by two readers: a model both found is checked "
        "(mod audit section 78); the rest were read again on K&N's model lists "
        "(US, UK and Chile sites) and model pages and at dealers, and a bike "
        "one of them names is checked (mod audit section 80)"
    ),
    "unverified_why": "; ".join(
        f"{bike}: {why}" for bike, why in sorted(_KN_UNVERIFIED.items())
    ),
}
assert set(_KN_CHECKED) | set(_KN_UNVERIFIED) == set(_KN_BIKES)

FIT_CHECKS.update(maker_line_fit_checks())


def _loads(v):
    if not v:
        return {}
    return json.loads(v) if isinstance(v, str) else dict(v)


def fit_check(part_number: str) -> dict:
    """The mark the row carries."""
    e = FIT_CHECKS[part_number]
    mark = {
        "checked": sorted(e["checked"]),
        "unverified": sorted(e["unverified"]),
        "basis": e["basis"],
    }
    if e["unverified"]:
        mark["unverified_why"] = e["unverified_why"]
    return mark


def apply_fit_checks(conn, *, min_id: int = 0, dry_run: bool = False) -> dict:
    """Write ``specifications["fit_check"]`` on the rows in ``FIT_CHECKS``.

    Only rows with ``id > min_id`` are touched. Idempotent. Returns
    ``{"changed", "unchanged", "missing"}`` (part numbers).
    """
    changed, unchanged, missing = [], [], []
    for pn in FIT_CHECKS:
        rows = conn.execute(
            "SELECT id, specifications FROM parts WHERE part_number = ?", (pn,)
        ).fetchall()
        if not rows:
            missing.append(pn)
            continue
        for row_id, specs_json in rows:
            if row_id <= min_id:
                continue
            specs = _loads(specs_json)
            new_specs = dict(specs)
            new_specs[KEY] = fit_check(pn)
            if new_specs == specs:
                unchanged.append(pn)
                continue
            changed.append(pn)
            if not dry_run:
                conn.execute(
                    "UPDATE parts SET specifications=?, "
                    "updated_at=CURRENT_TIMESTAMP WHERE id=?",
                    (json.dumps(new_specs), row_id),
                )
    if not dry_run:
        conn.commit()
    return {"changed": changed, "unchanged": unchanged, "missing": missing}
