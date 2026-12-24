"""
MotoQuant — exhausts on small bikes and slip-ons on big bikes carry a measured gain (Dec 2026)
===============================================================================================

The catalog's aftermarket exhausts that have no maker dyno table of their own
were written with a fixed +1.2 to +13 hp: a slip-on on a superbike gained as
much as +5 %, a full system on a 100 cc commuter up to +28 %. Published
back-to-back dyno tests (same bike, same dyno, only the exhaust changes, the
ECU map and carburettor left alone, both peaks printed, or one peak and the
printed change) split into two groups by the size of the bike:

* bikes up to 50.4 hp (catalog peak power; the largest one tested is the
  CFMOTO 450SR): eight bikes from 9 to 50 hp, slip-ons and full systems, gain
  +1.2 % to +11.4 %, median +5.3 % (``SMALL_EXHAUST_TESTS``). A small engine's
  stock exhaust is a large part of its restriction (noise and emission rules
  are written per bike, not per horsepower). Without Akrapovič's own tables
  (Ninja 400, CFMOTO 450) the median is +6.1 %.
* slip-ons on bikes from 80 hp (the smallest tested is the 2019 Moto Guzzi V85
  TT; its later years, rated up to 4 hp less, count with it):
  seven bikes from 80 to 188 hp, -2.0 % to +2.6 %, median +0.7 %
  (``LARGE_SLIP_ON_TESTS``). Six are Akrapovič's own tables; the one
  independent test, MOTORRAD's 13 silencers on one R 1200 GS, averages -2.0 %,
  so +0.7 % is if anything high.

No bike between 50.4 and 80 hp was tested, so a row that fits any bike in that
gap keeps its value, and so does every full system for bikes over 80 hp (two
tests only, one of them the maker's). Each test was read twice, the second
time by a reader that had only the url (``scripts/mod_evidence_2026_12.json``,
"exhaust_classes"). The rows each class covers are listed by part number
(``SMALL_EXHAUSTS``, ``LARGE_SLIP_ONS``) so the seed and the data patch agree;
``tests/test_exhaust_class.py`` recomputes them from the catalog's fitment.
A mass change a row carries is kept (no source for it was found).
"""

from __future__ import annotations

from ...parts import power_bands
from .class_gain import apply_class_gain, median_by_bike
from .maker_dyno import MAKER_DYNO

# Catalog peak power (hp) of the largest small bike and the smallest big bike
# that were tested: CFMOTO 450SR (2022-2026) and Moto Guzzi V85 TT (2019-2020).
# Defined with the fitment bands (parts/power_bands.py), which split a
# universal exhaust's row at the same bounds (section 39).
SMALL_MAX_HP: float = power_bands.SMALL_MAX_HP
LARGE_MIN_HP: float = power_bands.LARGE_MIN_HP

SLIP_ON_TYPES = frozenset({"slip_on", "slip-on", "slip_on_race", "slip_on_kit"})


def _maker(part_number: str) -> tuple[str, str, float, float]:
    """One of Akrapovič's tables (product without an ECU map) as a test."""
    e = MAKER_DYNO[part_number]
    return (
        f"{e['fits']}, Akrapovic {e['code']} (maker table)",
        e["fits"],
        e["stock_kw"],
        e["system_kw"],
    )


# (label, bike, before, after): peak power as the page prints it, in the
# page's unit (hp, dk, kW).
SMALL_EXHAUST_TESTS: tuple[tuple[str, str, float, float], ...] = (
    ("Honda Monkey, Akrapovic slip-on", "Honda Monkey", 7.94, 8.67),
    ("Honda Monkey, Akrapovic full system", "Honda Monkey", 7.94, 9.02),
    ("Yamaha YZF-R25, Scorpion RP1GP (dB killer in)", "Yamaha YZF-R25", 26.20, 27.71),
    ("Yamaha YZF-R25, CLD Competition", "Yamaha YZF-R25", 26.20, 27.60),
    ("Yamaha YZF-R25, CLD Monster", "Yamaha YZF-R25", 26.20, 27.08),
    ("Yamaha YZF-R25, AR1", "Yamaha YZF-R25", 26.20, 27.04),
    ("Suzuki Satria F150 FI, Over Racing", "Suzuki Satria F150", 13.0, 14.0),
    ("Kawasaki Ninja RR Mono, CLD", "Kawasaki Ninja RR Mono", 26.0, 28.68),
    ("Kawasaki Ninja RR Mono, Over Racing", "Kawasaki Ninja RR Mono", 26.0, 27.61),
    ("Kawasaki Ninja RR Mono, WRX", "Kawasaki Ninja RR Mono", 26.0, 28.45),
    ("Kawasaki Ninja RR Mono, RX8", "Kawasaki Ninja RR Mono", 26.0, 28.26),
    (
        "Kawasaki D-Tracker 150 (2011), Prospeed TX (dB killer and plug in)",
        "Kawasaki D-Tracker 150",
        9.11,
        9.22,
    ),
    (
        "Kawasaki Ninja ZX-25R, Akrapovic full system",
        "Kawasaki Ninja ZX-25R",
        41.62,
        42.74,
    ),
    _maker("AKR-SO-N400"),
    _maker("AK-CF450-SO-C"),
)

# MOTORRAD 2013: 13 silencers on one R 1200 GS (2010 on), peak power change
# against the stock 79.7 kW as printed (per cent).
MOTORRAD_R1200GS_STOCK_KW = 79.7
MOTORRAD_R1200GS_PCT: tuple[tuple[str, float], ...] = (
    ("AC Schnitzer Stealth", -0.4),
    ("Akrapovic Slip-on", 0.1),
    ("Arrow Race-Tech", -3.4),
    ("BOS GP-2", -2.9),
    ("GPR Furore Nero Italia", -7.8),
    ("Hattech Dark Style", -0.3),
    ("Hurric Short Rac1", -3.2),
    ("Laser Hotcam Dual Sound", -5.4),
    ("SC Project SC-1", 2.0),
    ("Shark Competition DSX-5", -2.5),
    ("SR Racing", 1.5),
    ("Termignoni Slip-on", -3.4),
    ("Zard Slip-on", -0.5),
)

LARGE_SLIP_ON_TESTS: tuple[tuple[str, str, float, float], ...] = (
    _maker("AK-HAYA-SLIP"),
    _maker("AK-VS1050-SLIP-TI"),
    _maker("AK-R12GS-SLIP-TI"),
    _maker("AK-TIGER900-SLIP-TI"),
    _maker("AK-TENERE1200-SLIP-TI"),
    _maker("S-MG8SO1-HFTT"),
) + tuple(
    (
        f"BMW R 1200 GS (2010 on), {name}",
        "BMW R 1200 GS (2010 on)",
        MOTORRAD_R1200GS_STOCK_KW,
        MOTORRAD_R1200GS_STOCK_KW * (1.0 + pct / 100.0),
    )
    for name, pct in MOTORRAD_R1200GS_PCT
)

SMALL_EXHAUST_GAIN: float = median_by_bike(SMALL_EXHAUST_TESTS)
LARGE_SLIP_ON_GAIN: float = median_by_bike(LARGE_SLIP_ON_TESTS)

SMALL_POWER_SOURCE = (
    "median over 8 bikes up to 50 hp of back-to-back exhaust dyno tests "
    "(mod audit Dec 2026)"
)
LARGE_SLIP_ON_POWER_SOURCE = (
    "median over 7 bikes from 80 hp of back-to-back slip-on dyno tests "
    "(mod audit Dec 2026)"
)

# Exhaust rows (exclusive slot 'exhaust', no maker table, not a two-stroke
# expansion chamber) whose fitting bikes all lie at or under SMALL_MAX_HP.
# AKR-SO-AEROX, AKR-RE650-SLP (section 27), AKR-CB350-FULL (section 28),
# FMF-502C-SLIP (section 29) and SC-SC1R-KTM (section 31) left with their
# rows: no such product is sold. AU-250-RACE and FMF-300-FULL left with
# theirs in section 41 (their makers sell the kind for almost none of the
# bikes the rows fit). RB-SHORTY-IN left with its row in section 49 and
# came back in section 51 (unverified, unverified_parts.py), as did four of
# the five Indian rows section 50 removed; RRP-EX-R15V4-SLP stays out.
# HPC-HYDRO-RE350 left with its row in section 53 (HP Corse sells no Royal
# Enfield 350 exhaust).
SMALL_EXHAUSTS: frozenset[str] = frozenset(
    {
        "AR-RE650-FS",
        "RB-SHORTY-IN",
        "AKR-SO-KTM390",
        "DAY-TPS-150",
        "YOSHI-TRC-ZX25R",
        "AR-GP1R-CBR250",
        "ZRD-CONICAL-RE",
        "VH-ELIM-X440",
        "SS-GN-RE650-V2",
        "GPR-EVO4-HIM",
        "TBR-S1R-R3",
        # RRP-EX-R15V4-SLP removed in section 50 (phantom_parts.py)
        "KH-EX-NS200-FULL",
        "TFC-APACHE310-FULL",
        "TSL-CB300R-SLP",
        "YOSH-19450BP520",
        "DYS-XTREME160-FULL",
        # the band rows of FMF's and SuperTrapp's universal slip-ons for bikes
        # up to 50.4 hp (section 39, universal_exhausts.py)
        "FMF-PC4-SM",
        "ST-SLIP-U-S",
        # real slip-ons for the three small twins whose only exhaust row was
        # Austin's 250 cc phantom (section 41, small_twin_exhausts.py)
        "LV-15205BU",
        "YOSH-14360BJ520",
        "TBR-005-2160405V-S",
        # real exhausts for the small singles whose only exhaust row was
        # Daytona's "TPS" phantom (section 48, small_single_exhausts.py)
        "MIVV-Y067LXBP",
        "MIVV-Y075L2SC",
        "MIVV-S055LXBP",
        "MIVV-H077L2P",
        "GPR-HU59M3INOX",
        # and for the three the Red Baron phantom was the only exhaust of
        # (section 49)
        "LV-14124E",
        "LV-15212U",
        "RRP-LUNA-AEROX155",
        # Zard's own slip-ons for the Meteor 350 and HNTR 350 (section 53)
        "ZRD-ZRE010S10SSRB",
        "ZRD-ZRE004S10SSRB",
    }
)

# Slip-on rows (same filter) whose fitting bikes all lie at or over LARGE_MIN_HP.
# TOCE-ROCKET3-SLIP and COBRA-SCOUT-SLIP left with their rows (section 29),
# ASH-RACE-1K and YOSH-R77-600 with theirs (section 41).
# The last six were catalogued as full systems; their makers sell slip-ons
# for those bikes (sections 30 and 31, exhaust_identity.py).
LARGE_SLIP_ONS: frozenset[str] = frozenset(
    {
        "AK-SLIP-TI-S",
        "TBR-M1-SS",
        "LV-10-TI-S",
        "AR-SLIP-1K-TI",
        "TBR-M2-1K-SO",
        "LV-1K-SLIP",
        "AR-GSXR-PR",
        "LV-R6-SLIP",
        "YO-V4-R77",
        "HPC-TIGER900-SLIP",
        "SCP-AFTATWIN-SLIP",
        "HPC-1290SAR-SLIP",
        "TBR-REBEL1100-M2",
        "SS-FTR1200-SLIP",
        "TBR-HAYABUSA-SLP",
        "HPC-M1KRR-SLP",
        "REM-R1250GS-SLP",
        "SAS-LRST-SLP",
        "SCP-T25A-102C",
        "SCP-T25-D38",
        "ZTPH502SSR",
        "SCP-SC1R-MV-B3",
        "SCP-M09-T68C",
        "MISTRAL-V85TT-E5",
        "LV-14444E",
        "SCP-M02-38C",
        "SCP-CRM-NORDEN-FS",
        "SCP-CRT-1290SAR-FS",
        "REM-R1200GS-FS",
        "AGO-V85TT-FS",
        "VH-REBEL1100-HO",
        "SCP-R1-FULL",
        # SuperTrapp's universal silencer, its band row for bikes from 80 hp
        # (section 39, universal_exhausts.py)
        "ST-SLIP-U",
    }
)


def _in_class(part_numbers: frozenset[str]):
    def is_member(part: dict) -> bool:
        from ...analysis.roi import exclusive_slot

        return (
            part.get("part_number") in part_numbers
            and exclusive_slot(part) == "exhaust"
        )

    return is_member


def apply_exhaust_class_gain(conn, *, min_id: int = 0, dry_run: bool = False) -> dict:
    """Write the class gains to the small-bike exhausts and big-bike slip-ons.

    Only rows with ``id > min_id`` are touched. Idempotent. Returns
    ``{"small": {"changed", "unchanged"}, "large_slip_on": {...}}`` (part ids).
    """
    return {
        "small": apply_class_gain(
            conn,
            is_member=_in_class(SMALL_EXHAUSTS),
            gain=SMALL_EXHAUST_GAIN,
            power_source=SMALL_POWER_SOURCE,
            min_id=min_id,
            dry_run=dry_run,
        ),
        "large_slip_on": apply_class_gain(
            conn,
            is_member=_in_class(LARGE_SLIP_ONS),
            gain=LARGE_SLIP_ON_GAIN,
            power_source=LARGE_SLIP_ON_POWER_SOURCE,
            min_id=min_id,
            dry_run=dry_run,
        ),
    }
