"""
MotoQuant — exhaust power and mass from the maker's own dyno table (Dec 2026)
=============================================================================

Akrapovič publishes, for each exhaust it sells, a dyno table measured on its
own dyno: the stock bike's maximum power, the bike's maximum power with the
system, the largest gain anywhere on the curve, and the weights of the stock
and the Akrapovič system. Dealer pages reprint the table (akrapovic.com
refuses automated reads), so ``url`` points at the dealer page each figure
was read from. Every figure was read twice, the second time by a reader that
had only the url (``scripts/mod_evidence_2026_12.json`` holds both reads and
the quotes; ``tests/test_maker_dyno_exhausts.py`` ties the two together).

How a table becomes a part
--------------------------
* Power: the simulator scales the bike's whole torque curve by one factor for
  a naturally aspirated power part, so the part carries the ratio of the two
  printed maxima, ``system_kw / stock_kw``, as a multiplier on
  ``engine.peak_power_hp`` (and the same factor on the display-only
  ``engine.peak_torque_nm``). The "max gain" column is not used: it is the
  gain at the single rpm where it is largest (often mid-range: +11.9 kW at
  8,100 rpm on the Fireblade, whose peak-to-peak gain is +9.0 kW), so as a
  whole-curve factor it would overstate. The Ducati Performance page prints
  "Max. power +3 %" instead of kW; that percentage is used as printed.
* Mass: the printed weight change of the system against the stock exhaust,
  as a ``chassis.dry_mass_kg`` delta.
* One product per catalog part: Akrapovič sells one system per generation,
  and the table used is the current titanium product of the type the row
  names (``fits`` says which). Where a second generation's table was read it
  is recorded in the evidence file, not averaged in. Rows whose family rule
  reached other generations (every Hayabusa, every CBR1000RR) fit only the
  model years the maker lists (``MAKER_FITMENT``).

``remap`` records what the page says about the ECU: four systems are measured
with a remap the maker calls mandatory or ships with the kit, so their figure
is exhaust plus map (see reports/mod_audit_2026_12.md, part 2).

Catalog Akrapovič rows with no table here (no product found, or no figures
published) keep their values and are listed as unsourced in the report.
"""

from __future__ import annotations

import json

_HP = "engine.peak_power_hp"
_TQ = "engine.peak_torque_nm"
_MASS = "chassis.dry_mass_kg"
_PARAMS = ("param_overrides", "param_deltas", "param_multipliers")

_2WH = "https://2wheelshero.com/products/"

# part_number -> Akrapovič's table for the product the row stands for.
MAKER_DYNO: dict[str, dict] = {
    "AK-HAYA-FS-TI": {
        "code": "S-S13R1-APLT",
        "fits": "Suzuki GSX-1300R Hayabusa (2025 – )",
        "stock_kw": 136.2,
        "system_kw": 142.0,
        "system_weight_kg": 6.49,
        "weight_change_kg": -14.0,
        "remap": None,
        "url": _2WH + "akrapovic-s-s13r1-aplt-suzuki-gsx-1300r-hayabusa-2025-"
        "exhaust-system-racing-line-titanium",
    },
    "AK-HAYA-SLIP": {
        "code": "S-S13SO4-HRAATBL",
        "fits": "Suzuki GSX1300R Hayabusa (2024 – )",
        "stock_kw": 136.2,
        "system_kw": 137.1,
        "system_weight_kg": 8.39,
        "weight_change_kg": -3.9,
        "remap": "no remapping needed",
        "url": _2WH + "akrapovic-s-s13so4-hraatbl-suzuki-gsx1300r-hayabusa-2024-"
        "slip-on-exhaust-titanium",
    },
    "AK-PANIGALE-FS": {
        "code": "96480761B",
        "fits": "Ducati Panigale 1299 (data for the 1299 only)",
        "max_power_gain_pct": 3.0,
        "system_weight_kg": 4.5,
        "weight_change_kg": -1.7,
        "remap": "up-map key with a dedicated map included",
        "url": "https://ducatiparts-online.com/ducati-performance-panigale-1299-"
        "959-akrapovic-evolution-complete-exhaust-system-titanium-96480761b.html",
    },
    "AK-CBR1K-FULL": {
        "code": "S-H10E3-APLT",
        "fits": "Honda CBR1000RR-R Fireblade / SP (2023 – )",
        "stock_kw": 143.8,
        "system_kw": 152.8,
        "system_weight_kg": 5.04,
        "weight_change_kg": -2.8,
        "remap": "ECU remapping is mandatory",
        "url": _2WH + "akrapovic-s-h10e3-aplt-honda-cbr1000rr-r-fireblade-sp-2023-"
        "full-exhaust-system-evolution-line-titanium",
    },
    "AK-RSV4-FULL": {
        "code": "S-A10E9-RC",
        "fits": "Aprilia RSV4 / RSV4 Factory 1100 (2021-2024)",
        "stock_kw": 149.7,
        "system_kw": 154.3,
        "system_weight_kg": 4.47,
        "weight_change_kg": -3.5,
        "remap": "requires mandatory remapping",
        "url": "https://accessoryinternational.com/product/akrapovic-s-a10e9-rc-"
        "evolution-line-full-exhaust.html",
    },
    "AKR-SO-N400": {
        "code": "S-K4SO7-HRT",
        "fits": "Kawasaki Ninja 400 (2024 – )",
        "stock_kw": 32.6,
        "system_kw": 33.7,
        "system_weight_kg": 2.78,
        "weight_change_kg": -1.3,
        "remap": None,
        "url": _2WH + "akrapovic-s-k4so7-hrt-kawasaki-ninja-400-2024-slip-on-"
        "exhaust-titanium",
    },
    "AK-VS1050-SLIP-TI": {
        "code": "S-S10SO18-HAFT",
        "fits": "Suzuki V-Strom 1050 (2025 – )",
        "stock_kw": 76.3,
        "system_kw": 76.6,
        "system_weight_kg": 4.42,
        "weight_change_kg": -1.3,
        "remap": None,
        "url": _2WH + "akrapovic-s-s10so18-haft-suzuki-v-strom-1050-2025-slip-on-"
        "exhaust-titanium",
    },
    "AK-R12GS-SLIP-TI": {
        "code": "S-B12SO23-HAAT",
        "fits": "BMW R1250GS / Adventure (2019 – )",
        "stock_kw": 90.7,
        "system_kw": 93.1,
        "system_weight_kg": 4.8,
        "weight_change_kg": -0.4,
        "remap": None,
        "url": _2WH + "akrapovic-s-b12so23-haat-bmw-r1250gs-adventure-2023-slip-on-"
        "exhaust-titanium",
    },
    "AK-TIGER900-SLIP-TI": {
        "code": "S-T9SO3-HRT",
        "fits": "Triumph Tiger 850 Sport / Tiger 900 GT / Rally (2020 – )",
        "stock_kw": 69.6,
        "system_kw": 69.9,
        "system_weight_kg": 2.68,
        "weight_change_kg": -2.3,
        "remap": None,
        "url": _2WH + "akrapovic-s-t9so3-hrt-triumph-tiger-850-900-2020-slip-on-"
        "exhaust-titanium",
    },
    # The catalog row was a Racing full system Akrapovic does not sell for
    # this bike; it is renamed to the slip-on (exhaust_identity.py).
    "AK-TIGER1200-FS-TI": {
        "code": "S-T12SO6-HJA",
        "fits": "Triumph Tiger 1200 GT / Rally (2022 – )",
        "stock_kw": 99.3,
        "system_kw": 99.6,
        "system_weight_kg": 2.35,
        "weight_change_kg": -1.4,
        "remap": "no remapping is needed",
        "url": _2WH + "akrapovic-s-t12so6-hja-triumph-tiger-1200gt-rally-2022-"
        "slip-on-exhaust-titanium",
    },
    "AK-AFTATWIN-FS-TI": {
        "code": "S-H11R3-WT",
        "fits": "Honda CRF1100L Africa Twin (2025 – )",
        "stock_kw": 68.1,
        "system_kw": 74.6,
        "system_weight_kg": 5.29,
        "weight_change_kg": -4.9,
        "remap": "ECU remapping is mandatory (the page also says recommended)",
        "url": _2WH + "akrapovic-s-h11r3-wt-honda-crf1100l-africa-twin-2025-"
        "exhaust-system-racing-line-titanium",
    },
    "AK-TENERE1200-SLIP-TI": {
        "code": "S-Y12SO2-HAAT",
        "fits": "Yamaha XT1200Z / E Super Tenere",
        "stock_kw": 75.4,
        "system_kw": 75.9,
        "system_weight_kg": 3.8,
        "weight_change_kg": -2.0,
        "remap": None,
        "url": _2WH + "akrapovic-s-y12so2-haat-yamaha-xt1200z-e-2020-slip-on-"
        "exhaust-titanium",
    },
    "S-MG8SO1-HFTT": {
        "code": "S-MG8SO1-HFTT",
        "fits": "Moto Guzzi V85 TT (2019-2020)",
        "stock_kw": 53.4,
        "system_kw": 53.9,
        "system_weight_kg": 2.93,
        "weight_change_kg": -2.5,
        "remap": None,
        "url": "https://accessoryinternational.com/product/akrapovic-s-mg8so1-"
        "hftt-slip-on-line-exhaust.html",
    },
    "AK-CF450-SO-C": {
        "code": "S-CF4SO1-APC",
        "fits": "CFMOTO 450SR / 450NK (2024 – )",
        "stock_kw": 33.7,
        "system_kw": 35.8,
        "system_weight_kg": 1.44,
        "weight_change_kg": -2.7,
        "remap": "no remapping required",
        "url": _2WH + "akrapovic-s-cf4so1-apc-cfmoto-450sr-450nk-2024-slip-on-"
        "exhaust-carbon",
    },
}

# Ducati and Akrapovič say the figure needs (or ships with) its own ECU map.
REMAP_INCLUDED = frozenset(
    pn
    for pn, e in MAKER_DYNO.items()
    if e["remap"] and ("mandatory" in e["remap"] or "up-map" in e["remap"])
)


# Model years each product fits, for the rows whose catalog family rule also
# reached other generations: an exhaust built for one frame and engine does
# not bolt to another, and its table was measured on one of them. A range is
# matched against the catalog bike's first model year, like every fitment
# rule (parts/compatibility.py). Each range was read twice from two dealer
# pages, the second time by a reader that had only the urls
# (scripts/mod_evidence_2026_12.json, "fitment"). Where the pages differ the
# union is used; the RSV4 system stops at 2024 because no page lists it for
# the 2025 update. The other sourced rows already fit only bikes the maker
# lists.
_WRS = "https://www.wrs.it/en/"
MAKER_FITMENT: dict[str, dict] = {
    "AK-HAYA-FS-TI": {
        "year_min": 2021,
        "fits": "Suzuki Hayabusa, third generation (2021 on)",
        "urls": [
            _WRS + "complete-exhaust-system/338466-akrapovic-titanium-racing-"
            "complete-exhaust-system-suzuki-gsx-1300-r-hayabusa-2021-2024-"
            "3831113538954.html",
            _2WH + "akrapovic-s-s13r1-aplt-suzuki-gsx-1300r-hayabusa-2025-"
            "exhaust-system-racing-line-titanium",
        ],
    },
    "AK-HAYA-SLIP": {
        "year_min": 2021,
        "fits": "Suzuki Hayabusa, third generation (2021 on)",
        "urls": [
            _WRS + "silencers/338465-akrapovic-slip-on-black-titanium-silencer-"
            "suzuki-gsx-1300-r-hayabusa-2021-2024-3831113538954.html",
            _2WH + "akrapovic-s-s13so4-hraatbl-suzuki-gsx1300r-hayabusa-2024-"
            "slip-on-exhaust-titanium",
        ],
    },
    "AK-CBR1K-FULL": {
        "year_min": 2020,
        "fits": "Honda CBR1000RR-R Fireblade / SP (2020 on)",
        "urls": [
            _WRS + "complete-exhaust-system/303717-akrapovic-complete-exhaust-"
            "evolution-line-honda-cbr-1000-rr-r-sp-2020-2024-3831113555050.html",
            _2WH + "akrapovic-s-h10e3-aplt-honda-cbr1000rr-r-fireblade-sp-2023-"
            "full-exhaust-system-evolution-line-titanium",
        ],
    },
    "AK-RSV4-FULL": {
        "year_min": 2021,
        "year_max": 2024,
        "fits": "Aprilia RSV4 1100 / Factory (2021-2024)",
        "urls": [
            "https://www.accessoryinternational.com/product/akrapovic-s-a10e9-"
            "rc-evolution-line-full-exhaust.html",
            "https://mxlocker.com/product/akrapovic-evolution-line-exhaust-"
            "system/S-A10E9-RC",
        ],
    },
    "AK-PANIGALE-FS": {
        "year_min": 2015,
        "year_max": 2018,
        "fits": "Ducati 1299 Panigale / S (2015-2018); not the 1199",
        "urls": [
            "https://www.kfm-motorraeder.de/en/item/ducati-96480761B",
            _WRS + "complete-exhaust-system/377440-akrapovic-titanium-complete-"
            "exhaust-upmap-ducati-panigale-1299-s-2015-2018.html",
        ],
    },
    "AK-R12GS-SLIP-TI": {
        "year_min": 2019,
        "fits": "BMW R 1250 GS / Adventure (2019 on); not the R 1200 GS",
        "urls": [
            "https://accessoryinternational.com/product/akrapovic-s-b12so23-"
            "haat-slip-on-line-exhaust.html",
            _2WH + "akrapovic-s-b12so23-haat-bmw-r1250gs-adventure-2023-slip-on-"
            "exhaust-titanium",
        ],
    },
}


def sourced_fitment(part_number: str, rules: dict | None) -> dict | None:
    """The row's fitment rules with the maker's model years added.

    The family match (maker, engine, displacement, category) is kept; only
    ``year_min`` / ``year_max`` and the description change. A row whose
    rules are not a family match is returned unchanged.
    """
    f = MAKER_FITMENT[part_number]
    if not rules or rules.get("tier") != "family":
        return rules
    out = json.loads(json.dumps(rules))
    match = out.setdefault("match", {})
    match.pop("year_min", None)
    match.pop("year_max", None)
    match["year_min"] = f["year_min"]
    if "year_max" in f:
        match["year_max"] = f["year_max"]
    out["description"] = (
        f"Akrapovic {MAKER_DYNO[part_number]['code']}: {f['fits']} "
        "(the maker's fitment)"
    )
    return out


def apply_maker_fitment(conn, *, min_id: int = 0, dry_run: bool = False) -> dict:
    """Write the maker's model years to the rows in ``MAKER_FITMENT``.

    Same contract as ``apply_maker_dyno``: only rows with ``id > min_id``,
    idempotent, returns ``{"changed", "unchanged", "missing"}``.
    """
    changed, unchanged, missing = [], [], []
    for pn in MAKER_FITMENT:
        row = conn.execute(
            "SELECT id, fitment_rules FROM parts WHERE brand = 'Akrapovic' "
            "AND part_number = ?",
            (pn,),
        ).fetchone()
        if row is None:
            missing.append(pn)
            continue
        if row[0] <= min_id:
            continue
        before = _loads(row[1])
        after = sourced_fitment(pn, before)
        if after == before:
            unchanged.append(pn)
            continue
        changed.append(pn)
        if not dry_run:
            conn.execute(
                "UPDATE parts SET fitment_rules=?, updated_at=CURRENT_TIMESTAMP "
                "WHERE id=?",
                (json.dumps(after), row[0]),
            )
    if not dry_run:
        conn.commit()
    return {"changed": changed, "unchanged": unchanged, "missing": missing}


def power_ratio(part_number: str) -> float:
    """Whole-curve power factor of a sourced exhaust (system max / stock max)."""
    e = MAKER_DYNO[part_number]
    if "max_power_gain_pct" in e:
        return round(1.0 + e["max_power_gain_pct"] / 100.0, 4)
    return round(e["system_kw"] / e["stock_kw"], 4)


def sourced_params(
    part_number: str, params: dict[str, dict | None]
) -> dict[str, dict | None]:
    """The three param dicts of a sourced exhaust (None for an empty one).

    Power moves from any hp / torque delta to the maker's ratio; the mass
    delta becomes the maker's weight change. Any other path is kept.
    """
    e = MAKER_DYNO[part_number]
    r = power_ratio(part_number)
    out: dict[str, dict | None] = {}
    for key in _PARAMS:
        d = dict(params.get(key) or {})
        for path in (_HP, _TQ, _MASS):
            d.pop(path, None)
        if key == "param_deltas":
            d[_MASS] = float(e["weight_change_kg"])
        elif key == "param_multipliers":
            d[_HP] = r
            d[_TQ] = r
        out[key] = d or None
    return out


def sourced_specs(part_number: str, specs: dict | None) -> dict:
    """The part's specifications with the maker's code and system weight."""
    e = MAKER_DYNO[part_number]
    out = dict(specs or {})
    out["weight_kg"] = e["system_weight_kg"]
    out["maker_code"] = e["code"]
    out["dyno_source"] = "Akrapovic dyno table (stock vs system max power)"
    if part_number in REMAP_INCLUDED:
        out["includes_ecu_map"] = True
    return out


def _loads(v):
    if not v:
        return None
    return json.loads(v) if isinstance(v, str) else v


def apply_maker_dyno(conn, *, min_id: int = 0, dry_run: bool = False) -> dict:
    """Write the sourced values to the catalog's rows.

    Only rows with ``id > min_id`` are touched (a seed on a populated catalog
    passes its protected-id ceiling, so curated rows stay as they are).
    Idempotent. Returns ``{"changed", "unchanged", "missing"}`` (part numbers).
    """
    changed, unchanged, missing = [], [], []
    for pn in MAKER_DYNO:
        row = conn.execute(
            "SELECT id, specifications, param_overrides, param_deltas, "
            "param_multipliers FROM parts WHERE brand = 'Akrapovic' "
            "AND part_number = ?",
            (pn,),
        ).fetchone()
        if row is None:
            missing.append(pn)
            continue
        if row[0] <= min_id:
            continue
        before = {k: _loads(row[i + 2]) for i, k in enumerate(_PARAMS)}
        after = sourced_params(pn, before)
        specs_before = _loads(row[1]) or {}
        specs_after = sourced_specs(pn, specs_before)
        if after == before and specs_after == specs_before:
            unchanged.append(pn)
            continue
        changed.append(pn)
        if not dry_run:
            conn.execute(
                "UPDATE parts SET specifications=?, param_overrides=?, "
                "param_deltas=?, param_multipliers=?, "
                "updated_at=CURRENT_TIMESTAMP WHERE id=?",
                (
                    json.dumps(specs_after),
                    *(json.dumps(after[k]) if after[k] else None for k in _PARAMS),
                    row[0],
                ),
            )
    if not dry_run:
        conn.commit()
    return {"changed": changed, "unchanged": unchanged, "missing": missing}
