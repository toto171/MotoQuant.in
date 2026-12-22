# Codebase audit, 22 December 2026: findings

Base commit `4ff1810` (main). Starting state: `make health` HEALTHY, full
suite green (`pytest tests/ -n 4`, native core), reference times
bit-identical. Every finding below was reproduced with a throwaway script
against a copy of the catalog database before it was listed; the fixes carry
their own regression tests (`tests/test_audit_*_2026_12_22.py`). "Moves
times" means a stock catalog bike's simulated time changes, so the fix goes
through `make accuracy`.

Owner column: **A** = the audit's own pull requests, **O** = build-optimizer
fixes, **C** = calibration and natural-language fixes, **D** = data leads that
need a source per bike.

## Status

State on 22 December 2026, end of day.

| Rows | Where fixed |
|---|---|
| S1 to S11, S12 (compare and top-speed serialisation), C7, D8 | PR 367 |
| G1, G2 (gates and test tier), G4, G6 to G12; the part of C9 in `run.py` | PR 373 (accuracy metric version 6, headline 0.2196 to 0.2191 s, no simulated time moved) |
| O4, D7 | PR 375 (surrogate v2.63, with a test that fails once a tenth of the catalog has moved since training) |
| G5 | PR 376 (accuracy metric version 7, headline 0.2191 to 0.2215 s, no simulated time moved; see below) |
| G3 (the part that is a code defect) | "Fixed: a database built from scratch gave four bikes another bike's data" in the changelog; see below |
| D1, D3 (the two Tier-1 keys that could never match) | PRs 369 and 372 |
| O1 to O3 | PR 371 |
| C1 to C6, C8, C9 | PRs 368 and 370 |

Looked at again and not changed, with the reason:

* **D5, Rocket 3 R final drive.** The two Rocket 3 rows disagree on more
  than the final drive: the 2020 R carries gear ratios 2.352 to 0.843 with
  18/47 "sprockets", the Storm R 2.157 to 0.755 with the shaft table, and its
  comment names a third bevel ratio. None is sourced. This is a gearing lead
  (one maker document settles both rows), not a code fix.
* **D6, wet mass dropped when dry is also stated.** Of the three specs, two
  wet figures are the spec author's own "dry + fuel" estimates (Buell XB12R,
  QJ SRK 921), so "wet wins" would be the wrong rule. The third, the RSV4
  1100 Factory 2025, states 168 kg dry against 204 kg wet, and the 168 is not
  credible. That row needs a sourced kerb weight; it is not scored.
* **D10, catalog columns that drift from the specs.** The four category
  differences go both ways (the RTR 310 is a naked as the database says, the
  990 RC R a sport bike as the spec says), and the category feeds both the
  physics defaults and parts fitment, so each is a per-bike decision for the
  data and mod lanes.
* **S12, rest.** Serving pre-compressed catalog bodies would save about
  3.5 ms on a cache hit, but it relies on the gzip middleware passing through
  a response that already has a `Content-Encoding`, which Starlette releases
  allowed by `requirements-api.txt` do not all do; the endpoints are also
  cached at the CDN for five minutes. The splits-only quick-sim path saves
  about 1 ms of a request. Neither is worth the risk it adds.

Open: the CI test database not being the shipped catalog (second half of
G2), D2, D3 (the 18 primaries), D4, D9 and D11 (no stock time moves).

**G3, a from-scratch build.** Measured again by name instead of by row id.
Built the way CI builds its test database (import, then seed) and run through
the reseed chain, three bikes came out with another bike's physics: the two
reference-bike patches wrote the K5, R1 and Hayabusa to rows 1 to 3, which in
that build are the GSX-R 600 (2006), GSX-R 750 (2008) and GSX-R 1000 (2001).
Built the documented way (seed, then import) a layout mirror keyed on row 273
turned the Ninja ZX-25R (Indonesia) into a V4. Nothing of this reaches the
shipped file, where the ids are right; it would have reached anyone who
rebuilt it. The patches now find their bikes by name, and
`tests/test_fresh_build_reproduces_catalog.py` (fast tier, both build orders,
28 s) fails when a bike's thirteen parameter blobs or a part's physics values
differ between a fresh build and the shipped file. The chain is still a
no-op on the shipped file.

What a fresh build still does not reproduce, by design or as data questions:

| Table | Shipped | Fresh | Why |
|---|---|---|---|
| bike physics (current configs) | 547 | 547, identical | two bikes carry another name (Panigale V4 2025 year label, "Indian Motorcycle" maker: D10) |
| part physics values | 506 | 506, 5 differ | five full systems are 0.5 kg off the seed's formula in the shipped file (AK-600-FS-TI, AR-HAYA-PR-TI, VH-HO-2IN1, YO-HAYA-R77-TI, YO-R77-600-SS): a lead for the mod lane, pinned in the test |
| part prices, names, retailers | | 301 prices differ (373 parts in any field) | not traced part by part; the July scrape patch is keyed on the shipped file's part ids, and the shipped file is the only source of the scraped prices |
| part fitment rules | | 21 differ | wording, exclusions listed by bike id, and the "Indian Motorcycle" maker |
| tyre models and fitments | 254 / 1,788 | 243 / 1,884 (import first), 171 / 1,056 (seed first) | the seed fits tyres to the bikes present when it runs; sizes are spelled differently |
| bike_archetypes | 5 | 0 | no seed |
| provenance, old config versions | 64,761 / 12 | 15,525 / 0 | history |
| bike_models category, model code | | 5 or 6 differ, by build order | D10 |

So the tracked file is the source of truth for prices, tyres, archetypes and
history, and the chain rebuilds what the simulator computes with. The
Makefile comment says so now.

**G5, a published test counted on several bikes (metric version 7).** Eight
tests were each scored on two or three catalog variants at full weight (17
bikes). One pass is one piece of evidence, so its weight is now split between
the bikes that carry it (`phys_weighted_sweep.share_tests`; the platform
breakdown already counted such a test once). The tests that were counted
several times are ones the simulation matches well, so the headline moves
from 0.2191 to 0.2215 s over the same 291 bikes (bias −0.0351 to −0.0346);
600-1000 sport 0.1749 to 0.1788, sport twins 0.1671 to 0.1736, 195 hp and up
0.2240 to 0.2190, adventure 0.2612 to 0.2574, touring 0.1828 to 0.1690. No
simulated time moves. This was the audit's one policy question; the owner was
away, so it went ahead on the coordinator's word as the more honest count and
is one constant to undo: `COUNT_SHARED_TEST_ONCE = False` in
`scripts/phys_weighted_sweep.py`, then `make accuracy-update`. Not covered:
five rows that copy another bike's test under their own row key (GSX-S1000GT,
ZX-6R 2024, R15 V4, XSR900 GP, Streetfighter V4S). Those are separate
benchmark rows. Four are labelled platform rows and already count at 0.5;
the R15 V4 row prints the V3's 17.62 s at 118 km/h as its own instrumented
test at full weight, which is a lead for the data lanes.

## 1. API and server

| # | Owner | Finding | Where |
|---|---|---|---|
| S1 | A | `/api/simulate/distance` returns the last sample's time with the requested distance when the time cap ends the run first (20 km "in 119.995 s") | `api.py` distance route, `hit is None` fallback |
| S2 | A | Calibration uploads are spooled whole before the 25 MB cap and before the rate limit (200 MiB accepted, then 413) | `api.py` `_BODY_LIMIT_EXEMPT_PREFIXES` |
| S3 | A | Every per-IP limit, the daily chat cap included, is one bucket per full IPv6 address; rotating inside a /64 bypasses it | `ratelimit.py` `_client_identity` |
| S4 | A | Chat and CLI simulate Bonneville, El Mirage and Uyuni on asphalt (venues without seasonal rows lose surface, gradient, heading); the API uses salt (K5 10.26 vs 11.92 s) | `venue_repo.py` priority-4 return |
| S5 | A | CLI `sim --rear-tire` overwrites ~20 tyre fields from the table (trap T36 for non-grip fields): fitting a bike's own OEM tyre moves 520 of 520 bikes, mean +0.15 s, max +0.87 s. The API moves grip only. CLI `--apply-parts` never judges fitment | `run.py` sim command |
| S6 | A | Same tyre id as front and rear applies the grip ratio twice (10.87 vs 13.85 s); the simulator page sends both ids | `api.py` tyre loop |
| S7 | A | `/api/surrogate/predict` accepts `altitude_m` and ignores it | `api.py` `_config_from_surrogate_request` |
| S8 | A | `mass_delta_kg` can take dry mass below zero and returns 200 (Grom at −6.1 kg) | `api.py` `_build_config` |
| S9 | A | On Render, when the trusted hop is not a listed Cloudflare range, all visitors share the private-hop bucket (latent until Cloudflare adds a range) | `ratelimit.py` |
| S10 | A | Seeded-venue name match is an unescaped substring `LIKE` ("%", "a", "USA", "Bolivia" all resolve to a track); by-name and by-id runs use different default air | `api.py` venue resolve |
| S11 | A | Validation gaps: `/api/bikes?offset=10^20` → 500; outlaw `goal` unvalidated; MCP local `limit=-1` dumps the table; MCP bad argument → JSON-RPC error instead of tool error; forced native engine with a stale core reports "python" on `/api/health` while sims 500 | several |
| S12 | A | Efficiency: compare and top-speed responses go through `jsonable_encoder` (6.1 ms vs 1.4 ms with `_json_response`, same bytes); cached catalog bodies re-gzipped per request (5.8 vs 2.3 ms); quick sim copies 17 unused channels (19 % of the engine call); `/api/pricing/bike/{id}` is N+1 | `api.py` |

Checked and sound: hot path (quick sim 5.5 ms, 3.9 ms of it Rust), 16-thread
mixed load, cache keys, no shared-config mutation, whole-catalog sweep of
every route with no 5xx, 924 boundary requests, optimizer vs quick-sim
agreement, sync vs job agreement, Python vs native agreement.

For the physics pass: `track_temp_c` from −30 to 50 °C does not move the K5's
time; +20 kg makes the H2R 0.008 s quicker.

## 2. Data path: spec to config

| # | Owner | Finding | Moves times |
|---|---|---|---|
| D1 | D/A | Dyno-curve library (`dyno_curves.py` lookup): the ±3-year tier gives a bike another generation's curve (Hayabusa Gen3 on the Gen2 curve, GSX-R1000 K7/K9, ZX-10R 2011 on a 163.7 whp curve vs 197 hp rated), and same-generation bikes are missed on spacing or a "(…)" suffix (S 1000 RR 2015/2019, CBR 600RR, R6 13S). Four keys never bind (`gsx-r 1000` K6, `cbr600rr`, `s1000rr`, `rsv4`) | 13 bikes, −0.15 to +0.21 s |
| D2 | D | Eight bikes with no stated sprockets take a category default; Benda LFC 700 gets 29/68 belt pulleys on a chain bike (14.57 s; ~13.6 to 14.0 with plausible teeth). Others: Kove 450RR, QJ SRK 800 RC, CFMoto 1250TR-G, QJ SRK 921, Zontes GK350, Kove 800X, Zontes 703F. The plausibility baseline lists the LFC 700 as "explicit-spec" | 8 bikes |
| D3 | D | 18 bikes carry a Tier-1 primary ratio that differs from the sourced primary of a same-engine sibling (Road Glide 2023 1.0 vs 1.3529, −0.35 s; Speed Twin 1200 rows 1.78 vs 1.2568, up to +0.13 s). Tier-1 slugs `'mv agusta'` and `'qj motor'` can never match (lookup uses underscores) | 18 bikes |
| D4 | D/A | Categories `muscle`, `sport_touring`, `scooter` fall through to the K5's grip 1.40, CoG height and inertia factor (ZZR1400, Sportster S, FTR 1200 S, Aerox 155, NTorq 125) | 5 bikes, up to +0.3 s |
| D5 | A | Rocket 3 R 2020 is shaft drive but keeps chain teeth 18/47 (final 2.611); the Storm R gets 2.846 from the shaft table | 1 bike, +0.06 s |
| D6 | A | When dry and wet mass are both stated the wet figure is dropped (RSV4 1100 Factory 2025 runs 18 kg light; Buell XB12R, QJ SRK 921) | 3 bikes, ±0.03 s |
| D7 | A | Non-catalog specs with a missing rpm or gearing field inherit GSX-R 1000 K5 values and still validate (RE Classic 350 without torque rpm: 23.5 s instead of 18.6) | no (estimator and imports) |
| D8 | A | `venue_row_to_environment` reads a recorded 0 as missing (`or 25.0`) | no |
| D9 | A | Importer ignores stated `cog_height_mm`, `weight_dist_front_pct`, `engine_inertia_kgm2`, `swingarm_length_mm` (no spec sets them today) | no |
| D10 | A | `bike_models` category / `year_to` / `model_code` columns drift from the specs on 7 rows; category feeds parts fitment (GSX-S1000GT 63 vs 133 parts) | no |
| D11 | A | Year-window fit test uses the bike's first year only (NS200 2012-2016 vs a part from 2013); validator tyre regex rejects "150/80B16", "2.75-18"; `score_spec` counts dry mass only | no |

Checked and sound: sourced gearing and rev limits (no unbound or double
binding), catalog hygiene, all three round-trips on 544 bikes with zero
differences, shipped DB blobs equal spec-derived configs, tyre radius parsing,
shaft/belt table, parts application on 37,500 pairs.

## 3. Accuracy pipeline and gates

The scoring arithmetic is sound: an independent recomputation reproduces the
headline (0.2190 s, 291 bikes, 390 tests) and all 16 class figures exactly, on
Python 3.11 and 3.13.

| # | Owner | Finding |
|---|---|---|
| G1 | A | `accuracy.yml` path filter omits `scripts/benchmark_conditions.json`, `benchmark_conditions.py`, `benchmark_review.py`; a one-value edit there moves the headline to 0.285 with no gate firing |
| G2 | A | `make check` runs none of the four catalog gates CI runs, nor `accuracy`; the CI PR tier and `make test-fast` list different files; CI's test DB (fresh init + import + seed) is not the shipped catalog (547 vs 559 configs, 1884 vs 1788 fitments) |
| G3 | A | A fresh build plus the reseed chain does not reproduce the shipped DB (11 of 18 tables differ); `patch_2026_06_13_merge_manufacturers.py` is needed and outside the chain (trap T17); `known_bikes.py` still mints "Indian Motorcycle" |
| G4 | A | A multi-test bike takes its first test's weight, not its heaviest (11 bikes: a 0.7 magazine row ahead of a 1.0 second test). Headline 0.2190 → 0.2187; cruiser 1300+ 0.2093 → 0.1949 |
| G5 | owner | Eight published tests are each scored on two or three catalog bikes at full weight (RS 660 ×3, CBR650R, H2 SX, MT-10, RSV4, Brutale 1000 RR, MT-09, Africa Twin). Counting each test once: headline 0.2190 → 0.2215. Policy question |
| G6 | A | `tests/test_no_silent_failures.py` runs the whole catalog on the pure-Python engine: 159 s vs 3.4 s native |
| G7 | A | `make audit` cannot fail (no `--fail-on-drift`) |
| G8 | A | `suzuki|gsx-s1000gt|2022` conditions row puts the naked GSX-S1000 test bike's scale weight and dyno power on the GT |
| G9 | A | `generic_day` in the baseline scores bound rows only (291) against the headline's 390 tests |
| G10 | A | Dead benchmark row and conditions row `honda|vtr1000 sp2|2005` (the RC51 group already scores that test) |
| G11 | A | Secret scan passes when `git ls-files` fails |
| G12 | A | Legacy `validation_sweep.py` CLI is broken as documented and, run as a module, reports a different "accuracy" (0.284, Python engine, 173 s) |

## 4. Optimizer, calibration, chat, CLI

| # | Owner | Finding |
|---|---|---|
| O1 | O | Single-part guard in `_swap_repair` runs before `refine_build` and collapses a stacked build to one part: 40 of 660 cases worse, none better; ZX-10R 2004 at ₹5M gets 262.7 km/h with 2 parts where knapsack + refine gives 281.4 with 20; result is non-monotone in budget |
| O2 | O | Knapsack adds single-part gains, so two parts fixing the same limit both get bought; refine drops one and the freed budget is never re-spent (K5 at ₹60k: 9.185 s vs 8.663 s by brute force) |
| O3 | O | Bayesian optimizer and Sobol score a DNF as ET 0.0 (`bayesian_opt.py:313`, `sobol.py:360`); Sobol indices above 1 on 3 of the 6 weakest bikes; the −30 hp bound is absolute (142 bikes under 32 hp) |
| O4 | A | Shipped surrogate is v2.60 while the changelog claims v2.61/v2.62 were regenerated: 222 of 547 bikes have a stock feature vector different from training, 8 bikes absent; stock MAE 0.034 s, max 0.606 s (SR400) |
| C1 | C | Dragy import assumes mph for an unlabelled speed column: a km/h file reads 8.32 s / 280 km/h for an 11.28 s run; `Time (ms)` and 1 Hz files return 0 runs silently; a key ending `_ms` is taken as speed in m/s |
| C2 | C | Dyno import: unlabelled hp/lb-ft read as kW/Nm (+34 % power); empty file → IndexError traceback; NaN accepted; a `TPS` column matched as power in PS |
| C3 | C | ECU log: ms-vs-s decided from the first interval only |
| C4 | C | Auto-calibrator reports `converged: True` while pinned to bounds; FTR 1200 S stock cd 1.023 is outside the (0.45, 0.95) preset |
| C5 | C | `nl` applies parts outside `plan_build` (exhaust with its own map plus a flash both count: 10.003 vs 10.102 s) |
| C6 | C | NL parser: "K5 with a 200 lb rider" resolves to a Harley; rider mass, "at 1500 m", "16/43 gearing", "headwind 30" silently ignored; "budget $2000" applies a ₹195,000 exhaust |
| C7 | A | Chat tool executors skip the API's bounds: `part_ids` uncapped with an O(n²) sort (26 s for one call), environment/mass/power unbounded, negative or NaN budget passed through |
| C8 | C | Resolver: a year in the query blocks the match ("zx-10r 2004" → None); ties go to the oldest generation; "k5" → GSX-R750 K5 |
| C9 | C | Autotune gearing recommendation sits on the sweep edge for 33 of 71 chain bikes with no flag; CLI `--apply-parts 99999,abc` and `analysis roi --part-ids 1,x` end in tracebacks |

Checked and sound: optimizer never over budget, one part per slot, reported
time equals a fresh sim to 1e-6, never worse than stock; ROI signs; SSRF guard
(decimal/hex/octal IPv4, IPv6 forms, every redirect hop); parsers on labelled
input; chat vs API agreement on stock/temperature/altitude/rider/parts.

## 5. Physics core and sub-models

Read end to end (`physics.py` run loop, tyre, clutch, wheelie, weight
transfer, staging) and probed by perturbing every numeric config field by
10 % on three bikes (GSX-R 1000 K5, Ninja H2R, MT-15). No defect found; two
hints from the other passes are explained, not bugs:

* **Track temperature barely moves a time.** `track_temp_c` reaches the run
  through two paths only: the prep-compound penalty above 50 °C (the K5's VHT
  loses grip at 70 °C: 10.162 to 10.181 s) and conduction from the tread to
  the road through the contact patch, which is a few watts against a tyre
  that leaves the burnout at 80 °C. From −30 to 50 °C the K5 moves by less
  than 0.0001 s. The launch tyre temperature is the burnout's, whatever the
  track. That is a modelling limit worth knowing when a venue's track
  temperature is entered; changing it needs measured cold-track data, so
  nothing was changed.
* **Ballast can make a wheelie-limited bike quicker.** Mass added to the bike
  (`mass_delta_kg`) sits at the bike's centre of mass, below the rider's, so
  it lowers the combined centre and raises the wheelie ceiling. The H2R's
  60 ft improves with every 10 kg and its quarter mile is quickest at about
  +20 kg (9.5495 s against 9.5579 s); a K5 is slower with every kilogram.
  Rider mass is monotone on every bike tried. Real drag bikes carry low
  ballast for the same reason.

Fields with no effect on a stock quarter mile are the ones the model does not
claim to use (brakes, suspension damping, tyre pressures, chain geometry) or
that only act with their feature on (two-step launch rpm, slider clutch
engagement rpm, boost fields on an unboosted engine, wind direction with no
wind).
