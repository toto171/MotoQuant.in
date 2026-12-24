#!/usr/bin/env python3
"""Every catalog row's power: the maker's sourced kW, or listed as unsourced.

PS, CV and ram-air figures stored as hp turned up class after class
(``reports/rated_power_2026_12.md``). ``scripts/check_power_units.py`` only
sees a row whose comments print the maker's figure, so a row without one
passed. This gate needs no comment: each catalog row either carries its
maker's rating as its own field (``rated_power``, read in two sources, see
``motoquant/scraper/rated_power.py``) or is listed in
``tests/data/rated_power_unsourced.json`` with its class. It fails when

* ``hp-not-derived``: ``peak_power_hp`` differs from the field's kW x 1.341
  (rounded to 0.1 hp; ``spec_from_dict`` runs the simulator on the derived
  figure, so the literal beside it must say the same);
* ``rated-power-shape``: the field has no ``kw``, or ``hp`` without an
  ``hp_only`` reason, or a figure that is not positive;
* ``rated-power-reads``: fewer than two reads, or two reads naming the same
  source (the text before the first colon);
* ``unsourced-not-listed``: a row with no field that is not listed;
* ``stale-unsourced``: a listed row that now has the field, or no longer
  exists.

It prints, per class, how many rows are sourced and how many are not, so the
residual stays visible. ``tests/test_rated_power.py`` runs it in CI.

Usage::

    python scripts/check_rated_power.py                    # findings + residual
    python scripts/check_rated_power.py --write-baseline   # relist unsourced rows (keeps reasons)
"""

from __future__ import annotations

import argparse
import ast
import json
import logging
import sys
import warnings
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from motoquant.scraper.rated_power import hp_from_rated  # noqa: E402

CATALOG_GLOB = "motoquant/scraper/known_bikes*.py"
BASELINE = ROOT / "tests" / "data" / "rated_power_unsourced.json"
#: literal hp vs the derived figure (both are rounded to 0.1 hp)
HP_TOL = 0.051
DEFAULT_WHY = "not read yet"


def key_str(key: tuple[str, str, int]) -> str:
    return f"{key[0]}|{key[1]}|{key[2]}"


def catalog_entries(root: Path = ROOT) -> dict[tuple[str, str, int], dict]:
    """Each catalog dict: its literal hp, its ``rated_power`` field, where it is."""
    out: dict[tuple[str, str, int], dict] = {}
    for path in sorted(root.glob(CATALOG_GLOB)):
        src = path.read_text()
        for node in ast.walk(ast.parse(src)):
            if not isinstance(node, ast.Dict):
                continue
            keys = {
                k.value: v
                for k, v in zip(node.keys, node.values)
                if isinstance(k, ast.Constant)
            }
            if "peak_power_hp" not in keys or "model_name" not in keys:
                continue
            try:
                key = (
                    ast.literal_eval(keys["manufacturer"]),
                    ast.literal_eval(keys["model_name"]),
                    ast.literal_eval(keys["year_from"]),
                )
                hp = ast.literal_eval(keys["peak_power_hp"])
            except (KeyError, ValueError, TypeError):
                continue
            rated = keys.get("rated_power")
            out[key] = {
                "hp": None if hp is None else float(hp),
                "rated": None if rated is None else ast.literal_eval(rated),
                "file": str(path.relative_to(root)),
                "line": node.lineno,
            }
    return out


def class_tags() -> dict[tuple[str, str, int], str]:
    """The simulator's class of every catalog row (``derive_category_tag``)."""
    warnings.filterwarnings("ignore")
    logging.disable(logging.ERROR)
    from motoquant.category_profiles import derive_category_tag
    from motoquant.scraper.known_bikes import ALL_KNOWN_BIKES

    return {
        (s.manufacturer, s.model_name, s.year_from): derive_category_tag(
            manufacturer=s.manufacturer,
            model_name=s.model_name,
            displacement_cc=s.displacement_cc,
            peak_power_hp=s.peak_power_hp,
            stroke_type=s.stroke_type,
            category=s.category,
            cylinders=s.cylinders,
        )
        for s in ALL_KNOWN_BIKES
    }


def load_baseline(path: Path = BASELINE) -> dict[str, dict]:
    if not path.exists():
        return {}
    return json.loads(path.read_text())["rows"]


def _source(read: str) -> str:
    return read.split(":", 1)[0].strip().lower()


def check_rated(rated: dict, hp: float | None) -> list[tuple[str, str]]:
    """Findings for one ``rated_power`` field against its row's literal hp."""
    found = []
    kw, rhp = rated.get("kw"), rated.get("hp")
    if kw is None and (rhp is None or not rated.get("hp_only")):
        found.append(
            ("rated-power-shape", "needs 'kw', or 'hp' with an 'hp_only' reason")
        )
        return found
    figure = kw if kw is not None else rhp
    if not isinstance(figure, (int, float)) or figure <= 0:
        found.append(("rated-power-shape", f"figure {figure!r} is not positive"))
        return found
    reads = rated.get("reads") or []
    sources = [_source(r) for r in reads if isinstance(r, str) and r.strip()]
    if len(sources) < 2:
        found.append(("rated-power-reads", f"{len(sources)} read(s); two needed"))
    elif len(set(sources)) < len(sources):
        found.append(("rated-power-reads", "two reads name the same source"))
    for extra in ("note", "weak"):
        if extra in rated and not str(rated[extra] or "").strip():
            found.append(("rated-power-shape", f"{extra!r} is empty"))
    derived = hp_from_rated(rated)
    if hp is None or abs(hp - derived) > HP_TOL:
        unit = f"{kw:g} kW x 1.341" if kw is not None else f"{rhp:g} hp"
        found.append(
            (
                "hp-not-derived",
                f"peak_power_hp {hp} but {unit} = {derived:g}",
            )
        )
    return found


def scan(entries=None, tags=None, baseline=None) -> tuple[list[dict], dict]:
    """Findings, and per-class counts ``{tag: Counter(kw=, hp_only=, unsourced=)}``."""
    if entries is None:
        entries = catalog_entries()
    if tags is None:
        tags = class_tags()
    if baseline is None:
        baseline = load_baseline()
    findings: list[dict] = []
    counts: dict[str, Counter] = {}
    for key in sorted(tags, key=key_str):
        tag = tags[key]
        c = counts.setdefault(tag, Counter())
        entry = entries.get(key)
        rated = entry["rated"] if entry else None
        if rated is None:
            c["unsourced"] += 1
            if key_str(key) not in baseline:
                findings.append(
                    {
                        "bike": key,
                        "code": "unsourced-not-listed",
                        "detail": "no rated_power field and not listed as unsourced",
                    }
                )
            continue
        c["kw" if rated.get("kw") is not None else "hp_only"] += 1
        for code, detail in check_rated(rated, entry["hp"]):
            findings.append({"bike": key, "code": code, "detail": detail})
        if key_str(key) in baseline:
            findings.append(
                {
                    "bike": key,
                    "code": "stale-unsourced",
                    "detail": "has a rated_power field but is still listed",
                }
            )
    known = {key_str(k) for k in tags}
    for ks in sorted(set(baseline) - known):
        parts = ks.split("|")
        findings.append(
            {
                "bike": (parts[0], parts[1], int(parts[2])),
                "code": "stale-unsourced",
                "detail": "listed, but no catalog row has this key",
            }
        )
    return findings, counts


def residual_table(counts: dict[str, Counter]) -> str:
    lines = [
        "| Class | Rows | Sourced kW | Maker prints hp only | Unsourced |",
        "|---|---|---|---|---|",
    ]
    tot = Counter()
    for tag in sorted(counts, key=lambda t: (-counts[t]["unsourced"], t)):
        c = counts[tag]
        n = c["kw"] + c["hp_only"] + c["unsourced"]
        tot.update(c)
        lines.append(f"| {tag} | {n} | {c['kw']} | {c['hp_only']} | {c['unsourced']} |")
    n = tot["kw"] + tot["hp_only"] + tot["unsourced"]
    lines.append(f"| all | {n} | {tot['kw']} | {tot['hp_only']} | {tot['unsourced']} |")
    return "\n".join(lines)


def write_baseline(tags, entries, old: dict[str, dict]) -> dict[str, dict]:
    rows = {}
    for key in sorted(tags, key=key_str):
        entry = entries.get(key)
        if entry and entry["rated"] is not None:
            continue
        ks = key_str(key)
        rows[ks] = {
            "class": tags[key],
            "why": old.get(ks, {}).get("why", DEFAULT_WHY),
        }
    BASELINE.write_text(
        json.dumps(
            {
                "about": (
                    "Catalog rows whose power is not yet a sourced maker rating "
                    "(no rated_power field). scripts/check_rated_power.py fails on "
                    "a row that has neither; take a row off this list by giving it "
                    "the field, read in two sources (motoquant/scraper/rated_power.py)."
                ),
                "rows": rows,
            },
            indent=1,
            ensure_ascii=False,
        )
        + "\n"
    )
    return rows


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument(
        "--write-baseline",
        action="store_true",
        help="relist the unsourced rows (keeps existing reasons)",
    )
    args = ap.parse_args()
    entries = catalog_entries()
    tags = class_tags()
    if args.write_baseline:
        rows = write_baseline(tags, entries, load_baseline())
        print(f"wrote {BASELINE.relative_to(ROOT)}: {len(rows)} unsourced rows")
    findings, counts = scan(entries, tags)
    for f in findings:
        print(f"{f['code']:22} {' | '.join(map(str, f['bike']))}: {f['detail']}")
    print(residual_table(counts))
    weak = sum(
        1
        for k in tags
        if (entries.get(k) or {}).get("rated", {}) and entries[k]["rated"].get("weak")
    )
    print(
        f"{weak} of the sourced rows rest on a weak read (their 'weak' note says why)"
    )
    print(f"{len(findings)} findings")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
