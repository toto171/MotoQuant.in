#!/usr/bin/env python3
"""Market and model-year gate: is each measured test scored on the bike it timed?

A catalog row is one market's bike of one model-year range. A road test
times one machine: the version sold where the magazine works, of the year it
was built. When the two differ in rating, weight or gearing, the residual is
the mismatch, not the simulator (the Indian MT-15 V2 scored on Indonesian
tests ran 1.0 s slow until 2026-12-15; the 2017-2026 Bonneville T100 carried
the 2021 Euro 5 rating while its only test is a 2018 bike, 1.0 s quick).

Every test the headline sweep scores (``phys_weighted_sweep.tests_for`` over
``ALL_KNOWN_BIKES``) is checked five ways:

* ``market``: the test's market (the country the source names, or the
  publication's home market) differs from the market the catalog row is
  named for, e.g. "Y15ZR (Malaysia)" timed in Indonesia, or stated for in
  ``CATALOG_ROW_MARKETS`` (the Indian R15M timed in Indonesia). Any other
  row is the bike sold everywhere and is never flagged here.
* ``sibling``: another catalog row of the same model, named for the test's
  market, exists and the test is scored on a different one (the MT-15 case:
  "MT-15 (Indonesia)" next to the Indian "MT-15 V2").
* ``engine``: the source measured the test bike's power (inSella's Dynojet;
  Sport Rider's dyno via ``benchmark_conditions.json``) and both its peak
  rpm and its power sit off the catalog row's rating: peak rpm more than
  15 % away AND wheel power outside 0.82-1.03 of the rated crank figure
  (the band the corpus' own dynos span). One alone is common, from a flat
  curve or a generous dyno; both together point at another tune or year.

* ``year``: the source names the year of the test (an issue date such as
  "1/16", a model year "('14)", or a four-digit year) and none of the years
  it names is within a year of the catalog row's range, while the test is
  bound in range: a test of another model year scored on this row without
  going through ``sweep_lib.SAME_PLATFORM_FALLBACKS``, where out-of-range
  bindings are listed and reviewed. Platform rows are left to the next rule.
* ``platform``: the row times a sibling ("... platform ...", "...
  baseline ...", ``sweep_lib._SUBSTITUTION_TOKENS``) at more than the
  derived weight. It must name the machine it timed in
  ``PLATFORM_SIBLINGS``; that machine must be the same engine in the same
  tune (displacement within 1 %, rated power within 5 %, the standard of
  ``SAME_PLATFORM_FALLBACKS``), and the row must carry that machine's
  measured time, not a time moved by hand (a moved time is an estimate and
  is labelled DERIVED). Rows that failed this on 2026-12-15 (Multistrada V4
  RS, RC 390 Gen 3, 890 SMT, Tuono 660 Factory) were removed.

The publication table (``PUBLICATION_MARKETS``) and the market names a
catalog row can carry (``CATALOG_MARKETS``) are below; an aggregator
(MotoStatz, FastestLaps, Dragy, timeslips) has no market and is checked
only by the ``engine`` rule. UK and Italian tests count as European.

Findings are compared with ``tests/data/benchmark_market_baseline.json``,
where every accepted finding says why. A finding that is not there fails
(a new row or a catalog edit brought in a mismatch: split the catalog row
from maker documents, bind the test to the right row, or set the tested
bike's figures as row conditions); a baselined finding that no longer fires
fails too, so the baseline only shrinks on purpose.

No simulation; about two seconds.

Usage:
    python scripts/check_benchmark_market.py                    # compare to baseline
    python scripts/check_benchmark_market.py --list             # print every finding
    python scripts/check_benchmark_market.py --write-baseline   # rewrite, keeping reasons
"""

from __future__ import annotations

import json
import logging
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

BASELINE_PATH = ROOT / "tests" / "data" / "benchmark_market_baseline.json"
INSELLA_PATH = ROOT / "scripts" / "insella_tests.json"
SPORT_RIDER_PATH = ROOT / "scripts" / "sport_rider_tables.json"

#: A country the source string names, first match wins.
STATED_COUNTRIES = (
    (re.compile(r"\bindonesia\b", re.I), "ID"),
    (re.compile(r"\bmalaysia\b", re.I), "MY"),
    (re.compile(r"\bthailand\b", re.I), "TH"),
    (re.compile(r"\bvietnam\b", re.I), "VN"),
    (re.compile(r"\bindia\b", re.I), "IN"),
    (re.compile(r"\bitaly\b", re.I), "EU"),
)

#: A publication's home market, when the source names no country.
PUBLICATION_MARKETS = (
    (re.compile(r"\b(otomotif|otomotifnet|gridoto|otorider)\b", re.I), "ID"),
    (re.compile(r"\binsella\b", re.I), "EU"),
    (re.compile(r"\bmcn\b|motorcycle news\b", re.I), "EU"),
    (re.compile(r"australian motorcycle news|\bamcn\b", re.I), "AU"),
    (
        re.compile(
            r"sport rider|cycle world|motorcyclist|motorcycle consumer|"
            r"\bcycle magazine\b|rider magazine",
            re.I,
        ),
        "US",
    ),
    (re.compile(r"autocar india|bikewale|zigwheels|bikedekho", re.I), "IN"),
)

#: Market a catalog row's name carries, as written in ``model_name``.
CATALOG_MARKETS = {
    "(indonesia)": frozenset({"ID"}),
    "(malaysia)": frozenset({"MY"}),
    "(vietnam)": frozenset({"VN"}),
    "(thailand)": frozenset({"TH"}),
    "(japan)": frozenset({"JP"}),
    "(india)": frozenset({"IN"}),
    "(5-speed india)": frozenset({"IN"}),
    "(se asia)": frozenset({"ID", "MY", "TH", "VN", "PH"}),
    "(europe)": frozenset({"EU"}),
}

#: Rows whose name carries no market but whose catalog entry states that its
#: figures are one market's bike (the entry's own comments and sources).
CATALOG_ROW_MARKETS = {
    # "for Indian market"; Yamaha India press release and spec page.
    ("Yamaha", "YZF-R15M", 2021): frozenset({"IN"}),
    # Listed under "Yamaha — Indian market models".
    ("Yamaha", "YZF-R15 V4", 2021): frozenset({"IN"}),
    # "First-generation MT-15 for India"; Yamaha India launch release.
    ("Yamaha", "MT-15 V1", 2019): frozenset({"IN"}),
    # Yamaha India kerb weight (141 kg); the Indonesian bike is its own row.
    ("Yamaha", "MT-15 V2", 2021): frozenset({"IN"}),
}

#: ``engine`` rule limits (see the module docstring).
RPM_TOLERANCE = 0.15
WHEEL_TO_RATED = (0.82, 1.03)
CV_TO_HP = 0.98632

#: ``platform`` rule limits: the ``SAME_PLATFORM_FALLBACKS`` standard.
PLATFORM_CC_TOLERANCE = 0.01
PLATFORM_POWER_TOLERANCE = 0.05
#: A row at this weight or below is an estimate and is not checked here
#: (the benchmark reviewer, ``scripts/benchmark_review.py``, handles those).
DERIVED_WEIGHT = 0.1

#: The machine each platform row timed. Key: the row's (manufacturer, model,
#: year). Value: ``sibling``, the catalog row of the timed machine
#: (manufacturer, model as named without its year suffix, year_from), or,
#: when the timed machine is not in the catalog, ``cc`` and ``hp`` as the
#: maker rates it; and ``et`` with ``url`` when the timed run is not one of
#: that catalog row's own tests. ``why`` says what differs.
PLATFORM_SIBLINGS = {
    ("Kawasaki", "ZX-6R", 2024): {
        "sibling": ("Kawasaki", "Ninja ZX-6R", 2019),
        "why": "MotoStatz' 636 test (2021 photos): same 636 cc engine, 131 against 128 hp rated.",
    },
    ("Kawasaki", "Z650RS", 2022): {
        "cc": 649.0,
        "hp": 68.0,
        "et": 12.45,
        "url": "https://motostatz.com/kawasaki-z650-acceleration-top-speed-review/",
        "why": "MotoStatz' Z650 (not a catalog row): the Z650RS is the Z650's 649 cc twin and frame, both 50.2 kW (68 PS) at 8,000 rpm in Kawasaki's data.",
    },
    ("Yamaha", "XSR900 GP", 2024): {
        "sibling": ("Yamaha", "XSR900", 2022),
        "why": "MotoStatz' XSR900: same 890 cc CP3 and rating; the GP adds a half fairing and 7 kg.",
    },
    ("Ducati", "Streetfighter V4S", 2024): {
        "sibling": ("Ducati", "Streetfighter V4", 2020),
        "et": 10.2,
        "url": "https://motostatz.com/ducati-streetfigher-v4-acceleration-top-speed/",
        "why": "MotoStatz' Streetfighter V4 (10.20 s @ 149 mph, published 5 Sep 2022, variant not named): same 1103 cc engine and rating.",
    },
    ("Ducati", "Streetfighter V4 SP", 2022): {
        "sibling": ("Ducati", "Streetfighter V4", 2020),
        "et": 10.2,
        "url": "https://motostatz.com/ducati-streetfigher-v4-acceleration-top-speed/",
        "why": "MotoStatz' Streetfighter V4: same 1103 cc engine, 205 against 208 hp rated; the SP is lighter.",
    },
    ("MV Agusta", "F3 RR", 2024): {
        "sibling": ("MV Agusta", "F3 800", 2014),
        "et": 10.5,
        "url": "https://fastestlaps.com/models/mv-augusta-f3-800",
        "why": "FastestLaps' quote of a Cycle World F3 800 test (labelled unverified): same 798 cc triple, 147 against 148 hp rated.",
    },
    ("Suzuki", "GSX-S1000GT", 2022): {
        "sibling": ("Suzuki", "GSX-S1000", 2021),
        "why": "The GSX-S1000 row's Sport Rider test: same 999 cc engine and rating; the GT adds a fairing and 12 kg.",
    },
    ("Moto Guzzi", "V85 TT", 2024): {
        "cc": 853.0,
        "hp": 78.9,
        "et": 12.8,
        "url": "https://www.insella.it/prova/moto-guzzi-v85-tt-strada-2024",
        "why": "inSella's V85 Strada (not a catalog row): Moto Guzzi rates both at 58.8 kW (80 CV) at 7,750 rpm with the same gears and tyres; the Strada is 4 kg lighter (https://www.totalmotorcycle.com/motorcycles/2024/2024-motoguzzi-v85-strada).",
    },
}

_DATE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
_ISSUE_LONG = re.compile(r"\b(\d{1,2})/(\d{4})\b")
_ISSUE_SHORT = re.compile(r"\b(\d{1,2})/(\d{2})\b")
_MODEL_YEAR = re.compile(r"\('(\d{2})\)")
_YEAR = re.compile(r"\b(19[4-9]\d|20[0-4]\d)\b")


def _two_digit(yy: int) -> int:
    return 1900 + yy if yy >= 50 else 2000 + yy


def label_years(source: str) -> set[int]:
    """Years a source label names for its test: issue dates ("1/16",
    "12/1985"), model years ("('14)") and four-digit years; dates such as
    "2026-12-10" (when a row was checked) are not test years."""
    s = _DATE.sub(" ", source)
    years = {int(m.group(2)) for m in _ISSUE_LONG.finditer(s)}
    s = _ISSUE_LONG.sub(" ", s)
    for m in _ISSUE_SHORT.finditer(s):
        if 1 <= int(m.group(1)) <= 12:
            years.add(_two_digit(int(m.group(2))))
    years |= {_two_digit(int(m.group(1))) for m in _MODEL_YEAR.finditer(s)}
    years |= {int(m.group(1)) for m in _YEAR.finditer(s)}
    return years


def is_platform_row(source: str) -> bool:
    from sweep_lib import _SUBSTITUTION_TOKENS

    s = source.lower()
    return any(tok in s for tok in _SUBSTITUTION_TOKENS)


def platform_problem(spec, entry: dict | None, sibling, sibling_ets, et) -> str | None:
    """Why a platform row does not score ``spec`` on its own machine, or
    None. ``sibling`` is the named catalog row (None for figures given in
    the entry); ``sibling_ets`` the times of that row's own tests."""
    if entry is None:
        return "names no timed machine in PLATFORM_SIBLINGS"
    cc = sibling.displacement_cc if sibling is not None else entry.get("cc")
    hp = sibling.peak_power_hp if sibling is not None else entry.get("hp")
    if not cc or not hp or not spec.displacement_cc or not spec.peak_power_hp:
        return "the timed machine's displacement or rating is unknown"
    if abs(spec.displacement_cc / cc - 1.0) > PLATFORM_CC_TOLERANCE:
        return (
            f"another engine: {spec.displacement_cc:g} cc against the timed {cc:g} cc"
        )
    off = spec.peak_power_hp / hp - 1.0
    if abs(off) > PLATFORM_POWER_TOLERANCE:
        return (
            f"another tune: {spec.peak_power_hp:g} hp against the timed "
            f"machine's {hp:g} hp ({off:+.1%})"
        )
    timed = [entry["et"]] if "et" in entry else list(sibling_ets)
    if not any(abs(float(et) - float(t)) < 0.005 for t in timed):
        shown = ", ".join(f"{float(t):.2f}" for t in timed) or "none"
        return f"{float(et):.2f} s is not the timed machine's measured time ({shown})"
    return None


def test_market(source: str) -> str | None:
    """Market of the bike a test timed, or None for an aggregator."""
    for pattern, market in STATED_COUNTRIES:
        if pattern.search(source):
            return market
    for pattern, market in PUBLICATION_MARKETS:
        if pattern.search(source):
            return market
    return None


def catalog_market(model_name: str, spec=None) -> frozenset | None:
    """Markets a catalog row is named (or stated) for, or None for the
    global bike."""
    if spec is not None:
        stated = CATALOG_ROW_MARKETS.get(
            (spec.manufacturer, spec.model_name, spec.year_from)
        )
        if stated:
            return stated
    name = model_name.lower()
    for suffix, markets in CATALOG_MARKETS.items():
        if suffix in name:
            return markets
    return None


def _bike_key(spec) -> str:
    return f"{spec.manufacturer}|{spec.model_name}|{spec.year_from}-{spec.year_to}"


def _measured_engines() -> dict[str, tuple[float, float, str]]:
    """``{row_key: (wheel_hp, peak_rpm, label)}`` for tests whose source
    printed the test bike's dyno run."""
    from benchmark_conditions import row_key

    out: dict[str, tuple[float, float, str]] = {}
    ins = json.loads(INSELLA_PATH.read_text(encoding="utf-8"))
    for t in ins.get("rows", []):
        if t.get("decision") not in ("benchmark", "second_test"):
            continue
        read = (t.get("reads") or {}).get("first_read") or {}
        if not read.get("wheel_cv") or not read.get("wheel_rpm"):
            continue
        tid = (
            (t.get("row") or {}).get("test_id")
            if t["decision"] == "second_test"
            else None
        )
        key = row_key(t["manufacturer"], t["model"], t["year"], tid)
        out[key] = (
            float(read["wheel_cv"]) * CV_TO_HP,
            float(read["wheel_rpm"]),
            f"inSella Dynojet {read['wheel_cv']} CV @ {read['wheel_rpm']}",
        )
    sr = json.loads(SPORT_RIDER_PATH.read_text(encoding="utf-8"))
    dyno = {(r["printed"], r["issue"]): r for r in sr["dyno_and_weight"]}
    from benchmark_conditions import CONDITIONS_PATH

    conds = json.loads(CONDITIONS_PATH.read_text(encoding="utf-8"))
    for row in conds.get("rows", []):
        mb = row.get("measured_bike")
        if not mb:
            continue
        r = dyno.get((mb.get("printed"), mb.get("issue")))
        if not r or not r.get("hp") or not r.get("hp_rpm"):
            continue
        key = row_key(
            row["manufacturer"], row["model"], row["year"], row.get("test_id")
        )
        out[key] = (
            float(r["hp"]),
            float(r["hp_rpm"]),
            f"Sport Rider dyno {r['hp']} hp @ {int(r['hp_rpm'])}",
        )
    return out


def findings(specs=None) -> dict[str, dict]:
    """``{finding id: {"rule", "bike", "test", "message"}}`` over the catalog."""
    logging.disable(logging.CRITICAL)
    from phys_weighted_sweep import HEADLINE_RULES, _bench_map, tests_for
    from sweep_lib import wb_match

    from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES

    specs = list(ALL_KNOWN_BIKES if specs is None else specs)
    bm = _bench_map()
    measured = _measured_engines()
    out: dict[str, dict] = {}

    def _rec(spec):
        return {
            "manufacturer": spec.manufacturer,
            "model": spec.model_name,
            "year_from": spec.year_from,
            "year_to": spec.year_to,
        }

    def _sibling(entry):
        want = (entry or {}).get("sibling")
        if not want:
            return None
        mfr, model, year_from = want
        for other in specs:
            name = re.sub(r"\s*\(\d{4}(?:-\d{4})?\)\s*$", "", other.model_name)
            if (other.manufacturer, name, other.year_from) == (mfr, model, year_from):
                return other
        return None

    def add(rule, spec, key, et, message):
        test = f"{key} @ {float(et):.2f}"
        out[f"{rule}: {test} on {_bike_key(spec)}"] = {
            "rule": rule,
            "bike": _bike_key(spec),
            "test": test,
            "message": message,
        }

    for spec in specs:
        rec = _rec(spec)
        bound_market = catalog_market(spec.model_name, spec)
        for et, _trap, src, weight, key in tests_for(rec, bm, HEADLINE_RULES):
            parts = key.split("|")
            row_year = int(parts[2])
            in_range = spec.year_from <= row_year <= (spec.year_to or spec.year_from)
            platform = is_platform_row(src)
            if platform and weight > DERIVED_WEIGHT:
                entry = PLATFORM_SIBLINGS.get((spec.manufacturer, *_row_id(key, bm)))
                sib = _sibling(entry)
                if entry and entry.get("sibling") and sib is None:
                    problem = f"names {entry['sibling']}, which is not a catalog row"
                else:
                    sib_ets = (
                        [t[0] for t in tests_for(_rec(sib), bm, HEADLINE_RULES)]
                        if sib is not None
                        else []
                    )
                    problem = platform_problem(spec, entry, sib, sib_ets, et)
                if problem:
                    add("platform", spec, key, et, problem)
            years = label_years(src)
            if (
                in_range
                and not platform
                and years
                and not any(
                    spec.year_from - 1 <= y <= (spec.year_to or spec.year_from) + 1
                    for y in years
                )
            ):
                add(
                    "year",
                    spec,
                    key,
                    et,
                    f"the source names {', '.join(map(str, sorted(years)))}; "
                    f"the row covers {spec.year_from}-{spec.year_to}",
                )
            market = test_market(src)
            if market and bound_market and market not in bound_market:
                add(
                    "market",
                    spec,
                    key,
                    et,
                    f"test from {market}, catalog row named for "
                    f"{'/'.join(sorted(bound_market))}",
                )
            if market and (bound_market is None or market not in bound_market):
                pattern = key.split("|")[1]
                for other in specs:
                    if other is spec or other.manufacturer != spec.manufacturer:
                        continue
                    om = catalog_market(other.model_name, other)
                    if om and market in om and wb_match(pattern, other.model_name):
                        add(
                            "sibling",
                            spec,
                            key,
                            et,
                            f"test from {market}; {other.model_name} "
                            f"({other.year_from}-{other.year_to}) is that market's row",
                        )
            got = measured.get(key)
            if got and spec.peak_power_hp and spec.peak_power_rpm:
                wheel_hp, rpm, label = got
                rpm_off = rpm / spec.peak_power_rpm - 1.0
                ratio = wheel_hp / spec.peak_power_hp
                lo, hi = WHEEL_TO_RATED
                if abs(rpm_off) > RPM_TOLERANCE and not lo <= ratio <= hi:
                    add(
                        "engine",
                        spec,
                        key,
                        et,
                        f"{label}: peak {rpm_off:+.0%} from the rated "
                        f"{spec.peak_power_rpm} rpm and {ratio:.2f} of the rated "
                        f"{spec.peak_power_hp} hp",
                    )
    return out


def _row_id(key: str, bm) -> tuple[str, int]:
    """(model as written in BENCHMARKS, year) of a ``row_key``."""
    from validation_sweep import BENCHMARKS

    _mfr, model_lo, year = key.split("|")[:3]
    for row in BENCHMARKS:
        if row[1].lower() == model_lo and row[2] == int(year):
            return row[1], row[2]
    return model_lo, int(year)


def _load_baseline() -> dict[str, str]:
    if not BASELINE_PATH.exists():
        return {}
    data = json.loads(BASELINE_PATH.read_text(encoding="utf-8"))
    return {e["id"]: e.get("why", "") for e in data.get("accepted", [])}


def main(argv: list[str]) -> int:
    found = findings()
    if "--list" in argv:
        for fid in sorted(found):
            print(f"{fid}\n    {found[fid]['message']}")
        print(f"{len(found)} finding(s)")
    baseline = _load_baseline()
    if "--write-baseline" in argv:
        accepted = [
            {
                "id": fid,
                "message": found[fid]["message"],
                "why": baseline.get(fid, "TODO: say why this test stays on this row"),
            }
            for fid in sorted(found)
        ]
        data = {
            "about": (
                "Findings of scripts/check_benchmark_market.py that were "
                "looked at and kept: each says why the test stays scored on "
                "that catalog row. The gate fails on a finding not listed here "
                "and on a listed one that no longer fires."
            ),
            "accepted": accepted,
        }
        BASELINE_PATH.write_text(
            json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        print(f"wrote {BASELINE_PATH.relative_to(ROOT)} ({len(accepted)} accepted)")
        return 0
    new = sorted(set(found) - set(baseline))
    gone = sorted(set(baseline) - set(found))
    undocumented = sorted(
        f for f in baseline if not baseline[f] or "TODO" in baseline[f]
    )
    for fid in new:
        print(f"NEW  {fid}\n     {found[fid]['message']}")
    for fid in gone:
        print(f"GONE {fid} (remove it from the baseline)")
    for fid in undocumented:
        print(f"WHY? {fid} (the baseline entry gives no reason)")
    if new or gone or undocumented:
        print(
            f"{len(new)} new, {len(gone)} stale, {len(undocumented)} without a reason. "
            "Fix the binding or the catalog row, or baseline it with a reason "
            "(--write-baseline keeps existing reasons)."
        )
        return 1
    print(f"benchmark market/year gate: {len(found)} finding(s), all baselined")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
