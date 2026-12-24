"""Rapid Bike EVO row (mod audit section 76, reports/mod_audit_2026_12.md).

* the EVO is one row: its two duplicates are removed (``phantom_parts.py``);
* it fits the models Dimsport's Rapid Bike application list names
  (``named_fitment.py``), with sibling names marked unverified
  (``fit_checks.py``);
* it carries no launch control, which Dimsport's EVO page does not list
  (``map_devices.UNLISTED_FEATURES``), in the shipped catalog and a fresh
  seed, and the pass is idempotent;
* the evidence file holds both reads of the EVO and Racing pages.
"""

from __future__ import annotations

import json
import logging
import shutil
import sqlite3
import tempfile
from pathlib import Path

import pytest

from motoquant.database.seed_catalogs.fit_checks import FIT_CHECKS
from motoquant.database.seed_catalogs.map_devices import (
    UNLISTED_FEATURES,
    apply_unlisted_features,
)
from motoquant.database.seed_catalogs.named_fitment import NAMED_FITMENT
from motoquant.database.seed_catalogs.phantom_parts import REMOVED_PARTS

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"
_PN = "RB-EVO-UNIV"


def _row(conn, pn):
    conn.row_factory = sqlite3.Row
    r = conn.execute("SELECT * FROM parts WHERE part_number = ?", (pn,)).fetchone()
    return dict(r) if r else None


def _j(v):
    return json.loads(v) if v else {}


@pytest.fixture(scope="module")
def shipped():
    c = sqlite3.connect(f"file:{_SHIPPED_DB}?mode=ro", uri=True)
    try:
        return {pn: _row(c, pn) for pn in (_PN, "RB-EVO-EFI", "RB-EVO", "RB-RACING")}
    finally:
        c.close()


@pytest.fixture(scope="module")
def fresh():
    from motoquant.database.connection import MotoQuantDB
    from motoquant.database.seed import seed_all

    logging.disable(logging.CRITICAL)
    try:
        db = MotoQuantDB(":memory:")
        db.initialize()
        seed_all(db)
        row = _row(db.conn, _PN)
        db.close()
    finally:
        logging.disable(logging.NOTSET)
    return row


def test_the_evo_is_one_row(shipped):
    assert shipped[_PN] is not None
    assert shipped["RB-EVO-EFI"] is None and shipped["RB-EVO"] is None
    assert {"RB-EVO-EFI", "RB-EVO"} <= set(REMOVED_PARTS)
    # the Racing module is another product, and lists launch control
    assert shipped["RB-RACING"] is not None


def test_the_evo_has_no_launch_control(shipped, fresh):
    paths, features = UNLISTED_FEATURES[_PN]
    assert paths == ("staging.two_step",) and features == ("launch_control",)
    for row in (shipped[_PN], fresh):
        overrides = _j(row["param_overrides"])
        assert not set(paths) & set(overrides)
        assert "launch_control" not in _j(row["specifications"])["features"]
        assert "fuel_control" in _j(row["specifications"])["features"]
        # the map-device factor is kept
        assert _j(row["param_multipliers"]) == _j(shipped[_PN]["param_multipliers"])


def test_the_evo_fits_dimsports_list_with_marks(shipped, fresh):
    models = NAMED_FITMENT[_PN]["add"]["models"]
    assert len(models) == len(set(models)) == 233
    for row in (shipped[_PN], fresh):
        rules = _j(row["fitment_rules"])
        assert rules["match"]["models"] == models
        assert "displacement_min_cc" not in rules["match"]
        mark = _j(row["specifications"])["fit_check"]
        assert set(mark["checked"]) | set(mark["unverified"]) == set(models)
    checks = FIT_CHECKS[_PN]
    assert len(checks["unverified"]) == 6
    assert "MT-10 SP (2022-2026)" in checks["unverified"]
    # Dimsport lists the Thruxton to 2016, for its Easy only (section 80)
    assert "Thruxton 1200 R (2016-2022)" not in models
    # no make Dimsport does not list
    for name in models:
        assert not name.startswith(("Iron 883", "Scout", "Dominar", "Hayabusa"))


def test_the_pass_is_idempotent_and_fixes_an_old_row():
    tmp = tempfile.mkdtemp(prefix="mq_rapid_bike_evo_")
    try:
        path = Path(tmp) / "old.db"
        shutil.copyfile(_SHIPPED_DB, path)
        c = sqlite3.connect(path)
        assert apply_unlisted_features(c)["changed"] == []
        r = _row(c, _PN)
        specs = _j(r["specifications"])
        specs["features"] = ["fuel_control", "launch_control"]
        c.execute(
            "UPDATE parts SET param_overrides=?, specifications=? WHERE id=?",
            (json.dumps({"staging.two_step": True}), json.dumps(specs), r["id"]),
        )
        c.commit()
        assert apply_unlisted_features(c, dry_run=True)["changed"] == [_PN]
        assert _j(_row(c, _PN)["param_overrides"]) == {"staging.two_step": True}
        assert apply_unlisted_features(c)["changed"] == [_PN]
        r = _row(c, _PN)
        assert r["param_overrides"] is None
        assert _j(r["specifications"])["features"] == ["fuel_control"]
        top = c.execute("SELECT MAX(id) FROM parts").fetchone()[0]
        res = apply_unlisted_features(c, min_id=top)
        assert res["changed"] == [] and res["unchanged"] == []
        c.close()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_evidence_holds_both_reads():
    ev = json.loads(_EVIDENCE.read_text(encoding="utf-8"))["rapid_bike_evo"]
    paths, features = UNLISTED_FEATURES[_PN]
    assert ev["dropped"] == {
        _PN: {"param_overrides": list(paths), "features": list(features)}
    }
    urls = [s["url"] for s in ev["sources"]]
    assert "https://www.dimsport.it/en/rapid-bike/rapid-bike-evo/" in urls
    for s in ev["sources"]:
        assert s["read_1"] and s["read_2"] and s["read_2_by"], s["url"]
    assert "launch control" in ev["sources"][1]["read_2"]
    assert ev["quarter_mile_effect_s"]["max_abs_change"] == 0.0
