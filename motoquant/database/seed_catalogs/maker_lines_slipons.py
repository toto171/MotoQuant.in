"""
MotoQuant — generic sport slip-on rows fit the bikes their maker lists (Dec 2026)
================================================================================

Section 44 of the mod audit (``reports/mod_audit_2026_12.md``) applies the
section 42 method (``maker_lines.py``) to the three slip-on rows that stood
for a maker's slip-ons but fitted every sport or naked inline four of
600-1050 cc: 87 catalog bikes, from the 1985 GSX-R750 and the RC30 to the
2026 CB1000 Hornet and QJ SRK 921. Each fitted bike was read for every row,
by the audit and by a fresh reader given only the maker, the kind and the
bikes; no bike was sampled. A bike stays where a page (the maker's own site,
fitting or instruction sheet, a distributor catalogue, a dealer listing,
current or closeout) names it with years that overlap the catalog row; it is
kept as "unverified" where the only listing names a sibling or another
generation (the 2006-07 GSX-R750 for the K5 row, the MT-10 for the SP) or
a model year the row does not have; it goes where neither read found the
kind for it.

A bike also leaves the row where another maker-line row already stands for
the same maker's slip-on on it (``TBR-M2-1K-SO`` and ``LV-1K-SLIP`` from
section 43, ``LV-R6-SLIP`` from section 42): one row per maker and kind per
bike, so the catalog does not offer the same LeoVince slip-on twice at two
prices.

* **Akrapovič slip-on** (``AK-SLIP-TI-S``): Slip-On Line, GP and Megaphone
  slip-ons for 57 bikes; renamed (Akrapovič sells no "Slip-On Sport"). None
  for the Honda 650 fours (Racing Line full systems only), the older bikes,
  the H2R, HP4 Race, MV Agustas, Benelli, QJ or the Tesi H2.
* **Two Brothers slip-on** (``TBR-M1-SS``): M-2, V.A.L.E., S1R, dB Pro,
  Hurricane and flange-on silencers for 18 bikes; renamed (Two Brothers
  has no "M-1" line). Two Brothers' slip-on for 25 of the litre bikes is
  ``TBR-M2-1K-SO``; none for BMW from 2019, the GSX-S and Katana, the
  CBR1000RR-R, the 650s, the H2 family or the newest Kawasakis.
* **LeoVince slip-on** (``LV-10-TI-S``): LV-10, LV One, LV Pro, LV Corsa,
  Nero and GP Pro slip-ons for 22 bikes; renamed. LeoVince's slip-on for
  25 bikes is ``LV-1K-SLIP`` or ``LV-R6-SLIP``; it sells the Honda 650 fours
  full systems only.

The rows keep their class (``exhaust_class.LARGE_SLIP_ONS``, x1.007; every
kept bike makes more than its 79.1 hp floor) and values. ``maker_lines.py``
merges ``SLIPON_LINES`` into ``MAKER_LINES``; every entry carries its
section.
"""

from __future__ import annotations

SECTION = "mod audit section 44"

# catalog model names (the 42 litre bikes of section 43 first)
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
_ZH2SE = "Z H2 SE (2024-2025)"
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
# the 45 bikes of 600-1050 cc the litre rows did not fit
_GSXR750_85 = "GSX-R 750 (1985-1987)"
_GSXR750_K5 = "GSX-R750 K5 (2005)"
_GSXR750_K6 = "GSX-R750 K6 (2006-2007)"
_GSXR750_0810 = "GSX-R 750 (2008-2010)"
_GSXR750_11 = "GSX-R 750 (2011-2024)"
_GSXS750_15 = "GSX-S750 (2015-2016)"
_GSXS750_17 = "GSX-S750 (2017-2021)"
_GSXS950 = "GSX-S950 (2022-2026)"
_GSXS1K = "GSX-S1000 (2021-2024)"
_KATANA = "Katana (2019-2024)"
_MT10 = "MT-10 (2016-2021)"
_MT10SP = "MT-10 SP (2022-2026)"
_FZ1 = "FZ1 Fazer (2006-2015)"
_FZ6 = "FZ6 Fazer (2004-2009)"
_CBR900_92 = "CBR900RR Fireblade (1992-1995)"
_CBR900_98 = "CBR900RR (1998-1999)"
_CBR929 = "CBR929RR Fireblade (2000-2001)"
_CBR954 = "CBR954RR Fireblade (2002-2003)"
_RC30 = "RC30 (VFR750R) (1988-1992)"
_CB650F_14 = "CB650F (2014-2016)"
_CB650F_17 = "CB650F (2017-2018)"
_CBR650R = "CBR650R (2019-2024)"
_CBR650R_EC = "CBR650R E-Clutch (2024-2026)"
_CB650R = "CB650R (2021-2025)"
_CB1KR = "CB1000R (2021-2024)"
_HORNET = "CB1000 Hornet (2025-2026)"
_HORNET_SP = "CB1000 Hornet SP (2025-2026)"
_ZX6R_0304 = "Ninja ZX-6R (2003-2004)"
_ZX6R_19 = "Ninja ZX-6R (2019-2024)"
_ZX6R_24 = "ZX-6R (2024-2025)"
_ZX7R = "Ninja ZX-7R (2000-2003)"
_ZX9R_94 = "ZX-9R Ninja (1994-1997)"
_ZX9R_0003 = "Ninja ZX-9R (2000-2003)"
_Z750 = "Z750 (2007-2012)"
_Z800 = "Z800 (2013-2016)"
_Z900 = "Z900 (2020-2024)"
_Z900_25 = "Z900 (2025-2026)"
_Z900RS = "Z900RS (2018-2026)"
_Z1000 = "Z1000 (2014-2021)"
_ZH2 = "Z H2 (2020-2025)"
_S1KR = "S1000R (2021-2024)"
_M1KR = "M 1000 R (2023-2026)"
_BRUT = "Brutale 1000 RR (2019-2024)"
_BRUT_ASSEN = "Brutale 1000 RR Assen (2024-2025)"
_TNT = "TNT 600i (2014-2024)"
_SRK800 = "SRK 800 RC (2023-2026)"
_SRK921 = "SRK 921 (2025-2026)"

_NONE = "neither read found one"
_HONDA_650_AK = "Akrapovič lists Racing Line full systems only"
_HONDA_650_TB = "Two Brothers lists full systems only (Tarmac, M-2)"
_HONDA_650_LV = "LeoVince lists full systems only (LV-14 R, LV Pro, LV One Evo)"
_TB_LITRE = "Two Brothers' slip-on for it is row TBR-M2-1K-SO (section 43)"
_TB_LITRE_U = "row TBR-M2-1K-SO holds it as unverified (section 43)"
_LV_LITRE = "LeoVince's slip-on for it is row LV-1K-SLIP (section 43)"
_LV_LITRE_U = "row LV-1K-SLIP holds it as unverified (section 43)"
_LV_600 = "LeoVince's slip-on for it is row LV-R6-SLIP (section 42)"
_CATALOGUE = "Akrapovič 2024 distributor catalogue"

# The 87 bikes the three rows fitted before section 44 (I4, 600-1050 cc,
# sport or naked); every entry below accounts for each of them once.
SLIPON_BIKES: tuple[str, ...] = (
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
    _ZH2SE,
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
    _GSXR750_85,
    _GSXR750_K5,
    _GSXR750_K6,
    _GSXR750_0810,
    _GSXR750_11,
    _GSXS750_15,
    _GSXS750_17,
    _GSXS950,
    _GSXS1K,
    _KATANA,
    _MT10,
    _MT10SP,
    _FZ1,
    _FZ6,
    _CBR900_92,
    _CBR900_98,
    _CBR929,
    _CBR954,
    _RC30,
    _CB650F_14,
    _CB650F_17,
    _CBR650R,
    _CBR650R_EC,
    _CB650R,
    _CB1KR,
    _HORNET,
    _HORNET_SP,
    _ZX6R_0304,
    _ZX6R_19,
    _ZX6R_24,
    _ZX7R,
    _ZX9R_94,
    _ZX9R_0003,
    _Z750,
    _Z800,
    _Z900,
    _Z900_25,
    _Z900RS,
    _Z1000,
    _ZH2,
    _S1KR,
    _M1KR,
    _BRUT,
    _BRUT_ASSEN,
    _TNT,
    _SRK800,
    _SRK921,
)

SLIPON_LINES: dict[str, dict] = {
    "AK-SLIP-TI-S": {
        "section": SECTION,
        "kind": "Akrapovič slip-on",
        "model_name": "Slip-On Sport (Slip-On Line, GP or Megaphone, by bike)",
        "listed": {
            _GSXR_K5: "slip-on S-S10SO2, GSX-R 1000 2005-2006 (fitting sheet)",
            _GSXR_0708: "slip-on S-S10SO3, GSX-R 1000 2007 (fitting sheet)",
            _GSXR_0911: "slip-on twin S-S10SO7-HXT, GSX-R1000 2009 (fitting sheet)",
            _GSXR_17: (
                f"slip-on, GSXR 1000 / R 2017-2025; Slip-On Line 1811-3405, "
                f"GSX-R 1000 17-24 ({_CATALOGUE})"
            ),
            _R1_0406: "slip-on S-Y10SO6-HDTT/1, YZF-R1 04-06",
            _R1_0708: f"Slip-On Line 1811-2984, R1 07-08 ({_CATALOGUE})",
            _R1_4C8: f"Slip-On Line 1811-2984, R1 07-08 ({_CATALOGUE})",
            _R1_0914: f"Slip-On Line 1811-2981, R1 09-14 ({_CATALOGUE})",
            _R1_15: (
                f"Slip-On Line, R1 15-24 ({_CATALOGUE}); GP slip-on, R1 / R1S / R1M"
            ),
            _R1M: "GP slip-on, R1 / R1S / R1M",
            _MT10: (
                f"Slip-On Line 1811-3188, MT-10 16-21 ({_CATALOGUE}); GP "
                "slip-on, FZ-10 / MT-10 2017-2021"
            ),
            _MT10SP: (
                "Slip-On Line S-Y10SO20-HAPLT, MT-10 ABS/SP 22-24; slip-on, "
                "MT-10 SP 2022-2026"
            ),
            _CBR_0407: (
                "slip-on S-H10SO3T, CBR 1000 RR 2004 (instruction sheet); "
                f"Slip-On Line 1811-3133, CBR1000RR 06-07 ({_CATALOGUE})"
            ),
            _CBR_0812: "Slip-On Line (Carbon), CBR1000RR / ABS 2008-2013",
            _CBR_SP17: (
                f"Slip-On Line 1811-3391, CBR1000RR 17-19 with SP/SP2 ({_CATALOGUE})"
            ),
            _RRR_20: f"Slip-On Line 1811-4016, CBR1000RR-R / SP 20-24 ({_CATALOGUE})",
            _RRR_24: f"Slip-On Line 1811-4016, CBR1000RR-R / SP 20-24 ({_CATALOGUE})",
            _CB1KR: (
                "homologated slip-on, CB1000R 2018-2023; Slip-On Line "
                f"1811-3528, CB1000R 18-24 ({_CATALOGUE})"
            ),
            _HORNET: "Slip-On Line (Titanium) S-H10SO31-HILT, CB1000 Hornet 2025-2026",
            _HORNET_SP: (
                "Slip-On Line (Titanium) S-H10SO30-HILT, CB1000 Hornet SP 2025"
            ),
            _ZX6R_19: f"Slip-On Line 1811-3697, ZX-6R 09-24 ({_CATALOGUE})",
            _ZX6R_24: f"Slip-On Line 1811-4530, ZX-6R 09-24 ({_CATALOGUE})",
            _ZX10_0405: "slip-on S-K10SO2, ZX 10 R 2004-2005 (fitting sheet)",
            _ZX10_0607: "bolt-on twin silencers S-K10BO1, ZX-10R 2006 (fitting sheet)",
            _ZX10_0810: "slip-on S-K10SO4-HZC, ZX-10R 08-10",
            _ZX10_1115: f"Slip-On Line 1811-2300, ZX-10R 11-15 ({_CATALOGUE})",
            _ZX10_21: f"Slip-On Line 1811-4139, ZX-10R 21-24 ({_CATALOGUE})",
            _ZX10RR: f"Slip-On Line 1811-4139, ZX-10RR 21-24 ({_CATALOGUE})",
            _H2_15: "Slip-On Line (Carbon) S-K10SO15-HX2C, Ninja H2 2015-2020",
            _H2_17: "Slip-On Line (Carbon) S-K10SO15-HX2C, Ninja H2 2015-2020",
            _H2_19: "Slip-On Line (Carbon) S-K10SO15-HX2C, Ninja H2 2015-2020",
            _H2SX: (
                "slip-on, H2 SX 2018-2021; Slip-On Line 1811-3509 / 1811-4315, "
                f"H2 SX 18-24 ({_CATALOGUE})"
            ),
            _ZH2: "slip-on, Z H2 / SE 2020-2026",
            _ZH2SE: "slip-on, Z H2 / SE 2020-2026",
            _Z750: f"Slip-On Line 1811-3063, Z750 / Z750R 07-12 ({_CATALOGUE})",
            _Z800: "Slip-On Line (Carbon) S-K8SO2-HRC, Z800 2013-2016",
            _Z900: f"Slip-On Line 1811-3946, Z900 20-24 ({_CATALOGUE})",
            _Z900_25: "slip-ons, Z900 / SE 2025-2026",
            _Z900RS: (
                f"Slip-On Line 1811-3437, Z900RS / Cafe 18-24 ({_CATALOGUE}); "
                "slip-ons, Z900RS / Cafe / SE 2026"
            ),
            _Z1000: (
                "Megaphone slip-on, Z1000 / Ninja 1000 2014-2019; Slip-On Line "
                f"1811-3303, Z1000 14-20 ({_CATALOGUE})"
            ),
            _N1K: ("Megaphone slip-on, Z1000 / Ninja 1000 2010-2013 and 2014-2019"),
            _N1KSX: "slip-on, Ninja 1000SX / 1100SX 2020-2025",
            _S1K_15: (
                "GP slip-on, S1000RR 2017-2019; Slip-On Line 1811-3326, "
                f"S1000RR 17-18 ({_CATALOGUE})"
            ),
            _S1K_19: (
                "GP slip-on, S1000R / S1000RR / M1000R / M1000RR 2020-2026; "
                f"Slip-On Line 1811-3738, S1000RR / M1000RR 19-24 ({_CATALOGUE})"
            ),
            _M1K_21: (
                "GP slip-on, S1000R / S1000RR / M1000R / M1000RR 2020-2026; "
                f"Slip-On Line 1811-3738, S1000RR / M1000RR 19-24 ({_CATALOGUE})"
            ),
            _M1K_25: "slip-on, S1000RR / M1000RR 2020-2026",
            _S1KR: (
                "GP slip-on, S1000R / S1000RR / M1000R / M1000RR 2020-2026; "
                f"Slip-On Line 1811-3739, S1000R / M1000R 21-24 ({_CATALOGUE})"
            ),
            _M1KR: (
                "GP slip-on, S1000R / S1000RR / M1000R / M1000RR 2020-2026; "
                f"Slip-On Line 1811-3739, S1000R / M1000R 21-24 ({_CATALOGUE})"
            ),
            _M1KXR: "slip-ons, S1000XR / M1000XR 2020-2026",
            _KATANA: (
                "Slip-On Line 1811-4186, Katana 19-20; 1811-4237, Katana 21-24 "
                f"({_CATALOGUE})"
            ),
            _GSXS1K: (
                f"Slip-On Line 1811-4237, GSX-S 1000 / GT / 950 21-24 ({_CATALOGUE})"
            ),
            _GSXS950: (
                f"Slip-On Line 1811-4237, GSX-S 1000 / GT / 950 21-24 ({_CATALOGUE})"
            ),
            _GSXS750_17: "Slip-On Line (Carbon) S-S7SO2-HRC, GSX-S 750 17-20",
            _GSXR750_0810: f"Slip-On Line 1811-2235, GSX-R750 08-10 ({_CATALOGUE})",
            _GSXR750_11: (
                "slip-on, GSXR 600 / GSXR 750 2011-2027; Slip-On Line 1811-2393, "
                f"GSX-R750 11-17 ({_CATALOGUE})"
            ),
            _FZ1: (
                "slip-on S-Y10SO7-RC, FZ 1 / FZ 1 Fazer 06-13; Slip-On Line "
                f"1811-2983, FZ1 Fazer 06-15 ({_CATALOGUE})"
            ),
            _GSXR_26: (
                "Slip-On Line S-S10SO21-HILT, S-S10SO22-APLT and S-S10SO23-RT/TD, "
                "GSX-R1000R 2026"
            ),
            _GSXR750_K5: "Slip-On Line (Titanium) S-S7BO3-HT, GSX-R750 2005",
            _GSXR750_K6: "slip-on S-S6SO3 / S-S6SO5, GSX-R750 2006",
            _FZ6: "Slip-On Line (Titanium) SS-Y6SO4-HET, FZ6 / FZ6 Fazer 2004-2009",
        },
        "unverified": {},
        "removed": {
            _GSXS750_15: "Akrapovič lists the GSX-S 750 2017-2020 only",
            _GSXR_0102: _NONE,
            _GSXR_0304: _NONE,
            _R1_0203: _NONE,
            _FZR: _NONE,
            _H2R: "the Ninja H2 slip-on names the H2, not the H2R",
            _TESI: _NONE,
            _HP4: _NONE,
            _F4: _NONE,
            _F4RC: _NONE,
            _SV: _NONE,
            _GSXR750_85: _NONE,
            _CBR900_92: _NONE,
            _CBR900_98: _NONE,
            _CBR929: _NONE,
            _CBR954: _NONE,
            _RC30: _NONE,
            _CB650F_14: (
                f"{_HONDA_650_AK} (the S-H6R14 Slip-On Racing Line carries the header)"
            ),
            _CB650F_17: (
                f"{_HONDA_650_AK} (the S-H6R14 Slip-On Racing Line carries the header)"
            ),
            _CBR650R: _HONDA_650_AK,
            _CBR650R_EC: _HONDA_650_AK,
            _CB650R: _HONDA_650_AK,
            _ZX6R_0304: _NONE,
            _ZX7R: _NONE,
            _ZX9R_94: _NONE,
            _ZX9R_0003: _NONE,
            _BRUT: _NONE,
            _BRUT_ASSEN: _NONE,
            _TNT: _NONE,
            _SRK800: _NONE,
            _SRK921: _NONE,
        },
        "urls": [
            "https://pageflips.partseurope.eu/data/catalogs/akrapovic/2024/"
            "blaetterkatalog/pdf/complete.pdf",
            "https://www.mecadata.com/pdf/akrapovic/Akrapovic_Suzuki_GSXR_1000_"
            "05-06.pdf",
            "https://www.mecadata.com/pdf/akrapovic/Akrapovic_Suzuki_GSXR_1000_"
            "07-08_2.pdf",
            "https://www.mecadata.com/pdf/akrapovic/Akrapovic_Suzuki_GSXR_1000_"
            "09-11_5.pdf",
            "https://www.revzilla.com/motorcycle/akrapovic-slip-on-exhaust-suzuki-"
            "gsxr-1000-r-2017",
            "https://www.revzilla.com/motorcycle/akrapovic-slip-on-exhausts-suzuki-"
            "gsx-r1000-r-2027",
            "https://www.mecadata.com/akrapovic-yamaha/572002401-echappement-"
            "akrapovic-yamaha-yzf-r1-04-06-sy10so6hdtt1.html",
            "https://www.jpcycles.com/product/akrapovic-gp-slip-on-exhaust-yamaha-"
            "r1-r1s-r1m",
            "https://www.jpcycles.com/product/akrapovic-gp-slip-on-exhaust-yamaha-"
            "fz-10-2017",
            "https://www.revzilla.com/motorcycle/akrapovic-slip-on-exhaust-yamaha-"
            "mt-10-sp-2022-2026",
            "https://www.sportsbikeshop.co.uk/motorcycle_parts/content_prod/2378540",
            "https://www.mecadata.com/pdf/akrapovic-officiel/notice_de_montage_"
            "Honda_CBR-1000-RR-_S-H10SO3T-TT.pdf",
            "https://motostarz.ca/products/akrapovic-slip-on-line-carbon-open-"
            "exhaust-system-for-2008-2013-honda-cbr1000rr-abs",
            "https://www.revzilla.com/motorcycle/akrapovic-homologated-slip-on-"
            "exhaust-honda-cb1000r-2018-2023",
            "https://www.drivos.com/en/products/akrapovic-slip-on-line-titanium-"
            "honda-cb1000-hornet-2025-2026",
            "https://atomic-shop.eu/products/akrapovic-s-h10so30-hilt-exhaust-"
            "system-slip-on-line-titanium-for-honda-cb1000-hornet-sp-2025",
            "https://www.mecadata.com/pdf/akrapovic/Akrapovic_Kawasaki_ZX_10_R_"
            "04-05.pdf",
            "https://www.mecadata.com/pdf/akrapovic/Akrapovic_Kawasaki_ZX_10_R_"
            "06-07.pdf",
            "https://www.mecadata.com/akrapovic-kawasaki-zx-10r/571202301-"
            "echappement-akrapovic-kawasaki-zx-10r-08-10-sk10so4hzc.html",
            "https://accessoryinternational.com/product/akrapovic-s-k10so15-hx2c-"
            "slip-on-line-exhaust.html",
            "https://www.revzilla.com/motorcycle/akrapovic-slip-on-exhaust-"
            "kawasaki-h2-sx-2018",
            "https://www.revzilla.com/motorcycle/akrapovic-slip-on-exhaust-"
            "kawasaki-z-h2-se",
            "https://www.oppracing.com/product_display/208026-akrapovic-slip-on-"
            "line-carbon/",
            "https://www.cyclegear.com/parts/akrapovic-slip-on-exhausts-kawasaki-"
            "z900-se-2025",
            "https://www.revzilla.com/motorcycle/akrapovic-slip-on-exhausts-"
            "kawasaki-z900rs-cafe-se-2026?sku_id=10597529",
            "https://www.revzilla.com/motorcycle/akrapovic-megaphone-slip-on-"
            "exhaust-kawasaki-z1000-ninja-1000-2010-2013",
            "https://jpcycles.com/product/166-0965/akrapovic-megaphone-titanium-"
            "slip-on-exhaust",
            "https://www.jpcycles.com/product/akrapovic-slip-on-exhaust-kawasaki-"
            "ninja-1000sx-1100sx-2020-2025",
            "https://www.jpcycles.com/product/akrapovic-gp-slip-on-exhaust-bmw-"
            "s1000rr-2017",
            "https://www.jpcycles.com/product/akrapovic-gp-slip-on-exhaust-bmw-"
            "s1000r-s1000rr-m1000r-m1000rr-2020-2025",
            "https://www.revzilla.com/motorcycle/akrapovic-slip-on-exhaust-bmw-"
            "s1000rr-m1000rr-2020-2025",
            "https://www.revzilla.com/motorcycle/akrapovic-slip-on-exhausts-bmw-"
            "s1000xr-m1000xr-2020-2026",
            "https://www.sportsbikeshop.co.uk/motorcycle_parts/content_prod/447502",
            "https://www.revzilla.com/motorcycle/akrapovic-slip-on-exhaust-suzuki-"
            "gsxr-600-gsxr-750-2011-2023",
            "https://www.mecadata.com/akrapovic-yamaha/572000204-echappement-"
            "akrapovic-yamaha-fz-1-fz-1-fazer-06-13-sy10so7rc.html",
            "https://www.mecadata.com/akrapovic-yamaha/572000301-echappement-"
            "akrapovic-yamaha-fz6-fazer-s-s2-04-09-ssy6so4het.html",
            "https://www.akrapovic.com/moto/products/Suzuki/GSX-R1000R?brandId=37&modelId=251&lineId=all",
            "https://www.akrapovic.com/en/moto/products/Suzuki/GSX-R750/2005?brandId=37&modelId=248&yearId=1268",
            "https://akrapovic.com/es/moto/product/1034/Yamaha/FZ-6-FZ6-FAZER/2004?brandId=41&modelId=331&yearId=1823",
        ],
    },
    "TBR-M1-SS": {
        "section": SECTION,
        "kind": "Two Brothers slip-on",
        "model_name": (
            "Slip-On Sport (M-2, V.A.L.E., S1R, dB Pro, Hurricane or "
            "flange-on, by bike)"
        ),
        "listed": {
            _GSXR750_0810: (
                "M-2 slip-on, GSX-R750 08-10; M2 slip-on, GSXR600 / GSXR750 2008-2010"
            ),
            _GSXR750_11: (
                "S1R slip-on, GSX-R600/750 2011-25; M2 slip-on, GSXR600 / "
                "GSXR750 2011-2025"
            ),
            _MT10: (
                "S1R slip-on, FZ-10 (2017) / MT-10 (2018-2025); dB Pro slip-on, "
                "MT-10 2017-2021"
            ),
            _FZ1: "M2 slip-on, FZ1 2006-2015 (the US FZ1 is the Fazer)",
            _FZ6: (
                "V.A.L.E. slip-on, FZ6 2004-09 (instruction index; the US FZ6 "
                "is the Fazer)"
            ),
            _CBR929: (
                "flange-on silencer, CBR929RR (instruction index; one generation)"
            ),
            _CBR954: "flange-on silencer, CBR954RR 02-03 (instruction index)",
            _ZX6R_0304: "M2 Black Series slip-on 005-400407M-B, ZX6R / ZX636 2003-2004",
            _ZX6R_19: "dB Pro slip-on, ZX-6R 2013-2025",
            _ZX6R_24: (
                "Hurricane slip-on, ZX6RR 2023-2025; dB Pro slip-on, ZX-6R 2013-2025"
            ),
            _ZX7R: "flange-on silencer, ZX-7R (instruction index; one generation)",
            _ZX9R_0003: "flange-on silencer, ZX-9R 98-03 (instruction index)",
            _Z750: "slip-on, Z750 07-09 (instruction index)",
            _Z800: (
                "Tarmac and V.A.L.E. slip-ons, Z800 (instruction index; one generation)"
            ),
            _Z900: "S1R slip-on, Z-900 2017-2024",
            _Z1000: "dual S1R carbon slip-on, Z-1000 2010-2016",
            _GSXR750_K5: "M-2 flange-on, GSX-R750 2000-2005 (two dealers)",
        },
        "unverified": {
            _GSXR750_K6: (
                "the read of 24 December 2026 notes an M-2 of its own for the "
                "2006-2007 bike; no page kept"
            ),
        },
        "removed": {
            _MT10SP: (
                "dealers list the dB Pro and S1R for the MT-10 to 2021 or 2025, "
                "none for the SP (section 80)"
            ),
            _GSXR_0102: _TB_LITRE,
            _GSXR_0304: _TB_LITRE,
            _GSXR_K5: _TB_LITRE,
            _GSXR_0708: _TB_LITRE,
            _GSXR_0911: _TB_LITRE,
            _GSXR_17: _TB_LITRE,
            _GSXR_26: _TB_LITRE_U,
            _R1_0203: _TB_LITRE,
            _R1_0406: _TB_LITRE,
            _R1_0708: _TB_LITRE,
            _R1_4C8: _TB_LITRE,
            _R1_0914: _TB_LITRE,
            _R1_15: _TB_LITRE,
            _R1M: _TB_LITRE,
            _CBR_0407: _TB_LITRE,
            _CBR_0812: _TB_LITRE,
            _CBR_SP17: _TB_LITRE,
            _ZX10_0405: _TB_LITRE,
            _ZX10_0607: _TB_LITRE,
            _ZX10_0810: _TB_LITRE,
            _ZX10_1115: _TB_LITRE,
            _ZX10_21: _TB_LITRE,
            _ZX10RR: _TB_LITRE_U,
            _S1K_15: _TB_LITRE,
            _N1K: _TB_LITRE,
            _FZR: _NONE,
            _RRR_20: _NONE,
            _RRR_24: _NONE,
            _H2_15: _NONE,
            _H2_17: _NONE,
            _H2_19: _NONE,
            _H2R: _NONE,
            _H2SX: _NONE,
            _ZH2SE: _NONE,
            _ZH2: _NONE,
            _TESI: _NONE,
            _N1KSX: _NONE,
            _S1K_19: _NONE,
            _M1K_21: _NONE,
            _M1K_25: _NONE,
            _HP4: _NONE,
            _M1KXR: _NONE,
            _S1KR: (
                "the only listing, an M-2 slip-on closeout for the S1000RR / "
                "S1000R, prints no years (the model spans generations)"
            ),
            _M1KR: _NONE,
            _F4: _NONE,
            _F4RC: _NONE,
            _SV: _NONE,
            _GSXR750_85: _NONE,
            _GSXS750_15: _NONE,
            _GSXS750_17: _NONE,
            _GSXS950: _NONE,
            _GSXS1K: "Two Brothers lists a Comp slip-on for the GSX-S1000 2016-2017 only",
            _KATANA: _NONE,
            _CBR900_92: (
                "the flange-on listing names the CBR900RR without years (the "
                "model spans generations)"
            ),
            _CBR900_98: (
                "the flange-on listing names the CBR900RR without years (the "
                "model spans generations)"
            ),
            _RC30: _NONE,
            _CB650F_14: _HONDA_650_TB,
            _CB650F_17: _HONDA_650_TB,
            _CBR650R: _HONDA_650_TB,
            _CBR650R_EC: _HONDA_650_TB,
            _CB650R: _HONDA_650_TB,
            _CB1KR: "Two Brothers lists the 2009-10 CB1000R only",
            _HORNET: _NONE,
            _HORNET_SP: _NONE,
            _ZX9R_94: _NONE,
            _Z900_25: "Two Brothers lists the Z-900 2017-2024 only",
            _Z900RS: _NONE,
            _BRUT: _NONE,
            _BRUT_ASSEN: _NONE,
            _TNT: _NONE,
            _SRK800: _NONE,
            _SRK921: _NONE,
        },
        "urls": [
            "https://www.twobros.com/pages/instructions-brands-t-z",
            "https://www.twobros.com/pages/craigs-corner",
            "https://www.twobros.com/pages/instructions-brands-j-s",
            "https://www.sportbiketrackgear.com/two-brothers-suzuki-gsx-r750-08-10-"
            "m-2-slip-on-exhaust/",
            "https://www.revzilla.com/motorcycle/two-brothers-m-2-vale-slip-on-"
            "exhaust-suzuki-gsxr600-gsxr750-2008-2010",
            "https://www.twobros.com/products/suzuki-gsx-r750-gsx-r600-s1r-slip-on-"
            "system-2011-2025",
            "https://www.revzilla.com/motorcycle/two-brothers-m-2-vale-slip-on-"
            "exhaust-suzuki-gsxr600-gsxr750-2011-2015",
            "https://www.revzilla.com/motorcycle/two-brothers-m-2-vale-slip-on-"
            "exhaust-suzuki-gsxr600-gsxr750-2006-2007",
            "https://www.twobros.com/products/yamaha-fz-mt-10-2017-2025-s1r-black-"
            "carbon-slip-on-cat-eliminator-system-part-number-005-4530407-s1b",
            "https://www.twobros.com/products/yamaha-mt-10-db-pro-slip-on-system-"
            "2017-2021",
            "https://www.twobros.com/products/yamaha-fz1-2006-2015-m2-black-carbon-"
            "slip-on-part-number-005-1500407v-b",
            "https://www.jpcycles.com/product/two-brothers-m-2-vale-slip-on-"
            "exhaust-yamaha-fz1-2006-2015",
            "https://www.jpcycles.com/product/923-087/two-brothers-racing-"
            "aluminum-m2-black-series-slip-on-exhaust",
            "https://www.revzilla.com/motorcycle/two-brothers-db-pro-slip-on-"
            "exhaust-kawasaki-zx-6r-2013-2021",
            "https://www.twobros.com/products/kawasaki-zx6rr-6rr-2023-2025-"
            "hurricane-slip-on-system",
            "https://www.twobros.com/products/kawasaki-z-900-s1r-slip-on-system-"
            "2017-2024",
            "https://www.twobros.com/products/kawasaki-z-1000-2010-2016-black-"
            "titanium-slip-on-part-number-005-2720408dv-b",
            "https://www.cyclegear.com/parts/two-brothers-m-2-black-series-slip-on-"
            "exhaust-bmw-s1000rr-s1000r",
            "https://www.revzilla.com/motorcycle/two-brothers-comp-slip-on-exhaust-"
            "suzuki-gsx-s1000-gsx-s1000f-2016-2017",
            "https://www.jpcycles.com/product/two-brothers-m-2-black-series-bolt-on-exhaust-suzuki-gsxr-750-2000-2005",
            "https://sportbiketrackgear.com/two-brothers-suzuki-gsx-r750-00-05-m-2-flange-on-exhaust",
            "https://tbrcanada.com/collections/yamaha",
        ],
    },
    "LV-10-TI-S": {
        "section": SECTION,
        "kind": "LeoVince slip-on",
        "model_name": (
            "Slip-On Sport (LV-10, LV One, LV Pro, LV Corsa, Nero or GP Pro, by bike)"
        ),
        "listed": {
            _GSXR750_0810: "GP Pro Evo II slip-on, GSX-R600 / GSX-R750 2008-2010",
            _GSXR750_K6: "GP Style, GSX-R 750 2006-2007",
            _GSXS750_15: "LV One Evo 8543E, GSR / GSX-S 750 2011-2016",
            _GSXS750_17: "LV One Evo 1811-3828, GSX-S 750 2017-2020",
            _GSXS950: "LV-10 1811-4350, GSX-S 950 2021-2023",
            _GSXS1K: "LV-10 1811-4350, GSX-S 1000 2021-2026",
            _KATANA: (
                "LV-10 titanium 15235T, GSX-S 1000 S Katana (type WDG0; "
                "leovince.com lists 15235 for 2019-2020)"
            ),
            _MT10: "LV-10, FZ-10 2017 / MT-10 2018-2026",
            _MT10SP: "LV-10, MT-10 SP 2022-2026",
            _FZ1: "LV One 8297E, Fazer / GT 2006-2015; LV One 1811-3085, FZ1 2006-2015",
            _FZ6: (
                "LV One 1811-3091, FZ6 / FZ6 NS / Fazer 2004-2006; LV One "
                "8283E, FZ6 Fazer S2 / ABS 2007-2011"
            ),
            _CB1KR: "LV-10, CB1000R 2018-2024",
            _HORNET: "LV Corsa S titanium 15412STU, CB 1000 Hornet / SP 2025-2026",
            _HORNET_SP: "LV Corsa S titanium 15412STU, CB 1000 Hornet / SP 2025-2026",
            _Z750: "LV One Evo 8410EU and Nero 14007, Z 750 2007-2014",
            _Z800: "LV-10 15214, Z 800 2013-2016",
            _Z900: "LV-10, Z900 2017-2025",
            _Z900_25: "LV-10 15270, Z 900 2025-2026",
            _Z900RS: "LV-10, Z900RS 2018-2026",
            _Z1000: "LV-10 15209U, Z 1000 2010-2016",
            _ZH2: "LV Pro 1811-4081, Z H2 1000 2020-2024",
            _S1KR: "LV-10, S1000R 2021-2026",
            _M1KR: "LV Corsa, M1000R / M1000RR / S1000R / S1000RR 2019-2024",
        },
        "unverified": {
            _GSXR750_K5: (
                "LeoVince lists the GP Style for the GSX-R 750 2006-2007 (K6); "
                "the K5 is not named"
            ),
        },
        "removed": {
            _GSXR_K5: _LV_LITRE,
            _GSXR_0911: _LV_LITRE,
            _GSXR_17: _LV_LITRE,
            _GSXR_26: _LV_LITRE_U,
            _R1_0708: _LV_LITRE,
            _R1_4C8: _LV_LITRE,
            _R1_0914: _LV_LITRE,
            _R1_15: _LV_LITRE,
            _R1M: _LV_LITRE,
            _CBR_0812: _LV_LITRE,
            _CBR_SP17: _LV_LITRE,
            _RRR_20: _LV_LITRE,
            _ZX10_0607: _LV_LITRE,
            _ZX10_1115: _LV_LITRE,
            _ZX10_21: _LV_LITRE,
            _ZX10RR: _LV_LITRE,
            _ZH2SE: _LV_LITRE_U,
            _N1K: _LV_LITRE,
            _N1KSX: _LV_LITRE,
            _S1K_15: _LV_LITRE,
            _S1K_19: _LV_LITRE,
            _M1K_21: _LV_LITRE,
            _M1K_25: _LV_LITRE,
            _ZX6R_19: _LV_600,
            _ZX6R_24: _LV_600,
            _GSXR_0102: _NONE,
            _GSXR_0304: _NONE,
            _GSXR_0708: "a GP Style listing names the GSX-R 1000 without years",
            _R1_0203: _NONE,
            _R1_0406: _NONE,
            _FZR: _NONE,
            _CBR_0407: "LeoVince lists the Factory S for the CBR1000RR 2008-2016 only",
            _RRR_24: "LeoVince lists the CBR1000RR-R 2020-2023 only",
            _ZX10_0405: _NONE,
            _ZX10_0810: (
                "an SBK Factory Evo II news item names the ZX-10R without years"
            ),
            _H2_15: _NONE,
            _H2_17: _NONE,
            _H2_19: _NONE,
            _H2R: _NONE,
            _H2SX: _NONE,
            _TESI: _NONE,
            _HP4: _NONE,
            _M1KXR: "LeoVince lists the S 1000 XR 2024-2026, not the M 1000 XR",
            _F4: _NONE,
            _F4RC: _NONE,
            _SV: _NONE,
            _GSXR750_85: _NONE,
            _GSXR750_11: _NONE,
            _CBR900_92: _NONE,
            _CBR900_98: _NONE,
            _CBR929: _NONE,
            _CBR954: _NONE,
            _RC30: _NONE,
            _CB650F_14: _HONDA_650_LV,
            _CB650F_17: _HONDA_650_LV,
            _CBR650R: _HONDA_650_LV,
            _CBR650R_EC: _HONDA_650_LV,
            _CB650R: _HONDA_650_LV,
            _ZX6R_0304: _NONE,
            _ZX7R: _NONE,
            _ZX9R_94: _NONE,
            _ZX9R_0003: _NONE,
            _BRUT: _NONE,
            _BRUT_ASSEN: _NONE,
            _TNT: "LeoVince lists the Benelli TNT 125 and 135 only",
            _SRK800: _NONE,
            _SRK921: _NONE,
        },
        "urls": [
            "https://www.cyclegear.com/parts/leovince-lv-10-slip-on-exhaust",
            "https://www.revzilla.com/motorcycle/leo-vince-gp-pro-evo-ii-slip-on-"
            "exhaust-suzuki-gsxr-600-gsxr-750-2008-2010",
            "https://www.leovince.com/en-us/product/1811-2782-gp-style-suzuki-gsx-r-"
            "750-2006-2007",
            "https://www.leovince.com/en-fi/product/8543e-lv-one-evo-suzuki-gsr-gsx-"
            "s-750-2011-2016",
            "https://www.leovince.com/en-us/product/1811-3828-lv-one-evo-suzuki-gsx-"
            "s-750-z-abs-2017-2020-5",
            "https://www.leovince.com/en-us/product/1811-4350-lv-10-suzuki-gsx-s-"
            "950-2021-2023",
            "https://www.leovince.com/en-us/product/1811-4350-lv-10-suzuki-gsx-s-"
            "1000-2021-2026",
            "https://static.leovince.com/products/booklets/15235T_booklet.pdf",
            "https://www.leovince.com/pl-pl/product/8297e-lv-one-yamaha-fazer-gt-"
            "2006-2015",
            "https://www.leovince.com/en-us/product/1811-3085-lv-one-yamaha-fz1-"
            "2006-2015",
            "https://www.leovince.com/en-us/product/1811-3091-lv-one-yamaha-fz6-"
            "fz6-ns-fazer-2004-2006",
            "https://www.leovince.com/en-lv/product/8283e-lv-one-yamaha-fz6-fazer-"
            "s2-abs-2007-2011",
            "https://www.leovince.com/en-be/product/15412stu-lv-corsa-s-titanium-"
            "honda-cb-1000-hornet-sp-2025-2026-2",
            "https://www.leovince.com/en-om/product/8410eu-lv-one-evo-kawasaki-z-"
            "750-2007-2014",
            "https://www.leovince.com/en-cy/product/14007-nero-stainless-steel-"
            "kawasaki-z-750",
            "https://www.leovince.com/en-au/product/15214-lv-10-kawasaki-z-800-"
            "2013-2016",
            "https://www.leovince.com/en-nz/product/15270-lv-10-kawasaki-z-900-"
            "2025-2026",
            "https://www.leovince.com/en-se/product/15209u-lv-10-kawasaki-z-1000-"
            "2010-2016",
            "https://leovince.com/en-us/product/1811-4081-lv-pro-carbon-fiber-"
            "kawasaki-z-h2-1000-2020-2024",
            "https://www.revzilla.com/motorcycle/leovince-lv-corsa-slip-on-"
            "exhaust-bmw-m1000r-m1000rr-s1000r-s1000rr-2019-2024",
            "https://www.leovince.com/en-us/product/1811-4444-lv-10-bmw-s-1000-xr-"
            "2024-2026",
            "https://www.leovince.com/en-au/product/14300e-lv-pro-honda-cb-650-r-"
            "neo-sports-cafe-2019-2023-2",
            "https://leovince.com/en-qa/product/15611u-lv-14-r-honda-cbr-650-r-"
            "2019-2025",
            "https://www.leovince.com/en-gb/product/14100e-lv-one-evo-honda-cb-650-"
            "f-2014-2016",
        ],
    },
}
