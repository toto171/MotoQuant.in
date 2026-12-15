#!/usr/bin/env python3
"""Market and model-year gate: is each measured test scored on the bike it timed?

A catalog row is one market's bike of one model-year range. A road test
times one machine: the version sold where the magazine works, of the year it
was built. When the two differ in rating, weight or gearing, the residual is
the mismatch, not the simulator (the Indian MT-15 V2 scored on Indonesian
tests ran 1.0 s slow until 2026-12-15; the 2017-2026 Bonneville T100 carried
the 2021 Euro 5 rating while its only test is a 2018 bike, 1.0 s quick).

Every test the headline sweep scores (``phys_weighted_sweep.tests_for`` over
``ALL_KNOWN_BIKES``) is checked three ways:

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

    def add(rule, spec, key, et, message):
        test = f"{key} @ {float(et):.2f}"
        out[f"{rule}: {test} on {_bike_key(spec)}"] = {
            "rule": rule,
            "bike": _bike_key(spec),
            "test": test,
            "message": message,
        }

    for spec in specs:
        rec = {
            "manufacturer": spec.manufacturer,
            "model": spec.model_name,
            "year_from": spec.year_from,
            "year_to": spec.year_to,
        }
        bound_market = catalog_market(spec.model_name, spec)
        for et, _trap, src, _w, key in tests_for(rec, bm, HEADLINE_RULES):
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
