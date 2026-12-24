"""
MotoQuant — part values set to what the maker prints (Dec 2026)
===============================================================

Section 82 of the December 2026 mod audit (``reports/mod_audit_2026_12.md``).
Values the Duet reads found printed, read again for the audit
(``scripts/mod_evidence_2026_12.json``, "sourced_rows"):

* **Arrow's V-Strom 650 silencer**: two dealers print Arrow's figures,
  +3.50 hp and +2.35 Nm (66.0 to 69.5 hp; the 2017-2020 bike, with Arrow's
  link pipe). The row wrote +3.2 hp and +2.0 Nm.
* **Trask's turbo systems**: preset at 8 psi on pump gas (0.552 bar). The
  Assault row already wrote it, unsourced; the V-twin row wrote 7.5 psi and
  still named Indian, which Trask does not list (section 80).
* **MPS air shifters**: MPS prints how long its kill box cuts the engine,
  "the amount of time the engine stays dead between gears during a shift":
  set at 60 ms on the button kit, and 75 ms to start with on the automatic
  kit, whose box cannot go below 50 ms. The rows wrote 55 and 40 ms for the
  whole shift, which cannot be shorter than the cut, so they take the cut as
  the least the shift can last. The rest of the shift is not published, so
  the value keeps its ``unsourced`` label.
* **Yoshimura's AT2 full system for the 2021-on Hayabusa** (11211AP520) is a
  row of its own: "Max HP was boosted by almost 4% and max torque was
  enhanced by over 2%", 42.8 to 14.3 lb (``printed_weights.py``). The older
  bikes keep the row that stands for Yoshimura's other Hayabusa systems.

``scripts/patch_2026_12_24_sourced_values.py`` writes the same values to an
existing database. Idempotent.
"""

from __future__ import annotations

import json

from .chamber_makers import FX_TO_INR

SECTION = "mod audit section 82"
_HP = "engine.peak_power_hp"
_TQ = "engine.peak_torque_nm"
_BOOST = "forced_induction.target_boost_bar"
_SHIFT = "drivetrain.total_shift_time_ms"
_PARAMS = ("param_overrides", "param_deltas", "param_multipliers")

# part number -> what the row now says. "set" is (column, path, value).
SOURCED_ROWS: dict[str, dict] = {
    "AR-VS650-SLIP": {
        "set": (("param_deltas", _HP, 3.5), ("param_deltas", _TQ, 2.35)),
        "specs": {
            "power_source": (
                "Arrow's figures as two dealers print them, 66.0 to 69.5 hp and "
                "+2.35 Nm, silencer 72622AK with Arrow's link pipe, V-Strom 650 "
                f"2017-2020 ({SECTION})"
            ),
        },
    },
    "TRASK-ASSAULT-M8": {
        "set": (("param_overrides", _BOOST, 0.552),),
        "specs": {
            "boost_psi": 8.0,
            "boost_source": f"Trask prints 8 lb of boost on 91 octane ({SECTION})",
        },
    },
    "TRASK-VT-TURBO": {
        "model_name": "Trask Turbo System Harley-Davidson V-Twin",
        "notes": (
            "Trask turbo for Harley-Davidson V-twins (belt-drive OK), 8 psi on pump gas"
        ),
        "set": (("param_overrides", _BOOST, 0.552),),
        "specs": {
            "boost_psi": 8.0,
            "boost_source": f"Trask prints 8 psi on 91 octane pump gas ({SECTION})",
        },
    },
    "MPS-AS-KILL": {
        "description": (
            "MPS electric-over-air shifter with gen-2 ignition kill, set at 60 "
            "ms; push-button full-throttle shifts; universal sport-bike kit "
            "(shifter bracketry fabricated to fit)."
        ),
        "set": (("param_overrides", _SHIFT, 60),),
        "specs": {
            "engine_kill_ms": 60,
            "engine_kill_source": (
                "MPS: 'We set them at 60ms.of kill time', adjustable 10-100 ms; "
                f"the least the shift can last ({SECTION})"
            ),
        },
    },
    "MPS-AS-AUTO": {
        "description": (
            "MPS automatic air shifter: fires at a preset RPM window every "
            "gear, ~75 ms engine kill to start with; Pro Street consistency "
            "tool (no rider shift-point variance)."
        ),
        "set": (("param_overrides", _SHIFT, 75),),
        "specs": {
            "engine_kill_ms": 75,
            "engine_kill_source": (
                "MPS: 'We generally start at around 75 ms. of kill time', "
                "adjustable 50-100 ms; the least the shift can last "
                f"({SECTION})"
            ),
        },
    },
}

# New rows. "like" gives the category and the seller's terms.
ADDED_ROWS: dict[str, dict] = {
    "YOSH-11211AP520": {
        "like": "YOSH-19450BP520",
        "brand": "Yoshimura",
        "model_name": "Race AT2 Stainless Full System — Hayabusa (2021 on)",
        "price_usd": 1699.0,
        "rules": {
            "tier": "family",
            "match": {
                "manufacturers": ["Suzuki"],
                "models": [
                    "Hayabusa (2021-2024)",
                    "Hayabusa 25th Anniversary (2024)",
                ],
            },
            "description": (
                "Yoshimura AT2 stainless full exhaust 11211AP520 for the "
                "2021-on Suzuki Hayabusa"
            ),
        },
        "params": {"param_multipliers": {_HP: 1.04, _TQ: 1.02}},
        "specs": {
            "type": "full_system",
            "material": "stainless_steel",
            "added": SECTION,
            "power_source": (
                "Yoshimura prints max power up by almost 4% and max torque by "
                f"over 2%, no tune mentioned ({SECTION})"
            ),
        },
    },
}

_SHARED = (
    "category_id",
    "fitment_universal",
    "retailer",
    "availability",
    "estimated_delivery_days",
)


def _loads(v):
    if not v:
        return {}
    return json.loads(v) if isinstance(v, str) else dict(v)


def _add(conn, pn: str, dry_run: bool) -> bool:
    e = ADDED_ROWS[pn]
    like = conn.execute(
        f"SELECT {', '.join(_SHARED)} FROM parts WHERE part_number = ?", (e["like"],)
    ).fetchone()
    if like is None:
        return False
    if dry_run:
        return True
    inr = round(e["price_usd"] * FX_TO_INR["USD"], 2)
    values = {
        "part_number": pn,
        **dict(zip(_SHARED, like)),
        "brand": e["brand"],
        "model_name": e["model_name"],
        "fitment_rules": json.dumps(e["rules"]),
        "fitment_notes": e["rules"]["description"],
        "specifications": json.dumps(e["specs"]),
        **{c: json.dumps(v) for c, v in e["params"].items()},
        "price_usd": e["price_usd"],
        "price_inr": inr,
        "mrp_inr": inr,
    }
    conn.execute(
        f"INSERT INTO parts ({', '.join(values)}) "
        f"VALUES ({', '.join('?' for _ in values)})",
        tuple(values.values()),
    )
    return True


def apply_sourced_rows(conn, *, min_id: int = 0, dry_run: bool = False) -> dict:
    """Add ``ADDED_ROWS`` and write ``SOURCED_ROWS``.

    Only rows with ``id > min_id`` are touched; a row already added is left as
    it is. Idempotent. Returns ``{"added", "changed", "unchanged",
    "missing"}`` (part numbers). The ``unsourced`` label follows from the
    source marks (``value_sources.apply_unsourced_marks``).
    """
    added, changed, unchanged, missing = [], [], [], []
    for pn in ADDED_ROWS:
        if conn.execute("SELECT 1 FROM parts WHERE part_number = ?", (pn,)).fetchone():
            unchanged.append(pn)
        elif _add(conn, pn, dry_run):
            added.append(pn)
        else:
            missing.append(pn)
    for pn, e in SOURCED_ROWS.items():
        row = conn.execute(
            f"SELECT id, model_name, fitment_notes, fitment_rules, specifications, "
            f"{', '.join(_PARAMS)} FROM parts WHERE part_number = ?",
            (pn,),
        ).fetchone()
        if row is None:
            missing.append(pn)
            continue
        if row[0] <= min_id:
            continue
        name = e.get("model_name", row[1])
        notes = e.get("notes", e.get("description", row[2]))
        rules = _loads(row[3])
        new_rules = {**rules, "description": e.get("description", rules["description"])}
        specs, params = _loads(row[4]), [_loads(v) for v in row[5:]]
        new_specs = {**specs, **e["specs"]}
        new_params = [dict(p) for p in params]
        for column, path, value in e["set"]:
            col = new_params[_PARAMS.index(column)]
            if path in col and col[path] != value:
                new_specs.setdefault("values_was", {})[path] = col[path]
            col[path] = value
        if name != row[1]:
            new_specs["model_name_was"] = row[1]
        new = (name, notes, new_rules, new_specs, new_params)
        if new == (row[1], row[2], rules, specs, params):
            unchanged.append(pn)
            continue
        changed.append(pn)
        if not dry_run:
            conn.execute(
                "UPDATE parts SET model_name=?, fitment_notes=?, fitment_rules=?, "
                "specifications=?, "
                + ", ".join(f"{c}=?" for c in _PARAMS)
                + ", updated_at=CURRENT_TIMESTAMP WHERE id=?",
                (
                    name,
                    notes,
                    json.dumps(new_rules),
                    json.dumps(new_specs),
                    *(json.dumps(p) if p else None for p in new_params),
                    row[0],
                ),
            )
    if not dry_run:
        conn.commit()
    return {
        "added": added,
        "changed": changed,
        "unchanged": unchanged,
        "missing": missing,
    }
