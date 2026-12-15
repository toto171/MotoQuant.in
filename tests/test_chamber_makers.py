"""Guard: two-stroke chamber rows name the chamber a maker sells for the bike.

Mod audit section 34 (``reports/mod_audit_2026_12.md``,
``motoquant/database/seed_catalogs/chamber_makers.py``). Six chamber rows
named a maker that sells no chamber for their bikes; each is now the chamber
a maker's or dealer's page lists, read twice (``scripts/mod_evidence_2026_12.json``,
"chamber_makers"), and fits only the catalog bikes that page names.

Section 37: the Arrow row that named one chamber set for three 250 twins is
Tyga's RS250 set, Tyga's RGV250 VJ22 and NSR250 MC21 sets are rows of their
own with its figures (``SPLIT_CHAMBERS``), and the Tyga NS400R row is removed.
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
from motoquant.database.seed_catalogs.chamber_bound import CHAMBER_GAIN_BOUND
from motoquant.database.seed_catalogs.chamber_makers import (
    CHAMBER_MAKERS,
    NO_CHAMBER_BIKES,
    REPLACED_KEY,
    SPLIT_CHAMBERS,
    SPLIT_KEY,
    price_inr,
    replaced_from,
    split_from,
)
from motoquant.parts import is_compatible

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_PATCH = _REPO / "scripts" / "patch_2026_12_15_chamber_makers.py"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"
_MAKEFILE = _REPO / "Makefile"
_HP = "engine.peak_power_hp"
_NEW = {e["part_number"]: old for old, e in CHAMBER_MAKERS.items()}
_REMOVED = ["JM-YEZDI-250", "TYGA-NS400R-EX"]


def _j(v) -> dict:
    return json.loads(v) if v else {}


def _load_patch():
    spec = importlib.util.spec_from_file_location("patch_chamber_makers", _PATCH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def db_path():
    tmp = tempfile.mkdtemp(prefix="mq_chamber_makers_")
    path = os.path.join(tmp, "motoquant.db")
    shutil.copyfile(_SHIPPED_DB, path)
    yield path
    shutil.rmtree(tmp, ignore_errors=True)


@pytest.fixture(scope="module")
def shipped(db_path):
    c = sqlite3.connect(db_path)
    c.row_factory = sqlite3.Row
    try:
        rows = {
            r["part_number"]: dict(r)
            for r in c.execute(
                "SELECT * FROM parts WHERE part_number IN "
                f"({','.join('?' * len(_NEW))})",
                list(_NEW),
            )
        }
        bikes = [
            enrich_bike_row_for_fitment(c, dict(b))
            for b in c.execute(
                "SELECT bm.*, m.name AS manufacturer FROM bike_models bm "
                "JOIN manufacturers m ON m.id = bm.manufacturer_id ORDER BY bm.id"
            )
        ]
        exhausts = [
            dict(r)
            for r in c.execute(
                "SELECT p.* FROM parts p JOIN parts_categories pc "
                "ON pc.id = p.category_id WHERE pc.name = 'exhaust'"
            )
        ]
    finally:
        c.close()
    fits = {pn: [b for b in bikes if is_compatible(r, b)[0]] for pn, r in rows.items()}
    return rows, fits, bikes, exhausts


@pytest.fixture(scope="module")
def split(db_path, shipped):
    """The rows added in section 37, and what each bike fits now."""
    _, _, bikes, exhausts = shipped
    c = sqlite3.connect(db_path)
    c.row_factory = sqlite3.Row
    try:
        rows = {
            r["part_number"]: dict(r)
            for r in c.execute(
                "SELECT * FROM parts WHERE part_number IN "
                f"({','.join('?' * len(SPLIT_CHAMBERS))})",
                list(SPLIT_CHAMBERS),
            )
        }
    finally:
        c.close()
    fits = {pn: [b for b in bikes if is_compatible(r, b)[0]] for pn, r in rows.items()}
    return rows, fits, bikes, exhausts


class TestEvidence:
    def test_every_row_was_read_twice_and_matches_the_module(self):
        ev = json.loads(_EVIDENCE.read_text())["chamber_makers"]
        assert set(ev["renamed"]) == set(CHAMBER_MAKERS)
        for old, e in CHAMBER_MAKERS.items():
            now = ev["renamed"][old]["now"]
            assert now["part_number"] == e["part_number"], old
            assert now["product_code"] == e["specs"]["product_code"], old
            assert now["fits_text"] == e["fits_text"], old
            assert now["url"] == e["retailer_url"], old
            amount, currency, vat = e["price"]
            assert now["price_printed"] == f"{currency} {amount:.2f} ({vat})", old
            assert now["read_1"] and now["read_2"].startswith("fresh reader"), old
        assert sorted(ev["no_chamber_bikes"]) == sorted(NO_CHAMBER_BIKES)
        assert set(ev["removed"]) == set(_REMOVED)

    def test_every_added_row_was_read_twice(self):
        ev = json.loads(_EVIDENCE.read_text())["chamber_makers"]
        assert set(ev["split"]) == set(SPLIT_CHAMBERS)
        for pn, e in SPLIT_CHAMBERS.items():
            row = ev["split"][pn]
            assert row["split_from"] == e["from"], pn
            now = row["now"]
            assert now["part_number"] == pn
            assert now["product_code"] == e["specs"]["product_code"], pn
            assert now["fits_text"] == e["fits_text"], pn
            assert now["fits_catalog_bikes"] == e["models"], pn
            assert now["url"] == e["retailer_url"], pn
            amount, currency, vat = e["price"]
            assert now["price_printed"] == f"{currency} {amount:.2f} ({vat})", pn
            assert now["read_1"] and now["read_2"].startswith("fresh reader"), pn


class TestShippedRows:
    def test_old_part_numbers_are_gone(self, db_path):
        c = sqlite3.connect(db_path)
        try:
            for old in list(CHAMBER_MAKERS) + _REMOVED:
                n = c.execute(
                    "SELECT COUNT(*) FROM parts WHERE part_number = ?", (old,)
                ).fetchone()[0]
                assert n == 0, old
        finally:
            c.close()

    def test_rows_name_the_product_and_its_price(self, shipped):
        rows, _, _, _ = shipped
        assert set(rows) == set(_NEW)
        for pn, row in rows.items():
            old = _NEW[pn]
            e = CHAMBER_MAKERS[old]
            assert (row["brand"], row["model_name"]) == (e["brand"], e["model_name"])
            assert row["retailer_url"] == e["retailer_url"]
            assert row["price_inr"] == pytest.approx(price_inr(e))
            specs = _j(row["specifications"])
            assert specs[REPLACED_KEY] == replaced_from(old)
            assert specs["product_code"] == e["specs"]["product_code"]
            assert "bounded" not in specs, pn
            # figures never measured stay marked unsourced
            assert _HP in specs["unsourced"], pn

    def test_rows_fit_only_the_bikes_their_page_names(self, shipped):
        rows, fits, _, _ = shipped
        for pn, row in rows.items():
            e = CHAMBER_MAKERS[_NEW[pn]]
            names = [b["model_name"] for b in fits[pn]]
            assert len(names) >= 1, pn
            if e["models"]:
                assert names == e["models"], pn
            for b in fits[pn]:
                assert f"{b['manufacturer']} {b['model_name']}" not in NO_CHAMBER_BIKES

    def test_figures_stay_inside_the_chamber_bound(self, shipped):
        rows, fits, _, _ = shipped
        for pn, row in rows.items():
            hp = _j(row["param_deltas"])[_HP]
            for b in fits[pn]:
                assert 1 + hp / b["peak_power_hp"] <= CHAMBER_GAIN_BOUND, pn

    def test_kept_caps_are_the_figures_shipped_before(self, shipped):
        rows, _, _, _ = shipped
        for pn, row in rows.items():
            e = CHAMBER_MAKERS[_NEW[pn]]
            if not e.get("param_deltas"):
                continue
            deltas = _j(row["param_deltas"])
            for k, v in e["param_deltas"].items():
                assert deltas[k] == v, pn
            written = e["kept_cap"]["written"]
            assert written[_HP] > e["param_deltas"][_HP]

    def test_bikes_without_a_chamber_have_no_exhaust_row(self, shipped):
        _, _, bikes, exhausts = shipped
        named = {f"{b['manufacturer']} {b['model_name']}": b for b in bikes}
        for name in NO_CHAMBER_BIKES:
            bike = named[name]
            assert not any(is_compatible(p, bike)[0] for p in exhausts), name


class TestAddedRows:
    def test_each_bike_of_the_arrow_row_has_its_own_tyga_set(self, shipped, split):
        rows, fits, bikes, exhausts = split
        assert set(rows) == set(SPLIT_CHAMBERS)
        renamed = CHAMBER_MAKERS["ARR-GP250-PIPE"]
        _, shipped_fits, _, _ = shipped
        covered = [b["model_name"] for b in shipped_fits[renamed["part_number"]]]
        for pn in rows:
            covered += [b["model_name"] for b in fits[pn]]
        assert sorted(covered) == sorted(
            ["RS250 (1995-2002)", "RGV250 Gamma (1991-1996)", "NSR250R SP (1990-1993)"]
        )
        # each of the three bikes has exactly one chamber row
        for name in covered:
            bike = next(b for b in bikes if b["model_name"] == name)
            chambers = [
                p["part_number"]
                for p in exhausts
                if is_compatible(p, bike)[0]
                and _j(p["specifications"]).get("type") == "expansion_chamber"
            ]
            assert len(chambers) == 1, (name, chambers)

    def test_rows_name_the_product_and_keep_the_source_figures(self, shipped, split):
        rows, fits, _, _ = split
        src = shipped[0][CHAMBER_MAKERS["ARR-GP250-PIPE"]["part_number"]]
        for pn, row in rows.items():
            e = SPLIT_CHAMBERS[pn]
            assert (row["brand"], row["model_name"]) == (e["brand"], e["model_name"])
            assert [b["model_name"] for b in fits[pn]] == e["models"], pn
            assert row["retailer_url"] == e["retailer_url"]
            assert row["price_inr"] == pytest.approx(price_inr(e))
            for col in ("param_deltas", "param_overrides", "param_multipliers"):
                assert _j(row[col]) == _j(src[col]), (pn, col)
            specs = _j(row["specifications"])
            assert specs[SPLIT_KEY] == split_from(pn)
            assert REPLACED_KEY not in specs, pn
            assert specs["product_code"] == e["specs"]["product_code"]
            assert _HP in specs["unsourced"], pn
            hp = _j(row["param_deltas"])[_HP]
            for b in fits[pn]:
                assert 1 + hp / b["peak_power_hp"] <= CHAMBER_GAIN_BOUND, pn


class TestPatchAndSeed:
    def test_patch_is_in_the_reseed_chain_after_the_cap_and_removals(self):
        text = _MAKEFILE.read_text()
        chain = text.split("RESEED_CHAIN", 1)[1].split("\n\n", 1)[0]
        names = [w.strip(" \\=:") for w in chain.split() if w.startswith("patch_")]
        # last until section 35's renames, which touch no chamber row
        mine = names.index("patch_2026_12_15_chamber_makers")
        for earlier in (
            "patch_2026_12_15_chamber_bound",
            "patch_2026_12_15_remove_phantom_parts",
            "patch_2026_12_15_printed_weights",
        ):
            assert names.index(earlier) < mine, earlier

    def test_patch_is_idempotent_and_fixes_an_unpatched_row(self, db_path):
        patch = _load_patch()
        assert patch.apply(db_path) == {
            "renamed": [],
            "added": [],
            "missing": [],
            "removed": [],
            "capped": [],
        }
        tmp = tempfile.mkdtemp(prefix="mq_chamber_makers_old_")
        try:
            old_db = os.path.join(tmp, "old.db")
            shutil.copyfile(db_path, old_db)
            c = sqlite3.connect(old_db)
            pn, old = "DLK-PR2809", "MAC-GT750-TRIPLE"
            before = c.execute(
                "SELECT * FROM parts WHERE part_number = ?", (pn,)
            ).fetchone()
            specs = _j(
                c.execute(
                    "SELECT specifications FROM parts WHERE part_number = ?", (pn,)
                ).fetchone()[0]
            )
            specs.pop(REPLACED_KEY)
            c.execute(
                "UPDATE parts SET part_number=?, brand=?, model_name=?, "
                "specifications=?, price_inr=1 WHERE part_number=?",
                (old, "MAC Exhaust", "x", json.dumps(specs), pn),
            )
            c.commit()
            c.close()
            assert patch.apply(old_db)["renamed"] == [old]
            c = sqlite3.connect(old_db)
            after = c.execute(
                "SELECT * FROM parts WHERE part_number = ?", (pn,)
            ).fetchone()
            c.close()
            cols = [
                d[1]
                for d in sqlite3.connect(old_db).execute("PRAGMA table_info(parts)")
            ]
            skip = {"updated_at"}
            assert {k: v for k, v in zip(cols, after) if k not in skip} == {
                k: v for k, v in zip(cols, before) if k not in skip
            }
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_patch_adds_a_missing_split_row_as_shipped(self, db_path):
        patch = _load_patch()
        tmp = tempfile.mkdtemp(prefix="mq_chamber_split_")
        try:
            old_db = os.path.join(tmp, "old.db")
            shutil.copyfile(db_path, old_db)
            c = sqlite3.connect(old_db)
            c.row_factory = sqlite3.Row
            pn = "TYGA-EXCS-0006A"
            before = dict(
                c.execute("SELECT * FROM parts WHERE part_number = ?", (pn,)).fetchone()
            )
            c.execute("DELETE FROM parts WHERE part_number = ?", (pn,))
            c.commit()
            c.close()
            assert patch.apply(old_db)["added"] == [pn]
            c = sqlite3.connect(old_db)
            c.row_factory = sqlite3.Row
            after = dict(
                c.execute("SELECT * FROM parts WHERE part_number = ?", (pn,)).fetchone()
            )
            c.close()
            skip = {"id", "created_at", "updated_at"}
            assert {k: v for k, v in after.items() if k not in skip} == {
                k: v for k, v in before.items() if k not in skip
            }
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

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
        rows, _, _, _ = shipped
        for old in list(CHAMBER_MAKERS) + _REMOVED:
            assert old not in seeded, old
        c = sqlite3.connect(_SHIPPED_DB)
        c.row_factory = sqlite3.Row
        try:
            rows = {
                **rows,
                **{
                    r["part_number"]: dict(r)
                    for r in c.execute(
                        "SELECT * FROM parts WHERE part_number IN "
                        f"({','.join('?' * len(SPLIT_CHAMBERS))})",
                        list(SPLIT_CHAMBERS),
                    )
                },
            }
        finally:
            c.close()
        for pn, row in rows.items():
            s = seeded[pn]
            assert s["model_name"].endswith(row["model_name"]), pn
            assert s["brand"] == row["brand"], pn
            assert s["price_inr"] == pytest.approx(row["price_inr"]), pn
            assert _j(s["param_deltas"]) == _j(row["param_deltas"]), pn
            assert _j(s["fitment_rules"]) == _j(row["fitment_rules"]), pn
            key = SPLIT_KEY if pn in SPLIT_CHAMBERS else REPLACED_KEY
            assert _j(s["specifications"])[key] == _j(row["specifications"])[key], pn
            assert _j(s["specifications"]) == _j(row["specifications"]), pn
