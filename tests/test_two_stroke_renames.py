"""Guard: two-stroke electronics and reed rows name what the maker sells.

Mod audit section 35 (``reports/mod_audit_2026_12.md``,
``motoquant/database/seed_catalogs/two_stroke_renames.py``). Five rows named
a product their maker does not sell under that name (three Zeeltronic
power-valve controllers, the Vape RD ignition, the Boyesen RD reeds); each is
now the product the maker sells for the bike, read twice
(``scripts/mod_evidence_2026_12.json``, "two_stroke_renames"), and fits only
the catalog bikes its page names. Section 36 renames two carburettor rows as
the universal carb they are ("universal, adapted fit", one bike each) and
removes two carb rows no catalog bike could take (``phantom_parts.py``).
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
from motoquant.database.seed_catalogs.two_stroke_renames import (
    NEW_PART_NUMBERS,
    REPLACED_KEY,
    TWO_STROKE_RENAMES,
    price_inr,
    replaced_from,
)
from motoquant.parts import is_compatible

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_PATCH = _REPO / "scripts" / "patch_2026_12_15_two_stroke_renames.py"
_EVIDENCE = _REPO / "scripts" / "mod_evidence_2026_12.json"
_MAKEFILE = _REPO / "Makefile"
_HP = "engine.peak_power_hp"

# the factors each row shipped with (section 35 changes none)
_SHIPPED_FACTORS = {
    "ZT-PPV-RAVE": {_HP: 1.03, "engine.peak_torque_nm": 1.025},
    "ZT-PPV-KIPS": {_HP: 1.025},
    "ZT-PPV-YPVS": {_HP: 1.025, "engine.peak_torque_nm": 1.03},
    "VAPE-RD-CDI": {_HP: 1.02, "engine.peak_torque_nm": 1.015},
    "BOY-SS-RD-400": {_HP: 1.025},
    "KEI-PWK-28-RS125": {_HP: 1.025},
    "MIK-TMX-38-CR500": {_HP: 1.035, "engine.peak_torque_nm": 1.03},
}

# catalog bikes each row fits now (model names), from the pages' fit lists
_FITS = {
    "ZT-PDCI-12-RS125": ["RS125 (1995-2012)"],
    "ZT-PCDI-10VT-KR1S": ["KR-1S (1990-1992)"],
    "ZT-PCDI-24VT-RD500": ["RD500LC (1984-1986)"],
    "VAPE-7105799-RD": ["RD350 (1973-1975)", "RD400 Daytona (1976-1979)"],
    "BOY-PR-757-RD": ["RD350 (1973-1975)", "RD400 Daytona (1976-1979)"],
    "KEI-PWK28-UNIV-RS125": ["RS125 (1995-2012)"],
    "MIK-TMX38-UNIV-CR500": ["CR500R (1989-2001)"],
}

# section 36: universal carbs kept under the coordinator's universal-part rule,
# and carb rows removed as phantoms
_UNIVERSAL = {"KEI-PWK28-UNIV-RS125", "MIK-TMX38-UNIV-CR500"}
_REMOVED = {"KEI-PWK-38-KTM", "MIK-VM-34-RD500"}


def _j(v) -> dict:
    return json.loads(v) if v else {}


def _load_patch():
    spec = importlib.util.spec_from_file_location("patch_two_stroke_renames", _PATCH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope="module")
def db_path():
    tmp = tempfile.mkdtemp(prefix="mq_two_stroke_renames_")
    path = os.path.join(tmp, "motoquant.db")
    shutil.copyfile(_SHIPPED_DB, path)
    yield path
    shutil.rmtree(tmp, ignore_errors=True)


@pytest.fixture(scope="module")
def shipped(db_path):
    c = sqlite3.connect(db_path)
    c.row_factory = sqlite3.Row
    try:
        rows = {
            r["part_number"]: dict(r)
            for r in c.execute(
                "SELECT * FROM parts WHERE part_number IN "
                f"({','.join('?' * len(NEW_PART_NUMBERS))})",
                list(NEW_PART_NUMBERS),
            )
        }
        bikes = [
            enrich_bike_row_for_fitment(c, dict(b))
            for b in c.execute(
                "SELECT bm.*, m.name AS manufacturer FROM bike_models bm "
                "JOIN manufacturers m ON m.id = bm.manufacturer_id ORDER BY bm.id"
            )
        ]
    finally:
        c.close()
    fits = {pn: [b for b in bikes if is_compatible(r, b)[0]] for pn, r in rows.items()}
    return rows, fits


class TestEvidence:
    def test_every_row_was_read_twice_and_matches_the_module(self):
        ev = json.loads(_EVIDENCE.read_text())["two_stroke_renames"]
        assert set(ev["renamed"]) == set(TWO_STROKE_RENAMES)
        for old, e in TWO_STROKE_RENAMES.items():
            now = ev["renamed"][old]["now"]
            assert now["part_number"] == e["part_number"], old
            assert now["product_code"] == e["specs"]["product_code"], old
            assert now["fits_text"] == e["fits_text"], old
            assert now["url"] == e["retailer_url"], old
            amount, currency, note = e["price"]
            assert now["price_printed"] == f"{currency} {amount:.2f} ({note})", old
            assert now["read_1"] and now["read_2"].startswith("fresh reader"), old

    def test_the_sweep_points_at_these_sections(self):
        sweep = json.loads(_EVIDENCE.read_text())["two_stroke_sweep"]
        notes = {**sweep["rename_next"], **sweep["unsettled"]}
        for old in list(TWO_STROKE_RENAMES) + sorted(_REMOVED):
            section = TWO_STROKE_RENAMES.get(old, {}).get(
                "section", "mod audit section 36" if old in _REMOVED else "section 35"
            )
            assert section.split()[-1] in notes[old], old


class TestShippedRows:
    def test_old_part_numbers_are_gone(self, db_path):
        c = sqlite3.connect(db_path)
        try:
            for old in list(TWO_STROKE_RENAMES) + sorted(_REMOVED):
                n = c.execute(
                    "SELECT COUNT(*) FROM parts WHERE part_number = ?", (old,)
                ).fetchone()[0]
                assert n == 0, old
        finally:
            c.close()

    def test_rows_name_the_product_and_its_price(self, shipped):
        rows, _ = shipped
        assert set(rows) == set(NEW_PART_NUMBERS)
        for pn, row in rows.items():
            old = NEW_PART_NUMBERS[pn]
            e = TWO_STROKE_RENAMES[old]
            assert (row["brand"], row["model_name"]) == (e["brand"], e["model_name"])
            assert row["retailer_url"] == e["retailer_url"]
            assert row["price_inr"] == pytest.approx(price_inr(e))
            specs = _j(row["specifications"])
            assert specs[REPLACED_KEY] == replaced_from(old)
            assert specs["product_code"] == e["specs"]["product_code"]
            for key, value in e["specs"].items():
                if value is None:
                    assert key not in specs, (pn, key)
            # factors never measured stay marked unsourced
            assert _HP in specs["unsourced"], pn

    def test_rows_keep_the_factors_they_shipped_with(self, shipped):
        rows, _ = shipped
        for pn, row in rows.items():
            old = NEW_PART_NUMBERS[pn]
            assert _j(row["param_multipliers"]) == _SHIPPED_FACTORS[old], pn
            assert not _j(row["param_deltas"]), pn

    def test_rows_fit_only_the_bikes_their_page_names(self, shipped):
        rows, fits = shipped
        for pn in rows:
            assert [b["model_name"] for b in fits[pn]] == _FITS[pn], pn

    def test_universal_carbs_say_so_and_fit_one_bike(self, shipped):
        rows, fits = shipped
        for pn, row in rows.items():
            specs = _j(row["specifications"])
            if pn in _UNIVERSAL:
                assert specs["fit"] == "universal, adapted fit", pn
                assert "universal, adapted fit" in row["model_name"], pn
                assert "kit for" not in row["model_name"].lower(), pn
                assert len(fits[pn]) == 1, pn
            else:
                assert "fit" not in specs, pn

    def test_removed_carb_rows_are_listed_as_phantoms(self):
        from motoquant.database.seed_catalogs.phantom_parts import REMOVED_PARTS

        assert _REMOVED <= set(REMOVED_PARTS)

    def test_yamaha_row_no_longer_reaches_bikes_its_page_omits(self, shipped):
        rows, fits = shipped
        names = {b["model_name"] for b in fits["ZT-PCDI-24VT-RD500"]}
        assert "RZV500R (Japan) (1984-1986)" not in names
        assert "TZR250 Reverse-Cylinder (1989-1991)" not in names


class TestPatchAndSeed:
    def test_patch_is_in_the_reseed_chain_after_the_chamber_makers(self):
        text = _MAKEFILE.read_text()
        chain = text.split("RESEED_CHAIN", 1)[1].split("\n\n", 1)[0]
        names = [w.strip(" \\=:") for w in chain.split() if w.startswith("patch_")]
        # last until section 39 added the universal-exhaust patch after it
        i = names.index("patch_2026_12_15_two_stroke_renames")
        assert i > names.index("patch_2026_12_15_chamber_makers")

    def test_patch_is_idempotent_and_fixes_an_unpatched_row(self, db_path):
        patch = _load_patch()
        assert patch.apply(db_path) == {"renamed": [], "missing": [], "removed": []}
        tmp = tempfile.mkdtemp(prefix="mq_two_stroke_renames_old_")
        try:
            old_db = os.path.join(tmp, "old.db")
            shutil.copyfile(db_path, old_db)
            c = sqlite3.connect(old_db)
            pn, old = "ZT-PCDI-24VT-RD500", "ZT-PPV-YPVS"
            before = c.execute(
                "SELECT * FROM parts WHERE part_number = ?", (pn,)
            ).fetchone()
            row = c.execute(
                "SELECT specifications, fitment_rules FROM parts WHERE part_number = ?",
                (pn,),
            ).fetchone()
            specs, rules = _j(row[0]), _j(row[1])
            specs.pop(REPLACED_KEY)
            rules["match"].pop("models")
            c.execute(
                "UPDATE parts SET part_number=?, model_name=?, specifications=?, "
                "fitment_rules=?, price_inr=1 WHERE part_number=?",
                (old, "x", json.dumps(specs), json.dumps(rules), pn),
            )
            c.commit()
            c.close()
            assert patch.apply(old_db)["renamed"] == [old]
            c = sqlite3.connect(old_db)
            after = c.execute(
                "SELECT * FROM parts WHERE part_number = ?", (pn,)
            ).fetchone()
            cols = [d[1] for d in c.execute("PRAGMA table_info(parts)")]
            c.close()
            skip = {"updated_at"}
            assert {k: v for k, v in zip(cols, after) if k not in skip} == {
                k: v for k, v in zip(cols, before) if k not in skip
            }
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_fresh_seed_carries_the_same_rows(self, shipped):
        """Seed-source fold rule: the patch is never the only carrier."""
        from motoquant.database.connection import MotoQuantDB
        from motoquant.database.seed import seed_all

        logging.disable(logging.CRITICAL)
        try:
            fresh = MotoQuantDB(":memory:")
            fresh.initialize()
            seed_all(fresh)
            fresh.conn.row_factory = sqlite3.Row
            seeded = {
                r["part_number"]: dict(r)
                for r in fresh.conn.execute("SELECT * FROM parts")
            }
            fresh.close()
        finally:
            logging.disable(logging.NOTSET)
        rows, _ = shipped
        for old in list(TWO_STROKE_RENAMES) + sorted(_REMOVED):
            assert old not in seeded, old
        for pn, row in rows.items():
            s = seeded[pn]
            assert s["model_name"].endswith(row["model_name"]), pn
            assert s["brand"] == row["brand"], pn
            assert s["price_inr"] == pytest.approx(row["price_inr"]), pn
            assert _j(s["param_multipliers"]) == _j(row["param_multipliers"]), pn
            assert _j(s["fitment_rules"]) == _j(row["fitment_rules"]), pn
            s_specs, r_specs = _j(s["specifications"]), _j(row["specifications"])
            assert s_specs[REPLACED_KEY] == r_specs[REPLACED_KEY], pn
            assert s_specs == r_specs, pn
