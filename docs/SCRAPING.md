# Web scraping toolkit (Scrapling, dev-side)

> Added July 19, 2026. The toolkit fetches bike-spec pages with
> [Scrapling](https://github.com/D4Vinci/Scrapling) (BSD-3) and parses them
> with the repo's existing stdlib parser. Its job is to make fetching
> reliable again, because bikez.com bot-walls the legacy `requests` crawler.
> Every scraped spec goes through the validator and the automated intake
> review (December 2026) before any import; there is no manual
> adjudication step.

## Hard rules

1. Dev-side only. `scrapling` lives in `requirements-scrape.txt` and must
   never be added to `requirements-api.txt`: the prod image (Render,
   512 MB) carries no scraping stack. `motoquant/scraper/fetcher.py` only
   soft-imports scrapling. Without it you get a typed
   `ScraplingNotInstalled` error at fetch time, and everything else
   (parsing, tests, imports) still works.
2. Scraped data is unverified until the intake review has run. The
   exported JSON already carries the review's rule-based fixes, and
   `import --spec-json` reviews it again (reconciling readings of the same
   bike from several files) and holds back anything it rejects. Nothing in
   the toolkit writes to `motoquant.db`.
3. Politeness is not optional. robots.txt is respected and fails closed,
   requests are rate-limited per domain (the larger of 1.5 s and the site's
   `Crawl-delay`), and raw HTML is disk-cached so a re-parse never hits the
   site again. The stealth tier is opt-in only.
4. A page must prove it parsed. Identity (manufacturer/model/year) comes
   from the URL slug, so the validator alone cannot tell a real spec page
   from a 404 body. The substance gate in the next section is what makes
   "validator-clean" mean something.

## The gates

`validate_spec` checks physical plausibility; it does not check that
anything was read off the page. `parse_bikez_detail` synthesises
manufacturer, model and year from the URL slug, and those are the only
fields the validator requires. Before this was fixed (weekly audit
2026-07-25 §3.3f), a 404 page, a JS shell or a renamed spec table produced
an "import-ready", validator-clean spec with a clean drift signal.

Three gates run, in this order:

| Gate | Where | Rule |
|---|---|---|
| Substance | `page_parse_failures()` in `scripts/scrape_bike_specs.py` | the spec table must yield ≥ `MIN_MAPPED_ROWS` (6) mapped rows **and** a page-parsed `Displacement` and `Power` |
| Validator | `motoquant/scraper/validator.py` | physical bounds, unit corrections, consistency warnings |
| Intake review | `motoquant/scraper/intake_review.py` | mass-label normalisation, kerb-only manufacturers, dry/kerb pairs, power-to-weight, same-class peers, gearing; cross-source agreement when one bike comes from several sources |

A page that fails the substance gate is reported under "Fetch / parse
failures — INVESTIGATE" and never exported. The report distinguishes
"0 table rows" (error page / JS shell / bad fetch) from "N rows present,
only M mapped" (the site renamed its labels, which is real drift).

Exit codes: `0` means specs were accepted and nothing failed; `1` means
nothing was accepted; `2` means specs were accepted but some pages failed to
fetch or parse, so read the report before trusting the run.

## Install

```bash
pip install -r requirements-scrape.txt
```

The browser tier needs Chromium. On a dev machine, run
`playwright install chromium` once. In Claude sandboxes, pass
`--browser-executable /opt/pw-browsers/chromium` instead and do not run
`playwright install`: the sandbox pin differs from scrapling's.

### Read this before using the stealth tier

`--max-tier stealth` runs Camoufox (a hardened Firefox, ~700 MB via
`camoufox fetch`) with `solve_cloudflare=True`. That is more than a
different user agent. It sits through and clears a Cloudflare anti-bot
interstitial, so it deliberately defeats a measure the site put up to keep
automated clients out.

For that reason the tier is unreachable by default (`max_tier` defaults to
`browser`), and using it must stay a deliberate operator decision:

- Use it only where you have a legitimate basis to access the content: your
  own site, a site whose owner has said yes, or content you are otherwise
  entitled to fetch. "The data is public" is not a basis on its own; the
  interstitial is the site's stated preference.
- It does not override robots.txt. The politeness gate still runs first,
  and a `Disallow` still refuses the fetch.
- Never wire it into an unattended or scheduled job. Run it on operator
  machines, when an operator starts the run.
- If a site walls you off and you have no standing to be there, the honest
  outcome is a gap in the catalog, not a harder fetcher. bikez.com itself
  bot-walls this repo's sessions; that gap is recorded, not defeated.

## Architecture

```
scripts/scrape_bike_specs.py        CLI driver (sources → JSON + triage report)
motoquant/scraper/fetcher.py        PoliteFetcher: cache → robots → rate limit
                                    → tier escalation (basic → browser → stealth)
motoquant/scraper/bikez.py          parse_bikez_detail() — the SAME stdlib
                                    parser the legacy crawler used (single
                                    source of parsing truth)
motoquant/scraper/validator.py      validate_spec() gate on every result
motoquant/scraper/intake_review.py  review_spec() / reconcile_sources() /
                                    review_intake(): the automated reviewer
```

### Automated intake review

Sources label the same mass dry, wet, kerb, curb or "ready to ride", and a
kerb figure filed as `dry_mass_kg` makes the simulated bike carry its
fluids twice (25 such bikes were fixed in the 2026-12 data audit). The
reviewer replaces the human read of the triage report:

- **Labels.** A parser records the source's own label for a mass in
  `raw_data` (`dry_mass_label` / `wet_mass_label`, or the bikez row name).
  `normalize_mass_label()` maps it to dry, no-fuel or wet, and a figure in
  the wrong field is moved (a "without fuel" figure gets the fuel added).
- **Kerb-only manufacturers.** Honda, Yamaha, Kawasaki and Suzuki (from
  2008-2010), Triumph (from 2016) and the Indian OEMs publish only a kerb
  mass. A `dry_mass_kg` from them that reads as the kerb figure against
  same-class peers is flagged; for mined data it is moved to
  `wet_mass_kg`. A primary source's own "dry" label
  (`raw_data={"dry_mass_label": ...}`) attests a genuine dry figure.
- **Cross-source agreement.** Readings of one bike from several sources
  are compared field by field, masses on a kerb basis. Agreement marks the
  bike `scraped_confirmed`; a kW or lb-ft figure is converted; a
  disagreement goes to the cluster backed by a primary source or by two
  sources. Otherwise a critical field (displacement, power, torque, mass)
  holds the bike back and any other field is dropped so the importer's own
  lookup applies.
- **Plausibility.** Dry and kerb the same figure, or further apart than
  the fluids; power-to-weight (flag above 1.2 hp/kg kerb, reject above
  1.6); kerb mass more than 25 % off same-class peers; gear count, ratio
  ranges, and first- and top-gear road speed at the power peak.

A `reject` finding holds the spec back (`import_spec` returns `None`); a
`flag` imports it with 0.03 less confidence per flag and writes the finding
to `data_provenance` (`source_type = 'intake_review'`). The curated catalog
is reviewed by `make intake-review` (`scripts/check_intake_review.py`) in
CI against `tests/data/intake_review_baseline.json`: a new finding or any
reject fails. `--report FILE.md` writes the full worklist.

### Response handling

Every response is classified before anything else happens:

| Outcome | Trigger | Behaviour |
|---|---|---|
| `ok` | HTTP 200, no challenge markers | cached, returned |
| `blocked` | 403/429/503 or a challenge body (even on HTTP 200) | escalate to the next tier; never cached |
| `server_error` | 5xx | escalate (a flaky origin must not stop the run); never cached |
| `client_error` | any other non-200 (404/410/…) | no escalation (a heavier tier gets the same answer); negative-cached briefly |

Escalation runs up to `--max-tier` (default `browser`; `stealth` never
runs unless asked).

Successful pages are cached forever, on purpose: the cache is the
reproducibility store that makes re-parses free and offline. Failures are
not. A 404 is negative-cached for `failure_cache_ttl_s` (15 min), only so a
resumed run does not hammer a dead URL, and is then re-checked. Blocked and
5xx responses are never written at all, so re-running with a higher
`--max-tier` retries immediately. Cache entries written before this
classification existed (when any status counted as a success) are
discarded the first time they are read.

### robots.txt (fails closed)

Per RFC 9309 §2.3.1:

- 2xx: the rules apply, and a `Crawl-delay` is honoured as
  `max(crawl_delay, --rate-limit)`.
- 4xx ("unavailable", e.g. 404): full allow.
- 5xx, 429, or a transport failure ("unreachable"): complete disallow.
  The run stops rather than guessing.

protego parses robots.txt when it is installed; otherwise the stdlib
`urllib.robotparser` does. A missing dependency never silently turns the
gate off. Cached pages are served without a robots round-trip, so a warm
re-parse touches no network.

## Usage

```bash
# Explicit detail pages
python scripts/scrape_bike_specs.py \
    --urls https://bikez.com/motorcycles/suzuki_gsx-r_1000_2005.php

# Crawl a manufacturer listing (gap-fill): 20 bikes, 400cc floor
python scripts/scrape_bike_specs.py --manufacturer Suzuki \
    --limit 20 --min-cc 400 --max-tier browser

# Outputs (defaults):
#   reports/scraped_specs_<date>.json   import-ready spec list
#   reports/scrape_triage_<date>.md     validation + fetch-tier + drift report
#   scrape_cache/                       raw HTML cache (gitignored)
```

Then import. Several `--spec-json` files (one per source) are reconciled
bike by bike, and `--review-report` writes what the reviewer fixed, flagged
and held back:

```bash
python -m motoquant.run --db /tmp/scrape-check.db db init
python -m motoquant.run --db /tmp/scrape-check.db \
    import --spec-json reports/scraped_specs_<date>.json other_source.json \
    --review-report reports/intake_review_<date>.md --dry-run
```

The triage report's "Unmapped spec-table rows" section lists source rows
the parser didn't recognise. Watch it when a site changes its labels: the
parser fails loudly in the report instead of silently dropping fields.

## Sandbox caveat

Claude remote sessions can reach only package registries (pypi and npm;
the proxy returns 403 for everything else), so live scrapes must run on a
real machine or an open-network environment. The toolkit's fetch layer,
both real fetch tiers (curl_cffi and local Chromium), parsing, validation
and the `import --spec-json --dry-run` chain were tested against a
localhost fixture server inside the sandbox on July 19, 2026.

## Tests

`tests/test_scrapling_fetcher.py` runs the fetcher logic with no network
and no scrapling (through the injection seam), pins the parser on a
committed bikez fixture, and drives the CLI end-to-end through a warm disk
cache. It covers the robots.txt gate by feeding robots bodies through the
same seam (disallow honoured, 5xx/429/transport-failure → complete
disallow, `Crawl-delay` honoured). It pins the substance gate from both
sides: the fixture passes, while an empty page and a label-drifted page are
rejected as failures even though `validate_spec` accepts both.
