# Two-stroke power band and the RC30 launch (25 December 2026)

Two leads were left on 24 December: the two-strokes were the worst class
(0.591 s, the RD500LC 0.80 s slow on its real gearbox, the Aprilia RS250 and
Suzuki RGV250 1.0 to 1.2 s slow over 400 m with the exit speed within 3 km/h),
and the Honda RC30 was 0.9 s quick with its trap speed close. They miss in
opposite directions, so each was looked at for a cause of its own.

**Result.** The two-stroke curve was wrong in three ways that can be shown
without a quarter-mile time, and is fixed: class error **0.591 s to 0.212 s**,
headline **0.2399 s to 0.2311 s** over the same 300 bikes. No four-stroke's
time moved and the K5, R1 and Hayabusa references are bit-identical. The RC30 is a
**negative result**: limiting how long the clutch may slip fixes the RC30 and
makes the 32 other bikes that depend on the slip worse, so nothing changed.

Times here are simulated minus published; a minus sign is the simulation
quick.

## 1. What was wrong with the curve

`defaults._synthetic_2stroke_torque_curve` drew one Gaussian band centred on
the power peak, scaled it to the rated power there, and multiplied the result
by 1.08. The maker's second figure, the rated torque and its rpm, was not
used. On every bike with an exhaust valve the band was so narrow that the
curve held half of the rated torque, or less, at the maker's own torque rpm,
while making 8 % more than the rated power:

| Bike | Rating | Curve torque at the rated torque rpm, share of rated | Curve power at the power peak, share of rated |
|---|---|---|---|
| Yamaha RD500LC | 87.2 hp @ 9,500, 67 Nm @ 8,500 | 0.63 | 1.08 |
| Honda NS400R | 71.1 hp @ 9,500, 56 Nm @ 8,500 | 0.62 | 1.08 |
| Honda NSR250R SP | 45 hp @ 9,500, 38 Nm @ 8,500 | 0.57 | 1.08 |
| Suzuki RGV250 | 60.7 hp @ 11,000, 42 Nm @ 9,500 (old) | 0.43 | 1.08 |
| Aprilia RS250 | 70 hp @ 11,000, 45 Nm @ 10,000 (old) | 0.74 | 1.08 |
| Kawasaki KR-1S | 55 hp @ 10,500, 38 Nm @ 9,500 | 0.70 | 1.08 |
| Honda CR500R | 65 hp @ 7,000, 66 Nm @ 6,000 | 0.42 | 1.08 |
| Yamaha RD350 (no valve) | 38.2 hp @ 7,500, 36 Nm @ 6,500 (old) | 0.81 | 1.08 |

The exhaust-valve band (widths 0.18 below and 0.12 above the peak, 0.20 of
peak torque off the pipe) was also narrower and lower than the piston-port
twin's (0.30, 0.15, 0.25), the opposite of what an exhaust valve does.

In a run this is what cost the time. The RS250 pulled first gear to its
limit, changed up, landed at about 7,950 rpm in second and sat at a fifth of
its torque for two seconds. The RD500LC did the same between first and second
on its real gearbox (the lead in `reports/gearing_sourcing_2026_12.md`).

## 2. The measurements the new band rests on

InMoto printed more than a 400 m time for its RS250 test bike
(`scripts/benchmark_conditions.json`, read twice):

* "Potenza massima alla ruota 65,57 CV a 11.100 giri/min", "Coppia massima
  alla ruota 4,25 kgm a 11.000 giri/min";
* "Peso effettivo con 5 kg carburante: 155,3 kg";
* "Velocità effettiva 209,3 km/h";
* "Ripresa da 50 km/h in 6° marcia 0-400 metri: 17"66 - 118,1 km/h".

The roll-on starts at about 2,800 rpm and ends at about 6,700, all of it
below the pipe, with no clutch, no gear change and no launch. The top speed
is 12,000 rpm in sixth on the catalog's gearing, the redline Cycle World gives
for the bike ("the engine stops dead at its 12,000-rpm redline", February
1995). With the test bike's wheel power and weight:

| Check (RS250 as InMoto tested it) | Measured | Old curve | New curve |
|---|---|---|---|
| Sixth-gear roll-on from 50 km/h over 400 m | 17.66 s, 118.1 km/h | 29.7 s, 46 km/h (loses speed) | 17.9 s, 119 km/h |
| Top speed | 209.3 km/h | 204.7 km/h | 209.8 km/h |
| RGV250 (same engine, InMoto 8/91) top speed | 205.4 km/h | | 204.7 km/h |

Where the band begins comes from two road tests of that engine: Cycle World
on the RS250 ("Above 9000 rpm, the motor is responsive and very lively. Drop
to 8000 rpm and the resultant waiting period seems never-ending") and InMoto
on the RGV250 ("La maggiore sostanza inizia in prossimità dei 5000 giri",
"entrati in coppia verso i 7500-8000 giri"). Cycle World's July 1979 RD400F
test says the same of the piston-port twin ("makes good power from 4500 or
5000 rpm up to 7500", "a definite falling off of power at 7500 rpm").

**No quarter-mile or 400 m time was used to set anything.** All nine scored
times are a check of the change.

## 3. The change

1. **Both rated points are on the curve.** Where the torque rpm is below the
   power rpm and the rated torque is at least what the rated power needs at
   its own rpm (within 2 %, the rounding of ratings printed in mixed units),
   the curve holds the rated torque at its rpm, runs in a straight line to
   the rated power at its rpm, and never makes more than the rated power on
   the way. A rating that fails the test keeps the single band (today only
   the RGV250, whose maker prints both figures at 11,000 rpm).
2. **Exhaust-valve band** 0.18 / 0.12 / 0.20 to **0.30 / 0.20 / 0.55**: the
   low side takes the piston-port twin's width, the off-pipe level is set by
   the roll-on, the high side by the top speed.
3. **Crank factor 1.08 to 1.00.** The 1.08 was kept in October because the
   old curves got worse without it. That was the band, not the power: with
   the new band every scored row is quick and traps high at 1.08 (section 5),
   and a crank curve above its claim puts the whole claim on the rear wheel.

The curve builders run in Python, so the Rust core is untouched and the
physics fingerprint is the same.

## 4. Catalog and test data read on the way

| Bike | Was | Now | Source |
|---|---|---|---|
| Yamaha RD350 torque | 36.0 Nm @ 6,500 (unsourced) | 37.5 Nm @ 7,000 | Motorrad & Reisen; Cycle World 2/73 panel "28.0 @ 7000" |
| Yamaha RD400 rating | 44 hp @ 7,000, 41 Nm @ 6,500 (inconsistent: 44.8 Nm needed) | 31.4 kW @ 7,500 (42.1 hp), 40.3 Nm @ 6,000 | Motorrad & Reisen and German Wikipedia (weak: both for the European bike); Cycle World 7/79 "29.7 ft. lb. @ 6000 rpm" |
| Suzuki RGV250 torque | 42.0 Nm @ 9,500 (unsourced) | 39.2 Nm @ 11,000 | both reads under `rated_power` |
| Suzuki RGV250 weight | 128 kg dry (unsourced) | 162.3 kg kerb | InMoto 8/91 "Peso ODM: 162,3 Kg (138 Kg a secco)" |
| Aprilia RS250 torque rpm | 10,000 (unsourced) | 10,800 | Motorrad & Reisen, 41 kW version "36 Nm bei 10.800 U/min"; InMoto's dyno 11,000 |
| Aprilia RS250 rev limit | 13,860 (derived) | 12,000 | Cycle World 2/95 (read twice) |

The RS250's 45 Nm is still unsourced. Moto.it's listino prints 41.7 Nm at
11,000 rpm and 65 CV at 11,100, which are InMoto's wheel figures, so they are
not a rating.

Test conditions added: InMoto's RS250 (wheel power and weight above) and
Motosprint's NS400R (80 kg rider, 10 litres, best of five).

**NS400R row.** The bike was scored on 13.03 s at 164.2 km/h, a figure from
an archive's summary table that credits Motosprint. Motosprint's own page
prints 12"06 and 178,133 km/h (`scripts/duet_measured_tests.json` row 76, two
reads); it was held back on 24 December because the two conflicted. The
printed figure now replaces the table's. A check that does not use the
simulation: scale the two other Italian tests of 1984-86 two-strokes by rated
power over weight with rider.

| From | Scaled to the NS400R | Motosprint prints | The table had |
|---|---|---|---|
| RD500LC, 11.955 s @ 183.7 km/h | 12.5 s @ 175.6 km/h | 12.06 s @ 178.1 km/h | 13.03 s @ 164.2 km/h |
| RG500, 11.23 s @ 193.9 km/h | 12.5 s @ 174.5 km/h | | |

The printed speed is 3 to 4 km/h above the scaling and the table's 10 to 11
below; the printed time is 0.4 s quicker (it is the best of five) and the
table's 0.5 s slower. The speed settles it. This choice matters to the class
figure and is shown both ways below.

## 5. Results

| Bike (test) | Before: time, speed | After: time, speed |
|---|---|---|
| RD350 (CW 2/73) | -0.15 s, +7.0 km/h | -0.28 s, +5.8 km/h |
| RD400 Daytona (CW 7/79) | +0.40 s, +3.8 | +0.19 s, +1.9 |
| RD500LC (Motociclismo 10/84) | +0.80 s, -7.0 | -0.37 s, +5.1 |
| RGV250 (InMoto 8/91) | +1.18 s, -2.4 | +0.07 s, +3.4 |
| RG500 (two tests) | -0.31 s, +11.7 | -0.19 s, +7.1 |
| 750 H2 Mach IV | -0.49 s, +14.1 | -0.34 s, +10.9 |
| NSR250R SP (weight 0.1) | +1.06 s, -7.3 | -0.12 s, -0.3 |
| RS250 (InMoto) | +1.02 s, -2.8 | -0.22 s, +10.6 |
| NS400R (Motosprint) | +0.44 s, +3.4 | -0.07 s, +2.9 |

"Before" is main's physics on today's rows and conditions, so the two columns
differ only by the curve and the catalog figures of section 4.

| Two-stroke class (9 bikes) | Time error | Bias | Speed error | Bias |
|---|---|---|---|---|
| main as published (old NS400R row) | 0.591 s | +0.340 s | 6.8 km/h | +3.7 |
| main on today's rows | 0.699 s | +0.448 s | 7.7 km/h | +2.0 |
| **this change** | **0.212 s** | **-0.152 s** | **5.9 km/h** | **+5.9** |
| this change, old NS400R row (13.03 s) | 0.320 s | -0.260 s | 7.6 km/h | +7.6 |
| this change with the crank factor at 1.08 | 0.372 s | -0.372 s | 10.1 km/h | +10.1 |
| this change with the old exhaust-valve band | 0.590 s | +0.345 s | 5.8 km/h | +1.9 |
| this change without the rated torque point | 0.304 s | +0.122 s | 5.5 km/h | +3.5 |

Headline (metric v7, 300 bikes): **0.2399 s to 0.2311 s**, bias -0.049 to
-0.060 s; trap error 3.93 to 3.87 km/h. No other bike's simulated time moved.
Three other classes move by 0.002 s or less (adventure 0.238 to 0.239 s,
entry 200-300 0.216 to 0.218 s, entry 150-200 unchanged to three places):
the benchmark review fits time and speed against power-to-weight over the
measured rows, the RD400's rating, the RGV250's weight and the NS400R row are
in that fit, and five estimate rows it scores at a share of their weight
moved a little (`scripts/benchmark_holds.json`; the Pulsar N250 0.65 to 0.78,
the Pulsar RS 200 back to full weight).

**The RD350 got worse.** It is the one bike whose time moved away from its
tests: 0.15 s quick to 0.28 s quick on the scored Cycle World test of February
1973, and on Cycle World's March 1978 test, which is not scored and which
nothing was ever fitted to, 0.43 s quick to 0.57 s quick (speed +5.9 to
+5.3 mph; `reports/build_validation_2026_12.json`). The bike lost the 8 % of
power (36.5 to 33.8 hp at the wheel) and gained more than that back below its
power peak, where the curve now holds Yamaha's 37.5 Nm at 7,000 rpm. It is
quick and fast at the line on both tests, which is the drag-area lead below,
not the curve. The expansion-chamber change of that 1978 test is 0.71 s in the
simulation (0.75 s before) against 0.91 s measured.

## 6. What is left in the class

All nine rows are now a little quick (seven of nine) and eight trap high, by
3 to 11 km/h. That is power or drag, bike by bike, and it was not tuned away:

* The RS250 runs on its test bike's own wheel power and weight and is still
  10.6 km/h fast at 400 m with the time 0.22 s quick. Its drag area (0.261 m²)
  is unsourced, and its top speed cannot check it because the bike runs into
  its rev limit.
* RD350, RD400 and H2 are unfaired and carry a sport drag area of 0.31 to
  0.34 m² (the naked median is 0.384).
* Motociclismo's 12/1985 table has figures that look like measured wheel
  power and weights for the RG500 ("81,25-10000", "170 (81+89)") and the
  RD500LC ("77,93-10250", "200 (93+107)"): 85 to 89 % of the claims. The
  column headings were not read (page scans), so they are not applied.
* InMoto's two 1991 RGV250 figures do not agree with each other on its own
  power and weight; the 1975 H2 is the later 71 PS bike; the NSR250R's torque
  and the RGV250's redline (13,860 rpm, derived) are unsourced; the RG500's
  torque rpm was read as 9,000 once (catalog 8,500).
* Unscored two-strokes still carry a placeholder torque rpm (power rpm minus
  1,000).

## 7. RC30: a clutch-slip limit does not hold up

The RC30 runs 11.06 s at 202 km/h against Cycle World's 11.84 s at 193.1 km/h
(1988) and 12.07 s at 199.8 km/h (1990): quick by 0.9 s with the speed close,
so the time is lost at the start. Cycle World blames a first gear taller than
most second gears.

In the simulation the RC30 holds 9,500 rpm and slips the clutch for 3.2 s, to
94 km/h, at the wheelie limit. Its engine makes limit-level thrust only from
7,300 to 11,000 rpm, so it depends on that slip. But a long slip is not
special to it: every litre bike slips for 1.4 to 4.7 s (median 2.9 s) and
locks between 41 and 146 km/h.

The test: force the clutch to lock after a set time, on the Python engine, for
all 291 scored four-strokes.

| Clutch forced to lock after | All four-strokes | Bias | RC30 |
|---|---|---|---|
| no limit | 0.231 s | -0.058 s | -0.90 s |
| 2.0 s | 0.234 s | -0.061 s | |
| 1.5 s | 0.253 s | +0.008 s | -0.12 s |
| 1.0 s | 0.302 s | +0.138 s | |

At 1.5 s the RC30 is fixed. The 32 other bikes the limit moves by more than
0.2 s were not quick before it (0.245 s, bias -0.022 s; 14 quick, 11 slow) and
are slow after it (0.400 s, bias +0.356 s): the ZX-10R goes from 0.00 to
+0.92 s, the Daytona 675 from +0.46 to +0.97 s. How much a bike's time moves
has no relation to its error (correlation 0.00). So bikes that lean on a long
slip are not quick as a group, and the RC30's miss is not evidence for a
limit. Nothing was changed.

What the tests say instead: Cycle World's June 1990 RC30 took 4.6 s to 60 mph
and 9.3 s to 100 mph, where the simulation takes 3.3 s and 7.0 s. That bike
was launched gently, which a tall first gear and a road clutch make likely,
and it is a property of those two runs. The simulation launches every bike
as a drag tester would. The row stays scored and stays a miss.

## 8. Files

* `motoquant/defaults.py` (curve builder, constants), `motoquant/scraper/
  importer.py` (passes the torque rpm), `known_bikes.py`,
  `sourced_rev_limits.py`.
* `scripts/validation_sweep.py` (NS400R row), `benchmark_conditions.json`,
  `published_kerb_weights.json`, `duet_measured_tests.json`.
* `tests/test_two_stroke_band.py` pins the two rated points, the band and
  the two InMoto checks.
* Regenerated: `motoquant.db` (21 two-stroke rows), accuracy baseline and
  report, regression snapshot, stock leaderboard, instant-estimate model.
