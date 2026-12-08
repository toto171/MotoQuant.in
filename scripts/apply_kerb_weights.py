"""Put sourced kerb weights into the curated spec dicts.

Reads one of the kerb-weight lists (``scripts/measured_kerb_weights.json`` or
``scripts/published_kerb_weights.json``) and, for every row, finds the spec
dict in ``motoquant/scraper/known_bikes*.py`` with the same manufacturer,
model_name and year_from, and replaces its ``"dry_mass_kg"`` line (and the
comment lines that continue it) with a comment naming the source and a
``"wet_mass_kg"`` line carrying the row's ``kerb_kg``.

The importer builds a bike with no dry figure from the kerb weight alone
(``spec_to_bike_config``), so the simulated bike then weighs what the source
says, instead of a claimed dry weight plus a generic fluid allowance.

Usage::

    python scripts/apply_kerb_weights.py scripts/published_kerb_weights.json
    python scripts/apply_kerb_weights.py --check scripts/published_kerb_weights.json

``--check`` changes nothing and fails if a row is not yet applied.
"""

from __future__ import annotations

import argparse
import ast
import json
import sys
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC_FILES = sorted((ROOT / "motoquant" / "scraper").glob("known_bikes*.py"))


def _const(node: ast.AST):
    return node.value if isinstance(node, ast.Constant) else None


def find_entry(key: tuple[str, str, int]) -> tuple[Path, int, int]:
    """Return (file, first line, last line) of the spec dict for ``key``."""
    hits = []
    for path in SPEC_FILES:
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if not isinstance(node, ast.Dict):
                continue
            fields = {
                _const(k): _const(v)
                for k, v in zip(node.keys, node.values)
                if k is not None
                and _const(k) in ("manufacturer", "model_name", "year_from")
            }
            if (
                fields.get("manufacturer"),
                fields.get("model_name"),
                fields.get("year_from"),
            ) == key:
                hits.append((path, node.lineno, node.end_lineno))
    if len(hits) != 1:
        raise SystemExit(f"{key}: {len(hits)} spec dicts match, expected 1")
    return hits[0]


def comment_lines(text: str, indent: str) -> list[str]:
    width = 79 - len(indent) - 2
    return [f"{indent}# {line}" for line in textwrap.wrap(text, width)]


def apply_row(row: dict, comment: str, check: bool) -> bool:
    key = (row["manufacturer"], row["model"], row["year_from"])
    path, first, last = find_entry(key)
    lines = path.read_text(encoding="utf-8").split("\n")
    block = lines[first - 1 : last]
    wet = [i for i, ln in enumerate(block) if ln.strip().startswith('"wet_mass_kg"')]
    dry = [i for i, ln in enumerate(block) if ln.strip().startswith('"dry_mass_kg"')]
    if wet and not dry:
        value = float(block[wet[0]].split(":", 1)[1].split(",")[0])
        if value != row["kerb_kg"]:
            raise SystemExit(f"{key}: carries wet {value}, row says {row['kerb_kg']}")
        return False  # already applied
    if check:
        raise SystemExit(f"{key}: not applied")
    if len(dry) != 1 or wet:
        raise SystemExit(f"{key}: expected one dry_mass_kg and no wet_mass_kg line")
    i = dry[0]
    end = i + 1
    # Comment-only lines right after the dry line continue its inline comment.
    while end < len(block) and block[end].strip().startswith("#"):
        end += 1
    indent = block[i][: len(block[i]) - len(block[i].lstrip())]
    new = comment_lines(comment, indent) + [f'{indent}"wet_mass_kg": {row["kerb_kg"]},']
    block[i:end] = new
    lines[first - 1 : last] = block
    path.write_text("\n".join(lines), encoding="utf-8")
    return True


def measured_comment(row: dict) -> str:
    note = f" {row['note']}" if row.get("note") else ""
    return (
        f"Measured kerb weight: Sport Rider put its {row['printed']} test bike "
        f"(issue {row['issue']}) on a scale with a full tank, {row['wet_lb']:g} lb."
        f"{note} Replaces the {row['replaced_dry_kg']:g} kg this entry stored as "
        "dry mass. scripts/measured_kerb_weights.json."
    )


def published_comment(row: dict) -> str:
    fill = ""
    if row.get("added_fuel_kg"):
        fill = (
            f" plus {row['added_fuel_kg']:g} kg of fuel to fill the "
            f"{row['tank_l']:g} L tank"
        )
    return (
        f'Kerb weight: {row["source"]} prints "{row["quote"]}"{fill}. '
        f"Replaces the {row['replaced_dry_kg']:g} kg this entry stored as dry "
        "mass. scripts/published_kerb_weights.json."
    )


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("table", type=Path)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args(argv)
    doc = json.loads(args.table.read_text(encoding="utf-8"))
    published = "published" in args.table.name
    changed = 0
    for row in doc["rows"]:
        comment = published_comment(row) if published else measured_comment(row)
        changed += apply_row(row, comment, args.check)
    print(f"{args.table.name}: {len(doc['rows'])} rows, {changed} applied now")
    return 0


if __name__ == "__main__":
    sys.exit(main())
