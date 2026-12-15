# inSella 0-400 m tests, second batch: cruisers, mid twins, singles, touring (December 2026)

Follows `reports/insella_tests_2026_12.md`, which explains the source, the
timing convention (first motion, scored on the sim's 400 m split) and the
first 16 tests. This batch reads 25 more inSella road tests of catalog bikes
in the classes that were still short of measured rows: both cruiser classes,
mid twins, singles, touring bikes and the small fours.

## Reads and decisions

Every page was read twice, the second time blind by a separate reader given
only the URL and the bike (`scripts/insella_tests.json`, `first_read` and
`second_read`). Every measured figure agrees between the two reads. Tests to
2023 name a Corrsys-Datron DAS-1 optical sensor, tests from 2024 a
Leane / Suchy GPS logger; the ZX-4RR page (2026) names none.

| Decision | Rows | Bikes |
|---|---|---|
| Benchmark row | 15 | Super Meteor 650, Interceptor 650, Challenger (Dark Limited), Scram 411, CMX500 Rebel, CL500, Diavel 1260 S, Leoncino 500, 502C, X-ADV 750, CB350RS (on the GB350S test), F 850 GS (Rallye), R 1250 RT, 450MT, Ninja ZX-4RR |
| Second test | 6 | Nightster, Vulcan S, Rocket 3 R, SR400, FTR 1200 S, V-Strom 1050 (SE) |
| Excluded | 4 | Bear 650, 450MT 2026 page, NT1100, TRK 502 (below) |

The ZX-4RR, Interceptor 650 and Super Meteor 650 rows replace a prose
estimate and two DERIVED rows (0-100 km/h times 1.6); the V-Strom 1050 and
SR400 had only aggregator rows and are now scored on inSella's test.

Excluded:

- **Bear 650 (2025).** Its table is the 2019 Interceptor 650 test, figure for
  figure (top speed, times, roll-ons, braking; only kW and rpm rounded
  differently). A new guard test refuses any table that matches a different
  bike's test.
- **450MT, 2026 page.** The 2024 test reprinted with a few cells changed
  (0-400 m 14.1 to 14.3 s, the dyno kW, braking, the declared weight) and
  the rest equal; the original 2024 page is used.
- **NT1100 (2022).** The 0-400 m cell is printed "2,1".
- **TRK 502 (2017).** The page prints 14.4 s, and both reads agree, but the
  same table's 0-100 km/h (6.95 s) and 0-1000 m (30.35 s) are the slowest of
  inSella's three Benelli 500 tests at the same dyno power (40 to 41 CV),
  while its 0-400 m would be the quickest by 0.65 s.

Also left unread or unused: reprints (Rebel 2021, Leoncino 2024, 502C 2022,
Vulcan S, Nightster Special 2026, the last altered), pages with a blank
table (Low Rider S 2021, R 18 First Edition 2021), a GSX-S1000GX with side
cases and an Akrapovič system, variants the catalog does not list
(TRK 502 X, Rebel 1100 Tour DCT, Svartpilen 701) and bikes outside their
catalog year band (RC 390 2015, BN 302 2016, Tiger 900 GT Pro 2022).

## A consistency check on each table

inSella's 0-100 km/h and 0-1000 m pin its 0-400 m down closely. Over the 46
distinct tables read in both batches, a linear fit of 0-400 m on those two
leaves a robust standard deviation of 0.17 s. Fitted on every other table
(leave one out):

| Table | Printed 0-400 m | Predicted | Robust SDs |
|---|---|---|---|
| Benelli TRK 502 2017 | 14.40 | 15.22 | -5.4 |
| Royal Enfield Hunter 350 2025 | 18.60 | 19.12 | -2.8 |
| Kawasaki Ninja ZX-4RR 2026 | 12.70 | 12.27 | +2.7 |
| Harley-Davidson Nightster 2023 | 11.90 | 12.30 | -2.5 |

Every other table is within 2. The TRK 502 is the only one past the 3.5 SD
cut the benchmark review uses, so its printed 0-400 m is taken as a
misprint and the row is not used. `tests/test_insella_tests.py` runs the same
fit and fails if any table in use sits more than 3.5 SDs off.

## Result

| | Before | After |
|---|---|---|
| Headline (weighted mean abs ET error) | 0.2203 s, 255 bikes | 0.2297 s, 267 bikes |
| Bias | -0.0011 s | -0.0297 s |
| The same 255 bikes | 0.2203 s | 0.2206 s |
| The 12 bikes scored for the first time | (none) | 0.385 s |
| Pass noise (same-bike pairs) | 0.163 s, 125 pairs | 0.171 s, 129 pairs |

| Class | Before | After | Noise floor, gap |
|---|---|---|---|
| Cruiser 1300+ | 0.258 s, 3 bikes, no floor | 0.221 s, 4 bikes | 0.128 s, gap +0.09 |
| Cruiser 700-1300 | 0.326 s, 9 bikes | 0.302 s, 10 bikes | 0.123 s, gap +0.13 |
| Touring | 0.270 s, 4 bikes | 0.221 s, 5 bikes | 0.122 s, gap +0.10 |
| Small-cc I4 | 0.290 s, 2 bikes | 0.138 s, 2 bikes | no floor |
| Mid twins 500-700 | 0.329 s, 8 bikes | 0.422 s, 10 bikes | 0.125 s, gap +0.32 |
| Mid twins 300-500 | 0.282 s, 8 bikes | 0.329 s, 11 bikes | 0.125 s, gap +0.21 |
| Singles 300-500 | 0.360 s, 18 bikes | 0.377 s, 20 bikes | 0.137 s, gap +0.25 |
| Adventure 700+ | 0.264 s, 13 bikes | 0.284 s, 15 bikes | 0.137 s, gap +0.15 |
| Sport twins 600-1300 | 0.136 s | 0.141 s | gap +0.01 |

The headline rose because 12 more bikes in the weakest classes are scored
against a measurement at all (0.385 s on average). The bikes that moved
from an estimate or aggregator row to a measured test, or gained a second
test, net out: the same 255 bikes moved by 0.0003 s. The Interceptor 650,
Super Meteor 650 and SR400 changed sign (their estimates had them 0.31 to
0.55 s slow, inSella's tests have them 0.31 to 1.10 s quick), and the
ZX-4RR moved from 0.45 s slow on a prose estimate to within 0.01 s.
Recorded with `ALLOW_REGRESSION`. The cruiser
classes and touring improved; the mid twins and singles widened.

Per bike, from first motion (sim minus test, s), with the sim's speed at
1000 m against the top speed inSella measured (km/h):

| Bike | 0-400 m | 0-100 km/h | 0-1000 m | 400-1000 m | Sim at 1000 m | Test top speed |
|---|---|---|---|---|---|---|
| Royal Enfield Super Meteor 650 2023 | -0.31 | -0.26 | -1.25 | -0.94 | 167 | 156 |
| Royal Enfield Interceptor 650 2018 | -0.33 | -0.30 | -0.71 | -0.38 | 166 | 172 |
| Harley-Davidson Nightster 2022 (second test) | +0.32 | +0.52 | -0.54 | -0.86 | 196 | 179 |
| Indian Challenger 2020 | -0.22 | +0.15 | -2.15 | -1.93 | 217 | 172 |
| Kawasaki Vulcan S 2015 (second test) | -0.19 | +0.00 | -0.75 | -0.56 | 177 | 174 |
| Royal Enfield Scram 411 2022 | -0.31 | -1.14 | -1.32 | -1.01 | 133 | 126 |
| Honda CMX500 Rebel 2017 | -0.89 | -0.93 | -2.31 | -1.42 | 165 | 151 |
| Honda CL500 2023 | -0.31 | -0.28 | -1.11 | -0.80 | 173 | 164 |
| Ducati Diavel 1260 S 2019 | +0.40 | +0.49 | +0.22 | -0.18 | 251 | 250 |
| Triumph Rocket 3 R 2020 (second test) | -0.19 | -0.09 | -0.51 | -0.32 | 232 | 224 |
| Benelli Leoncino 500 2018 | -0.87 | -0.68 | -2.38 | -1.51 | 169 | 154 |
| Benelli 502C 2020 | -0.74 | -0.60 | -1.60 | -0.86 | 162 | 160 |
| Yamaha SR400 2014 (second test) | -1.10 | -2.55 | -2.95 | -1.85 | 137 | 124 |
| Indian FTR 1200 S 2019 (second test) | -0.29 | +0.11 | -1.51 | -1.22 | 222 | 196 |
| Honda X-ADV 750 2021 | -0.39 | -0.12 | +0.04 | +0.43 | 155 | 165 |
| Honda CB350RS 2021 (GB350S test) | -0.03 | -0.35 | -0.23 | -0.20 | 126 | 126 |
| BMW F850GS 2018 (Rallye test) | -0.40 | -0.14 | -0.96 | -0.56 | 203 | 201 |
| BMW R 1250 RT 2021 | -0.04 | +0.04 | -0.72 | -0.68 | 240 | 228 |
| CFMoto 450MT 2024 | +0.03 | -0.03 | -1.35 | -1.38 | 174 | 155 |
| Suzuki V-Strom 1050 2020 (SE test) | -0.16 | -0.13 | -0.52 | -0.36 | 211 | 200 |
| Kawasaki Ninja ZX-4RR 2023 | +0.00 | +0.42 | -0.44 | -0.44 | 218 | 213 |

Bikes with two tests now: the Nightster is 0.44 s quick of Cycle World's
2022 test and 0.32 s slow of inSella's 2023 test, two measured tests 0.62 s
apart; the Vulcan S is 0.25 s slow of MotoStatz and 0.19 s quick of inSella;
the Rocket 3 R 0.15 s slow of Cycle World and 0.19 s quick of inSella; the
FTR 1200 S quick of both (0.21 and 0.29 s).

## Leads

- **Top end on upright bikes and cruisers.** Over the 400-1000 m segment the
  sim is 0.81 s quick on average (sd 0.59 s, 20 of 21 bikes quick), more
  than the first batch's 0.52 s, and on 19 of 21 bikes the sim's speed at
  1000 m is above the top speed inSella measured (by up to 44 km/h on the
  Challenger). Over the first 400 m the same bikes are 0.29 s quick. Either
  the catalog drag of upright bikes with a seated rider is too low (the
  Leoncino carries a CdA of 0.43 m2, the Rebel 500 0.47 m2), their power
  falls off at speed, or inSella's tester rides upright on the road. inSella
  does not say where it measures top speed, so a short venue could cap that
  figure, but the 0-1000 m times do not depend on it. Passed to the top-end
  lane; not a tuning target for this lane.
- **Same engine, different tests.** The Rebel 500 and CL500 share a 471 cc
  twin; inSella timed them 0.9 s apart at 39 and 43 CV on its dyno. The
  Himalayan 411 and Scram 411 both made 23.1 CV and ran 18.1 and 17.7 s; the
  Interceptor 650 and Super Meteor 650 43.4 and 43.5 CV and 14.7 and 15.0 s.
  inSella's dyno power is still not used as a row condition (it reads 0.82
  to 1.03 of the claimed figure), so the Rebel's low test-day power counts
  against the sim.
- **Diavel 1260 S** runs 0.40 s slow over 400 m and 0.22 s slow over 1000 m,
  the only bike of the batch slow over both: its launch, not its top end.
- **0-100 km/h** correlates 0.81 with the 400 m error and scatters almost
  twice as much (sd 0.67 s against 0.37 s), as in the first batch: a launch
  diagnostic, kept out of the headline.

## Next

- Entry 150-200 cc: a dated measured test of the MT-15 or R15 V3/V4 (the
  MotoStatz R15 rows are one undated page, now advisory).
- Two-strokes and commuters: period tests with a stated method.
- The 400-1000 m segment as an unscored top-end comparison in the sweep
  report, as proposed in the first write-up.
