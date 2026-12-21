"""
tests/test_named_fitment.py
===========================
December 2026 mod audit (reports/mod_audit_2026_12.md, sections 19, 22, 26, 31,
40 and 53-59): rows named for one bike, or for a product line sold per model
(S&S's Grand National slip-on and full system, sections 55-56; Vance & Hines's
Hi-Output 2-into-1 and Power Duals, section 57, corrected in section 58, and its
Scout Hi-Output Grenades, section 58; S&S's Slash Cut slip-ons, section 59), fit
the bikes they are named for
and the bikes the maker's list for that product names, not every model of the
same maker and engine size.

* each row fits exactly the bikes in the evidence file, and lost only bikes,
  except the MWR KTM 390 filter, whose rule missed the bikes it is named for
  and gains only those (section 26);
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
    # section 66: Trask's systems fit Twin Cam, M8, Evo Sportster and V-Rod
    # Harley-Davidsons; the Revolution Max bikes are not among them
    "TRASK-VT-TURBO": {
        "Sportster S (2021-2024)",
        "Nightster (2022-2026)",
        "Pan America 1250 (2021-2026)",
    },
    # section 56: S&S's Grand National 2-2 is an M8 Softail system; the
    # Scout's 2-1 is its own row, SS-SCOUT-GN
    "SS-GN-CRUISE": {
        "Diavel 1260 S (2019-2022)",
        "V100 Mandello S (2022-2026)",
        "Scout (2015-2024)",
        "Low Rider ST (2022-2026)",
        "Road Glide (2023-2026)",
        "VRSCA V-Rod (2002-2006)",
        "Chief Dark Horse (2022-2026)",
        "Pursuit Dark Horse (2024-2025)",
        "Nightster (2022-2026)",
        "Chieftain Dark Horse (2023-2026)",
        "Scout Bobber (2025-2026)",
        "Sport Chief (2023-2026)",
        "Breakout 117 (2023-2026)",
        "Iron 883 (2016-2022)",
        "Forty-Eight (2016-2022)",
        "Challenger (2020-2026)",
        "101 Scout (2025-2026)",
        "Chief Bobber Dark Horse (2022-2026)",
    },
    # section 57: Vance & Hines's Hi-Output 2-into-1 is an M8 Softail system;
    # section 58: its Hi-Output RR 2-into-1 fits the Road Glide
    "VH-HO-2IN1": {
        "Diavel 1260 S (2019-2022)",
        "V100 Mandello S (2022-2026)",
        "Scout (2015-2024)",
        "VRSCA V-Rod (2002-2006)",
        "Chief Dark Horse (2022-2026)",
        "Pursuit Dark Horse (2024-2025)",
        "Nightster (2022-2026)",
        "Chieftain Dark Horse (2023-2026)",
        "Scout Bobber (2025-2026)",
        "Sport Chief (2023-2026)",
        "Iron 883 (2016-2022)",
        "Forty-Eight (2016-2022)",
        "Challenger (2020-2026)",
        "101 Scout (2025-2026)",
        "Chief Bobber Dark Horse (2022-2026)",
    },
    # section 58: the row is Vance & Hines's Hi-Output Grenades for the Scout,
    # which its rule already reached alone
    "VAH-SCOUT-HIO": set(),
    # section 59: the row is S&S's Slash Cut 50-state slip-ons for the three
    # 117 cu in Softails its rule already reached
    "SAS-LRST-SLP": set(),
    # section 57: the row is Vance & Hines's Power Duals Touring head pipe
    "VH-PD-2IN1": {
        "Sportster S (2021-2024)",
        "V-Rod Muscle (2009-2017)",
        "Scout (2015-2024)",
        "FTR 1200 S (2019-2024)",
        "Low Rider ST (2022-2026)",
        "VRSCA V-Rod (2002-2006)",
        "Pan America 1250 (2021-2026)",
        "Chief Dark Horse (2022-2026)",
        "Pursuit Dark Horse (2024-2025)",
        "Nightster (2022-2026)",
        "Chieftain Dark Horse (2023-2026)",
        "Scout Bobber (2025-2026)",
        "Sport Chief (2023-2026)",
        "Breakout 117 (2023-2026)",
        "Fat Bob 114 (2018-2026)",
        "Street Bob 114 (2021-2026)",
        "Low Rider S 117 (2022-2026)",
        "Iron 883 (2016-2022)",
        "Forty-Eight (2016-2022)",
        "Challenger (2020-2026)",
        "101 Scout (2025-2026)",
        "Chief Bobber Dark Horse (2022-2026)",
    },
    # section 31: the row is SC-Project's 2009-2014 Oval pair
    "SCP-R1-FULL": {
        "FZ1 Fazer (2006-2015)",
        "YZF-R1 4C8",
        "YZF-R1 (2002-2003)",
        "YZF-R1 (2004-2006)",
        "YZF-R1 (2007-2008)",
    },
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
    "BMC-RFD180-GSXR": {
        "Hayabusa GSX1300R Gen1",
        "Hayabusa (2021-2024)",
        "B-King (2008-2012)",
        "Hayabusa 25th Anniversary (2024)",
    },
    "PCV-RE650": {
        "Shotgun 650 (2024-2026)",
        "Bear 650 (2024-2025)",
        "Classic 650 (2025-2026)",
        "Super Meteor 650 (2023-2026)",
    },
    "KAN-RE650-RF": {
        "Shotgun 650 (2024-2026)",
        "Classic 650 (2025-2026)",
        "Super Meteor 650 (2023-2026)",
    },
    "MWR-PRO-KTM390": set(),
    # section 40: SC-Project sells the Dragster 800 its CR-T, no SC1-R
    "SCP-SC1R-MV-B3": {
        "Brutale 800 Dragster (2016-2023)",
        "Dragster 800 RR (2018-2026)",
    },
    # section 40: the rule names the two Dragsters it already fitted
    "SCP-M02-38C": set(),
    # section 53: Zard lists the Conical for the 2006-09 Bullet 350 / 500 only
    # and sells the Meteor 350 and HNTR 350 their own slip-ons
    "ZRD-CONICAL-RE": {
        "Classic 350 (2021-2026)",
        "Meteor 350 (2020-2026)",
        "Thunderbird 350 (2012-2019)",
        "Classic 350 Halcyon (2024-2025)",
        "Goan Classic 350 (2024-2025)",
        "Bullet 350 (2023-2026)",
        "Hunter 350 (2022-2026)",
    },
    # section 54: S&S sells its tapered cone slip-ons for the Interceptor 650
    # and Continental GT 650 only
    "SS-GN-RE650-V2": {
        "Shotgun 650 (2024-2026)",
        "Bear 650 (2024-2025)",
        "Classic 650 (2025-2026)",
        "Super Meteor 650 (2023-2026)",
    },
    # section 55: S&S lists Grand National slip-ons for none of these; the
    # FTR 1200 S's (550-0854) is its own row, SS-FTR1200-SLIP
    "SS-GN-RE": {
        "V-Rod Muscle (2009-2017)",
        "VRSCA V-Rod (2002-2006)",
        "Pan America 1250 (2021-2026)",
        "FTR 1200 S (2019-2024)",
        "Chief Dark Horse (2022-2026)",
        "Chief Bobber Dark Horse (2022-2026)",
        "Sport Chief (2023-2026)",
        "Challenger (2020-2026)",
        "Chieftain Dark Horse (2023-2026)",
        "Pursuit Dark Horse (2024-2025)",
    },
}
# Bikes a row gained: the MWR filter's 375 cc floor left out every 373 cc
# KTM 390 and both Husqvarna 401s (section 26). Each is a KTM 390 MWR lists
# or a Husqvarna 401 the row's name gives.
GAINED = {
    "MWR-PRO-KTM390": {
        "Duke 390 (2013-2016)",
        "Duke 390 (2017-2023)",
        # "390 Duke (2023-2024)" too, until that duplicate row was removed
        # (2026-12-16, reports/engine_ratings_2026_12.md section 10)
        "RC 390 (2022-2024)",
        "RC 390 Gen 3 (2024-2026)",
        "Svartpilen 401 (2020-2024)",
        "Vitpilen 401 (2020-2024)",
    },
    # section 53: the Bullet 500 whose years overlap Zard's 2006-09 Conical
    "ZRD-CONICAL-RE": {"Bullet 500 (2008-2020)"},
}
# A row whose name names one generation of a model (section 31).
NAMED_GENERATION = {"SCP-R1-FULL": "(2009-2014)"}

OTHER_PART_FROM_MAKER = {
    ("DNA-M1KRR-AF", "M 1000 RR (2025)"),
    # BMC sells FM01131RACE for the 2021-on Hayabusa (section 22)
    ("BMC-RFD180-GSXR", "Hayabusa (2021-2024)"),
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


@pytest.fixture(scope="module")
def sec():
    return json.loads(_EVIDENCE.read_text())["generic_litre_full_systems"]


class TestEvidence:
    def test_every_row_is_in_the_evidence(self, evidence):
        assert set(evidence) == set(NAMED_FITMENT) == set(DROPPED)
        for pn, f in NAMED_FITMENT.items():
            e = evidence[pn]
            assert e["fits"] == f["fits"], pn
            assert e["rule_adds"] == f["add"], pn
            assert [s["url"] for s in e["sources"]] == f["urls"], pn
            assert set(e["dropped"]) == DROPPED[pn], pn
            assert set(e.get("gained", [])) == GAINED.get(pn, set()), pn
            assert e.get("rule_drops", {}) == f.get("drop", {}), pn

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
            for key in f.get("drop", {}):
                assert key not in rules["match"], (pn, key)
            assert rules["description"].startswith(f["fits"]), pn

    def test_rows_lost_and_gained_only_the_listed_bikes(self, evidence):
        for pn, e in evidence.items():
            before, after = e["catalog_bikes_before"], e["catalog_bikes_after"]
            assert set(before) - set(after) == DROPPED[pn], pn
            assert set(after) - set(before) == GAINED.get(pn, set()), pn

    def test_a_gained_bike_is_named_or_listed(self, shipped):
        rows, _ = shipped
        for pn, gained in GAINED.items():
            models = set(NAMED_FITMENT[pn]["add"]["models"])
            for bike in gained:
                assert bike in models, (pn, bike)
                if pn == "MWR-PRO-KTM390":
                    assert {"390", "401"} & set(bike.split(" (")[0].split()), bike

    def test_named_models_exist_in_the_catalog(self, shipped):
        _, bikes = shipped
        names = {b["model_name"] for b in bikes}
        for pn, f in NAMED_FITMENT.items():
            for m in f["add"].get("models", []):
                assert m in names, (pn, m)

    def test_cruiser_systems_fit_only_harley_and_indian(self, shipped):
        # S&S's Grand National 2-2 and Vance & Hines's Hi-Output 2-into-1 are
        # Harley-Davidson M8 Softail systems, and its Power Duals a Touring
        # head pipe (sections 56-57)
        rows, bikes = shipped
        expected = {
            "SS-GN-CRUISE": {"Harley-Davidson"},
            "VH-HO-2IN1": {"Harley-Davidson"},
            "VH-PD-2IN1": {"Harley-Davidson"},
        }
        for pn, want in expected.items():
            makers = {b["manufacturer"] for b in bikes if is_compatible(rows[pn], b)[0]}
            assert makers == want, pn

    def test_a_dropped_named_bike_has_its_own_part(self, shipped):
        # a row keeps the bikes its name names; the M 1000 RR filter loses
        # only the 2025 update, which DNA lists under another filter, and the
        # Hayabusa filter loses the 2021-on Hayabusa, which BMC lists under
        # another filter
        # (the R1 Oval pair names one generation, the 2009-2014 R1: section 31)
        rows, _ = shipped
        for pn, dropped in DROPPED.items():
            row_name = rows[pn]["model_name"].replace(" ", "").lower()
            for bike in dropped:
                name = bike.split(" (")[0].replace(" ", "").lower()
                named = name in row_name
                if pn in NAMED_GENERATION:
                    named = named and bike.endswith(NAMED_GENERATION[pn])
                assert named == ((pn, bike) in OTHER_PART_FROM_MAKER), (pn, bike)


class TestGenericLitreSystems:
    """Section 22: the generic 1000 cc full systems on the H2 family and the
    Ninja 1000s. The litre factor stays unsourced there; the one usable table
    (an H2 SX slip-on) checks the big slip-on class. Section 22 kept the fit;
    section 43 narrowed each row to the bikes its maker lists."""

    def test_every_source_was_read_twice(self, sec):
        assert len(sec["sources"]) == 6
        for s in sec["sources"]:
            assert s["read_1"] and s["read_2"] and s["read_2_by"], s["url"]
            assert s["why"], s["url"]

    def test_ratios_are_the_printed_figures(self, sec):
        for s in sec["sources"]:
            if "stock_kw" in s:
                assert s["ratio"] == pytest.approx(
                    s["product_kw"] / s["stock_kw"], abs=6e-4
                ), s["url"]
                assert str(s["stock_kw"]) in s["read_1"], s["url"]
                assert str(s["stock_kw"]) in s["read_2"], s["url"]
            if "stock_hp" in s:
                assert s["ratio"] == pytest.approx(
                    s["product_hp"] / s["stock_hp"], abs=6e-4
                ), s["url"]

    def test_only_the_slip_on_table_is_usable(self, sec):
        usable = [s for s in sec["sources"] if s["usable"]]
        assert [s["kind"] for s in usable] == ["slip_on"]
        from motoquant.database.seed_catalogs.exhaust_class import (
            LARGE_SLIP_ON_GAIN,
        )

        assert usable[0]["ratio"] == pytest.approx(LARGE_SLIP_ON_GAIN, abs=0.001)
        assert sec["corroboration"]["ratio"] == usable[0]["ratio"]

    def test_full_system_figures_fail_the_inclusion_rule(self, sec):
        # gain-only lines, a header with the remap recommended, and a run
        # with the insert out: none may feed the litre factor
        for s in sec["sources"]:
            if s["kind"] != "slip_on":
                assert not s["usable"], s["url"]

    def test_the_generic_rows_reach_the_bikes_their_makers_list(self, shipped, sec):
        from motoquant.database.seed_catalogs.full_systems import (
            LITRE_SUPERBIKE_FULL_GAIN,
        )
        from motoquant.database.seed_catalogs.maker_lines import kept

        rows, bikes = shipped
        by_name = {b["model_name"]: b for b in bikes}
        for pn in sec["rows"]:
            mult = _j(rows[pn]["param_multipliers"])
            assert mult["engine.peak_power_hp"] == pytest.approx(
                LITRE_SUPERBIKE_FULL_GAIN, abs=5e-4
            ), pn
            # (section 43, seed_catalogs/maker_lines_litre.py)
            for bike in sec["bikes_in_question"]:
                fits = is_compatible(rows[pn], by_name[bike])[0]
                assert fits == (bike in kept(pn)), (pn, bike)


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
                rules["match"].update(NAMED_FITMENT[r["part_number"]].get("drop", {}))
                rules["description"] = "broad family rule"
                c.execute(
                    "UPDATE parts SET fitment_rules=? WHERE id=?",
                    (json.dumps(rules), r["id"]),
                )
            c.commit()
            bikes = _bikes(c)
            # DROPPED records the evidence of its day; a bike removed from the
            # catalog since (the Scram 450, 2026-12-15) cannot be fitted.
            present = {b["model_name"] for b in bikes}
            widened = {r["part_number"]: r for r in _rows(c)}
            for pn in NAMED_FITMENT:
                assert DROPPED[pn] & present <= set(_fits(widened[pn], bikes)), pn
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
