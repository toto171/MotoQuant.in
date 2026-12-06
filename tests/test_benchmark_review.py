"""Automated benchmark review (scripts/benchmark_review.py).

After the December 2026 physics-core change the largest class errors came
from a handful of rows that no bike could have produced: quarter-mile times
derived as "0-100 km/h x 1.6", finish-line speeds copied from a top speed,
and owner timeslips 15 % slower at the line than the bike's power allows.
The reviewer checks every row against the measured corpus, without a
simulation, and holds the estimates and owner runs that fail.

These tests pin:

* the three checks on a synthetic corpus with a known law;
* that a measurement is never held, only advised on;
* the one-sided rule beyond the power-to-weight range of the reference;
* that a held binding returns no benchmark under the epoch policy and is
  untouched under the legacy policy;
* that the checked-in holds file equals what the reviewer computes.
"""

from __future__ import annotations

import json
import math
import subprocess
import sys
from pathlib import Path

import pytest

from scripts import benchmark_review as BR, sweep_lib as SL

ROOT = Path(__file__).resolve().parent.parent


def _law(power_hp: float, mass_kg: float) -> tuple[float, float]:
    """A smooth made-up law: ET falls and trap rises with power-to-weight."""
    x = math.log(power_hp / mass_kg)
    et = math.exp(2.2 - 0.26 * x + 0.03 * x * x)
    trap = math.exp(5.6 + 0.33 * x)
    return et, trap


def _pair(i, power_hp, mass_kg=250.0, *, et=None, trap="law", label="instrumented"):
    law_et, law_trap = _law(power_hp, mass_kg)
    # A small deterministic scatter so the robust spread is not zero.
    wobble = 1.0 + 0.01 * math.sin(i * 1.7)
    weight = {"instrumented": 1.0, "magazine": 0.7, "aggregator": 0.5}.get(label, 0.1)
    if label == "forum_or_timeslip":
        weight = 0.3
    return {
        "key": f"maker|bike {i}|2020",
        "manufacturer": "Maker",
        "model": f"Bike {i}",
        "year_from": 2020,
        "power_hp": float(power_hp),
        "mass_kg": float(mass_kg),
        "et_s": law_et * wobble if et is None else et,
        "trap_kmh": (law_trap / wobble if trap == "law" else trap),
        "src": label,
        "weight": weight,
        "label": label,
    }


def _corpus(n=60):
    # 30 hp to about 210 hp on a 250 kg bike and rider.
    return [_pair(i, 30.0 + 3.0 * i) for i in range(n)]


def test_speed_ratio_is_trap_over_mean_speed():
    # 402.336 m in 10 s is 40.2336 m/s; a 60.3504 m/s trap is 1.5 times that.
    assert BR.speed_ratio(10.0, 60.3504 * 3.6) == pytest.approx(1.5)


def test_reference_fit_recovers_the_law_and_passes_its_own_rows():
    corpus = _corpus()
    model = BR.fit_reference(corpus)
    assert model["n_reference"] == 60
    out = BR.review(corpus)
    assert out["held"] == {} and out["advisory"] == {}
    # The fitted ET curve reproduces the law mid-range to well under 1 %.
    a, b, c = model["checks"]["et"]["coef"]
    x = math.log(120.0 / 250.0)
    assert math.exp(a * x * x + b * x + c) == pytest.approx(
        _law(120.0, 250.0)[0], rel=0.01
    )


def test_too_few_measured_rows_reviews_nothing():
    corpus = _corpus(BR.MIN_REFERENCE_ROWS - 1)
    slow = _pair(900, 120.0, et=20.0, label="derived")
    out = BR.review([*corpus, slow])
    assert out["model"] is None
    assert out["held"] == {} and out["results"] == {}


@pytest.mark.parametrize(
    "kwargs, failed",
    [
        # 30 % slower than the law with a matching low trap: the time fails.
        (
            {"et": _law(120.0, 250.0)[0] * 1.30, "trap": _law(120.0, 250.0)[1] * 0.80},
            "et",
        ),
        # The right time with a top speed in the trap column.
        ({"trap": _law(120.0, 250.0)[1] * 1.30}, "trap"),
    ],
)
def test_an_estimate_that_contradicts_the_corpus_is_held(kwargs, failed):
    row = _pair(900, 120.0, label="derived", **kwargs)
    out = BR.review([*_corpus(), row])
    assert row["key"] in out["held"]
    assert failed in out["results"][row["key"]]["failed"]
    assert out["advisory"] == {}


def test_time_and_speed_that_cannot_be_one_run_fail_the_ratio():
    # A time 12 % slow with a trap 12 % fast: each is inside 3.5 spreads of
    # the wide synthetic fit only if the spreads are large, but together
    # they put the speed ratio far out.
    et, trap = _law(120.0, 250.0)
    row = _pair(900, 120.0, et=et * 1.12, trap=trap * 1.12, label="estimate")
    res = BR.review([*_corpus(), row])["results"][row["key"]]
    assert "ratio" in res["failed"]
    assert res["z"]["ratio"] > BR.Z_LIMIT


def test_an_owner_run_is_holdable_and_a_measurement_is_only_advised():
    et, trap = _law(120.0, 250.0)
    owner = _pair(900, 120.0, et=et * 1.3, trap=trap * 0.8, label="forum_or_timeslip")
    measured = _pair(901, 120.0, et=et * 1.3, trap=trap * 0.8, label="aggregator")
    out = BR.review([*_corpus(), owner, measured])
    assert owner["key"] in out["held"]
    assert measured["key"] in out["advisory"]
    assert measured["key"] not in out["held"]
    assert out["results"][measured["key"]]["status"] == "advisory"


def test_a_row_without_a_trap_is_reviewed_on_time_alone():
    et, _ = _law(120.0, 250.0)
    row = _pair(900, 120.0, et=et * 1.3, trap=None, label="derived")
    res = BR.review([*_corpus(), row])["results"][row["key"]]
    assert res["failed"] == ["et"]
    assert res["z"]["trap"] is None and res["z"]["ratio"] is None


def test_beyond_the_reference_range_only_the_impossible_direction_fails():
    corpus = _corpus()  # weakest reference bike: 30 hp
    weak_et, weak_trap = _law(30.0, 250.0)
    # A 20 hp bike that is far slower than the weakest reference bike is
    # what a weaker bike does. Not flagged, and marked out of range.
    # (Its trap falls a little more than its mean speed, as a weaker bike's
    # does, so the speed ratio is lower too.)
    slower = _pair(900, 20.0, et=weak_et * 1.25, trap=weak_trap * 0.78, label="derived")
    # A 20 hp bike that is far quicker than the weakest reference bike
    # cannot be right.
    quicker = _pair(901, 20.0, et=weak_et * 0.75, trap=weak_trap, label="derived")
    out = BR.review([*corpus, slower, quicker])
    assert slower["key"] not in out["held"]
    assert out["results"][slower["key"]]["in_range"] is False
    assert quicker["key"] in out["held"]
    assert "et" in out["results"][quicker["key"]]["failed"]


def test_reason_names_the_failed_checks_in_plain_words():
    et, trap = _law(120.0, 250.0)
    row = _pair(900, 120.0, et=et * 1.3, trap=trap * 0.8, label="derived")
    text = BR.review([*_corpus(), row])["held"][row["key"]]
    assert text.startswith(f"{row['et_s']:.2f} s at {row['trap_kmh']:.0f} km/h: ")
    assert "the time is slower" in text
    assert "spreads" in text


# ── binding ────────────────────────────────────────────────────────────────

_BENCH = [("Maker", "Bike", 2020, 12.0, 180, "DERIVED (made up)")]


def test_a_held_binding_returns_no_benchmark(monkeypatch):
    bm = SL.build_bench_map(_BENCH)
    assert SL.bind_benchmark_for_record("Maker", "Bike", 2020, 2022, bm) is not None
    monkeypatch.setattr(
        SL, "_HELD_BINDINGS", frozenset({SL.binding_key("Maker", "Bike", 2020)})
    )
    assert SL.bind_benchmark_for_record("Maker", "Bike", 2020, 2022, bm) is None
    # Another year of the same model is a different catalog bike.
    bm2 = SL.build_bench_map([("Maker", "Bike", 2023, 12.0, 180, "DERIVED (made up)")])
    assert SL.bind_benchmark_for_record("Maker", "Bike", 2023, 2024, bm2) is not None


def test_the_review_and_the_legacy_policy_see_held_rows(monkeypatch):
    bm = SL.build_bench_map(_BENCH)
    monkeypatch.setattr(
        SL, "_HELD_BINDINGS", frozenset({SL.binding_key("Maker", "Bike", 2020)})
    )
    assert SL.bind_benchmark_for_record(
        "Maker", "Bike", 2020, 2022, bm, apply_holds=False
    ) == (
        12.0,
        180,
        "DERIVED (made up)",
    )
    assert SL.bind_benchmark_for_record(
        "Maker", "Bike", 2020, 2022, bm, policy="legacy"
    )


def test_a_missing_holds_file_holds_nothing(monkeypatch, tmp_path):
    monkeypatch.setattr(SL, "HOLDS_PATH", tmp_path / "absent.json")
    monkeypatch.setattr(SL, "_HELD_BINDINGS", None)
    assert SL.held_bindings() == frozenset()


def test_holds_file_is_read_once_and_keyed_in_lower_case(monkeypatch, tmp_path):
    path = tmp_path / "holds.json"
    path.write_text(json.dumps({"held": {"maker|bike|2020": "why"}}), encoding="utf-8")
    monkeypatch.setattr(SL, "HOLDS_PATH", path)
    monkeypatch.setattr(SL, "_HELD_BINDINGS", None)
    assert SL.held_bindings() == frozenset({"maker|bike|2020"})
    assert SL.binding_key("Maker", "Bike", 2020) in SL.held_bindings()


# ── the shipped corpus ─────────────────────────────────────────────────────


@pytest.fixture(scope="module")
def shipped():
    return BR.review()


def test_shipped_holds_file_matches_the_review(shipped):
    data = json.loads(SL.HOLDS_PATH.read_text(encoding="utf-8"))
    assert set(data["held"]) == set(shipped["held"])
    assert set(data["advisory"]) == set(shipped["advisory"])
    assert data["z_limit"] == BR.Z_LIMIT


def test_no_measured_row_is_held(shipped):
    for key in shipped["held"]:
        row = shipped["results"][key]
        assert row["label"] in BR.HOLDABLE_LABELS, key
        assert row["weight"] < 0.5, key


def test_known_impossible_rows_are_held(shipped):
    # 22.5 s at 115 km/h is a mean speed of 64 km/h: a "0-100 x 1.6" time
    # next to a real top speed.
    classic = shipped["results"]["royal enfield|classic 350|2021"]
    assert classic["status"] == "held" and "ratio" in classic["failed"]
    # 13.5 s at 201 km/h for 58 hp: the trap column holds a top speed.
    nc = shipped["results"]["honda|nc750x|2021"]
    assert nc["status"] == "held" and "trap" in nc["failed"]


def test_gate_script_passes_on_the_shipped_tree():
    proc = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "check_benchmark_review.py")],
        capture_output=True,
        text=True,
        cwd=ROOT,
        timeout=120,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "0 different" in proc.stdout


def test_gate_script_fails_when_a_hold_is_missing(tmp_path, monkeypatch):
    from scripts import check_benchmark_review as CBR

    data = json.loads(SL.HOLDS_PATH.read_text(encoding="utf-8"))
    dropped = sorted(data["held"])[0]
    del data["held"][dropped]
    path = tmp_path / "holds.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    monkeypatch.setattr(CBR, "HOLDS_PATH", path)
    assert CBR.main([]) == 1


def test_worklist_report_lists_held_and_advisory_rows(tmp_path, shipped):
    from scripts import check_benchmark_review as CBR

    out = tmp_path / "worklist.md"
    CBR.write_report(out, shipped)
    text = out.read_text(encoding="utf-8")
    assert f"## Held ({len(shipped['held'])})" in text
    assert f"## Advisory ({len(shipped['advisory'])})" in text
    assert "Classic 350" in text
