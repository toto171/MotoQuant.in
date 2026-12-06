# Benchmark review: which published rows can be scored

1 December 2026. Follows `reports/physics_core_2026_12.md`, which ended with
two questions: why adventure bikes run 0.36 s quick and 4 % fast at the
finish line, and what to do about benchmark rows that disagree with
themselves. No simulated time changes in this work. What changes is which
rows the accuracy figure counts.

## What the adventure miss was

Not drag or power figures. Seventeen adventure runs were scored. Four of
them are owner timeslips at weight 0.3:

| Bike | Published | Sim | Difference |
|---|---|---|---|
| Kawasaki Versys 1000 (2019) | 12.96 s @ 160 km/h | 11.45 s @ 190 km/h | −1.51 s |
| Kawasaki Versys 1000 SE (2022) | 12.96 s @ 160 km/h | 11.39 s @ 189 km/h | −1.57 s |
| Honda CRF1100L Africa Twin (2020) | 12.70 s @ 166 km/h | 11.76 s @ 183 km/h | −0.94 s |
| Honda CRF1100L Africa Twin Adventure Sports (2020) | 12.70 s @ 166 km/h | 11.81 s @ 182 km/h | −0.89 s |

A finish-line speed depends on power, mass and drag and hardly at all on
the launch. Measured bikes with the Versys's power-to-weight ratio reach
about 194 km/h; the timeslip says 160 km/h. A rider cannot lose that much
speed with a poor start, so the run was made in conditions the row does not
record (a passenger or luggage, a high track, a rider who shut off early),
or it belongs to another bike. The two rows are one timeslip used for two
catalog bikes, and so are the two Africa Twin rows.

Without those four rows and two estimates the reviewer also holds, the
adventure class goes from 0.4527 s to 0.2657 s and its bias from −0.36 s
to −0.15 s. The eleven runs that remain trap 2.2 % fast and run 0.15 s
quick. That is still worth following, and drag area is the likely place,
but it is a 0.15 s question and not a 0.36 s one.

## The sim is centred across the power range

Before blaming rows, the opposite reading was checked: that the physics
misses weak bikes in some systematic way, such as a drivetrain loss that
does not shrink with power. Over the 212 runs measured by an instrument, a
magazine or an aggregator (weight 0.5 or more):

| Power (hp) | Runs | ET bias | Weighted ET error | Trap bias |
|---|---|---|---|---|
| under 20 | 4 | −0.36 s | 0.72 s | +1.6 % |
| 20 to 30 | 6 | +0.09 s | 0.23 s | −0.2 % |
| 30 to 45 | 13 | −0.03 s | 0.37 s | +2.9 % |
| 45 to 60 | 8 | +0.18 s | 0.22 s | −1.0 % |
| 60 to 85 | 21 | −0.01 s | 0.22 s | −0.2 % |
| 85 to 110 | 23 | +0.07 s | 0.24 s | −0.5 % |
| 110 to 140 | 44 | −0.02 s | 0.18 s | +0.9 % |
| 140 to 170 | 37 | −0.00 s | 0.18 s | +1.2 % |
| 170 to 200 | 30 | +0.06 s | 0.17 s | −0.6 % |
| 200 and up | 26 | +0.01 s | 0.13 s | +1.2 % |

There is no trend. The bias changes sign from one band to the next and
stays inside 0.2 s except under 20 hp, where four runs decide it. Those
four show what limits the small classes: the Yamaha YZF-R15 (MotoStatz,
17.62 s) and the Yamaha MT-15 (OtoRider, 19.60 s) share one 155 cc engine
and weigh within 3 kg of each other, and their instrumented tests differ by
2 s. The sim runs 18.0 s and 18.5 s. No model can be within 0.5 s of both.

## The reviewer

`scripts/benchmark_review.py` checks every bound row without running the
engine. For each row it looks at three quantities:

- the elapsed time;
- the finish-line speed;
- the finish-line speed divided by the mean speed of the run
  (402.336 m / ET), which shows a time and a speed that cannot belong to
  the same run whatever the bike is.

The reference is the 177 rows measured by an instrument or a magazine
(weight 0.7 or more). Each quantity is fitted as a quadratic in the
logarithm of power over mass with rider, and the spread is the robust
standard deviation of the reference rows about the fit: 2.3 % for the
time, 3.5 % for the speed and 0.033 for the ratio. A row is flagged when
any of the three is more than 3.5 spreads from the fit, the usual cut for
this statistic (Iglewicz and Hoaglin, 1993).

Beyond the power-to-weight range of the reference rows the fit is not
extrapolated. The curve is held at its end value and only the impossible
direction counts: a bike weaker than every reference bike cannot be
quicker than the weakest of them, or faster at the line.

What a flag does depends on the row:

- an **estimate or an owner's run** (source labels `derived`, `estimate`,
  `forum_or_timeslip`) is **held**. `scripts/benchmark_holds.json` lists
  the held bindings and `sweep_lib.bind_benchmark_for_record` skips them,
  so the bike has no benchmark until a measured test replaces the row;
- a **measured row** is **advisory**. It still scores. The measurement
  stands and the catalog entry is the thing to check.

Of the 50 estimates and owner runs, 22 fail (44 %). Of the 212 measured
rows, 5 fail (2.4 %).

`make benchmark-review` (in `make check` and in CI) fails when the holds
file differs from what the reviewer computes, in either direction, so a new
estimate that contradicts the corpus cannot land unseen and a hold cannot
outlive its reason.

### Held (22)

The last three columns are the distance from the fit in spreads.

| Bike | Power (hp) | Mass (kg) | Published | Source | ET | Trap | Ratio |
|---|---|---|---|---|---|---|---|
| Aprilia RS250 (1995) | 70 | 225 | 13.40 s @ 160 km/h | MotorBikeCatalog 1998 (estimated) | +5.6 | −3.9 | −0.3 |
| Bajaj Dominar 400 (2019) | 40 | 254 | 13.20 s @ 140 km/h | DERIVED (0-100 8.23s x1.6, CarBlogIndia) | −4.1 | −0.9 | −5.1 |
| Bajaj Pulsar F250 (2021) | 24 | 239 | 15.00 s @ 130 km/h | DERIVED (faired N250 sibling) | −5.8 | +1.7 | −3.3 |
| Bajaj Pulsar N250 (2021) | 24 | 237 | 15.45 s @ 135 km/h | DERIVED (0-100 × 1.6) | −4.4 | +2.6 | −0.4 |
| Bajaj Pulsar NS 200 (2017) | 24 | 233 | 15.70 s @ 130 km/h | DERIVED (0-100 ~9.7-10s x1.6) | −3.6 | +1.5 | −1.3 |
| Bajaj Pulsar RS 200 (2015) | 24 | 240 | 15.70 s @ 132 km/h | DERIVED (0-100 × 1.6) | −4.1 | +2.3 | −0.7 |
| Hero XPulse 200T (2021) | 18 | 229 | 21.60 s @ 120 km/h | DERIVED (XPulse 200 platform) | +6.1 | +1.7 | +9.8 |
| Hero Xpulse 200 (2019) | 18 | 229 | 21.60 s @ 123 km/h | DERIVED (0-100 13.5s x1.6, Autocar India) | +6.1 | +2.4 | +11.2 |
| Honda CB300F (2022) | 24 | 239 | 15.20 s @ 138 km/h | DERIVED (293cc CB300R platform) | −5.2 | +3.3 | −0.2 |
| Honda CB350RS (2021) | 21 | 254 | 15.50 s @ 138 km/h | DERIVED (0-100 × 1.6) | −8.2 | +5.6 | +0.3 |
| Honda CB750 Hornet (2023) | 90 | 265 | 11.80 s @ 211 km/h | DERIVED (MotorBikeCatalog est) | +1.1 | +3.0 | +6.5 |
| Honda CRF1100L Africa Twin (2020) | 101 | 301 | 12.70 s @ 166 km/h | AfricaTwinForum timeslip 2020 | +4.1 | −3.6 | −1.4 |
| Honda CRF1100L Africa Twin Adventure Sports (2020) | 101 | 306 | 12.70 s @ 166 km/h | AfricaTwinForum timeslip 2020 | +3.9 | −3.4 | −1.3 |
| Honda NC750X (2021) | 58 | 289 | 13.50 s @ 201 km/h | DERIVED (MotorBikeCatalog QM ~13.5s) | +0.5 | +6.8 | +12.8 |
| Kawasaki Versys 1000 (2019) | 120 | 328 | 12.96 s @ 160 km/h | KawasakiVersysForum owner timeslip | +5.9 | −5.4 | −2.5 |
| Kawasaki Versys 1000 SE (2022) | 120 | 332 | 12.96 s @ 160 km/h | Versys 1000 platform (owner timeslip) | +5.7 | −5.3 | −2.4 |
| Royal Enfield Classic 350 (2021) | 20 | 270 | 22.50 s @ 115 km/h | DERIVED (0-100 ~14s x1.6, ZigWheels) | +7.8 | +0.5 | +9.7 |
| Royal Enfield Classic 350 Halcyon (2024) | 20 | 270 | 22.50 s @ 115 km/h | same row | +7.8 | +0.5 | +9.7 |
| Royal Enfield Goan Classic 350 (2024) | 20 | 272 | 22.50 s @ 115 km/h | same row | +7.8 | +0.5 | +9.7 |
| Triumph Tiger 900 Rally (2020) | 94 | 287 | 11.70 s @ 200 km/h | DERIVED (888 triple 94hp) | +0.3 | +1.9 | +3.6 |
| Yamaha FZ25 (2017) | 21 | 233 | 16.00 s @ 127 km/h | DERIVED (0-100 × 1.6) | −5.8 | +2.7 | −1.8 |
| Yamaha Tracer 7 (2020) | 74 | 271 | 12.40 s @ 195 km/h | DERIVED (MT-07 base + touring weight) | +0.8 | +2.9 | +5.8 |

Three patterns account for most of them:

- **A time made by multiplying a 0-100 km/h time by 1.6.** The rule fails
  in both directions. It gives the 18 and 20 hp bikes 21.6 and 22.5 s
  (22.5 s is a mean speed of 64 km/h, on a run said to end at 115 km/h),
  and it gives the 21 to 24 hp bikes 15.0 to 16.0 s when the 25 hp KTM
  Duke 200 was measured at 16.10 s and the 26 hp Honda CBR 250R is listed
  at 15.86 s.
- **A top speed in the finish-line speed column.** The NC750X row says
  201 km/h at the end of a 13.50 s run, the CB750 Hornet 211 km/h and the
  Tracer 7 195 km/h. The source strings name them as top speeds.
- **An owner's run far below the bike.** The four adventure rows above.

The Classic 350, XPulse and CB350RS are weaker than every reference bike.
Their times are held on the one-sided rule: the 22.5 s rows fail on the
speed ratio, and the CB350RS (15.5 s on 21 hp) because it is quicker than
the weakest reference bike by more than the cut.

### Advisory (5)

| Bike | Published | Source | ET | Trap | Ratio |
|---|---|---|---|---|---|
| Benelli 302R (2017) | 15.80 s @ 120 km/h | MotorbikeCatalog 2017 | +1.4 | −3.7 | −4.1 |
| Indian Scout Bobber (2025) | 12.70 s | TopSpeed.com aggregator summary | +4.3 | | |
| Kawasaki Ninja 1000 (2011) | 10.40 s @ 199 km/h | MCN 2011 (instrumented) | −1.5 | −1.4 | −3.7 |
| Suzuki TL1000R (1998) | 10.50 s @ 231 km/h | Cycle World 1998 | −1.0 | +2.8 | +3.7 |
| Yamaha SR400 (2014) | 16.70 s | 0to60times aggregator | −5.0 | | |

These still score. Each is worth a second reading of its source: the
TL1000R and Ninja 1000 finish-line speeds do not fit their times, and the
Scout Bobber and SR400 times do not fit the catalog power.

## Results

537 bikes, the same simulated times as
`reports/acc_final_2026_12_01_physics_core.json`. New report:
`reports/acc_final_2026_12_01_benchmark_review.json`, which also records
the figures with the held rows scored.

| | Held rows scored | Held rows out |
|---|---|---|
| Matched runs | 262 | 240 |
| Weighted ET error | 0.2362 s | 0.2129 s |
| ET bias | −0.007 s | +0.009 s |
| Unweighted ET error | 0.3609 s | 0.2307 s |
| Median absolute error | 0.176 s | 0.162 s |
| Runs within 0.10 s | 76 | 75 |
| Runs within 0.20 s | 140 | 138 |
| Runs within 0.50 s | 222 | 217 |
| Runs within 1.00 s | 245 | 235 |
| Trap error | 5.28 km/h (248 runs) | 5.09 km/h (226 runs) |

The 22 held rows carried 1.6 % of the weight and 11 % of the weighted
error.

| Class | Runs | Error before (s) | Error after (s) | Bias after (s) |
|---|---|---|---|---|
| Adventure 700+ | 17 → 11 | 0.4527 | 0.2657 | −0.150 |
| Singles 300-500 | 17 → 12 | 0.5435 | 0.3058 | +0.077 |
| Entry 150-200 | 12 → 8 | 0.6389 | 0.5347 | −0.107 |
| Entry 200-300 | 14 → 10 | 0.4422 | 0.3882 | −0.187 |
| Sport twins 600-1300 | 44 → 42 | 0.1810 | 0.1803 | −0.024 |
| Two-stroke | 9 → 8 | 0.3619 | 0.3657 | +0.155 |

The other ten classes are unchanged. Two-stroke rises by 0.004 s because
the held RS250 estimate happened to sit 0.20 s from the sim.

## Limits

- The reviewer knows a bike only by its peak power and its mass. It cannot
  tell a peaky two-stroke from a flat single, and the RS250 hold may be
  that rather than a bad estimate. This is why the cut is wide, why the
  fit is not extrapolated, and why a measurement is never held.
- A hold removes rows the sim matched as well as rows it missed. Five of
  the 22 were within 0.36 s of the sim (NC750X, CB750 Hornet, Tracer 7,
  Tiger 900 Rally, RS250).
- A held bike is not a bike the sim gets right. It is a bike with no
  usable evidence. The Classic 350 sims at 17.5 to 18.0 s; nothing measured
  says whether that is right.
- The holds follow the catalog. A change to a bike's power or mass can move
  a row across the cut, and `make benchmark-review` will then ask for the
  file to be rewritten and the accuracy to be recorded again.

## Next

1. Replace the 22 held rows with measured tests where one exists. The
   Indian outlets that publish 0-100 km/h times often publish a
   quarter-mile time in the same test.
2. Read the sources of the five advisory rows again.
3. The largest class errors that remain are entry 150-200 (0.53 s, set by
   the two MT-15 rows above), entry 200-300 (0.39 s), two-stroke (0.37 s,
   of which the estimated NSR250R SP row is 2.2 s on its own at weight
   0.1) and cruiser 700-1300 (0.34 s).
4. Retune the class grip values once the sourced gearing is in.
