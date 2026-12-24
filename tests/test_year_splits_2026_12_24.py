"""The rows split by model year on 24 December 2026 and the catalog labels
corrected with them (reports/rated_power_2026_12.md, section 16)."""

import shutil
import sqlite3
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import patch_2026_12_15_market_splits as splits  # noqa: E402
import patch_2026_12_24_catalog_labels as labels  # noqa: E402

from motoquant.database import MotoQuantDB  # noqa: E402
from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES  # noqa: E402

#: maker and first years of every generation of one bike
GENERATIONS = {
    ("BMW", "S1000XR"): (2020, 2024),
    ("Moto Guzzi", "V85 TT"): (2019, 2021, 2024),
    ("Ducati", "Streetfighter V4S"): (2024, 2025),
    ("Kawasaki", "Ninja H2"): (2015, 2017, 2019),
    ("Suzuki", "SV650X"): (2018, 2021),
    ("Suzuki", "GSX-S750"): (2015, 2017),
    ("Aprilia", "Tuono 1000 R"): (2006, 2007),
    ("Ducati", "999"): (2003, 2005),
    ("KTM", "1190 RC8 R"): (2009, 2011),
    ("Husqvarna", "701 Supermoto"): (2016, 2017),
    ("KTM", "390 Adventure"): (2020, 2025),
    ("KTM", "690 Duke R"): (2012, 2016),
    ("Bajaj", "Pulsar NS400Z"): (2024, 2025),
    ("Hero", "Xpulse 200"): (2019, 2020),
    ("Ducati", "Panigale V4R"): (2019, 2023),
    ("Yamaha", "FJR1300"): (2013, 2016),
}


def _specs(maker, model):
    rows = [
        s for s in ALL_KNOWN_BIKES if s.manufacturer == maker and s.model_name == model
    ]
    return sorted(rows, key=lambda s: s.year_from)


@pytest.fixture(scope="module")
def shipped(tmp_path_factory):
    path = tmp_path_factory.mktemp("splits") / "mq.db"
    shutil.copy(ROOT / "motoquant.db", path)
    return path


@pytest.mark.parametrize("bike, years", GENERATIONS.items(), ids=lambda v: str(v))
def test_generations_follow_each_other_without_a_gap(bike, years):
    rows = _specs(*bike)
    assert tuple(s.year_from for s in rows) == years
    for old, new in zip(rows, rows[1:]):
        assert old.year_to == new.year_from - 1
        assert (old.peak_power_hp, old.gears) != (new.peak_power_hp, new.gears)


def test_every_renamed_and_added_row_is_in_the_shipped_database(shipped):
    con = sqlite3.connect(shipped)
    names = {
        (m, n)
        for m, n in con.execute(
            "SELECT m.name, b.model_name FROM bike_models b"
            " JOIN manufacturers m ON m.id = b.manufacturer_id"
        )
    }
    con.close()
    for maker, old, new, _year_to in splits.RENAMES:
        assert (maker, new) in names
        assert (maker, old) not in names


def test_the_fjr1300_gained_a_sixth_gear_in_2016():
    assert [s.gears for s in _specs("Yamaha", "FJR1300")] == [5, 6]


def test_the_990_rc_r_is_a_sport_bike_and_the_patch_runs_once(shipped):
    query = "SELECT category FROM bike_models WHERE model_name LIKE '990 RC R%'"
    con = sqlite3.connect(shipped)
    assert con.execute(query).fetchall() == [("sport",)]
    con.execute(
        "UPDATE bike_models SET category = 'naked' WHERE model_name LIKE '990 RC R%'"
    )
    con.commit()
    con.close()
    db = MotoQuantDB(db_path=str(shipped))
    db.connect()
    try:
        assert labels.apply(db) == ["KTM 990 RC R (2025): naked -> sport"]
        assert labels.apply(db) == []
    finally:
        db.close()


def test_the_rsv4_factory_carries_only_the_printed_wet_weight():
    (spec,) = [
        s
        for s in ALL_KNOWN_BIKES
        if s.manufacturer == "Aprilia"
        and s.wet_mass_kg == 204.0
        and s.year_from == 2025
    ]
    assert spec.dry_mass_kg is None
