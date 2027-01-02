# Changelog

Notable changes, newest first. Investigation write-ups that entries cite are
in `reports/`. Format loosely follows [Keep a Changelog](https://keepachangelog.com).

## [Unreleased]

Changes merged after 2.0.0. The K5, R1 and Hayabusa baselines are
bit-identical through the December data audit, which moves catalog bikes'
simulated times; the physics-core change below re-pins them, the
wheel-dyno power change re-pins them again, and the clutch-basket referral
re-pins them a third time (10.0798 / 10.1155 / 10.0834 s).

### Changed — maker gearing and ratings for 52 scored bikes (2027-01-02)
- Gearing from maker documents for 20 scored bikes that ran on placeholders or
  uncited figures: RS 660 Extrema and Factory, Tuono 457, Pulsar NS200 BS6,
  CFMoto 675SR-R, V-Rod Muscle, CB150R StreetFire, CBR1100XX, 990 RC R,
  750 H2, Ninja H2 SX and SE+, RR Mono, ZX-25R, GSX-R600 and GSX-R750
  2011-2024, GSX-S750 2015, Hayabusa Gen3 and 25th Anniversary, RG500 and
  RD400. The R 1200 GS 2013-2018 gets the 1.061 output stage its rider's
  manuals print. GT250R and NS400Z take maker gears as specification values.
- The band-median primary for bikes with no gearing document is recomputed
  from the new entries; 70 undocumented bikes move by up to 3 %.
- 31 rows carry their maker's rated power: the Ninja 400 and 675SR-R move to
  the European rating of their Italian tests, the CBR250RR to Honda's
  corrected 28.5 kW, and 15 rows that stored a PS figure as hp to kW x 1.341.
- Weighted ET error 0.2229 s to 0.2222 s over 309 bikes. K5, R1 and Hayabusa
  are bit-identical (`reports/gearing_sourcing_2026_12.md` batch 23,
  `reports/rated_power_2026_12.md` section 18). Entry 200-300 widens 0.232
  to 0.255 s on the 2017 CBR250RR's corrected rating, recorded with
  ALLOW_REGRESSION.
- Instant estimate retrained on the new catalog (surrogate v2.67, holdout ET
  MAE 43.8 ms).

### Added — Duet's January measured tests (2027-01-02)
- 95 measured tests from Duet's January results, each read twice: 10 first
  tests (Tiger Sport 660, G 310 R, GK350, Pulsar NS160, Hornet 2.0, Apache
  RTR 180, Forty-Eight, Bonneville Bobber, CB500X, SRK 400) and 85 second
  tests, 48 of them from Motorcycle Consumer News's Performance Index
  (Stalker radar, corrected; the test bike's wet weight and rear-wheel power
  as row conditions). New rules for MCN (UK) 2024, Motorcyclist, MOTO
  (Greece), Moto.it and Bike India, all at magazine weight.
- Held rows corrected: the Ninja H2's "MCN" 9.62 s is Cycle World's 11/15
  test; the VFR800F moves from an undated MotoStatz figure to Cycle World's
  2014 test; the 990 RC R's Corner Speed figure is an estimate; the 390 Duke
  Gen 3 row (the 373 cc bike's page) is removed; the RGV250 row cites
  Motosprint's print with its weather, weight and wheel power; four
  second-hand Performance Index rows cite the Index.
- inSella's 2023 Z650 test scores the catalog's "Z 650" (it had been left
  out as "no Z650 in the catalog").
- Headline 0.2311 s over 300 bikes -> 0.2229 s over 309, bias -0.060 ->
  -0.072 s; no simulated time moved and the references are bit-identical.
  Four small classes widen on new tests the sim is quick of (commuter,
  200-300, 300-500 twins, small I4), recorded with ALLOW_REGRESSION
  (reports/duet_measured_tests_2027_01.md).

### Fixed — the build optimizer could trade the better launch part away (2026-12-25)
- Its swap pass could remove a wheelie bar and keep a swingarm extension that
  fixes the same limit, and then find nothing left to improve. It now checks
  the first pick for redundant parts too, and spends the budget again without
  them. The Ninja H2 SX at ₹60,000 goes from 9.77 to 9.58 s. Of 372 builds
  (186 bikes, ₹60,000 and ₹200,000), 20 are quicker and none is slower, for
  about 8 % more simulations.
- `test_freed_budget_is_re_spent` uses the 2007-08 GSX-R1000. The K5 it used
  has no redundant part since the 8 inch wheelie bar runs at its own length:
  the old 9.02 s build runs 9.39 s, and the optimizer picks one of 9.29 s.

### Added — quickshifters, lowering links and batteries for bikes that had none (2026-12-25)
- 23 products a maker or dealer lists by bike: HealTech's iQSE-1 for 14 small
  bikes, Dynojet's quickshifter for the Scout, STM's slipper clutch for the KTM
  390s, RCC's fuel rail for the 2007-08 GSX-R1000, Pingel's wheelie bars for the
  ZX-14 and ZX-10R, and Soupy's lowering links for 141 bikes. Bikes with no
  quickshifter 92 -> 78, with no lowering kit 527 -> 411. Where no page lists
  a product for the bike, the gap stays.
- Fourteen Antigravity batteries, each for one stock battery size with both
  weights printed (141 bikes). Four rows that took 2.5 to 3.5 kg off every bike
  for a whole battery range no longer change its weight.
- The generic 8, 10 and 12 inch wheelie bars run at their own length, not all
  at 450 mm. The 8 inch bar on the 2005-06 GSX-R1000 gains 0.62 s, was 0.85 s.
- Parts 470 -> 507, fits 34,285 -> 34,592; no stock time changes (report
  sections 85-88).
### Fixed — two-stroke power band (2026-12-25)
- The synthetic two-stroke curve passes through both points of a maker's
  rating, the rated torque at its rpm and the rated power at its rpm. It was
  one band centred on the power peak, and on every exhaust-valve engine it
  held 42 to 74 % of the rated torque at the maker's own torque rpm while
  making 8 % more than the rated power.
- The exhaust-valve band (0.18 / 0.12 / 0.20, narrower than the piston-port
  twin's) is 0.30 / 0.20 / 0.55, set from a sixth-gear roll-on and a top speed
  InMoto measured on its Aprilia RS250 test bike. No standing-start time was
  used. The two-stroke crank factor is 1.00 (was 1.08).
- Catalog: RD350 and RD400 ratings, RGV250 torque and kerb weight (162.3 kg
  for 128 kg dry), RS250 torque rpm and a 12,000 rpm rev limit. Motosprint's
  printed NS400R result (12.06 s) replaces an archive table figure (13.03 s)
  that Motosprint's page does not print.
- Two-stroke class 0.591 s to 0.212 s; headline 0.2399 s to 0.2311 s over 300
  bikes. No four-stroke's time moved and the references are bit-identical.
  The rows now trap 3 to 11 km/h high, and the RD350 is 0.13 s further quick:
  drag areas and period power claims, recorded as leads. Instant-estimate
  model v2.66 (reports/two_stroke_band_2026_12.md).

### Checked — RC30 launch (2026-12-25)
- No figure changed. The RC30 is 0.9 s quick with its speed close. Forcing
  the clutch to lock after 1.5 s fixes it and makes the 32 other bikes that
  lean on a long slip 0.36 s slow as a group (they were not quick before), so
  a slip limit is not supported. Cycle World's 1990 bike took 4.6 s to 60 mph
  against 3.3 s simulated: a gentle launch on those runs
  (reports/two_stroke_band_2026_12.md section 7).

### Checked — 150 to 350 cc misses (2026-12-25)
- No figure changed. The rise of entry 150-200 cc (0.255 to 0.367 s) is one
  test, ZigWheels' 2017 Pulsar NS 200, the slowest of eight instrumented runs
  of that engine to 60 and 100 km/h. No rule that rests on how a test was done
  separates it, so it stays scored. The Apache RR 310 agrees with two
  instrumented runs to 100 km/h; the CB350RS agrees on power and top speed and
  its 0.4 s stays unexplained (reports/small_bike_misses_2026_12_25.md).

### Fixed — Classic 350 trims, Pulsar NS 200, RC30 (2026-12-24)
- The Classic 350 Halcyon and Goan Classic 350 ran 0.6 s quicker than the
  Classic 350 they are based on. They carry Royal Enfield's printed engine and
  rating and the Classic 350's drag area now, and score OtoRider's measured
  Classic 350 test (one test shared by the three).
- The 2017 Pulsar NS 200 is a carburettor bike of 72 x 49 mm with the 2012
  bike's bodywork, so its drag area too; still 1.17 s quick of ZigWheels'
  test, a recorded miss. The Pulsar RS 200 has the same bore and stroke.
- The Honda RC30 has the 17 and 18-inch tyres Honda printed, not 16-inch ones.
- inSella's test of the 2024 V85 Strada scores the 2024 V85 TT: same engine,
  rating, gears and tyres.
- Headline 0.2411 s over 297 -> 0.2399 s over 300, bias -0.0495 -> -0.0485 s;
  baselines bit-identical (reports/rated_power_2026_12.md section 17).

### Changed — 31 measured tests replace estimates (2026-12-24)
- The owner's reads of published quarter-mile and 0-400 m tests (Duet task 3)
  are in: 31 tests scored, each at its own distance and timing (22 rows and 9
  second tests), 7 that were already there, and 34 recorded but not scored
  (`scripts/duet_measured_tests.json`). 11 bikes moved from an estimate, an
  aggregator figure or an owner's run to a measured test, and the 2021
  Hayabusa, the 2019 Dominar 400 and the Classic 350 are scored for the first
  time.
- One rule per publication, set on its stated method before the error was
  looked at: ZigWheels and BikeDekho from first motion (full weight only where
  the page names the VBox), Bennetts' datalogger runway tests from first
  motion, Italian and Japanese print tests over 400 m, Dueruote recorded but
  not scored (no timing device named, and 0.4 s slower than other tests of
  the same bikes).
- Removed: the Versys 1000 and Versys 1000 SE rows, whose 12.96 s is Motorcycle
  Consumer News's 2007 Versys 650 test, and the RD500LC's Cycle figure, a
  Japanese-market RZV500R (now Motociclismo's 1984 test).
- No simulated time moved; baselines bit-identical. Headline 0.2234 s over
  293 -> 0.2411 s over 297 (bias -0.0357 -> -0.0495 s): the 266 bikes with
  unchanged tests stay at 0.2191 s, and the bikes now on measured tests count
  for more and miss by more. Two-stroke 0.416 -> 0.591 s, entry 150-200
  0.265 -> 0.387 s, mid twins 500-700 0.396 -> 0.452 s, entry 200-300
  0.165 -> 0.216 s (reports/duet_measured_tests_2026_12.md).

### Fixed — 35 parts nobody sells are gone, 22 carry their real name (2026-12-24)
- Two searches each for 81 parts whose names matched no product. 35 are
  removed (31 their makers do not sell, four a second row for one product),
  thirteen are marked unverified because the maker's own list could not be
  read, and the rest are renamed or had been settled by the last two entries.
- 22 rows are the product their maker sells: Bazzaz's QS4, HM's Quickshifter
  Plus, EBC's SRK clutches, Yoyodyne's DR1, Pingel's wheelie bars, LeoVince's
  RSV4 slip-on, Yoshimura Japan's ZX-25R system and others.
- The Hayabusa turbo kit is RCC's Stage 1 at the 4 psi printed, not 12 psi:
  its gain falls from 0.70 s to 0.40 s. Puig's spoilers and screens no longer
  cut drag, and Woolich's 2005-06 GSX-R1000 flash has no launch control.
- Parts 505 -> 470, fits 36,333 -> 34,285, parts with an unsourced value
  255 -> 216; no stock time changes (report sections 83-84).

### Changed — twenty bikes split by model year, 51 more real gearboxes (2026-12-24)
- Twenty catalog rows covered two or three ratings (or, for the FJR1300 and
  GSX-R750 K5/K6, two gearboxes or engines). They are 42 rows now: 569 bikes,
  547 before. Among them the Ninja H2 (197, 202 and 228 hp), the V85 TT, the
  999, the 1190 RC8 R and the Xpulse 200 (reports/rated_power_2026_12.md
  section 16).
- Each published test scores the generation it rode. The 2005 999, 2012 RC8 R
  and 2006 GSX-R750 tests, second tests of an older row before, score rows of
  their own.
- Gearboxes, primaries and sprockets of 50 scored bikes come from maker
  documents: 268 of 293 scored runs are on sourced gearing
  (reports/gearing_sourcing_2026_12.md, batch 22). The FZR1000 has five gears,
  the Pulsar NS 200 and RS 200 six.
- The 2025 MT-07's red zone starts at 10,500 rpm by its manual; the factor for
  500-700 cc twins without a sourced limit goes 1.08 -> 1.11.
- RSV4 1100 Factory 2025: the unsourced 168 kg dry weight is gone (Aprilia
  prints 204 kg wet). The 990 RC R is filed as a sport bike, the Apache RTR 310
  as a naked and the GSX-S1000GT as a sport tourer everywhere.
- Headline 0.2207 s over 290 -> 0.2234 s over 293, bias -0.0344 -> -0.0357 s:
  placeholder gearing had hidden errors, most of all on the RR 310, the CB350RS
  and the RD500LC. Baselines bit-identical; browser surrogate retrained as
  v2.65.

### Fixed — batteries fit by case size; 14 more part values are the makers' own (2026-12-24)
- A battery sold for one case size now fits only the bikes Yuasa lists with
  that size, and saves the printed difference between the two batteries
  (`battery_fit.py`). Shorai's LFX21A6 goes from 67 bikes to one, Antigravity's
  ATX30 from 283 to one. The R1 gets three batteries, one per size Yamaha has
  used. Amaron's two lithium rows are removed: it sells none.
- Printed weights for six exhausts, and Yoshimura's AT2 full system for the
  2021-on Hayabusa as a row of its own (-12.9 kg, +4% power).
- RCC's ZX-14R turbo kit runs the 4 psi RCC prints, not 14 psi with an
  intercooler: its gain falls from 0.71 s to 0.44 s. Trask's V-twin system
  runs 8 psi. MPS's air shifters take at least their 60 and 75 ms engine cut.
- Parts 504 -> 505, fits 35,682 -> 34,867, parts with an unsourced value
  275 -> 255; no stock time changes (report sections 81-82).

### Changed — 121 more ratings carry their maker's kW (2026-12-24)
- The scored catalog rows that had never been read, and the ones left open
  because their sources disagreed, now carry `rated_power` with two reads
  each. 73 ratings moved, 39 by about 1 % or more, among them the 1994 ZX-9R
  (147 to 136.8 hp), the RC30 (118 to 110.0), the Z400 (45 to 46.9) and the
  1199 Panigale (195 to 191.8). Rated speeds follow the same documents.
- Headline 0.2227 -> 0.2207 s over 290, bias -0.0353 -> -0.0344 s; baselines
  bit-identical. Unsourced rows 372 -> 251 of 544.
- `rated_power` may carry a `note` (model year or market) and a `weak` reason
  when the reads are databases or a vehicle register; the check counts them
  (15). Browser surrogate retrained as v2.64 (reports/rated_power_2026_12.md
  section 15).

### Fixed — parts fit only the bikes a maker's or dealer's page names (2026-12-24)
- Read again, bike by bike, the 473 part and bike pairs the audit had kept as
  unverified. 185 are now checked, 236 are dropped and 52 stay unverified with
  a reason each (`scripts/mod_fitment_reads_2026_12.json`).
- Mostly the Dynojet Power Commander 6 (336 -> 214 bikes) and K&N's
  replacement filter (441 -> 355). Trask's turbo loses the Indians and the
  Iron 883, Termignoni's Ducati system four bikes, the Rapid Bike EVO nine.
- Fits 35,918 -> 35,682; no part value or stock time changes (report section
  80).

### Fixed — a fresh build gives five full systems the mass change that ships (2026-12-22)
- The seed's flat stock exhaust weights put five full systems (Yoshimura and
  Akrapovič 600 cc, Yoshimura and Arrow Hayabusa, Vance & Hines Hi-Output
  2-into-1) 0.5 kg off the shipped values, which the June 2026 patch set from
  per-class stock weights. The seed now uses those weights; the fresh-build
  test allows no differing part. No shipped value changes (report section 79).

### Fixed — K&N's replacement filter is one row for the makes K&N lists (2026-12-22)
- Removed the K&N "Cruiser Air Filter" and "Replacement Air Filter Indian
  150-400" rows. K&N sells neither; both were copies of its per-bike
  replacement filter, the "Drop-In Air Filter" row.
- That row now fits the bikes of all three, less the 15 makes absent from
  K&N's manufacturer list and the bikes a bike-named K&N row fits: 412 -> 441
  bikes. 294 are checked on K&N's make pages; the rest are marked unverified.
- Fits 36,084 -> 35,918, parts 506 -> 504; stock times unchanged (report
  section 78).

### Fixed — a database built from scratch gave four bikes another bike's data (2026-12-22)
- Three steps of the reseed chain wrote to hard-coded row ids that only mean
  the right bikes in the shipped `motoquant.db`. Built the way CI builds its
  test database and run through the chain, the GSX-R 600 (2006), GSX-R 750
  (2008) and GSX-R 1000 (2001) came out with the K5's, R1's and Hayabusa's
  physics; built seed-first, the Ninja ZX-25R (Indonesia) became a V4. The
  patches find their bikes by name now (`seed.reference_model_ids`). The
  shipped file is unchanged and the chain is still a no-op on it (codebase
  audit G3).
- `tests/test_fresh_build_reproduces_catalog.py` (fast tier) builds a catalog
  from scratch in both orders, runs the chain and fails when a bike's physics
  or a part's physics values differ from the shipped file. What a fresh build
  cannot reproduce (prices, tyres, archetypes, history) is listed in
  `reports/codebase_audit_2026_12_22.md`.

### Fixed — audit data fixes: handbook gearing for the Speed Twin 1200 and Rocket 3, a copied R15 V4 row removed (2026-12-22)
- **Speed Twin 1200 2021-2024** runs on the gearing two Triumph owner's handbooks print (3850499-EN, 01.2024, p.219; 3850307-EN, 03.2023, pp.202-203): primary 93/74, gears 49/14 45/18 37/20 37/25 35/27 34/29, final drive 42/16. The row carried an uncited Tier-1 set (primary 1.78, gears 2.937 … 0.991, 17/43) that audit D3 flagged. The inSella 2023 test moves from −0.013 to +0.019 s.
- **Rocket 3 R 2020 and Rocket 3 Storm R 2024** run on the gearbox three Triumph handbooks print (3855646-EN 01.2020 p.174; 3850193-EN 02.2022 p.188; Storm R 3850803-EN 09.2025 p.202, with its US edition): primary 71/57, gears 43/18 46/25 41/29 37/33 35/36 31/37, bevel-gear shaft final drive 37/13 (2.846). The R had chain teeth 18/47 with a 1.64 primary, and the Storm R an uncited 2.157 … 0.755 set (audit D5). The Rocket 3 R moves from −0.046 to −0.129 s.
- **The YZF-R15 V4 2021 benchmark row is removed.** Its "MotoStatz 2021" 17.62 s at 118 km/h copied the V3 row. MotoStatz's one R15 page quotes 18 hp at 10,000 rpm and 10.4 lb-ft at 8,500 rpm, which is the BS6 R15 V3's rating (Yamaha Motor India, 9 Dec 2019: 18.6 PS, 14.1 Nm at 8,500 rpm; the V4 is 14.2 Nm at 7,500 rpm). The run stays scored on the V3. `benchmark_holds.json` was rewritten by `check_benchmark_review.py --write`, because the reference fit loses one row.
- The sourced median primaries follow the new entries (`tests/test_band_primary.py`): four-stroke twins over 800 cc go from 1.7878 to 1.77 (12 undocumented bikes), and triples over 800 cc from 1.634 to 1.632 (10).
- Accuracy (metric version 7): headline 0.2215 s over 291 → 0.2227 s over 290, bias −0.0346 → −0.0353; entry 150-200 0.258 → 0.288, cruiser 1300+ 0.195 → 0.219 (ALLOW_REGRESSION: a copied row out and uncited gearing replaced by maker documents). Top-speed mean 9.6 → 9.9 km/h. Baselines are bit-identical, mod fits are unchanged at 36,084, and the reseed changes 26 config rows. Write-up: `reports/audit_data_findings_2026_12.md`.

### Changed — a published test scored on several bikes counts once (2026-12-22)
- Eight published tests were each scored on two or three catalog variants at
  full weight (one Aprilia RS 660 pass stood for the RS 660, the Factory and
  the Extrema; also CBR650R, Ninja H2 SX, MT-10, MT-09, RSV4 Factory,
  Brutale 1000 RR and Africa Twin: 17 bikes). The test's weight is now split
  between the bikes that carry it (codebase audit G5, accuracy metric
  version 7, `phys_weighted_sweep.share_tests`). No simulated time moves.
- Those tests are ones the simulation matches well, so the headline rises
  from 0.2191 to 0.2215 s over the same 291 bikes (bias −0.0351 to −0.0346 s).
  600-1000 sport 0.1749 to 0.1788, sport twins 0.1671 to 0.1736, 195 hp and
  up 0.2240 to 0.2190, adventure 0.2612 to 0.2574, touring 0.1828 to 0.1690.
  Report `reports/acc_final_2026_12_22_shared_tests.json`.
- To go back to one vote per bike: `COUNT_SHARED_TEST_ONCE = False` in
  `scripts/phys_weighted_sweep.py`, then `make accuracy-update`. The legacy
  rules and the uniform 1-ft comparison keep one vote per bound row.

### Fixed — Dynojet's Power Commander is one PC6 row for the bikes Dynojet serves (2026-12-22)
- Removed the "Power Commander PCVI Stage 1/2 Universal" rows. Dynojet sells
  no PCVI and no stages, and both were copies of the Power Commander 6 on
  every four-stroke from 400 cc.
- The PC6 row now fits those bikes, less makes Dynojet does not list (QJ
  Motor, Norton, Benda, Hero, BSA, Zontes) and carburetted bikes: 108 -> 336
  bikes. 79 are checked against sampled dealer PC6 pages; the rest are
  marked unverified.
- The PC6 no longer lists launch control. No simulated time moves.
- Fits 36,570 -> 36,084, parts 508 -> 506; stock times unchanged (report
  section 77).

### Changed — the instant estimate is retrained on today's catalog (2026-12-22)
- The shipped surrogate was v2.60, trained on 15 December; the entries below
  that name v2.61 and v2.62 never committed them (codebase audit O4). Of 547
  catalog bikes, 222 had a stock feature vector the model was not trained on
  and 8 were not in its data. v2.63 is the same recipe on today's catalog
  (9,220 runs). Every stock bike against a full simulation: mean error 34.1
  to 29.9 ms, worst 606 to 400 ms, bikes off by more than 0.1 s 27 to 17.
- `tests/test_surrogate_numpy_artifact.py` (fast tier) fails once more than a
  tenth of the catalog has moved since the model was trained, and when the
  dataset the model names is not in the tree.
- A spec that states its power peak but not its torque-peak rpm (an imported
  or estimated bike; every catalog spec states both) took the GSX-R 1000
  K5's 8,500 rpm: a Classic 350 entered that way ran 23.5 s for 18.6 s. The
  torque peak is placed at the catalog's median share of the power-peak rpm
  (0.786, two-strokes 0.895), and the validator warns about an rpm figure it
  had to assume (D7). No catalog time moves; reference times bit-identical.

### Fixed — `nl` reads the rider, altitude and gearing, and fits parts like the simulator (2026-12-22)
- "K5 with a 200 lb rider" resolved to the Harley-Davidson Low Rider; the
  rider's mass is now read ("80 kg rider", "a 200 lb rider", "rider weight
  60 kg") and simulated. "At 1500 m", "altitude 1,500 m", "1.5 km
  altitude", "humidity 80", "80 percent humidity", "16/43 gearing" and
  "16T front 43T rear" are read; stated teeth are fitted instead of a
  catalog sprocket. Wind with no unit, a crosswind, "N degrees" with no
  scale and other unread input get a note instead of being dropped
  silently (audit C6).
- A budget in dollars or another currency is not converted at a guessed
  rate and no longer means "no budget": parts are held back with a note (a
  "$2000" budget fitted a Rs 1,95,000 exhaust).
- Parts picked for a query go through `parts.build.plan_build`, so an
  exhaust whose figure includes its own ECU map no longer stacks with a
  flash (10.003 s vs the simulator's 10.102 s for the same build), and an
  "ECU" request is never met by a quickshifter controller (audit C5).
- Bike resolver: a model year in the query picks the generation covering
  it ("zx-10r 2004", "hayabusa 2021" found nothing); ties go to the newest
  generation; "k5", "r1" and "busa" mean the benchmarked reference bikes
  (audit C8).
- Autotune gearing: the sweep walks past a winning edge up to -15 %/+20 %
  of the stock sprocket, and says so when the quickest count is at that
  limit (it stopped at +5 teeth for 33 of 71 chain bikes, audit C9).
- Stock simulated times unchanged.

### Removed — two Tier-1 gearing entries that could never match (2026-12-22)
- The `"mv agusta"` F3 800 and `"qj motor"` SRK 400 entries in `gear_ratios` held a space in the maker key, but the lookup slugs makers with underscores. Removed, not repaired: the F3 800 has sourced gearing and the SRK 400 entry copied the Leoncino 500's ratios with no citation. New guard test in `tests/test_gearing_sanity.py`. No simulated time moves.
- `reports/audit_data_findings_2026_12.md` records the audit's D1-D4 data findings: D4 (muscle, sport_touring and scooter fall through to the K5 grip) is left as it is, because mapping to the nearest category makes all three scored bikes worse and no document gives a figure. D2 and the D3 primary mismatches are leads that need a document per bike.
### Fixed — accuracy scoring and gates, December audit (2026-12-22)
- A bike scored against several measured tests counted at the weight of its
  first bound row. Eleven bikes have a 0.7 magazine row ahead of a 1.0
  instrumented test and now count at 1.0 (codebase audit G4).
- The GSX-S1000GT row, a derived row on the GSX-S1000F's Sport Rider time,
  carried the F test bike's scale weight and dyno power; it now runs the F's
  test day with the catalog's own GT (G8). The conditions row
  `honda|vtr1000 sp2|2005` named a benchmark row no catalog bike is scored
  against and is gone (G10); a test now fails on such a row.
- `generic_day` in the tracked baseline scores the same 390 tests as the
  headline; it scored the 291 bound rows (G9). Accuracy metric version 6.
- No simulated time moved. Headline 0.2196 to 0.2191 s over 291, bias −0.037
  to −0.035 s; cruiser 1300+ 0.2093 to 0.1949, big-bore road 0.1732 to
  0.1684, 195 hp+ 0.2270 to 0.2240, cruiser 700-1300 0.2804 to 0.2831 (the
  V-Rod's two agreeing tests now count in full). Report
  `reports/acc_final_2026_12_22_scoring_weights.json`.
- The accuracy workflow's path filter listed single scripts and missed
  `scripts/benchmark_conditions.json`, `benchmark_conditions.py` and
  `benchmark_review.py`: an edit there could move the headline with no gate
  firing. It now watches `scripts/**` (G1).
- `make check` runs the four catalog gates CI runs and, with the Rust core
  built, `make accuracy`; the pull-request test tier is `make test-fast`, so
  CI and the local loop run the same files (G2). `make audit` fails on drift
  (G7). The secret scan fails when `git ls-files` fails instead of passing on
  an empty list (G11).
- `tests/test_no_silent_failures.py` swept the catalog on the pure-Python
  engine whatever was built: 160 s, now 6 s through `make_engine` (G6). The
  legacy `validation_sweep.py` command line says it is not the accuracy
  figure and points at `make accuracy` (G12).
- `sim --apply-parts`, `analysis roi --part-ids` and `parts --build-cost`
  ended in a `ValueError` traceback on a mistyped id list (`1,x`); they give
  a one-line usage error and exit 2.

### Fixed — library dyno curves stay with their own generation (2026-12-22)
- `get_dyno_curve` no longer lends a curve to a bike within 3 years of the
  curve's range (codebase audit D1). Seven bikes that had another engine's
  curve (Hayabusa Gen3, GSX-R 1000 K7 and K9, R1 5VY and 1KB, ZX-10R 2011,
  Panigale V4 2025) run on their own rating.
- Baselines bit-identical. 600-1000 cc sport 0.1733 to 0.1754 s, headline
  0.2190 to 0.2196 s over 291 (ALLOW_REGRESSION).
  `reports/library_curve_generations_2026_12.md`, report
  `reports/acc_final_2026_12_22_library_curve_generations.json`.

### Fixed — API and rate-limit findings of the December audit (2026-12-22)
- `/api/simulate/distance` returned the last sample's time with the requested
  distance when the time cap ended the run first (20 km "in 119.995 s"). It
  now answers 422 with the distance covered, as the quarter-mile routes do.
- One tyre id sent as both front and rear applied its grip ratio twice (the
  simulator page sends both ids): 13.85 s where the tyre gives 10.87 s.
- `/api/surrogate/predict` accepted `altitude_m` and ignored it.
- `mass_delta_kg` could take a small bike's dry mass below zero and return a
  normal result; removing more than half the bike's dry mass is now a 422.
- A typed location matched venues by raw substring: "a" and "%" resolved to
  the first venue, and "USA" or "Bolivia" to the track carrying the country
  in brackets (a run on the Uyuni salt at 3,656 m). It now has to be a
  venue's name, short name, tag or city, or whole words found in one venue.
- Chat and the CLI ran the venues without seasonal weather (Bonneville, El
  Mirage, Uyuni among them) on asphalt; they now keep the venue's surface,
  as the API does. A recorded 0 °C or 0 % is no longer read as missing.
- Rate limits: an IPv6 client keys on its /64 (rotating addresses inside one
  bypassed every limit, the daily chat cap included); on Render a request
  that did not come through a listed Cloudflare range keys on the first
  public hop instead of Render's private proxy, which every visitor shares.
- Calibration uploads are capped by the body-size middleware, so an
  oversized file is refused before it is spooled to disk.
- Smaller: `/api/bikes?offset=` has a ceiling (was a 500), the outlaw job's
  `goal` is validated, the MCP server clamps `limit` to at least 1 and
  reports a rejected argument as a tool error, and `/api/health` reports
  `engine: "unavailable"` when a forced native core cannot load.
- The CLI's `sim --rear-tire` copied about twenty tyre-table columns over the
  bike's own (radius, inertia, rolling resistance, thermal): fitting a bike
  with the tyre it already wears moved all 520 bikes that have one on file,
  by 0.15 s on average and up to 0.87 s. It now moves grip by the ratio to
  the OEM tyre and nothing else, the API's rule, so both give one answer.
- Chat tools are held to the simulation routes' input limits (altitude,
  humidity, wind, power, mass, rider, at most 30 part ids) and report an
  out-of-range argument as an error the model can correct.
- Compare and top-speed responses are written straight to JSON, byte-identical
  and about 4.5 ms cheaper per request. No simulated time changes
  (`reports/codebase_audit_2026_12_22.md`).
### Fixed — the Rapid Bike EVO is one row that fits what Dimsport lists (2026-12-22)
- The catalog had three rows for Dimsport's Rapid Bike EVO fuel controller,
  so most bikes from 250 cc had it two or three times. Two are removed; the
  "Evo Piggyback" claimed an ignition map the EVO does not have.
- The remaining row fits the models Dimsport's Rapid Bike application list
  names: 403 -> 242 bikes. The list has no Harley-Davidson, Indian or Indian
  commuter make, and no Hayabusa. Sibling and market names are marked
  unverified.
- The EVO no longer sets launch control, which Dimsport lists for the Rapid
  Bike Racing, not the EVO; no simulated time moves with it (report
  section 76).
- Fits 37,178 -> 36,570, parts 510 -> 508; stock times unchanged.
### Fixed — calibration uploads no longer guess units (2026-12-22)
- Dragy: a speed column whose label names no unit was read as mph, so a
  km/h log of an 11.28 s run came back as 8.32 s at 280 km/h. The unit is
  now read from the distance column (integrated speed must cover the logged
  distance under one unit pair), or the file is refused with a message
  asking for the unit. Time columns in milliseconds, knots, UTF-16 exports
  and JSON keys such as `lap_ms` (a time, not m/s) are read correctly; a
  1 Hz log and undecodable files now say why instead of returning no run
  or a raw decode error (audit C1).
- Dyno: an unlabelled power column was read as kW (+34 % for hp). The unit
  is read from the torque column, or the file is refused when nothing
  settles it. A `TPS` throttle column is no longer matched as power in PS;
  empty, all-zero and NaN sheets raise a parse error (audit C2).
- ECU logs: milliseconds vs seconds came from the first time step alone.
  The column's unit label decides, else the median step (audit C3).
- Auto-calibration: a fit pinned to a search bound is no longer reported
  as converged (`params_at_bounds` lists it), and a bike whose own value is
  outside the preset bounds (FTR 1200 S, cd 1.023) is fitted from that
  value instead of the clipped one (audit C4).
- Stock simulated times unchanged.

### Fixed — the last nitrous rows checked against their makers (2026-12-22)
- Removed three Nitrous Express rows that name kits NX does not sell: a "20
  HP Wet Kit", a "Micro Bottle 15 HP Kit" and a "Dual-Stage 60 HP Kit". NX's
  motorcycle catalogue, read in full, sells kits by cylinder count. Also
  removed its 60022P "V-Twin Piranha" row: that kit is for single-carburettor
  twins, and every bike it fitted is fuel injected (report section 74).
- The NX "40 HP Dry Kit" is now NX's 62000 four-cylinder dry kit, fitted to
  four-cylinder sport rows only. The NOS "Litre+" row is NOS's 03008NOS
  four-cylinder Fogger kit. The two DynoTune rows are its 602.71 and 602.72
  dry kits, which fit Harley-Davidson (and Victory) EFI bikes, not Indians
  (report section 75).
- Confirmed against the makers' pages: NX's Softail plate kit and Trask's
  Assault and Tornado M8 turbos.
- Fits 37,500 -> 37,178, parts 514 -> 510; stock times unchanged.

### Fixed — the Vitpilen 701 is scored on Cycle World's printed test (2026-12-22)
- The row was zeroto60times' copy of Cycle World's February 2018 test (12.10 s,
  no trap, year 2019). It now cites the test itself: 12.1 s at 112.6 mph
  (181.2 km/h) on a 2018 bike, magazine tier, North-American rollout.
- The bike Cycle World measured is the row's condition: 362 lb "full of all
  necessary fluids" (164.2 kg) and 71.0 hp on its dyno
  (`scripts/cycle_world_tests.json`, read twice, the second time blind).
- The simulation runs 0.44 s quick of it (0.17 s on the generic day). Singles
  300-500 go from 0.348 to 0.357 s and the headline from 0.2184 to 0.2190 s
  over 291 (recorded with ALLOW_REGRESSION: truthful data).

### Fixed — Velocity Hayabusa turbo and ZEX 50 hp nitrous rows are real kits (2026-12-22)
- The "Velocity Turbo" Hayabusa row is now Velocity Racing's Stage I turbo
  kit for the 1999-2007 Hayabusa: 6 psi on pump gas as printed, and no
  intercooler, since none is in the kit. It no longer fits the later
  Hayabusas or the B-King (report section 71).
- The ZEX "Motorcycle 50 HP Kit" row is now ZEX's 82239 direct-port kit for
  four-cylinder EFI sportbikes. It is fitted to the 10 fuel-injected
  four-cylinder sport rows from 1000 cc, and the V-twins, V4s and
  carburetted fours are dropped (report section 72).
- Fits 37,520 -> 37,500; stock times unchanged.

### Fixed — nitrous rows are the kits their makers sell (2026-12-21)
- Removed the Nitrous Express "Wet 50-Shot R1 Kit" and the Schnitz "Indian
  Market Kit". Neither maker sells them, and Schnitz's store lists only
  Nitrous Express and MPS kits (report section 69).
- The NOS "commuter" and "mid-size" rows are now NOS's single- and
  two-cylinder four-stroke Fogger kits (03001NOS, 03003NOS), fitted to the
  engine sizes NOS names (over 250 cc and over 500 cc). The ZEX "Sport
  400-600" row is now ZEX's 82080 Dry Sport kit for EFI sportbikes (report
  section 70).
- Fits 37,616 -> 37,520, parts 516 -> 514; stock times unchanged.

### Removed — Holley's "Sniper" nitrous row for the Hayabusa (2026-12-21)
- Holley's NOS "Sniper" nitrous kits are car kits (four-barrel carburettor
  plates, eight-cylinder EFI kits). NOS's motorcycle kit for big fours is
  already represented on the Hayabusa by the NOS litre row. Fits 37,620 ->
  37,616, parts 517 -> 516; stock times unchanged (report section 68).

### Fixed — X-ADV 750 rev limit from Honda's press kit (2026-12-21)
- The X-ADV 750 (2021-2026) revs to the 7,000 rpm redline Honda prints for the
  Euro 5 engine (press kit and Bennetts), not the derived 7,425 rpm; the
  NC750X takes the same figure from its own press kit. The V85 TT's 7,800 rpm
  limiter (Rider) is held: Cycle World's dyno run peaks at 7,980 rpm.
- Baselines bit-identical. X-ADV 0.52 s to 0.42 s quick; adventure 0.2705 to
  0.2628 s, headline 0.2188 to 0.2184 s over 291.
  `reports/rev_limits_big_bikes_2026_12.md` section 10, report
  `reports/acc_final_2026_12_21_xadv_rev_limit.json`.


### Removed — the TTS supercharger row for the S 1000 RR (2026-12-21)
- TTS Performance sells Rotrex supercharger kits for Harley-Davidson,
  Honda, Kawasaki, Suzuki, Triumph and Yamaha bikes. Neither its own shop
  nor Rotrex's list of its kits names a BMW, and no S 1000 RR kit from any
  maker was found. Fits 37,625 -> 37,620, parts 518 -> 517; stock times
  unchanged (report section 67).

### Fixed — XSR700 split at the 2021 Euro 5 update (2026-12-21)
- The row ran 2018-2024 at 74.8 hp (Yamaha's 2018-2020 PS figure as hp); it is
  now 2018-2020 (55.0 kW at 9,000 rpm) and 2021-2024 (54.0 kW at 8,750,
  67.0 Nm), each with two reads. MotoStatz's 2022 test scores the 2021-2024 row.
- Baselines bit-identical. XSR700 0.050 s quick to 0.026 s slow; class 0.1676
  to 0.1671 s, headline 0.2189 to 0.2188 s over 291. Bike models 546 to 547.
  `reports/rated_power_2026_12.md` section 14, report
  `reports/acc_final_2026_12_21_xsr700_split.json`.

### Fixed — Trask's V-twin turbo row fits the bikes Trask lists (2026-12-21)
- The generic Trask turbo row fitted every Harley-Davidson and Indian
  V-twin. Trask's own pages list Twin Cam, Milwaukee 8, 2007-2022 Evo
  Sportster and V-Rod systems, so it loses the Revolution Max Sportster S,
  Nightster and Pan America. Its ten Indian bikes and the Iron 883 stay,
  marked unverified. Fits 37,569 -> 37,566; stock times unchanged (report
  section 66).
### Fixed — Monster 1200 split at Ducati's 2017 update (2026-12-21)
- The row was named for the 2014 base bike but carried the 2017 bike's 150 hp,
  and its MotoStatz test is of a 2017-on 1200 S. It is now 2014-2016 (99 kW at
  8,750 rpm, 118 Nm) and 2017-2021 (110.3 kW at 9,250, 126.2 Nm, 211 kg wet),
  each with two reads; the test binds the 2017-2021 row.
- Baselines bit-identical. Monster 1200 0.033 to 0.056 s quick; class 0.1671
  to 0.1676 s, headline 0.2188 to 0.2189 s over 291. Bike models 545 to 546.
  `reports/rated_power_2026_12.md` section 13, report
  `reports/acc_final_2026_12_21_monster_1200_split.json`.
### Added — RCC's turbo kit for the 2022-on Hayabusa (2026-12-21)
- RCC Turbos' Stage 1 kit GEN3-BUSA-TURBO (USD 5,879, standalone ECU
  required) with the 4 psi its page recommends for the bolt-on kit, as a
  turbo with no intercooler, marked sourced, and no mass change (no
  weight unit printed). Fits the Hayabusa 2021-2024 and 25th Anniversary;
  0.47 / 0.61 s gain. Fits 37,506 -> 37,508, parts 517 -> 518; stock
  times unchanged (report section 65).
### Fixed — the ZX-14R turbo row is RCC's real kit (2026-12-21)
- "Turbo By Garrett" sells no ZX-14R kit (Garrett sells turbochargers to
  kit makers). The row is now RCC Turbos' Kawasaki ZX14 Stage 1 Turbo
  System RCC-ZX14-S1 (USD 6,100, 2006-2026), with the same fit and its
  shipped boost and mass change, marked unsourced. Schnitzer's Hayabusa
  turbo row stays, marked unverified (no such kit found; Schnitz Racing's
  own site could not be read). Fits and stock times unchanged (report
  section 64).
### Fixed — Versys 650 and V-Strom 650 split by their makers' ratings (2026-12-21)
- The Versys 650 row ran 2015-2024 at 68.0 hp; it is now 2015-2020 (51 kW at
  8,500 rpm) and 2021-2024 (49 kW, 61 Nm). The V-Strom 650 row ran 2012-2023
  at 70.0 hp, about the 2017 European rating; it is now 2012-2016 (Suzuki's
  49 kW, 60 Nm at 6,400) and 2017-2023 (52 kW). Each with two reads or more;
  every scored test is of the earlier bike.
- Baselines bit-identical. The V-Strom 650 2012-2016 row runs 0.40 s slow
  (0.21 s before); class 0.3906 to 0.4087 s, headline 0.2182 to 0.2188 s over
  291, bias −0.0383 to −0.0378 (ALLOW_REGRESSION: maker figure). Bike models
  543 to 545. The mod catalog's twin / triple full-system line follows the
  2021-2024 Versys to 65.7 hp; class lists unchanged.
  `reports/rated_power_2026_12.md` section 12, report
  `reports/acc_final_2026_12_21_versys_vstrom_split.json`.
### Fixed — Speed Twin 1200 split by Triumph's three ratings (2026-12-21)
- The catalog's Speed Twin 1200 ran 2019-2026 at 100 hp and 6,750 rpm, a mix
  of the 2019 and 2021 ratings. It is now 2019-2020 (97 PS, 71.5 kW at
  6,750 rpm), 2021-2024 (100 PS, 73.6 kW at 7,250, 216 kg wet) and 2025-2026
  (105 PS, 77.2 kW at 7,750), each with two reads. inSella's 2023 test, until
  now a second test, scores the 2021-2024 row.
- Baselines bit-identical. Class 0.1713 to 0.1671 s over 49; headline 0.2192
  to 0.2182 s over 291, bias −0.0385 to −0.0383. Bike models 541 to 543,
  published tests 316 to 317. `reports/rated_power_2026_12.md` section 11,
  report `reports/acc_final_2026_12_21_speed_twin_split.json`.
### Removed — two turbo kits no maker sells (2026-12-21)
- "ORP Twin-Turbo Hayabusa Drag Kit" (no maker called ORP found) and
  "Garrett G25 Turbo Ducati Panigale V4" (Garrett sells turbochargers, not
  motorcycle kits; no Panigale V4 kit found from anyone). Each was searched
  twice. Fits 37,264 -> 37,258, parts 519 -> 517; stock times unchanged
  (report section 63).
### Added — ProCharger's M8 Touring supercharger for the Road Glide (2026-12-21)
- ProCharger's High Output Intercooled Tuner Kit 1BL600-XX (B-1, 10 psi,
  air-to-air intercooler, from USD 7,395) is listed for the 2023.5-on M8
  Touring 117 / 121 models. It is added for the catalog's Road Glide with
  the boost ProCharger prints, marked sourced (`boost_source`), and no mass
  change (no weight printed). Fits 37,263 -> 37,264, parts 518 -> 519;
  stock times unchanged (report section 62).
### Fixed — mid twins 500-700 cc on their maker's kW (2026-12-21)
- Ten of the class's 15 rows carry the maker's static kW in the
  `rated_power` field, read in two sources each. Four ratings move by under
  1 hp: Bear 650 46.0 to 46.8 hp (Royal Enfield's 34.9 kW), Classic 650 47.0
  to 46.4 (34.6 kW; 47 was PS), Tuareg 660 79.1 to 78.9 (Aprilia's 58.84 kW,
  which the 59 kW rounded) and Leoncino 500 47.0 to 46.9 (35 kW).
- Five stay unsourced with a reason: the Versys 650, V-Strom 650 and Tiger
  Sport 660 rows span a rating update and need a split by year; the Benda
  LFC 700 and Zontes 703F have no maker kW and their sources disagree.
- Baselines bit-identical; part fits unchanged in number (the Tuareg 660
  moves to the SuperTrapp slip-on's 50.4-80 hp band). Class 0.3902 to
  0.3906 s; headline 0.2192 over 290 unchanged, bias −0.0386 to −0.0385.
  `reports/rated_power_2026_12.md` section 10, report
  `reports/acc_final_2026_12_21_mid_twin_ratings.json`.
### Removed — turbo and supercharger kits whose makers sell no motorcycle kit (2026-12-21)
- HKS's "GT Turbo Kit 10 PSI" and "Turbo Kit Yamaha R1 / MT-10", Vortech's
  "V3 Supercharger Moto Kit" and The Blower Shop's "500+ HP Supercharger"
  are removed: each maker's own range lists car, truck or marine kits only.
  The generic three fitted every bike above 600, 1000 or 1200 cc and took
  up to 3.4 s off a quarter mile. Kraftwerks' "C-1 Supercharger Kit" stays,
  marked unverified (its own site could not be read). Fits 37,728 ->
  37,263, parts 522 -> 518; stock times unchanged (report section 61).
### Fixed — sport twins 600-1300 cc on their maker's kW, part 3b (the other 45 rows) (2026-12-21)
- 27 more sport twins carry the maker's static kW in the `rated_power`
  field, read in two sources each. 22 ratings move: the 2001 RSV Mille had
  the 2004 RSV 1000 R's 138 hp (now 125.2), the CFMoto 800NK the Australian
  bike's 74 kW (now the European 70 kW, 93.9 hp), and most of the rest a PS
  or CV figure stored as hp (Panigale V2 155 to 152.9 hp, 990 Duke 123 to
  121.4, F 900 R and 790 Duke 105 to 103.3, Z650 68.3 to 67.3, W800 47.6 to
  46.9).
- 18 stay unsourced with a reason: six rows span a rating update and need a
  split by year (Tuono 1000 R, 1190 RC8 R, XSR700, Scrambler Icon 800, Speed
  Twin 1200, 650NK), sources disagree on seven, one has a single read and
  four were not read.
- Baselines bit-identical; part fits unchanged in number (the T120 moves to
  the SuperTrapp slip-on's 50.4-80 hp band). Class 0.1759 to 0.1713 s;
  headline 0.2202 to 0.2192 over 290, bias −0.0398 to −0.0386. The
  benchmark review's shares move with its fit by at most 0.08.
  `reports/rated_power_2026_12.md` section 9, report
  `reports/acc_final_2026_12_21_sport_twin_ratings_part3b.json`.
### Changed — Termignoni's Ducati full system marks which Ducatis it is listed for (2026-12-21)
- The Termignoni "Titanium Full System" row fits every Ducati from 800 cc
  (29 bikes). Dealer pages name a Termignoni complete system for 19 of
  them; the other ten (1098, 999, 996, Monster 821 and 937, Scrambler 1100,
  DesertX, Multistrada V4 RS, Streetfighter V4 SP, 2025 Panigale V2) are
  marked unverified. Fits, values and stock times unchanged (report
  section 60).
### Changed — S&S's "Low Rider ST" slip-on row is its Slash Cut (2026-12-21)
- The S&S "Slip-On Harley-Davidson Low Rider ST (1868cc)" row named no
  product. S&S sells two street slip-ons for the 117 cu in Softails it fits;
  the Grand National already has its own row, so this row is the Slash Cut
  50-state slip-on (550-0752B / 550-0753B). Same three bikes and values; the
  Breakout 117, named only by dealers, is marked unverified. Fits unchanged
  at 37,728; stock times unchanged (report section 59).
### Fixed — the Road Glide keeps Vance & Hines's Hi-Output 2-into-1; the Scout row is the Hi-Output Grenades (2026-12-16)
- The section 57 change (further below) dropped the Road Glide from Vance &
  Hines's Hi-Output 2-into-1 row; Vance & Hines lists its Hi-Output RR
  2-into-1 for the 2017-2023 Road Glide, so the fit is back.
- The "Hi-Output 2-into-1 Indian Scout Bobber" row is Vance & Hines's
  Hi-Output Grenades 2-into-2 for the 2015-2019 Scout (it sells no 2-into-1
  for the Scout); renamed, same bike and values. Fits 37,727 → 37,728;
  stock times unchanged (report section 58).
### Fixed — sport twins 600-1300 cc on their maker's kW, part 3a (the scored rows) (2026-12-16)
- 21 of the 26 scored sport twins carry the maker's static kW in the
  `rated_power` field, read in two or three sources each. 13 ratings move,
  most because a PS or CV figure was stored as hp (1299 Panigale 205 to
  202.2 hp, Streetfighter V2 153 to 150.6 hp, 890 Duke R 121 to 119.3 hp,
  Tuono 660 95 to 93.9 hp, Ninja 650 and Z650RS 68 to 67.3 hp). Five stay
  unsourced with a reason: the 1199 Panigale (converting crosses the 194 hp
  curve-shape line), the 1098 (sources print 119 kW for 160 PS), the
  Monster 1200 (scored on a test of the later 1200 S), the RC51 (99 or
  100 kW) and the 999 (its row spans the 2005 update; needs a split).
- Baselines bit-identical; part fits unchanged. Class 0.1749 to 0.1759 s;
  headline 0.2201 to 0.2202 over 290, bias −0.0403 to −0.0398. The
  benchmark review's shares move with its fit by at most 0.06.
  `reports/rated_power_2026_12.md` section 8, report
  `reports/acc_final_2026_12_16_sport_twin_ratings.json`.
### Changed — Vance & Hines's Hi-Output 2-into-1 and Power Duals fit what Vance & Hines lists (2026-12-16)
- Vance & Hines's "Hi-Output 2-into-1 Cruiser" fitted 19 Harley-Davidson and
  Indian cruisers and tourers. Its only Hi-Output 2-into-1 is now the
  Stainless 2-1 for the Milwaukee-Eight Softail, so the row fits the Fat Bob
  114, Street Bob 114, Low Rider S 117, Low Rider ST and Breakout 117; the
  Breakout, which a dealer's list excludes, is marked unverified.
- The "PowerDual 2-into-1" slip-on is Vance & Hines's Power Duals, a head
  pipe for Harley-Davidson Touring sold without mufflers. The row is renamed
  to it and fits the Road Glide only (23 bikes before). Fits 37,763 → 37,727;
  values and stock times unchanged (report section 57).
### Changed — S&S's Grand National full system fits the M8 Softails S&S lists (2026-12-16)
- S&S's "Grand National Cruiser Full System" fitted every Harley-Davidson and
  Indian cruiser and tourer from 800 cc (19 bikes). S&S's Grand National
  systems are the 2-2 for the M8 Softail and the 2-1 for the Indian Scout,
  which has its own row. The row now fits the Fat Bob 114, Street Bob 114 and
  Low Rider S 117; the last two are named only by dealers (S&S's page covers
  2018-19) and are marked unverified. Fits 37,779 → 37,763 (report
  section 56).
### Fixed — 600-1000 cc sport bikes on their maker's kW, part 2b (MV Agusta, Aprilia, BMW, Benelli, QJ) (2026-12-16)
- 12 MV Agusta, Aprilia, BMW, Benelli and QJ Motor rows in the 600-1000 cc
  sport class carry the maker's static kW in the `rated_power` field, read
  in two or three documents each (MV Agusta's own sheets for the F3 RR,
  Dragster 800 RR and 2010 F4). 11 ratings move, all because a CV or PS
  figure was stored as hp (F4 2010 186 to 183.7 hp, RSV4 2009 180 to
  177.5 hp, S1000R 2021 165 to 162.3 hp, F3 800 148 to 145.9 hp). The CFMoto
  675SR-R stays unsourced: its rating differs by market (66 or 70 kW).
  Rated rpm and torque that differ from the stored values (F3 RR, F4,
  TNT 600i) are noted and left for a rated-rpm pass.
- Baselines bit-identical; part fits unchanged. Class 0.1739 to 0.1733 s;
  headline 0.2202 to 0.2201 over 290, bias −0.0403. The benchmark review's
  shares move with its fit by at most 0.04. `reports/rated_power_2026_12.md`
  section 7, report `reports/acc_final_2026_12_16_mv_aprilia_ratings.json`.
- The accuracy figures' weighted sums use `math.fsum`. Python 3.12 made
  `sum()` of floats compensated, so 3.11 (CI, production) and 3.12+ could
  round a class's weight sum differently (entry-200-300: 11.5 against
  11.49), and the accuracy gate failed on CI only. No recorded figure moves.

### Fixed — the Pulsar NS200 row is Otomotif's June 2013 test (2026-12-16)
- The 2012 Pulsar NS200's only test (17.3 s) was cited from Otomotif's
  March 2016 comparison with the Apache RTR 200 4V. That page reprints the
  eight timed figures of Otomotif's 28 June 2013 Racelogic test, which the
  August 2013 comparison with the Duke 200 also prints beside the dyno run.
  The row now cites the 2013 pages and no longer carries the 57 kg rider of
  the 2016 session, which timed only the Apache; the dyno power stays.
- Every page was read twice, the second read blind. Headline 0.2213 to
  0.2202 over 290, bias −0.0414 to −0.0403; entry 150-200 cc 0.289 to
  0.258 s; the NS200 went from 0.33 s quick to 0.07 s quick.
  `reports/ns200_2013_test_2026_12_16.md`, guard
  `tests/test_ns200_2013_test.py`.

### Changed — S&S's Grand National slip-on fits the Harleys and Indians S&S lists (2026-12-16)
- S&S's "Grand National Slip-On (HD/Indian V-Twin)" fitted every Harley-Davidson
  and Indian V-twin from 800 cc. It now fits the 13 bikes S&S's Grand National
  slip-ons are sold for (Sportsters, Nightster, Sportster S, M8 Softails, Road
  Glide, Indian Scouts) and loses the Pan America, both V-Rods, the Indian
  Chief, Challenger, Chieftain and Pursuit family, and the FTR 1200 S, whose
  Grand National slip-on is its own row. Fits 37,789 → 37,779 (report
  section 55).

### Fixed — 600-1000 cc sport bikes on their maker's kW, part 2a (Honda, Triumph) (2026-12-16)
- 27 Honda and Triumph rows in the 600-1000 cc sport class carry the maker's
  static kW in the `rated_power` field, read in two documents each. 25
  ratings move, most because a PS figure was stored as hp (CBR900RR 1998
  130 to 126.2 hp, Fireblade SP 2017 192 to 189.1 hp, CBR1000RR 2008 178 to
  175.7 hp); the CB1000 Hornet SP (152 to 155.6 hp) and Daytona 675 2013
  (123 to 126.1 hp) move up to their ratings. Five rows stay unsourced with
  a reason. The CBR1000RR 2008's library "wheel" curve now fails the curve
  gate and the bike takes the synthetic curve. The class goes from 0.1734
  to 0.1739 s and the headline from 0.2210 to 0.2213 s over 290 runs
  (reports/rated_power_2026_12.md section 6).

### Changed — Benchmark review weighs rows near its cut instead of flipping them (2026-12-16)
- An estimate, owner run or unverified citation whose review score sits
  within the reference fit's own uncertainty of the 3.5 cut now scores at
  the probability that it passes, `Phi((3.5 - s) / sd)`, as a share of its
  source weight; `sd` is the fit's prediction error plus the MAD spread's
  error, computed. Two rating passes had flipped three such rows (the
  Africa Twin Adventure Sports timeslip, the RGV250 Gamma and Tiger 900 GT
  Pro estimates) by moves under 0.1 spreads against an uncertainty of
  about 0.35. 14 rows held (19 before), 9 weighted (`weighted` in
  `scripts/benchmark_holds.json`, applied by `phys_weighted_sweep`); the
  gate fails when a share differs from the file by more than 0.1. Metric
  version 5. Headline 0.2212 s over 285 runs to 0.2210 s over 290; on fixed
  simulations the swing the review puts into the headline across the two
  passes falls from 0.0010 to 0.0002
  (reports/benchmark_review_stability_2026_12.md).

### Changed — Royal Enfield 650 twin exhausts checked against their makers (2026-12-16)
- S&S's "Grand National Slip-On RE 650" is S&S's tapered cone slip-on set
  for the Interceptor 650 and Continental GT 650 (1740024/B, Royal Enfield
  accessory 1990462). It is renamed, fits those two bikes only, and takes
  S&S's printed weight (22.4 lb stock, 10.8 lb: -5.3 kg). Arrow's "RE 650
  Full System" was not found anywhere that could be read, but Arrow's own
  catalogue could not be read, so it stays, marked unverified. Fits 37,793 →
  37,789 (report section 54).

### Changed — the Supra GTR 150 split by Astra Honda's two ratings; a second test (2026-12-16)
- The Supra GTR 150 (Indonesia) entry, 2018-2024 at 15.8 hp and 13.8 Nm
  (neither Astra Honda's), is now two: 2016-2018 at the launch rating,
  11.6 kW (15.6 hp) and 13.5 Nm, and 2019-2024 at the refresh's 12.0 kW
  (16.1 hp) and 14.2 Nm, each with the `rated_power` field and two reads.
  `scripts/patch_2026_12_16_supra_gtr_split.py` renames the old row in place
  and imports the 2016 bike (540 to 541 bikes).
- Otomotif's June 2016 test scores the 2016 entry in range, and the
  same-platform fallback is gone. GridOto's 29 February 2020 Racelogic test
  of the refreshed bike (402 m in 18.3 s at 107.5 km/h) scores the 2019
  entry: the sim is 0.23 s quick on it.
- Every page was read twice, the second read blind. Headline 0.2213 over
  284 runs to 0.2212 over 285; commuter class 0.296 to 0.286 s
  (reports/supra_gtr_split_2026_12_16.md).
### Changed — Royal Enfield 350 slip-ons fit what their makers list (2026-12-16)
- Zard's "Conical" slip-on is its 2006-2009 Bullet 350 / 500 part, so it
  now fits the Bullet 500 (2008-2020) instead of every Royal Enfield 350.
  Zard's own slip-ons for the Meteor 350 (ZRE010S10SSR-B) and HNTR 350
  (ZRE004S10SSR-B), EUR 342 and -1.5 kg each, are added. HP Corse's
  "Hydroform RE 350" row is removed: HP Corse and its dealer list Royal
  Enfield exhausts for the Himalayan and Guerrilla 450 only. Fits
  37,776 → 37,765, parts 521 → 522 (report section 53).
### Fixed — 600-1000 cc sport bikes on their maker's kW, part 1 (2026-12-16)
- 49 Suzuki, Yamaha and Kawasaki rows in the 600-1000 cc sport class carry
  the maker's static kW in the `rated_power` field, read in two documents
  each. 45 ratings move, most because a PS or ram-air figure was stored as
  hp (ZX-10R 2006 185 to 172.6 hp, ZX-6R 2024 131 to 122.0 hp, R6 2003 123
  to 115.3 hp); the ZX-10R 2008, R6 2006 and ZX-6R 2009 move up to their
  static ratings. The Z1000 2014 takes the 7,300 rpm torque peak its reads
  print. Six rows stay unsourced with a reason. The class goes from 0.1732
  to 0.1734 s. The benchmark review fits the measured tests on catalog
  power-to-weight, so the truer ratings move its fit: the Africa Twin
  Adventure Sports forum timeslip (12.70 s) falls just inside its cut and
  is scored, and the headline goes from 0.2204 s over 283 runs to 0.2213 s
  over 284. Baselines bit-identical.
  `reports/rated_power_2026_12.md` section 5.

### Changed — six removed rows of sections 29 and 33 restored (2026-12-16)
- The same reachability rule applied to the 26 small-maker removals of the
  adventure / cruiser exhaust and two-stroke sweeps. Twenty stay removed:
  the maker's or a dealer's list was read and does not show the product.
  Two Brothers' VMAX 1700 system, Moto Tassinari's RGV250 / NSR250 reed
  cage, Barikit's RX reeds and RD Stuff's RX jet kit come back unverified,
  since the page that would settle them could not be read. HPI's row comes
  back as its real RS 125 ignition kit (068K057, EUR 188, RS 125 only) and
  Zeeltronic's as its NSR250 unit (PDCI-NS1V, price estimated from the
  PDCI-20V), marked "listed". Fits 37,765 → 37,776, parts 515 → 521
  (report section 52).

### Added — rated power as a sourced field, held by CI (2026-12-16)
- A catalog row records its maker's kW as its own field (`rated_power`: the
  figure and two reads), `spec_from_dict` derives `peak_power_hp` from it
  (kW × 1.341, 0.1 hp), and `scripts/check_rated_power.py` (`make
  rated-power`, CI) fails a row whose hp is not that conversion, a field
  with fewer than two reads, or a row with no field that is not listed in
  `tests/data/rated_power_unsourced.json`. It prints the unsourced rows per
  class: 13 of 537 rows are sourced to start, the rest follow class by
  class. No simulated time moves. `reports/rated_power_2026_12.md`.

### Added — a second CB150R test; the Satria F150 FI test's speed and tester (2026-12-16)
- GridOto's 12 January 2018 Racelogic test of the Honda All New CB150R
  (402 m in 18.6 s at 111.2 km/h) is a second test of the CB150R StreetFire
  (Indonesia). The sim is +0.20 s on it and +0.01 s on Otomotif's 2021 test.
- The Satria F150 FI row (the catalog's Raider R150 Fi) cites Otomotif's own
  11 March 2016 test, whose figures the 2016 quickest-bike list repeats. It
  now carries that test's 115.5 km/h, and its 64 kg tester is a row
  condition. The sim goes from 0.35 s quick to 0.50 s quick.
- Autofun Indonesia's Racebox tests of the R15M, CBR150R, Supra GTR 150 and
  MX King 150 state no rollout. They are recorded unscored in
  `scripts/racebox_tests.json`.
- Every page was read twice, the second read blind. Headline 0.2193 to
  0.2204 over 283 runs; commuter class 0.262 to 0.296 s
  (reports/commuter_second_tests_2026_12_16.md).

### Changed — five removed exhausts restored, marked unverified (2026-12-16)
- A row is now removed only where a source that would show the product
  (the maker's catalogue, a dealer's list) was read and does not show it.
  Red Rooster's "R15 V4" slip-on stays removed: its own catalogue and three
  dealers' lists have no R15 exhaust. Red Baron's shorty slip-on and the
  KustomHub, TFC, "Daytona Sports" and Trishul systems come back with their
  old ids and values: no search found them, but the channels such sellers
  use (their own sites, marketplaces, Instagram) could not be read. Each
  carries `specifications["product_check"]` = unverified
  (`seed_catalogs/unverified_parts.py`, report section 51).

### Fixed — big-bike ratings at the makers' static kW (2026-12-16)
- 13 cruiser 1300+, big-road, touring and cruiser 700-1300 rows carried a PS
  or CV figure, or Kawasaki's ram-air figure, as hp. Each now carries the
  maker's static kW × 1.341, read in two sources quoted beside the value:
  ZZR1400 197 → 187.1 (ram air), Ninja H2 SX SE+ 200 → 197.3, FJR1300 146 →
  144.2, K1600 GT 160 → 158.2, K1300S 175 → 173.0, GSF1250 Bandit 98 → 96.6,
  1390 Super Duke R EVO 190 → 187.5, GSX-S1000GX 152 → 150.2, R 1300 R
  144.8 → 143.5, MT-01 90 → 88.9, R 18 91 → 89.8, Rocket 3 Storm R 182 →
  179.7 (and 225 Nm, not the 2020 R's 221), Diavel 1260 S 159 → 156.9. The
  Norton V4SV's peak torque is at 9,000 rpm. Eight rows are registered in
  `scripts/maker_ratings.json`. Headline unchanged (0.2193 s / 283);
  big-road 0.1749 → 0.1732 s, cruiser 700-1300 0.2785 → 0.2804 s, touring
  0.1803 → 0.1828 s (slow bikes now on their stated power). The write-up
  also gives every class's error, floor and gap with and without the
  source-period term, and audits the ten cruiser 700-1300 bikes row by row:
  nothing else had a document to apply; the V-Rod's measured wheel power and
  the Diavel 1260 S's tyres are leads. `reports/big_bike_ratings_2026_12.md`.

### Removed — five Indian small-bike exhausts no maker sells (2026-12-16)
- Red Rooster Performance's "R15 V4" slip-on (Red Rooster lists nothing for
  any R15) and the KustomHub Pulsar NS200, TFC Apache RR 310, "Daytona
  Sports" Xtreme 160R and Trishul CB300R systems (two searches, the second
  blind, found no exhaust maker of those names) fitted 11 bikes for
  0.30-0.45 s each. They are removed. Every bike keeps FMF's universal
  slip-on. `seed_catalogs/phantom_parts.py`, report section 50.

### Fixed — YZF-R15 V3 rated in hp, not PS; its siblings audited (2026-12-16)
- The R15 V3 row carried Yamaha India's "19.3 PS" as 19.3 hp. Yamaha
  Indonesia rates the engine at 14.2 kW, so the row now carries 19.04 hp,
  like the MT-15 (Indonesia). The bike runs on the measured wheel curve,
  so no simulated time moves. The curve's docstring
  (`dyno_curves.dyno_yamaha_r15_v4`) no longer cites a 17.4 hp dyno that its
  points never gave. It now cites Otomotif's Dynojet run of the Indonesian
  R15 V3 (16.33 hp at the wheel, 13 March 2017), which the curve matches.
- The sim is 0.48 s slow of Otomotif's 2017 R15 test. No sourced difference
  from the MT-15 (Indonesia) and XSR155 rows closes it: gearing, weight,
  drag, rev limit and tyres together are worth about 0.1 s. The rows differ
  in power basis. The R15 V3 runs a measured-basis curve (16.1 hp at the
  wheel), and its siblings run synthetic curves with the small-cc claim
  ladder (about 17.2 hp). At the measured power, the sim is 0.3-0.5 s slow
  on all four Indonesian tests of this engine. Closing it would take about
  8 % more power or a rider about 15 kg lighter than 75 kg; neither is
  sourced, so nothing is applied (reports/r15_v3_siblings_2026_12_16.md).

### Removed — Red Baron's shorty slip-on, a maker that does not exist (2026-12-16)
- "Red Baron Shorty Slip-On Indian 150-250" fitted 61 Indian and SE Asian
  150-250 cc bikes, worth 0.29-0.43 s on each; two searches found no maker,
  brand or shop called Red Baron that sells an exhaust. The row is removed.
  The three bikes it was the only exhaust of get the slip-on their maker
  lists: LeoVince for the YZF-R25 and MT-25, Red Rooster Performance for the
  Aerox 155. `seed_catalogs/phantom_parts.py`, report section 49.

### Added — Racebox-timed tests recorded, not scored (2026-12-16)
- Racebox's manual says its drag meter can time with or without a 1 ft
  rollout but gives no default, and the three Indonesian Racebox tests of
  catalog bikes (GridOto Super Meteor 650 15.24 s, Otomotif Hunter 350
  18.71 s, GridOto CRF250L 16.55 s) do not state the setting. They are
  recorded in `scripts/racebox_tests.json`, read twice (the second read
  blind), and left out of scoring: the two conventions differ by 0.31 to
  0.37 s on these bikes. `tests/test_racebox_tests.py` admits a Racebox row
  to the benchmark tables only if its label states the rollout. No scored
  time changes (reports/racebox_rollout_2026_12_16.md).

### Changed — the YZF-R15 V3 entry starts in 2017 (2026-12-16)
- Yamaha launched the third-generation YZF-R15 in Indonesia in April 2017
  (Yamaha Motor release, 31 March 2017); the catalog entry started in 2018.
  It is now "YZF-R15 V3 (2017-2021)" (`scripts/patch_2026_12_16_r15_v3_band.py`,
  in the reseed chain), and every key that named the 2018 entry moved with it.
- Otomotif's 2 June 2017 Racelogic test of the Indonesian All New R15
  (402 m in 17.5 s at 120.5 km/h, Sentul, timed from first motion) now scores
  the bike beside MotoStatz's 17.62 s. Read twice, the second read blind.
- Headline 0.2183 → 0.2193 s over 283 matches; 150-200 cc class 0.260 →
  0.289 s. The sim matches MotoStatz and is 0.48 s slow of Otomotif. Recorded
  as a deliberate change (truthful data). Baselines bit-identical.
  (reports/r15_v3_band_2026_12_16.md)

### Added — real exhausts for seven 125 cc singles (2026-12-16)
- The seven European 125s that lost their only exhaust row with Daytona's
  phantom "TPS" system (section 46) get the exhaust their maker or a dealer
  lists for them: Mivv full systems for the YZF-R125 and MT-125, XSR125,
  GSX-R125 and GSX-S125, and CB125R, and GPR's M3 slip-on for the 2024
  Svartpilen 125. Each carries the small-bike exhaust class (x1.053) and,
  where Mivv prints it, its weight saving (1.0-2.8 kg).
  `seed_catalogs/small_single_exhausts.py`, report section 48.

### Fixed — the 13 held engine layouts stored as documented (2026-12-16)
- With the parts rules that used the layout as a stand-in now naming their
  bikes (entry below), the importer stores the RC30 as a V4, the RG500 Gamma
  as a square four (new `square_4`), the RGV250, NSR250R SP and RS250 as
  V-twins, and BMW's eight R twins as boxers (new `flat_2`; BMW's F twins stay
  parallel). The layout gate's baseline drops from 16 entries to 3 (the
  CBR1000RR-R / RC213V-S bore-and-stroke coincidence).
- 24 fits go, exactly those the mod audit found no maker listing for
  (37,783 to 37,759); nothing is gained and the boxers move no fit. No
  simulated time moves (`reports/engine_layouts_2026_12.md`, section 4).

### Fixed — the site's accuracy figures follow the sweep (2026-12-16)
- The "10 closest matches" table on the landing page and /docs/validation is
  computed from `web/app/validation/accuracy_data.json` at build time
  (`web/lib/topTen.js`) instead of typed by hand; it had fallen behind the
  sweep twice.
- `scripts/audit_headline_stats.py` now also checks "N published tests",
  "across N matches", the README's and FAQ's bias and within-0.20 s figures,
  and reads its truth from the sweep file alone where the simulator is not
  installed (`viz_truth()`). The sweep file carries `n_benchmarks`.
- New CI test `tests/test_site_figures.py` fails when a quoted figure differs
  from the sweep; it runs in the Python, web and docs jobs. Twenty stale
  figures it found are fixed (311 published tests for 314, 288 matches for
  283, the README's +0.007 s bias for −0.041 s). The 2.0 release post keeps
  its dated figures, marked historical.

### Changed — parts no longer lose listed bikes when an engine layout is corrected (2026-12-16)
- 13 bikes are stored with the wrong engine layout (RC30, RG500, three
  250 cc two-stroke V-twins, eight BMW boxers), and many parts rules use the
  layout as a stand-in for a kind of bike. Each of the 50 fits a correction
  would drop was read against the maker's listings, twice: 26 stay (22 named
  in a new `also_models` fit key, four through bike-named rules that no
  longer name a layout) and 24 go when the layouts are corrected.
  Zeeltronic's RS 125 controller no longer reaches the RS250. No fit changes
  today. `seed_catalogs/layout_proxies.py`, report section 47.

### Fixed — engine layouts from maker documents; layout gate (2026-12-16)
- The importer stored any engine whose name it did not recognise as inline.
  14 rows now carry the layout two documents print: the Norton V4SV and both
  VMAXs as V4s; the TL1000R, V-Strom 650, both V-Strom 1050s, RSV Mille,
  Tuono 1000 R, MT-01, Tesi 1D, CFMoto 1250TR-G and Benda Chinchilla 500 as
  V-twins; the NS400R as a V3 (`scripts/engine_layouts.json`).
- The reseed now writes the layout to `bike_models`, which parts fitment
  reads; before, a corrected layout reached only the config blob.
- 13 engine-part fits written for inline engines drop (Hinson's I4 clutch
  cover on the three V4s, six litre-I4 parts on the VMAX 1200, NOS's I2/I3 kit
  on the V-Strom 650, three Dynojet twin parts on the Chinchilla). Arrow's
  V-Strom 650 and Akrapovic's V-Strom 1050 slip-ons now name the V-twin and
  keep fitting.
- `scripts/check_engine_layouts.py` (`make engine-layouts`, CI) checks each
  layout against its documents, its model name and its same-engine rows.
  The RC30, three 250 two-strokes, the RG500 and eight BMW boxers are held in
  its baseline: correcting them drops chassis parts whose rules use the
  layout as a stand-in for a kind of bike, or needs a `flat_2` / `square_4`
  value. No simulated time moves (`reports/engine_layouts_2026_12.md`).

### Data — second tests for one-test bikes; the Duke 250 on its own generation (2026-12-16)
- Three Sport Rider passes become second tests: the 2014 Z1000 (7/14), the
  2012 RC8 R (9/12) and the 2007 1098S (9/07, scoring the 1098), each
  simulated at the test bike's dyno power and, where the printed weight
  holds a full tank, its scale weight. Their dyno rows had been missed
  under other spellings.
- The Duke 250's only test was Otomotif's 2016 run of the first-generation
  bike, filed as 2017. It is now filed under 2016 (unscored), and the
  2017-2023 bike is scored on Otomotif's 2017 test of the New Duke 250
  (16.1 s at 128.7 km/h, 25.6 hp on its Dynojet): +0.35 s to +0.06 s.
- Headline 0.2196 to 0.2183 s over 283, bias −0.0394 to −0.0414 s;
  entry 200-300 0.197 to 0.172 s, litre sport 600-1000 0.175 to 0.173 s,
  sport twins 0.172 to 0.175 s. Noise-floor pairs 137 to 140. The site's
  top-10 table now matches the sweep again (the ZX-10RR and RS 660 had
  entered it in earlier sweeps). `reports/second_tests_2026_12_16.md`.

### Changed — Daytona's 150 cc exhaust row fits the Yamahas Daytona lists (2026-12-16)
- The "TPS Full System SE Asia 150" row fitted every four-stroke up to 165 cc
  on a 428 chain (55 bikes, 0.40-0.57 s each). Daytona sells no "TPS"
  exhaust (its TPS is a throttle sensor); Daytona Indonesia's GP Taper
  exhausts are listed for Indonesian Yamahas. Read twice: the row keeps the
  YZF-R15 V2 and V3 and the Indonesian MT-15, with the Indian MT-15, XSR155,
  Y15ZR and Exciter 150 unverified, and is renamed "GP Taper Exhaust 150".
  Values and class are unchanged.
- 32 bikes are left with no exhaust row and are listed as known gaps.
  `seed_catalogs/maker_lines_daytona.py`, report section 46.

### Fixed — litre-sport ratings at the makers' static kW (2026-12-16)
- 27 rows in and next to the litre-sport class carried a metric figure (PS,
  CV), Kawasaki's ram-air figure or the F4 RC's race-kit figure as hp, or a
  power or torque rpm no source prints. Each now carries the maker's static
  kW x 1.341 and the printed rpm and torque, read in two sources; 16 are
  registered in `scripts/maker_ratings.json`. The simulator adds ram air
  itself.
- The class line moves from 195 to 194 hp
  (`category_profiles.LITRE_SPORT_MIN_HP`, also the litre torque-curve shape
  in `defaults.py`): the Hayabusa 2008 is 194.4 hp at 145 kW, and no bike
  changes class or curve shape. Reference times are bit-identical.
- The ZX-14R 2012 at 147.2 kW no longer accepts the 2006-2011 library curve
  (a 198 whp estimate reached through the ±3-year fallback) and takes the
  synthetic curve.
- The rating gate's 4T-4cyl band is now active (21 documented fours); four
  unread rows from other classes are in its baseline with that reason.
- Headline 0.2196 s over 283 unchanged, bias −0.0399 to −0.0394 s; litre
  sport 195+ 0.2280 to 0.2281 s, bias −0.1125 to −0.1058 s. Most of the
  class's tests carry the test bike's dyno power, so the ratings move only
  curve shape there. `reports/litre195_audit_2026_12.md`.

### Changed — Yoshimura's big-four full systems fit the bikes Yoshimura lists (2026-12-16)
- The "1200cc Alpha Full Ti" row fitted every inline four of 1,150-1,350 cc
  (12 bikes); Yoshimura's Alpha T Works system is sold for litre bikes, not
  these. Read twice: Yoshimura sells a full system for every Hayabusa
  generation (the Hayabusa row's, so they leave this row) and for the
  ZRX1200R, slip-ons only for the FJR1300, Bandit 1250, B-King and ZX-12R,
  and nothing for the K1300S, V4SV or VMAX 1200. The row keeps the ZRX1200R;
  the Hayabusa row keeps all four Hayabusas (25th Anniversary unverified).
  Both are renamed for their lines; values and class lists are unchanged; a
  removed fit gave 0.105-0.265 s.
- Seven bikes now keep only SuperTrapp's universal.
  `seed_catalogs/maker_lines_big_fours.py`, report section 45.

### Docs — Triumph and BMW boxers at measured wheel power; no change (2026-12-16)
- At measured power, Triumph's magazine strip rows (test bike's own weight,
  dyno and venue) are unbiased (+0.005 s over 7). The quick residual sits
  only on inSella's road tests, after 100 km/h, and mostly on the
  Bonneville T100 2017. Weight, launch, rev limit, drag, shift and curve
  shape were checked; none has a document that closes it, so nothing is
  applied (reports/wheel_power_survey_2026_12.md, section 8).

### Docs — measured wheel power against the sim's, by group; no catalog change (2026-12-16)
- Every published wheel dyno that maps to a catalog bike (239 readings of
  157 bikes, plus 17 Cycle World web dyno tests read twice) compared with
  the sim's wheel power. No size, layout or drive group is off. Small
  singles get the same loss as other chain bikes.
- Triumph (+3.7 %) and BMW's boxers (+7.3 %) read above the sim and hold
  leave-one-bike-out, but the factor makes their quarter mile worse
  (Triumph 0.209 → 0.246 s). Benelli (−7.7 %) and CFMoto (−4.1 %) rest on
  inSella alone. Every group factor was rejected on held-out error.
- Two agreeing dynos are not adopted as a row condition: at 2, 3 and 5 %
  the rows the rule rejects improve as much as the rows it accepts, and the
  result turns on each source's level (inSella reads 4 % above Cycle World),
  not on agreement (reports/wheel_power_survey_2026_12.md).

### Changed — the generic sport slip-ons fit the bikes their makers list (2026-12-16)
- Three slip-on rows (Akrapovič, Two Brothers, LeoVince) fitted every sport
  or naked inline four of 600-1050 cc, 87 bikes. Each now fits the bikes its
  maker or a dealer lists a slip-on for, read twice: Akrapovič 57, Two
  Brothers 18, LeoVince 22. Four kept fits are marked unverified. Bikes
  whose Two Brothers or LeoVince slip-on is already a litre or 600 cc
  maker-line row leave the generic row (50 fits). All three are renamed for
  the kind ("M-1" and "Slip-On Sport" are not maker names). Values and
  class lists are unchanged; a removed fit gave 0.003-0.072 s.
- Fifteen bikes (the 650 cc Hondas but the CBR650R, older fours, MV Agusta
  F4s, Tesi H2, Benelli and QJ) now keep only SuperTrapp's universal.
  Section 42's note on LeoVince's CB650R LV Pro is corrected (a full
  system). `seed_catalogs/maker_lines_slipons.py`, report section 44.

### Fixed — the V-Strom 1050 split at its 2023 gearbox (2026-12-16)
- The 2020-2026 row is now 2020-2022 and 2023-2026. Suzuki changed 1st and
  6th gear and the final drive (17/41 to 17/45) for 2023; each row carries
  its own set from MCNews' new-vs-previous table, read in two sources
  (`motoquant/scraper/sourced_gearing.py`). The old row carried a set that
  matches neither.
- Both are rated 79 kW (105.9 hp; the row carried 107 PS). The 2023 bike
  is at Suzuki's 242 kg kerb; the 2020-2022 row keeps 247 kg.
- inSella's 2023 SE test is the 2023-2026 row's bound test; FastestLaps'
  aggregator row (weight 0.5) now scores the 2020-2022 row. Catalog 540
  bikes, 313 benchmark rows.
- The two sourced gearboxes move the big-twin band median primary
  (`importer._SOURCED_PRIMARY_BANDS`, 800 cc and up) from 1.77 to 1.7878;
  twelve bikes with no gearing document use it, and the four scored ones run
  0.002-0.006 s slower. The reference times do not move.
- Headline 0.2198 → 0.2196 s, 282 → 283 scored bikes; adventure 0.2681 →
  0.2623 s (reports/adventure_audit_2026_12.md, section 6).

### Docs — the Benelli 500 twins and Royal Enfield 452 singles checked; no catalog change (2026-12-16)
- The two engine pairs that miss together on inSella (Benelli 500 twins
  quick, RE 452 singles slow) checked against maker and test documents.
  Ratings, kerb weights and the RE gearing match the makers; the Benelli
  gearing has no reachable document, and changing it by 10 % moves 400 m by
  0.13 s at most. Launch rpm moves 0.10 s at most.
- The synthetic curve is too weak below about 3,000 rpm (Autocar India's
  roll-ons on the Guerrilla 450), but a standing start never runs there:
  no scored time moves.
- Each test bike's wheel power explains the direction of its error: the RE
  singles make 6-10 % more than the sim gives them (Cycle World's Himalayan
  450 dyno agrees with inSella's), the Benelli twins 6-7 % less. It is not
  applied: inSella's dyno stays out of row conditions and Cycle World timed
  no run. Autocar India's 0-100 km/h runs sit between the sim and inSella.
  `reports/launch_limits_2026_12.md` section 6.

### Fixed — adventure ratings, the S 1000 XR's weight and the X-ADV's gearbox (2026-12-16)
- Nine adventure rows carried the maker's PS or CV figure as hp (X-ADV,
  S 1000 XR, DesertX, Multistrada V4, F 850 GS, R 1300 GS, V-Strom 800DE,
  V85 TT, R 1200 GS 2013). Each now carries kW × 1.341, read twice.
- The S 1000 XR's 226 kg is BMW's full-tank figure; it was filed as dry, so
  the bike ran 17 kg heavy. It now carries 226 kg as its kerb weight
  (`scripts/published_kerb_weights.json`, 137 rows).
- The X-ADV runs on the gearbox in Honda's 2021 factbook (primary 1.921,
  2.666 ... 0.815, final 38/17) instead of an unsourced NC750X set that hit
  the limiter at 154 km/h.
- The sport-radial grip gate for cruisers and adventure bikes is 162 hp
  instead of 165: it was drawn when the S 1000 XR carried its 165 PS as hp.
  No bike changes side; the reference times do not move.
- The mod classes' large-bike bound follows the V85 TT to 79.1 hp
  (`parts/power_bands.LARGE_MIN_HP`). The Tuareg 660 (59 kW since the
  rating check) is at the bound and back in the large band, as at 80.
- Headline 0.2198 s over 282, unchanged; adventure 0.2676 → 0.2681 s (the
  X-ADV on its real gearbox is the one worse row; it now reaches 198 km/h
  against inSella's 165, which points at its uncited drag figure)
  (reports/adventure_audit_2026_12.md).

### Docs — which limit binds at the launch; adventure grip by tyre type not supported (2026-12-16)
- Every scored adventure bike labelled by what holds its drive force to
  100 km/h. Thirteen are grip-bound on the class default (1.15), four
  wheelie-bound and seven engine-bound. The slow Ténéré 700 and Tuareg 660
  are grip-bound, but so are the quick F850GS, X-ADV and DesertX: the
  group's bias is -0.015 s and its spread 0.29 s. No tyre grip value is
  sourced, and one common grip value loses held out. Nothing changed.
- In mid twins 500-700 and singles 300-500, the two classes furthest from
  their noise floor, engine-bound bikes carry 61 % and 68 % of the error.
  For them the launch limits are worth 0.01-0.03 s. Leads: the Benelli 500
  twins (quick) and the Royal Enfield 452 singles (slow) on inSella.
  `reports/launch_limits_2026_12.md`.

### Fixed — the plain 848 and a duplicate 390 Duke (2026-12-16)
- The entry named "848 EVO" (2008-2013) was the plain 848 beside the real
  848 EVO (2011-2013), with the EVO's rating. It is now "848", 2008-2010,
  on Ducati's 98.5 kW (132.1 hp) at 10,000 rpm and 96 Nm at 8,250; its
  database row is renamed in place (same id) by
  `scripts/patch_2026_12_16_duplicate_rows.py`, which runs before the
  reseed. The 848 EVO takes Ducati's 98 Nm at 9,750 rpm and 103 kW
  (138.1 hp). Sport Rider's 7/08 test is now the 848's own test, so each
  bike is scored on its own machine.
- KTM "390 Duke" (2023-2024) was the 373 cc Duke 390 entered twice, with
  46 hp no KTM figure prints; no test scored on it. Removed, with its
  copies of the Duke 390's gearbox and kerb weight. Without the duplicate
  gearbox the median primary of documented 300-500 cc singles goes from
  2.6061 to 2.5865 (14 undocumented singles). Catalog 540 -> 539 bikes;
  Sport Rider's 7/08 row now counts as a benchmark (311 -> 312).
- The rating check's four overlapping-row findings are gone (47 open).
  Accuracy 0.2194 -> 0.2198 s over 282, sport twins 0.1699 -> 0.1720
  (recorded with the reason). Reference times unchanged.
  `reports/engine_ratings_2026_12.md`, section 10.
- Ténéré 700 and Tuareg 660 (+0.46 / +0.41 s on inSella): rating, kerb,
  gearing and rev limit match the makers' documents, and a higher rev
  limit is worth at most 0.08 s. The time is lost before 100 km/h, where
  both bikes are traction-limited on the adventure grip default (1.15).
  Nothing changed: a higher grip would push the class's quick bikes
  further out, and no document gives the tyres' grip. Section 11.

### Changed — litre maker-line exhausts fit the bikes their makers list (2026-12-16)
- Seven exhaust rows that stood for a maker's line of litre parts
  (Yoshimura, M4, Two Brothers and Akrapovič full systems; Arrow, Two
  Brothers and LeoVince slip-ons) fitted every sport inline four of
  990-1050 cc, 42 bikes. Each now fits the bikes its maker or a dealer lists
  the kind for, read twice: Yoshimura 11, M4 7, Two Brothers 6 (full) and
  25 (slip-on), Akrapovič 24, Arrow 25, LeoVince 23. Eleven kept fits are
  marked unverified. All seven are renamed for the kind. Values and class
  lists are unchanged. A removed full system gave 0.017-0.108 s, a removed
  slip-on 0.004-0.017 s.
- The FZR1000, Ninja H2 SX, Tesi H2, Ninja 1000SX and three MV Agustas now
  have no full-system row. `seed_catalogs/maker_lines_litre.py`, report
  section 43.

### Changed — 600 cc maker-line exhausts fit the bikes their makers list (2026-12-16)
- Five exhaust rows that stand for a maker's line of 600 cc parts
  (Yoshimura and Two Brothers full systems, Akrapovič Racing and Evolution
  full systems, LeoVince slip-ons) fitted every sport inline four of
  550-750 or 550-650 cc. Each now fits the bikes the maker or a dealer
  lists that kind of part for, read twice and cited
  (`seed_catalogs/maker_lines.py`, `scripts/patch_2026_12_16_maker_lines.py`).
  They keep 59 of 92 fits; two kept fits are marked unverified.
- Yoshimura, Two Brothers and LeoVince rows are renamed for the product
  lines they stand for. No value or class list changes. Mod audit
  section 42 (`reports/mod_audit_2026_12.md`).

### Added — catalog rating check: power, torque and rpm agree (2026-12-16)
- New CI gate `scripts/check_engine_ratings.py` (`make engine-ratings`,
  about 2 s). For every catalog row, the torque at the power peak
  (P / omega) must not exceed peak torque, the power at the torque peak must
  not exceed peak power (1 % rounding slack), and the power peak must sit
  above the torque peak. Rows sharing one engine and one rating must print
  the same rpm, and overlapping rows of one model must not disagree.
- `scripts/maker_ratings.json` holds 30 rows read against maker documents
  (unit, both rpm, URL, quote; a blind second reader agreed on all 22 new
  ones). A row that drifts from its document fails. The plausible range of
  torque at the power peak comes from these rows, not by hand: at least
  0.821 of peak torque for singles and 0.771 for twins.
- 15 rows now carry their maker's figures: the 959 Panigale, Ninja ZX-4RR
  and ZX-4R, SR400, CBR 250R, Apache RTR 200 4V, 1290 Super Duke R, RS 660,
  Tuareg 660, Ténéré 700, 502C, Vulcan S, Scram 411, Guerrilla 450 and
  Vitpilen 701. Most had PS or kW stored as hp, or a torque peak no
  document prints; the SR400 had 20 hp at 5,500 rpm and 33 Nm at 4,000,
  where Yamaha prints 17.1 kW at 6,500 and 27.4 Nm at 3,000. At 79.1 hp
  the Tuareg 660 moves to the universal slip-on rows' middle power band.
- 51 findings stay open in `tests/data/engine_ratings_baseline.json`, each
  with its reason (mostly same-engine pairs at different rpm, and the
  duplicate 390 Duke and 848 rows, resolved separately).
- Accuracy 0.2185 -> 0.2194 s over 282 (recorded as a regression with its
  reason). Small fours 0.128 -> 0.232 s is the ZX-4RR: the sim launches at
  the torque peak, which Kawasaki's figure moves from 11,000 to 13,000 rpm.
  That is a physics lead, left untuned. Mid twins 500-700 0.386 -> 0.390,
  singles 300-500 0.345 -> 0.348, entry 200-300 0.205 -> 0.197. Top speed
  MAE 9.5 -> 9.4 km/h. Reference times unchanged. Stock leaderboard and
  surrogate (v2.62) regenerated. Write-up:
  `reports/engine_ratings_2026_12.md`.

### Removed — five generic exhaust rows with no maker's product; real slip-ons for three small twins (2026-12-16)
- Removed: Asheville's "Race Slip-On 1000cc" and MivaCorp's "Full System
  600cc" (no such makers), the "Yosh" R-77 600 slip-on (an unbranded ₹2,800
  replica can), Austin's "Racing 250cc Slip-On" (Austin lists one of its 42
  bikes) and FMF's "Powercore 300cc Full" (FMF sells no full system for any
  of its 30 road singles). They gave up to 0.39 s on the quarter mile.
- The Ninja 300, Versys-X 300 and GT250R had only Austin's row. Each now has
  the slip-on listed for it by name: LeoVince LV-10 15205BU, Yoshimura R-77
  14360BJ520 (with its printed 4 lb saving) and Two Brothers M-2
  005-2160405V-S, each with the small-bike exhaust class gain.
- The July scrape patch's INR reprice skips removed rows, as its USD
  reprice does. Parts 510 → 508.
- Mod audit section 41 (`reports/mod_audit_2026_12.md`). The stock
  reference times do not move.
### Added — each class's noise floor with a source-period term (2026-12-15)
- `make accuracy` gives each class a second floor and gap
  (`floor_term_s`, `gap_term_s`) that also allows for the source and era a
  test comes from (`accuracy_tracker.source_period_term`). The offsets come
  only from the differences between one bike's tests in different
  source-periods, never from how the simulator scores a source. A period
  needs four shared bikes, and keeps a term only if that holds with each
  bike left out in turn. Three do: Cycle World to 2016 (+0.10 s), Sport
  Rider from 2015 (−0.26 s) and inSella (−0.19 s). The pass noise net of
  them is 0.1748 s (0.1795 s without).
- Floors move by −0.004 to +0.025 s, and none is above its class's error.
  Adventure keeps the largest big-bike gap both ways (+0.130 s, +0.122 s
  with the term). The simulation and the headline are unchanged
  (reports/noise_floor_2026_12.md, section 11).

### Fixed — SC-Project's MV Agusta and Africa Twin rows fit and weigh what SC-Project lists (2026-12-15)
- The "SC1-R Carbon — F3 800 / Brutale 800" row is SC-Project's SC1-R
  carbon M08B-91C, which SC-Project lists for the F3 800 (2017-2024) only.
  It no longer fits the two Dragsters, which keep SC-Project's CR-T. It
  carries the printed weight change, -3.1 kg (it had -2.5, unsourced).
- The generic "Slip-On Africa Twin" is SC-Project's Rally Raid titanium
  (H36A-101T / H49A-101T). It takes the printed change of -2.7 kg; it had
  none.
- Fits kept without the maker's list naming the bike are now marked in
  the data: `specifications["fit_check"]` lists the checked and unverified
  bikes (`seed_catalogs/fit_checks.py`). The F3 RR (SC1-R) and the Dragster
  800 RR (CR-T) are unverified.
- Mod audit section 40 (`reports/mod_audit_2026_12.md`). The stock
  reference times do not move.

### Docs — an ET-versus-trap reviewer cannot separate the quick sessions (2026-12-15)
- `reports/quick_classes_split_2026_12.md` section 6 tests a reviewer that
  would hold rows slow for their trap speed. Tests at the same trap scatter
  by 0.166 s. Sport Rider 2015-16 and Cycle World 2017-22 stand out as
  groups (median +0.42 s and +0.27 s), but not row by row: a cut that
  flags half their rows flags Dragy runs at the same rate. Only Sport
  Rider's 9/15 issue stands out as a whole session. No reviewer was built
  and nothing is held.

### Fixed — KTM 373 cc single rated at KTM's rpm (2026-12-15)
- The Duke 390 (2017-2023), RC 390 (2022-2024), Svartpilen 401 and Vitpilen
  401 carried peak power at 8,000 rpm and peak torque at 6,500 rpm, which
  no KTM figure prints, and 43.5 hp, the 44 PS read as hp. They now carry
  KTM's launch rating: 32 kW (42.9 hp) at 9,000 rpm and 37 Nm at 7,000 rpm.
  The RC 390 carries 43.4 hp, because its source prints 44 PS only. Each
  source was re-read blind.
- Headline 0.2193 → 0.2185 s over 282 runs. Singles 300–500 cc go from
  0.355 to 0.345 s. The RC 390 moves from 0.66 to 0.61 s slow and the
  Duke 390 from 0.18 to 0.05 s quick. Top speed: mean error 9.7 → 9.5 km/h.
- The catalog is reseeded for these four rows. The regression snapshot,
  stock leaderboard and surrogate (v2.61) are regenerated. The reference
  times are bit-identical.
- Write-up: `reports/ktm_373_ratings_2026_12.md`.

### Fixed — generic exhausts give each bike its measured class gain, not flat horsepower (2026-12-15)
- Four generic exhaust rows gave every fitted bike the same +1.5 to +2.5 hp,
  which was up to +12.5 % on the smallest. Austin's "300cc+" slip-on and
  Arrow's "Indian 400cc" full system are not sold, so they are removed.
  FMF's PowerCore 4 (040633) and SuperTrapp's 4 in aluminium silencer
  (412-17500) are real universal slip-ons. They are renamed as those parts,
  with "universal, adapted fit".
- Each of the two is now one row per power band of the bike. The new
  fitment key `power_band` (`motoquant/parts/power_bands.py`) uses the same
  50.4 hp and 80 hp bounds as the measured exhaust classes. A bike sees one
  row: ×1.053 up to 50.4 hp, ×1.007 from 80 hp, and an unsourced ×1.03
  stand-in between.
- `tests/test_generic_power_rows.py` fails when a generic power part writes
  a fixed horsepower, or gives any bike it fits more than the measured class
  for that bike.
- Parts 510. Mod audit section 39 (`reports/mod_audit_2026_12.md`). The
  stock reference times do not move.

### Docs — the two quick magazine sessions checked; VMAX 1700 drag area labelled unverified (2026-12-15)
- `reports/quick_classes_split_2026_12.md` section 6 checks the two sets of
  magazine tests that make litre sport bikes look quick: Cycle World
  2017-22 and Sport Rider 2015-16. Both run under the conditions their
  sources state, and no correction is applied twice or missed. The gap to
  the magazine opens before 60 mph (Cycle World's 2018 H2 SX splits). Each
  magazine has its own slower sessions at the same trap speed: Sport
  Rider's 2015 Ninja 300 ran 0.7 to 0.9 s slower than its 2013 tests of
  the same bike, and Cycle World's 2019-22 superbikes ran 0.5 to 0.6 s
  slower than its 2015 YZF-R1. No document says how those sessions were
  run, so nothing is applied. They are reported per source.
- The VMAX 1700's drag figure cited "Yamaha press kit + MCN tunnel", and
  neither could be traced. The catalog now labels it unverified and keeps
  the value. No simulated time moves.

### Fixed — benchmark rows scored on another bike's test (2026-12-15)
- Rows that score a bike on a sibling's test now have to name the timed
  machine, and it must have the same engine (displacement within 1 %), the
  same tune (rated power within 5 %) and the time as measured.
  `scripts/check_benchmark_market.py` checks this as a new `platform` rule,
  and a `year` rule flags a row whose label names no year near its catalog
  row's. Two year findings are accepted in the baseline with reasons.
- Removed: Tuono 660 Factory (scored on the 95 hp Tuono 660), RC 390 Gen 3
  (on the 43.5 hp RC 390), Multistrada V4 RS (on the 1158 cc V4) and 890 SMT
  (on the 890 Duke's time moved by hand). The Street Triple 765 R's
  hand-moved time is labelled DERIVED and the F3 RR's FastestLaps quote
  unverified.
- inSella's tests of the Multistrada V4 S 2021 (11.1 s, sim 0.41 s quick)
  and the V-Strom 650 XT 2015 (13.0 s, 0.12 s slow) are added as second
  tests. No two-stroke test with readable figures was found.
- Headline 0.2193 s over 286 → 0.2193 s over 282 (coverage cut on purpose),
  bias −0.040 s. Adventure 0.273 → 0.268 s, mid twin 500–700
  0.398 → 0.386 s. Data only: the reference times do not move.
- Write-up: `reports/platform_rows_2026_12.md`.

### Fixed — six Cycle World tests use the test bike's printed dyno power (2026-12-15)
- These six rows' panels print a dyno figure, but their weight cannot be
  used: a dry weight with no fuel capacity, or an unlabelled line. The rows
  had dropped the power along with the weight. They now carry the dyno
  figure alone, as Sport Rider rows with an unusable weight already do. The
  rows are the Hayabusa 2008, Z1000 2014, R nineT 2014, CBR954RR 2002,
  ZRX1200R 2001 and Rocket 3 R 2020. Both reads are in
  `scripts/cycle_world_tests.json`.
- The trap error on these six falls from 2.8 to 1.3 km/h. Headline
  0.2197 → 0.2193 s over 286 runs. Cruiser 1,300 cc+ goes 0.220 → 0.209 s,
  big-bore road 0.179 → 0.175 s and sport twins 0.169 → 0.168 s. Data only:
  the reference times do not move.
- `reports/quick_classes_split_2026_12.md` splits the three quick classes'
  error into launch and trap. The trap is right in litre sport 195 hp+, and
  its quickness is Cycle World's 2017-22 and Sport Rider's 2015-16 sessions.
  It also holds for bikes without launch or wheelie control, so rider aids
  are not the cause. Adventure has no class-wide lever. The VMAX 1700's
  drag area cites a source that could not be found (lead).

### Fixed — two catalog bikes carried a later year's rating; market and tune gate (2026-12-15)
- Every scored test was checked against the market and model year of the
  catalog row it is scored on (reports/market_mismatch_2026_12.md). Two rows
  carried a later year's rating and are now split by rating, on maker
  documents read twice:
  - Bonneville T100: 2017-2020 at Triumph's 55 PS @ 5,900 rpm and 80 Nm @
    3,230 (the 2018 inSella test bike's dyno run peaks at 6,000 rpm), and
    2021-2026 at Triumph's Euro 5 65 PS @ 7,400 rpm, 228 kg wet. The
    2017-2026 entry had carried the 2021 rating. Its test went from 1.02 s
    to 0.65 s quick.
  - CB650F: 2014-2016 at Honda Europe's 64 kW and 63 Nm, and 2017-2018 at
    66 kW and 64 Nm (Honda Austria 2017 brochure). The entry had carried
    67 kW, a figure no Honda document prints. Otomotif's 2015 test went from
    0.66 s to 0.55 s quick.
- `scripts/patch_2026_12_15_market_splits.py` narrows the two database rows
  (ids kept) and imports the later bikes. It runs first in `RESEED_CHAIN`,
  before `reseed_configs_from_specs`, which binds a row to the spec with the
  widest year overlap. Catalog 538 to 540 bikes.
- New gate `scripts/check_benchmark_market.py` (CI, `make
  benchmark-market`). It flags a test from another market than the catalog
  row is named or stated for, a test scored beside its own market's row of
  the model, and a test whose own dyno run is off the row's rating in both
  peak rpm (over 15 %) and power. Accepted findings say why in
  `tests/data/benchmark_market_baseline.json` (4 now). It would have flagged
  the old T100 row, and the Indian MT-15 V2 on the Indonesian tests before
  PR 285.
- Headline 0.2217 to 0.2197 s over 286 runs, bias −0.041 to −0.039 s;
  600-1000 cc 0.176 to 0.174 s, sport twins 0.177 to 0.169 s. Surrogate
  v2.60. Reference times bit-identical.

### Fixed — the clutch basket counts through the primary ratio (2026-12-15)
- The clutch basket turns at crank speed divided by the primary ratio, but
  the sim added its inertia at crank speed: in the locked effective mass, in
  the engine body that spins while the launch clutch slips, and in the value
  handed to the Rust core. It now counts as I_b / primary²
  (`BikeConfig.basket_inertia_at_crank`). On an MT-15 that is 14 kg less
  equivalent mass in first gear (75.6 to 61.2 kg).
- Clutches bolted to the crankshaft keep I_b (`clutch.basket_on_crankshaft`).
  These are the single-disc dry clutches of the BMW air/oil boxers (R nineT,
  R 12 nineT, R 18) and the Moto Guzzi V85 TT; sources are in
  `importer._clutch_on_crankshaft`. The DB is reseeded for the new field.
- 530 of 535 bikes run quicker: median 0.048 s, at most 0.10 s, largest
  below 500 cc. Headline 0.2196 to 0.2217 s, bias +0.005 to −0.041 s over 286
  runs. Without the road-logger sources (inSella, Otomotif, GridOto,
  OtoRider), which run slower than the sim past 100 m, the error is 0.1954 to
  0.1936 s and the bias +0.041 to +0.001 s. Recorded as an allowed
  regression.
- `LAUNCH_WHEELIE_CONTROL` was re-scanned on two held-out folds, with and
  without the logger sources, and stays 0.80. The old crank-speed basket had
  put its minimum at 0.81.
- Reference bikes re-pinned: K5 10.0941 to 10.0798 s, R1 10.1380 to 10.1155 s,
  Hayabusa 10.1133 to 10.0834 s. Rust is unchanged; the parity fixtures were
  regenerated. Surrogate v2.59.
- Write-up: `reports/clutch_basket_inertia_2026_12.md`, which also covers the
  inertia defaults against the few published values and the leads.

### Fixed — the KOSO "SE Asia 150" cone filter row is removed (2026-12-15)
- The row named a KOSO cone filter that KOSO does not sell. Its +0.8 hp was
  unsourced, and it fit 58 bikes up to 165 cc, most of them injected, giving
  each 0.26 to 0.87 s.
- KOSO's one universal pod is a 35 mm scooter pod for 12-21 mm carbs. Under
  the universal-part rule that is no fit for these bikes, so the row is
  removed.
- The parts count on the site and in the docs now says 509.
- No stock time moves (`reports/mod_audit_2026_12.md` section 38).

### Fixed — the last two-stroke chamber rows: Tyga's 250 sets, no NS400R chamber (2026-12-15)
- The Arrow row named one chamber set for the RS250, RGV250 and NSR250.
  Arrow sells only silencers for them. Tyga's own shop sells a GP-style
  chamber set for each bike, so:
  - the row is now Tyga's RS250 set (EXCS-0008);
  - the RGV250 VJ22 (EXCS-0010) and NSR250 MC21 (EXCS-0006A) sets are rows
    of their own;
  - all three keep the Arrow row's unsourced figures, inside the measured
    chamber bound.
- The Tyga NS400R chamber row is removed. Tyga sells only silencers for that
  bike, and no maker's chamber was found.
- The parts count on the site and in the docs now says 510.
- No stock time moves (`reports/mod_audit_2026_12.md` section 37).

### Fixed — two-stroke carburettor rows: universal carbs named as such (2026-12-15)
- Four rows named a carburettor "for" one bike that its maker sells only as
  a universal carb.
- Two are removed, because no bike they fit could take them:
  - the Keihin PWK 38 "KTM 300 EXC" row, since the catalog KTMs are
    injected or already carry a 38 mm flat-slide;
  - the Mikuni VM34 "twin carbs" for the RD500, a four-carb V4 on 26 mm
    Mikunis.
- Two stay, renamed as the universal carb, marked "universal, adapted fit"
  and fitting one bike each:
  - the Keihin PWK 28 on the RS125;
  - the Mikuni TMX 38 on the CR500R.
- The parts count on the site and in the docs now says 509.
- No stock time moves (`reports/mod_audit_2026_12.md` section 36).

### Added — the Indonesian/Malaysian MT-15 as its own catalog bike (2026-12-15)
- Both measured MT-15 tests (Otomotif 2021, 17.30 s @ 114.3 km/h; OtoRider
  2019, held as an outlier) are of the Indonesian bike, but they were scored
  on the Indian MT-15 V1/V2 rows: 141 kg, 18.1 hp and the Indian bike's
  dyno curve. The new `MT-15 (Indonesia)` row (2019-2024) carries Yamaha's
  own figures, each read twice from the maker's documents:
  - 14.2 kW (19.0 hp) at 10,000 rpm and 14.7 Nm at 8,500 rpm (Yamaha
    Indonesia's launch figures);
  - curb 133 kg, the six-speed box, tyres, wheelbase and bore x stroke from
    the Malaysian MTN155 owner's manual (BHM-F8199-30, June 2020), whose
    high-r/min zone starts at 11,500 rpm;
  - 14/52 sprockets from the Malaysian MTN155 parts catalogue (June 2020);
    the 3.042 primary is the R15's (same engine, Malaysian R15 manual).
- The two tests now bind the new row; the Indian MT-15 V1 and V2 are unscored.
- MT-15 +0.996 s (Indian row) to +0.296 s; entry 150-200 0.381 to 0.297 s;
  headline 0.2226 to 0.2196 s over 286 runs (on top of the 689 cc red
  zones). The rest of the MT-15's error
  is in the first 100 m: the sim reaches 100 m 0.37 s late at the printed
  speed, then holds pace (`reports/entry_150_200_diagnosis_2026_12.md`
  section 7).
### Fixed — two-stroke ignition and reed rows name what the maker sells (2026-12-15)
- Five two-stroke rows named a product their maker sells under another
  name. Each now names that product, read twice:
  - Zeeltronic PDCI-12 for the RS125;
  - Zeeltronic PCDI-10VT for the KR-1S;
  - Zeeltronic PCDI-24VT for the RD500LC;
  - Vape 71 05 799 00 ignition and charging system for the RD350 and RD400;
  - Boyesen Power Reeds 757 for the RD350 and RD400.
- Each keeps the factors it shipped with, still marked unsourced.
- The Zeeltronic RD500 unit no longer fits the RZV500R or the TZR250,
  because its page names neither.
- No stock time moves (`reports/mod_audit_2026_12.md` section 35).

### Fixed — red zones of the 689 cc Yamaha twins from their own manuals (2026-12-15)
- The YZF-R7, XSR700 and Tracer 7 rev to the 10,000 rpm red zone their own
  owner's manuals print, and the Ténéré 700 World Raid to its manual's
  9,400 (the 500-700 cc factor had given 9,450 to 9,720). The Ténéré 700
  entry cited the World Raid's manual; it now cites the standard bike's.
  The 2019 Ténéré 700 manual prints 10,000, so the figure changed after the
  first year; the entry follows the 2022-2023 bikes it is scored on, and
  the 2025 MT-07 (manual unreadable) is held rather than given a sibling's
  figure.
- These entries name the MT-07 or Ténéré 700 entry as `sibling_of`, so the
  500-700 cc class median counts the engine once (new guard test). The
  x1.08 factor is unchanged, checked again on 20 held-out bikes.
- Headline 0.2229 -> 0.2226 s over 286 runs (bias +0.0078 s); sport
  twins 0.175 -> 0.173 s; XSR700 on its MotoStatz test within 0.01 s, R7
  0.40 s slow. Surrogate v2.57. See
  `reports/rev_limits_big_bikes_2026_12.md` section 9.

### Fixed — the XSR155's gearbox and red zone from Yamaha's owner's manual (2026-12-15)
- Yamaha's 2019 owner's manual for the XSR155 (B1V-F8199-E0, Thailand) prints the
  R15 V3 gearbox and a red zone from 11,000 rpm. The catalog row carried a
  gearbox no document prints (1.429 / 1.160 / 0.963 for 3rd to 5th) and the
  10,500 rpm limiter GridOto's test names; a limiter below the maker's own
  red zone cannot both be right, so the maker's figure is used and GridOto's
  is kept in the entry's note. The 14/42 sprockets are still unverified.
- XSR155 +0.136 s to +0.068 s; entry 150-200 0.390 to 0.381 s; headline
  0.2232 to 0.2229 s (286 runs, on top of the rev limits from 700 cc).
- `reports/entry_150_200_diagnosis_2026_12.md` sets out what the class's
  residual points at: power is not overstated (the XSR155 sims above its
  sibling's dyno), the gap sits in the first 100 m at matched speed on the
  high-revving 150s but not on the bigger bikes from the same sources (so
  not a timing offset), and the MT-15 V2's +1.0 s is an Indian row scored
  on an Indonesian test.

### Fixed — two-stroke chamber rows name the maker who sells them (2026-12-15)
- Eight chamber rows named a product that two searches could not find. Each
  named maker's own site was then read.
- Higgspeed's H2 750 chambers are real, so that row stays.
- Six rows now name the chamber a maker sells for the bike, read twice:
  - JL Exhausts CY180GP for the RD500LC;
  - Tyga EXCS-0050 for the RX-Z 135;
  - Giannelli PACK00938 for the RS125;
  - Jollymoto JK0950SS for the KR-1S;
  - Jollymoto JS0600SS for the RG500;
  - Delkevic PR2809 for the GT750.
- Each fits only the bikes its page names and keeps the figures it shipped
  with, still marked unsourced.
- The Yezdi 250 chamber row is removed: no maker sells one.
- The RZV500R, RX100, RX135 and Yezdi 250 Classic now have no exhaust row,
  because no maker's page lists one.
- The parts count on the site and in the docs now says 511.
- No stock time moves (`reports/mod_audit_2026_12.md` section 34).

### Fixed — rev limits from 700 cc, and the big-cruiser factor (2026-12-15)
- Twenty bikes from 700 cc gain a printed red zone or a measured limiter in
  `sourced_rev_limits.py`: Yamaha owner's manuals (MT-10, R1 2009 and 2015
  with the R1M, FZ1, FJR1300, MT-01, Super Ténéré), Suzuki's GSX-S1000GT TFT
  manual, and magazine figures for the ZX-10R 2011, S 1000 RR 2015, Panigale
  V4 2018 (two sources), Streetfighter V4, Speed Triple 1050, Buell 1125R,
  Indian Challenger, BMW R 18, Low Rider S 117 and the 2025 Scout Bobber and
  101 Scout. The MT-09 SP, YZF-R9 and MT-09 Y-AMT take their same-engine
  sibling's printed limit as a labelled same-platform entry, checked by a
  new guard test.
- Road and sport bikes from 700 cc sit at a median x1.09 of their rated
  peak-power rpm against the importer's x1.10, so that factor stays.
  Cruisers, tourers and muscle bikes from 1,200 cc sit at x1.16 where the
  importer used x1.22 (1,200-1,400 cc) and x1.30 (from 1,400 cc); they now
  use `BIG_CRUISER_REDLINE_FACTOR` 1.16, checked on 125 held-out bikes. The
  median check in `tests/test_sourced_rev_limits.py` now covers both.
- Headline 0.2238 s -> 0.2232 s over 286 runs (bias +0.0072 -> +0.0084 s);
  cruisers from 1,300 cc 0.221 -> 0.183 s; touring 0.169 -> 0.177 s
  (ALLOW_REGRESSION: the FJR1300's printed 9,000 rpm red zone slows a sim
  that was already slow). Top-speed mean error 9.7 -> 9.6 km/h. Reference
  times unchanged. Surrogate v2.55. See
  `reports/rev_limits_big_bikes_2026_12.md`, which also records that 16
  scored bikes' measured dyno curves end below their redline and hold torque
  flat past it.

### Removed — fifteen two-stroke parts rows that name a product no maker sells (2026-12-15)
- Every row of the two-stroke catalog was searched twice for a real product.
  Fifteen were found from no maker and are removed like the rows of section
  27: reed cages for the RGV250 / NSR250 and RX100, Dynojet kits for the
  RD350 / RD400, RGV250 and RS125, heads for the KTM 300, RD350, CR500R and
  RGV250, ignitions for the RS125, CR500R and RX100, power-valve controllers
  for the RGV250 VJ22 and NSR250 MC21, and an "RD Stuff" jet kit. Each
  carried an unsourced power factor worth 0.03-0.24 s on its bikes.
- Eight expansion-chamber rows with no real product stay for now: removing
  them would leave eleven two-stroke bikes with no exhaust row.
- The parts count on the site and in the docs now says 512.
- No stock time moves (`reports/mod_audit_2026_12.md` section 33).

### Fixed — rev limits printed in the small-bike tests themselves, and a second CBR250RR test (2026-12-15)
- The tests that score the small bikes were read again for a limiter.
  GridOto's XSR155 test (10,500 rpm), Otomotif's 2021 CB150R StreetFire
  test (10,800, the figure the held row lacked) and GridOto's Gixxer SF 250
  test (9,800, also used for the naked Gixxer 250, same engine) go into
  `sourced_rev_limits.py`. Held: Otomotif's Himalayan 411 redline (6,500
  rpm, its rated peak-power rpm) and its 2013 Duke 200 tachometer redline
  (a 2013 bike for an entry that runs into the second generation). The
  Pulsar 200NS row keeps the 2015 limiter article's 10,700 rpm, with the
  2013 comparison's 11,000 in its note. The median of the 15 entries under
  500 cc is x1.144, inside the check's band, so the x1.15 factor stays.
- MotoStatz's Dragy run of the 2017 CBR250RR (14.55 s @ 92 mph) is a second
  test of the 2017-2019 entry; the simulation lands within 0.003 s of it.
- Headline 0.2243 s to 0.2238 s (286 runs): commuters 0.226 to 0.218 s,
  entry 200-300 0.230 to 0.214 s, entry 150-200 0.375 to 0.390 s (the
  XSR155, on its own lower limiter, goes from 0.02 s quick to 0.14 s
  slow). `reports/rev_limits_small_bikes_2026_12.md` section 7.
- The Gixxer 250's 151 km/h top-speed row is removed: it is a speedometer
  figure (GridOto prints the same 151 on the speedometer and 137.6 km/h on
  its GPS). Top speed over 82 rows: 9.7 km/h mean error.

### Fixed — six exhausts carry the weight change their makers print (2026-12-15)
- SC-Project and Two Brothers print the stock silencer's weight next to their
  product's. Six rows now carry that change in place of a catalogued guess
  or none. The two SC-Project Speed Triple 1200 slip-ons save 1.2 and
  0.8 kg, not 4.0 and 3.0. The Brutale 1000 RR CR-T saves 3.6 kg, not 4.0.
  The KTM 1290 Super Adventure and Norden 901 slip-ons, and the Vulcan S
  system, save 2.8, 0.9 and 5.4 kg where they had no mass change.
- A new source mark, `weight_source`, covers a printed mass change alone
  (`seed_catalogs/printed_weights.py`).
- No stock time moves (`reports/mod_audit_2026_12.md` section 32).

### Removed — three SC-Project rows with no real product; two renamed (2026-12-15)
- Every SC-Project row was checked against SC-Project's own shop and dealer
  sites. Three name products SC-Project does not make and are removed like
  the rows of section 27: the SC1-R slip-on for KTM 390 / 250 and Bajaj
  bikes (it took 0.21-0.42 s off 21 bikes' quarter miles), and the "CR-M"
  and "GP" full systems for generic 1000 cc superbikes. Each is tombstoned
  in the seed source and listed in `seed_catalogs/phantom_parts.py`.
- The "CR-M Full" YZF-R1 row is SC-Project's Oval slip-on pair for the
  2009-2014 R1. It now carries the big slip-on gain (0.064 → 0.021 s) and
  no longer fits earlier R1s, for which SC-Project sells nothing. The
  Dragster 800 "CR-T Carbon" row is the titanium CR-T M08D-LT36T.
- The parts count on the site and in the docs now says 527.
- No stock time moves (`reports/mod_audit_2026_12.md` section 31).

### Fixed — Yamaha's 890 cc triple revs to its owner's-manual red zone (2026-12-15)
- The importer gave every 890 cc CP3 bike 11,000 rpm (1.10 x the rated
  10,000). Yamaha's owner's manuals start the red zone at 10,600 rpm on the
  MT-09 (2021), XSR900 (2022) and Tracer 9 GT (2021), and at 10,500 on the
  XSR900 GP (2024). They are in `sourced_rev_limits.py`, each read twice.
  The MT-09 SP, MT-09 Y-AMT and YZF-R9 are held: no manual of their own
  could be read (`reports/rev_limits_2026_12.md`, "Yamaha's 890 cc triple").
- The four bikes run about 0.02 s slower. Headline 0.2244 -> 0.2243 s over
  286 (bias +0.0064 -> +0.0066 s); touring 0.1733 -> 0.1694 s. Reference
  times unchanged. Surrogate v2.53.

### Fixed — rev limits of singles and twins under 700 cc (2026-12-15)
- Without a sourced limit the importer put a four-stroke single's or twin's
  rev limit at x1.30 its rated peak-power rpm (x1.32 from 500 cc). The
  printed and measured limits of these engines sit lower: Otomotif dyno and
  road-test limiters, Yamaha owner's-manual red zones, BMW and Suzuki
  maximum engine speeds and a Rider Magazine redline give medians of x1.15
  under 500 cc and x1.08 from 500 cc. The two factors move to those medians
  (`importer.SMALL_4T_REDLINE_FACTOR`, `MID_TWIN_REDLINE_FACTOR`).
- 12 new entries in `sourced_rev_limits.py` (15 catalog bikes): CBR250RR,
  Ninja RR Mono, YZF-R25, Y15ZR, MT-07, Tenere 700, Duke 250 and 390,
  Pulsar NS200 (2012), G 310 R/GS, SV650/SV650X, INT650 and Continental GT.
  Held, with reasons: YZF-R3 (two Yamaha manuals disagree), Z650 and Ninja
  650 (limiter and redline disagree), MT-25, MT-15 V2, Apache RR 310 and
  CBR 250R. Every figure was read blind a second time.
- New checks: every sourced limit must reach the shipped database, and each
  factor must stay within 0.03 of the median of its class's sourced limits.
- Headline 0.2277 s to 0.2244 s over the same 286 runs, bias -0.019 s to
  +0.006 s. On the 77 bikes of these classes with no sourced limit, 0.310 s
  to 0.301 s; simulated top speeds 9.7 km/h fast to 5.1 km/h. Entry
  150-200 and 200-300 get worse through Indian 200 cc bikes that were
  already slow. Reference times unchanged. Surrogate v2.52.
  `reports/rev_limits_small_bikes_2026_12.md`.

### Fixed — ten adventure and cruiser exhaust rows renamed to the products their makers sell (2026-12-15)
- Six "full systems" are their makers' slip-ons: SC-Project's Norden 901
  and KTM 1290 Super Adventure rows, Remus's R 1200 GS row, Agostini's
  V85 TT row, Vance & Hines's Rebel 1100 row and Rinehart's Chief row. Five
  of them fit only bikes of at least 80 hp and now carry the measured big
  slip-on gain (x1.007), in place of a full system's value (for example the
  V85 TT row took 0.315 s off its bike's quarter mile, now 0.034 s). The
  Chief row also fits a 79 hp bike, so it keeps its value.
- Four keep their type under the product's real name: S&S's Qualifier for
  the Chief, Two Brothers' Comp-S slip-on (Rebel 1100) and system (Vulcan S),
  and LeoVince's LV ONE EVO system (Versys 650).
- No stock time moves (`reports/mod_audit_2026_12.md` section 30).

### Removed — ten adventure and cruiser exhaust rows that name a product no maker sells (2026-12-15)
- Every row of the adventure / cruiser exhaust catalog was searched twice
  for a real product. Ten were found from no maker and are removed like the
  rows of section 27: SC-Project's V-Strom 650, Versys 1000 and F 850 GS
  systems, the LCE Racing and Two Brothers VMAX 1700 systems, Agency Power's
  and Toce's Rocket 3 exhausts, FMF's Benelli 502C slip-on, Vance & Hines's
  FTR 1200 2-into-1 and Cobra's Scout slip-on. Each is tombstoned in the seed
  source and listed in `seed_catalogs/phantom_parts.py`, so any can be
  restored from git.
- The Akrapovič V-Strom 650 table stays recorded but now applies to no row.
- Ten more rows name a real product under another name or type; they are
  renamed in a separate change.
- The parts count on the site and in the docs now says 530.
- No stock time moves (`reports/mod_audit_2026_12.md` section 29).

### Fixed — Honda CBR1000RR (2008-2012) peak torque at 8,500 rpm (2026-12-15)
- The entry put its 112 Nm at 9,500 rpm. Honda's 95/1/EC launch figures
  (bikesales.com.au, 2008) and the Fireblade technical page at
  mv.helsinki.fi both print 8,500 rpm. Their Nm and power differ, so those
  stay (`reports/platform_errors_2026_12.md` section 9). The catalog
  simulation runs 0.03 s quicker; the benchmark rows run on measured wheel
  power and move by about 0.002 s (headline 0.2277 s over 286 unchanged).
  Reference times unchanged. Surrogate v2.51.

### Fixed — the Tiger 1200 Akrapovič row is the slip-on Akrapovič sells (2026-12-15)
- The catalog's "Racing Full System Tiger 1200" names a product Akrapovič
  does not sell. The row is renamed to the Slip-On Line (Titanium)
  S-T12SO6-HJA and carries its dyno table, read twice: x1.003 power and
  -1.4 kg, in place of the twin and triple full-system gain (x1.033).
- The H'ness CB350 Akrapovič "full system" is removed. Akrapovič's only
  slip-on on that platform is listed for the Japanese GB350S only, which the
  catalog does not carry.
- The parts count on the site and in the docs now says 540.
- No stock time moves (`reports/mod_audit_2026_12.md` section 28).

### Fixed — measured rev limiters for four 150 cc singles (2026-12-15)
- The importer derived a small single's redline as 1.30 x its rated
  peak-power rpm. Otomotif's Dynojet tests print where the limiter cuts:
  Sonic 150R and Supra GTR 150 at 10,300 rpm (11,700 derived), the 2021
  CBR150R at about 10,600 (11,700). Autocar India's review prints 10,000 for
  the YZF-R15 V2 (11,050). They are in `sourced_rev_limits.py`, read three
  times each. The CB150R's and the Indonesian R15 V3's printed limiters are
  held: they were read on another generation or market. The rpm check in
  `tests/test_sourced_rev_limits.py` now reads a dot as a thousands separator.
- The CBR150R's top speed goes from +5.9 to -0.8 km/h against its factory
  135 km/h. On the same 286 tests the headline goes from 0.2289 s to
  0.2277 s and commuters from 0.281 s to 0.243 s; the MotoStatz Dragy tests
  of the R15 V3/V4 and Duke 200 do not move. Surrogate v2.50.
- The commuter diagnosis (`reports/commuter_bias_2026_12.md`) found the launch
  right and the remaining quick bias (-0.22 s) above 60 km/h. The same
  bias shows on the Racelogic road tests of bigger bikes, and the strip and
  Dragy tests do not have it. The class is left untuned: no drag or power
  change holds on the held-out tests.

### Removed — five parts rows that name a product no maker sells (2026-12-15)
- Two searches each found no Akrapovič exhaust for the Royal Enfield 650
  twins or the Yamaha Aerox 155. They also found no K&N "Power Kit RC-2910"
  for the R1, no "ProRam" Hayabusa intake and no S&S air cleaner for the
  Harley-Davidson X440. The rows are removed, following the owner's rule for
  phantom bikes. The seed sources carry tombstones, and
  `seed_catalogs/phantom_parts.py` lists the rows so any one can be restored.
  No stock time moves (`reports/mod_audit_2026_12.md` section 27).

### Fixed — the MWR KTM 390 filter fits the KTM 390s and Husqvarna 401s (2026-12-15)
- The row named "KTM 390 / Husqvarna 401" fitted singles of 375-410 cc, so it
  missed every 373 cc KTM 390 and both 401s and reached only the 2024 Duke.
  It now fits the Duke 390s and RC 390s that MWR lists (MC-050-15,
  MC-050-17-R) and the 401s it is named for: eight bikes, 0.05-0.07 s each.
  No stock time moves (`reports/mod_audit_2026_12.md` section 26).

### Removed — the Yamaha MT-07 SP and Royal Enfield Scram 450 (2026-12-15)
- Neither entry has a real bike behind it. Yamaha sold no MT-07 SP (its SP
  models are the MT-09 SP and MT-10 SP); the entry carried the RS 660
  Extrema entry's gear set and a copy of Motorcycle Consumer News' MT-07
  test. The Scram 450 is reported for an early-2027 launch; the Scram on
  sale is the 440, which the catalog has. Removed on the owner's rule of
  2026-12-01, with tombstone comments in `known_bikes_extended.py` and
  `scripts/patch_2026_12_15_remove_phantoms.py` for the shipped database
  (`reports/platform_errors_2026_12.md` section 12).
- The site's bike count goes from 539 to 537. With one reference row
  fewer, the benchmark reviewer now holds the derived Tiger 900 GT Pro row
  (11.60 s at 202 km/h, +3.6 spreads against a 3.5 cut). All matches
  0.2283 s -> 0.2289 s over 286 (was 288): the copied MT-07 row simulated
  closer than the sport-twin average (0.1806 -> 0.1823 s over 50),
  adventure 0.2505 -> 0.2522 s over 15. Reference times unchanged.
  Surrogate v2.49.

### Fixed — air filter rows typed as what their makers sell (2026-12-15)
- BMC's RACE filters are panel elements for the stock airbox, so the BMC race
  filter row (152 sport bikes) and the Hayabusa row (BMC FM529/04RACE) join
  the measured drop-in filter class (x1.015). The race filter's largest gain
  drops from 0.39 s to 0.09 s (Apache RR 310). Sprint's P08 for the
  Panigale V4 (a "Direct OEM replacement") and MWR's KTM 390 filter
  ("interchangeable with the original") were typed as cones and join too.
- DNA's Stage 2 replaces the airbox intake cover and snorkel as well as the
  filter: a lid kit, not a drop-in. The DNA Stage 2 row leaves the class and
  keeps x1.015 as a stand-in, now marked unsourced; the "Sport Cone" row is
  renamed as the kit it is. No stock time moves
  (`reports/mod_audit_2026_12.md` section 25).

### Fixed — the Supra GTR 150 and Sonic 150R on Astra Honda's parts catalogues (2026-12-15)
- Honda Supra GTR 150 (Indonesia): gears, primary (75/23), 15/44 sprockets,
  and 90/80-17 and 120/70-17 tyres from Astra Honda's 2016 parts catalogue.
  The row had a placeholder cassette, 15/42 and the Sonic's tyres.
  `scripts/patch_2026_12_15_supra_gtr_tyres.py` re-picks its OEM tyres.
- Honda Sonic 150R (Indonesia): the same gearbox and primary, and 15/42
  sprockets, from the 2015 catalogue (15/39 before).
- Both bikes get quicker against their Otomotif tests. On the same 288 tests
  the headline goes from 0.2276 s to 0.2283 s and commuters from 0.258 s to
  0.281 s, recorded as an allowed regression. All five commuters on maker
  gearing now run quick, so that bias is not gearing
  (`reports/gearing_sourcing_2026_12.md`, batch 21). Surrogate v2.48.

### Added — Harley-Davidson and Indian cruiser exhausts checked against published dyno tests (2026-12-15)
- No test isolates an exhaust on the engines the catalog carries. Two Cycle
  World tests of slip-ons on stock fuel-injected Twin Cam tourers gain about
  5 % peak power, around the cruiser slip-on rows' 1.02 to 1.07. Every value
  stays as it is and stays labelled unsourced (`reports/mod_audit_2026_12.md`
  section 24, `tests/test_cruiser_exhausts.py`).

### Fixed — two-stroke curve no longer makes more power than the claim (2026-12-15)
- `defaults._synthetic_2stroke_torque_curve` multiplied torque by 1.10
  (under 50 hp) or 1.07 (50-80 hp), set in April 2026 on elapsed time alone.
  With the 1.08 crank recalibration on top, the RD350 made 43 hp at the
  wheel from a 39 hp crank claim and trapped 156 km/h against Cycle World's
  144.6. The factor is gone; the 1.08 recalibration and the band shapes stay
  (`reports/two_stroke_power_2026_12.md`, section 5 says why).
- Two-stroke class: 0.290 s -> 0.308 s (bias -0.031 -> +0.199 s), trap
  error 8.6 -> 5.8 km/h. Recorded as an allowed regression: the factor
  matched the RD400 and NS400R times only by running them 5 mph fast through
  the trap. Cycle World's March 1978 RD350 test, which nothing was fitted
  to, goes from 0.63 s quick to 0.20 s quick. All matches 0.2273 s ->
  0.2276 s over the same 288. Reference times unchanged.
- `tests/test_epoch_physics_power_cap.py` checks that no catalog two-stroke
  crank curve peaks above its claim times the recalibration. Surrogate v2.47.

### Fixed — two-stroke expansion chambers held inside the largest measured gain (2026-12-15)
- Cycle World's 1978 RD350 test (chambers plus jetting, stock and piped on
  the same day) gives a power ratio of 1.221 from its trap speeds and 1.209
  from its times. Four chamber rows gave their smallest bike more than that.
  They now take the largest gain inside it: the RX100 row goes from +4 to
  +2.43 hp (x1.36 to x1.22, 1.92 to 1.31 s on the RX100), the Tyga RD500 /
  RZV500R row from +22 to +14.2 hp, the Yezdi row from +4 to +2.87 hp on
  the 13 hp single, and the JL RD350 row from +9 to +8.63 hp. Every other chamber test found (a Ninja 150 RR
  with four chambers, Motocross Action's FMF pipes) sits inside the bound.
  The values stay marked unsourced; the old figures are kept for
  `restore_bounded` (`reports/mod_audit_2026_12.md` section 23).

### Fixed — wheel radius from two-digit, inch and slick tyre sizes; the Y15ZR and CBR150R on maker documents (2026-12-15)
- The importer read a rear rolling radius only from three-digit metric tyre
  sizes, so 21 bikes on 80/90-17, 80/100-18, inch (3.50-18, 4.00-18,
  4.10-18) or 90/90-12 rears ran the 0.302 m default of a superbike tyre,
  and the Ninja H2R's 190/650R17 slick was read as a 65 % sidewall.
  `importer.tire_rolling_radius_m` reads every size in the catalog
  (`tests/test_small_bike_wheels_and_gearing.py`). Reference times
  unchanged.
- Yamaha Y15ZR (Malaysia) 2015: gearbox, primary (3.042), kerb weight
  (115 kg is the manual's curb weight, not dry), 120/70-17 rear and
  wheelbase from Yamaha's T150 owner's manual served by Hong Leong Yamaha.
  `scripts/patch_2026_12_15_y15zr_rear_tyre.py` re-picks its OEM rear tyre.
- Honda CBR150R (Indonesia) 2021: gearing from Honda's Philippine owner's
  manual for the same K45 engine (`other_market`), with the 2021 parts
  catalogue's readable gears agreeing.
- Same 288 tests: 0.2266 s -> 0.2273 s, recorded as an allowed regression:
  the true kerb weight makes the Y15ZR 0.19 s quicker against tests it
  already beat, and commuters go from 0.234 s to 0.258 s; two-strokes
  improve from 0.294 s to 0.290 s, the CBR150R from +0.13 s to -0.04 s.
  `reports/gearing_sourcing_2026_12.md`, batch 20. Surrogate v2.46.

### Fixed — three more bike-named parts fit only the bikes their makers list (2026-12-15)
- BMC's Hayabusa race filter now fits the 2008-2020 Hayabusa only (BMC sells
  other filters for the first and third generations and the B-King). The
  Power Commander for the Interceptor 650 fits the Interceptor and
  Continental GT 650, and the K&N filter fits those two and the Bear 650.
  They no longer reach the Shotgun, Classic or Super Meteor 650. Each maker
  list was read twice.
- The generic 1000 cc full systems keep their fit on the supercharged H2s
  and the Ninja 1000s, because Akrapovič sells full systems for both. None
  of Akrapovič's printed figures for those bikes can test the litre factor,
  so it stays unsourced there; an H2 SX slip-on table agrees with the big
  slip-on class (1.0067 against 1.007). No stock time moves
  (`reports/mod_audit_2026_12.md` section 22).

### Fixed — bore, stroke and cylinders that do not make the displacement (2026-12-15)
- `scripts/check_engine_geometry.py` flags a catalog entry whose bore,
  stroke and cylinder count miss its `displacement_cc` by more than 1 %
  (real engines agree to about 0.6 %). `tests/test_engine_geometry.py`
  fails on a new one.
- 15 entries fixed from documents, two reads each: ZX-6R 2009 and 2024,
  RC 200, Himalayan 450, Ninja 300, Diavel V4, Pulsar N160, Bear 650, SP 160
  (162.71 cc), CBR900RR 1998, GSX-R 750 1985, CB200X, Speed T4 (398.15 cc,
  30.6 hp, 36 Nm instead of another engine's 349 cc), Superveloce 1000 Serie
  Oro (four cylinders, 205.2 hp from 153.0 kW) and Yezdi 250 Classic (one
  cylinder, 13 hp). Himalayan 450 power is Royal Enfield's 29.44 kW at
  8,000 rpm; Diavel V4 is 168 PS = 165.7 hp.
- The Yezdi's Jolly Moto chambers (JM-YEZDI-250) fitted an I2 engine; the
  rule now names I1 (`scripts/patch_2026_12_15_engine_geometry.py`).
- On their real platforms the Bear 650 and CB200X had less drag area than a
  naked sibling. Bear 650 takes the Interceptor 650's values, CB200X the
  Hornet 2.0's Cd on its own area.
- Still listed: Xtreme 160R and Yezdi bore/stroke (unpublished), Scram 450
  (a 2027 model, to be removed) and eight entries 1-2 % off with no reads
  yet.
- Same 288 tests: 0.2262 s -> 0.2266 s. The Himalayan 450 (+0.359 ->
  +0.429 s) and Diavel V4 (+0.293 -> +0.312 s) were already slow and get
  slower on their makers' figures. `reports/platform_errors_2026_12.md`
  section 11.

### Added — Exhaust weights, SuperTrapp and two-stroke pipes checked against printed figures (2026-12-15)
- Akrapovič's printed stock and system weights for 23 bikes, each read twice.
  The catalog's generic exhaust weight savings sit inside the printed ranges,
  so no value changes. Three flags are recorded (`tests/test_exhaust_weights.py`).
- No figure exists for SuperTrapp's universal slip-on, so it keeps its
  labelled +1.8 hp.
- Two pipe tests join the whole-build checks: Cycle World's 1978 RD350 with
  chambers (0.91 s quicker; the catalog's chambers give 0.75 s) and Motocross
  Action's 2023 TC250 with an FMF pipe (+2.4 %; the catalog's FMF row gives
  +6.4 %). Stock times do not move (`reports/mod_audit_2026_12.md`
  section 21).

### Fixed — the Raider R150 Fi's gearbox, and the CBR250RR split by model year (2026-12-15)
- The Suzuki Raider R150 Fi carried a 600-class supersport cassette with a
  1.9 primary and the carburetted Raider's 43T sprocket. It now runs on the
  gearbox in Suzuki Philippines' owner's manual (primary 69/21, 14/38) and
  goes from 0.69 s slow to 0.35 s quick of Otomotif's test; the 1.07 s it
  lost by 100 m was the gearbox.
- The Honda CBR250RR (Indonesia) is three catalog entries: the 2017-2019
  bike (Astra Honda's 36.8 PS), the 2020-2022 SP (41 PS, a new first gear)
  and the 2023-2026 SP (42 PS, a new gearbox and final drive). One
  2017-2026 entry had carried the later SP's 42 hp and the single-cylinder
  CBR250R's gearbox. Gearing is Honda Motor Co.'s Japanese documents for
  the same MC51 engine; `sourced_gearing.py` has a new evidence kind,
  `other_market`, for that, and the rear sprocket is unverified for
  Indonesia. `scripts/patch_2026_12_15_cbr250rr_split.py` narrows the
  database row and adds the two SPs (536 catalog bikes).
- Otomotif's September 2020 test of the CBR250RR SP Quick Shifter (14.5 s
  at 145.6 km/h) scores the 2020-2022 SP, with its 59 kg tester and the
  test unit's 32.93 hp Sportisi dyno reading as row conditions. The 2017
  bike goes from 0.51 s to 0.09 s slow; the SP lands 0.24 s slow.
- 0.2301 s over 287 runs -> 0.2262 s over 288 (bias -0.0180 -> -0.0219).
  Entry 200-300 0.256 -> 0.220, commuter 0.280 -> 0.234. The new reference
  row refits the benchmark review: the Africa Twin Adventure Sports owner
  timeslip is held again and the derived Tiger 900 GT Pro row scored
  (adventure 0.266 -> 0.251). Write-up: `reports/gearing_sourcing_2026_12.md`,
  batch 19. Surrogate v2.44.

### Changed — V-twin and V4 full systems: the V-Strom 650 table and Ducati's printed gains (2026-12-15)
- Akrapovič prints one complete-system table without a map for a V-twin, the
  Suzuki V-Strom 650 (+6.9 %). The SC-Project V-Strom 650 system now carries
  it (was +6.5 hp, +9.3 %).
- Ducati Performance and Termignoni print the gain at maximum power for
  their Ducati complete systems, with the map supplied: seven bikes, +1.9 to
  +10 %, median +4.6 % (each read twice). Termignoni's titanium system for
  every Ducati from 800 cc now carries 1.046 and the engine-map slot, in place
  of a flat +10 hp (+13.7 % on a Scrambler). Cycle World's 1098S kit build
  now makes 152.3 hp at the wheel against the measured 150 (was 160.2).
- Cruiser V-twins, boxers, the KTM and Moto Guzzi V-twins and the VMAX keep
  their values: no table on those engines. No stock time moves
  (`reports/mod_audit_2026_12.md` section 20, guard
  `tests/test_full_systems.py`).

### Fixed — Parts named for one bike fit the bikes their makers list (2026-12-15)
- Nine rows named for one bike also fitted other models of the same maker
  and engine size. Each now fits the bikes it is named for and the bikes the
  maker's list for that product names (each list read twice): the S&S and
  Vance & Hines cruiser systems no longer fit the Ducati Diavel 1260 S or
  the Moto Guzzi V100, the SC-Project R1 system the FZ1 Fazer, the Remus
  R 1250 GS slip-on the R 1250 RT, the DNA M 1000 RR filter and the Arrow
  S 1000 RR system the BMWs their makers sell other parts for, the BMC and
  KustomHub NS200 parts the 2007-12 Pulsar 200, and the GPR Himalayan
  slip-on the Scrams.
- The SC-Project R1 system now fits only litre superbikes, so it carries
  that class's 1.034 with the map slot (was 1.066). No stock time moves
  (`reports/mod_audit_2026_12.md` section 19, guard
  `tests/test_named_fitment.py`).

### Fixed — power stored in the wrong unit, and drag areas that contradict bodywork (2026-12-15)
- `scripts/check_power_units.py` flags a catalog entry whose `peak_power_hp`
  is the maker's PS or CV figure, or a kW figure times 1.36, as printed in
  the entry's own comments. 24 bikes are converted to hp (Panigale V4 2025
  216 -> 213.1, R 1250 RT 136 -> 134.1, NT1100 102 -> 100.6, H2 SX
  200 -> 197.3, the A1 125s 15 -> 14.75, and others). Seven stay listed
  because documents disagree or none was found. `tests/test_power_units.py`
  fails on a new one.
- `scripts/check_drag_order.py` checks the simulator's drag area against
  bodywork. On one engine, touring and adventure bikes may not sit below a
  naked or sport sibling, and nakeds may not sit below faired sport bikes.
  Upright bodies may not sit below the median sport bike, and no Cd may be
  below 0.50. 13 bikes without a measured test take their class default or a
  same-body sibling's values: Tiger Sport 660 and 800, GSX-S1000GX, V100
  Mandello S, Multistrada V2 S, Scrambler 1200 XE, KTM 250/390 SW/890
  Adventure, 990 Duke, Speed Twin 1200 RS, Jawa 42 Bobber, Speed Triple
  1200 RR. Five scored bikes whose tests dispute the default are listed.
  `tests/test_drag_order.py` fails on a new one.
- The Duke 200 carried the 250 Duke's bore and stroke, and the 250 Duke
  carried a wrong one. Both now match the maker's displacement. 15 more
  entries miss their displacement by over 2 %, and the Superveloce 1000
  stores three cylinders. They are listed for the next change.
- Same 286 tests: 0.2297 s -> 0.2293 s (bias -0.0176 -> -0.0170).
  Litre-sport 195+ 0.2128 -> 0.2108, mid-twin 500-700 0.4221 -> 0.4158,
  touring 0.1783 -> 0.1733. Mid-twin 300-500 0.2879 -> 0.2932: the Tuono
  457 on Piaggio's 35 kW.
- The benchmark reviewer, re-run on the corrected catalog, no longer holds
  the Africa Twin Adventure Sports owner timeslip (-3.5 spreads, now just
  inside the limit). It is scored 0.84 s from the simulation, so the
  headline is 0.2301 s over 287 and adventure 700+ 0.2522 -> 0.2658 over 16
  (ALLOW_REGRESSION). `scripts/benchmark_holds.json` regenerated: 19 held.
  Surrogate v2.43. Write-up `reports/platform_errors_2026_12.md` section 10.

### Removed — Breathing "synergy" labels in the build recommender (2026-12-15)
- The recommender no longer shows "Full exhaust + ECU flash unlocks ~10%
  more power than either alone" (x1.10) or the exhaust + filter note
  (x1.05). Neither had a source, and published dyno packages gain the
  product of each part's own gain, not more. The labels never changed a
  time (`reports/mod_audit_2026_12.md` section 18, guard
  `tests/test_package_combination.py`).

### Changed — Litre-superbike full systems carry their measured gain with the map (2026-12-15)
- Nine published packages of exhausts, filters and map devices (each read
  twice) gain the product of the catalog's class factors: median residual
  -0.05 %, and a fitted diminishing factor (0.99) predicts no better held
  out, so parts still multiply (`scripts/package_combination.py`).
- Litre superbikes are the exception: their makers sell full systems with a
  map, and Akrapovič's six tables that require one gain +2.1 to +6.3 %,
  median +3.4 %, against +10.7 % from the inline-four factor times a map
  device. Twelve full systems that fit only sport-category inline fours and
  V4s of 990 to 1,110 cc now carry 1.034 and hold the engine-map slot, so a
  map device next to one is skipped. Ten left the inline-four class; the
  Arrow Panigale V4 and LeoVince RSV4 systems lose an unsourced hp figure.
- Cycle World's Graves GSX-R1000 build now gains +3.4 % against the
  measured +4.4 % (was +10.7 %). No stock time moves
  (`reports/mod_audit_2026_12.md` section 17, guards
  `tests/test_package_combination.py`, `tests/test_full_systems.py`).

### Added — Otomotif's Meteor 350 test, and where the sim gains on Racelogic tests (2026-12-15)
- New row: Otomotif's Meteor 350 (19.1 s at 110.1 km/h, Racelogic), read
  twice with the second read blind. It is the 2020-2026 Meteor 350's first
  measured test. The simulation is 0.15 s quick of it.
- The new reference row moves the benchmark reviewer's fit. The derived
  Tiger 900 GT Pro row goes back over the limit (+3.6 spreads) and is held
  again. `scripts/benchmark_holds.json` was regenerated: 20 held.
- Headline 0.2299 s -> 0.2297 s over 286 (measured on top of the
  copied-figures pass). Singles 300-500: 0.368 s over 21 -> 0.356 s over 22.
  Adventure 700+: back to 0.252 s over 15.
- `reports/logger_splits_2026_12.md` splits the error on 27 Otomotif and
  GridOto tests at 100 m. The timing basis is right: these rows are timed
  from first motion and simulated with no rollout. The launch is not the
  gap either: the sim is +0.06 s at 100 m on average. The time is gained
  between 100 and 402 m (-0.21 s, quick on 24 of 27), and the speed at
  402 m is 4.6 km/h high. Segment fits point at drag at speed (CdA x1.31
  median), as on inSella's 400-1000 m segment. No page states posture or
  weather, so nothing is applied. Held-out family factors and the headline
  both ways are in the write-up.

### Added — figures copied from another engine are caught at intake (2026-12-15)
- `intake_review.review_spec` flags four new codes (all flags, not rejects):
  - an undocumented gear set equal to a documented set of a different
    engine;
  - an undocumented gear set shared with an undocumented bike of a different
    engine;
  - an undocumented primary equal to another engine's (round primaries
    ignored);
  - rated power and torque, with their rpm, identical to a different
    engine's.
- "Same engine" is bore and stroke within 0.6 mm. Bikes with sourced gearing
  are not checked.
- The 58 remaining findings are pinned in
  `tests/data/intake_review_baseline.json` and listed in
  `reports/platform_errors_2026_12.md` section 8. A new copy fails CI.
- Fixed from documents, each figure read twice:
  - bore and stroke of the GSX-S1000 2021 and GSX-S1000GX (were the GSX-R1000
    L7's), Ninja 400, Speed 400, YZF-R9, Trident 800 (the stroke was the
    torque in lb-ft), 890 SMT and Norden 901 Expedition;
  - the Speed 400 and Scrambler 400 X power, 40 -> 39.5 hp (40 was the PS
    figure).
- The Tracer 9 GT had 0.312 m² of drag area, below the naked MT-09. It now
  has the touring default, 0.507 m², chosen without its test.
- Its MotoStatz error goes from -0.36 to -0.11 s, and the CP3 890 platform
  leaves the flagged list.
- The other flagged engines were checked against documents
  (`reports/platform_errors_2026_12.md` section 9). None shows a catalog
  figure that documents contradict.
- Headline 0.2312 -> 0.2299 s over 286; touring 0.2319 -> 0.1783 s.

### Changed — Full systems on 62 hp parallel twins join the twin and triple class (2026-12-15)
- Akrapovič's no-remap full-system tables for the Kawasaki Versys 650
  (45.7 to 48.3 kW) and Ninja 650 / Z650 (45.7 to 48.2 kW), each read twice,
  join the twin and triple class: its factor is now 1.033, the median over
  nine bikes (was 1.018 over seven), and it starts at 68 hp (was 72.4). The
  LeoVince Versys 650 system (+5.2 hp, unsourced) joins; the V-Strom 650
  system stays out because the catalog codes that V-twin as a parallel twin.
  Seven rows change; no stock time moves (`reports/mod_audit_2026_12.md`
  section 16, guard `tests/test_full_systems.py`).

### Added — Indonesian test rides, batch 2 (2026-12-15)
- New rows, each figure read twice and the second read blind:
  - Otomotif's Z650 (13.1 s), which replaces an aggregator row as the
    Z650's scored test.
  - Otomotif's CB650F (12.5 s), its first test.
  - GridOto's Gixxer SF 250 (16.7 s), which replaces a derived estimate.
- The testers' stated weights (63 and 65 kg) are row conditions.
- The simulation is 0.46 to 0.61 s quick of all three, and its speed at
  402 m is 5 to 14 km/h above the printed one. No article states its weather.
- The two new reference rows move the benchmark reviewer's fit, which
  releases the derived Tiger 900 GT Pro row (3.49 spreads against a 3.5
  limit). It now scores at weight 0.1, 0.04 s from the simulation.
  `scripts/benchmark_holds.json` was regenerated: 19 held.
- Headline 0.2268 s over 284 -> 0.2312 s over 286. This was recorded with
  ALLOW_REGRESSION because the new rows are truthful measured tests.
- Class changes:
  - entry 200-300: 0.224 -> 0.256 s
  - 600-1000 sport: 0.173 -> 0.178 s
  - sport twins: 0.174 -> 0.181 s
  - adventure: 0.252 -> 0.251 s over 16
- Racebox-timed tests from 2022 on (CRF250L, Hunter 350) wait until the
  device's rollout default is known.
- Report: `reports/acc_final_2026_12_15_otomotif_batch2.json`.

### Added — Whole builds checked against Cycle World's tests of modified bikes (2026-12-15)
- `scripts/build_validation.py` fits the catalog's nearest parts to four
  builds Cycle World measured (a 2011 ZX-10R drag build timed stock and built
  on the same day, the Ducati Corse kit on a 1098S, a Graves full system on a
  2009 GSX-R1000, slip-ons and a filter on a 2006 ZX-10R; every figure read
  twice, `scripts/build_tests.json`) and runs them under the stated
  conditions next to the stock error. Stacked power parts run high: +10.7 %
  catalog against +4.4 % measured for the full system and tuner, +2.2 %
  against +1.4 % for slip-ons and filter, 160 hp against 150 hp for the 1098S
  kit. The drag build gained 10.1 mph of trap against the catalog's 3.2 mph,
  because its biggest gains (throttle plates and exhaust valve removed, race
  fuel) have no catalog part, and it launched 0.15 s quicker to 60 ft than
  the sim gives it. A validation set only: no value changes and the headline
  does not see it (`reports/build_validation_2026_12.json`,
  `reports/mod_audit_2026_12.md` section 15, guard
  `tests/test_build_validation.py`).

### Added — Engine platforms that share an error, and three engines' data fixed (2026-12-15)
- `accuracy_tracker.platform_breakdown` groups the measured tests by engine
  platform (the outlier review's signature), takes each source family's own
  offset out (inSella -0.107 s, Sport Rider's 2,000 ft era +0.111 s), pools a
  row shared by two years of one bike once, and ranks platforms with two or
  more independent tests by z against one pass's noise. Stored as
  `by_platform` in the baseline, printed by `make accuracy` and
  `make accuracy-update`, top eight in each history line; not gated.
- Daytona 660 2024: the row carried another engine (659 cc, 88 x 59.4 mm,
  94 hp at 10,250 rpm, 1,380 mm wheelbase). Now Triumph's figures: 660 cc,
  74.04 x 51.1 mm, 12.05:1, 95 PS at 11,250 rpm, 69 Nm at 8,250 rpm, 1,425.6
  mm. inSella 400 m error +0.46 -> +0.40 s.
- Sourced gearing for three bikes that carried another model's gearbox:
  V-Strom 800DE (Suzuki Japan: 1.675, GSX-8 gears, 2.941), Tracer 9 GT
  (Yamaha Japan: 1.680, 2.571 ... 1.037, 2.812; it had the 847 cc MT-09's)
  and SV650 2016 (Suzuki: 2.088, 2.461 ... 0.851, 3.066; it had the 1999
  bike's). 4-stroke fallback primary 1.85 -> 1.849.
- The 776 twin's claims, owner's-manual gearing and Cycle World's wheel dyno
  all agree with the catalog; its shared +0.49 s is in the first 100 km/h on
  inSella, as is the 660 triple's (`reports/platform_errors_2026_12.md`).
- Headline 0.2269 -> 0.2268 s over 284; touring 0.2205 -> 0.2319 on the
  Tracer 9 GT's real gearing (ALLOW_REGRESSION). Report
  `reports/acc_final_2026_12_15_platforms.json`.

### Changed — Nitrous is armed only where the kit makers allow (2026-12-15)
- A nitrous shot now runs only from 3,000 rpm up to redline
  (`constants.N2O_MIN_RPM`; Nitrous Express: "Never engage the system below
  3,000 RPM's", NOS: "above 3000 RPM"; ZEX and NX: never with the rev limiter
  engaged), and is fully on once armed: `n2o_ramp_duration_s` defaults to
  0 s, because no catalog kit includes a progressive controller (NX sells
  them as separate parts). It used to run from 1,000 rpm, through the
  limiter, ramped in over an unsourced 1.5 s. A shift already cut it.
- Same rule in the Rust core; browser engine and parity fixtures rebuilt
  (`make wasm`); Python and Rust bit-identical.
- Stored configs spelled out the old 1.5 s ramp, which is what a nitrous
  part meets on a catalog bike: `scripts/patch_2026_12_15_nitrous_ramp.py`
  (last in `RESEED_CHAIN`) rewrites that key to 0 in all 547 rows.
- Builds: median change 0.000 s over 328 kit and bike pairs, from 0.19 s
  quicker (small bikes and Harleys the ramp held back at the launch) to
  0.044 s slower (shot now cut on the limiter in top gear). Traction check: on the K5, R1 and Hayabusa a
  25-100 hp shot leaves the 60 ft time unchanged and buys almost nothing in
  first gear, which is wheelie-limited; the gain comes in later gears.
- Each source read twice (`scripts/mod_evidence_2026_12.json`,
  "nitrous_window"); write-up `reports/mod_audit_2026_12.md` section 14;
  guard `tests/test_nitrous_window.py`. No stock bike moves: pins
  bit-identical, accuracy unchanged.

### Added — Otomotif test rides of bigger bikes (2026-12-15)
- Otomotif's Racelogic test rides give second tests for four bikes that only
  inSella's 0-400 m test scored: the Z800 (11.8 s), CMX500 Rebel (14.8 s),
  Interceptor 650 (14.7 s) and Himalayan 411 (17.7 s). They also give the
  first measured test of the G 310 GS (16.3 s). Each figure was read twice,
  the second read blind.
- Three tests were left out. The 390 Adventure's printed 11.7 s cannot follow
  its 0-201 m split. The Continental GT 650's clutch slipped. The 2016 W800
  is a generation the catalog does not carry.
- On every bike both outlets timed, Otomotif printed a time 0.0 to 0.4 s
  quicker than inSella did.
- Headline 0.2287 s over 283 -> 0.2269 s over 284. Mid twins 300-500 went
  0.313 -> 0.288 s, singles 300-500 went 0.377 s over 20 -> 0.371 s over 21,
  and 600-1000 sport went 0.176 -> 0.173 s. Write-up:
  `reports/otomotif_test_rides_2026_12.md`. Report:
  `reports/acc_final_2026_12_15_otomotif.json`.

### Added — Engine-family outlier review of the measured tests (2026-12-15)
- `scripts/outlier_review.py` groups bikes by engine (manufacturer, bore and
  stroke to the millimetre, cylinders, stroke type), simulates each bike the
  way the sweep does, and compares each measured test's error with the median
  error of the other measured tests of the same engine. Where an engine has
  three or more, a test more than 5 group spreads away (1.18 s today) is held
  under `outliers` in `scripts/benchmark_holds.json` with the evidence;
  `sweep_lib` leaves that one row out, and the bike keeps its other tests.
  `scripts/check_benchmark_review.py` (in `make check`) recomputes it.
- The cut was chosen on the whole corpus before it was enabled
  (`reports/platform_outliers_2026_12.md`): at 4 to 5 times the pass noise it
  also held Otomotif's MT-15 and inSella's Rebel 500, which nothing else
  contradicts. At 5 group spreads it holds one test, OtoRider's 19.6 s MT-15,
  1.51 s from the five other tests of the 155 cc VVA engine; the same
  article's 0-100 km/h and its XSR155 run are slow too.
- Headline 0.2336 s over 284 -> 0.2287 s over 283 (the 2019-20 MT-15 has no
  other test; recorded with ALLOW_REGRESSION); entry 150-200 0.479 s over 12
  -> 0.370 s over 11. Report `reports/acc_final_2026_12_15_outliers.json`.
### Fixed — Three battery rows follow their maker data (2026-12-15)
- A battery cannot take off more than the battery it replaces weighs. The
  Antigravity "M1000RR" battery (-2.2 kg) now fits only the M 1000 RR, whose
  own lithium-ion battery weighs 1,288 g; the Yuasa YTZ10S row (-1.85 kg) is
  named and typed as the 3.2 kg AGM battery it is; the Motobatt MBTX20UHD
  (-2.0 kg on every bike from 300 cc) fits the seven catalog bikes Yuasa lists
  with the 20 Ah batteries it replaces, which weigh about what it does. The
  three savings are withdrawn and kept (rule `battery_saving`;
  `seed_catalogs/battery_rows.py`, `scripts/patch_2026_12_15_batteries.py`,
  also applied by the seed). Family fitment rules take a `models` key (exact
  catalog model names). Guard: `tests/test_battery_rows.py`. Stock times,
  pins and accuracy are unchanged. Write-up: `reports/mod_audit_2026_12.md`,
  section 12.

### Changed — Chains no longer raise drivetrain efficiency (2026-12-15)
- 21 aftermarket chains multiplied the chain efficiency by 1.01-1.03, a gain
  over the OEM sealed chain that no measured test supports (x1.03 on 0.97 is
  a lossless chain). The multiplier is withdrawn: it leaves the row's
  parameters and is kept in `specifications["withdrawn"]`, so
  `withdrawn_values.restore_withdrawn(conn, ["chain_efficiency"])` puts it
  back exactly (`seed_catalogs/withdrawn_values.py`,
  `scripts/patch_2026_12_15_chain_efficiency.py`, also applied by the seed).
  A chain swap no longer takes 0.08 s off a 520 bike or 0.17-0.21 s off a
  small single. Chains keep their link counts and mass changes.
  `tests/test_withdrawn_values.py` fails on a part that writes a chain
  efficiency. Parts with an estimate: 329 of 516 (was 350 of 522). Stock
  times, pins and accuracy are unchanged. Write-up:
  `reports/mod_audit_2026_12.md`, section 12.

### Added — Every part value says whether it is sourced (2026-12-15)
- Each parts row's `specifications` now carries `unsourced`: the paths it
  writes that are neither the product itself (a tooth count, a fitted switch,
  a labelled nitrous shot) nor covered by a source mark (`power_source` from
  a measured class gain, `dyno_source` from a maker's dyno table). 350 of the
  522 parts that change the bike carry at least one estimate, 76 of them an
  estimated power figure; most estimates are mass changes
  (`seed_catalogs/value_sources.py`, `scripts/patch_2026_12_15_value_sources.py`,
  also applied by the seed). `tests/test_value_sources.py` fails when a part
  writes a path that is not classified, or a row's mark no longer matches.
- The Daytona full system for the Hero Xtreme 160R fitted no bike (its rule
  asked for a 428 chain; the catalog's bike runs a 520). The chain-pitch key
  is gone, the system fits its bike and carries the small-bike exhaust gain
  (+5.3 % in place of +1.8 hp). The test now checks that every part fits at
  least one bike. Stock times, pins and accuracy are unchanged. Write-up:
  `reports/mod_audit_2026_12.md`, section 11.

### Added — A third batch of inSella 0-400 m tests: naked and retro twins, triples, adventure bikes (2026-12-15)
- 18 inSella tests become benchmark rows and one a second test (Speed Twin
  1200, 2020 and 2023). Thirteen bikes are scored for the first time (Tuono
  457, CB750 Hornet, Daytona 660, Speed Twin 1200, F 900 R, Streetfighter
  V2, GSX-8R, GSX-8S, Z800, Bonneville T100, 675SR-R, 800NK, MT-07 2025),
  and five move to a measured test from an owner timeslip (S 1000 XR), a
  DERIVED estimate (R 1300 GS, CB1000R) or an aggregator figure (Trident
  660, W800). Nine pages are not used: luggage or an extra-cost exhaust on
  the test bike, reprints, a bike outside its catalog years, and a GSX-S1000
  table that shares cells with the GT's page. Every page was read twice, the
  second time blind (`scripts/insella_tests.json`).
- The 2025 MT-07 row is bound as "MT-07 (2025-2026)" so the MT-07 SP keeps
  its own fallback (pinned in `tests/test_insella_tests.py`). The CB750
  Hornet and Daytona 660 holds are released now that measured rows bind them.
- Headline 0.2303 s over 271 -> 0.2336 s over 284 (recorded with
  ALLOW_REGRESSION); the same 271 bikes 0.2286 s. Sport twins 0.141 s over
  42 -> 0.173 s over 51 (still closed), 600-1000 fours and triples 0.166 ->
  0.176 s, mid twins 300-500 0.329 -> 0.313 s, adventure 0.284 -> 0.255 s.
  Report `reports/acc_final_2026_12_15_insella_batch3.json`, write-up
  `reports/insella_tests_batch3_2026_12.md`.

### Fixed — Full exhaust systems carry the measured gain for their engine layout (2026-12-15)
- Full systems for bikes over 70 hp without a maker table of their own
  carried a fixed +4.5 to +13 hp. Akrapovič's stock-against-system tables for
  twelve full systems sold without a remap, each read twice, show inline
  fours gaining more (median +6.6 %, five bikes) than parallel twins and
  triples (+1.8 %, seven bikes). The 21 full systems that fit only inline
  fours from 94 hp and the 6 that fit only twins or triples from 72.4 hp now
  carry those factors (`seed_catalogs/full_systems.py`,
  `scripts/patch_2026_12_15_full_systems.py`, also applied by the seed;
  evidence `scripts/mod_evidence_2026_12.json`, "full_systems"). V-twin,
  V-four and boxer systems keep their unsourced values. All figures are the
  maker's; no independent test met the rule. Stock times, pins and accuracy
  are unchanged. Write-up: `reports/mod_audit_2026_12.md`, section 9.

### Added — A third measured MT-15 test and five Indonesian commuter tests (2026-12-15)
- Otomotif's May 2021 MT-15 test (17.3 s at 114.3 km/h, Racelogic) now scores
  the 2021-24 MT-15, which had borrowed OtoRider's 2019 row (19.6 s). The
  2019-20 MT-15 keeps that row. The two measured tests of the same machine
  are 2.3 s apart, and the sim sits between them: 1.0 s slow on Otomotif's,
  most of it in the first 100 m, and 1.4 s quick on OtoRider's.
- Four 150 cc commuters are scored for the first time: the MX King 150 (the
  catalog's Y15ZR; Otomotif April 2015, 19.3 s, and Otomotif's June 2016
  best-run list, 18.6 s), the Satria F150 FI (the catalog's Raider R150 Fi,
  17.5 s), the Sonic 150R (18.4 s) and the Supra GTR 150 (June 2016, 18.2 s
  at 111.5 km/h, with its Dynojet 250i power as a row condition). The 2016
  Satria and Supra GTR tests reach their later catalog entries through
  `sweep_lib.SAME_PLATFORM_FALLBACKS`. Every page was read twice, the second
  time blind; guard `tests/test_se_asia_150_tests.py`.
- Headline 0.2293 s over 267 -> 0.2303 s over 271 (recorded with
  ALLOW_REGRESSION); the same 267 bikes 0.2278 s. Entry 150-200 0.512 ->
  0.479 s, bias -0.302 -> -0.055 s; commuter 0.177 s over 4 -> 0.280 s over
  8. Report `reports/acc_final_2026_12_15_se_asia_150.json`, write-up
  `reports/se_asia_150_tests_2026_12.md`.

### Fixed — Four-stroke parts no longer fit two-stroke bikes (2026-12-15)
- Twelve parts built for four-stroke engines (eight exhausts, an ECU flash
  kit, an injector piggyback, a turbo kit and a supercharger kit) had no
  stroke rule in their family fitment, so they reached two-strokes in the
  same displacement window (45 part-bike pairs, such as a 150-250 cc commuter
  slip-on on an NSR250R or a turbo kit on a Kawasaki H2 Mach IV). Each now
  carries `stroke_type: 4`; only two-strokes drop out
  (`seed_catalogs/stroke_fitment.py`,
  `scripts/patch_2026_12_15_stroke_fitment.py`, also applied by the seed).
  A guard test keeps every exhaust, engine-map and turbo / supercharger row
  off two-strokes unless it is a two-stroke part. Austin's "Racing 250cc
  Slip-On" then fits only bikes up to 50 hp and takes the small-bike exhaust
  factor. Stock times, pins and accuracy are unchanged. Write-up:
  `reports/mod_audit_2026_12.md`, section 8.

### Added — The accuracy output reports the headline by source (2026-12-15)
- `scripts/accuracy_tracker.py` reports each publisher family's tests
  (`sweep_lib.source_family`) with their error and bias, and the headline
  with that family's tests taken out (`by_source` in the baseline and each
  history line; reported, not gated). No simulated time moved.
- inSella's pages state nothing about how their tests were run beyond the
  instruments (logger, dyno, scale). That is recorded in
  `scripts/benchmark_conditions.json` (`sources_without_stated_conditions`),
  and a guard test keeps conditions off inSella rows until a page states
  some. The sim is 0.16 s quick of inSella's 0-400 m times on average; the
  headline without inSella's tests is 0.2093 s over 236 bikes against
  0.2293 s over 267, and removing the mean offset alone would give
  0.2255 s. Write-up `reports/insella_method_2026_12.md`.

### Fixed — Exhausts carry the measured gain for the bike's size (2026-12-15)
- The aftermarket exhausts without a maker table of their own carried a fixed
  +1.2 to +13 hp, up to +28 % on a 100 cc commuter. The 23 exhausts that fit
  only bikes up to 50.4 hp now carry +5.3 %, the median over eight bikes of
  published back-to-back exhaust dyno tests (range +1.2 to +11.4 %); the 30
  slip-ons that fit only bikes from 80 hp carry +0.7 %, the median over seven
  bikes (range -2.0 to +2.6 %; six are Akrapovič's tables, the independent
  MOTORRAD test of 13 silencers averages -2.0 %). Whole-curve factors; mass
  changes kept. Each test was read twice (`scripts/mod_evidence_2026_12.json`,
  "exhaust_classes"; `scripts/patch_2026_12_15_exhaust_class.py`, also
  applied by the seed). Full systems for big bikes and rows that fit a bike
  between 50.4 and 80 hp keep their unsourced values. Stock times, pins and
  accuracy are unchanged. Write-up: `reports/mod_audit_2026_12.md`, section 7.

### Fixed — The FTR 1200 S's tyres and drag area; inSella's 400-1000 m segment is a source offset (2026-12-15)
- inSella's 400-1000 m segment and top speeds read about 1.38 times the drag
  that other sources' quarter-mile traps read for the same seven bikes, and
  naked-bike traps in every other source are centred (+0.15 % over 52
  tests). Raising naked drag to inSella's level makes ET worse on 31 of those
  52, so no category's drag area changes and the segment is not scored.
- The Indian FTR 1200 S carried 17-inch tyres; the 2019 bike wears
  120/70R19 and 150/80R18 (Motorcycle.com spec database,
  motorcyclespecs.co.za). The short rear kept top gear on the rev limiter
  and hid a drag area that was too low. Drag area 0.385 -> 0.532 m2, fitted
  to the MotoStatz Dragy trap; inSella's test, held out of the fit, improves
  (0-400 m -0.26 -> -0.17 s, 400-1000 m -1.18 -> -0.83 s).
- Headline 0.2297 -> 0.2293 s over the same 267 bikes; cruiser 700-1300
  0.3016 -> 0.2903 s. Reference times unchanged. Surrogate v2.40. Write-up:
  `reports/top_end_leads_2026_12.md`, section 8.

### Added — inSella 0-400 m tests of cruisers, mid twins, singles and touring bikes (2026-12-15)
- A second batch of inSella road tests, each read twice: 15 benchmark rows
  (12 bikes scored for the first time; the ZX-4RR, Interceptor 650 and
  Super Meteor 650 move from estimates to measured tests) and 6 second tests
  (Nightster, Vulcan S, Rocket 3 R, SR400, FTR 1200 S, V-Strom 1050).
- Left out: the Bear 650 page, which reprints the 2019 Interceptor 650
  table; an altered 450MT reprint; the NT1100's misprinted 0-400 m; and the
  TRK 502, whose printed 0-400 m does not fit its own 0-100 km/h and
  0-1000 m. Guard tests now refuse a table that matches a different bike's
  test, and a 0-400 m more than 3.5 robust SDs from what its own table
  predicts.
- Accuracy 0.2203 s over 255 → 0.2297 s over 267 (allowed regression, more
  truthful data; the same 255 bikes 0.2203 → 0.2206 s). Over 400-1000 m the
  sim is 0.81 s quick of 20 of 21 of these bikes, a top-end lead for
  upright bikes and cruisers. The "10 closest matches" now include the ZX-4RR
  and the Nightster (±0.015 → ±0.012 s). Write-up
  `reports/insella_tests_batch2_2026_12.md`.

### Fixed — Drop-in air filters carry the measured gain of a filter (2026-12-15)
- The 19 replacement air filter elements (the ones that go in the stock
  airbox) carried a fixed +0.5 to +3.8 hp, up to +16 % on a small single.
  Each now carries +1.5 %, the median over six bikes of published
  back-to-back dyno tests that change only the filter element (range -0.4 to
  +4.7 %), as a whole-curve factor. Each test was read twice
  (`scripts/mod_evidence_2026_12.json`, "drop_in_filters", with the tests
  left out and why; `scripts/patch_2026_12_15_drop_in_filters.py`, also
  applied by the seed). Pods, cones, full intakes and reed valves keep their
  unsourced values. A drop-in now takes at most 0.14 s off a quarter mile
  (1.30 s before). Stock times, pins and accuracy are unchanged. Write-up:
  `reports/mod_audit_2026_12.md`, section 6.

### Fixed — Engine-map devices carry the measured gain of a map (2026-12-15)
- The 46 parts that hold the engine-map slot (ECU flashes, replacement ECUs,
  piggyback fuel controllers) carried hand-picked power figures, mostly a
  fixed +1.5 to +14 hp: up to +41 % on a small single, and PCVI Stage 2 was
  in 110 of 180 optimizer builds. Each now carries +3.8 %, the median of
  seven published back-to-back dyno tests that change only the map device
  (range -0.7 to +5.4 %), as a whole-curve factor. Each test was read twice
  (`scripts/mod_evidence_2026_12.json`, "map_devices", which also lists the
  tests left out and why); rev limits and launch control the rows carry are
  kept (`scripts/patch_2026_12_15_map_devices.py`, also applied by the seed).
  Optimized builds on small bikes lose up to 1.3 s of device gain. Stock
  times, pins and accuracy are unchanged. Write-up:
  `reports/mod_audit_2026_12.md`, section 5.

### Fixed — Akrapovič exhausts fit only the generation they are made for (2026-12-15)
- Six bike-specific Akrapovič exhausts had a fitment rule (maker, engine,
  displacement) that also reached other generations: the 2021-on Hayabusa
  system and slip-on fitted the 1999 and 2008 Hayabusas, the CBR1000RR-R
  system every CBR1000RR since 2004, the RSV4 1100 system the 2009 RSV4
  1000, the 1299 Panigale system the 1199, and the R 1250 GS slip-on the
  R 1200 GS. Each now fits the model years two dealer pages list for its
  maker code, each read twice (`scripts/mod_evidence_2026_12.json`,
  "fitment"; `scripts/patch_2026_12_15_maker_fitment.py`, also applied by the
  seed). Stock times, pins and accuracy are unchanged. Write-up:
  `reports/mod_audit_2026_12.md`, section 4.

### Fixed — Cycle World citations nobody can find, and figures copied between bikes (2026-12-15)
- Nine "Cycle World YYYY" rows that are in neither Cycle World's print
  archive nor a readable web copy are labelled `unverified`: weight 0.5
  (was 0.7 or 1.0) and holdable by the benchmark review. Their figures are
  unchanged. The 2018 Ninja H2 SX row traced to a Cycle World web article,
  read three times; its test bike's 269.4 kg and 166 hp dyno power are row
  conditions.
- The benchmark review flags one time and speed given for different bikes
  in one source. This holds the "Cycle World 2020" 9.95 s @ 240 km/h figure
  carried by both the Z H2 and the CBR1000RR-R (four bindings). The 2024
  ZX-6R row, a copy of the 2019 MotoStatz test, is now a platform
  substitution.
- The "10 closest matches" tables leave out unverified citations
  (±0.013 → ±0.015 s).
- Accuracy 0.2164 s over 259 → 0.2203 s over 255 (allowed regression,
  more truthful data). Write-up `reports/unverified_citations_2026_12.md`;
  the big inline-fours' low traps on measured power are traced to Sport
  Rider's 2,000 ft venue, not physics (`reports/top_end_leads_2026_12.md`,
  section 6).

### Added — repeat Sport Rider tests of sport bikes (2026-12-15)
- 42 more rows of Sport Rider's archive table as second tests of sport bikes
  that already had one measured strip test (GSX-R600/750/1000, TL1000R,
  YZF-R1, YZF-R6, FZ1, CBR1000RR, CBR600RR, CBR954RR, RC51, ZX-6R, ZX-9R,
  ZX-10R, Ninja 1000, 848, 999), each at the test bike's scale weight and dyno
  power. Variants, rows without a dyno row and one possible reprint are left
  out. Write-up `reports/sport_rider_repeat_tests_2026_12.md`.
- Accuracy 0.2172 s → 0.2164 s over 259 bikes (allowed +0.0004 s in 600-1000
  sport). Pass noise 0.190 → 0.163 s over 125 pairs, which lowers every class
  floor by 0.02-0.035 s. Lead: 2004-2010 litre fours run 0.2-0.3 s slow on
  Sport Rider's tests with the trap 4-14 km/h low at measured power.

### Fixed — an exhaust measured with its own ECU map holds the engine-map slot (2026-12-15)
- Akrapovič measures its Fireblade, RSV4, Africa Twin and Panigale systems
  with an ECU map it calls mandatory or ships in the kit, so their figures
  already include a map. An ECU flash, piggyback or fuel controller fitted
  next to one used to add its own gain on top. Such an exhaust
  (`includes_ecu_map`) now holds both slots (`exhaust+ecu`) in the sim
  routes, the chat, the CLI, the optimizer and the web picker. Before the
  change the optimizer paired one of these exhausts with a PCVI Stage 2 in
  34 of 96 builds on the 12 bikes they fit; after it, in none.
  Stock times, pins and accuracy are unchanged. Write-up:
  `reports/mod_audit_2026_12.md`, section 4.

### Added — Sport Rider tests for sport bikes without a measured row (2026-12-15)
- 16 more rows of Sport Rider's archive table: first rows for the S 1000 RR
  2015-18, YZF-R1M, 1098, GSX-R600 and GSX-R750 2011-2024 and 996 Biposto,
  and second tests for the GSX-R600 and GSX-R750 2011-2024, Daytona 675 2013
  and Street Triple 675 (both bound to aggregate figures), Hayabusa 2008-12
  (three), YZF-R1 2015-19 (two) and ZX-14R 2012. Same recipe and guard as the
  batch below; write-up `reports/sport_rider_sport_bikes_2026_12.md`.
- The Daytona 675 aggregate row no longer claims Sport Rider's 7/13 run was
  set aside: the run is a second test and the bike is scored on it.
- Accuracy 0.2179 s over 253 bikes → 0.2172 s over 259 (allowed regression in
  600-1000 sport: Daytona 675 0.47 s slow, GSX-R600/750 0.17-0.23 s slow).
  The 195 hp class's bias is now −0.069 s, so it is no longer marked closed.
  Pass noise 0.196 → 0.190 s over 58 pairs.

### Fixed — Akrapovič exhausts carry Akrapovič's own dyno table (2026-12-15)
- Thirteen bike-specific Akrapovič exhausts lose their hand-written hp and
  kg figures for the ratio of the two printed maxima in Akrapovič's
  stock-vs-system dyno table and its printed weight change, each figure read
  twice (`scripts/mod_evidence_2026_12.json`). Seven of eight slip-ons were
  written at +2.5 to +7.1 % for real gains of +0.4 to +3.4 %; nine rows had no
  weight saving (the Hayabusa system saves 14 kg). Values in
  `motoquant/database/seed_catalogs/maker_dyno.py`, applied by the seed and by
  `scripts/patch_2026_12_15_maker_dyno.py`. Five bike-specific Akrapovič
  rows have no table (no product found, or none published) and are listed as
  unsourced.
  Stock times, pins and accuracy are unchanged. Write-up:
  `reports/mod_audit_2026_12.md`, section 4.

### Added — Sport Rider tests for entry, mid-twin, adventure, big-road and touring bikes (2026-12-15)
- 14 rows of Sport Rider's archive table (`scripts/sport_rider_tables.json`,
  transcribed twice) that no benchmark used: 13 second tests (R 1200 GS,
  YZF-R3, Ninja 300 x3, CBR250R, B-King, ZX-12R x2, CBR1100XX, K1300S,
  ZX-14 x2) and a new Hyosung GT250R row. Each is simulated at the test
  bike's scale weight and dyno power under the existing Sport Rider venue
  profiles. Guard `tests/test_sport_rider_second_tests.py`; write-up
  `reports/sport_rider_second_tests_2026_12.md`.
- Accuracy 0.2188 s over 252 bikes → 0.2179 s over 253 (allowed regression
  in mid twins 300-500 and touring, which gained measured tests the sim
  misses). Adventure now has a noise floor. Pass noise 0.165 → 0.196 s over
  46 same-bike pairs, which raises every class floor by 0.01-0.03 s.

### Changed — real rev limits for big-bore road and cruiser bikes (2026-12-15)
- Twelve benchmarked big-bore road and cruiser bikes rev to the limit their
  owner's manual, press kit or a magazine road test prints, instead of the
  importer's class estimate (rated peak-power rpm x 1.10 / 1.22 / 1.30):
  Bandit 1250, CB1100, K1300S, ZX-12R, ZRX1200R, VMAX 1700, Rocket 3 R,
  V-Rod 2002, V-Rod Muscle, Sportster S, Nightster and Scout 2015. The
  figures are in `motoquant/scraper/sourced_rev_limits.py`, each read three
  times, guarded by `tests/test_sourced_rev_limits.py`.
- The 2002 V-Rod takes H-D's gearing (first gear was 30 % too short) and its
  279.4 kg running-order weight; the CBR1100XX's rated peak is Honda's
  164 PS at 10,000 rpm (it had 164 hp at 9,500).
- Accuracy 0.2205 → 0.2188 s over 252 runs (bias −0.0033 → −0.0043 s);
  big-bore road 0.2283 → 0.1954 s, cruiser 1300+ 0.2749 → 0.2578 s,
  cruiser 700–1300 0.3327 → 0.3261 s. Reference times unchanged. Surrogate v2.39. Details:
  `reports/rev_limits_2026_12.md`.

### Added — inSella 0-400 m tests of singles, adventure bikes and mid twins (2026-12-15)
- 16 tests from inSella (Italy), each page read twice, the second time
  blind (`scripts/insella_tests.json`, guard `tests/test_insella_tests.py`):
  13 BENCHMARKS rows and 3 second tests (Ninja 400, CB500F, V-Strom
  800DE). 11 bikes are scored for the first time (KTM Duke 390 2013-16 and
  390 Adventure, Royal Enfield Himalayan 411 and 450, Guerrilla 450 and
  Hunter 350, Transalp, Tiger 900 Rally, V85 TT, Tuareg 660, Tenere 700);
  the Speed 400 is scored on a measured test instead of an estimate.
- A row timed over a standing 400 m (label "0-400 m") is scored on the
  sim's 400 m split (`sweep_lib.distance_for_source`, `timed_split`); the
  sweep, the cluster and epoch tuners and the benchmark review read it so.
  inSella's runs are timed from first motion (timing basis
  `onboard_logger`: an on-board logger from standstill, no start beam).
- `sweep_lib.NOT_SAME_MACHINE` keeps the Tenere 700 World Raid (15 kg
  heavier) off the Tenere 700's tests.
- Accuracy 0.2108 s over 241 bikes → 0.2205 s over 252 (allowed
  regression: the new bikes average 0.39 s; the 241 scored before go to
  0.2103 s). Singles, and both mid-twin classes, now have a noise floor.
  Details, per-bike leads and a proposal for 0-100 km/h and 0-1000 m as
  unscored secondary checks: `reports/insella_tests_2026_12.md`.

### Fixed — parts act only through their mechanism; one part per slot everywhere (2026-12-15)
- The sim routes, the chat agent and the CLI now build a bike the way the
  optimizer does (`motoquant/parts/build.py`): one part per physical slot,
  the first requested wins and a later one is reported as `slot_taken`, and
  one canonical apply order. `GET /api/parts` sends each part's `slot`; the
  web picker uses it. Fuel controllers share the engine-map slot with ECU
  flashes; race heads, CDIs, power-valve controllers and steering dampers no
  longer block an ECU tune.
- A rear-tyre swap scales grip by the ratio of the new tyre to the bike's OEM
  rear tyre. Fitting the bike's own tyre used to change its time on 470
  bikes (up to 0.37 s quicker, 0.67 s slower).
- 44 parts lose an effect with no physical path (`scripts/patch_2026_12_15_mod_physics.py`,
  folded into the seed): steering dampers that set the launch rpm, shocks
  that changed grip or ride height, lowering parts at 4-6x their stated drop,
  eleven nitrous kits off the nitrous model (and a dual-stage kit at twice
  its shot), quickshifter deltas, fuel pumps/injectors/rails adding power.
  Stock times, pins and accuracy are unchanged. Write-up:
  `reports/mod_audit_2026_12.md`.

### Changed — real gearing batch 18 and two engine corrections (2026-12-10)
- A fourth sourcing pass through the manualslib mirror sites added
  manufacturer gearing for six benchmarked bikes: Suzuki B-King 2008,
  Katana 2019 and GSX-S1000 2021, Kawasaki Ninja ZX-6R 2009 and ZX-10R
  2004, and Yamaha YZF-R15 V3 2018 (a citation for figures the row already
  carried). An independent checker re-read every page blind. 328 of 534
  bikes are now sourced.
- Ducati Multistrada V4 RS: 1103 cc, 81 x 53.5 mm, 180 hp at 12,250 rpm and
  118 Nm at 9,500 rpm from Ducati's technical data (the row carried the
  1158 cc engine). KTM 990 RC R: 947 cc, 126.1 hp, 103 Nm and the sport
  category from KTM's specification page (the row carried 889 cc figures).
- The band-median primaries for bikes with no gearing document are
  regenerated from the larger sourced set (`tests/test_band_primary.py`):
  singles under 200 cc 3.2614 → 3.25, three- and four-cylinder bikes
  under 800 cc 1.8975 → 1.9 and above 1.637 → 1.634.
- Accuracy 0.2103 → 0.2108 s (bias +0.0011 → +0.0002 s), recorded under the
  owner's apply-now policy. Most of the dip is the 990 RC R's single
  road-test row. Surrogate v2.38. Details: `reports/gearing_sourcing_2026_12.md`,
  batch 18.

### Changed — Cycle World rows are the printed tests (2026-12-10)
- 34 Cycle World road tests read twice from the magazine archive, the second
  read blind (`scripts/cycle_world_tests.json`). The bare "Cycle World YYYY"
  rows from 2015-2022 were not the printed tests: GSX-R1000 2017 9.95 -> 10.44 s
  (the test bike was the 1000R), S 1000 RR 2019 9.85 -> 10.35, M 1000 RR
  9.80 -> 10.43, RSV4 Factory 10.05 -> 10.43, MT-10 10.35 -> 10.77, R1 2015
  10.10 -> 9.83, Nightster 11.99 -> 12.52 s. Three missing traps added (VMAX
  1700, CBR954RR, FJR1300) and five traps corrected (Z900 was the FZ-09's,
  Z1000's came from the horsepower line). Three rows of modified bikes removed
  (S 1000 RR 2015 and R1M 2015 GPS runway runs on race ECUs, 1098 2007 with
  the Termignoni kit). Z900, K1600 GT and GT650R carry the tested year; the
  2020 Z900 borrows the 2017 test through `SAME_PLATFORM_FALLBACKS`, which now
  also takes a `(make, model, year_from)` key. 251 benchmarks, 241 matched;
  the benchmark review releases the FZ25 (2017) row as its reference set
  changes.
- 20 rows carry the test bike's weight (full tank, or "dry" plus the printed
  tank) and rear-wheel dyno power as conditions; the RD350 also its printed
  weather, half tank and rider. 100 tests carry stated conditions.
- Accuracy 0.2003 -> 0.2103 s, recorded as an allowed regression: the old
  rows were rounded figures that sat closer to the sim than the tests. Trap
  error 4.20 -> 4.10 km/h. Litre sport 195 hp+ 0.133 -> 0.204 s. The
  2019-2022 tests run 0.3-0.57 s slower than the sim with the trap close.
  The Nightster post carries a correction. Write-up:
  `reports/cycle_world_tests_2026_12.md`.

### Added — three more Indonesian Racelogic tests (2026-12-10)
- GridOto's XSR155 (17.7 s @ 111.5 km/h), Otomotif's 2021 CB150R
  StreetFire (18.5 s @ 107.2 km/h, 15.01 hp at the wheel) and Otomotif's
  2014 YZF-R15 V2 (18.5 s, 65 kg tester, 14.29 hp at the wheel), each read
  twice, for catalog bikes that had no benchmark. Accuracy 0.2013 -> 0.2003 s
  over 245 runs; entry 150-200 0.560 -> 0.512 s, commuter under 150
  0.212 -> 0.175 s. The small-bike launch lead of the previous pass does not
  hold across the 17 first-motion tests; physics unchanged.
  `reports/noise_floor_2026_12.md` section 10.

### Changed — Indonesian tests simulated as they were run (2026-12-10)
- Otomotif put its test bikes on a Dynojet 250i before the Racelogic runs.
  The rear-wheel power of six of them (R25, MT-25, ZX-25R, Apache RTR 200
  4V, Pulsar NS200, R15M) and the 57 kg tester of the Apache/NS200
  comparison are now row conditions (`scripts/benchmark_conditions.json`,
  each read twice). 77 tests carry stated conditions.
- Accuracy 0.2050 -> 0.2013 s; entry 200-300 0.333 -> 0.226 s (0.08 s from
  its floor). The printed trap speeds agree (ZX-25R 154.8 against 153.6 km/h).
  Entry 150-200 0.540 -> 0.560 s and the small fours 0.249 -> 0.290 s are
  recorded as allowed regressions. Write-up:
  `reports/noise_floor_2026_12.md`, section 9.

### Changed — entry classes: new measured rows, band primaries, smaller power uplift (2026-12-10)
- Data, each figure read twice: four trap speeds that no source printed are
  removed (Pulsar NS200 2012, Apache RTR 200 4V, MT-15, Diavel V4); three
  Indonesian Racelogic tests of unbenchmarked bikes are added (Ninja RR Mono
  250, CBR150R, R15M) and second tests of the MT-25 and CBR250R. 251
  benchmarks, 242 matched.
- A bike that prints its own gearbox ratios but no primary reduction, with
  no gearing document and no Tier-1 entry, took the Tier-2 category primary
  (1.85-1.9, a 600-class value) even on 150 cc singles whose documented
  siblings run 2.8-3.7. It now takes the median primary of the documented
  gearboxes in its band (stroke, cylinders, displacement:
  `importer._SOURCED_PRIMARY_BANDS`, checked against `sourced_gearing.py` by
  `tests/test_band_primary.py`). The gearing plausibility gate flags 25
  bikes instead of 93.
- With realistic gearing the small-engine claim uplift on synthetic curves
  was too strong: `_CLAIM_LADDER_LT22` 1.13 -> 1.05 and `_LT30` 1.10 -> 1.05
  (flat optimum 1.03-1.06 on measured rows, on both time and trap speed).
- Accuracy 0.2038 -> 0.2050 s over 242 runs (like for like on the 236 old
  rows 0.2039 -> 0.2046), recorded with an allowed regression: two-strokes
  0.320 -> 0.255 s, entry 200-300 0.379 -> 0.333 s, commuter 1.05 -> 0.21 s;
  entry 150-200 0.503 -> 0.540 s, singles 0.337 -> 0.369 s and 300-500
  twins 0.245 -> 0.267 s, where the litre primary had hidden a fast bias
  (Pulsar NS200 2012, SR400, Duke 200/250). Pins unchanged. Write-up:
  `reports/noise_floor_2026_12.md`, section 8.

### Added — each class is aimed at its own noise floor (2026-12-10)
- Owner decision: a class's target is the error a perfect simulator would
  still score against its rows, not a flat 0.1 s. `make accuracy` prints
  each class's floor and gap, and the baseline records them (reported, not
  gated). One measured pass carries about 0.171 s of noise, taken from 20
  pairs of tests of the same bike.
- 195 hp+ is at its floor, sport twins +0.008 s, 600-1000 cc +0.023 s.
  The large gaps are entry 150-300 cc, two-strokes, cruisers and big-bore
  road. Singles, adventure and mid twins need measured rows before they
  can be judged. Write-up: `reports/noise_floor_2026_12.md`, section 7.

### Changed — a bike tested twice is scored against the mean of its tests (2026-12-09)
- One magazine pass carries about 0.15 s of noise of its own
  (`reports/noise_floor_2026_12.md`). A bike timed separately by two or more
  measured sources (weight 0.7 and up, in its model years) is now scored
  against the source-weighted mean of their tests, each simulated under its
  own timing convention and stated conditions; the same pass printed twice
  counts once (`phys_weighted_sweep.tests_for`). Owner decision; accuracy
  metric version 4.
- 16 of Motorcyclist's "Hard Numbers" passes are second tests
  (`scripts/validation_sweep.SECOND_TESTS`), simulated at Los Angeles County
  Raceway (2,710 ft), corrected to sea level with the NHRA altitude table,
  at the magazine's scale weight (`motorcyclist-lacr` in
  `scripts/benchmark_conditions.json`). Its dyno figures are not used.
- Headline 0.2045 s → **0.2038 s** over 236 matched runs; 600-1000 cc sport
  0.161 → 0.159 s, sport twins 0.148 → 0.144 s, big-bore road 0.203 →
  0.231 s (Motorcyclist's VMAX 1200 pass is 0.51 s slower than Cycle
  World's). No physics, catalog or pin changes.

### Changed — published kerb weights for dry-built bikes (2026-12-08)
- 130 more catalog bikes take a kerb weight their maker or a magazine
  printed, each read twice (a first read with the verbatim line and a blind
  second read of the same page) and normalised to a full tank
  (`scripts/published_kerb_weights.json`, applied by
  `scripts/apply_kerb_weights.py`). 8 more take Sport Rider's scale weight.
  29 bikes that stored a cited kerb weight next to a dry figure derived from
  it are built from the kerb weight (`scripts/dropped_derived_dry.json`).
  Dry-built bikes 222 → 87.
- Many stored "dry" figures were kerb figures already, so those bikes were
  too heavy; others were true dry figures well short of the running bike.
  The 130 moved by 0 kg on average, from 29 kg lighter to 104 kg heavier.
- Headline 0.2049 s → **0.2043 s** over 236 matched runs; singles 300 to
  500 cc, cruisers 1300+ and small-cc fours got worse on the sourced weights
  (recorded with `ALLOW_REGRESSION`). Surrogate v2.36, the regression
  snapshot, the stock leaderboard, the benchmark holds and the catalog
  database are regenerated. No physics, class parameter or pin changes.
  Write-up: `reports/kerb_weights_published_2026_12.md`.
- Second batch the same day: 5 more bikes (Svartpilen 125/250, RC 390,
  Benelli 302R, Superveloce 1000 Serie Oro), headline 0.2043 → 0.2045 s
  (mid twins 300 to 500 cc worse on the 302R's lighter sourced weight);
  surrogate v2.37.

### Changed — measured kerb weights, the test bike as measured, and a retune that moved nothing (2026-12-08)
- 54 catalog bikes take the full-tank weight Sport Rider read off its scale
  as their kerb weight (`scripts/measured_kerb_weights.json`). They stored a
  maker's claimed dry weight, to which the importer added fluids, and were
  13.6 kg too light on average (GSX-R1000 2007 and Monster 1200: 30.7 kg).
  Their simulated times change; surrogate v2.35, the regression snapshot,
  the stock leaderboard and the catalog database are regenerated.
- The 52 Sport Rider benchmark rows are simulated with the test bike's own
  scale weight and rear-wheel dyno power (`bike_wet_mass_kg`,
  `wheel_power_hp` in `scripts/benchmark_conditions.json`, each naming the
  row of `scripts/sport_rider_tables.json` it comes from). The sweep reports
  a third scoring level, `test_day`: the stated day with the catalog's bike.
- Headline 0.2092 s → **0.2049 s** over 237 matched runs, bias −0.026 →
  +0.006 s; finish speed 4.67 → 4.35 km/h, bias +1.41 → +0.04 km/h. Sport
  twins 0.185 → 0.150 s, big-bore road bikes 0.222 → 0.195 s, 600 to 1000 cc
  sport 0.152 → 0.160 s. Recorded with `make accuracy-update`.
- `scripts/tune_known_conditions_2026_12.py`: a cross-validated class retune
  on the new scoring, weighted toward rows with stated conditions. No class
  moves. The two candidates that passed cross-validation each fitted one
  group of tests at another's expense, and the script now refuses that. The
  launch constant was re-scanned and stays at 0.80.
- No physics, class parameter or pin changes. Write-up:
  `reports/measured_bike_2026_12.md`.

### Changed — benchmarks are simulated under their stated test conditions (2026-12-08)
- Until now every benchmark was simulated on one generic day (sea level,
  25 °C, a 75 kg rider, a full tank) whatever its source said about its own
  test. `scripts/benchmark_conditions.json` records what sources state, with
  the quoted passage and two reads for each entry, and
  `scripts/benchmark_conditions.py` applies it: the bike is simulated under
  the stated conditions and the result takes the correction the publisher
  applied to its own pass. 58 rows so far: Sport Rider at its 2,000 ft track
  with NHRA altitude factors (issues to 2010) and at Fontana or Buttonwillow
  uncorrected (from 2011), Cycle World at its 2,600 ft site (2008 to 2011)
  and at California Speedway, and three Otomotifnet tests that state the
  tester's weight.
- A strip-timed row's finish speed is compared with the simulation's average
  over the last 66 ft, which is what a strip's speed trap prints
  (`sweep_lib.trap_66ft_kmh`).
- Seven legacy benchmark values replaced by the figures their sources print,
  each read twice: Hayabusa 2008 (9.75 s @ 147.02 mph, Cycle World 3/08),
  GSX-R750 2005 (10.39 s @ 136.28 mph, Cycle World 7/04), VMAX 2009
  (10.26 s), CBR954RR 2002 (10.32 s), CBR250RR 2017 (14.7 s), and the
  estimated trap speeds of the YZF-R25 and MT-25 removed.
- Weighted ET error 0.2173 → 0.2092 s over 237 runs, bias +0.0009 →
  −0.0260 s; trap error 4.78 → 4.67 km/h. Scored on the generic day the same
  rows give 0.2159 s, kept in the sweep report (`conditions_generic`,
  `conditions_delta`) and in the accuracy baseline (`generic_day`). The
  Sport Rider 2,000 ft rows go from 0.201 to 0.170 s and from +0.114 to
  −0.015 s bias. Accuracy metric version 2. No physics, class parameter or
  pin changed; no reference-day simulated time moved.
- `scripts/sport_rider_tables.json`: Sport Rider's two archive tables as
  printed (376 timed runs; 400 dyno and scale-weight rows), each transcribed
  twice. Against its scale, the 57 catalog bikes built from a maker's claimed
  dry weight are 13 kg light on average; the 12 that carry a published kerb
  weight agree within about 1 kg.
- `scripts/accuracy_tracker.py`, `scripts/gen_accuracy_viz_data.py` and
  `scripts/tune_cluster_knobs.py` score the same way. Write-up:
  `reports/test_conditions_2026_12.md`.

### Changed — real gearing batch 17 and the closing gearing report (2026-12-07)
- KTM 1390 Super Duke R EVO 2024 in `motoquant/scraper/sourced_gearing.py`
  from its own 2024 owner's manual (no benchmark, so scored accuracy is
  unchanged). Surrogate v2.34.
- `reports/gearing_final_report_2026_12.md` closes the gearing-sourcing
  work: 322 of 534 bikes on manufacturer documents, what real gearing did
  to each class on the same physics and corpus, where the simulation still
  misses and what the physics-core work should look at next, plus the
  held bikes, pin findings and catalog questions.

### Changed — real gearing from manufacturer documents, batch 16 (2026-12-07)
- 3 more bikes in `motoquant/scraper/sourced_gearing.py` from a third,
  targeted pass over bikes whose documents were partial or held, each figure
  re-read on its cited page by an independent checker: Ducati Multistrada V4
  RS 2024 (Ducati's V4 RS catalogue), BMW F 850 GS 2018 (German rider's
  manual, with BMW's US press release printing the same ratios) and Husqvarna
  Svartpilen 401 2020 (2020 owner's manual).
- Only the Multistrada V4 RS carries a benchmark: −0.527 → −0.375 s, so the
  weighted ET error moves 0.2177 → 0.2173 s (bias +0.0009 s) over 237 runs
  and the adventure class 0.266 → 0.250 s. Surrogate v2.33.

### Changed — real gearing from manufacturer documents, batch 15 (2026-12-07)
- 13 more bikes in `motoquant/scraper/sourced_gearing.py` from a second full
  research pass over every catalog bike still without a document, each figure
  re-read on its cited page by an independent checker: Suzuki GSX-R1000 2007
  (K7 export service manual), Honda CBR600RR 2024 (US owner's manual, which
  keeps the 2.750 first gear the Japanese release changed), KTM 390 Duke 2023,
  Husqvarna Vitpilen 401 2020, Yamaha Super Tenere XT1200Z 2014, Kawasaki
  Versys 1000 SE 2022, Aprilia Tuareg 660 and Shiver 900, BMW G 310 GS,
  Triumph Bonneville T100, Buell XB12R Firebolt 2004 (belt), Harley-Davidson
  Breakout 117 (belt) and Indian Chieftain Dark Horse (belt).
- Only the GSX-R1000 2007 carries a benchmark: +0.285 → +0.294 s, so the
  weighted ET error moves 0.2176 → 0.2177 s (bias +0.0005 s) over 237 runs.
  Its top speed moves from 306.9 to 289.6 km/h against a published 293, and
  the top-speed error falls from 11.2 to 11.1 km/h. Surrogate v2.32.

### Changed — real gearing from manufacturer documents, batch 14 (2026-12-06)
- 8 more bikes in `motoquant/scraper/sourced_gearing.py` from follow-up on
  open leads, each figure re-read on its cited page by an independent
  checker: KTM 1190 RC8 R 2009, 790 Adventure, 690 SMC R and 1290 Super
  Adventure R (owner's manuals), BMW M 1000 RR 2025 (BMW's US release) and
  G 310 R (BMW rider's manual), Triumph Bonneville T120 (owner's handbook),
  Suzuki GSX-R125 (export sheets for primary and final, the Japanese sheet of
  the same generation for the gears).
- Catalog fix: the 1190 RC8 R row carried the base RC8's 1148 cc engine; the
  2009 RC8 R manual prints 1195 cc, 105 x 69 mm.
- The 790 Adventure moves from −0.23 to −0.16 s and the RC8 R from +0.07 to
  +0.08 s. With the 790's new time the automated benchmark review also holds
  the Africa Twin Adventure Sports row (12.70 s at 166 km/h, the figures of
  the already-held Africa Twin row), so 237 runs are scored: weighted ET
  error 0.2187 → 0.2176 s, bias −0.0011 → +0.0004 s, 132 within 0.20 s.
  Surrogate v2.31.

### Changed — real gearing from manufacturer documents, batch 13 (2026-12-06)
- 16 catalog bikes without a drag-strip benchmark (15 entries) in
  `motoquant/scraper/sourced_gearing.py`, each figure re-read on its cited
  page by an independent checker: Honda CB650F 2014 and CB Hornet 160R,
  Yamaha Tenere 700 (export service manual), Suzuki GSX-S125, BMW F 900 R and
  F 900 XR, BMW R 18 (shaft 3.091, replacing an estimated 2.75 bevel), KTM 990
  Duke, Harley-Davidson Pan America 1250 and Low Rider ST (belt), Hero Xpulse
  210 (printed final reduction, no teeth), Royal Enfield Bullet 500 (export
  EFI), Indian 101 Scout (belt), Ducati Diavel 1260 S and 996 Biposto, MV
  Agusta Brutale 800 Dragster.
- No benchmarked bike moves, so the weighted ET error stays 0.2187 s. Top-speed
  error 11.8 → 11.2 km/h: the 996 Biposto's simulated top speed goes from
  208 to 266 km/h against a published 259. A chain entry may now carry a
  printed final reduction with no teeth, as shaft and belt entries do.
  Surrogate v2.30.

### Changed — real gearing from manufacturer documents, batch 12 (2026-12-06)
- 7 more benchmarked bikes in `motoquant/scraper/sourced_gearing.py`, each
  figure re-read on its cited page by an independent checker: Yamaha YZF-R1
  2002 (5PW service manual), Suzuki GSX-S1000GT (Suzuki Italia sheet and the
  US 2022 specification) and SV650X (export product information for primary
  and final, the Japanese sheet of the same generation for the gears),
  Aprilia Tuono 1000 R 2006 (owner's manual), BMW M 1000 R (US 2023 release,
  UK technical data, MY2025 press kit), KTM 1290 Super Duke R 2022 and RC 390
  Gen 3 (owner's manuals of the same generation).
- Weighted ET error 0.2185 → 0.2187 s (bias −0.0011 s); no class crosses the
  regression gate. The FJR1300 2013 row needs splitting (the 2013 manual is a
  five-speed, the row says six); it and the other holds are listed in
  `reports/gearing_sourcing_2026_12.md`. Surrogate v2.29.

### Changed — real gearing from manufacturer documents, batch 11 (2026-12-06)
- 71 more bikes (63 entries) in `motoquant/scraper/sourced_gearing.py`, each
  figure re-read on its cited page by an independent checker, with an
  export-market or generation check where the document was Japanese, a later
  model year or another market: Ducati (8 models), EBR 1190RX,
  Harley-Davidson Iron 883 and Forty-Eight, Hero (3), Honda (6, from RC213V-S
  to Monkey 125), Husqvarna Svartpilen 125, Indian Chief and Challenger
  families (5), Jawa (3), KTM (5), Kawasaki (13), MV Agusta Dragster 800 RR,
  Moto Guzzi V85 TT and V100 Mandello S, Royal Enfield (4), Suzuki (4), TVS
  Ronin 225, Triumph (6), Yamaha YZF-R15 V1 and YZF-R6 (2017), BMW K1600 GT
  and S1000R (2021), Aprilia RSV Mille and Tuono V4 1100. Where a handbook
  was inconsistent (Daytona 675 and 2007 Street Triple first gear, Speed
  Triple 1050 rear sprocket), Triumph's parts catalogue settled it.
- The Hero Glamour 125 is a five-speed in the catalog (was four). The shaft
  `final_ratio` test bound rises to 4.5 for the Moto Guzzi V85 TT's 8/33.
- Weighted ET error 0.2192 → 0.2185 s (bias −0.0014 s); 15 of the 71 bikes
  are benchmarked. Mid twins 500-700 rise 0.2390 → 0.2634 s because the
  V-Strom 650 runs its documented gearing (+0.21 → +0.31 s), accepted under
  the owner's apply-now decision. The gearing plausibility gate flags 103
  bikes (was 115). Top-speed error unchanged at 11.7 km/h. Holds and their
  next steps are listed in `reports/gearing_sourcing_2026_12.md`. Surrogate
  v2.28.

### Fixed — wheel-dyno power, launch clutch heat, curve gate (2026-12-02)
- **A dyno curve measured at the wheel delivers its own power.** The engine
  path multiplied every curve by the rated-power factor (0.961 on the
  reference day), which belongs to manufacturers' crank figures only. The
  three reference bikes, the bikes on a library curve and every imported
  dyno run were 3.9 % short. Against published tests the 23 benchmarked
  bikes on a wheel curve were 0.14 s slow and 1.5 km/h low at the finish
  line while the other 212 were unbiased; they are now 0.02 s slow and
  1.0 km/h high.
- **Launch clutch heat follows the torque the clutch passes.** It was
  charged at the engine's full torque while the wheelie cap let only part of
  it through, so more power faded the clutch sooner and launched worse. A
  curve scaled from 0.90 to 1.03 now gets quicker at every split.
- **A library wheel curve may not peak above the rated crank power.** The
  gate was 10 % above it. BMW S1000R 2021 (168.5 hp at the wheel against
  165 hp rated), Ducati 1199 Panigale 2012 and KTM 1290 Super Duke R 2022
  go back to curves built from their rated figures; their errors go from
  −0.20, −0.07 and −0.14 s to −0.04, +0.01 and +0.01 s, and the Panigale's
  finish-line speed from 18 km/h high to 9 km/h high.
- **Reference times re-pinned**: K5 10.1687 → 10.0941 s, R1 10.2077 →
  10.1380 s, Hayabusa 10.1824 → 10.1133 s. 35 catalog bikes move.
- **The reference bikes' published times are corrected.** The site and the
  code said 9.97 s (Cycle World), 10.30 s (Sport Rider) and 10.40 s (Cycle
  World). The tests the magazines printed are 9.79 s @ 148.4 mph (Sport
  Rider 5/05), 9.86 s @ 147.0 mph (Sport Rider 3/07) and 9.86 s @ 145.80 mph
  (Cycle World 6/99), each read twice. The sim is 0.30, 0.28 and 0.25 s
  slower. `scripts/reference_bike_sources.json` holds what was read and
  `tests/test_benchmark_sources.py` checks the code against it.
- **Accuracy**, on the catalog with gearing batch 10. Weighted ET error
  0.2263 → 0.2192 s, bias +0.010 → −0.002 s; finish-line speed error 4.88 →
  4.81 km/h; within 0.10 / 0.20 / 0.50 s: 71 / 127 / 211 → 78 / 131 / 212
  of 238. Litre sport 600-1000 0.1906 → 0.1780 s, big-bore road 0.2385 →
  0.2264 s. No class parameter changes, and `LAUNCH_WHEELIE_CONTROL` stays
  at 0.80 (0.2249 s at 0.78, 0.2192 s at 0.80, 0.2214 s at 0.82).
- Rust core mirrors the clutch change (schema 6 unchanged, parity
  bit-identical). Surrogate v2.27. Write-up:
  `reports/wheel_dyno_power_2026_12.md`; traps T32 and T33.

### Fixed — benchmark rows that did not match their source (2026-12-01)
- **Every row that names Sport Rider now carries what Sport Rider printed.**
  The 53 such rows were compared with the magazine's performance archive,
  read twice. 14 rows carried rounded or mixed figures up to 0.47 s from the
  test (GSX-R 1000 2007: 10.00 s, the test is 9.741 s; CBR1000RR 2008:
  10.20 s, the test is 9.73 s) and now carry the archive's time and speed.
- **Two rows cited tests that do not exist.** The "Sport Rider 2021"
  Hayabusa row is removed (the magazine closed in 2017), and the "Sport Rider
  2017" Fireblade SP row is replaced by a MotoStatz run at aggregator weight.
- **TL1000R and Ninja 1000** carry the archive test in place of figures that
  could not be traced. The Ninja 1000 row had a time from one source and a
  finish-line speed from another.
- **Accuracy.** No simulated time changes. Matched runs 240 → 238; weighted
  ET error 0.2129 → 0.2272 s, bias +0.009 → +0.011 s; finish-line speed
  error 5.09 → 4.90 km/h. Litre sport 600-1000 0.1563 → 0.1906 s. The
  approximate rows sat closer to the sim than the real tests do. The
  benchmark review's spreads moved with the corrected rows: two holds
  released (Africa Twin Adventure Sports, Pulsar NS 200 2017), two added
  (Tiger 900 GT Pro, Daytona 660).
- **`LAUNCH_WHEELIE_CONTROL` stays at 0.80**: re-scanned against the
  corrected rows (0.244 s at 0.76, 0.223 s at 0.80, 0.233 s at 0.84).
- **Guard.** `scripts/sport_rider_archive.json` holds the 52 archive rows
  the benchmarks cite; `tests/test_benchmark_sources.py` (fast tier) fails
  on a row that differs from it or is labelled with a bare year. Write-up:
  `reports/benchmark_source_check_2026_12.md`; trap T31.

### Added — automated benchmark review (2026-12-01)
- **`scripts/benchmark_review.py`** checks every bound benchmark row without
  a simulation: its time, its finish-line speed and the ratio of that speed
  to the mean speed of the run, each against a quadratic fit over the 177
  rows measured by an instrument or a magazine. A row more than 3.5 robust
  standard deviations out is flagged. An estimate or an owner's run that is
  flagged is **held** (`scripts/benchmark_holds.json`) and
  `sweep_lib.bind_benchmark_for_record` no longer scores it; a measured row
  that is flagged is advisory and still scores.
- **22 bindings held, 5 advisory.** The held rows are times made as
  "0-100 km/h x 1.6" (Classic 350, XPulse 200, the Pulsar 200s and 250s),
  top speeds in the finish-line speed column (NC750X, CB750 Hornet,
  Tracer 7) and four owner timeslips far below the bike (Versys 1000,
  Africa Twin).
- **Accuracy.** No simulated time changes. Matched runs 262 → 240; weighted
  ET error 0.2362 → 0.2129 s, bias −0.007 → +0.009 s; unweighted error
  0.3609 → 0.2307 s. Adventure 0.4527 → 0.2657 s, singles 300-500
  0.5435 → 0.3058 s, entry 150-200 0.6389 → 0.5347 s, entry 200-300
  0.4422 → 0.3882 s. The figures with the held rows scored stay in
  `reports/acc_final_2026_12_01_benchmark_review.json`.
- **Gate.** `make benchmark-review` runs in `make check`, `make health` and
  CI and fails when the holds file differs from what the reviewer computes.
  Write-up: `reports/benchmark_review_2026_12.md`; trap T30 in
  `docs/KNOWN_TRAPS.md`.
### Changed — real gearing from manufacturer documents, batch 10 (2026-12-02)
- 11 more bikes in `motoquant/scraper/sourced_gearing.py`, each figure
  re-read on its cited page by an independent checker: BMW M 1000 XR (launch
  press kit), R 1300 R and R 12 nineT (press kits, shaft drive); BSA Gold
  Star 650 (export owner's manual); Bimota Tesi H2 (owner's manual, ratios
  from the printed teeth); CFMoto 300NK, 300SR, 450NK, 450SR, 800NK and
  800MT Sport (owner's manuals).
- None of the 11 has a published quarter-mile benchmark, so the weighted ET
  error is unchanged at 0.2353 s. Top-speed error 11.4 → 11.5 km/h: the
  Tesi H2 now tops out at 289 km/h against a claimed 299 km/h on Bimota's
  shorter 18/44 final drive. Surrogate v2.26.

### Changed — real gearing from manufacturer documents, batch 9 (2026-12-01)
- 5 more bikes in `motoquant/scraper/sourced_gearing.py`, each figure
  re-read on its cited page by an independent checker: Harley-Davidson
  Sportster S (belt, from H-D's MY2021 spec sheet; the EU specs page prints
  the same primary and overall ratios); Honda NSR250R SP (1990, Honda's
  Japanese release: the SP was sold only in Japan); Triumph Tiger 900 GT Pro
  (2024 handbook) and Daytona 660; Royal Enfield Classic 650 (UK owner's
  manual).
- Weighted ET error 0.2362 → 0.2353 s on the new physics core, bias
  −0.008 s. Two-stroke fell 0.034 s (the NSR250R SP was 2.2 s slow on its
  old gearing, now 0.67 s); mid twins 500-700 rose 0.0024 s from the
  Classic 650, accepted under the owner's apply-now decision. Surrogate
  v2.25.

### Changed — physics core: tyre slip and one launch constant (2026-12-01)
- **Tyre longitudinal slip.** The run loop reads the slip ratio off the
  rising branch of the tyre's Magic Formula curve
  (`TireModel.slip_at`). The driven wheel and the engine turn `1 + kappa`
  faster than the road speed gives, and `kappa / (1 + kappa)` of the wheel
  power is lost in the contact patch, on crank and chassis-dyno curves
  alike. A 0.2 m tyre relaxation length (`TYRE_RELAXATION_LENGTH_M`) lets
  the slip follow the force. The launch clutch now locks from above only.
- **One launch constant.** `LAUNCH_WHEELIE_CONTROL = 0.80` of the wheelie
  ceiling is held while the launch clutch slips, on every bike. It replaces
  the twelve fitted `CategoryProfile.wheelie_margin` values (now 1.0, a
  multiplier on the constant) and the sport-twin `launch_rpm_factor` 0.475.
  Class grip values are untouched.
- **Accuracy** (262 runs): weighted ET error 0.2434 → 0.2362 s, bias
  −0.051 → −0.007 s; trap error 6.19 → 5.28 km/h, trap bias +3.88 →
  +1.08 km/h; top-speed error 12.5 → 11.4 km/h. Eight classes improve.
  Five dip by more than the tracker's tolerance and are recorded as
  accepted until the retune that follows the sourced-gearing work: mid
  twins 500-700 (0.1375 → 0.2366 s), touring (0.1227 → 0.1859 s),
  two-stroke (0.3242 → 0.3619 s), mid twins 300-500 (0.2085 → 0.2408 s)
  and cruiser 1300+ (0.2212 → 0.2405 s).
- **Reference pins move by design**: K5 10.0436 → 10.1687 s, R1 10.1092 →
  10.2077 s, Hayabusa 10.1100 → 10.1824 s. The K5 band in
  `tests/test_validation.py` is ±0.25 s around 9.97 s.
- **Mass gate**: 2 dry-mass inversions, down from 3 (Ninja H2R, 10.3 ms;
  Ninja ZX-10RR, 0.7 ms). The Panigale V4R and Streetfighter V4 are
  monotone.
- Track prep and slick tyres now give a small gain on every bike, because
  they cut the slip loss.
- Resolved-config schema 6 (`tire.slip_peak`, `slip_lin`, `slip_span`,
  `relaxation_length_m`; `wheelie.margin_window_m` removed); native and
  browser engines rebuilt, parity fixtures and every cache regenerated.
  Surrogate v2.24.
- Write-up with the scan of the constant, the class table and the ideas
  that were tried and dropped: `reports/physics_core_2026_12.md`.

### Changed — real gearing from manufacturer documents, batch 8 (2026-12-01)
- 20 more bikes in `motoquant/scraper/sourced_gearing.py`, each figure
  re-read on its cited page by an independent checker: BMW R nineT and
  S1000XR (2020); Ducati 959 and 1299 Panigale; Honda CBR600RR (2007, with
  American Honda's 42T rear for the US bike); Indian FTR 1200 S; Kawasaki
  Vulcan S, Ninja 1000 (2011) and Ninja ZX-10R (2011); Suzuki GSX-R600
  (2006) and GSX-R1000 (2003 and 2017); Triumph Street Triple 765 RS,
  Speed Triple 1050 and Tiger 900 Rally; Yamaha YZF-R6 (2008); Aprilia RSV4
  (2009 and 2021) and RS250; Hyosung GT650R. The 2017 GSX-R1000 takes its
  gear set from the Japanese sheet, with primary and final confirmed on
  Suzuki's export page.
- The Xtreme 160R entry no longer cites "Hunk 160R manuals": that bike was
  never found. Its figures come from the Xtreme 160R owner's manual alone.
- Weighted ET error 0.2428 → 0.2434 s, bias −0.051 s (litre-sport-195+ dip
  from the two RSV4s, now quicker on Aprilia's documented gearing, accepted
  under the owner's apply-now decision). Surrogate v2.23.

### Removed — catalog entries with no real bike behind them (2026-12-01)
- Six entries the kerb-weight work could not source, removed on the
  owner's decision: Suzuki Intruder 250 (2018-2022), TVS Apache RTR 200
  (2007-2015), Hero Hunk 160R (2022-2026) and Bajaj Pulsar NS250
  (2024-2026), for which no production model was found; Bajaj Pulsar P125
  (2024-2026), a duplicate of the Pulsar 125 under a name Bajaj never used;
  and Hero Karizma XMR 250, not on sale as of October 2026. The specs keep
  tombstone comments, and `scripts/patch_2026_12_01_remove_phantoms.py`
  (last in `RESEED_CHAIN`) removes the database rows. 537 bikes.
- TVS Apache RTR 165 RP moves to 2021-2022, the 200-unit limited edition
  TVS launched in December 2021, with its published 148 kg kerb weight and
  launch figures of 19.16 PS (18.90 hp) at 10,000 rpm and 14.2 Nm at
  8,750 rpm, read on two pages.
- The derived benchmark for the removed Apache RTR 200 (2007-2015) goes
  with it (its cited test is of the 2016+ RTR 200 4V): 262 matched runs,
  weighted ET error 0.2436 → 0.2428 s, bias −0.048 → −0.049 s. Surrogate
  v2.22.
- The Pulsar N125 vs Raider 125 vs Glamour 125 blog post no longer compares
  the Pulsar P125 and carries a correction note.

### Changed — real gearing from manufacturer documents, batch 7 (2026-12-01)
- 18 more bikes (17 entries) in `motoquant/scraper/sourced_gearing.py`, each figure
  re-read on its cited page by an independent checker: Kawasaki Z1000
  (2014), Ninja ZX-10R (2021), ZRX1200R, Ninja 400, Ninja 650 (2020),
  Z650 (2017), Z650RS, Versys 1000 (2019), Ninja ZX-4RR, W800 (2019);
  Yamaha VMAX 1200, YZF-R1 (2004), SR400 (2014); Honda NC750X (2021),
  CB1000R (2021), CB750 Hornet; Suzuki Hayabusa (2008); BMW R 1300 GS.
  The Hayabusa, CB1000R and CB750 Hornet take their gear sets from
  Japanese sheets, with the final drive confirmed on export documents.
  Weighted ET error 0.2437 → 0.2436 s. Surrogate v2.21.

### Changed — published kerb weights, batch 5 (2026-12-01)
- 13 bikes held in earlier batches now carry a cited weight, found by new
  routes (Bajaj owner's manuals, sister models sold under another name) and
  re-read by an independent checker (10 of 10 confirmed): four Bajaj, the
  Himalayan 411 (191 kg; the stored 199 kg was the later bike), Jawa 42,
  Xtreme 200S 4V, Ninja 300, Ninja RR Mono 250, HP4 Race (BMW's fully
  fuelled 171.4 kg), MT-125, FZ-S FI V3, and the Y15ZR's 115 kg as a cited
  dry figure (`reports/kerb_weights_2026_12.md`, batch 5).
- Weighted ET error 0.2432 → 0.2437 s, bias −0.049 s (entry 200-300 dip from
  the Ninja 300, now 6 kg lighter at Kawasaki's curb mass, accepted under
  the retune-after-real-data decision). Surrogate v2.20.

### Changed — published kerb weights, batch 4 (2026-12-01)
- 51 flagged bikes now carry the published kerb weight in `wet_mass_kg`,
  quoted inline and re-read on the cited page by an independent checker (52
  of 53 checked figures confirmed): 16 Royal Enfield, 2 Jawa, 3 Yezdi, 12
  Hero, 8 TVS and 10 Suzuki, Honda, Triumph, Yamaha and Kawasaki bikes
  (`reports/kerb_weights_2026_12.md`, batch 4).
- Royal Enfield's "without fuel" kerb figures (Continental GT 650,
  Interceptor 650, Meteor 350, Scram 411) get a full tank added at
  0.74 kg/L. Largest corrections: Bear 650 252 → 214 kg, Splendor Plus
  simulated 99 → 112 kg, Apache RTR 310 187 → 169 kg.
- Weighted ET error 0.2426 → 0.2432 s, bias −0.048 s (single 300-500 and
  entry 150-200 dips from lighter Royal Enfield 350s and Xpulse 200s that
  were already simulated quick, accepted under the retune-after-real-data
  decision). Surrogate v2.19.

### Changed — real gearing from manufacturer documents, batch 6 (2026-12-01)
- Export-market audit of the 18 entries taken from Japanese spec sheets:
  nine match export manuals and now cite both documents; the CBR1000RR-R
  Fireblade SP (2020) uses American Honda's 16/43 final drive instead of
  the Japanese 16/40 (`reports/gearing_sourcing_2026_12.md`, batch 6).
- Seven held bikes now carry export-confirmed gearing: CBR600RR (2013,
  US 16/42), CB1100 (2013), VFR800F (2014), NS400R, CBR954RR, Diavel V4
  (2023) and 690 Duke R (2012). Weighted ET error 0.2422 → 0.2426 s
  (cruiser 700-1300 dip from the Diavel V4, allowed under the apply-now
  decision); plausibility gate 130 → 129 flagged. Surrogate v2.18.

### Changed — published kerb weights, batch 3 (2026-12-01)
- 26 Suzuki, Triumph, BMW, Moto Guzzi and Harley-Davidson bikes the intake
  reviewer flagged now carry the published kerb (curb / wet / running-order)
  weight in `wet_mass_kg`, quoted inline and re-read on the cited page by an
  independent checker (37 of 38 checked figures confirmed). The R 1250 GS,
  R nineT and V85 TT no longer count fluids twice; the K1600 GT loses an
  unsupported 290 kg dry figure.
- Triumph published genuine dry weights after 2016 (T120, Thruxton 1200 R,
  T100, Street Twin, Speed Twin 1200, Tiger 900 Rally, Rocket 3 R). These
  keep a cited dry figure with the source's "Dry Weight" label in
  `raw_data`, which the reviewer accepts; three stored figures were wrong
  and are corrected (Tiger 900 Rally 228 → 196 kg, Speed Twin 1200
  216 → 196 kg, T100 203 → 213 kg).
- Weighted ET error 0.2424 → 0.2422 s, bias −0.046 → −0.047 s. Cruiser
  1300+ (the K1600 GT, 31 kg heavier at BMW's kerb weight) moves
  0.190 → 0.221 s, recorded as an accepted dip until the post-data retune.
  Surrogate v2.17.

### Changed — real gearing from manufacturer documents, batch 5 (2026-12-01)
- 18 more entries (19 bikes) in `motoquant/scraper/sourced_gearing.py`:
  Hero Xpulse 200, XPulse 200T; Kawasaki Ninja ZX-10R (2006, 2008); Honda
  CBR929RR, VTR1000 SP2, CBR1000RR (2004, 2008), CBR1000RR SP (2017);
  Ducati Monster 937, Panigale V2, Streetfighter V4 SP; BMW S 1000 RR
  (2015, 2019), M 1000 RR, R 1200 GS (2013); Triumph Trident 660; Yamaha
  YZF-R6 (2003, 2006). Japanese-market sheets were checked against export
  documents: the 2004 and 2008 CBR1000RR use the export figures, which
  differ. Weighted ET error 0.2393 → 0.2424 s (allowed regression);
  plausibility gate 132 → 130 flagged. Surrogate v2.16.

### Changed — real gearing from manufacturer documents, batch 4 (2026-12-01)
- 17 more entries (18 bikes) in `motoquant/scraper/sourced_gearing.py`:
  Kawasaki Ninja H2, Ninja 1000SX; Aprilia RS 660; Ducati 848 EVO,
  DesertX; BMW K1300S; Harley-Davidson Fat Bob 114; MV Agusta F4 1000 R,
  F3 800, F3 RR; Indian Scout, Scout Bobber; Buell 1125R; Benelli TNT 600i;
  Royal Enfield Continental GT 650, Interceptor 650, Shotgun 650.
  Belt-drive entries carry `"drive": "belt"`, and the tests check the drive
  type the physics runs against the document. Weighted ET error
  0.2411 → 0.2393 s; plausibility gate 133 → 132 flagged. Surrogate v2.15.
- The newest accuracy report is now picked by its `generated_at` stamp
  (`motoquant/acc_reports.py`, written by `phys_weighted_sweep.py report`)
  instead of by file name: `..._gearing_b4` sorted before `..._weights_b1`
  although it was measured later. The audit and the report tests share it.

### Changed — published kerb weights, batch 2 (2026-12-01)
- 42 Kawasaki and Yamaha bikes the intake reviewer flagged now carry the
  manufacturer's published kerb (curb / wet) weight in `wet_mass_kg`, each
  quoted inline with its source and re-read on the cited page by an
  independent checker (48 of 50 checked figures confirmed). Seven are held
  for a better source (unlabelled or conflicting figures, or a band that
  spans a weight change). The ZRX1200R keeps Kawasaki's published dry
  weight, now cited.
- ZRX1200R: Kawasaki's published five-speed gearing replaces a six-ratio
  placeholder. Ninja H2R: 305.8 hp (228.0 kW); 310 was the PS figure.
- Weighted ET error 0.2411 s (unchanged), bias −0.041 → −0.046 s. Cruiser
  1300+ (the VMAX, 22 kg lighter at Yamaha's wet figure) moves
  0.174 → 0.190 s, recorded as an accepted dip until the post-data retune.
  Surrogate v2.14.

### Changed — published kerb weights, batch 1 (2026-12-01)
- 54 Honda and Bajaj bikes the intake reviewer flagged now carry the
  manufacturer's published kerb (curb / wet / ready-to-ride) weight in
  `wet_mass_kg`, each quoted inline with its source and re-read on the
  cited page by an independent checker. Most stored "dry" figures were kerb
  minus fuel or unsourced, 8–25 kg under the published figure; the CB300R
  was 24 kg over. The Blackbird keeps Honda's 223 kg dry figure and loses an
  estimated wet figure.
- Intake reviewer: a kerb-only maker's "dry" figure reads as dry only three
  quarters of the fluid payload below its peers' median (was half), and a
  figure whose source label says wet or without fuel is left to the label
  check. Ten more bikes are flagged for the next batches.
- Weighted ET error 0.2409 → 0.2411 s, bias −0.038 → −0.041 s. The single
  commuter run (Grom) moves 0.881 → 1.179 s, recorded as an accepted dip
  until the post-data retune. Surrogate v2.14.

### Changed — real gearing from manufacturer documents, batch 3 (2026-12-01)
- 18 more entries (25 bikes) in `motoquant/scraper/sourced_gearing.py`
  from a second checking round: Ducati Streetfighter V4/V4 S, Panigale V4,
  1098; MV Agusta Superveloce/F4 RC; Kawasaki ZZR1400, ZX-12R, Z900 (2025),
  Ninja 1100SX, H2R, Versys 650, ZX-6R (2024); Yamaha MT-01, YZF-R1/R1M,
  XSR700, MT-09/SP, XSR900; Honda CBR650R family; Suzuki Bandit 1250.
  Weighted ET error 0.2410 → 0.2409 s; plausibility gate 135 → 133 flagged.
  The sourced-gearing sanity bound now admits the MT-01's 2.7 top-gear
  reduction. Surrogate v2.12.

### Changed — real gearing from manufacturer documents, batch 2 (2026-12-01)
- 25 more entries (29 bikes) in `motoquant/scraper/sourced_gearing.py`:
  Ducati, MV Agusta, Honda, Kawasaki, Yamaha, Suzuki, KTM and Husqvarna
  litre and mid bikes, each figure re-read on its cited page by an
  independent checker. Shaft-drive entries (VMAX 1700) carry the printed
  final reduction as `final_ratio`; `tests/test_sourced_gearing.py` checks
  them. Weighted ET error 0.2425 → 0.2410 s; the 700–1300 cc cruiser class
  moves 0.268 → 0.282 s (Rebel 1100), recorded under the owner's
  apply-now decision. Plausibility gate 140 → 135 flagged. Surrogate v2.11.

### Changed — real gearing from manufacturer documents, batch 1 (2026-12-01)
- New `motoquant/scraper/sourced_gearing.py`: gearing read from owner's and
  service manuals, spec sheets and press releases, each entry citing its
  document. It overrides the spec's own cassette and the lookup tables in
  `importer._build_drivetrain_from_spec`; `tests/test_sourced_gearing.py`
  guards it.
- Batch 1 applies the 53 small and mid bikes researched in November (KTM
  125–390, Honda 250–500, Royal Enfield 350/411/450, TVS, Hero, Yamaha
  R3/R25/FZ25, Suzuki Gixxer, Kawasaki Z400/Ninja 300, Triumph 400s, Bajaj
  Pulsar 150). Weighted ET error 0.2362 → 0.2425 s: the 200–300 cc class
  knobs were fitted to gearing far too tall, so the class now runs quick.
  By the owner's decision the dip is accepted and the class retune waits
  until all sourced gearing is in. The gearing plausibility gate clears 41
  bikes (181 → 140 flagged). Surrogate v2.10. Write-up:
  `reports/gearing_sourcing_2026_12.md`.
- Fix: `find_best_build`'s joint gearing re-choice could add a sprocket whose
  own gain is under the noise floor (`min_delta_et_ms`) on a 0.1 ms joint
  improvement; its pool now carries the same noise floor as the knapsack.

### Added — automated intake review (2026-12-01)
- `motoquant/scraper/intake_review.py` reviews every spec before import, so
  mined data no longer waits on a person reading a triage report. It
  normalises mass labels (kerb, curb, wet, ready to ride, without fuel, dry)
  and moves a figure filed in the wrong field; flags a dry mass from a
  manufacturer that publishes only kerb masses when it reads as the kerb
  figure against same-class peers (and fixes it for mined data); reconciles
  readings of one bike from several sources by rule (unit conversion,
  primary source or two-source majority, otherwise hold back or drop the
  field); and checks dry/kerb pairs, power-to-weight, mass against peers and
  gearing.
- The importer holds back a spec with a `reject` finding and records each
  `flag` in `data_provenance` with 0.03 less confidence. `import --spec-json`
  takes several files, reconciles them, applies the review's fixes and can
  write `--review-report`; `scripts/scrape_bike_specs.py` exports reviewed,
  fixed specs.
- `make intake-review` (`scripts/check_intake_review.py`, in CI and
  `make check`) pins the curated catalog's findings in
  `tests/data/intake_review_baseline.json`: 196 of 540 bikes are flagged
  today, 187 of them an unattested dry mass from a kerb-only manufacturer
  that reads as the kerb figure. A test also checks that the shipped
  database carries the mass each curated spec derives. No catalog data or
  simulated time changes.

### Changed — "other" class split by bike type (2026-12-01)
- The catch-all `other` physics class is split into `adventure`,
  `touring`, `cruiser_700_1300`, `big_road_1100p` and `commuter_sub150`
  (115 catalog bikes). Its one error figure (0.315 s) hid adventure bikes
  simulating 0.48 s quick and big road fours 0.20 s slow.
- No simulated time moves: each new class carries the old `other` knobs
  until it is retuned, which waits for the sourced gearing data. Per-class
  figures, per-bike residuals and the retune plan:
  `reports/class_split_2026_12_01.md`. The accuracy page, whitepaper and
  validation docs show the new classes.

### Added — accuracy tracked over time (2026-12-01)
- `reports/accuracy/baseline.json` records the simulator's accuracy against
  published quarter-mile runs (weighted mean |ET error|, bias, trap error,
  per class) at every commit, and `reports/accuracy/history.jsonl` the trend
  (backfilled from the published sweeps since July 2026).
- `make accuracy` re-measures in ~10 s on the Rust core and fails on a
  regression (overall +0.001 s, any class +0.010 s, trap +0.10 km/h, fewer
  matched runs, new simulation failures) or on a change that was not
  recorded; `make accuracy-update NOTE="..."` records one. The new
  `Accuracy` workflow runs it on every pull request and push that can move
  accuracy and uploads each commit's measurement (docs/INVARIANTS.md I10).

### Changed — bike data audit and nine new models (2026-12-01)
- 25 catalog bikes had the manufacturer's kerb (wet, full-tank) weight
  stored as dry mass, so the simulator added fuel and fluids on top and ran
  them 10–25 kg heavy. They now carry the published kerb weight, each with
  its source in the code. Also fixed: Hayabusa Gen3 / 25th Anniversary power
  (140 kW = 187.7 hp) and the 25th Anniversary's bore, stroke, wheelbase and
  front tyre; the 2025 Panigale V4's gearing and chassis figures.
- The importer derives dry mass from a published kerb mass by subtracting
  the same fluid payload it adds back (was a flat 25 kg), so a bike with only
  a kerb figure simulates at exactly kerb + rider.
- Nine 2025–2026 models: Suzuki GSX-8T and GSX-R1000R, Triumph Trident 800,
  Yamaha MT-07, Kawasaki Z900, BMW R 1300 R, Aprilia Tuono V4 Factory,
  KTM 160 Duke, Royal Enfield Scram 440 (543 bikes).
- Re-ran the round-3 tuner on the corrected data: new knobs for sport twins,
  "other" and cruisers. Weighted ET error 0.2495 → 0.2362 s, bias +0.023 →
  −0.011 s, 139 of 263 within 0.20 s (was 130); no class got worse
  (`reports/acc_final_2026_12_01.json`, `reports/data_audit_2026_12_01.md`).
- Database, regression snapshot, stock leaderboard, accuracy page data and
  the browser surrogate (v2.9, holdout ET MAE 76.6 → 71.0 ms) regenerated.
- `audit_headline_stats.py` now reads a typographic minus (−) as a minus
  sign; negative figures written with it were skipped instead of checked.

### Changed — hosting and launch (PRs #160–#166)
- The API is served from `api.motoquant.in` (#160).
- Launch hardening (#161): a fix for the deadlock that hung the API under
  concurrent requests, per-visitor rate limits behind the site proxy, page
  metadata, sitemap and `llms.txt` fixes, and the live-QA bugs (place search,
  unfinished runs, optimizer input). Next.js moved to 15.5.29.
- Live weather is fetched in the visitor's browser from Open-Meteo and sent to
  `/api/venues/resolve` as an `observed` reading, so the API no longer hits
  Open-Meteo's per-IP limit from Render's shared address (#163). The privacy
  page says what Open-Meteo receives.
- Per-IP limits on Render key on Cloudflare's `CF-Connecting-IP`, trusted
  only when the hop Render vouches for is a Cloudflare address, after stepping
  over Render's private proxy hops (#164, #166). `GET /api/whoami` shows which
  address the limits count a caller as (#165).

### Fixed — 2026-12-01 audit
- Retail price adapters matched a URL's host with `lstrip("www.")` and a
  substring test, so `web.example.com` became `eb.example.com` and
  `notamazon.in` was routed to the amazon.in adapter. They now match the
  hostname by whole labels.
- The chat agent's `web_fetch` also drops caller headers (a search API key)
  when a redirect downgrades the same host from https to http.
- `POST /api/simulate` builds its time series with one numpy slice per array
  and writes the JSON body directly, skipping FastAPI's per-value encoder
  walk. The response bytes are unchanged; the route's Python overhead falls
  by about 60 % (profiled: 1.39 M to 0.27 M function calls per 10 requests).
- The rate limiter sheds to 90 % of its key table on overflow, instead of
  re-sorting the whole table on every other request during a distinct-key
  flood.

### Removed — housekeeping
- `scripts/sweep_chunked.py`: ran the 287-bike sweep in slices to fit a 45 s
  per-command limit of an old sandbox, and nothing references it. The
  sweeps run through `scripts/validation_sweep.py` and
  `scripts/phys_weighted_sweep.py`.
- `docs/RUST_CORE.md` no longer cites a `native_parity_2026-11-03.json` that
  does not exist, and names the newest parity record.

### Changed — major-version upgrades
- Website: Next.js 16.4.6, framer-motion 14, lucide-react 1.x and recharts 3.
  Next 16 renames the `middleware` file to `proxy`, so `web/middleware.js` is
  now `web/proxy.js` (same code). lucide-react 1.0 dropped brand icons, so
  the GitHub mark is `web/components/GithubIcon.js` (the same outline). The
  `postcss` and `sharp` npm overrides are gone: Next 16 ships fixed versions,
  and `npm audit` reports none.
- sentry-sdk 3. It replaces `send_default_pii` with `data_collection`, whose
  defaults collect user info, cookies and request bodies; MotoQuant turns
  all of that off unless `SENTRY_SEND_PII=true`, and never sends chat
  prompts or replies. Traces are now streamed spans, scrubbed by
  `scrub_span` the way events are scrubbed. Log lines stay breadcrumbs and
  are not sent as Sentry Logs.
- Rust core: PyO3 0.30 (`allow_threads` is now `detach`), plus the itoa, syn
  and target-lexicon patch releases. The wasm engine and parity fixtures are
  rebuilt; the full parity sweep (`reports/native_parity_2026-12-01.json`)
  is 1,938/1,938 with worst ΔET 0, and the browser parity check passes on
  all 59 cases.

### Dependencies
- `requirements-api.lock` regenerated: anthropic 2.15.0, fastapi 0.165.0,
  uvicorn 0.55.0, sentry-sdk 2.77.0, pydantic 2.14.4, python-multipart
  0.0.34, certifi 2026.11.20 and other patch releases. `pip-audit` reports no
  known vulnerabilities.
- `web/package-lock.json` refreshed within the declared ranges (React 19.3.1,
  animejs 4.5.0, postcss 8.5.34, autoprefixer 10.7.1). This clears a moderate
  `postcss-selector-parser` advisory; `npm audit` reports none.

## [2.0.0] — 2026-11-10 — Open source, no accounts, Rust core, accuracy epoch, plain-language site

MotoQuant 2.0 is the first release as free, open-source software under the
**Apache License 2.0** ([LICENSE](LICENSE), [NOTICE](NOTICE),
[ADR-0006](docs/adr/0006-open-source-pivot.md)). Copyright 2026 Hritwik Mudhai
and the MotoQuant contributors. Source: <https://github.com/toto171/MotoQuant.in>.
Monetization is scrapped; no payment was ever taken and the billing switch was
never enabled.

The release combines two lines of work that were developed in parallel and then
merged: PR #126 (open-source pivot, Rust physics core, accuracy epoch, audit
fixes) and PR #127 (site redesign, a second audit, catalog clean-up). Their
write-ups are `reports/session_2026_11_05_handoff.md`,
`reports/session_2026_11_10_v2.md` and `reports/session_2026_11_10_epoch.md`.

**Numbers on the released tree.** Catalog: 534 bikes, 546 parts, 254 tyres,
1,765 tyre fitments, 20 venues. Accuracy (`reports/acc_final_2026_11_10.json`):
250 published benchmarks and 263 bike-to-benchmark matches, weighted mean error
0.2495 s, bias +0.0226 s, 72 within 0.10 s and 130 within 0.20 s; trap-speed
bias +3.5 km/h. Top speed (`reports/sweep_topspeed_2026-11-10.json`): 83
matched, mean error 12.7 km/h, bias +6.8 km/h.

### Added — open source
- `LICENSE` (Apache-2.0, unmodified), `NOTICE` (copyright; third-party
  trademarks; cited benchmark figures; public-source catalog specs; bundled
  fonts), `CODE_OF_CONDUCT.md` (Contributor Covenant 2.1), `SECURITY.md`
  (private reporting via GitHub Security Advisories), an open-source README
  and CONTRIBUTING (inbound = outbound, no CLA; the honest-data rule), issue
  and PR templates.
- `docs/SELF_HOSTING.md`: run the API and the site locally, on Render and
  Vercel or on any Docker host, with the optional keys for chat, live
  weather, Sentry and PostHog.
- One version number, `motoquant.__version__` (2.0.0), read by
  `pyproject.toml`. `pip install -e ".[dev]"` installs the package with its
  runtime dependencies (`requirements-api.txt`) and the developer tools
  (`requirements-dev.txt`); `make install` runs exactly that.
- Abuse fuses where the sim quota had been the only protection: per-IP rate
  limits on every compute-heavy route, plus a per-IP daily chat cap
  (`MOTOQUANT_CHAT_DAILY_LIMIT`, default 200; `0` disables) as an LLM-bill
  fuse.
- Gates: `tests/test_docs_truth_2026_11.py` (links, `make` targets, CLI
  subcommands, CODEOWNERS patterns, packaging metadata, licence and retired
  wording in the live docs); the CI secret scan; `scripts/check_gearing_plausibility.py`
  with a committed baseline.

### Added — Rust physics core
- `rust/motoquant-core` ([ADR-0007](docs/adr/0007-rust-physics-core.md),
  [docs/RUST_CORE.md](docs/RUST_CORE.md)): a second implementation of the
  integrator, **bit-identical** to the Python reference on every catalog bike
  (fixed step, adaptive step and top speed) and on the stress set; the parity
  record is the newest `reports/native_parity_*.json`. Python stays the
  reference: policy (category dispatch, defaults, parts, environment) is
  resolved in Python and only the loop is ported.
- `motoquant/engine_select.py` runs every simulation on the Rust core when it
  is installed, current and exact on the host, and on the Python engine
  otherwise (`MOTOQUANT_ENGINE=auto|python|native`; `/api/health` reports
  which engine is live and why). The Docker image builds the core in a first
  stage; `pip install -e .` does not need a Rust toolchain (`make native`
  builds the optional extension).
- The same core compiled to WebAssembly (`web/public/engine/`, loaded by
  `web/lib/engine.js`), with parity proven under node (`make wasm`).
- `make native`, `native-test`, `native-parity`, `native-parity-quick`,
  `wasm`, and the `Native core` CI workflow that gates parity.

### Changed — the chat assistant runs on Claude
- The assistant now uses Anthropic's Claude only. The Groq, Gemini, DeepSeek,
  OpenRouter and OpenAI-compatible paths are gone, and so is the `openai`
  package. The Anthropic SDK moves to `anthropic>=2.8.0,<3` (locked at
  2.8.0); regenerating the lock also moved FastAPI to 0.162.4, Starlette to
  1.10.0, Uvicorn to 0.54.0 and sentry-sdk to 2.74.0.
- Two assistants, picked from a menu in the chat panel: "The doctor"
  (Claude Opus 5.5) and "The mechanic" (Claude Sonnet 5.5, the default).
  `POST /api/chat` and `POST /api/jobs/chat` take `assistant`
  (`"mechanic"` or `"doctor"`); `GET /api/assistant` lists both and says
  whether the free assistant is available.
- Visitors can use their own Anthropic API key. The site keeps it in the
  browser (this tab only, unless "Remember on this device" is ticked) and
  sends it in the `X-Anthropic-Key` header with the question that starts a
  chat. The server uses it for that request only and never stores, logs or
  returns it; Sentry events are scrubbed of the header and of any `sk-ant-`
  string.
- The daily chat cap now counts units: a mechanic question is 1, a doctor
  question 2 (`MOTOQUANT_CHAT_DAILY_LIMIT`, default 200). Questions asked
  with the visitor's own key skip the cap; the per-minute limit still
  applies.
- Build planner: give a budget and a goal in plain words ("1.5 lakh, quickest
  ET") and the assistant runs the parts optimiser and explains each pick,
  the total, and what to buy next. The chat panel also shows ranked results.
- New error codes the site explains: `assistant_unavailable`,
  `free_assistant_resting`, `key_rejected`, `invalid_key_format`,
  `rate_limited`, `refused`.
- Fixed: with `SENTRY_DSN` set and `openai` not installed, `init_sentry()`
  crashed on sentry's `DidNotEnable` while disabling the OpenAI integration.

### Changed — writing
- `docs/WRITING.md` sets the house style for the site and the docs.
  `tests/test_site_copy_style.py` fails on an em dash or "MotoQuant Pro" in
  text a visitor can read and runs in the `web-verify` workflow.
- Site copy, the README and the contributor docs were edited to that style.
  No number, link, command or claim changed.
- Dependabot opens at most one grouped update per ecosystem per month.

### Changed — physics: the 2026-10/11 accuracy epoch (pins moved)
A deliberate epoch under [ADR-0002](docs/adr/0002-pinned-reference-baselines.md),
with the full weighted sweep as evidence (`reports/acc_final_2026_11_05.json`;
tuning record `reports/acc_epoch3_2026_11_03.json`).

- **Timing.** Every split is now clocked from the 1-ft stage beam:
  ET = t(402.336 m) − t(0.3048 m), the convention of timeslips, North American
  magazine tests and Dragy. Benchmark rows timed from first motion are scored
  against a first-motion sim. The finish line is `distance`; `distance <=
  rollout_m` or a non-finite rollout raises `ValueError` on both engines.
- **Launch physics.** The wheelie limit uses the combined bike + rider centre
  of mass (rider shift included); the aerodynamic drag pitch moment enters the
  load transfer; the tyre runs a heat balance (rolling-loss heating, partition,
  convection). 599 cc inline-four supersports route with the 600–1000 class.
- **One new knob,** `CategoryProfile.wheelie_margin`: the share of the wheelie
  ceiling the rider holds from rest to the 60-ft line (1.0 = bit-identical
  no-op). Every cluster was re-selected from neutral (grouped 5-fold CV, 1-SE
  rule, hard dry-mass gate) and the class grip correctors are retired: every
  cluster runs rated rubber. `litre_sport_195p` ships the CV choice (margin
  0.69) by owner decision 2026-11-05, accepting two millisecond-level dry-mass
  inversions.
- **New pins: K5 10.0436 s, R1 10.1092 s, Hayabusa 10.1100 s** (were 9.9331 /
  10.1436 / 10.3633). K5 60 ft is 1.896 s from the beam (2.184 s from first
  motion). Two earlier retunes in this epoch were measured and rejected
  (round 1 left catalog bikes dry-mass-inverted; round 2's physics was kept
  but its retune was not accepted on ET).
- **Hot- and cold-day power correction** follows the standard dyno correction
  formula, anchored so the reference day is bit-identical: it changes results
  only away from the reference conditions (tens of milliseconds on a very hot
  day), and the pins did not move.
- **Measured and not shipped:** corrected gearing for small bikes. Many
  small bikes fall back to a litre-bike primary ratio. An inferred rule made
  measured accuracy worse (`reports/session_2026_11_10_epoch.md`), and so did
  manufacturer-documented gearing for 53 bikes (weighted error 0.2495 →
  0.2525 s), because the small-bike class settings were tuned against the
  tall gearing. The sourced figures are recorded with the experiment in
  `reports/gearing_experiment_2026_11_10.md`; applying them needs a re-tune
  of those classes. A plausibility baseline stops the list growing.

### Changed — the site (design system v6, `web/DESIGN.md`)
- Light and dark themes; one plain vocabulary ("quarter-mile time",
  "Upgrades", "Race-day setup"); a glossary with in-place explanations of
  every term.
- The landing page is built around a ten-second calculator. The simulator has
  a **Simple** mode (bike, rider, place) and an **Advanced** mode with
  everything that existed before. Upgrades and Race-day setup are step-by-step
  tools.
- Every result states the conditions it was computed for.
- Fonts are self-hosted (`web/app/fonts/`, SIL OFL), so the site builds
  without network access.
- `/pricing` and `/refunds` are permanent redirects; `/contact` is a community
  page.

### Changed — API
- Conditions (`location`, `venue_id`, `lat`/`lon`, `altitude_m`, air and track
  temperature, humidity, pressure) are accepted by every simulation, upgrade,
  race-day-setup and outlaw route, and every result carries an `environment`
  block naming the conditions actually simulated and where they came from.
- `part_ids` on the full simulation route; `parts_skipped` reports part ids
  that were ignored instead of dropping them silently; `/api/parts?fields=id`
  answers "which parts fit this bike" without re-sending the catalog.
- Catalog responses are cached and invalidated by a database change token;
  background job results are stored compressed under a memory budget; a
  stock-run cache removes the second simulation from part comparisons.
- Parts apply in one canonical order, so the same parts give the same time
  in any order and the simulator agrees with the upgrade planner; a tyre for
  the wrong wheel is refused; an air temperature without a track temperature
  sets the track 7 °C warmer; a venue named by text keeps its own surface;
  weather lookups are cached for ten minutes.
- Rate limits key on the client IP for the trusted proxy hops only
  (`MOTOQUANT_TRUSTED_PROXY_HOPS`), never the spoofable leftmost
  `X-Forwarded-For` hop; each bucket expires on its own window, so a 60 s
  bucket can no longer evict the daily chat counters.
- PostHog forwarding is opt-in: off unless the operator sets
  `POSTHOG_API_KEY`.

### Fixed — two independent audits
- **Advice tools** (optimizer, autotune, outlaw): the defects found by both
  audits. The upgrade tool verifies its chosen build with real simulations
  and never recommends a part it has not simulated; the race-day tool reports
  launch RPM as not adjustable when the launch is not RPM-sensitive instead of
  inventing a number; a combined setup can no longer be slower than its own
  best single change.
- **Calibration imports and CLI**: Dragy and ECU-log imports timed a run from
  the wrong instant when the log did not start from a stop; ECU speed columns
  are unit-aware and unrecognised units are refused; the auto-calibrator's
  full preset no longer fits a parameter the engine does not read, and bad
  parameter paths raise instead of being ignored; CLI happy paths exit 0.
- **Plain-English parser**: a model number or a year is never read as a
  budget; when it cannot tell, it says so instead of guessing.
- **Security**: the chat agent's web fetch re-checks the SSRF guard on every
  redirect hop and covers shared/carrier-grade NAT ranges.
- **Chat**: tool-argument hygiene (ported from PRs #117 and #119).
- **Data**: `scripts/patch_2026_11_05_reference_rows.py` refreshes the three
  reference bikes' DB rows (ids 1–3) from `defaults.py`, so `db seed` no
  longer mints a new config version for each of them.
- `make db` printed its summary through an unterminated shell quote and
  exited 2 after building the database; fixed.
- **Documentation and site copy**: the whitepaper, the accuracy pages and
  the blog quoted the July accuracy figures and the old reference times;
  they now match the November sweep. The whitepaper, the physics page and
  the FAQ described a Pacejka slip-force tyre model; the engine uses the
  peak friction coefficient (with load, temperature, pressure and track
  preparation), and the slip curve is coded but not called, so the copy now
  says that. Aero, chain and parasitic-loss ranges on the physics page are
  taken from the catalog. The accuracy page's methodology gave the
  benchmark conditions as ISA 15 °C and 0 % humidity; the sweep runs at sea
  level, 25 °C and 50 %.

### Changed — catalog
- Invented placeholder parts that carried real brand names are removed, and
  fabricated wheelie bars with made-up brand names are labelled "Generic".
- Bikes that were the same motorcycle entered twice are merged, applying the
  sourced values (several kerb weights had been entered as dry weights).
- Headline specification columns that had silently inherited the GSX-R1000's
  values are now the bike's own or empty.
- Parts, catalog-data and fitment defects found by the audit
  (`scripts/patch_2026_10_24_parts_data.py`,
  `scripts/patch_2026_10_24_config_sync.py`).

### Removed
- Payments (Razorpay/Stripe checkout and webhooks), subscriptions, license
  keys, `require_tier` / `MOTOQUANT_BILLING_ENFORCE` tier gating, 402
  `upgrade_required` / `upgrade_url`, the `X-Sims-Remaining` sim quota
  (`usage.py`), and the chat agent's "pro tools" gate.
- Dead billing schema from the shipped `motoquant.db`: tables
  `subscriptions`, `license_keys`, `payment_events`, `sim_usage`, and columns
  `users.tier` / `razorpay_customer_id` / `stripe_customer_id`
  (`scripts/patch_2026_10_23_drop_monetization.py`, idempotent). Older DBs
  that still carry `users.tier` keep working.
- Web: pricing and refunds pages, tier badges, upgrade prompts, checkout
  calls, every Pro/Studio price and every "free during beta" claim.
- The scrapped `desktop/` tree and the retired desktop `release.yml`
  workflow.
- The name "MotoQuant Pro": the project is **MotoQuant** on user-facing
  surfaces, docs, API titles and CLI help. Historical entries below are left
  as written.

### Removed — accounts and anonymous writes
- Sign-in (magic link and password), sessions, the account page and the
  server-side saved-run store, with their tables
  (`scripts/patch_2026_11_10_remove_accounts.py`). The old save route
  trusted the time a browser sent and published free-text notes.
- Public routes that stored visitor input: bike suggestions, spec
  corrections and price refresh. Every POST route is now on a tested
  allow-list, and no route accepts PUT, PATCH or DELETE.
- The chat assistant no longer logs an estimated bike that is missing from
  the catalog; the server now writes nothing a visitor sends to its
  database.

### Added — runs, timeslips and contributions without accounts
- Saved runs live in the browser (`/runs`). A timeslip link carries the
  setup and the exact conditions, and `/timeslip` re-runs it through the
  physics, so a shared time cannot be typed in; every change from stock is
  printed on the slip.
- The leaderboard ranks every catalog bike by its simulated stock time
  (`scripts/gen_stock_leaderboard.py`, checked by a staleness test).
- Issue forms for submitting a timeslip, suggesting a bike and sending a
  dyno sheet; the bike page and the simulator's Dragy comparison open them
  prefilled.
- `make reseed` (the catalog chain, in order) and `make regen` (everything
  that caches the physics).
- A launch post, "MotoQuant 2.0 is open source, including where it is
  wrong", and a contact page that links the data forms and the private
  security route.
- Opening a timeslip in the simulator keeps the altitude and pressure of a
  run at a place that is not a catalog venue, so the simulator shows the
  slip's time. "Save and share" still gives the link when the browser will
  not store the run, and rider weight is shown as a condition, not as a
  change to the bike.

### Kept (not monetization)
Part INR prices and cost-per-tenth, `budget_inr`, per-IP rate limiting, chat
per-turn budgets, build stages, and env-gated Sentry.

### Known residuals (documented, not fixed)
Details and figures: `reports/session_2026_11_05_handoff.md`.
- Two accepted millisecond-level dry-mass inversions (BMW HP4 Race, Ducati
  Panigale V4R): wheelie-ballast physics. More litre bikes invert at sea
  level.
- The reference spread is compressed: the three simulate within 0.07 s of
  each other (10.04 / 10.11 / 10.11 s) against 0.43 s in the published
  tests (9.97 / 10.30 / 10.40 s). The order is right; the R1 and Hayabusa
  come out 0.19 s and 0.29 s quick.
- Class bias remains on entry 200–300 cc, singles 300–500 cc and two-strokes;
  small bikes are the weakest class.
- Litre bikes are nearly mass-insensitive at launch.

### Regenerated
`motoquant.db` re-seed chain, the regression golden (fast and full-catalog
tiers), the surrogate and its web export, the wasm engine fixtures, the
`/validation` data, the stock leaderboard, sitewide accuracy copy and the OG
card. Instant-estimate model v2.8: 9,035 rows, holdout ET mean error 76.6 ms,
RMSE 117.1 ms, R² 0.9985 (`artifacts/surrogate/README.md`).

### Moved
- The repository is now <https://github.com/toto171/MotoQuant.in>.
- Removed from the tree when the repository went public (still in the git
  history): internal planning documents, maintenance automation, session
  write-ups not cited by code or docs, and the brand kit.

## [PR #116] — 2026-07-19 — Scrapling dev-side scraping toolkit

Dev-only scraping toolkit; **nothing in it writes `motoquant.db`** — scraped
specs are unverified adjudication inputs.

### Added
- `motoquant/scraper/fetcher.py` — `PoliteFetcher`: disk cache → robots.txt
  (protego) → per-domain rate limit → tier escalation (basic → curl_cffi →
  browser/Playwright → stealth/Camoufox, stealth opt-in only). Scrapling is
  soft-imported with a typed `ScraplingNotInstalled`; it lives in a new
  dev-only `requirements-scrape.txt`, never `requirements-api.txt`.
- `scripts/scrape_bike_specs.py` — bikez scrape → `validate_spec` gate →
  import-ready JSON, plus a triage report that surfaces unmapped spec-table
  rows as the site-drift signal. `docs/SCRAPING.md` is the runbook.
- `tests/test_scrapling_fetcher.py` (22 tests, zero network via a
  `fetch_fns` injection seam; parser pinned on a committed fixture).

### Fixed
- `bikez.py` URL-slug year detection took the FIRST 4-digit token, so
  `gsx-r_1000_2005` parsed as model "GSX R", year 1000. Year is now the
  trailing plausible-year segment only. Public `parse_bikez_detail()`
  extracted so scrape and parse share one source of truth.

## [PR #114] — 2026-07-17 — Orchestrated run: scope + full execution

New authoritative sweep: **250 benchmarks / 277 matched / weighted |Δ|
0.2721 / bias −0.0047** (`reports/acc_final_2026_07_17.json`). The |Δ| rise
from 0.2533 is deliberate honesty, not regression — optimistic DERIVED rows
were replaced with slower instrumented truth (12 rows, including five new
Indonesian Racelogic/GPS measurements), and bias is now essentially zero.

### Added
- **Factory speed limiter** — `DrivetrainParams.speed_limiter_kmh`, clamped
  at all four RK4 stage velocities, validated 120–340, round-tripped through
  the bridge and `config_io`. Ten specs annotated at 299 km/h. Top-speed
  sweep: mean |Δ| 35.0 → 32.0 km/h, bias +28.5 → +25.4. Shipped NON-epoch —
  baselines stay bit-identical (`None` = unrestricted).
- Growth funnel on the existing `track()` pipeline (`sim_run_success`,
  `signup_completed`, `upgrade_clicked`), a timeslip CTA on bike pages, and
  a zero-dependency print-PDF timeslip on `/r/[id]`.

### Security / hardening (the "before charging money" bundle)
- Bound license keys reject `device_id`-omitting validates;
  `/license-key/validate` rate-limited (10/60 s).
- Razorpay webhook idempotency ledger (header id + sha256-body fallback).
- `/api/jobs/outlaw` pro-gate closed; `python-jose` → `PyJWT`; non-root
  `USER app` in the Dockerfile (verified against a real Docker build);
  `lastrowid` → `rowcount` in the bike/venue repos.

### Changed
- Six dead `CategoryProfile` knobs deleted; the live-knob inventory is now
  pinned as an exact set.
- CI reworked to a python-only, path-filtered workflow: ~3 min PR fast tier
  vs full suite + coverage on main pushes.

## [PR #109] — 2026-07-13 — Physics epoch + scrape-consumption + hardening

The operator-ordered "all 3 things" pass over the July-11 validation
scope-out. **The pinned reference baselines moved** (deliberate epoch per
ADR-0002): K5 10.0334 → **9.9331 s**, R1 10.2859 → **10.1436 s**, Hayabusa
10.4712 → **10.3633 s** — now tracking their real-world figures (9.97 /
10.30 / 10.40) closer than the old pins did.

### Changed — physics (epoch items 1–4 from the July-10 review)
- Deceleration is real once the clutch locks (`a_net` clamp now
  slip-only): drag/RR act through gearshift torque cuts.
- Weight-transfer→traction cap converged via fixed-point refinement — wet/
  salt venue penalties are now honest (the single pass overstated clipped
  rear load by up to 46% of static).
- Slip + lock-transition torque now mirrors the locked branch (ram-air ×
  FI − parasitic).
- Front-wheel inertia over the FRONT rolling radius in effective mass.
- New `CategoryProfile.mu_peak_scale` recalibration knob, grid-tuned per
  cluster against the 277-match corpus (guard + liveness pinned).

### Added — data (scrape-consumption pass)
- ET benchmark corpus 221 → **250 unique rows** (277 matched); 6
  conflicting finds adjudicated and rejected with web verification.
  Top-speed corpus 77 → 86.
- 56 high-confidence spec fixes applied to the `known_bikes*.py` sources
  (R9 117.4 hp, RC213V-S 159 hp street, Z H2 SE 197.3 hp, GSX-R K1/K3
  160/164 hp, 23 kerb masses …).
- `scripts/patch_2026_07_13_scrape_data.py` (idempotent): 282 part
  reprices from live listings (72 INR direct + 210 USD landed-cost),
  6 discontinued units flagged, 25 fictional-brand SKUs renamed to honest
  class names (folded into `seed.py` so a fresh seed can't resurrect
  them), 24 discontinued/not-found tire families flagged, 19 tire prices.
- New authoritative sweep `reports/acc_final_2026_07_13.json`: weighted
  |Δ| **0.2533 s** / bias **+0.0166 s** (honest decomposition in
  `reports/session_2026_07_13_epoch_data_hardening.md`: 0.2166 → 0.2404
  corpus expansion, → 0.2533 physics epoch after retune).

### Fixed
- `config_io` save/load dropped `category_tag` — loaded configs silently
  ran the "unknown" physics profile (file-based twin of the July-2 bridge
  bug; exposed by the epoch's cluster grip knobs).
- Unknown `boost_type` strings now raise at engine construction (were
  silently granted the ×0.97 boosted-DA floor with zero boost); API
  returns 422 naming the offending part.
- `max_time_s` request floor (`ge=0.1`) — sub-dt values crashed the
  engine with an unhandled ValueError.

### Removed
- Dead knobs: `AeroParams.headwind_ms`/`crosswind_ms`; the never-called
  `RiderDynamicsModel.cog_shift`/`wheelbase_weight_split` pair.

### Docs / site
- Golden + surrogate regenerated; `/validation` data + sitewide stats
  synced to the new sweep on the STAGED v4 design; new pins in
  `AGENTS.md`, `docs/INVARIANTS.md`, `scripts/check_baselines.py`.
- Finding: the litre top-speed overshoot is a missing factory
  speed-limiter model, NOT the decel clamp (A/B-proven; scoped for a
  future pass).

## [PR #108] — 2026-07-11 — PR #105/#106 post-merge validation & measurement

Full validation pass over the two July-10 auto-session merges (operator
request). Verdict: **merged properly, nothing broken, published accuracy
numbers unchanged and re-proven.**

### Verified
- Fresh full weighted sweep **byte-identical** to `acc_final_2026_07_06.json`
  (246 matched / weighted |Δ| 0.2165 s / bias +0.0212 s) — committed as
  `reports/acc_verify_2026_07_11.json`; `/validation` viz data regenerates
  identically. PR #105 is thereby proven NA-bit-identical across the whole
  catalog, not just the three pinned references.
- Full suite 4,472 ran / 0 failed / 91 skipped (twice); slow-tier
  full-catalog golden regression green; `make health` HEALTHY.
- PR #105 improvements measured A/B vs pre-merge main: boosted builds gain
  −0.23 to −0.38 s ET that was previously lost in the clutch-slip phase
  (real Schnitzer turbo part: advertised gain −0.900 → −1.191 s); top-speed
  plateau and adaptive-truncation repros fixed; all 541 stock configs
  verified unaffected. PR #106 scrape corpus recounted line-item against
  `motoquant.db` — no fabrication tells, all headline claims reproduce.

### Added
- `tests/test_ram_air_wind.py` — the ram-air airspeed fix (40cf813) had
  shipped with **no pinning test** (reverting it left the suite green);
  4 new production-path tests, 2 verified to fail on revert.
- `reports/session_2026_07_11_pr105_106_validation.md` — full report incl.
  the benchmark-consumption triage (4 new instrumented + 11 magazine + 15
  lower-weight finds, 6 conflicts to adjudicate, 31 corroborating
  duplicates) and the scope-out for the next data-update pass.

## [PR #107] — 2026-07-10 — STAGED v4: ground-up website redesign

Operator-directed full redesign ("completely new website, full creative
freedom, simpler interface, full functionality"). New design language:
**STAGED — the digital timeslip.** Night-asphalt surfaces, one volt-green
accent (the green light), Barlow Condensed display type, mono tabular
numbers, and the printed timeslip as the signature result artifact.

### Added
- **`web/DESIGN.md`** — the v4 design authority (supersedes `REDESIGN.md`).
- **`design/staged/`** — 13 design-system preview cards (also synced to the
  owner's Claude Design project via claude.ai/design).
- New CSS vocabulary: `.timeslip`, `.chip-*`, `.delta-down/.delta-up`,
  `.centerline`; `StageDots` signature component (pre-stage · stage · GO).

### Changed
- Every page + chrome re-skinned; landing page rewritten at half its length
  around a live quick-sim hero. Tool pages unified on a two-pane workbench.
  `/r/[id]` and `/leaderboard` are now full timeslip artifacts.
- Tailwind tokens: `asphalt-*` / `accent` (volt) / `signal-*` / `mint`, with
  `ink-*`/`brand-*` kept as compatibility aliases so ~50 untouched blog
  pages re-skin automatically.
- Brand assets regenerated (volt icon set, webmanifest, OG card); the OG
  renderer in `scripts/audit_headline_stats.py` re-paletted.

### Removed
- Cockpit-era decoration: BootSequence, HudFrame, TronGrid, ManifestoScrub,
  PhysicsDial, ChristmasTree, LaunchControl, TelemetryHUD, SectionRail
  (seven-segment ScoreboardDigits survives as clean mono digits behind the
  same API).

### Unchanged (by contract)
- All functionality: job-backed sims with progress/Stop, save→leaderboard→
  share loop, auth/billing flows, chat agent UI, experiments, SEO/JSON-LD,
  `lib/api.js` polling resilience; every headline stat token byte-identical
  (audit in sync).

## [PR #100] — 2026-07-06 — Durability milestone

The 100th pull request. Focus: make the codebase keep improving across
model/human handoffs, plus a final security sweep.

### Added — durability systems (survive any contributor switch)
- **`AGENTS.md`** — the one-page, model-agnostic working contract (prime
  directive, the loop, non-negotiable rules). The canonical entry point for any
  AI tool or human.
- **`Makefile`** — the universal entry point; targets mirror CI (`make check`,
  `make test`, `make health`, `make baselines`, …).
- **`scripts/check_baselines.py`** — executable guard for the K5/R1/Hayabusa
  bit-identical invariant (exit 1 on drift). Wired into `make`, pre-commit, CI.
- **`scripts/health_check.py`** — one-command state-of-the-world (baselines,
  lint, catalog, headline drift, git, secret scan); `--secrets-only` fast mode.
- **`docs/INVARIANTS.md`** — what must never break + the gate that enforces each.
- **`docs/KNOWN_TRAPS.md`** — the recurring-bug "don't step here" map.
- **`docs/ROADMAP.md`** — honest, prioritized path to the $1M/$10M goal, tied to
  real blockers.
- **`.pre-commit-config.yaml`** — local enforcement (ruff, baseline guard on
  physics files, secret scan, large-file guard).
- **ADRs 0002–0005** — pinned baselines, no-Numba, SQLite-until-scale, desktop
  discontinued (supersedes ADR-0001). The "do not re-litigate" decisions.

### Added — CI
- **Secret-scan gate** in the Python CI job (stdlib-only, fails fast).

### Security
- Final adversarial security sweep across backend, web frontend, DB write-races,
  supply-chain/config, and a re-triage of the deferred findings. Confirmed
  low-risk fixes landed; the rest catalogued in `docs/ROADMAP.md` P1 with
  rationale. *(See the PR #100 review report in `reports/`.)*

## [PR #99] — 2026-07-06 — Security & navigability review

- **SSRF** fix in the chat agent's `web_fetch` (redirect revalidation on every
  hop + total-timeout bound + connection-leak close).
- **Rate-limit / free-quota bypass** fixed (rightmost `X-Forwarded-For` hop
  instead of the spoofable leftmost).
- **JWT default-secret** boot guard under billing enforcement.
- **Job slot-exhaustion DoS** — hung workers released past a runtime deadline.
- **API input validation** — bounded sim params; `limit=-1` table-dump on
  `/api/leaderboard` + `/api/me/runs`.
- **`docs/ARCHITECTURE.md`** — module map + data-flow diagram + docs index +
  repo-navigation guidance.
- Full suite 4324 passed; baselines bit-identical; +22 regression tests.

## Earlier

The project's full history (physics engine, 541-bike catalog, calibration
pipeline, surrogate models, agentic chat, commercial launch, the Render
migration, and dozens of accuracy/hardening passes) is recorded session-by-session
in `CLAUDE.md` and `reports/`. Highlights:

- **Agentic chat** — multi-step tool-calling agent over the whole product.
- **Taxonomy v2 accuracy retune** — full-corpus weighted sweep; per-cluster knobs.
- **Catalog** — 541 bikes / 593 parts / 254 tires / 20 venues / 221 benchmarks.
- **Surrogate models** — learned cache of the physics for the optimizer.
- **Commercial launch** — accounts, magic-link + password auth, Stripe/Razorpay,
  freemium beta, shareable timeslips.
- **Reference baselines** pinned bit-identical since the engine was validated.
