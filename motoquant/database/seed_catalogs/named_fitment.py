"""
MotoQuant — bike-named parts fit the bikes they are sold for (Dec 2026)
=====================================================================

Many catalog rows are named for one bike ("Slip-On BMW R1250GS", "Air Filter
BMW M1000RR") but fit by a family rule of maker, engine layout and
displacement, which also reaches other models with the same engine size. The
December 2026 mod audit (``reports/mod_audit_2026_12.md``, sections 8 and 19)
listed those fits; this module narrows the rows whose maker's fitment list
could be read.

The rule: a row keeps the bikes it is named for, and the bikes the maker's
fitment list for that product names. It loses a bike that neither names, and
a named bike for which the maker sells a different part number. Every list
was read twice, the second time by a reader that had only the urls
(``scripts/mod_evidence_2026_12.json``, "named_fitment").

* **S&S Grand National and Vance & Hines Hi-Output 2-into-1** cruiser
  systems (V-twin cruisers and tourers from 800 cc) also fitted the Ducati
  Diavel 1260 S and the Moto Guzzi V100 Mandello S. S&S lists Grand National
  systems for Harley-Davidson and Indian only, Vance & Hines sells the
  Hi-Output 2-into-1 "for Harley", and the rows' own rule text names
  Harley-Davidson and Indian.
* **SC-Project YZF-R1 full system** also fitted the FZ1 Fazer, for which
  SC-Project sells its own silencers (Y03A-01C, Y03A-01T, Y03A-21A).
* **Remus R 1250 GS slip-on** also fitted the R 1250 RT: Remus lists the GS
  silencer for the R 1200 GS / R 1250 GS / Adventure and sells the RT its
  own (64583 088119).
* **DNA M 1000 RR air filter** (DNA P-BM10S20-0R fits the S 1000 RR from
  2019, the M 1000 RR 2021-24 and the M 1000 XR) also fitted the 2015-18
  S 1000 RR and the 2025 M 1000 RR, which take other DNA filters, and the
  HP4 Race, which no list names.
* **Arrow S 1000 RR Pro-Race full system** (Arrow 71204CP, S 1000 RR from
  2019) also fitted the M 1000 RR, the HP4 Race and the M 1000 XR.
* **BMC Pulsar NS200 air filter** (BMC FM828/20: Pulsar 200 NS / AS,
  2012-2019) also fitted the Pulsar RS 200 and the air-cooled Pulsar 200 of
  2007-12.
* **KustomHub Pulsar NS200 full system** also fitted the 2007-12 Pulsar 200,
  an air-cooled two-valve engine no NS200 system lists (an NS200 system is
  sold for the RS 200 too, so that fit stays).
* **GPR Himalayan 411 / 450 slip-on** also fitted the Scram 411, 440 and
  450; GPR sells the Scram 411 its own silencers and lists none for the
  Scram 440 or 450.

``models`` in a family rule is the exact catalog model name
(``parts/compatibility.py``). Rows named for one bike whose maker list could
not be read keep their rule and are listed in the report as leads.
"""

from __future__ import annotations

import json

_CRUISER_MAKERS = ["Harley-Davidson", "Indian"]
_NS200 = [
    "Pulsar NS200 (2012-2016)",
    "Pulsar NS 200 (2017-2024)",
    "Pulsar NS200 BS6 (2020-2026)",
]

# part_number -> what the family match gains ("add"), the product's fitment
# as the maker's list states it ("fits"), and the pages read ("urls").
NAMED_FITMENT: dict[str, dict] = {
    "SS-GN-CRUISE": {
        "add": {"manufacturers": _CRUISER_MAKERS},
        "fits": (
            "S&S Grand National systems: Harley-Davidson and Indian V-twin "
            "cruisers and tourers from 800 cc"
        ),
        "urls": [
            "https://partsgiant.com/p359341-s-and-s-grand-national-2-into-2-"
            "exhaust-system?r=b-31964",
            "https://www.partsgiant.com/p419502-s-and-s-grand-national-2-into-1-"
            "exhaust-system",
        ],
    },
    "VH-HO-2IN1": {
        "add": {"manufacturers": _CRUISER_MAKERS},
        "fits": (
            "Vance & Hines Hi-Output 2-into-1: Harley-Davidson and Indian "
            "V-twin cruisers and tourers from 800 cc"
        ),
        "urls": [
            "https://www.revzilla.com/motorcycle/vance-hines-stainless-hi-"
            "output-2-into-1-exhaust-for-harley",
        ],
    },
    "SCP-R1-FULL": {
        "add": {
            "models": [
                "YZF-R1 4C8",
                "YZF-R1 (2002-2003)",
                "YZF-R1 (2004-2006)",
                "YZF-R1 (2007-2008)",
                "YZF-R1 (2009-2014)",
            ]
        },
        "fits": "SC-Project YZF-R1 system: YZF-R1 only (the FZ1 Fazer has its own)",
        "urls": [
            "https://dealer.sc-project.com/en/brands/yamaha/yzf-r1-2015-2016-r1m",
            "https://dealer.sc-project.com/en/brands/yamaha/fz1-fazer-2006-2016",
        ],
    },
    "REM-R1250GS-SLP": {
        "add": {"models": ["R 1250 GS (2019-2025)"]},
        "fits": "Remus R 1250 GS slip-on: R 1200 GS / R 1250 GS / Adventure",
        "urls": [
            "https://www.revzilla.com/motorcycle/remus-hexacone-slip-on-exhaust-"
            "bmw-r1200gs-r1250gs-adventure-2013-2022",
            "https://www.happy-trail.com/remus-2019-bmw-r-1250-rt-black-hawk-"
            "stainless-steel-race-slip-on-64583-088119.html",
        ],
    },
    "DNA-M1KRR-AF": {
        "add": {
            "models": [
                "S 1000 RR (2019-2024)",
                "M1000RR (2021-2024)",
                "M 1000 XR (2024-2026)",
            ]
        },
        "fits": (
            "DNA P-BM10S20-0R: S 1000 RR 2019 on, M 1000 RR 2021-2024, "
            "M 1000 XR 2024 on (also S 1000 R, M 1000 R, S 1000 XR)"
        ),
        "urls": [
            "https://www.cyclegear.com/parts/dna-air-filter-bmw-s1000rr-s1000r-"
            "m1000rr-m1000xr-s1000xr-2019-2025",
            "https://bt-moto.com/product/19-26-bmw-s1000rrrxr-dna-high-flow-air-filter",
        ],
    },
    "AR-S1KRR-PR": {
        "add": {"models": ["S 1000 RR (2015-2018)", "S 1000 RR (2019-2024)"]},
        "fits": "Arrow S 1000 RR Pro-Race full system (71204CP: S 1000 RR 2019-2024)",
        "urls": ["https://www.hurtlegear.com.au/71204CP"],
    },
    "BMC-NS200-AF": {
        "add": {"models": list(_NS200)},
        "fits": "BMC FM828/20: Pulsar 200 NS / AS, 2012-2019",
        "urls": [
            "https://www.bmcairfilters.com/en/products/engine-filter/bike/panel/"
            "fm828-20",
            "https://underthehood.co.in/products/bmc-air-filter-fm828-20-bajaj-"
            "pulsar-ns200-bs3-bs4-as200-jl581009",
        ],
    },
    "KH-EX-NS200-FULL": {
        "add": {"models": [*_NS200, "Pulsar RS 200 (2015-2024)"]},
        "fits": "Pulsar NS 200 full system: Pulsar NS 200 and RS 200",
        "urls": ["https://lrlmotors.com/products/rogue-for-pulsar-200-ns-rs"],
    },
    "GPR-EVO4-HIM": {
        "add": {"models": ["Himalayan 411 (2016-2023)", "Himalayan 450 (2024)"]},
        "fits": "GPR Himalayan slip-on: Himalayan 411 / 450 (Scram 411 has its own)",
        "urls": [
            "https://www.brixiamoto.com/en/gpr-motorcycle-exhaust-silencer-e5-"
            "roy-9-cat-albe5-1598474.html",
        ],
    },
}


def _loads(v):
    if not v:
        return {}
    return json.loads(v) if isinstance(v, str) else dict(v)


def named_fitment(part_number: str, rules: dict | None) -> dict | None:
    """The row's family rule with the maker's list applied.

    The family match is kept and gains the keys in ``add``; the description
    states the maker's fitment. A row whose rules are not a family match is
    returned unchanged.
    """
    f = NAMED_FITMENT[part_number]
    if not rules or rules.get("tier") != "family":
        return rules
    out = json.loads(json.dumps(rules))
    match = out.setdefault("match", {})
    for key, value in f["add"].items():
        match[key] = list(value)
    out["description"] = f"{f['fits']} (the maker's fitment)"
    return out


def apply_named_fitment(conn, *, min_id: int = 0, dry_run: bool = False) -> dict:
    """Narrow the rows in ``NAMED_FITMENT`` to the maker's fitment.

    Only rows with ``id > min_id`` are touched. Idempotent. Returns
    ``{"changed", "unchanged", "missing"}`` (part numbers).
    """
    changed, unchanged, missing = [], [], []
    for pn in NAMED_FITMENT:
        rows = conn.execute(
            "SELECT id, fitment_rules FROM parts WHERE part_number = ?", (pn,)
        ).fetchall()
        if not rows:
            missing.append(pn)
            continue
        for row_id, rules_json in rows:
            if row_id <= min_id:
                continue
            before = _loads(rules_json)
            after = named_fitment(pn, before)
            if after == before:
                unchanged.append(pn)
                continue
            changed.append(pn)
            if not dry_run:
                conn.execute(
                    "UPDATE parts SET fitment_rules=?, "
                    "updated_at=CURRENT_TIMESTAMP WHERE id=?",
                    (json.dumps(after), row_id),
                )
    if not dry_run:
        conn.commit()
    return {"changed": changed, "unchanged": unchanged, "missing": missing}
