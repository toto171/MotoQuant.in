"""
tests/test_maker_dyno_exhausts.py
=================================
December 2026 mod audit, part 2 (reports/mod_audit_2026_12.md): thirteen
Akrapovič exhausts carry Akrapovič's own dyno table instead of hand-written
hp and kg figures.

* Every value in ``seed_catalogs/maker_dyno.MAKER_DYNO`` is the figure both
  reads in ``scripts/mod_evidence_2026_12.json`` agree on.
* The shipped catalog rows carry the derived values (power ratio of the two
  printed maxima, printed weight change); the patch is idempotent and fixes an
  unpatched copy; a fresh seed carries the same values (seed-source fold).
* Through the simulator the part raises the bike's peak power by exactly the
  printed ratio and lowers its mass by exactly the printed weight change.
* Catalog Akrapovič rows with no table found stay out of the table and are
  listed in the evidence file as unsourced.

Every check reads the shipped ``motoquant.db`` through a temp copy.
"""

from __future__ import annotations

import importlib.util
import json
import logging
import os
import shutil
import sqlite3
import tempfile
import warnings
from pathlib import Path

import numpy as np
import pytest

from motoquant.database.bridge import apply_part_to_config, db_row_to_config
from motoquant.database.parts_repo import enrich_bike_row_for_fitment
from motoquant.database.seed_catalogs.exhaust_identity import EXHAUST_IDENTITY
from motoquant.database.seed_catalogs.maker_dyno import (
    MAKER_DYNO,
    REMAP_INCLUDED,
    power_ratio,
    sourced_params,
    sourced_specs,
)
from motoquant.database.seed_catalogs.phantom_parts import REMOVED_PARTS
from motoquant.parts import is_compatible

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_PATCH = _REPO / "scripts" / "patch_2026_12_15_maker_dyno.py"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"
_PARAMS = ("param_overrides", "param_deltas", "param_multipliers")
_HP = "engine.peak_power_hp"
_MASS = "chassis.dry_mass_kg"


def _load_patch():
    spec = importlib.util.spec_from_file_location("patch_maker_dyno", _PATCH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def evidence():
    return json.loads(_EVIDENCE.read_text())


@pytest.fixture(scope="module")
def db_path():
    tmp = tempfile.mkdtemp(prefix="mq_maker_dyno_")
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


def _row(conn, pn):
    r = conn.execute(
        "SELECT * FROM parts WHERE brand='Akrapovic' AND part_number=?", (pn,)
    ).fetchone()
    return dict(r) if r else None


def _params(row) -> dict:
    return {
        k: (json.loads(row[k]) if isinstance(row[k], str) else row[k]) or None
        for k in _PARAMS
    }


class TestValuesAreTheSourcedFigures:
    def test_every_part_is_in_the_evidence_file_once(self, evidence):
        pns = [e["part_number"] for e in evidence["sourced"]]
        assert sorted(pns) == sorted(MAKER_DYNO)
        assert len(set(pns)) == len(pns)

    @pytest.mark.parametrize("pn", sorted(MAKER_DYNO))
    def test_both_reads_agree_and_match_the_table(self, evidence, pn):
        e = next(x for x in evidence["sourced"] if x["part_number"] == pn)
        r1, r2 = e["read_1"], e["read_2_blind"]
        t = MAKER_DYNO[pn]
        assert e["url"] == t["url"] and e["maker_code"] == t["code"]
        keys = (
            ("max_power_gain_pct",)
            if "max_power_gain_pct" in t
            else ("stock_kw", "system_kw")
        ) + ("weight_change_kg",)
        for k in keys:
            assert r1[k] == r2[k], f"{pn} {k}: reads disagree"
            assert t[k] == r1[k], f"{pn} {k}: table differs from the reads"
        # the system weight is the second read where the first left a garbled
        # cell unread; it must agree with stock weight + weight change
        sw = r1["system_weight_kg"] or r2["system_weight_kg"]
        assert t["system_weight_kg"] == sw
        if r1.get("stock_weight_kg") is not None:
            assert abs(r1["stock_weight_kg"] + t["weight_change_kg"] - sw) < 0.06, pn

    def test_ratio_is_the_printed_maxima_not_the_max_gain(self):
        # Fireblade: +11.9 kW max gain at 8,100 rpm, +9.0 kW peak to peak
        assert power_ratio("AK-CBR1K-FULL") == round(152.8 / 143.8, 4)
        assert power_ratio("AK-PANIGALE-FS") == 1.03
        for pn in MAKER_DYNO:
            assert 1.0 < power_ratio(pn) < 1.10, pn

    def test_remap_figures_are_flagged(self):
        assert REMAP_INCLUDED == {
            "AK-CBR1K-FULL",
            "AK-RSV4-FULL",
            "AK-AFTATWIN-FS-TI",
            "AK-PANIGALE-FS",
        }


class TestCatalogCarriesThem:
    @pytest.mark.parametrize("pn", sorted(MAKER_DYNO))
    def test_shipped_row(self, conn, pn):
        row = _row(conn, pn)
        assert row is not None, pn
        p = _params(row)
        assert p == sourced_params(pn, p), pn
        assert p["param_multipliers"][_HP] == power_ratio(pn)
        assert p["param_deltas"][_MASS] == MAKER_DYNO[pn]["weight_change_kg"]
        assert _HP not in (p["param_deltas"] or {}), "hp delta left beside ratio"
        specs = json.loads(row["specifications"])
        assert specs == sourced_specs(pn, specs)
        assert specs["maker_code"] == MAKER_DYNO[pn]["code"]

    def test_patch_is_idempotent_and_fixes_an_unpatched_copy(self, db_path, evidence):
        patch = _load_patch()
        assert patch.apply(db_path)["changed"] == 0
        tmp = tempfile.mkdtemp(prefix="mq_maker_dyno_old_")
        try:
            old = os.path.join(tmp, "old.db")
            shutil.copyfile(db_path, old)
            c = sqlite3.connect(old)
            for e in evidence["sourced"]:
                before = e["catalog_before"]
                c.execute(
                    "UPDATE parts SET param_deltas=?, param_multipliers=? WHERE id=?",
                    (
                        json.dumps(before["param_deltas"]),
                        json.dumps(before["param_multipliers"])
                        if before["param_multipliers"]
                        else None,
                        e["part_id"],
                    ),
                )
            c.commit()
            c.close()
            res = patch.apply(old)
            assert res["changed"] == len(MAKER_DYNO) and not res["missing"]
            c = sqlite3.connect(old)
            c.row_factory = sqlite3.Row
            for pn in MAKER_DYNO:
                p = _params(_row(c, pn))
                assert p == sourced_params(pn, p)
            c.close()
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_fresh_seed_carries_the_same_values(self, conn):
        """Seed-source fold rule: the patch is never the only carrier."""
        from motoquant.database.connection import MotoQuantDB
        from motoquant.database.seed import seed_all

        logging.disable(logging.CRITICAL)
        try:
            fresh = MotoQuantDB(":memory:")
            fresh.initialize()
            seed_all(fresh)
            seeded = {pn: _row(fresh.conn, pn) for pn in MAKER_DYNO}
            fresh.close()
        finally:
            logging.disable(logging.NOTSET)
        for pn in MAKER_DYNO:
            assert seeded[pn] is not None, f"{pn} is not seeded"
            shipped = _row(conn, pn)
            assert _params(seeded[pn]) == _params(shipped), pn
            assert json.loads(seeded[pn]["specifications"]) == json.loads(
                shipped["specifications"]
            ), pn


class TestThroughTheSimulator:
    def test_peak_power_and_mass_move_by_the_printed_figures(self, conn):
        bikes = [
            enrich_bike_row_for_fitment(conn, dict(r))
            for r in conn.execute("SELECT * FROM bike_models")
        ]
        checked = 0
        for pn in MAKER_DYNO:
            part = _row(conn, pn)
            fits = [b for b in bikes if is_compatible(part, b)[0]]
            assert fits, f"{pn} fits no bike"
            b = fits[0]
            cfg_row = conn.execute(
                "SELECT * FROM bike_configs WHERE bike_model_id=? "
                "AND is_current=1 ORDER BY id DESC LIMIT 1",
                (b["id"],),
            ).fetchone()
            if cfg_row is None:
                continue
            cfg = db_row_to_config(dict(cfg_row))
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                new = apply_part_to_config(cfg, part)
            dc0, dc1 = cfg.engine.dyno_curve, new.engine.dyno_curve
            p0 = float(np.max(dc0.torque_nm * dc0.rpm))
            p1 = float(np.max(dc1.torque_nm * dc1.rpm))
            assert p1 / p0 == pytest.approx(power_ratio(pn), rel=1e-9), pn
            assert new.chassis.dry_mass_kg - cfg.chassis.dry_mass_kg == (
                pytest.approx(MAKER_DYNO[pn]["weight_change_kg"])
            ), pn
            checked += 1
        assert checked >= 10


class TestUnsourcedStayOut:
    def test_listed_unsourced_rows_exist_and_have_no_table(self, conn, evidence):
        # rows removed as products no maker sells (sections 27-28) and rows
        # renamed to the product the maker sells, which then has a table
        # (section 28), are skipped
        singles = [
            u["part_number"]
            for u in evidence["unsourced"]
            if "/" not in u["part_number"]
            and u["part_number"] not in REMOVED_PARTS
            and u["part_number"] not in EXHAUST_IDENTITY
        ]
        assert singles == ["AKR-SO-KTM390"]
        for pn in singles:
            assert _row(conn, pn) is not None, f"{pn} is not in the catalog"
            assert pn not in MAKER_DYNO
