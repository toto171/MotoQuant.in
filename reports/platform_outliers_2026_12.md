# Engine-family outliers among the measured tests (December 2026)

The benchmark review (`scripts/benchmark_review.py`) holds estimates, owner
runs and unverified citations that contradict the measured corpus, and never
holds a measured test. Two measured tests of one machine can still disagree
by far more than one pass's noise. The 2019-20 MT-15 was scored on
OtoRider's Racelogic test (19.6 s); Otomotif's Racelogic test of the 2021
MT-15 (17.3 s) is 2.3 s quicker, and the sim sits between them. With one test
per bike nothing shows which one is wrong. With several measured tests of
the same engine in different bikes, it does.

## The rule (`scripts/outlier_review.py`)

- Bikes are grouped by engine: manufacturer, bore and stroke to the nearest
  millimetre, cylinder count and stroke type. The MT-15 V1 and V2, YZF-R15
  V3 and V4, R15M and XSR155 make one group (58 x 59 mm single); the YZF-R15
  V2 (57.3 mm bore) is another.
- Every bike in a group is simulated the way the published sweep does (its
  own mass, gearing and drag, each test's own timing, distance and stated
  conditions), so a test's residual (sim minus test) carries the bikes'
  differences and leaves the test's own.
- A group needs three independent measured tests: source weight 0.7 or more,
  one pass printed twice counted once, a row scored on two bikes of the group
  counted once at its mean residual.
- A test's deviation is its residual minus the median residual of the other
  tests of its group. The spread is the robust standard deviation of every
  deviation in every group (1.4826 x median absolute deviation).
- A test more than 5 spreads from the others is held. It is listed under
  `outliers` in `scripts/benchmark_holds.json` with the evidence (the other
  tests and their residuals), and `sweep_lib` leaves that one row out of
  binding and scoring. The bike keeps its other tests; a bike whose only
  test is held has no benchmark until another measured test arrives.
- `scripts/check_benchmark_review.py` (in `make check`) recomputes the rule
  and fails if the file differs (row ids only: residuals move with every
  catalog edit). The 95 bikes of the 30 groups simulate in about 4 s on the
  Rust core and take minutes without it, so without the core the gate skips
  this part; CI checks it in the accuracy workflow, which builds the core
  (`--require-native`).

## Choosing the cut, on the whole corpus first

30 engine groups have three or more measured tests: 157 tests on 95 bikes.
The spread of their deviations is 0.236 s. The pass noise of one bike
(the same bike timed in separate sessions, `accuracy_tracker.pass_noise`) is
0.175 s over 131 pairs: smaller, because two tests of one bike share its
catalog errors, while bikes of one engine each carry their own (drag,
gearing, power).

The largest deviations:

| Test | Bikes | Deviation | Spreads |
|---|---|---|---|
| OtoRider MT-15, 19.60 s | MT-15 V1 | -1.51 s | -6.4 |
| inSella CMX500 Rebel, 15.20 s | CMX500 Rebel | -1.01 s | -4.3 |
| Otomotif MT-15 (2021), 17.30 s | MT-15 V2 | +0.92 s | +3.9 |
| MotoStatz RC 390, 13.16 s | RC 390 | +0.69 s | +2.9 |
| MotoStatz CB500F, 13.36 s | CB500F | +0.64 s | +2.7 |
| Otomotif MX King 150 (2015), 19.30 s | Y15ZR | -0.64 s | -2.7 |
| inSella Duke 390 (2013), 14.40 s | Duke 390 | -0.60 s | -2.6 |
| Cycle World Z1000 8/14, 10.38 s | Z1000 | +0.60 s | +2.5 |
| Cycle World Katana 2020, 10.86 s | Katana | -0.59 s | -2.5 |
| Sport Rider Ninja 300 9/15, 14.91 s | Ninja 300 | -0.58 s | -2.4 |

What each cut would hold:

| Cut | Seconds | Held |
|---|---|---|
| 4 x pass noise | 0.70 | OtoRider MT-15, inSella Rebel 500, Otomotif MT-15 |
| 5 x pass noise | 0.88 | the same three |
| 4 x spread | 0.94 | OtoRider MT-15, inSella Rebel 500 |
| 4.5 to 6 x spread | 1.06 to 1.42 | OtoRider MT-15 |

At 4 to 5 times the pass noise the rule holds two tests nothing else
contradicts:

- **Otomotif's MT-15.** Its splits, 0-100 km/h (10.7 s) and speed at 402 m
  are consistent with each other, and BikeDekho's 0-100 km/h (12.08 s) is
  also quicker than the sim's (12.5 s). The sim's MT-15 is slow from the
  launch, and its catalog drag is what sets it behind the R15 V3 in the sim
  (`reports/se_asia_150_tests_2026_12.md`). Holding it would hide that.
- **inSella's Rebel 500.** inSella timed the Rebel and the CL500, one
  engine, 0.9 s apart, and the group's other tests scatter both ways
  (MotoStatz's CB500F +0.64 s, inSella's CL500 -0.43 s). The spread there is
  the bikes', not one test's.

OtoRider's MT-15 is the only test past 4.5 spreads, and the only one that
other figures from the same article contradict: its 0-100 km/h (15.8 s) is
3 to 5 s slower than the sim's, Otomotif's and BikeDekho's, and the XSR155
the same article timed beside it ran 18.9 s, 1.2 s slower than GridOto's
test of that bike (17.7 s). The whole session reads slow. So the cut is set at 5
spreads (1.18 s here): it holds that test alone, and it moved nothing else
between 4.5 and 6 spreads. Within single bikes (18 bikes with three or more
tests) the largest deviation is 0.58 s (Sport Rider's 9/15 Ninja 300), far
inside the cut.

## Effect

The 2019-20 MT-15 has no other test, so it is unscored until one arrives.

| | Before | After |
|---|---|---|
| Headline | 0.2336 s over 284 | 0.2287 s over 283 |
| Bias | -0.0178 s | -0.0120 s |
| Entry 150-200 | 0.479 s over 12, bias -0.055 | 0.370 s over 11, bias +0.106 |

Every other class is unchanged. Recorded with `ALLOW_REGRESSION` (one bike
fewer is scored).
