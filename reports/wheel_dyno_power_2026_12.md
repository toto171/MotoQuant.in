# Wheel-dyno power, launch clutch heat and the curve gate

2 December 2026. Follows `reports/physics_core_2026_12.md` and
`reports/benchmark_source_check_2026_12.md`. The source check left one
question open: what the three reference bikes really ran in the magazines.
Answering it led to three faults in how the sim treats a dyno curve and a
hard launch. All three are fixed here. No class parameter is changed and no
constant is fitted.

## What the reference bikes ran

The site and the code said the K5 ran 9.97 s in Cycle World, the YZF-R1
10.30 s in Sport Rider and the first Hayabusa 10.40 s in Cycle World. None
of those figures was printed by the magazine named. The tests that were
printed, each read twice by independent readers:

| Bike | Printed test | Source | Sim before | Sim now | Sim minus test |
|---|---|---|---|---|---|
| Suzuki GSX-R 1000 K5 | 9.79 s @ 148.4 mph (238.8 km/h) | Sport Rider 5/05 | 10.169 s | 10.094 s @ 237.9 km/h | +0.30 s, −0.9 km/h |
| Yamaha YZF-R1 4C8 | 9.86 s @ 147.0 mph (236.6 km/h) | Sport Rider 3/07 | 10.208 s | 10.138 s @ 231.5 km/h | +0.28 s, −5.1 km/h |
| Suzuki Hayabusa Gen1 | 9.86 s @ 145.80 mph (234.6 km/h) | Cycle World 6/99 | 10.182 s | 10.113 s @ 232.4 km/h | +0.25 s, −2.2 km/h |

The two Sport Rider rows are from the magazine's performance archive
(<https://www.cycleworld.com/sport-rider/tech/sportbike-performance-numbers/>).
The Hayabusa row is from Cycle World's June 1999 comparison test, which also
printed 160.5 bhp at 9250 rpm at the rear wheel and a dry weight of 521 lb.

`scripts/reference_bike_sources.json` holds what was read.
`tests/test_benchmark_sources.py` fails if `REFERENCE_BIKES` in
`scripts/validation_sweep.py` carries anything else.

All three bikes sim slower than their test and cross the line slower. That
pattern (too slow and too low a finish-line speed on the bikes whose power
comes from a dyno chart) is what pointed at the engine path.

## Fault 1: a wheel curve lost 3.9 % of its power

A manufacturer's rated power is a crank figure, quoted to a standard that
flatters the engine. The sim multiplies it by the rated-power factor K_ref
(0.9607 on the reference day) and then by the driveline efficiency, so
about 0.91 of the rated figure reaches the wheel. That step is right for a
rated figure.

A curve marked `is_at_wheel` is a different kind of number: it is what the
wheel delivered on a chassis dyno, corrected to the dyno's standard day. The
engine model divided it by the driveline efficiency to get back to the crank
and then applied K_ref as if it were a rated figure. The wheel got 0.9607 of
the curve.

The fix is in `EnvironmentalModel`: when the config's curve is at the wheel,
the density correction is divided by K_ref. On the reference day it is
exactly 1.0, and away from it a wheel curve and a crank curve scale by the
same ratio. The Rust core receives the resolved value, so it needs no
change for this.

The 23 benchmarked bikes that run on a wheel curve, against the 212 that do
not:

| | ET bias before | ET bias now | Finish-line speed bias before | now |
|---|---|---|---|---|
| On a wheel curve (23) | +0.138 s | +0.025 s | −1.5 km/h | +1.0 km/h |
| Not on one (212) | −0.005 s | −0.005 s | +1.7 km/h | +1.7 km/h |

Before the fix the wheel-curve bikes stood apart from the rest of the
catalog on both measures. Now they sit with it.

## Fault 2: more power launched worse

With the power restored, the K5 at Aamby Valley lost only 0.038 s to the
thin air, less than the existing test allows (0.05 to 0.25 s). The band was
not loosened. Scaling the K5's curve showed why:

| Curve scale | 330 ft before | 330 ft now | ET before | ET now |
|---|---|---|---|---|
| 0.94 | 4.907 s | 4.907 s | 10.190 s | 10.190 s |
| 0.97 | 4.913 s | 4.903 s | 10.161 s | 10.140 s |
| 1.00 | 4.919 s | 4.900 s | 10.135 s | 10.094 s |
| 1.03 | 4.923 s | 4.898 s | 10.110 s | 10.051 s |

("Before" is fault 1 fixed and fault 2 not.) More power reached 330 ft
later. During the launch the clutch slips and the wheelie cap lets only
part of the engine's torque reach the tyre. The clutch heat was charged at
the engine's full torque times the slip speed. A stronger engine heated the
clutch faster, the clutch faded past 250 °C, its capacity fell below the
engine's torque, and the engine ran away from the gearbox for the rest of
first gear.

Clutch heat is now the torque the clutch passes times the slip speed
(`physics.py` and its mirror in `rust/motoquant-core/src/engine.rs`). On
the K5 the launch heats the clutch by 262 K against 256 K from the passed
torque integrated by hand. The Aamby winter penalty is 0.078 s.
`tests/test_launch_clutch_heat.py` requires every split to get no slower as
the curve is scaled from 0.90 to 1.03.

## Fault 3: wheel curves above the rated crank power

The importer accepts a library dyno curve for a bike when the crank power
it implies is within a ratio of the rated figure. The ratio was 1.10, so a
"wheel" curve could peak above what the manufacturer claims at the crank.
With fault 1 fixed, three such curves made their bikes quicker than they
are:

| Bike | Curve peak at the wheel | Rated at the crank | ET error before | now | Finish-line speed before | now | Printed |
|---|---|---|---|---|---|---|---|
| BMW S1000R (2021) | 168.5 hp | 165 hp | −0.20 s | −0.04 s | 230.5 km/h | 223.9 km/h | 232 km/h |
| Ducati 1199 Panigale (2012) | 199.1 hp | 195 hp | −0.07 s | +0.01 s | 253.2 km/h | 244.3 km/h | 235 km/h |
| KTM 1290 Super Duke R (2022) | 187.3 hp | 180 hp | −0.14 s | +0.01 s | 236.4 km/h | 227.9 km/h | 230 km/h |

The gate is now a physical bound: the implied crank power may not exceed
the rated power (`_LIBRARY_CURVE_MAX_IMPLIED_RATIO` is 1 over the clean
chain efficiency). The three bikes go back to curves built from their rated
figures, and `motoquant.db` is reseeded for them.

## What it does to the accuracy figures

Both columns are measured on the same catalog, the one that carries
sourced gearing batch 10 and the benchmark source check.

| | Before | Now |
|---|---|---|
| Matched runs | 238 | 238 |
| Weighted ET error | 0.2263 s | 0.2192 s |
| Weighted bias | +0.0103 s | −0.0015 s |
| Within 0.10 / 0.20 / 0.50 s | 71 / 127 / 211 | 78 / 131 / 212 |
| Median error | 0.176 s | 0.172 s |
| Finish-line speed error (weighted) | 4.88 km/h | 4.81 km/h |
| Litre sport 600-1000 (75) | 0.1906 s (bias +0.038) | 0.1780 s (bias +0.027) |
| Litre sport 195 hp and over (28) | 0.1329 s (bias +0.026) | 0.1314 s (bias +0.015) |
| Sport twins 600-1300 (42) | 0.1893 s (bias −0.042) | 0.1878 s (bias −0.040) |
| Big-bore road 1100+ (9) | 0.2385 s (bias +0.213) | 0.2264 s (bias +0.226) |
| Entry 150-200 (9) | 0.5400 s (bias −0.093) | 0.5033 s (bias −0.279) |

The other eleven classes do not move: none of their benchmarked bikes runs
on a wheel curve or launches hard enough to heat the clutch.

35 of the 534 catalog bikes change their simulated time. The largest moves
are the five 150 to 200 cc bikes on a wheel curve (Yamaha YZF-R15 V3 and V4,
MT-15 V1 and V2, TVS Apache RTR 200 4V), each 0.26 s quicker.

**Entry 150-200 needs care.** Its error falls and its bias grows. Two of the
five rows (YZF-R15 V3 and V4 against MotoStatz, 17.62 s) improve from +0.34
and +0.38 s to +0.07 and +0.12 s. Two (MT-15 V1 and V2 against an OtoRider
test, 19.60 s) get worse, from −1.04 and −1.12 s to −1.30 and −1.39 s. The
R15 and the MT-15 share an engine and the two testers are 2 s apart, so no
model can fit both. Nothing in this class is tuned here.

**The launch constant does not move.** `LAUNCH_WHEELIE_CONTROL` was
re-scanned with all three faults fixed: 0.2249 s at 0.78, 0.2192 s at 0.80,
0.2214 s at 0.82. 0.80 stays.

## Reference times

| | Before | Now |
|---|---|---|
| GSX-R 1000 K5 | 10.1687 s | 10.0941 s |
| YZF-R1 4C8 | 10.2077 s | 10.1380 s |
| Hayabusa Gen1 | 10.1824 s | 10.1133 s |

Full precision is in `scripts/check_baselines.py`. The Rust core is
bit-identical on all three (resolved-config schema 6, unchanged). The
surrogate is retrained as v2.27 (holdout error 67 ms).

## What stays open

- **The reference bikes are still 0.25 to 0.30 s slower than their tests.**
  The source check found that Sport Rider's litre-bike tests of 2004 to 2009
  are the quick end of the magazine's own spread (it timed the same models
  0.35 to 0.7 s slower from 2011), so this gap is not evidence of a launch
  fault on its own. Nothing is fitted to it.
- **The reference configurations against the magazines' own figures.** Cycle
  World measured 160.5 bhp at the wheel and 521 lb dry for its Hayabusa. The
  reference Hayabusa carries 170 hp at the wheel and 258 kg wet. The YZF-R1
  crosses the line 5 km/h below its test, which points at its power or its
  drag, not its launch. These are data questions for the three hand-built
  configurations and are not changed here.
- **The database's `validation_et_s` rows** for the three reference bikes
  (and `motoquant/database/seed.py`) still carry the old published figures.
  Nothing scores against them. They need their own small change.
- **25 rows labelled "Cycle World" and a year** are still unchecked against
  their road tests, and the 2021 Hayabusa has no benchmark.
- **Wheel curves below the bound.** The gate removes curves that cannot be
  the bike's own. A curve inside the bound can still be from a tuned bike or
  an optimistic dyno. Each library curve would need its source read to be
  sure.
