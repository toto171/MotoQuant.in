"""Regression tests for the API and rate-limit fixes of the 2026-12-22 audit
(reports/codebase_audit_2026_12_22.md, rows S1 to S12).

Every route test goes through the production path: HTTP against a copy of the
shipped catalog.
"""

from __future__ import annotations

import asyncio
import os
import shutil
import tempfile

import pytest

pytest.importorskip("fastapi")

from fastapi.testclient import TestClient  # noqa: E402
from starlette.datastructures import Headers  # noqa: E402

from motoquant import ratelimit  # noqa: E402

REPO_DB = os.path.join(os.path.dirname(os.path.dirname(__file__)), "motoquant.db")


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


@pytest.fixture()
def client(api_mod):
    return TestClient(api_mod.app)


def _bike_id(api_mod, model_like: str) -> int:
    row = (
        api_mod._get_db()
        .execute(
            "SELECT id FROM bike_models WHERE model_name LIKE ? ORDER BY id",
            (model_like,),
        )
        .fetchone()
    )
    assert row is not None, model_like
    return row[0]


# ─── S1: a distance the run never reached has no time ────────────────────


def test_distance_run_that_hits_the_time_cap_is_not_a_result(client):
    # A mile takes the K5 about 26 s; five seconds of sim time is not enough.
    r = client.post(
        "/api/simulate/distance",
        json={"bike_id": 1, "distance_m": 1609.344, "max_time_s": 5},
    )
    assert r.status_code == 422, r.text
    assert "1,609 m" in r.json()["detail"]


def test_distance_run_that_finishes_still_answers(client):
    r = client.post("/api/simulate/distance", json={"bike_id": 1, "distance_m": 1000})
    assert r.status_code == 200, r.text
    assert 15.0 < r.json()["time_s"] < 22.0


# ─── S2: uploads are capped before they are spooled ──────────────────────


def _raw_post(app, path: str, chunks, headers) -> tuple[int, int]:
    """(status, bytes the app pulled) for a body sent in ``chunks``."""
    pulled = 0
    queue = list(chunks)
    status: list[int] = []

    async def receive():
        nonlocal pulled
        if not queue:
            return {"type": "http.request", "body": b"", "more_body": False}
        chunk = queue.pop(0)
        pulled += len(chunk)
        return {"type": "http.request", "body": chunk, "more_body": bool(queue)}

    async def send(message):
        if message["type"] == "http.response.start":
            status.append(message["status"])

    scope = {
        "type": "http",
        "asgi": {"version": "3.0"},
        "http_version": "1.1",
        "method": "POST",
        "scheme": "http",
        "path": path,
        "raw_path": path.encode(),
        "query_string": b"",
        "root_path": "",
        "headers": headers,
        "client": ("203.0.113.5", 4000),
        "server": ("testserver", 80),
    }
    asyncio.run(app(scope, receive, send))
    return status[0], pulled


def test_chunked_upload_stops_at_the_cap(api_mod):
    boundary = b"audit-boundary"
    head = (
        b"--" + boundary + b"\r\n"
        b'Content-Disposition: form-data; name="file"; filename="run.csv"\r\n'
        b"Content-Type: text/csv\r\n\r\n"
    )
    megabyte = b"0,0,0\n" * (1024 * 1024 // 6)
    # 60 MB offered with no Content-Length; the cap is 25 MB.
    chunks = [head] + [megabyte] * 60
    status, pulled = _raw_post(
        api_mod.app,
        "/api/calibrate/dragy",
        chunks,
        [(b"content-type", b"multipart/form-data; boundary=" + boundary)],
    )
    assert status == 413
    assert pulled <= api_mod.MAX_UPLOAD_BYTES + 2 * 1024 * 1024


def test_declared_oversize_upload_is_refused_unread(api_mod):
    status, pulled = _raw_post(
        api_mod.app,
        "/api/calibrate/dyno",
        [b"x" * 1024],
        [
            (b"content-type", b"multipart/form-data; boundary=b"),
            (b"content-length", str(200 * 1024 * 1024).encode()),
        ],
    )
    assert status == 413
    assert pulled == 0


# ─── S3 / S9: who a rate-limit bucket belongs to ─────────────────────────


class _Request:
    def __init__(self, xff: str | None = None, cf: str | None = None, peer="10.0.0.9"):
        raw = []
        if xff:
            raw.append((b"x-forwarded-for", xff.encode()))
        if cf:
            raw.append((b"cf-connecting-ip", cf.encode()))
        self.headers = Headers(raw=raw)
        self.client = type("Client", (), {"host": peer})()


def test_ipv6_clients_key_on_their_64(monkeypatch):
    monkeypatch.delenv("RENDER", raising=False)
    monkeypatch.delenv("MOTOQUANT_TRUSTED_PROXY_HOPS", raising=False)
    a = ratelimit.client_ip(_Request(peer="2001:db8:aa:bb::1"))
    b = ratelimit.client_ip(_Request(peer="2001:db8:aa:bb:1234:5678:9abc:def0"))
    other = ratelimit.client_ip(_Request(peer="2001:db8:aa:cc::1"))
    assert a == b == "2001:db8:aa:bb::/64"
    assert other != a


def test_ipv4_and_mapped_addresses_key_on_the_ipv4_address():
    assert ratelimit._bucket_address("198.51.100.7") == "198.51.100.7"
    assert ratelimit._bucket_address("::ffff:198.51.100.7") == "198.51.100.7"
    assert ratelimit._bucket_address("unknown") == "unknown"


def test_rotating_inside_one_64_shares_one_bucket(monkeypatch):
    monkeypatch.delenv("RENDER", raising=False)
    monkeypatch.setattr(ratelimit, "RATE_LIMIT_ENABLED", True)
    ratelimit.reset()
    allowed = 0
    for i in range(1, 41):
        req = _Request(peer=f"2001:db8:aa:bb::{i:x}")
        try:
            ratelimit.enforce(req, "audit64", 30, 60.0)
            allowed += 1
        except Exception as exc:
            assert getattr(exc, "status_code", None) == 429
    ratelimit.reset()
    assert allowed == 30


def test_unlisted_edge_on_render_does_not_put_everyone_in_one_bucket(monkeypatch):
    monkeypatch.setenv("RENDER", "true")
    monkeypatch.delenv("MOTOQUANT_TRUSTED_PROXY_HOPS", raising=False)
    # 8.8.8.8 / 8.8.4.4 stand for edge addresses outside the published list.
    a = ratelimit.client_ip(
        _Request("198.51.100.7, 8.8.8.8, 10.0.0.5", cf="198.51.100.7")
    )
    b = ratelimit.client_ip(
        _Request("203.0.113.9, 8.8.4.4, 10.0.0.5", cf="203.0.113.9")
    )
    assert a == "8.8.8.8" and b == "8.8.4.4"
    # Never the value the client sent, and never Render's private hop.
    assert "10.0.0.5" not in (a, b)


# ─── S4 / D8: a venue keeps its surface; a recorded 0 is a reading ───────


def test_venue_without_seasonal_rows_keeps_its_surface(api_mod):
    from motoquant.database.venue_repo import VenueRepository

    conn = api_mod._get_db()
    row = conn.execute(
        "SELECT v.id, v.surface_type FROM venues v WHERE v.surface_type = 'salt' "
        "AND NOT EXISTS (SELECT 1 FROM venue_seasonal s WHERE s.venue_id = v.id) "
        "ORDER BY v.id"
    ).fetchone()
    assert row is not None, "the catalog has a salt venue without seasonal rows"
    env = VenueRepository(conn).to_environment(row[0])
    assert env.track_surface == "salt"


def test_recorded_zero_weather_is_kept():
    from motoquant.database.bridge import venue_row_to_environment

    venue = {
        "name": "Cold strip",
        "altitude_m": 10.0,
        "surface_type": "asphalt",
        "track_gradient_pct": 0.0,
        "track_heading_deg": 0.0,
    }
    weather = {
        "ambient_temp_c": 0.0,
        "relative_humidity_pct": 0.0,
        "barometric_pressure_hpa": None,
        "wind_speed_ms": 0.0,
        "wind_direction_deg": 0.0,
        "track_temp_c": 0.0,
    }
    env = venue_row_to_environment(venue, weather)
    assert env.ambient_temp_c == 0.0
    assert env.relative_humidity_pct == 0.0
    assert env.track_temp_c == 0.0
    assert env.barometric_pressure_hpa == 1013.25


# ─── S6: one tyre id for both ends applies its grip once ─────────────────


def test_same_tyre_front_and_rear_applies_the_grip_ratio_once(api_mod, client):
    row = (
        api_mod._get_db()
        .execute("SELECT id FROM tire_models WHERE position = 'both' ORDER BY id")
        .fetchone()
    )
    assert row is not None, "the catalog has a tyre sold for both ends"
    tyre = row[0]
    rear = client.post("/api/simulate/quick", json={"bike_id": 1, "rear_tire_id": tyre})
    both = client.post(
        "/api/simulate/quick",
        json={"bike_id": 1, "rear_tire_id": tyre, "front_tire_id": tyre},
    )
    assert rear.status_code == both.status_code == 200, (rear.text, both.text)
    assert both.json()["et_quarter_s"] == rear.json()["et_quarter_s"]
    stock = client.post("/api/simulate/quick", json={"bike_id": 1}).json()
    assert rear.json()["et_quarter_s"] != stock["et_quarter_s"]


# ─── S7: the surrogate route honours altitude ────────────────────────────


def test_surrogate_predict_uses_the_altitude_it_is_given(client):
    def predict(**extra):
        r = client.post("/api/surrogate/predict", json={"bike_id": 1, **extra})
        if r.status_code == 503:
            pytest.skip("surrogate model not available")
        assert r.status_code == 200, r.text
        return r.json()["et_s"]

    default = predict()
    sea = predict(altitude_m=0)
    high = predict(altitude_m=3000)
    assert sea < default < high


# ─── S8: a mass change cannot remove most of the bike ────────────────────


def test_mass_delta_cannot_remove_more_than_half_the_bike(api_mod, client):
    grom = _bike_id(api_mod, "%Grom%")
    r = client.post(
        "/api/simulate/quick", json={"bike_id": grom, "mass_delta_kg": -100}
    )
    assert r.status_code == 422, r.text
    assert "dry mass" in r.json()["detail"]
    ok = client.post(
        "/api/simulate/quick", json={"bike_id": grom, "mass_delta_kg": -20}
    )
    assert ok.status_code == 200, ok.text
    # A litre bike keeps the full range of the field.
    k5 = client.post("/api/simulate/quick", json={"bike_id": 1, "mass_delta_kg": -80})
    assert k5.status_code == 200, k5.text


# ─── S10: a typed location names a venue, or it does not ─────────────────


@pytest.mark.parametrize(
    ("typed", "expected"),
    [
        ("Santa Pod", "Santa Pod Raceway (UK)"),
        ("santa_pod", "Santa Pod Raceway (UK)"),
        ("BIC", "Buddh International Circuit (BIC)"),
        ("Noida", "Buddh International Circuit (BIC)"),
        ("Bonneville", "Bonneville Salt Flats (USA)"),
        ("texas mile (usa)", "Texas Mile (USA)"),
        ("Al Ain", "Al-Ain Raceway (UAE)"),
        # Wildcards, single letters, countries and words several venues
        # share name no venue.
        ("%", None),
        ("_", None),
        ("a", None),
        ("USA", None),
        ("UK", None),
        ("Bolivia", None),
        ("Raceway", None),
        ("Salt", None),
    ],
)
def test_seeded_venue_match(api_mod, typed, expected):
    venue = api_mod._match_seeded_venue(api_mod._get_db(), typed)
    assert (venue or {}).get("name") == expected


def test_a_country_name_does_not_move_the_run_to_a_salt_flat(client):
    r = client.post(
        "/api/venues/resolve", json={"location": "Bolivia", "seeded_only": True}
    )
    assert r.status_code == 404, r.text


# ─── S11: validation gaps ────────────────────────────────────────────────


def test_huge_offset_is_a_validation_error_not_a_500(client):
    r = client.get("/api/bikes", params={"offset": 10**20})
    assert r.status_code == 422, r.text


def test_outlaw_goal_is_validated(client):
    r = client.post("/api/jobs/outlaw", json={"bike_id": 1, "goal": "banana"})
    assert r.status_code == 422, r.text


def test_mcp_local_limits_are_clamped_to_at_least_one(api_mod):
    from motoquant import mcp_server

    seen = {}

    class Backend:
        def list_bikes(self, **kw):
            seen["bikes"] = kw["limit"]
            return {"bikes": [], "total": 0}

        def list_parts(self, **kw):
            seen["parts"] = kw["limit"]
            return {"parts": [], "total": 0}

    mcp_server._t_search_bikes(Backend(), {"limit": -1})
    mcp_server._t_search_parts(Backend(), {"limit": -1})
    assert seen == {"bikes": 1, "parts": 1}


def test_mcp_local_rejected_argument_is_a_tool_error(api_mod):
    from motoquant import mcp_server

    backend = mcp_server.LocalBackend()
    with pytest.raises(mcp_server.ToolError):
        backend.simulate_quick({"bike_id": 1, "rider_mass_kg": 5})


def test_forced_native_without_a_core_is_reported_unavailable(monkeypatch):
    from motoquant import engine_select

    monkeypatch.setenv("MOTOQUANT_ENGINE", "native")
    monkeypatch.setattr(engine_select, "fallback_reason", lambda: "stale")
    info = engine_select.engine_info()
    assert info["engine"] == "unavailable"
    assert "stale" in info["native_error"]


# ─── S12: compare and top speed write the same bytes, cheaper ────────────


def test_top_speed_and_compare_bodies_are_plain_json(client):
    ts = client.post(
        "/api/simulate/top-speed", json={"bike_id": 1, "include_timeseries": True}
    )
    assert ts.status_code == 200, ts.text
    assert ts.headers["content-type"] == "application/json"
    assert ts.json()["terminal_velocity_kmh"] > 250
    cmp_ = client.post(
        "/api/simulate/compare",
        json={"a_bike_id": 1, "b_bike_id": 1, "b_power_boost_pct": 5},
    )
    assert cmp_.status_code == 200, cmp_.text
    assert cmp_.json()["b"]["et_quarter_s"] < cmp_.json()["a"]["et_quarter_s"]


# ─── S5: the CLI swaps a tyre the way the API does ───────────────────────


def _cli_quarter(db_path: str, *args: str) -> str:
    import subprocess
    import sys

    out = subprocess.run(
        [sys.executable, "-m", "motoquant.run", "--db", db_path, "sim", *args],
        capture_output=True,
        text=True,
        timeout=300,
    )
    assert out.returncode == 0, out.stderr[-2000:]
    line = next(ln for ln in out.stdout.splitlines() if "1/4 mile" in ln)
    return line.split()[2]


def test_cli_fitting_the_oem_rear_tyre_changes_nothing(api_mod):
    conn = api_mod._get_db()
    from motoquant.database.tire_repo import oem_rear_tyre_mu

    # A catalog bike with an OEM rear tyre on file, and that tyre's row.
    row = conn.execute(
        "SELECT btf.bike_model_id, btf.tire_model_id FROM bike_tire_fitments btf "
        "WHERE btf.position = 'rear' AND btf.fitment_type = 'oem' "
        "ORDER BY btf.is_default DESC, btf.bike_model_id DESC LIMIT 1"
    ).fetchone()
    assert row is not None
    bike_id, tyre_id = row
    assert oem_rear_tyre_mu(conn, bike_id) is not None
    db_path = os.environ["MOTOQUANT_DB"]
    stock = _cli_quarter(db_path, "--bike-id", str(bike_id))
    own = _cli_quarter(db_path, "--bike-id", str(bike_id), "--rear-tire", str(tyre_id))
    assert own == stock


def test_cli_and_api_agree_on_a_tyre_swap(api_mod, client):
    conn = api_mod._get_db()
    tyre = conn.execute(
        "SELECT id FROM tire_models WHERE position IN ('rear', 'both') "
        "ORDER BY mu_peak DESC, id LIMIT 1"
    ).fetchone()[0]
    api_et = client.post(
        "/api/simulate/quick", json={"bike_id": 1, "rear_tire_id": tyre}
    ).json()["et_quarter_s"]
    cli_et = _cli_quarter(
        os.environ["MOTOQUANT_DB"], "--bike-id", "1", "--rear-tire", str(tyre)
    )
    assert float(cli_et) == pytest.approx(api_et, abs=6e-4)
    assert (
        api_et
        != client.post("/api/simulate/quick", json={"bike_id": 1}).json()[
            "et_quarter_s"
        ]
    )


# ─── C7: chat tools are held to the simulation routes' limits ────────────


@pytest.mark.parametrize(
    "bad",
    [
        {"altitude_m": -5000},
        {"humidity_pct": 500},
        {"headwind_kmh": -10000},
        {"power_boost_pct": 1e6},
        {"ambient_temp_c": float("nan")},
        {"rider_mass_kg": 5},
        {"part_ids": list(range(1, 100))},
    ],
)
def test_chat_tool_arguments_outside_the_route_limits_are_refused(bad):
    from motoquant.llm import agent

    with pytest.raises(ValueError):
        agent._check_arg_bounds({"bike_id": 1, **bad})


def test_chat_tool_arguments_inside_the_limits_pass():
    from motoquant.llm import agent

    agent._check_arg_bounds(
        {
            "bike_id": 1,
            "altitude_m": 1500,
            "humidity_pct": 60,
            "headwind_kmh": 20,
            "power_boost_pct": 10,
            "mass_delta_kg": -10,
            "rider_mass_kg": 90,
            "part_ids": [1, 2, 3],
            "ambient_temp_c": None,
        }
    )


# ─── C9 (rest): a mistyped id list is a usage error, not a traceback ─────


@pytest.mark.parametrize(
    "argv",
    [
        ["sim", "--bike-id", "1", "--apply-parts", "99999,abc"],
        ["analysis", "roi", "--bike-id", "1", "--part-ids", "1,x"],
        ["parts", "--build-cost", "1,,2"],
    ],
    ids=["sim --apply-parts", "analysis roi --part-ids", "parts --build-cost"],
)
def test_cli_rejects_a_mistyped_id_list_in_one_line(api_mod, argv):
    import subprocess
    import sys

    out = subprocess.run(
        [sys.executable, "-m", "motoquant.run", "--db", os.environ["MOTOQUANT_DB"]]
        + argv,
        capture_output=True,
        text=True,
        timeout=300,
    )
    assert out.returncode == 2, out.stderr[-2000:]
    assert "Traceback" not in out.stderr
    assert "expected comma-separated ids" in out.stderr


def test_cli_still_takes_a_well_formed_id_list(api_mod):
    # an id that is well formed but not in the catalog is skipped with a
    # warning, as before; the run itself succeeds
    assert _cli_quarter(
        os.environ["MOTOQUANT_DB"], "--bike-id", "1", "--apply-parts", " 99999 , 1 "
    )
