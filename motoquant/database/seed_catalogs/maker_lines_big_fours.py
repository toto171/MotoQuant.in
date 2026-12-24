"""
MotoQuant — Yoshimura full-system rows for the big fours fit the bikes it lists (Dec 2026)
=========================================================================================

Section 45 of the mod audit (``reports/mod_audit_2026_12.md``) applies the
section 42 method (``maker_lines.py``) to Yoshimura's two full-system rows
for inline fours over 1,150 cc:

* **YO-1200-ALPHA** ("1200cc Alpha Full Ti") fitted every inline four of
  1,150-1,350 cc: 12 bikes, from the 1985 VMAX 1200 to the 2026 Norton
  V4SV. Yoshimura sells an Alpha T Works full system, but for litre
  superbikes (the July 2026 scrape's RevZilla page), not for these bikes.
* **YO-HAYA-R77-TI** ("R-77 Hayabusa Full Titanium") fits the four
  Hayabusa rows.

Each fitted bike was read twice: by the audit (Yoshimura R&D's and
Yoshimura Japan's pages, dealer listings, current or closeout) and by a fresh
reader given only the maker, the kind and the bikes. A bike stays where a
page names it with years that overlap the catalog row; it is "unverified"
where the page names the bike's years but not its edition (the 2024
Hayabusa 25th Anniversary); it goes where neither read found a Yoshimura
full system for it. Yoshimura sells full systems for every Hayabusa
generation (RS-3, R55, Tri-Oval Cyclone, R-77, AT2, HEPTA FORCE) and for
the ZRX1200R (Titanium Cyclone), and slip-ons only for the FJR1300,
Bandit 1250, B-King and ZX-12R; neither read found any Yoshimura exhaust for
the K1300S, V4SV or VMAX 1200.

As in section 44, a bike also leaves a row where another maker-line row
already stands for the same maker's part on it: Yoshimura's Hayabusa full
system is ``YO-HAYA-R77-TI``, so ``YO-1200-ALPHA`` keeps the ZRX1200R only.
Both rows are renamed for the lines they stand for, and keep their class
(``full_systems.FULL_I4_SYSTEMS``, x1.066) and values. ``maker_lines.py``
merges ``BIG_FOUR_LINES`` into ``MAKER_LINES``.
"""

from __future__ import annotations

SECTION = "mod audit section 45"

# catalog model names
_BUSA_1 = "Hayabusa GSX1300R Gen1"
_BUSA_08 = "Hayabusa (2008-2012)"
_BUSA_21 = "Hayabusa (2021-2024)"
_BUSA_25 = "Hayabusa 25th Anniversary (2024)"
_FJR_13 = "FJR1300 (2013-2015)"
_FJR_16 = "FJR1300 (2016-2022)"
_BANDIT = "GSF1250 Bandit (2007-2016)"
_BKING = "B-King (2008-2012)"
_K1300S = "K1300S (2008-2016)"
_V4SV = "V4SV (2022-2026)"
_ZX12R = "Ninja ZX-12R (2000-2006)"
_VMAX = "VMAX 1200 (1985-2007)"
_ZRX = "ZRX1200R (2001-2008)"

# The 12 bikes YO-1200-ALPHA fitted before section 45 (I4, 1,150-1,350 cc);
# the first four are the bikes YO-HAYA-R77-TI fits.
BIG_FOUR_BIKES: tuple[str, ...] = (
    _BUSA_1,
    _BUSA_08,
    _BUSA_21,
    _BUSA_25,
    _FJR_13,
    _FJR_16,
    _BANDIT,
    _BKING,
    _K1300S,
    _V4SV,
    _ZX12R,
    _VMAX,
    _ZRX,
)
HAYABUSAS: tuple[str, ...] = BIG_FOUR_BIKES[:4]

_NONE = "neither read found a Yoshimura exhaust for it"
_BUSA_ROW = "Yoshimura's full system for it is row YO-HAYA-R77-TI (section 45)"

BIG_FOUR_LINES: dict[str, dict] = {
    "YO-HAYA-R77-TI": {
        "section": SECTION,
        "kind": "Yoshimura full system",
        "model_name": (
            "Full System Hayabusa (RS-3, R55, Tri-Oval Cyclone, R-77, AT2 or "
            "HEPTA FORCE, by generation)"
        ),
        "listed": {
            _BUSA_1: (
                "RS-3 full exhaust system YOSHIMURA438-2, GSX1300R Hayabusa "
                "1999-2007 (dealer, closeout)"
            ),
            _BUSA_08: (
                "R55 race full system, Hayabusa 2008-2021; Tri-Oval titanium "
                "Cyclone full system 110-509-8980, GSX1300R Hayabusa 2008-2017"
            ),
            _BUSA_21: (
                "R-77 dual race full system, Hayabusa 2022-2024; AT2 stainless "
                "full exhaust 11211AP520; HEPTA FORCE full exhaust "
                "110-592-A0xx0, Hayabusa 2021 on (instruction sheet)"
            ),
            _BUSA_25: (
                "AT2 stainless full exhaust 11211AP520, Hayabusa 25th "
                "Anniversary Edition 2024"
            ),
        },
        "unverified": {},
        "removed": {},
        "urls": [
            "https://nicecycle.com/Suzuki-GSX1300R-Hayabusa-Yoshimura-Exhaust-p/"
            "yoshimura438-2.htm",
            "https://www.revzilla.com/motorcycle/yoshimura-r55-race-exhaust-"
            "system-suzuki-hayabusa-2008-2015",
            "https://www.cyclegear.com/parts/yoshimura-r55-race-exhaust-system-"
            "suzuki-hayabusa-2008-2015",
            "https://webike.id/en/sd/2094681",
            "https://www.revzilla.com/motorcycle/yoshimura-r77-dual-race-"
            "exhaust-system-suzuki-hayabusa-2022",
            "https://yoshimura-rd.com/products/hayabusa-at2-stainless-full-"
            "exhaust-w-stainless-muffler-11211ap520",
            "https://www.yoshimura-jp.com/wp/wp-content/uploads/2025/06/"
            "110-592-A0xx0-Hayabusa21-フルエキHEPTA-FORCE-取扱説明書-1.pdf",
            "https://www.cyclegear.com/parts/yoshimura-at2-race-exhaust-system-suzuki-hayabusa-2022",
        ],
    },
    "YO-1200-ALPHA": {
        "section": SECTION,
        "kind": "Yoshimura full system",
        "model_name": "Full System 1200 (Titanium Cyclone or R-77S Cyclone, by bike)",
        "listed": {
            _ZRX: (
                "Full System Titanium Cyclone (JMCA), ZRX1200R (-08) / "
                "ZRX1200S (-04) / ZRX1200 DAEG (09-); Yoshimura Japan lists two "
                "full-exhaust types (Titanium Cyclone LEPTOS, R-77S Titanium "
                "Cyclone LEPTOS) for the ZRX1200S/R/DAEG"
            ),
        },
        "unverified": {},
        "removed": {
            _BUSA_1: _BUSA_ROW,
            _BUSA_08: _BUSA_ROW,
            _BUSA_21: _BUSA_ROW,
            _BUSA_25: _BUSA_ROW,
            _FJR_13: "Yoshimura lists the R-77 slip-on only (FJR1300A 2013-2022)",
            _FJR_16: "Yoshimura lists the R-77 slip-on only (FJR1300A 2013-2022)",
            _BANDIT: (
                "Yoshimura lists slip-ons only (R-77, TRS, RS-3, HEPTA FORCE) "
                "for the Bandit 1250 / GSX1250FA"
            ),
            _BKING: "Yoshimura lists slip-ons only (TRC, Oval) for the B-King",
            _K1300S: _NONE,
            _V4SV: _NONE,
            _ZX12R: "Yoshimura lists the RS-3 bolt-on silencer only (2000-2005)",
            _VMAX: _NONE,
        },
        "urls": [
            "https://shop.yoshimura-jp.com/en/product/syousai.php?id=17382",
            "https://blog.yoshimura-jp.com/yoshimura_blog/2016/01/"
            "zrx1200rsdaeg-d497.html",
            "https://www.yoshimura-rd.com/products/yamaha-fjr1300a-exhaust-"
            "system-13150e0220",
            "https://www.jpcycles.com/product/yoshimura-r77-signature-slip-on-"
            "exhaust-yamaha-fjr1300-2013-2017",
            "https://cycletreads.co.nz/products/suzuki-gsf1250-bandit-2007-"
            "2010-2016-gsx1250fa-2011-2016-yoshimura",
            "https://www.revzilla.com/motorcycle/yoshimura-trs-race-slip-on-"
            "exhaust-suzuki-bandit-gsx1250f-gsf1250s",
            "https://www.yoshimura-jp.com/product/n-116715?lang=en",
            "https://www.yoshimura-jp.com/discontinued-products?lang=en",
            "https://www.yoshimura-jp.com/wp/wp-content/uploads/2024/05/"
            "1A0-157-5Gx1.pdf",
            "https://autoevolution.com/news/suzuki-b-king-gets-new-aftermarket-"
            "exhausts-7642.html",
            "https://www.easyr.com.au/zx12r-00-05-rs3-bo-w-ss",
            "https://firestormmotorcycles.com.au/kawasaki-zx-12r-2000-05-"
            "street-rs-3-ss-bo-al-yoshi~509666",
            "https://yoshimura-jp.com/product?cc=kawasaki-over750&maker="
            "kawasaki&model=ninja-zx-12r",
            "https://www.revzilla.com/motorcycle/yoshimura-alpha-t-works-race-"
            "exhaust-system",
        ],
    },
}
