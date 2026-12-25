# 150 to 350 cc misses: what is the tests and what is the simulation (25 December 2026)

Three leads were left when the measured tests went in on 24 December
(`reports/duet_measured_tests_2026_12.md`): the 2017 Pulsar NS 200 is 1.17 s
quick, the Apache RR 310 0.52 s quick, the CB350RS 0.39 s slow, and entry
150-200 cc went from 0.265 to 0.387 s (0.367 s after PR 386). This is a check
of each against main at 8d1d925. **Nothing in the corpus, the catalog or the
physics changed.** No figure below is new evidence strong enough to move a row,
and no rule that rests on how a test was done separates the outlier.

All simulated times here are timed from first motion unless noted.

## 1. Entry 150-200 cc: one test

The class holds one ZigWheels test, the 2017 NS 200. Its row went from an
estimate at weight 0.1 to a measured test at 1.0, and that is the rise:

| Entry 150-200 cc | Mean error |
|---|---|
| As scored | 0.367 s |
| Without the 2017 NS 200 | 0.255 s |

So the rise is not an offset shared by several Indian tests of this class. The
other large misses are the Apache RTR 200 4V (-0.69 s, Otomotif, with the test
bike's own dyno power) and the R15M (+0.34 s).

## 2. Is there an Indian road-test offset?

ZigWheels and BikeDekho (one team), scored tests:

| Bike | 0-60 km/h, sim / printed | 0-100 km/h | Quarter mile | Finish speed (km/h) |
|---|---|---|---|---|
| Pulsar NS 200 2017 | 3.74 / 4.86 | 9.84 / 12.58 | 17.18 / 18.35 | 120.1 / 112.9 |
| Duke 250 2018 | 3.27 / 3.51 | 7.61 / 8.49 | 15.86 / 16.45 | 133.4 / 125.0 |
| Gixxer 250 2019 | 3.33 / 3.62 | 8.68 / 9.80 | 16.44 / 16.98 | 125.6 / 119.9 |
| Dominar 400 2019 | 2.83 / 3.00 | 6.70 / 7.38 | 15.03 / 15.53 | 140.5 / 134.5 |
| CB300R 2019 | not printed | 6.96 / 7.35 | 15.32 / 15.57 | 135.8 / 132.2 |
| Pulsar F250 2021 | not printed | 9.41 / 10.00 | 16.89 / 17.19 | not printed |
| FZ25 2017 | 3.95 / 3.77 | 10.80 / 10.33 | 17.62 / 17.32 | 116.6 / 117.2 |

Six of the seven run slower than the simulation. By source, over every
measured four-stroke test of a 140 to 420 cc bike (sim minus test):

| Source | Tests | Mean | Median | Finish speed |
|---|---|---|---|---|
| ZigWheels and BikeDekho | 7 | -0.44 s | -0.50 s | +5.1 km/h |
| ZigWheels and BikeDekho, without the NS 200 | 6 | -0.31 s | -0.40 s | +4.6 km/h |
| inSella | 11 | -0.26 s | -0.22 s | not printed |
| Otomotif, GridOto, OtoRider | 30 | -0.14 s | -0.10 s | +3.3 km/h |
| Sport Rider | 7 | -0.03 s | +0.03 s | +1.6 km/h |
| MotoStatz (Dragy) | 8 | +0.12 s | +0.01 s | -0.7 km/h |

The size is about that of the other road-test loggers, and it has the same
shape: the simulation is too fast at the line. `reports/logger_splits_2026_12.md`
found this for the Indonesian tests and could not trace it to a stated
condition.

A constant taken off the seven tests, each time fitted on the other six, cuts
their mean error from 0.52 to 0.35 s (0.41 to 0.28 s without the NS 200). It is
**not applied**. It would be read off the simulation's own error, and the
tests do not support it when they are compared with each other instead:

| Bike | ZigWheels / BikeDekho, 0-100 km/h | Another publication | Difference |
|---|---|---|---|
| Duke 250 (second generation) | 8.49 s | Otomotif 8.6 s | -0.1 s |
| CB350RS | 11.99 s | inSella 12.2 s (GB350S) | -0.2 s |
| H'ness CB350 | 12.55 s | Autocar India 12.38 s (CB350, same engine) | +0.2 s |
| Apache RTR 200 4V BS VI | 12.23 s | Autocar India 12.4 s | -0.2 s |
| Hornet 2.0 | 14.44 s | Autocar India 13.97 s | +0.5 s |
| Pulsar NS200 BS VI | 11.68 s | Autocar India 10.98 s | +0.7 s |
| Apache RTR 200 4V, carburettor | 12.94 s | Otomotif 11.7 s | +1.2 s |
| MT-15 | 12.08 s | Otomotif 10.7 s | +1.4 s |

The difference runs from -0.2 to +1.4 s and is close to nothing on half the
bikes. That is session and bike, not a constant. The ZigWheels and BikeDekho
pages read state no altitude, weather, rider weight, load or number of runs, so
there is no condition to simulate either.

## 3. Pulsar NS 200 (2017): the odd one out, and it stays scored

Every instrumented run of this engine that was found (72 x 49 mm, same power
within 1 hp):

| Bike | Tester | 0-60 km/h | 0-100 km/h |
|---|---|---|---|
| 200NS 2012 | Otomotif (Racelogic) | 3.7 s | 10.1 s |
| 200NS 2012 | Autocar India | 4.11 s | not printed |
| RS 200 2015 | Autocar India | 3.76 s | 9.71 s |
| RS 200 2015 | MotorBeam (VBox) | 3.92 s | 10.12 s |
| NS200 2017 | Autocar India, in heavy rain | 4.55 s | not run |
| NS200 BS VI | Autocar India | 4.10 s | 10.98 s |
| NS200 BS VI | ZigWheels | 4.21 s | 11.68 s |
| **NS200 2017** | **ZigWheels (VBox)** | **4.86 s** | **12.58 s** |

* It is the slowest of them to both speeds, slower to 60 km/h than the same
  model in a downpour.
* The team's own comparison with the Apache RTR 200 (27 June 2017) says of the
  Pulsar that "the revs drop when you first open the clutch". A run that
  reaches 60 km/h in 4.86 s and then follows the simulation costs about 0.8 s
  over the quarter mile. The other 0.4 s is what the simulation is quick of
  this team's other tests (section 2).
* The same team gives 125 km/h as its true top speed, and gave the earlier
  200NS about 136 km/h in its RS 200 review of April 2015. The simulation has
  135 km/h for both.

This points to a slow bike or a slow launch in that test more than to a 1.17 s
error in the simulated NS 200, which is matched to 0.02 s on Otomotif's 2012
test. It is still not a reason to drop the row:

* The page names a VBox, the right bike and the right year. The remark about
  the clutch gives no launch speed, so it cannot be a row condition.
* The engine-family outlier rule (`scripts/outlier_review.py`) needs three
  measured quarter miles of one engine, and there are two. With a third in
  agreement with Otomotif's it would still pass: it lies about 1.16 s from the
  2012 test and the cut is 1.31 s.
* Changing that cut because this row fails to reach it would be choosing the
  result.

A quarter-mile time for the 200NS, RS 200 or NS200 from a third publication
is what would settle it. None was found: the Autocar India and MotorBeam pages
stop at 100 km/h.

## 4. Apache RR 310: the simulation agrees with the instrumented runs

| Apache RR 310 | 0-60 km/h | 0-100 km/h |
|---|---|---|
| Simulated | 3.04 s | 6.94 s |
| BikeDekho, BS IV bike | 2.86 s | 7.00 s |
| BikeDekho, BS VI bike | 3.03 s | 7.31 s |

The 0.52 s miss is against 15.46 s at 135 km/h, labelled "FastestLaps +
BikeWale". No page by a tester who printed that figure was found, and
FastestLaps does not allow automated reading, so its origin and its timing are
unknown. It is scored from a 1 ft rollout, the default for a source that
documents nothing. If it came from a VBox run timed from first motion, the
miss would be 0.20 s. That is a guess, so the row keeps its default and its
half weight. The simulated finish speed is 6.6 km/h high, the same pattern as
section 2.

## 5. CB350RS: power, drag and gearing hold; 0.4 s is unexplained

| CB350RS | Simulated | Measured |
|---|---|---|
| Rear-wheel power | 18.3 hp | 17.7 CV = 17.5 hp (inSella, Dynojet 150) |
| Top speed | 125.4 km/h | 125.7 km/h (inSella) |
| 0-60 km/h | 4.53 s | 4.34 s (ZigWheels) |
| 0-100 km/h | 12.60 s | 11.99 s (ZigWheels), 12.2 s (inSella) |
| 0-400 m | 18.29 s | 17.9 s (inSella) |

The gearbox is Honda's own (PR 385). Power is, if anything, generous and the
top speed is right, so neither is the cause. The whole gap is there by
100 km/h, half of it by 60. A 65 kg rider instead of 75 kg would close 0.2 s;
no page states one. The outlier spread between two bikes of one engine is
0.26 s, so 0.4 s is not far outside it. Nothing changed.

## 6. Leads

* **Pulsar NS200 BS6 (2020 on), catalog data.** The row still has a
  placeholder gearbox and a drag area of 0.359 m² against 0.440 for the two
  earlier NS200 rows of the same bodywork, and it is stored as a twin-cam at
  12.0:1. With the NS 200's drag area and gears, and the 14/39 sprockets of
  Bajaj's BS VI parts catalogue, it runs 16.99 s instead of 17.28 s, further
  from the two measured 0-100 km/h times. Bajaj's gear ratios for this version
  have not been read in a document of its own (the sprockets have). The row is
  scored only on an estimate at weight 0.1, so it is left for the next change
  that regenerates the catalog.
* **Drag at speed on small bikes.** The simulated top speed of the RS 200 is
  148.5 km/h against 141 km/h in two separate VBox tests. With section 2 this
  adds two more sources to the lead in `reports/commuter_bias_2026_12.md`,
  where a larger drag area fixed top speeds and road tests but made the
  MotoStatz rows worse.
* **Apache RTR 200 4V.** Autocar India (12.4 s) and ZigWheels (12.94 s and
  12.23 s) are all slower to 100 km/h than Otomotif's 11.7 s, and the
  simulation of Otomotif's bike, on its own dyno power, is quicker still
  (10.6 s in `reports/logger_splits_2026_12.md`). The published tests give no sign that Otomotif's
  run was a slow one, so this miss is more likely the simulation's.

## 7. Method

Bikes were simulated as the sweep does (catalog bike, `rollout_m = 0`), and
speeds read off the trace. The class and source figures use
`phys_weighted_sweep.scored_deltas`, so row conditions apply there and not in
the split tables. Web pages were read on 25 December 2026, once each except
where they were already in the corpus; none of the new figures is scored.

Pages:
[NS 200 road test](https://www.zigwheels.com/reviews-advice/reviews/2017-bajaj-pulsar-ns-200-road-test-review/27382/),
[NS200 v RTR 200, ZigWheels](https://www.zigwheels.com/reviews-advice/spec-comparo/bajaj-pulsar-ns-200-vs-tvs-apache-rtr-200-comparison-road-test-review/28273/),
[NS200 v RTR 200 v Hornet 2.0, ZigWheels](https://www.zigwheels.com/news-features/news/bajaj-pulsar-ns200-vs-tvs-apache-rtr-200-4v-vs-honda-hornet-20-performance-numbers-explained/41512/?is_amp=1),
[the same three, Autocar India](https://www.autocarindia.com/bike-comparison-reviews-amp/bajaj-pulsar-ns200-vs-honda-hornet-20-vs-tvs-apache-rtr-200-4v-comparison-420591),
[NS200 v RTR 200 v FZ25 in the rain, Autocar India](https://www.autocarindia.com/bike-comparison-reviews/2017-bajaj-pulsar-ns200-vs-tvs-apache-rtr-200-vs-yamaha-fz25-405694),
[200NS, Autocar India](https://autocarindia.com/bike-reviews/bajaj-pulsar-200ns-review-test-ride-316488/performance),
[RS 200, Autocar India](https://autocarindia.com/bike-reviews/2015-bajaj-pulsar-rs-200-review-road-test-394807/engine),
[RS 200, MotorBeam](https://www.motorbeam.com/?p=138576),
[RS 200, ZigWheels on Bajaj's site](https://www.globalbajaj.com/bahrain/english/riders/reviews/pulsar/pulsar-rs-200/zigwheels),
[200NS v Duke 200, Otomotif](https://otomotifnet.gridoto.com/read/231043357/komparasi-performa-dan-handling-pulsar-200ns-vs-duke-200),
[MT-15 v RTR 200, BikeDekho](https://bikedekho.com/news/yamaha-mt-15-vs-tvs-apache-rtr-200-real-world-performance-comparison?amp=1),
[RR 310 BS VI, BikeDekho](https://bikedekho.com/tvs/akula-310/road-test-tvs-apache-rr-310-bs6-road-test-review),
[CB350RS v H'ness, ZigWheels](https://www.zigwheels.com/news-features/news/honda-cb350rs-vs-hness-cb350-performance-numbers-compared/41518/?is_amp=1),
[CB350, Autocar India](https://www.autocarindia.com/auto-features/honda-cb350-performance-tested-and-explained-441376),
[GB350S, inSella](https://www.insella.it/prova/honda-gb350s-2025),
[Dominar 400 v 390 Duke, ZigWheels](https://www.zigwheels.com/reviews-advice/spec-comparo/2019-bajaj-dominar-400-vs-ktm-390-duke-comparison-review/33591/).
