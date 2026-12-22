#!/usr/bin/env python3
"""
MotoQuant health check — one-command state-of-the-world.

A fast (<30 s) snapshot of the repo's health that any contributor or agent can
run to know where things stand before touching anything: physics baselines,
lint/format, catalog counts, headline-stat drift, git state, and a secret scan.
It does NOT run the full test suite (that's `make test`, ~25 min) — this is the
glance you take first.

    python scripts/health_check.py          # human-readable dashboard
    python scripts/health_check.py --json    # machine-readable (for dashboards/CI)

Exit code: 0 if nothing is FAIL, 1 if any check FAILs. WARN never fails the run.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

# Secret-shaped patterns to refuse in tracked files. Deliberately conservative —
# these are real token prefixes, not generic entropy, to keep false positives low.
# Every pattern must stay at ZERO hits on the clean tree (run
# `python scripts/health_check.py --secrets-only`); tests that need a sample
# token build it at runtime so this scan never flags the test itself.
_SECRET_PATTERNS = [
    r"github_pat_[A-Za-z0-9_]{40,}",  # GitHub fine-grained PAT
    r"gh[pousr]_[A-Za-z0-9]{36,}",  # GitHub classic PAT / OAuth / app tokens
    r"gsk_[A-Za-z0-9]{40,}",  # Groq
    r"sk-[A-Za-z0-9]{40,}",  # OpenAI (legacy)
    r"sk-(?:proj|svcacct|admin)-[A-Za-z0-9_-]{40,}",  # OpenAI (project/service)
    r"sk-ant-[A-Za-z0-9_-]{32,}",  # Anthropic
    r"\b(?:sk|rk)_live_[A-Za-z0-9]{16,}",  # Stripe live secret / restricted key
    r"\bwhsec_[A-Za-z0-9+/=]{24,}",  # Stripe webhook signing secret
    r"\brzp_live_[A-Za-z0-9]{10,}",  # Razorpay live key
    r"\bre_[A-Za-z0-9]{8}_[A-Za-z0-9]{20,}\b",  # Resend API key
    r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b",  # AWS access key id
    r"\bph[cx]_[A-Za-z0-9]{32,}",  # PostHog project / personal key
    r"appid=[0-9a-fA-F]{32}\b",  # OpenWeatherMap key in a URL
    r"AIza[0-9A-Za-z_-]{35}",  # Google API key
    r"xox[baprs]-[A-Za-z0-9-]{20,}",  # Slack
    # PEM / OpenSSH / PGP private keys, incl. PKCS#8 "ENCRYPTED PRIVATE KEY".
    r"-----BEGIN (?:RSA |EC |DSA |OPENSSH |ENCRYPTED |PGP )?PRIVATE KEY",
]


class Check:
    def __init__(self, name):
        self.name = name
        self.status = "ok"  # ok | warn | fail
        self.detail = ""

    def as_dict(self):
        return {"name": self.name, "status": self.status, "detail": self.detail}


def _run(cmd, timeout=120):
    """Run a command, return (returncode, stdout+stderr). Never raises."""
    try:
        p = subprocess.run(
            cmd,
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        return p.returncode, (p.stdout or "") + (p.stderr or "")
    except Exception as exc:  # noqa: BLE001
        return 127, f"{type(exc).__name__}: {exc}"


def check_baselines() -> Check:
    c = Check("physics baselines")
    rc, out = _run([sys.executable, os.path.join("scripts", "check_baselines.py")])
    if rc == 0:
        c.detail = "K5/R1/Hayabusa bit-identical"
    else:
        c.status = "fail"
        c.detail = out.strip().splitlines()[-1] if out.strip() else "drift"
    return c


def check_ruff() -> Check:
    c = Check("ruff lint + format")
    rc1, _ = _run(["ruff", "check", "motoquant/", "tests/", "scripts/"])
    rc2, _ = _run(["ruff", "format", "--check", "."])
    if rc1 == 0 and rc2 == 0:
        c.detail = "clean"
    elif rc1 == 127 or rc2 == 127:
        c.status = "warn"
        c.detail = "ruff not installed (pip install ruff)"
    else:
        c.status = "fail"
        c.detail = (
            f"lint={'ok' if rc1 == 0 else 'FAIL'} format={'ok' if rc2 == 0 else 'FAIL'}"
        )
    return c


def check_catalog() -> Check:
    c = Check("catalog (motoquant.db)")
    db = os.environ.get("MOTOQUANT_DB", os.path.join(ROOT, "motoquant.db"))
    if not os.path.exists(db):
        c.status = "warn"
        # `make db` only builds a three-bike STARTER database under /tmp; the
        # shipped catalog is the tracked file.
        c.detail = (
            "no motoquant.db - the shipped catalog is tracked in git: restore "
            "it with `git checkout -- motoquant.db`"
        )
        return c
    try:
        import sqlite3

        conn = sqlite3.connect(db)
        counts = {}
        for tbl in (
            "bike_models",
            "parts",
            "tire_models",
            "venues",
            "bike_tire_fitments",
        ):
            try:
                counts[tbl] = conn.execute(f"SELECT COUNT(*) FROM {tbl}").fetchone()[0]
            except Exception:
                counts[tbl] = "?"
        conn.close()
        c.detail = (
            f"{counts['bike_models']} bikes / {counts['parts']} parts / "
            f"{counts['tire_models']} tires / {counts['venues']} venues / "
            f"{counts['bike_tire_fitments']} fitments"
        )
    except Exception as exc:  # noqa: BLE001
        c.status = "warn"
        c.detail = f"could not read DB: {exc}"
    return c


def check_intake_review() -> Check:
    c = Check("intake review")
    rc, out = _run([sys.executable, os.path.join("scripts", "check_intake_review.py")])
    last = out.strip().splitlines()[-1] if out.strip() else ""
    if rc == 0:
        c.detail = f"catalog matches baseline ({last})"
    else:
        c.status = "fail"
        c.detail = f"{last} — run `python scripts/check_intake_review.py`"
    return c


def check_benchmark_review() -> Check:
    c = Check("benchmark review")
    rc, out = _run(
        [sys.executable, os.path.join("scripts", "check_benchmark_review.py")]
    )
    last = out.strip().splitlines()[-1] if out.strip() else ""
    if rc == 0:
        c.detail = f"benchmark rows match the holds file ({last})"
    else:
        c.status = "fail"
        c.detail = f"{last} — run `python scripts/check_benchmark_review.py`"
    return c


def check_headline_stats() -> Check:
    c = Check("headline-stat drift")
    script = os.path.join("scripts", "audit_headline_stats.py")
    if not os.path.exists(os.path.join(ROOT, script)):
        c.status = "warn"
        c.detail = "audit script missing"
        return c
    # --fail-on-drift is REQUIRED: without it audit_headline_stats.py always
    # exits 0 by its own contract, so the old `... or rc == 0` short-circuit
    # made this row report "in sync" unconditionally — a gate that could never
    # fire (found in the 2026-07-25 audit; README had been publishing retired
    # baselines while `make health` reported no drift).
    rc, out = _run([sys.executable, script, "--fail-on-drift"])
    if rc == 0:
        c.detail = "in sync"
    else:
        c.status = "warn"  # drift is a doc issue, not a build failure
        n = len([ln for ln in out.splitlines() if ln.strip().startswith("DRIFT")])
        c.detail = (
            f"{n or 'some'} drift(s) — run `python scripts/audit_headline_stats.py`"
        )
    return c


def check_tests_collect() -> Check:
    c = Check("test collection")
    # `-o addopts=` clears repo default addopts (coverage etc.) so collect emits
    # a clean node-id list; count "::" lines — robust across pytest versions.
    rc, out = _run(
        [
            sys.executable,
            "-m",
            "pytest",
            "tests/",
            "--collect-only",
            "-q",
            "-o",
            "addopts=",
            "-p",
            "no:cacheprovider",
        ],
        timeout=300,
    )
    n = sum(1 for ln in out.splitlines() if "::" in ln)
    if n > 0:
        c.detail = f"{n} tests collected (run `make test` to execute)"
        if "error" in out.lower() and rc != 0:
            c.status = "warn"
            c.detail += " — collection had errors"
    else:
        c.status = "warn"
        c.detail = "could not count tests (is pytest installed?)"
    return c


def check_git() -> Check:
    c = Check("git state")
    rc, branch = _run(["git", "rev-parse", "--abbrev-ref", "HEAD"])
    _, dirty = _run(["git", "status", "--porcelain"])
    dirty_n = len([ln for ln in dirty.splitlines() if ln.strip()])
    c.detail = f"branch={branch.strip()} · {dirty_n} uncommitted file(s)"
    return c


def check_secrets(strict: bool = False) -> Check:
    c = Check("secret scan (tracked files)")
    import re

    rc, files = _run(["git", "ls-files"])
    if rc != 0:
        # A scan that could not list the files has scanned nothing. As CI's
        # first step (--secrets-only) that is a failure, not a pass with a
        # warning; in the full dashboard it stays a warning.
        c.status = "fail" if strict else "warn"
        c.detail = "git ls-files failed: nothing was scanned"
        return c
    pat = re.compile("|".join(_SECRET_PATTERNS))
    hits = []
    skip_ext = (
        ".png",
        ".jpg",
        ".jpeg",
        ".gif",
        ".ico",
        ".db",
        ".npz",
        ".pkl",
        ".woff",
        ".woff2",
        ".lock",
    )
    for rel in files.splitlines():
        rel = rel.strip()
        if not rel or rel.endswith(skip_ext):
            continue
        path = os.path.join(ROOT, rel)
        try:
            with open(path, encoding="utf-8", errors="ignore") as fh:
                for i, line in enumerate(fh, 1):
                    if pat.search(line):
                        hits.append(f"{rel}:{i}")
                        break
        except Exception:
            continue
    if hits:
        c.status = "fail"
        c.detail = f"{len(hits)} possible secret(s): {', '.join(hits[:5])}"
    else:
        c.detail = "no token-shaped strings in tracked files"
    return c


CHECKS = [
    check_baselines,
    check_ruff,
    check_catalog,
    check_intake_review,
    check_benchmark_review,
    check_headline_stats,
    check_tests_collect,
    check_git,
    check_secrets,
]

_ICON = {"ok": "✓", "warn": "!", "fail": "✗"}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument(
        "--secrets-only",
        action="store_true",
        help="run ONLY the secret scan (fast; used by the pre-commit hook)",
    )
    args = ap.parse_args()

    checks = [lambda: check_secrets(strict=True)] if args.secrets_only else CHECKS
    results = [fn() for fn in checks]

    if args.json:
        print(json.dumps([r.as_dict() for r in results], indent=2))
    else:
        print("\n  MotoQuant health check")
        print("  " + "─" * 40)
        for r in results:
            print(f"  [{_ICON[r.status]}] {r.name:26s} {r.detail}")
        print("  " + "─" * 40)
        n_fail = sum(1 for r in results if r.status == "fail")
        n_warn = sum(1 for r in results if r.status == "warn")
        verdict = "HEALTHY" if n_fail == 0 else "NEEDS ATTENTION"
        print(f"  {verdict}  ({n_fail} fail, {n_warn} warn)\n")

    return 1 if any(r.status == "fail" for r in results) else 0


if __name__ == "__main__":
    raise SystemExit(main())
