# Measured wheel power against the sim's wheel power (December 2026)

The Benelli 500 twins and Royal Enfield 452 singles follow-up
([launch_limits_2026_12.md](launch_limits_2026_12.md), section 6) found two
independent wheel dynos of the Himalayan 450 agreeing within 1 %, and the sim
about 6 % under both. This survey asks whether that is a pattern: does the
sim's conversion of a claimed rating into wheel power run off for a whole
group of bikes, and should two agreeing dynos become a row condition?

**Outcome: no catalog or rule change.** No size, layout or drive group is
off. Two makers (Triumph, BMW's boxers) read above the sim on the dyno in a
way that holds leave-one-bike-out, but the same factor makes their
quarter-mile error worse. The two makers whose claims look high (Benelli,
CFMoto) rest on one source each. Agreement between two dynos does not pick
out the rows where measured power helps, so it is not adopted as a row
condition. Headline 0.2196 s, 283 scored bikes, reference times unchanged.

## 1. What was compared

Every published rear-wheel dyno figure in the repository that maps to a
catalog bike: 239 readings of 157 bikes.

| Source | Readings | Where it lives | Used as a row condition today |
|---|---|---|---|
| Sport Rider tables | 137 | `scripts/sport_rider_tables.json` | yes, on Sport Rider's own rows |
| inSella | 60 | `scripts/insella_tests.json` (`wheel_cv` × 0.98632) | no (inSella's dyno was rejected as a condition) |
| Cycle World | 21 | rows in `scripts/benchmark_conditions.json` | yes, on those rows |
| Motorcyclist "Hard Numbers" | 12 | `scripts/motorcyclist_tables.json` | no (the table does not say which of two dynos read each bike) |
| Otomotif | 9 | rows in `scripts/benchmark_conditions.json` | yes, on those rows |

The brief allowed sources that stay out of row conditions, so inSella and
Motorcyclist are used here only as evidence about the ratio. Sixteen bikes
whose catalog curve is already a wheel curve are left out, leaving 141.

The quantity is measured wheel hp over the sim's peak wheel hp
(`benchmark_conditions.sim_wheel_power_hp`: engine torque less parasitic
loss, times driveline efficiency). The sources sit at different levels.
These are the median ratios:

| Source | Median measured / sim |
|---|---|
| Sport Rider | 0.970 |
| Cycle World | 0.980 |
| Motorcyclist | 0.989 |
| inSella | 1.011 |
| Otomotif | 0.919 |

So each reading is taken relative to its source's median, and each bike gets
the mean of its readings in log terms. Across the 141 bikes the residual's
spread is 5.3 %. A group factor is worth having only if it cuts the
leave-one-bike-out (LOBO) error. That means predicting each bike from the
other bikes in its group: rms 0.0533 with no grouping.

The sim's own wheel/rated ratio is about 0.89-0.90 on chain bikes, 0.855-0.86
on shaft and 0.89 on belt. Small singles sit at 0.893. The sim does **not**
apply a bigger loss to small singles.

## 2. Question 1: size, layout and drive

| Group | Bikes | Residual | LOBO rms (0.0533 ungrouped) |
|---|---|---|---|
| 4-stroke singles | 16 | +2.0 % ± 1.7 | 0.0539 |
| Under 500 cc | 30 | +0.1 % ± 1.1 | 0.0541 |
| Displacement bands (<300, 300-500, 500-700, 700-1000, 1000+) | 12-56 | all within ±1.2 % | 0.0549 |
| Cylinders: 1 / 2 / 3 / 4 | 16 / 59 / 10 / 56 | +2.0 / −0.8 / +2.5 / +0.4 % | 0.0539 |
| Drive: chain / shaft / belt | 129 / 9 / 3 | +0.2 / +2.7 ± 1.7 / −4.1 ± 3.1 % | 0.0540 |
| Category: cruiser / naked / sport / adventure | 8 / 44 / 68 / 18 | −4.8 ± 1.8 / +1.6 / 0.0 / −0.2 % | 0.0529 |

No size or layout grouping beats no grouping. The RE result is the 452 engine,
not small singles as a class. Royal Enfield's seven dyno bikes average +0.1 %.
The Himalayan 450 is +4.6 % and the Guerrilla 450 +8.0 %, while the Hunter 350
is −11.7 %. Shaft drive reads high only because of BMW's boxers (below). Belt
drive is three bikes. Only the category grouping improves LOBO, and only by
0.0004, driven by eight cruisers.

## 3. Question 2: makers

| Maker | Bikes | Residual | Sources |
|---|---|---|---|
| Triumph | 11 | +3.7 % ± 1.2 | SR, CW, inSella |
| BMW | 10 | +3.6 % ± 1.5 | SR, CW, inSella |
| (BMW boxers: R nineT, R 1250 RT, R1200GS, R 1300 GS) | 4 | +7.3 % | |
| (BMW chain bikes) | 5 | +1.3 % | |
| Aprilia | 7 | −2.9 % ± 1.8 | SR, MC, inSella |
| CFMoto | 3 | −4.1 % ± 1.4 | inSella only |
| Indian | 2 | −6.2 % ± 2.7 | inSella only |
| Benelli (Leoncino 500, 502C: one BJ500 engine) | 2 | −7.7 % ± 0.2 | inSella only |
| Honda, Kawasaki, Suzuki, Yamaha, Ducati, Royal Enfield | 7-21 each | within ±1 % | |

A factor for every maker makes LOBO worse (0.0533 → 0.0552). Triumph alone
holds leave-one-bike-out on its dyno bikes (0.0546 → 0.0446). BMW's effect
holds too, but it is the boxers.

## 4. Group factors on the quarter mile, held out

Each candidate factor was applied to every catalog bike of the group. A bike
with a dyno got the factor from the group's *other* dyno bikes. The catalog
was then re-swept on main 217cf09. Rows that carry their own dyno power as a
condition do not move, because their curve is scaled to that figure. The test
for acceptance was the brief's: the scored classes improve and the reference
bikes do not move.

| Group | Factor | Scored bikes | Group MAE (s) | Headline | Classes | Verdict |
|---|---|---|---|---|---|---|
| Triumph | ×1.037 | 14 | 0.209 → 0.246 | 0.2196 → 0.2214 | adventure, cruiser 1300+, sport twin worse | rejected |
| BMW boxers | ×1.076 | 5 | 0.123 → 0.146 | → 0.2200 | touring 0.180 → 0.215 | rejected |
| BMW, all | ×1.037 | 15 | 0.233 → 0.278 | → 0.2221 | adventure, big road worse | rejected |
| Shaft drive | ×1.028 | 11 | 0.254 → 0.283 | → 0.2206 | adventure, big road worse | rejected |
| 4-stroke singles | ×1.020 | 50 | 0.311 → 0.342 | → 0.2246 | commuter <150 0.262 → 0.341, singles 300-500 0.348 → 0.394 | rejected |
| Aprilia | ×0.971 | 13 | 0.187 → 0.222 | → 0.2213 | mid twins worse | rejected |
| Cruisers | ×0.953 | 18 | 0.368 → 0.359 | → 0.2190 | cruiser 1300+ 0.209 → 0.137, cruiser 700-1300 0.279 → 0.333 | rejected (a class worse) |
| CFMoto | ×0.960 | 3 | 0.133 → 0.085 | → 0.2190 | mid twin 300-500 0.285 → 0.294 | rejected (a class worse; one source) |
| Benelli | ×0.926 | 4 | 0.642 → 0.231 | → 0.2144 | all three improve | not accepted: see below |

Triumph and BMW are the clearest case. On the dyno these bikes make more
power than the sim gives them. On the strip the sim is already quick on them
(Triumph bias −0.03 s), so more power makes it worse. Whatever makes these
bikes slower than their power says is not in the power figure.

The Benelli factor passes the class test but not the brief's first
condition, enough independent dynos. Its two dyno bikes share one engine and
one source (inSella). Of the four scored bikes it improves, two are those
same inSella-tested bikes. The other two have other engines and no dyno: the
TNT 600i four and the 302R twin, both scored on MotorbikeCatalog figures.
Searches
in English and Italian found no wheel dyno of a BJ500-engined bike outside
inSella (TRK 502, Leoncino 500, 502C). It stays a lead
([launch_limits_2026_12.md](launch_limits_2026_12.md), section 6). CFMoto's
three bikes are three different engines from one source, and the 800NK's own
residual is −0.6 %.

## 5. Two agreeing dynos as a row condition

### Cycle World's web dyno tests

Cycle World publishes Dynojet 250i tests of new bikes on cycleworld.com. They
carry no timed run, so they can only serve as a second dyno. Seventeen tests
of 16 catalog bikes were read, and a separate blind read agreed on every
figure.

| Bike (catalog row) | Page | Date | Dyno as named | hp @ rpm | lb-ft @ rpm |
|---|---|---|---|---|---|
| Royal Enfield Himalayan 450 | [himalayan-450-dyno-test-2024](https://www.cycleworld.com/bikes/royal-enfield-himalayan-450-dyno-test-2024/) | 6 Feb 2025 | Dynojet | 37.44 @ 7,700 | 27.38 @ 5,840 |
| Triumph Daytona 660 (2025 bike) | [triumph-daytona-660-dyno-test-2025](https://www.cycleworld.com/bikes/triumph-daytona-660-dyno-test-2025/) | 26 Jul 2024 | Dynojet 250i | 85.1 @ 11,330 | 44.7 @ 8,360 |
| Triumph Trident 660 | [2021 Trident 660](https://www.cycleworld.com/story/bikes/how-much-power-does-the-2021-triumph-trident-660-make/) | 21 Jun 2021 | Dynojet 250i | 72.05 @ 10,200 | 42.85 @ 6,660 |
| Triumph Speed 400 | [triumph-speed-400-dyno-test-2024](https://www.cycleworld.com/bikes/triumph-speed-400-dyno-test-2024/) | 12 Dec 2024 | Dynojet 250i | 34.6 @ 7,780 | 23.8 @ 6,760 |
| Triumph Speed Twin 1200 (2024 bike) | [triumph-speed-twin-1200-dyno-test-2024](https://www.cycleworld.com/bikes/triumph-speed-twin-1200-dyno-test-2024/) | 9 Jan 2024 | Dynojet 250i | 92.2 @ 7,100 | 77.1 @ 4,300 |
| Yamaha Ténéré 700 (2021 bike) | [2021 Ténéré 700](https://www.cycleworld.com/story/bikes/how-much-power-does-the-2021-yamaha-tenere-700-make/) | 6 Nov 2020 | Dynojet 250i | 63.78 @ 8,870 | 44.09 @ 6,640 |
| Yamaha Ténéré 700 (2023 bike) | [yamaha-tenere-700-dyno-test-2023](https://www.cycleworld.com/bikes/yamaha-tenere-700-dyno-test-2023/) | 26 Sep 2023 | Dynojet 250i | 61.7 @ 9,000 | 42.5 @ 6,500 |
| Suzuki GSX-8S | [suzuki-gsx-8s-dyno-test-2023](https://www.cycleworld.com/bikes/suzuki-gsx-8s-dyno-test-2023/) | 8 Feb 2024 | Dynojet 250i | 74 @ 8,380 | 52.3 @ 5,580 |
| Suzuki GSX-8R | [suzuki-gsx-8r-dyno-test-2024](https://www.cycleworld.com/bikes/suzuki-gsx-8r-dyno-test-2024/) | 9 Jun 2024 | Dynojet 250i | 72.75 @ 8,120 | 51.73 @ 6,630 |
| Suzuki V-Strom 800DE | [suzuki-v-strom-800de-dyno-test-2023](https://www.cycleworld.com/bikes/suzuki-v-strom-800de-dyno-test-2023/) | 14 Dec 2023 | Dynojet 250i | 72.2 @ 8,500 | 50.2 @ 5,500 |
| Honda XL750 Transalp | [honda-transalp-dyno-test-2024](https://www.cycleworld.com/bikes/honda-transalp-dyno-test-2024/) | 7 Mar 2024 | Dynojet 250i (page description only) | 70.58 @ 8,530 | 47.01 @ 7,270 |
| Royal Enfield Interceptor 650 | [royal-enfield-int650-dyno-test-2022](https://www.cycleworld.com/story/bikes/royal-enfield-int650-dyno-test-2022/) | updated 13 Jul 2022 | Dynojet 250i | 40.90 @ 6,780 | 37.35 @ 5,100 |
| Kawasaki Ninja ZX-4RR | [kawasaki-ninja-zx-4rr-dyno-test-2023](https://www.cycleworld.com/bikes/kawasaki-ninja-zx-4rr-dyno-test-2023/) | 1 Feb 2024 | Dynojet 250i | 56.3 @ 11,700 | 25.8 @ 11,300 |
| KTM 390 Adventure | [2020 390 Adventure](https://www.cycleworld.com/story/bikes/how-much-power-does-the-2020-ktm-390-adventure-make/) | 15 Apr 2020 | Dynojet 250i | 37.5 @ 8,970 | 23.2 @ 6,990 |
| Honda Rebel 500 (CMX500 row) | [2020 Rebel 500](https://www.cycleworld.com/story/bikes/how-much-power-2020-honda-rebel-500-make/) | 8 Jul 2020 | "in-house dyno", make not named | 40.83 @ 7,880 | 29.91 @ 6,300 |
| Kawasaki Ninja 400 | [2018 Ninja 400](https://www.cycleworld.com/how-much-power-does-new-2018-kawasaki-ninja-400-make/) | 23 Feb 2018 | not named ("to the ground") | 43.4 @ 9,900 | 24.6 @ 8,250 |
| Suzuki V-Strom 1050XT (2020-2022 row) | [2020 V-Strom 1050XT](https://www.cycleworld.com/story/bikes/how-much-power-does-the-2020-suzuki-v-strom-1050xt-make/) | 1 Jul 2020 | Dynojet 250i | 93.4 @ 8,650 | 64.5 @ 4,630 |

Only the Ninja 400 page says in words that the figure is at the wheel. The
Dynojet 250i is a rear-wheel chassis dyno. Each page's chart is an image, so
no curves were read. The V-Strom 1050XT test is of a 2020 bike. inSella's
V-Strom dyno is of the 2023 SE, a different catalog row since PR 306, so that
pair drops out.

Against Cycle World, inSella reads high on 17 bikes: +3.8 % mean (median
+4.0 %), with a spread of 6.7 %. The ZX-4RR pair is 27 % apart (56.3 hp
against 71.5).

### Rule A: inSella's own test dyno on its own row

Each inSella row was given the dyno inSella printed for that test bike. The
two Speed Twin 1200 tests (2020 and 2023 bikes) and the two Ténéré 700 tests
(2022, 2023) each carry their own reading. The rows were then split by how
well that reading agrees with Cycle World's.

| inSella rows | n | MAE before → after (s) |
|---|---|---|
| all with a dyno | 57 | 0.306 → 0.303 |
| with a Cycle World dyno of the bike | 19 | 0.301 → 0.271 |
| without one | 38 | 0.308 → 0.320 |
| raw agreement ≤ 2 % | 4 | 0.267 → 0.181 |
| raw agreement > 2 % | 15 | 0.310 → 0.295 |
| raw agreement ≤ 3 % | 5 | 0.296 → 0.230 |
| raw agreement > 3 % | 14 | 0.303 → 0.286 |
| within 3 % after inSella's +4.0 % offset | 11 | 0.303 → 0.279 |
| outside 3 % after the offset | 8 | 0.298 → 0.260 |

Which rows qualify, and whether the qualifying rows gain more than the rest,
flips with the form of the rule. Once inSella's offset against Cycle World is
allowed for, the Himalayan no longer qualifies, and the rows outside the rule
gain more than the rows inside it.

### Rule B: the agreed figure for the bike, on every row without its own dyno

The stated rule was as follows. A bike whose wheel dyno has been printed by
two independent magazine families gets their mean as its wheel power. Sport
Rider and Motorcyclist count as one family, because they shared test sessions
and some bikes carry the identical figure in both. The two families must
agree within X. The mean is used on every scored row of that bike that
carries no dyno of its own. Twenty-three bikes have two families.

| X | Rows the rule accepts: n, MAE (s), better / worse | Rows it rejects: n, MAE (s), better / worse |
|---|---|---|
| 2 % | 4, 0.306 → 0.188, 3 / 1 | 20, 0.278 → 0.237, 12 / 8 |
| 3 % | 8, 0.218 → 0.173, 5 / 3 | 16, 0.314 → 0.257, 10 / 6 |
| 5 % | 15, 0.273 → 0.227, 9 / 6 | 9, 0.297 → 0.233, 6 / 3 |

At every threshold the rows the rule rejects gain as much as the rows it
accepts. At 3 % the Himalayan alone (+0.47 → +0.14 s) is 0.33 s of the 0.36 s
total gain. The other seven rows net 0.03 s: ZRX1200R and Trident better,
390 Adventure and both Speed Twin rows worse.

What moves these rows is the level of power, not the agreement. On the 101
dyno bikes with any non-inSella dyno, we took the 64 scored rows that carry
no dyno of their own:

| Power given to those rows | MAE (s) | Better / worse | Headline |
|---|---|---|---|
| mean of the non-inSella magazines | 0.220 → 0.228 | 27 / 36 | 0.2196 → 0.2212 |
| mean of all sources, inSella included | 0.220 → 0.209 | 30 / 33 | 0.2196 → 0.2166 |

The magazines' dynos sit 2-3 % under the sim's wheel power. Rows without a
dyno of their own are already 0.03 s slow, so lowering their power makes them
slower. Adding inSella's high readings lifts the mean back up. A 3 % power
change moves a quarter mile by about 0.1 s. That is no bigger than the
source-period offsets ([noise_floor_2026_12.md](noise_floor_2026_12.md),
section 11: −0.26 to +0.10 s). So the ET rows cannot confirm or refute a
power substitution of a few percent.

**Recommendation: do not adopt a two-dyno rule.** Two independent dynos
agreeing on a bike does not mark the rows where that power helps. The
Himalayan's improvement does not carry to the other bikes that meet the same
rule. The Himalayan stays as it is. Putting the catalog on a measured-power
basis is a different question: it would change the level that the launch and
driveline constants were fitted against. It belongs with the retune after the
gearing data is complete, not with a row rule.

## 6. Negatives recorded

- No size, cylinder-count, displacement-band or drive effect on the ratio.
  The sim applies the same loss to small singles as to other chain bikes.
- Triumph (+3.7 %) and BMW boxers (+7.3 %) read above the sim on the dyno,
  holding leave-one-bike-out. Applying that makes the quarter mile worse.
- Benelli (−7.7 %) and CFMoto (−4.1 %) rest on inSella alone. Indian
  (−6.2 %) is two inSella bikes.
- No second wheel dyno of a BJ500-engined Benelli was found.
- inSella reads 4 % above Cycle World on the same models, with a 6.7 %
  spread.
- A two-dyno agreement rule does not select the rows it helps, in either
  form, at 2, 3 or 5 %.

## 7. Leads

- **Triumph and BMW boxers:** more dyno power than the sim, yet more power
  makes their times worse. Followed up in section 8: the quick residual is on
  inSella's road tests only, and no sourced correction closes it.
- **BJ500 Benelli:** a second, non-inSella wheel dyno would settle whether
  the claim (47 hp) is high.
- **Measured-power basis:** for the retune once the gearing data is in. Mean
  measured power across all sources moves the headline 0.2196 → 0.2179 on 111
  rows, with 55 better and 55 worse.

## 8. Follow-up: Triumph and BMW boxers at measured power

The coordinator's next brief (16 December) asked what is left on these two
groups once measured wheel power is applied, and where on the run it sits.

**Power used.** Rows that already carry the test bike's dyno (Sport Rider,
Cycle World) keep it. Motorcyclist rows take the mean of the bike's magazine
dynos. inSella rows take that test's own dyno and, as a check, Cycle World's
level: Cycle World's own figure where it dynoed the model, otherwise inSella
× 0.96. Rows with no dyno of the bike stay at catalog power: the MotoStatz
Street Triple 765 RS, the TriumphRat Thruxton 1200 R and the derived rows.

| Rows (scored tests) | n | Bias at catalog power (s) | At measured power (s) |
|---|---|---|---|
| Triumph, magazine strip (SR, CW, MC) | 7 | +0.004 | +0.005 |
| BMW boxers, magazine strip (SR R1200GS, CW R nineT) | 2 | +0.172 | +0.172 |
| Triumph, inSella (own dyno) | 8 | −0.085 | −0.227 |
| BMW boxers, inSella (own dyno) | 2 | +0.026 | −0.150 |
| Other makers, inSella (own dyno) | 47 | −0.109 | −0.082 |
| Other makers, magazine strip | 115 | +0.002 | +0.009 |

On rows where the test bike's weight, power and venue are all measured,
Triumph at measured power is unbiased. The quickness appears only on
inSella's road tests, and inSella's published times run 0.19 s slower than
other tests of the same bikes ([noise_floor_2026_12.md](noise_floor_2026_12.md),
section 11). Against other makers' inSella rows the two groups are quicker
by 0.07 s (median, own dyno) to 0.15 s (Cycle World level: group median
−0.105 s against +0.041 s). That is 1.5-2 standard errors on 10 rows, and
the Bonneville T100 2017 carries most of it: −0.62 s at Cycle World's
level, quick at every split. Without it the group's mean at that level is
−0.05 s.

**Where on the run.** These are inSella's printed splits against the sim at
each test's own dyno:

| Rows | 0-100 km/h | 100 km/h to 400 m | 400 m to 1,000 m |
|---|---|---|---|
| Triumph (8) | −0.03 | −0.19 | −0.66 |
| BMW boxers (2) | +0.04 | −0.19 | −0.77 |
| Other makers (47) | −0.05 (mean) | −0.03 mean, −0.12 median | −0.55 |

The launch is not where the time goes. The bikes bind on the wheelie limit
at launch (Speed 400, Rocket 3 R, Daytona 660, Trident, Speed Twin,
R 1250 RT), on grip (Tiger 900 Rally, R 1300 GS) or on the engine
(Bonneville T100). Past 400 m every inSella bike is quick, which is the
road-logger pattern of [logger_splits_2026_12.md](logger_splits_2026_12.md).

**Candidates checked.** One-at-a-time changes on these ten rows give the
400 m change in seconds.

| Candidate | What the documents and data say | 400 m effect |
|---|---|---|
| Weight as tested | The catalog runs Triumph's and BMW's own figures plus fluids (Speed Twin 215 kg, T100 229, R 1250 RT 279, R 1300 GS 238). inSella's printed weights are mostly lighter (Daytona 660 192, Speed 400 164, R 1250 RT 260.5). Only the R 1300 GS Option 719 is heavier, by 6.6 kg. No test says the bikes carried luggage. Strip rows already use the scale weight. | +10 kg: +0.04 to +0.13 |
| Shaft or dry-clutch launch, tall first gear | 0-100 km/h is not quick on these rows | none wanted |
| Rev limits | Only the Rocket 3 R has a sourced limit | −500 rpm: 0.00 to +0.04 |
| Drag of upright or screened bikes | No document for these bikes' CdA. The 400-1,000 m excess matches every inSella bike. | Cd ×1.10: +0.03 to +0.08 |
| Triple and twin curve shape below peak | With the sim scaled to each measured peak, its wheel power at the measured peak-torque rpm is 0.977 of the measured value for Triumph (10 dyno tests: SR, MC, CW). It is 0.996 for the one boxer with torque printed (R1200GS) and 0.967 for 118 other tests. The sim's curve is not fuller than the real one. | none wanted |
| Shift time | No document | +50 ms: +0.07 to +0.12 |

**Outcome.** No single sourced correction makes measured power and measured
times agree on these groups, so nothing is applied. The residual points at
inSella's road tests rather than at the bikes. The catalog's ratings for
Triumph and BMW's boxers sit about 4 % under their measured wheel power.
That hid inSella's slower times on these bikes, while other makers' ratings
match their dynos. The one bike that stands out, the Bonneville T100 2017
(gearing from Triumph's handbook), has a single test and needs a second.

## Method note

Scratch harness, not in the repository. The catalog is swept with
`scripts/phys_weighted_sweep.py` (`sweep_bike`, `score_rows`,
`scored_deltas`). A wrapper around `spec_to_bike_config` scales the chosen
bikes' torque curves. The baseline sweep matches the recorded headline,
0.2196 s on 283 bikes. Every figure in section 5's Cycle World table was
read twice, the second time blind. The other dyno figures come from
repository files that were each read twice when they were entered.
