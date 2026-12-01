"""Regression tests for the 2026-12-01 audit fixes.

* retail price adapters route on the URL's hostname, by whole labels;
* the chat agent's fetcher drops caller headers on an https -> http redirect;
* POST /api/simulate serializes its time series without changing a byte;
* the rate limiter sheds a batch of keys on overflow, not one at a time.
"""

from __future__ import annotations

import json
import os
import shutil
import tempfile

import pytest

pytest.importorskip("fastapi")

from fastapi.responses import JSONResponse  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

from motoquant import ratelimit  # noqa: E402

REPO_DB = os.path.join(os.path.dirname(os.path.dirname(__file__)), "motoquant.db")


# ─── retail adapters: hostname matching ──────────────────────────────────


@pytest.mark.parametrize(
    ("url", "expected"),
    [
        ("https://www.amazon.in/dp/B0X", "amazon"),
        ("https://amazon.in/dp/B0X", "amazon"),
        ("https://m.amazon.in:443/dp/B0X", "amazon"),
        # Substring and lstrip("www.") lookalikes must not reach an adapter.
        ("https://notamazon.in/dp/B0X", "generic"),
        ("https://amazon.in.evil.example/dp/B0X", "generic"),
        ("https://wamazon.in/dp/B0X", "generic"),
    ],
)
def test_fetch_price_routes_on_whole_host_labels(monkeypatch, url, expected):
    from motoquant.database import retail_adapters as ra

    calls = []
    monkeypatch.setattr(
        ra, "ADAPTERS", {"amazon.in": lambda u: calls.append("amazon") or None}
    )
    monkeypatch.setattr(
        ra, "_throttled_fetch", lambda u, *a, **k: calls.append("generic") or None
    )
    ra.fetch_price(url)
    assert calls[:1] == [expected]


# ─── web fetch: no API key over a downgraded redirect ────────────────────


def test_redirect_downgrade_to_http_drops_caller_headers(monkeypatch):
    from motoquant.llm import webtools

    seen = []

    def fake_once(url, *, timeout, headers):
        seen.append((url, dict(headers)))
        if len(seen) == 1:
            return 302, b"", "http://api.search.brave.com/landing"
        return 200, b"ok", None

    monkeypatch.setattr(webtools, "_http_get_once", fake_once)
    monkeypatch.setattr(webtools, "_check_url", lambda url: None)
    status, _ = webtools._http_get(
        "https://api.search.brave.com/res/v1/web/search?q=x",
        timeout=5,
        headers={"X-Subscription-Token": "token-value"},
    )
    assert status == 200
    assert seen[0][1].get("X-Subscription-Token") == "token-value"
    assert "X-Subscription-Token" not in seen[1][1]


def test_same_host_same_scheme_redirect_keeps_headers(monkeypatch):
    from motoquant.llm import webtools

    seen = []

    def fake_once(url, *, timeout, headers):
        seen.append(dict(headers))
        if len(seen) == 1:
            return 301, b"", "/res/v2/web/search?q=x"
        return 200, b"ok", None

    monkeypatch.setattr(webtools, "_http_get_once", fake_once)
    monkeypatch.setattr(webtools, "_check_url", lambda url: None)
    webtools._http_get(
        "https://api.search.brave.com/res/v1/web/search?q=x",
        timeout=5,
        headers={"X-Subscription-Token": "token-value"},
    )
    assert seen[1].get("X-Subscription-Token") == "token-value"


# ─── /api/simulate: same bytes, cheaper path ─────────────────────────────


@pytest.fixture()
def api_mod(monkeypatch):
    tmpdir = tempfile.mkdtemp(prefix="mq_audit_")
    db_path = os.path.join(tmpdir, "mq.db")
    shutil.copy(REPO_DB, db_path)
    monkeypatch.setenv("MOTOQUANT_DB", db_path)
    monkeypatch.setattr(ratelimit, "RATE_LIMIT_ENABLED", False)
    import motoquant.api as api

    api._db_conn = None
    yield api
    if api._db_conn is not None:
        api._db_conn.close()
    api._db_conn = None
    shutil.rmtree(tmpdir, ignore_errors=True)


def test_json_response_matches_jsonresponse_bytes(api_mod):
    payload = {"a": [1.25, 2.0, -0.0, 3], "b": {"name": "Ninja ZX-10R — ü"}}
    fast = api_mod._json_response(payload)
    assert fast.body == JSONResponse(payload).body
    assert fast.media_type == "application/json"


def test_json_response_falls_back_to_the_encoder(api_mod):
    from datetime import date

    # json.dumps cannot take a date; jsonable_encoder (the old path) can.
    resp = api_mod._json_response({"d": date(2026, 12, 1), "x": 1.5})
    assert json.loads(resp.body) == {"d": "2026-12-01", "x": 1.5}


def test_simulate_timeseries_equals_per_sample_rounding(api_mod):
    """The production route against a DB round-trip, checked against the
    old per-element formula applied to an independent engine run."""
    from motoquant import engine_select

    client = TestClient(api_mod.app)
    bike_id = api_mod._get_db().execute("SELECT MIN(id) FROM bike_models").fetchone()[0]
    resp = client.post("/api/simulate", json={"bike_id": bike_id})
    assert resp.status_code == 200, resp.text
    ts = resp.json()["timeseries"]

    cfg = api_mod._build_config(
        bike_id=bike_id,
        bike_preset=None,
        power_boost_pct=0.0,
        mass_delta_kg=0.0,
        rider_mass_kg=75.0,
    )
    sim = engine_select.make_engine(cfg).run()
    step = max(1, len(sim.t) // 1000)
    idx = range(0, len(sim.t), step)

    def old(arr, f):
        return [f(arr[i]) for i in idx if i < len(arr)]

    assert ts["t_s"] == old(sim.t, lambda v: round(float(v), 4))
    assert ts["v_kmh"] == old(sim.v, lambda v: round(float(v) * 3.6, 2))
    assert ts["rpm"] == old(sim.rpm, lambda v: round(float(v), 0))
    assert ts["gear"] == old(sim.gear, lambda v: int(v))
    assert ts["accel_g"] == old(sim.a, lambda v: round(float(v) / 9.81, 3))
    assert ts["F_drag_N"] == old(sim.F_drag, lambda v: round(float(v), 0))


# ─── rate limiter: batch eviction ────────────────────────────────────────


def test_overflow_sheds_to_the_eviction_target(monkeypatch):
    ratelimit.reset()
    t = [1000.0]
    monkeypatch.setattr(ratelimit.time, "monotonic", lambda: t[0])
    for i in range(ratelimit._MAX_KEYS + 2):
        ratelimit.check(f"flood:{i}", 5, 60)
    # One overflow sheds a batch, so the next requests do not each re-sort
    # the whole table.
    assert len(ratelimit._WINDOWS) <= ratelimit._EVICT_TARGET + 2
    ratelimit.reset()
