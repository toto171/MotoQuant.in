"""inSella's 0-400 m tests (2026-12-15): the rows in the corpus are the
printed figures, read twice (scripts/insella_tests.json), and they are
scored the way inSella timed them: over 400 m, from first motion.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pytest

from scripts import phys_weighted_sweep as pws, sweep_lib
from scripts.validation_sweep import BENCHMARKS, SECOND_TESTS

ROOT = Path(__file__).resolve().parent.parent
DATA = json.loads((ROOT / "scripts" / "insella_tests.json").read_text("utf-8"))
USED = [r for r in DATA["rows"] if r["decision"] in ("benchmark", "second_test")]
MEASURED = (
    "vmax_kmh",
    "t400_s",
    "t1000_s",
    "t0_100_s",
    "ripresa400_s",
    "ripresa1000_s",
    "wheel_cv",
    "wheel_kw",
    "wheel_rpm",
    "brake_100_m",
)


def _corpus_rows():
    """Every inSella row in BENCHMARKS and SECOND_TESTS as
    ``(manufacturer, model, year, et, trap, source, test_id)``."""
    rows = [(*b, None) for b in BENCHMARKS if "insella" in b[5].lower()]
    rows += [t for t in SECOND_TESTS if "insella" in t[5].lower()]
    return rows


def test_both_reads_agree_on_every_measured_figure():
    for r in DATA["rows"]:
        a, b = r["reads"]["first_read"], r["reads"]["second_read"]
        assert r["measured_figures_agree"], r["url"]
        for k in MEASURED:
            assert a[k] == b[k], (r["url"], k)


def test_the_corpus_rows_are_the_json_rows():
    want = {
        (
            r["manufacturer"],
            r["model"],
            r["year"],
            r["row"]["et"],
            r["row"]["trap_kmh"],
            r["row"]["source"],
            r["row"]["test_id"],
        )
        for r in USED
    }
    assert set(_corpus_rows()) == want
    for r in USED:
        # the row's time is the printed 0-400 m time, and no speed at 400 m
        # is printed
        assert r["row"]["et"] == r["reads"]["first_read"]["t400_s"]
        assert r["row"]["trap_kmh"] == 0.0
        # second tests are in SECOND_TESTS, the rest in BENCHMARKS
        assert (r["row"]["test_id"] == "insella") == (r["decision"] == "second_test")


def test_a_reprinted_table_is_not_a_second_test():
    tables = {}
    for r in DATA["rows"]:
        if r["decision"] in ("benchmark", "second_test", "same_pass"):
            key = tuple(r["reads"]["first_read"][k] for k in MEASURED)
            tables.setdefault(key, []).append(r["decision"])
    for decisions in tables.values():
        assert sum(d != "same_pass" for d in decisions) == 1, decisions


def test_no_bike_is_scored_on_another_bikes_table():
    # inSella has printed one bike's table on another bike's page: the Bear
    # 650 page (2025) carries the 2019 Interceptor 650 test, every time,
    # speed and braking figure equal and only kW and rpm rounded differently.
    # A table whose top speed, times, roll-ons and braking match a test of a
    # different bike is not that bike's, so it is never used.
    core = (
        "vmax_kmh",
        "t400_s",
        "t1000_s",
        "t0_100_s",
        "ripresa400_s",
        "ripresa1000_s",
        "brake_100_m",
    )
    bikes = {}
    for r in DATA["rows"]:
        key = tuple(r["reads"]["first_read"][k] for k in core)
        bikes.setdefault(key, []).append(r)
    for rows in bikes.values():
        models = {(r["manufacturer"], r["model"]) for r in rows}
        if len(models) > 1:
            used = [r for r in rows if r["decision"] in ("benchmark", "second_test")]
            assert len({(r["manufacturer"], r["model"]) for r in used}) <= 1, [
                r["url"] for r in rows
            ]
            assert any(r["decision"] == "excluded" for r in rows), [
                r["url"] for r in rows
            ]
    bear = next(r for r in DATA["rows"] if r["model"] == "Bear 650")
    assert bear["decision"] == "excluded"


def _t400_consistency():
    """``{table: (rows, z)}``: for each distinct inSella table, how far its
    0-400 m sits from what its own 0-100 km/h and 0-1000 m predict, in robust
    standard deviations of a linear fit over every other table (leave one
    out). A 0-400 m under 5 s is no road bike's (the NT1100's "2,1") and is
    left out of the fits. A table whose 0-100 km/h or 0-1000 m lies outside
    the range of every other table's is left out of the result: the fit has
    nothing to say there (the Hunter 350's 14,5 s to 100 km/h is 5.9 s past
    the next slowest table, and its score moved from -3.4 to -3.7 when the
    CBR 250 R table, the next slowest, joined the fit on 2026-12-24)."""
    tables = {}
    for r in DATA["rows"]:
        fr = r["reads"]["first_read"]
        t400, t100, t1000 = fr["t400_s"], fr["t0_100_s"], fr["t1000_s"]
        if not (t400 and t100 and t1000) or t400 < 5.0:
            continue
        tables.setdefault((t400, t100, t1000, fr["vmax_kmh"]), []).append(r)
    keys = list(tables)
    x = np.array([[1.0, k[1], k[2]] for k in keys])
    y = np.array([k[0] for k in keys])
    out = {}
    for i, k in enumerate(keys):
        others = np.arange(len(keys)) != i
        lo, hi = x[others, 1:].min(axis=0), x[others, 1:].max(axis=0)
        if not ((lo <= x[i, 1:]) & (x[i, 1:] <= hi)).all():
            continue
        beta, *_ = np.linalg.lstsq(x[others], y[others], rcond=None)
        res = y[others] - x[others] @ beta
        sd = 1.4826 * float(np.median(np.abs(res - np.median(res))))
        out[k] = (tables[k], float(y[i] - x[i] @ beta) / sd)
    return out


def test_a_0_400_m_that_does_not_fit_its_own_table_is_not_used():
    # inSella's 0-100 km/h and 0-1000 m pin down its 0-400 m to about 0.17 s
    # across the tables read. A printed 0-400 m more than 3.5 robust standard
    # deviations from what its own table predicts is a misprint, not a test:
    # the TRK 502's 14,4 s sits 5.4 away (its 0-100 and 0-1000 m predict
    # 15.2 s, and it is the slowest Benelli 500 to 100 km/h and over 1000 m
    # but the quickest at 400 m). No table in use is past 3.
    consistency = _t400_consistency()
    assert len(consistency) >= 40
    # the one table in use that the fit cannot judge (see _t400_consistency)
    judged = {r["url"] for rows, _z in consistency.values() for r in rows}
    assert [r["model"] for r in USED if r["url"] not in judged] == ["Hunter 350"]
    for rows, z in consistency.values():
        if abs(z) > 3.5:
            assert all(r["decision"] == "excluded" for r in rows), (
                [r["url"] for r in rows],
                round(z, 1),
            )
    trk = next(r for r in DATA["rows"] if r["model"] == "TRK 502")
    assert trk["decision"] == "excluded"
    trk_z = next(z for rows, z in consistency.values() if trk in rows)
    assert trk_z < -3.5


@pytest.mark.parametrize("row", _corpus_rows(), ids=lambda r: f"{r[1]} {r[2]}")
def test_rows_are_measured_first_motion_400_m_tests(row):
    src = row[5]
    if "platform" in src:  # the V85 Strada, scored on the V85 TT
        assert sweep_lib.source_quality(src) == (0.5, "platform_substitution")
    else:
        assert sweep_lib.source_quality(src) == (1.0, "instrumented")
    assert sweep_lib.timing_convention_meta(src) == ("first_motion", "onboard_logger")
    assert sweep_lib.distance_for_source(src) == sweep_lib.DISTANCE_400M
    assert sweep_lib.sim_et_key(src) == "sim_et_400m_first_motion"
    # a "0-100" in the label would make the row DERIVED (weight 0.1)
    assert "0-100" not in src


def test_every_row_scores_a_catalog_bike():
    from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES

    bm = pws._bench_map()
    scored = set()
    for s in ALL_KNOWN_BIKES:
        rec = {
            "manufacturer": s.manufacturer,
            "model": s.model_name,
            "year_from": s.year_from,
            "year_to": s.year_to,
        }
        for t in pws.tests_for(rec, bm):
            if "insella" in t[2].lower():
                scored.add(t[4])
                # the bike's model years hold the tested year
                year = int(t[4].split("|")[2])
                assert s.year_from <= year <= (s.year_to or s.year_from), rec
    from scripts.benchmark_conditions import row_key

    want = {row_key(r[0], r[1], r[2], r[6]) for r in _corpus_rows()}
    assert scored == want


def test_the_world_raid_is_not_scored_against_the_tenere_700():
    from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES

    wr = next(s for s in ALL_KNOWN_BIKES if "World Raid" in s.model_name)
    hit = sweep_lib.bind_benchmark_for_record(
        wr.manufacturer, wr.model_name, wr.year_from, wr.year_to, pws._bench_map()
    )
    assert hit is None or "insella" not in hit[2].lower()


def test_the_2025_mt07_row_scores_only_the_2025_bike():
    """The 2025 MT-07 has a new frame. The row is named "MT-07 (2025-2026)"
    so that it binds the 2025-26 entry and not the 2018-24 MT-07, whose
    years end before it. (Until December 2026 the catalog also carried an
    "MT-07 SP" for 2021-26; Yamaha sold none, and it was removed.)"""
    from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES

    bm = pws._bench_map()

    def srcs(name):
        s = next(b for b in ALL_KNOWN_BIKES if b.model_name == name)
        rec = {
            "manufacturer": s.manufacturer,
            "model": s.model_name,
            "year_from": s.year_from,
            "year_to": s.year_to,
        }
        return [t[2] for t in pws.tests_for(rec, bm)]

    assert all("insella" not in src.lower() for src in srcs("MT-07"))
    assert any("insella" in src.lower() for src in srcs("MT-07 (2025-2026)"))
