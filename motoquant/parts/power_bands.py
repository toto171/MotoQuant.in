"""
MotoQuant — the power bands of the measured exhaust classes (Dec 2026)
=====================================================================

Back-to-back exhaust dyno tests split by the size of the bike
(``database/seed_catalogs/exhaust_class.py``): exhausts on bikes up to
50.4 hp gain a median +5.3 %, slip-ons on bikes from 80 hp +0.7 %, and no
bike in between was tested. A universal exhaust sold for bikes on both sides
of a bound therefore cannot carry one factor for every bike it fits. Its
catalog row is split into one row per band, each fitting only the bikes of
its band (fitment key ``power_band``), so a bike sees the row that carries
its own band's gain (mod audit section 39).

A bike's band follows its catalog peak power (``bike_models.peak_power_hp``),
the same figure the class bounds were read from: the largest small bike
tested is the CFMOTO 450SR (50.4 hp), the smallest big one the Moto Guzzi
V85 TT (79.1 hp: Moto Guzzi's 59 kW; it carried the 80 CV figure as hp until
the 2026-12-16 adventure audit). The Tuareg 660, re-rated the same day to
Aprilia's 59 kW, sits at the bound, in the large band as it was at 80; no
other bike rates between 79.1 and 80 hp. Both bounds belong to their tested
class.
"""

from __future__ import annotations

SMALL_MAX_HP: float = 50.4
LARGE_MIN_HP: float = 79.1

SMALL = "small"
BETWEEN = "between"
LARGE = "large"
BANDS: tuple[str, ...] = (SMALL, BETWEEN, LARGE)


def power_band(peak_power_hp: float | None) -> str | None:
    """The band of a bike with this catalog peak power (None when unknown)."""
    if peak_power_hp is None:
        return None
    try:
        hp = float(peak_power_hp)
    except (TypeError, ValueError):
        return None
    if hp <= 0:
        return None
    if hp <= SMALL_MAX_HP:
        return SMALL
    if hp >= LARGE_MIN_HP:
        return LARGE
    return BETWEEN
