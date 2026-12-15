"""Engine-family outlier review (scripts/outlier_review.py) and the
row-level holds it writes (scripts/benchmark_holds.json, ``outliers``)."""

from __future__ import annotations

import json
from types import SimpleNamespace

import pytest

from scripts import outlier_review as OR, sweep_lib
from scripts.phys_weighted_sweep import _bench_map, tests_for
from scripts.sweep_lib import HOLDS_PATH, row_id


def _spec(model, bore, stroke, cyl=1, st=4, mfr="Yamaha"):
    return SimpleNamespace(
        manufacturer=mfr,
        model_name=model,
        bore_mm=bore,
        stroke_mm=stroke,
        cylinders=cyl,
        stroke_type=st,
    )


def test_engine_signature_groups_one_engine_across_bikes():
    mt15 = OR.engine_signature(_spec("MT-15 V1", 58.0, 58.7))
    r15m = OR.engine_signature(_spec("YZF-R15M", 58.0, 58.6))
    r15v2 = OR.engine_signature(_spec("YZF-R15 V2", 57.3, 58.7))
    assert mt15 == r15m == ("yamaha", 58, 59, 1, 4)
    assert r15v2 != mt15
    # another maker's engine of the same size is another group
    assert OR.engine_signature(_spec("X", 58.0, 58.7, mfr="Honda")) != mt15
    assert OR.engine_signature(_spec("X", None, 58.7)) is None


def _groups():
    sig = ("yamaha", 58, 59, 1, 4)
    rows = {
        "a|x|2019 @ 19.60": {"residuals": [("A", -1.4)], "et": 19.6, "src": "a"},
        "a|y|2021 @ 17.30": {"residuals": [("B", 0.2)], "et": 17.3, "src": "b"},
        "a|z|2020 @ 17.62": {"residuals": [("C", 0.0)], "et": 17.62, "src": "c"},
        # one row scored on two bikes counts once, at its mean residual
        "a|w|2021 @ 17.70": {
            "residuals": [("D", -0.1), ("E", 0.1)],
            "et": 17.7,
            "src": "d",
        },
    }
    other = {
        f"b|q|{2000 + i} @ 10.0{i}": {"residuals": [("Q", r)], "et": 10.0, "src": "q"}
        for i, r in enumerate([0.1, -0.1, 0.15, -0.2, 0.05])
    }
    return {sig: rows, ("kawasaki", 70, 60, 4, 4): other}


def test_deviation_is_residual_minus_median_of_the_others():
    devs = {d["row"]: d for d in OR.deviations(_groups())}
    assert len(devs) == 9
    a = devs["a|x|2019 @ 19.60"]
    assert a["others_median_s"] == pytest.approx(0.0)
    assert a["deviation_s"] == pytest.approx(-1.4)
    w = devs["a|w|2021 @ 17.70"]
    assert w["residual_s"] == pytest.approx(0.0)
    assert w["bikes"] == ["D", "E"]


def test_only_the_test_far_beyond_the_group_spread_is_held():
    devs = OR.deviations(_groups())
    sd, held = OR.flag(devs)
    assert sd == pytest.approx(
        1.4826 * sorted(abs(d["deviation_s"]) for d in devs)[len(devs) // 2]
    )
    assert list(held) == ["a|x|2019 @ 19.60"]
    ev = held["a|x|2019 @ 19.60"]
    assert "quicker" in ev["reason"] and "Yamaha 58 x 59 mm single" in ev["reason"]
    assert set(ev["others_s"]) == {
        "a|y|2021 @ 17.30",
        "a|z|2020 @ 17.62",
        "a|w|2021 @ 17.70",
    }
    # a wider cut holds nothing
    assert OR.flag(devs, k=50)[1] == {}


def test_a_held_test_is_left_out_of_binding_and_scoring(monkeypatch):
    bm = _bench_map()
    rec = {
        "manufacturer": "Yamaha",
        "model": "MT-15 (Indonesia)",
        "year_from": 2019,
        "year_to": 2020,
    }
    monkeypatch.setattr(sweep_lib, "_HELD_ROWS", frozenset())
    free = tests_for(rec, bm)
    assert [t[0] for t in free] == [19.6]
    rid = row_id("Yamaha", "MT-15 (Indonesia)", 2019, 19.6)
    monkeypatch.setattr(sweep_lib, "_HELD_ROWS", frozenset({rid}))
    assert tests_for(rec, bm) == []
    with sweep_lib.row_holds_suspended():
        assert tests_for(rec, bm) == free
    assert tests_for(rec, bm) == []


def test_row_id_matches_the_conditions_row_key():
    from scripts.benchmark_conditions import row_key

    assert (
        row_id("Yamaha", "MT-15 (Indonesia)", 2019, 19.6)
        == row_key("Yamaha", "MT-15 (Indonesia)", 2019) + " @ 19.60"
    )
    assert row_id("Honda", "CB500F", 2022, 13.8, "insella") == (
        row_key("Honda", "CB500F", 2022, "insella") + " @ 13.80"
    )


def test_the_holds_file_holds_the_otorider_mt15_and_not_the_otomotif_test():
    data = json.loads(HOLDS_PATH.read_text(encoding="utf-8"))
    out = data["outliers"]
    assert "yamaha|mt-15 (indonesia)|2019 @ 19.60" in out
    assert "yamaha|mt-15 (indonesia)|2021 @ 17.30" not in out
    assert data["outlier_k"] == OR.K
