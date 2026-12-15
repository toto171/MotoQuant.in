"""
tests/test_package_combination.py
=================================
December 2026 mod audit (reports/mod_audit_2026_12.md, section 17): do
stacked breathing parts gain the product of their class factors?

* every package figure was read twice (or points at an entry read twice for
  an earlier section), and each package's parts are classes the catalog has;
* the evidence file's class factors are the catalog's current ones;
* the committed fit block is what ``scripts/package_combination.py`` gives;
* the finding the catalog rests on: outside litre superbikes the product is
  unbiased (median residual within 1 %) and no diminishing factor beats it
  held out, while on litre superbikes the product of the inline-four factor
  and a map device misses by several times the class median's held-out error;
* the build recommender shows no "synergy" between breathing parts, since
  the packages gain no more than the product (section 18).
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

from motoquant.analysis.recommendations import SYNERGIES
from motoquant.database.seed_catalogs.drop_in_filters import DROP_IN_FILTER_GAIN
from motoquant.database.seed_catalogs.exhaust_class import (
    LARGE_SLIP_ON_GAIN,
    SMALL_EXHAUST_GAIN,
)
from motoquant.database.seed_catalogs.full_systems import (
    FULL_I4_GAIN,
    LITRE_SUPERBIKE_FULL_GAIN,
    TWIN_TRIPLE_FULL_GAIN,
)
from motoquant.database.seed_catalogs.map_devices import MAP_DEVICE_GAIN
from scripts import package_combination as pc

_EVIDENCE = (
    Path(__file__).resolve().parent.parent / "scripts" / "mod_evidence_2026_12.json"
)


@pytest.fixture(scope="module")
def evidence():
    return json.loads(_EVIDENCE.read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def bp(evidence):
    return evidence["breathing_packages"]


def _figure_in(x: float, text: str) -> bool:
    s = f"{x:g}"
    tail = "0*" if "." in s else ""
    return any(
        re.search(rf"(?<!\d){re.escape(v)}{tail}(?!\d)", text)
        for v in (s, s.replace(".", ","))
    )


def _lookup(evidence: dict, see: str) -> dict:
    """The entry a ``see`` pointer names: ``section.used['label']`` or
    ``sourced[PART]``."""
    m = re.match(r"(\w+)(?:\.(\w+))?\[['\"]?([^'\"\]]+)['\"]?\]", see)
    assert m, see
    section, sub, key = m.groups()
    if section == "sourced":
        (e,) = [s for s in evidence["sourced"] if s["part_number"] == key]
        return e
    (e,) = [u for u in evidence[section][sub] if u["label"] == key]
    return e


class TestEvidence:
    def test_class_factors_are_the_catalogs(self, bp):
        assert bp["class_factors"] == {
            "large_slip_on": LARGE_SLIP_ON_GAIN,
            "small_exhaust": SMALL_EXHAUST_GAIN,
            "drop_in_filter": DROP_IN_FILTER_GAIN,
            "map_device": MAP_DEVICE_GAIN,
            "i4_full_system": FULL_I4_GAIN,
            "twin_triple_full_system": TWIN_TRIPLE_FULL_GAIN,
        }

    def test_every_package_was_read_twice(self, evidence, bp):
        assert len(bp["packages"]) >= 9
        for p in bp["packages"]:
            assert p["added"] and set(p["added"]) <= set(bp["class_factors"])
            if "see" in p:
                assert "two reads" in p["see"], p["label"]
                entry = _lookup(evidence, p["see"])
                text = json.dumps(entry, ensure_ascii=False)
                for x in [p["before"], *p["after"]]:
                    assert _figure_in(x, text), (p["label"], x)
                continue
            for read in ("read_1", "read_2_blind"):
                for x in [p["before"], *p["after"]]:
                    assert _figure_in(x, p[read]), (p["label"], read, x)

    def test_packages_left_out_say_why(self, bp):
        assert len(bp["not_used"]) >= 5
        for n in bp["not_used"]:
            assert n["reason"] and (n.get("url") or n.get("source")), n["label"]

    def test_committed_residuals_are_the_factors_product(self, bp):
        f = bp["class_factors"]
        for p in bp["packages"]:
            assert p["measured_ratio"] == round(pc.measured_ratio(p), 4)
            assert p["product"] == round(pc.predicted(p, f), 4)
            assert p["residual_pct"] == round(100 * pc.residual(p, f), 2)


class TestFit:
    def test_fit_block_is_a_fresh_run(self, bp):
        assert bp["fit"] == pc.analyse(bp)

    def test_product_holds_outside_litre_superbikes(self, bp):
        fit = bp["fit"]
        assert abs(fit["residual_pct"]["median"]) < 1.0
        # the fitted diminishing factor is no rule at all ...
        assert 0.95 <= fit["d_all"] <= 1.05
        assert 0.95 <= fit["d_without_approximate_stock"] <= 1.05
        # ... and does not beat the plain product held out
        for key in ("leave_one_out", "leave_one_out_without_approximate_stock"):
            loo = fit[key]["median_abs_pct"]
            assert loo["product"] <= loo["d_rule"], key

    def test_litre_superbikes_need_their_own_class(self, bp):
        lsb = bp["fit"]["litre_superbike"]
        assert lsb["n"] == 6
        assert round(lsb["median"], 3) == LITRE_SUPERBIKE_FULL_GAIN
        assert lsb["old_product"] == round(FULL_I4_GAIN * MAP_DEVICE_GAIN, 4)
        # every table gains less than the old product, and the class median
        # misses by far less held out
        assert lsb["max_ratio"] < lsb["old_product"]
        loo = lsb["loo_median_abs_pct"]
        assert loo["class_median"] * 3 < loo["product"]

    def test_no_breathing_synergy_is_shown(self, bp):
        # the packages' parts: exhausts, filters and engine-map devices
        breathing = {"exhaust", "air_filter", "ecu"}
        assert bp["fit"]["d_all"] <= 1.0
        for cat_a, cat_b, _mult, _desc in SYNERGIES:
            assert not {cat_a, cat_b} <= breathing, (cat_a, cat_b)
