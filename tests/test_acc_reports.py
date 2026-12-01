"""motoquant.acc_reports: the newest accuracy report is the latest measured,
not the last by file name."""

from __future__ import annotations

import json

from motoquant.acc_reports import newest_acc_report


def _write(d, name, **extra):
    (d / name).write_text(json.dumps({"overall": {}, **extra}))


def test_generated_at_beats_name_order(tmp_path):
    _write(tmp_path, "acc_final_2026_11_10.json")
    _write(tmp_path, "acc_final_2026_12_01_weights_b1.json")
    _write(
        tmp_path,
        "acc_final_2026_12_01_gearing_b4.json",
        generated_at="2026-12-01T14:30:00Z",
    )
    assert newest_acc_report(tmp_path).name == "acc_final_2026_12_01_gearing_b4.json"
    _write(
        tmp_path,
        "acc_final_2026_12_01_weights_b2.json",
        generated_at="2026-12-01T16:00:00Z",
    )
    assert newest_acc_report(tmp_path).name == "acc_final_2026_12_01_weights_b2.json"


def test_unstamped_reports_fall_back_to_name_order(tmp_path):
    _write(tmp_path, "acc_final_2026_11_10.json")
    _write(tmp_path, "acc_final_2026_12_01.json")
    assert newest_acc_report(tmp_path).name == "acc_final_2026_12_01.json"


def test_no_reports(tmp_path):
    assert newest_acc_report(tmp_path) is None
