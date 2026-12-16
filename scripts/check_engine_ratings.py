#!/usr/bin/env python3
"""Catalog ratings that cannot all be true, checked against each other.

A rating is four figures: peak power and its rpm, peak torque and its rpm.
They are not independent. Power is torque times engine speed, so

* the torque the engine makes at its power peak, ``P / omega_p``, cannot be
  above its peak torque (``torque-at-power-peak-above-peak-torque``);
* the power it makes at its torque peak, ``T x omega_t``, cannot be above
  its peak power (``power-at-torque-peak-above-peak-power``);
* the power peak comes after the torque peak: at the torque peak power is
  still rising (``power-rpm-not-above-torque-rpm``).

Printed figures are rounded (torque to 1 Nm, power to 1 PS, rpm to 250), so
the first two allow ``ROUND_TOL``. Three more rules:

* ``torque-fraction-below-verified``: ``P / omega_p / T`` below the lowest
  value among the rows of that engine type whose rating was read from a
  maker document (``scripts/maker_ratings.json``; those rows are held to
  their document instead). A rating whose power
  peak sits far above where its torque has fallen away usually carries a
  torque figure or an rpm from another engine (the Yamaha SR400 had 33 Nm
  at 4,000 rpm; Yamaha prints 27.4 Nm at 3,000). The band is taken from the
  documented rows, never typed in, and only once a type has
  ``MIN_VERIFIED`` of them. Its top is the physical bound above.
* ``engine-family-rpm``: two rows of one maker's engine (same cylinders and
  stroke type, bore and stroke within 0.6 mm: ``intake_review``) with the
  same power and torque (within 1 %) but a peak rpm more than 3 % apart.
  Same figures at different rpm is how the KTM 373 cc rows looked when
  four of them carried 8,000 / 6,500 rpm and KTM prints 9,000 / 7,000.
* ``overlapping-rows-conflict``: two rows of the same maker and model name
  (year and parenthesised text ignored, word order ignored) whose years
  overlap but whose ratings differ. One of them is a duplicate or carries
  another year's rating.

And for every row in ``maker_ratings.json``:

* ``differs-from-maker-document``: the catalog's power more than 1 % from
  the document's (after unit conversion), a different power rpm, torque
  more than 1 % off, or a torque rpm outside the printed figure or range.

``tests/data/engine_ratings_baseline.json`` lists the findings still open,
each with why; ``tests/test_engine_ratings.py`` fails on any other finding
and on a baseline entry that no longer fires (reports/engine_ratings_2026_12.md).

Usage::

    python scripts/check_engine_ratings.py                    # list findings
    python scripts/check_engine_ratings.py --write-baseline   # rewrite baseline
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

REGISTRY = ROOT / "scripts" / "maker_ratings.json"
BASELINE = ROOT / "tests" / "data" / "engine_ratings_baseline.json"

#: W per mechanical hp
W_PER_HP = 745.7
#: hp per unit of printed power
HP_PER = {"kW": 1.34102, "PS": 0.98632, "CV": 0.98632, "bhp": 1.0, "hp": 1.0}
#: slack on the two physical bounds for rounded printed figures
ROUND_TOL = 0.01
#: a type needs this many documented rows before its band is applied
MIN_VERIFIED = 8
#: same rating, for the family rule
FAMILY_FIGURE_TOL = 0.01
#: rpm apart, for the family rule
FAMILY_RPM_TOL = 0.03
#: a documented row drifts when power or torque is further off than this
DOC_TOL = 0.01


def omega(rpm: float) -> float:
    return rpm * 2.0 * math.pi / 60.0


def bike_key(spec) -> tuple[str, str, int]:
    return (spec.manufacturer, spec.model_name, spec.year_from)


def has_rating(spec) -> bool:
    return all(
        getattr(spec, f, None)
        for f in (
            "peak_power_hp",
            "peak_power_rpm",
            "peak_torque_nm",
            "peak_torque_rpm",
        )
    )


def torque_fraction(spec) -> float:
    """Torque at the power peak over peak torque."""
    return (
        spec.peak_power_hp * W_PER_HP / omega(spec.peak_power_rpm) / spec.peak_torque_nm
    )


def power_fraction(spec) -> float:
    """Power at the torque peak over peak power."""
    return (
        spec.peak_torque_nm
        * omega(spec.peak_torque_rpm)
        / (spec.peak_power_hp * W_PER_HP)
    )


def engine_type(spec) -> str:
    """Band group: stroke type and cylinder count (four and up together)."""
    stroke = "2T" if (getattr(spec, "stroke_type", None) or 4) == 2 else "4T"
    cyl = min(int(spec.cylinders or 0), 4)
    return f"{stroke}-{cyl}cyl"


def load_registry(path: Path = REGISTRY) -> list[dict]:
    return json.loads(path.read_text())["rows"]


def doc_hp(row: dict) -> float:
    return row["power"] * HP_PER[row["power_unit"]]


def _torque_rpm_ok(row: dict, rpm: float) -> bool:
    printed = row["torque_rpm"]
    if isinstance(printed, list):
        return printed[0] <= rpm <= printed[1]
    return rpm == printed


def doc_torque_fraction(row: dict) -> float:
    """The documented rating's torque at the power peak over peak torque
    (the lower end of a printed torque-rpm range does not enter: the
    fraction uses power rpm only)."""
    return doc_hp(row) * W_PER_HP / omega(row["power_rpm"]) / row["torque_nm"]


def bands(specs, registry) -> dict[str, tuple[float, int]]:
    """``engine type -> (lowest documented torque fraction, rows)``, for the
    types with at least ``MIN_VERIFIED`` documented rows."""
    by_key = {bike_key(s): s for s in specs}
    groups: dict[str, list[float]] = {}
    for row in registry:
        spec = by_key.get((row["manufacturer"], row["model_name"], row["year_from"]))
        if spec is None:
            continue
        groups.setdefault(engine_type(spec), []).append(doc_torque_fraction(row))
    return {t: (min(v), len(v)) for t, v in groups.items() if len(v) >= MIN_VERIFIED}


def _model_tokens(name: str) -> frozenset[str]:
    name = re.sub(r"\([^)]*\)", "", (name or "").lower())
    words = set(re.findall(r"[a-z0-9]+", name))
    return frozenset(w for w in words if not re.fullmatch(r"(19|20)\d\d", w))


def _rel(a: float, b: float) -> float:
    return abs(a - b) / max(abs(a), abs(b))


def _label(spec) -> str:
    return f"{spec.manufacturer} {spec.model_name} ({spec.year_from}-{spec.year_to})"


def _rating(spec) -> str:
    return (
        f"{spec.peak_power_hp:g} hp @ {spec.peak_power_rpm:g}, "
        f"{spec.peak_torque_nm:g} Nm @ {spec.peak_torque_rpm:g}"
    )


def scan(specs=None, registry=None) -> list[dict]:
    """Every finding: ``{"bike": (maker, model, year_from), "code", "detail"}``."""
    if specs is None:
        from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES

        specs = ALL_KNOWN_BIKES
    if registry is None:
        registry = load_registry()
    from motoquant.scraper.intake_review import _same_engine

    rated = [s for s in specs if has_rating(s)]
    band = bands(rated, registry)
    # a documented row is held to its document, not to the band
    documented = {
        (r["manufacturer"], r["model_name"], r["year_from"]) for r in registry
    }
    out: list[dict] = []

    def add(spec, code, detail):
        out.append({"bike": bike_key(spec), "code": code, "detail": detail})

    for s in rated:
        r = torque_fraction(s)
        q = power_fraction(s)
        if r > 1.0 + ROUND_TOL:
            add(
                s,
                "torque-at-power-peak-above-peak-torque",
                f"{_rating(s)}: {r * s.peak_torque_nm:.1f} Nm at the power peak, "
                f"{r:.3f} x peak torque",
            )
        if q > 1.0 + ROUND_TOL:
            add(
                s,
                "power-at-torque-peak-above-peak-power",
                f"{_rating(s)}: {q * s.peak_power_hp:.1f} hp at the torque peak, "
                f"{q:.3f} x peak power",
            )
        if s.peak_power_rpm <= s.peak_torque_rpm:
            add(s, "power-rpm-not-above-torque-rpm", _rating(s))
        lo = band.get(engine_type(s))
        if lo is not None and r < lo[0] and bike_key(s) not in documented:
            add(
                s,
                "torque-fraction-below-verified",
                f"{_rating(s)}: torque at the power peak {r:.3f} x peak torque, "
                f"below {lo[0]:.3f}, the lowest of {lo[1]} documented "
                f"{engine_type(s)} ratings",
            )

    for a, b in itertools.combinations(rated, 2):
        if a.manufacturer != b.manufacturer:
            continue
        if _same_engine(a, b) and (
            _rel(a.peak_power_hp, b.peak_power_hp) <= FAMILY_FIGURE_TOL
            and _rel(a.peak_torque_nm, b.peak_torque_nm) <= FAMILY_FIGURE_TOL
            and (
                _rel(a.peak_power_rpm, b.peak_power_rpm) > FAMILY_RPM_TOL
                or _rel(a.peak_torque_rpm, b.peak_torque_rpm) > FAMILY_RPM_TOL
            )
        ):
            for x, y in ((a, b), (b, a)):
                add(
                    x,
                    "engine-family-rpm",
                    f"{_rating(x)} vs {_label(y)} {_rating(y)}: same engine and "
                    "figures, different rpm",
                )
        if (
            _model_tokens(a.model_name) == _model_tokens(b.model_name)
            and a.year_from <= (b.year_to or b.year_from)
            and b.year_from <= (a.year_to or a.year_from)
            and (
                a.peak_power_hp,
                a.peak_power_rpm,
                a.peak_torque_nm,
                a.peak_torque_rpm,
            )
            != (
                b.peak_power_hp,
                b.peak_power_rpm,
                b.peak_torque_nm,
                b.peak_torque_rpm,
            )
        ):
            for x, y in ((a, b), (b, a)):
                add(
                    x,
                    "overlapping-rows-conflict",
                    f"{_rating(x)} vs {_label(y)} {_rating(y)}: same model, "
                    "overlapping years, different rating",
                )

    by_key = {bike_key(s): s for s in specs}
    for row in registry:
        key = (row["manufacturer"], row["model_name"], row["year_from"])
        s = by_key.get(key)
        if s is None:
            out.append(
                {
                    "bike": key,
                    "code": "differs-from-maker-document",
                    "detail": "no catalog row with this maker, model and year_from",
                }
            )
            continue
        hp = doc_hp(row)
        why = []
        if _rel(s.peak_power_hp, hp) > DOC_TOL:
            why.append(
                f"{s.peak_power_hp:g} hp vs {hp:.1f} hp ({row['power']:g} {row['power_unit']})"
            )
        if s.peak_power_rpm != row["power_rpm"]:
            why.append(f"power at {s.peak_power_rpm:g} vs {row['power_rpm']} rpm")
        if _rel(s.peak_torque_nm, row["torque_nm"]) > DOC_TOL:
            why.append(f"{s.peak_torque_nm:g} Nm vs {row['torque_nm']:g} Nm")
        if not _torque_rpm_ok(row, s.peak_torque_rpm):
            why.append(f"torque at {s.peak_torque_rpm:g} vs {row['torque_rpm']} rpm")
        if why:
            add(s, "differs-from-maker-document", f"{'; '.join(why)} ({row['source']})")
    return out


def finding_key(f: dict) -> str:
    m, model, year = f["bike"]
    return f"{m}|{model}|{year}|{f['code']}"


def load_baseline(path: Path = BASELINE) -> dict[str, str]:
    if not path.exists():
        return {}
    return {e["key"]: e["why"] for e in json.loads(path.read_text())["findings"]}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument(
        "--write-baseline",
        action="store_true",
        help="rewrite the baseline with every current finding (keeps existing reasons)",
    )
    args = ap.parse_args(argv)
    findings = scan()
    base = load_baseline()
    keys = {finding_key(f) for f in findings}
    if args.write_baseline:
        entries = []
        for f in sorted(findings, key=finding_key):
            k = finding_key(f)
            if any(e["key"] == k for e in entries):
                continue
            entries.append(
                {
                    "key": k,
                    "why": base.get(k, "Not settled by a maker document yet."),
                    "detail": f["detail"],
                }
            )
        about = (
            "Findings of scripts/check_engine_ratings.py still open, each with why. "
            "tests/test_engine_ratings.py fails on a finding not listed here and on "
            "an entry that no longer fires. Fix a row from a maker document, then "
            "remove its entry (reports/engine_ratings_2026_12.md)."
        )
        BASELINE.write_text(
            json.dumps(
                {"about": about, "findings": entries}, indent=1, ensure_ascii=False
            )
            + "\n"
        )
        print(f"wrote {len(entries)} entries to {BASELINE.relative_to(ROOT)}")
        return 0
    from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES

    for t, (lo, n) in sorted(
        bands([s for s in ALL_KNOWN_BIKES if has_rating(s)], load_registry()).items()
    ):
        print(
            f"band {t}: torque at the power peak >= {lo:.3f} x peak torque ({n} documented rows)"
        )
    new = []
    for f in sorted(findings, key=finding_key):
        k = finding_key(f)
        tag = "known" if k in base else "NEW"
        if k not in base:
            new.append(k)
        print(f"{tag:5} {k}: {f['detail']}")
    stale = sorted(set(base) - keys)
    for k in stale:
        print(f"STALE baseline entry no longer flagged: {k}")
    print(f"{len(keys)} flagged, {len(new)} new, {len(stale)} stale baseline entries")
    return 1 if new or stale else 0


if __name__ == "__main__":
    sys.exit(main())
