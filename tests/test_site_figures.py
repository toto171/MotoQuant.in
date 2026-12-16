"""The accuracy figures the site quotes must be the sweep's.

Pages, metadata, the FAQ and the README quote the matched count, the number
of published tests, the weighted error and bias, the within-band counts and
the top-10 mean. They used to be typed by hand and drifted between sweeps
(311 published tests and 286/288 matches while the sweep said 314 and 283,
December 2026). scripts/audit_headline_stats.py finds every quoted form; this
test fails CI when any of them differs from web/app/validation/accuracy_data.json,
so a sweep that changes a figure has to change the copy with it
(`python scripts/audit_headline_stats.py` lists each place). The top-10 table
itself is computed from the same file (web/lib/topTen.js).

The first test needs the standard library only, so the web and docs CI jobs
run it too; the second checks the sweep file against the benchmark list and
the newest report and runs where the simulator is installed.
"""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


def _audit():
    spec = importlib.util.spec_from_file_location(
        "audit_headline_stats", ROOT / "scripts" / "audit_headline_stats.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_quoted_accuracy_figures_match_the_sweep_data():
    audit = _audit()
    truth = audit.viz_truth()
    assert "benchmarks" in truth, "accuracy_data.json has no n_benchmarks"
    drift = audit._accuracy_drift(truth)
    assert not drift, "\n".join(
        f"{r['file']}:{r['line']} says {r['declared']}, the sweep says "
        f"{r['truth']} ({r['description']})"
        for r in drift
    )


def test_the_sweep_data_is_the_newest_sweep():
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    vs = pytest.importorskip("scripts.validation_sweep")
    viz = json.loads(
        (ROOT / "web" / "app" / "validation" / "accuracy_data.json").read_text(
            encoding="utf-8"
        )
    )
    assert viz["n_benchmarks"] == len(vs.BENCHMARKS)
    truth = _audit()._accuracy_truth()
    assert truth.get("acc_viz_matches_report") is True, truth.get("acc_report")
