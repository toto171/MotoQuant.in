# Known traps

Bugs and gotchas that keep coming back. Each one has been hit at least once,
some several times, and each cost real debugging time. Read this before a
large change; it is cheaper than finding them again.

### T1: Staging with `git add -A` pulls in unrelated work in progress
The working tree often holds truncated files, CRLF drift, scratch scripts and
edits from parallel sessions. Stage explicit paths: run `git status --short`
first and decide file by file.

### T2: `motoquant.db` shows "modified" but nothing changed
Opening the seeded DB through the CLI or a test rewrites it. `git diff` flags
it as a modified binary with no change to its content. Compare row counts
with `HEAD`; if they match, `git checkout -- motoquant.db`. Never commit
incidental DB churn: the file is about 18 MB, and it bloats the repo.

The cause (measured 2026-11-10): `MotoQuantDB.initialize()` re-runs its
`INSERT OR IGNORE` seed rows for venues, seasonal weather and part categories
on every open, and an ignored insert into an `AUTOINCREMENT` table still
consumes sequence numbers. So every CLI command on the default path, even a
read-only `bikes --search` or `sim`, moves three counters in
`sqlite_sequence` and nothing else. When you only want to look, point the CLI
at a copy: `cp motoquant.db /tmp/mq.db && python -m motoquant.run --db /tmp/mq.db …`.

### T3: A physics or importer change without a reseed makes the DB path drift
`/api/simulate?bike_id=N` reads stored `bike_configs` blobs, not live specs.
Change `spec_to_bike_config` or the physics without running
`scripts/reseed_configs_from_specs.py`, and the DB path drifts from the sweep
by seconds. Nothing shows it until someone diffs the DB against the specs.
See invariant I2.

### T4: "Optimising" the ROI double fetch breaks the repo seam
`compute_parts_roi` routes part application through
`parts_repo.apply_to_config` on purpose, so test stubs and alternate repos
stay in control. Calling the concrete `bridge.apply_part_to_config` directly
looks like a free speed-up (it saves one indexed `get`), but it bypasses the
seam and returns an empty build for `FakeRepo`-style tests. It broke
`test_parts_integrity` in PR #99 and was reverted. Don't redo it. See
invariant I4.

### T5: Passing `ruff check` does not mean passing `ruff format --check`
CI runs both. `ruff check` ignores line length (E501), but `ruff format`
still re-wraps long lines, so a PR that ran only `ruff check` can fail the
format gate. PR #99 did. Run `make fmt-check`, or `make check`.

### T6: Under pytest `-n` (xdist), about 15 DB-backed "Live" tests flake
The "Live" resolver tests in `test_chat_resolver.py` and a couple of route
tests share the seeded DB and environment across xdist workers, so parallel
runs show spurious failures. They all pass serially. The authoritative run
is serial (`make test`), and so is CI. After a parallel run, re-run the failing file
serially before you treat a failure as a real bug.

### T7: File-write tools can truncate large files
A `Write` or `Edit` on a big file can silently cut the tail (historically
around 5–6 KB). After any large write, run `wc -l` on the file and read the
last lines. If it was truncated, rewrite it with `cat > file <<'EOF'` (no
size limit) or restore it from `git show HEAD:path`.

### T8: Durable knowledge belongs in the docs, not in a session log
`CLAUDE.md` once held a nested session history that kept growing, and every
clean-up lost part of it. It is now a short pointer to `AGENTS.md`. Put rules
in `AGENTS.md` or `INVARIANTS.md`, recurring bugs here, history in
`CHANGELOG.md`, and investigation write-ups in `reports/`.

### T9: Vercel rejects unknown committer emails
A deploy fails with "commit author email is not valid" when the author email
is not registered with a provider account. Commit with a real registered
email (the repo convention). A bot or no-reply address can break the preview
deploy.

### T10: A catalog change leaves stale headline counts in about 30 files
A change to the bike, part, tire, fitment or benchmark counts leaves old
numbers in web pages, README, blog posts, docs and the OG image. Run
`scripts/audit_headline_stats.py` (`make audit`) and fix every drift before
you push. See invariant I6. A sweep that moves an accuracy figure fails
`tests/test_site_figures.py` until the quoted copy is updated; mark a dated,
historical figure with `[historical baselines]` on its line instead.

### T11: Dead knobs, written to the config but never read
A parameter can be plumbed through config and look wired while nothing in
the sim reads it. `power_boost_pct` was once a no-op on the small-cc path,
and six inert `CategoryProfile` knobs were deleted on 2026-07-17. Before you
trust a knob, prove with a quick sweep that it moves ET. When you add one,
add a liveness test that fails if the knob does nothing.

A knob can also be wired and still unreachable for the data the catalog
carries. The 2026-07-25 audit found `CategoryProfile.parasitic_mult` wired
but unreachable, because every catalog config shipped
`dyno_curve.is_at_wheel=True`. That was fixed on 2026-08-08: synthetic
catalog curves now declare crank semantics, so the parasitic path is live. A
"live knob" inventory is necessary but not sufficient. When you audit a knob,
check reachability against the real catalog rows, not only against a
hand-built config.

### T12: SQLite `LIMIT -1` is unbounded
A `limit` query parameter with only an upper bound (`le=100`, no `ge=1`) lets
`limit=-1` become `LIMIT -1`, which dumps the whole table. Every list route
needs `ge=1`. The two routes missed in PR #99 are fixed; keep it that way for
new routes.

### T13: `cur.lastrowid == 0` misreads an ignored INSERT
After `INSERT OR IGNORE`, a fresh sqlite3 cursor's `lastrowid` is not
reliably `0` when the row was ignored. Use `cur.rowcount == 0` to detect an
ignored row. This is import and seed code, guarded by idempotency tests, so
change it carefully. It is fixed everywhere (`tire_repo` on July 6,
`bike_repo` and `venue_repo` in the July 17 run) and stays listed because the
misreading is easy to bring back.

### T14: One SQLite connection is shared by request and job threads
`api.py` keeps a module-level `sqlite3` connection (`check_same_thread=False`)
that FastAPI request threads and the `jobs.py` daemon workers both use. Reads
are fine on the single-worker Render deploy. No visitor request writes today,
but a future write route, or a job that writes, can interleave with another
thread. Moving to a per-thread or pooled connection is the first job before
scaling to more than one worker. It is deferred and listed in the roadmap.

### T15: Every config serialization path must round-trip `category_tag` (and any new top-level `BikeConfig` field)
This has been hit twice. On July 2 the DB bridge dropped `category_tag` on the
round-trip, so 44 bikes silently ran a different cluster profile on
`/api/simulate` than in the sweep. On July 13 `config_io` save and load
dropped it again, the file-based twin of the same bug, and loaded bikes
silently ran the `unknown` profile.

Rule: a new top-level `BikeConfig` field is not wired until every serializer
(DB bridge, `config_io`, API DTOs) carries it. Gate: a round-trip test that
recursively diffs the full config, new field included, on every path. Add it
in the same change as the field.

### T16: An enum-like string field validates at construction, or it silently takes the wrong branch
Until July 13, `boost_type` accepted any unknown string. The forced-induction
torque multiplier fell through to ×1.0 (no boost) while the model still
applied the ×0.97 boosted-DA floor: a pure penalty that looked like a turbo,
with no warning anywhere.

Rule: a string field that selects a physics or logic branch must raise at
construction on an unknown value, and the API must return a 422 that names
the offending part or field. It never falls back to a default silently. Gate:
a test that constructs with a bogus value and asserts the raise.

### T17: A new idempotent DB patch script joins the documented reseed chain in the same change
Third occurrence, July 13: `patch_2026_07_13_scrape_data.py` (282 reprices,
discontinued flags, tire-availability flags) was written, run and proven
idempotent, but not added to the documented reseed chain. A fresh reseed would
silently drop all of it, a real data loss that nothing shows until a price or
tire diff. The seed-source resurrection closed on July 4 (A3-15) and the July
6 patch trio had the same shape.

Rule: the change that adds a `scripts/patch_*.py` also appends it to
`RESEED_CHAIN` in the `Makefile` (`make reseed` is the one written-out chain).
Gate: whenever a script is added, prove the full chain idempotent again by
running it twice. `tests/test_audit_gates_2026_12_22.py` fails on a patch
script outside the chain, and `tests/test_fresh_build_reproduces_catalog.py`
(fast tier) builds a database from scratch, runs the chain and fails when a
bike's physics or a part's physics values differ from the shipped file.

Same trap, other shape (December 22): a patch that addresses rows by id.
The ids are the shipped file's. In a database built from scratch the two
reference-bike patches overwrote the GSX-R 600 (2006), GSX-R 750 (2008) and
GSX-R 1000 (2001) with the K5, R1 and Hayabusa, and a layout mirror turned
the Ninja ZX-25R (Indonesia) into a V4. Find a row by its name (maker and
model, part number), never by a literal id.

### T18: A catalog bike and a reference preset do not run in the same air
`/api/simulate` with `bike_id=1` and `python -m motoquant.run sim --bike-id 1`
answer about 0.1 s slower than the pinned 10.0798 s for the same K5. Nothing
is broken. A config loaded from the DB gets the default environment (Aamby
Valley, 679 m, 22 °C; see the `motoquant/database/bridge.py` docstring),
while `motoquant.gsxr1000_k5()` and the other two presets run at sea level,
which is what `scripts/check_baselines.py` pins. Before you report a
"baseline drift", compare like with like: read the conditions the result
states (the `environment` block of an API result, the "Environment" section
of the CLI output), or use `make baselines`.

### T19: ETs from before and after November 2026 are not the same quantity
Since the 2026-10/11 epoch every split is clocked from the 1-ft stage beam
(ET = t(402.336 m) − t(0.3048 m)); before it, splits ran from first motion.
The same run reads a few tenths quicker under the new convention with no
change to the bike (0.29 s on the reference K5). Do not compare a pre-epoch
figure (an old report, a blog table, a saved run) with a current sim. Do not
score a benchmark row without checking which convention its source used. The
sweep scores each row under its own convention for this reason (the
`"timing": "row"` mode recorded in `reports/acc_final_2026_11_05.json`).

### T20: "Obviously wrong data" is not a licence to change it without a sweep
The November 2026 audit confirmed that many small bikes carry implausibly tall
gearing (a litre-bike primary ratio used as a fallback). The obvious fix, an
inferred primary ratio, was built and swept. It made the weighted accuracy
worse, no physically plausible retune recovered it, and it was reverted
(`reports/session_2026_11_10_epoch.md`). The per-class knobs had been fitted
around the wrong gearing, so correcting one input alone un-centres the class.
Rule: a catalog-wide data rule ships only with the full weighted sweep as
evidence, and inferred values never replace missing sourced ones. Add
service-manual ratios bike by bike instead.

### T21: The site build must not fetch anything from the network
The fonts are files in `web/app/fonts/`, loaded with `next/font/local`.
`next/font/google` downloads at build time, and that fetch failed CI twice.
Do not bring it back, or any other build-time download. `web-verify.yml` runs
`npm ci` and `next build`, and should pass with no network access beyond the
npm registry.

### T22: In the web theme, `white` and `black` are not colours
`web/tailwind.config.js` maps `white` to the foreground ink and `black` to the
deepest background, so both invert in the light theme. `text-white` on a
coloured button turns dark-on-dark there. On an accent or solid colour fill,
use the `on-accent` token; see `web/DESIGN.md`.

### T23: Two web builds in one checkout clobber each other's `.next`
Parallel builds (a CI matrix, or two contributors or agents on one tree) that
share `web/.next` fail in confusing ways. Give each build its own output
directory: `NEXT_DIST_DIR=.next-<name> npm run build` (`web/next.config.js`
reads it; `.next-*/` is git-ignored). Unset, the build uses `.next`, which is
what Vercel expects.

### T24: A redirected `pytest -q` log lags far behind the run
With stdout redirected to a file, `pytest -q` output is block-buffered. A log
that shows "2 %" can belong to a run that is 75 % done, and a silent log does
not mean a hung run. Check the process and its CPU time, or run with
`python -u -m pytest` / `-p no:cacheprovider -rfE` and read the summary at the
end, before you conclude anything from a partial log.

### T25: Docs drift silently, and the docs-truth test is the gate
The docs have promised things the tree did not have: a `make` target that did
not exist, a CODEOWNERS path with no file behind it, a setup recipe that
installed no dependencies, a licence the repository does not use.
`tests/test_docs_truth_2026_11.py` now checks relative links, `make` targets,
CLI subcommands, CODEOWNERS patterns, packaging metadata, the licence and the
retired product wording across the live docs. Run it when you rename a
target, a subcommand or a file. When you add a doc that others will rely on,
add it to the test's list.

### T26: No Python callback may run on the shared SQLite connection
The API shares one SQLite connection across its request and job threads. An
authorizer callback on it deadlocked the server under a handful of concurrent
requests: SQLite calls the callback while holding the connection mutex, the
callback needs the GIL, and another thread holds the GIL while it waits for
that mutex (binding parameters or reading columns). Production showed it as a
hung API that Render restarted, with a minute or two of 502s each time. Do not
add `set_authorizer`, `set_trace_callback`, `set_progress_handler` or
`create_function` to that connection; do the work in Python before the
statement reaches SQLite, as `CatalogTrackingConnection` does. Keep
`cached_statements=0` on it, because threads must not share a prepared
statement. `tests/test_launch_hardening_2026_11_11.py` runs eight threads
against the connection and fails on a hang.

### T27: Weather lookups from the server fail on a shared IP address
Open-Meteo's no-key API limits calls per IP address (600 a minute, 10,000
a day). A free Render service shares its outbound address with many other apps,
so the API's own lookups failed with HTTP 429 and the site showed "Live weather
isn't available right now" for any place that is not a known track
(2026-11-11). The website now fetches the reading in the visitor's browser
(`web/lib/openMeteo.js`, the same query as
`motoquant/api.py::_fetch_open_meteo_uncached`) and sends it to
`/api/venues/resolve` as `observed`; the simulation routes skip the lookup when
a request carries altitude, temperature, humidity and pressure. Do not move the
fetch back to the server, and keep the two lookups in step.
`tests/test_browser_weather_2026_11_11.py` fails if those paths call out.

### T28: A kerb weight filed as dry mass looks perfectly plausible
Sources call the same number dry, wet, kerb, curb or "ready to ride", and
Japanese (from about 2009), Triumph (from 2016) and Indian manufacturers
publish only a kerb mass. Copied without its label into `dry_mass_kg`, it
makes the simulator add fuel, oil and coolant a second time: 25 catalog bikes
ran 10–25 kg heavy until the 2026-12 data audit, and a database patch kept
writing a stale mass back after the specs were fixed. No bounds check can
see it, because a kerb weight is a plausible dry weight. Put a kerb figure
in `wet_mass_kg`; when a primary source really gives a dry figure for one
of those makes, record its label as `raw_data={"dry_mass_label": "..."}`.
`scripts/check_intake_review.py` (`make intake-review`, in CI) reviews every
curated bike and fails on a new finding, and
`tests/test_intake_review.py::test_shipped_database_carries_the_mass_its_spec_derives`
fails when the shipped database's mass drifts from what the spec derives.

### T29: Giving tyre slip back to a chassis-dyno curve makes more grip slower
The 2026-12 physics core charges the power lost to tyre slip,
`kappa / (1 + kappa)` of the wheel power, to every torque curve. A dyno
curve is measured at the wheel, so it is tempting to refund the road slip to
it, on the argument that the drum already saw the tyre. Do not: slip falls as
grip rises, so the refund falls too, and thrust then drops when the track is
prepped or a slick is fitted. With a wheelie bar on, more grip gave a slower
60 ft. The loss is charged to dyno curves in full, as rolling resistance is
(`reports/physics_core_2026_12.md`).
`tests/test_review_fixes_nlp_2026_11.py` and `tests/test_nlp_fixes_2026_11.py`
hold track prep and slicks to a gain, never a loss.

### T30: An estimate in the benchmark table looks like a measurement
A benchmark row is a tuple of numbers and a source string, and a time made
by multiplying a 0-100 km/h time by 1.6, a top speed typed into the
finish-line speed column, or an owner's casual pass all fit the tuple. At
weight 0.1 to 0.3 a few of them still set whole class figures: in December
2026, 22 such rows carried 1.6 % of the weight and 11 % of the weighted
error, and four owner timeslips made the adventure class look 0.36 s quick.
`scripts/benchmark_review.py` checks each row's time, finish-line speed and
their ratio against the rows measured by an instrument or a magazine, and
`make benchmark-review` (in `make check` and CI) fails until an estimate or
owner run that contradicts them is held in `scripts/benchmark_holds.json`.
A held bike has no benchmark; it is not a bike the sim gets right. The fit
the rows are judged against is an estimate too, and correcting unrelated
bikes' power moves it: under a hard cut three rows within 0.1 of it flipped
in two rating passes while the fit's own uncertainty there was 0.35. So a
row near the cut is neither held nor kept whole: it scores at the
probability that it passes (`weighted` in the file, about half at the cut),
and the gate asks for a rewrite only when a share moves by more than 0.1
(`reports/benchmark_review_stability_2026_12.md`). Never
hold a measured row by hand, and never edit the holds file by hand: rewrite
it with `python scripts/check_benchmark_review.py --write`, then run
`make accuracy` (`reports/benchmark_review_2026_12.md`). The one way a
measured test is held is `scripts/outlier_review.py`: where an engine has
three or more measured tests across its bikes, a test more than 5 group
spreads from the median of the others (simulated, so each bike's own mass
and gearing are taken out) is listed under `outliers` and left out, and the
bike keeps its other tests (`reports/platform_outliers_2026_12.md`).

### T31: A benchmark row that names a magazine is not always that magazine's test
Fourteen rows labelled "Sport Rider" and a year were rounded approximations
(GSX-R 1000 2007 at 10.00 s; the test is 9.741 s), two cited tests that do
not exist (a "Sport Rider 2021" Hayabusa, four years after the magazine
closed), and one had its time swapped for a quicker figure from elsewhere
while keeping the old finish-line speed. The approximations sat closer to
the sim than the real tests: correcting them moved the litre-sport error
from 0.156 to 0.191 s. A label is not evidence. A row from Sport Rider must
equal its entry in `scripts/sport_rider_archive.json`
(`tests/test_benchmark_sources.py`), and a new entry is read from the archive
page twice. Do not replace a published test with a figure that fits the sim
better, and do not pair one test's time with another's speed. The rows
labelled "Cycle World" and a year have not been checked this way yet
(`reports/benchmark_source_check_2026_12.md`).

### T32: A curve measured at the wheel is not a rated figure
A manufacturer's rated power is a crank figure, and the sim puts 0.961 of it
(`reference_day_factor`) through the driveline on the reference day. A dyno
curve marked `is_at_wheel` is what the wheel delivered, corrected to the
dyno's standard day. Until December 2026 the wheel curve took the 0.961 as
well, so the three reference bikes and every bike on a library or imported
dyno curve ran 3.9 % short of the power on their own chart. The 23
benchmarked bikes on a wheel curve were 0.14 s slow and 1.5 km/h low at the
finish line while the rest of the catalog was unbiased. If you add a correction to the engine path, ask which
kind of number it is correcting (`tests/test_wheel_dyno_power.py`). The same
question applies to data: a "wheel" curve that peaks above the bike's rated
crank power is not that bike's wheel curve, and the importer rejects it
(`_LIBRARY_CURVE_MAX_IMPLIED_RATIO`).

### T33: More power must never be slower
With the 3.9 % restored, the K5 at Aamby Valley lost less time to thin air
than it should, and scaling its curve up made its launch worse. The launch
clutch was heated by the engine's full torque times the slip speed, although
the wheelie cap let only part of that torque through. A stronger engine
cooked the clutch sooner, the clutch faded, and the engine ran away from the
gearbox. Clutch heat is the torque the clutch passes times the slip speed.
`tests/test_launch_clutch_heat.py` scales a curve from 0.90 to 1.03 and
requires every split to get no slower. Run that kind of check on any launch
change: a fitted constant can hide a power term with the wrong sign.

### T34: A published time is a place, a day and sometimes a correction
Until December 2026 every benchmark was simulated on one generic day (sea
level, 25 °C, a 75 kg rider, a full tank). Sport Rider ran its tests 2,000 ft
up and printed them multiplied by the NHRA altitude factors (0.9770 on the
time) until 2010, then moved to lower tracks and printed the pass as run.
The generic day made the first group look 0.11 s slow and the second 0.28 s
quick; the two cancelled, and the slow half was read as a launch that needed
loosening. Where a source states how its test was run, the row is listed in
`scripts/benchmark_conditions.json` with the quoted passage, and the sweep
simulates it that way and applies the publisher's own correction
(`scripts/benchmark_conditions.py`, `tests/test_benchmark_conditions.py`).
Before reading a class bias as a physics error, check what the rows' sources
say about altitude, correction, rider and fuel. Record only what a source
states: a condition fitted to make a row agree is a tuned parameter with
another name. A strip's printed speed is the average over its last 66 ft,
about 0.7 % below the speed at the line, and the sweep reads strip-timed
rows that way (`reports/test_conditions_2026_12.md`).

### T35: A gain that survives cross-validation can still be one tester's offset
The December 2026 retune found a sharper launch for 600 to 1000 cc sport
bikes that gained 0.016 s on held-out rows, forty repeats in a row. It
helped the 31 Sport Rider rows from the magazine's 2,000 ft era and hurt its
later rows and every row from other sources: it was fitting the gap between
two sets of test days, not the class. Cross-validation cannot see that,
because every fold holds the same mix of testers. Before a class parameter
moves, split its rows by where and how they were run and check that no group
gets worse (`scripts/tune_known_conditions_2026_12.py` does;
`reports/measured_bike_2026_12.md`). The same report has the related trap
for catalog data: a maker's "dry" weight plus a fluid allowance was 13.6 kg
lighter than a magazine's scale on 54 bikes, which reads as a top-end error
(finish speeds 1 to 2 km/h high) until the weight is fixed. And a mechanical
one: the benchmark review's holds and weights move when catalog weights
and power do, so rewrite `scripts/benchmark_holds.json` before the sweep
report and the validation data, or the two will disagree.

### T36: A table value is not the bike's value
The tyre table lists every tyre's grip on its own scale; a bike's stock grip
is fitted with the rest of its config against measured tests. Writing a tyre's
table grip straight into the config made 470 bikes change time when fitted
with the tyre they already wear (up to 0.37 s quicker and 0.67 s slower). A
swap is a ratio against the bike's OEM tyre (`tire_repo.swapped_rear_mu`).
The same trap for parts: a part changes a time only through what the real
part changes. A steering damper that set the launch rpm, a shock that raised
tyre grip, a fuel pump that added horsepower all looked plausible as single
rows. Every surface that fits parts goes through `parts/build.plan_build`
(one part per slot, one order), so the optimizer, the simulator, the chat and
the CLI build the same bike (`reports/mod_audit_2026_12.md`). A part can hold
two slots: an exhaust whose maker figure includes its own ECU map
(`includes_ecu_map`) holds `exhaust+ecu`, so a flash cannot add a second map's
gain on top. Litre-superbike full systems carry such a figure too: makers
sell them only with a map, and system plus map gains +3.4 %, about a third of
the inline-four factor times a map device (+10.7 %;
`seed_catalogs/full_systems.py`). Compare slots with `roi.slot_atoms` /
`groups_overlap`, never with `==`. A bike-specific part (one maker code) fits
only the model years its maker lists: a family rule on maker, engine and
displacement alone also reaches other generations (`year_min` / `year_max`;
`seed_catalogs/maker_dyno.MAKER_FITMENT`). A power part for many bikes is a
factor, not a fixed hp figure: +10 hp from a fuel controller was +5 % on a
superbike and +41 % on a small single. Engine-map devices and drop-in air
filters carry the measured median of isolated tests of their class
(`seed_catalogs/map_devices.py`, `drop_in_filters.py`); a new one gets it from
the seed, and `tests/test_map_devices.py` / `test_drop_in_filters.py` fail on
a row of the class with an hp delta. Exhausts split by bike size: a small
bike's stock exhaust is a bigger share of its restriction (+5.3 % up to
50.4 hp, any type; +0.7 % for slip-ons from 80 hp,
`seed_catalogs/exhaust_class.py`). Those classes are lists of part numbers; a
new exhaust row, or a fitment change that moves a row across a bound, fails
`tests/test_exhaust_class.py` until the lists are updated. A family rule with
no stroke rule also reaches two-strokes in the same displacement window:
exhausts, engine-map devices and turbo / supercharger kits made for
four-strokes carry `stroke_type: 4` (`seed_catalogs/stroke_fitment.py`), and
`tests/test_stroke_fitment.py` fails on a new one that reaches a two-stroke. Full
systems split by engine layout (inline fours +6.6 %, twins and triples
+1.8 %; `seed_catalogs/full_systems.py`), and the catalog codes the VMAX
(a V4) as I4 and BMW's boxers as I2, so a layout rule needs an exception
list (`LAYOUT_CODED_WRONG`). Every parts row lists its estimated values in
`specifications["unsourced"]` (`seed_catalogs/value_sources.py`); a part
that writes a new kind of path, or a sourced value that loses its mark,
fails `tests/test_value_sources.py` until it is classified. Fit by what the
part attaches to: an exhaust rule that also asked for a chain pitch fitted no
bike once the catalog's chain data disagreed. An unsourced value that physics
does not allow is withdrawn, not kept with a label: no part writes a chain
efficiency (x1.03 on 0.97 was a lossless chain). The old value stays in
`specifications["withdrawn"]` and `withdrawn_values.restore_withdrawn` puts
it back; `tests/test_withdrawn_values.py` fails on a part that writes it.
A part sold for named models fits by name (`models` in a family rule), not by
a maker / engine / displacement window that also reaches the maker's other
models: the M 1000 RR battery reached the S 1000 RR, whose stock battery is
2 kg heavier.

### T37: A bike can carry another model's engine or gearbox and still look right
A gear set, primary or power figure copied from a neighbouring catalog row
passes every range check, because it is a real figure for a real bike. In
December 2026 the Daytona 660 ran on another engine and the V-Strom 800DE,
Tracer 9 GT and SV650 2016 on another model's gearbox; a wrong bore and
stroke (the GSX-S1000 on the GSX-R1000 L7's, the Trident 800's stroke being
its torque in lb-ft) does the same to the engine-platform grouping.
`intake_review` flags a gear set, primary, or rated power and torque that a
bike of a different bore and stroke carries (`*-of-another-engine`,
`gear-set-shared-across-engines`), and `make intake-review` fails on a new
one. Makers do share gearboxes, so a finding is a question for the documents:
source the gearing (`sourced_gearing.py`) or the bore and stroke, then
rewrite the baseline (`reports/platform_errors_2026_12.md` sections 8-9).

### T38: Metric power reads as hp, and drag area reads as plausible
Makers print kW with PS, CV, or a "hp" that is really PS: BMW's "100 kW
(136 hp)", Ducati's "158.9 kW (216 hp)". Stored as `peak_power_hp` the PS
figure overstates power by 1.4 %, on every such bike in the same direction,
and passes every range check. `scripts/check_power_units.py` compares each
entry's power with the PS and kW figures in its comments: record the maker's
kW figure there, and convert with 1.341 hp/kW. That rule only sees a row whose
comments print a figure, and passes kept finding PS, CV, ram-air and race-kit
figures stored as hp in rows that print none. So a row now records its maker's
kW as its own field (`rated_power`, two reads), `spec_from_dict` derives the hp
from it, and `scripts/check_rated_power.py` fails a row whose hp is not that
conversion, or that has no field and is not listed in
`tests/data/rated_power_unsourced.json` (`reports/rated_power_2026_12.md`).
A per-bike Cd and frontal area pass a range check too, but can contradict
the body. The Tracer 9 GT sat below the naked MT-09 on its engine until its
trap showed the touring default was right. `scripts/check_drag_order.py`
holds touring and adventure bikes above their naked and sport siblings and
above the median sport bike, and every Cd at or above 0.50. A bike without a
measured test takes its class default or a same-body sibling's values
(`reports/platform_errors_2026_12.md` section 10).
Bore, stroke and cylinders copied from another engine pass range checks as
well, and the validator only warns past 5 %. They decide which bikes count as
one engine, and the cylinder count enters the simulation.
`scripts/check_engine_geometry.py` holds the swept volume within 1 % of the
stated displacement (section 11). A wrong pair whose product lands near the
displacement still passes, so read bore and stroke from a document.

### T39: Anything the importer cannot name is an inline engine
The cylinder layout (`cylinder_config`) is inferred from the cylinder count
and tokens in the model name. A V4, V-twin, boxer or square four whose name
holds no known token is stored inline, and parts rules written for inline
engines fit it: the Norton V4SV and VMAX 1200 took inline-four quickshifters
and the V-Strom 650 a parallel-twin rule while the SV650 on the same engine
was a V-twin. The layout reaches parts fitment through
`bike_models.cylinder_config`, which the reseed now syncs from the spec.
`scripts/check_engine_layouts.py` holds rows to two-read documents
(`scripts/engine_layouts.json`), to what the name says and to same-engine
siblings. Some parts rules use the layout as a stand-in for a kind of bike
(an "I4" fork kit), so a correction can drop parts that have nothing to do
with the engine: list the fits that move before applying it, and have the
rule name the bikes its maker lists (`also_models`) first
(`reports/engine_layouts_2026_12.md`, `seed_catalogs/layout_proxies.py`).
Layout values: I1/I2/I3/I4/I6, V2/V3/V4, `flat_2` (BMW R twins), `flat_6`
(Gold Wing), `square_4` (RG500).
