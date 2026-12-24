"""
MotoQuant — exhaust rows renamed to the product their maker sells (Dec 2026)
===========================================================================

The December 2026 mod audit (``reports/mod_audit_2026_12.md``, sections 27
and 28) looked for every product a parts row names. Where the maker sells no
such product, the row is removed (``phantom_parts.py``). Where the maker
sells the product for the same bike under another name or part number, the
row is renamed to it here, and its values come from that product.

* **Akrapovič Tiger 1200** (``AK-TIGER1200-FS-TI``). The row was a Racing
  Line full system for the 2022-on Tiger 1200. Akrapovič sells no full system
  for that bike; its product is the Slip-On Line (Titanium) S-T12SO6-HJA,
  listed for the Tiger 1200 GT / Rally from 2022. Its dyno table (99.3 to
  99.6 kW, 3.77 to 2.35 kg, no remap) was read twice from two dealer pages
  (``scripts/mod_evidence_2026_12.json``, "sourced"), so the row now carries
  that table through ``maker_dyno.py`` and leaves the twin and triple
  full-system class (``full_systems.py``).

* **Ten adventure and cruiser rows** (section 30). Section 29 searched every
  row of ``adv_cruiser_exhausts.py`` twice. Ten name a product their maker
  sells under another name, part number or type, read on the maker's or a
  dealer's page and again by a reader given only the url
  (``scripts/mod_evidence_2026_12.json``, "adv_cruiser_sweep", "renamed").
  Six "full systems" are slip-ons: SC-Project's Norden 901 and KTM 1290
  Super Adventure rows, Remus's R 1200 GS row, Agostini's V85 TT row,
  Rinehart's Chief row and Vance & Hines's Rebel 1100 row. As slip-ons, the
  five whose bikes all make at least 80 hp join the big slip-on class
  (``exhaust_class.LARGE_SLIP_ONS``), and the Norden and Rebel rows leave the
  twin and triple full-system class. The Rinehart row also fits the 79 hp
  Chief Bobber Dark Horse, so it keeps its value, like every row on a bike
  between 50 and 80 hp. Four keep their type under the product's real name:
  S&S's Qualifier for the Chief, Two Brothers' Comp-S slip-on for the Rebel
  1100 and Comp-S system for the Vulcan S, and LeoVince's LV ONE EVO system
  for the Versys 650.

* **Two SC-Project rows** (section 31), checked against SC-Project's own
  shop and dealer pages. The "CR-M full system" for the YZF-R1 is a pair of
  slip-ons: SC-Project has no CR-M line and sells no full system for any R1
  of 1998-2014, only the Oval pair Y09A-12C (carbon) / Y09A-12T (titanium)
  for the 2009-2014 bike, so the row fits that R1 only
  (``named_fitment.py``) and moves from the litre-superbike full-system class
  to the big slip-on class. The "CR-T carbon" for the Brutale 800 Dragster is
  the CR-T titanium M08D-LT36T, SC-Project's only CR-T for the Dragster 800.

* **Two more SC-Project rows** (section 40). The "SC1-R Carbon — F3 800 /
  Brutale 800" is the SC1-R carbon M08B-91C, which SC-Project lists for the
  F3 800 (2017-2024) only (its fit is narrowed in ``named_fitment.py``). The
  generic "Slip-On Africa Twin" (titanium, 2.5 kg) is the Rally Raid
  titanium slip-on, the only SC-Project silencer sold under one name for
  both CRF1100L generations (H36A-101T for 2020-2023, H49A-101T for
  2024-2026; 2.8 and 2.3 kg), and racing only.

* **S&S's Royal Enfield 650 slip-ons** (section 54). The "Grand National
  Slip-On RE 650" is the tapered cone muffler set S&S sells for the "650
  Twins": the 50-state set 1740024/B, which Royal Enfield sells as accessory
  1990462 for the Interceptor 650 and Continental GT 650. S&S's Grand
  National is a Harley-Davidson and Indian muffler. Its fit is narrowed to
  those two bikes (``named_fitment.py``) and its weight comes from S&S's page
  (``printed_weights.py``).

* **Vance & Hines's "PowerDual 2-into-1"** (section 57). Vance & Hines
  sells no 2-into-1 or slip-on called PowerDual: its Power Duals are head
  pipes for Harley-Davidson Touring (16332 for 2009-2016, 16371 / 46371 for
  2017-2025), sold without mufflers to pair with its Touring slip-ons. The
  row is that head pipe, typed ``head_pipe`` (in no slip-on or full-system
  class), and fits the Road Glide only (``named_fitment.py``). Its power
  figure stays as it was, marked unsourced: Vance & Hines prints a dyno
  chart with no numbers.

* **Vance & Hines's "Hi-Output 2-into-1" for the Indian Scout** (section
  58). Vance & Hines sells no 2-into-1 for the Scout. Its Hi-Output system
  for the 2015-2019 Scout is the Hi-Output Grenades 2-into-2 (18554 /
  18654): head pipes, heat shields and two three-step Grenade mufflers. The
  row is that system and stays a full system on the same bike.

* **S&S's "Slip-On Harley-Davidson Low Rider ST (1868cc)"** (section 59).
  S&S sells two street slip-ons for the M8 Softail Low Rider ST: the Grand
  National, which row ``SS-GN-RE`` already gives the same bikes, and the
  Slash Cut 50-state (550-0752B / 550-0753B). The row is the Slash Cut, so
  each bike has one row per S&S product; its 1868cc was wrong for the
  117 cu in (1923cc) bikes its rule fits.

The part number stays as the catalog's key (saved builds name it); the
name, type and fitment wording change, and so do the product details in
``specs`` where the product's page prints them. The old name and type are
kept in ``specifications["renamed_from"]``.

* **Four rows from the Duet reads** (section 84). LeoVince's LV One is sold
  for Honda and Yamaha; its RSV4 exhaust is the Factory S slip-on 8439S,
  7.74 kg lighter than stock, so the row leaves the litre full-system class.
  Yoshimura Japan's ZX-25R exhausts are full systems: the row is the R-77S,
  4.1 kg against 8.6 kg. Arrow lists no full system for the Panigale V4 R or
  the 2018-24 V4, only for the 2025-on V4, which the row now fits alone. GPR
  sells no "GP Evo4" for the Himalayan: the 411 has the Furore Evo4, the 450
  the Dune.
"""

from __future__ import annotations

import json

from .maker_dyno import MAKER_DYNO
from .named_fitment import NAMED_FITMENT

# part_number -> what the row was written as, and the product it is.
EXHAUST_IDENTITY: dict[str, dict] = {
    "AK-TIGER1200-FS-TI": {
        "was": {
            "model_name": "Racing Full System Tiger 1200",
            "type": "full_system",
        },
        "model_name": "Slip-On Line (Titanium) Tiger 1200 GT / Rally",
        "type": "slip_on",
        "notes": (
            "Akrapovic Slip-On Line (Titanium) S-T12SO6-HJA for the Triumph "
            "Tiger 1200 GT / Rally (2022 on); no remap needed"
        ),
    },
    # section 30: the adventure and cruiser rows
    "SCP-CRM-NORDEN-FS": {
        "was": {"model_name": "CR-M Full System Norden 901", "type": "full_system"},
        "model_name": "Rally Raid Titanium Slip-On Norden 901",
        "type": "slip_on",
        "specs": {"material": "titanium"},
        "notes": (
            "SC-Project Rally Raid titanium slip-on HU08A-100T for the Husqvarna "
            "Norden 901 (2022 on)"
        ),
    },
    "SCP-CRT-1290SAR-FS": {
        "was": {"model_name": "CR-T Full System KTM 1290 SAR", "type": "full_system"},
        "model_name": "Adventure Titanium Slip-On KTM 1290 Super Adventure",
        "type": "slip_on",
        "specs": {"weight_kg": 3.8},
        "notes": (
            "SC-Project Adventure titanium slip-on KTM18A-88T for the KTM 1290 "
            "Super Adventure S / R (2021-2024); no remap needed"
        ),
    },
    "REM-R1200GS-FS": {
        "was": {"model_name": "Stainless Full System R1200GS", "type": "full_system"},
        "model_name": "8 2.0 Slip-On R 1200 GS",
        "type": "slip_on",
        "notes": "Remus 8 2.0 slip-on 0582783 088022 for the BMW R 1200 GS (2013-2018)",
    },
    "AGO-V85TT-FS": {
        "was": {"model_name": "Full System Moto Guzzi V85 TT", "type": "full_system"},
        "model_name": "Oval Stainless Slip-On Moto Guzzi V85 TT",
        "type": "slip_on",
        "notes": (
            "Agostini oval stainless slip-on for the Moto Guzzi V85 TT (Euro 4 "
            "2019-2020, Euro 5 2021-2023)"
        ),
    },
    "RH-CHIEF-FS": {
        "was": {"model_name": "Racing Full System Chief", "type": "full_system"},
        "model_name": "4 in. Slip-On Mufflers Chief",
        "type": "slip_on",
        "notes": (
            "Rinehart 4 inch slip-on mufflers 500-1501 / 500-1500 for the Indian "
            "Chief family (2022 on), Dark Horse, Bobber Dark Horse and Sport Chief "
            "included"
        ),
    },
    "SS-CHIEF-GN-TRACE": {
        "was": {
            "model_name": "Tracer Grand National Chief Dark Horse",
            "type": "full_system",
        },
        "model_name": "Qualifier 2-into-1 Full System Chief",
        "type": "full_system",
        "specs": {"material": "stainless_steel"},
        "notes": (
            "S&S Qualifier 2-into-1 full system 550-1115 for the Indian Chief "
            "family (2022-2024), Dark Horse, Bobber Dark Horse and Sport Chief "
            "included"
        ),
    },
    "VH-REBEL1100-HO": {
        "was": {"model_name": "Hi-Output Rebel 1100", "type": "full_system"},
        "model_name": "Hi-Output Slip-On Rebel 1100",
        "type": "slip_on",
        "notes": (
            "Vance & Hines Hi-Output slip-on 48427 (muffler and mid-pipe) for the "
            "Honda Rebel 1100 / 1100T (2021-2025)"
        ),
    },
    "TBR-REBEL1100-M2": {
        "was": {"model_name": "Two Brothers M-2 Slip-On Rebel 1100", "type": "slip_on"},
        "model_name": "Comp-S Slip-On Rebel 1100",
        "type": "slip_on",
        "specs": {"material": "stainless_steel"},
        "notes": (
            "Two Brothers Comp-S slip-on 005-5400499 for the Honda Rebel 1100 (2021 on)"
        ),
    },
    "TBR-VULCAN-S-M2": {
        "was": {
            "model_name": "Two Brothers M-2 Full System Vulcan S",
            "type": "full_system",
        },
        "model_name": "Comp-S 2-into-1 Full System Vulcan S",
        "type": "full_system",
        "specs": {"material": "stainless_steel"},
        "notes": (
            "Two Brothers Comp-S 2-into-1 full system 005-4200199 for the Kawasaki "
            "Vulcan S (2015 on)"
        ),
    },
    "LV-VER650-FS": {
        "was": {"model_name": "LV-10 Full System Versys 650", "type": "full_system"},
        "model_name": "LV ONE EVO Full System Versys 650",
        "type": "full_system",
        "notes": (
            "LeoVince LV ONE EVO full system 14379E for the Kawasaki Versys 650 "
            "(2021-2023)"
        ),
    },
    # section 31: SC-Project rows
    "SCP-R1-FULL": {
        "was": {"model_name": "CR-M Full Yamaha YZF-R1 (998cc)", "type": "full_system"},
        "model_name": "Pair of Oval Carbon Slip-Ons YZF-R1 (2009-2014)",
        "type": "slip_on",
        "notes": (
            "SC-Project pair of Oval carbon slip-ons Y09A-12C for the Yamaha "
            "YZF-R1 (2009-2014)"
        ),
    },
    "SCP-M02-38C": {
        "was": {
            "model_name": "CR-T Carbon — Brutale 800 Dragster (race)",
            "type": "slip_on_race",
        },
        "model_name": "CR-T Titanium — Dragster 800 (race)",
        "type": "slip_on_race",
        "specs": {"material": "titanium"},
        "notes": (
            "SC-Project CR-T titanium slip-on M08D-LT36T with welded sector link "
            "pipe for the MV Agusta Dragster 800 (racing use only)"
        ),
    },
    # section 40: SC-Project's own shop names the product and its bikes
    "SCP-SC1R-MV-B3": {
        "was": {"model_name": "SC1-R Carbon — F3 800 / Brutale 800", "type": "slip_on"},
        "model_name": "SC1-R Carbon — F3 800 (M08B-91C)",
        "type": "slip_on",
        "specs": {"material": "carbon_fiber", "homologation": "Euro 4 street legal"},
        "notes": (
            "SC-Project SC1-R carbon slip-on M08B-91C (Euro 4) for the MV Agusta "
            "F3 800 (2017-2024)"
        ),
    },
    "SCP-AFTATWIN-SLIP": {
        "was": {"model_name": "Slip-On Africa Twin", "type": "slip_on"},
        "model_name": "Rally Raid Titanium Slip-On Africa Twin",
        "type": "slip_on_race",
        "specs": {"material": "titanium", "homologation": "racing only"},
        "notes": (
            "SC-Project Rally Raid titanium slip-on H36A-101T (2020-2023) / "
            "H49A-101T (2024-2026) for the Honda CRF1100L Africa Twin and "
            "Adventure Sports (racing use only)"
        ),
    },
    # section 54: S&S sells the Royal Enfield 650 twins no Grand National
    "SS-GN-RE650-V2": {
        "was": {"model_name": "Grand National Slip-On RE 650", "type": "slip-on"},
        "model_name": "Tapered Cone Slip-On Mufflers (50-State) Interceptor / GT 650",
        "type": "slip_on",
        "specs": {
            "material": "stainless_steel",
            "homologation": "50-state street legal",
        },
        "notes": (
            "S&S Cycle 50-state stainless tapered cone slip-on muffler set "
            "1740024/B (Royal Enfield accessory 1990462) for the Royal Enfield "
            "Interceptor 650 and Continental GT 650 (2019-2022)"
        ),
    },
    # section 57: Vance & Hines's Power Duals are Touring head pipes
    "VH-PD-2IN1": {
        "was": {"model_name": "PowerDual 2-into-1", "type": "slip_on"},
        "model_name": "Power Duals Head Pipe Touring",
        "type": "head_pipe",
        "notes": (
            "Vance & Hines Power Duals head pipe 16371 (chrome) / 46371 (black) "
            "for Harley-Davidson Touring (2017-2025), mufflers not included"
        ),
    },
    # section 58: Vance & Hines's Hi-Output system for the Scout is the
    # Grenades 2-into-2
    "VAH-SCOUT-HIO": {
        "was": {
            "model_name": "Hi-Output 2-into-1 Indian Scout Bobber (1133cc)",
            "type": "full_system",
        },
        "model_name": "Hi-Output Grenades 2-into-2 Indian Scout (1133cc)",
        "type": "full_system",
        "notes": (
            "Vance & Hines Hi-Output Grenades 2-into-2 full system 18554 / 18654 "
            "(head pipes, heat shields and two three-step Grenade mufflers) for "
            "the Indian Scout (2015-2019)"
        ),
    },
    # section 59: S&S's other street slip-on for the M8 Softail Low Rider ST
    # is the Slash Cut 50-state (the Grand National is row SS-GN-RE)
    "SAS-LRST-SLP": {
        "was": {
            "model_name": "Slip-On Harley-Davidson Low Rider ST (1868cc)",
            "type": "slip_on",
        },
        "model_name": "Slash Cut Slip-Ons (50-State) M8 Softail",
        "type": "slip_on",
        "notes": (
            "S&S Cycle Slash Cut 50-state slip-ons 550-0752B (black) / "
            "550-0753B (chrome) for the M8 Softail; listed for the Low Rider "
            "S 117 and Low Rider ST 117 (2022-2024) and, by dealers, the "
            "Breakout 117 (2023-on)"
        ),
    },
    # section 84: the Duet reads' exhaust leads
    "LEO-RSV4-LVONE": {
        "was": {
            "model_name": "LV One Aprilia RSV4 Factory (1000cc)",
            "type": "full_system",
        },
        "model_name": "Factory S Slip-On Aprilia RSV4 (8439S)",
        "type": "slip_on",
        "notes": (
            "LeoVince Factory S slip-on 8439S (2.42 kg) for the Aprilia RSV4 "
            "(2009-2015); discontinued"
        ),
    },
    "YOSHI-TRC-ZX25R": {
        "was": {"model_name": "TRC Slip-On Kawasaki ZX-25R", "type": "slip-on"},
        "model_name": "R-77S Titanium Full System Kawasaki ZX-25R (110-238-8180)",
        "type": "full_system",
        "specs": {"material": "titanium", "weight_kg": 4.1},
        "notes": (
            "Yoshimura Japan R-77S titanium full system 110-238-8180 for the "
            "Kawasaki Ninja ZX-25R (2021-2022)"
        ),
    },
    "ARR-PANI-V4R-FULL": {
        "was": {
            "model_name": "Full System Ducati Panigale V4R (1103cc)",
            "type": "full_system",
        },
        "model_name": "Competition Full System Ducati Panigale V4 2025 (71253CP)",
        "type": "full_system",
        "specs": {"material": "titanium"},
        "notes": (
            "Arrow Competition titanium full system 71253CP for the Ducati "
            "Panigale V4 / V4 S (2025 on)"
        ),
    },
    "GPR-EVO4-HIM": {
        "was": {"model_name": "GP Evo4 Himalayan 411/450", "type": "slip-on"},
        "model_name": "Slip-On Himalayan 411 / 450 (Furore Evo4 or Dune, by bike)",
        "type": "slip-on",
        "notes": (
            "GPR slip-on for the Royal Enfield Himalayan: Furore Evo4 for the "
            "411 (2021-2024), Dune for the 450 (2024 on)"
        ),
    },
}


def _loads(v):
    if not v:
        return None
    return json.loads(v) if isinstance(v, str) else v


def renamed_row(
    part_number: str, name: str, notes: str | None, specs: dict, rules: dict | None
):
    """The row's name, notes, specifications and fitment rules after renaming.

    Only a row still written as its old product is renamed (so a second run
    changes nothing). A row with a maker table drops any class power source
    a class list gave it before: its power comes from the table
    (``dyno_source``).
    """
    e = EXHAUST_IDENTITY[part_number]
    specs = dict(specs)
    rules = json.loads(json.dumps(rules)) if rules else rules
    # the seed writes the brand in front of the name; the shipped catalog
    # does not
    was_name = e["was"]["model_name"]
    old_name = name == was_name or (name or "").endswith(" " + was_name)
    if old_name and specs.get("type") == e["was"]["type"]:
        specs["renamed_from"] = dict(e["was"])
    if "renamed_from" in specs:
        name = e["model_name"]
        specs["type"] = e["type"]
        specs.update(e.get("specs") or {})
        if not e["type"].startswith("full"):
            # a slip-on is in no full-system class, so carries no map
            specs.pop("includes_ecu_map", None)
        notes = e["notes"]
        # a row with a named-fitment rule keeps that rule's description
        if rules and part_number not in NAMED_FITMENT:
            rules["description"] = e["notes"]
    if part_number in MAKER_DYNO:
        specs.pop("power_source", None)
    return name, notes, specs, rules


def apply_exhaust_identity(conn, *, min_id: int = 0, dry_run: bool = False) -> dict:
    """Rename the rows in ``EXHAUST_IDENTITY``.

    Run before ``apply_maker_dyno``, which then writes the product's table.
    Only rows with ``id > min_id`` are touched. Idempotent. Returns
    ``{"changed", "unchanged", "missing"}`` (part numbers).
    """
    changed, unchanged, missing = [], [], []
    for pn in EXHAUST_IDENTITY:
        row = conn.execute(
            "SELECT id, model_name, fitment_notes, specifications, fitment_rules "
            "FROM parts WHERE part_number=?",
            (pn,),
        ).fetchone()
        if row is None:
            missing.append(pn)
            continue
        row_id, name, notes, specs_v, rules_v = row
        if row_id <= min_id:
            continue
        specs = _loads(specs_v) or {}
        rules = _loads(rules_v)
        after = renamed_row(pn, name, notes, specs, rules)
        if after == (name, notes, specs, rules):
            unchanged.append(pn)
            continue
        changed.append(pn)
        if not dry_run:
            new_name, new_notes, new_specs, new_rules = after
            conn.execute(
                "UPDATE parts SET model_name=?, fitment_notes=?, specifications=?, "
                "fitment_rules=?, updated_at=CURRENT_TIMESTAMP WHERE id=?",
                (
                    new_name,
                    new_notes,
                    json.dumps(new_specs),
                    json.dumps(new_rules) if new_rules else None,
                    row_id,
                ),
            )
    if not dry_run:
        conn.commit()
    return {"changed": changed, "unchanged": unchanged, "missing": missing}
