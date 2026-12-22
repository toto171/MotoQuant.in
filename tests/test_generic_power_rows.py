"""
No generic power part gives a bike more than its measured class (Dec 2026)
=========================================================================

A generic row fits bikes by engine, size or category, not by name. Its power
value can only come from a class of back-to-back dyno tests, and a class
holds for the bikes its tests cover: exhausts by the bike's power band
(``exhaust_class.py``, ``full_systems.py``), drop-in filter elements
(``drop_in_filters.py``), engine-map devices (``map_devices.py``). Mod audit
section 39 found four generic exhausts that gave a flat +1.5 to +2.5 hp, up
to +12.5 % on the smallest bike they fit. This guard fails when any generic
row:

* writes a fixed horsepower (a delta or an override) instead of a factor;
* gives any bike it fits a larger factor than the measured class for that
  part and that bike (in the untested 50.4-80 hp exhaust band: the bounded
  stand-in ``universal_exhausts.BETWEEN_GAIN``);
* belongs to a kind of part no class covers.
"""

from __future__ import annotations

import json
import os
import shutil
import sqlite3
import tempfile
from pathlib import Path

import pytest

from motoquant.analysis.roi import exclusive_slot
from motoquant.database.parts_repo import enrich_bike_row_for_fitment
from motoquant.database.seed_catalogs.drop_in_filters import DROP_IN_FILTER_GAIN
from motoquant.database.seed_catalogs.exhaust_class import (
    LARGE_SLIP_ON_GAIN,
    SLIP_ON_TYPES,
    SMALL_EXHAUST_GAIN,
)
from motoquant.database.seed_catalogs.full_systems import (
    FULL_I4_GAIN,
    FULL_I4_MIN_HP,
    LITRE_SUPERBIKE_FULL_GAIN,
    TWIN_TRIPLE_FULL_GAIN,
    TWIN_TRIPLE_FULL_MIN_HP,
)
from motoquant.database.seed_catalogs.map_devices import MAP_DEVICE_GAIN
from motoquant.database.seed_catalogs.universal_exhausts import BETWEEN_GAIN
from motoquant.parts import is_compatible
from motoquant.parts.power_bands import BETWEEN, LARGE, SMALL, power_band

_REPO = Path(__file__).resolve().parent.parent
_SHIPPED_DB = _REPO / "motoquant.db"
_HP = "engine.peak_power_hp"
_FULL_TYPES = frozenset({"full", "full_system", "full-system"})


def _j(v) -> dict:
    return (json.loads(v) if isinstance(v, str) else v) if v else {}


def is_generic(row: dict) -> bool:
    """Fit by rule (family, category or universal) naming no maker or model."""
    rules = _j(row.get("fitment_rules"))
    if rules.get("tier") not in ("family", "category", "universal"):
        return False
    match = rules.get("match") or {}
    return not match.get("manufacturers") and not match.get("models")


def writes_power(row: dict) -> bool:
    return any(
        _HP in _j(row.get(k))
        for k in ("param_overrides", "param_deltas", "param_multipliers")
    )


def class_ceiling(row: dict, hp: float) -> float | None:
    """The largest measured class factor this part may give a bike of ``hp``.

    None when no measured class covers the part.
    """
    slot = exclusive_slot(row) or ""
    kind = _j(row.get("specifications")).get("type")
    band = power_band(hp)
    if slot.startswith("exhaust"):
        if band == SMALL:
            return SMALL_EXHAUST_GAIN
        if kind in _FULL_TYPES:
            gains = [BETWEEN_GAIN] if band == BETWEEN else [LITRE_SUPERBIKE_FULL_GAIN]
            if hp >= TWIN_TRIPLE_FULL_MIN_HP:
                gains.append(TWIN_TRIPLE_FULL_GAIN)
            if hp >= FULL_I4_MIN_HP:
                gains.append(FULL_I4_GAIN)
            return max(gains)
        if kind in SLIP_ON_TYPES:
            return BETWEEN_GAIN if band == BETWEEN else LARGE_SLIP_ON_GAIN
        return None
    if slot == "air_filter":
        return DROP_IN_FILTER_GAIN
    if slot == "ecu":
        return MAP_DEVICE_GAIN
    return None


@pytest.fixture(scope="module")
def catalog():
    tmp = tempfile.mkdtemp(prefix="mq_generic_power_")
    path = os.path.join(tmp, "motoquant.db")
    shutil.copyfile(_SHIPPED_DB, path)
    c = sqlite3.connect(path)
    c.row_factory = sqlite3.Row
    try:
        bikes = [
            enrich_bike_row_for_fitment(c, dict(b))
            for b in c.execute("SELECT * FROM bike_models ORDER BY id")
        ]
        rows = [
            dict(r)
            for r in c.execute(
                "SELECT p.*, pc.name AS category_name FROM parts p "
                "JOIN parts_categories pc ON pc.id = p.category_id ORDER BY p.id"
            )
        ]
    finally:
        c.close()
        shutil.rmtree(tmp, ignore_errors=True)
    generic = [r for r in rows if is_generic(r) and writes_power(r)]
    fits = {
        r["part_number"]: [
            b for b in bikes if b.get("peak_power_hp") and is_compatible(r, b)[0]
        ]
        for r in generic
    }
    return generic, fits


class TestGuard:
    def test_the_stand_in_lies_between_the_measured_classes(self):
        assert LARGE_SLIP_ON_GAIN < BETWEEN_GAIN < SMALL_EXHAUST_GAIN

    def test_there_are_generic_power_rows(self, catalog):
        generic, fits = catalog
        # 59 after section 39 (58 before: AU-RACE-300 and AR-IND400 removed,
        # three band rows added); 54 after section 41 removed five generic
        # exhaust rows; 49 after section 42 named the bikes of five 600 cc
        # maker-line rows (seed_catalogs/maker_lines.py); 42 after section 43
        # named those of seven litre rows (seed_catalogs/maker_lines_litre.py);
        # 39 after section 44 named those of the three sport slip-on rows
        # (seed_catalogs/maker_lines_slipons.py); 38 after section 45 named
        # those of Yoshimura's big-four row (seed_catalogs/maker_lines_big_fours.py);
        # 37 after section 46 named those of Daytona's GP Taper row
        # (seed_catalogs/maker_lines_daytona.py); 34 after section 76 removed
        # the Rapid Bike EVO's two duplicate rows and named the bikes of the
        # third (seed_catalogs/named_fitment.py); 31 after section 77 removed
        # the PCVI Stage 1/2 rows and named the Power Commander 6's bikes; 28
        # after section 78 removed two K&N filter copies and named the bikes
        # of the third
        assert len(generic) >= 28
        assert all(fits[r["part_number"]] for r in generic)

    def test_no_generic_row_writes_a_fixed_horsepower(self, catalog):
        generic, _ = catalog
        for r in generic:
            for key in ("param_overrides", "param_deltas"):
                assert _HP not in _j(r[key]), (r["part_number"], key)

    def test_every_generic_row_has_a_measured_class(self, catalog):
        generic, fits = catalog
        for r in generic:
            for b in fits[r["part_number"]]:
                assert class_ceiling(r, b["peak_power_hp"]) is not None, (
                    r["part_number"],
                    exclusive_slot(r),
                )

    def test_no_bike_gets_more_than_its_class(self, catalog):
        generic, fits = catalog
        over = []
        for r in generic:
            mult = _j(r["param_multipliers"]).get(_HP, 1.0)
            delta = _j(r["param_deltas"]).get(_HP, 0.0)
            for b in fits[r["part_number"]]:
                hp = b["peak_power_hp"]
                override = _j(r["param_overrides"]).get(_HP)
                gain = (override if override is not None else hp * mult + delta) / hp
                ceiling = class_ceiling(r, hp)
                if gain > ceiling + 1e-9:
                    over.append((r["part_number"], b["model_name"], gain, ceiling))
        assert not over, over[:10]

    def test_the_guard_catches_a_flat_figure(self, catalog):
        """The old FMF row: +1.5 hp on every single 150-450 cc."""
        generic, fits = catalog
        r = next(r for r in generic if r["part_number"] == "FMF-PC4-SM")
        smallest = min(b["peak_power_hp"] for b in fits["FMF-PC4-SM"])
        gain = (smallest + 1.5) / smallest
        assert gain > class_ceiling(r, smallest)

    def test_bands_meet_at_the_class_bounds(self):
        assert power_band(50.4) == SMALL
        assert power_band(50.41) == BETWEEN
        assert power_band(79.09) == BETWEEN
        assert power_band(79.1) == LARGE
        assert power_band(None) is None
