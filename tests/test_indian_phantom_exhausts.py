"""Mod audit section 50: five Indian small-bike exhausts no maker sells.

Red Rooster Performance's "R15 V4" slip-on (Red Rooster lists nothing for any
R15) and the KustomHub Pulsar NS200, TFC Apache RR 310, "Daytona Sports"
Xtreme 160R and Trishul CB300R systems (no exhaust maker of those names) are
removed (``seed_catalogs/phantom_parts.py``; ``reports/mod_audit_2026_12.md``
section 50). These tests hold:

* the five are on the removal list, with both searches in the evidence file;
* the shipped catalog has none of them, and every bike they fitted keeps an
  exhaust row;
* the patch runs after the other phantom patches and changes nothing on the
  shipped catalog, and on a catalog that still holds a row it removes it.
"""

from __future__ import annotations

import importlib.util
import json
import os
import shutil
import sqlite3
import tempfile
from pathlib import Path

import pytest

from motoquant.database.parts_repo import enrich_bike_row_for_fitment
from motoquant.database.seed_catalogs.exhaust_class import SMALL_EXHAUSTS
from motoquant.database.seed_catalogs.phantom_parts import REMOVED_PARTS
from motoquant.parts import is_compatible

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_MAKEFILE = _REPO / "Makefile"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"
_PATCH = _REPO / "scripts" / "patch_2026_12_16_indian_phantom_exhausts.py"
_NAME = "patch_2026_12_16_indian_phantom_exhausts"

# part -> the catalog bikes it fitted before section 50
FITTED = {
    "RRP-EX-R15V4-SLP": {
        "YZF-R15 V4 (2021-2024)",
        "YZF-R15 V3 (2017-2021)",
        "Exciter 155 VVA (Vietnam) (2021-2026)",
        "YZF-R15M (2021-2024)",
    },
    "KH-EX-NS200-FULL": {
        "Pulsar NS 200 (2017-2024)",
        "Pulsar RS 200 (2015-2024)",
        "Pulsar NS200 (2012-2016)",
        "Pulsar NS200 BS6 (2020-2026)",
    },
    "TFC-APACHE310-FULL": {"Apache RR 310 (2018-2024)"},
    "DYS-XTREME160-FULL": {"Xtreme 160R (2020-2024)"},
    "TSL-CB300R-SLP": {"CB 300R (2019-2024)"},
}


def _load_patch():
    spec = importlib.util.spec_from_file_location("patch_indian_phantom", _PATCH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def db_path():
    tmp = tempfile.mkdtemp(prefix="mq_indian_phantom_")
    path = os.path.join(tmp, "motoquant.db")
    shutil.copyfile(_SHIPPED_DB, path)
    yield path
    shutil.rmtree(tmp, ignore_errors=True)


def _catalog(path: str) -> tuple[dict[str, dict], list[dict]]:
    c = sqlite3.connect(path)
    c.row_factory = sqlite3.Row
    try:
        exhausts = {
            r["part_number"]: dict(r)
            for r in c.execute(
                "SELECT p.* FROM parts p JOIN parts_categories pc "
                "ON pc.id = p.category_id WHERE pc.name = 'exhaust'"
            )
        }
        bikes = [
            enrich_bike_row_for_fitment(c, dict(r))
            for r in c.execute(
                "SELECT bm.*, m.name AS manufacturer FROM bike_models bm "
                "JOIN manufacturers m ON m.id = bm.manufacturer_id"
            )
        ]
    finally:
        c.close()
    return exhausts, bikes


class TestEvidence:
    def test_each_row_is_listed_and_was_searched_for_twice(self):
        rows = json.loads(_EVIDENCE.read_text())["phantom_parts"]["rows"]
        for pn in FITTED:
            assert pn in REMOVED_PARTS, pn
            row = rows[pn]
            assert row["search_1"].startswith("the audit, 16 Dec 2026"), pn
            assert row["search_2"].startswith("not found"), pn
            assert "fresh reader" in row["search_2"], pn
            assert row["nearest_real"], pn
            assert row["quarter_mile_gain_s"]["bikes"] == len(FITTED[pn]), pn

    def test_no_class_list_names_them(self):
        assert not set(FITTED) & set(SMALL_EXHAUSTS)


class TestShippedCatalog:
    def test_the_rows_are_gone_and_every_bike_keeps_an_exhaust(self, db_path):
        exhausts, bikes = _catalog(db_path)
        assert not set(FITTED) & set(exhausts)
        by_name = {b["model_name"]: b for b in bikes}
        for pn, names in FITTED.items():
            for name in names:
                bike = by_name[name]
                kept = [p for p, row in exhausts.items() if is_compatible(row, bike)[0]]
                assert kept, (pn, name)


class TestPatch:
    def test_runs_after_the_other_phantom_patches_and_is_idempotent(self, db_path):
        text = _MAKEFILE.read_text()
        chain = text.split("RESEED_CHAIN :=", 1)[1].split("\n\n", 1)[0]
        names = chain.replace("\\", " ").split()
        at = names.index(_NAME)
        assert at > names.index("patch_2026_12_15_remove_phantom_parts")
        assert at > names.index("patch_2026_12_16_red_baron_phantom")
        res = _load_patch().apply(db_path)
        assert res == {"removed": [], "class_rows_changed": [], "marks_changed": []}

    def test_removes_a_row_an_older_catalog_still_holds(self):
        tmp = tempfile.mkdtemp(prefix="mq_indian_phantom_old_")
        try:
            old_db = os.path.join(tmp, "motoquant.db")
            shutil.copyfile(_SHIPPED_DB, old_db)
            c = sqlite3.connect(old_db)
            cat = c.execute(
                "SELECT id FROM parts_categories WHERE name = 'exhaust'"
            ).fetchone()[0]
            c.execute(
                "INSERT INTO parts (category_id, brand, model_name, part_number, "
                "specifications) VALUES (?, 'Trishul', "
                "'Trishul Slip-On Honda CB300R (286cc)', 'TSL-CB300R-SLP', '{}')",
                (cat,),
            )
            c.commit()
            c.close()
            patch = _load_patch()
            assert patch.apply(old_db)["removed"] == ["TSL-CB300R-SLP"]
            exhausts, _ = _catalog(old_db)
            assert "TSL-CB300R-SLP" not in exhausts
            assert patch.apply(old_db)["removed"] == []
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
