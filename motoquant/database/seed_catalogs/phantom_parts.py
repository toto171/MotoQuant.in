"""
MotoQuant — parts rows with no real product behind them (Dec 2026)
=================================================================

The December 2026 mod audit (``reports/mod_audit_2026_12.md``, section 27)
found catalog rows that name a product its maker does not sell. Each was
looked for twice, the second time by a fresh reader given only the maker,
product and bike (``scripts/mod_evidence_2026_12.json``, "phantom_parts");
neither search found the product. Following the owner's rule for catalog
bikes with no real bike behind them (``scripts/patch_2026_12_01_remove_phantoms.py``),
these rows are removed: the seed sources carry a tombstone comment where each
row was, and ``scripts/patch_2026_12_15_remove_phantom_parts.py`` deletes them
from an existing database. To restore one, put its seed entry back from git
history and drop it from ``REMOVED_PARTS``.

Rows whose maker does sell a related product under another name are renamed
to it instead (not here).
"""

from __future__ import annotations

# part_number -> (what the row claimed, why it goes)
REMOVED_PARTS: dict[str, tuple[str, str]] = {
    "AKR-RE650-SLP": (
        "Akrapovic slip-on, Royal Enfield Interceptor 650 (and the other 650 twins)",
        "no Akrapovic exhaust for any Royal Enfield 650 found; RE 650 slip-ons "
        "are sold by S&S (Royal Enfield's partner), LeoVince, SC-Project, GPR",
    ),
    "AKR-SO-AEROX": (
        "Akrapovic race slip-on, Yamaha Aerox 155",
        "no Akrapovic exhaust for the Aerox / NVX 155 found (Akrapovic's Yamaha "
        "scooter line is X-MAX, TMAX, Tricity); only unbranded 'Akrapovic' copies",
    ),
    "KN-RC2910-R1": (
        "K&N 'Power Kit RC-2910', Yamaha YZF-R1",
        "no K&N part RC-2910 found; K&N's RC numbers are universal clamp-on "
        "filters and its R1 elements are YA- numbers (YA-1004, YA-1007, YA-1015)",
    ),
    "PRM-HAYABUSA-INT": (
        "'ProRam' intake system, Suzuki Hayabusa",
        "no ProRam Hayabusa intake and no ProRam / Pro-Ram intake brand found",
    ),
    "SS-STEALTH-X440": (
        "S&S Stealth air cleaner, Harley-Davidson X440",
        "S&S lists Stealth air cleaners for Harley Big Twins, Sportsters, Street "
        "500/750 and Milwaukee-Eight only; nothing for the X440",
    ),
}


def remove_phantom_parts(conn, *, dry_run: bool = False) -> dict:
    """Delete the rows in ``REMOVED_PARTS`` and their price records.

    Rows are found by part number, so a fresh seed (which no longer carries
    them) finds nothing. Idempotent. Returns ``{"removed", "absent",
    "prices_deleted"}``.
    """
    removed, absent, prices = [], [], 0
    for pn in REMOVED_PARTS:
        ids = [
            r[0]
            for r in conn.execute("SELECT id FROM parts WHERE part_number = ?", (pn,))
        ]
        if not ids:
            absent.append(pn)
            continue
        removed.append(pn)
        if dry_run:
            continue
        for pid in ids:
            prices += conn.execute(
                "DELETE FROM part_prices WHERE part_id = ?", (pid,)
            ).rowcount
            conn.execute(
                "DELETE FROM data_provenance WHERE entity_type = 'part' "
                "AND entity_id = ?",
                (pid,),
            )
            conn.execute("DELETE FROM parts WHERE id = ?", (pid,))
    if not dry_run:
        conn.commit()
    return {"removed": removed, "absent": absent, "prices_deleted": prices}
