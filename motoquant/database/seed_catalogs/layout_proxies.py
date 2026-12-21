"""
MotoQuant — parts whose fit used engine layout as a stand-in (Dec 2026)
=======================================================================

Mod audit section 47 (``reports/mod_audit_2026_12.md``). The catalog stores
13 bikes with the wrong engine layout: the Honda RC30 (a V4) and the Suzuki
RG500 Gamma (a square four) as inline fours, three 250 cc two-stroke
V-twins (Suzuki RGV250, Honda NSR250R SP, Aprilia RS250) and eight BMW boxer
twins as parallel twins. The engine-layout audit holds their correction
(``tests/data/engine_layouts_baseline.json``) because parts fitment is the
only thing that reads the layout, and many family rules use it as a stand-in
for a kind of bike: "I4" for a sport bike, "I1"/"I2" for a small bike, "I2"/
"V2" for an adventure bike. Correcting the layouts would drop 50 fits and
add one.

Each of those fits was read against the maker's or a dealer's listing for
the bike, twice (a second, blind reader for every fit the first read did not
find):

* ``KEPT``: the maker lists that kind of part for the bike. The row names the
  bike in its rule's ``also_models``, so the fit no longer depends on the
  layout (``parts/compatibility.py``). ``"listed"`` means a page names the
  bike with years that overlap the catalog row; ``"unverified"`` means the
  page names a sibling product of the same maker and kind (K-Tech's DDS Pro
  shock for the RC30, not the DDS Razor), gives no years, or names a
  universal part that is installable (the reason says which).
* ``DROPPED``: no listing was found for the bike. The fit goes when the
  layout is corrected; the rule is not touched.
* ``RULE_FIXES``: rows named for one bike (BMW's own slip-ons, the RG500's
  Jollymoto chambers) no longer name a layout, because their maker, size and
  model already pin the bike; Zeeltronic's RS 125 controller is narrowed to
  the RS 125, so the RS250 does not gain it as a V-twin.

No fit changes while the layouts stand as stored;
``tests/test_layout_proxies.py`` applies the corrected layouts and checks
that exactly the ``DROPPED`` fits go.
"""

from __future__ import annotations

import json

SECTION = "mod audit section 47"

_RC30 = "RC30 (VFR750R) (1988-1992)"
_RG500 = "RG500 Gamma (1985-1987)"
_RGV250 = "RGV250 Gamma (1991-1996)"
_NSR250 = "NSR250R SP (1990-1993)"
_RS250 = "RS250 (1995-2002)"
_R1200GS = "R1200GS (2013-2018)"
_R1250GS = "R 1250 GS (2019-2025)"
_R1250RT = "R 1250 RT (2021-2024)"
_R1300GS = "R 1300 GS (2024-2026)"

# (maker, model) -> (layout stored in the catalog, the layout in the bike's
# documents). The engine-layout audit applies the corrections
# (reports/engine_layouts_2026_12.md, section 4).
CORRECTED_LAYOUTS: dict[tuple[str, str], tuple[str, str]] = {
    ("Honda", _RC30): ("I4", "V4"),
    ("Suzuki", _RG500): ("I4", "square_4"),
    ("Suzuki", _RGV250): ("I2", "V2"),
    ("Honda", _NSR250): ("I2", "V2"),
    ("Aprilia", _RS250): ("I2", "V2"),
    ("BMW", _R1200GS): ("I2", "flat_2"),
    ("BMW", "R nineT (2014-2023)"): ("I2", "flat_2"),
    ("BMW", _R1250GS): ("I2", "flat_2"),
    ("BMW", _R1250RT): ("I2", "flat_2"),
    ("BMW", _R1300GS): ("I2", "flat_2"),
    ("BMW", "R 1300 R (2025-2026)"): ("I2", "flat_2"),
    ("BMW", "R 18 (2020-2026)"): ("I2", "flat_2"),
    ("BMW", "R 12 nineT (2024-2026)"): ("I2", "flat_2"),
}

_UNIVERSAL = "universal part, installable"

# part_number -> bike -> (status, what the listing says)
KEPT: dict[str, dict[str, tuple[str, str]]] = {
    "EBC-CK-SPORT": {
        _RC30: ("listed", "EBC CK clutch plates for the VFR 750 R RC30 (1990)"),
    },
    "VS-RJL-PAD": {
        _RC30: (
            "unverified",
            "Vesrah lists JL sintered front pads for the VFR750R RC30 (1990); "
            "the RJL race compound is not named",
        ),
    },
    "KT-DDS-RAZOR": {
        _RC30: (
            "unverified",
            "K-Tech lists its 35DDS Pro rear shock for the VFR750 RC30 "
            "(1987-1993); the DDS Razor is not named",
        ),
    },
    "KT-RDS-SPRING": {
        _RC30: (
            "unverified",
            "K-Tech lists RDS front fork cartridges for the VFR750 RC30 "
            "(1987-1990); springs alone are not named",
        ),
    },
    "BT-XXF31": {
        _RC30: (
            "unverified",
            "Bitubo lists a fork spring and oil kit (MH07) for the VFR 750 R "
            "(1988-1991); the XXF31 kit is not named",
        ),
    },
    "EBC-HH-PAD": {
        _RG500: ("listed", "EBC FA103HH front pads for the Suzuki RG500"),
    },
    "BR-RCS-1516": {
        _RG500: (
            "unverified",
            f"{_UNIVERSAL}: a radial master cylinder for twin front discs on "
            "22 mm bars; no listing names the bike",
        ),
    },
    "WC-CLIP-UNI": {
        _RG500: (
            "unverified",
            f"{_UNIVERSAL}: Woodcraft sells clip-ons for 38 mm fork tubes, the "
            "RG500's size; no listing names the bike",
        ),
    },
    "HEL-BRAID-SMALLCC": {
        _RGV250: (
            "unverified",
            "HEL lists front brake lines for the RGV250 (VJ21, from 1988); "
            "the 1991-96 VJ22 is not named",
        ),
        _RS250: (
            "unverified",
            "HEL lists a rear brake line for the Aprilia RS 250; no years",
        ),
    },
    "RT-CARTRIDGE": {
        _NSR250: (
            "listed",
            "Race Tech Gold Valve cartridge emulators for the NSR250 (1986-96)",
        ),
        _RGV250: ("listed", "Race Tech Gold Valve fork kits for the RGV250 (1991-95)"),
        _RS250: ("listed", "Race Tech Gold Valve fork kits for the RS250 (1997-02)"),
    },
    "SH-LFX09A2": {
        _RS250: (
            "unverified",
            "Shorai lists an LFX battery for the RS250 (2000-04); the model is not named",
        ),
    },
    "MM-FLAME-ADV": {
        _R1250GS: (
            "listed",
            "Moto-Master Flame floating discs for the R 1250 GS (2019-2024)",
        ),
        _R1300GS: ("listed", "Moto-Master Racing Flame front disc for the R 1300 GS"),
        _R1200GS: (
            "unverified",
            "Moto-Master lists discs for the BMW R 1200 and R 1250 (2013-2024); "
            "Flame and the model are not named",
        ),
        _R1250RT: (
            "unverified",
            "Moto-Master lists discs for the BMW R 1200 and R 1250 (2013-2024); "
            "Flame and the model are not named",
        ),
    },
    "WB-640": {
        _R1250GS: ("listed", "Wilbers rear shocks for the R 1250 GS (1G13, 2019-2024)"),
        _R1250RT: (
            "listed",
            "Wilbers 640-1273-00 rear shock for the R 1250 RT (1T13, 2019)",
        ),
        _R1300GS: ("listed", "Wilbers lists rear shocks for the R 1300 GS (GG13)"),
        _R1200GS: (
            "unverified",
            "Wilbers lists rear shocks for the R 1200 GS Adventure LC (R12W); "
            "the R 1200 GS LC is not named",
        ),
    },
}

_NONE = "neither read found a listing for the bike"
_I4 = "an inline-four part (its name or rule says I4); " + _NONE

# part_number -> bike -> why the fit goes when the layout is corrected
DROPPED: dict[str, dict[str, str]] = {
    "STM-SLP-I4": {_RC30: _I4},
    "DNA-STAGE2-I4": {_RC30: _I4},
    "HEALTECH-IQSE1-I4": {_RC30: _I4},
    "DJ-QEM-I4": {_RC30: _I4},
    "RB-QS4-USB": {_RC30: _I4},
    "AN-MISANO-FK": {_RC30: "Andreani lists the VFR 750 F (1994-97) only; " + _NONE},
    "YSS-MX456": {_RC30: "YSS lists the VFR 750 F (1990-95) only; " + _NONE},
    "HP-STREETBOX": {
        _RC30: "Hyperpro lists the VFR 750 F and VFR 400 RR only; " + _NONE,
        _RG500: _NONE,
    },
    "AG-ATX12": {
        _RC30: "Antigravity lists its ATZ10, not the ATX-12, for the RC30",
        _RG500: "the RG500 takes a 5 Ah battery; " + _NONE,
    },
    "VS-RJL-PAD": {_RG500: _NONE},
    "KT-DDS-RAZOR": {_RG500: _NONE},
    "KT-RDS-SPRING": {_RG500: _NONE},
    "SH-LFX14A5": {_RG500: "the RG500 takes a 5 Ah battery; " + _NONE},
    "RZ-MIRROR-DELETE": {
        _RG500: "Rizoma lists block-off plates for modern bikes only; " + _NONE
    },
    "ZEX-DRY-30-SPORT": {_RG500: "a kit for 400-600 cc inline fours; " + _NONE},
    "HEL-BRAID-SMALLCC": {_NSR250: _NONE},
    "SH-LFX09A2": {_NSR250: _NONE, _RGV250: _NONE},
    "AG-SMALL": {_NSR250: _NONE, _RGV250: _NONE, _RS250: _NONE},
    # NOS-WET-20-COMMUTER (NSR250R SP) left this list in mod audit section 70:
    # the row is NOS's single-cylinder four-stroke kit, so no layout reaches
    # the two-stroke V-twin.
}

# Rows named for one bike: the rule keys to drop (and set) so that the fit
# does not depend on the stored layout.
RULE_FIXES: dict[str, dict] = {
    "AK-R12GS-SLIP-TI": {
        "drop": ["engine_configs"],
        "why": "BMW, 1,160-1,260 cc, adventure, from 2019 already names the R 1250 GS",
    },
    "REM-R1200GS-FS": {
        "drop": ["engine_configs"],
        "why": "BMW, 1,160-1,175 cc, adventure already names the R 1200 GS",
    },
    "REM-R1250GS-SLP": {
        "drop": ["engine_configs"],
        "why": "the rule names the R 1250 GS",
    },
    "JOLLY-JS0600SS": {
        "drop": ["engine_configs"],
        "why": "Suzuki, 495-510 cc, two-stroke already names the RG500 Gamma",
    },
    "ZT-PDCI-12-RS125": {
        "set": {"models": ["RS125 (1995-2012)"]},
        "why": (
            "Zeeltronic's controller is named for the RS 125; as a V-twin the "
            "RS250 would match the rule's V2"
        ),
    },
}

URLS: list[str] = [
    "https://www.sportbiketrackgear.com/ebc-honda-vfr-750-r-rc-30-1990-ck-oem-replacement-clutch-fiber-plates/",
    "https://www.sportbiketrackgear.com/vesrah-honda-vfr-750r-rc30-90-jl-sintered-metal-front-brake-pads/",
    "https://superbikeunlimited.com/k-tech-35dds-pro-rear-shock-honda-rc30-vfr-750",
    "https://twsuspensiontech.co.uk/shock-absorber-dds-pro-honda-vfr750-rc30-1987-1993",
    "https://store.ktechsuspension.com/front-fork-cartridge-rds.html",
    "https://www.brixiamoto.com/en/bitubo-motorcycle-fork-springs-mh07-1526687.html",
    "https://www.motomoto24.com/honda/281570-bitubo-legend-series-xze01-rear-shock-absorber-honda-vfr-750-r-88-90.html",
    "https://www.m4tuning.com/en/honda/220260-fork-cartridges-kit-misano-evo-andreani-honda-vfr-750-105-h34e.html",
    "https://www.wrs.it/en/shock-absorbers/147068-adjustable-yss-shock-absorber-honda-vfr-750-f-90-95-8859253919872.html",
    "https://partseurope.eu/en/product/fork-springs-for-honda/04051077",
    "https://www.sportbiketrackgear.com/antigravity-atz10-honda-vfr750r-rc30-1990-lithium-ion-battery/",
    "https://brandedbiker.co.uk/?p=17685",
    "https://www.cyclegear.com/parts/woodcraft-clip-ons",
    "https://www.brixiamoto.com/en/jmp-fork-leg-0006118689-1098429.html",
    "https://www.sportsbikeshop.co.uk/motorcycle_parts/content_prod/162999",
    "https://www.ebay.de/itm/182766625780",
    "https://sportsbikeshop.co.uk/motorcycle_parts/content_prod/115115",
    "https://www.sportbiketrackgear.com/race-tech-honda-nsr250-86-96-gold-valve-cartridge-fork-emulators/",
    "https://www.sportbiketrackgear.com/race-tech-suzuki-rgv250-91-95-gold-valve-fork-kits/",
    "https://www.sportbiketrackgear.com/race-tech-aprilia-rs250-97-02-gold-valve-fork-kits/",
    "https://www.sportbiketrackgear.com/shorai-lfx-battery-aprilia-rs250-00-04/",
    "https://www.ghostbikes.com/products/85615-moto-master-flame-series-floating-brake-disc-bmw-r-1250-gs",
    "https://bike-design.com/en-gb/product/213280/racing-flame-front-disc-right-bmw-r1300gs-forged-enduro-wheel",
    "https://www.motomoto24.com/bmw-rear-brake-discs/233447-rear-brake-disc-110584-bmw-r-1200-1250cc-2013-2024-1pc.html",
    "https://www.wilbers.de/en/motorrad/bmw/r-1250-gs-1g13/shock-absorber-type-644-wesa-dynamic-feedback-rear.html",
    "https://epmperformance.com/products/shock-absorber-type-642-competition-640-1273-00-r-1250-rt-1t13-2019",
    "https://www.wilbers.de/shop/en/Motorcycle/BMW/R-1300-GS-GG13-GG13R/",
    "https://www.wilbers.de/shop/en/Motorcycle/BMW/R-1200-GS-Adventure-LC-R12W",
    "https://motovationusa.com/mirror-block-off-plates-by-rizoma-aprilia-rs660-BS545B",
]


def _loads(v):
    if not v:
        return {}
    return json.loads(v) if isinstance(v, str) else v


def kept_bikes(part_number: str) -> list[str]:
    """The bikes a row names in ``also_models``, sorted."""
    return sorted(KEPT.get(part_number, {}))


def _mark(part_number: str) -> dict:
    kept = KEPT.get(part_number, {})
    return {
        "audit": SECTION,
        "also_models": sorted(kept),
        "listed": sorted(b for b, (s, _) in kept.items() if s == "listed"),
        "unverified": {b: w for b, (s, w) in sorted(kept.items()) if s == "unverified"},
        "dropped_with_true_layout": dict(sorted(DROPPED.get(part_number, {}).items())),
    }


def apply_layout_proxies(conn, *, min_id: int = 0, dry_run: bool = False) -> dict:
    """Name the kept bikes in ``also_models`` and fix the bike-named rules.

    Only rows with ``id > min_id`` are touched. Idempotent. Returns
    ``{"changed", "unchanged", "missing"}`` (part numbers).
    """
    changed, unchanged, missing = [], [], []
    for pn in sorted(set(KEPT) | set(RULE_FIXES)):
        row = conn.execute(
            "SELECT id, fitment_rules, specifications FROM parts "
            "WHERE part_number=? AND id>?",
            (pn, min_id),
        ).fetchone()
        if row is None:
            missing.append(pn)
            continue
        pid, rules_raw, spec_raw = row
        rules = _loads(rules_raw)
        spec = _loads(spec_raw)
        match = rules.setdefault("match", {})
        if pn in KEPT:
            match["also_models"] = kept_bikes(pn)
            spec["layout_proxy"] = _mark(pn)
        fix = RULE_FIXES.get(pn)
        if fix:
            for key in fix.get("drop", []):
                match.pop(key, None)
            match.update(fix.get("set", {}))
            spec["layout_proxy"] = {
                "audit": SECTION,
                "rule_fix": fix["why"],
                "dropped": list(fix.get("drop", [])),
                "set": dict(fix.get("set", {})),
            }
        new_rules = json.dumps(rules)
        new_spec = json.dumps(spec)
        if new_rules == rules_raw and new_spec == spec_raw:
            unchanged.append(pn)
            continue
        changed.append(pn)
        if not dry_run:
            conn.execute(
                "UPDATE parts SET fitment_rules=?, specifications=?, "
                "updated_at=CURRENT_TIMESTAMP WHERE id=?",
                (new_rules, new_spec, pid),
            )
    if not dry_run:
        conn.commit()
    return {"changed": changed, "unchanged": unchanged, "missing": missing}
