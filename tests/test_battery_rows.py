"""
tests/test_battery_rows.py
==========================
December 2026 mod audit (reports/mod_audit_2026_12.md, section 12): a battery
cannot take off more weight than the battery it replaces weighs. Three rows
broke that bound on the bikes they are sold for.

* the Antigravity M 1000 RR battery fits only the two M 1000 RR entries
  (their own lithium-ion battery weighs 1,288 g); the Motobatt MBTX20UHD fits
  only the catalog bikes Yuasa lists with the 20 Ah batteries it replaces;
  the Yuasa YTZ10S is named and typed as the AGM battery it is;
* all three savings are withdrawn and kept (rule ``battery_saving``);
* every figure the module cites was read twice (evidence file, "bounds");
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
from motoquant.database.seed_catalogs.battery_rows import (
    BATTERY_FITMENT,
    BATTERY_IDENTITY,
    apply_battery_rows,
)
from motoquant.database.seed_catalogs.withdrawn_values import (
    WITHDRAWALS,
    WITHDRAWN_KEY,
    restore_withdrawn,
)
from motoquant.parts import is_compatible

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_PATCH = _REPO / "scripts" / "patch_2026_12_15_batteries.py"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"
_MASS = "chassis.dry_mass_kg"

# The savings the rows carried before (seed sources).
OLD_SAVINGS = {
    "AGV-M1KRR-RESTART": -2.2,
    "YUA-GSXR1K-YTZ10S": -1.85,
    "BATT-MOT-5": -2.0,
}
FITS = {
    "AGV-M1KRR-RESTART": {"M1000RR (2021-2024)", "M 1000 RR (2025)"},
    "BATT-MOT-5": {
        "Fat Bob 114 (2018-2026)",
        "Street Bob 114 (2021-2026)",
        "Low Rider S 117 (2022-2026)",
        "Low Rider ST (2022-2026)",
        "V-Rod Muscle (2009-2017)",
        "Chief Dark Horse (2022-2026)",
        "Challenger (2020-2026)",
    },
    "YUA-GSXR1K-YTZ10S": {
        "GSX-R 1000 K5/K6",
        "GSX-R 1000 (2001-2002)",
        "GSX-R 1000 (2003-2004)",
        "GSX-R 1000 (2007-2008)",
        "GSX-R 1000 (2009-2011)",
        "GSX-R 1000 (2017-2023)",
        "GSX-R1000R (2026)",
    },
}
# Sources the module rests on; each must be in the evidence file, read twice.
SOURCES = (
    "https://bmw-motorrad.co.uk/en/models/m/m1000rr/technicaldata.html",
    "https://www.bmw-motorrad.co.uk/en/models/m/m1000rr-2023/technicaldata.html",
    "https://www.leebmann24.com/li/en/product/bmw-motorrad-m-lightweight-battery-5-ah-10001014",
    "https://cdn.shopify.com/s/files/1/0656/3128/9563/files/Yuasa-HPMF-YTZ10S-Datasheet.pdf",
    "https://www.yuasabatteries.com/wp-content/uploads/2021/03/2021-Application-Guide.pdf",
    "https://www.yuasabatteries.com/wp-content/uploads/2022/12/2023-Application-Guide-.x26360.pdf",
    "https://www.xpertmotogear.com.au/products/mbtx20uhd",
    "https://www.techbatterysolutions.com/motobatt-mbtx20u-battery",
)


def _load_patch():
    spec = importlib.util.spec_from_file_location("patch_batteries", _PATCH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _j(v) -> dict:
    return json.loads(v) if v else {}


def _rows(conn) -> list[dict]:
    conn.row_factory = sqlite3.Row
    return [dict(r) for r in conn.execute("SELECT * FROM parts ORDER BY id")]


@pytest.fixture(scope="module")
def db_path():
    tmp = tempfile.mkdtemp(prefix="mq_batteries_")
    path = os.path.join(tmp, "motoquant.db")
    shutil.copyfile(_SHIPPED_DB, path)
    yield path
    shutil.rmtree(tmp, ignore_errors=True)


@pytest.fixture(scope="module")
def shipped(db_path):
    c = sqlite3.connect(db_path)
    try:
        rows = {r["part_number"]: r for r in _rows(c)}
        bikes = [
            enrich_bike_row_for_fitment(c, dict(r))
            for r in c.execute(
                "SELECT b.*, m.name AS make FROM bike_models b "
                "JOIN manufacturers m ON m.id = b.manufacturer_id ORDER BY b.id"
            )
        ]
    finally:
        c.close()
    return rows, bikes


class TestShippedRows:
    def test_each_row_fits_only_the_listed_bikes(self, shipped):
        rows, bikes = shipped
        for pn, models in FITS.items():
            fits = {b["model_name"] for b in bikes if is_compatible(rows[pn], b)[0]}
            assert fits == models, pn

    def test_rules_are_the_module_rules(self, shipped):
        rows, _ = shipped
        for pn, rule in BATTERY_FITMENT.items():
            assert _j(rows[pn]["fitment_rules"]) == rule, pn

    def test_names_and_types(self, shipped):
        rows, _ = shipped
        for pn, (name, specs) in BATTERY_IDENTITY.items():
            assert rows[pn]["model_name"] == name
            for k, v in specs.items():
                assert _j(rows[pn]["specifications"])[k] == v, (pn, k)
        assert "lithium" not in rows["YUA-GSXR1K-YTZ10S"]["model_name"].lower()

    def test_savings_are_withdrawn_and_kept(self, shipped):
        rows, _ = shipped
        assert set(WITHDRAWALS["battery_saving"].parts) == set(OLD_SAVINGS)
        for pn, old in OLD_SAVINGS.items():
            row = rows[pn]
            assert _MASS not in _j(row["param_deltas"]), pn
            record = _j(row["specifications"])[WITHDRAWN_KEY][_MASS]
            assert record == {
                "column": "param_deltas",
                "value": old,
                "rule": "battery_saving",
            }, pn

    def test_every_source_is_read_twice(self):
        reads = json.loads(_EVIDENCE.read_text())["bounds"]["reads"]
        by_url = {r["source"]: r for r in reads}
        for url in SOURCES:
            r = by_url[url]
            assert r["read_1"] and r["read_2"], url
            assert r["figures"], url


class TestPatchAndSeed:
    def test_patch_is_idempotent_and_fixes_an_unpatched_copy(self, db_path):
        patch = _load_patch()
        res = patch.apply(db_path)
        assert res == {
            "rows_changed": 0,
            "withdrawn": 0,
            "missing": [],
            "marks_changed": 0,
        }
        tmp = tempfile.mkdtemp(prefix="mq_batteries_old_")
        try:
            old = os.path.join(tmp, "old.db")
            shutil.copyfile(db_path, old)
            c = sqlite3.connect(old)
            shipped = _rows(c)
            # the rows as they were: savings in place and marked, broad rules,
            # the YTZ10S called lithium, the Motobatt called hybrid
            restore_withdrawn(c, ["battery_saving"])
            broad = {
                "AGV-M1KRR-RESTART": {
                    "tier": "family",
                    "match": {
                        "categories": ["sport"],
                        "manufacturers": ["BMW"],
                        "engine_configs": ["I4"],
                        "displacement_min_cc": 990,
                        "displacement_max_cc": 1010,
                    },
                },
                "BATT-MOT-5": {
                    "tier": "category",
                    "match": {"displacement_min_cc": 300},
                    "description": "Motobatt MBTX20UHD Hybrid for all bikes",
                },
            }
            for r in _rows(c):
                pn = r["part_number"]
                if pn not in OLD_SAVINGS:
                    continue
                specs = _j(r["specifications"])
                specs["unsourced"] = [_MASS]
                name = r["model_name"]
                if pn == "YUA-GSXR1K-YTZ10S":
                    specs["type"] = "lithium"
                    specs.pop("weight_kg")
                    name = "Yuasa YTZ10S Lithium Battery Suzuki GSX-R1000 (999cc)"
                if pn == "BATT-MOT-5":
                    specs["technology"] = "hybrid"
                    specs.pop("weight_kg")
                    name = "MBTX20UHD Hybrid"
                rules = broad.get(pn) or _j(r["fitment_rules"])
                c.execute(
                    "UPDATE parts SET model_name=?, specifications=?, "
                    "fitment_rules=? WHERE id=?",
                    (name, json.dumps(specs), json.dumps(rules), r["id"]),
                )
            c.commit()
            c.close()
            res = patch.apply(old)
            assert res["rows_changed"] == 3
            assert res["withdrawn"] == 3
            assert res["marks_changed"] == 3
            c = sqlite3.connect(old)
            for a, b in zip(shipped, _rows(c)):
                for key in ("model_name", "fitment_rules"):
                    assert a[key] == b[key], (a["part_number"], key)
                for key in ("specifications", "param_deltas"):
                    assert _j(a[key]) == _j(b[key]), (a["part_number"], key)
            c.close()
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_protected_rows_are_left_alone(self, db_path):
        c = sqlite3.connect(db_path)
        try:
            top = c.execute("SELECT MAX(id) FROM parts").fetchone()[0]
            res = apply_battery_rows(c, min_id=top, dry_run=True)
            assert res["changed"] == [] and res["unchanged"] == []
        finally:
            c.close()

    def test_fresh_seed_carries_the_fixes(self):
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
        for pn, rule in BATTERY_FITMENT.items():
            assert _j(rows[pn]["fitment_rules"]) == rule, pn
        for pn, (name, _specs) in BATTERY_IDENTITY.items():
            assert rows[pn]["model_name"] == name, pn
        for pn, old in OLD_SAVINGS.items():
            assert _MASS not in _j(rows[pn]["param_deltas"]), pn
            record = _j(rows[pn]["specifications"])[WITHDRAWN_KEY][_MASS]
            assert record["value"] == old, pn
