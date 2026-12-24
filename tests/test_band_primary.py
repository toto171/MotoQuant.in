"""Band-median primary for bikes with no gearing document (2026-12-10).

``importer._SOURCED_PRIMARY_BANDS`` and its two fallbacks are the medians of
the primaries in ``sourced_gearing.SOURCED_GEARING`` (one vote per gearbox
entry and band). These tests rebuild them from the sourced entries, so adding
a sourced gearbox without regenerating the table fails here, and check that
the band primary reaches only the bikes it is meant for.
"""

from __future__ import annotations

import statistics
from collections import defaultdict

from motoquant.scraper import importer
from motoquant.scraper.gear_ratios import lookup_gear_ratios
from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES
from motoquant.scraper.sourced_gearing import sourced_gearing_for

MIN_VOTES = 3


def _votes():
    """{(stroke, group, edge): [primary, ...]}, one vote per gearbox per band."""
    cells: dict[tuple[int, int, int], list[float]] = defaultdict(list)
    seen = set()
    for spec in ALL_KNOWN_BIKES:
        entry = sourced_gearing_for(spec.manufacturer, spec.model_name, spec.year_from)
        if entry is None:
            continue
        key = importer.primary_band_key(spec)
        if (key, id(entry)) in seen:
            continue
        seen.add((key, id(entry)))
        cells[key].append(float(entry["primary"]))
    return cells


def _rounded_median(values):
    return round(statistics.median(values), 4)


def expected_tables():
    cells = _votes()
    bands = {k: _rounded_median(v) for k, v in cells.items() if len(v) >= MIN_VOTES}
    by_cc: dict[tuple[int, int], list[float]] = defaultdict(list)
    by_stroke: dict[int, list[float]] = defaultdict(list)
    for (stroke, _group, edge), values in cells.items():
        by_cc[(stroke, edge)].extend(values)
        by_stroke[stroke].extend(values)
    by_cc_t = {k: _rounded_median(v) for k, v in by_cc.items() if len(v) >= MIN_VOTES}
    by_stroke_t = {k: _rounded_median(v) for k, v in by_stroke.items()}
    return bands, by_cc_t, by_stroke_t


def test_band_tables_are_the_sourced_medians():
    bands, by_cc, by_stroke = expected_tables()
    assert importer._SOURCED_PRIMARY_BANDS == bands
    assert importer._SOURCED_PRIMARY_BY_STROKE_CC == by_cc
    assert importer._SOURCED_PRIMARY_BY_STROKE == by_stroke


def _drivetrain(spec):
    engine = importer._build_engine_from_spec(spec)
    return importer._build_drivetrain_from_spec(spec, engine)


def test_band_primary_reaches_only_undocumented_tier2_bikes():
    reached = 0
    for spec in ALL_KNOWN_BIKES:
        primary = _drivetrain(spec).primary_ratio
        sourced = sourced_gearing_for(
            spec.manufacturer, spec.model_name, spec.year_from
        )
        conf = lookup_gear_ratios(
            manufacturer=spec.manufacturer,
            model_name=spec.model_name,
            year=spec.year_from,
            category=spec.category,
            displacement_cc=spec.displacement_cc,
            gears=spec.gears,
        )[4]
        eligible = (
            sourced is None
            and not spec.primary_ratio
            and spec.gear_ratios
            and conf < 0.5
        )
        if eligible:
            reached += 1
            assert primary == importer.band_primary(spec), spec.model_name
        elif sourced is not None:
            assert primary == float(sourced["primary"]), spec.model_name
        elif spec.primary_ratio:
            assert primary == float(spec.primary_ratio), spec.model_name
    # Falls as gearboxes get sourced: 100 after batch 22 (2026-12-24).
    assert reached > 80


def test_small_single_gets_a_small_single_primary():
    spec = next(s for s in ALL_KNOWN_BIKES if s.model_name == "CBR150R (Indonesia)")
    assert importer.primary_band_key(spec) == (4, 1, 200)
    assert 2.8 < _drivetrain(spec).primary_ratio < 3.8
