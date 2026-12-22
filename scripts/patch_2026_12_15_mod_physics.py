#!/usr/bin/env python3
"""patch_2026_12_15_mod_physics.py -- parts whose effect had no physical path.

The December 2026 mod audit (reports/mod_audit_2026_12.md) ran every catalog
part on every bike it fits through the simulator (38,906 runs) and asked of
each: does the part change ET and trap only through its power, mass, gearing,
shift or traction change, the way the real part works? These rows did not.
Each fix below is the smallest change that gives the part its real mechanism;
no stock bike, pinned reference time or accuracy row is touched (the accuracy
sweep never fits a part).

1. STEERING DAMPERS (GPR Stabiliser EVO RE650, GPR V5 Stabiliser Racing) were
   filed under 'ecu' and set ``staging.launch_rpm``. A steering damper cannot
   set a launch rpm: on a bike with a stock two-step the "damper" moved the
   launch to 3,500-4,000 rpm and cost 0.73 s, and as an 'ecu' part it blocked
   every real ECU tune. They move to 'suspension' and keep no modifier.
2. REAR SHOCKS changing grip or CoG. The Ohlins STX multiplied tyre grip by
   1.02; the Ohlins TTX36 and nine bike-specific rear shocks lowered the CoG
   by 2 % or 5-12 mm. A same-length replacement shock changes neither the
   tyre's friction nor the ride height; their mass changes stay.
3. LOWERING PRODUCTS filed under suspension (Galfer Lowering Kit Rear, Brock's
   Lowering Linkage) lowered the CoG by 10 % and 12 % (60-70 mm) from a 30 mm
   and 25 mm rear drop. Lowering the rear axle by d lowers the CoG by about
   d x the CoG's share of the wheelbase from the front axle, about half:
   -15 mm and -12.5 mm, from each part's own drop_mm. They move to the
   'lowering_kit' category, whose own parts already sit at that ratio
   (Soupy's 4-inch links -40 mm, Brock's front strap -15 mm).
4. NITROUS KITS on the wrong model. Eleven kits added their shot as a
   naturally aspirated power gain, which scales the whole torque curve: a
   20-shot on a 15 hp commuter became +133 % torque from idle. They now use the
   simulator's nitrous model (``forced_induction.boost_type`` "n2o", the shot
   added as power, ramped in), like the six kits that already did; bottle
   masses stay. The NX Dual-Stage 60 HP kit ran 60 hp per stage x 2 stages =
   120 hp; its own spec says a 60 hp shot, so 30 hp per stage.
5. QUICKSHIFTERS as deltas. Eight quickshifters subtracted 30-60 ms from the
   stock shift time; the other eleven set an absolute shift time (the 2026-08
   convention). The five bike-specific ones were written as 110 ms - their
   stated shift_time_ms; they now set that stated figure (50-55 ms). The three
   regional ones (no stated time) keep the catalog's result: 100 ms stock
   minus their delta. The quickshifter flag is added where it was missing.
6. FUEL HARDWARE adding power. Two pumps, three bike-specific pumps/rails, a
   surge tank and three injector sets added 1-5 hp or 3-4 %. Injector makers
   and Ford Performance say larger injectors alone add no power (FIVE-O
   Motorsport FAQ; Ford Performance EFI Tech Tips, both read twice); Ford
   rates pumps by the horsepower they can SUPPORT. A pump, rail or surge tank
   raises the fuel the system can deliver, not what the stock map asks for.
   Their power figures are removed; masses stay.

Fuel controllers (Bazzaz, HealTech iFlash, AEM Infinity) are left as they are:
they now share the engine-map slot with ECU flashes and piggybacks
(roi._EXCLUSIVE_CATEGORY_ALIASES), so their gains cannot stack.

The seed sources carry the same values (seed-source fold rule):
tests/test_mod_physics_2026_12.py checks a fresh seed against ``FIXES``.

Idempotent: a second run changes nothing. Chain position: last.

Usage:
    MOTOQUANT_DB=<db> python scripts/patch_2026_12_15_mod_physics.py [--dry-run]
"""

from __future__ import annotations

import json
import os
import sqlite3
import sys

_FI = "forced_induction"
_SHIFT = "drivetrain.total_shift_time_ms"
_QS = "drivetrain.quickshifter"
_COG = "chassis.cog_height_mm"
_HP = "engine.peak_power_hp"

_PARAMS = ("param_overrides", "param_deltas", "param_multipliers")


def _nitrous(shot_hp: float, stages: int = 1) -> dict:
    return {
        f"{_FI}.boost_type": "n2o",
        f"{_FI}.n2o_hp_per_stage": float(shot_hp),
        f"{_FI}.n2o_stages": int(stages),
    }


# part_number -> the fix. "drop": param paths to remove from each param dict;
# "set": paths to write; "category": the category to file the part under.
FIXES: dict[str, dict] = {
    # 1. steering dampers
    "GPR-STV-RE650": {
        "drop": {"param_overrides": ["staging.launch_rpm"]},
        "category": "suspension",
    },
    "GPR-V5-RACE": {
        "drop": {"param_overrides": ["staging.launch_rpm"]},
        "category": "suspension",
    },
    # 2. shocks: no grip or CoG change
    "OHL-STX-SHOCK": {"drop": {"param_multipliers": ["tires.mu_peak"]}},
    "OL-TTX36-R": {"drop": {"param_multipliers": [_COG]}},
    **{
        pn: {"drop": {"param_deltas": [_COG]}}
        for pn in (
            "YSS-R15V4-REAR",
            "KYB-NS200-REAR",
            "SHW-RE650-REAR",
            "OHL-R1-REAR",
            "KTH-HAYABUSA-REAR",
            "YSS-APACHE310-REAR",
            "KYB-GSXR1K-REAR",
            "AND-PANIV4R-REAR",
            "SHW-ZX10R-REAR",
        )
    },
    # 3. lowering products: CoG drop = half the stated rear drop
    "GF-LOWER-KIT": {
        "drop": {"param_multipliers": [_COG]},
        "set": {"param_deltas": {_COG: -15.0}},
        "category": "lowering_kit",
    },
    "BR-LOWER-LINK": {
        "drop": {"param_multipliers": [_COG]},
        "set": {"param_deltas": {_COG: -12.5}},
        "category": "lowering_kit",
    },
    # 4. nitrous on the nitrous model (shot = the kit's own shot_hp)
    **{
        pn: {
            "drop": {"param_deltas": [_HP]},
            "set": {"param_overrides": _nitrous(shot)},
        }
        for pn, shot in (
            ("NOS-WET-20-COMMUTER", 20),
            ("NOS-WET-40-MID", 40),
            ("NOS-WET-60-LITRE", 60),
            ("ZEX-DRY-30-SPORT", 30),
            # ("HOLLEY-SNIPER-75-GSXR", 75) removed in mod audit section 68
            # ("NX-WET-50-R1", 50) removed in mod audit section 69
            # ("SCHNITZ-NX-50-INDIA", 50) removed in mod audit section 69
            # ("NX-60022P", 25) removed in mod audit section 74
            ("NX-62110-2.5P", 30),
            ("DT-HD-EFI-1B", 40),
            ("DT-HD-EFI-2B", 50),
        )
    },
    # "NX-DUAL-60" (30 hp x 2 stages) removed in mod audit section 74
    # 5. quickshifters: absolute shift time
    **{
        pn: {
            "drop": {"param_deltas": [_SHIFT]},
            "set": {"param_overrides": {_QS: True, _SHIFT: float(ms)}},
        }
        for pn, ms in (
            ("HT-IQSE-IN", 60),  # 100 - 40
            ("TL-INT-SEA", 65),  # 100 - 35
            ("DJ-QEM-ENTRY", 70),  # 100 - 30
            ("TRG-R1-QS", 50),  # stated shift_time_ms
            ("HT-IO-HAYABUSA-QS", 55),
            ("SPE-GSXR1K-QS", 52),
            ("NSF-PANIV4R-QS", 54),
            ("TRG-M1KRR-QS", 51),
        )
    },
    # 6. fuel hardware: no power of its own
    **{
        pn: {"drop": {"param_deltas": [_HP]}}
        for pn in (
            "BSH-FP-HF",
            "ID-1000X",
            "WAL-450-PUMP",
            "RAD-SURGE-TANK",
            "BSH-R1-PUMP",
            "ARO-GSXR1K-RAIL",
            "BSH-PANIV4R-PUMP",
        )
    },
    "ID-ID725-x4": {"drop": {"param_multipliers": [_HP]}},
    "ID-ID1050X-TURBO": {"drop": {"param_multipliers": [_HP]}},
}


def fixed_params(
    part_number: str, params: dict[str, dict | None]
) -> dict[str, dict | None]:
    """The three param dicts of a part after its fix (None for an empty one).

    ``params`` maps 'param_overrides' / 'param_deltas' / 'param_multipliers'
    to the part's dict (or None). Used on database rows and seed entries alike.
    """
    fix = FIXES[part_number]
    out: dict[str, dict | None] = {}
    for key in _PARAMS:
        d = dict(params.get(key) or {})
        for path in fix.get("drop", {}).get(key, ()):
            d.pop(path, None)
        d.update(fix.get("set", {}).get(key, {}))
        out[key] = d or None
    return out


def _loads(v):
    if not v:
        return None
    return json.loads(v) if isinstance(v, str) else v


def apply(db_path: str, dry_run: bool = False, verbose: bool = False) -> dict:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cat_id = {
        r["name"]: r["id"]
        for r in conn.execute("SELECT id, name FROM parts_categories")
    }
    changed, unchanged, missing = [], [], []
    for pn, fix in FIXES.items():
        row = conn.execute(
            "SELECT p.*, pc.name AS category_name FROM parts p "
            "JOIN parts_categories pc ON pc.id = p.category_id WHERE p.part_number = ?",
            (pn,),
        ).fetchone()
        if row is None:
            missing.append(pn)
            continue
        before = {k: _loads(row[k]) for k in _PARAMS}
        after = fixed_params(pn, before)
        new_cat = fix.get("category") or row["category_name"]
        if after == before and new_cat == row["category_name"]:
            unchanged.append(pn)
            continue
        changed.append(pn)
        if verbose:
            print(f"  FIX  {pn} ({row['brand']} {row['model_name']})")
            for k in _PARAMS:
                if after[k] != before[k]:
                    print(f"       {k}: {before[k]} -> {after[k]}")
            if new_cat != row["category_name"]:
                print(f"       category: {row['category_name']} -> {new_cat}")
        if not dry_run:
            conn.execute(
                "UPDATE parts SET param_overrides=?, param_deltas=?, "
                "param_multipliers=?, category_id=?, updated_at=CURRENT_TIMESTAMP "
                "WHERE id=?",
                (
                    *(json.dumps(after[k]) if after[k] else None for k in _PARAMS),
                    cat_id[new_cat],
                    row["id"],
                ),
            )
    if not dry_run:
        conn.commit()
    conn.close()
    return {
        "changed": len(changed),
        "unchanged": len(unchanged),
        "missing": missing,
        "expected": len(FIXES),
    }


if __name__ == "__main__":
    db = os.environ.get("MOTOQUANT_DB", "motoquant.db")
    dry = "--dry-run" in sys.argv
    print(f"mod physics patch on {db}{' (dry run)' if dry else ''}:")
    print(f"  {apply(db, dry_run=dry, verbose=True)}")
