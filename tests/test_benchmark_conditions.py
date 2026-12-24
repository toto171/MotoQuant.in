"""A benchmark is simulated the way its source says the test was run.

Until December 2026 every benchmark comparison simulated one generic day
(sea level, 25 C, a 75 kg rider, a full tank) whatever the source said about
its own test. ``scripts/benchmark_conditions.json`` now records what sources
state, ``scripts/benchmark_conditions.py`` applies it, and the sweep scores a
row on that run. These tests keep three things true:

* the file only holds statements that were read (quotes, two reads) and only
  points at rows that exist;
* applying conditions changes the run it is meant to change and nothing
  else (the catalog's shared environment object in particular);
* a row without stated conditions is scored exactly as before, and the
  generic-day score of every row is still available for comparison.
"""

from __future__ import annotations

import json

import pytest

from motoquant.models import EnvironmentParams, RiderParams
from motoquant.scraper.importer import spec_to_bike_config
from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES
from scripts import benchmark_conditions as bc, phys_weighted_sweep as pws, sweep_lib
from scripts.validation_sweep import BENCHMARKS, SECOND_TESTS

DATA = json.loads(bc.CONDITIONS_PATH.read_text(encoding="utf-8"))
ROW_KEYS = {bc.row_key(b[0], b[1], b[2]) for b in BENCHMARKS} | {
    bc.row_key(t[0], t[1], t[2], t[6]) for t in SECOND_TESTS
}


def _spec(manufacturer, model, year):
    for spec in ALL_KNOWN_BIKES:
        if (
            spec.manufacturer == manufacturer
            and spec.model_name == model
            and spec.year_from <= year <= (spec.year_to or year)
        ):
            return spec
    raise LookupError((manufacturer, model, year))


# ── the file ───────────────────────────────────────────────────────────────


def test_every_listed_row_is_a_benchmark_row():
    listed = [
        bc.row_key(r["manufacturer"], r["model"], r["year"], r.get("test_id"))
        for r in DATA["rows"]
    ]
    assert len(listed) == len(set(listed)), "a row is listed twice"
    missing = sorted(set(listed) - ROW_KEYS)
    assert missing == [], f"conditions for rows that do not exist: {missing}"


def test_every_listed_row_is_scored_by_a_catalog_bike():
    """A conditions row can name a real benchmark row that no catalog bike
    is scored against (codebase audit G10: ``honda|vtr1000 sp2|2005`` sat
    beside the RC51 group that scores the same test). Its statements then
    change nothing, and nobody notices."""
    bm = pws._bench_map()
    scored = set()
    for spec in ALL_KNOWN_BIKES:
        rec = {
            "manufacturer": spec.manufacturer,
            "model": spec.model_name,
            "year_from": spec.year_from,
            "year_to": spec.year_to,
        }
        scored.update(t[4] for t in pws.tests_for(rec, bm))
    listed = {
        bc.row_key(r["manufacturer"], r["model"], r["year"], r.get("test_id"))
        for r in DATA["rows"]
    }
    assert sorted(listed - scored) == []


def test_a_derived_row_does_not_carry_another_bikes_measured_figures():
    """Codebase audit G8: the GSX-S1000GT row (a derived row that borrows
    the GSX-S1000F's Sport Rider 1/16 time) also carried the F test bike's
    scale weight and dyno power, so the GT was simulated as the F."""
    for row in DATA["rows"]:
        printed = (row.get("measured_bike") or {}).get("printed")
        if not printed or row.get("test_id"):
            continue
        key = bc.row_key(row["manufacturer"], row["model"], row["year"])
        src = next(b[5] for b in BENCHMARKS if bc.row_key(b[0], b[1], b[2]) == key)
        assert sweep_lib.source_weight(src) >= 0.5, (key, src)


def test_the_file_loads_and_covers_the_magazine_eras():
    loaded = bc.load_conditions()
    assert len(loaded) == len(DATA["rows"]) >= 55
    tags = {c.tag for c in loaded.values()}
    assert {
        "sport-rider-hpcc",
        "sport-rider-fontana-buttonwillow",
        "cycle-world-high-desert",
        "motorcyclist-lacr",
    } <= tags


def _evidence_blocks():
    for name, prof in DATA["profiles"].items():
        yield f"profile {name}", prof
    for row in DATA["rows"]:
        # a figure the tester measured on the bike rests on the table row
        # it is read from (test_measured_bike_figures_are_the_table_row)
        stated = set(row.get("set", {})) - set(bc.BIKE_FIELDS)
        if stated or "published_correction" in row:
            yield f"row {row['manufacturer']} {row['model']} {row['year']}", row


@pytest.mark.parametrize(
    "where,block",
    list(_evidence_blocks()),
    ids=lambda v: v if isinstance(v, str) else "",
)
def test_every_statement_rests_on_a_passage_read_twice(where, block):
    evidence = block.get("evidence") or []
    assert evidence, f"{where}: no evidence"
    for item in evidence:
        assert item["url"].startswith("https://"), where
        assert item["quotes"] and all(q.strip() for q in item["quotes"]), where
    # at least one passage was read twice; a single read may only support
    # one that was (it says what it is there for)
    assert any(item["reads"] >= 2 for item in evidence), where
    for item in evidence:
        if item["reads"] < 2:
            assert item.get("role"), f"{where}: a single read with no stated role"


def test_a_source_that_states_nothing_has_no_conditions_rows():
    # inSella's pages state only their instruments (coordinator request
    # 2026-12-15: record that, keep the rows, report the source apart).
    unstated = DATA["sources_without_stated_conditions"]
    for name, entry in unstated.items():
        if name == "about":
            continue
        assert entry["not_stated"] and entry["searched"], name
        assert any(item["reads"] >= 2 for item in entry["evidence"]), name
        for item in entry["evidence"]:
            assert item["url"].startswith("https://"), name
            assert item["quotes"] and all(q.strip() for q in item["quotes"]), name
    assert "insella" in unstated
    labels = {bc.row_key(b[0], b[1], b[2]): b[5] for b in BENCHMARKS} | {
        bc.row_key(t[0], t[1], t[2], t[6]): t[5] for t in SECOND_TESTS
    }
    for row in DATA["rows"]:
        key = bc.row_key(
            row["manufacturer"], row["model"], row["year"], row.get("test_id")
        )
        assert sweep_lib.source_family(labels[key]) != "inSella", row


def test_a_row_with_a_profile_names_a_real_one():
    for row in DATA["rows"]:
        if row.get("profile") is not None:
            assert row["profile"] in DATA["profiles"], row


def test_sport_rider_rows_follow_the_issue_date():
    # Sport Rider tested at 2,000 ft until the track closed in 2010.
    import re

    for row in DATA["rows"]:
        m = re.match(r"Sport Rider 0?(\d+)/(\d\d)", row.get("test", ""))
        if not m:
            continue
        yy = int(m.group(2))
        year = 1900 + yy if yy > 50 else 2000 + yy
        want = (
            "sport-rider-hpcc" if year <= 2010 else "sport-rider-fontana-buttonwillow"
        )
        assert row["profile"] == want, row


def test_unknown_or_contradictory_settings_are_refused(tmp_path):
    bad = tmp_path / "c.json"
    row = {"manufacturer": "A", "model": "B", "year": 2000, "profile": None}
    bad.write_text(json.dumps({"rows": [{**row, "set": {"tyre_pressure": 2.0}}]}))
    with pytest.raises(ValueError, match="unknown condition"):
        bc.load_conditions(bad)
    both = {"rider_mass_kg": 70, "rider_body_mass_kg": 65}
    bad.write_text(json.dumps({"rows": [{**row, "set": both}]}))
    with pytest.raises(ValueError, match="with or without gear"):
        bc.load_conditions(bad)
    bad.write_text(json.dumps({"rows": [{**row, "profile": "nowhere"}]}))
    with pytest.raises(ValueError, match="unknown profile"):
        bc.load_conditions(bad)


# ── the NHRA altitude table ────────────────────────────────────────────────


def test_the_altitude_table_passes_through_the_printed_points():
    # Sport Rider prints its 2,000 ft factors.
    assert bc.nhra_altitude_factors(2000) == (0.9770, 1.0241)
    # Cycle World prints one conversion: 9.40 s / 154.22 mph at 1,300 ft
    # "equates to 9.269 sec. at 156.42 mph".
    et_f, speed_f = bc.nhra_altitude_factors(1300)
    assert 9.40 * et_f == pytest.approx(9.269, abs=0.002)
    assert 154.22 * speed_f == pytest.approx(156.42, abs=0.02)
    # no correction below the table's first row
    assert bc.nhra_altitude_factors(1199) == (1.0, 1.0)
    assert bc.nhra_altitude_factors(0) == (1.0, 1.0)


def test_profile_corrections_are_the_table_at_the_profile_altitude():
    for name, prof in DATA["profiles"].items():
        corr = prof.get("published_correction")
        if corr is None:
            continue
        feet = prof["set"]["altitude_m"] / 0.3048
        assert (corr["et_factor"], corr["speed_factor"]) == bc.nhra_altitude_factors(
            round(feet)
        ), name


# ── applying conditions ────────────────────────────────────────────────────


def test_riding_gear_is_the_models_figure():
    assert bc.RIDING_GEAR_KG == RiderParams().gear_mass_kg


def test_set_keys_are_fields_of_the_environment():
    fields = set(EnvironmentParams.__dataclass_fields__)
    assert set(bc.ENVIRONMENT_FIELDS) <= fields


def test_applying_conditions_leaves_other_bikes_alone():
    spec = _spec("Suzuki", "GSX-R 1000", 2007)
    plain = spec_to_bike_config(spec)
    shared_env = plain.environment
    before = (shared_env.altitude_m, plain.chassis.rider_mass_kg)
    cond = bc.Conditions(
        "k",
        None,
        {"altitude_m": 609.6, "rider_body_mass_kg": 60.0, "fuel_fraction": 0.5},
    )
    cfg = bc.apply_to_config(spec_to_bike_config(spec), cond)
    assert cfg.environment.altitude_m == 609.6
    assert cfg.chassis.rider_mass_kg == 60.0 + bc.RIDING_GEAR_KG
    assert cfg.chassis.fluid_mass_kg == pytest.approx(
        plain.chassis.fluid_mass_kg - 0.5 * plain.chassis.fuel_mass_kg
    )
    # the objects the catalog shares are untouched
    assert (shared_env.altitude_m, plain.chassis.rider_mass_kg) == before
    assert spec_to_bike_config(spec).environment.altitude_m == before[0]


def test_publish_applies_the_publishers_factors():
    cond = bc.Conditions("k", "p", {}, et_factor=0.9770, speed_factor=1.0241)
    et, trap = bc.publish(10.0, 200.0, cond)
    assert et == pytest.approx(9.770)
    assert trap == pytest.approx(204.82)
    assert bc.publish(10.0, None, cond) == (pytest.approx(9.770), None)


# ── the test bike as measured ──────────────────────────────────────────────

_LB_TO_KG = 0.45359237


def _scale_rows():
    from pathlib import Path

    path = Path(bc.CONDITIONS_PATH).with_name("sport_rider_tables.json")
    rows = json.loads(path.read_text(encoding="utf-8"))["dyno_and_weight"]
    return {(r["manufacturer"], r["printed"], r["issue"]): r for r in rows}


def test_measured_bike_figures_are_the_table_row():
    table = _scale_rows()
    measured = [
        r
        for r in DATA["rows"]
        if "measured_bike" in r
        and r["profile"] != "motorcyclist-lacr"
        and r["measured_bike"].get("source") != "cycle_world_tests.json"
    ]
    # 52 bound Sport Rider rows, and since 2026-12-15 the rows of
    # tests/test_sport_rider_second_tests.py (72; three more second tests on
    # 2026-12-16). Two fewer since the 2026-12-22 audit: the unscored
    # "VTR1000 SP2" 2005 row (G10) and the GSX-S1000GT, a derived row that
    # carried the GSX-S1000F test bike's figures (G8).
    assert len(measured) == 125
    for row in measured:
        assert row["profile"].startswith("sport-rider"), row
        ref = row["measured_bike"]
        src = table[(row["manufacturer"], ref["printed"], ref["issue"])]
        # the dyno row is the issue the quarter mile was printed in
        issues = {i.strip().lstrip("0") for i in ref["issue"].split(",")}
        tested = row["test"].removeprefix("Sport Rider ")
        assert issues & {i.strip().lstrip("0") for i in tested.split(",")}, row
        got = row.get("set", {})
        if "wheel_power_hp" in got:
            assert got["wheel_power_hp"] == src["hp"]
            assert "note" not in src  # swapped hp / torque cells are not used
        if "bike_wet_mass_kg" in got:
            assert got["bike_wet_mass_kg"] == round(src["wet_lb"] * _LB_TO_KG, 1)
            if src["tank_empty_lb"] is not None:
                fuel = (src["wet_lb"] - src["tank_empty_lb"]) * _LB_TO_KG
                assert 8.0 <= fuel <= 18.0, row
        if set(got) != set(bc.BIKE_FIELDS):
            assert ref.get("note"), f"{row}: a figure is left out without a reason"


def test_motorcyclist_measured_weights_are_the_table_row():
    path = bc.CONDITIONS_PATH.with_name("motorcyclist_tables.json")
    table = {
        r["printed"]: r for r in json.loads(path.read_text(encoding="utf-8"))["rows"]
    }
    rows = [r for r in DATA["rows"] if r["profile"] == "motorcyclist-lacr"]
    assert len(rows) == sum(t[6] == "motorcyclist" for t in SECOND_TESTS) == 16
    for row in rows:
        # a Motorcyclist test is a second test of its bike, never the
        # bound row (the pass in BENCHMARKS is another magazine's)
        assert row["test_id"] == "motorcyclist", row
        ref = row["measured_bike"]
        src = table[ref["printed"]]
        assert ref["last_tested"] == src["last_tested"]
        assert row["set"] == {"bike_wet_mass_kg": round(src["wet_lb"] * _LB_TO_KG, 1)}
        # the dyno column is not used: which dyno a row was measured on is
        # printed in colour only
        assert ref.get("note"), row


def test_cycle_world_measured_bikes_are_the_printed_test():
    # scripts/cycle_world_tests.json holds both reads of each printed test
    # and what the row carries; the conditions file must say the same.
    path = bc.CONDITIONS_PATH.with_name("cycle_world_tests.json")
    tests = json.loads(path.read_text(encoding="utf-8"))["rows"]
    by_key = {(t["manufacturer"], t["model"], t["year"]): t for t in tests}
    rows = [
        r
        for r in DATA["rows"]
        if r.get("measured_bike", {}).get("source") == "cycle_world_tests.json"
    ]
    assert len(rows) == sum("set" in t for t in tests) == 28
    for row in rows:
        t = by_key[(row["manufacturer"], row["model"], row["year"])]
        assert t["action"] == "keep" and t["reads"] == 2, row
        assert row["measured_bike"]["issue"] == t["issue"], row
        assert row["set"] == t["set"], row
        # the bike's weight is a full tank, or the test's stated fill
        wet = row["set"].get("bike_wet_mass_kg")
        if wet is not None:
            assert 120.0 <= wet <= 330.0, row
        if set(row["set"]) & set(bc.BIKE_FIELDS) != set(bc.BIKE_FIELDS):
            assert row["measured_bike"].get("note"), f"{row}: a figure left out"
    # every corrected row in BENCHMARKS is the printed figure
    bench = {(b[0], b[1], b[2]): b for b in BENCHMARKS}
    for t in tests:
        key = (t["manufacturer"], t["model"], t["year"])
        if t["action"] == "remove":
            before = t["row_before"]
            assert (
                t["manufacturer"],
                t["model"],
                before["year"],
                before["et"],
                before["trap_kmh"],
                before["source"],
            ) not in set(BENCHMARKS), t
            continue
        after = t["row_after"]
        assert bench[key][3:] == (after["et"], after["trap_kmh"], after["source"]), t
        # a corrected label keeps the source quality and timing basis
        old = t["row_before"]["source"]
        if "cycle world" not in old.lower():
            # an aggregator's copy of a Cycle World figure, re-cited to the
            # printed test (Vitpilen 701, 2/18): the magazine tier
            assert sweep_lib.source_quality(after["source"]) == (0.7, "magazine"), t
            assert after["et"] == t["row_before"]["et"], t
            continue
        for fn in (
            sweep_lib.source_quality,
            sweep_lib.timing_convention_meta,
            sweep_lib.trap_convention,
        ):
            assert fn(after["source"]) == fn(old), (t["model"], fn.__name__)


def test_cycle_world_rows_not_found_are_labelled_unverified():
    # A Cycle World citation that is in neither the print archive nor a
    # readable web copy keeps its figures but not a measured row's weight.
    path = bc.CONDITIONS_PATH.with_name("cycle_world_tests.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    printed = {(t["manufacturer"], t["model"], t["year"]) for t in data["rows"]}
    bench = {(b[0], b[1], b[2]): b for b in BENCHMARKS}
    missing = data["not_found"]["rows"]
    assert len(missing) == 10
    for t in missing:
        key = (t["manufacturer"], t["model"], t["year"])
        assert key not in printed, key
        src = bench[key][5]
        assert src == t["source"], key
        weight, label = sweep_lib.source_quality(src)
        assert label in ("unverified", "platform_substitution"), key
        assert weight <= 0.5, key
        # the label keeps the row's timing basis
        for fn in (sweep_lib.timing_convention_meta, sweep_lib.trap_convention):
            assert fn(src) == fn(t["source_before"]), (key, fn.__name__)


def test_a_measured_weight_is_what_the_sim_carries():
    spec = _spec("Suzuki", "GSX-R 1000", 2009)
    cfg = spec_to_bike_config(spec)
    rider = cfg.chassis.rider_mass_kg
    cond = bc.Conditions("k", None, {"bike_wet_mass_kg": 222.2})
    bc.apply_to_config(cfg, cond)
    assert cfg.chassis.dry_mass_kg + cfg.chassis.fluid_mass_kg == pytest.approx(222.2)
    assert cfg.chassis.rider_mass_kg == rider


def test_a_measured_power_is_what_the_sim_puts_through_the_wheel():
    spec = _spec("Suzuki", "GSX-R 1000", 2009)
    cfg = spec_to_bike_config(spec)
    before = bc.sim_wheel_power_hp(cfg)
    env = cfg.environment
    bc.apply_to_config(cfg, bc.Conditions("k", None, {"wheel_power_hp": 150.0}))
    assert bc.sim_wheel_power_hp(cfg) == pytest.approx(150.0, abs=0.05)
    assert before != pytest.approx(150.0, abs=1.0)
    assert cfg.environment is env
    # matched on the reference day, then run on the test day: thinner air
    # takes its share of the measured power too
    cfg2 = spec_to_bike_config(spec)
    bc.apply_to_config(
        cfg2, bc.Conditions("k", None, {"wheel_power_hp": 150.0, "altitude_m": 609.6})
    )
    assert bc.sim_wheel_power_hp(cfg2) < 147.0
    # another bike built afterwards still has the catalog's curve
    assert bc.sim_wheel_power_hp(spec_to_bike_config(spec)) == pytest.approx(before)


# ── the sweep ──────────────────────────────────────────────────────────────


@pytest.fixture(scope="module")
def swept():
    """A Sport Rider 2,000 ft row, a strip-timed row with no stated
    conditions, and a row whose source states nothing."""
    picks = [
        # Sport Rider 8/09: 2,000 ft, corrected. (The 2007-2008 bike used
        # here until 2026-12-15 now has a second Sport Rider test, so its
        # score is a mean of two runs.)
        ("Suzuki", "GSX-R 1000", 2009),
        # Otomotifnet: 60 kg tester, 41.62 hp on the tester's dyno
        ("Kawasaki", "Ninja ZX-25R (Indonesia)", 2020),
    ]
    rows = [pws.sweep_bike(i, _spec(*p)) for i, p in enumerate(picks)]
    # one bike whose row states nothing: the first bound bike without a tag
    # and with one test (a bike with several is averaged over them in the
    # headline and scored on its bound row alone on the generic day)
    bm = pws._bench_map()
    for spec in ALL_KNOWN_BIKES:
        rec = {
            "manufacturer": spec.manufacturer,
            "model": spec.model_name,
            "year_from": spec.year_from,
            "year_to": spec.year_to,
        }
        hit = pws.bind(rec, bm, with_key=True)
        if (
            hit is not None
            and hit[4] not in bc.load_conditions()
            and len(pws.tests_for(rec, bm)) == 1
        ):
            rows.append(pws.sweep_bike(len(rows), spec))
            break
    return rows


def test_a_stated_altitude_row_is_run_at_altitude_and_corrected(swept):
    rec = swept[0]
    assert rec["conditions"] == "sport-rider-hpcc"
    # thinner air slows the pass; the publisher's factor then takes off more
    # than the air cost a litre bike, so the printed-style figure is quicker
    # (the test day with the catalog's bike: the row also carries the test
    # bike's own weight and power, which move the pass for other reasons)
    raw = rec["sim_et_test_day"] / 0.9770
    assert raw > rec["sim_et"] + 0.05
    assert rec["sim_et_test_day"] < rec["sim_et"]


def test_a_measured_test_bike_replaces_the_catalogs(swept):
    rec = swept[0]
    cond = bc.conditions_for("Suzuki", "GSX-R 1000", 2009)
    assert cond.settings["bike_wet_mass_kg"] == 208.7
    assert cond.settings["wheel_power_hp"] == 156.2
    # the scored run is the measured bike; the test-day run is the catalog's
    assert rec["sim_et_conditions"] != rec["sim_et_test_day"]
    day = pws.scored_deltas(swept, conditions=pws.CONDITIONS_TEST_DAY)[0]
    full = pws.scored_deltas(swept)[0]
    assert day["delta_s"] == pytest.approx(rec["sim_et_test_day"] - 9.77)
    assert full["delta_s"] == pytest.approx(rec["sim_et_conditions"] - 9.77)
    # the Indonesian row states its test bike's dyno power too (2026-12-10),
    # so it also gets the stated day with the catalog's bike
    assert "sim_et_test_day" in swept[1]
    assert swept[1]["sim_et_conditions"] != swept[1]["sim_et_test_day"]


def test_a_lighter_stated_rider_is_quicker(swept):
    rec = swept[1]
    assert rec["conditions"] == "row"
    # the stated day with the catalog's bike carries only the 60 kg tester
    assert rec["sim_et_test_day"] < rec["sim_et_first_motion"] - 0.03


def test_a_tester_dyno_below_the_catalog_slows_the_run(swept):
    """Otomotif's Dynojet read the ZX-25R at 41.62 hp, below the sim's own
    wheel power for the catalog bike, so the measured bike is slower than the
    catalog bike on the same day."""
    rec = swept[1]
    cond = bc.conditions_for("Kawasaki", "Ninja ZX-25R", 2020)
    assert cond.settings["wheel_power_hp"] == 41.62
    assert rec["sim_et_conditions"] > rec["sim_et_test_day"] + 0.1


def test_a_row_without_stated_conditions_gets_no_second_run(swept):
    rec = swept[2]
    assert "sim_et_conditions" not in rec and "conditions" not in rec


def test_generic_scoring_ignores_stated_conditions(swept):
    stated = pws.scored_deltas(swept)
    generic = pws.scored_deltas(swept, conditions=pws.CONDITIONS_GENERIC)
    assert [s["conditions"] for s in stated] == ["sport-rider-hpcc", "row", None]
    assert [g["conditions"] for g in generic] == [None, None, None]
    # the generic score is the sim's reference-day run against the print
    bm = pws._bench_map()
    te = pws.bind(swept[0], bm)[0]
    assert generic[0]["delta_s"] == pytest.approx(swept[0]["sim_et"] - te)
    assert stated[0]["delta_s"] == pytest.approx(swept[0]["sim_et_conditions"] - te)
    # a row that states nothing scores the same both ways
    assert stated[2]["delta_s"] == generic[2]["delta_s"]


def test_legacy_rules_and_uniform_timing_keep_the_generic_day(swept):
    for kwargs in ({"rules": "legacy"}, {"timing": "1ft"}):
        assert all(s["conditions"] is None for s in pws.scored_deltas(swept, **kwargs))


def test_a_stale_conditions_run_is_not_used(swept):
    # the sweep stored the run for one row; if the bike binds to another row
    # later, the stored run must not be scored against it
    rec = swept[0]
    run = rec["conditions_by_row"][rec["conditions_row"]]
    stale = {
        **rec,
        "conditions_row": "someone|else|1999",
        "conditions_by_row": {"someone|else|1999": run},
    }
    assert pws.scored_deltas([stale])[0]["conditions"] is None


def test_a_sweep_from_before_per_test_runs_still_scores(swept):
    # chunks written before 2026-12-09 hold the bound row's run only, under
    # the flat field names
    rec = {k: v for k, v in swept[0].items() if k != "conditions_by_row"}
    assert pws.scored_deltas([rec])[0]["delta_s"] == pytest.approx(
        pws.scored_deltas([swept[0]])[0]["delta_s"]
    )


# ── the strip's speed trap ─────────────────────────────────────────────────


def test_a_strip_trap_reads_below_the_speed_at_the_line(swept):
    rec = swept[0]
    ratio = rec["sim_trap66_kmh"] / rec["sim_trap_kmh"]
    # a litre bike still gains speed over the last 66 ft
    assert 0.985 < ratio < 0.999


def test_the_trap_convention_follows_the_timing_basis():
    strip = "Sport Rider 7/07 (Cycle World sportbike-performance-numbers, timing-strip)"
    assert sweep_lib.trap_convention(strip) == sweep_lib.TRAP_STRIP_66FT
    assert sweep_lib.trap_convention("MotoStatz (Dragy)") == sweep_lib.TRAP_AT_LINE
    assert sweep_lib.trap_convention("Cycle World 2015") == sweep_lib.TRAP_AT_LINE
    rec = {"sim_trap_kmh": 240.0, "sim_trap66_kmh": 238.3}
    assert sweep_lib.sim_trap_for_convention(rec, strip) == 238.3
    assert sweep_lib.sim_trap_for_convention(rec, "MotoStatz (Dragy)") == 240.0
    # a sweep made before the 66 ft figure existed
    assert sweep_lib.sim_trap_for_convention({"sim_trap_kmh": 240.0}, strip) == 240.0
