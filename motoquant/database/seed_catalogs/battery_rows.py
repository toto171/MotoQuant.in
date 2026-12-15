"""
MotoQuant — three battery rows fixed from published battery data (Dec 2026)
=========================================================================

A battery cannot take off more weight than the battery it replaces weighs.
The December 2026 mod audit (``reports/mod_audit_2026_12.md``, section 12)
found three rows whose weight saving breaks that bound on the bikes they are
sold for. Each figure below was read twice (``scripts/mod_evidence_2026_12.json``,
"bounds").

* **Antigravity RE-START "BMW M1000RR"** took 2.2 kg off. The M 1000 RR's
  own battery is BMW's M Lightweight Battery (lithium-ion, 12 V / 5 Ah),
  which weighs 1,288 g. The row now fits only the M 1000 RR entries it is
  named for (it also reached the S 1000 RR, HP4 Race and M 1000 XR), and the
  saving is withdrawn (``withdrawn_values``, rule ``battery_saving``): the
  replacement battery's weight is not published, so no figure goes in.
* **Yuasa YTZ10S "lithium"** on the GSX-R1000 took 1.85 kg off. Yuasa's
  YTZ10S is an AGM battery of 3.2 kg, and Yuasa lists the YTX12-BS (9.2 lb)
  for the 2001-04 GSX-R1000, the YT12A-BS (7.7 lb) for 2005-16 and the
  YTZ10S itself for 2017-20: it saves 1.0, 0.3 or 0 kg. The row is named
  and typed as the AGM battery it is, and the saving is withdrawn.
* **Motobatt MBTX20UHD** (AGM, 6.5 kg) took 2.0 kg off every bike from
  300 cc. It replaces the 20 Ah batteries (YTX20L-BS, YTX20HL-BS, GYZ20HL
  and their YTX20 / YB16 forerunners); the catalog bikes Yuasa lists with
  those are the Harley-Davidson Softails of 1991-2022, the V-Rod of
  2007-17, and Indian's Chief Dark Horse (2016-22) and Challenger (2020-22).
  It now fits those, and on them it weighs about what it replaces (YTX20L-BS
  13.9 lb, YTX20HL-BS 15.1 lb, GYZ20HL 15.7 lb), so the saving is withdrawn.

``models`` in a family rule is the exact catalog model name
(``parts/compatibility.py``).
"""

from __future__ import annotations

import json

# part_number -> the family rule the row fits by
BATTERY_FITMENT: dict[str, dict] = {
    "AGV-M1KRR-RESTART": {
        "tier": "family",
        "match": {
            "manufacturers": ["BMW"],
            "models": ["M1000RR (2021-2024)", "M 1000 RR (2025)"],
        },
        "description": "Antigravity RE-START for the BMW M 1000 RR",
    },
    "BATT-MOT-5": {
        "tier": "family",
        "match": {
            "manufacturers": ["Harley-Davidson", "Indian"],
            "models": [
                "Fat Bob 114 (2018-2026)",
                "Street Bob 114 (2021-2026)",
                "Low Rider S 117 (2022-2026)",
                "Low Rider ST (2022-2026)",
                "V-Rod Muscle (2009-2017)",
                "Chief Dark Horse (2022-2026)",
                "Challenger (2020-2026)",
            ],
        },
        "description": (
            "Motobatt MBTX20UHD for bikes that carry a 20 Ah battery "
            "(YTX20L-BS / YTX20HL-BS / GYZ20HL): Harley-Davidson Softail "
            "1991-2022, V-Rod 2007-17, Indian Chief Dark Horse 2016-22, "
            "Challenger 2020-22"
        ),
    },
}

# part_number -> (model_name, specifications updates)
BATTERY_IDENTITY: dict[str, tuple[str, dict]] = {
    "YUA-GSXR1K-YTZ10S": (
        "Yuasa YTZ10S AGM Battery Suzuki GSX-R1000 (999cc)",
        {"type": "agm", "weight_kg": 3.2},
    ),
    "BATT-MOT-5": (
        "MBTX20UHD",
        {"technology": "agm", "weight_kg": 6.5},
    ),
}


def _loads(v):
    if not v:
        return {}
    return json.loads(v) if isinstance(v, str) else dict(v)


def apply_battery_rows(conn, *, min_id: int = 0, dry_run: bool = False) -> dict:
    """Set the fitment, name and battery type of the rows above.

    Only rows with ``id > min_id`` are touched. Idempotent. Returns
    ``{"changed", "unchanged", "missing"}`` (part numbers). The weight
    savings are withdrawn by ``withdrawn_values.apply_withdrawals``.
    """
    changed, unchanged, missing = [], [], []
    for pn in sorted(set(BATTERY_FITMENT) | set(BATTERY_IDENTITY)):
        rows = conn.execute(
            "SELECT id, model_name, specifications, fitment_rules FROM parts "
            "WHERE part_number = ?",
            (pn,),
        ).fetchall()
        if not rows:
            missing.append(pn)
            continue
        for row_id, name, specs_json, rules_json in rows:
            if row_id <= min_id:
                continue
            specs = _loads(specs_json)
            rules = _loads(rules_json)
            new_name, new_specs, new_rules = name, dict(specs), rules
            if pn in BATTERY_FITMENT:
                new_rules = json.loads(json.dumps(BATTERY_FITMENT[pn]))
            if pn in BATTERY_IDENTITY:
                new_name, updates = BATTERY_IDENTITY[pn]
                new_specs.update(updates)
            if (new_name, new_specs, new_rules) == (name, specs, rules):
                unchanged.append(pn)
                continue
            changed.append(pn)
            if not dry_run:
                conn.execute(
                    "UPDATE parts SET model_name=?, specifications=?, "
                    "fitment_rules=?, updated_at=CURRENT_TIMESTAMP WHERE id=?",
                    (
                        new_name,
                        json.dumps(new_specs) if new_specs else None,
                        json.dumps(new_rules),
                        row_id,
                    ),
                )
    if not dry_run:
        conn.commit()
    return {"changed": changed, "unchanged": unchanged, "missing": missing}
