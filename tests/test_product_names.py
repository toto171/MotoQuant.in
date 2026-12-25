"""Mod audit sections 83 and 84: the products behind the names (Dec 2026).

The Duet reads could not find 81 catalog rows under the names they carried.
After a second search each row is removed (its maker does not sell it, or
another row is the same product), marked unverified (the source that would
settle it could not be read) or renamed to the product its maker sells. These
tests hold the renamed rows; removals are held by test_phantom_parts.py,
unverified rows by test_unverified_parts.py, the exhausts by
test_exhaust_identity.py and the Hayabusa turbo kit here:

* each renamed row carries the real product's maker, name, fit and record of
  what changed, and the evidence was read twice;
* the values the real product contradicts are gone, the rest are kept;
* the narrowed rows fit exactly the bikes the maker's list names;
* the patch runs late, changes nothing on the shipped catalog, and turns the
  old rows into the shipped ones; a fresh seed carries the same rows.
"""

from __future__ import annotations

import importlib.util
import json
import logging
import shutil
import sqlite3
from pathlib import Path

import pytest

from motoquant.database.parts_repo import enrich_bike_row_for_fitment
from motoquant.database.seed_catalogs.phantom_parts import REMOVED_PARTS
from motoquant.database.seed_catalogs.product_names import (
    KEY,
    PRODUCT_NAMES,
    TRANSLOGIC_BIKES,
    apply_product_names,
    mark,
)
from motoquant.parts import is_compatible

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"
_NAME = "patch_2026_12_25_product_names"
_PARAMS = ("param_overrides", "param_deltas", "param_multipliers")
_JSON_COLS = ("fitment_rules", "specifications", *_PARAMS)
_BUSA_KIT = "RCC-BUSA08-S1"


def _j(v):
    return json.loads(v) if v else {}


def _connect(path) -> sqlite3.Connection:
    c = sqlite3.connect(path)
    c.row_factory = sqlite3.Row
    return c


def _rows(conn) -> dict[str, dict]:
    pns = [*PRODUCT_NAMES, _BUSA_KIT]
    return {
        r["part_number"]: dict(r)
        for r in conn.execute(
            f"SELECT * FROM parts WHERE part_number IN ({','.join('?' * len(pns))})",
            pns,
        )
    }


def _load_patch():
    spec = importlib.util.spec_from_file_location(
        "patch_product_names", _REPO / "scripts" / f"{_NAME}.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def db_path(tmp_path_factory):
    path = tmp_path_factory.mktemp("product_names") / "motoquant.db"
    shutil.copyfile(_SHIPPED_DB, path)
    return str(path)


@pytest.fixture(scope="module")
def shipped(db_path):
    c = _connect(db_path)
    rows = _rows(c)
    c.close()
    return rows


@pytest.fixture(scope="module")
def bikes(db_path):
    c = _connect(db_path)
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


def _fits(row, bikes) -> set[str]:
    return {b["model_name"] for b in bikes if is_compatible(row, b)[0]}


def test_every_rename_was_read_twice():
    ev = json.loads(_EVIDENCE.read_text(encoding="utf-8"))["product_leads"]
    assert set(ev["renamed"]) == set(PRODUCT_NAMES)
    for pn, e in ev["renamed"].items():
        p = PRODUCT_NAMES[pn]
        assert pn not in REMOVED_PARTS
        assert e["read_1"] and e["read_2"], pn
        assert e["renamed_to"] == {
            "brand": p["brand"],
            "model_name": p["model_name"],
        }, pn
        assert e["values_dropped"] == {k: v for _c, k, v in p.get("drop", ())}, pn


@pytest.mark.parametrize("pn", sorted(PRODUCT_NAMES))
def test_shipped_row_is_the_product(shipped, pn):
    e, row = PRODUCT_NAMES[pn], shipped[pn]
    assert (row["brand"], row["model_name"]) == (e["brand"], e["model_name"])
    assert row["fitment_notes"] == e["fits"]
    assert _j(row["fitment_rules"])["description"] == e["fits"]
    specs = _j(row["specifications"])
    assert specs[KEY] == mark(pn)
    assert (e["brand"], e["model_name"]) != e["was"]
    for k, v in e.get("specs", {}).items():
        assert specs.get(k) == v, k
    for column, path, _old in e.get("drop", ()):
        assert path not in _j(row[column]), path
        assert path not in specs.get("unsourced", ()), path


def test_listed_rows_fit_exactly_the_makers_list(shipped, bikes):
    known = {b["model_name"] for b in bikes}
    for pn, e in PRODUCT_NAMES.items():
        if "models" not in e:
            continue
        assert len(e["models"]) == len(set(e["models"])), pn
        assert set(e["models"]) <= known, (pn, set(e["models"]) - known)
        assert _fits(shipped[pn], bikes) == set(e["models"]), pn
    # the list is not inline fours only, as the old name said
    assert {"RC 390 (2022-2024)", "SV650 (2016-2026)"} <= set(TRANSLOGIC_BIKES)


def test_puigs_parts_change_no_drag(shipped):
    for pn in ("PG-WING-CARBON", "PUIG-RACE-IN-SPT"):
        written = {p for c in _PARAMS for p in _j(shipped[pn][c])}
        assert not {p for p in written if p.startswith("aero.")}, pn


def test_hayabusa_turbo_is_rccs_kit_at_its_printed_boost(shipped, bikes):
    row = shipped[_BUSA_KIT]
    assert row["brand"] == "RCC Turbos" and row["price_usd"] == 5300.0
    o = _j(row["param_overrides"])
    # 4 psi, printed; the old row ran 12
    assert o["forced_induction.target_boost_bar"] == 0.276
    assert not any("intercooler" in k for k in o)
    specs = _j(row["specifications"])
    assert "product_check" not in specs
    assert "forced_induction.target_boost_bar" not in specs["unsourced"]
    assert "chassis.dry_mass_kg" in specs["unsourced"]
    assert _fits(row, bikes) == {"Hayabusa (2008-2012)"}


class TestPatchAndSeed:
    def test_runs_late_and_changes_nothing_on_the_shipped_catalog(self, db_path):
        text = (_REPO / "Makefile").read_text()
        chain = text.split("RESEED_CHAIN :=", 1)[1].split("\n\n", 1)[0]
        # last until the gap-row patch (sections 85-88), which changes none of
        # these rows
        names = chain.replace("\\", " ").split()
        assert names[-2:] == [_NAME, "patch_2026_12_26_gap_rows"]
        res = _load_patch().apply(db_path)
        assert all(v == [] for v in res.values()), res

    def test_old_rows_become_the_shipped_ones(self, tmp_path, shipped):
        old = tmp_path / "old.db"
        shutil.copyfile(_SHIPPED_DB, old)
        c = _connect(old)
        for pn, e in PRODUCT_NAMES.items():
            row = shipped[pn]
            params = {col: _j(row[col]) for col in _PARAMS}
            for column, path, value in e.get("drop", ()):
                params[column][path] = value
            specs = _j(row["specifications"])
            del specs[KEY]
            c.execute(
                "UPDATE parts SET brand=?, model_name=?, fitment_notes=NULL, "
                "specifications=?, param_overrides=?, param_deltas=?, "
                "param_multipliers=? WHERE part_number=?",
                (
                    *e["was"],
                    json.dumps(specs),
                    *(json.dumps(params[col]) for col in _PARAMS),
                    pn,
                ),
            )
        c.commit()
        c.close()
        patch = _load_patch()
        assert patch.apply(str(old))["rows_renamed"] == list(PRODUCT_NAMES)
        c = _connect(old)
        after = _rows(c)
        c.close()
        for pn, row in shipped.items():
            for col in ("brand", "model_name", "fitment_notes", "retailer"):
                assert after[pn][col] == row[col], (pn, col)
            for col in _JSON_COLS:
                assert _j(after[pn][col]) == _j(row[col]), (pn, col)
        assert all(v == [] for v in patch.apply(str(old)).values())

    def test_protected_rows_are_left_alone(self, db_path):
        c = sqlite3.connect(db_path)
        try:
            top = c.execute("SELECT MAX(id) FROM parts").fetchone()[0]
            assert apply_product_names(c, min_id=top, dry_run=True) == {
                "changed": [],
                "unchanged": [],
                "missing": [],
            }
        finally:
            c.close()

    def test_fresh_seed_carries_the_same_rows(self, shipped):
        from motoquant.database.connection import MotoQuantDB
        from motoquant.database.seed import seed_all

        logging.disable(logging.CRITICAL)
        try:
            fresh = MotoQuantDB(":memory:")
            fresh.initialize()
            seed_all(fresh)
            fresh.conn.row_factory = sqlite3.Row
            rows = _rows(fresh.conn)
            fresh.close()
        finally:
            logging.disable(logging.NOTSET)
        assert set(rows) == set(shipped)
        for pn, row in shipped.items():
            for col in ("brand", "model_name", "fitment_notes"):
                assert rows[pn][col] == row[col], (pn, col)
            for col in _JSON_COLS:
                assert _j(rows[pn][col]) == _j(row[col]), (pn, col)
