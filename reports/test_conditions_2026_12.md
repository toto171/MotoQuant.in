# Test conditions: is each benchmark simulated the way its test was run?

8 December 2026. Follows `reports/gearing_final_report_2026_12.md`, which
ended with the question of where the remaining error comes from. This report
asks an earlier question: when the simulation is compared with a published
run, is it simulating the same run?

Until now it was not. Every benchmark was simulated on one generic day and
compared with whatever the source printed. Only the timing start (1 ft
rollout or first motion) followed the source. This work reads what the
sources say about their own tests, puts it in the pipeline, and measures
what it is worth.

No physics, class parameter or pinned reference time changes. Every
reference-day simulated time is the one of the 7 December sweep.

## The short answer

Conditions matter, and they were hiding two errors behind each other.

* Scored on the generic day the 237 matched runs miss by 0.216 s (weighted).
  With the 58 runs whose source states its conditions simulated under them,
  they miss by **0.209 s**. The 39 Sport Rider runs made at its 2,000 ft
  track go from 0.201 s to 0.170 s, and their bias from +0.114 s to
  −0.015 s.
* That +0.11 s was the "launch is too slow" signal of the gearing report. It
  was mostly Sport Rider's altitude correction, which takes more off a pass
  than thin air puts on a litre bike in this simulation.
* With the correction applied the same runs trap 2.5 km/h fast. Sport
  Rider's own scale says why: the catalog bikes built from a maker's claimed
  dry weight are 13 kg lighter than the bike the magazine weighed.
* On 135 Sport Rider runs simulated with the stated venue and the measured
  weight, the simulation is unbiased in time (+0.02 s) and in finish speed
  (+0.2 %). Adding the magazine's own dyno figure cuts the scatter by a
  fifth and shows that the bikes Sport Rider tested from 2011 made much
  less power than their makers' rated figures.

## What the simulation assumed, and what sources state

| Condition | Benchmark sim until now | What the sources state |
|---|---|---|
| Altitude | 0 m | Sport Rider: 2,000 ft until 2010, then 1,200 ft or near sea level. Cycle World: sea level in 1973 to 1990, 2,600 ft in 2008 to 2011, 230 ft for its 2015 runway test. Others: not stated. |
| Correction of the printed figure | none | Sport Rider (to 2010): NHRA altitude factors, time × 0.9770 and speed × 1.0241. Cycle World 2008 to 2011: "corrected to sea level". Cycle World 1990: "we don't use correction factors". Motorcyclist: weather corrected to 59 °F and 29.92 inHg. |
| Air | 25 °C, 50 % humidity, 1013.25 hPa | Almost never stated per test. |
| Wind | none | Stated once ("severe gusting wind", Cycle World 6/02), with no speed or direction. |
| Surface | asphalt, grip 1.00 | Cycle World 2008: "our usual untreated test surface". Cycle World 1983: early morning after an organised meet. 2015: "grippy concrete". |
| Rider | 75 kg in gear | Cycle World 1983: 144 lb (65 kg) in full gear. Otomotifnet: 60 to 65 kg, per test. Others: not stated. |
| Fuel | full tank | Cycle World 1973 and 1979: half a tank. Sport Rider: weighs bikes full; fuel at the strip not stated. |
| Start of timing | per source (already matched) | Strips and US magazines: 1 ft rollout. Indonesian Racelogic tests: first motion. |
| Finish speed | speed at the line | A strip prints the average over the last 66 ft. GPS meters print the speed at the line. |
| Power | rated crank power × 0.909 at the wheel | Sport Rider and Cycle World print their own rear-wheel dyno figure for most bikes they timed. |
| Weight | catalog kerb weight | Sport Rider prints its own scale weight, full tank and empty tank. |

MotoStatz, the largest single source of recent rows, states its method
(Dragy, the best of 20 to 30 runs) and none of its conditions: no venue,
rider, weather or correction. Those rows stay on the generic day.

## How much each condition moves a run

Mean change of the simulated quarter mile across the benchmarked bikes:

| Change from the generic day | Time | Finish speed |
|---|---|---|
| Rider 10 kg lighter | −0.095 s | +0.7 % |
| Standard day (15 °C, dry) instead of 25 °C and 50 % | −0.07 s | +0.6 % |
| 300 m of altitude | +0.087 s | |
| 3 m/s head or tail wind | ±0.09 s | ∓1.4 % |
| Half a tank instead of full | −0.034 s | |
| Prepared strip surface | −0.06 s | |
| Strip trap (66 ft average) instead of speed at the line | | −0.7 % |
| Track temperature | none | none |

Each is a third to a half of the whole 0.21 s error. A source that states
none of them leaves about ±0.15 s that no model can recover.

## What changed in the pipeline

* `scripts/benchmark_conditions.json` records what sources state: profiles
  (a publication's stated practice over a period) and rows (the benchmark
  rows a profile covers, plus anything one test states). Each entry carries
  the URL and the quoted passage, read twice.
* `scripts/benchmark_conditions.py` applies it. The bike is simulated under
  the stated conditions, then the result is multiplied by the correction the
  publisher applied to its own pass. Sport Rider ran at 2,000 ft and printed
  the pass × 0.9770, so the simulation runs at 2,000 ft and is multiplied by
  0.9770. Nothing is fitted.
* `scripts/phys_weighted_sweep.py` runs each bound bike a third time under
  its row's conditions and scores the row on that run. Scoring on the generic
  day is kept (`conditions="generic"`) and reported next to it.
* A strip-timed row's finish speed is compared with the simulation's average
  over the last 66 ft (`sweep_lib.trap_66ft_kmh`).
* `scripts/accuracy_tracker.py` (metric version 2), the site's per-bike data
  and `scripts/tune_cluster_knobs.py` score the same way, so a retune is
  fitted to the runs as they were made.

The profiles so far:

| Profile | Benchmark rows | Simulated at | Publisher's correction |
|---|---|---|---|
| Sport Rider, Honda Proving Center (issues to 2010) | 40 | 2,000 ft | × 0.9770 time, × 1.0241 speed |
| Sport Rider, Fontana or Buttonwillow (from 2011) | 12 | 600 ft (midpoint of the two) | none |
| Cycle World, high-desert site (2008 to 2011) | 2 | 2,600 ft | × 0.9692 time, × 1.0325 speed |
| Cycle World, California Speedway (2002) | 1 | 1,121 ft | none |
| Otomotifnet tests that state the tester's weight | 3 | 60 to 65 kg rider plus 5 kg of gear | none |

Sport Rider's column gives no dates for the move. The track closed in 2010,
and the magazine's own results change at that point: litre bikes ran 9.6 to
9.9 s up to the June 2010 issue and 10.1 to 10.5 s from July 2011, with the
same measured horsepower.

## Data-accurate against generalised conditions

The same sweep, the same rows, scored both ways (weighted; 8 December 2026):

| Rows | n | Error, generic day | Error, stated conditions | Bias, generic | Bias, stated |
|---|---|---|---|---|---|
| All matched runs | 237 | 0.216 s | 0.209 s | +0.002 s | −0.026 s |
| All rows with stated conditions | 58 | 0.225 s | 0.203 s | −0.002 s | −0.092 s |
| Sport Rider at 2,000 ft, corrected | 39 | 0.201 s | 0.170 s | +0.114 s | −0.015 s |
| Sport Rider from 2011, as run | 13 | 0.292 s | 0.260 s | −0.282 s | −0.245 s |
| Cycle World high-desert site | 2 | 0.098 s | 0.106 s | +0.063 s | −0.106 s |
| Cycle World at California Speedway | 1 | 0.007 s | 0.065 s | +0.007 s | +0.065 s |
| Otomotifnet, stated tester weight | 3 | 0.383 s | 0.498 s | −0.383 s | −0.498 s |

Finish speed over the 219 rows that print one: 4.76 km/h on the generic day
with speed at the line, 4.67 km/h now; bias +1.60 to +1.41 km/h.

Three things stand out.

1. **The generic day balanced two opposite errors.** The 2,000 ft rows read
   0.11 s slow and the later rows 0.28 s quick, so the 58 rows together had
   no bias at all. Under their stated conditions both groups read quick
   (−0.09 s together) and trap 3.2 km/h fast. That is one error with one
   sign, which is something a model can be corrected for.
2. **Sport Rider's later rows are still 0.25 s quicker in simulation than
   on its strip**, with 5 km/h more trap speed. The same bikes on the same
   dyno ran 0.35 to 0.7 s quicker in its earlier tests. Altitude does not
   explain that; whatever does (rider, surface, a head wind on a regular test
   day) is not stated.
3. **The three small Indonesian bikes get worse.** The simulation was
   already quicker than those tests with a 75 kg rider and is quicker still
   with the stated 60 to 65 kg one. The stated conditions are right and the
   miss is real: these bikes are too quick in the catalog or the model.

## Seven legacy values replaced

Reading the sources for conditions also showed rows that do not carry what
the source prints. Each replacement was read twice.

| Bike | Row before | What the source prints | Sim minus row, before | after |
|---|---|---|---|---|
| Suzuki Hayabusa 2008 | 9.85 s @ 250 km/h, "Cycle World 2008" | 9.75 s @ 147.02 mph (236.6 km/h), Cycle World 3/08, high-desert site, corrected | +0.061 s | −0.022 s |
| Suzuki GSX-R750 2005 | 10.43 s @ 216 km/h, "Cycle World 2005" | 10.39 s @ 136.28 mph (219.3 km/h), Cycle World 7/04 | −0.047 s | −0.007 s |
| Yamaha VMAX 2009 | 10.30 s @ 217 km/h, "Cycle World 2009" | 10.26 s "corrected for altitude", Cycle World 12/08; no speed read | −0.076 s | −0.190 s |
| Honda CBR954RR 2002 | 10.49 s @ 224 km/h | 10.32 s, Cycle World 6/02, California Speedway; no speed printed | −0.163 s | +0.065 s |
| Honda CBR250RR 2017 | 14.60 s | 14.7 s @ 144 km/h, Otomotifnet 12/2016 | +0.613 s | +0.513 s |
| Yamaha YZF-R25 2015 | 15.5 s @ 145 km/h | 15.5 s; no speed at 402 m printed | −0.530 s | −0.618 s |
| Yamaha MT-25 2015 | 15.6 s @ 140 km/h | 15.6 s; no speed at 402 m printed | −0.542 s | −0.664 s |

The "after" column is scored under the row's stated conditions where it has
them (the Hayabusa, the VMAX, the CBR954RR and the two Yamahas). On the
generic day these seven replacements move the headline from 0.2173 s to
0.2159 s.

## Measured power and weight

Sport Rider's archive is two tables: 376 timed runs and 400 dyno and scale
rows, 1996 to 2017. Both were transcribed twice, independently, and agree in
every numeric cell; they are now in `scripts/sport_rider_tables.json` as
printed. 147 of the runs are of a bike in the catalog (or of a pinned
reference bike), and 135 of those have both a scale weight and a dyno
figure.

**Weight.** Sport Rider weighed every bike with all fluids and a full tank,
which is the simulation's definition of the bike's mass.

| Catalog bike's mass comes from | Bikes | Sport Rider's scale minus the simulated bike |
|---|---|---|
| a published kerb weight | 12 | +1.1 kg (spread 1.5 kg) |
| a maker's claimed dry weight plus the importer's fluids | 57 | +13.1 kg (spread 7.7 kg, up to +30 kg) |

A claimed dry weight of that era leaves out the oil, the coolant and the
battery as well as the fuel, and the importer adds back little more than the
fuel. The two pinned reference bikes Sport Rider weighed are light in the
same way: the K5 configuration by 18 kg, the Hayabusa by 12 kg. 276 of the
534 catalog bikes are built from a dry figure.

**Power.** Sport Rider's dyno figure is a median 0.865 of the maker's rated
power (127 bikes). The simulation puts 0.909 of rated power through the
driveline on its reference day and about 0.895 to the wheel after its
parasitic losses, so the measured figure is a median 0.966 of the
simulation's. That gap is not by itself an error: a chassis dyno reads what
reaches its drum, after the tyre's own rolling loss, and the simulation
charges that loss separately on the road. The differences between bikes are
the finding:

* By maker: Aprilia 0.80 of rated power (5 bikes), Honda 0.85, Yamaha,
  Suzuki and Ducati 0.86, Kawasaki 0.89, BMW and Triumph 0.90.
* Single models: the US-market ZX-10R of 2011 and 2012 at 0.77, the 2009 to
  2016 YZF-R1 at 0.80 to 0.82.
* By era: measured power is 0.98 of the simulation's wheel power for bikes
  tested to 2010 and 0.96 for bikes tested from 2011.

**Does this explain the "Italian rated power is 6 % high" finding?** In
part. It is an Aprilia finding, not an Italian one: Aprilia's measured
power is 8 % further below its rated power than the median bike's, while
Ducati sits on the median. And it is not a conditions artefact: it is in
the dyno figures, which do not depend on the strip.

### The known-conditions set

The 135 runs, simulated four ways (unweighted; finish speed read as a
strip's 66 ft average throughout):

| Simulated with | Time error | Time bias | Time scatter | Trap bias | Trap scatter |
|---|---|---|---|---|---|
| Generic day, catalog data | 0.225 s | +0.056 s | 0.266 s | +0.72 % | 2.54 % |
| + stated venue and correction | 0.187 s | −0.026 s | 0.230 s | +1.10 % | 2.41 % |
| + measured wet weight | 0.189 s | +0.016 s | 0.233 s | +0.22 % | 2.39 % |
| + measured wheel power | 0.180 s | +0.083 s | 0.194 s | −0.85 % | 1.80 % |

Reading down the table:

1. The stated venue takes out most of the time error and leaves the bikes
   1.1 % fast at the finish.
2. The measured weight takes out that speed error. With venue and weight
   known, and the catalog's own power, the simulation is unbiased in both
   time and speed. What remains is scatter from bike to bike.
3. The measured power cuts that scatter by a fifth. It also leaves the
   simulation 0.08 s slow and 0.85 % low at the finish. By era: +0.12 s and
   −1.1 % for the 97 runs made at 2,000 ft, −0.01 s and −0.2 % for the 38
   later ones.

The last residual has three candidate causes that this data cannot
separate. A test rider 10 kg lighter than the assumed 75 kg is worth
0.095 s and 0.7 %, which is all of it. The tyre loss inside a dyno figure
is worth part of the speed. A launch that is slightly too slow would show
in time and not in speed. It is not evidence for changing the launch
constant on its own.

So the order for the retune is: measured weights into the catalog first
(57 bikes directly, and the dry-weight rule behind 276), then each test
bike's measured power as a condition of its row, and only then the class
parameters, fitted on runs whose conditions are known.

## What is still open

* **Most rows state nothing.** 179 of 237 matched runs stay on the generic
  day. For MotoStatz that is final unless it publishes its conditions.
* **Cycle World's own rows.** Twenty rows labelled with a bare "Cycle World"
  and a year (mostly 2015 to 2022) were not found in the magazine's text,
  and its data panels are images. Their conditions and their values are both
  unverified.
* **Sport Rider from 2011.** The venue is one of two and the column does not
  say which; the rows use the midpoint, which moves a litre bike by about
  0.03 s either way.
* **Rider weight** is stated for three tests and one era. It is worth
  ±0.1 s per 10 kg and is the largest condition nobody prints.
* **Wind and surface** are mentioned and never quantified.
* The runs of a model that is not in `BENCHMARKS` (324 of Sport Rider's
  376) are in the repository as data and not yet scored. Binding them, with
  measured power and weight, is the next piece of work.

## Files

* `scripts/benchmark_conditions.json`, `scripts/benchmark_conditions.py`:
  the stated conditions and how they are applied.
* `scripts/sport_rider_tables.json`: Sport Rider's two tables as printed.
* `scripts/sweep_lib.py`: the strip speed-trap convention.
* `scripts/phys_weighted_sweep.py`, `scripts/accuracy_tracker.py`,
  `scripts/gen_accuracy_viz_data.py`, `scripts/tune_cluster_knobs.py`:
  scoring under stated conditions.
* `tests/test_benchmark_conditions.py`, `tests/test_sport_rider_tables.py`.
* `reports/acc_final_2026_12_08_test_conditions.json`: the sweep, with
  `conditions_generic` and `conditions_delta`.
