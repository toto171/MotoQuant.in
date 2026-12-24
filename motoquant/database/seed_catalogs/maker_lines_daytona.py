"""
MotoQuant — Daytona's 150 cc exhaust row fits the bikes Daytona lists (Dec 2026)
================================================================================

Section 46 of the mod audit (``reports/mod_audit_2026_12.md``) applies the
section 42 method (``maker_lines.py``) to ``DAY-TPS-150``, "TPS Full System
SE Asia 150" from "Daytona Thailand". It fitted every four-stroke up to
165 cc on a 428 chain: 55 catalog bikes, from the Hero Splendor Plus and
the Indian Pulsars to the European 125s and the SE Asian 150s.

There is no Daytona exhaust called "TPS": the only Daytona "TPS" is Daytona
Indonesia's throttle position sensor, and no "Daytona Thailand" was found.
Daytona Indonesia (PT Daytona Azia; its exhausts are made in Indonesia
under Daytona Japan's supervision) sells GP Taper exhausts: its current
catalogue lists scooters only (NMAX, Aerox, PCX, Vario, ADV, Beat), and
Yamaha Indonesia has sold GP Taper exhausts as accessories for the R15
(2014 and the 2017 All New R15 VVA), the MT-15, the XSR155 and the WR155,
and Daytona lists one for the Jupiter MX King. So the row stays for the
Yamaha 150s Daytona lists, renamed for the line, and leaves the other 47
bikes. The WR155's is sold as a full exhaust system; the shop titles for
the R15 and MT-15 call theirs a muffler, so whether those include the
header is not established. The row's class does not depend on it: it is in
``exhaust_class.SMALL_EXHAUSTS`` (x1.053, every fitted bike under 50.4 hp)
with its values unchanged.

Each fitted bike was read twice: by the audit and by a fresh reader given
only the maker, the kind and the bikes. A bike stays "listed" where a page
names it with years that overlap the catalog row; it is "unverified" where
the listing names the bike's Indonesian version or market name only (the
Indian MT-15s, the Malaysian Y15ZR and Vietnamese Exciter 150, which are the
Jupiter MX King), gives no years, or could not be opened again.

Removing the row leaves 32 bikes with no exhaust row at all
(``NO_EXHAUST_BIKES``): no maker's exhaust for them is in the catalog yet.
They are a documented gap (``tests/test_catalog_integration.py``) until
real rows are added. ``maker_lines.py`` merges ``DAYTONA_LINES`` into
``MAKER_LINES``.
"""

from __future__ import annotations

SECTION = "mod audit section 46"

# catalog model names
_RTR160_4V = "Apache RTR 160 4V (2018-2024)"
_R15_V4 = "YZF-R15 V4 (2021-2024)"
_MT15_V2 = "MT-15 V2 (2021-2024)"
_FZX = "FZ-X (2021-2024)"
_R15_V1 = "YZF-R15 V1 (2008-2011)"
_R15_V2 = "YZF-R15 V2 (2011-2017)"
_R15_V3 = "YZF-R15 V3 (2017-2021)"
_RS150R = "RS150R (Malaysia) (2017-2026)"
_WINNER_X = "Winner X (Vietnam) (2019-2026)"
_SUPRA_GTR = "Supra GTR 150 (Indonesia) (2019-2024)"
_SONIC = "Sonic 150R (Indonesia) (2015-2022)"
_CB150R = "CB150R StreetFire (Indonesia) (2017-2024)"
_CBR150R = "CBR150R (Indonesia) (2021-2026)"
_Y15ZR = "Y15ZR (Malaysia) (2015-2020)"
_Y15ZR_V2 = "Y15ZR V2 (Malaysia) (2021-2026)"
_EXCITER150 = "Exciter 150 (Vietnam) (2015-2020)"
_EXCITER155 = "Exciter 155 VVA (Vietnam) (2021-2026)"
_N160 = "Pulsar N160 (2023-2024)"
_P150 = "Pulsar P150 (2023-2024)"
_SP160_24 = "SP 160 (2024-2025)"
_NS160 = "Pulsar NS160 (2017-2024)"
_HORNET160 = "CB Hornet 160R (2016-2022)"
_R15M = "YZF-R15M (2021-2024)"
_PULSAR150 = "Pulsar 150 (2009-2023)"
_SHINE = "Shine 125 (2019-2024)"
_GIXXER155 = "Gixxer 155 (2014-2024)"
_SPLENDOR = "Splendor Plus (2020-2026)"
_SP125 = "SP 125 (2019-2026)"
_NS125 = "Pulsar NS125 (2021-2026)"
_CB125R = "CB125R (2018-2026)"
_R125 = "YZF-R125 (2019-2024)"
_RTR160_2V = "Apache RTR 160 2V (2018-2026)"
_UNICORN = "Unicorn (2020-2026)"
_FZS_V3 = "FZ-S FI V3 (2019-2026)"
_N150 = "Pulsar N150 (2022-2026)"
_AVENGER160 = "Avenger Street 160 (2016-2020)"
_RTR165RP = "Apache RTR 165 RP (2021-2022)"
_GIXXER_SF150 = "Gixxer SF 150 (2019-2026)"
_XSR125 = "XSR125 (2021-2026)"
_MT125 = "MT-125 (2020-2026)"
_N125 = "Pulsar N125 (2024-2026)"
_GLAMOUR = "Glamour 125 (2020-2026)"
_RAIDER125 = "Raider 125 (2021-2026)"
_GSXS125 = "GSX-S125 (2017-2026)"
_FREEDOM = "Freedom 125 (2024-2026)"
_XSR155 = "XSR155 (2019-2026)"
_GSXR125 = "GSX-R125 (2017-2026)"
_SVARTPILEN125 = "Svartpilen 125 (2024-2026)"
_PASSION = "Passion XPro 110 (2024-2026)"
_SP160_23 = "SP160 (2023-2026)"
_XTREME125R = "Xtreme 125R (2024-2026)"
_MT15_V1 = "MT-15 V1 (2019-2020)"
_PULSAR125 = "Pulsar 125 Neon (2019-2024)"
_RAIDER_R150 = "Raider R150 Fi (2017-2026)"
_MT15_ID = "MT-15 (Indonesia) (2019-2024)"

# The 55 bikes DAY-TPS-150 fitted before section 46 (four-strokes up to
# 165 cc on a 428 chain), in catalog order.
DAYTONA_BIKES: tuple[str, ...] = (
    _RTR160_4V,
    _R15_V4,
    _MT15_V2,
    _FZX,
    _R15_V1,
    _R15_V2,
    _R15_V3,
    _RS150R,
    _WINNER_X,
    _SUPRA_GTR,
    _SONIC,
    _CB150R,
    _CBR150R,
    _Y15ZR,
    _Y15ZR_V2,
    _EXCITER150,
    _EXCITER155,
    _N160,
    _P150,
    _SP160_24,
    _NS160,
    _HORNET160,
    _R15M,
    _PULSAR150,
    _SHINE,
    _GIXXER155,
    _SPLENDOR,
    _SP125,
    _NS125,
    _CB125R,
    _R125,
    _RTR160_2V,
    _UNICORN,
    _FZS_V3,
    _N150,
    _AVENGER160,
    _RTR165RP,
    _GIXXER_SF150,
    _XSR125,
    _MT125,
    _N125,
    _GLAMOUR,
    _RAIDER125,
    _GSXS125,
    _FREEDOM,
    _XSR155,
    _GSXR125,
    _SVARTPILEN125,
    _PASSION,
    _SP160_23,
    _XTREME125R,
    _MT15_V1,
    _PULSAR125,
    _RAIDER_R150,
    _MT15_ID,
)

# Removed bikes that keep no exhaust row (the Daytona row was their only
# one); catalog manufacturer and model name.
NO_EXHAUST_BIKES: tuple[tuple[str, str], ...] = (
    ("Yamaha", _FZX),
    ("Yamaha", _R15_V1),
    ("Honda", _RS150R),
    ("Honda", _WINNER_X),
    ("Honda", _SUPRA_GTR),
    ("Honda", _SONIC),
    ("Honda", _CB150R),
    ("Honda", _CBR150R),
    ("Yamaha", _Y15ZR_V2),
    ("Bajaj", _P150),
    ("Bajaj", _PULSAR150),
    ("Honda", _SHINE),
    ("Hero", _SPLENDOR),
    ("Honda", _SP125),
    ("Bajaj", _NS125),
    ("Honda", _CB125R),
    ("Yamaha", _R125),
    ("Yamaha", _FZS_V3),
    ("Bajaj", _N150),
    ("Yamaha", _XSR125),
    ("Yamaha", _MT125),
    ("Bajaj", _N125),
    ("Hero", _GLAMOUR),
    ("TVS", _RAIDER125),
    ("Suzuki", _GSXS125),
    ("Bajaj", _FREEDOM),
    ("Suzuki", _GSXR125),
    ("Husqvarna", _SVARTPILEN125),
    ("Hero", _PASSION),
    ("Hero", _XTREME125R),
    ("Bajaj", _PULSAR125),
    ("Suzuki", _RAIDER_R150),
)

_NONE = "neither read found a Daytona exhaust for it"
_INDIA = "neither read found a Daytona exhaust for it (Daytona sells in Indonesia)"
_EUROPE = "neither read found a Daytona exhaust for it (a European 125)"
_HONDA = (
    "neither read found a Daytona exhaust for it; Daytona's exhausts are for "
    "Yamahas and scooters"
)
_SUZUKI = (
    "neither read found a Daytona exhaust for it; 'Daytona' pipes for the "
    "Satria FU in Indonesian shops are a style name on multi-fit pipes"
)
_NEW_GEN = "Daytona's listings name the 2017 All New R15 VVA generation, not this one"
_MX_KING = (
    "Daytona lists a GP Taper exhaust system for the Jupiter MX King, this "
    "bike's Indonesian name; the page could not be opened again and gives no "
    "years"
)
_INDONESIAN_MT15 = (
    "listed for the Indonesian MT-15 (Yamaha Indonesia accessory, 2019); the "
    "Indian MT-15 is not named"
)

DAYTONA_LINES: dict[str, dict] = {
    "DAY-TPS-150": {
        "section": SECTION,
        "kind": "Daytona GP Taper exhaust",
        "model_name": "GP Taper Exhaust 150 (GP Taper, Slash or Short, by bike)",
        "listed": {
            _R15_V2: (
                "GT Taper Competition racing exhaust for the R15 and Vixion, "
                "launched October 2014 (made in Indonesia under Daytona "
                "Japan's supervision); Daytona's own 'GP Taper R15' page"
            ),
            _R15_V3: (
                "GP Taper Exhaust System 4505, Yamaha All New R15 VVA (2017) "
                "(dealer); GP Taper and GP Taper Slash among Yamaha "
                "Indonesia's All New R15 accessories"
            ),
            _MT15_ID: (
                "Daytona GP Taper with DB killer among Yamaha Indonesia's MT-15 "
                "accessories (2019); GP Taper muffler for the MT-15 / R15 VVA "
                "(dealer)"
            ),
            _MT15_V1: (
                "Daytona GP Taper DB Killer among Yamaha Indonesia's official "
                "MT-15 accessories, 2019 (two press lists; the same bike)"
            ),
        },
        "unverified": {
            _MT15_V2: _INDONESIAN_MT15,
            _XSR155: (
                "Daytona GP Taper XSR 155, Yamaha part 90798-C0284 (dealer "
                "pre-order); no years"
            ),
            _Y15ZR: _MX_KING,
            _EXCITER150: _MX_KING,
        },
        "removed": {
            _RTR160_4V: _INDIA,
            _R15_V4: _NEW_GEN,
            _FZX: _INDIA,
            _R15_V1: _INDIA,
            _RS150R: _HONDA,
            _WINNER_X: _HONDA,
            _SUPRA_GTR: _HONDA,
            _SONIC: _HONDA,
            _CB150R: _HONDA,
            _CBR150R: _HONDA,
            _Y15ZR_V2: (
                "Daytona's MX King listing is for the 150; neither read found "
                "one for the 155 VVA generation"
            ),
            _EXCITER155: (
                "Daytona's MX King listing is for the 150; neither read found "
                "one for the 155 VVA generation"
            ),
            _N160: _INDIA,
            _P150: _INDIA,
            _SP160_24: _INDIA,
            _NS160: _INDIA,
            _HORNET160: _INDIA,
            _R15M: _NEW_GEN,
            _PULSAR150: _INDIA,
            _SHINE: _INDIA,
            _GIXXER155: _INDIA,
            _SPLENDOR: _INDIA,
            _SP125: _INDIA,
            _NS125: _INDIA,
            _CB125R: _EUROPE,
            _R125: _EUROPE,
            _RTR160_2V: _INDIA,
            _UNICORN: _INDIA,
            _FZS_V3: _INDIA,
            _N150: _INDIA,
            _AVENGER160: _INDIA,
            _RTR165RP: _INDIA,
            _GIXXER_SF150: _INDIA,
            _XSR125: _EUROPE,
            _MT125: _EUROPE,
            _N125: _INDIA,
            _GLAMOUR: _INDIA,
            _RAIDER125: _INDIA,
            _GSXS125: _EUROPE,
            _FREEDOM: _INDIA,
            _GSXR125: _EUROPE,
            _SVARTPILEN125: _EUROPE,
            _PASSION: _INDIA,
            _SP160_23: _INDIA,
            _XTREME125R: _INDIA,
            _PULSAR125: _INDIA,
            _RAIDER_R150: _SUZUKI,
        },
        "urls": [
            "https://www.daytonaindonesia.com/en/products-detail/gp-taper-exhaust",
            "https://www.daytonaindonesia.com/en/products-detail/tps-sensor",
            "https://iwanbanaran.com/2014/10/15/daytona-perkenalkan-knalpot-"
            "racing-untuk-r15-dan-vixion-series-diklaim-mampu-tingkatkan-power-"
            "hingga-08hp/",
            "https://www.daytonaindonesia.com/product-detail/gp-taper-r15-/118",
            "https://www.monotaro.id/s035259107.html",
            "https://www.gridoto.com/read/221001287/nih-11-aksesori-resmi-obat-"
            "ganteng-all-new-yamaha-r15-harganya-mulai-rp-100-ribuan-bor"
            "?page=all",
            "https://zigwheels.com/news-features/news/yamaha-mt15-accessories-"
            "launched-in-indonesia/33257",
            "https://www.tokopedia.com/find/daytona-gp-taper",
            "https://www.daytonaindonesia.com/product-detail/new-gp-taper-"
            "exhaust-system--mx-king-/202",
            "https://japan.webike.net/products/25937123.html",
            "https://www.webike.id/en/br/daytona-177",
            "https://www.tokopedia.com/find/knalpot-daytona-vixion",
            "https://terasbiker.com/2019/03/12/nih-daftar-20-aksesoris-resmi-yamaha-mt-15-yang-bikin-ganteng-maksimal/",
            "https://www.liputan6.com/otomotif/read/3913813/deretan-obat-ganteng-resmi-untuk-yamaha-mt-15",
        ],
    },
}
