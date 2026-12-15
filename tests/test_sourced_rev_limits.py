"""
test_sourced_rev_limits.py
==========================
Guards for ``motoquant/scraper/sourced_rev_limits.py``, the rev limits read
from manufacturer documents and magazine tests.

* Every entry binds to exactly one catalog bike, so a renamed model cannot
  leave an entry silently orphaned.
* Every entry cites its page, quotes the figure and sits above the bike's
  rated peak-power rpm.
* The production path (``spec_to_bike_config``) really uses the figure,
  and so does the shipped database (a missed reseed fails here).
* The importer's derived factors (singles and twins under 700 cc; road and
  sport bikes from 700 cc; cruisers and tourers from 700 and 1,200 cc) stay
  at the median of the sourced figures of their class.
* A same-platform entry carries the figure of a catalog bike with the same
  engine that has its own source, and is left out of the class medians.
* A sibling entry has its own document but the engine and figure of the
  entry it names, so the class medians count that engine once.
* The three pinned reference bikes are never touched.
"""

from __future__ import annotations

import json
import logging
import re
import sqlite3
import statistics
import warnings
from pathlib import Path

import pytest

from motoquant.scraper.importer import (
    BIG_CRUISER_REDLINE_FACTOR,
    LARGE_4T_REDLINE_FACTOR,
    MID_TWIN_REDLINE_FACTOR,
    SMALL_4T_REDLINE_FACTOR,
    spec_to_bike_config,
)
from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES
from motoquant.scraper.sourced_rev_limits import (
    HELD,
    SOURCED_REV_LIMITS,
    _key,
    sourced_rev_limit_for,
)

warnings.filterwarnings("ignore")
logging.getLogger("motoquant").setLevel(logging.ERROR)

KINDS = {"rev_limiter", "redline", "red_zone", "max_engine_speed", "revs_to"}
EVIDENCE = {"two_sources", "oem_document", "magazine", "same_platform"}
# The pinned reference bikes are presets (``defaults.py``), not catalog
# entries, but no entry may touch the catalog bike of the same generation
# either. ``None`` bars every year of the model; the catalog's YZF-R1 of
# 2007-2008 is the 4C8, its other generations are ordinary bikes.
REFERENCE_BIKES = {
    ("suzuki", "gsx-r1000 k5", None),
    ("yamaha", "yzf-r1", 2007),
    ("suzuki", "hayabusa", None),
}


def _is_reference(mfr: str, model: str, year: int) -> bool:
    return any(
        (mfr.lower(), model.lower()) == (rm, rmodel) and ry in (None, year)
        for rm, rmodel, ry in REFERENCE_BIKES
    )


_CATALOG: dict[tuple, list] = {}
for _s in ALL_KNOWN_BIKES:
    _CATALOG.setdefault(_key(_s.manufacturer, _s.model_name, _s.year_from), []).append(
        _s
    )

_IDS = [
    f"{e['bikes'][0][0]} {e['bikes'][0][1]} {e['bikes'][0][2]}"
    for e in SOURCED_REV_LIMITS
]


def _printed_rpm(quote: str) -> set[int]:
    """Every rpm-sized number in a quote: '9,500', '9 500', '11000', and
    '10.300' where the source prints a dot as the thousands separator."""
    out = set()
    for m in re.finditer(r"\d{1,2}[ ,.]?\d{3}", quote):
        out.add(int(re.sub(r"[ ,.]", "", m.group(0))))
    return out


@pytest.mark.parametrize("entry", SOURCED_REV_LIMITS, ids=_IDS)
def test_entry_binds_to_exactly_one_catalog_bike_per_key(entry):
    for mfr, model, year in entry["bikes"]:
        hits = _CATALOG.get(_key(mfr, model, year), [])
        assert len(hits) == 1, f"{(mfr, model, year)} matches {len(hits)} catalog bikes"
        assert not _is_reference(mfr, model, year)


@pytest.mark.parametrize("entry", SOURCED_REV_LIMITS, ids=_IDS)
def test_entry_is_cited_and_quotes_its_figure(entry):
    assert entry["kind"] in KINDS
    assert entry["evidence"] in EVIDENCE
    assert entry["url"].startswith("https://")
    assert entry["source"]
    assert entry["rpm"] in _printed_rpm(entry["quote"]), entry["quote"]
    if entry["evidence"] == "two_sources":
        assert entry["second_url"].startswith("https://")
        assert entry["rpm"] in _printed_rpm(entry["second_quote"])


_SAME_PLATFORM = [e for e in SOURCED_REV_LIMITS if e["evidence"] == "same_platform"]


@pytest.mark.parametrize(
    "entry", _SAME_PLATFORM, ids=[f"{e['bikes'][0][1]}" for e in _SAME_PLATFORM]
)
def test_same_platform_entry_carries_a_sourced_sibling_figure(entry):
    """A bike whose own document could not be read may take the printed
    figure of a catalog bike with the same engine, labelled so: the sibling
    has its own (not same-platform) entry at the same rpm, the same maker,
    bore, stroke and cylinder count, and a rated power within 2 %."""
    donor_key = _key(*entry["platform_of"])
    (donor,) = _CATALOG[donor_key]
    donor_entry = next(
        e for e in SOURCED_REV_LIMITS if any(_key(*b) == donor_key for b in e["bikes"])
    )
    assert donor_entry["evidence"] != "same_platform"
    assert donor_entry["rpm"] == entry["rpm"]
    for mfr, model, year in entry["bikes"]:
        (spec,) = _CATALOG[_key(mfr, model, year)]
        assert spec.manufacturer == donor.manufacturer
        assert spec.cylinders == donor.cylinders
        assert spec.bore_mm and spec.bore_mm == donor.bore_mm
        assert spec.stroke_mm and spec.stroke_mm == donor.stroke_mm
        assert spec.peak_power_hp == pytest.approx(donor.peak_power_hp, rel=0.02)


_SIBLINGS = [e for e in SOURCED_REV_LIMITS if "sibling_of" in e]


@pytest.mark.parametrize(
    "entry", _SIBLINGS, ids=[f"{e['bikes'][0][1]}" for e in _SIBLINGS]
)
def test_sibling_entry_shares_the_engine_and_figure_it_names(entry):
    """An entry with its own document that names a ``sibling_of`` is the
    same engine at the same printed figure as that entry, which is itself
    an independent entry: the class median counts the engine once, not once
    per model the maker builds around it."""
    assert entry["evidence"] in ("two_sources", "oem_document", "magazine")
    donor_key = _key(*entry["sibling_of"])
    (donor,) = _CATALOG[donor_key]
    donor_entry = next(
        e for e in SOURCED_REV_LIMITS if any(_key(*b) == donor_key for b in e["bikes"])
    )
    assert donor_entry is not entry
    assert (
        "sibling_of" not in donor_entry and donor_entry["evidence"] != "same_platform"
    )
    assert donor_entry["rpm"] == entry["rpm"]
    for mfr, model, year in entry["bikes"]:
        (spec,) = _CATALOG[_key(mfr, model, year)]
        assert spec.manufacturer == donor.manufacturer
        assert spec.cylinders == donor.cylinders
        assert spec.bore_mm and spec.bore_mm == donor.bore_mm
        assert spec.stroke_mm and spec.stroke_mm == donor.stroke_mm


@pytest.mark.parametrize("entry", SOURCED_REV_LIMITS, ids=_IDS)
def test_rev_limit_sits_above_rated_peak_power(entry):
    for mfr, model, year in entry["bikes"]:
        (spec,) = _CATALOG[_key(mfr, model, year)]
        assert spec.peak_power_rpm, "a bike without a rated peak rpm needs no entry"
        ratio = entry["rpm"] / spec.peak_power_rpm
        assert 1.0 < ratio <= 1.40, (spec.model_name, ratio)


@pytest.mark.parametrize("entry", SOURCED_REV_LIMITS, ids=_IDS)
def test_the_importer_uses_the_sourced_rev_limit(entry):
    for mfr, model, year in entry["bikes"]:
        (spec,) = _CATALOG[_key(mfr, model, year)]
        assert sourced_rev_limit_for(mfr, model, year) == entry["rpm"]
        cfg = spec_to_bike_config(spec)
        assert cfg.engine.redline_rpm == entry["rpm"]
        curve = cfg.engine.dyno_curve
        if curve.is_at_wheel:
            # A measured wheel-dyno curve ends where the dyno run stopped,
            # which may be short of the limit (reports/rev_limits_big_bikes_
            # 2026_12.md); it must not run past it.
            assert curve.rpm[-1] <= entry["rpm"] * 1.02
        else:
            assert curve.rpm[-1] == pytest.approx(entry["rpm"], rel=0.02)


def test_held_figures_are_not_applied_and_say_why():
    for row in HELD:
        assert row["why"] and row["found"]
        assert sourced_rev_limit_for(*row["bike"]) is None


def test_lookup_is_exact_not_a_substring():
    assert sourced_rev_limit_for("Harley-Davidson", "V-Rod", 2002) is None
    assert sourced_rev_limit_for("Harley-Davidson", "VRSCA V-Rod", 2003) is None
    assert sourced_rev_limit_for(" harley-davidson ", "vrsca v-rod", 2002) == 9000


DB = Path(__file__).resolve().parents[1] / "motoquant.db"


def _db_redline(conn, spec) -> list:
    """Redline of the current stock config of this catalog bike in the
    database. The database names a bike after its catalog model with the
    year range appended, unless the catalog name already carries it."""
    names = {
        spec.model_name,
        f"{spec.model_name} ({spec.year_from})",
        f"{spec.model_name} ({spec.year_from}-{spec.year_to})",
    }
    rows = conn.execute(
        "SELECT b.model_name, c.engine_params FROM bike_configs c "
        "JOIN bike_models b ON b.id = c.bike_model_id "
        "JOIN manufacturers m ON m.id = b.manufacturer_id "
        "WHERE m.name = ? AND b.year_from = ? "
        "AND c.config_name = 'stock' AND c.is_current = 1",
        (spec.manufacturer, spec.year_from),
    ).fetchall()
    return [json.loads(e)["redline_rpm"] for name, e in rows if name in names]


@pytest.mark.parametrize("entry", SOURCED_REV_LIMITS, ids=_IDS)
def test_the_shipped_database_carries_the_sourced_rev_limit(entry):
    """A sourced limit must win in motoquant.db too, not only in the
    importer: the site and the API read the database, so an entry added
    without ``make reseed`` would leave the derived redline live there."""
    if not DB.exists():
        pytest.skip("no motoquant.db")
    conn = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    try:
        for mfr, model, year in entry["bikes"]:
            (spec,) = _CATALOG[_key(mfr, model, year)]
            found = _db_redline(conn, spec)
            assert len(found) == 1, (model, year, found)
            assert found[0] == entry["rpm"], (model, year, found[0], entry["rpm"])
    finally:
        conn.close()


_CRUISER = ("cruiser", "touring", "muscle")


def _class_ratios(lo_cc: float, hi_cc: float, kind: str = "small") -> list[float]:
    """Sourced limit / rated peak-power rpm of each entry whose bike is a
    four-stroke of ``lo_cc`` <= cc < ``hi_cc`` in the importer's class:
    ``small`` singles and twins, ``road`` any layout outside the cruiser,
    touring and muscle categories, ``cruiser`` those categories. One figure
    per entry (entries that bind sibling bikes count once); same-platform
    entries repeat a sibling's figure and sibling entries repeat its engine
    and figure, so both are left out."""
    out = []
    for entry in SOURCED_REV_LIMITS:
        if entry["evidence"] == "same_platform" or "sibling_of" in entry:
            continue
        (spec,) = _CATALOG[_key(*entry["bikes"][0])]
        cc = spec.displacement_cc or 0
        if spec.stroke_type == 2 or not lo_cc <= cc < hi_cc:
            continue
        if kind == "small" and (spec.cylinders or 4) > 2:
            continue
        if kind == "road" and spec.category in _CRUISER:
            continue
        if kind == "cruiser" and spec.category not in _CRUISER:
            continue
        out.append(entry["rpm"] / spec.peak_power_rpm)
    return out


@pytest.mark.parametrize(
    "lo_cc, hi_cc, kind, factor",
    [
        (0, 500, "small", SMALL_4T_REDLINE_FACTOR),
        (500, 700, "small", MID_TWIN_REDLINE_FACTOR),
        (700, 1e9, "road", LARGE_4T_REDLINE_FACTOR),
        (700, 1200, "cruiser", LARGE_4T_REDLINE_FACTOR),
        (1200, 1e9, "cruiser", BIG_CRUISER_REDLINE_FACTOR),
    ],
)
def test_derived_factor_sits_at_the_median_of_its_sourced_class(
    lo_cc, hi_cc, kind, factor
):
    """The importer derives an unsourced bike's redline as factor x rated
    peak-power rpm. The factor was calibrated (2026-12-15) as the median of
    the sourced figures of its class; it must not drift from them as
    entries are added (re-fit it, then re-run the accuracy sweep)."""
    ratios = _class_ratios(lo_cc, hi_cc, kind)
    assert len(ratios) >= 4, ratios
    assert factor == pytest.approx(statistics.median(ratios), abs=0.03), sorted(
        round(r, 3) for r in ratios
    )
