# Two-stroke synthetic power (December 2026)

The two-stroke torque curve in `motoquant/defaults.py`
(`_synthetic_2stroke_torque_curve`) multiplied torque by 1.10 below 50 hp
and by 1.07 from 50 to 80 hp, on top of the 1.08 crank recalibration every
two-stroke crank curve carries (`_CRANK_MODE_RECAL_2T`). The factor dated
from April 2026, when mid-size two-strokes ran 2 to 3.5 s slow, and was set
on elapsed time alone. This note checks what it did to power and trap speed,
removes it, and records why the 1.08 recalibration stays for now.

## 1. What the curve delivered

Every catalog two-stroke without a measured dyno curve builds this curve
from its rated (crank) figures. With both factors, the curve's peak power
was 1.11 to 1.19 times the claim below 80 hp:

| Bike | Claim (crank) | Curve peak (crank) | At the wheel |
|---|---|---|---|
| RD350 (1973) | 39 hp | 46.5 hp | 43.1 hp |
| RD400 Daytona | 44 hp | 52.4 hp | 48.6 hp |
| NS400R | 71 hp | 82.1 hp | 76.1 hp |
| H2 750 Mach IV | 74 hp | 86.8 hp | 82.1 hp |
| 250 SX | 48 hp | 57.3 hp | 54.2 hp |

"At the wheel" is the curve peak times the drivetrain efficiency the
simulation applies (0.926 for the RD350, RD400 and NS400R, 0.946 for the
H2 and the 250 SX). Wheel power above the crank claim cannot happen. The build
validation (`reports/build_validation_2026_12.json`), which also takes off
the parasitic losses, shows the same: 41.0 hp at the wheel for the RD350
and 51.2 hp for the 250 SX.

The traps showed where the extra power went. Under its own test conditions
(Cycle World's February 1973 road test: 50 ft, 66 °F, 29.70 in. Hg, the
475 lb test weight), the RD350 ran 13.96 s at 156.1 km/h against the
printed 14.30 s at 144.6 km/h (89.82 mph): 0.34 s quick and 11.5 km/h fast.
Cycle World's March 1978 test of a 1975 RD350 (14.82 s at 86.35 mph,
`scripts/build_tests.json`) is further off: the build validation had the
stock bike 0.63 s quick and 9.3 mph fast.

## 2. The measured two-stroke rows

Seven rows score the two-stroke class. Six are magazine tests (weight 0.7)
and one is an estimate (NSR250R, weight 0.1). The H2 row prints no trap.
Three versions of the curve were run on all of them, each test under its
own conditions:

- **current**: both factors;
- **no boost**: the 1.10 / 1.07 factor removed, the 1.08 recalibration kept
  (this change);
- **honest**: both removed, so the curve's crank peak is the claim.

| Row | Current ET / trap | No boost | Honest |
|---|---|---|---|
| RD350, Cycle World 2/73 (14.30 s, 144.6 km/h) | -0.344 s / +11.5 | +0.069 / +7.5 | +0.420 / +3.1 |
| RD400F, Cycle World 7/79 (14.18 s, 147.0) | -0.116 / +7.7 | +0.355 / +2.5 | +0.815 / -0.3 |
| RD500LC, Cycle via Hagerty (11.77 s, 188.3) | +0.478 / -6.3 | +0.478 / -6.3 | +0.848 / -13.0 |
| RG500, Cycle 12/85 (11.37 s, 193) | -0.276 / +10.1 | -0.276 / +10.1 | -0.098 / +6.5 |
| H2 750, period test (12.00 s, no trap) | -0.249 | -0.058 | +0.165 |
| NS400R, period test (13.03 s, 164.2) | +0.221 / +8.4 | +0.497 / +2.4 | +0.814 / -5.8 |
| NSR250R, estimate (13.40 s, 162; w 0.1) | +0.667 / -0.9 | +1.117 / -7.8 | +1.601 / -13.0 |

ET and trap errors are sim minus test, in seconds and km/h. The RD500LC and
RG500 are rated over 80 hp, so the factor never reached them.

| Version | ET weighted mean \|error\| | ET bias | Trap weighted mean \|error\| | Trap bias |
|---|---|---|---|---|
| current | 0.290 s | -0.031 s | 8.6 km/h | +6.1 km/h |
| no boost | 0.308 s | +0.199 s | 5.8 km/h | +2.9 km/h |
| honest | 0.552 s | +0.520 s | 5.9 km/h | -2.2 km/h |

Removing the factor cuts the trap error by a third and costs 0.018 s on
the class's time error. The rows split: the RD350 and H2 come within
0.07 s, while the RD400 and NS400R go from quick to 0.36 and 0.50 s slow,
but with their traps within 2.5 km/h instead of 7.7 and 8.4 km/h fast. With
the factor those two rows matched their times only by running 5 mph faster
than the bikes did through the trap. The class goes from slightly quick to
slow on average, which is the signature of a curve with too little area,
not too little peak (sections 3 and 4). This is measured on top of the
tyre-size fix (PR 260), which gave the RD400 and H2 their inch-size tyres;
before it the class time error went from 0.294 to 0.289 s.

The 1978 RD350 test is an independent check: nothing was fitted to it.
Without the factor the stock bike's error goes from -0.63 s and +9.3 mph to
-0.20 s and +6.2 mph, and the bike with Cycle World's expansion chambers
from -0.44 s to -0.07 s. The chambers' change in the simulation moves from
-0.73 s and +3.9 mph to -0.78 s and +5.6 mph, against a measured -0.91 s and
+5.95 mph. These figures carry the chamber cap of
`reports/mod_audit_2026_12.md` section 23 (+8.63 hp instead of +9).

## 3. Where the time goes

Cycle World 2/73 prints the eighth mile as well as the quarter. Under the
test's conditions:

| | 1/8 mile | Speed at 1/8 | 1/4 mile | Speed at 1/4 |
|---|---|---|---|---|
| Cycle World | 9.07 s | 78.05 mph | 14.30 s | 89.82 mph |
| current | 8.94 s | 79.9 mph | 13.96 s | 97.0 mph |
| no boost | 9.17 s | 76.8 mph | 14.37 s | 94.5 mph |
| honest | 9.37 s | 74.7 mph | 14.72 s | 91.8 mph |

The real bike gains 11.8 mph over the second eighth; the simulation gains
17 to 18 mph in every version. Without the boost the first eighth is 0.10 s
slow and the second eighth matches in time but not in speed. The simulated
60 ft is 1.90 s in all three: the launch is not where they differ. The
sim's RD350 curve is very narrow: 11 Nm up to 5,000 rpm, 23 Nm at 6,000,
the peak at 7,500, and 13.5 Nm by 8,500. Cycle World (January 1974) wrote
that the RD350 "pulls well from about 3500 rpm to 8000 rpm", and the claim
printed with the 1973 test puts the torque peak at 7,000 rpm (28.0 lb-ft),
with the power peak at 7,500.

## 4. Launch and shifts

The coordinator asked whether held revs at launch and shifts that keep the
engine on the pipe recover the time without extra peak power. They are
already modelled that way. During clutch slip the engine is held at the
launch rpm, which for these bikes is the tuned rpm (7,500 for the RD350),
so the launch floor (`launch_floor_factor`) never binds; setting it to 0.9
or 1.0 changed nothing. Shift points come from
`drivetrain.optimal_shift_rpm`, which maximises wheel torque across each
shift, so the engine stays as near the pipe as the gear ratios allow. Under
honest power the deficit builds through the first eighth after an equal
60 ft, which is area under the curve, not launch.

## 5. Why the 1.08 recalibration stays

With the boost gone, the curve's crank peak is the claim times 1.08, so
wheel power is about the claim (RD350 39.2 hp). That is still above crank
times drivetrain efficiency. Removing it as well (honest) costs another
0.24 s on the class, and the rows do not agree on what would replace it:

- **Piston-port twins (RD350, RD400).** Under honest power, widening the
  twin band recovers the time. Fitted on the RD350 (low side 0.40 instead
  of 0.30, baseline 0.35 instead of 0.25), the RD350 runs +0.05 s and the
  held-out RD400 +0.32 s, but both traps run high (+4.6 and +1.9 km/h).
- **Drag on the same two bikes.** Both carry Cd 0.62 on 0.50 m², 0.31 m²,
  below the catalog's naked median of 0.384 m², though both are unfaired
  1970s standards with an upright rider. At 0.384 m² without the boost
  their traps land at +2.9 and +0.1 km/h and their times at +0.26 and
  +0.55 s slow: the remaining gap is the narrow curve. Their drag is a lead,
  not a fix: no test prints it.
- **Powervalve bikes.** The rows pull in opposite directions. The RD500LC
  wants a much wider band with more over-rev (its honest trap is 13 km/h
  low), the NS400R a narrower one (a wider band makes it 0.6 s quick and
  14 km/h fast). One band shape cannot fit both, which points at those
  bikes' data (the RD500LC row is quoted second-hand from Cycle, the NS400R
  row from a specs site) rather than at the class.

Changing the band widths or the recalibration needs a printed dyno curve
for at least one piston-port twin and one powervalve bike, so that the shape
is set by documents and the rows only check it.

## 6. The change and its effect

`_synthetic_2stroke_torque_curve` no longer multiplies by 1.10 / 1.07. The
1.08 crank recalibration and the band shapes are unchanged.
`tests/test_epoch_physics_power_cap.py` now checks that every catalog
two-stroke curve stays within 2 % of its claim times 1.08 (the Gaussian
band's peak can sit a little above the rated point). The largest is now
1.015 of that cap (RG500 and GT750, 1.096 times the claim); with the factor
it was 1.111 (1.20 times the claim).

The pinned reference bikes are four-strokes with at-wheel curves and do not
move. Two-stroke class: 0.2897 s -> 0.3081 s (bias -0.031 -> +0.199 s),
trap 8.6 -> 5.8 km/h. All matches: 0.2273 s -> 0.2276 s over the same 288
(bias -0.0233 -> -0.0192 s). The class is recorded with an allowed
regression: the time it loses was bought with power the engines do not
make.

## 7. Leads

- A printed dyno curve for a piston-port twin (RD350 or RD400) and a
  powervalve bike (RD500LC, NS400R or RG500), to set the band shape and then
  revisit the 1.08 recalibration.
- Drag of unfaired 1970s two-strokes (RD350, RD400, H2 750): catalog
  0.31-0.34 m² against the naked median 0.384.
- The 250 SX carries 48 hp; Motocross Action's dyno shows the same engine
  (2023 TC250) at 52.12 hp at 8,600 rpm (`scripts/build_tests.json`). The
  catalog figure is the lead there, not a class factor.
- Second tests for the RD500LC and NS400R: their rows disagree on the
  powervalve band.
