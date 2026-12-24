"""A database built from scratch runs every bike the way the shipped one does.

``motoquant.db`` is tracked and patched in place, so nothing used to check
that the documented build (``db init``, ``import --known-bikes``, ``db seed``,
then ``make reseed``) still produces it. The 2026-12-22 codebase audit (row
G3) built one and found that three chain steps wrote to hard-coded row ids
that only mean the right bikes in the shipped file: a fresh build gave the
GSX-R 600 (2006), GSX-R 750 (2008) and GSX-R 1000 (2001) the three reference
bikes' physics, or, built seed-first, turned the Ninja ZX-25R (Indonesia)
into a V4.

This test builds a catalog from scratch in a temporary directory, the way CI
builds its test database, runs the reseed chain on it, and compares what the
simulator reads against the shipped database by name (row ids differ by
design): every current bike config's thirteen parameter blobs and class tag,
and every part's physics values. A data patch that is applied to the shipped
file but left out of the chain, or that addresses rows by id, fails here in
the pull request that adds it (KNOWN_TRAPS T17).

Not compared, because the shipped file is their only source or they are
history: prices and retailer fields, tyre catalogue and fitments, archetypes,
provenance, superseded config versions, confidence figures, row ids and
anything keyed on them inside fitment rules.
"""

from __future__ import annotations

import json
import math
import os
import re
import sqlite3
import subprocess
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[1]

PARAM_COLS = (
    "chassis_params",
    "engine_params",
    "forced_induction_params",
    "drivetrain_params",
    "clutch_params",
    "tire_params",
    "aero_params",
    "suspension_params",
    "braking_params",
    "wheelie_params",
    "rider_params",
    "parasitic_params",
    "staging_params",
    "category_tag",
)
PART_COLS = ("param_overrides", "param_deltas", "param_multipliers")

#: Bikes the shipped database names differently from the specs that a fresh
#: build reads: ``{shipped (maker, model): fresh (maker, model)}``. Both are
#: catalog-data questions for the data lanes (audit row D10), listed here so
#: that a third one fails.
RENAMED = {
    # the spec's model years run to 2026, the shipped row still says 2025
    ("Ducati", "Panigale V4 (2025)"): ("Ducati", "Panigale V4 (2025-2026)"),
    # one spec spells the maker out; `patch_2026_06_13_merge_manufacturers`
    # merged the two makers in the shipped file and is outside the chain
    ("Indian", "Pursuit Dark Horse (2024-2025)"): (
        "Indian Motorcycle",
        "Pursuit Dark Horse (2024-2025)",
    ),
}

#: Parts whose mass change in the shipped database differs from what the seed
#: and the chain produce. Empty since mod audit section 79 gave the seed the
#: June 2026 patch's stock-system weights for the five full systems that were
#: 0.5 kg off; a new one fails.
PART_MASS_OPEN: set[str] = set()


def _reseed_chain() -> list[str]:
    makefile = (REPO / "Makefile").read_text()
    body = makefile.split("RESEED_CHAIN :=", 1)[1].split("\n\n", 1)[0]
    return body.replace("\\", " ").split()


def _run(args: list[str], db: Path) -> None:
    env = {**os.environ, "MOTOQUANT_DB": str(db)}
    proc = subprocess.run(
        [sys.executable, *args],
        cwd=REPO,
        env=env,
        capture_output=True,
        text=True,
        timeout=300,
    )
    assert proc.returncode == 0, f"{args}\n{proc.stdout[-800:]}\n{proc.stderr[-800:]}"


def _build(db: Path, order: tuple[str, ...]) -> Path:
    cli = ["-m", "motoquant.run", "--db", str(db)]
    _run([*cli, "db", "init"], db)
    for step in order:
        _run([*cli, *step.split()], db)
    for script in _reseed_chain():
        _run([f"scripts/{script}.py"], db)
    return db


def _same(a, b) -> bool:
    """Equal, except that floats may differ in their last bits.

    The shipped power curves were written with one numpy; another release
    rounds a few points of the same curve one unit in the last place apart
    (relative 2e-16). A changed input moves a value far more than 1e-12.
    """
    if isinstance(a, bool) or isinstance(b, bool):
        return a is b
    if isinstance(a, float) or isinstance(b, float):
        return (
            isinstance(a, (int, float))
            and isinstance(b, (int, float))
            and math.isclose(a, b, rel_tol=1e-12, abs_tol=0.0)
        )
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(_same(a[k], b[k]) for k in a)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(map(_same, a, b))
    if isinstance(a, str) and isinstance(b, str) and a[:1] in ("[", "{"):
        return a == b or (b[:1] == a[:1] and _same(json.loads(a), json.loads(b)))
    return a == b


def _norm(value):
    if isinstance(value, str) and value[:1] in "[{":
        return json.dumps(json.loads(value), sort_keys=True)
    return value


def _configs(db: Path) -> dict:
    conn = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    try:
        rows = conn.execute(
            "SELECT m.name AS maker, bm.model_name AS model, bc.* "
            "FROM bike_configs bc "
            "JOIN bike_models bm ON bm.id = bc.bike_model_id "
            "JOIN manufacturers m ON m.id = bm.manufacturer_id "
            "WHERE bc.is_current = 1"
        ).fetchall()
    finally:
        conn.close()
    out: dict = {}
    for r in rows:
        key = (r["maker"], r["model"])
        assert key not in out, f"two current configs for {key}"
        out[key] = {c: _norm(r[c]) for c in PARAM_COLS}
    return out


def _parts(db: Path) -> dict:
    conn = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    try:
        rows = conn.execute(
            f"SELECT part_number, {', '.join(PART_COLS)} FROM parts"
        ).fetchall()
    finally:
        conn.close()
    return {r["part_number"]: {c: _norm(r[c]) for c in PART_COLS} for r in rows}


def _blob_diff(a: str, b: str) -> list[str]:
    try:
        x, y = json.loads(a), json.loads(b)
    except (TypeError, ValueError):
        return [f"{a!r} != {b!r}"]
    if not (isinstance(x, dict) and isinstance(y, dict)):
        return [f"{x!r} != {y!r}"]
    return [
        f"{k}: shipped {x.get(k)!r}, fresh {y.get(k)!r}"
        for k in sorted(set(x) | set(y))
        if not _same(x.get(k), y.get(k))
    ]


SHIPPED = REPO / "motoquant.db"

#: CI's order, and the one CONTRIBUTING.md documents. The reference bikes
#: are rows 1 to 3 only in the second.
ORDERS = {
    "import_then_seed": ("import --known-bikes", "db seed"),
    "seed_then_import": ("db seed", "import --known-bikes"),
}


def test_same_forgives_only_the_last_bits():
    curve = '{"hp": [3.4392614072724577, 44.412455226032435], "rpm": 1200}'
    other_numpy = '{"hp": [3.439261407272458, 44.41245522603244], "rpm": 1200}'
    assert _same(curve, other_numpy)
    assert not _same(curve, curve.replace("44.4124552", "44.4124553"))
    assert not _same(curve, curve.replace("1200", "1201"))
    assert not _same(curve, curve.replace(', "rpm": 1200', ""))
    assert not _same('{"on": true}', '{"on": 1}')
    assert not _same("sport", "naked")


@pytest.fixture(scope="module", params=sorted(ORDERS))
def fresh(request, tmp_path_factory) -> Path:
    db = tmp_path_factory.mktemp(request.param) / "fresh.db"
    return _build(db, ORDERS[request.param])


def test_every_bike_runs_on_the_shipped_physics(fresh):
    shipped, built = _configs(SHIPPED), _configs(fresh)
    renamed = {RENAMED.get(k, k): v for k, v in shipped.items()}
    assert sorted(set(renamed) - set(built)) == [], "bikes a fresh build lacks"
    assert sorted(set(built) - set(renamed)) == [], "bikes only a fresh build has"
    wrong = {}
    for key, want in renamed.items():
        got = built[key]
        cols = [c for c in PARAM_COLS if not _same(want[c], got[c])]
        if cols:
            wrong[key] = {
                c: _blob_diff(want[c], got[c])[:4]
                if isinstance(want[c], str) and want[c][:1] == "{"
                else [f"shipped {want[c]!r}, fresh {got[c]!r}"]
                for c in cols
            }
    assert wrong == {}, (
        f"{len(wrong)} bike(s) get other physics from a fresh build than from "
        f"the shipped database: {json.dumps({' '.join(k): v for k, v in wrong.items()}, indent=1)[:3000]}"
    )


def test_every_part_carries_the_shipped_physics_values(fresh):
    shipped, built = _parts(SHIPPED), _parts(fresh)
    assert sorted(set(shipped) ^ set(built)) == [], "part numbers differ"
    wrong = sorted(pn for pn in shipped if shipped[pn] != built[pn])
    assert set(wrong) == PART_MASS_OPEN, (
        "parts whose physics values a fresh build gets differently: "
        f"new {sorted(set(wrong) - PART_MASS_OPEN)}, "
        f"settled {sorted(PART_MASS_OPEN - set(wrong))} (drop from PART_MASS_OPEN)"
    )
    for pn in wrong:
        # only the mass change, and by half a kilogram
        assert shipped[pn]["param_overrides"] == built[pn]["param_overrides"]
        assert shipped[pn]["param_multipliers"] == built[pn]["param_multipliers"]
        a = json.loads(shipped[pn]["param_deltas"])
        b = json.loads(built[pn]["param_deltas"])
        assert {k for k in a if a[k] != b.get(k)} == {"chassis.dry_mass_kg"}, pn
        assert abs(
            a["chassis.dry_mass_kg"] - b["chassis.dry_mass_kg"]
        ) == pytest.approx(0.5), pn


def test_the_reference_bikes_are_found_by_name(fresh):
    from motoquant.database.seed import REFERENCE_FACTORIES, reference_model_ids

    conn = sqlite3.connect(f"file:{fresh}?mode=ro", uri=True)
    try:
        ids = reference_model_ids(conn)
        assert len(ids) == len(REFERENCE_FACTORIES) == 3
        for model_id, factory in ids.items():
            maker, model, cc = conn.execute(
                "SELECT m.name, bm.model_name, bm.displacement_cc "
                "FROM bike_models bm JOIN manufacturers m "
                "ON m.id = bm.manufacturer_id WHERE bm.id = ?",
                (model_id,),
            ).fetchone()
            cfg = factory()
            assert f"{maker} {model}" == cfg.name
            assert cc == pytest.approx(cfg.engine.displacement_cc)
    finally:
        conn.close()


def test_no_chain_script_addresses_the_reference_bikes_by_row_id():
    # the two reference patches used REFERENCE_BIKE_IDS = (1, 2, 3) and
    # REFERENCE_FACTORIES = {1: ..., 2: ..., 3: ...}
    pattern = re.compile(r"REFERENCE_\w*\s*=\s*[\(\{\[]\s*1\s*[,:]")
    hits = [
        s
        for s in _reseed_chain()
        if pattern.search((REPO / "scripts" / f"{s}.py").read_text())
    ]
    assert hits == []
