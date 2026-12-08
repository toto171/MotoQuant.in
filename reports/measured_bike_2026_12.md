# The test bike as measured, and a retune that moved nothing

8 December 2026. Second part of `reports/test_conditions_2026_12.md`, which
put each benchmark's stated venue, correction and rider into its simulation
and ended with three things to do: put measured weights into the catalog,
simulate each Sport Rider test with the bike the magazine weighed and ran on
its dyno, and only then retune the class parameters, on the runs whose
conditions are known.

All three are done here. No physics changes and the pinned reference times
do not move (K5 10.0941 s, R1 10.1380 s, Hayabusa 10.1133 s).

## The short answer

* **Weighted error 0.2092 s → 0.2049 s** over the same 237 matched runs;
  finish speed 4.67 → 4.35 km/h. The weighted bias is now +0.006 s in time
  and +0.04 km/h in speed: on average the simulation is neither quick nor
  slow, at the start or at the top end.
* 54 catalog bikes now carry the weight Sport Rider read off its scale. They
  were 13.6 kg too light on average, 12 of them by more than 20 kg.
* The 52 Sport Rider benchmark rows are simulated with the test bike's own
  weight and rear-wheel power. Those rows go from 0.201 s to 0.188 s, and
  from 4.3 to 3.7 km/h in finish speed. Sport twins close (0.175 → 0.150 s).
* The retune asked every class, with cross-validation, whether any launch,
  grip or loss parameter should move. **None should.** Two classes showed a
  gain that survived cross-validation, and both turned out to be one group of
  tests fitted at another's expense. The universal launch constant stays at
  0.80.
* What is left in the Sport Rider rows is an offset between the magazine's
  two eras, 0.25 s wide, that no stated condition explains. It is the
  weather and the rider of days nobody recorded.

| | Weighted \|error\| | Bias | Finish speed \|error\| | Bias |
|---|---|---|---|---|
| Generic day everywhere (7 December) | 0.2173 s | +0.001 s | 4.78 km/h | |
| Stated venue, correction and rider (PR 203) | 0.2092 s | −0.026 s | 4.67 km/h | +1.41 km/h |
| + measured kerb weights in the catalog | 0.2089 s | −0.012 s | 4.54 km/h | +0.76 km/h |
| + each test bike's own weight and power | **0.2049 s** | +0.006 s | **4.35 km/h** | +0.04 km/h |

The same 237 runs scored on the generic day with the catalog's bike give
0.2196 s (it was 0.2159 s before the weights: the heavier, truer bikes are
slower, and on the generic day the Sport Rider rows were already slow).

## Measured kerb weights in the catalog

Sport Rider weighed every test bike with a full tank. The first report found
that catalog bikes built from a published kerb weight agree with that scale
within 1.1 kg (12 bikes), and that bikes built from a maker's claimed dry
weight, to which the importer adds a fluid allowance, are far lighter.

54 of those bikes now take the scale figure as their kerb weight
(`scripts/measured_kerb_weights.json`; the spec carries the figure in
`wet_mass_kg` with the Sport Rider row it comes from).

* The rule: the same model, a model year inside the catalog entry's year
  band, and the earliest such year when the magazine weighed the model more
  than once. Later weighings of the same generation agree within 1 to 2 kg.
* Size of the correction: +13.6 kg on average (median +12.7), from −5.4 kg
  (BMW S 1000 RR 2015) to +30.7 kg (GSX-R1000 2007, Monster 1200). The
  Suzuki GSX-R family of 2006 to 2011 and the Hayabusa of 2008 are all 23 to
  31 kg heavier than the catalog had them.
* Two variants are used because the magazine weighed no other: the Monster
  1200 S for the Monster 1200 and the half-faired Bandit 1250S for the
  Bandit 1250. Both say so in the file.
* Left out: the ZX-14R of 2012, whose printed pair (562 lb full, 547 lb
  empty) cannot both be right for a 5.8 gal tank; and the catalog twin of the
  pinned YZF-R1, which changes with the pin and not before (the scale says
  it is 15.6 kg heavier than the entry).

On its own this moves the headline very little (0.2092 → 0.2089 s) and does
what a weight correction should: the finish-speed bias halves (+1.41 →
+0.76 km/h), and for 600 to 1000 cc sport bikes it goes from +1.2 km/h to
zero. Big-bore road bikes get worse (0.222 → 0.252 s): they were already
slow, and the true weight shows it. The next step explains why.

The pinned reference bikes are untouched. They are lighter than the scale
too (K5 18 kg, Hayabusa 12 kg), which is one more finding for the pin
decision that is still with the owner.

## The test bike as measured

A magazine test bike is one motorcycle, and Sport Rider printed its weight
and its dyno figure next to its quarter mile. Those are conditions of the
run in the same sense as the track's altitude. For each of the 52 Sport
Rider benchmark rows, `scripts/benchmark_conditions.json` now names the row
of the magazine's dyno and weight table (`measured_bike`) and carries:

* `bike_wet_mass_kg`, the scale weight with a full tank (51 rows; the 848
  EVO's pair is a misprint and is left out);
* `wheel_power_hp`, peak rear-wheel power on the magazine's dyno (52 rows).

The weight replaces the catalog's kerb weight for that run. The power scales
the catalog's torque curve until the simulated bike puts the measured peak
through its rear wheel on the reference day
(`benchmark_conditions.scale_to_wheel_power`); the shape of the curve, the
rev range and the gearing stay the catalog's. The run is then made on the
stated test day, so thin air takes its share of the measured power as well.

Rows with stated conditions, scored three ways (`conditions_delta` in the
sweep report):

| Rows | n | Generic day | Stated day, catalog bike | Stated day, bike as measured |
|---|---|---|---|---|
| All with stated conditions | 58 | 0.235 s | 0.201 s | **0.188 s** |
| finish speed | 54 | 4.80 km/h | 4.31 km/h | **3.71 km/h** |
| Sport Rider to 2010 (2,000 ft, corrected) | 39 | 0.218 s | 0.168 s | 0.164 s |
| Sport Rider from 2011 (uncorrected) | 13 | 0.282 s | 0.248 s | 0.203 s |

By class, catalog bike against bike as measured: sport twins 0.175 → 0.150 s,
big-bore road bikes 0.252 → 0.195 s, 600 to 1000 cc sport 0.152 → 0.160 s,
195 hp and up 0.133 → 0.135 s.

The largest single moves are power, not weight. The Bandit 1250 made 97.6 hp
at the wheel against a rated 98 PS at the crank and is 0.43 s quicker as
measured; the Aprilia Tuono 1000 R (109.4 hp) and RSV Mille (109.8 hp) made
about 0.80 of their rating and are 0.3 s slower; the 2008 CBR1000RR made
153.9 hp and is 0.30 s slower. A rated figure is a poor guide to a
particular test bike in both directions.

The headline keeps scoring the product, the catalog's bike, on every row
whose tester did not measure its bike (185 of 237). `generic_day` in the
accuracy baseline is the whole corpus scored with the catalog's bike on the
generic day.

## The retune

`scripts/tune_known_conditions_2026_12.py` asks, class by class, whether a
parameter should move now that the conditions are out of the comparison.

* Objective: weighted time error plus 0.01 s per km/h of finish-speed error,
  on the published sweep's rows and scoring. A row whose source states its
  conditions weighs three times its source weight.
* Candidates: grip scale (0.85 to 1.25), launch share (0.85 to 1.15),
  parasitic losses (0.7 to 1.3) and launch rpm (0.5 to 0.8 of redline), one
  at a time, then the best single change with each value of the others.
* A class moves only if (1) the gain on held-out rows, in grouped 5-fold
  cross-validation repeated 40 times, exceeds 0.005 s and twice its spread;
  (2) it has at least 8 rows in 6 groups; (3) no group of five or more tests
  run under the same conditions gets worse by more than 0.01 s.

| Class | Rows | Stated | Shipped | Best in sample | Held-out gain | Verdict |
|---|---|---|---|---|---|---|
| 600–1000 sport | 75 | 39 | 0.160 s | grip 0.95, launch share 1.05: 0.147 s | +0.016 ± 0.002 s | keep: worse on Sport Rider's later tests |
| Sport twin | 42 | 11 | 0.150 s | grip 0.95: 0.147 s | −0.006 ± 0.005 s | keep |
| Litre sport 195 hp+ | 28 | 2 | 0.135 s | none | | keep: shipped is the optimum |
| Single 300–500 | 12 | 0 | 0.310 s | 0.286 s | −0.047 ± 0.022 s | keep |
| Adventure | 10 | 0 | 0.250 s | launch share 0.85, launch rpm 0.5: 0.146 s | +0.065 ± 0.038 s | keep: inside the noise |
| Entry 200–300 | 10 | 3 | 0.387 s | grip 0.85, launch rpm 0.5: 0.372 s | +0.139 ± 0.040 s | keep: worse on the generic-day rows |
| Entry 150–200 | 10 | 0 | 0.508 s | grip 0.85: 0.502 s | −0.029 ± 0.017 s | keep |
| Big-bore road | 9 | 1 | 0.195 s | 0.172 s | +0.001 ± 0.012 s | keep |
| Cruiser 700–1300 | 9 | 0 | 0.335 s | 0.267 s | −0.013 ± 0.038 s | keep |
| Mid twin 300–500 | 8 | 0 | 0.241 s | 0.181 s | +0.044 ± 0.025 s | keep: inside the noise |
| Six thinner classes | 1 to 7 | | | | | not fitted |

Every class has an in-sample "improvement"; that is what fitting a handful
of rows with four parameters gives. Held out, most of them lose.

The two that pass cross-validation are instructive:

* **600–1000 sport.** A sharper launch helps the 31 Sport Rider rows from
  its 2,000 ft era (0.175 → 0.138 s) and hurts its 7 later rows (0.198 →
  0.230 s) and the 36 generic-day rows (0.137 → 0.142 s). It is fitting the
  offset between two eras of one magazine, not a property of the class.
  Cross-validation cannot see that, because every fold has the same mix of
  eras; the third rule exists for it.
* **Entry 200–300.** A slower launch helps the three rows with stated
  conditions (two Indonesian tests where a light rider makes the simulation
  0.6 s quick) and nearly doubles the error of the seven others (0.237 →
  0.457 s). The triple weight on three rows did that.

**The launch constant.** One scan of `LAUNCH_WHEELIE_CONTROL` on the same
scoring:

| Constant | All 237 | Bias | 52 rows with a measured bike | Bias |
|---|---|---|---|---|
| 0.78 | 0.2137 s | +0.045 s | 0.194 s | +0.081 s |
| **0.80 (shipped)** | **0.2049 s** | +0.006 s | 0.174 s | +0.030 s |
| 0.82 | 0.2041 s | −0.031 s | 0.160 s | −0.017 s |
| 0.84 | 0.2130 s | −0.065 s | 0.165 s | −0.061 s |

The optimum is flat between 0.80 and 0.82 and the bias crosses zero at
0.80. The measured-bike rows prefer 0.82 by 0.013 s, the same era offset as
above. Moving it would re-pin the three reference bikes for a millisecond of
headline; it stays.

## What is left

With venue, correction, weight and power all taken from the source, Sport
Rider's two eras still sit on opposite sides of the simulation:

| | n | Time bias | Finish-speed bias |
|---|---|---|---|
| To 2010 (2,000 ft, corrected to sea level) | 39 | +0.092 s (sim slow) | −1.97 km/h |
| From 2011 (1,200 ft or lower, as run) | 13 | −0.161 s (sim quick) | +2.01 km/h |

That is 0.25 s and 4 km/h between two sets of runs by the same magazine with
the same dyno. Speed at the finish barely depends on the launch, so this is
not technique. It is air and wind: the later tests were printed as run, at
whatever temperature the day had, and neither era states its weather. A
10 °C warmer day costs about 0.07 s in this simulation, a 3 m/s headwind
0.09 s and 1.4 % of finish speed.

No parameter of the model should absorb that, and the retune confirms that
none can without making other tests worse. The remaining 0.16 to 0.20 s on
well-documented sport-bike runs is the spread between test days.

The classes that are still clearly off (adventure −0.13 s, entry bikes −0.21
to −0.26 s, big-bore road +0.19 s, 500 to 700 cc twins +0.24 s) have no rows
with stated conditions beyond the three Indonesian tests, and their finish
speeds are off in the same direction as their times. That is power, weight
or drag data, the same conclusion as the gearing report, and the weight
correction above is the kind of fix that works: where a tester measured the
bike, big-bore road bikes went from 0.252 to 0.195 s.

## Still open

* 222 catalog bikes are still built from a claimed dry weight with no scale
  figure to replace it. Makers mean different things by "dry" (no fuel only,
  or no fluids at all), so one allowance cannot be right for all of them.
  For the 54 bikes above the scale was 30 kg over the claimed dry weight on
  average, against the 16 kg of fluids the importer added. Each needs a published kerb weight.
* Cycle World printed scale weights and dyno figures for many of its test
  bikes too. There is no table of them: each road test has to be opened and
  read twice. Its rows keep the catalog's bike until that is done.
* The reference bikes: lighter than Sport Rider's scale, on gearing two of
  them do not have, and 0.25 to 0.30 s slower than their own tests. All of
  that waits for the pin decision.
* Weather. A source that states its day would be worth more than any of the
  above, and none of the magazines in the corpus does.

## Files

| File | What it is |
|---|---|
| `scripts/measured_kerb_weights.json` | The 54 catalog bikes, the Sport Rider row behind each weight, the two left out |
| `motoquant/scraper/known_bikes*.py` | The 54 specs: `wet_mass_kg` from the scale, with the row cited |
| `scripts/benchmark_conditions.json` | `measured_bike` and the two measured figures on the 52 Sport Rider rows |
| `scripts/benchmark_conditions.py` | `bike_wet_mass_kg`, `wheel_power_hp`, `sim_wheel_power_hp`, `scale_to_wheel_power` |
| `scripts/phys_weighted_sweep.py` | The `test_day` scoring level (stated day, catalog bike) in `conditions_delta` |
| `scripts/tune_known_conditions_2026_12.py` | The cross-validated class retune and the launch-constant scan |
| `reports/tune_known_conditions_2026_12.json` | Its output: every class's candidates, held-out gains and verdicts; the scan |
| `reports/acc_final_2026_12_08_measured_bike.json` | The accuracy sweep after this change |
| `tests/test_measured_kerb_weights.py`, `tests/test_benchmark_conditions.py` | Guards: table, list and catalog agree; measured figures are the table's |
| `artifacts/surrogate/` | Instant-estimate model v2.35, retrained on the new catalog |
