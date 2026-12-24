"""
tests/test_printed_weights.py
=============================
December 2026 mod audit (reports/mod_audit_2026_12.md, section 32): exhaust
rows whose maker prints the stock and product weights carry that weight
change, with a source mark that covers the mass path alone
(seed_catalogs/printed_weights.py).

* each page was read twice and both reads print the module's weights;
* every catalog bike a row fits is one the page names, or one its year range
  covers that the row marks unverified (section 40);
* the shipped row and a fresh seed carry the printed change and the mark,
  and no row is marked unsourced for its mass;
* the patch is idempotent, fixes an unpatched copy and is in the reseed chain.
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
from motoquant.database.seed_catalogs.printed_weights import (
    LB_TO_KG,
    PRINTED_WEIGHTS,
    mass_change_kg,
    product_kg,
    source_text,
)
from motoquant.database.seed_catalogs.value_sources import (
    SOURCE_MARKS,
    unsourced_paths,
)
from motoquant.parts import is_compatible

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_PATCH = _REPO / "scripts" / "patch_2026_12_15_printed_weights.py"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"
_MAKEFILE = _REPO / "Makefile"
_MASS = "chassis.dry_mass_kg"


def _load_patch():
    spec = importlib.util.spec_from_file_location("patch_printed_weights", _PATCH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _row(conn, pn):
    conn.row_factory = sqlite3.Row
    r = conn.execute(
        "SELECT p.*, pc.name AS category_name FROM parts p "
        "JOIN parts_categories pc ON pc.id = p.category_id WHERE part_number=?",
        (pn,),
    ).fetchone()
    return dict(r) if r else None


def _j(v):
    return json.loads(v) if v else {}


@pytest.fixture(scope="module")
def evidence():
    return json.loads(_EVIDENCE.read_text(encoding="utf-8"))["printed_weights"]


@pytest.fixture(scope="module")
def db_path():
    tmp = tempfile.mkdtemp(prefix="mq_printed_weights_")
    path = os.path.join(tmp, "motoquant.db")
    shutil.copyfile(_SHIPPED_DB, path)
    yield path
    shutil.rmtree(tmp, ignore_errors=True)


@pytest.fixture(scope="module")
def fresh_rows():
    from motoquant.database.connection import MotoQuantDB
    from motoquant.database.seed import seed_all

    logging.disable(logging.CRITICAL)
    try:
        fresh = MotoQuantDB(":memory:")
        fresh.initialize()
        seed_all(fresh)
        rows = {pn: _row(fresh.conn, pn) for pn in PRINTED_WEIGHTS}
        fresh.close()
    finally:
        logging.disable(logging.NOTSET)
    return rows


class TestEvidence:
    def test_every_row_has_evidence_and_nothing_else(self, evidence):
        assert set(evidence["rows"]) == set(PRINTED_WEIGHTS)

    @pytest.mark.parametrize("pn", sorted(PRINTED_WEIGHTS))
    def test_both_reads_print_the_module_weights(self, evidence, pn):
        e, ev = PRINTED_WEIGHTS[pn], evidence["rows"][pn]
        assert ev["code"] == e["code"]
        assert ev["url"].startswith("https://")
        assert ev["read_1"] == ev["read_2_blind"], pn
        r = ev["read_1"]
        if "saving" in e:
            # the page prints the change itself (section 82)
            assert (r["saving"], r["unit"]) == (e["saving"], e["unit"])
            assert r.get("product") == e.get("product")
            assert r["saving"] < 0
            return
        assert (r["stock"], r["product"], r["unit"]) == (
            e["stock"],
            e["product"],
            e["unit"],
        )
        # the printed change is the difference of the printed weights
        assert r["change"] == pytest.approx(r["product"] - r["stock"], abs=0.06)
        assert r["change"] < 0 < r["product"] < r["stock"]

    def test_the_change_is_in_kg(self):
        assert mass_change_kg("SCP-T25-D38") == -1.2
        assert mass_change_kg("TBR-VULCAN-S-M2") == round(-12 * LB_TO_KG, 1) == -5.4
        assert product_kg("TBR-VULCAN-S-M2") == 4.5

    def test_the_mark_covers_mass_only(self):
        assert SOURCE_MARKS["weight_source"] == frozenset({_MASS})


class TestFitment:
    @pytest.mark.parametrize("pn", sorted(PRINTED_WEIGHTS))
    def test_every_fitted_bike_is_one_the_page_names(self, db_path, evidence, pn):
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        part = _row(conn, pn)
        fits = sorted(
            b["model_name"]
            for b in (
                enrich_bike_row_for_fitment(conn, dict(r))
                for r in conn.execute("SELECT * FROM bike_models")
            )
            if is_compatible(part, b)[0]
        )
        conn.close()
        assert fits == sorted(evidence["rows"][pn]["fitted_bikes"])
        covered = PRINTED_WEIGHTS[pn].get("covered", ())
        assert sorted(covered) == sorted(evidence["rows"][pn].get("covered", {}))
        unverified = (
            _j(part["specifications"]).get("fit_check", {}).get("unverified", [])
        )
        for bike in fits:
            if bike in covered:
                # a bike the page's year range covers without naming it is
                # marked unverified on the row (fit_checks.py, section 40)
                assert bike in unverified, (pn, bike)
            else:
                assert bike.startswith(PRINTED_WEIGHTS[pn]["bikes"]), (pn, bike)


class TestShipped:
    @pytest.mark.parametrize("pn", sorted(PRINTED_WEIGHTS))
    def test_row_carries_the_printed_change_and_mark(self, db_path, evidence, pn):
        row = _row(sqlite3.connect(db_path), pn)
        specs = _j(row["specifications"])
        assert _j(row["param_deltas"])[_MASS] == mass_change_kg(pn)
        # a page that prints the saving alone gives no product weight
        assert specs.get("weight_kg") == product_kg(pn)
        assert specs["weight_source"] == source_text(pn)
        assert _MASS not in unsourced_paths(row)
        assert _MASS not in specs.get("unsourced", [])
        # the catalogued guess it replaced is kept
        assert specs.get("mass_was") == evidence["rows"][pn]["mass_was"]

    @pytest.mark.parametrize("pn", sorted(PRINTED_WEIGHTS))
    def test_fresh_seed_carries_the_same_values(self, db_path, fresh_rows, pn):
        shipped = _row(sqlite3.connect(db_path), pn)
        fresh = fresh_rows[pn]
        assert fresh is not None, pn
        assert _j(fresh["param_deltas"]) == _j(shipped["param_deltas"])
        s, f = _j(shipped["specifications"]), _j(fresh["specifications"])
        for key in ("weight_kg", "weight_source", "unsourced"):
            assert f.get(key) == s.get(key), (pn, key)


class TestPatch:
    def test_patch_is_in_the_reseed_chain_after_exhaust_identity(self):
        text = _MAKEFILE.read_text()
        chain = text.split("RESEED_CHAIN", 1)[1].split("\n\n", 1)[0]
        names = [w.strip(" \\=:") for w in chain.split() if w.startswith("patch_")]
        # last until section 34's chamber patch, which touches no exhaust mass
        assert names.index("patch_2026_12_15_printed_weights") > names.index(
            "patch_2026_12_15_exhaust_identity"
        )

    def test_patch_is_idempotent_and_fixes_an_unpatched_copy(self, db_path):
        mod = _load_patch()
        assert mod.apply(db_path) == {"changed": [], "missing": [], "marks_changed": 0}
        conn = sqlite3.connect(db_path)
        specs = _j(
            conn.execute(
                "SELECT specifications FROM parts WHERE part_number='SCP-T25-D38'"
            ).fetchone()[0]
        )
        old = specs.pop("mass_was")
        specs.pop("weight_source")
        specs.pop("weight_kg")
        specs["unsourced"] = [_MASS]
        conn.execute(
            "UPDATE parts SET specifications=?, param_deltas=? "
            "WHERE part_number='SCP-T25-D38'",
            (json.dumps(specs), json.dumps({_MASS: old})),
        )
        conn.commit()
        conn.close()
        res = mod.apply(db_path)
        assert res["changed"] == ["SCP-T25-D38"]
        assert res["marks_changed"] == 1
        row = _row(sqlite3.connect(db_path), "SCP-T25-D38")
        assert _j(row["param_deltas"])[_MASS] == -1.2
        assert _j(row["specifications"])["mass_was"] == -4.0
        assert "unsourced" not in _j(row["specifications"])
        assert mod.apply(db_path)["changed"] == []
