"""The gates around the accuracy figure, as fixed by the 2026-12-22 audit
(reports/codebase_audit_2026_12_22.md, rows G1 to G3, G7, G11).

Each test fails on the gap the audit found: an accuracy workflow that does
not run when a file the measurement reads changes, a pre-PR gate that runs
fewer checks than CI, a data patch outside the reseed chain, a headline-stat
audit that cannot fail, a secret scan that passes when it scanned nothing.
No simulation: this file is in the fast tier.
"""

from __future__ import annotations

import importlib.util
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
MAKEFILE = (REPO / "Makefile").read_text()
CI = (REPO / ".github" / "workflows" / "ci.yml").read_text()
ACCURACY = (REPO / ".github" / "workflows" / "accuracy.yml").read_text()


def _recipe(target: str) -> str:
    """The Makefile rule for ``target``: its prerequisite line and recipe."""
    match = re.search(rf"^{re.escape(target)}:.*(?:\n\t.*)*", MAKEFILE, re.M)
    assert match, f"no Makefile target {target!r}"
    return match.group(0)


def _reseed_chain() -> list[str]:
    body = MAKEFILE.split("RESEED_CHAIN :=", 1)[1].split("\n\n", 1)[0]
    return body.replace("\\", " ").split()


# ─── G1: the accuracy workflow runs when its inputs change ───────────────


def _path_lists() -> list[list[str]]:
    lists = []
    for block in re.findall(r"paths:\n((?:\s+(?:#.*|- .*)\n)+)", ACCURACY):
        lists.append(re.findall(r'- "([^"]+)"', block))
    return lists


def test_accuracy_workflow_covers_everything_the_measurement_reads():
    lists = _path_lists()
    assert len(lists) == 2, "one filter for push, one for pull_request"
    push, pull_request = lists
    assert push == pull_request
    # The measurement reads the package, the Rust core, the scripts directory
    # (sweep code, the benchmark table, holds, conditions, archives) and its
    # own baseline. A list of single script files went stale three times.
    for glob in ("motoquant/**", "rust/**", "scripts/**", "reports/accuracy/**"):
        assert glob in push, glob


# ─── G2: the pre-PR gate is what CI runs ─────────────────────────────────


def test_make_check_runs_every_gate_script_ci_runs():
    ci_gates = set(re.findall(r"run: python scripts/(check_\w+)\.py\s*$", CI, re.M))
    assert len(ci_gates) >= 6, ci_gates
    prerequisites = _recipe("check").splitlines()[0].split("##")[0].split()[1:]
    run_by_check = set()
    for target in prerequisites:
        run_by_check.update(re.findall(r"scripts/(check_\w+)\.py", _recipe(target)))
    assert ci_gates <= run_by_check, sorted(ci_gates - run_by_check)


def test_make_check_runs_the_accuracy_gate_when_it_can():
    assert "accuracy" in _recipe("check").split("\n", 1)[1]


def test_ci_fast_tier_is_make_test_fast():
    tier = CI.split("fast tier — pull requests", 1)[1].split("- name:", 1)[0]
    assert "make test-fast" in tier
    # No second, hand-kept list of test files beside the Makefile's.
    assert "tests/test_" not in tier


# ─── G3 / T17: every data patch is in the reseed chain ───────────────────

# Patches that are deliberately not in the chain, each with the reason.
NOT_IN_CHAIN = {
    "patch_2026_04_29": "one-shot schema and seed migration of April 2026; "
    "its rows now come from the specs and the seed",
    "patch_2026_04_30_fitment_normalize": "folded into the seed sources 2026-07-04",
    "patch_2026_06_11_parts_fitment": "folded into the seed sources 2026-07-04",
    "patch_2026_06_13_merge_manufacturers": "applied to the shipped catalog, "
    "where the seeds list both spellings of Indian; a from-scratch build still "
    "needs it (audit row G3, open)",
    "patch_2026_06_14_part_names": "the seed insert path normalises names itself",
    "patch_2026_07_03_sprocket_position": "folded into the seed sources 2026-07-04",
    "patch_2026_07_04_residual_seed_drift": "cleanup for databases older than "
    "the 2026-07-04 fold",
}


def test_every_patch_script_is_in_the_reseed_chain_or_listed_with_a_reason():
    chain = _reseed_chain()
    patches = {p.stem for p in (REPO / "scripts").glob("patch_*.py")}
    assert not patches & set(NOT_IN_CHAIN) & set(chain)
    missing = sorted(patches - set(chain) - set(NOT_IN_CHAIN))
    assert not missing, (
        f"{missing} is in scripts/ but not in the Makefile's RESEED_CHAIN: a "
        "fresh reseed would drop what it does (KNOWN_TRAPS T17)"
    )
    stale = sorted(set(NOT_IN_CHAIN) - patches)
    assert not stale, f"{stale} is listed as outside the chain but does not exist"
    assert len(chain) == len(set(chain)), "a chain entry is repeated"
    for name in chain:
        assert (REPO / "scripts" / f"{name}.py").is_file(), name


# ─── G7: the headline-stat audit can fail ────────────────────────────────


def test_make_audit_fails_on_drift():
    assert "audit_headline_stats.py --fail-on-drift" in _recipe("audit")


# ─── G11: a secret scan that scanned nothing is not a pass ───────────────


def _health_check():
    spec = importlib.util.spec_from_file_location(
        "health_check_audit", REPO / "scripts" / "health_check.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_secret_scan_fails_when_it_cannot_list_files(monkeypatch):
    health = _health_check()
    monkeypatch.setattr(health, "_run", lambda *a, **k: (128, "fatal: not a git repo"))
    assert health.check_secrets(strict=True).status == "fail"
    assert health.check_secrets().status == "warn"
