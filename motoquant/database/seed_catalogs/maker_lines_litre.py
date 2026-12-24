"""
MotoQuant — litre maker-line exhaust rows fit the bikes their maker lists (Dec 2026)
===================================================================================

Section 43 of the mod audit (``reports/mod_audit_2026_12.md``) applies the
section 42 method (``maker_lines.py``) to the seven litre rows that stood for
a maker's line of bike-specific exhausts but fitted every sport inline four of
990-1050 cc: 42 catalog bikes, from the 1989 FZR1000 to the Ninja H2R and
the 2026 GSX-R1000R. Each fitted bike was read twice, by the audit and by a
fresh reader given only the maker, the kind and the bikes. A bike stays where
a page (the maker's own site, fitting or instruction sheet, a dealer listing,
current or closeout, or a magazine build) names it with a year range that
overlaps the catalog row; it is kept as "unverified" where the only listing
ties the maker's part to the bike's years without naming the bike or its
years exactly; it goes where neither read found the kind for it.

* **Yoshimura full system** (``YO-R77-1K-SS``): R-77, TRC, RS5, AT2 and
  Alpha full systems for 11 bikes; renamed for the kind. For most older R1s,
  GSX-R1000s and ZX-10Rs Yoshimura sold only slip-ons or 3/4 systems
  (without headers); nothing for the CBR1000RR-R, the H2 family, BMW's M
  bikes or the MV Agustas.
* **M4 full system** (``M4-GP-1K-TI``): full systems for the GSX-R1000 from
  2007 and the 2021-on ZX-10R; renamed. The ZX-10RR (same exhaust, not named)
  and the 2019-on S1000RR (header kit plus slip-on) are unverified.
* **Two Brothers full system** (``TBR-M2-1K-FS``): M-2 and V.A.L.E. full
  systems for six bikes, all from before 2017; renamed. Two Brothers' own
  instruction index lists the rest as slip-ons or not at all.
* **Akrapovič full system** (``AK-1K-FS-TI``): Racing and Evolution Line
  full systems for 22 bikes, from the 2007 GSX-R1000 to the 2025 M 1000 RR;
  renamed. The Z H2 SE and M 1000 XR (slip-ons plus a header kit) are
  unverified. Slip-ons only for the 2005-06 GSX-R1000, the 2004-08 R1 and
  the first CBR1000RR.
* **Arrow slip-on** (``AR-SLIP-1K-TI``): Thunder, Race-Tech, Indy Race,
  Pro-Race and Pista slip-ons for 24 bikes; renamed. The 2026 GSX-R1000R is
  unverified (Arrow lists the GSX-R1000 2017-2023).
* **Two Brothers slip-on** (``TBR-M2-1K-SO``): M-2, V.A.L.E., S1R and dB Pro
  slip-ons for 23 bikes; renamed. None for BMW from 2019, the CBR1000RR-R,
  the Ninja 1000SX or the H2 family.
* **LeoVince slip-on** (``LV-1K-SLIP``): LV-10, LV Corsa, LV One, Factory S,
  GP Pro and SBK slip-ons for 19 bikes; renamed. Two of them are the Cycle
  World builds in ``scripts/build_tests.json`` (a 2006 and a 2011 ZX-10R).

The rows keep their classes (``full_systems.LITRE_SUPERBIKE_FULL_SYSTEMS``,
x1.034 with the maker's map; ``exhaust_class.LARGE_SLIP_ONS``, x1.007) and
values. ``maker_lines.py`` merges
``LITRE_LINES`` into ``MAKER_LINES``; every entry carries its section.
"""

from __future__ import annotations

SECTION = "mod audit section 43"

# catalog model names
_GSXR_0102 = "GSX-R 1000 (2001-2002)"
_GSXR_0304 = "GSX-R 1000 (2003-2004)"
_GSXR_K5 = "GSX-R 1000 K5/K6"
_GSXR_0708 = "GSX-R 1000 (2007-2008)"
_GSXR_0911 = "GSX-R 1000 (2009-2011)"
_GSXR_17 = "GSX-R 1000 (2017-2023)"
_GSXR_26 = "GSX-R1000R (2026)"
_R1_0203 = "YZF-R1 (2002-2003)"
_R1_0406 = "YZF-R1 (2004-2006)"
_R1_0708 = "YZF-R1 (2007-2008)"
_R1_4C8 = "YZF-R1 4C8"
_R1_0914 = "YZF-R1 (2009-2014)"
_R1_15 = "YZF-R1 (2015-2019)"
_R1M = "YZF-R1M (2015-2023)"
_FZR = "FZR1000 EXUP (1989-1995)"
_CBR_0407 = "CBR 1000RR Fireblade (2004-2007)"
_CBR_0812 = "CBR1000RR (2008-2012)"
_CBR_SP17 = "CBR 1000RR Fireblade SP (2017-2019)"
_RRR_20 = "CBR1000RR-R Fireblade SP (2020-2023)"
_RRR_24 = "CBR1000RR-R Fireblade SP (2024-2025)"
_ZX10_0405 = "Ninja ZX-10R (2004-2005)"
_ZX10_0607 = "Ninja ZX-10R (2006-2007)"
_ZX10_0810 = "Ninja ZX-10R (2008-2010)"
_ZX10_1115 = "Ninja ZX-10R (2011-2015)"
_ZX10_21 = "Ninja ZX-10R (2021-2024)"
_ZX10RR = "Ninja ZX-10RR (2021-2024)"
_H2_15 = "Ninja H2 (2015-2016)"
_H2_17 = "Ninja H2 (2017-2018)"
_H2_19 = "Ninja H2 (2019-2023)"
_H2R = "Ninja H2R (2015-2026)"
_H2SX = "Ninja H2 SX (2018-2023)"
_ZH2 = "Z H2 SE (2024-2025)"
_TESI = "Tesi H2 (2021-2026)"
_N1K = "Ninja 1000 (Z1000SX) (2011-2019)"
_N1KSX = "Ninja 1000SX (2020-2026)"
_S1K_15 = "S 1000 RR (2015-2018)"
_S1K_19 = "S 1000 RR (2019-2024)"
_M1K_21 = "M1000RR (2021-2024)"
_M1K_25 = "M 1000 RR (2025)"
_HP4 = "HP4 Race (2017-2018)"
_M1KXR = "M 1000 XR (2024-2026)"
_F4 = "F4 1000 R (2010-2018)"
_F4RC = "F4 RC (2017-2019)"
_SV = "Superveloce 1000 Serie Oro (2025)"

_NONE = "neither read found one"
_SLIP = "slip-ons only"

# The 42 bikes the seven rows fitted before section 43 (I4, 990-1050 cc,
# sport); every entry below accounts for each of them once.
LITRE_BIKES: tuple[str, ...] = (
    _GSXR_0102,
    _GSXR_0304,
    _GSXR_K5,
    _GSXR_0708,
    _GSXR_0911,
    _GSXR_17,
    _GSXR_26,
    _R1_0203,
    _R1_0406,
    _R1_0708,
    _R1_4C8,
    _R1_0914,
    _R1_15,
    _R1M,
    _FZR,
    _CBR_0407,
    _CBR_0812,
    _CBR_SP17,
    _RRR_20,
    _RRR_24,
    _ZX10_0405,
    _ZX10_0607,
    _ZX10_0810,
    _ZX10_1115,
    _ZX10_21,
    _ZX10RR,
    _H2_15,
    _H2_17,
    _H2_19,
    _H2R,
    _H2SX,
    _ZH2,
    _TESI,
    _N1K,
    _N1KSX,
    _S1K_15,
    _S1K_19,
    _M1K_21,
    _M1K_25,
    _HP4,
    _M1KXR,
    _F4,
    _F4RC,
    _SV,
)

LITRE_LINES: dict[str, dict] = {
    "YO-R77-1K-SS": {
        "section": SECTION,
        "kind": "Yoshimura full system",
        "model_name": (
            "Full System 1000 Superbike (R-77, TRC, RS5, AT2 or Alpha, by bike)"
        ),
        "listed": {
            _GSXR_0708: "TRC race exhaust system, GSX-R1000 2007-2008",
            _GSXR_0911: "R-77 race full system 11180021, GSX-R1000 2009-2011",
            _GSXR_17: "Race AT2 stainless full exhaust 11182AP521, GSX-R1000 17-27",
            _GSXR_26: "Race AT2 stainless full exhaust 11182AP521, GSX-R1000 17-27",
            _R1_15: (
                "Alpha race exhaust system (titanium headers), R1 / R1M / R1S; "
                "Alpha titanium full system, YZF-R1 2015"
            ),
            _R1M: "Alpha race exhaust system (titanium headers), R1 / R1M / R1S",
            _CBR_0407: "RS5 race exhaust system, CBR1000RR 2004-2007",
            _CBR_0812: "R77 race exhaust system, CBR1000RR 2008-2011",
            _CBR_SP17: (
                "Works Edition Race Alpha T full exhaust 12202AP520, "
                "CBR1000RR/SP/SP2 17-19"
            ),
            _ZX10_0810: "TRC and R-77 full systems, ZX-10R 2008-2010",
            _S1K_15: (
                "R-77 complete full exhaust system (titanium header), S1000RR "
                "2015-on (dealer); R77 race exhaust system, S1000R / S1000RR"
            ),
        },
        "unverified": {},
        "removed": {
            _GSXR_0102: "TRS bolt-on 1115462 only",
            _GSXR_0304: "TRS bolt-on 1115462 only",
            _GSXR_K5: (
                "TRC slip-on 1116272 only (its GSX-R1000 full systems from "
                "2005 are for oval-track race cars)"
            ),
            _R1_0203: _NONE,
            _R1_0406: "TRS slip-ons only",
            _R1_0708: "TRC and TRS 3/4 systems (no headers) and slip-ons only",
            _R1_4C8: "TRC and TRS 3/4 systems (no headers) and slip-ons only",
            _R1_0914: "R-77 3/4 system (no headers) and slip-on 1314205 only",
            _RRR_20: _NONE,
            _RRR_24: _NONE,
            _ZX10_0405: "RS-3 bolt-on 1415452 only",
            _ZX10_0607: "TRC bolt-on only",
            _ZX10_1115: "R-77 slip-ons and 3/4 system only",
            _ZX10_21: "AT2 3/4 system only (no headers)",
            _ZX10RR: "AT2 3/4 system only (no headers)",
            _H2_15: _NONE,
            _H2_17: _NONE,
            _H2_19: _NONE,
            _H2R: _NONE,
            _H2SX: "Alpha slip-on 14210BM520 only",
            _ZH2: _NONE,
            _TESI: _NONE,
            _S1K_19: "Street Alpha T slip-on only",
            _M1K_21: _NONE,
            _M1K_25: _NONE,
            _HP4: _NONE,
            _M1KXR: _NONE,
            _N1K: "R-77 slip-on only",
            _N1KSX: "Alpha slip-on 14161BP520 only",
            _F4: _NONE,
            _F4RC: _NONE,
            _SV: _NONE,
            _FZR: _NONE,
        },
        "urls": [
            "https://www.revzilla.com/product/yoshimura-trc-race-exhaust-system-"
            "suzuki-gsxr-1000-2007-2008",
            "https://fortnine.ca/en/yoshimura-r-77-full-system-exhaust-carbon-"
            "muffler-11180021",
            "https://www.yoshimura-rd.com/products/gsx-r1000-race-at2-stainless-"
            "full-exhaust-w-stainless-muffler-11182ap521",
            "https://www.revzilla.com/motorcycle/yoshimura-alpha-race-exhaust-"
            "system-yamaha-r1-r1m-r1s",
            "https://Tstindustries.com/yoshimura-race-series-alpha-titanium-full-"
            "system-for-yamaha-yzf-r1-2015.html",
            "https://www.revzilla.com/motorcycle/yoshimura-rs5-race-exhaust-"
            "system-honda-cbr1000rr-2004-2007",
            "https://www.revzilla.com/motorcycle/yoshimura-r77-race-exhaust-"
            "system-honda-cbr1000rr-2008-2011",
            "https://sportbiketrackgear.com/yoshimura-honda-cbr1000rr-sp-sp2-2017-"
            "works-edition-race-alpha-t-full-exhaust-ss-ss-cf",
            "https://ultimatemotorcycling.com/2010/06/10/kawasaki-zx-6r-zx-10r-"
            "yoshimura-exhaust-systems/",
            "https://nicecycle.com/Yoshimura-S1000RR-Exhaust-p/yoshimura64-1.htm",
            "https://www.revzilla.com/motorcycle/yoshimura-r77-race-exhaust-"
            "system-bmw-s1000rr-2012-2014",
            "https://yoshimura-rd.com/products/suzuki-gsxr1000-gsxr750-gsxr600-"
            "exhaust-system-1115462",
            "https://www.yoshimura-rd.com/products/suzuki-gsxr1000-exhaust-"
            "system-1116272",
            "https://www.revzilla.com/motorcycle/yoshimura-trc-34-race-exhaust-"
            "system-yamaha-r1-2007-2008",
            "https://www.yoshimura-rd.com/products/yamaha-yzfr1-exhaust-system-1314205",
        ],
    },
    "M4-GP-1K-TI": {
        "section": SECTION,
        "kind": "M4 full system",
        "model_name": "Full System 1000 Superbike (titanium or stainless, by bike)",
        "listed": {
            _GSXR_0708: "full stainless system (Ti, carbon or GP can), GSXR 1000 07-08",
            _GSXR_0911: "full stainless system (Ti, carbon or GP can), GSXR 1000 09-11",
            _GSXR_17: "full titanium and stainless systems, GSXR 1000 17-26",
            _GSXR_26: "full titanium and stainless systems, GSXR 1000 17-26",
            _ZX10_21: "full titanium and stainless systems, ZX-10R 21-26",
        },
        "unverified": {
            _ZX10RR: (
                "M4 lists its 2021-2026 full systems for the ZX-10R; the "
                "listings do not name the ZX-10RR"
            ),
        },
        "removed": {
            _S1K_19: (
                "M4's own 2020 S1000RR page lists two slip-ons and a header kit, "
                "no full system (section 80)"
            ),
            _GSXR_0102: "bolt-on only",
            _GSXR_0304: "bolt-on only",
            _GSXR_K5: "GP slip-on only",
            _R1_0203: _NONE,
            _R1_0406: _NONE,
            _R1_0708: _SLIP,
            _R1_4C8: _SLIP,
            _R1_0914: "slip-ons and a cat eliminator only",
            _R1_15: "half systems and slip-ons only",
            _R1M: "half systems and slip-ons only",
            _CBR_0407: _NONE,
            _CBR_0812: _SLIP,
            _CBR_SP17: _SLIP,
            _RRR_20: _NONE,
            _RRR_24: _NONE,
            _ZX10_0405: _NONE,
            _ZX10_0607: _NONE,
            _ZX10_0810: (
                "slip-ons only (a dealer's M4 full-system page names no bike; "
                "its picture is a 2010 ZX-10R)"
            ),
            _ZX10_1115: _SLIP,
            _H2_15: _NONE,
            _H2_17: _NONE,
            _H2_19: _NONE,
            _H2R: _NONE,
            _H2SX: _NONE,
            _ZH2: _NONE,
            _TESI: _NONE,
            _S1K_15: "slip-on only",
            _M1K_21: _NONE,
            _M1K_25: _NONE,
            _HP4: _NONE,
            _M1KXR: _NONE,
            _N1K: _NONE,
            _N1KSX: _NONE,
            _F4: _NONE,
            _F4RC: _NONE,
            _SV: _NONE,
            _FZR: _NONE,
        },
        "urls": [
            "https://www.baysideperformance.com/m4-exhaust",
            "https://www.baysideperformance.com/m4-exhaust?page=2",
            "https://www.baysideperformance.com/m4-exhaust?page=3",
            "https://www.baysideperformance.com/m4-exhaust?page=5",
            "https://www.baysideperformance.com/m4-exhaust?page=6",
            "https://sportbiketrackgear.com/m4-exhaust-slip-on-yamaha-r1-2007-08",
            "https://hhrperformance.com/products/m4-exhaust-full-system-with-"
            "carbon-fiber-canister-ka9774.oembed",
            "https://m4exhaust.com/bmw/bmw-s1000rr/bmw-s1000rr-2020/",
            "https://m4exhaust.com/product/2020-2026-bmw-s1000rr-header-kit/",
        ],
    },
    "TBR-M2-1K-FS": {
        "section": SECTION,
        "kind": "Two Brothers full system",
        "model_name": "Full System 1000 Superbike (M-2 or V.A.L.E., by bike)",
        "listed": {
            _GSXR_0708: (
                "V.A.L.E. full exhaust system, GSX-R1000 2007-08; M-2 full "
                "exhaust, GSX-R1000 07-08"
            ),
            _GSXR_0911: (
                "V.A.L.E. full titanium exhaust system, GSX-R1000 2009-10; M-2 "
                "full exhaust, GSX-R1000 09-16"
            ),
            _R1_0914: "V.A.L.E. full exhaust system, R1 2009",
            _CBR_0812: "M-2 full exhaust, CBR1000RR 08-11; M-2 Black Series 12-16",
            _ZX10_0810: (
                "V.A.L.E. full exhaust system, ZX-10R 2008; M-2 Black Series "
                "full exhaust, ZX-10R 08-10"
            ),
            _S1K_15: "M-2 Black Series full exhaust, S1000RR 10-16",
        },
        "unverified": {},
        "removed": {
            _GSXR_0102: "V.A.L.E. slip-on only",
            _GSXR_0304: "M-2 flange-on only",
            _GSXR_K5: "V.A.L.E. slip-on only",
            _GSXR_17: "S1R slip-on only",
            _GSXR_26: "S1R slip-on only",
            _R1_0203: "V.A.L.E. slip-on only",
            _R1_0406: _SLIP,
            _R1_0708: "V.A.L.E. slip-on only",
            _R1_4C8: "V.A.L.E. slip-on only",
            _R1_15: _SLIP,
            _R1M: "S1R slip-on only",
            _CBR_0407: (
                "slip-ons only (Two Brothers' index lists a CBR1000RR full "
                "system with no years; its dated one is 2008-2011)"
            ),
            _CBR_SP17: "S1R slip-on only",
            _RRR_20: _NONE,
            _RRR_24: _NONE,
            _ZX10_0405: "V.A.L.E. slip-on only",
            _ZX10_0607: "flange-on only",
            _ZX10_1115: _SLIP,
            _ZX10_21: "dB Pro slip-on only",
            _ZX10RR: _NONE,
            _H2_15: _NONE,
            _H2_17: _NONE,
            _H2_19: _NONE,
            _H2R: _NONE,
            _H2SX: _NONE,
            _ZH2: _NONE,
            _TESI: _NONE,
            _S1K_19: _NONE,
            _M1K_21: _NONE,
            _M1K_25: _NONE,
            _HP4: _NONE,
            _M1KXR: _NONE,
            _N1K: "V.A.L.E. dual slip-on only",
            _N1KSX: _NONE,
            _F4: _NONE,
            _F4RC: _NONE,
            _SV: _NONE,
            _FZR: _NONE,
        },
        "urls": [
            "https://www.twobros.com/pages/instructions-brands-t-z",
            "https://www.twobros.com/pages/craigs-corner",
            "https://www.twobros.com/pages/instructions-brands-j-s",
            "https://sportbiketrackgear.com/two-brothers-suzuki-gsx-r1000-07-08-"
            "m-2-full-exhaust-system",
            "https://sportbiketrackgear.com/two-brothers-suzuki-gsx-r1000-09-16-"
            "m-2-full-exhaust-system",
            "https://cdn.shopify.com/s/files/1/1391/6795/files/2009_Yamaha_R1_"
            "V.A.L.E._Full_Exhaust_System.pdf",
            "https://sportbiketrackgear.com/two-brothers-honda-cbr1000rr-08-11-"
            "m-2-full-exhaust-system/",
            "https://www.sportbiketrackgear.com/two-brothers-honda-cbr1000rr-12-"
            "16-m-2-black-series-full-exhaust-system/",
            "https://sportbiketrackgear.com/two-brothers-kawasaki-zx-10r-08-10-"
            "m-2-black-series-full-exhaust-system",
            "https://sportbiketrackgear.com/two-brothers-bmw-s1000rr-10-16-m-2-"
            "black-series-full-exhaust-system",
        ],
    },
    "AK-1K-FS-TI": {
        "section": SECTION,
        "kind": "Akrapovič full system",
        "model_name": "Full System 1000 Superbike (Racing or Evolution Line, by bike)",
        "listed": {
            _GSXR_0708: (
                "Racing S-S10R6 and Evolution S-S10RFT6T twin exhaust systems, "
                "GSX-R1000 2007-2008 (instruction sheet)"
            ),
            _GSXR_0911: (
                "Evolution twin exhaust system S-S10RFT7T-XT, GSX-R 1000 2009 "
                "(fitting sheet); GSX-R1000 2009-2011 (dealer)"
            ),
            _GSXR_17: "Evolution GP exhaust system, GSX-R1000/R 2017-2027",
            _GSXR_26: "Evolution GP exhaust system, GSX-R1000/R 2017-2027",
            _R1_0914: "Evolution kit S-Y10RFT10-ZT/2, YZF-R1 2009-2014",
            _R1_15: "Evolution GP exhaust system, R1 / R1M 2015-2026",
            _R1M: "Evolution GP exhaust system, R1 / R1M 2015-2026",
            _CBR_0812: (
                "Racing S-H10R7 and Evolution S-H10RFT8TL complete systems, "
                "CBR 1000RR ABS 2009 (fitting sheet)"
            ),
            _CBR_SP17: "Racing 4-1 titanium system S-H10R8-APLT, CBR1000RR 2017-2019",
            _RRR_20: "Evolution Line, CBR 1000 RR-R / SP 2020-2024",
            _RRR_24: (
                "Evolution Line, CBR 1000 RR-R / SP 2020-2024; Evolution GP, "
                "CBR1000RR-R SP 2025-2026"
            ),
            _ZX10_0810: (
                "Racing S-K10R7 and Evolution S-K10E1 complete systems, ZX-10R "
                "2010 (fitting sheet)"
            ),
            _ZX10_1115: (
                "Evolution complete system S-K10E2-ZC, ZX-10R 2011-12 (fitting sheet)"
            ),
            _ZX10_21: "Evolution S-K10E10-RC (titanium headers), ZX-10R/RR 2021-2025",
            _ZX10RR: "Evolution S-K10E10-RC (titanium headers), ZX-10R/RR 2021-2025",
            _H2_15: "Evolution Line full system S-K10E3-HX2C, Ninja H2 / H2R 15-20",
            _H2_17: "Evolution Line full system S-K10E3-HX2C, Ninja H2 / H2R 15-20",
            _H2_19: "Evolution Line full system S-K10E3-HX2C, Ninja H2 / H2R 15-20",
            _H2R: "Evolution Line full system S-K10E3-HX2C, Ninja H2 / H2R 15-20",
            _S1K_15: "Evolution exhaust system, S1000RR 2015-2018",
            _S1K_19: "Evolution exhaust system, S1000R/RR / M1000R/RR 2019-2026",
            _M1K_21: "Evolution exhaust system, S1000R/RR / M1000R/RR 2019-2026",
            _M1K_25: "Racing full system 39910-800, M 1000 RR (2025-)",
            _N1K: (
                "Racing S-K10R8-ZC (stainless headers), Ninja 1000 ABS 2014-2019, "
                "Z1000SX 2014-2017"
            ),
        },
        "unverified": {},
        "removed": {
            _ZH2: (
                "slip-ons, optional headers and noise dampers only on "
                "Akrapovič's Z H2 list (section 80)"
            ),
            _M1KXR: (
                "a Slip-On Line and an optional header (E-B10E9) only on "
                "Akrapovič's S 1000 XR / M 1000 XR pages (section 80)"
            ),
            _GSXR_0102: _NONE,
            _GSXR_0304: _NONE,
            _GSXR_K5: "slip-ons only (2005-2006 fitting sheet)",
            _R1_0203: _NONE,
            _R1_0406: "slip-on S-Y10SO6 only",
            _R1_0708: "slip-on S-Y10SO8 only",
            _R1_4C8: "slip-on S-Y10SO8 only",
            _CBR_0407: "slip-on only",
            _ZX10_0405: "slip-on only",
            _ZX10_0607: _NONE,
            _H2SX: "slip-on only",
            _TESI: _NONE,
            _HP4: _NONE,
            _N1KSX: "slip-on only",
            _F4: _NONE,
            _F4RC: _NONE,
            _SV: _NONE,
            _FZR: _NONE,
        },
        "urls": [
            "https://etzisbikeshop.com/mediafiles/PDF/S-S10RFT6T-ZT1/Installation"
            "%20instructions%20-%20EN.pdf",
            "https://www.mecadata.com/pdf/akrapovic/Akrapovic_Suzuki_GSXR_1000_"
            "09-11_3.pdf",
            "https://www.oppracing.com/product_display/208067-akrapovic-evolution-"
            "line-full-exhaust-system-titanium-s-s10rft7t-xt/",
            "https://www.revzilla.com/motorcycle/akrapovic-evolution-gp-exhaust-"
            "system-suzuki-gsxr-1000-r-2017-2027",
            "https://www.revzilla.com/motorcycle/akrapovic-exhaust-evo-kit-"
            "yamaha-yzf-r1-2009-2014",
            "https://www.revzilla.com/motorcycle/akrapovic-evolution-gp-exhaust-"
            "system-yamaha-r1-r1m-2015-2020",
            "https://www.mecadata.com/pdf/akrapovic/Akrapovic_Honda_CBR_1000_RR_"
            "-ABS-_Modell_09-12_1.pdf",
            "https://motorcycleid.com/akrapovic/racing-4-1-titanium-exhaust-"
            "system-mpn-s-h10r8-aplt.html",
            "https://www.wrs.it/en/complete-exhaust-system/303717-akrapovic-"
            "complete-exhaust-evolution-line-honda-cbr-1000-rr-r-sp-2020-2024-"
            "3831113555050.html",
            "https://www.revzilla.com/motorcycle/akrapovic-evolution-gp-exhaust-"
            "honda-cbr1000rr-r-fireblade-sp-2025-2026",
            "https://www.mecadata.com/pdf/akrapovic/Akrapovic_Kawasaki_ZX_10_R_"
            "10_1.pdf",
            "https://www.mecadata.com/pdf/akrapovic/Akrapovic_Kawasaki_ZX_10_R_"
            "11-12.pdf",
            "https://mxlocker.com/product/akrapovic-evolution-line-exhaust-system/"
            "S-K10E10-RC",
            "https://motostarz.ca/products/akrapovic-evolution-line-carbon-full-"
            "exhaust-system-15-20-kawasaki-ninja-h2-h2r",
            "https://www.revzilla.com/motorcycle/akrapovic-evolution-exhaust-"
            "system-bmw-s1000rr-2015-2018",
            "https://www.revzilla.com/motorcycle/akrapovic-evolution-exhaust-"
            "system-bmw-s1000r-s1000rr-m1000r-m1000rr-2019-2025",
            "https://www.wunderlich.de/en/akrapovic-racing-exhaust-full-systems-"
            "m-1000-rr-39910-800",
            "https://www.jpcycles.com/product/akrapovic-racing-exhaust-system-"
            "kawasaki-ninja-1000-z1000-2014-2017",
            "https://www.revzilla.com/motorcycle/akrapovic-slip-on-exhaust-"
            "kawasaki-z-h2-se",
            "https://www.jpcycles.com/product/akrapovic-header-kawasaki-z-h2",
            "https://www.revzilla.com/motorcycle/akrapovic-slip-on-exhausts-bmw-"
            "s1000xr-m1000xr-2020-2026",
            "https://www.mecadata.com/pdf/akrapovic/Akrapovic_Suzuki_GSXR_1000_"
            "07-08_2.pdf",
            "https://www.akrapovic.com/en/moto/product/20904?brandId=44&modelId=723&yearId=7392",
            "https://www.akrapovic.com/en/moto/products/Kawasaki/Z-H2?brandId=31&modelId=1065",
        ],
    },
    "AR-SLIP-1K-TI": {
        "section": SECTION,
        "kind": "Arrow slip-on",
        "model_name": (
            "Slip-On 1000 Superbike (Thunder, Race-Tech, Indy Race, Pro-Race "
            "or Pista, by bike)"
        ),
        "listed": {
            _GSXR_K5: "Race-Tech silencer (approved), GSX-R 1000 2005-2006",
            _GSXR_0708: "Thunder slip-on, GSX-R1000 2007-2008",
            _GSXR_17: "Pro-Race 71207; X-Kone 71855XKI, GSX-R 1000 17-23",
            _R1_0406: "Thunder slip-on 71687AO, R1 2004-2006",
            _R1_0708: "Thunder slip-on 71719AK, R1 2007-2008",
            _R1_4C8: "Thunder slip-on 71719AK, R1 2007-2008",
            _R1_0914: "Race-Tech 71735PK, R1 2009-2014",
            _R1_15: "Indy Race 71829AKN, R1 / R1M 2015-2021",
            _R1M: "Indy Race 71829AKN, R1 / R1M 2015-2021",
            _CBR_0407: "Maxi Race-Tech slip-on, CBR1000RR 2004-2007",
            _CBR_0812: "Indy Race 71727AK, CBR1000RR 2008-2011",
            _CBR_SP17: "Race-Tech 71869PK, CBR1000RR 2017-2019",
            _RRR_20: "Pista slip-on, CBR1000RR-R Fireblade 2021-2022",
            _RRR_24: "Pro-Race 71225PR, CBR1000RR-R 2024-26",
            _ZX10_0607: "pair of Thunder silencers, ZX-10R 2006-2007",
            _ZX10_1115: "Pro-Racing slip-on, ZX-10R 2011-2015",
            _ZX10_21: "Pro-Race half system slip-on, ZX10R / ZX10RR 2021",
            _ZX10RR: "Pro-Race half system slip-on, ZX10R / ZX10RR 2021",
            _S1K_15: "Pro-Race 71868, S1000RR 2017-2018",
            _S1K_19: "Pro-Race 71903, S1000RR 2019-2025",
            _M1K_21: "Pro-Race slip-on, S1000RR / M1000RR 2020-2023",
            _M1K_25: "Pro-Race titanium slip-on, M 1000 RR 2025",
            _M1KXR: "Indy Race Evo slip-on, M1000XR 2025-2026",
            _N1KSX: "Indy Race 71914AK, Ninja 1000SX 2020-2024",
        },
        "unverified": {
            _GSXR_26: (
                "Arrow lists its slip-ons for the GSX-R1000 2017-2023; no page "
                "names 2026"
            ),
        },
        "removed": {
            _GSXR_0102: _NONE,
            _GSXR_0304: _NONE,
            _GSXR_0911: (
                "a racing mid-pipe only; no silencer page names the 2009-2011 GSX-R1000"
            ),
            _R1_0203: _NONE,
            _ZX10_0405: _NONE,
            _ZX10_0810: "a Race-Tech silencer page names the ZX-10R without years",
            _H2_15: _NONE,
            _H2_17: _NONE,
            _H2_19: _NONE,
            _H2R: _NONE,
            _H2SX: _NONE,
            _ZH2: _NONE,
            _TESI: _NONE,
            _HP4: _NONE,
            _N1K: "Arrow lists the Z1000 and the Ninja 1000SX, not the Ninja 1000",
            _F4: _NONE,
            _F4RC: _NONE,
            _SV: _NONE,
            _FZR: _NONE,
        },
        "urls": [
            "https://rrd-preparation.com/en/online-exhaust-manifold-silencer-and-"
            "replacement-accessories-for-motorcycle-suzuki-gsx-r-1000-ie-/20937-"
            "arrow-race-tech-exhaust-silencer-approved-for-suzuki-gsx-r-1000-ie-"
            "2005-to-2006.html",
            "https://www.revzilla.com/motorcycle/arrow-thunder-slip-on-exhaust-"
            "suzuki-gsxr-1000-2007-2008",
            "https://br.tgp-shop.com/en/products/arrow-slip-on-x-kone-stainless-"
            "steel-suzuki-gsx-r-1000-17-23-71855xki",
            "https://www.revzilla.com/motorcycle/arrow-thunder-slip-on-exhaust-"
            "yamaha-r1-2004-2006",
            "https://www.revzilla.com/motorcycle/arrow-thunder-slip-on-exhaust-"
            "yamaha-r1-2007-2008",
            "https://easyr.com.au/products/arrow-71735pk-race-tech-titanium-slip-"
            "on-mufflers-w-carbon-end-cap-for-yamaha-yzf-r1-09-14",
            "https://www.sharkleathers.com.au/arrow-71829akn-aoe-indy-race-alum-"
            "drk-w-cbn-e-c-ya",
            "https://rrd-preparation.com/en/silencieux-echappement-honda-cb-cbf-st-"
            "cbr-1000-rr/13354-exhaust-muffler-arrow-maxi-race-tech-honda-cbr-"
            "1000-rr-2004-2007.html",
            "https://2wheelshero.com/products/arrow-71379mi-71727ak-honda-"
            "cbr1000rr-2008-aluminum-slip-on-exhaust-indy-race",
            "https://easyr.com.au/products/arrow-71869pk-race-tech-titanium-slip-"
            "on-muffler-w-carbon-end-cap-for-honda-cbr-1000-rr-17-19",
            "https://www.revzilla.com/motorcycle/arrow-pro-racing-slip-on-exhaust-"
            "kawasaki-zx10r-2011-2015",
            "https://tgp-shop.com/en/products/arrow-slip-on-pro-race-stainless-"
            "steel-bmw-s1000rr-17-18-71868pri",
            "https://sixty61.com/products/71903pr",
            "https://www.revzilla.com/motorcycle/arrow-pro-race-slip-on-exhaust-"
            "bmw-s1000rr-m1000rr-2020-2023",
            "https://www.motostorm.it/en/accessories/motorcycle-shock-absorbers/"
            "arrow-pro-race-titanium-ece-slip-on-m-1000rr-2025.html",
            "https://www.revzilla.com/motorcycle/arrow-pista-slip-on-exhaust-"
            "honda-cbr1000rr-r-fireblade-2021-2022",
            "https://www.sixty61.com/products/71225pr-arrow-pro-race-slip-on-"
            "exhaust-titanium-for-honda-cbr1000rr-r-2024-26",
            "https://rrd-preparation.com/en/exhaust-silencer-without-collector-for-"
            "motorcycle-kawasaki-zx-10r/20976-pair-of-exhaust-silencer-arrow-"
            "thunder-for-kawasaki-zx-10r-2006-2007.html",
            "https://www.revzilla.com/motorcycle/arrow-pro-race-half-system-slip-"
            "on-exhaust-kawasaki-zx10r-zx10rr-2021",
            "https://www.cyclegear.com/parts/arrow-indy-race-evo-slip-on-exhaust-"
            "bmw-m1000xr-2025-2026",
            "https://www.sixty61.com/products/arrow-indy-race-aluminum-slip-on-"
            "exhaust-for-kawasaki-ninja-1000sx-2020-2024-71914ak.oembed",
            "https://www.revzilla.com/motorcycle/arrow-x-kone-slip-on-exhaust-"
            "kawasaki-z1000-2014-2016",
        ],
    },
    "TBR-M2-1K-SO": {
        "section": SECTION,
        "kind": "Two Brothers slip-on",
        "model_name": "Slip-On 1000 Superbike (M-2, V.A.L.E., S1R or dB Pro, by bike)",
        "listed": {
            _GSXR_0102: "V.A.L.E. slip-on, GSX-R1000 2001-2002",
            _GSXR_0304: "M-2 flange-on exhaust, GSX-R1000 01-04",
            _GSXR_K5: "V.A.L.E. slip-on, GSX-R1000 2005-06",
            _GSXR_0708: "slip-on, GSX-R1000 2007-08",
            _GSXR_0911: "dual slip-on, GSX-R1000 2009-11",
            _GSXR_17: "S1R slip-on system, GSX-R1000 2017-2025",
            _R1_0203: "V.A.L.E. slip-on, R1 2002-03",
            _R1_0406: "M-2 V.A.L.E. slip-on, R1 2004-2006",
            _R1_0708: "M-2 V.A.L.E. dual slip-on, R1 2007-2008",
            _R1_4C8: "M-2 V.A.L.E. dual slip-on, R1 2007-2008",
            _R1_0914: "M-2 V.A.L.E. slip-on, R1 2009-2014",
            _R1_15: "S1R Black Series slip-on, R1 / R1M / R1S 2015-2023",
            _R1M: "S1R Black Series slip-on, R1 / R1M / R1S 2015-2023",
            _CBR_0407: "M-2 slip-on, CBR1000RR 04-06; slip-on, CBR1000RR 2007",
            _CBR_0812: "M-2 V.A.L.E. slip-on, CBR1000RR 2008-2011",
            _CBR_SP17: "S1R Black Series slip-on, CBR1000RR SP/SP2 2017-2023",
            _ZX10_0405: "M2 slip-on, ZX10R 2004-2005",
            _ZX10_0607: "M2 bolt-on, ZX10R 2006-2007",
            _ZX10_0810: "V.A.L.E. slip-on, ZX-10R 2008",
            _ZX10_1115: "S1R slip-on, ZX10R 2011-2015",
            _ZX10_21: "dB Pro slip-on, Ninja ZX-10R / ABS / KRT 2021-2023",
            _S1K_15: "M-2 Black Series slip-on, S1000RR 10-16; Comp slip-on 2016",
            _N1K: "dual slip-on system, Ninja 1000 2010-2019",
        },
        "unverified": {
            _ZX10RR: (
                "Two Brothers lists the dB Pro for the ZX-10R / ABS / KRT "
                "2021-2023; the ZX-10RR is not named"
            ),
            _GSXR_26: "Two Brothers lists the S1R for the GSX-R1000 2017-2025",
        },
        "removed": {
            _RRR_20: _NONE,
            _RRR_24: _NONE,
            _H2_15: _NONE,
            _H2_17: _NONE,
            _H2_19: _NONE,
            _H2R: _NONE,
            _H2SX: _NONE,
            _ZH2: _NONE,
            _TESI: _NONE,
            _S1K_19: _NONE,
            _M1K_21: _NONE,
            _M1K_25: _NONE,
            _HP4: _NONE,
            _M1KXR: _NONE,
            _N1KSX: _NONE,
            _F4: _NONE,
            _F4RC: _NONE,
            _SV: _NONE,
            _FZR: _NONE,
        },
        "urls": [
            "https://www.twobros.com/pages/instructions-brands-t-z",
            "https://www.twobros.com/pages/craigs-corner",
            "https://www.twobros.com/pages/instructions-brands-j-s",
            "https://www.sportbiketrackgear.com/two-brothers-suzuki-gsx-r1000-01-"
            "04-m-2-flange-on-exhaust/",
            "https://www.twobros.com/products/suzuki-gsx-r1000-s1r-slip-on-system-"
            "2017-2025",
            "https://www.jpcycles.com/product/two-brothers-m-2-vale-slip-on-"
            "exhaust-yamaha-r1-2004-2006",
            "https://www.jpcycles.com/product/two-brothers-m-2-vale-dual-slip-on-"
            "exhaust-yamaha-r1-2007-2008",
            "https://www.jpcycles.com/product/two-brothers-m-2-vale-slip-on-"
            "exhaust-yamaha-r1-2009-2014",
            "https://www.jpcycles.com/product/two-brothers-s1r-black-series-slip-"
            "on-exhaust-yamaha-r1-r1m-r1s-2015-2023",
            "https://www.sportbiketrackgear.com/two-brothers-honda-cbr1000rr-04-"
            "06-m-2-slip-on-exhaust/",
            "https://www.revzilla.com/motorcycle/two-brothers-m-2-vale-slip-on-"
            "exhaust-honda-cbr1000rr-2008-2011",
            "https://www.revzilla.com/motorcycle/two-brothers-s1r-black-series-"
            "slip-on-exhaust-honda-cbr1000rr-sp-sp2-2017-2023",
            "https://www.revzilla.com/motorcycle/two-brothers-m2-slip-on-exhaust-"
            "kawasaki-zx10r-2004-2005",
            "https://www.revzilla.com/motorcycle/two-brothers-m2-bolt-on-exhaust-"
            "kawasaki-zx10r-2006-2007",
            "https://www.revzilla.com/motorcycle/two-brothers-s1r-slip-on-exhaust-"
            "kawasaki-zx10r-2011-2015",
            "https://www.revzilla.com/motorcycle/two-brothers-db-pro-slip-on-"
            "exhaust-kawasaki-zx-10r-2021",
            "https://sportbiketrackgear.com/two-brothers-bmw-s1000rr-10-16-m-2-"
            "black-series-slip-on-exhaust",
            "https://twobros.com/products/kawasaki-ninja-1000-2010-2019-slip-exhaust",
        ],
    },
    "LV-1K-SLIP": {
        "section": SECTION,
        "kind": "LeoVince slip-on",
        "model_name": (
            "Slip-On 1000 Superbike (LV-10, LV Corsa, LV One, Factory, GP Pro "
            "or SBK, by bike)"
        ),
        "listed": {
            _GSXR_K5: (
                "SBK carbon slip-on 7522, GSX-R 1000 2005-2006 (one dealer, no "
                "longer available)"
            ),
            _GSXR_0911: (
                "GP Pro dual slip-ons 245-8169, GSX-R1000 '09-'11 (one dealer)"
            ),
            _GSXR_17: "LV-10, GSX-R1000 2017-2025",
            _R1_0708: "SBK Factory Evo II carbon slip-on 7771, R1 2007-2008",
            _R1_4C8: "SBK Factory Evo II carbon slip-on 7771, R1 2007-2008",
            _R1_0914: "LV One Evo slip-on, R1 2009-2014",
            _R1_15: "LV-10, R1 2015-2026",
            _R1M: "LV-10, R1M 2015-2026",
            _CBR_0812: "Factory S slip-on, CBR1000RR 2008-2016",
            _CBR_SP17: "LV-10 1811-3489, CBR 1000 RR Fireblade SP/SP2 2017-2019",
            _RRR_20: "LV-10 1811-4163, CBR 1000 RR-R Fireblade / SP 2020-2023",
            _ZX10_0607: (
                "Factory slip-ons (stainless pipe, titanium silencer) on a 2006 "
                "ZX-10R, Cycle World July 2007"
            ),
            _ZX10_1115: (
                "GP Pro slip-on ($629) on a 2011 ZX-10R, Cycle World May 2011"
            ),
            _ZX10_21: "LV-10, Ninja ZX-10R 2016-2025",
            _ZX10RR: "LV-10, Ninja ZX-10RR ABS 2017-2025",
            _S1K_15: "LV-10 1811-3582, S 1000 RR 2017-2018",
            _S1K_19: "LV Corsa, M1000R / M1000RR / S1000R / S1000RR 2019-2024",
            _M1K_21: "LV Corsa, M1000R / M1000RR / S1000R / S1000RR 2019-2024",
            _M1K_25: "LV Corsa carbon 1811-4500, S 1000 RR / M 1000 RR 2025-2026",
            _N1K: "LV-10, Ninja 1000 ABS 2011-2019",
            _N1KSX: "Factory S Black Edition 1811-4029, Ninja 1000 SX 2020-2024",
        },
        "unverified": {
            _GSXR_26: "LeoVince lists the LV-10 for the GSX-R1000 2017-2025",
            _ZH2: "LV Pro 1811-4081 is listed for the Z H2 2020-2024; the SE is not named",
        },
        "removed": {
            _GSXR_0102: _NONE,
            _GSXR_0304: _NONE,
            _GSXR_0708: "a GP Style listing names the GSX-R 1000 without years",
            _R1_0203: _NONE,
            _R1_0406: _NONE,
            _CBR_0407: _NONE,
            _RRR_24: "LeoVince lists the CBR1000RR-R 2020-2023 only",
            _ZX10_0405: _NONE,
            _ZX10_0810: _NONE,
            _H2_15: _NONE,
            _H2_17: _NONE,
            _H2_19: _NONE,
            _H2R: _NONE,
            _H2SX: _NONE,
            _TESI: _NONE,
            _HP4: _NONE,
            _M1KXR: "LeoVince lists the S 1000 XR, not the M 1000 XR",
            _F4: _NONE,
            _F4RC: _NONE,
            _SV: _NONE,
            _FZR: _NONE,
        },
        "urls": [
            "https://www.cyclegear.com/parts/leovince-lv-10-slip-on-exhaust",
            "https://store.58cycle.com/2007_2008_YZF_1000_R1_Leo_Vince_Slip_On_"
            "7771_p/LV%20PN%207771.htm",
            "https://www.revzilla.com/motorcycle/leovince-lv-one-evo-slip-on-"
            "exhaust-yamaha-r1-2009-2014",
            "https://www.revzilla.com/motorcycle/leovince-factory-s-slip-on-"
            "exhaust-cbr1000rr-2008-2016",
            "https://www.leovince.com/en-us/product/1811-3489-lv-10-honda-cbr-"
            "1000-rr-fireblade-sp-sp2-2017-2019",
            "https://www.revzilla.com/motorcycle/leovince-lv-10-slip-on-exhaust-"
            "kawasaki-z1000-ninja-1000-2011-2019",
            "https://zweiradteile.net/en/motorcycle-parts/motorcycle-exhaust/"
            "exhaust-manifold/exhaust-system/6172/auspuff-leovince-sbk-carbon-"
            "suzuki-typ-7522",
            "https://leovince.com/en-us/product/1811-4163-lv-10-honda-cbr-1000-"
            "rr-r-fireblade-sp-2020-2023-2",
            "https://issues.cycleworld.com/article/2007/7/1/quick-fix",
            "https://issues.cycleworld.com/article/2011/5/1/kryptonite-express",
            "https://www.leovince.com/en-us/product/1811-3582-lv-10-bmw-s-1000-"
            "rr-2017-2018",
            "https://www.revzilla.com/motorcycle/leovince-lv-corsa-slip-on-"
            "exhaust-bmw-m1000r-m1000rr-s1000r-s1000rr-2019-2024",
            "https://www.leovince.com/en-us/product/1811-4500-lv-corsa-carbon-"
            "fiber-bmw-s-1000-rr-m-1000-rr-2025-2026",
            "https://www.leovince.com/en-us/product/1811-4029-factory-s-black-"
            "edition-kawasaki-ninja-1000-sx-tourer-2020-2024-2",
            "https://leovince.com/en-us/product/1811-4081-lv-pro-carbon-fiber-"
            "kawasaki-z-h2-1000-2020-2024",
            "https://www.ebay.com/itm/192384099946",
            "https://www.jpcycles.com/product/leovince-factory-s-exhaust-system-"
            "kawasaki-zx10r-2011-2015",
            "https://www.raceparts.co.za/exhausts/4713-245-8169-leo-vince-gp-pro-slip-ons-gsx-r1000-09-11.html",
        ],
    },
}
