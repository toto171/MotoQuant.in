"""Guard: catalog cylinder layouts against maker documents, names and siblings.

``scripts/check_engine_layouts.py`` holds each row's inferred layout
(``importer._infer_cylinder_config``) to the two-read documents in
``scripts/engine_layouts.json``, to what its model name says, and to the
other rows of the same engine. A new finding fails here;
``tests/data/engine_layouts_baseline.json`` holds the open ones
(reports/engine_layouts_2026_12.md). The tracked database must store the
layout the importer infers, because parts fitment reads
``bike_models.cylinder_config``.
"""

from __future__ import annotations

import importlib.util
import json
import sqlite3
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parent.parent

#: the catalog's layout values
VOCABULARY = {
    "I1",
    "I2",
    "I3",
    "I4",
    "I6",
    "V2",
    "V3",
    "V4",
    "flat_2",
    "flat_6",
    "square_4",
}


def _module():
    spec = importlib.util.spec_from_file_location(
        "check_engine_layouts", ROOT / "scripts" / "check_engine_layouts.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _bike(model, cylinders, layout, **kw):
    base = {
        "manufacturer": "Testmoto",
        "model_name": model,
        "year_from": 2020,
        "cylinders": cylinders,
        "stroke_type": 4,
        "bore_mm": 80.0,
        "stroke_mm": 60.0,
        "layout": layout,
    }
    base.update(kw)
    return SimpleNamespace(**base)


def _scan(mod, bikes, registry=()):
    return mod.scan(bikes, list(registry), infer=lambda s: s.layout)


def _codes(findings, model):
    return {f["code"] for f in findings if f["bike"][1] == model}


def test_no_new_finding_and_no_stale_baseline_entry():
    mod = _module()
    keys = {mod.finding_key(f) for f in mod.scan()}
    base = mod.load_baseline()
    new = sorted(keys - set(base))
    stale = sorted(set(base) - keys)
    assert not new, (
        f"layout findings not in the baseline (correct from documents): {new}"
    )
    assert not stale, f"baseline entries no longer flagged, remove them: {stale}"


def test_baseline_entries_say_why():
    data = json.loads(
        (ROOT / "tests" / "data" / "engine_layouts_baseline.json").read_text()
    )
    assert data["findings"]
    assert all(e["why"].strip() for e in data["findings"])


def test_registry_rows_resolve_and_carry_two_reads():
    mod = _module()
    from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES

    keys = {mod.bike_key(s) for s in ALL_KNOWN_BIKES}
    rows = mod.load_registry()
    assert rows
    for row in rows:
        key = (row["manufacturer"], row["model_name"], row["year_from"])
        assert key in keys, f"registry row matches no catalog row: {key}"
        assert row["layout"] in VOCABULARY, row
        for field in ("source", "url", "quote"):
            assert row[field].strip(), (key, field)
            assert row[f"second_{field}"].strip(), (key, f"second_{field}")
        assert row["url"] != row["second_url"], key


def test_name_rule_reads_the_cylinder_count():
    mod = _module()
    found = _scan(
        mod,
        [
            _bike("Superbike V4", 4, "I4"),
            _bike("Commuter V4", 1, "I1", bore_mm=58.0, stroke_mm=58.7),
            _bike("Cruiser V-Twin", 2, "I2", bore_mm=90.0, stroke_mm=70.0),
            _bike("Tourer Boxer", 2, "I2", bore_mm=101.0, stroke_mm=73.0),
        ],
    )
    assert _codes(found, "Superbike V4") == {"name-says-layout"}
    assert _codes(found, "Commuter V4") == set()
    assert _codes(found, "Cruiser V-Twin") == {"name-says-layout"}
    assert _codes(found, "Tourer Boxer") == {"name-says-layout"}


def test_same_engine_rows_must_share_a_layout():
    mod = _module()
    found = _scan(
        mod,
        [
            _bike("Naked 650", 2, "V2", bore_mm=81.0, stroke_mm=62.6),
            _bike("Adventure 650", 2, "I2", bore_mm=81.0, stroke_mm=62.6),
            _bike("Other twin", 2, "I2", bore_mm=84.0, stroke_mm=70.0),
        ],
    )
    assert _codes(found, "Naked 650") == {"same-engine-layout-conflict"}
    assert _codes(found, "Adventure 650") == {"same-engine-layout-conflict"}
    assert _codes(found, "Other twin") == set()


def test_registry_row_holds_its_layout():
    mod = _module()
    row = {
        "manufacturer": "Testmoto",
        "model_name": "Muscle 1200",
        "year_from": 2020,
        "layout": "V4",
        "source": "maker press kit",
    }
    found = _scan(mod, [_bike("Muscle 1200", 4, "I4")], [row])
    assert _codes(found, "Muscle 1200") == {"differs-from-maker-document"}
    found = _scan(mod, [_bike("Muscle 1200", 4, "V4")], [row])
    assert _codes(found, "Muscle 1200") == set()


def test_the_old_inference_would_have_been_caught():
    """The two rows that started the audit fail the gate under I2 / I4."""
    mod = _module()
    from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES

    def old(s):
        if s.model_name == "V4SV":
            return "I4"
        if s.model_name.startswith("V-Strom 650"):
            return "I2"
        return mod.layout(s)

    found = mod.scan(list(ALL_KNOWN_BIKES), [], infer=old)
    assert "name-says-layout" in _codes(found, "V4SV")
    assert "same-engine-layout-conflict" in _codes(found, "V-Strom 650 (DL650)")


def test_catalog_layouts_are_in_the_vocabulary():
    mod = _module()
    from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES

    got = {mod.layout(s) for s in ALL_KNOWN_BIKES} - {None}
    assert got <= VOCABULARY, got - VOCABULARY


def test_bmw_r_twins_are_boxers_and_f_twins_parallel():
    mod = _module()
    from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES

    twins = [s for s in ALL_KNOWN_BIKES if s.manufacturer == "BMW" and s.cylinders == 2]
    boxers = {s.model_name for s in twins if s.model_name.startswith("R")}
    assert len(boxers) >= 8, boxers
    for s in twins:
        want = "flat_2" if s.model_name in boxers else "I2"
        assert mod.layout(s) == want, (s.model_name, mod.layout(s))


def _db():
    return sqlite3.connect(f"file:{ROOT / 'motoquant.db'}?mode=ro", uri=True)


def test_database_stores_the_inferred_layout():
    """bike_models (what fitment reads) agrees with the current config blob."""
    with _db() as conn:
        rows = conn.execute(
            "SELECT bm.model_name, bm.cylinder_config, bc.engine_params "
            "FROM bike_models bm JOIN bike_configs bc "
            "ON bc.bike_model_id = bm.id AND bc.is_current = 1"
        ).fetchall()
    assert rows
    bad = [
        (name, stored, json.loads(ep or "{}").get("cylinder_config"))
        for name, stored, ep in rows
        if stored != json.loads(ep or "{}").get("cylinder_config")
    ]
    assert not bad, bad


def test_corrected_rows_reach_the_database():
    mod = _module()
    held = {k.rsplit("|", 1)[0] for k in mod.load_baseline()}
    with _db() as conn:
        for row in mod.load_registry():
            key = f"{row['manufacturer']}|{row['model_name']}|{row['year_from']}"
            if key in held:
                continue
            got = conn.execute(
                "SELECT bm.cylinder_config FROM bike_models bm "
                "JOIN manufacturers m ON m.id = bm.manufacturer_id "
                "WHERE m.name = ? AND bm.model_name LIKE ? AND bm.year_from = ?",
                (row["manufacturer"], f"{row['model_name']}%", row["year_from"]),
            ).fetchall()
            assert got and {g[0] for g in got} == {row["layout"]}, (key, got)


def test_bike_named_slip_ons_keep_fitting_their_v_twins():
    from motoquant.parts.compatibility import is_compatible

    with _db() as conn:
        conn.row_factory = sqlite3.Row
        for part_number, prefix in (
            ("AR-VS650-SLIP", "V-Strom 650"),
            ("AK-VS1050-SLIP-TI", "V-Strom 1050"),
        ):
            part = dict(
                conn.execute(
                    "SELECT * FROM parts WHERE part_number = ?", (part_number,)
                ).fetchone()
            )
            bikes = conn.execute(
                "SELECT bm.*, m.name AS manufacturer_name FROM bike_models bm "
                "JOIN manufacturers m ON m.id = bm.manufacturer_id "
                "WHERE bm.model_name LIKE ?",
                (f"{prefix}%",),
            ).fetchall()
            assert bikes
            for b in bikes:
                b = dict(b)
                assert b["cylinder_config"] == "V2", b["model_name"]
                assert is_compatible(part, b)[0], (part_number, b["model_name"])
