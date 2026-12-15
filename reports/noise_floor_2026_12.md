# How close can each class get? The benchmark noise floor (December 2026)

The owner's goal is every drag-relevant class within 0.1 s (weighted mean
|sim ET - published ET|). On 8 December 2026, after PR #205, the headline was
0.2043 s. This note measures how much of each class's error any simulator
could remove against the rows the corpus holds, tests the catalog-wide
levers that were still open, and records what did and did not move.

Nothing here changes the physics, the catalog or the scored rows. The
reference times and `reports/accuracy/baseline.json` are untouched.

## 1. Two careful magazines, the same bike, 0.17 s apart

Motorcyclist's "Hard Numbers" table (`scripts/motorcyclist_tables.json`, 76
bikes, read twice) prints, per bike, the rear-wheel dyno peak, the scale
weight and a quarter mile corrected to sea-level standard conditions. That
is the same kind of record as Sport Rider's archive
(`scripts/sport_rider_tables.json`), and the two magazines tested many of
the same bikes.

- Three 2006 litre bikes carry the same pass in both tables: the two
  magazines shared those sessions. A fourth, the ZX-10R, differs only by
  rounding.
- 17 bikes have a separately timed pass in each table. The Motorcyclist
  time is 0.04 s slower on average, with a **mean absolute difference of
  0.17 s** (sd 0.21 s) and a trap sd of 2.6 %.
- 6 of those bikes carry the identical scale weight and dyno figure in both
  tables, so the measured bike was the same. Their times still differ by
  **0.15 s** on average (sd 0.14 s).
- The 2006 600s are the clearest case. Each was run by both magazines at
  the same weight and power. The Motorcyclist pass was slower by 0.19 to
  0.30 s, with 2 to 4 % less trap speed: CBR600RR +0.30 s, YZF-R6 +0.28 s,
  ZX-6R +0.26 s, GSX-R600 +0.21 s, Daytona 675 +0.19 s.

A row that is one pass from one session therefore carries about 0.15 s of
noise (the pair sd / sqrt 2). Against single rows, that alone gives an
expected absolute error of about 0.12 s **for a perfect simulator**.

## 2. Per-class floor

These estimates come from a separate analysis of the 236 scored rows. It
used Sport Rider's repeat tests of the same bike (38 pairs, per-run ET sd
0.147 s, and 0.090 s within the 2,000 ft era), cross-source pairs, and the
part of each residual that the trap residual explains.

| Class | Now | Floor estimate | 0.10 s reachable? |
|---|---|---|---|
| Litre hyper-sport (195 hp+) | 0.133 | 0.08-0.09 | Yes, just |
| 600-1000 sport | 0.161 | 0.10-0.12 | Borderline |
| Sport twins | 0.148 | 0.11-0.13 | No, with these rows |
| Big-bore road | 0.203 | 0.10-0.13 | Uncertain (n=9) |
| Singles, entry, mid twins, adventure, cruisers, two-strokes | 0.23-0.50 | Above 0.2 | No, with these rows |

The small classes are held up by row quality: estimates (weight 0.1),
aggregators, owner slips, and first-motion Racelogic runs. For example,
Sport Rider's own Ninja 300 ran 14.23 s in 2013 and 14.91 s in 2015.

## 3. What the residual is made of (drag classes, 136 rows, 0.148 s)

- **Top end, about 0.04 s.** This part is trap-correlated: power, mass and
  drag data. Across 218 rows the slope is -0.053 s per 1 % of trap, which
  matches the sim's own power sensitivity.
- **Source and era, about 0.02 s.** The family means are MotoStatz -0.05 s,
  Cycle World +0.04 s, Sport Rider 2,000 ft era +0.05 s and Sport Rider
  2011+ -0.07 s.
- **Launch-like scatter and noise, about 0.10 s.**

No structural launch pattern survives source dummies. Power-to-weight, sim
60 ft, mass, sourced gearing, twin, naked and model year all have
|t| <= 2.

## 4. Levers tested and dropped

Each lever was run as a full weighted sweep with the Rust core. None
changes the reference bikes; all were reverted.

| Lever | Result |
|---|---|
| Shrink the catalog's CdA spread 30 % toward 0.34 m2 | 0.2043 -> 0.2042 s (big-road and twins better, adventure and singles worse) |
| Rev limit at 1.15 x peak-power rpm for 700 cc+ non-cruisers (rule now 1.10) | 0.2045 s |
| The same at 1.20 x | 0.2060 s |
| Stretch every curve 50 % past peak power | 0.2123 s |
| Real rev limits on four big-bore road bikes (CB1100, Bandit 1250, B-King, ZRX1200R) | Each 0.02-0.08 s closer; sourcing yield is low (Wikipedia prints a limit for few models) |

Three leads were checked and closed:

- **"Light single launch".** The KTM 390 Duke Gen 3 is +0.47 s and the
  RC 390 +0.60 s, both from MotoStatz rows. MotoStatz's own page says its
  4.19 s 0-60 mph came from "an aggressive clutch launch at around 7,000
  rpm", and that a controlled launch gives the "mid-5-second range". The
  sim gives 5.28 s. The Motorcycle Consumer News Duke 390 row matches
  within 0.09 s. This is a source habit, not physics.
- **Sport Rider era split.** At equal dyno power and weight, Sport Rider's
  own table runs 3.4 % slower in ET from 2011 and drifts worse to 2016. The
  dyno figures did not change. The sim's altitude physics is consistent
  with the NHRA factors: they over-credit a traction-limited bike, and the
  sim already models that.
- **Drag area from top speed.** Sport Rider top speeds for 21 bikes, run at
  measured power and weight, scatter by +/-10 km/h around the sim with no
  category bias. The one outlier is the GSX-R600 2008-10 (CdA 0.228 m2).

## 5. What would actually lower the class errors

1. **More independent measured rows per bike.** Each row carries about
   0.15 s of noise. A bike tested by two independent sources and scored
   against their mean halves the noise variance. This is a metric change,
   and it is the owner's call. The Motorcyclist table adds a second
   session for about a dozen catalog bikes already scored against Sport
   Rider.
2. **Measured rows for the small classes.** Singles, entry, adventure and
   cruisers need instrumented tests to replace their estimate, aggregator
   and owner rows. Until then those classes cannot be judged against
   0.1 s.
3. **Per-bike top-end data for big-bore road.** Trap is -1.4 %, so
   sourced power, mass, CdA and real rev limits apply here, but only per
   bike. Any class parameter would be fitting nine rows.
4. **Cycle World's printed dyno and scale figures** as stated conditions
   for its rows. This is being done in the thread "Replace claimed weights
   with measured data".

Any hp/kg, wheelbase, twin or model-year launch term would be fitting noise.
So would any era offset that has no stated venue or weather behind it.

## 6. Result: scoring against the mean of independent tests (9 December)

The owner chose lever 1. A bike timed separately by two or more measured
sources is scored against their source-weighted mean, each test simulated
under its own conditions (`phys_weighted_sweep.tests_for`, metric
version 4). Sixteen of Motorcyclist's passes became second tests of catalog bikes
that already bind a row in the same model group; a pass that repeats a
listed row (the ZX-10R '06) is left out. Motorcyclist tested at Los
Angeles County Raceway: 2,710 ft by two racers who ran there (2,640 ft on
one list of tracks), corrected to 59 F and 29.92 inHg. The formula is not
printed, so the run is made at altitude and multiplied by the NHRA table,
as for Sport Rider and Cycle World.

| | before | after |
|---|---|---|
| headline (236 bikes) | 0.2045 s | 0.2038 s |
| 600-1000 cc sport (75) | 0.161 s | 0.159 s |
| sport twins (42) | 0.148 s | 0.144 s |
| big-bore road (9) | 0.203 s | 0.231 s |
| cruisers 700-1300 (9) | 0.309 s | 0.301 s |

Per bike, the two magazines disagree by as much as they did in section 2:
the R6 '06 is 0.08 s quick against Sport Rider and 0.37 s quick against
Motorcyclist, the FZ6 0.28 s quick and 0.16 s slow, the VMAX 1200 matches
Cycle World 1985 and is 0.49 s quick against Motorcyclist '03. The mean
removes part of that noise from the score; it does not change the sim.

## 7. Each class against its own floor (10 December)

The owner chose to aim each class at its own noise floor instead of a flat
0.1 s. `make accuracy` now prints each class's floor and its gap, and
`reports/accuracy/baseline.json` records them (`accuracy_tracker.noise_floor`).
They are reported, not gated.

How the floor is worked out:

- **Noise of one pass.** The 16 bikes with two or more measured tests give
  20 pairs. The sim's own error is the same in every test of one bike, so
  the spread between a bike's test errors is the tests' noise. That gives
  0.171 s per pass. Differences in stated conditions that the sim models
  imperfectly also land in this figure, so it is an upper bound. It is
  measured again on every run.
- **Floor of a bike.** A perfect simulator would miss a bike by about 0.8
  times the noise of its score: 0.137 s with one measured test, 0.097 s
  with two.
- **Floor of a class.** The weighted mean of its bikes' floors over its
  measured rows (weight 0.7 and up). A class has a floor only when measured
  rows carry 75 % of its weight and number at least four. The gap is the
  measured rows' error minus the floor.

| class | n | error (s) | measured rows | floor (s) | gap (s) |
|---|---|---|---|---|---|
| 600-1000 sport (I4/triple) | 75 | 0.159 | 63 (92%) | 0.130 | +0.023 |
| Sport twins (600-1300cc) | 42 | 0.144 | 31 (86%) | 0.135 | +0.008 |
| Litre hyper-sport (195 hp+) | 28 | 0.133 | 26 (95%) | 0.137 | -0.003 |
| Singles (300-500cc) | 12 | 0.337 | 3 (48%) | — | needs measured rows |
| Adventure (700cc+) | 10 | 0.246 | 2 (44%) | — | needs measured rows |
| Entry (200-300cc) | 10 | 0.379 | 6 (88%) | 0.137 | +0.250 |
| Big-bore road (1100cc+) | 9 | 0.231 | 9 (100%) | 0.124 | +0.107 |
| Cruiser (700-1300cc) | 9 | 0.301 | 7 (88%) | 0.132 | +0.115 |
| Entry (150-200cc) | 9 | 0.503 | 7 (97%) | 0.137 | +0.361 |
| Mid twins (300-500cc) | 8 | 0.245 | 3 (64%) | — | needs measured rows |
| Two-stroke | 7 | 0.320 | 6 (98%) | 0.137 | +0.175 |
| Mid twins (500-700cc) | 6 | 0.263 | 2 (68%) | — | needs measured rows |
| Cruiser (1300cc+) | 4 | 0.285 | 4 (100%) | 0.137 | +0.148 |
| Touring | 4 | 0.198 | 4 (100%) | 0.126 | +0.072 |
| Small-cc I4 screamers | 2 | 0.249 | 1 (91%) | — | needs measured rows |
| Commuter (under 150cc) | 1 | 1.055 | 0 (0%) | — | needs measured rows |

What this says:

- The litre classes are done. 195 hp and up sits at its floor; sport twins
  are 0.008 s above and 600-1000 cc 0.023 s above. Pushing them further
  would fit noise.
- The model's gaps are in entry 150-300 cc (0.25 to 0.36 s), two-strokes
  (0.18 s), cruisers (0.12 to 0.15 s) and big-bore road (0.11 s). These
  have measured rows, so the gap is the model or the catalog data, not the
  benchmarks. One caveat: the entry classes' measured rows are Indonesian
  Racelogic tests, where two tests of the same 155 cc engine differ by
  2 s. Their real floor is likely above the magazine figure used here.
- Singles 300-500, adventure, both mid-twin classes and the small fours
  have no floor yet. Most of their weight is estimates, aggregators and
  owner runs, so the next step there is measured rows, not tuning.

## 8. Entry classes: rows, gearing and the power uplift (10 December)

The entry classes had the largest gaps, so their rows were read again.

**Rows.** Four trap speeds had no source: the Pulsar NS200 2012, Apache RTR
200 4V, MT-15 and Diavel V4 rows carried estimated speeds where the tests
printed none. They are now 0.0 (no trap). Both MT-15 rows come from one
OtoRider article (Race Logic Performance Box, 92 RON, dry road; 19.6 s for
the 402 m, 0-100 km/h in 15.8 s). Two other measured quarter-mile tests of
the same 155 cc engine run 17.5-17.6 s, and BikeDekho times the MT-15 to
100 km/h in 12.08 s. The rows stay, because a measured row is never
overridden, but they make up about 60 % of the class error (0.28 s without them). Added, each
read twice: Otomotif Racelogic tests of the Ninja RR Mono 250 (15.8 s) and,
as a second test, the CBR250R (16.2 s); GridOto Racelogic tests of the
CBR150R (18.0 s at 112.3 km/h) and R15M (17.9 s at 114.5 km/h), run in one
2022 session, and a second MT-25 test (15.2 s at 137.8 km/h). With the
MT-25 and CBR250R pairs, the pass noise from same-bike pairs is 0.186 s
over 21 pairs (it was 0.171 s over 20), so the floors below rose.

**Gearing.** The new rows put the CBR150R 1.08 s slow and the R15M 0.60 s
fast, on near-identical bikes timed together. The CBR150R prints its
gearbox ratios but no primary reduction, so it took the Tier-2 "sport"
primary, 1.9, a 600-class value. The 22 documented gearboxes of singles
under 200 cc run 2.82-3.72 (median 3.26). On 1.9 its first gear ran to
about 90 km/h and the run finished in third gear. 76 catalog bikes were in the same
position ("generic-primary" in `scripts/check_gearing_plausibility.py`).
Such a bike now takes the median primary of the documented gearboxes in its
band of stroke, cylinder count and displacement
(`importer._SOURCED_PRIMARY_BANDS`). Bikes with a document, a Tier-1 entry
or their own primary are unchanged, and so are the pins. The plausibility
gate now flags 25 bikes instead of 93. Of the 9 "generic-primary" bikes
left, the cassette or sprockets themselves do not fit.

**Power uplift.** With the slow gearing gone, the small bikes simulated fast.
Synthetic curves under 22 hp carried a 1.13 "OEMs understate power"
uplift, and those of 22-30 hp a 1.10 uplift. Both were set while the litre
primary held these bikes back. Bikes with a measured wheel curve (R15 V3/V4,
MT-15) never used them, and they match MotoStatz within 0.12 s. A 24-point
grid over the three rungs, scored on measured rows, has a flat optimum at
1.03-1.06 for both rungs. Time and trap speed agree: at 1.13/1.10 these
bikes ran 0.35-0.49 s fast and 2.5-7.8 % high on trap. Both rungs are now
1.05, the same as the 30-60 hp multis.

**Result.** 0.2050 s over 242 runs. On the 236 rows scored before, it moved
from 0.2039 to 0.2046 s, and on the measured rows among them from 0.1962 to
0.1970 s.

| Class | Before (s) | After (s) | Floor gap after (s) |
|---|---|---|---|
| Two-stroke | 0.320 | 0.255 | +0.097 |
| Entry 200-300 | 0.379 (10 rows) | 0.333 (13) | +0.178 |
| Commuter | 1.055 (1) | 0.212 (2) | — |
| Entry 150-200 | 0.503 (9) | 0.540 (11) | +0.372 |
| Singles 300-500 | 0.337 | 0.369 | — |
| Mid twins 300-500 | 0.245 | 0.267 | — |

The losses are bikes whose litre primary had hidden a fast bias. The Pulsar
NS200 2012 went from 0.02 s to 0.53 s quick against its Otomotif test. Its
cassette and sprockets have no document, since Bajaj prints none. The SR400
aggregator row went from 0.09 s to 0.55 s slow. On the KTM Duke 200 and 250
the lower uplift moved them from about 0.1 s and 0.01 s quick to 0.16 s and
0.26 s slow. Three derived Pulsar and CB300F estimates are no longer held by
the review, because its reference fit moved; at weight 0.1 they cost about 0.002 s.

**Next for the entry classes.** The MT-15 article accounts for most of
entry 150-200. A third measured MT-15 or R15 test would settle it. After
that, the Bajaj cassettes and the Racelogic testers' weights matter most:
Otomotif states 60-65 kg testers on some tests, against the 75 kg default.

## 9. The Indonesian tests as they were run (10 December, second pass)

Otomotif ran its Racelogic tests on bikes it had also put on a Dynojet 250i
at Sportisi Motorsport (Rawamangun, East Jakarta), and several articles state
the tester's weight. Read twice and added to `scripts/benchmark_conditions.json`
as row conditions, used the same way as Sport Rider's measured bikes:

| Row | Tester | Rear-wheel power on the test bike | Claimed power |
|---|---|---|---|
| Yamaha R25 (2014 test) | 65 kg (already) | 29.43 hp @ 12,100 | 35.5 |
| Yamaha MT-25 (2015 test) | 63 kg (already) | 28.95 hp @ 12,200 | 35.6 |
| Kawasaki ZX-25R (2020 test) | 60 kg (already) | 41.62 hp @ 15,840, Full mode | 49.5 |
| TVS Apache RTR 200 4V (2016 comparison) | 57 kg | 17.55 hp @ 8,700 | 20.2 |
| Bajaj Pulsar NS200 (2016 comparison) | 57 kg | 19.99 hp @ 10,000 | 23.5 |
| Yamaha R15M (2022 test, reprinted by GridOto) | not stated | 15.67 hp @ 10,010 | 18.4 |

The 57 kg is given in both bikes' riding impressions. The article does not
say that the same rider made the timed runs. The ZX-25R was put on the dyno
in both power modes. Full mode is taken, because Low cuts power to 65 % and
the article names no mode for the runs. Left out: the Duke 250 test has no
dyno run. The CBR250RR was put on the dyno in three riding modes, and its
quarter-mile article names none. The All New CBR250R prints 23.33 hp without
naming a dyno.

The Sportisi readings sit at 0.82-0.87 of the claimed figure, close to
Sport Rider's median of 0.865. The sim's own wheel power on a synthetic curve
is about 0.91 of the claim, so five of these bikes now run with 6-11 % less
power. The Apache runs with 13 % more, because its catalog wheel curve, from
another dyno, read 15.5 hp.

**Result.** 0.2050 -> 0.2013 s. Entry 200-300 goes from 0.333 to 0.226 s,
0.08 s above its floor: the R25 moves from 0.62 to 0.04 s quick and the
MT-25 from 0.40 to 0.07 s quick. The two printed trap speeds now agree:
ZX-25R 160.7 -> 154.8 km/h against 153.6, and R15M 119.6 -> 116.9 against
114.5. On time, though, those two bikes now run 0.27 and 0.30 s slow, and
the Apache swings from 0.48 s slow to 0.61 s quick. Entry 150-200 goes 0.540 ->
0.560 s and the two small fours 0.249 -> 0.290 s. Both are recorded as
allowed regressions, because these are stated conditions, not a model
change.

What it suggests: with power and rider matched, the small bikes that now run
slow on time but right on trap speed (ZX-25R, R15M) point at the launch on a
first-motion Racelogic run. The MT-15 article and the Apache remain the
largest entry-150-200 misses.

## 10. Launch check and three more Indonesian tests (10 December, third pass)

**The launch lead does not hold.** Section 9 read the ZX-25R and R15M, slow
on time with the trap speed matched, as a sign that the simulated launch on
a first-motion Racelogic run is too slow. Across all 17 first-motion tests the
simulation is 0.18 s quick on average, not slow, and the bikes split both
ways at every power level: the Apache 0.61 s and the Pulsar NS200 0.37 s
quick, the R15M 0.30 s and the ZX-25R 0.27 s slow. MotoStatz's Dragy runs of
the R15 V3 and V4 and the Duke 200, the same small engines timed with a
1 ft rollout, agree within 0.16 s on time and 0.8 km/h on trap. No launch
change is justified.

The Indonesian speeds at 402 m do sit 5-9 km/h below the simulation on bikes
whose times agree (XSR155 +9.0, CBR150R +5.9, MT-25 GridOto +5.9, CB150R
+5.4 km/h), while the Dragy traps of the same engines agree. That is a source
difference (riders, weather, how the meter reads the speed), not a model
term. The top speeds Otomotif prints were reached on a 1 km track, so they
are not terminal speeds and are not used.

**Rows added, each read twice** (catalog bikes that had no benchmark):

| Row | Test | Conditions |
|---|---|---|
| Yamaha XSR155 | GridOto, 30 March 2020: 17.7 s @ 111.5 km/h | none stated |
| Honda CB150R StreetFire | Otomotif, 27 May 2021, 2021 model: 18.5 s @ 107.2 km/h | 15.01 hp at the wheel (Dynojet 250i, Sportisi) |
| Yamaha YZF-R15 V2 | Otomotif, 6 May 2014: 18.5 s | 65 kg tester, 14.29 hp at the wheel (same dyno) |

Not added: Otomotif's 2016 Supra GTR 150 test (catalog years start 2018),
its 2014 CBR150R (older model than the catalog's 2021 entry) and the Sonic
150R entry of its quickest-bike lists, whose own test article was not
found (the list alone gives no year of the test).

**Result.** 0.2013 -> 0.2003 s over 245 runs. Entry 150-200 0.560 -> 0.512 s
(the XSR155 is 0.12 s quick; the MT-15 article is still most of the class
error), commuter under 150 0.212 -> 0.175 s (CB150R 0.02 s slow, R15 V2
0.28 s quick).

## 11. The floor with a source-period term (15 December)

Sport Rider's 2015-16 sessions and Cycle World's sessions from 2017 read
slow as groups, but no reviewer can pick their rows out one by one
(reports/quick_classes_split_2026_12.md, section 6). So the group effect
goes into the target instead: `make accuracy` now gives each class a second
floor that also allows for the source and era a test comes from. The
simulation, the scored rows and the headline (0.2185 s over 282 runs) are
unchanged.

**How the term is estimated** (`accuracy_tracker.source_period_term`):

- A source-period is the publisher family of the headline-by-source table,
  split where a publisher's method or venue changed or its sessions were
  found to differ: Sport Rider to 2010 (the 2,000 ft strip, corrected),
  2011-14 and from 2015 (Fontana and Buttonwillow, uncorrected), and Cycle
  World to 2016 and from 2017.
- Only bikes with measured tests in more than one source-period count, and
  only the differences between one bike's tests. Each test is simulated
  under its own stated conditions, so the simulator's error on the bike is
  common to its tests and cancels. No offset comes from how the simulator
  scores a source's bikes.
- A period is a candidate when at least four bikes share it with another
  period. Fitted alone against the pooled rest, it keeps a term only if the
  term lowers the disagreement of its cross-period pairs with each bike
  left out of the fit in turn.

Offsets are in simulated minus published time: a negative one means that
period's published times are slower than the same bikes' other tests.

| Source-period | Bikes shared | Offset alone (s) | Cross pairs | Held out, no term (s) | Held out, with term (s) | Kept |
|---|---|---|---|---|---|---|
| Sport Rider to 2010 | 25 | +0.022 | 56 | 0.158 | 0.162 | no |
| Motorcyclist | 16 | -0.023 | 31 | 0.154 | 0.163 | no |
| Sport Rider 2011-14 | 13 | +0.032 | 30 | 0.207 | 0.222 | no |
| inSella | 11 | -0.194 | 11 | 0.280 | 0.269 | yes |
| Cycle World to 2016 | 10 | +0.133 | 17 | 0.183 | 0.178 | yes |
| MotoStatz and other Dragy runs | 9 | +0.006 | 13 | 0.199 | 0.220 | no |
| Indonesian press | 6 | +0.193 | 6 | 0.266 | 0.274 | no |
| Sport Rider 2015+ | 4 | -0.292 | 7 | 0.341 | 0.297 | yes |

Cycle World from 2017 shares only two bikes with another period, and they
point opposite ways: its Nightster test sits 0.77 s slower than inSella's,
its Rocket 3 R test 0.46 s quicker. It gets no term. Motorcycle Consumer
News (3 bikes) and MCN (1) have none either.

Fitted together, the three kept terms are Cycle World to 2016 +0.10 s,
Sport Rider 2015+ -0.26 s and inSella -0.19 s against the pooled rest. Net
of them, with each pair's bike left out of the fit, the noise of one pass is
0.1748 s over the same 138 pairs (0.1795 s without the term).

**What did not hold.** A term for all eight candidates together makes the
held-out disagreement worse (0.1795 -> 0.1824 s). One variant looked
better, 0.1722 s: every candidate fitted at once with the tests of the
periods that have too few shared bikes left out. Its verdict turns on one
bike (the Nightster, whose two tests are 0.77 s apart), and it puts the
Dragy and road-logger sources 0.23-0.54 s from the US magazines. Inside
each class the simulator's errors by source differ by about 0.1 s (sport
twins: Sport Rider to 2010 +0.02 s, MotoStatz +0.01 s, inSella -0.04 s). A
floor built on those offsets came out above the simulator's own error in
four classes (sport twins 0.213 s against 0.170 s, 600-1000 sport 0.174
against 0.171, touring 0.210 against 0.181, cruiser 1300+ 0.224 against
0.209). A floor the simulator already beats is not a floor, so that fit is
not used.

**The floor with the term.** Each measured test carries its period's offset
(fitted without that bike when the bike is one the term comes from) and the
pass noise net of the term. Offsets only say how sources sit apart, so each
class is taken at the one level that gives it the lowest floor: the best
any single simulator could do on its rows. A class tested in one
source-period keeps the plain floor; a class whose rows come from periods
that disagree gets the spread no single simulator can fit. Error is the
measured rows' weighted |error|, as before.

| Class | Measured rows | Error (s) | Floor (s) | Gap (s) | Floor with term (s) | Gap with term (s) |
|---|---|---|---|---|---|---|
| Mid twins 500-700 | 7 | 0.404 | 0.127 | +0.278 | 0.129 | +0.276 |
| Singles 300-500 | 15 | 0.354 | 0.140 | +0.214 | 0.155 | +0.199 |
| Mid twins 300-500 | 8 | 0.279 | 0.128 | +0.151 | 0.135 | +0.144 |
| Commuter under 150 | 7 | 0.257 | 0.137 | +0.120 | 0.134 | +0.123 |
| Two-stroke | 6 | 0.268 | 0.143 | +0.125 | 0.145 | +0.123 |
| Adventure 700+ | 12 | 0.270 | 0.140 | +0.130 | 0.148 | +0.122 |
| Litre hyper-sport 195 hp+ | 16 | 0.252 | 0.131 | +0.121 | 0.149 | +0.103 |
| Cruiser 700-1300 | 8 | 0.227 | 0.129 | +0.098 | 0.141 | +0.086 |
| Entry 150-200 | 8 | 0.223 | 0.143 | +0.080 | 0.140 | +0.083 |
| Big-bore road 1100+ | 8 | 0.187 | 0.110 | +0.077 | 0.111 | +0.077 |
| Cruiser 1300+ | 4 | 0.209 | 0.134 | +0.075 | 0.159 | +0.051 |
| Entry 200-300 | 11 | 0.181 | 0.125 | +0.056 | 0.134 | +0.048 |
| 600-1000 sport | 70 | 0.171 | 0.120 | +0.051 | 0.130 | +0.041 |
| Touring | 5 | 0.181 | 0.128 | +0.053 | 0.144 | +0.038 |
| Sport twins 600-1300 | 42 | 0.170 | 0.136 | +0.034 | 0.154 | +0.016 |

No class's floor is above its error. The term moves the floors by -0.004
to +0.025 s. It adds most where a class mixes inSella or Sport Rider's
2015-16 tests with others: cruiser 1300+ +0.025 s, the 195 hp class
+0.018 s, sport twins +0.017 s. Classes whose rows carry no kept term
(commuter, entry 150-200) fall slightly, at the lower pass noise.

**Re-ranked.** By gap with the term, the big-bike classes run adventure
+0.122 s, 195 hp+ +0.103 s, cruiser 700-1300 +0.086 s, big-bore road
+0.077 s, cruiser 1300+ +0.051 s, 600-1000 sport +0.041 s, touring
+0.038 s and sport twins +0.016 s. Adventure has the largest big-bike gap
both ways, so it is the next class audited row by row.
