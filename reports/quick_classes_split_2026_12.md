# The classes that run quick: launch or speed? (December 2026)

After the clutch-basket fix (`reports/clutch_basket_inertia_2026_12.md`),
three classes run quick: litre sport 195 hp+, adventure and cruisers from
1,300 cc. This note splits each class's error into the part the trap speed
explains and the part it does not. Strip tests come first, because the
road-logger sources (inSella, Otomotif, GridOto, OtoRider) have a known
quick offset past 100 m (`reports/logger_splits_2026_12.md`).

Out of the split comes one data change. Six Cycle World rows now carry the
test bike's printed dyno power, which they had left out (section 5). The
physics, catalog and reference times are unchanged.

## 1. Method

Each test has a simulated and a published ET and trap. If a bike's only
error were its power-to-weight, both errors would come from that one
number, and the ET error would follow the trap error:
dET / ET = −dTrap / Trap (the Hale relations ET ∝ (W/P)^⅓ and
trap ∝ (P/W)^⅓). So:

* **power/drag part** = −ET × dTrap / Trap is the ET error the trap error
  accounts for. Its cause is power, mass or drag at speed.
* **launch part** = dET − power/drag part is what is left over. Its cause
  is the launch and the first gears, or the timing of the start.

The split is approximate. Drag acts mostly at the end of the run, so a drag
error shifts the trap a little more than the ET. A row with no printed trap
cannot be split. A test is written "launch −0.30" when the sim gets away
0.30 s quicker than the trap explains.

The sweep is the clutch-basket sweep on main 1bbc754 (535 bikes), re-run
with this change. Scratch scripts: per-test split, grouping by source and
era, and a counterfactual harness that re-sweeps one bike with a spec field
scaled.

## 2. Litre sport 195 hp+ (24 bikes, all strip or GPS tests)

| Source group | tests | dET | dTrap | launch part |
|---|---|---|---|---|
| Cycle World 2017-22 | 6 | −0.353 | +2.7 km/h | −0.234 |
| Sport Rider 2015-16 | 4 | −0.215 | −2.7 | −0.331 |
| Cycle World unverified (0.5) | 6 | −0.139 | +3.5 | +0.009 |
| MotoStatz (Dragy) | 4 | −0.102 | +2.9 | +0.006 |
| Sport Rider 2011-14 | 4 | +0.091 | −1.1 | +0.046 |
| Sport Rider to 2010 | 2 | +0.114 | −5.6 | −0.119 |
| Cycle World to 2016 | 3 | +0.248 | −3.5 | +0.113 |
| MCN | 2 | +0.324 | −9.9 (1) | −0.022 |

* **The trap is right.** On the rows simulated with the test bike's own
  dyno power, the trap misses by −3 to +3 km/h in every group. The class
  is not quick through power, mass or drag.
* **The quickness is two sets of magazine sessions.** Cycle World's
  2017-22 tests (GSX-R1000R, S 1000 RR, RSV4 Factory, M 1000 RR) and Sport
  Rider's 2015-16 tests (YZF-R1 ×2, R1M, S 1000 RR) carry all of it. Within
  those sessions the sim gets away 0.23 to 0.33 s quicker than the trap
  explains. Every other group sits within ±0.12 s.
* **Rider aids are not the cause.** The coordinator's lead was that
  wheelie control cuts torque in first and second gear on the electronic
  superbikes. The same sessions read just as quick on bikes without launch
  or wheelie control: the 2020 Katana on Cycle World (launch −0.33), and
  the Ninja 1000 ('15) and GSX-S1000F on Sport Rider 1/16 (−0.14 and
  −0.07). Across the 600-1000 sport, sport-twin and big-road classes, the
  same sessions read −0.12 s (Cycle World 2017-22, 4 tests) and −0.27 s
  (Sport Rider 2015-16, 3 tests). Older superbikes on other sessions do
  not: the 2011 ZX-10R on Sport Rider 7/11 and 9/12 gives −0.06 and
  −0.06. This matches the earlier findings: `reports/cycle_world_tests_2026_12.md`
  (timing basis unstated) and `reports/top_end_leads_2026_12.md` section 7,
  where the launch constant gains only by absorbing session offsets.
* **"Test bikes make less than claimed" holds only where power is
  claimed.** The unverified Cycle World figures (Panigale V4 and V4R,
  Streetfighter V4 and others, weight 0.5) trap 3.5 km/h fast on catalog
  power. A same-test dyno figure would settle them, and none is printed
  in a readable source. The measured rows already trap right.

**Nothing changed.** A launch or era term would absorb two magazines'
sessions. That breaks the lane rule against tuning to source offsets.

## 3. Adventure 700 cc+ (15 bikes)

Nine of the 15 bikes are scored on inSella's 0-400 m tests alone. These
are road-logger runs, with the known offset. The strip and GPS tests:

| Bike | Test | dET | dTrap | launch part |
|---|---|---|---|---|
| Multistrada V4 2021 | MotoStatz (Dragy) | −0.354 | +3.1 | −0.197 |
| Multistrada V4 RS 2024 | MotoStatz, the V4's test (0.5) | −0.453 | +8.1 | −0.040 |
| DesertX 2022 | MotoStatz (Dragy) | −0.230 | +11.2 | +0.517 |
| R1200GS 2013 | Sport Rider 10/14, dyno power + scale weight | +0.079 | −8.8 | −0.426 |
| R 1250 GS 2019 | derived (0.1) | −0.118 | +6.2 | +0.251 |
| 790 Adventure 2019 | derived (0.1) | −0.153 | −3.0 | −0.345 |

Checks against the coordinator's leads:

* **Shaft-drive loss.** The shaft bikes are not the quick ones: R1200GS
  +0.08 (measured power, so its shaft loss is in the dyno figure), R 1300 GS
  +0.09 (inSella) and R 1250 GS −0.12 (derived). The V85 TT runs 1.0 s quick
  on inSella, but its dyno power and its service-manual gearing are
  confirmed (`reports/otomotif_test_rides_2026_12.md`), and its clutch sits
  on the crankshaft, so the basket fix left it alone. Shaft bikes are
  simulated at 0.93 final-drive efficiency against 0.97 for a chain.
* **Drag area.** Low catalog drag areas are not the quick bikes: Transalp
  0.341 m² (−0.01), V-Strom 800DE 0.365 (+0.13), R 1300 GS 0.374 (+0.09). The
  two Ducatis that trap fast carry 0.452 (DesertX) and 0.476 (Multistrada
  V4), either side of the class median of 0.464.
* **Tall first gears and launch limits.** The launch parts take both signs
  (+0.52 DesertX, −0.43 R1200GS, −0.20 Multistrada V4). No class pattern.

The quick strip rows are three MotoStatz Dragy runs of two Ducatis. One of
them scores the 180 hp V4 RS on the V4's test. The strip tests disagree at
the trap: +3 to +11 km/h on MotoStatz, −8.8 km/h on Sport Rider's
measured-power test. MotoStatz runs are owners' best-of passes with no
altitude or weather stated. **Nothing changed.**

## 4. Cruiser 1,300 cc+ (4 bikes)

| Bike | Test | dET | dTrap | launch part |
|---|---|---|---|---|
| VMAX 1700 2009 | Cycle World 12/08, dyno power + scale weight | −0.229 | +4.5 | −0.020 |
| Rocket 3 R 2020 | Cycle World 1/20, Gadson best of 17, prepared strip | +0.226 | +1.3 | +0.293 |
| Rocket 3 R 2020 | inSella (logger) | −0.237 | – | – |
| Fat Bob 114 2018 | AMCN dragstrip, no trap | −0.390 | – | – |
| Challenger 2020 | inSella (logger) | −0.183 | – | – |

The Rocket 3 R row is after this change. Before it, the row was +0.109 at
+4.5 km/h.

* **Rocket 3 R.** The test ran on the catalog's claimed 165 hp. Cycle
  World's dyno printed 134.7 hp at 5,600 rpm (both reads), and the row now
  uses it (section 5). The trap error falls from +4.5 to +1.3 km/h. The pass
  is then 0.23 s quicker than the sim, all of it in the launch. It was the
  best of 17 by a professional drag racer on a prepared strip, which the
  sim's generic launch does not model. That is the true size of the gap.
* **VMAX 1700.** The row has the test bike's dyno power and scale weight,
  and still traps 4.5 km/h fast. That points at drag. The catalog drag area
  is 0.55 × 0.58 = 0.32 m², below the naked median of 0.38. Its comment
  cites "Yamaha press kit + MCN tunnel", and neither could be found. With
  the drag area ×1.1, ×1.2 and ×1.3, the trap error goes to +2.9, +1.5 and
  +0.9 km/h, and the ET error to −0.20, −0.18 and −0.15 s. This is one
  test with no second test to hold out, so **the value is not changed**.
  It is a lead.
* **Final-drive loss.** On rows simulated with measured wheel power, belt
  and shaft losses are already in the dyno figure. Shaft bikes run at 0.93
  final-drive efficiency and belt bikes at the chain's 0.97. A belt is
  0.95 to 0.98 in the published range, so that is no lever.
* **Crank inertia.** No published flywheel or crank inertia was found for a
  Milwaukee-Eight, PowerPlus or Rocket 3 engine. The cruiser category's
  1.35× inertia factor stands untested. Lead.
* **Rider posture.** Catalog drag areas are per bike and as ridden
  (`importer._build_aero_from_spec`). No posture switch moves them.

## 5. The change: Cycle World dyno power on six rows

The Cycle World pass (`reports/cycle_world_tests_2026_12.md`) put the test
bike's scale weight and dyno power on rows whose panel gave both. Where the
weight could not be used, it dropped the power as well. The weight fails
when a "dry weight" is printed with no fuel capacity, or when the line is
unlabelled. Sport Rider rows already carry the dyno figure alone in that
case (848 EVO 1/11, ZX-14R 6/12, YZF-R6 4/08). The six rows now do the same.

Each figure is in both reads in `scripts/cycle_world_tests.json`. Each is a
measurement, not the claim. It sits 7 to 18 % under the catalog's claim,
and, except for the R nineT's, its peak rpm differs from the rated rpm.

| Row | Printed (both reads) | Catalog claim | dET before → after | dTrap before → after |
|---|---|---|---|---|
| Hayabusa 2008, CW 3/08 | 173.4 hp @ 9,600 | 197 hp @ 9,500 | +0.016 → +0.080 | +2.2 → −0.7 |
| Z1000 2014, CW 8/14 | 127.5 hp @ 10,380 | 142 hp @ 10,000 | +0.349 → +0.348 | −1.8 → −1.8 |
| R nineT 2014, CW 12/14 | 96.5 hp @ 7,740 | 110 hp @ 7,750 | +0.344 → +0.280 | −4.8 → −3.2 |
| CBR954RR 2002, CW 6/02 | 135.8 bhp @ 10,950 | 154 hp @ 11,250 | +0.072 → +0.111 | +1.0 → −0.4 |
| ZRX1200R 2001, CW 6/01 | 113.4 bhp @ 8,230 | 122 hp @ 8,500 | +0.167 → +0.076 | −2.6 → −0.1 |
| Rocket 3 R 2020, CW 1/20 | 134.7 hp @ 5,600 | 165 hp @ 6,000 | +0.109 → +0.226 | +4.5 → +1.3 |

The trap is the check that was not fitted. Its mean error over the six
falls from 2.8 to 1.3 km/h, and it moves toward zero on five of the six.
The Z1000's dyno figure equals what the sim already put at the wheel.

Per class (weighted MAE, bias; n unchanged), on top of main at PR 289
(the Bonneville T100 and CB650F market splits):

| Class | before | after |
|---|---|---|
| **ALL (286)** | 0.2197, −0.0390 | **0.2193, −0.0391** |
| cruiser-1300+ | 0.2203, −0.220 | 0.2093, −0.209 |
| big-road-1100+ | 0.1787, +0.074 | 0.1751, +0.070 |
| sport-twin-600-1300 | 0.1689, −0.027 | 0.1675, −0.029 |
| litre-sport-195+ | 0.2276, −0.113 | 0.2280, −0.113 |
| litre-sport-600-1000 | 0.1742, −0.001 | 0.1745, −0.001 |

Without the road-logger sources: 0.1936, +0.0007 → 0.1937, +0.0008 (PR 289
moved only bikes scored on road-logger tests, so this figure is the same
on either base). On
strip tests alone the cruiser-1300+ class goes 0.243 → 0.282, because the
Rocket 3 R's pro launch now shows at its true size. The trap error goes
3.76 → 3.73 km/h, and 182 tests carry stated conditions (was 178). The
benchmark reviewer's holds are unchanged. Recorded as
`reports/acc_final_2026_12_15_cw_dyno_power.json`.

## 6. The two quick sessions, checked

The coordinator asked for three checks before section 2's finding is
treated as a source difference.

**Conditions.** Both sets run under what their sources state, the same
way as the sessions around them:

* Sport Rider 2015-16 rows use the same profile as its 2011-14 rows:
  Fontana (1,200 ft) or Buttonwillow (near sea level), simulated at the
  midpoint, 183 m, with no correction. Sport Rider wrote in October 2012
  that it had stopped correcting, and NHRA does not correct below 1,300 ft.
  Each row carries that test bike's own scale weight (full tank) and dyno
  power.
* Cycle World 2017-22 rows carry no venue profile, because the panels
  name no venue and no correction. They carry the test bike's measured
  weight (or dry weight plus the printed fuel) and dyno power.
* Corrections run only on the profiles for Sport Rider's HPCC era (to 2010)
  and Cycle World's high-desert site (2008-11). No correction is applied
  twice or missed in these years.
* Every row of both sets is timed with the North-American 1 ft rollout,
  like the rows before them.

**Splits.** Sport Rider's tables print no standing-start splits, only
top-gear roll-ons. The Cycle World panels read for these rows print the
quarter mile alone. The one Cycle World test of the period with splits is
the 2018 Ninja H2 SX SE (web, 12/18): 0-60 mph in 2.98 s, then 2.39 s on to
100 mph, and 10.04 s for the quarter. The sim, at that bike's 269 kg and
166 hp, gives:

* 0-60 mph: 2.65 s with the 1 ft rollout, 2.92 s from first motion.
* 60-100 mph: 2.64 s.
* Quarter: 10.13 s with the rollout, 10.40 s from first motion.

So by 60 mph the sim is 0.34 s ahead of the magazine. Between 60 and
100 mph it loses 0.25 s, where its trap is 6.7 km/h low. The gap to the
magazine opens in the first 60 mph. That is the same place as the launch
part in section 2. It is also as large as the first foot of travel (0.27 s
in the sim), but one test cannot tell a timing basis from a slower start.

**The same bike in the same magazine.** Both magazines have sessions that
run well behind their own earlier tests at the same trap speed. The sim
deltas below are at each test bike's own weight and dyno power.

| Bike | Earlier test | Later test | Sim delta, earlier → later |
|---|---|---|---|
| Ninja 300 (unchanged 2013-17) | SR 4/13 14.01 s @ 91.5 mph; 8/13 14.23 @ 89.9 | SR 9/15 14.91 @ 89.8 | +0.41, +0.19 → −0.39 |
| FZ-09 (unchanged 2014-16) | SR 5/14 11.06 @ 123.4 (107.2 hp) | SR 11/15 11.29 @ 123.7 (104.3 hp) | not scored |
| CBR1000RR 2014 | SR 6/14 SP 9.83 @ 143.8 | SR 10/14 10.33 @ 145.6 | not scored |
| Superbikes at ~150 mph | CW 7/15 YZF-R1 9.83 @ 149.9 | CW 9/19 S 1000 RR 10.35 @ 149.7; 2022 RSV4 Factory 10.43 @ 149.9 | +0.28 → −0.42, −0.55 |

Not every later session is slow. Sport Rider's Ninja 1000 ran 11.24 s in
12/14 and 11.00 s in 1/16, at nearly the same trap and power. Its Tuono V4
ran 10.40 s in 7/14 and 10.30 s in 7/16, with 10 hp more. The slow ones are
particular sessions, not one date: Sport Rider's 10/14 superbike test and
most of its 2015-16 tests, and Cycle World's 2017-22 tests.

**No document states the cause.**

* Sport Rider's only statement of method (Ask the Geek, Andrew Trevitt,
  17 October 2012) names Fontana or Buttonwillow. Wikipedia describes
  Buttonwillow Raceway as a road course and names no drag strip. A run
  there would be timed on an unprepared surface by something other than a
  strip's beams. But no 2014-16 test says where it ran.
* Cycle World's 2015 Turn & Burn feature used a VBox on the NAS Lemoore
  runway (230 ft). It does not say whether its times start at first motion
  or after a rollout, or that the road tests are timed the same way.
* The print archive refuses fetches from this workspace
  (magazine.cycleworld.com: robots), and cycleworld.com story pages return
  no body text.

**Nothing changed.** By the lane rule, an undocumented condition is not
applied. The two sets stay as they are, reported per source here and on
the validation page. A printed statement of venue and timing basis for
either magazine's sessions would let a per-row condition be applied
(rollout or surface).

**Can a reviewer find these rows without the sim? No, not row by row.**
The coordinator proposed an automated check: fit ET against trap speed on
measured tests, then hold or label rows that are slow for their trap by
more than the fit's scatter. The test used the 230 measured tests
(weight 0.7 or more) that print a trap, leaving out the road loggers:

* **Reference fit.** The fit is ln ET, quadratic in ln trap, with GPS
  traps scaled to the strip's 66 ft convention. It uses the 129 tests from
  sources with no corrected times and no known slow session. Sport Rider's
  HPCC rows are left out because the NHRA altitude correction scales ET as
  if acceleration were power-limited, which makes their ET quick for their
  trap. Tests at the same trap scatter by 0.166 s (robust sd). That is
  about the 0.175 s pass noise of one bike timed in separate sessions
  (`reports/platform_outliers_2026_12.md`).
* **Where the two sets sit.** As groups they stand out. The median
  residual is +0.42 s for Sport Rider 2015-16 (+2.5 sd) and +0.27 s for
  Cycle World 2017-22 (+1.6 sd). Every other source group sits within
  ±0.17 s.
* **Row by row they do not.** With each source group held out of its own
  fit, here is what each cut flags:

  | Cut | Reference rows flagged | Rows from the two sets flagged |
  |---|---|---|
  | 3 sd | 1 of 129 | 3 of 22 |
  | 2.5 sd | 3 of 129 (all MotoStatz) | 9 of 22 |

  A rule that catches half the session rows also flags ordinary Dragy
  runs at about the same rate per row.
* **The sim's launch residual is no better.** That is the part of the miss
  the trap does not explain. Its spread on the same reference rows is
  0.213 s, and no row of the two sets falls 2 sd below it.
* **Whole sessions do better, but only one.** Grouped by magazine issue
  with three or more tests, only Sport Rider 9/15 stands out: Ninja 300,
  R3, 1299 Panigale S, S 1000 RR and YZF-R1, with a median of +0.42 s
  (+4.3 standard errors). Every other issue sits within 1.2. The Cycle World
  2017-22 tests are one or two to an issue, too few to test as a session.

So the fit is too loose to separate these sessions from normal scatter at
the level of a row. No reviewer was built and nothing is held. An
issue-level check would catch Sport Rider 9/15 alone.

## 7. Leads

* **Cycle World 2017-22 and Sport Rider 2014-16 timing.** These are the
  sessions in section 6. A printed statement of venue and timing basis
  (start beam or GPS from first motion, prepared surface or not) would
  settle them.
* **VMAX 1700 drag area.** Its citation ("Yamaha press kit + MCN tunnel")
  could not be traced. Yamaha's 2008 technical review of the VMAX gives no
  aero figure, and no MCN tunnel test was found. The catalog now labels the
  value unverified and keeps it. A second test or a measured top speed is
  needed before it changes. MCN's 235 km/h also disputes the catalog's
  220 km/h limiter.
* **MotoStatz Ducatis.** Location and elevation for the Multistrada V4 and
  DesertX entries. The V4 RS should have its own test, not the V4's.
* **Unverified Cycle World superbike rows.** These are the Panigale V4/V4R,
  Streetfighter V4 and Brutale 1000 RR. A same-test dyno figure is needed.
* **Cruiser crank inertia.** A published flywheel or crank inertia for any
  big twin would test the 1.35× category factor.
