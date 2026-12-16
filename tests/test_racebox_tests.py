"""Guards for Racebox-timed road tests (16 December 2026).

Racebox's drag meter can time from first motion or after a 1 ft rollout, and
its manual does not say which is the default. A Racebox time therefore
enters the benchmark tables only when its label states the rollout; the
tests found so far state none and are recorded, unscored, in
scripts/racebox_tests.json (reports/racebox_rollout_2026_12_16.md).
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scripts.sweep_lib import timing_convention_meta  # noqa: E402
from scripts.validation_sweep import BENCHMARKS, SECOND_TESTS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = json.loads(
    (ROOT / "scripts" / "racebox_tests.json").read_text(encoding="utf-8")
)


def _corpus():
    return list(BENCHMARKS) + list(SECOND_TESTS)


def test_the_maker_documents_state_no_default():
    device = REGISTRY["device"]
    assert device["drag_meter_manual"]["url"].startswith("https://www.racebox.pro/")
    assert all(
        entry["default"] == "not stated"
        for key, entry in device.items()
        if key != "read"
    )


def test_each_test_was_read_twice_and_the_reads_agree():
    assert len(REGISTRY["rows"]) >= 3
    for row in REGISTRY["rows"]:
        reads = row["reads"]
        assert reads["first_read"] == reads["second_read"], row["url"]
        assert "Racebox" in row["device_quote"], row["url"]


def test_a_test_with_no_stated_rollout_is_not_scored():
    corpus_times = {(r[0], r[1], r[3]) for r in _corpus()}
    for row in REGISTRY["rows"]:
        if row["rollout"] == "unstated":
            assert row["decision"] == "excluded", row["url"]
            t402 = row["reads"]["first_read"]["t402_s"]
            assert (row["manufacturer"], row["model"], t402) not in corpus_times


def test_a_racebox_row_in_the_tables_states_its_rollout():
    for r in _corpus():
        label = r[5]
        if "racebox" in label.lower():
            assert timing_convention_meta(label)[1] == "label", label
