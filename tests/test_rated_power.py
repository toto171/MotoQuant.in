"""The rated-power field: every catalog row's hp is a sourced kW or listed as unsourced.

scripts/check_rated_power.py, motoquant/scraper/rated_power.py,
reports/rated_power_2026_12.md.
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

from motoquant.scraper.bikez import spec_from_dict
from motoquant.scraper.rated_power import hp_from_rated

ROOT = Path(__file__).resolve().parent.parent


def _gate():
    spec = importlib.util.spec_from_file_location(
        "_check_rated_power", ROOT / "scripts" / "check_rated_power.py"
    )
    mod = importlib.util.module_from_spec(spec)
    sys.modules["_check_rated_power"] = mod
    spec.loader.exec_module(mod)
    return mod


G = _gate()
KEY = ("Make", "Model", 2020)
READS = ["Maker technical data: '118 kW at 6,750 rpm'", "Magazine: '160 PS (118 kW)'"]


@pytest.fixture(scope="module")
def catalog():
    return G.catalog_entries(), G.class_tags()


def test_catalog_has_no_findings(catalog):
    entries, tags = catalog
    findings, _ = G.scan(entries, tags)
    assert findings == [], findings[:5]


def test_every_catalog_row_is_counted_once(catalog):
    entries, tags = catalog
    _, counts = G.scan(entries, tags)
    assert sum(sum(c.values()) for c in counts.values()) == len(tags)
    # every catalog row was found in the source files
    assert set(tags) <= set(entries)


def test_sourced_rows_run_on_the_derived_figure(catalog):
    from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES

    entries, _ = catalog
    by_key = {(s.manufacturer, s.model_name, s.year_from): s for s in ALL_KNOWN_BIKES}
    sourced = {k: e for k, e in entries.items() if e["rated"] is not None}
    assert sourced
    for key, e in sourced.items():
        assert by_key[key].peak_power_hp == hp_from_rated(e["rated"]), key


def test_spec_from_dict_derives_hp_from_kw():
    spec = spec_from_dict({"peak_power_hp": 160.0, "rated_power": {"kw": 118.0}})
    assert spec.peak_power_hp == 158.2
    spec = spec_from_dict(
        {"peak_power_hp": 122.0, "rated_power": {"hp": 122.0, "hp_only": "US"}}
    )
    assert spec.peak_power_hp == 122.0


def _one(rated, hp):
    entries = {KEY: {"hp": hp, "rated": rated, "file": "f", "line": 1}}
    findings, counts = G.scan(entries, {KEY: "touring"}, {})
    return [f["code"] for f in findings], counts["touring"]


def test_a_ps_figure_stored_as_hp_fails():
    codes, _ = _one({"kw": 118.0, "reads": READS}, 160.0)
    assert codes == ["hp-not-derived"]
    codes, counts = _one({"kw": 118.0, "reads": READS}, 158.2)
    assert codes == [] and counts["kw"] == 1


def test_two_reads_from_two_sources_are_needed():
    assert _one({"kw": 118.0, "reads": READS[:1]}, 158.2)[0] == ["rated-power-reads"]
    same = [READS[0], READS[0].replace("6,750", "6750")]
    assert _one({"kw": 118.0, "reads": same}, 158.2)[0] == ["rated-power-reads"]


def test_hp_needs_a_reason_and_a_figure_is_positive():
    assert _one({"hp": 122.0, "reads": READS}, 122.0)[0] == ["rated-power-shape"]
    ok = {"hp": 122.0, "hp_only": "Indian prints SAE hp only", "reads": READS}
    codes, counts = _one(ok, 122.0)
    assert codes == [] and counts["hp_only"] == 1
    assert _one({"kw": 0, "reads": READS}, 0.0)[0] == ["rated-power-shape"]


def test_an_empty_note_or_weak_reason_fails():
    base = {"kw": 118.0, "reads": READS}
    assert _one({**base, "weak": "two databases"}, 158.2)[0] == []
    assert _one({**base, "weak": " "}, 158.2)[0] == ["rated-power-shape"]
    assert _one({**base, "note": ""}, 158.2)[0] == ["rated-power-shape"]


def test_no_licence_plate_address_in_the_reads(catalog):
    """voertuig.net addresses carry a licence plate: cite the register."""
    entries, _ = catalog
    assert not [k for k, e in entries.items() if "voertuig" in str(e["rated"])]


def test_an_unsourced_row_must_be_listed_and_a_listing_must_not_go_stale():
    entries = {KEY: {"hp": 150.0, "rated": None, "file": "f", "line": 1}}
    findings, counts = G.scan(entries, {KEY: "touring"}, {})
    assert [f["code"] for f in findings] == ["unsourced-not-listed"]
    assert counts["touring"]["unsourced"] == 1
    listed = {G.key_str(KEY): {"class": "touring", "why": "not read yet"}}
    assert G.scan(entries, {KEY: "touring"}, listed)[0] == []
    entries[KEY]["rated"] = {"kw": 111.86, "reads": READS}
    codes = [f["code"] for f in G.scan(entries, {KEY: "touring"}, listed)[0]]
    assert codes == ["stale-unsourced"]
    gone = {G.key_str(("Make", "Gone", 1999)): {"class": "touring", "why": ""}}
    codes = [f["code"] for f in G.scan({}, {}, gone)[0]]
    assert codes == ["stale-unsourced"]
