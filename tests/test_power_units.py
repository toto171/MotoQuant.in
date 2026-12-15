"""Guard: no catalog bike carries a metric (PS/CV) power figure as hp.

``scripts/check_power_units.py`` reads each catalog entry's comments for the
maker's PS, CV or kW figure. A new entry whose ``peak_power_hp`` is that PS
figure, or a kW figure times 1.36, fails here: makers' "hp" is often PS
(BMW's 100 kW (136 hp), Ducati's 158.9 kW (216 hp)), and the copy overstates
power by 1.4 % on every such bike. ``KNOWN`` holds the entries whose correct
figure documents have not settled; one that is fixed must leave it.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _module():
    spec = importlib.util.spec_from_file_location(
        "check_power_units", ROOT / "scripts" / "check_power_units.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_no_new_metric_power_figure_stored_as_hp():
    mod = _module()
    flagged = {f["bike"]: f["reasons"] for f in mod.scan()}
    new = {bike: why for bike, why in flagged.items() if bike not in mod.KNOWN}
    assert not new, f"metric power stored as hp (convert, or source and list): {new}"


def test_known_list_has_no_fixed_entries():
    mod = _module()
    flagged = {f["bike"] for f in mod.scan()}
    stale = set(mod.KNOWN) - flagged
    assert not stale, f"no longer flagged, remove from KNOWN: {sorted(stale)}"


def test_scan_catches_ps_and_kw_copies(tmp_path):
    mod = _module()
    pkg = tmp_path / "motoquant" / "scraper"
    pkg.mkdir(parents=True)
    (pkg / "known_bikes_fake.py").write_text(
        "A = {\n"
        '    "manufacturer": "Testmoto", "model_name": "PS copy", "year_from": 2020,\n'
        "    # Maker: 100 PS at 9,000 rpm\n"
        '    "peak_power_hp": 100.0,\n'
        "}\n"
        "B = {\n"
        '    "manufacturer": "Testmoto", "model_name": "kW copy", "year_from": 2020,\n'
        '    "peak_power_hp": 136.0,  # 100 kW at 7,750 rpm\n'
        "}\n"
        "C = {\n"
        '    "manufacturer": "Testmoto", "model_name": "converted", "year_from": 2020,\n'
        '    "peak_power_hp": 134.1,  # 100 kW (136 PS) at 7,750 rpm\n'
        "}\n"
        "D = {\n"
        '    "manufacturer": "Testmoto", "model_name": "site", "year_from": 2020,\n'
        '    "peak_power_hp": 1000.0,  # see 1000PS.com\n'
        "}\n"
    )
    found = {f["bike"][1] for f in mod.scan(tmp_path)}
    assert found == {"PS copy", "kW copy"}
