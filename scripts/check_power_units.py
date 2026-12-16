#!/usr/bin/env python3
"""Catalog bikes whose rated power is a metric (PS/CV) figure stored as hp.

European, Japanese and Indian makers print power in kW and PS (or CV, or a
"hp" that is really PS: BMW's "100 kW (136 hp)", Ducati's "158.9 kW (216
hp)"). Copied into ``peak_power_hp`` without conversion it overstates power
by 1.4 %, always in the same direction. A range check cannot see it.

The curated catalog records the maker's figure in the comments next to each
entry. This scan reads those comments and flags an entry when its
``peak_power_hp`` equals

* a PS or CV figure printed in its comments, or
* a kW figure printed in its comments times 1.36 (PS), and not times 1.341
  (hp); below about 8 kW the two cannot be told apart.

``KNOWN`` lists the entries still flagged whose correct figure is not
settled by documents. ``tests/test_power_units.py`` fails on any other
finding, so a new metric figure entered as hp fails CI
(``reports/platform_errors_2026_12.md`` section 10).

Usage::

    python scripts/check_power_units.py            # list findings
"""

from __future__ import annotations

import ast
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG_GLOB = "motoquant/scraper/known_bikes*.py"

PS_PER_KW = 1.35962
HP_PER_KW = 1.34102
#: hp equal to a printed PS figure (to 0.005), or within KW_TOL of kW x 1.36
#: and not of kW x 1.341.
MATCH_TOL = 0.005
KW_TOL = 0.15
#: comment lines read above an entry, at most (and never past the previous one)
LOOKBACK_LINES = 25

_PS = re.compile(r"(?<![\w.])(\d+(?:[.,]\d+)?)\s*(?:PS|CV)\b(?!\.com)")
_KW = re.compile(r"(?<![\w.])(\d+(?:[.,]\d+)?)\s*kW\b")

#: Still flagged, figure not settled by documents:
#: (manufacturer, model_name, year_from) -> why.
KNOWN: dict[tuple[str, str, int], str] = {
    ("Suzuki", "GSX1400 (2001-2008)", 2001): (
        "106 PS is the European figure (78 kW); Suzuki's Japanese archive "
        "prints 74 kW (100 PS). Market not settled."
    ),
    ("Norton", "V4SV", 2022): (
        "Norton is quoted at 185 hp/bhp (bikesales, Bennetts); Motorrad & "
        "Reisen prints 185 PS (135 kW) and moto-data 136 kW. No Norton kW "
        "figure read; hp or PS not settled."
    ),
    ("TVS", "Apache RTR 180", 2009): "17.55 not traced to a TVS sheet.",
    ("Hero", "Mavrick 440", 2024): "Hero prints 27 bhp and 20 kW; not settled.",
    ("Honda", "CL250", 2023): (
        "19.5 kW is not Honda's: the Japanese release prints 18 kW (24 PS) at "
        "8,500 rpm; the European figure is unread."
    ),
    ("Yamaha", "MT-15 V1", 2019): (
        "13.5 kW is the 2020 BS6 figure; Yamaha India's 2019 launch prints "
        "14.2 kW (19.3 PS). Which one the tests drove is the SE Asian lane's."
    ),
    ("Bajaj", "Pulsar 125 Neon", 2019): "Bajaj prints 11.8 PS; 8.8 kW unread.",
}


def _figures(pattern: re.Pattern, text: str) -> list[float]:
    return [float(x.replace(",", ".")) for x in pattern.findall(text)]


def scan(root: Path = ROOT) -> list[dict]:
    """Every catalog entry whose power looks like a metric figure as hp."""
    out = []
    for path in sorted(root.glob(CATALOG_GLOB)):
        src = path.read_text()
        lines = src.split("\n")
        dicts = []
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
            dicts.append((node, keys))
        dicts.sort(key=lambda d: d[0].lineno)
        prev_end = 0
        for node, keys in dicts:
            try:
                hp = float(ast.literal_eval(keys["peak_power_hp"]))
                name = (
                    ast.literal_eval(keys["manufacturer"]),
                    ast.literal_eval(keys["model_name"]),
                    ast.literal_eval(keys["year_from"]),
                )
            except (KeyError, ValueError, TypeError):
                prev_end = node.end_lineno
                continue
            lo = max(prev_end, node.lineno - 1 - LOOKBACK_LINES)
            comments = "\n".join(
                line.split("#", 1)[1]
                for line in lines[lo : node.end_lineno]
                if "#" in line
            )
            prev_end = node.end_lineno
            reasons = []
            for ps in _figures(_PS, comments):
                if abs(ps - hp) < MATCH_TOL:
                    reasons.append(f"{hp:g} hp is the {ps:g} PS figure")
            for kw in _figures(_KW, comments):
                if (
                    abs(kw * PS_PER_KW - hp) < KW_TOL
                    and abs(kw * HP_PER_KW - hp) > KW_TOL
                ):
                    reasons.append(f"{hp:g} hp is {kw:g} kW x 1.36 (PS), not x 1.341")
            if reasons:
                out.append(
                    {
                        "bike": name,
                        "file": str(path.relative_to(root)),
                        "line": node.lineno,
                        "hp": hp,
                        "reasons": sorted(set(reasons)),
                    }
                )
    return out


def main() -> int:
    findings = scan()
    new = [f for f in findings if f["bike"] not in KNOWN]
    for f in findings:
        tag = "known" if f["bike"] in KNOWN else "NEW"
        print(
            f"{tag:5} {f['file']}:{f['line']} {' | '.join(map(str, f['bike']))}: {'; '.join(f['reasons'])}"
        )
    stale = set(KNOWN) - {f["bike"] for f in findings}
    for bike in sorted(stale):
        print(f"STALE KNOWN entry no longer flagged: {bike}")
    print(f"{len(findings)} flagged, {len(new)} new, {len(stale)} stale known entries")
    return 1 if new or stale else 0


if __name__ == "__main__":
    sys.exit(main())
