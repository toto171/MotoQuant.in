#!/usr/bin/env python3
"""build_validation.py -- whole builds against published tests of modified bikes.

Part of the December 2026 mod audit (reports/mod_audit_2026_12.md, section
15). Every other check of a part looks at one part. This one takes a build a
magazine actually put together, fits the catalog's nearest parts to the
catalog bike the way the app does (``motoquant.parts.build.plan_build``, then
``motoquant.database.bridge.apply_part_to_config`` in the planned order), and
runs it under the conditions the source states. Each result sits next to the
same bike stock, from the same session where the source prints one, so the
error a build adds can be told apart from the error the stock bike already
carries.

The tests live in ``scripts/build_tests.json`` (each figure read twice). Three
kinds:

* ``quarter_mile_same_session`` -- the source timed the bike stock and built
  at the same strip on the same day: stock error, build error, and the
  predicted change against the measured change;
* ``quarter_mile_measured_build`` -- the build was weighed and dyno-tested:
  the catalog build's error, and the same bike run at the measured weight and
  power (what the simulator does with the parts' values taken out);
* ``dyno_same_article`` -- stock and build peaks from one article: the
  predicted power gain against the measured gain.

The stock bike is the accuracy sweep's: ``spec_to_bike_config`` of the spec
``validation_sweep.find_spec`` picks for the test's model year, so a stock
error here is the headline's stock error under these conditions. The catalog
database is opened read-only and only supplies the part rows and the bike's
fitment row.

A validation set only: nothing here is a benchmark row, the accuracy headline
never sees it, and nothing is fitted to it. tests/test_build_validation.py
holds the committed results (``reports/build_validation_2026_12.json``) to a
fresh run, so a change to these parts or to the physics that moves a build
shows up; regenerate with ``--write`` and read the report again.

Usage:
    python scripts/build_validation.py            # print the table
    python scripts/build_validation.py --write    # also write the report JSON
"""

from __future__ import annotations

import argparse
import json
import logging
import sqlite3
import sys
import warnings
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
logging.getLogger("motoquant").setLevel(logging.ERROR)
warnings.filterwarnings("ignore")

from motoquant.database.bridge import apply_part_to_config  # noqa: E402
from motoquant.database.parts_repo import enrich_bike_row_for_fitment  # noqa: E402
from motoquant.engine_select import make_engine  # noqa: E402
from motoquant.parts.build import plan_build  # noqa: E402
from motoquant.scraper.importer import spec_to_bike_config  # noqa: E402
from scripts.benchmark_conditions import (  # noqa: E402
    Conditions,
    apply_to_config,
    load_conditions,
    publish,
    row_key,
    sim_wheel_power_hp,
)
from scripts.sweep_lib import (  # noqa: E402
    TRAP_STRIP_66FT,
    rollout_m_for_source,
    trap_66ft_kmh,
    trap_convention,
)
from scripts.validation_sweep import BENCHMARKS, find_spec  # noqa: E402

TESTS_PATH = ROOT / "scripts" / "build_tests.json"
REPORT_PATH = ROOT / "reports" / "build_validation_2026_12.json"
DB_PATH = ROOT / "motoquant.db"

KMH_PER_MPH = 1.609344

KINDS = (
    "quarter_mile_same_session",
    "quarter_mile_measured_build",
    "dyno_same_article",
)


def load_tests(path: Path = TESTS_PATH) -> list[dict]:
    """The build tests, in file order."""
    return json.loads(path.read_text(encoding="utf-8"))["tests"]


def open_catalog(path: Path = DB_PATH) -> sqlite3.Connection:
    """The catalog database, read-only (the tracked file is never rewritten)."""
    conn = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    return conn


def catalog_bike(conn, spec) -> dict:
    """The ``bike_models`` row of ``spec``, enriched for fitment as the app
    does (``api._fitment_bike_row``). Exactly one row must match."""
    rows = conn.execute(
        "SELECT bm.* FROM bike_models bm JOIN manufacturers m"
        " ON m.id = bm.manufacturer_id WHERE m.name = ? AND bm.year_from = ?"
        " AND bm.year_to IS ? AND (bm.model_name = ? OR bm.model_name LIKE ?)",
        (
            spec.manufacturer,
            spec.year_from,
            spec.year_to,
            spec.model_name,
            f"{spec.model_name} (%",
        ),
    ).fetchall()
    if len(rows) != 1:
        raise LookupError(
            f"{spec.manufacturer} {spec.model_name} {spec.year_from}: "
            f"{len(rows)} catalog rows"
        )
    row = dict(rows[0])
    enrich_bike_row_for_fitment(conn, row)
    return row


def part_ids(conn, part_numbers) -> list[int]:
    """Catalog ids of ``part_numbers`` (each must exist exactly once)."""
    out = []
    for pn in part_numbers:
        rows = conn.execute(
            "SELECT id FROM parts WHERE part_number = ?", (pn,)
        ).fetchall()
        if len(rows) != 1:
            raise LookupError(f"part {pn}: {len(rows)} catalog rows")
        out.append(int(rows[0]["id"]))
    return out


def stock_config(test: dict):
    """``(spec, cfg)``: the sweep's stock bike for the test's model year."""
    b = test["bike"]
    spec = find_spec(b["manufacturer"], b["model"], b["year"])
    if spec is None:
        raise LookupError(f"{test['id']}: no catalog spec")
    return spec, spec_to_bike_config(spec)


def build_config(conn, test: dict):
    """``(cfg, applied, skipped)``: the stock bike with the test's catalog
    build planned and applied as the app does."""
    spec, cfg = stock_config(test)
    fit_row = catalog_bike(conn, spec)
    numbers = [p["part_number"] for p in test["catalog_build"]]
    ids = part_ids(conn, numbers)
    number_of = dict(zip(ids, numbers))
    plan = plan_build(conn, ids, fit_row)
    applied = []
    for part in plan.parts:
        part = dict(part)
        part.pop("category_name", None)
        cfg = apply_part_to_config(cfg, part)
        applied.append(part["part_number"])
    skipped = [
        {
            "part_number": number_of.get(d["id"]),
            "reason": d["reason"],
            "detail": d["detail"],
        }
        for d in plan.skipped
    ]
    return cfg, applied, skipped


def _conditions(test: dict, extra: dict | None = None) -> Conditions:
    settings = dict(test.get("conditions", {}).get("set", {}))
    settings.update(extra or {})
    return Conditions(test["id"], None, settings)


def _pass(cfg, cond: Conditions, label: str) -> dict:
    """One quarter-mile pass of ``cfg`` under ``cond``, timed and trapped the
    way ``label``'s strip or magazine did, with the correction ``cond``'s
    publisher applied (as the accuracy sweep runs a row with conditions)."""
    cfg = apply_to_config(cfg, cond)
    r = make_engine(cfg).run(
        use_adaptive_dt=False, max_time=26.0, rollout_m=rollout_m_for_source(label)
    )
    if not r.finished_quarter:
        raise RuntimeError(f"{cond.key}: the run did not finish")
    trap = float(r.speed_quarter) * 3.6
    if trap_convention(label) == TRAP_STRIP_66FT:
        trap = trap_66ft_kmh(r) or trap
    et, trap = publish(float(r.time_quarter), trap, cond)
    return {
        "et_s": round(et, 4),
        "trap_mph": round(trap / KMH_PER_MPH, 2),
        "sixty_ft_s": round(float(r.time_60ft), 4),
        "wheel_hp": round(sim_wheel_power_hp(cfg), 2),
    }


def run_quarter(cfg, test: dict, extra: dict | None = None) -> dict:
    """One quarter-mile pass of ``cfg`` under the test's stated conditions
    (plus ``extra`` settings, such as a measured bike)."""
    return _pass(cfg, _conditions(test, extra), test.get("timing_label", ""))


def headline_row(test: dict):
    """The accuracy headline's own benchmark row for the test's bike and model
    year, ``(et_s, trap_kmh, label)``, or None."""
    b = test["bike"]
    for row in BENCHMARKS:
        if (row[0], row[1], row[2]) == (b["manufacturer"], b["model"], b["year"]):
            return row[3], row[4], row[5]
    return None


def headline_stock(test: dict) -> dict | None:
    """The stock bike against the headline's row for the same model year, run
    under that row's stated conditions: the stock error a build starts from
    when the source itself printed no stock pass."""
    row = headline_row(test)
    if row is None:
        return None
    et, trap_kmh, label = row
    b = test["bike"]
    key = row_key(b["manufacturer"], b["model"], b["year"])
    cond = load_conditions().get(key) or Conditions(key, None, {})
    _, cfg = stock_config(test)
    sim = _pass(cfg, cond, label)
    out = {"row": label, "conditions": cond.tag if cond.settings else "none"}
    out.update(_err(sim, et, round(trap_kmh / KMH_PER_MPH, 2)))
    return out


def _err(sim: dict, et: float, trap_mph: float) -> dict:
    return {
        "et_s": et,
        "trap_mph": trap_mph,
        "err_et_s": round(sim["et_s"] - et, 4),
        "err_trap_mph": round(sim["trap_mph"] - trap_mph, 2),
    }


def evaluate_test(conn, test: dict) -> dict:
    """The simulated stock and build next to what the source printed."""
    kind = test["kind"]
    if kind not in KINDS:
        raise ValueError(f"{test['id']}: unknown kind {kind!r}")
    p = test["printed"]
    spec, stock = stock_config(test)
    build, applied, skipped = build_config(conn, test)
    out = {
        "id": test["id"],
        "kind": kind,
        "catalog_bike": f"{spec.manufacturer} {spec.model_name} "
        f"({spec.year_from}-{spec.year_to})",
        "parts_applied": applied,
        "parts_skipped": skipped,
    }
    s = run_quarter(stock, test)
    b = run_quarter(build, test)
    out["sim_stock"], out["sim_build"] = s, b
    out["headline_stock"] = headline_stock(test)
    gain = b["wheel_hp"] / s["wheel_hp"] - 1.0
    out["sim_wheel_gain_pct"] = round(100.0 * gain, 2)

    if kind == "quarter_mile_same_session":
        out["stock"] = _err(s, p["stock_et_s"], p["stock_trap_mph"])
        out["build"] = _err(b, p["build_et_s"], p["build_trap_mph"])
        out["build"]["sixty_ft_s"] = p.get("build_60ft_s")
        out["change"] = {
            "sim_et_s": round(b["et_s"] - s["et_s"], 4),
            "measured_et_s": round(p["build_et_s"] - p["stock_et_s"], 4),
            "sim_trap_mph": round(b["trap_mph"] - s["trap_mph"], 2),
            "measured_trap_mph": round(p["build_trap_mph"] - p["stock_trap_mph"], 2),
        }
        out["change"]["err_et_s"] = round(
            out["change"]["sim_et_s"] - out["change"]["measured_et_s"], 4
        )
        out["change"]["err_trap_mph"] = round(
            out["change"]["sim_trap_mph"] - out["change"]["measured_trap_mph"], 2
        )
    elif kind == "quarter_mile_measured_build":
        mb = test["measured_bike"]
        passes = [(p["build_et_s"], p["build_trap_mph"])]
        if "second_pass_et_s" in p:
            passes.append((p["second_pass_et_s"], p["second_pass_trap_mph"]))
        et = sum(x[0] for x in passes) / len(passes)
        trap = sum(x[1] for x in passes) / len(passes)
        out["passes"] = [{"et_s": x[0], "trap_mph": x[1]} for x in passes]
        out["build"] = _err(b, round(et, 4), round(trap, 2))
        _, bare = stock_config(test)
        m = run_quarter(
            bare,
            test,
            {
                "wheel_power_hp": mb["wheel_power_hp"],
                "bike_wet_mass_kg": mb["bike_wet_mass_kg"],
            },
        )
        out["sim_measured_bike"] = m
        out["measured_bike"] = _err(m, round(et, 4), round(trap, 2))
        out["build_wheel_hp"] = {
            "sim_stock": s["wheel_hp"],
            "sim_build": b["wheel_hp"],
            "measured_build": mb["wheel_power_hp"],
            "err_pct": round(100.0 * (b["wheel_hp"] / mb["wheel_power_hp"] - 1.0), 2),
        }
    else:  # dyno_same_article
        measured = p["build_hp"] / p["stock_hp"] - 1.0
        out["dyno"] = {
            "stock_hp": p["stock_hp"],
            "build_hp": p["build_hp"],
            "measured_gain_pct": round(100.0 * measured, 2),
            "sim_gain_pct": out["sim_wheel_gain_pct"],
            "err_pp": round(100.0 * (gain - measured), 2),
        }
        out["sim_et_change_s"] = round(b["et_s"] - s["et_s"], 4)
    return out


def evaluate(conn=None, tests=None) -> dict:
    """Every build test, evaluated (``{"tests": [...]}``)."""
    own = conn is None
    conn = conn or open_catalog()
    try:
        results = [evaluate_test(conn, t) for t in (tests or load_tests())]
    finally:
        if own:
            conn.close()
    return {
        "_about": "Catalog builds against published tests of modified bikes "
        "(scripts/build_validation.py, data scripts/build_tests.json). Not part "
        "of the accuracy headline. err = sim - measured.",
        "tests": results,
    }


def _table(report: dict) -> str:
    lines = []
    for r in report["tests"]:
        lines.append(f"{r['id']}  [{r['catalog_bike']}]  parts {r['parts_applied']}")
        if r["parts_skipped"]:
            lines.append(f"  SKIPPED {r['parts_skipped']}")
        for key in ("headline_stock", "stock", "build", "measured_bike"):
            if r.get(key):
                e = r[key]
                lines.append(
                    f"  {key:<14} measured {e['et_s']:.3f} s @ {e['trap_mph']:.2f} mph"
                    f"  err {e['err_et_s']:+.3f} s / {e['err_trap_mph']:+.2f} mph"
                )
        if "change" in r:
            c = r["change"]
            lines.append(
                f"  change         sim {c['sim_et_s']:+.3f} s / {c['sim_trap_mph']:+.2f} mph"
                f"  measured {c['measured_et_s']:+.3f} s / {c['measured_trap_mph']:+.2f} mph"
            )
        if "dyno" in r:
            d = r["dyno"]
            lines.append(
                f"  dyno gain      sim {d['sim_gain_pct']:+.2f} %  measured "
                f"{d['measured_gain_pct']:+.2f} %  ({d['stock_hp']} -> {d['build_hp']} hp)"
            )
        if "build_wheel_hp" in r:
            w = r["build_wheel_hp"]
            lines.append(
                f"  wheel hp       sim stock {w['sim_stock']:.1f}  sim build "
                f"{w['sim_build']:.1f}  measured build {w['measured_build']:.2f}"
            )
    return "\n".join(lines)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--write", action="store_true", help="write the report JSON")
    args = ap.parse_args(argv)
    report = evaluate()
    print(_table(report))
    if args.write:
        REPORT_PATH.write_text(
            json.dumps(report, indent=1, ensure_ascii=False) + "\n", encoding="utf-8"
        )
        print(f"wrote {REPORT_PATH.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
