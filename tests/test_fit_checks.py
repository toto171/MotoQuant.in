"""
tests/test_fit_checks.py
========================
December 2026 mod audit (reports/mod_audit_2026_12.md, section 40): a row
whose fit was narrowed to its maker's list records which fitted bikes that
list was read for, and marks every other fitted bike unverified
(seed_catalogs/fit_checks.py).

* the checked and unverified bikes are exactly the bikes the row fits on the
  shipped catalog, as in the evidence file, and a fresh seed writes the same
  mark; a kept bike the list does not name says why it is kept;
* section 40's three SC-Project rows: the SC1-R fits the F3 800 and the
  F3 RR, not the Dragsters, and is renamed; the Africa Twin row is the Rally
  Raid titanium; both carry the printed weight change;
* the patch is idempotent, rebuilds the rows as main had them, leaves
  protected rows alone and runs after the passes it reruns.

Section 42's maker-line rows (seed_catalogs/maker_lines.py) carry the same
mark; tests/test_maker_lines.py covers what is particular to them.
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
from motoquant.database.seed_catalogs.exhaust_class import LARGE_SLIP_ONS
from motoquant.database.seed_catalogs.exhaust_identity import EXHAUST_IDENTITY
from motoquant.database.seed_catalogs.fit_checks import (
    FIT_CHECKS,
    KEY,
    apply_fit_checks,
    fit_check,
)
from motoquant.database.seed_catalogs.named_fitment import NAMED_FITMENT
from motoquant.database.seed_catalogs.printed_weights import (
    PRINTED_WEIGHTS,
    mass_change_kg,
)
from motoquant.parts import is_compatible

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_PATCH = _REPO / "scripts" / "patch_2026_12_15_sc_project_fitment.py"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"
_MAKEFILE = _REPO / "Makefile"
_MASS = "chassis.dry_mass_kg"
_HP = "engine.peak_power_hp"
_SC1R = "SCP-SC1R-MV-B3"
_AT = "SCP-AFTATWIN-SLIP"
_DRAG = "SCP-M02-38C"
_DRAGSTERS = ["Brutale 800 Dragster (2016-2023)", "Dragster 800 RR (2018-2026)"]


def _load_patch():
    spec = importlib.util.spec_from_file_location("patch_sc_project_fitment", _PATCH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _row(conn, pn):
    conn.row_factory = sqlite3.Row
    r = conn.execute("SELECT * FROM parts WHERE part_number=?", (pn,)).fetchone()
    return dict(r) if r else None


def _j(v):
    return json.loads(v) if v else {}


def _fitted(conn, part: dict) -> list[str]:
    conn.row_factory = sqlite3.Row
    bikes = [
        enrich_bike_row_for_fitment(conn, dict(r))
        for r in conn.execute("SELECT * FROM bike_models ORDER BY id")
    ]
    return sorted({b["model_name"] for b in bikes if is_compatible(part, b)[0]})


@pytest.fixture(scope="module")
def evidence():
    """Section 40's evidence, with the fit checks of every section that
    records some (section 42's maker lines too)."""
    data = json.loads(_EVIDENCE.read_text(encoding="utf-8"))
    out = dict(data["sc_project_fitment"])
    checks = {}
    for section in data.values():
        if isinstance(section, dict) and "fit_checks" in section:
            assert not set(checks) & set(section["fit_checks"])
            checks.update(section["fit_checks"])
    out["fit_checks"] = checks
    return out


@pytest.fixture(scope="module")
def db_path():
    tmp = tempfile.mkdtemp(prefix="mq_fit_checks_")
    path = os.path.join(tmp, "motoquant.db")
    shutil.copyfile(_SHIPPED_DB, path)
    yield path
    shutil.rmtree(tmp, ignore_errors=True)


@pytest.fixture(scope="module")
def shipped(db_path):
    c = sqlite3.connect(db_path)
    try:
        rows = {pn: _row(c, pn) for pn in FIT_CHECKS}
        fits = {pn: _fitted(c, rows[pn]) for pn in FIT_CHECKS}
    finally:
        c.close()
    return rows, fits


@pytest.fixture(scope="module")
def fresh():
    from motoquant.database.connection import MotoQuantDB
    from motoquant.database.seed import seed_all

    logging.disable(logging.CRITICAL)
    try:
        db = MotoQuantDB(":memory:")
        db.initialize()
        seed_all(db)
        rows = {pn: _row(db.conn, pn) for pn in FIT_CHECKS}
        db.close()
    finally:
        logging.disable(logging.NOTSET)
    return rows


class TestModule:
    def test_every_entry_says_what_was_read(self):
        for pn, e in FIT_CHECKS.items():
            assert e["checked"], pn
            assert "mod audit section" in e["basis"], pn
            both = list(e["checked"]) + list(e["unverified"])
            assert len(set(both)) == len(both), pn
            # a kept bike the maker's list does not name says why it is kept
            assert bool(e["unverified"]) == bool(e["unverified_why"]), pn

    def test_the_mark_is_the_entry(self):
        mark = fit_check(_DRAG)
        assert mark["checked"] == ["Brutale 800 Dragster (2016-2023)"]
        assert mark["unverified"] == ["Dragster 800 RR (2018-2026)"]
        assert mark["unverified_why"] == FIT_CHECKS[_DRAG]["unverified_why"]
        mark = fit_check(_AT)
        assert mark["unverified"] == [] and "unverified_why" not in mark

    def test_named_rows_name_their_bikes(self):
        for pn, e in FIT_CHECKS.items():
            if pn in NAMED_FITMENT:
                models = NAMED_FITMENT[pn]["add"]["models"]
                assert set(e["checked"]) | set(e["unverified"]) <= set(models), pn


class TestShipped:
    @pytest.mark.parametrize("pn", sorted(FIT_CHECKS))
    def test_the_mark_lists_exactly_the_fitted_bikes(self, shipped, evidence, pn):
        # a change to the fit, or a bike the rule starts to catch, fails here
        # until the bike is listed as checked or unverified
        rows, fits = shipped
        mark = _j(rows[pn]["specifications"])[KEY]
        assert mark == fit_check(pn)
        assert sorted(mark["checked"] + mark["unverified"]) == fits[pn]
        ev = evidence["fit_checks"][pn]
        assert (mark["checked"], mark["unverified"]) == (
            ev["checked"],
            ev["unverified"],
        )

    def test_evidence_covers_exactly_the_module(self, evidence):
        assert set(evidence["fit_checks"]) == set(FIT_CHECKS)

    @pytest.mark.parametrize("pn", sorted(FIT_CHECKS))
    def test_fresh_seed_carries_the_same_mark(self, shipped, fresh, pn):
        assert fresh[pn] is not None, pn
        assert _j(fresh[pn]["specifications"])[KEY] == fit_check(pn)
        assert _j(fresh[pn]["fitment_rules"]) == _j(shipped[0][pn]["fitment_rules"])


class TestSection40Rows:
    def test_sc1r_fits_the_f3_and_not_the_dragsters(self, shipped):
        _, fits = shipped
        assert fits[_SC1R] == ["F3 800 (2014-2025)", "F3 RR (2024-2026)"]
        assert not set(_DRAGSTERS) & set(fits[_SC1R])
        # the Dragsters keep SC-Project's CR-T, their own product
        assert fits[_DRAG] == sorted(_DRAGSTERS)

    def test_renamed_rows_and_their_reads(self, shipped, evidence):
        rows, _ = shipped
        for pn in (_SC1R, _AT):
            e = EXHAUST_IDENTITY[pn]
            assert rows[pn]["model_name"] == e["model_name"]
            specs = _j(rows[pn]["specifications"])
            assert specs["renamed_from"] == e["was"]
            ev = evidence["renamed"][pn]
            assert ev["read_1"] and ev["read_2_blind"] and ev["type"] == e["type"]
        assert "M08B-91C" in rows[_SC1R]["model_name"]
        assert "Brutale" not in rows[_SC1R]["model_name"]
        at = _j(rows[_AT]["specifications"])
        assert (at["type"], at["homologation"]) == ("slip_on_race", "racing only")

    def test_both_carry_the_printed_weight_change(self, shipped):
        rows, _ = shipped
        assert mass_change_kg(_SC1R) == -3.1
        assert mass_change_kg(_AT) == -2.7
        for pn in (_SC1R, _AT):
            assert pn in PRINTED_WEIGHTS
            assert _j(rows[pn]["param_deltas"])[_MASS] == mass_change_kg(pn)
            assert _MASS not in _j(rows[pn]["specifications"]).get("unsourced", [])

    def test_power_stays_the_big_slip_on_class(self, shipped):
        rows, _ = shipped
        for pn in (_SC1R, _AT, _DRAG):
            assert pn in LARGE_SLIP_ONS
            assert _j(rows[pn]["param_multipliers"])[_HP] == 1.007, pn
            assert _HP not in _j(rows[pn]["param_deltas"]), pn


class TestPatch:
    def test_patch_runs_after_the_passes_it_reruns(self):
        text = _MAKEFILE.read_text()
        chain = text.split("RESEED_CHAIN", 1)[1].split("\n\n", 1)[0]
        names = [w.strip(" \\=:") for w in chain.split() if w.startswith("patch_")]
        # last until section 41's small-twin exhaust patch, which touches none
        # of its rows
        at = names.index("patch_2026_12_15_sc_project_fitment")
        for earlier in (
            "patch_2026_12_15_exhaust_identity",
            "patch_2026_12_15_named_fitment",
            "patch_2026_12_15_printed_weights",
            "patch_2026_12_15_value_sources",
            "patch_2026_12_15_universal_exhausts",
        ):
            assert names.index(earlier) < at, earlier

    def test_patch_is_idempotent_and_rebuilds_main_rows(self, db_path):
        patch = _load_patch()
        assert patch.apply(db_path) == {
            "renamed": [],
            "fitment_changed": [],
            "weights_changed": [],
            "fit_checks_changed": [],
            "missing": [],
            "marks_changed": 0,
        }
        tmp = tempfile.mkdtemp(prefix="mq_fit_checks_old_")
        try:
            old = os.path.join(tmp, "old.db")
            shutil.copyfile(db_path, old)
            c = sqlite3.connect(old)
            # the three rows as main had them before section 40
            sc1r = _row(c, _SC1R)
            rules = _j(sc1r["fitment_rules"])
            rules["match"].pop("models")
            rules["description"] = "SC-Project SC1-R carbon silencer for the B3"
            specs = _j(sc1r["specifications"])
            for k in ("renamed_from", "weight_kg", "weight_source", "mass_was", KEY):
                specs.pop(k)
            specs["unsourced"] = [_MASS]
            c.execute(
                "UPDATE parts SET model_name=?, fitment_notes=?, fitment_rules=?, "
                "specifications=?, param_deltas=? WHERE id=?",
                (
                    "SC1-R Carbon — F3 800 / Brutale 800",
                    rules["description"],
                    json.dumps(rules),
                    json.dumps(specs),
                    json.dumps({_MASS: -2.5}),
                    sc1r["id"],
                ),
            )
            at = _row(c, _AT)
            specs = _j(at["specifications"])
            for k in ("renamed_from", "homologation", "weight_source", KEY):
                specs.pop(k)
            specs.update({"type": "slip_on", "weight_kg": 2.5})
            rules = _j(at["fitment_rules"])
            rules["description"] = "SC-Project titanium slip-on for Africa Twin"
            c.execute(
                "UPDATE parts SET model_name=?, fitment_notes=?, fitment_rules=?, "
                "specifications=?, param_deltas=NULL WHERE id=?",
                (
                    "Slip-On Africa Twin",
                    rules["description"],
                    json.dumps(rules),
                    json.dumps(specs),
                    at["id"],
                ),
            )
            drag = _row(c, _DRAG)
            rules = _j(drag["fitment_rules"])
            rules["match"].pop("models")
            specs = _j(drag["specifications"])
            specs.pop(KEY)
            c.execute(
                "UPDATE parts SET fitment_rules=?, specifications=? WHERE id=?",
                (json.dumps(rules), json.dumps(specs), drag["id"]),
            )
            c.commit()
            c.close()
            res = patch.apply(old)
            assert res["renamed"] == [_SC1R, _AT]
            assert res["fitment_changed"] == [_SC1R, _DRAG]
            assert res["weights_changed"] == [_SC1R, _AT]
            # section 42's rows were not rolled back, so stay as they are
            assert sorted(res["fit_checks_changed"]) == sorted([_SC1R, _AT, _DRAG])
            assert res["missing"] == [] and res["marks_changed"] == 1
            a, b = sqlite3.connect(db_path), sqlite3.connect(old)
            for pn in FIT_CHECKS:
                ra, rb = _row(a, pn), _row(b, pn)
                for k in ("model_name", "fitment_notes"):
                    assert ra[k] == rb[k], (pn, k)
                for k in (
                    "fitment_rules",
                    "specifications",
                    "param_deltas",
                    "param_multipliers",
                ):
                    assert _j(ra[k]) == _j(rb[k]), (pn, k)
            a.close()
            b.close()
            assert patch.apply(old)["fit_checks_changed"] == []
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_protected_rows_are_left_alone(self, db_path):
        c = sqlite3.connect(db_path)
        try:
            top = c.execute("SELECT MAX(id) FROM parts").fetchone()[0]
            res = apply_fit_checks(c, min_id=top, dry_run=True)
            assert res["changed"] == [] and res["unchanged"] == []
        finally:
            c.close()

    def test_dry_run_changes_nothing(self, db_path):
        c = sqlite3.connect(db_path)
        before = _row(c, _SC1R)
        c.close()
        _load_patch().apply(db_path, dry_run=True)
        c = sqlite3.connect(db_path)
        assert _row(c, _SC1R) == before
        c.close()
