"""
tests/test_named_fitment.py
===========================
December 2026 mod audit (reports/mod_audit_2026_12.md, sections 19, 22, 26, 31,
40 and 53-59): rows named for one bike, or for a product line sold per model
(S&S's Grand National slip-on and full system, sections 55-56; Vance & Hines's
Hi-Output 2-into-1 and Power Duals, section 57, corrected in section 58, and its
Scout Hi-Output Grenades, section 58; S&S's Slash Cut slip-ons, section 59), fit
the bikes they are named for
and the bikes the maker's list for that product names, not every model of the
same maker and engine size.

* each row fits exactly the bikes in the evidence file, and lost only bikes,
  except the MWR KTM 390 filter, whose rule missed the bikes it is named for
  and gains only those (section 26);
* each rule is the module rule; every source was read twice;
* no dropped bike is one the row is named for, unless the maker sells it a
  different part;
* the patch is idempotent and fixes an unpatched copy; a fresh seed carries
  the same rules (seed-source fold).
"""

from __future__ import annotations

import importlib.util
import json
import logging
import os
import shutil
import sqlite3
import tempfile
from pathlib import Path

import pytest

from motoquant.database.parts_repo import enrich_bike_row_for_fitment
from motoquant.database.seed_catalogs.named_fitment import (
    NAMED_FITMENT,
    apply_named_fitment,
    named_fitment,
)
from motoquant.parts import is_compatible

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_PATCH = _REPO / "scripts" / "patch_2026_12_15_named_fitment.py"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"

# section 76: the bikes Dimsport's Rapid Bike application list does not
# name (no Harley-Davidson, Indian or Indian commuter make; Royal Enfield
# only the Continental GT 500; no Hayabusa) and two carburetted bikes
_RB_EVO_DROPPED = {
    "101 Scout (2025-2026)",
    "1125R (2008-2010)",
    "1190 RC8 R (2009-2010)",
    "1190 RC8 R (2011-2013)",
    "1190RX (2014-2016)",
    "1250TR-G (2021-2026)",
    "302R (2017-2022)",
    "42 Bobber (2023-2026)",
    "450RR (2023-2026)",
    "502C (2020-2025)",
    "650NK (2023-2026)",
    "675SR-R (2024-2026)",
    "700CL-X Sport (2022-2026)",
    "703F (2024-2026)",
    "800NK (2023-2026)",
    "996 Biposto (1999-2001)",
    "999 (2003-2004)",
    "999 (2005-2006)",
    "Adventure (2022-2026)",
    "Apache RR 310 (2018-2024)",
    "Apache RTR 310 (2024-2025)",
    "B-King (2008-2012)",
    "Bear 650 (2024-2025)",
    "Bonneville Bobber (2017-2024)",
    "Breakout 117 (2023-2026)",
    "Brutale 1000 RR (2019-2024)",
    "Brutale 1000 RR Assen (2024-2025)",
    "Brutale 800 Dragster (2016-2023)",
    "Bullet 350 (2023-2026)",
    "Bullet 500 (2008-2020)",
    "CB1100 (2013-2020)",
    "CB350RS (2021-2025)",
    "CB400X (2023-2026)",
    "CBR1100XX Super Blackbird (1997-1998)",
    "CBR900RR (1998-1999)",
    "CBR900RR Fireblade (1992-1995)",
    "CBR929RR Fireblade (2000-2001)",
    "CBR954RR Fireblade (2002-2003)",
    "Challenger (2020-2026)",
    "Chief Bobber Dark Horse (2022-2026)",
    "Chief Dark Horse (2022-2026)",
    "Chieftain Dark Horse (2023-2026)",
    "Chinchilla 500 (2024-2026)",
    "Classic 350 (2021-2026)",
    "Classic 350 Halcyon (2024-2025)",
    "Classic 650 (2025-2026)",
    "Commando 961 SP (2023-2026)",
    "Continental GT 650 (2018-2024)",
    "Daytona 955i (2002-2005)",
    "Diavel 1260 S (2019-2022)",
    "Diavel V4 (2023-2026)",
    "Dominar 400 (2019-2024)",
    "Dragster 800 RR (2018-2026)",
    "Eliminator 450 (2024-2026)",
    "F3 800 (2014-2025)",
    "F3 RR (2024-2026)",
    "F4 1000 R (2010-2018)",
    "F4 RC (2017-2019)",
    "FTR 1200 S (2019-2024)",
    "FZR1000 EXUP (1989-1995)",
    "Fat Bob 114 (2018-2026)",
    "Forty-Eight (2016-2022)",
    "GK350 (2022-2026)",
    "GSF1250 Bandit (2007-2016)",
    "GSX-R 750 (1985-1987)",
    "GSX-S1000GT (2022-2026)",
    "GSX-S1000GX (2024-2026)",
    "GSX-S950 (2022-2026)",
    "GSX1400 (2001-2008)",
    "GT650R (2010-2017)",
    "Goan Classic 350 (2024-2025)",
    "Gold Star 650 (2022-2026)",
    "Guerrilla 450 (2024-2026)",
    "HP4 Race (2017-2018)",
    "Hayabusa (2008-2012)",
    "Hayabusa (2021-2024)",
    "Hayabusa 25th Anniversary (2024)",
    "Hayabusa GSX1300R Gen1",
    "Himalayan 411 (2016-2023)",
    "Himalayan 450 (2024)",
    "Hunter 350 (2022-2026)",
    "Imperiale 400 (2019-2024)",
    "Interceptor 650 (2018-2024)",
    "Iron 883 (2016-2022)",
    "K1600 GT (2022-2026)",
    "KLR 650 (2022-2024)",
    "Katana (2019-2024)",
    "LFC 700 (2022-2026)",
    "Low Rider S 117 (2022-2026)",
    "Low Rider ST (2022-2026)",
    "MT-01 (2005-2012)",
    "Mavrick 440 (2024-2026)",
    "Meteor 350 (2020-2026)",
    "Nightster (2022-2026)",
    "Ninja 1100SX (2025-2026)",
    "Ninja 500 (2024-2026)",
    "Ninja H2 (2015-2016)",
    "Ninja H2 (2017-2018)",
    "Ninja H2 (2019-2023)",
    "Ninja H2 SX (2018-2023)",
    "Ninja H2 SX SE+ (2024-2026)",
    "Ninja H2R (2015-2026)",
    "Ninja ZX-12R (2000-2006)",
    "Ninja ZX-7R (2000-2003)",
    "Ninja ZX-9R (2000-2003)",
    "Pan America 1250 (2021-2026)",
    "Panigale V4R (2019-2022)",
    "Panigale V4R (2023-2025)",
    "Perak (2020-2026)",
    "Pulsar NS400Z (2024)",
    "Pulsar NS400Z (2025-2026)",
    "Pursuit Dark Horse (2024-2025)",
    "RC213V-S (2015-2016)",
    "RC30 (VFR750R) (1988-1992)",
    "RSV Mille (2001-2004)",
    "RSV4 1000 (2009-2014)",
    "Road Glide (2023-2026)",
    "Roadster (2022-2026)",
    "Rocket 3 R (2020-2026)",
    "Rocket 3 Storm R (2024-2026)",
    "SRK 400 (2022-2026)",
    "SRK 800 RC (2023-2026)",
    "SRK 921 (2025-2026)",
    "Scout (2015-2024)",
    "Scout Bobber (2025-2026)",
    "Scram 411 (2022-2026)",
    "Scram 440 (2025-2026)",
    "Scrambler (2022-2026)",
    "Scrambler 1100 (2018-2024)",
    "Scrambler 400X (2023-2026)",
    "Shotgun 650 (2024-2026)",
    "Speed 400 (2023-2024)",
    "Speed T4 (2024-2026)",
    "Speed Twin 1200 (2019-2020)",
    "Speed Twin 1200 (2021-2024)",
    "Speed Twin 1200 (2025-2026)",
    "Speed Twin 1200 RS (2024-2026)",
    "Speed Twin 900 (2019-2024)",
    "Sport Chief (2023-2026)",
    "Sportster S (2021-2024)",
    "Sprint ST 955i (2003-2004)",
    "Street Bob 114 (2021-2026)",
    "Streetfighter V2 (2022-2025)",
    "Streetfighter V4 (2020-2024)",
    "Streetfighter V4 SP (2022-2024)",
    "Streetfighter V4S (2024)",
    "Streetfighter V4S (2025)",
    "Super Meteor 650 (2023-2026)",
    "Super Tenere XT1200Z (2014-2021)",
    "Superveloce 1000 Serie Oro (2025)",
    "TL1000R (1998-2003)",
    "TNT 300 (2018-2022)",
    "TNT 600i (2014-2024)",
    "Tesi 1D (1991-1995)",
    "Tesi H2 (2021-2026)",
    "Thunderbird 350 (2012-2019)",
    "Tiger Sport 800 (2025-2026)",
    "Trident 800 (2026)",
    "Tuono 1000 R (2006)",
    "Tuono 1000 R (2007-2010)",
    "Tuono 457 (2025-2026)",
    "V-Rod Muscle (2009-2017)",
    "V-Strom 800DE (2023-2026)",
    "V4SV (2022-2026)",
    "VFR800F Interceptor (2014-2021)",
    "VMAX 1200 (1985-2007)",
    "VRSCA V-Rod (2002-2006)",
    "VTR1000 SP2 (RC51) (2002-2006)",
    "Vulcan S (2015-2026)",
    "X440 (2023-2026)",
    "XSR900 GP (2024-2026)",
    "Z H2 (2020-2025)",
    "Z H2 SE (2024-2025)",
    "Z650RS (2022-2026)",
    "ZRX1200R (2001-2008)",
    "ZX-9R Ninja (1994-1997)",
}

# Bikes each row lost. A named bike may only go where the maker sells it a
# different part (DNA: the 2015-18 S 1000 RR and the 2025 M 1000 RR).
# section 77: the PC6 rule (I4/V4 sport and naked, 400-1100 cc) lost its
# carburetted bikes and the QJ Motor SRKs, makes Dynojet does not list
_PC6_DROPPED = {
    "CBR900RR (1998-1999)",
    "CBR900RR Fireblade (1992-1995)",
    "FZR1000 EXUP (1989-1995)",
    "GSX-R 750 (1985-1987)",
    "Ninja ZX-7R (2000-2003)",
    "Ninja ZX-9R (2000-2003)",
    "RC30 (VFR750R) (1988-1992)",
    "SRK 800 RC (2023-2026)",
    "SRK 921 (2025-2026)",
    "ZX-9R Ninja (1994-1997)",
}
# ... and kept these, gaining every other bike its models list names (all
# reached before by the removed PCVI Stage 1/2 rows)
_PC6_KEPT = {
    "450RR (2023-2026)",
    "Brutale 1000 RR (2019-2024)",
    "Brutale 1000 RR Assen (2024-2025)",
    "CB1000 Hornet (2025-2026)",
    "CB1000 Hornet SP (2025-2026)",
    "CB1000R (2021-2024)",
    "CB650F (2014-2016)",
    "CB650F (2017-2018)",
    "CB650R (2021-2025)",
    "CBR 1000RR Fireblade (2004-2007)",
    "CBR 1000RR Fireblade SP (2017-2019)",
    "CBR 600RR (2007-2012)",
    "CBR 600RR (2013-2020)",
    "CBR1000RR (2008-2012)",
    "CBR1000RR-R Fireblade SP (2020-2023)",
    "CBR1000RR-R Fireblade SP (2024-2025)",
    "CBR600RR (2024-2026)",
    "CBR650R (2019-2024)",
    "CBR650R E-Clutch (2024-2026)",
    "CBR929RR Fireblade (2000-2001)",
    "CBR954RR Fireblade (2002-2003)",
    "F4 1000 R (2010-2018)",
    "F4 RC (2017-2019)",
    "FZ1 Fazer (2006-2015)",
    "FZ6 Fazer (2004-2009)",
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
    "GSX-S1000 (2021-2024)",
    "GSX-S750 (2015-2016)",
    "GSX-S750 (2017-2021)",
    "GSX-S950 (2022-2026)",
    "HP4 Race (2017-2018)",
    "Katana (2019-2024)",
    "M 1000 R (2023-2026)",
    "M 1000 RR (2025)",
    "M 1000 XR (2024-2026)",
    "M1000RR (2021-2024)",
    "MT-10 (2016-2021)",
    "MT-10 SP (2022-2026)",
    "Ninja 1000 (Z1000SX) (2011-2019)",
    "Ninja 1000SX (2020-2026)",
    "Ninja 1100SX (2025-2026)",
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
    "Ninja ZX-6R (2003-2004)",
    "Ninja ZX-6R (2009-2012)",
    "Ninja ZX-6R (2019-2024)",
    "Panigale V4R (2019-2022)",
    "Panigale V4R (2023-2025)",
    "RC213V-S (2015-2016)",
    "RSV4 1000 (2009-2014)",
    "RSV4 1100 Factory FW1A (2025-2026)",
    "RSV4 Factory (2021-2024)",
    "S 1000 RR (2015-2018)",
    "S 1000 RR (2019-2024)",
    "S1000R (2021-2024)",
    "Superveloce 1000 Serie Oro (2025)",
    "TNT 600i (2014-2024)",
    "Tesi H2 (2021-2026)",
    "Tuono V4 1100 (2021-2024)",
    "Tuono V4 Factory (2025-2026)",
    "VFR800F Interceptor (2014-2021)",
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
    "Z H2 (2020-2025)",
    "Z H2 SE (2024-2025)",
    "Z1000 (2014-2021)",
    "Z750 (2007-2012)",
    "Z800 (2013-2016)",
    "Z900 (2020-2024)",
    "Z900 (2025-2026)",
    "Z900RS (2018-2026)",
    "ZX-6R (2024-2025)",
}

# section 78: K&N's replacement filter (KN-DROP, every bike from 300 cc) lost
# the bikes of makes K&N does not list and the bikes a bike-named K&N row fits
_KN_DROPPED = {
    "1190RX (2014-2016)",
    "302R (2017-2022)",
    "42 Bobber (2023-2026)",
    "450 Rally (2023-2026)",
    "450RR (2023-2026)",
    "502C (2020-2025)",
    "703F (2024-2026)",
    "800X (2023-2026)",
    "Adventure (2022-2026)",
    "Apache RR 310 (2018-2024)",
    "Apache RTR 310 (2024-2025)",
    "Bear 650 (2024-2025)",
    "Brutale 1000 RR (2019-2024)",
    "Brutale 1000 RR Assen (2024-2025)",
    "Brutale 800 Dragster (2016-2023)",
    "Chinchilla 500 (2024-2026)",
    "Continental GT 650 (2018-2024)",
    "Dragster 800 RR (2018-2026)",
    "F3 800 (2014-2025)",
    "F3 RR (2024-2026)",
    "F4 1000 R (2010-2018)",
    "F4 RC (2017-2019)",
    "GK350 (2022-2026)",
    "GT650R (2010-2017)",
    "Gold Star 650 (2022-2026)",
    "Imperiale 400 (2019-2024)",
    "Interceptor 650 (2018-2024)",
    "LFC 700 (2022-2026)",
    "Leoncino 500 (2018-2026)",
    "Mavrick 440 (2024-2026)",
    "Ninja ZX-10R (2004-2005)",
    "Ninja ZX-10R (2006-2007)",
    "Ninja ZX-10R (2008-2010)",
    "Ninja ZX-10R (2011-2015)",
    "Ninja ZX-10R (2021-2024)",
    "Ninja ZX-10RR (2021-2024)",
    "Perak (2020-2026)",
    "Roadster (2022-2026)",
    "SRK 400 (2022-2026)",
    "SRK 800 RC (2023-2026)",
    "SRK 921 (2025-2026)",
    "Scrambler (2022-2026)",
    "Superveloce 1000 Serie Oro (2025)",
    "TNT 300 (2018-2022)",
    "TNT 600i (2014-2024)",
    "TRK 502 (2017-2024)",
    "Tesi 1D (1991-1995)",
    "Tesi H2 (2021-2026)",
}

# section 80: the bikes a second read found no maker's or dealer's page for
# (scripts/mod_fitment_reads_2026_12.json)
_SECTION_80_DROPPED = {
    "DJ-PC6": {
        "101 Scout (2025-2026)",
        "1098 (2007-2008)",
        "1125R (2008-2010)",
        "1190RX (2014-2016)",
        "1250TR-G (2021-2026)",
        "1290 Super Adventure R (2021-2026)",
        "1290 Super Duke R (2022-2024)",
        "1390 Super Duke R EVO (2024-2026)",
        "450NK (2024-2026)",
        "450RR (2023-2026)",
        "502C (2020-2025)",
        "650NK (2023-2026)",
        "700CL-X Sport (2022-2026)",
        "800MT Sport (2022-2026)",
        "800NK (2023-2026)",
        "990 Duke (2024-2026)",
        "990 RC R (2025)",
        "999 (2003-2004)",
        "999 (2005-2006)",
        "B-King (2008-2012)",
        "Bonneville T100 (2021-2026)",
        "Brutale 1000 RR (2019-2024)",
        "Brutale 1000 RR Assen (2024-2025)",
        "Brutale 800 Dragster (2016-2023)",
        "CB1000 Hornet (2025-2026)",
        "CB1000 Hornet SP (2025-2026)",
        "CB1000R (2021-2024)",
        "CB650R (2021-2025)",
        "CB750 Hornet (2023-2026)",
        "CBR1000RR-R Fireblade SP (2020-2023)",
        "CBR1000RR-R Fireblade SP (2024-2025)",
        "CBR500R (2022-2026)",
        "CBR650R E-Clutch (2024-2026)",
        "CL500 (2023-2026)",
        "CMX500 Rebel (2017-2026)",
        "Classic 650 (2025-2026)",
        "Daytona 660 (2024-2025)",
        "Daytona 955i (2002-2005)",
        "DesertX (2022-2026)",
        "Diavel V4 (2023-2026)",
        "Dragster 800 RR (2018-2026)",
        "F 900 GS (2024-2026)",
        "F 900 XR (2020-2026)",
        "F3 800 (2014-2025)",
        "F3 RR (2024-2026)",
        "F4 RC (2017-2019)",
        "F900R (2020-2026)",
        "FTR 1200 S (2019-2024)",
        "GSX-8T (2025-2026)",
        "GSX-S1000 (2021-2024)",
        "GSX-S1000GT (2022-2026)",
        "GSX-S1000GX (2024-2026)",
        "GSX-S950 (2022-2026)",
        "GT650R (2010-2017)",
        "Guerrilla 450 (2024-2026)",
        "HP4 Race (2017-2018)",
        "Himalayan 450 (2024)",
        "Hypermotard 698 Mono (2024-2026)",
        "K1600 GT (2022-2026)",
        "M 1000 R (2023-2026)",
        "M 1000 RR (2025)",
        "M 1000 XR (2024-2026)",
        "M1000RR (2021-2024)",
        "MT-10 SP (2022-2026)",
        "Monster 1200 (2017-2021)",
        "Monster 937 (2021-2026)",
        "Multistrada V2 S (2022-2026)",
        "Multistrada V4 (2021-2026)",
        "Multistrada V4 RS (2024-2026)",
        "NC750X (2021-2026)",
        "NT1100 (2022-2026)",
        "NX500 (2024-2026)",
        "Nightster (2022-2026)",
        "Ninja 1100SX (2025-2026)",
        "Ninja H2 SX SE+ (2024-2026)",
        "Pan America 1250 (2021-2026)",
        "Panigale V2 (2025-2026)",
        "Panigale V4 (2018-2024)",
        "Panigale V4 (2025)",
        "Panigale V4R (2019-2022)",
        "Panigale V4R (2023-2025)",
        "R 12 nineT (2024-2026)",
        "R 1250 GS (2019-2025)",
        "R 1250 RT (2021-2024)",
        "R 1300 GS (2024-2026)",
        "R 1300 R (2025-2026)",
        "R 18 (2020-2026)",
        "RC213V-S (2015-2016)",
        "RS 457 (2024-2026)",
        "RSV4 1100 Factory FW1A (2025-2026)",
        "RSV4 Factory (2021-2024)",
        "Rocket 3 Storm R (2024-2026)",
        "S 1000 RR (2019-2024)",
        "S1000XR (2020-2023)",
        "S1000XR (2024-2026)",
        "Scram 411 (2022-2026)",
        "Scram 440 (2025-2026)",
        "Shiver 900 (2017-2024)",
        "Speed Triple 1200 RR (2022-2026)",
        "Speed Twin 1200 (2025-2026)",
        "Sport Chief (2023-2026)",
        "Sportster S (2021-2024)",
        "Sprint ST 955i (2003-2004)",
        "Streetfighter V2 (2022-2025)",
        "Streetfighter V4 (2020-2024)",
        "Streetfighter V4 SP (2022-2024)",
        "Streetfighter V4S (2024)",
        "Streetfighter V4S (2025)",
        "Superveloce 1000 Serie Oro (2025)",
        "TNT 600i (2014-2024)",
        "Tesi 1D (1991-1995)",
        "Tesi H2 (2021-2026)",
        "Tiger 1200 GT Pro (2022-2026)",
        "Tiger 900 GT Pro (2024-2026)",
        "Tiger Sport 800 (2025-2026)",
        "Tracer 9 GT (2021-2026)",
        "Trident 800 (2026)",
        "Tuono 457 (2025-2026)",
        "Tuono V4 1100 (2021-2024)",
        "Tuono V4 Factory (2025-2026)",
        "V100 Mandello S (2022-2026)",
        "V85 TT (2019-2020)",
        "V85 TT (2021-2023)",
        "V85 TT (2024-2026)",
        "X-ADV 750 (2021-2026)",
        "X440 (2023-2026)",
        "XB12R Firebolt (2004-2010)",
        "XL750 Transalp (2023-2026)",
    },
    "KN-DROP": {
        "1250TR-G (2021-2026)",
        "160 Duke (2025-2026)",
        "990 RC R (2025)",
        "996 Biposto (1999-2001)",
        "999 (2003-2004)",
        "999 (2005-2006)",
        "Aerox 155 (SE Asia) (2020-2026)",
        "Avenger Cruise 220 (2015-2024)",
        "Avenger Street 160 (2016-2020)",
        "Avenger Street 220 (2015-2024)",
        "Breakout 117 (2023-2026)",
        "CB Hornet 160R (2016-2022)",
        "CB150R StreetFire (Indonesia) (2017-2024)",
        "CB200X (2022-2026)",
        "CB350RS (2021-2025)",
        "CBR250RR SP (Indonesia) (2020-2022)",
        "CBR250RR SP (Indonesia) (2023-2026)",
        "CL250 (2023-2026)",
        "Classic 650 (2025-2026)",
        "Commando 961 SP (2023-2026)",
        "Daytona 660 (2024-2025)",
        "Dominar 250 (2020-2024)",
        "FZ-S FI V3 (2019-2026)",
        "FZ-X (2021-2024)",
        "FZ25 (2017-2023)",
        "FZS 25 (2023-2024)",
        "GSX1400 (2001-2008)",
        "Gixxer 155 (2014-2024)",
        "Gixxer 250 (2019-2025)",
        "Gixxer SF 150 (2019-2026)",
        "Gixxer SF 250 (2019-2025)",
        "Guerrilla 450 (2024-2026)",
        "H'ness CB350 (2020-2025)",
        "Himalayan 450 (2024)",
        "Hornet 2.0 (2020-2026)",
        "KLX 230 (2020-2026)",
        "Low Rider S 117 (2022-2026)",
        "Low Rider ST (2022-2026)",
        "MT-15 (Indonesia) (2019-2024)",
        "MT-15 V1 (2019-2020)",
        "MT-15 V2 (2021-2024)",
        "MT-25 (2014-2026)",
        "NS400R (1985-1987)",
        "Nightster (2022-2026)",
        "Ninja H2R (2015-2026)",
        "Ninja ZX-25R (Indonesia) (2020-2026)",
        "Pan America 1250 (2021-2026)",
        "Pulsar F250 (2021-2024)",
        "Pulsar N150 (2022-2026)",
        "Pulsar N160 (2023-2024)",
        "Pulsar N250 (2021-2024)",
        "Pulsar NS160 (2017-2024)",
        "Pulsar NS400Z (2024)",
        "Pulsar NS400Z (2025-2026)",
        "Pulsar P150 (2023-2024)",
        "RC213V-S (2015-2016)",
        "RC30 (VFR750R) (1988-1992)",
        "RD400 Daytona (1976-1979)",
        "RD500LC (1984-1986)",
        "RG500 Gamma (1985-1987)",
        "RS150R (Malaysia) (2017-2026)",
        "RZV500R (Japan) (1984-1986)",
        "Rocket 3 R (2020-2026)",
        "Rocket 3 Storm R (2024-2026)",
        "SP 160 (2024-2025)",
        "SP160 (2023-2026)",
        "Scram 440 (2025-2026)",
        "Shiver 900 (2017-2024)",
        "Shotgun 650 (2024-2026)",
        "Sonic 150R (Indonesia) (2015-2022)",
        "Speed T4 (2024-2026)",
        "Sportster S (2021-2024)",
        "Super Meteor 650 (2023-2026)",
        "Supra GTR 150 (Indonesia) (2016-2018)",
        "Supra GTR 150 (Indonesia) (2019-2024)",
        "Tiger 1200 GT Pro (2022-2026)",
        "Unicorn (2020-2026)",
        "V-Strom SX 250 (2022-2026)",
        "V100 Mandello S (2022-2026)",
        "V4SV (2022-2026)",
        "Versys-X 300 (2017-2024)",
        "W230 (2024-2026)",
        "W800 (2019-2026)",
        "Winner X (Vietnam) (2019-2026)",
        "X-Blade 160 (2018-2024)",
        "XSR155 (2019-2026)",
        "Z H2 (2020-2025)",
        "Z H2 SE (2024-2025)",
    },
    "RB-EVO-UNIV": {
        "CBR650R E-Clutch (2024-2026)",
        "H'ness CB350 (2020-2025)",
        "RS 660 Factory (2025)",
        "Rebel 1100 (2021-2026)",
        "Scrambler 1200 XE (2023-2026)",
        "Thruxton 1200 R (2016-2022)",
        "Tuono V4 Factory (2025-2026)",
        "V-Strom 1050 (2020-2022)",
        "V-Strom 1050 (2023-2026)",
    },
    "TRASK-VT-TURBO": {
        "101 Scout (2025-2026)",
        "Challenger (2020-2026)",
        "Chief Bobber Dark Horse (2022-2026)",
        "Chief Dark Horse (2022-2026)",
        "Chieftain Dark Horse (2023-2026)",
        "FTR 1200 S (2019-2024)",
        "Iron 883 (2016-2022)",
        "Pursuit Dark Horse (2024-2025)",
        "Scout (2015-2024)",
        "Scout Bobber (2025-2026)",
        "Sport Chief (2023-2026)",
    },
    "TERM-TI-FS": {
        "Monster 821 (2017-2020)",
        "Monster 937 (2021-2026)",
        "Multistrada V4 RS (2024-2026)",
        "Scrambler 1100 (2018-2024)",
    },
}

DROPPED = {
    # section 66: Trask's systems fit Twin Cam, M8, Evo Sportster and V-Rod
    # Harley-Davidsons; the Revolution Max bikes are not among them
    "TRASK-VT-TURBO": {
        "Sportster S (2021-2024)",
        "Nightster (2022-2026)",
        "Pan America 1250 (2021-2026)",
    },
    # section 56: S&S's Grand National 2-2 is an M8 Softail system; the
    # Scout's 2-1 is its own row, SS-SCOUT-GN
    "SS-GN-CRUISE": {
        "Diavel 1260 S (2019-2022)",
        "V100 Mandello S (2022-2026)",
        "Scout (2015-2024)",
        "Low Rider ST (2022-2026)",
        "Road Glide (2023-2026)",
        "VRSCA V-Rod (2002-2006)",
        "Chief Dark Horse (2022-2026)",
        "Pursuit Dark Horse (2024-2025)",
        "Nightster (2022-2026)",
        "Chieftain Dark Horse (2023-2026)",
        "Scout Bobber (2025-2026)",
        "Sport Chief (2023-2026)",
        "Breakout 117 (2023-2026)",
        "Iron 883 (2016-2022)",
        "Forty-Eight (2016-2022)",
        "Challenger (2020-2026)",
        "101 Scout (2025-2026)",
        "Chief Bobber Dark Horse (2022-2026)",
    },
    # section 57: Vance & Hines's Hi-Output 2-into-1 is an M8 Softail system;
    # section 58: its Hi-Output RR 2-into-1 fits the Road Glide
    "VH-HO-2IN1": {
        "Diavel 1260 S (2019-2022)",
        "V100 Mandello S (2022-2026)",
        "Scout (2015-2024)",
        "VRSCA V-Rod (2002-2006)",
        "Chief Dark Horse (2022-2026)",
        "Pursuit Dark Horse (2024-2025)",
        "Nightster (2022-2026)",
        "Chieftain Dark Horse (2023-2026)",
        "Scout Bobber (2025-2026)",
        "Sport Chief (2023-2026)",
        "Iron 883 (2016-2022)",
        "Forty-Eight (2016-2022)",
        "Challenger (2020-2026)",
        "101 Scout (2025-2026)",
        "Chief Bobber Dark Horse (2022-2026)",
    },
    # section 58: the row is Vance & Hines's Hi-Output Grenades for the Scout,
    # which its rule already reached alone
    "VAH-SCOUT-HIO": set(),
    # section 59: the row is S&S's Slash Cut 50-state slip-ons for the three
    # 117 cu in Softails its rule already reached
    "SAS-LRST-SLP": set(),
    # section 57: the row is Vance & Hines's Power Duals Touring head pipe
    "VH-PD-2IN1": {
        "Sportster S (2021-2024)",
        "V-Rod Muscle (2009-2017)",
        "Scout (2015-2024)",
        "FTR 1200 S (2019-2024)",
        "Low Rider ST (2022-2026)",
        "VRSCA V-Rod (2002-2006)",
        "Pan America 1250 (2021-2026)",
        "Chief Dark Horse (2022-2026)",
        "Pursuit Dark Horse (2024-2025)",
        "Nightster (2022-2026)",
        "Chieftain Dark Horse (2023-2026)",
        "Scout Bobber (2025-2026)",
        "Sport Chief (2023-2026)",
        "Breakout 117 (2023-2026)",
        "Fat Bob 114 (2018-2026)",
        "Street Bob 114 (2021-2026)",
        "Low Rider S 117 (2022-2026)",
        "Iron 883 (2016-2022)",
        "Forty-Eight (2016-2022)",
        "Challenger (2020-2026)",
        "101 Scout (2025-2026)",
        "Chief Bobber Dark Horse (2022-2026)",
    },
    # section 31: the row is SC-Project's 2009-2014 Oval pair
    "SCP-R1-FULL": {
        "FZ1 Fazer (2006-2015)",
        "YZF-R1 4C8",
        "YZF-R1 (2002-2003)",
        "YZF-R1 (2004-2006)",
        "YZF-R1 (2007-2008)",
    },
    "REM-R1250GS-SLP": {"R 1250 RT (2021-2024)"},
    # section 82: Zard's kit is for 2020-2023, not the Euro 5+ Storm
    "ZTPH502SSR": {"Rocket 3 Storm R (2024-2026)"},
    "DNA-M1KRR-AF": {
        "S 1000 RR (2015-2018)",
        "M 1000 RR (2025)",
        "HP4 Race (2017-2018)",
    },
    "AR-S1KRR-PR": {
        "M1000RR (2021-2024)",
        "M 1000 RR (2025)",
        "HP4 Race (2017-2018)",
        "M 1000 XR (2024-2026)",
    },
    "BMC-NS200-AF": {"Pulsar RS 200 (2015-2024)", "Pulsar 200 (2007-2012)"},
    "KH-EX-NS200-FULL": {"Pulsar 200 (2007-2012)"},
    "GPR-EVO4-HIM": {
        "Scram 411 (2022-2026)",
        "Scram 440 (2025-2026)",
        "Scram 450 (2024-2026)",
    },
    "BMC-RFD180-GSXR": {
        "Hayabusa GSX1300R Gen1",
        "Hayabusa (2021-2024)",
        "B-King (2008-2012)",
        "Hayabusa 25th Anniversary (2024)",
    },
    "PCV-RE650": {
        "Shotgun 650 (2024-2026)",
        "Bear 650 (2024-2025)",
        "Classic 650 (2025-2026)",
        "Super Meteor 650 (2023-2026)",
    },
    "KAN-RE650-RF": {
        "Shotgun 650 (2024-2026)",
        "Classic 650 (2025-2026)",
        "Super Meteor 650 (2023-2026)",
    },
    "MWR-PRO-KTM390": set(),
    # section 40: SC-Project sells the Dragster 800 its CR-T, no SC1-R
    "SCP-SC1R-MV-B3": {
        "Brutale 800 Dragster (2016-2023)",
        "Dragster 800 RR (2018-2026)",
    },
    # section 40: the rule names the two Dragsters it already fitted
    "SCP-M02-38C": set(),
    # section 53: Zard lists the Conical for the 2006-09 Bullet 350 / 500 only
    # and sells the Meteor 350 and HNTR 350 their own slip-ons
    "ZRD-CONICAL-RE": {
        "Classic 350 (2021-2026)",
        "Meteor 350 (2020-2026)",
        "Thunderbird 350 (2012-2019)",
        "Classic 350 Halcyon (2024-2025)",
        "Goan Classic 350 (2024-2025)",
        "Bullet 350 (2023-2026)",
        "Hunter 350 (2022-2026)",
    },
    # section 54: S&S sells its tapered cone slip-ons for the Interceptor 650
    # and Continental GT 650 only
    "SS-GN-RE650-V2": {
        "Shotgun 650 (2024-2026)",
        "Bear 650 (2024-2025)",
        "Classic 650 (2025-2026)",
        "Super Meteor 650 (2023-2026)",
    },
    # section 55: S&S lists Grand National slip-ons for none of these; the
    # FTR 1200 S's (550-0854) is its own row, SS-FTR1200-SLIP
    "SS-GN-RE": {
        "V-Rod Muscle (2009-2017)",
        "VRSCA V-Rod (2002-2006)",
        "Pan America 1250 (2021-2026)",
        "FTR 1200 S (2019-2024)",
        "Chief Dark Horse (2022-2026)",
        "Chief Bobber Dark Horse (2022-2026)",
        "Sport Chief (2023-2026)",
        "Challenger (2020-2026)",
        "Chieftain Dark Horse (2023-2026)",
        "Pursuit Dark Horse (2024-2025)",
    },
    "RB-EVO-UNIV": _RB_EVO_DROPPED,
    "DJ-PC6": _PC6_DROPPED,
    "KN-DROP": _KN_DROPPED,
    # section 84: Arrow lists a full system for the 2025-on V4 only
    "ARR-PANI-V4R-FULL": {"Panigale V4 (2018-2024)", "Panigale V4R (2019-2025)"},
}
# Bikes a row gained: the MWR filter's 375 cc floor left out every 373 cc
# KTM 390 and both Husqvarna 401s (section 26). Each is a KTM 390 MWR lists
# or a Husqvarna 401 the row's name gives.
GAINED = {
    "MWR-PRO-KTM390": {
        "Duke 390 (2013-2016)",
        "Duke 390 (2017-2023)",
        # "390 Duke (2023-2024)" too, until that duplicate row was removed
        # (2026-12-16, reports/engine_ratings_2026_12.md section 10)
        "RC 390 (2022-2024)",
        "RC 390 Gen 3 (2024-2026)",
        "Svartpilen 401 (2020-2024)",
        "Vitpilen 401 (2020-2024)",
    },
    # section 53: the Bullet 500 whose years overlap Zard's 2006-09 Conical
    "ZRD-CONICAL-RE": {"Bullet 500 (2008-2020)"},
    # section 76: 249-296 cc bikes Dimsport lists, which only the EVO's two
    # removed duplicate rows (RB-EVO-EFI from 250 cc, RB-EVO 150-400 cc
    # sport) reached before
    "RB-EVO-UNIV": {
        "CBR250RR (Indonesia) (2017-2019)",
        "CBR250RR SP (Indonesia) (2020-2022)",
        "CBR250RR SP (Indonesia) (2023-2026)",
        "CRF300L Rally (2021-2026)",
        "Ninja 300 (2013-2024)",
        "Ninja ZX-25R (Indonesia) (2020-2026)",
        "YZF-R25 (Indonesia) (2014-2018)",
    },
    # section 77: the PCVI Stage 1/2 rows' bikes, less makes and carburetted
    # bikes Dynojet does not serve
    "DJ-PC6": set(NAMED_FITMENT["DJ-PC6"]["add"]["models"]) - _PC6_KEPT,
    # section 78: bikes only the removed Cruiser and Indian 150-400 K&N rows
    # reached (under 300 cc, or cruisers), on makes K&N lists
    "KN-DROP": {
        "160 Duke (2025-2026)",
        "250 Adventure (2020-2026)",
        "300NK (2024-2026)",
        "300SR (2024-2026)",
        "Aerox 155 (SE Asia) (2020-2026)",
        "Avenger Cruise 220 (2015-2024)",
        "Avenger Street 160 (2016-2020)",
        "Avenger Street 220 (2015-2024)",
        "CB Hornet 160R (2016-2022)",
        "CB150R StreetFire (Indonesia) (2017-2024)",
        "CB200X (2022-2026)",
        "CB300F (2022-2025)",
        "CBR 250R (2011-2019)",
        "CBR150R (Indonesia) (2021-2026)",
        "CBR250RR (Indonesia) (2017-2019)",
        "CBR250RR SP (Indonesia) (2020-2022)",
        "CBR250RR SP (Indonesia) (2023-2026)",
        "CBR300R (2014-2018)",
        "CL250 (2023-2026)",
        "CRF250L (2021-2024)",
        "CRF300L Rally (2021-2026)",
        "Dominar 250 (2020-2024)",
        "Duke 200 (2017-2023)",
        "Duke 250 (2017-2023)",
        "Exciter 150 (Vietnam) (2015-2020)",
        "FZ-S FI V3 (2019-2026)",
        "FZ-X (2021-2024)",
        "FZ25 (2017-2023)",
        "FZS 25 (2023-2024)",
        "Gixxer 155 (2014-2024)",
        "Gixxer 250 (2019-2025)",
        "Gixxer SF 150 (2019-2026)",
        "Gixxer SF 250 (2019-2025)",
        "Hornet 2.0 (2020-2026)",
        "KLX 230 (2020-2026)",
        "KLX300 (2021-2026)",
        "MT-15 (Indonesia) (2019-2024)",
        "MT-15 V1 (2019-2020)",
        "MT-15 V2 (2021-2024)",
        "MT-25 (2014-2026)",
        "Ninja 300 (2013-2024)",
        "Ninja RR Mono 250 (Indonesia) (2014-2017)",
        "Ninja ZX-25R (Indonesia) (2020-2026)",
        "Pulsar 150 (2009-2023)",
        "Pulsar 200 (2007-2012)",
        "Pulsar 220F (2007-2024)",
        "Pulsar F250 (2021-2024)",
        "Pulsar N150 (2022-2026)",
        "Pulsar N160 (2023-2024)",
        "Pulsar N250 (2021-2024)",
        "Pulsar NS 200 (2017-2020)",
        "Pulsar NS160 (2017-2024)",
        "Pulsar NS200 (2012-2016)",
        "Pulsar NS200 BS6 (2020-2026)",
        "Pulsar P150 (2023-2024)",
        "Pulsar RS 200 (2015-2024)",
        "RC 200 (2022-2024)",
        "RS150R (Malaysia) (2017-2026)",
        "Raider R150 Fi (2017-2026)",
        "SP 160 (2024-2025)",
        "SP160 (2023-2026)",
        "Sonic 150R (Indonesia) (2015-2022)",
        "Supra GTR 150 (Indonesia) (2016-2018)",
        "Supra GTR 150 (Indonesia) (2019-2024)",
        "Svartpilen 250 (2024-2026)",
        "Unicorn (2020-2026)",
        "V-Strom SX 250 (2022-2026)",
        "Versys-X 300 (2017-2024)",
        "W230 (2024-2026)",
        "Winner X (Vietnam) (2019-2026)",
        "X-Blade 160 (2018-2024)",
        "XSR155 (2019-2026)",
        "Y15ZR (Malaysia) (2015-2020)",
        "Y15ZR V2 (Malaysia) (2021-2026)",
        "YZF-R15 V1 (2008-2011)",
        "YZF-R15 V2 (2011-2017)",
        "YZF-R25 (Indonesia) (2014-2018)",
    },
}
# Section 80's losses: a bike the row had before sections 60-78 is lost; one it
# only gained there is no longer gained.
GAINED["DJ-PC6"] |= _SECTION_80_DROPPED["DJ-PC6"] - _PC6_KEPT
for _pn, _lost in _SECTION_80_DROPPED.items():
    _gained = GAINED.get(_pn, set())
    DROPPED[_pn] = DROPPED.get(_pn, set()) | (_lost - _gained)
    if _pn in GAINED:
        GAINED[_pn] = _gained - _lost
# A row whose name names one generation of a model (section 31).
NAMED_GENERATION = {"SCP-R1-FULL": "(2009-2014)", "ARR-PANI-V4R-FULL": "(2025)"}

OTHER_PART_FROM_MAKER = {
    ("DNA-M1KRR-AF", "M 1000 RR (2025)"),
    # BMC sells FM01131RACE for the 2021-on Hayabusa (section 22)
    ("BMC-RFD180-GSXR", "Hayabusa (2021-2024)"),
}


def _load_patch():
    spec = importlib.util.spec_from_file_location("patch_named_fitment", _PATCH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _j(v) -> dict:
    return json.loads(v) if v else {}


def _rows(conn) -> list[dict]:
    conn.row_factory = sqlite3.Row
    return [dict(r) for r in conn.execute("SELECT * FROM parts ORDER BY id")]


def _bikes(conn) -> list[dict]:
    conn.row_factory = sqlite3.Row
    return [
        enrich_bike_row_for_fitment(conn, dict(r))
        for r in conn.execute("SELECT * FROM bike_models ORDER BY id")
    ]


def _fits(part: dict, bikes: list[dict]) -> list[str]:
    return [b["model_name"] for b in bikes if is_compatible(part, b)[0]]


@pytest.fixture(scope="module")
def evidence():
    sec = json.loads(_EVIDENCE.read_text())["named_fitment"]
    return {e["part_number"]: e for e in sec["rows"]}


@pytest.fixture(scope="module")
def db_path():
    tmp = tempfile.mkdtemp(prefix="mq_named_fitment_")
    path = os.path.join(tmp, "motoquant.db")
    shutil.copyfile(_SHIPPED_DB, path)
    yield path
    shutil.rmtree(tmp, ignore_errors=True)


@pytest.fixture(scope="module")
def shipped(db_path):
    c = sqlite3.connect(db_path)
    try:
        rows = {r["part_number"]: r for r in _rows(c)}
        bikes = _bikes(c)
    finally:
        c.close()
    return rows, bikes


@pytest.fixture(scope="module")
def sec():
    return json.loads(_EVIDENCE.read_text())["generic_litre_full_systems"]


class TestEvidence:
    def test_every_row_is_in_the_evidence(self, evidence):
        assert set(evidence) == set(NAMED_FITMENT) == set(DROPPED)
        for pn, f in NAMED_FITMENT.items():
            e = evidence[pn]
            assert e["fits"] == f["fits"], pn
            assert e["rule_adds"] == f["add"], pn
            assert [s["url"] for s in e["sources"]] == f["urls"], pn
            assert set(e["dropped"]) == DROPPED[pn], pn
            assert set(e.get("gained", [])) == GAINED.get(pn, set()), pn
            assert e.get("rule_drops", {}) == f.get("drop", {}), pn

    def test_every_source_was_read_twice(self, evidence):
        for pn, e in evidence.items():
            assert e["sources"], pn
            for s in e["sources"]:
                assert s["read_1"] and s["read_2"] and s["read_2_by"], s["url"]

    def test_leads_are_kept(self):
        sec = json.loads(_EVIDENCE.read_text())["named_fitment"]
        assert sec["leads"], "rows left unchanged must stay listed"


class TestShippedRows:
    def test_rows_fit_exactly_the_bikes_in_the_evidence(self, shipped, evidence):
        rows, bikes = shipped
        for pn in NAMED_FITMENT:
            got = _fits(rows[pn], bikes)
            assert got == evidence[pn]["catalog_bikes_after"], pn
            assert got, f"{pn} fits no catalog bike"

    def test_rules_are_the_module_rules(self, shipped):
        rows, _ = shipped
        for pn, f in NAMED_FITMENT.items():
            rules = _j(rows[pn]["fitment_rules"])
            assert rules["tier"] == "family", pn
            for key, value in f["add"].items():
                assert rules["match"][key] == value, (pn, key)
            for key in f.get("drop", {}):
                assert key not in rules["match"], (pn, key)
            assert rules["description"].startswith(f["fits"]), pn

    def test_rows_lost_and_gained_only_the_listed_bikes(self, evidence):
        for pn, e in evidence.items():
            before, after = e["catalog_bikes_before"], e["catalog_bikes_after"]
            assert set(before) - set(after) == DROPPED[pn], pn
            assert set(after) - set(before) == GAINED.get(pn, set()), pn

    def test_a_gained_bike_is_named_or_listed(self, shipped):
        rows, _ = shipped
        for pn, gained in GAINED.items():
            models = set(NAMED_FITMENT[pn]["add"]["models"])
            for bike in gained:
                assert bike in models, (pn, bike)
                if pn == "MWR-PRO-KTM390":
                    assert {"390", "401"} & set(bike.split(" (")[0].split()), bike

    def test_named_models_exist_in_the_catalog(self, shipped):
        _, bikes = shipped
        names = {b["model_name"] for b in bikes}
        for pn, f in NAMED_FITMENT.items():
            for m in f["add"].get("models", []):
                assert m in names, (pn, m)

    def test_cruiser_systems_fit_only_harley_and_indian(self, shipped):
        # S&S's Grand National 2-2 and Vance & Hines's Hi-Output 2-into-1 are
        # Harley-Davidson M8 Softail systems, and its Power Duals a Touring
        # head pipe (sections 56-57)
        rows, bikes = shipped
        expected = {
            "SS-GN-CRUISE": {"Harley-Davidson"},
            "VH-HO-2IN1": {"Harley-Davidson"},
            "VH-PD-2IN1": {"Harley-Davidson"},
        }
        for pn, want in expected.items():
            makers = {b["manufacturer"] for b in bikes if is_compatible(rows[pn], b)[0]}
            assert makers == want, pn

    def test_a_dropped_named_bike_has_its_own_part(self, shipped):
        # a row keeps the bikes its name names; the M 1000 RR filter loses
        # only the 2025 update, which DNA lists under another filter, and the
        # Hayabusa filter loses the 2021-on Hayabusa, which BMC lists under
        # another filter
        # (the R1 Oval pair names one generation, the 2009-2014 R1: section 31)
        rows, _ = shipped
        for pn, dropped in DROPPED.items():
            row_name = rows[pn]["model_name"].replace(" ", "").lower()
            for bike in dropped:
                name = bike.split(" (")[0].replace(" ", "").lower()
                named = name in row_name
                if pn in NAMED_GENERATION:
                    named = named and bike.endswith(NAMED_GENERATION[pn])
                assert named == ((pn, bike) in OTHER_PART_FROM_MAKER), (pn, bike)


class TestGenericLitreSystems:
    """Section 22: the generic 1000 cc full systems on the H2 family and the
    Ninja 1000s. The litre factor stays unsourced there; the one usable table
    (an H2 SX slip-on) checks the big slip-on class. Section 22 kept the fit;
    section 43 narrowed each row to the bikes its maker lists."""

    def test_every_source_was_read_twice(self, sec):
        assert len(sec["sources"]) == 6
        for s in sec["sources"]:
            assert s["read_1"] and s["read_2"] and s["read_2_by"], s["url"]
            assert s["why"], s["url"]

    def test_ratios_are_the_printed_figures(self, sec):
        for s in sec["sources"]:
            if "stock_kw" in s:
                assert s["ratio"] == pytest.approx(
                    s["product_kw"] / s["stock_kw"], abs=6e-4
                ), s["url"]
                assert str(s["stock_kw"]) in s["read_1"], s["url"]
                assert str(s["stock_kw"]) in s["read_2"], s["url"]
            if "stock_hp" in s:
                assert s["ratio"] == pytest.approx(
                    s["product_hp"] / s["stock_hp"], abs=6e-4
                ), s["url"]

    def test_only_the_slip_on_table_is_usable(self, sec):
        usable = [s for s in sec["sources"] if s["usable"]]
        assert [s["kind"] for s in usable] == ["slip_on"]
        from motoquant.database.seed_catalogs.exhaust_class import (
            LARGE_SLIP_ON_GAIN,
        )

        assert usable[0]["ratio"] == pytest.approx(LARGE_SLIP_ON_GAIN, abs=0.001)
        assert sec["corroboration"]["ratio"] == usable[0]["ratio"]

    def test_full_system_figures_fail_the_inclusion_rule(self, sec):
        # gain-only lines, a header with the remap recommended, and a run
        # with the insert out: none may feed the litre factor
        for s in sec["sources"]:
            if s["kind"] != "slip_on":
                assert not s["usable"], s["url"]

    def test_the_generic_rows_reach_the_bikes_their_makers_list(self, shipped, sec):
        from motoquant.database.seed_catalogs.full_systems import (
            LITRE_SUPERBIKE_FULL_GAIN,
        )
        from motoquant.database.seed_catalogs.maker_lines import kept

        rows, bikes = shipped
        by_name = {b["model_name"]: b for b in bikes}
        for pn in sec["rows"]:
            mult = _j(rows[pn]["param_multipliers"])
            assert mult["engine.peak_power_hp"] == pytest.approx(
                LITRE_SUPERBIKE_FULL_GAIN, abs=5e-4
            ), pn
            # (section 43, seed_catalogs/maker_lines_litre.py)
            for bike in sec["bikes_in_question"]:
                fits = is_compatible(rows[pn], by_name[bike])[0]
                assert fits == (bike in kept(pn)), (pn, bike)


class TestPatchAndSeed:
    def test_patch_is_idempotent_and_fixes_an_unpatched_copy(self, db_path):
        patch = _load_patch()
        assert patch.apply(db_path) == {"changed": 0, "missing": []}
        tmp = tempfile.mkdtemp(prefix="mq_named_fitment_old_")
        try:
            old = os.path.join(tmp, "old.db")
            shutil.copyfile(db_path, old)
            c = sqlite3.connect(old)
            shipped = _rows(c)
            for r in shipped:
                if r["part_number"] not in NAMED_FITMENT:
                    continue
                rules = _j(r["fitment_rules"])
                for key in NAMED_FITMENT[r["part_number"]]["add"]:
                    rules["match"].pop(key)
                rules["match"].update(NAMED_FITMENT[r["part_number"]].get("drop", {}))
                rules["description"] = "broad family rule"
                c.execute(
                    "UPDATE parts SET fitment_rules=? WHERE id=?",
                    (json.dumps(rules), r["id"]),
                )
            c.commit()
            bikes = _bikes(c)
            # DROPPED records the evidence of its day; a bike removed from the
            # catalog since (the Scram 450, 2026-12-15) cannot be fitted.
            present = {b["model_name"] for b in bikes}
            widened = {r["part_number"]: r for r in _rows(c)}
            for pn in NAMED_FITMENT:
                assert DROPPED[pn] & present <= set(_fits(widened[pn], bikes)), pn
            c.close()
            assert patch.apply(old) == {"changed": len(NAMED_FITMENT), "missing": []}
            c = sqlite3.connect(old)
            for a, b in zip(shipped, _rows(c)):
                assert _j(a["fitment_rules"]) == _j(b["fitment_rules"]), a[
                    "part_number"
                ]
            c.close()
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_a_non_family_rule_is_left_alone(self):
        rules = {"tier": "universal", "match": {}}
        assert named_fitment("SS-GN-CRUISE", rules) == rules

    def test_protected_rows_are_left_alone(self, db_path):
        c = sqlite3.connect(db_path)
        try:
            top = c.execute("SELECT MAX(id) FROM parts").fetchone()[0]
            res = apply_named_fitment(c, min_id=top, dry_run=True)
            assert res["changed"] == [] and res["unchanged"] == []
        finally:
            c.close()

    def test_fresh_seed_carries_the_rules(self):
        """Seed-source fold rule: the patch is never the only carrier."""
        from motoquant.database.connection import MotoQuantDB
        from motoquant.database.seed import seed_all

        logging.disable(logging.CRITICAL)
        try:
            fresh = MotoQuantDB(":memory:")
            fresh.initialize()
            seed_all(fresh)
            rows = {r["part_number"]: r for r in _rows(fresh.conn)}
            fresh.close()
        finally:
            logging.disable(logging.NOTSET)
        for pn, f in NAMED_FITMENT.items():
            rules = _j(rows[pn]["fitment_rules"])
            for key, value in f["add"].items():
                assert rules["match"][key] == value, (pn, key)
