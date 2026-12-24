"""The maker's rated power, recorded with its sources, and the hp derived from it.

A catalog row can carry its maker's power rating as its own field::

    "rated_power": {
        "kw": 118.0,
        "reads": [
            "BMW Motorrad UK technical data: '118 kW (160 hp) at 6,750 rpm'",
            "Motorrad & Reisen 2022-2023: '160 PS (118 kW) bei 6.750'",
        ],
    },

``kw`` is the figure the maker states in kW (the static figure where a
maker also prints one with ram air: the simulator adds ram air itself).
``reads`` are two or more independent sources that print it, each as
"source: quoted figure". ``spec_from_dict`` derives ``peak_power_hp`` from
``kw`` (``hp_from_rated``), so the simulator runs on the converted kW and
never on a PS or CV figure. The literal ``peak_power_hp`` beside it must
equal the derived value (``scripts/check_rated_power.py``).

A maker that prints no kW figure at all (Harley-Davidson and Indian quote
SAE hp for the US) is recorded with ``"hp"`` instead of ``"kw"`` and a
``"hp_only"`` reason naming what was looked for.

``"note"`` says which version of the bike the figure is, where the makers'
ratings differ by market or by a year inside the row (a row is split when
they differ by more than 2 %). ``"weak"`` says why a rating is not
maker-sourced (a database, a magazine or the Dutch vehicle register is the
best read found); ``scripts/check_rated_power.py`` counts those rows apart.

A row without the field is listed, with its class, in
``tests/data/rated_power_unsourced.json``. CI fails on a row that is in
neither place, so a new row needs a sourced rating or an explicit entry
there (``reports/rated_power_2026_12.md``).
"""

from __future__ import annotations

from typing import Any

#: hp per kW, as every catalog conversion since December 2026 used it.
HP_PER_KW = 1.341
#: the derived hp is rounded to this many decimals (the catalog's 0.1 hp)
HP_DECIMALS = 1


def hp_from_rated(rated: dict[str, Any]) -> float:
    """``peak_power_hp`` for a ``rated_power`` field."""
    if rated.get("kw") is not None:
        return round(float(rated["kw"]) * HP_PER_KW, HP_DECIMALS)
    if rated.get("hp") is not None:
        return float(rated["hp"])
    raise ValueError("rated_power needs 'kw' (or 'hp' with 'hp_only')")
