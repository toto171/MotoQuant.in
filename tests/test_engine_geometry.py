"""Guard: every catalog engine's bore, stroke and cylinders make its displacement.

``scripts/check_engine_geometry.py`` computes the swept volume from bore,
stroke and cylinder count and flags an entry more than 1 % from its stated
displacement. In December 2026 fourteen entries failed by 2 % or more with a
figure from another engine (a 1,259 cc ZX-6R, a three-cylinder Superveloce
1000). ``KNOWN`` holds the entries no document has settled yet; one that is
fixed must leave it.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parent.parent


def _module():
    spec = importlib.util.spec_from_file_location(
        "check_engine_geometry", ROOT / "scripts" / "check_engine_geometry.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_no_new_engine_geometry_mismatch():
    mod = _module()
    flagged = {f["bike"]: f["reason"] for f in mod.scan()}
    new = {b: r for b, r in flagged.items() if b not in mod.KNOWN}
    assert not new, f"bore x stroke x cylinders does not make the displacement: {new}"


def test_known_list_has_no_fixed_entries():
    mod = _module()
    flagged = {f["bike"] for f in mod.scan()}
    stale = set(mod.KNOWN) - flagged
    assert not stale, f"no longer flagged, remove from KNOWN: {sorted(stale)}"


def _bike(model, bore, stroke, cylinders, cc):
    return SimpleNamespace(
        manufacturer="Maker",
        model_name=model,
        year_from=2024,
        bore_mm=bore,
        stroke_mm=stroke,
        cylinders=cylinders,
        displacement_cc=cc,
    )


def test_scan_catches_wrong_figures_and_passes_rounding():
    mod = _module()
    bikes = [
        _bike("rounded", 58.0, 47.2, 1, 124),  # 124.7 cc printed as 124
        _bike("cylinders", 79.0, 50.9, 3, 998),  # a four stored as a triple
        _bike("other engine", 74.0, 73.2, 4, 636),
        _bike("no bore", None, 45.1, 4, 636),
    ]
    found = {f["bike"][1] for f in mod.scan(bikes)}
    assert found == {"cylinders", "other engine"}


def test_yezdi_chambers_fit_the_single():
    """The Yezdi 250 Classic is a single: its named chambers fit an I1 engine.

    The rule matched the I2 engine the catalog wrongly gave the bike, so the
    corrected bike lost its only part. Seed and shipped database both carry
    the I1 rule (scripts/patch_2026_12_15_engine_geometry.py).
    """
    import json
    import shutil
    import sqlite3
    import tempfile

    from motoquant.database.seed_catalogs import two_stroke

    src = Path(two_stroke.__file__).read_text()
    block = src[src.index('"part_number": "JM-YEZDI-250"') :]
    block = block[: block.index('"price_inr"')]
    assert '"engine_configs": ["I1"]' in block

    with tempfile.TemporaryDirectory() as tmp:
        db = Path(tmp) / "mq.db"
        shutil.copy(ROOT / "motoquant.db", db)
        conn = sqlite3.connect(db)
        try:
            rows = conn.execute(
                "SELECT fitment_rules FROM parts WHERE part_number = 'JM-YEZDI-250'"
            ).fetchall()
        finally:
            conn.close()
    assert rows
    for (rules,) in rows:
        assert json.loads(rules)["match"]["engine_configs"] == ["I1"]
