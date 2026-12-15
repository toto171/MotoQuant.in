"""
test_sourced_gearing.py
=======================
Guards for ``motoquant/scraper/sourced_gearing.py``, the table of gearing read
from manufacturer documents.

* Every entry binds to real catalog bikes, so a renamed model cannot leave an
  entry silently orphaned.
* Every entry is physically sane and cites its document.
* The production path (``spec_to_bike_config``) really uses the sourced
  figures, overriding the spec's own cassette and the lookup tables.
* The three pinned reference bikes are never touched.
"""

from __future__ import annotations

import logging
import warnings

import pytest

from motoquant.scraper.importer import spec_to_bike_config
from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES
from motoquant.scraper.sourced_gearing import (
    SOURCED_GEARING,
    _key,
    sourced_gearing_for,
)

warnings.filterwarnings("ignore")
logging.getLogger("motoquant").setLevel(logging.ERROR)

EVIDENCE = {"two_sources", "oem_document", "other_market"}

_CATALOG = {}
for _s in ALL_KNOWN_BIKES:
    _CATALOG.setdefault(_key(_s.manufacturer, _s.model_name, _s.year_from), []).append(
        _s
    )


def _final(entry: dict) -> float:
    """Final reduction: the printed shaft ratio, else rear/front teeth."""
    if entry["front"] == 0:
        return entry["final_ratio"]
    return entry["rear"] / entry["front"]


_ENTRY_IDS = [
    f"{e['bikes'][0][0]} {e['bikes'][0][1]} {e['bikes'][0][2]}" for e in SOURCED_GEARING
]


@pytest.mark.parametrize("entry", SOURCED_GEARING, ids=_ENTRY_IDS)
def test_entry_binds_to_exactly_one_catalog_bike_per_key(entry):
    for mfr, model, year in entry["bikes"]:
        hits = _CATALOG.get(_key(mfr, model, year), [])
        assert len(hits) == 1, f"{(mfr, model, year)} matches {len(hits)} catalog bikes"


@pytest.mark.parametrize("entry", SOURCED_GEARING, ids=_ENTRY_IDS)
def test_entry_is_physically_sane_and_cited(entry):
    ratios = entry["ratios"]
    assert 4 <= len(ratios) <= 7
    assert all(a > b for a, b in zip(ratios, ratios[1:])), "ratios must descend"
    assert 1.4 <= ratios[0] <= 4.5
    assert 0.6 <= ratios[-1] <= 1.6
    assert 1.0 <= entry["primary"] <= 4.5
    if entry["front"] == 0:
        # Shaft drive, or a belt or chain whose teeth are not printed (Indian
        # Challenger, Hero Xpulse 210): no teeth, the document's final
        # reduction instead.
        # Moto Guzzi's single bevel stage after a near-direct primary
        # reaches 4.125 (V85 TT 8/33).
        assert entry["rear"] == 0
        assert 2.0 <= entry["final_ratio"] <= 4.5
    elif entry.get("drive") == "belt":
        # Toothed-belt pulleys carry far more teeth than chain sprockets
        # (Harley-Davidson 32/66, Buell 27/70).
        assert 20 <= entry["front"] <= 40
        assert 50 <= entry["rear"] <= 80
    else:
        assert entry.get("drive", "chain") == "chain"
        assert 10 <= entry["front"] <= 25
        assert 30 <= entry["rear"] <= 60
    # Overall reduction in top gear: every road bike sits between ~2.7
    # (Yamaha MT-01, a 1670 cc twin revving to 5,500: 1.479 x 0.800 x 2.294
    # per its owner's manual) and ~11 (100 cc commuter).
    top = entry["primary"] * ratios[-1] * _final(entry)
    assert 2.5 <= top <= 11.5, f"top-gear overall reduction {top:.2f}"
    assert entry["source"].strip()
    assert entry["evidence"] in EVIDENCE


@pytest.mark.parametrize("entry", SOURCED_GEARING, ids=_ENTRY_IDS)
def test_gear_count_matches_catalog(entry):
    for key in entry["bikes"]:
        spec = _CATALOG[_key(*key)][0]
        if spec.gears:
            assert spec.gears == len(entry["ratios"]), (
                f"{key}: catalog says {spec.gears} gears, document {len(entry['ratios'])}"
            )


def test_production_path_uses_sourced_gearing():
    """Every bike in the table resolves to exactly the documented drivetrain."""
    n = 0
    for entry in SOURCED_GEARING:
        for key in entry["bikes"]:
            spec = _CATALOG[_key(*key)][0]
            dt = spec_to_bike_config(spec).drivetrain
            assert dt.gear_ratios == pytest.approx(entry["ratios"], abs=1e-12)
            assert dt.primary_ratio == pytest.approx(entry["primary"], abs=1e-12)
            assert (dt.front_sprocket, dt.rear_sprocket) == (
                entry["front"],
                entry["rear"],
            )
            assert dt.final_drive_ratio == pytest.approx(_final(entry), abs=1e-12)
            # The drive type the physics sees (efficiency, chain slack) must
            # agree with the document: a belt entry must not run as a chain.
            # 0/0 teeth means shaft unless the entry says belt (a belt whose
            # pulley teeth the document does not print, Indian Challenger).
            default = "shaft" if entry["front"] == 0 else "chain"
            expected = entry.get("drive", default)
            assert dt.drive_type == expected, f"{key}: {dt.drive_type} != {expected}"
            n += 1
    assert n == sum(len(e["bikes"]) for e in SOURCED_GEARING)


def test_lookup_is_exact_not_substring():
    """'Duke 390' must not match 'Duke 390 SE' or another year's row."""
    assert sourced_gearing_for("KTM", "Duke 390", 2017) is not None
    assert sourced_gearing_for("KTM", "Duke 390 X", 2017) is None
    assert sourced_gearing_for("KTM", "Duke 390", 1999) is None
    assert sourced_gearing_for(" ktm ", "duke 390 ", 2017) is not None


def test_reference_bikes_are_not_in_the_table():
    """The pinned K5 / R1 4C8 / Hayabusa Gen1 configs come from defaults.py;
    the table must never carry a catalog twin of them (ADR-0002)."""
    for entry in SOURCED_GEARING:
        for mfr, model, year in entry["bikes"]:
            m = model.lower()
            assert not (mfr == "Suzuki" and "gsx-r 1000" in m and year in (2005, 2006))
            assert not (mfr == "Yamaha" and m == "yzf-r1" and year == 2007)
            assert not (mfr == "Suzuki" and "hayabusa" in m and year == 1999)
