"""
tests/test_named_fitment.py
===========================
December 2026 mod audit (reports/mod_audit_2026_12.md, section 19): rows
named for one bike fit the bikes they are named for and the bikes the maker's
list for that product names, not every model of the same maker and engine
size.

* each row fits exactly the bikes in the evidence file, and lost only bikes
  (no bike was added);
* each rule is the module rule; every source was read twice;
* no dropped bike is one the row is named for, unless the maker sells it a
  different part;
* the patch is idempotent and fixes an unpatched copy; a fresh seed carries
  the same rules (seed-source fold).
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
from motoquant.database.seed_catalogs.named_fitment import (
    NAMED_FITMENT,
    apply_named_fitment,
    named_fitment,
)
from motoquant.parts import is_compatible

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_PATCH = _REPO / "scripts" / "patch_2026_12_15_named_fitment.py"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"

# Bikes each row lost. A named bike may only go where the maker sells it a
# different part (DNA: the 2015-18 S 1000 RR and the 2025 M 1000 RR).
DROPPED = {
    "SS-GN-CRUISE": {"Diavel 1260 S (2019-2022)", "V100 Mandello S (2022-2026)"},
    "VH-HO-2IN1": {"Diavel 1260 S (2019-2022)", "V100 Mandello S (2022-2026)"},
    "SCP-R1-FULL": {"FZ1 Fazer (2006-2015)"},
    "REM-R1250GS-SLP": {"R 1250 RT (2021-2024)"},
    "DNA-M1KRR-AF": {
        "S 1000 RR (2015-2018)",
        "M 1000 RR (2025)",
        "HP4 Race (2017-2018)",
    },
    "AR-S1KRR-PR": {
        "M1000RR (2021-2024)",
        "M 1000 RR (2025)",
        "HP4 Race (2017-2018)",
        "M 1000 XR (2024-2026)",
    },
    "BMC-NS200-AF": {"Pulsar RS 200 (2015-2024)", "Pulsar 200 (2007-2012)"},
    "KH-EX-NS200-FULL": {"Pulsar 200 (2007-2012)"},
    "GPR-EVO4-HIM": {
        "Scram 411 (2022-2026)",
        "Scram 440 (2025-2026)",
        "Scram 450 (2024-2026)",
    },
}
OTHER_PART_FROM_MAKER = {
    ("DNA-M1KRR-AF", "M 1000 RR (2025)"),
}


def _load_patch():
    spec = importlib.util.spec_from_file_location("patch_named_fitment", _PATCH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _j(v) -> dict:
    return json.loads(v) if v else {}


def _rows(conn) -> list[dict]:
    conn.row_factory = sqlite3.Row
    return [dict(r) for r in conn.execute("SELECT * FROM parts ORDER BY id")]


def _bikes(conn) -> list[dict]:
    conn.row_factory = sqlite3.Row
    return [
        enrich_bike_row_for_fitment(conn, dict(r))
        for r in conn.execute("SELECT * FROM bike_models ORDER BY id")
    ]


def _fits(part: dict, bikes: list[dict]) -> list[str]:
    return [b["model_name"] for b in bikes if is_compatible(part, b)[0]]


@pytest.fixture(scope="module")
def evidence():
    sec = json.loads(_EVIDENCE.read_text())["named_fitment"]
    return {e["part_number"]: e for e in sec["rows"]}


@pytest.fixture(scope="module")
def db_path():
    tmp = tempfile.mkdtemp(prefix="mq_named_fitment_")
    path = os.path.join(tmp, "motoquant.db")
    shutil.copyfile(_SHIPPED_DB, path)
    yield path
    shutil.rmtree(tmp, ignore_errors=True)


@pytest.fixture(scope="module")
def shipped(db_path):
    c = sqlite3.connect(db_path)
    try:
        rows = {r["part_number"]: r for r in _rows(c)}
        bikes = _bikes(c)
    finally:
        c.close()
    return rows, bikes


class TestEvidence:
    def test_every_row_is_in_the_evidence(self, evidence):
        assert set(evidence) == set(NAMED_FITMENT) == set(DROPPED)
        for pn, f in NAMED_FITMENT.items():
            e = evidence[pn]
            assert e["fits"] == f["fits"], pn
            assert e["rule_adds"] == f["add"], pn
            assert [s["url"] for s in e["sources"]] == f["urls"], pn
            assert set(e["dropped"]) == DROPPED[pn], pn

    def test_every_source_was_read_twice(self, evidence):
        for pn, e in evidence.items():
            assert e["sources"], pn
            for s in e["sources"]:
                assert s["read_1"] and s["read_2"] and s["read_2_by"], s["url"]

    def test_leads_are_kept(self):
        sec = json.loads(_EVIDENCE.read_text())["named_fitment"]
        assert sec["leads"], "rows left unchanged must stay listed"


class TestShippedRows:
    def test_rows_fit_exactly_the_bikes_in_the_evidence(self, shipped, evidence):
        rows, bikes = shipped
        for pn in NAMED_FITMENT:
            got = _fits(rows[pn], bikes)
            assert got == evidence[pn]["catalog_bikes_after"], pn
            assert got, f"{pn} fits no catalog bike"

    def test_rules_are_the_module_rules(self, shipped):
        rows, _ = shipped
        for pn, f in NAMED_FITMENT.items():
            rules = _j(rows[pn]["fitment_rules"])
            assert rules["tier"] == "family", pn
            for key, value in f["add"].items():
                assert rules["match"][key] == value, (pn, key)
            assert rules["description"].startswith(f["fits"]), pn

    def test_rows_only_lost_bikes(self, evidence):
        for pn, e in evidence.items():
            before, after = e["catalog_bikes_before"], e["catalog_bikes_after"]
            assert set(after) <= set(before), pn
            assert set(before) - set(after) == DROPPED[pn], pn

    def test_named_models_exist_in_the_catalog(self, shipped):
        _, bikes = shipped
        names = {b["model_name"] for b in bikes}
        for pn, f in NAMED_FITMENT.items():
            for m in f["add"].get("models", []):
                assert m in names, (pn, m)

    def test_cruiser_systems_fit_only_harley_and_indian(self, shipped):
        rows, bikes = shipped
        for pn in ("SS-GN-CRUISE", "VH-HO-2IN1"):
            makers = {b["manufacturer"] for b in bikes if is_compatible(rows[pn], b)[0]}
            assert makers == {"Harley-Davidson", "Indian"}, pn

    def test_a_dropped_named_bike_has_its_own_part(self, shipped):
        # a row keeps the bikes its name names; the M 1000 RR filter loses
        # only the 2025 update, which DNA lists under another filter
        rows, _ = shipped
        for pn, dropped in DROPPED.items():
            row_name = rows[pn]["model_name"].replace(" ", "").lower()
            for bike in dropped:
                name = bike.split(" (")[0].replace(" ", "").lower()
                named = name in row_name
                assert named == ((pn, bike) in OTHER_PART_FROM_MAKER), (pn, bike)


class TestPatchAndSeed:
    def test_patch_is_idempotent_and_fixes_an_unpatched_copy(self, db_path):
        patch = _load_patch()
        assert patch.apply(db_path) == {"changed": 0, "missing": []}
        tmp = tempfile.mkdtemp(prefix="mq_named_fitment_old_")
        try:
            old = os.path.join(tmp, "old.db")
            shutil.copyfile(db_path, old)
            c = sqlite3.connect(old)
            shipped = _rows(c)
            for r in shipped:
                if r["part_number"] not in NAMED_FITMENT:
                    continue
                rules = _j(r["fitment_rules"])
                for key in NAMED_FITMENT[r["part_number"]]["add"]:
                    rules["match"].pop(key)
                rules["description"] = "broad family rule"
                c.execute(
                    "UPDATE parts SET fitment_rules=? WHERE id=?",
                    (json.dumps(rules), r["id"]),
                )
            c.commit()
            bikes = _bikes(c)
            widened = {r["part_number"]: r for r in _rows(c)}
            for pn in NAMED_FITMENT:
                assert DROPPED[pn] <= set(_fits(widened[pn], bikes)), pn
            c.close()
            assert patch.apply(old) == {"changed": len(NAMED_FITMENT), "missing": []}
            c = sqlite3.connect(old)
            for a, b in zip(shipped, _rows(c)):
                assert _j(a["fitment_rules"]) == _j(b["fitment_rules"]), a[
                    "part_number"
                ]
            c.close()
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_a_non_family_rule_is_left_alone(self):
        rules = {"tier": "universal", "match": {}}
        assert named_fitment("SS-GN-CRUISE", rules) == rules

    def test_protected_rows_are_left_alone(self, db_path):
        c = sqlite3.connect(db_path)
        try:
            top = c.execute("SELECT MAX(id) FROM parts").fetchone()[0]
            res = apply_named_fitment(c, min_id=top, dry_run=True)
            assert res["changed"] == [] and res["unchanged"] == []
        finally:
            c.close()

    def test_fresh_seed_carries_the_rules(self):
        """Seed-source fold rule: the patch is never the only carrier."""
        from motoquant.database.connection import MotoQuantDB
        from motoquant.database.seed import seed_all

        logging.disable(logging.CRITICAL)
        try:
            fresh = MotoQuantDB(":memory:")
            fresh.initialize()
            seed_all(fresh)
            rows = {r["part_number"]: r for r in _rows(fresh.conn)}
            fresh.close()
        finally:
            logging.disable(logging.NOTSET)
        for pn, f in NAMED_FITMENT.items():
            rules = _j(rows[pn]["fitment_rules"])
            for key, value in f["add"].items():
                assert rules["match"][key] == value, (pn, key)
