"""
tests/test_maker_fitment.py
===========================
December 2026 mod audit, part 2 (reports/mod_audit_2026_12.md, section 4):
six Akrapovič exhausts that carry the maker's dyno table had a family
fitment rule (maker, engine, displacement) that also reached generations the
product was never made for: the 2021-on Hayabusa system and slip-on on the
1999 and 2008 Hayabusas, the CBR1000RR-R system on every CBR1000RR since 2004,
the RSV4 1100 system on the 2009 RSV4 1000, the 1299 Panigale system on the
1199, the R 1250 GS slip-on on the R 1200 GS. Each now fits the model years
the dealer pages list for its maker code.

* ``MAKER_FITMENT`` matches the evidence file, whose every source carries two
  reads (the second blind);
* the shipped rows carry the year bounds and fit exactly the catalog bikes
  the evidence names, and the rest of their family rule is untouched;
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
from motoquant.database.seed_catalogs.maker_dyno import (
    MAKER_DYNO,
    MAKER_FITMENT,
    apply_maker_fitment,
    sourced_fitment,
)
from motoquant.parts import is_compatible

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_PATCH = _REPO / "scripts" / "patch_2026_12_15_maker_fitment.py"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"


def _load_patch():
    spec = importlib.util.spec_from_file_location("patch_maker_fitment", _PATCH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def evidence():
    return {e["part_number"]: e for e in json.loads(_EVIDENCE.read_text())["fitment"]}


@pytest.fixture(scope="module")
def db_path():
    tmp = tempfile.mkdtemp(prefix="mq_maker_fitment_")
    path = os.path.join(tmp, "motoquant.db")
    shutil.copyfile(_SHIPPED_DB, path)
    yield path
    shutil.rmtree(tmp, ignore_errors=True)


@pytest.fixture(scope="module")
def conn(db_path):
    c = sqlite3.connect(db_path)
    c.row_factory = sqlite3.Row
    yield c
    c.close()


def _part(conn, pn) -> dict:
    return dict(
        conn.execute(
            "SELECT * FROM parts WHERE brand = 'Akrapovic' AND part_number = ?", (pn,)
        ).fetchone()
    )


def _fitted(conn, part) -> list[str]:
    out = []
    for b in conn.execute("SELECT * FROM bike_models ORDER BY id"):
        fit = enrich_bike_row_for_fitment(conn, dict(b))
        if is_compatible(part, fit)[0]:
            out.append(b["model_name"])
    return out


class TestEvidence:
    def test_every_rule_is_in_the_evidence(self, evidence):
        assert set(evidence) == set(MAKER_FITMENT)
        for pn, f in MAKER_FITMENT.items():
            e = evidence[pn]
            assert e["maker_code"] == MAKER_DYNO[pn]["code"]
            assert e["fits"] == f["fits"]
            assert e["rule"] == {k: f[k] for k in ("year_min", "year_max") if k in f}
            assert [s["url"] for s in e["sources"]] == f["urls"]

    def test_every_source_was_read_twice(self, evidence):
        for pn, e in evidence.items():
            assert len(e["sources"]) >= 2, pn
            code = MAKER_DYNO[pn]["code"]
            for s in e["sources"]:
                assert s["read_1"] and s["read_2_blind"], s["url"]
                assert code in s["read_1"] and code in s["read_2_blind"], s["url"]

    def test_the_rule_is_inside_what_the_pages_print(self, evidence):
        # the first year of the rule is printed by at least one page of the
        # code, in both reads
        for pn, f in MAKER_FITMENT.items():
            year = str(f["year_min"])
            assert any(
                year in s["read_1"] and year in s["read_2_blind"]
                for s in evidence[pn]["sources"]
            ), pn


class TestShippedRows:
    def test_rows_carry_the_maker_years(self, conn):
        for pn, f in MAKER_FITMENT.items():
            rules = json.loads(_part(conn, pn)["fitment_rules"])
            assert rules["tier"] == "family"
            assert rules["match"]["year_min"] == f["year_min"], pn
            assert rules["match"].get("year_max") == f.get("year_max"), pn
            assert MAKER_DYNO[pn]["code"] in rules["description"]

    def test_rows_fit_exactly_the_bikes_in_the_evidence(self, conn, evidence):
        for pn in MAKER_FITMENT:
            got = _fitted(conn, _part(conn, pn))
            assert got == evidence[pn]["catalog_bikes_after"], pn
            assert got, f"{pn} fits no catalog bike"

    def test_only_the_years_changed(self, conn, evidence):
        """Dropping the year bounds gives back the bikes the row fitted
        before, so the rest of the family rule is as it was."""
        for pn in MAKER_FITMENT:
            part = _part(conn, pn)
            rules = json.loads(part["fitment_rules"])
            rules["match"].pop("year_min")
            rules["match"].pop("year_max", None)
            part["fitment_rules"] = json.dumps(rules)
            assert _fitted(conn, part) == evidence[pn]["catalog_bikes_before"], pn

    def test_sourced_fitment_leaves_other_tiers_alone(self):
        exact = {"tier": "exact", "bike_ids": [1, 2]}
        assert sourced_fitment("AK-HAYA-FS-TI", exact) == exact
        assert sourced_fitment("AK-HAYA-FS-TI", None) is None


class TestPatchAndSeed:
    def test_patch_is_idempotent_and_fixes_an_unpatched_copy(self, db_path, conn):
        patch = _load_patch()
        assert patch.apply(db_path)["changed"] == 0
        tmp = tempfile.mkdtemp(prefix="mq_maker_fitment_old_")
        try:
            old = os.path.join(tmp, "old.db")
            shutil.copyfile(db_path, old)
            c = sqlite3.connect(old)
            for pn in MAKER_FITMENT:
                rules = json.loads(_part(conn, pn)["fitment_rules"])
                rules["match"].pop("year_min")
                rules["match"].pop("year_max", None)
                c.execute(
                    "UPDATE parts SET fitment_rules=? WHERE brand='Akrapovic' "
                    "AND part_number=?",
                    (json.dumps(rules), pn),
                )
            c.commit()
            c.close()
            res = patch.apply(old)
            assert res["changed"] == len(MAKER_FITMENT) and res["missing"] == []
            c = sqlite3.connect(old)
            for pn in MAKER_FITMENT:
                got = c.execute(
                    "SELECT fitment_rules FROM parts WHERE brand='Akrapovic' "
                    "AND part_number=?",
                    (pn,),
                ).fetchone()[0]
                assert json.loads(got) == json.loads(_part(conn, pn)["fitment_rules"])
            c.close()
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_protected_rows_are_left_alone(self, db_path):
        c = sqlite3.connect(db_path)
        try:
            top = c.execute("SELECT MAX(id) FROM parts").fetchone()[0]
            res = apply_maker_fitment(c, min_id=top, dry_run=True)
            assert res["changed"] == [] and res["unchanged"] == []
        finally:
            c.close()

    def test_fresh_seed_carries_the_same_rules(self, conn):
        """Seed-source fold rule: the patch is never the only carrier."""
        from motoquant.database.connection import MotoQuantDB
        from motoquant.database.seed import seed_all

        logging.disable(logging.CRITICAL)
        try:
            fresh = MotoQuantDB(":memory:")
            fresh.initialize()
            seed_all(fresh)
            seeded = {
                pn: fresh.conn.execute(
                    "SELECT fitment_rules FROM parts WHERE brand='Akrapovic' "
                    "AND part_number=?",
                    (pn,),
                ).fetchone()
                for pn in MAKER_FITMENT
            }
            fresh.close()
        finally:
            logging.disable(logging.NOTSET)
        for pn in MAKER_FITMENT:
            assert seeded[pn] is not None, f"{pn} is not seeded"
            assert json.loads(seeded[pn][0]) == json.loads(
                _part(conn, pn)["fitment_rules"]
            ), pn
