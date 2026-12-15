"""
test_sourced_rev_limits.py
==========================
Guards for ``motoquant/scraper/sourced_rev_limits.py``, the rev limits read
from manufacturer documents and magazine tests.

* Every entry binds to exactly one catalog bike, so a renamed model cannot
  leave an entry silently orphaned.
* Every entry cites its page, quotes the figure and sits above the bike's
  rated peak-power rpm.
* The production path (``spec_to_bike_config``) really uses the figure.
* The three pinned reference bikes are never touched.
"""

from __future__ import annotations

import logging
import re
import warnings

import pytest

from motoquant.scraper.importer import spec_to_bike_config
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
EVIDENCE = {"two_sources", "oem_document", "magazine"}
REFERENCE_BIKES = {
    ("suzuki", "gsx-r1000 k5"),
    ("yamaha", "yzf-r1"),
    ("suzuki", "hayabusa"),
}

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
        assert (mfr.lower(), model.lower()) not in REFERENCE_BIKES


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
        assert cfg.engine.dyno_curve.rpm[-1] == pytest.approx(entry["rpm"], rel=0.02)


def test_held_figures_are_not_applied_and_say_why():
    for row in HELD:
        assert row["why"] and row["found"]
        assert sourced_rev_limit_for(*row["bike"]) is None


def test_lookup_is_exact_not_a_substring():
    assert sourced_rev_limit_for("Harley-Davidson", "V-Rod", 2002) is None
    assert sourced_rev_limit_for("Harley-Davidson", "VRSCA V-Rod", 2003) is None
    assert sourced_rev_limit_for(" harley-davidson ", "vrsca v-rod", 2002) == 9000
