"""
MotoQuant — parts rows whose product could not be found or ruled out (Dec 2026)
=============================================================================

Sections 49 and 50 of the mod audit (``reports/mod_audit_2026_12.md``)
removed six exhaust rows after two searches, the second blind, found no such
product. Section 51 re-checked each removal for whether a source that would
show the product could actually be read. Small Indian exhaust makers often
sell only through their own site, marketplaces (Flipkart, Amazon.in,
IndiaMART) and Instagram, and the audit could read none of those for these
makers. A web search that finds nothing does not settle whether such a
seller exists.

* **Red Rooster Performance's "R15 V4" slip-on** stays removed
  (``phantom_parts.py``): its full catalogue and three dealers' Red Rooster
  lists were read, and none has an exhaust for any R15.
* **Red Baron's "Shorty Slip-On Indian 150-250"** and the **KustomHub
  Pulsar NS200**, **TFC Apache RR 310**, **"Daytona Sports" Xtreme 160R** and
  **Trishul CB300R** systems come back, marked unverified: no search found the
  maker or product, but the sites such a seller would use could not be read.

Section 52 put the same question to the 26 small-maker removals of sections
29 and 33 (adventure and cruiser exhausts, two-stroke parts). Twenty stay
removed: a source that would show the product was read and does not. Six come
back:

* **Two Brothers' VMAX 1700 full system**, **Moto Tassinari's VForce 3 cage
  for the RGV250 / NSR250**, **Barikit's RX100 / RX135 reeds** (both removed
  again in section 83) and **RD Stuff's RX jet kit**, marked unverified: the source that would settle them
  could not be read (an empty collection page, robots-refused sites, a seller
  with no web address).
* **HPI's RS 125 ignition kit** (068K057) and **Zeeltronic's NSR250
  ignition and power-valve unit** (PDCI-NS1V), marked "listed": the maker's
  own page lists the product. Each comes back under the real product's name,
  with ``specifications["replaced_from"]`` naming the old row; HPI's fit is
  narrowed to the RS 125, the one bike HPI lists it for.

Section 54 marks a row the audit never removed: **Arrow's "RE 650 Full
System"** (``UNSETTLED_PARTS``). Royal Enfield's own accessory catalogue and
two Royal Enfield dealers' exhaust lists show no Arrow exhaust for any 650
twin (Arrow's one Royal Enfield product is the Himalayan 450's Rally
silencer), but Arrow's own catalogue could not be read, so the row stays,
with its fit and values, marked unverified.

Section 61 marks **Kraftwerks' "C-1 Supercharger Kit"** the same way. No
Kraftwerks product of that name was found, and the only Kraftwerks motorcycle
kit found is its Rotrex-based "HDBlower" for Harley-Davidson Big Twins (a
2014 trade-show report; a dealer listed a 1999-2017 Twin Cam kit), which fits
no catalog bike. Kraftwerks' own site refused automated reads, so the row
stays, with its fit and values, marked unverified.

Section 64 marks **Schnitzer's "Turbo Kit Hayabusa"** the same way. No
Schnitzer Hayabusa turbo kit was found: AC Schnitzer's motorcycle range
found is BMW accessories, and Schnitz Racing's products found are nitrous,
fuel and drag parts. Schnitz Racing's own site returned only its title, so
the row stayed, with its fit and values.

Section 83 settles four of these rows and marks thirteen more. Arrow's brand
list, Barikit's 2023 catalogue and Moto Tassinari's VForce3 model pages could
now be read, and none has the product: the RE 650 system and the two reed
rows are removed (``phantom_parts.py``). The Hayabusa turbo kit is RCC's,
sold by Schnitz Racing: the row is that kit now (``maker_boost_kits.py``).
Thirteen rows from the Duet reads' product leads join ``UNSETTLED_PARTS``:
two searches found no such product, but the maker's own list could not be
read or no page of the maker was found.

A restored row keeps its fit, class gain and unsourced mass change, as it had
before it was removed (bar the section 52 renames), and carries
``specifications["product_check"]``: status "unverified" (or "listed"), the
audit section, and what was and was not read (or where it is listed).
``apply_unverified_parts`` puts a missing row back into an existing catalog
with its old id where that id is free (``ROWS``: the stored values, without
the class and source marks, which the class and mark passes rewrite), and
writes the mark. The seed carries the rows themselves.
``tests/test_unverified_parts.py`` holds them.
"""

from __future__ import annotations

import json

SECTION = "mod audit section 51"
MARK_KEY = "product_check"
STATUS = "unverified"

# part_number -> what was searched, and what could not be read. An entry
# without "audit" is section 51's; one with status "listed" says where the
# maker lists the product instead.
UNVERIFIED_PARTS: dict[str, dict[str, str]] = {
    "RB-SHORTY-IN": {
        "removed_in": "mod audit section 49",
        "searched": (
            "no Red Baron exhaust maker, brand or seller found in web searches "
            "(English and Hindi), forum searches, or IndiaMART directory results"
        ),
        "not_read": (
            "Flipkart, Amazon.in and IndiaMART product pages refused automated "
            "reads; the row names no web address"
        ),
    },
    "KH-EX-NS200-FULL": {
        "removed_in": "mod audit section 50",
        "searched": (
            "no KustomHub exhaust maker or seller found in web, Instagram, "
            "Facebook, JustDial or YouTube results; the NS 200 / RS 200 fit "
            "stands on Barrel Exhaust's 'Rogue' page (section 19)"
        ),
        "not_read": "the row's own site (customhub.in) did not answer",
    },
    "TFC-APACHE310-FULL": {
        "removed_in": "mod audit section 50",
        "searched": (
            "no exhaust maker called TFC found in web, Instagram, Facebook, "
            "JustDial or YouTube results; RR 310 results name Akrapovic and "
            "SC-Project"
        ),
        "not_read": "the row's own site (tfcexhausts.in) did not answer",
    },
    "DYS-XTREME160-FULL": {
        "removed_in": "mod audit section 50",
        "searched": (
            "no maker called Daytona Sports found; Daytona (Japan) and India's "
            "'Daytona' style R15 silencers list nothing for the Xtreme 160R"
        ),
        "not_read": "the row's own site (daytonasports.in) did not answer",
    },
    "TSL-CB300R-SLP": {
        "removed_in": "mod audit section 50",
        "searched": (
            "no motorcycle exhaust maker called Trishul found; trishul.in is a "
            "construction machinery dealer, and the Pune Trishul in IndiaMART "
            "results (Trishul Engineers) makes industrial silencers"
        ),
        "not_read": "Trishul Engineers' IndiaMART pages refused automated reads",
    },
    "TBR-VMAX1700-M1FS": {
        "removed_in": "mod audit section 29",
        "audit": "mod audit section 52",
        "searched": (
            "Two Brothers' instruction-sheet list (twobros.com) has one 'Yamaha "
            "V-Max Full System', year 'All' (header 005-2401N, right-side "
            "canister), without saying which V-Max; eBay's VMAX 1700 exhaust "
            "listings and RevZilla / Cycle Gear show no Two Brothers system"
        ),
        "not_read": (
            "twobros.com's Yamaha product collections returned empty pages, so "
            "the sheet cannot be tied to the VMAX 1700 or the 1985-2007 V-Max "
            "1200"
        ),
    },
    "RDS-JET-RX": {
        "removed_in": "mod audit section 33",
        "audit": "mod audit section 52",
        "searched": (
            "no seller called RD Stuff found in web results by the audit or by two "
            "blind readers"
        ),
        "not_read": (
            "the row names no web address; the marketplaces and social pages such "
            "a seller would use could not be read"
        ),
    },
    "HPI-STATOR-RS-GP": {
        "removed_in": "mod audit section 33",
        "audit": "mod audit section 52",
        "status": "listed",
        "listed": (
            "HPI (Horse Power Ignition, Belgium) webshop, Aprilia RS 125 "
            "1996-2005: 068K057 inner-rotor ignition kit, EUR 188 (also 210K057 "
            "ignition and lighting EUR 195, CD8101D digital CDI EUR 185, G811 "
            "generator EUR 95); its RS 250 1998-2004 page lists only the RR825 "
            "regulator; Treatland (USA) sells it for the RS125 1996-2005 "
            "(section 83)"
        ),
        "url": (
            "https://webshop.hpi.be/product-categorie/brand/aprilia/roadbike/"
            "rs125-1996-2005/"
        ),
    },
    "ZT-PPV-RCV-MC21": {
        "removed_in": "mod audit section 33",
        "audit": "mod audit section 52",
        "status": "listed",
        "listed": (
            "Zeeltronic's PDCI-NS1V page: programmable DC-CDI and power-valve "
            "controller, supported bikes Honda RS250 and NSR250, with a wiring "
            "diagram for the NSR250 MC21; no price printed; TYGA Performance "
            "Europe sells it for the MC21 at EUR 319 before VAT (section 83)"
        ),
        "url": "https://www.zeeltronic.com/page/PDCI-NS1V.php",
    },
}

# Rows the audit never removed whose product it could neither find nor rule
# out, because the maker's own catalogue could not be read (section 54). They
# keep their fit and values and carry the same mark, without "removed_in".
UNSETTLED_PARTS: dict[str, dict[str, str]] = {
    "KW-C1-KIT": {
        "audit": "mod audit section 61",
        "searched": (
            "no Kraftwerks 'C-1' kit and no Kraftwerks kit for a catalog bike "
            "found: CARiD's Kraftwerks superchargers (5 Rotrex car kits and "
            "parts); the one Kraftwerks motorcycle kit found is the Rotrex C15 "
            "'HDBlower' for Harley-Davidson Big Twins (American Motorcycle "
            "Design, July 2014; a dealer listed 150-16-1000C for 1999-2017 Twin "
            "Cams)"
        ),
        "not_read": (
            "kraftwerksusa.com refused automated reads (robots.txt); the "
            "dealer's Twin Cam kit page returned an error; the row names no "
            "product code or web address"
        ),
    },
    # section 83: the Duet reads' leads whose settling source could not be read
    "SLX-NS200-ORG": {
        "audit": "mod audit section 83",
        "searched": (
            "no Surflex clutch kit for the Pulsar NS200 found by two searches; no "
            "dealer page names one"
        ),
        "not_read": ("surflex.it (its robots.txt could not be read)"),
    },
    "SLX-RE650-ORG": {
        "audit": "mod audit section 83",
        "searched": (
            "no Surflex clutch kit for a Royal Enfield 650 twin found by two searches;"
            " no dealer page names one"
        ),
        "not_read": ("surflex.it (its robots.txt could not be read)"),
    },
    "PCR-PANIV4R-AF": {
        "audit": "mod audit section 83",
        "searched": (
            "no Pipercross filter for the Panigale V4 or V4 R found by two searches; "
            "the V4 filters found are BMC's, MWR's, DNA's, K&N's and Sprint Filter's"
        ),
        "not_read": (
            "pipercross.com's product pages would not load, so its application list "
            "was not read"
        ),
    },
    "YSS-APACHE310-REAR": {
        "audit": "mod audit section 83",
        "searched": (
            "no YSS shock for the TVS Apache RR 310 found by two searches; YSS lists "
            "shocks for the related BMW G 310 R (MU456) and G 310 GS"
        ),
        "not_read": (
            "YSS's Indian importer's product list (LRL Motors) loaded without its "
            "products"
        ),
    },
    "KYB-NS200-REAR": {
        "audit": "mod audit section 83",
        "searched": (
            "KYB Europe's 2026 motorcycle catalogue, read to the end, has no Bajaj; "
            "the Pulsar NS200 shocks two searches found are other brands', mainly "
            "Endurance's"
        ),
        "not_read": ("KYB's ranges for India and Latin America"),
    },
    "NSF-PANIV4R-QS": {
        "audit": "mod audit section 83",
        "searched": (
            "no motorcycle quickshifter maker called Nextshift found by two searches"
        ),
        "not_read": ("the row's own site (nextshift.in) did not answer"),
    },
    "GPTECH-QS-V4": {
        "audit": "mod audit section 83",
        "searched": (
            "no GP-Tech quickshifter for a Ducati V4 found by two searches; the V4 "
            "quickshifters found are Cordona's and Domino / Tommaselli's"
        ),
        "not_read": (
            "no page of the maker could be opened; the row names no web address"
        ),
    },
    "SPE-GSXR1K-QS": {
        "audit": "mod audit section 83",
        "searched": (
            "no quickshifter maker called SP Engineering found by two searches; SP "
            "Electronics (Italy) makes quickshifters, and HealTech's is listed for the"
            " GSX-R1000"
        ),
        "not_read": (
            "SP Electronics' product list for the GSX-R1000; the row names no web "
            "address"
        ),
    },
    "HM-QS-VT": {
        "audit": "mod audit section 83",
        "searched": (
            "no HM quickshifter kit for a V-twin cruiser found by two searches; the "
            "kits found are for sport bikes, and Dynojet lists a stand-alone "
            "quickshifter for the Indian Scout 2015-2019"
        ),
        "not_read": ("hmquickshifter.com's pages refused to load"),
    },
    "FCC-TD-RE650": {
        "audit": "mod audit section 83",
        "searched": (
            "no FCC twin-disc clutch for a Royal Enfield 650 twin found by two "
            "searches; the bike has a wet multi-plate slip-assist clutch, and Rekluse "
            "sells the RadiusX and TorqDrive for it"
        ),
        "not_read": (
            "FCC's own aftermarket list (a dealer's FCC list was read in part)"
        ),
    },
    "MR-DRAG-VALVE": {
        "audit": "mod audit section 83",
        "searched": (
            "no maker called MaxRace found by two searches; the drag fork valves found"
            " are Race Tech's, K-Tech's and Penske's"
        ),
        "not_read": ("no page of the maker was found; the row names no web address"),
    },
    "HDM-SKID-ADV": {
        "audit": "mod audit section 83",
        "searched": (
            "no maker called Heddingham found by two searches; the skid plates found "
            "are SW-Motech's, AltRider's and Touratech's"
        ),
        "not_read": ("no page of the maker was found; the row names no web address"),
    },
    "LIP-520-120-STD": {
        "audit": "mod audit section 83",
        "searched": (
            "no chain brand called LIPL or Lipi found by two searches; IndiaMART's "
            "motorcycle chain page names DID, Rolon, DAP, SKSP and Hero Rockman"
        ),
        "not_read": (
            "the seller pages of Indian marketplaces; the row names no web address"
        ),
    },
}

# The rows as they stood in the catalog before sections 29, 33, 49 and 50
# removed them (section 52's two listed rows under their real names), without
# the class gain's power_source and the unsourced mark (the class and mark
# passes write those).
ROWS: dict[str, dict] = {
    "RB-SHORTY-IN": {
        "id": 238,
        "category": "exhaust",
        "brand": "Red Baron",
        "model_name": "Shorty Slip-On Indian 150-250",
        "fitment_rules": {
            "tier": "family",
            "match": {
                "manufacturers": [
                    "Bajaj",
                    "TVS",
                    "Yamaha",
                    "Honda",
                    "Hero",
                    "KTM",
                    "Husqvarna",
                ],
                "displacement_min_cc": 150,
                "displacement_max_cc": 250,
                "stroke_type": 4,
            },
            "description": "Red Baron shorty slip-on for Indian 150-250cc",
        },
        "compatible_bikes": None,
        "fitment_universal": 0,
        "fitment_notes": None,
        "specifications": {
            "type": "slip-on",
            "material": "SS",
        },
        "param_overrides": None,
        "param_deltas": {"chassis.dry_mass_kg": -1.8},
        "param_multipliers": {
            "engine.peak_power_hp": 1.053,
            "engine.peak_torque_nm": 1.053,
        },
        "price_inr": 8500.0,
        "price_usd": None,
        "mrp_inr": None,
        "retailer": "Red Baron India",
        "retailer_url": None,
        "availability": "in_stock",
        "estimated_delivery_days": None,
        "last_price_check": "2026-04-27",
    },
    "KH-EX-NS200-FULL": {
        "id": 467,
        "category": "exhaust",
        "brand": "KustomHub",
        "model_name": "Full System Bajaj Pulsar NS200 (200cc)",
        "fitment_rules": {
            "tier": "family",
            "match": {
                "manufacturers": ["Bajaj"],
                "displacement_min_cc": 195,
                "displacement_max_cc": 210,
                "engine_configs": ["I1"],
                "chain_pitch": "520",
                "models": [
                    "Pulsar NS200 (2012-2016)",
                    "Pulsar NS 200 (2017-2020)",
                    "Pulsar NS200 BS6 (2020-2026)",
                    "Pulsar RS 200 (2015-2024)",
                ],
            },
            "description": "Pulsar NS 200 full system: Pulsar NS 200 and RS 200 (the maker's fitment)",
        },
        "compatible_bikes": None,
        "fitment_universal": 0,
        "fitment_notes": None,
        "specifications": {
            "type": "full_system",
            "material": "stainless_steel",
            "weight_kg": 3.2,
        },
        "param_overrides": None,
        "param_deltas": {"chassis.dry_mass_kg": -3.1},
        "param_multipliers": {
            "engine.peak_power_hp": 1.053,
            "engine.peak_torque_nm": 1.053,
        },
        "price_inr": 22500.0,
        "price_usd": None,
        "mrp_inr": 26000.0,
        "retailer": "KustomHub",
        "retailer_url": None,
        "availability": "in_stock",
        "estimated_delivery_days": 2,
        "last_price_check": "2026-04-27",
    },
    "TFC-APACHE310-FULL": {
        "id": 480,
        "category": "exhaust",
        "brand": "TFC",
        "model_name": "Full System TVS Apache RR 310",
        "fitment_rules": {
            "tier": "family",
            "match": {
                "manufacturers": ["TVS"],
                "displacement_min_cc": 305,
                "displacement_max_cc": 315,
                "engine_configs": ["I1"],
                "chain_pitch": "520",
                "categories": ["sport"],
            },
        },
        "compatible_bikes": None,
        "fitment_universal": 0,
        "fitment_notes": None,
        "specifications": {
            "type": "full_system",
            "material": "stainless_steel",
            "weight_kg": 2.8,
        },
        "param_overrides": None,
        "param_deltas": {"chassis.dry_mass_kg": -2.5},
        "param_multipliers": {
            "engine.peak_power_hp": 1.053,
            "engine.peak_torque_nm": 1.053,
        },
        "price_inr": 24500.0,
        "price_usd": None,
        "mrp_inr": 28000.0,
        "retailer": "TFC",
        "retailer_url": None,
        "availability": "in_stock",
        "estimated_delivery_days": 5,
        "last_price_check": "2026-04-27",
    },
    "DYS-XTREME160-FULL": {
        "id": 481,
        "category": "exhaust",
        "brand": "Daytona Sports",
        "model_name": "Daytona Full System Hero Xtreme 160R (160cc)",
        "fitment_rules": {
            "tier": "family",
            "match": {
                "manufacturers": ["Hero"],
                "displacement_min_cc": 155,
                "displacement_max_cc": 165,
                "engine_configs": ["I1"],
            },
        },
        "compatible_bikes": None,
        "fitment_universal": 0,
        "fitment_notes": None,
        "specifications": {
            "type": "full_system",
            "material": "mild_steel",
            "weight_kg": 2.5,
        },
        "param_overrides": None,
        "param_deltas": {"chassis.dry_mass_kg": -1.9},
        "param_multipliers": {
            "engine.peak_power_hp": 1.053,
            "engine.peak_torque_nm": 1.053,
        },
        "price_inr": 9500.0,
        "price_usd": None,
        "mrp_inr": 11000.0,
        "retailer": "Daytona Sports (Chennai)",
        "retailer_url": None,
        "availability": "in_stock",
        "estimated_delivery_days": 3,
        "last_price_check": "2026-04-27",
    },
    "TSL-CB300R-SLP": {
        "id": 482,
        "category": "exhaust",
        "brand": "Trishul",
        "model_name": "Slip-On Honda CB300R (286cc)",
        "fitment_rules": {
            "tier": "family",
            "match": {
                "manufacturers": ["Honda"],
                "displacement_min_cc": 280,
                "displacement_max_cc": 290,
                "engine_configs": ["I1"],
                "chain_pitch": "520",
                "categories": ["naked"],
            },
        },
        "compatible_bikes": None,
        "fitment_universal": 0,
        "fitment_notes": None,
        "specifications": {
            "type": "slip_on",
            "material": "stainless_steel",
            "weight_kg": 1.9,
        },
        "param_overrides": None,
        "param_deltas": {"chassis.dry_mass_kg": -2.1},
        "param_multipliers": {
            "engine.peak_power_hp": 1.053,
            "engine.peak_torque_nm": 1.053,
        },
        "price_inr": 16500.0,
        "price_usd": None,
        "mrp_inr": 19000.0,
        "retailer": "Trishul (Pune)",
        "retailer_url": None,
        "availability": "in_stock",
        "estimated_delivery_days": 2,
        "last_price_check": "2026-04-27",
    },
    "TBR-VMAX1700-M1FS": {
        "id": 323,
        "category": "exhaust",
        "brand": "Two Brothers Racing",
        "model_name": "Two Brothers V-Max Full System VMAX 1700",
        "fitment_rules": {
            "tier": "family",
            "match": {
                "manufacturers": ["Yamaha"],
                "engine_configs": ["V4"],
                "displacement_min_cc": 1670,
                "displacement_max_cc": 1690,
            },
            "description": "Two Brothers V-Max full system for the Yamaha VMAX 1700",
        },
        "compatible_bikes": None,
        "fitment_universal": 0,
        "fitment_notes": "Two Brothers V-Max full system for the Yamaha VMAX 1700",
        "specifications": {
            "type": "full_system",
            "material": "aluminum",
            "weight_kg": 5.8,
        },
        "param_overrides": None,
        "param_deltas": {
            "engine.peak_power_hp": 7.5,
            "engine.peak_torque_nm": 5.2,
        },
        "param_multipliers": None,
        "price_inr": 128000.0,
        "price_usd": None,
        "mrp_inr": 128000.0,
        "retailer": None,
        "retailer_url": None,
        "availability": "in_stock",
        "estimated_delivery_days": None,
        "last_price_check": "2026-04-27",
    },
    "ZT-PPV-RCV-MC21": {
        "id": 446,
        "category": "ecu",
        "brand": "Zeeltronic",
        "model_name": "PDCI-NS1V Programmable Ignition + Power Valve Controller Honda NSR250",
        "fitment_rules": {
            "tier": "family",
            "match": {
                "manufacturers": ["Honda"],
                "engine_configs": ["I2", "V2"],
                "displacement_min_cc": 245,
                "displacement_max_cc": 260,
                "stroke_type": 2,
                "models": ["NSR250R SP (1990-1993)"],
            },
            "description": "Zeeltronic PDCI-NS1V programmable ignition with power-valve control for the Honda NSR250 (MC21) two-stroke",
        },
        "compatible_bikes": None,
        "fitment_universal": 0,
        "fitment_notes": "Zeeltronic PDCI-NS1V programmable ignition with power-valve control for the Honda NSR250 (MC21) two-stroke",
        "specifications": {
            "type": "programmable_powervalve_controller",
            "valve_system": "HPP_RC_Valve",
            "stroke_type": 2,
            "controls": ["ignition", "power_valve"],
            "product_code": "PDCI-NS1V",
            "compatible": ["NSR250", "RS250"],
            "price_estimated": True,
            "price_basis": "no price printed for the PDCI-NS1V; EUR 466.65 is the regular price of the PDCI-20V (RGV250 / RS250) at Moto Racing Shop",
            "replaced_from": {
                "part_number": "ZT-PPV-RCV-MC21",
                "brand": "Zeeltronic",
                "model_name": "RC-Valve Controller NSR250R MC21",
                "reason": "Zeeltronic sells no stand-alone RC-Valve controller; its NSR250 unit is the PDCI-NS1V ignition with power-valve control",
                "audit": "mod audit section 52",
            },
        },
        "param_overrides": {
            "engine.powervalve": True,
        },
        "param_deltas": None,
        "param_multipliers": {
            "engine.peak_power_hp": 1.03,
            "engine.peak_torque_nm": 1.03,
        },
        "price_inr": 71108.08,
        "price_usd": None,
        "mrp_inr": 71108.08,
        "retailer": "Zeeltronic",
        "retailer_url": "https://www.zeeltronic.com/page/PDCI-NS1V.php",
        "availability": "import_only",
        "estimated_delivery_days": 14,
        "last_price_check": "2026-12-16",
    },
    "RDS-JET-RX": {
        "id": 453,
        "category": "fuel_system",
        "brand": "RD Stuff",
        "model_name": "Performance Jet Kit RX100 / RX135",
        "fitment_rules": {
            "tier": "family",
            "match": {
                "manufacturers": ["Yamaha"],
                "engine_configs": ["I1"],
                "displacement_min_cc": 95,
                "displacement_max_cc": 140,
                "stroke_type": 2,
            },
            "description": "RD Stuff jet kit for RX100/RX135 — Indian drag-scene standard",
        },
        "compatible_bikes": None,
        "fitment_universal": 0,
        "fitment_notes": "RD Stuff jet kit for RX100/RX135 — Indian drag-scene standard",
        "specifications": {
            "type": "jet_kit",
            "stage": 1,
            "carb": "Mikuni_VM_20mm",
            "stroke_type": 2,
        },
        "param_overrides": None,
        "param_deltas": None,
        "param_multipliers": {
            "engine.peak_power_hp": 1.018,
        },
        "price_inr": 2800.0,
        "price_usd": None,
        "mrp_inr": 2800.0,
        "retailer": "RD Stuff India",
        "retailer_url": None,
        "availability": "in_stock",
        "estimated_delivery_days": 3,
        "last_price_check": "2026-04-27",
    },
    "HPI-STATOR-RS-GP": {
        "id": 459,
        "category": "ecu",
        "brand": "HPI",
        "model_name": "068K057 Inner-Rotor Ignition Kit (rotor, stator, CDI) Aprilia RS 125",
        "fitment_rules": {
            "tier": "family",
            "match": {
                "manufacturers": ["Aprilia"],
                "engine_configs": ["I1", "V2"],
                "displacement_min_cc": 120,
                "displacement_max_cc": 260,
                "stroke_type": 2,
                "models": ["RS125 (1995-2012)"],
            },
            "description": "HPI 068K057 inner-rotor ignition kit (rotor, stator, analogue CDI) for the Aprilia RS 125 two-stroke",
        },
        "compatible_bikes": None,
        "fitment_universal": 0,
        "fitment_notes": "HPI 068K057 inner-rotor ignition kit (rotor, stator, analogue CDI) for the Aprilia RS 125 two-stroke",
        "specifications": {
            "type": "race_stator_cdi_combo",
            "stroke_type": 2,
            "product_code": "068K057",
            "includes": ["inner rotor", "stator", "analogue CDI"],
            "compatible": ["RS125"],
            "price_printed": "EUR 188.00 (as listed)",
            "replaced_from": {
                "part_number": "HPI-STATOR-RS-GP",
                "brand": "HPI Racing",
                "model_name": "Stator + CDI RS125 / RS250",
                "reason": "HPI's RS 125 kit is the 068K057 inner-rotor ignition with an analogue (not programmable) CDI; it lists no ignition for the RS 250",
                "audit": "mod audit section 52",
            },
        },
        "param_overrides": None,
        "param_deltas": None,
        "param_multipliers": {
            "engine.peak_power_hp": 1.025,
        },
        "price_inr": 28841.49,
        "price_usd": None,
        "mrp_inr": 28841.49,
        "retailer": "HPI (Horse Power Ignition)",
        "retailer_url": "https://webshop.hpi.be/product-categorie/brand/aprilia/roadbike/rs125-1996-2005/",
        "availability": "import_only",
        "estimated_delivery_days": 21,
        "last_price_check": "2026-12-16",
    },
}


_JSON_COLS = (
    "fitment_rules",
    "compatible_bikes",
    "specifications",
    "param_overrides",
    "param_deltas",
    "param_multipliers",
)
_COLS = (
    "brand",
    "model_name",
    "fitment_rules",
    "compatible_bikes",
    "fitment_universal",
    "fitment_notes",
    "specifications",
    "param_overrides",
    "param_deltas",
    "param_multipliers",
    "price_inr",
    "price_usd",
    "mrp_inr",
    "retailer",
    "retailer_url",
    "availability",
    "estimated_delivery_days",
    "last_price_check",
)


def mark(pn: str) -> dict:
    """The ``product_check`` mark of a restored or unsettled row."""
    e = UNVERIFIED_PARTS[pn] if pn in UNVERIFIED_PARTS else UNSETTLED_PARTS[pn]
    m = {
        "status": e.get("status", STATUS),
        "audit": e.get("audit", SECTION),
    }
    for key in ("removed_in", "searched", "not_read", "listed", "url"):
        if key in e:
            m[key] = e[key]
    return m


def _loads(v):
    if v is None or isinstance(v, dict):
        return v
    return json.loads(v)


def _restore(conn, pn: str) -> int:
    r = ROWS[pn]
    cat = conn.execute(
        "SELECT id FROM parts_categories WHERE name = ?", (r["category"],)
    ).fetchone()[0]
    taken = conn.execute("SELECT 1 FROM parts WHERE id = ?", (r["id"],)).fetchone()
    values = [
        json.dumps(r[c]) if c in _JSON_COLS and r[c] is not None else r[c]
        for c in _COLS
    ]
    cols = ["category_id", "part_number", *_COLS]
    if not taken:
        cols.insert(0, "id")
        values = [r["id"], cat, pn, *values]
    else:
        values = [cat, pn, *values]
    cur = conn.execute(
        f"INSERT INTO parts ({', '.join(cols)}) "
        f"VALUES ({', '.join('?' for _ in cols)})",
        values,
    )
    return r["id"] if not taken else cur.lastrowid


def apply_unverified_parts(conn, *, min_id: int = 0, dry_run: bool = False) -> dict:
    """Put back each row in ``UNVERIFIED_PARTS`` that the catalog lacks, and
    write its ``product_check`` mark; write the mark on each row of
    ``UNSETTLED_PARTS`` the catalog has.

    Only rows with ``id > min_id`` are marked (a seed on a populated catalog
    passes its protected-id ceiling). Idempotent. Returns ``{"restored",
    "marked", "unchanged"}`` (part numbers).
    """
    restored, marked, unchanged = [], [], []
    for pn in (*UNVERIFIED_PARTS, *UNSETTLED_PARTS):
        row = conn.execute(
            "SELECT id, specifications FROM parts WHERE part_number = ?", (pn,)
        ).fetchone()
        if row is None and pn in UNSETTLED_PARTS:
            continue
        if row is None:
            restored.append(pn)
            if dry_run:
                continue
            pid = _restore(conn, pn)
            row = (pid, json.dumps(ROWS[pn]["specifications"]))
        if row[0] <= min_id:
            continue
        specs = _loads(row[1]) or {}
        if specs.get(MARK_KEY) == mark(pn):
            unchanged.append(pn)
            continue
        marked.append(pn)
        if not dry_run:
            specs[MARK_KEY] = mark(pn)
            conn.execute(
                "UPDATE parts SET specifications=?, updated_at=CURRENT_TIMESTAMP "
                "WHERE id=?",
                (json.dumps(specs), row[0]),
            )
    if not dry_run:
        conn.commit()
    return {"restored": restored, "marked": marked, "unchanged": unchanged}
