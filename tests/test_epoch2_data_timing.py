"""2026-10 epoch, round 2 — per-source timing convention of the ET corpus.

A published ET is timed either from the drag-strip start beam (``rollout_1ft``:
the first foot of travel is not timed) or from first detected motion
(``first_motion``: the Racelogic default). ``scripts/sweep_lib`` classifies
every benchmark source and exposes the ``rollout_m`` each row must be simmed
with; these tests pin the classifier, the per-row corpus table (including the
rows whose convention could NOT be established and so carry the default), and
that the value actually reaches ``run()``.
"""

from __future__ import annotations

import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from motoquant.constants import ROLLOUT_M  # noqa: E402
from motoquant.engine_select import make_engine  # noqa: E402
from motoquant.scraper.importer import spec_to_bike_config  # noqa: E402
from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES  # noqa: E402
from scripts import sweep_lib as SL  # noqa: E402
from scripts.validation_sweep import BENCHMARKS  # noqa: E402

RO, FM = SL.TIMING_ROLLOUT_1FT, SL.TIMING_FIRST_MOTION


def test_rollout_constant_matches_the_engine():
    assert SL.ROLLOUT_1FT_M == ROLLOUT_M == 0.3048
    assert SL.TIMING_ROLLOUT_M == {RO: ROLLOUT_M, FM: 0.0}
    assert SL.SIM_ET_KEY == {RO: "sim_et", FM: "sim_et_first_motion"}


@pytest.mark.parametrize(
    "src,conv,basis",
    [
        # explicit statements in the label win over every outlet rule
        ("Some GPS test (timed from first motion)", FM, "label"),
        ("Racelogic test, Indonesia (1-ft rollout enabled)", RO, "label"),
        ("VBox run, no rollout", FM, "label"),
        # derived / estimated rows: no timed run, default applies (the VBox
        # token inside a DERIVED label must not make it first_motion)
        ("DERIVED (0-100 ~9-10s x1.6 2V VBox, IndianAutosBlog)", RO, "derived"),
        ("Corner Speed 2026 prose estimate (low-12s)", RO, "derived"),
        # drag-strip beam timing
        ("Cycle World 2005 (timing-strip)", RO, "strip_beam"),
        ("HDForums timeslip 2021", RO, "strip_beam"),
        ("Australian Motorcycle News dragstrip test (magazine)", RO, "strip_beam"),
        # Racelogic device default in the Indonesian outlets
        (
            "Otomotif Racelogic instrumented 402m comparo (Indonesia)",
            FM,
            "device_default",
        ),
        (
            "Otomotifnet VBox/Racelogic (instrumented 0-402m 15.5s)",
            FM,
            "device_default",
        ),
        ("Indonesian VBox test 2017 (instrumented)", FM, "device_default"),
        # a Racelogic test with no Indonesian outlet is NOT assumed first motion
        ("Racelogic VBox test (US magazine)", RO, "undocumented"),
        # Dragy (incl. MotoStatz, which tests with Dragy)
        ("MotoStatz 2021 (Dragy, stock instrumented)", RO, "device_default_reported"),
        ("MotoStatz GPS test (instrumented)", RO, "device_default_reported"),
        (
            "Dragy GPS 2021 (Sport mode, stock instrumented)",
            RO,
            "device_default_reported",
        ),
        # inSella: an on-board logger from standstill, no start beam
        (
            "inSella instrumented 0-400 m test, Corrsys-Datron DAS-1 (Italy, 2013 bike)",
            FM,
            "onboard_logger",
        ),
        # North-American magazines
        ("Sport Rider 2009", RO, "na_magazine"),
        ("Motorcycle Consumer News 2012", RO, "na_magazine"),
        ("Cycle magazine 12/1985", RO, "na_magazine"),
        # nothing documented
        ("FastestLaps 2024", RO, "undocumented"),
        ("MCN 2015", RO, "undocumented"),
        ("", RO, "undocumented"),
    ],
)
def test_classifier(src, conv, basis):
    assert SL.timing_convention_meta(src) == (conv, basis)
    assert SL.timing_convention(src) == conv
    assert SL.rollout_m_for_source(src) == SL.TIMING_ROLLOUT_M[conv]


# ── corpus table ──────────────────────────────────────────────────────────

#: every corpus row scored from first motion (Racelogic devices, Indonesian
#: outlets, no documented rollout setting).
FIRST_MOTION_ROWS = {
    ("Bajaj", "Pulsar NS200", 2012),
    ("KTM", "Duke 250", 2017),
    # 2026-12-16: the 2016 test of the first-generation Duke 250 keeps its
    # own year; the 2017 row is the New Duke 250's test.
    ("KTM", "Duke 250", 2016),
    ("TVS", "Apache RTR 200 4V", 2016),
    ("Yamaha", "MT-15 (Indonesia)", 2019),
    ("Honda", "CBR250RR", 2017),
    ("Yamaha", "YZF-R25", 2015),
    ("Yamaha", "MT-25", 2015),
    ("Kawasaki", "Ninja ZX-25R", 2020),
    # 2026-12-10: Indonesian Racelogic tests of unbenchmarked catalog bikes
    ("Kawasaki", "Ninja RR Mono 250", 2014),
    ("Honda", "CBR150R", 2022),
    ("Yamaha", "YZF-R15M", 2022),
    # 2026-12-10 round 3: three more Otomotif/GridOto tests.
    ("Yamaha", "XSR155", 2020),
    ("Honda", "CB150R StreetFire", 2021),
    ("Yamaha", "YZF-R15 V2", 2014),
    # 2026-12-15: a third MT-15 test and Indonesian 150 cc commuters.
    ("Yamaha", "MT-15 (Indonesia)", 2021),
    ("Yamaha", "Y15ZR", 2015),
    ("Yamaha", "Y15ZR", 2016),
    ("Suzuki", "Raider R150 Fi", 2016),
    ("Honda", "Sonic 150R", 2016),
    ("Honda", "Supra GTR 150", 2016),
    # 2026-12-16: GridOto's January 2018 CB150R test.
    ("Honda", "CB150R StreetFire", 2018),
    # 2026-12-16: GridOto's February 2020 Supra GTR 150 test.
    ("Honda", "Supra GTR 150", 2020),
    # 2026-12-15: Otomotif's G 310 GS comparison test.
    ("BMW", "G310GS", 2020),
    # 2026-12-15: Otomotif's CB650F and GridOto's Gixxer SF 250 tests.
    ("Honda", "CB650F", 2015),
    ("Suzuki", "Gixxer SF 250", 2022),
    # 2026-12-15: Otomotif's Meteor 350 test.
    ("Royal Enfield", "Meteor 350", 2021),
    # 2026-12-15: Otomotif's CBR250RR SP Quick Shifter test.
    ("Honda", "CBR250RR SP", 2020),
    # 2026-12-24: OtoRider's Classic 350 and Otomotif's Versys 650 tests
    # (scripts/duet_measured_tests.json).
    ("Royal Enfield", "Classic 350", 2022),
    ("Kawasaki", "Versys 650", 2015),
    # 2027-01-02: Otomotif's G 310 R test (scripts/duet_measured_tests_2027_01.json).
    ("BMW", "G310R", 2017),
}

#: every corpus row tested by the ZigWheels / BikeDekho team in India (a
#: Racelogic VBox, no rollout stated: the device default, first motion;
#: 2026-12-24, scripts/duet_measured_tests.json).
INDIA_VBOX_ROWS = {
    ("Bajaj", "Pulsar NS 200", 2017),
    ("Bajaj", "Dominar 400", 2019),
    ("Honda", "CB 300R", 2019),
    ("Bajaj", "Pulsar F250", 2021),
    ("Suzuki", "Gixxer 250", 2019),
    ("Yamaha", "FZ25", 2017),
    ("KTM", "Duke 250", 2018),
    # 2027-01-02 (scripts/duet_measured_tests_2027_01.json)
    ("Bajaj", "Pulsar NS160", 2017),
    ("Honda", "Hornet 2.0", 2020),
}

#: every corpus row timed by inSella's on-board logger from standstill
#: (2026-12-15: its 0-400 m tests, scripts/insella_tests.json).
ONBOARD_LOGGER_ROWS = {
    ("KTM", "Duke 390", 2013),
    ("Suzuki", "V-Strom 1050", 2023),
    ("KTM", "390 Adventure", 2021),
    ("Royal Enfield", "Himalayan 411", 2018),
    ("Royal Enfield", "Himalayan 450", 2024),
    ("Royal Enfield", "Guerrilla 450", 2025),
    ("Royal Enfield", "Hunter 350", 2025),
    ("Triumph", "Speed 400", 2024),
    ("Honda", "XL750 Transalp", 2023),
    ("Triumph", "Tiger 900 Rally", 2020),
    ("Moto Guzzi", "V85 TT", 2019),
    ("Moto Guzzi", "V85 TT", 2024),  # the V85 Strada, a platform row
    ("Aprilia", "Tuareg 660", 2022),
    ("Yamaha", "Tenere 700", 2022),
    ("Yamaha", "Tenere 700", 2023),
    # 2026-12-15 second batch: cruisers, mid twins, singles, touring, ZX-4RR.
    ("Royal Enfield", "Super Meteor 650", 2023),
    ("Royal Enfield", "Interceptor 650", 2019),
    ("Indian", "Challenger", 2021),
    ("Royal Enfield", "Scram 411", 2022),
    ("Honda", "CMX500 Rebel", 2017),
    ("Honda", "CL500", 2023),
    ("Ducati", "Diavel 1260 S", 2020),
    ("Benelli", "Leoncino 500", 2018),
    ("Benelli", "502C", 2020),
    ("Honda", "X-ADV 750", 2025),
    ("Honda", "CB350RS", 2025),
    ("BMW", "F850GS", 2020),
    ("BMW", "R 1250 RT", 2022),
    ("CFMoto", "450MT", 2024),
    ("Kawasaki", "Ninja ZX-4RR", 2026),
    # 2026-12-15 third batch: retro and naked twins, adventure bikes, triples.
    ("BMW", "S1000XR", 2020),
    ("BMW", "R 1300 GS", 2024),
    ("Aprilia", "Tuono 457", 2025),
    ("Honda", "CB750 Hornet", 2023),
    ("Honda", "CB1000R", 2021),
    ("Triumph", "Daytona 660", 2024),
    ("Triumph", "Trident 660", 2021),
    ("Triumph", "Speed Twin 1200", 2020),
    ("BMW", "F900R", 2021),
    ("Kawasaki", "W800", 2020),
    ("Ducati", "Streetfighter V2", 2022),
    ("Suzuki", "GSX-8R", 2025),
    ("Suzuki", "GSX-8S", 2023),
    ("Kawasaki", "Z800", 2013),
    ("Triumph", "Bonneville T100", 2018),
    ("CFMoto", "675SR-R", 2025),
    ("CFMoto", "800NK", 2024),
    ("Yamaha", "MT-07 (2025-2026)", 2025),
    # 2026-12-21: the Speed Twin 1200 split binds inSella's 2023 test to the
    # 2021-2024 row (reports/rated_power_2026_12.md section 11).
    ("Triumph", "Speed Twin 1200", 2023),
    # 2026-12-24: the R 1250 GS Exclusive test (Duet task 3).
    ("BMW", "R 1250 GS", 2019),
    # 2027-01-02: the GK350 test (Duet, scripts/duet_measured_tests_2027_01.json).
    ("Zontes", "GK350 (2022-2026)", 2022),
}

#: Bennetts BikeSocial's runway tests with an on-board GPS datalogger: first
#: motion on the same basis, over a quarter mile (2026-12-24).
RUNWAY_LOGGER_ROWS = {
    ("Suzuki", "Hayabusa", 2021),
    ("BMW", "R 1250 GS", 2023),
}

#: print road tests that time a standing 400 m and name no convention: the
#: default rollout, scored on the 400 m split (2026-12-24; Motociclismo and
#: InMoto, Italy).
PRINT_400M_ROWS = {
    ("Yamaha", "RD500LC", 1984),
    ("Aprilia", "RS250", 1998),
    ("Suzuki", "RGV250 Gamma", 1991),
    # 2026-12-25: Motosprint's own 0-400 m in place of an archive table figure
    ("Honda", "NS400R", 1985),
    # 2027-01-02: MOTO (Greece) road tests, which time 0-400 m and name no
    # device (scripts/duet_measured_tests_2027_01.json)
    ("Honda", "CB500X", 2019),
    ("QJ Motor", "SRK 400", 2023),
}

#: rows whose timing convention could NOT be established (aggregators,
#: second-hand citations, UK MCN tests with an undocumented device setting):
#: they carry the default rollout_1ft. Pinned so a change is deliberate.
UNDOCUMENTED_ROWS = {
    ("Kawasaki", "ZZR1400", 2006),
    ("Royal Enfield", "Continental GT 650", 2020),
    ("TVS", "Apache RR 310", 2020),
    ("Honda", "CBR 250R", 2011),
    ("Benelli", "302R", 2017),
    ("Benelli", "TNT 600i", 2014),
    ("Aprilia", "RS 457", 2024),
    ("Ducati", "Diavel V4", 2023),
    ("Suzuki", "V-Strom 1050", 2020),
    ("Kawasaki", "750 H2 Mach IV", 1972),
    ("Kawasaki", "Versys 650", 2017),
    ("Kawasaki", "W800", 2020),
    ("KTM", "690 Duke R", 2014),
    ("Yamaha", "SR400", 2015),
    ("Suzuki", "V-Strom 800DE", 2023),
    ("Suzuki", "SV650X", 2019),
    ("Indian", "Scout Bobber", 2025),
    # 2027-01-02: Bike India's 2010 road test names no device
    ("TVS", "Apache RTR 180", 2010),
}
# 2027-01-02: the Ninja H2 2015 row left this list when it was re-cited to
# Cycle World's 11/15 test (a US magazine), and the 990 RC R's when its
# Corner Speed figure was relabelled as the estimate the page says it is
# (scripts/duet_measured_tests_2027_01.json).
# 2026-12-24: four rows left this list when they were re-cited to the Cycle
# World tests their aggregators copied (R1200GS 2014, Continental GT 650
# 2019, RC30, 701 Supermoto); the 400 m print tests join it.
UNDOCUMENTED_ROWS |= PRINT_400M_ROWS


def _keyed(basis=None, conv=None):
    out = set()
    for b in BENCHMARKS:
        c, bs = SL.timing_convention_meta(b[5])
        if (basis is None or bs == basis) and (conv is None or c == conv):
            out.add((b[0], b[1], b[2]))
    return out


def test_first_motion_rows_are_exactly_the_indonesian_and_insella_tests():
    assert _keyed(conv=FM) == (
        FIRST_MOTION_ROWS | INDIA_VBOX_ROWS | ONBOARD_LOGGER_ROWS | RUNWAY_LOGGER_ROWS
    )
    assert _keyed(basis="device_default") == FIRST_MOTION_ROWS | INDIA_VBOX_ROWS
    assert _keyed(basis="onboard_logger") == ONBOARD_LOGGER_ROWS | RUNWAY_LOGGER_ROWS
    assert INDIA_VBOX_ROWS == {
        (b[0], b[1], b[2])
        for b in BENCHMARKS
        if SL.source_family(b[5]) == "ZigWheels and BikeDekho"
    }


def test_undocumented_rows_are_pinned():
    assert _keyed(basis="undocumented") == UNDOCUMENTED_ROWS


def test_every_row_has_a_known_basis():
    bases = {SL.timing_convention_meta(b[5])[1] for b in BENCHMARKS}
    assert bases <= {
        "label",
        "strip_beam",
        "device_default",
        "device_default_reported",
        "onboard_logger",
        "na_magazine",
        "derived",
        "undocumented",
    }


# ── distance ──────────────────────────────────────────────────────────────


@pytest.mark.parametrize(
    "src,dist,key",
    [
        ("Sport Rider 2009", SL.QUARTER_MILE_M, "sim_et"),
        (
            "Otomotif Racelogic instrumented 402m test (Indonesia, 5/2021)",
            SL.QUARTER_MILE_M,
            "sim_et_first_motion",
        ),
        (
            "inSella instrumented 0-400 m test, Leane-Suchy GPS (Italy, 2024 bike)",
            400.0,
            "sim_et_400m_first_motion",
        ),
        ("Some magazine 0-400m test (timing-strip)", 400.0, "sim_et_400m"),
        # a 0-100 km/h time is not a distance, and "10-400 m" is not a start
        ("DERIVED from 0-100 (bikewale 2023)", SL.QUARTER_MILE_M, "sim_et"),
        ("roll-on 10-400 m (magazine)", SL.QUARTER_MILE_M, "sim_et"),
    ],
)
def test_distance_for_source(src, dist, key):
    assert SL.distance_for_source(src) == dist
    assert SL.sim_et_key(src) == key


def test_the_400_m_rows_are_insellas_and_the_print_tests():
    rows = {
        (b[0], b[1], b[2])
        for b in BENCHMARKS
        if SL.distance_for_source(b[5]) != SL.QUARTER_MILE_M
    }
    # inSella's, and since 2026-12-24 three Italian print tests
    assert rows == ONBOARD_LOGGER_ROWS | PRINT_400M_ROWS


def test_a_400_m_row_reads_the_400_m_split_and_never_the_quarter():
    src = "inSella instrumented 0-400 m test, Leane-Suchy GPS (Italy, 2024 bike)"
    rec = {"sim_et": 15.0, "sim_et_first_motion": 15.3, "sim_trap_kmh": 140.0}
    assert SL.sim_et_for_convention(rec, src) is None
    assert SL.sim_trap_for_convention(rec, src) is None
    rec.update(sim_et_400m=14.6, sim_et_400m_first_motion=14.9, sim_v400m_kmh=139.5)
    assert SL.sim_et_for_convention(rec, src) == 14.9
    assert SL.sim_trap_for_convention(rec, src) == 139.5


@pytest.mark.skipif(
    os.environ.get("MOTOQUANT_ENGINE", "auto") == "python",
    reason="spot-check on the selected engine",
)
def test_timed_split_is_the_quarter_mile_split_or_the_400_m_split():
    spec = next(
        s
        for s in ALL_KNOWN_BIKES
        if (s.manufacturer, s.model_name) == ("Triumph", "Speed 400")
    )
    r = make_engine(spec_to_bike_config(spec)).run(
        use_adaptive_dt=False, max_time=26.0, rollout_m=0.0
    )
    q = SL.timed_split(r, "Sport Rider 2009")
    assert q == (float(r.time_quarter), float(r.speed_quarter * 3.6))
    m400 = SL.timed_split(r, "inSella instrumented 0-400 m test (Italy, 2024 bike)")
    t, v = r.split_at(400.0)
    assert m400 == (float(t), float(v * 3.6))
    # 2.3 m short of the quarter mile: quicker, and slower at the line
    assert q[0] - 0.12 < m400[0] < q[0] and m400[1] < q[1]


def test_sim_et_for_convention_never_substitutes():
    rec = {"sim_et": 15.0}
    fm_src = "Otomotif Racelogic instrumented 402m comparo (Indonesia)"
    assert SL.sim_et_for_convention(rec, "Sport Rider 2009") == 15.0
    assert SL.sim_et_for_convention(rec, fm_src) is None
    rec["sim_et_first_motion"] = 15.3
    assert SL.sim_et_for_convention(rec, fm_src) == 15.3


# ── the convention reaches the engine ─────────────────────────────────────


def _spec(model):
    hits = [s for s in ALL_KNOWN_BIKES if s.model_name == model]
    assert len(hits) == 1, model
    return hits[0]


def test_first_motion_rollout_reaches_the_run():
    """The per-row ``rollout_m`` changes the timed ET through the production
    engine: from first motion the bike also times its first foot, so the ET
    is longer (and the finish is the same physical distance from the beam)."""
    spec = _spec("Ninja ZX-25R (Indonesia)")
    bm = SL.build_bench_map(BENCHMARKS)
    _, _, src = SL.bind_benchmark_for_record(
        spec.manufacturer, spec.model_name, spec.year_from, spec.year_to, bm
    )
    assert SL.timing_convention(src) == FM
    cfg = spec_to_bike_config(spec)
    et_fm = (
        make_engine(cfg)
        .run(max_time=26.0, rollout_m=SL.rollout_m_for_source(src))
        .time_quarter
    )
    et_ro = make_engine(cfg).run(max_time=26.0).time_quarter
    assert et_fm > et_ro + 0.1


def test_sweep_with_clusters_scores_first_motion_rows_on_their_own_run(
    tmp_path, monkeypatch
):
    """scripts/sweep_with_clusters.py runs a rollout_m=0.0 sim for a row
    bound to a first-motion benchmark and scores it on that run."""
    import json

    from scripts import sweep_with_clusters as swc

    specs = [_spec("Ninja ZX-25R (Indonesia)"), _spec("Ninja 400")]
    monkeypatch.setattr(swc, "ALL_KNOWN_BIKES", specs)
    out = tmp_path / "swc.json"
    assert swc.run_sweep(str(out)) == 0
    rows = {
        r["model"]: r
        for r in json.loads(out.read_text())["results"]
        if r.get("kind") == "catalog"
    }
    zx = rows["Ninja ZX-25R (Indonesia)"]
    assert zx["timing_convention"] == FM
    assert zx["sim_et_first_motion"] > zx["sim_et"]
    assert zx["delta_et"] == pytest.approx(zx["sim_et_first_motion"] - zx["bench_et"])
    n4 = rows["Ninja 400"]
    assert n4["timing_convention"] == RO
    assert "sim_et_first_motion" not in n4
    assert n4["delta_et"] == pytest.approx(n4["sim_et"] - n4["bench_et"])
