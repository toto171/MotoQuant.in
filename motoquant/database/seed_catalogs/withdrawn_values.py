"""
MotoQuant — part values withdrawn by the December 2026 mod audit
================================================================

The audit's test for a value nobody has measured (``reports/mod_audit_2026_12.md``,
section 12): a value that stays inside what physics allows keeps its number
and carries the ``unsourced`` label (``value_sources.py``); a value that
physics does not allow is withdrawn. A withdrawn value is taken out of the
row's parameters, so the simulator no longer applies it, and kept in the
row's ``specifications["withdrawn"]`` with the column it came from, so that
``restore_withdrawn`` can put it back exactly.

Rules:

* ``chain_efficiency``: 21 aftermarket chains multiplied the drivetrain's
  chain efficiency by 1.01 to 1.03. The bike's own chain efficiency is 0.95
  (small and mid sport and naked bikes) or 0.97, so the gain claims that a
  new sealed chain removes a fifth to nearly all of the loss of the OEM
  sealed chain of the same pitch (x 1.03 on 0.97 gives 0.999, a lossless
  chain). The OEM chains are the same O/X-ring designs from the same makers
  (DID, RK, EK, Regina), no measured chain-swap test was found, and the one
  published bike test (a ZX-11, 120 to 118 hp) went the other way and is
  confounded. The rows keep their link count (a product value) and any
  mass change; only the power multiplier goes.
* ``battery_saving``: three batteries took off more weight than the battery
  they replace weighs on the bikes they fit: 2.2 kg on the M 1000 RR, whose
  own lithium-ion battery weighs 1,288 g; 1.85 kg for Yuasa's 3.2 kg AGM
  YTZ10S on GSX-R1000s whose batteries weigh 3.2-4.2 kg; 2.0 kg for a 6.5 kg
  Motobatt on bikes whose 20 Ah batteries weigh 6.3-7.1 kg. See
  ``battery_rows.py``, which also corrects their fitment and type.
* ``battery_range_saving``: four rows name a battery range, not a size, fit
  68 to 431 bikes each and took 2.5 to 3.5 kg off every one. Yuasa's 2023
  application guide puts batteries of 1.6 to 2.7 kg in some of those bikes
  (YTZ5S, YTZ7S, YTX7L-BS, YT7B-BS), and a battery cannot save more than the
  one it replaces weighs. ``battery_fit.py`` carries one row per stock size
  instead, with both weights printed.
"""

from __future__ import annotations

import json
from dataclasses import dataclass

WITHDRAWN_KEY = "withdrawn"
_COLUMNS = ("param_overrides", "param_deltas", "param_multipliers")


@dataclass(frozen=True)
class Withdrawal:
    """One rule: a path, the parameter column it sits in, and its rows."""

    path: str
    column: str
    parts: tuple[str, ...]
    # True when no part in the catalog may write this path in this column
    # (checked by tests/test_withdrawn_values.py), not only the rows listed.
    catalog_wide: bool
    why: str


WITHDRAWALS: dict[str, Withdrawal] = {
    "chain_efficiency": Withdrawal(
        path="drivetrain.chain_efficiency",
        column="param_multipliers",
        parts=(
            "RK-520GXW-110",
            "RK-520GXW-120",
            "DID-520VX3-120",
            "EK-520MVXZ2-120",
            "REG-EL-520-120",
            "RK-525GXW-114",
            "DID-525VX3-120",
            "RK-530GXW-110",
            "RK-530GXW-120",
            "DID-530VX3-110",
            "EK-530MVXZ2-120",
            "REG-EL-530-118",
            "CHN-DID-428",
            "CHN-RK-428",
            "CHN-EK-428",
            "CHN-SU-520",
            "CHN-AF-525",
            "CHN-RK-530",
            "EK-428-HD-DRAG-130L",
            "DID-525VX3-120L",
            "RK-530PRODR-120L",
        ),
        catalog_wide=True,
        why=(
            "a chain-efficiency gain over an OEM sealed chain of the same "
            "pitch; no measured chain-swap test (x1.03 on 0.97 is a lossless "
            "chain)"
        ),
    ),
    "battery_saving": Withdrawal(
        path="chassis.dry_mass_kg",
        column="param_deltas",
        parts=(
            "AGV-M1KRR-RESTART",
            "YUA-GSXR1K-YTZ10S",
            "BATT-MOT-5",
        ),
        catalog_wide=False,
        why=(
            "a battery saving larger than the battery it replaces allows on "
            "the bikes the row fits (seed_catalogs/battery_rows.py)"
        ),
    ),
    "battery_range_saving": Withdrawal(
        path="chassis.dry_mass_kg",
        column="param_deltas",
        parts=("SH-LFX-SPORT", "SSB-ULTRA", "AG-SMALL", "BL-EVO3"),
        catalog_wide=False,
        why=(
            "one saving for a whole battery range, larger than the stock "
            "battery of some bikes the row fits (seed_catalogs/battery_fit.py "
            "has a row per stock size)"
        ),
    ),
}


def _loads(v):
    if not v:
        return {}
    return json.loads(v) if isinstance(v, str) else dict(v)


def _dumps(d: dict):
    return json.dumps(d) if d else None


def withdraw_row(params: dict[str, dict], specs: dict, rule: str) -> bool:
    """Move the rule's value out of ``params`` into ``specs``. In place.

    ``params`` maps each parameter column to its dict. Returns True when the
    row changed. A row that no longer carries the value is left alone, so a
    second call changes nothing.
    """
    w = WITHDRAWALS[rule]
    col = params.get(w.column) or {}
    if w.path not in col:
        return False
    value = col.pop(w.path)
    params[w.column] = col
    specs.setdefault(WITHDRAWN_KEY, {})[w.path] = {
        "column": w.column,
        "value": value,
        "rule": rule,
    }
    return True


def restore_row(params: dict[str, dict], specs: dict, rule: str) -> bool:
    """Put the rule's withdrawn value back into ``params``. In place."""
    w = WITHDRAWALS[rule]
    record = (specs.get(WITHDRAWN_KEY) or {}).get(w.path)
    if not record or record.get("rule") != rule:
        return False
    params.setdefault(record["column"], {})[w.path] = record["value"]
    specs[WITHDRAWN_KEY].pop(w.path)
    if not specs[WITHDRAWN_KEY]:
        specs.pop(WITHDRAWN_KEY)
    return True


def _apply(conn, rules, *, min_id: int, dry_run: bool, fn) -> dict:
    changed, unchanged, missing = [], [], []
    for rule in rules:
        for pn in WITHDRAWALS[rule].parts:
            rows = conn.execute(
                "SELECT id, specifications, param_overrides, param_deltas, "
                "param_multipliers FROM parts WHERE part_number = ?",
                (pn,),
            ).fetchall()
            if not rows:
                missing.append(pn)
                continue
            for row_id, specs_json, *cols in rows:
                if row_id <= min_id:
                    continue
                specs = _loads(specs_json)
                params = {c: _loads(v) for c, v in zip(_COLUMNS, cols)}
                if not fn(params, specs, rule):
                    unchanged.append(pn)
                    continue
                changed.append(pn)
                if not dry_run:
                    conn.execute(
                        "UPDATE parts SET specifications=?, param_overrides=?, "
                        "param_deltas=?, param_multipliers=?, "
                        "updated_at=CURRENT_TIMESTAMP WHERE id=?",
                        (
                            _dumps(specs),
                            *(_dumps(params[c]) for c in _COLUMNS),
                            row_id,
                        ),
                    )
    if not dry_run:
        conn.commit()
    return {"changed": changed, "unchanged": unchanged, "missing": missing}


def apply_withdrawals(
    conn, rules=None, *, min_id: int = 0, dry_run: bool = False
) -> dict:
    """Withdraw the values of ``rules`` (default: every rule).

    Only rows with ``id > min_id`` are touched. Idempotent. Returns
    ``{"changed", "unchanged", "missing"}`` (part numbers). Run
    ``value_sources.apply_unsourced_marks`` afterwards: a withdrawn path is
    no longer written, so it leaves the row's unsourced list.
    """
    return _apply(
        conn,
        rules or tuple(WITHDRAWALS),
        min_id=min_id,
        dry_run=dry_run,
        fn=withdraw_row,
    )


def restore_withdrawn(
    conn, rules=None, *, min_id: int = 0, dry_run: bool = False
) -> dict:
    """Undo ``apply_withdrawals`` for ``rules``: every value goes back as it was.

    For the owner, if a withdrawal is reversed. Remove the rule from
    ``WITHDRAWALS`` too, or the next reseed withdraws it again.
    """
    return _apply(
        conn,
        rules or tuple(WITHDRAWALS),
        min_id=min_id,
        dry_run=dry_run,
        fn=restore_row,
    )
