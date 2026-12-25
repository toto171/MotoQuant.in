"""Mod audit sections 51 and 52: removed rows restored as unverified or as
the real product.

Sections 49 and 50 removed six exhausts after two searches found no such
product. Five of those removals rested on searches alone: the channels such a
seller would use (its own site, marketplaces, Instagram) could not be read.
Those five come back with their old ids, fit and values, marked unverified
(``seed_catalogs/unverified_parts.py``). These tests hold:

* each restored row is off the removal list and has its section 51 re-check
  in the evidence file;
* the shipped rows are the stored rows plus the mark, carry the small-bike
  class gain, and fit the bikes they fitted before removal;
* the patch runs last and restores the rows into a catalog that lacks them;
* a fresh seed carries the rows and the mark.

Section 52 asked the same of the small-maker removals of sections 29 and 33.
Four rows came back unverified (Two Brothers' VMAX 1700 system, Moto
Tassinari's RGV250 / NSR250 cage, Barikit's and RD Stuff's RX parts; section
83 read Moto Tassinari's and Barikit's own catalogues and removed those two
again), and two come back as the product the maker lists (HPI's 068K057 RS 125 ignition kit,
Zeeltronic's PDCI-NS1V for the NSR250), marked "listed". The twenty that stay
removed carry their section 52 re-check in the evidence file.

Section 54 marks a row that was never removed: Arrow's "RE 650 Full System"
(``UNSETTLED_PARTS``). No Arrow exhaust for a Royal Enfield 650 twin was
found, but Arrow's own catalogue could not be read, so the row keeps its fit
and values and carries the unverified mark, without "removed_in". Section 83
read Arrow's own list and removed it, and marked thirteen more rows from the
Duet reads the same way.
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
    SMALL_EXHAUST_GAIN,
    SMALL_EXHAUSTS,
)
from motoquant.database.seed_catalogs.phantom_parts import REMOVED_PARTS
from motoquant.database.seed_catalogs.unverified_parts import (
    MARK_KEY,
    ROWS,
    UNSETTLED_PARTS,
    UNVERIFIED_PARTS,
    apply_unverified_parts,
    mark,
)
from motoquant.parts import is_compatible

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_MAKEFILE = _REPO / "Makefile"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"
_PATCH = _REPO / "scripts" / "patch_2026_12_16_unverified_parts.py"
_NAME = "patch_2026_12_16_unverified_parts"
_HP = "engine.peak_power_hp"
_TQ = "engine.peak_torque_nm"

# part -> how many catalog bikes it fits (as before its removal)
N_FITTED = {
    "RB-SHORTY-IN": 64,
    "KH-EX-NS200-FULL": 4,
    "TFC-APACHE310-FULL": 1,
    "DYS-XTREME160-FULL": 1,
    "TSL-CB300R-SLP": 1,
    "TBR-VMAX1700-M1FS": 1,
    "ZT-PPV-RCV-MC21": 1,
    "RDS-JET-RX": 3,
    "HPI-STATOR-RS-GP": 1,
}
SECTION_51 = {
    "RB-SHORTY-IN",
    "KH-EX-NS200-FULL",
    "TFC-APACHE310-FULL",
    "DYS-XTREME160-FULL",
    "TSL-CB300R-SLP",
}
# section 52 rows the maker lists, restored under the real product's name
LISTED = {
    "HPI-STATOR-RS-GP": {
        "brand": "HPI Racing",
        "model_name": "Stator + CDI RS125 / RS250",
        "fits": {"RS125 (1995-2012)"},
    },
    "ZT-PPV-RCV-MC21": {
        "brand": "Zeeltronic",
        "model_name": "RC-Valve Controller NSR250R MC21",
        "fits": {"NSR250R SP (1990-1993)"},
    },
}
# section 52 re-checks of the removals that stand
N_STAY_REMOVED_52 = 20
# values the class and mark passes write, which ROWS leaves out
_DERIVED = {"power_source", "unsourced", MARK_KEY}
_COMPARED = (
    "brand",
    "model_name",
    "fitment_rules",
    "param_overrides",
    "param_deltas",
    "param_multipliers",
    "price_inr",
    "price_usd",
    "mrp_inr",
    "retailer",
    "retailer_url",
    "availability",
)


def _load_patch():
    spec = importlib.util.spec_from_file_location("patch_unverified", _PATCH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_JSON_COLS = {
    "fitment_rules",
    "specifications",
    "param_overrides",
    "param_deltas",
    "param_multipliers",
}


def _val(row: dict, col: str):
    v = row[col]
    return json.loads(v) if col in _JSON_COLS and isinstance(v, str) else v


def _j(v):
    return json.loads(v) if isinstance(v, str) else v


def _rows(path: str) -> dict[str, dict]:
    c = sqlite3.connect(path)
    c.row_factory = sqlite3.Row
    try:
        return {
            r["part_number"]: dict(r)
            for r in c.execute(
                f"SELECT * FROM parts WHERE part_number IN "
                f"({', '.join('?' for _ in UNVERIFIED_PARTS)})",
                list(UNVERIFIED_PARTS),
            )
        }
    finally:
        c.close()


@pytest.fixture(scope="module")
def db_path():
    tmp = tempfile.mkdtemp(prefix="mq_unverified_")
    path = os.path.join(tmp, "motoquant.db")
    shutil.copyfile(_SHIPPED_DB, path)
    yield path
    shutil.rmtree(tmp, ignore_errors=True)


@pytest.fixture(scope="module")
def bikes(db_path):
    c = sqlite3.connect(db_path)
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


class TestEvidence:
    def test_restored_rows_are_off_the_removal_list_with_their_recheck(self):
        ev = json.loads(_EVIDENCE.read_text())
        rows = ev["unverified_parts"]["rows"]
        assert set(rows) == set(UNVERIFIED_PARTS) == set(ROWS) == set(N_FITTED)
        assert not set(rows) & set(ev["phantom_parts"]["rows"])
        for pn, row in rows.items():
            assert pn not in REMOVED_PARTS, pn
            assert row["search_2"].startswith("not found"), pn
            rc = row["recheck"]
            if pn in SECTION_51:
                assert rc["queries"] and rc["returned"] and rc["not_read"], pn
                assert rc["verdict"].startswith("unverified"), pn
                continue
            assert rc["audit"].startswith("section 52"), pn
            assert rc["read"], pn
            if pn in LISTED:
                assert rc["verdict"].startswith("listed"), pn
            else:
                assert rc["not_read"] and rc["verdict"].startswith("unverified"), pn

    def test_removals_that_stand_carry_their_section_52_recheck(self):
        ev = json.loads(_EVIDENCE.read_text())
        rechecked = {
            pn: row["recheck"]
            for pn, row in ev["phantom_parts"]["rows"].items()
            if row.get("recheck", {}).get("audit", "").startswith("section 52")
        }
        assert len(rechecked) == N_STAY_REMOVED_52
        for pn, rc in rechecked.items():
            assert pn in REMOVED_PARTS, pn
            assert rc["read"] and rc["verdict"].startswith("stays removed"), pn

    def test_the_mark_says_what_was_and_was_not_read(self):
        for pn, e in UNVERIFIED_PARTS.items():
            m = mark(pn)
            assert m["removed_in"] == e["removed_in"], pn
            if pn in SECTION_51:
                assert m["status"] == "unverified", pn
                assert m["audit"] == "mod audit section 51", pn
            else:
                assert m["audit"] == "mod audit section 52", pn
            if pn in LISTED:
                assert m["status"] == "listed", pn
                assert m["listed"] and m["url"].startswith("https://"), pn
                assert "not_read" not in m, pn
            else:
                assert m["status"] == "unverified", pn
                assert m["searched"] == e["searched"], pn
                assert m["not_read"] == e["not_read"], pn


class TestShippedRows:
    def test_rows_are_the_stored_rows_plus_the_mark(self, db_path):
        rows = _rows(db_path)
        assert set(rows) == set(ROWS)
        for pn, row in rows.items():
            stored = ROWS[pn]
            assert row["id"] == stored["id"], pn
            for col in _COMPARED:
                assert _val(row, col) == stored[col], (pn, col)
            specs = _j(row["specifications"])
            assert specs[MARK_KEY] == mark(pn), pn
            kept = {k: v for k, v in specs.items() if k not in _DERIVED}
            assert kept == stored["specifications"], pn

    def test_rows_carry_the_small_class_gain_and_their_old_fit(self, db_path, bikes):
        rows = _rows(db_path)
        for pn, row in rows.items():
            fits = [b for b in bikes if is_compatible(row, b)[0]]
            assert len(fits) == N_FITTED[pn], (pn, len(fits))
            if pn not in SECTION_51:
                continue
            assert pn in SMALL_EXHAUSTS, pn
            mult = _j(row["param_multipliers"])
            assert mult == {_HP: SMALL_EXHAUST_GAIN, _TQ: SMALL_EXHAUST_GAIN}, pn

    def test_listed_rows_carry_the_real_product_and_the_old_name(self, db_path, bikes):
        rows = _rows(db_path)
        for pn, want in LISTED.items():
            row = rows[pn]
            old = _j(row["specifications"])["replaced_from"]
            assert old["part_number"] == pn
            assert old["brand"] == want["brand"], pn
            assert old["model_name"] == want["model_name"], pn
            assert old["audit"] == "mod audit section 52", pn
            assert row["model_name"] != want["model_name"], pn
            assert row["retailer_url"] == mark(pn)["url"], pn
            fits = {b["model_name"] for b in bikes if is_compatible(row, b)[0]}
            assert fits == want["fits"], (pn, fits)


class TestPatch:
    def test_runs_late_and_is_idempotent(self, db_path):
        text = _MAKEFILE.read_text()
        chain = text.split("RESEED_CHAIN :=", 1)[1].split("\n\n", 1)[0]
        names = chain.replace("\\", " ").split()
        # last until the sourced-values patch (sections 81-82), the bike labels
        # and the product names patch (83-84) and the gap-row patch (85-88),
        # which change none of these rows
        assert names[-5:] == [
            _NAME,
            "patch_2026_12_24_sourced_values",
            "patch_2026_12_24_catalog_labels",
            "patch_2026_12_25_product_names",
            "patch_2026_12_26_gap_rows",
        ]
        res = _load_patch().apply(db_path)
        assert all(v == [] for v in res.values()), res

    def test_restores_the_rows_into_a_catalog_that_lacks_them(self, db_path):
        shipped = _rows(db_path)
        tmp = tempfile.mkdtemp(prefix="mq_unverified_old_")
        try:
            old_db = os.path.join(tmp, "motoquant.db")
            shutil.copyfile(_SHIPPED_DB, old_db)
            c = sqlite3.connect(old_db)
            for pn in UNVERIFIED_PARTS:
                c.execute("DELETE FROM parts WHERE part_number = ?", (pn,))
            c.commit()
            c.close()
            patch = _load_patch()
            res = patch.apply(old_db)
            assert sorted(res["restored"]) == sorted(UNVERIFIED_PARTS)
            after = _rows(old_db)
            for pn, row in shipped.items():
                for col in ("id", "specifications", *_COMPARED):
                    assert _val(after[pn], col) == _val(row, col), (pn, col)
            again = patch.apply(old_db)
            assert all(v == [] for v in again.values()), again
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_protected_rows_are_left_alone(self, db_path):
        c = sqlite3.connect(db_path)
        try:
            top = c.execute("SELECT MAX(id) FROM parts").fetchone()[0]
            res = apply_unverified_parts(c, min_id=top, dry_run=True)
            assert res == {"restored": [], "marked": [], "unchanged": []}
        finally:
            c.close()


def test_fresh_seed_carries_the_rows_and_the_mark():
    from motoquant.database.connection import MotoQuantDB
    from motoquant.database.seed import seed_all

    logging.disable(logging.CRITICAL)
    try:
        fresh = MotoQuantDB(":memory:")
        fresh.initialize()
        seed_all(fresh)
        fresh.conn.row_factory = sqlite3.Row
        rows = {
            r["part_number"]: dict(r)
            for r in fresh.conn.execute(
                "SELECT * FROM parts WHERE part_number IN "
                f"({', '.join('?' for _ in UNVERIFIED_PARTS)})",
                list(UNVERIFIED_PARTS),
            )
        }
        fresh.close()
    finally:
        logging.disable(logging.NOTSET)
    assert set(rows) == set(UNVERIFIED_PARTS)
    for pn, row in rows.items():
        stored = ROWS[pn]
        specs = _j(row["specifications"])
        assert specs[MARK_KEY] == mark(pn), pn
        kept = {k: v for k, v in specs.items() if k not in _DERIVED}
        assert kept == stored["specifications"], pn
        # the seed spells some names with the brand in front
        assert row["model_name"].endswith(stored["model_name"]), pn
        for col in (
            "brand",
            "fitment_rules",
            "param_overrides",
            "param_deltas",
            "param_multipliers",
        ):
            assert _val(row, col) == stored[col], (pn, col)


# sections 61 and 83: rows never removed, marked unverified; part ->
# catalog bikes fitted, and the evidence section that holds its reads
# KW-C1-KIT 317 -> 319: the Speed Twin 1200 split (2026-12-21) adds two rows it fits;
# 319 -> 321: the Versys 650 and V-Strom 650 splits (2026-12-21) add two more;
# 321 -> 322: the Monster 1200 split (2026-12-21) adds one; 322 -> 323: the XSR700 split;
# 323 -> 338: the twenty splits of 2026-12-24.
UNSETTLED_FITTED = {
    "KW-C1-KIT": 338,
    "SLX-NS200-ORG": 5,
    "SLX-RE650-ORG": 6,
    "PCR-PANIV4R-AF": 2,
    "YSS-APACHE310-REAR": 1,
    "KYB-NS200-REAR": 5,
    "NSF-PANIV4R-QS": 2,
    "GPTECH-QS-V4": 7,
    "SPE-GSXR1K-QS": 7,
    "HM-QS-VT": 9,
    "FCC-TD-RE650": 6,
    "MR-DRAG-VALVE": 4,
    "HDM-SKID-ADV": 82,
    "LIP-520-120-STD": 276,
}
UNSETTLED_EVIDENCE = {
    pn: "boost_kits" if pn == "KW-C1-KIT" else "product_leads"
    for pn in UNSETTLED_FITTED
}


class TestUnsettled:
    def test_rows_are_neither_removed_nor_restored(self):
        assert set(UNSETTLED_PARTS) == set(UNSETTLED_FITTED)
        for pn in UNSETTLED_PARTS:
            assert pn not in REMOVED_PARTS, pn
            assert pn not in UNVERIFIED_PARTS and pn not in ROWS, pn

    def test_evidence_says_what_was_and_was_not_read(self):
        data = json.loads(_EVIDENCE.read_text())
        ev = {}
        for key in sorted(set(UNSETTLED_EVIDENCE.values())):
            ev.update(data[key]["unsettled"])
        assert set(ev) == set(UNSETTLED_PARTS) == set(UNSETTLED_EVIDENCE)
        for pn, e in ev.items():
            assert e["search_1"] and e["search_2"] and e["not_read"], pn
            assert e["verdict"].startswith("unverified"), pn

    def test_shipped_rows_keep_their_fit_and_carry_the_mark(self, db_path, bikes):
        c = sqlite3.connect(db_path)
        c.row_factory = sqlite3.Row
        try:
            for pn, n in UNSETTLED_FITTED.items():
                row = dict(
                    c.execute(
                        "SELECT * FROM parts WHERE part_number = ?", (pn,)
                    ).fetchone()
                )
                m = _j(row["specifications"])[MARK_KEY]
                assert m == mark(pn), pn
                assert m["status"] == "unverified" and "removed_in" not in m, pn
                assert m["searched"] == UNSETTLED_PARTS[pn]["searched"], pn
                assert m["not_read"] == UNSETTLED_PARTS[pn]["not_read"], pn
                fits = [b for b in bikes if is_compatible(row, b)[0]]
                assert len(fits) == n, (pn, len(fits))
        finally:
            c.close()

    def test_a_missing_row_is_not_put_back(self, db_path):
        tmp = tempfile.mkdtemp(prefix="mq_unsettled_")
        try:
            path = os.path.join(tmp, "motoquant.db")
            shutil.copyfile(db_path, path)
            c = sqlite3.connect(path)
            for pn in UNSETTLED_PARTS:
                c.execute("DELETE FROM parts WHERE part_number = ?", (pn,))
            res = apply_unverified_parts(c)
            left = c.execute(
                "SELECT COUNT(*) FROM parts WHERE part_number IN "
                f"({', '.join('?' for _ in UNSETTLED_PARTS)})",
                list(UNSETTLED_PARTS),
            ).fetchone()[0]
            c.close()
            assert left == 0
            assert not set(res["restored"]) & set(UNSETTLED_PARTS)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
