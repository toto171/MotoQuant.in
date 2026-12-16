"""
tests/test_layout_proxies.py
============================
December 2026 mod audit, section 47 (reports/mod_audit_2026_12.md;
seed_catalogs/layout_proxies.py): parts whose family rule uses engine layout
as a stand-in for a kind of bike must not lose the bikes their maker lists
when a wrongly stored layout is corrected.

* ``also_models`` lets a named bike through whatever the rest of the rule
  says, and a rule with nothing else fits only the bikes it names;
* every kept fit gives a status and a listing, every dropped fit a reason,
  no bike is both kept and dropped by one row, and every bike is in the
  catalog with the layout the audit says it is stored with;
* on the shipped catalog the rows carry the names and the mark, and no fit
  depends on them while the layouts stand as stored;
* with the documents' layouts applied, exactly the dropped fits go, nothing
  is gained, and the kept and bike-named fits stay;
* a fresh seed writes the same rules; the patch is idempotent, leaves
  protected rows alone and runs after the passes that write these rules;
* the evidence file holds the same lists.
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
from motoquant.database.seed_catalogs.layout_proxies import (
    CORRECTED_LAYOUTS,
    DROPPED,
    KEPT,
    RULE_FIXES,
    SECTION,
    URLS,
    apply_layout_proxies,
    kept_bikes,
)
from motoquant.parts import is_compatible

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_PATCH = _REPO / "scripts" / "patch_2026_12_16_layout_proxies.py"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"
_MAKEFILE = _REPO / "Makefile"
_ROWS = sorted(set(KEPT) | set(DROPPED) | set(RULE_FIXES))


def _rule(**match) -> dict:
    return {"fitment_rules": json.dumps({"tier": "family", "match": match})}


def _bike(name: str, layout: str = "I4") -> dict:
    return {
        "id": 1,
        "model_name": name,
        "manufacturer": "Honda",
        "cylinder_config": layout,
        "displacement_cc": 748,
        "category": "sport",
    }


class TestAlsoModels:
    def test_a_named_bike_fits_whatever_the_window_says(self):
        part = _rule(engine_configs=["I4"], also_models=["RC30 (VFR750R) (1988-1992)"])
        assert is_compatible(part, _bike("rc30 (vfr750r) (1988-1992)", "V4"))[0]
        assert not is_compatible(part, _bike("VFR800F", "V4"))[0]
        assert is_compatible(part, _bike("CBR600F", "I4"))[0]

    def test_a_rule_with_only_names_fits_only_them(self):
        part = _rule(also_models=["RS250 (1995-2002)"])
        assert is_compatible(part, _bike("RS250 (1995-2002)", "V2"))[0]
        assert not is_compatible(part, _bike("RS125 (1995-2012)", "I1"))[0]


class TestLists:
    def test_every_entry_is_settled_once(self):
        for pn in KEPT:
            for bike, (status, why) in KEPT[pn].items():
                assert status in ("listed", "unverified"), (pn, bike)
                assert why.strip(), (pn, bike)
                assert bike not in DROPPED.get(pn, {}), (pn, bike)
        for pn in DROPPED:
            assert all(w.strip() for w in DROPPED[pn].values()), pn
        bikes = {m for _, m in CORRECTED_LAYOUTS}
        for pn in _ROWS:
            named = set(KEPT.get(pn, {})) | set(DROPPED.get(pn, {}))
            assert named <= bikes, (pn, named - bikes)
        assert all(fix.get("why") for fix in RULE_FIXES.values())

    def test_urls(self):
        assert len(URLS) == len(set(URLS)) >= 20
        assert all(u.startswith("https://") for u in URLS)

    def test_bikes_are_stored_as_the_audit_says(self, shipped):
        _, _, bikes = shipped
        stored = {
            (b["manufacturer"], b["model_name"]): b["cylinder_config"] for b in bikes
        }
        for key, (was, true) in CORRECTED_LAYOUTS.items():
            assert key in stored, key
            # Either still as stored or already corrected by the layout audit.
            assert stored[key] in (was, true), key


def _rows(conn) -> dict[str, dict]:
    conn.row_factory = sqlite3.Row
    out = {}
    for pn in _ROWS:
        r = conn.execute("SELECT * FROM parts WHERE part_number=?", (pn,)).fetchone()
        assert r is not None, pn
        out[pn] = dict(r)
    return out


def _bikes(conn) -> list[dict]:
    conn.row_factory = sqlite3.Row
    return [
        enrich_bike_row_for_fitment(conn, dict(r))
        for r in conn.execute(
            """SELECT bm.*, m.name AS manufacturer FROM bike_models bm
               JOIN manufacturers m ON m.id = bm.manufacturer_id ORDER BY bm.id"""
        )
    ]


@pytest.fixture(scope="module")
def db_path():
    tmp = tempfile.mkdtemp(prefix="mq_layout_proxies_")
    path = os.path.join(tmp, "motoquant.db")
    shutil.copyfile(_SHIPPED_DB, path)
    yield path
    shutil.rmtree(tmp, ignore_errors=True)


@pytest.fixture(scope="module")
def shipped(db_path):
    c = sqlite3.connect(db_path)
    try:
        rows = _rows(c)
        bikes = _bikes(c)
    finally:
        c.close()
    return c, rows, bikes


def _with_layout(bikes, which: int) -> list[dict]:
    """The held bikes at their stored (0) or documented (1) layout."""
    out = []
    for b in bikes:
        key = (b["manufacturer"], b["model_name"])
        if key in CORRECTED_LAYOUTS:
            b = {**b, "cylinder_config": CORRECTED_LAYOUTS[key][which]}
        out.append(b)
    return out


def _held(bikes) -> list[dict]:
    return [
        b for b in bikes if (b["manufacturer"], b["model_name"]) in CORRECTED_LAYOUTS
    ]


class TestShipped:
    def test_rows_name_the_kept_bikes_and_carry_the_mark(self, shipped):
        _, rows, _ = shipped
        for pn in KEPT:
            rules = json.loads(rows[pn]["fitment_rules"])
            assert rules["match"]["also_models"] == kept_bikes(pn), pn
            mark = json.loads(rows[pn]["specifications"])["layout_proxy"]
            assert mark["audit"] == SECTION
            assert mark["also_models"] == kept_bikes(pn)
            assert set(mark["unverified"]) == {
                b for b, (s, _) in KEPT[pn].items() if s == "unverified"
            }

    def test_bike_named_rows_name_no_layout(self, shipped):
        _, rows, _ = shipped
        for pn, fix in RULE_FIXES.items():
            match = json.loads(rows[pn]["fitment_rules"])["match"]
            for key in fix.get("drop", []):
                assert key not in match, pn
            for key, value in fix.get("set", {}).items():
                assert match[key] == value, pn

    def test_no_fit_depends_on_the_names_at_the_stored_layout(self, shipped):
        _, rows, bikes = shipped
        stored = _with_layout(bikes, 0)
        for pn in KEPT:
            rules = json.loads(rows[pn]["fitment_rules"])
            rules["match"].pop("also_models")
            without = {**rows[pn], "fitment_rules": json.dumps(rules)}
            for b in stored:
                assert is_compatible(rows[pn], b)[0] == is_compatible(without, b)[0], (
                    pn,
                    b["model_name"],
                )

    def test_documented_layouts_drop_exactly_the_dropped_fits(self, shipped):
        _, rows, bikes = shipped
        before = _held(_with_layout(bikes, 0))
        after = _held(_with_layout(bikes, 1))
        lost, gained = set(), set()
        for pn, row in rows.items():
            for b0, b1 in zip(before, after):
                f0, f1 = is_compatible(row, b0)[0], is_compatible(row, b1)[0]
                if f0 and not f1:
                    lost.add((pn, b0["model_name"]))
                if f1 and not f0:
                    gained.add((pn, b0["model_name"]))
        want = {(pn, b) for pn, d in DROPPED.items() for b in d}
        assert lost == want
        assert not gained

    def test_kept_and_named_fits_stay_at_the_documented_layout(self, shipped):
        _, rows, bikes = shipped
        after = {b["model_name"]: b for b in _held(_with_layout(bikes, 1))}
        for pn, d in KEPT.items():
            for bike in d:
                assert is_compatible(rows[pn], after[bike])[0], (pn, bike)
        named = {
            "AK-R12GS-SLIP-TI": "R 1250 GS (2019-2025)",
            "REM-R1250GS-SLP": "R 1250 GS (2019-2025)",
            "REM-R1200GS-FS": "R1200GS (2013-2018)",
            "JOLLY-JS0600SS": "RG500 Gamma (1985-1987)",
        }
        for pn, bike in named.items():
            assert is_compatible(rows[pn], after[bike])[0], (pn, bike)
        assert not is_compatible(rows["ZT-PDCI-12-RS125"], after["RS250 (1995-2002)"])[
            0
        ]


@pytest.fixture(scope="module")
def fresh():
    from motoquant.database.connection import MotoQuantDB
    from motoquant.database.seed import seed_all

    logging.disable(logging.CRITICAL)
    try:
        db = MotoQuantDB(":memory:")
        db.initialize()
        seed_all(db)
        rows = {}
        for pn in set(KEPT) | set(RULE_FIXES):
            r = db.conn.execute(
                "SELECT fitment_rules FROM parts WHERE part_number=?", (pn,)
            ).fetchone()
            rows[pn] = json.loads(r[0]) if r else None
        db.close()
    finally:
        logging.disable(logging.NOTSET)
    return rows


class TestSeed:
    def test_fresh_seed_writes_the_same_rules(self, fresh, shipped):
        _, rows, _ = shipped
        for pn, rules in fresh.items():
            assert rules is not None, pn
            shipped_match = json.loads(rows[pn]["fitment_rules"])["match"]
            for key in ("also_models", "engine_configs", "models"):
                assert rules["match"].get(key) == shipped_match.get(key), (pn, key)


def _load_patch():
    spec = importlib.util.spec_from_file_location("layout_patch", _PATCH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestPatch:
    def test_idempotent_on_the_shipped_catalog(self, db_path):
        out = _load_patch().apply(db_path)
        assert out["changed"] == [] and out["missing"] == []

    def test_protected_rows_are_left_alone(self, db_path):
        c = sqlite3.connect(db_path)
        try:
            top = c.execute("SELECT MAX(id) FROM parts").fetchone()[0]
            out = apply_layout_proxies(c, min_id=top, dry_run=True)
        finally:
            c.close()
        assert out["changed"] == []
        assert sorted(out["missing"]) == sorted(set(KEPT) | set(RULE_FIXES))

    def test_runs_after_the_passes_that_write_these_rules(self):
        text = _MAKEFILE.read_text()
        chain = text.split("RESEED_CHAIN", 1)[1].split("\n\n", 1)[0]
        names = [w.strip(" \\=:") for w in chain.split() if w.startswith("patch_")]
        at = names.index("patch_2026_12_16_layout_proxies")
        assert at > names.index("patch_2026_12_16_maker_lines")
        assert at > names.index("patch_2026_12_15_named_fitment")


class TestEvidence:
    def test_evidence_holds_the_same_lists(self):
        data = json.loads(_EVIDENCE.read_text(encoding="utf-8"))["layout_proxies"]
        kept = {
            pn: {b: {"status": s, "listing": w} for b, (s, w) in d.items()}
            for pn, d in KEPT.items()
        }
        assert data["kept"] == kept
        assert data["dropped"] == DROPPED
        assert set(data["rule_fixes"]) == set(RULE_FIXES)
        assert data["urls"] == URLS
