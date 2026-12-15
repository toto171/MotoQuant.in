# Where the simulation gains on Indonesian Racelogic tests (December 2026)

## Question

The simulation runs quick of most GPS-logger road tests. On the Indonesian
press family (Otomotif, GridOto) it is 0.109 s quick on average over 29
tests. Is that the timing basis, the launch, or something at speed?

## Answer

It is not the timing basis, and it is not the launch. The time is gained
between 100 m and 402 m, and the speed at 402 m is about 5 km/h higher
than the printed figure: power, mass, drag or test conditions at speed.

## Timing basis

`sweep_lib.timing_convention_meta` gives every Indonesian Racelogic row
`first_motion` (basis `device_default`), and inSella's rows `first_motion`
(basis `onboard_logger`). They are simulated with `rollout_m = 0`, so they
get no 1 ft rollout taken off. Dragy and MotoStatz rows are simulated from
the 1 ft rollout. The split harness below reproduces the sweep's 402 m time
for all 29 Indonesian tests to the millisecond.

## Splits

Each Otomotif and GridOto "Data Tes" block prints 0-60, 0-80 and
0-100 km/h, then 0-100 m, 0-201 m and 0-402 m, most with the speed at the
distance. The block was read for 27 of the 29 scored tests. The two missing
are the ZX-25R and CBR250RR, whose pages print no block. The 2016 list
(231127203) states its method: Racelogic Performance Box, at least five runs
on a 1 km road, best run kept. Each bike was simulated as scored: catalog
bike, row conditions (the tester's weight where stated), first motion.

| | Mean | Median | Tests where the sim is quicker |
|---|---|---|---|
| 0-60 km/h (sim - printed) | +0.12 s | +0.06 s | 13 of 27 |
| 0-100 m | +0.06 s | +0.03 s | 12 of 27 |
| 100-402 m | -0.21 s | -0.21 s | 24 of 27 |
| 0-402 m | -0.15 s | -0.18 s | 20 of 27 |
| Speed at 402 m (15 tests) | +4.6 km/h | +5.3 km/h | sim faster on 13 of 15 |

By engine size:

- Under 25 hp (14 tests): +0.17 s at 100 m (the simulation is slow off the
  line), then -0.22 s over 100-402 m.
- 25 hp and up (13 tests): -0.06 s at 100 m, then -0.19 s over 100-402 m.
  The CB650F, Z650 and G 310 GS are each 0.3 s quick by 100 m.

Per test (printed vs simulated, seconds):

| Test | Printed 100 / 402 m | Sim 100 / 402 m | 0-100 m | 100-402 m | 0-402 m | Speed at 402 m, sim vs printed (km/h) | CdA for the segment | Power for the segment |
|---|---|---|---|---|---|---|---|---|
| Y15ZR 2015 | 7.8 / 19.3 | 7.44 / 18.45 | -0.36 | -0.49 | -0.85 | 113 vs - | x1.53 | x0.883 |
| CB650F 2015 | 5.5 / 12.5 | 5.13 / 11.89 | -0.37 | -0.24 | -0.61 | 191 vs 177.5 | x1.66 | x0.904 |
| Apache RTR 200 4V 2016 | 7.3 / 18.1 | 7.00 / 17.49 | -0.30 | -0.31 | -0.61 | 119 vs - | x1.31 | x0.922 |
| Gixxer SF 250 2022 | 6.6 / 16.7 | 6.61 / 16.13 | +0.01 | -0.58 | -0.57 | 133 vs 124.6 | x1.85 | x0.845 |
| G310GS 2020 | 6.7 / 16.3 | 6.38 / 15.78 | -0.32 | -0.20 | -0.52 | 131 vs 125.7 | x1.20 | x0.941 |
| Z 650 2017 | 5.6 / 13.1 | 5.30 / 12.64 | -0.30 | -0.16 | -0.46 | 171 vs 165.6 | x1.28 | x0.934 |
| CMX500 Rebel 2017 | 6.0 / 14.8 | 5.93 / 14.37 | -0.07 | -0.36 | -0.43 | 147 vs 142.7 | x1.47 | x0.885 |
| Pulsar NS200 2012 | 6.9 / 17.3 | 6.76 / 16.93 | -0.14 | -0.23 | -0.37 | 121 vs - | x1.21 | x0.937 |
| YZF-R15 V2 2014 | 7.4 / 18.5 | 7.37 / 18.22 | -0.03 | -0.25 | -0.28 | 116 vs - | x1.32 | x0.936 |
| Interceptor 650 2020 | 6.1 / 14.7 | 5.97 / 14.42 | -0.13 | -0.14 | -0.28 | 148 vs 144.7 | x1.20 | x0.952 |
| Sonic 150R 2016 | 7.3 / 18.4 | 7.44 / 18.14 | +0.14 | -0.40 | -0.26 | 116 vs - | x1.43 | x0.902 |
| Himalayan 411 2020 | 7.1 / 17.7 | 7.04 / 17.49 | -0.06 | -0.16 | -0.21 | 117 vs 121.0 | x1.14 | x0.958 |
| Z800 2013 | 5.1 / 11.8 | 5.02 / 11.62 | -0.08 | -0.10 | -0.18 | 193 vs - | x1.21 | x0.954 |
| Ninja RR Mono 250 2014 | 6.4 / 15.8 | 6.43 / 15.62 | +0.03 | -0.21 | -0.18 | 137 vs - | x1.35 | x0.936 |
| Y15ZR 2016 | 7.3 / 18.6 | 7.44 / 18.45 | +0.14 | -0.29 | -0.15 | 113 vs - | x1.31 | x0.928 |
| MT-25 2020 | 6.2 / 15.2 | 6.26 / 15.06 | +0.06 | -0.20 | -0.14 | 144 vs 137.8 | x1.31 | x0.937 |
| XSR155 2020 | 7.0 / 17.7 | 7.22 / 17.58 | +0.22 | -0.34 | -0.12 | 120 vs 111.5 | x1.39 | x0.913 |
| CBR 250R 2014 | 6.6 / 16.2 | 6.58 / 16.12 | -0.02 | -0.07 | -0.08 | 132 vs - | x1.11 | x0.979 |
| YZF-R25 2015 | 6.3 / 15.5 | 6.48 / 15.46 | +0.18 | -0.22 | -0.04 | 142 vs - | x1.38 | x0.934 |
| Supra GTR 150 2016 | 7.2 / 18.2 | 7.38 / 18.19 | +0.18 | -0.19 | -0.01 | 115 vs 111.5 | x1.20 | x0.952 |
| MT-25 2015 | 6.4 / 15.6 | 6.50 / 15.61 | +0.10 | -0.09 | +0.01 | 139 vs - | x1.13 | x0.972 |
| CB150R StreetFire 2021 | 7.4 / 18.5 | 7.52 / 18.53 | +0.12 | -0.10 | +0.03 | 113 vs 107.2 | x1.09 | x0.976 |
| CBR150R 2022 | 7.1 / 18.0 | 7.49 / 18.14 | +0.39 | -0.26 | +0.14 | 118 vs 112.3 | x1.33 | x0.935 |
| Duke 250 2017 | 6.3 / 15.5 | 6.48 / 15.76 | +0.18 | +0.07 | +0.26 | 134 vs 132.4 | x0.91 | x1.024 |
| YZF-R15M 2022 | 7.2 / 17.9 | 7.48 / 18.20 | +0.28 | +0.03 | +0.30 | 117 vs 114.5 | x0.97 | x1.007 |
| Raider R150 Fi 2016 | 6.9 / 17.5 | 7.97 / 18.19 | +1.07 | -0.38 | +0.69 | 123 vs - | x1.45 | x0.903 |
| MT-15 2021 | 6.7 / 17.3 | 7.38 / 18.30 | +0.68 | +0.32 | +1.00 | 114 vs 114.3 | x0.68 | x1.089 |

Printed times are rounded to 0.1 s, so each split carries ±0.05 s.

## What would close the 100-402 m gap

These are per-test fits on the 100-402 m segment, with the launch left as
the catalog has it:

- Drag: the median CdA factor is x1.31. With it, the speed at 402 m is
  still 1.5 km/h high (median).
- Power: the median power factor is x0.936, which leaves the speed at 402 m
  2.7 km/h high.

Drag fits the speed at 402 m better than power. This matches inSella: the
top-end lane found its 400-1000 m segment asks for CdA x1.28
(`reports/top_end_leads_2026_12.md`, round 5). Two independent road-test
outlets, timed with GPS loggers, both run slower at speed than the
simulation. Strip tests of naked bikes show no such gap, since their traps
centre on the simulation's. The difference is between the road tests and
the strip, not in the catalog's drag.

The only outlier is Otomotif's Duke 250 test, the one test run on a circuit
(Sentul). It is the only bike of 25 hp or more whose 100-402 m segment is
not quick (+0.07 s). It is one test, so it is a hint only.

A hot day accounts for part of the gap. At 32 °C, 75 % humidity and
1009 hPa, against the generic 25 °C day, the 402 m time is 0.15 to 0.25 s
slower (mean 0.19 s), half of it in the first 100 m. That spoils the 100 m
match (+0.15 s mean), and no article states its weather.

## Family-level conditions, held out

Each candidate is one factor for the whole Indonesian family. It is chosen
with one bike left out and scored on that bike over 0-402 m, across all 29
tests:

| Candidate | Full-sample MAE | Bias | Held-out MAE | Speed at 402 m bias (17 tests) | Headline |
|---|---|---|---|---|---|
| None (as recorded) | 0.330 s | -0.109 s | 0.330 s | +4.8 km/h | 0.2312 s |
| CdA x1.15 | 0.298 s | +0.022 s | 0.315 s | +2.3 km/h | 0.2293 s |
| Power x0.98 | 0.307 s | +0.012 s | 0.307 s | +3.9 km/h | 0.2302 s |
| Hot day (32 °C, 75 %) | 0.315 s | +0.082 s | 0.315 s | +3.8 km/h | 0.2312 s |
| Upright rider (model's x1.35) | 0.332 s | +0.195 s | - | -0.9 km/h | - |

A family factor mostly removes the bias. The spread does not move,
because it is per bike: MT-15 +1.00 s, Raider +0.69 s, Y15ZR 2015 -0.85 s,
CB650F -0.61 s. The held-out gain on the family is 0.015 to 0.023 s, and
the headline gain is at most 0.002 s. No source states posture, weather or
power, so nothing is applied.

## Leads

- **Small-bike launch is slow, not quick.** The simulation is 0.68 s and
  1.07 s slow by 100 m on the MT-15 and the Raider R150, and 0.2 to 0.4 s
  slow on the CBR150R, R15M, XSR155 and R25. This matches the MT-15 finding
  in `reports/se_asia_150_tests_2026_12.md`. Anything that slows the launch
  would make these worse. *Update, 15 December:* the Raider's 1.07 s was
  its gearbox. The catalog row carried a 600-class supersport cassette with
  a 1.9 primary; on the gearbox in Suzuki's owner's manual it is 7.00 s at
  100 m against 6.9 s printed, and 0.35 s quick at 402 m
  (`reports/gearing_sourcing_2026_12.md`, batch 19). The CBR250RR's two
  Otomotif tests, scored on their own gearboxes, are within 0.06 s at 100 m.
- **The road-test signature.** If the coordinator wants a stated-or-derived
  per-source condition, the evidence points at drag at speed (posture, or
  road and wind) rather than the launch or power. inSella's 1000 m segments
  and Otomotif's 402 m segments ask for the same size of factor. A test of
  it needs a source that states posture or puts one rider on both a strip
  and a road.

Data: `reports/logger_splits_2026_12.json` (printed figures as read once,
simulated splits, per-test fits). Printed figures were read for this
analysis only; none is scored.
