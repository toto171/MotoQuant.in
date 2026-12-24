"""
Universal exhausts: one row per power band, each with its class gain (Dec 2026)
==============================================================================

Mod audit section 39 (``reports/mod_audit_2026_12.md``). FMF's PowerCore 4
and SuperTrapp's 4 in aluminium silencer are real universal slip-ons; their
rows gave every fitted bike a flat +1.5 / +1.8 hp. Each is now one row per
power band of the bike (``parts/power_bands.py``), carrying the measured
exhaust gain of that band, or the bounded stand-in between the bands
(``seed_catalogs/universal_exhausts.py``). Austin's "300cc+" slip-on and
Arrow's "Indian 400cc" full system are not sold and are removed.
"""

from __future__ import annotations

import importlib.util
import json
import logging
import os
import shutil
import sqlite3
import tempfile
from pathlib import Path

import pytest

from motoquant.database.parts_repo import enrich_bike_row_for_fitment
from motoquant.database.seed_catalogs.exhaust_class import (
    LARGE_SLIP_ON_GAIN,
    LARGE_SLIP_ONS,
    SMALL_EXHAUST_GAIN,
    SMALL_EXHAUSTS,
)
from motoquant.database.seed_catalogs.phantom_parts import REMOVED_PARTS
from motoquant.database.seed_catalogs.universal_exhausts import (
    BAND_KEY,
    BAND_ROWS,
    BETWEEN_GAIN,
    FIT,
    REPLACED_KEY,
    SPLIT_KEY,
    UNIVERSAL_EXHAUSTS,
    apply_universal_exhausts,
    fitment_rules,
    model_name,
    price_inr,
)
from motoquant.parts import is_compatible
from motoquant.parts.power_bands import BETWEEN, LARGE, SMALL, power_band

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_PATCH = _REPO / "scripts" / "patch_2026_12_15_universal_exhausts.py"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"
_MAKEFILE = _REPO / "Makefile"
_HP = "engine.peak_power_hp"
_TQ = "engine.peak_torque_nm"
_MASS = "chassis.dry_mass_kg"
_REMOVED = ["AU-RACE-300", "AR-IND400"]
_SKIP = {"id", "created_at", "updated_at"}
_JSON = {
    "fitment_rules",
    "specifications",
    "param_overrides",
    "param_deltas",
    "param_multipliers",
}
_GAIN = {SMALL: SMALL_EXHAUST_GAIN, BETWEEN: BETWEEN_GAIN, LARGE: LARGE_SLIP_ON_GAIN}


def _j(v) -> dict:
    return json.loads(v) if v else {}


def _cmp(row: dict) -> dict:
    """A row with its JSON columns parsed, without ids and timestamps."""
    return {k: (_j(v) if k in _JSON else v) for k, v in row.items() if k not in _SKIP}


def _load_patch():
    spec = importlib.util.spec_from_file_location("patch_universal_exhausts", _PATCH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _rows(path) -> dict[str, dict]:
    c = sqlite3.connect(path)
    c.row_factory = sqlite3.Row
    try:
        return {
            r["part_number"]: dict(r)
            for r in c.execute(
                f"SELECT * FROM parts WHERE part_number IN "
                f"({','.join('?' * len(BAND_ROWS))})",
                list(BAND_ROWS),
            )
        }
    finally:
        c.close()


@pytest.fixture(scope="module")
def db_path():
    tmp = tempfile.mkdtemp(prefix="mq_universal_exhausts_")
    path = os.path.join(tmp, "motoquant.db")
    shutil.copyfile(_SHIPPED_DB, path)
    yield path
    shutil.rmtree(tmp, ignore_errors=True)


@pytest.fixture(scope="module")
def shipped(db_path):
    c = sqlite3.connect(db_path)
    c.row_factory = sqlite3.Row
    try:
        bikes = [
            enrich_bike_row_for_fitment(c, dict(b))
            for b in c.execute("SELECT * FROM bike_models ORDER BY id")
        ]
    finally:
        c.close()
    rows = _rows(db_path)
    fits = {pn: [b for b in bikes if is_compatible(r, b)[0]] for pn, r in rows.items()}
    return rows, fits, bikes


@pytest.fixture(scope="module")
def evidence():
    return json.loads(_EVIDENCE.read_text())


class TestEvidence:
    def test_every_universal_part_was_read_on_two_pages(self, evidence):
        rows = evidence["universal_exhausts"]["rows"]
        assert set(rows) == set(UNIVERSAL_EXHAUSTS)
        for pn, e in UNIVERSAL_EXHAUSTS.items():
            r = rows[pn]
            assert e["code"] in r["product"], pn
            host = e["retailer_url"].split("/")[2].removeprefix("www.")
            assert host in r["read_1"] + r["read_2"], pn
            assert "." in r["read_2"], pn

    def test_removed_rows_were_searched_twice(self, evidence):
        rows = evidence["phantom_parts"]["rows"]
        for pn in _REMOVED:
            assert pn in REMOVED_PARTS
            assert rows[pn]["search_1"], pn
            assert rows[pn]["search_2"].startswith("not found"), pn
            assert rows[pn]["quarter_mile_gain_s"]["bikes"] > 0, pn

    def test_the_rule_is_recorded(self, evidence):
        ue = evidence["universal_exhausts"]
        assert "Coordinator's call" in ue["rule"]
        assert set(ue["bands"]) == {SMALL, BETWEEN, LARGE}


class TestBands:
    def test_the_stand_in_lies_between_the_measured_gains(self):
        assert LARGE_SLIP_ON_GAIN < BETWEEN_GAIN < SMALL_EXHAUST_GAIN
        assert BETWEEN_GAIN == round((SMALL_EXHAUST_GAIN + LARGE_SLIP_ON_GAIN) / 2, 3)

    def test_band_rows_are_in_the_class_lists(self):
        for pn, (_old, band) in BAND_ROWS.items():
            assert (pn in SMALL_EXHAUSTS) == (band == SMALL), pn
            assert (pn in LARGE_SLIP_ONS) == (band == LARGE), pn

    def test_each_row_fits_only_its_band(self, shipped):
        _, fits, _ = shipped
        for pn, (_old, band) in BAND_ROWS.items():
            assert fits[pn], pn
            for b in fits[pn]:
                assert power_band(b["peak_power_hp"]) == band, (pn, b["model_name"])

    def test_the_band_rows_together_fit_what_the_part_fits(self, shipped):
        rows, fits, bikes = shipped
        for old, e in UNIVERSAL_EXHAUSTS.items():
            rules = fitment_rules(old, SMALL)
            del rules["match"][BAND_KEY]
            part = {"id": 0, "fitment_rules": json.dumps(rules)}
            whole = sorted(b["id"] for b in bikes if is_compatible(part, b)[0])
            banded = sorted(b["id"] for pn in e["bands"].values() for b in fits[pn])
            assert banded == whole, old

    def test_fmf_fits_no_scooter_and_no_two_stroke(self, shipped):
        _, fits, _ = shipped
        for pn in UNIVERSAL_EXHAUSTS["FMF-PC4-SM"]["bands"].values():
            for b in fits[pn]:
                assert b["category"] != "scooter", b["model_name"]
                assert int(b.get("stroke_type") or 4) == 4, b["model_name"]
                assert 150 <= b["displacement_cc"] <= 450, b["model_name"]

    def test_bike_counts(self, shipped):
        _, fits, _ = shipped
        n = {pn: len(f) for pn, f in fits.items()}
        assert n == {
            # 115 / 81 until the duplicate "390 Duke (2023-2024)" row was
            # removed (2026-12-16, reports/engine_ratings_2026_12.md, section 10)
            "FMF-PC4-SM": 119,
            "FMF-PC4-SM-MID": 1,
            # The Tuareg 660 took Aprilia's 59 kW (79.1 hp, it had 80) and
            # crossed into the middle band (reports/engine_ratings_2026_12.md);
            # the bound followed the V85 TT to its own 59 kW = 79.1 hp the
            # same day (reports/adventure_audit_2026_12.md), so it is back
            # in the large band, at the bound, as it was at 80. The V-Strom
            # 1050 split at 2023 (reports/adventure_audit_2026_12.md,
            # section 6) adds one large-band bike. The Bonneville T120 took
            # Triumph's 58.8 kW (78.9 hp, it had the 80 PS figure as hp) and
            # crossed into the middle band (reports/rated_power_2026_12.md,
            # section 9). The Tuareg 660 then took Aprilia's exact 58.84 kW
            # (78.9 hp; the 59 kW was that figure rounded) and is back in the
            # middle band (reports/rated_power_2026_12.md, section 10). The
            # Speed Twin 1200 split adds two large-band rows, the 2021-2024
            # bike at 98.7 hp and the 2025-2026 bike at 103.5 hp (section 11).
            # The Versys 650 and V-Strom 650 splits add two middle-band rows,
            # the 2021-2024 Versys at 65.7 hp and the 2017-2023 V-Strom at
            # 69.7 hp (section 12). The Monster 1200 split adds one large-band
            # row, the 2017-2021 bike at 147.9 hp (section 13). The XSR700
            # split adds one middle-band row, the 2021-2024 bike at 72.4 hp
            # (section 14). The twenty splits of 2026-12-24 (section 16) add
            # 12, 2 and 5, and 5 more to FMF's small band.
            "ST-SLIP-U": 292,
            "ST-SLIP-U-S": 82,
            "ST-SLIP-U-MID": 48,
        }


class TestRows:
    def test_each_row_is_the_universal_part(self, shipped):
        rows, _, _ = shipped
        assert set(rows) == set(BAND_ROWS)
        for pn, (old, band) in BAND_ROWS.items():
            e = UNIVERSAL_EXHAUSTS[old]
            r = rows[pn]
            specs = _j(r["specifications"])
            assert r["brand"] == e["brand"], pn
            assert r["model_name"] == model_name(old, band), pn
            assert _j(r["fitment_rules"]) == fitment_rules(old, band), pn
            assert r["price_inr"] == pytest.approx(price_inr(e)), pn
            assert r["retailer_url"] == e["retailer_url"], pn
            assert specs["fit"] == FIT, pn
            assert specs["maker_part_number"] == e["code"], pn
            assert specs[BAND_KEY] == band, pn
            key = REPLACED_KEY if pn == old else SPLIT_KEY
            assert specs[key]["part_number"] == old, pn
            assert "section 39" in specs[key]["audit"], pn

    def test_each_row_carries_its_band_gain_and_no_flat_figure(self, shipped):
        rows, _, _ = shipped
        for pn, (_old, band) in BAND_ROWS.items():
            r = rows[pn]
            for key in ("param_overrides", "param_deltas"):
                assert _HP not in _j(r[key]), (pn, key)
                assert _TQ not in _j(r[key]), (pn, key)
            assert _j(r["param_multipliers"]) == {_HP: _GAIN[band], _TQ: _GAIN[band]}

    def test_sources_and_marks(self, shipped):
        rows, _, _ = shipped
        for pn, (_old, band) in BAND_ROWS.items():
            specs = _j(rows[pn]["specifications"])
            unsourced = set(specs.get("unsourced", []))
            if band == BETWEEN:
                assert "power_source" not in specs, pn
                assert specs["gain_basis"].startswith("stand-in"), pn
                assert {_HP, _TQ} <= unsourced, pn
            else:
                assert "dyno tests" in specs["power_source"], pn
                assert not {_HP, _TQ} & unsourced, pn

    def test_fmf_keeps_its_mass_change(self, shipped):
        rows, _, _ = shipped
        for pn in UNIVERSAL_EXHAUSTS["FMF-PC4-SM"]["bands"].values():
            assert _j(rows[pn]["param_deltas"]) == {_MASS: -1.8}, pn
            assert _MASS in _j(rows[pn]["specifications"])["unsourced"], pn
        for pn in UNIVERSAL_EXHAUSTS["ST-SLIP-U"]["bands"].values():
            assert not _j(rows[pn]["param_deltas"]), pn

    def test_removed_rows_are_gone(self, db_path):
        c = sqlite3.connect(db_path)
        try:
            for pn in _REMOVED:
                assert not c.execute(
                    "SELECT 1 FROM parts WHERE part_number = ?", (pn,)
                ).fetchone(), pn
        finally:
            c.close()


class TestPatch:
    def test_runs_after_the_passes_it_reruns(self):
        text = _MAKEFILE.read_text()
        chain = text.split("RESEED_CHAIN :=", 1)[1].split("\n\n", 1)[0]
        names = chain.replace("\\", " ").split()
        # last until section 40's SC-Project fitment patch, which touches no
        # generic row
        at = names.index("patch_2026_12_15_universal_exhausts")
        for earlier in (
            "patch_2026_12_15_exhaust_class",
            "patch_2026_12_15_remove_phantom_parts",
            "patch_2026_12_15_value_sources",
            "patch_2026_12_15_two_stroke_renames",
        ):
            assert names.index(earlier) < at, earlier

    def test_rebuilds_the_rows_from_the_old_ones(self, shipped):
        rows, _, _ = shipped
        tmp = tempfile.mkdtemp(prefix="mq_universal_old_")
        try:
            old_db = os.path.join(tmp, "motoquant.db")
            shutil.copyfile(_SHIPPED_DB, old_db)
            c = sqlite3.connect(old_db)
            old_values = {
                "FMF-PC4-SM": {_HP: 1.5, _TQ: 1.0, _MASS: -1.8},
                "ST-SLIP-U": {_HP: 1.8, _TQ: 1.0},
            }
            for old, e in UNIVERSAL_EXHAUSTS.items():
                for pn in e["bands"].values():
                    if pn != old:
                        c.execute("DELETE FROM parts WHERE part_number = ?", (pn,))
                c.execute(
                    "UPDATE parts SET brand=?, model_name=?, param_deltas=?, "
                    "param_multipliers=NULL, specifications=?, fitment_rules=? "
                    "WHERE part_number=?",
                    (
                        e["was"]["brand"],
                        e["was"]["model_name"],
                        json.dumps(old_values[old]),
                        json.dumps({"type": "slip_on"}),
                        json.dumps({"tier": "family", "match": {"stroke_type": 4}}),
                        old,
                    ),
                )
            c.commit()
            c.close()
            patch = _load_patch()
            res = patch.apply(old_db)
            assert sorted(res["added"]) == sorted(
                pn for pn, (old, _b) in BAND_ROWS.items() if pn != old
            )
            assert sorted(res["renamed_or_rewritten"]) == sorted(UNIVERSAL_EXHAUSTS)
            after = _rows(old_db)
            for pn, row in rows.items():
                assert _cmp(after[pn]) == _cmp(row), pn
            again = patch.apply(old_db)
            assert again["added"] == []
            assert again["renamed_or_rewritten"] == []
            assert again["removed"] == []
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_protected_rows_are_left_alone(self, db_path):
        c = sqlite3.connect(db_path)
        try:
            top = c.execute("SELECT MAX(id) FROM parts").fetchone()[0]
            res = apply_universal_exhausts(c, min_id=top, dry_run=True)
            assert res == {"changed": [], "added": [], "unchanged": [], "missing": []}
        finally:
            c.close()

    def test_fresh_seed_carries_the_same_rows(self, shipped):
        """Seed-source fold rule: the patch is never the only carrier."""
        from motoquant.database.connection import MotoQuantDB
        from motoquant.database.seed import seed_all

        logging.disable(logging.CRITICAL)
        try:
            fresh = MotoQuantDB(":memory:")
            fresh.initialize()
            seed_all(fresh)
            fresh.conn.row_factory = sqlite3.Row
            seeded = {
                r["part_number"]: dict(r)
                for r in fresh.conn.execute("SELECT * FROM parts")
            }
            fresh.close()
        finally:
            logging.disable(logging.NOTSET)
        rows, _, _ = shipped
        for pn in _REMOVED:
            assert pn not in seeded, pn
        for pn, row in rows.items():
            s = seeded[pn]
            for key in ("brand", "model_name", "retailer", "retailer_url"):
                assert s[key] == row[key], (pn, key)
            assert s["price_inr"] == pytest.approx(row["price_inr"]), pn
            for key in (
                "fitment_rules",
                "specifications",
                "param_deltas",
                "param_multipliers",
            ):
                assert _j(s[key]) == _j(row[key]), (pn, key)
