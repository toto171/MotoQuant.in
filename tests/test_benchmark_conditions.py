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
from scripts.validation_sweep import BENCHMARKS

DATA = json.loads(bc.CONDITIONS_PATH.read_text(encoding="utf-8"))
ROW_KEYS = {bc.row_key(b[0], b[1], b[2]) for b in BENCHMARKS}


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
        bc.row_key(r["manufacturer"], r["model"], r["year"]) for r in DATA["rows"]
    ]
    assert len(listed) == len(set(listed)), "a row is listed twice"
    missing = sorted(set(listed) - ROW_KEYS)
    assert missing == [], f"conditions for rows that do not exist: {missing}"


def test_the_file_loads_and_covers_the_magazine_eras():
    loaded = bc.load_conditions()
    assert len(loaded) == len(DATA["rows"]) >= 55
    tags = {c.tag for c in loaded.values()}
    assert {
        "sport-rider-hpcc",
        "sport-rider-fontana-buttonwillow",
        "cycle-world-high-desert",
    } <= tags


def _evidence_blocks():
    for name, prof in DATA["profiles"].items():
        yield f"profile {name}", prof
    for row in DATA["rows"]:
        if "set" in row or "published_correction" in row:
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


# ── the sweep ──────────────────────────────────────────────────────────────


@pytest.fixture(scope="module")
def swept():
    """A Sport Rider 2,000 ft row, a strip-timed row with no stated
    conditions, and a row whose source states nothing."""
    picks = [
        ("Suzuki", "GSX-R 1000", 2007),  # Sport Rider 7/07: 2,000 ft, corrected
        ("Kawasaki", "Ninja ZX-25R (Indonesia)", 2020),  # Otomotifnet: 60 kg tester
    ]
    rows = [pws.sweep_bike(i, _spec(*p)) for i, p in enumerate(picks)]
    # one bike whose row states nothing: the first bound bike without a tag
    bm = pws._bench_map()
    for spec in ALL_KNOWN_BIKES:
        rec = {
            "manufacturer": spec.manufacturer,
            "model": spec.model_name,
            "year_from": spec.year_from,
            "year_to": spec.year_to,
        }
        hit = pws.bind(rec, bm, with_key=True)
        if hit is not None and hit[4] not in bc.load_conditions():
            rows.append(pws.sweep_bike(len(rows), spec))
            break
    return rows


def test_a_stated_altitude_row_is_run_at_altitude_and_corrected(swept):
    rec = swept[0]
    assert rec["conditions"] == "sport-rider-hpcc"
    # thinner air slows the pass; the publisher's factor then takes off more
    # than the air cost a litre bike, so the printed-style figure is quicker
    raw = rec["sim_et_conditions"] / 0.9770
    assert raw > rec["sim_et"] + 0.05
    assert rec["sim_et_conditions"] < rec["sim_et"]


def test_a_lighter_stated_rider_is_quicker(swept):
    rec = swept[1]
    assert rec["conditions"] == "row"
    assert rec["sim_et_conditions"] < rec["sim_et_first_motion"] - 0.03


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
    rec = {**swept[0], "conditions_row": "someone|else|1999"}
    assert pws.scored_deltas([rec])[0]["conditions"] is None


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
