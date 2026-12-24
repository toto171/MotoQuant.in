"""
MotoQuant — generic maker-line rows fit the bikes their maker lists (Dec 2026)
=============================================================================

Many exhaust rows stand for a maker's line of bike-specific parts but fit
every bike in a window: "Yoshimura R-77 600cc Full Stainless" fitted every
sport inline four of 550-750 cc, from the 1985 GSX-R750 to the 2026
CBR600RR. Under the coordinator's ruling of 15 December 2026 such a row
stays where the maker sells that kind of part (a full system, a slip-on) for
the fitted bike, and its fit is narrowed to the bikes the maker's or a
dealer's listings name, current or closeout. It is removed only if the maker
sells the kind for none or almost none of its bikes.

Each fitted bike was read twice: by the audit (the maker's shop search where
it can be fetched, otherwise dealer listings and Akrapovič's fitting sheets)
and by a fresh reader given only the maker, the kind and the bikes. A bike
goes when neither read found a listing for it. A kept bike is "listed" when
a page in ``urls`` names it; it is "unverified" when the listing a read
reported could not be found again, or names it only by a year range or a
sibling model (``fit_checks.py`` builds the marks from this module). The
rows keep their power class (``full_systems.FULL_I4_SYSTEMS``,
``exhaust_class.LARGE_SLIP_ONS``); every bike they keep is in it.

Section 42 (``reports/mod_audit_2026_12.md``): the five 600 cc rows.

* **Yoshimura full system** (``YO-R77-600-SS``): Yoshimura sells full
  systems for most of the 600s and 750s, under several lines (R-77, R55,
  AT2, RS-5, TRC, Cyclone), so the row is renamed for the kind. None for
  the CBR650R, the 2003-04 and 2019-on ZX-6R (an AT2 3/4 system, without
  headers), the 2003-05 R6, the ZX-7R, the 2005-06 GSX-R750 or the RC30.
* **Akrapovič Racing Line** (``AK-600-FS-TI``): GSX-R600 2006-10, GSX-R750
  2008-10, R6 from 2006, CBR650R (E-Clutch too), ZX-6R from 2009. None for
  any CBR600RR (Evolution only), the 2011-on GSX-R600/750 (slip-ons only)
  or the older bikes.
* **Akrapovič Evolution Line** (``AK-600-EVO-FS``): R6 from 2006, every
  CBR600RR, GSX-R600 2006-10, ZX-6R 2009-16. None for the CBR650R, the
  2019-on ZX-6R or the 2011-on GSX-R600.
* **Two Brothers full system** (``TBR-M2-CBR600``): M-2 for the GSX-R600,
  CBR600RR and R6, S1R for the ZX-6R from 2009 and the R6 to 2020, Tarmac
  for the CBR650R; renamed for the kind. None for the 2003-04 ZX-6R or
  2003-05 R6.
* **LeoVince slip-on** (``LV-R6-SLIP``): LV-10 for the ZX-6R from 2009, LV
  Corsa for the R6 from 2006, LV One for the CBR600RR, GP Style and GP Pro
  for the GSX-R600 to 2010; renamed for the kind. LeoVince sells the
  CBR650R the LV-14 R full system and no slip-on (its LV Pro for the CB650R
  is a full system too; section 44 corrected the earlier note).

Section 43: the seven litre rows, from ``maker_lines_litre.py``; section 44:
the three generic sport slip-on rows, from ``maker_lines_slipons.py``;
section 45: Yoshimura's two full-system rows for inline fours over 1,150 cc,
from ``maker_lines_big_fours.py``; section 46: Daytona's 150 cc exhaust row,
from ``maker_lines_daytona.py`` (each entry there names its section).

Section 80 read the bikes sections 42-46 had left unverified again: nine moved
to ``listed`` and four to ``removed`` (their notes say section 80), and the
others stay unverified.
"""

from __future__ import annotations

import json

from .maker_lines_big_fours import BIG_FOUR_LINES
from .maker_lines_daytona import DAYTONA_LINES
from .maker_lines_litre import LITRE_LINES
from .maker_lines_slipons import SLIPON_LINES

SECTION = "mod audit section 42"
KEY = "maker_line"

# catalog model names
_GSXR600_0607 = "GSX-R 600 (2006-2007)"
_GSXR600_0810 = "GSX-R 600 (2008-2010)"
_GSXR600_11 = "GSX-R 600 (2011-2024)"
_GSXR750_0810 = "GSX-R 750 (2008-2010)"
_GSXR750_11 = "GSX-R 750 (2011-2024)"
_GSXR750_K5 = "GSX-R750 K5 (2005)"
_GSXR750_K6 = "GSX-R750 K6 (2006-2007)"
_GSXR750_85 = "GSX-R 750 (1985-1987)"
_R6_0305 = "YZF-R6 (5SL) (2003-2005)"
_R6_0607 = "YZF-R6 (2006-2007)"
_R6_0816 = "YZF-R6 (13S) (2008-2016)"
_R6_17 = "YZF-R6 (2017-2022)"
_CBR600_0712 = "CBR 600RR (2007-2012)"
_CBR600_1320 = "CBR 600RR (2013-2020)"
_CBR600_24 = "CBR600RR (2024-2026)"
_CBR650R = "CBR650R (2019-2024)"
_CBR650R_EC = "CBR650R E-Clutch (2024-2026)"
_ZX6R_0304 = "Ninja ZX-6R (2003-2004)"
_ZX6R_0912 = "Ninja ZX-6R (2009-2012)"
_ZX6R_19 = "Ninja ZX-6R (2019-2024)"
_ZX6R_24 = "ZX-6R (2024-2025)"
_ZX7R = "Ninja ZX-7R (2000-2003)"
_RC30 = "RC30 (VFR750R) (1988-1992)"

_NONE = "neither read found one"

# part_number -> the kind, the new name (None keeps it), the listing that
# names each kept bike ("listed"), the kept bikes no page found names
# exactly ("unverified", with why), the bikes no listing was found for
# ("removed", with what was found instead), and the pages.
MAKER_LINES: dict[str, dict] = {
    "YO-R77-600-SS": {
        "kind": "Yoshimura full system",
        "model_name": (
            "Full System 600 Supersport (R-77, R55, AT2, RS-5, TRC or Cyclone, by bike)"
        ),
        "listed": {
            _GSXR600_0607: "R55 race exhaust system, GSX-R600 2006-2007",
            _GSXR600_0810: "R55 race exhaust system, GSX-R750/600 2008-2010",
            _GSXR750_0810: "R55 race exhaust system, GSX-R750/600 2008-2010",
            _GSXR600_11: "R77 stainless full exhaust, GSX-R600/750 11-26",
            _GSXR750_11: "R77 stainless full exhaust, GSX-R600/750 11-26",
            _GSXR750_85: "Cyclone full exhaust, GSX-R1100 86-88 / R750 85-87",
            _R6_0607: "Race AT2 stainless full exhaust, YZF-R6V 06-20",
            _R6_0816: "Race AT2 stainless full exhaust, YZF-R6V 06-20",
            _R6_17: "Race AT2 stainless full exhaust, YZF-R6V 06-20",
            _CBR600_0712: (
                "RS-5 race exhaust system, CBR600RR 2007-2008; Race RS-5 full "
                "exhaust, CBR600RR 09-25"
            ),
            _CBR600_1320: "Race RS-5 full exhaust, CBR600RR 09-25",
            _CBR600_24: "Race RS-5 full exhaust, CBR600RR 09-25",
            _ZX6R_0912: "TRC race exhaust system, ZX-6R 2009-2012",
        },
        "unverified": {},
        "removed": {
            _CBR650R: "no Yoshimura exhaust for it",
            _CBR650R_EC: "no Yoshimura exhaust for it",
            _ZX6R_0304: "RS-3 slip-on only",
            _ZX6R_19: "AT2 3/4 system only (no headers)",
            _ZX6R_24: "AT2 3/4 system only (no headers)",
            _R6_0305: _NONE,
            _ZX7R: "RS-3 slip-on only",
            _GSXR750_K5: _NONE,
            _GSXR750_K6: _NONE,
            _RC30: _NONE,
        },
        "urls": [
            "https://www.revzilla.com/motorcycle/yoshimura-r55-race-exhaust-"
            "system-suzuki-gsxr-600-2006-2007",
            "https://www.revzilla.com/motorcycle/yoshimura-r55-race-exhaust-"
            "system-suzuki-gsxr-750-gsxr-600-2008-2010",
            "https://www.yoshimura-rd.com/products/suzuki-gsxr750-600-exhaust-"
            "system-1160000521",
            "https://www.yoshimura-rd.com/products/vintage-suzuki-gsx-r1100-r750-"
            "exhaust-system-180-511-5250",
            "https://yoshimura-rd.com/products/yzf-r6v-race-at2-stainless-full-"
            "exhaust-w-stainless-muffler-13630ap521",
            "https://www.revzilla.com/motorcycle/yoshimura-rs-5-race-exhaust-"
            "system-honda-cbr600rr-2007-2008",
            "https://www.yoshimura-rd.com/products/honda-cbr600rr-exhaust-system-"
            "1228107520",
            "https://www.revzilla.com/motorcycle/yoshimura-trc-race-exhaust-"
            "system-kawasaki-zx6r-2009-2012",
        ],
    },
    "AK-600-FS-TI": {
        "kind": "Akrapovič Racing Line full system",
        "model_name": None,
        "listed": {
            _GSXR600_0607: (
                "Racing S-S6R7 complete exhaust system, GSX-R 600 2006-2007 "
                "(fitting sheet)"
            ),
            _GSXR600_0810: "Shorty exhaust system, GSX-R600 2008-2010",
            _GSXR750_0810: (
                "Racing2 complete exhaust system, GSX-R 750 2008-2010 "
                "(S-S6R8 information sheet)"
            ),
            _R6_0607: "Racing exhaust system S-Y6R6-TC, Yamaha 2006-2007 R6",
            _R6_0816: "Racing GP exhaust system, R6 2008-2018",
            _R6_17: "Racing GP exhaust system, R6 2008-2018",
            _CBR650R: (
                "Racing Line S-H6R11-AFT, CB650F/R and CBR650F/R; Racing "
                "exhaust system CBR650F/R"
            ),
            _CBR650R_EC: "Racing Line, CB 650 R / CBR 650 R / E-Clutch 2024",
            _ZX6R_0912: "Racing exhaust system, ZX6R / ZX636 2009-2019",
            _ZX6R_19: (
                "Racing exhaust system, ZX6R / ZX636 2009-2019; Racing Line "
                "S-K6R11-RC/1, ZX-6R 2019-2022"
            ),
            _ZX6R_24: "Racing exhaust system, ZX-6R / ZX636 2024",
        },
        "unverified": {},
        "removed": {
            _CBR600_0712: "Evolution Line only",
            _CBR600_1320: "Evolution Line only",
            _CBR600_24: "Evolution Line only",
            _GSXR600_11: "slip-ons only",
            _GSXR750_11: "slip-ons only",
            _ZX6R_0304: _NONE,
            _R6_0305: _NONE,
            _ZX7R: _NONE,
            _GSXR750_K5: _NONE,
            _GSXR750_K6: _NONE,
            _GSXR750_85: _NONE,
            _RC30: _NONE,
        },
        "urls": [
            "https://www.mecadata.com/pdf/akrapovic/Akrapovic_Suzuki_GSXR_750_"
            "06-07_4.pdf",
            "https://www.jpcycles.com/product/akrapovic-shorty-exhaust-system-"
            "suzuki-gsxr-600-2008-2010",
            "https://images.motorcycleid.com/akrapovic/items/pdf/s-s6r8-tc-"
            "information.pdf",
            "https://www.vividracing.com/akrapovic-racing-exhaust-system-carbon-"
            "fiber-for-yamaha-20062007-sy6r6tc-p-154145508.html",
            "https://www.revzilla.com/motorcycle/akrapovic-racing-gp-exhaust-"
            "system-yamaha-r6-2008-2018",
            "https://www.oppracing.com/product_display/367219-akrapovic-racing-"
            "line-full-exhaust-system-titanium-s-h6r11-aft/",
            "https://www.revzilla.com/motorcycle/akrapovic-racing-exhaust-system-"
            "honda-cbr650f-r-cb650f-r",
            "https://silverstonemotor.com/en/motorcycle-exhaust-line/16393-"
            "akrapovic-honda-cb-650-r-cbr-650-r-e-clutch-2024-racing-line-"
            "exhault-titanium-not-approved-1810-3199.html",
            "https://www.revzilla.com/motorcycle/akrapovic-racing-exhaust-system-"
            "kawasaki-zx6r-zx636-2009-2019",
            "https://p3tuning-performanceparts.com/products/kawasaki-zx-6r-2019-"
            "2022-s-k6r11-rc-1",
            "https://www.revzilla.com/motorcycle/akrapovic-racing-exhaust-system-"
            "kawasaki-zx-6r-zx636-2024",
            "https://www.revzilla.com/motorcycle/akrapovic-slip-on-exhaust-"
            "suzuki-gsxr-600-gsxr-750-2011-2023",
        ],
    },
    "AK-600-EVO-FS": {
        "kind": "Akrapovič Evolution Line full system",
        "model_name": None,
        "listed": {
            _GSXR600_0607: (
                "Evolution S-S6RFT7 complete exhaust system, GSX-R 600 "
                "2006-2007 (fitting sheet)"
            ),
            _GSXR600_0810: "Evolution exhaust system, GSX-R600/750 2008-2010",
            _R6_0607: "Evolution Line S-Y6RFT6TL/TT, YZF-R6 2006-2007",
            _R6_0816: "Evolution GP exhaust system S-Y6E9-APT, R6 2008-2020",
            _R6_17: "Evolution GP exhaust system S-Y6E9-APT, R6 2008-2020",
            _CBR600_0712: "Evolution exhaust system, CBR600RR 2007-2016",
            _CBR600_1320: (
                "Evolution exhaust system, CBR600RR 2007-2016; Evolution Line "
                "S-H6E5-ACT, CBR 600 RR (13-26)"
            ),
            _CBR600_24: "Evolution Line S-H6E5-ACT, CBR600RR 2024",
            _ZX6R_0912: ("Evolution Line titanium S-K6RFT6T-XT, Ninja ZX-6R 636 09-16"),
        },
        "unverified": {},
        "removed": {
            _CBR650R: "Racing Line only",
            _CBR650R_EC: "Racing Line only",
            _ZX6R_19: "Racing Line only (Evolution S-K6RFT6T-XT ends in 2016)",
            _ZX6R_24: "Racing Line only",
            _GSXR600_11: "slip-ons only",
            _ZX6R_0304: _NONE,
            _R6_0305: _NONE,
        },
        "urls": [
            "https://www.mecadata.com/pdf/akrapovic/Akrapovic_Suzuki_GSXR_750_"
            "06-07_4.pdf",
            "https://www.revzilla.com/motorcycle/akrapovic-evolution-exhaust-"
            "system-suzuki-gsxr-600-gsxr-750-2008-2010",
            "https://www.oppracing.com/product_display/208190-akrapovic-"
            "evolution-line-full-exhaust-system-titanium-s-y6rft6tl-tt/",
            "https://mxlocker.com/product/akrapovic-evolution-line-exhaust-"
            "system/S-Y6E9-APT",
            "https://www.jpcycles.com/product/akrapovic-evolution-exhaust-"
            "system-honda-cbr600rr-2007-2016",
            "https://outletmoto.eu/en/akrapovic-evolution-line-street-full-"
            "exhaust-s-h6e5-act-for-honda-cbr-600-rr-13-26-P230686.htm",
            "https://2wheelshero.com/products/akrapovic-s-h6e5-act-honda-"
            "cbr600rr-2025-exhaust-system-evolution-line-titanium",
            "https://www.hsmotoracing.com/manufacturers/kawasaki-en/250-en-2/"
            "en-2/09-12-en-2/exhausts-en-2-3-4-5-6-7-8-9-10-11-12-13-14-15-16-"
            "17-18-19-20-21-22-23-24-25-26-27-28-29-30-31-32-33-34-35-36-37-38-"
            "39-40-41-42-43-44-45-46-47-48-49-50-51-52-53-54-55-56-57/akrapovic-"
            "exhaust-system-evolution-line-titanium-kawasaki-ninja-zx-6r-636-"
            "09-16.html",
            "https://www.oppracing.com/product_display/207967-akrapovic-"
            "evolution-line-full-exhaust-system-titanium-s-k6rft6t-xt/",
        ],
    },
    "TBR-M2-CBR600": {
        "kind": "Two Brothers Racing full system",
        "model_name": "Full System 600 Supersport (M-2, S1R or Tarmac, by bike)",
        "listed": {
            _GSXR600_0607: "M-2 V.A.L.E. exhaust system, GSX-R600/750 2006-2007",
            _GSXR600_0810: "M-2 full exhaust system, GSX-R600 08-10",
            _GSXR600_11: "M-2 full exhaust system, GSX-R600 11-16",
            _CBR600_0712: "M-2 V.A.L.E. exhaust system, CBR600RR 2007-2012",
            _CBR600_1320: "M2 Silver Series exhaust system, CBR600RR 2013-2026",
            _CBR600_24: "M2 Silver Series exhaust system, CBR600RR 2013-2026",
            _R6_0607: "M-2 V.A.L.E. exhaust system, R6 2006-2007",
            _R6_0816: "M-2 V.A.L.E. exhaust system, R6 2008-2015",
            _R6_17: "S1R full system, R6 2008-2020",
            _ZX6R_0912: "S1R full system, ZX-636R/6RR 2009-2025",
            _ZX6R_19: "S1R full system, ZX-636R/6RR 2009-2025",
            _ZX6R_24: "S1R full system, ZX-636R/6RR 2009-2025",
            _CBR650R: "Tarmac exhaust system, CBR650F / CBR650R / CB650F",
        },
        "unverified": {
            _CBR650R_EC: (
                "the Tarmac listing names the CBR650R with no model years and "
                "not the E-Clutch"
            ),
        },
        "removed": {
            _ZX6R_0304: "only slip-ons found",
            _R6_0305: "only slip-ons found",
        },
        "urls": [
            "https://www.jpcycles.com/product/two-brothers-m-2-vale-exhaust-"
            "system-suzuki-gsxr600-gsxr750-2006-2007",
            "https://www.sportbiketrackgear.com/two-brothers-suzuki-gsx-r600-08-"
            "10-m-2-full-exhaust-system",
            "https://www.sportbiketrackgear.com/two-brothers-suzuki-gsx-r600-11-"
            "16-m-2-full-exhaust-system/",
            "https://www.revzilla.com/motorcycle/two-brothers-m-2-vale-exhaust-"
            "system-honda-cbr600rr-2007-2012",
            "https://www.revzilla.com/motorcycle/two-brothers-m2-silver-series-"
            "exhaust-system-honda-cbr600rr-2013-2017",
            "https://www.jpcycles.com/product/two-brothers-m-2-vale-exhaust-"
            "system-yamaha-r6-2006-2007",
            "https://www.revzilla.com/motorcycle/two-brothers-m-2-vale-exhaust-"
            "system-yamaha-r6-2008-2015",
            "https://www.twobros.com/products/yamaha-r6-2008-2020-s1r-black-"
            "carbon-full-system-part-number-005-4060107-s1b",
            "https://www.twobros.com/products/kawasaki-zx-636r-6rr-s1r-full-"
            "system-2009-2025",
            "https://www.revzilla.com/motorcycle/two-brothers-tarmac-exhaust-"
            "system-honda-cbr650f-cbr650r-cb650f",
        ],
    },
    "LV-R6-SLIP": {
        "kind": "LeoVince slip-on",
        "model_name": (
            "Slip-On 600 Supersport (LV-10, LV Corsa, LV One or GP, by bike)"
        ),
        "listed": {
            _ZX6R_0912: "LV-10 slip-on, Ninja ZX-6R 2009-2012",
            _ZX6R_19: "LV-10 slip-on, Ninja ZX-6R ZX636 2013-2026",
            _ZX6R_24: "LV-10 slip-on, Ninja ZX-6R ZX636 2013-2026",
            _R6_0607: "LV Corsa slip-on, R6 2006-2022",
            _R6_0816: "LV Corsa slip-on, R6 2006-2022",
            _R6_17: "LV Corsa slip-on, R6 2006-2022",
            _CBR600_0712: "LV One 1811-3074, CBR 600 RR ABS 2007-2012",
            _CBR600_1320: "LV One carbon fiber 8791E, CBR 600 RR ABS 2013-2016",
            _CBR600_24: "LV One Evo slip-on, CBR600RR 2024-2026",
            _GSXR600_0607: "GP Style 1811-2782, GSX-R 600 2006-2007",
            _GSXR600_0810: "GP Pro Evo II slip-on, GSX-R600/750 2008-2010",
            _GSXR600_11: "Factory S 8525S (carbon) and 8526S (steel), GSX-R 600 2011-2016",
        },
        "unverified": {},
        "removed": {
            _CBR650R: (
                "LeoVince lists the LV-14 R full system for it and no "
                "slip-on (its LV Pro for the CB650R is a full system too)"
            ),
            _CBR650R_EC: (
                "LeoVince lists the LV-14 R full system for the CBR650R; no slip-on"
            ),
            _ZX6R_0304: _NONE,
            _R6_0305: _NONE,
        },
        "urls": [
            "https://www.cyclegear.com/parts/leovince-lv-10-slip-on-exhaust",
            "https://www.revzilla.com/motorcycle/leovince-lv-corsa-slip-on-"
            "exhaust-yamaha-r6-2006-2022",
            "https://leovince.com/en-us/product/1811-3074-lv-one-honda-cbr-600-"
            "rr-abs-2007-2012",
            "https://leovince.com/ja-jp/product/8791e-lv-one-carbon-fiber-honda-"
            "cbr-600-rr-abs-2013-2016-2",
            "https://www.revzilla.com/motorcycle/leovince-lv-one-evo-slip-on-"
            "exhaust-honda-cbr600rr-2024-2026",
            "https://leovince.com/en-us/product/1811-2782-gp-style-suzuki-gsx-r-"
            "600-2006-2007",
            "https://www.revzilla.com/motorcycle/leo-vince-gp-pro-evo-ii-slip-on-"
            "exhaust-suzuki-gsxr-600-gsxr-750-2008-2010",
            "https://www.revzilla.com/motorcycle/leovince-factory-s-slip-on-"
            "exhaust-kawasaki-zx6r-zx636-2013-2017",
            "https://www.leovince.com/en-us/product/1812-0616-lv-14-r-honda-cbr-"
            "650-r-2019-2025",
            "https://www.leovince.com/en-au/product/14300e-lv-pro-honda-cb-650-r-"
            "neo-sports-cafe-2019-2023-2",
            "https://em-moto.com/en/8525s.html",
            "https://www.centroricambiamato.com/shop/marmitta-leovince-factory-s-inox-carbonio-8526s",
        ],
    },
}

# Section 43: the litre rows (``maker_lines_litre.py``); section 44: the
# generic sport slip-on rows (``maker_lines_slipons.py``); section 45: the
# Yoshimura big-four full systems (``maker_lines_big_fours.py``); section 46:
# Daytona's 150 cc exhaust (``maker_lines_daytona.py``).
MAKER_LINES.update(LITRE_LINES)
MAKER_LINES.update(SLIPON_LINES)
MAKER_LINES.update(BIG_FOUR_LINES)
MAKER_LINES.update(DAYTONA_LINES)


def kept(pn: str) -> list[str]:
    """The bikes the row keeps: listed and unverified."""
    e = MAKER_LINES[pn]
    return sorted({*e["listed"], *e["unverified"]})


def section(pn: str) -> str:
    """The audit section that settled the row (section 42 unless it says)."""
    return MAKER_LINES[pn].get("section", SECTION)


def description(pn: str) -> str:
    e = MAKER_LINES[pn]
    return (
        f"{e['kind']}: the bikes the maker's or a dealer's listings name "
        f"({section(pn)})"
    )


def fit_checks() -> dict[str, dict]:
    """The rows' entries for ``fit_checks.FIT_CHECKS``."""
    out = {}
    for pn, e in MAKER_LINES.items():
        out[pn] = {
            "checked": tuple(sorted(e["listed"])),
            "unverified": tuple(sorted(e["unverified"])),
            "basis": (
                f"{e['kind']}: maker and dealer listings, read twice ({section(pn)})"
            ),
            "unverified_why": "; ".join(
                f"{bike}: {why}" for bike, why in sorted(e["unverified"].items())
            ),
        }
    return out


def _loads(v):
    if not v:
        return {}
    return json.loads(v) if isinstance(v, str) else dict(v)


def fitment_rules(pn: str, rules: dict | None) -> dict | None:
    """The row's family rule narrowed to the bikes it keeps."""
    if not rules or rules.get("tier") != "family":
        return rules
    out = json.loads(json.dumps(rules))
    out.setdefault("match", {})["models"] = kept(pn)
    out["description"] = description(pn)
    return out


def specifications(pn: str, specs: dict, model_name: str) -> dict:
    e = MAKER_LINES[pn]
    out = dict(specs)
    mark = {
        "kind": e["kind"],
        "audit": section(pn),
        "not_listed": sorted(e["removed"]),
    }
    if e["model_name"] and model_name != e["model_name"]:
        # a row renamed twice keeps the name it was catalogued under
        was = (specs.get(KEY) or {}).get("model_name_was")
        mark["model_name_was"] = was or model_name
    elif e["model_name"]:
        mark["model_name_was"] = (specs.get(KEY) or {}).get("model_name_was")
    out[KEY] = {k: v for k, v in mark.items() if v is not None}
    return out


def apply_maker_lines(conn, *, min_id: int = 0, dry_run: bool = False) -> dict:
    """Narrow each row in ``MAKER_LINES`` to the bikes it keeps, and rename
    it for its kind where the entry gives a name.

    Only rows with ``id > min_id`` are touched. Idempotent. Returns
    ``{"changed", "unchanged", "missing"}`` (part numbers).
    """
    changed, unchanged, missing = [], [], []
    for pn, e in MAKER_LINES.items():
        rows = conn.execute(
            "SELECT id, model_name, fitment_rules, fitment_notes, specifications "
            "FROM parts WHERE part_number = ?",
            (pn,),
        ).fetchall()
        if not rows:
            missing.append(pn)
            continue
        for row_id, name, rules_json, notes, specs_json in rows:
            if row_id <= min_id:
                continue
            rules = _loads(rules_json)
            new_rules = fitment_rules(pn, rules)
            new_name = e["model_name"] or name
            new_specs = specifications(pn, _loads(specs_json), name)
            new_notes = description(pn)
            if (new_rules, new_name, new_specs, new_notes) == (
                rules,
                name,
                _loads(specs_json),
                notes,
            ):
                unchanged.append(pn)
                continue
            changed.append(pn)
            if not dry_run:
                conn.execute(
                    "UPDATE parts SET model_name=?, fitment_rules=?, "
                    "fitment_notes=?, specifications=?, "
                    "updated_at=CURRENT_TIMESTAMP WHERE id=?",
                    (
                        new_name,
                        json.dumps(new_rules),
                        new_notes,
                        json.dumps(new_specs),
                        row_id,
                    ),
                )
    if not dry_run:
        conn.commit()
    return {"changed": changed, "unchanged": unchanged, "missing": missing}
