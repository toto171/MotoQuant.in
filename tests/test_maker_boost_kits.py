"""Superchargers their maker lists for a catalog bike (mod audit section 62),
and a turbo row naming a kit no maker sells, now the kit a maker does sell
for the same bike (section 64).

ProCharger's M8 Touring kit 1BL600-XX fits the 117 cu in Road Glide, writes
the 10 psi ProCharger prints (marked sourced), and no mass change (ProCharger
prints no kit weight). See seed_catalogs/maker_boost_kits.py.
"""

from __future__ import annotations

import json
import logging
import os
import shutil
import sqlite3
import tempfile
from pathlib import Path

import pytest

from motoquant.database.parts_repo import enrich_bike_row_for_fitment
from motoquant.database.seed_catalogs.maker_boost_kits import (
    MAKER_BOOST_KITS,
    REPLACED_BOOST_KITS,
    apply_maker_boost_kits,
    apply_replaced_boost_kits,
    boost_bar,
    row_values,
)
from motoquant.database.seed_catalogs.value_sources import MARK_KEY
from motoquant.parts import is_compatible

_REPO = Path(__file__).resolve().parents[1]
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"

# part -> catalog bikes it fits
FITTED = {
    "PCH-1BL600-M8T": {"Road Glide (2023-2026)"},
    "RCC-GEN3-BUSA-S1": {"Hayabusa (2021-2024)", "Hayabusa 25th Anniversary (2024)"},
}


@pytest.fixture(scope="module")
def db_path():
    return str(_REPO / "motoquant.db")


@pytest.fixture(scope="module")
def bikes(db_path):
    c = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    c.row_factory = sqlite3.Row
    try:
        return [
            enrich_bike_row_for_fitment(c, dict(r))
            for r in c.execute(
                "SELECT bm.*, m.name AS manufacturer FROM bike_models bm "
                "JOIN manufacturers m ON m.id = bm.manufacturer_id"
            )
        ]
    finally:
        c.close()


def _row(db_path, pn):
    c = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    c.row_factory = sqlite3.Row
    try:
        r = c.execute("SELECT * FROM parts WHERE part_number = ?", (pn,)).fetchone()
        return dict(r) if r else None
    finally:
        c.close()


class TestRows:
    def test_boost_is_the_printed_psi(self):
        assert boost_bar("PCH-1BL600-M8T") == pytest.approx(10.0 * 0.0689476, abs=1e-3)
        assert boost_bar("RCC-GEN3-BUSA-S1") == pytest.approx(4.0 * 0.0689476, abs=1e-3)

    def test_rccs_kit_is_a_turbo_with_no_intercooler(self):
        over = json.loads(row_values("RCC-GEN3-BUSA-S1")["param_overrides"])
        assert over == {
            "forced_induction.boost_type": "turbo",
            "forced_induction.target_boost_bar": 0.276,
        }

    def test_shipped_row_matches_the_module_and_fits_the_named_bike(
        self, db_path, bikes
    ):
        for pn, names in FITTED.items():
            row = _row(db_path, pn)
            assert row is not None, pn
            want = row_values(pn)
            for key in ("fitment_rules", "specifications", "param_overrides"):
                assert json.loads(row[key]) == json.loads(want[key]), (pn, key)
            assert row["param_deltas"] is None, pn
            specs = json.loads(row["specifications"])
            assert MARK_KEY not in specs, pn
            assert specs["boost_source"] and specs["maker_part_number"], pn
            fits = {b["model_name"] for b in bikes if is_compatible(row, b)[0]}
            assert fits == names, (pn, fits)

    def test_evidence_records_the_pages(self):
        ev = json.loads(_EVIDENCE.read_text())["maker_boost_kits"]["rows"]
        assert set(ev) == set(MAKER_BOOST_KITS)
        for pn, e in ev.items():
            assert e["read_1"] and e["read_2"], pn
            assert set(e["urls"]) == set(MAKER_BOOST_KITS[pn]["urls"]), pn


class TestApply:
    def test_idempotent_and_restores_a_missing_row(self, db_path):
        tmp = tempfile.mkdtemp(prefix="mq_boost_kits_")
        try:
            path = os.path.join(tmp, "motoquant.db")
            shutil.copyfile(db_path, path)
            c = sqlite3.connect(path)
            assert apply_maker_boost_kits(c, dry_run=True)["added"] == []
            c.execute("DELETE FROM parts WHERE part_number IN ('PCH-1BL600-M8T')")
            c.commit()
            assert apply_maker_boost_kits(c)["added"] == ["PCH-1BL600-M8T"]
            assert apply_maker_boost_kits(c)["unchanged"] == list(MAKER_BOOST_KITS)
            c.close()
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_fresh_seed_carries_the_row(self):
        from motoquant.database.connection import MotoQuantDB
        from motoquant.database.seed import seed_all

        tmp = tempfile.mkdtemp(prefix="mq_boost_seed_")
        logging.disable(logging.WARNING)
        try:
            db = MotoQuantDB(os.path.join(tmp, "fresh.db"))
            db.initialize()
            seed_all(db)
            row = db._conn.execute(
                "SELECT specifications, param_overrides FROM parts "
                "WHERE part_number = 'PCH-1BL600-M8T'"
            ).fetchone()
            db.close()
            want = row_values("PCH-1BL600-M8T")
            assert json.loads(row[0]) == json.loads(want["specifications"])
            assert json.loads(row[1]) == json.loads(want["param_overrides"])
        finally:
            logging.disable(logging.NOTSET)
            shutil.rmtree(tmp, ignore_errors=True)


# section 64 kept the replaced row's boost and mass change; since section 82
# the boost is the 4 psi RCC prints for the 2012-on kit, whose contents hold
# no intercooler (the mass change stays: RCC prints none)
ZX14_KEPT = {
    "param_overrides": {
        "forced_induction.boost_type": "turbo",
        "forced_induction.target_boost_bar": 0.276,
        "forced_induction.turbo_spool_time_s": 0.5,
    },
    "param_deltas": {"chassis.dry_mass_kg": 15.0},
}


class TestReplaced:
    def test_zx14_row_is_rccs_kit_with_its_printed_boost(self, db_path, bikes):
        assert _row(db_path, "GAR-ZX14R-TURBO") is None
        row = _row(db_path, "RCC-ZX14-S1")
        assert row is not None
        assert row["id"] == 97
        assert row["brand"] == "RCC Turbos"
        assert row["price_usd"] == 6100.0
        for key, want in ZX14_KEPT.items():
            assert json.loads(row[key]) == want, key
        specs = json.loads(row["specifications"])
        assert specs["replaced_from"]["part_number"] == "GAR-ZX14R-TURBO"
        assert specs["replaced_from"]["audit"] == "mod audit section 64"
        assert specs["boost_source"].startswith("RCC")
        unsourced = set(specs["unsourced"])
        assert "forced_induction.target_boost_bar" not in unsourced
        assert "chassis.dry_mass_kg" in unsourced
        fits = {b["model_name"] for b in bikes if is_compatible(row, b)[0]}
        assert fits == {"Ninja ZX-14R (2012-2023)"}

    def test_evidence_records_the_replacement(self):
        ev = json.loads(_EVIDENCE.read_text())["boost_kits"]["replaced"]
        assert set(ev) == set(REPLACED_BOOST_KITS)
        for pn, e in ev.items():
            assert e["search_1"] and e["search_2"], pn
            assert e["verdict"].startswith("replaced"), pn
            to = REPLACED_BOOST_KITS[pn]
            assert e["renamed_to"]["part_number"] == to["part_number"], pn
            assert e["renamed_to"]["url"] == to["retailer_url"], pn

    def test_apply_rewrites_the_old_row_once(self, db_path):
        tmp = tempfile.mkdtemp(prefix="mq_boost_replaced_")
        try:
            path = os.path.join(tmp, "motoquant.db")
            shutil.copyfile(db_path, path)
            c = sqlite3.connect(path)
            assert apply_replaced_boost_kits(c)["unchanged"] == list(
                REPLACED_BOOST_KITS
            )
            c.execute(
                "UPDATE parts SET part_number = 'GAR-ZX14R-TURBO', "
                "brand = 'Turbo By Garrett', model_name = 'Garrett ZX-14R Turbo "
                "System' WHERE part_number = 'RCC-ZX14-S1'"
            )
            c.commit()
            assert apply_replaced_boost_kits(c)["changed"] == ["GAR-ZX14R-TURBO"]
            assert apply_replaced_boost_kits(c)["unchanged"] == list(
                REPLACED_BOOST_KITS
            )
            c.close()
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_fresh_seed_carries_rccs_kit(self):
        from motoquant.database.connection import MotoQuantDB
        from motoquant.database.seed import seed_all

        tmp = tempfile.mkdtemp(prefix="mq_boost_seed64_")
        logging.disable(logging.WARNING)
        try:
            db = MotoQuantDB(os.path.join(tmp, "fresh.db"))
            db.initialize()
            seed_all(db)
            rows = db._conn.execute(
                "SELECT part_number, brand, param_overrides FROM parts "
                "WHERE part_number IN ('GAR-ZX14R-TURBO', 'RCC-ZX14-S1')"
            ).fetchall()
            db.close()
            assert [(r[0], r[1]) for r in rows] == [("RCC-ZX14-S1", "RCC Turbos")]
            assert json.loads(rows[0][2]) == ZX14_KEPT["param_overrides"]
        finally:
            logging.disable(logging.NOTSET)
            shutil.rmtree(tmp, ignore_errors=True)


# section 70: nitrous rows written as the kit their maker sells
NITROUS = {
    # part number: (maker part number, shot kept, bikes fitted)
    "NOS-WET-20-COMMUTER": ("03001NOS", 20.0, 18),
    "NOS-WET-40-MID": ("03003NOS", 40.0, 25),
    "ZEX-DRY-30-SPORT": ("82080", 30.0, 20),
}


class TestNitrousReplaced:
    @pytest.mark.parametrize("pn", sorted(NITROUS))
    def test_row_is_the_makers_kit_with_its_shipped_shot(self, db_path, bikes, pn):
        maker_pn, shot, n_bikes = NITROUS[pn]
        row = _row(db_path, pn)
        e = REPLACED_BOOST_KITS[pn]
        assert row["model_name"] == e["model_name"]
        specs = json.loads(row["specifications"])
        assert specs["maker_part_number"] == maker_pn
        assert specs["replaced_from"]["audit"] == "mod audit section 70"
        assert specs["shot_hp"] == shot
        over = json.loads(row["param_overrides"])
        assert over["forced_induction.n2o_hp_per_stage"] == shot
        fits = [b for b in bikes if is_compatible(row, b)[0]]
        assert len(fits) == n_bikes
        match = json.loads(row["fitment_rules"])["match"]
        for key, want in (e.get("match") or {}).items():
            assert match[key] == want, key

    def test_nos_rows_fit_only_the_engines_nos_names(self, db_path, bikes):
        for pn, (cyl, min_cc) in {
            "NOS-WET-20-COMMUTER": ("I1", 250),
            "NOS-WET-40-MID": ("I2", 500),
        }.items():
            row = _row(db_path, pn)
            for b in bikes:
                if is_compatible(row, b)[0]:
                    assert b["cylinder_config"] == cyl, (pn, b["model_name"])
                    assert b["displacement_cc"] >= min_cc, (pn, b["model_name"])

    def test_row_without_a_usd_price_keeps_its_shipped_price(self, db_path):
        row = _row(db_path, "NOS-WET-20-COMMUTER")
        assert row["price_inr"] == 18000.0
        assert "no USD price read" in json.loads(row["specifications"])["price_printed"]

    def test_fresh_seed_carries_the_nitrous_kits(self):
        from motoquant.database.connection import MotoQuantDB
        from motoquant.database.seed import seed_all

        tmp = tempfile.mkdtemp(prefix="mq_boost_seed70_")
        logging.disable(logging.WARNING)
        try:
            db = MotoQuantDB(os.path.join(tmp, "fresh.db"))
            db.initialize()
            seed_all(db)
            got = {
                r[0]: (r[1], json.loads(r[2])["maker_part_number"])
                for r in db._conn.execute(
                    "SELECT part_number, model_name, specifications FROM parts "
                    "WHERE part_number IN (?, ?, ?)",
                    tuple(NITROUS),
                )
            }
            db.close()
            assert got == {
                pn: (REPLACED_BOOST_KITS[pn]["model_name"], NITROUS[pn][0])
                for pn in NITROUS
            }
        finally:
            logging.disable(logging.NOTSET)
            shutil.rmtree(tmp, ignore_errors=True)


# sections 71-72: the Velocity Racing Hayabusa turbo kit and ZEX's 82239
# direct-port nitrous kit, each with the catalog bikes it now fits
class TestVelocityAndZex82239:
    def test_velocity_row_is_the_stage_i_kit_at_its_printed_boost(self, db_path, bikes):
        row = _row(db_path, "VT-STAGE1-GSXR")
        e = REPLACED_BOOST_KITS["VT-STAGE1-GSXR"]
        assert (row["brand"], row["model_name"]) == (e["brand"], e["model_name"])
        specs = json.loads(row["specifications"])
        assert specs["replaced_from"]["audit"] == "mod audit section 71"
        assert specs["boost_psi"] == 6.0
        assert "forced_induction.target_boost_bar" not in specs["unsourced"]
        over = json.loads(row["param_overrides"])
        assert over["forced_induction.boost_type"] == "turbo"
        assert over["forced_induction.target_boost_bar"] == 0.414
        # no intercooler in the kit contents: the model reads "none"
        assert "forced_induction.intercooler_type" not in over
        fits = [b["model_name"] for b in bikes if is_compatible(row, b)[0]]
        assert fits == ["Hayabusa GSX1300R Gen1"]
        # no price printed: the shipped price stays
        assert row["price_usd"] == 3795.0
        assert "no price printed" in specs["price_printed"]

    def test_zex_82239_fits_only_injected_fours(self, db_path, bikes):
        row = _row(db_path, "ZEX-50-MOTO")
        specs = json.loads(row["specifications"])
        assert specs["maker_part_number"] == "82239"
        assert specs["replaced_from"]["audit"] == "mod audit section 72"
        over = json.loads(row["param_overrides"])
        assert over["forced_induction.n2o_hp_per_stage"] == 50.0
        assert row["price_usd"] == 1112.29
        fits = [b for b in bikes if is_compatible(row, b)[0]]
        assert len(fits) == 10
        for b in fits:
            assert b["cylinder_config"] == "I4", b["model_name"]
        names = {b["model_name"] for b in fits}
        assert not names & {
            "FZR1000 EXUP (1989-1995)",
            "CBR1100XX Super Blackbird (1997-1998)",
        }

    def test_october_patch_agrees_with_the_velocity_row(self):
        import importlib.util

        spec = importlib.util.spec_from_file_location(
            "p1024",
            Path(__file__).parent.parent / "scripts" / "patch_2026_10_24_parts_data.py",
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        target = mod.FI_PARTS[("Velocity Racing", "VT-STAGE1-GSXR")]["param_overrides"]
        assert target["forced_induction.target_boost_bar"] == 0.414
        assert "forced_induction.intercooler_type" not in target

    def test_fresh_seed_carries_both_rows(self):
        from motoquant.database.connection import MotoQuantDB
        from motoquant.database.seed import seed_all

        tmp = tempfile.mkdtemp(prefix="mq_boost_seed71_")
        logging.disable(logging.WARNING)
        try:
            db = MotoQuantDB(os.path.join(tmp, "fresh.db"))
            db.initialize()
            seed_all(db)
            got = {
                r[0]: (r[1], r[2], json.loads(r[3] or "{}"))
                for r in db._conn.execute(
                    "SELECT part_number, brand, model_name, param_overrides FROM parts "
                    "WHERE part_number IN ('VT-STAGE1-GSXR', 'ZEX-50-MOTO')"
                )
            }
            db.close()
            for pn in ("VT-STAGE1-GSXR", "ZEX-50-MOTO"):
                e = REPLACED_BOOST_KITS[pn]
                assert got[pn][:2] == (e["brand"], e["model_name"]), pn
            vt = got["VT-STAGE1-GSXR"][2]
            assert vt["forced_induction.target_boost_bar"] == 0.414
            assert "forced_induction.intercooler_type" not in vt
        finally:
            logging.disable(logging.NOTSET)
            shutil.rmtree(tmp, ignore_errors=True)


# sections 74-75: Nitrous Express's 62000 dry kit, NOS's 03008NOS and
# DynoTune's two Harley kits, each with the engines its maker names
RENAMED_74 = {
    # part number: (maker part number, section, shot hp, price USD, bikes)
    "NX-40-DRY": ("62000-1.0P", 74, 40.0, 457.41, 52),
    "NOS-WET-60-LITRE": ("03008NOS", 75, 60.0, 1699.95, 55),
    "DT-HD-EFI-1B": ("602.71", 75, 40.0, 349.0, 11),
    "DT-HD-EFI-2B": ("602.72", 75, 50.0, 549.0, 10),
}


class TestNitrous74And75:
    @pytest.mark.parametrize("pn", sorted(RENAMED_74))
    def test_row_is_the_makers_kit(self, db_path, bikes, pn):
        maker_pn, section, shot, usd, n_bikes = RENAMED_74[pn]
        row = _row(db_path, pn)
        e = REPLACED_BOOST_KITS[pn]
        assert (row["brand"], row["model_name"]) == (e["brand"], e["model_name"])
        specs = json.loads(row["specifications"])
        assert specs["maker_part_number"] == maker_pn
        assert specs["replaced_from"]["audit"] == f"mod audit section {section}"
        over = json.loads(row["param_overrides"])
        assert over["forced_induction.n2o_hp_per_stage"] == shot
        assert row["price_usd"] == usd
        fits = [b for b in bikes if is_compatible(row, b)[0]]
        assert len(fits) == n_bikes, len(fits)

    def test_four_cylinder_kits_fit_only_fours(self, db_path, bikes):
        for pn in ("NX-40-DRY", "NOS-WET-60-LITRE"):
            row = _row(db_path, pn)
            for b in bikes:
                if is_compatible(row, b)[0]:
                    assert b["cylinder_config"] == "I4", (pn, b["model_name"])

    def test_dynotune_kits_are_dry_and_fit_only_harley_davidson(self, db_path, bikes):
        for pn in ("DT-HD-EFI-1B", "DT-HD-EFI-2B"):
            row = _row(db_path, pn)
            assert json.loads(row["specifications"])["type"] == "dry_efi"
            for b in bikes:
                if is_compatible(row, b)[0]:
                    assert b["manufacturer"] == "Harley-Davidson", (pn, b["model_name"])

    def test_confirmed_rows_are_recorded(self):
        ev = json.loads(_EVIDENCE.read_text())["boost_kits"]["checked"]
        for pn in ("NX-62110-2.5P", "TRASK-ASSAULT-M8", "TRASK-TORNADO-M8"):
            assert ev[pn]["read_1"] and ev[pn]["read_2"], pn
            assert ev[pn]["verdict"].startswith("listed"), pn

    def test_fresh_seed_carries_the_kits(self):
        from motoquant.database.connection import MotoQuantDB
        from motoquant.database.seed import seed_all

        tmp = tempfile.mkdtemp(prefix="mq_boost_seed74_")
        logging.disable(logging.WARNING)
        try:
            db = MotoQuantDB(os.path.join(tmp, "fresh.db"))
            db.initialize()
            seed_all(db)
            got = {
                r[0]: (r[1], json.loads(r[2])["maker_part_number"])
                for r in db._conn.execute(
                    "SELECT part_number, model_name, specifications FROM parts "
                    f"WHERE part_number IN ({', '.join('?' for _ in RENAMED_74)})",
                    tuple(RENAMED_74),
                )
            }
            gone = db._conn.execute(
                "SELECT COUNT(*) FROM parts WHERE part_number IN "
                "('NX-20-WET', 'NX-MICRO-15', 'NX-DUAL-60', 'NX-60022P')"
            ).fetchone()[0]
            db.close()
            assert got == {
                pn: (REPLACED_BOOST_KITS[pn]["model_name"], RENAMED_74[pn][0])
                for pn in RENAMED_74
            }
            assert gone == 0
        finally:
            logging.disable(logging.NOTSET)
            shutil.rmtree(tmp, ignore_errors=True)
