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
* that a holdable row near the cut keeps the share of its weight the fit's
  own uncertainty gives it, so a small move of the fit moves the weight a
  little instead of flipping the row (December 2026);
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
    from scripts import check_benchmark_review as CBR

    data = json.loads(SL.HOLDS_PATH.read_text(encoding="utf-8"))
    then = CBR.shares(data["held"], data.get("weighted", {}))
    now = CBR.shares(shipped["held"], shipped["weighted"])
    for key in set(then) | set(now):
        assert (
            abs(then.get(key, 1.0) - now.get(key, 1.0)) <= CBR.FACTOR_TOLERANCE + 1e-9
        ), key
    assert set(data["advisory"]) == set(shipped["advisory"])
    assert data["z_limit"] == BR.Z_LIMIT


def test_no_measured_row_is_held(shipped):
    for key in shipped["held"]:
        row = shipped["results"][key]
        assert row["label"] in BR.HOLDABLE_LABELS, key
        # an unverified citation weighs 0.5: still below every measured row
        assert row["weight"] < BR.REFERENCE_MIN_WEIGHT, key


def test_known_impossible_rows_are_held(shipped):
    # 22.5 s at 115 km/h is a mean speed of 64 km/h: a "0-100 x 1.6" time
    # next to a real top speed.
    # (The Classic 350 itself binds OtoRider's measured test since
    # 2026-12-24; the Goan Classic still borrows the derived row.)
    classic = shipped["results"]["royal enfield|goan classic 350|2024"]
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


def test_gate_skips_the_outlier_review_without_the_rust_core(monkeypatch, capsys):
    import motoquant.engine_select as ES
    from scripts import check_benchmark_review as CBR

    monkeypatch.setattr(ES, "native_active", lambda: False)
    called = []
    monkeypatch.setattr(CBR, "review_outliers", lambda: called.append(1))
    assert CBR.main([]) == 0
    assert not called
    assert "outlier review skipped" in capsys.readouterr().out
    with pytest.raises(SystemExit):
        CBR.main(["--require-native"])


def test_gate_fails_when_an_outlier_hold_is_missing(tmp_path, monkeypatch):
    from scripts import check_benchmark_review as CBR

    data = json.loads(SL.HOLDS_PATH.read_text(encoding="utf-8"))
    dropped = sorted(data["outliers"])[0]
    del data["outliers"][dropped]
    path = tmp_path / "holds.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    monkeypatch.setattr(CBR, "HOLDS_PATH", path)
    shipped = {
        "spread_s": 0.2,
        "deviations": [],
        "held": json.loads(SL.HOLDS_PATH.read_text(encoding="utf-8"))["outliers"],
    }
    monkeypatch.setattr(CBR, "review_outliers", lambda: shipped)
    assert CBR.main(["--outliers"]) == 1


def test_worklist_report_lists_held_and_advisory_rows(tmp_path, shipped):
    from scripts import check_benchmark_review as CBR

    out = tmp_path / "worklist.md"
    CBR.write_report(out, shipped)
    text = out.read_text(encoding="utf-8")
    assert f"## Held ({len(shipped['held'])})" in text
    assert f"## Advisory ({len(shipped['advisory'])})" in text
    assert "Classic 350" in text


# ── unverified citations and repeated figures (2026-12-15) ─────────────────

_UNVERIFIED = (
    "; unverified: not in Cycle World's print archive and no readable web copy"
)


def test_an_unverified_citation_weighs_below_a_measured_row():
    assert SL.source_quality("Cycle World 2020" + _UNVERIFIED) == (0.5, "unverified")
    # the label wins over the outlet tier, and keeps the timing basis
    strip = "Cycle World 2021 (timing-strip)"
    assert SL.source_quality(strip)[0] == 1.0
    assert SL.source_quality(strip + _UNVERIFIED) == (0.5, "unverified")
    assert SL.timing_convention_meta(strip + _UNVERIFIED) == SL.timing_convention_meta(
        strip
    )
    # a derived figure stays derived
    assert SL.source_quality("DERIVED 0-100 x 1.6" + _UNVERIFIED)[1] == "derived"
    assert "unverified" in BR.HOLDABLE_LABELS
    assert 0.5 < BR.REFERENCE_MIN_WEIGHT


def test_publisher_is_the_leading_words_of_the_source():
    assert BR.publisher("Cycle World 3/08 (road test)") == "cycle world"
    assert BR.publisher("MotoStatz (Dragy, stock)") == "motostatz"
    assert BR.publisher("MotoStatz 2021 (instrumented)") == "motostatz"
    assert BR.publisher("Sport Rider, 2/09") == "sport rider"
    assert BR.publisher("") == ""


def _row(make, model, year, et, trap, src):
    return (make, model, year, et, trap, src)


def test_a_figure_repeated_for_different_bikes_in_one_source_is_found():
    rows = [
        _row("Kawasaki", "Z H2", 2020, 9.95, 240, "Cycle World 2020"),
        _row("Honda", "CBR1000RR-R", 2020, 9.95, 240, "Cycle World 2020"),
        # another outlet with the same figure is a coincidence, not a copy
        _row("Suzuki", "Hayabusa", 2021, 9.95, 240, "MCN 2021"),
        # the same bike in two model years is a second row, not a copy
        _row("Yamaha", "YZF-R1", 2015, 10.10, 230, "Cycle World 2015"),
        _row("Yamaha", "YZF-R1", 2018, 10.10, 230, "Cycle World 2018"),
        # a speed a tenth apart is a different figure
        _row("BMW", "S 1000 RR", 2019, 10.20, 228.0, "Sport Rider 2019"),
        _row("Ducati", "1199", 2012, 10.20, 228.1, "Sport Rider 2012"),
        # a platform substitution times a sibling on purpose
        _row("Kawasaki", "ZX-6R", 2024, 10.74, 216, "MotoStatz (Dragy; platform)"),
        _row("Kawasaki", "Ninja ZX-6R", 2019, 10.74, 216, "MotoStatz (Dragy)"),
    ]
    dups = BR.duplicate_rows(rows)
    both = ["Honda CBR1000RR-R 2020", "Kawasaki Z H2 2020"]
    assert dups == {
        ("Cycle World 2020", 9.95, 240.0): both,
    }


def test_a_repeated_figure_holds_a_holdable_row_and_advises_a_measured_one():
    et, trap = _law(150.0, 250.0)
    held = _pair(900, 150.0, et=et, trap=trap, label="unverified")
    measured = _pair(901, 150.0, et=et, trap=trap, label="instrumented")
    held["src"] = measured["src"] = "Outlet 2020"
    rows = [
        _row("Maker", "Bike 900", 2020, et, trap, "Outlet 2020"),
        _row("Maker", "Bike 901", 2020, et, trap, "Outlet 2020"),
    ]
    out = BR.review([*_corpus(), held, measured], rows=rows)
    res = out["results"]
    assert res[held["key"]]["status"] == "held"
    assert res[measured["key"]]["status"] == "advisory"
    for key in (held["key"], measured["key"]):
        assert res[key]["failed"] == ["duplicate"]
        assert "different bikes in the same source" in res[key]["reason"]
    # without the second bike nothing is repeated
    out = BR.review([*_corpus(), held], rows=rows[:1])
    assert out["results"][held["key"]]["status"] == "ok"


def test_the_cycle_world_template_figure_is_held(shipped):
    # "Cycle World 2020" carried 9.95 s @ 240 km/h for both a Z H2 and a
    # CBR1000RR-R; neither test is in print or on the web.
    for key in ("kawasaki|z h2|2020", "honda|cbr1000rr-r fireblade sp|2020"):
        row = shipped["results"][key]
        assert row["status"] == "held" and "duplicate" in row["failed"], key
        assert row["label"] == "unverified", key


# ── weight near the cut (2026-12-16) ───────────────────────────────────────
#
# Two rating passes moved the reference fit by correcting unrelated bikes'
# power, and three owner runs and estimates crossed the 3.5 cut although
# their scores moved by less than 0.1 and the fit's own uncertainty there
# was about 0.35 spreads. A row that close keeps the probability that it
# passes as its share of its source weight.


def _time_only_row(i, spreads, label="derived", power=120.0):
    """A row with no trap whose time sits ``spreads`` from the fitted curve."""
    model = BR.fit_reference(_corpus())
    chk = model["checks"]["et"]
    x = math.log(power / 250.0)
    a, b, c = chk["coef"]
    pred = a * x * x + b * x + c
    return _pair(
        i, power, et=math.exp(pred + spreads * chk["sigma"]), trap=None, label=label
    )


def test_keep_share_is_half_at_the_cut_and_runs_to_the_ends():
    assert BR.keep_share(BR.Z_LIMIT, 0.35) == pytest.approx(0.5)
    assert BR.keep_share(BR.Z_LIMIT - 3 * 0.35, 0.35) > BR.FULL_WEIGHT_FROM
    assert BR.keep_share(BR.Z_LIMIT + 3 * 0.35, 0.35) < BR.HOLD_BELOW_WEIGHT
    shares = [BR.keep_share(s / 10, 0.35) for s in range(25, 46)]
    assert shares == sorted(shares, reverse=True)
    # With no uncertainty it is the hard cut.
    assert BR.keep_share(3.49, 0.0) == 1.0 and BR.keep_share(3.51, 0.0) == 0.0


def test_score_spread_is_the_fits_own_uncertainty():
    model = BR.fit_reference(_corpus())
    chk = model["checks"]["et"]
    mid = 0.5 * (model["x_min"] + model["x_max"])
    at_mid = BR.score_spread(chk, mid, 0.0)
    # The curve is surer in the middle of its data than at an end.
    assert 0.0 < at_mid < BR.score_spread(chk, model["x_max"], 0.0)
    # The spread estimate's own error adds with the size of the score.
    assert BR.score_spread(chk, mid, 3.5) > at_mid
    assert BR.score_spread(chk, mid, 3.5) == pytest.approx(
        math.sqrt(at_mid**2 + 3.5**2 * BR.MAD_REL_VAR / chk["n"])
    )


def test_a_holdable_row_at_the_cut_is_weighted_not_flipped():
    rows = {s: _time_only_row(900 + i, s) for i, s in enumerate((3.4, 3.5, 3.6))}
    out = BR.review([*_corpus(), *rows.values()])
    res = {s: out["results"][r["key"]] for s, r in rows.items()}
    for s, r in rows.items():
        assert res[s]["status"] == "weighted", s
        assert r["key"] in out["weighted"] and r["key"] not in out["held"]
    assert res[3.5]["weight_factor"] == pytest.approx(0.5, abs=0.02)
    # Either side of the cut, the weight moves a little, not from 1 to 0.
    assert res[3.4]["weight_factor"] > 0.5 > res[3.6]["weight_factor"]
    assert res[3.4]["weight_factor"] - res[3.6]["weight_factor"] < 0.3
    text = out["weighted"][rows[3.6]["key"]]["reason"]
    assert "uncertain by" in text and "of its source weight" in text


def test_a_row_far_inside_or_beyond_the_cut_is_not_weighted():
    inside = _time_only_row(900, 1.0)
    beyond = _time_only_row(901, 8.0)
    out = BR.review([*_corpus(), inside, beyond])
    assert out["results"][inside["key"]]["status"] == "ok"
    assert out["results"][beyond["key"]]["status"] == "held"
    assert out["weighted"] == {}


def test_a_measurement_at_the_cut_keeps_its_whole_weight():
    row = _time_only_row(900, 3.6, label="aggregator")
    res = BR.review([*_corpus(), row])["results"][row["key"]]
    assert res["status"] == "advisory" and res["weight_factor"] == 1.0


def test_a_repeated_figure_is_held_outright_not_weighted():
    et, trap = _law(120.0, 250.0)
    held = _pair(900, 120.0, et=et, trap=trap, label="unverified")
    other = _pair(901, 150.0, et=et, trap=trap, label="unverified")
    held["src"] = other["src"] = "Outlet 2020"
    rows = [
        ("Maker", "Bike 900", 2020, et, trap, "Outlet 2020"),
        ("Maker", "Bike 901", 2020, et, trap, "Outlet 2020"),
    ]
    res = BR.review([*_corpus(), held, other], rows=rows)["results"][held["key"]]
    assert res["status"] == "held" and res["weight_factor"] == 0.0


def test_the_gate_tolerates_a_small_weight_change_and_fails_a_large_one(
    tmp_path, monkeypatch
):
    from scripts import check_benchmark_review as CBR

    data = json.loads(SL.HOLDS_PATH.read_text(encoding="utf-8"))
    if not data.get("weighted"):
        pytest.skip("no weighted row in the shipped file")
    key = sorted(data["weighted"])[0]
    path = tmp_path / "holds.json"
    monkeypatch.setattr(CBR, "HOLDS_PATH", path)
    monkeypatch.setattr(CBR, "_outliers_now", lambda argv: None)
    base = data["weighted"][key]["factor"]
    step = -1 if base > 0.5 else 1
    for delta, code in ((0.05, 0), (0.3, 1)):
        data["weighted"][key]["factor"] = round(base + step * delta, 2)
        path.write_text(json.dumps(data), encoding="utf-8")
        assert CBR.main([]) == code, delta


def test_review_weights_are_read_from_the_holds_file(monkeypatch, tmp_path):
    path = tmp_path / "holds.json"
    path.write_text(
        json.dumps({"weighted": {"maker|bike|2020": {"factor": 0.4, "reason": "why"}}}),
        encoding="utf-8",
    )
    monkeypatch.setattr(SL, "HOLDS_PATH", path)
    monkeypatch.setattr(SL, "_REVIEW_WEIGHTS", None)
    assert SL.review_weights() == {"maker|bike|2020": 0.4}
    monkeypatch.setattr(SL, "HOLDS_PATH", tmp_path / "absent.json")
    monkeypatch.setattr(SL, "_REVIEW_WEIGHTS", None)
    assert SL.review_weights() == {}


def test_the_headline_scales_a_weighted_binding_and_the_legacy_rules_do_not(
    monkeypatch,
):
    from scripts import phys_weighted_sweep as P

    bm = SL.build_bench_map(_BENCH)
    rec = {"manufacturer": "Maker", "model": "Bike", "year_from": 2020, "year_to": 2022}
    full = SL.source_weight(_BENCH[0][5])
    monkeypatch.setattr(SL, "_HELD_BINDINGS", frozenset())
    monkeypatch.setattr(
        SL, "_REVIEW_WEIGHTS", {SL.binding_key("Maker", "Bike", 2020): 0.4}
    )
    assert P.bind(rec, bm)[3] == pytest.approx(0.4 * full)
    assert [t[3] for t in P.tests_for(rec, bm)] == [pytest.approx(0.4 * full)]
    legacy = P.bind(rec, bm, rules="legacy")[3]
    assert legacy == pytest.approx(SL.source_quality_legacy(_BENCH[0][5])[0])
