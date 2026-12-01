"""
Web lookup tools for the MotoQuant chat agent.

Two capabilities, both server-side and defensive:

  web_search(query)  -- search the public web. Provider selected via env:
                          SEARCH_PROVIDER=brave   + SEARCH_API_KEY  (Brave Search API)
                          SEARCH_PROVIDER=serper  + SEARCH_API_KEY  (serper.dev)
                        With no key configured it falls back to the free
                        DuckDuckGo HTML endpoint (no account needed; fragile
                        by nature, so failures degrade to an empty result
                        with a note rather than an exception).
  web_fetch(url)     -- fetch a page and return readable text (tags stripped,
                        whitespace collapsed, hard-capped size).

Security posture:
  * web_fetch refuses non-http(s) schemes, any host that is not public
    unicast (private/loopback/link-local/CGNAT/reserved — SSRF guard; the API
    runs on Render next to internal endpoints), embedded credentials, and
    URLs whose host two parsers would read differently (backslash/whitespace
    tricks). Every redirect hop is re-checked.
  * Responses are size-capped (512 KB raw, 8 KB extracted text) so a hostile
    page cannot balloon the LLM context or the process memory.
  * All failures return {"error": ...} instead of raising — the agent loop
    treats tool errors as data.

Uses `requests` (pinned explicitly in requirements-api.txt) with a stdlib
urllib fallback, mirroring the
weather_repo / bikez lazy-import pattern.
"""

from __future__ import annotations

import html as _html
import ipaddress
import json
import logging
import os
import re
import socket
import time
import urllib.error
import urllib.parse
import urllib.request

logger = logging.getLogger(__name__)

FETCH_TIMEOUT_S = 12.0
SEARCH_TIMEOUT_S = 10.0
MAX_RAW_BYTES = 512 * 1024
MAX_TEXT_CHARS = 8_000
MAX_RESULTS = 8
# Redirects are followed manually so the SSRF guard can re-run on every hop
# (see _http_get). Bound the chain to stop redirect loops.
MAX_REDIRECTS = 5
_UA = (
    "Mozilla/5.0 (compatible; MotoQuantBot/1.0; +https://motoquant.in) python-requests"
)


def web_enabled() -> bool:
    """Web tools are on unless explicitly disabled."""
    return os.environ.get("MOTOQUANT_WEB_TOOLS", "1").lower() not in (
        "0",
        "false",
        "off",
    )


# ─── SSRF guard ───────────────────────────────────────────────────────────


def _ip_is_blocked(ip: ipaddress.IPv4Address | ipaddress.IPv6Address) -> bool:
    """True for any address that is not plain public unicast.

    ``not ip.is_global`` is the load-bearing test: it also covers ranges the
    individual flags miss, e.g. 100.64.0.0/10 (shared / carrier-grade NAT,
    which holds Alibaba Cloud's metadata service 100.100.100.200 and Tailscale
    nodes), 192.0.0.0/24 and the benchmarking ranges. The explicit flags stay
    as belt-and-braces (multicast can be "global").
    """
    mapped = getattr(ip, "ipv4_mapped", None)
    if mapped is not None and _ip_is_blocked(mapped):
        return True
    return (
        not ip.is_global
        or ip.is_private
        or ip.is_loopback
        or ip.is_link_local
        or ip.is_reserved
        or ip.is_multicast
        or ip.is_unspecified
    )


def _host_is_private(host: str) -> bool:
    """True when `host` resolves to any non-public address (fail closed)."""
    try:
        infos = socket.getaddrinfo(host, None)
    except OSError:
        return True  # unresolvable — refuse
    for info in infos:
        ip_str = info[4][0]
        try:
            ip = ipaddress.ip_address(ip_str)
        except ValueError:
            return True
        if _ip_is_blocked(ip):
            return True
    return False


# Characters that let two URL parsers disagree about where the authority ends.
# urllib.parse treats "\" as an ordinary userinfo character, while urllib3 /
# requests (WHATWG-style) treat it as a path separator, so
# "http://127.0.0.1\@example.com/" validated as example.com and CONNECTED to
# 127.0.0.1. Whitespace and control characters are stripped or reinterpreted
# differently by each parser, so they are refused outright too.
_URL_FORBIDDEN_RE = re.compile(r"[\\\s\x00-\x1f\x7f]")


def _norm_host(host: str) -> str:
    """Lower-case, bracket-free, IDNA-encoded host for parser comparison
    (urllib3 punycodes 'bücher.de' while urllib.parse keeps it as typed)."""
    host = (host or "").strip("[]").lower()
    if not host.isascii():
        try:
            host = host.encode("idna").decode("ascii")
        except UnicodeError:
            return "\x00invalid"  # never equal to a real host -> refused
    return host


def _requests_host(url: str) -> str | None:
    """Host as the HTTP client (requests -> urllib3) will see it, or None if
    urllib3 is unavailable (the stdlib fallback parses like urllib.parse)."""
    try:
        from urllib3.util import parse_url
    except ImportError:  # pragma: no cover - urllib3 ships with requests
        return None
    try:
        host = parse_url(url).host
    except Exception:  # noqa: BLE001 - urllib3 raises LocationParseError & co.
        return ""
    return _norm_host(host or "")


def _check_url(url: str) -> str | None:
    """Return an error string if `url` must not be fetched, else None."""
    if _URL_FORBIDDEN_RE.search(url):
        return "URL contains a backslash, whitespace or control character"
    try:
        parsed = urllib.parse.urlparse(url)
        parsed.port  # noqa: B018 - raises ValueError on a malformed port
    except ValueError:
        return "invalid URL"
    if parsed.scheme not in ("http", "https"):
        return f"unsupported scheme {parsed.scheme!r} (http/https only)"
    if not parsed.hostname:
        return "URL has no host"
    if "@" in parsed.netloc or parsed.username or parsed.password:
        return "URLs with embedded credentials (user@host) are not fetched"
    client_host = _requests_host(url)
    if client_host is not None and client_host != _norm_host(parsed.hostname):
        return "URL host is ambiguous (parsers disagree)"
    if _host_is_private(parsed.hostname):
        return "host resolves to a private or reserved address"
    return None


# ─── HTTP plumbing ────────────────────────────────────────────────────────


class _NoRedirectHandler(urllib.request.HTTPRedirectHandler):
    """urllib redirect handler that never auto-follows — a 3xx surfaces as an
    HTTPError so the caller can re-validate the target against the SSRF guard."""

    def redirect_request(self, *args, **kwargs):  # noqa: D102
        return None


def _http_get_once(
    url: str, *, timeout: float, headers: dict[str, str]
) -> tuple[int, bytes, str | None]:
    """Single GET with automatic redirects DISABLED.

    Returns (status, body[:MAX_RAW_BYTES], location_header_or_None). The body
    is only meaningful for a final (non-redirect) response.
    """
    try:
        import requests  # lazy — transitive dep, pinned in requirements-api.txt

        # stream=True defers the body download; we read only the first
        # MAX_RAW_BYTES, so the connection must be explicitly closed or it
        # leaks out of the pool (we never consume the rest of the stream).
        resp = requests.get(
            url, timeout=timeout, headers=headers, stream=True, allow_redirects=False
        )
        try:
            body = resp.raw.read(MAX_RAW_BYTES, decode_content=True) or b""
            return resp.status_code, body, resp.headers.get("Location")
        finally:
            resp.close()
    except ImportError:
        pass
    opener = urllib.request.build_opener(_NoRedirectHandler)
    req = urllib.request.Request(url, headers=headers)
    try:
        with opener.open(req, timeout=timeout) as resp:  # noqa: S310
            return resp.status, resp.read(MAX_RAW_BYTES), resp.headers.get("Location")
    except urllib.error.HTTPError as exc:
        # With _NoRedirectHandler a 3xx is raised here; read its Location.
        loc = exc.headers.get("Location") if exc.headers else None
        return exc.code, b"", loc


def _http_get(
    url: str, *, timeout: float, headers: dict[str, str] | None = None
) -> tuple[int, bytes]:
    """GET `url` following redirects MANUALLY, returning (status, body).

    Every redirect hop's target is re-checked with :func:`_check_url` before it
    is fetched. ``requests``/``urllib`` would otherwise follow a 3xx from an
    allowed public page straight to an internal address (cloud-metadata
    169.254.169.254, localhost, RFC-1918), bypassing the initial guard entirely
    — the classic redirect-based SSRF. (Residual: a host that rebinds DNS
    between the guard's resolution and the socket's connect is not closed here;
    the practically-exploitable hole is the unchecked redirect, which is.)
    """
    hdrs = {"User-Agent": _UA, "Accept-Language": "en"}
    if headers:
        hdrs.update(headers)
    # `timeout` is the budget for the WHOLE redirect chain, not per hop — else a
    # server could chain MAX_REDIRECTS slow hops for (MAX_REDIRECTS+1)*timeout
    # of wall time. Each hop gets whatever is left on the deadline.
    deadline = time.monotonic() + timeout
    current = url
    for _ in range(MAX_REDIRECTS + 1):
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise TimeoutError("fetch exceeded total timeout across redirects")
        status, body, location = _http_get_once(
            current, timeout=max(0.5, remaining), headers=hdrs
        )
        if status in (301, 302, 303, 307, 308) and location:
            target = urllib.parse.urljoin(current, location)
            err = _check_url(target)
            if err:
                raise ValueError(f"blocked redirect to a disallowed host ({err})")
            cur_parts = urllib.parse.urlsplit(current)
            tgt_parts = urllib.parse.urlsplit(target)
            if (tgt_parts.hostname, tgt_parts.scheme) != (
                cur_parts.hostname,
                cur_parts.scheme,
            ):
                # Caller headers can carry an API key (Brave's
                # X-Subscription-Token): never hand them to another host, nor
                # to the same host over a downgraded (https -> http) scheme.
                hdrs = {"User-Agent": _UA, "Accept-Language": "en"}
            current = target
            continue
        return status, body
    raise ValueError(f"too many redirects (> {MAX_REDIRECTS})")


def _extract_text(raw: bytes) -> str:
    """Crude but dependency-free HTML → readable text."""
    try:
        text = raw.decode("utf-8", errors="replace")
    except Exception:  # noqa: BLE001
        return ""
    # Drop script/style/nav noise before stripping tags.
    text = re.sub(
        r"<(script|style|noscript|svg|header|footer|nav)[^>]*>.*?</\1>",
        " ",
        text,
        flags=re.IGNORECASE | re.DOTALL,
    )
    text = re.sub(r"<br\s*/?>|</p>|</div>|</li>|</h[1-6]>", "\n", text, flags=re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    text = _html.unescape(text)
    text = re.sub(r"[ \t\r\f\v]+", " ", text)
    text = re.sub(r"\n\s*\n+", "\n", text)
    return text.strip()[:MAX_TEXT_CHARS]


# ─── Search providers ─────────────────────────────────────────────────────


def _search_brave(query: str, api_key: str, count: int) -> list[dict]:
    url = "https://api.search.brave.com/res/v1/web/search?" + urllib.parse.urlencode(
        {"q": query, "count": count}
    )
    status, body = _http_get(
        url,
        timeout=SEARCH_TIMEOUT_S,
        headers={"X-Subscription-Token": api_key, "Accept": "application/json"},
    )
    if status != 200:
        raise RuntimeError(f"Brave search HTTP {status}")
    data = json.loads(body)
    out = []
    for item in (data.get("web") or {}).get("results", [])[:count]:
        out.append(
            {
                "title": item.get("title") or "",
                "url": item.get("url") or "",
                "snippet": item.get("description") or "",
            }
        )
    return out


def _search_serper(query: str, api_key: str, count: int) -> list[dict]:
    try:
        import requests
    except ImportError as e:  # pragma: no cover - requests is pinned
        raise RuntimeError("requests package unavailable for serper search") from e
    resp = requests.post(
        "https://google.serper.dev/search",
        timeout=SEARCH_TIMEOUT_S,
        headers={"X-API-KEY": api_key, "Content-Type": "application/json"},
        json={"q": query, "num": count},
    )
    if resp.status_code != 200:
        raise RuntimeError(f"Serper search HTTP {resp.status_code}")
    data = resp.json()
    out = []
    for item in data.get("organic", [])[:count]:
        out.append(
            {
                "title": item.get("title") or "",
                "url": item.get("link") or "",
                "snippet": item.get("snippet") or "",
            }
        )
    return out


_DDG_RESULT_RE = re.compile(
    r'<a[^>]+class="result__a"[^>]+href="(?P<href>[^"]+)"[^>]*>(?P<title>.*?)</a>'
    r".*?"
    r'(?:<a[^>]+class="result__snippet"[^>]*>(?P<snippet>.*?)</a>)?',
    re.DOTALL,
)


def _ddg_decode_href(href: str) -> str:
    """DuckDuckGo HTML wraps result URLs as /l/?uddg=<encoded>."""
    if "uddg=" in href:
        qs = urllib.parse.urlparse(href).query
        params = urllib.parse.parse_qs(qs)
        if params.get("uddg"):
            return params["uddg"][0]
    return href


def _search_duckduckgo(query: str, count: int) -> list[dict]:
    url = "https://html.duckduckgo.com/html/?" + urllib.parse.urlencode({"q": query})
    status, body = _http_get(url, timeout=SEARCH_TIMEOUT_S)
    if status != 200:
        raise RuntimeError(f"DuckDuckGo HTTP {status}")
    text = body.decode("utf-8", errors="replace")
    out = []
    for m in _DDG_RESULT_RE.finditer(text):
        title = re.sub(r"<[^>]+>", "", m.group("title") or "").strip()
        snippet = re.sub(r"<[^>]+>", "", m.group("snippet") or "").strip()
        href = _ddg_decode_href(_html.unescape(m.group("href") or ""))
        if title and href.startswith("http"):
            out.append(
                {
                    "title": _html.unescape(title),
                    "url": href,
                    "snippet": _html.unescape(snippet),
                }
            )
        if len(out) >= count:
            break
    return out


# ─── Public surface ───────────────────────────────────────────────────────


def web_search(query: str, *, max_results: int = 5) -> dict:
    """Search the web. Returns {"results": [{title,url,snippet}], "provider": str}
    or {"error": str, "results": []} — never raises."""
    if not web_enabled():
        return {"error": "web tools disabled (MOTOQUANT_WEB_TOOLS=0)", "results": []}
    query = (query or "").strip()
    if not query:
        return {"error": "empty query", "results": []}
    count = max(1, min(int(max_results or 5), MAX_RESULTS))

    provider = (os.environ.get("SEARCH_PROVIDER") or "").lower()
    api_key = os.environ.get("SEARCH_API_KEY")
    attempts: list[tuple[str, Exception]] = []

    if provider == "brave" and api_key:
        try:
            return {
                "provider": "brave",
                "results": _search_brave(query, api_key, count),
            }
        except Exception as e:  # noqa: BLE001
            attempts.append(("brave", e))
    elif provider == "serper" and api_key:
        try:
            return {
                "provider": "serper",
                "results": _search_serper(query, api_key, count),
            }
        except Exception as e:  # noqa: BLE001
            attempts.append(("serper", e))

    try:
        return {
            "provider": "duckduckgo",
            "results": _search_duckduckgo(query, count),
        }
    except Exception as e:  # noqa: BLE001
        attempts.append(("duckduckgo", e))

    detail = "; ".join(f"{name}: {exc}" for name, exc in attempts)
    # The query is visitor text: log its length only.
    logger.warning("web_search failed (query_len=%d): %s", len(query), detail)
    return {"error": f"search unavailable ({detail})", "results": []}


def web_fetch(url: str) -> dict:
    """Fetch a page as readable text. Returns {"url", "text"} or {"error"} —
    never raises."""
    if not web_enabled():
        return {"error": "web tools disabled (MOTOQUANT_WEB_TOOLS=0)"}
    url = (url or "").strip()
    err = _check_url(url)
    if err:
        return {"error": err, "url": url}
    try:
        status, body = _http_get(url, timeout=FETCH_TIMEOUT_S)
    except Exception as e:  # noqa: BLE001
        return {"error": f"fetch failed: {type(e).__name__}: {e}", "url": url}
    if status >= 400:
        return {"error": f"HTTP {status}", "url": url}
    text = _extract_text(body)
    if not text:
        return {"error": "no readable text extracted", "url": url}
    return {"url": url, "text": text}
