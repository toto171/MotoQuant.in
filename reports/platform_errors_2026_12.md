# Errors shared by every bike on one engine (December 2026)

15 December 2026. Branch `claude/project-thread-ikgzgt`, on main after PR 243
(0.2269 s over 284 runs).

An error that every bike on one engine shares, across different tests and
sources, points at the engine's data (rated power basis, curve shape, rev
limit, gearing, primary ratio). An error on one bike only points at that
bike's chassis data or its test. This note groups the scored bikes by engine,
ranks the engines by their shared error, checks the two that the inSella
batch-3 rows flagged (Suzuki's 776 twin and Triumph's 660 triple) against the
manufacturers' documents and published wheel-dyno runs, and fixes what the
sources contradict. The ranking now prints with every accuracy check, so a new
engine-wide miss shows up on its own.

## 1. Method

- **Engine platform.** `outlier_review.engine_signature`: maker, bore and
  stroke to the nearest millimetre, cylinders and stroke type. "Suzuki 84 x 70
  mm twin" is the GSX-8S, GSX-8R and V-Strom 800DE. Bore and stroke feed
  nothing in the physics, so a wrong bore only mis-groups a bike.
- **Tests.** Every headline test with weight 0.7 or more (the measured tests),
  on the run its source is scored on.
- **Source offsets.** Each source family's weighted mean error over its
  measured tests, used only when the family has 20 or more of them. Sport
  Rider's 2,000 ft era (the HPCC venue, to 2010) is its own group, since the
  top-end lane showed it reads 0.11 s slow on every bike class. At this
  corpus: inSella -0.107 s, Sport Rider 2,000 ft era +0.111, Indonesian
  press -0.058, MotoStatz and Dragy +0.032, Cycle World +0.020, later Sport
  Rider -0.014. Each test's net error is its error less its source's offset.
- **Pooling.** A row that binds to two bikes of one engine (one test, two
  catalog years) counts once, at its mean. A platform is ranked when it has
  two or more independent tests. Its bias is the weighted mean net error and
  its z is that bias over the standard error, where the spread is the larger
  of the platform's own spread and one pass's noise (the same-bike pass
  spread the tracker already measures, 0.179 s over 135 pairs), so two tests can't
  claim a small spread.
- **Output.** `accuracy_tracker.platform_breakdown`, stored as `by_platform`
  in `reports/accuracy/baseline.json`, printed by `make accuracy` and
  `make accuracy-update` for the platforms at |z| >= 2, and the top eight go
  into each history line. Reported, not gated.

## 2. The ranking

66 platforms qualify. After the fixes in sections 3 to 5, 16 stand out at
|z| >= 2; the ten largest (bias net of source offsets; positive means the
simulation is slow):

| Engine platform | Bikes (same sign) | Tests | Bias (s) | z | Trap |
|---|---|---|---|---|---|
| Benelli 69 x 67 mm twin | 2 (2) | 2 | -0.698 | -5.5 | - |
| Harley-Davidson 100 x 72 mm twin (V-Rod) | 1 (1) | 2 | +0.624 | +4.9 | -1.6 % |
| Suzuki 84 x 70 mm twin | 3 (3) | 3 | +0.494 | +4.8 | - |
| Triumph 74 x 51 mm triple | 2 (2) | 2 | +0.431 | +3.4 | - |
| Yamaha 80 x 69 mm twin (CP2) | 6 (5) | 6 | +0.284 | +3.0 | -0.2 % |
| Royal Enfield 78 x 86 mm single | 2 (2) | 3 | -0.311 | -2.9 | -3.0 % |
| Suzuki 81 x 63 mm twin (SV650, V-Strom 650) | 2 (2) | 2 | +0.327 | +2.6 | -2.2 % |
| Honda 76 x 55 mm four (CBR1000RR 2008) | 1 (1) | 4 | +0.223 | +2.5 | -3.0 % |
| Kawasaki 84 x 65 mm four (ZX-14R) | 1 (1) | 2 | +0.307 | +2.4 | -2.1 % |
| Yamaha 78 x 62 mm triple (CP3 890) | 3 (3) | 3 | -0.250 | -2.4 | +2.7 % |

The other six are the Z800, Speed Triple 1050 and YZF-R3 (one bike each),
the B-King and Hayabusa 2008, the R15 V2 and Y15ZR, and Royal Enfield's 650
twin, all between |z| 2.1 and 2.3.

A one-bike platform with several tests is that bike's miss across sources.
The V-Rod, CBR1000RR 2008 and ZX-14R are single bikes; the last two are among
the big fours that trap low, already on the top-end lane's list
(`top_end_leads_2026_12.md`, sections 1 and 6). The rest are below.

## 3. Suzuki 776 twin: data correct, the miss is in the first 100 km/h

All three bikes run slow: GSX-8S +0.58 s, GSX-8R +0.40, V-Strom 800DE +0.18
(raw, inSella-only, before netting out inSella's -0.107).

- **Rated power.** The catalog's 82.9 hp (61 kW) at 8,500 rpm and 78 Nm at
  6,800 rpm are Suzuki's (suzukicycles.com spec pages and globalsuzuki, read
  twice). Bore and stroke 84 x 70 mm, kerb 202 kg (GSX-8S) as Suzuki prints.
- **Wheel power.** Cycle World's dyno: GSX-8S 74.0 hp at 8,380 rpm and 52.3
  lb-ft at 5,580; GSX-8R 72.75 hp at 8,120; V-Strom 800DE 72.2 hp at 8,500.
  The simulation's wheel power at peak is about 74.5 hp. Power basis and curve
  peak agree.
- **Gearing.** GSX-8S and GSX-8R carry the owner's-manual drive train (primary
  1.675, final 47/17). The V-Strom 800DE did not: it carried a gear set that
  matches no Suzuki document (2.785 ... 0.954), the 2.05 band primary and
  15/42. Suzuki Japan's specification page (8BL-EM1BA) prints primary 1.675,
  final 2.941 and the GSX-8 gear set (3.071 ... 1.107); motor-fan.jp and
  Young Machine print the same. Now in `sourced_gearing.py`. Its inSella error
  goes from +0.222 to +0.182 s.
- **Rev limit.** Not a lever: the GSX-8S at a 9,350, 9,800 or 10,500 rpm
  limit runs the same 400 m.
- **Where the time goes.** Splitting each inSella test into 0-100 km/h, 100
  km/h to 400 m and 400 to 1000 m, with the test's own Dynojet power as the
  bike's power:

| Bike | Error 0-100 km/h | Error 100 km/h-400 m | Error 400-1000 m |
|---|---|---|---|
| GSX-8R 2025 | +0.57 | -0.29 | -0.60 |
| GSX-8S 2023 | +0.42 | +0.02 | -0.01 |
| V-Strom 800DE 2023 | +0.22 | -0.10 | -0.58 |
| Daytona 660 2024 | +0.29 | -0.22 | -0.80 |
| Trident 660 2021 | +0.32 | -0.21 | -0.38 |
| inSella bikes under 4.5 s to 100 (28) | +0.18, sd 0.26 | -0.15, sd 0.12 | |

  The engine-bound phase (100 km/h to 400 m) is normal for both platforms.
  The shared miss is in the first 100 km/h, where the simulation is
  wheelie-bound and runs nearly the same launch for every bike of this power
  to weight. Both engines sit 0.1 to 0.4 s above inSella's own launch mean.
  Nothing in the engine data explains it and the lane rules exclude a launch
  term, so it stays a lead (section 7).
- **GSX-8S drag.** Its 400-1000 m segment is about 0.6 s slower than its
  siblings' (-0.01 against -0.58 and -0.60). The catalog gives it the naked
  default drag area (0.413 m^2). The top-end lane showed the inSella segment
  is a poor guide to drag area, so this is recorded and not acted on.

## 4. Triumph 660 triple: the Daytona carried another engine

The Daytona 660 row carried 659 cc, 88 x 59.4 mm, 12.5:1, 94 hp at 10,250
rpm, peak torque at 7,100 rpm and a 1,380 mm wheelbase. The Trident 660's row
matches Triumph's page (81 PS at 10,250, 64 Nm at 6,250, 189 kg, 1,401 mm), so
the two bikes did not even group together. Triumph's Daytona 660 pages
(triumphmotorcycles.com and .co.uk, read twice) give 660 cc, 74.04 x 51.1 mm,
12.05:1, 95 PS (93.7 hp) at 11,250 rpm, 69 Nm at 8,250 rpm, and a 1,425.6 mm
wheelbase. Cycle World's dyno of the 2025 bike: 85.1 hp at 11,330 rpm and 44.7
lb-ft at 8,360, which puts the wheel-power peak where the new curve puts it.

The fix moves the Daytona's inSella 400 m error from +0.460 to +0.397 s and
its 1000 m from +0.30 to -0.10: the old curve peaked 1,000 rpm early, and
the redline derived from it sat 1,140 rpm lower. The two bikes now group, at +0.43 s net, with the same launch
pattern as the 776 twin (section 3 table). Guard:
`tests/test_daytona660_engine.py`.

## 5. Other platforms checked

- **Yamaha CP3 890 (MT-09 2021+, XSR900, Tracer 9 GT).** All three run quick,
  trap +2.7 %. The Tracer 9 GT carried the 847 cc MT-09's gearbox (2.846 ...
  1.178) and a 1.634 primary. Yamaha Motor Japan's 2021 press release (type
  8BL-RN70J, N718E) prints 1.680 (79/47), 2.812 (45/16) and 2.571 ... 1.037,
  the same as the catalog's sourced MT-09 2021. Now sourced. Its MotoStatz
  error goes from -0.304 to -0.358 s: the test trapped 190 km/h, the simulation
  202, so the bike's remaining miss is drag or test-bike trim (the GT is sold
  with side cases), not gearing. The MT-09 Y-AMT's gearing is still the band
  primary (1.861): Yamaha's spec page renders by script and no copy was found.
- **Suzuki 81 x 63 mm twin.** The SV650 2016 carried the 1999 SV650's gears
  (2.562 ... 0.827) and a 1.901 primary. Suzuki's SV650 M0 product
  information (primary 2.088, 71/34; final 3.066, 46/15) and the Japanese
  SV650 ABS sheet (gears 2.461 ... 0.851) agree; the SV650X already carried
  that gearbox. Now sourced. Its MotoStatz error goes from +0.340 to +0.372 s
  with the trap 12 km/h under the test's 185: the miss is top-end (power or
  the test), not gearing.
- **Benelli 502 twin.** Both bikes run 0.6-0.8 s quick. inSella measured 40.3
  to 40.8 hp at the wheel against a 47 hp claim, which a measured-power row
  would carry into the test. The gearing is the band primary and the catalog's
  ratios, and Benelli's owner's manuals print no ratios: a documented gap.
- **Royal Enfield 411.** Both bikes run quick. Gearing is sourced. The phase
  split puts inSella's miss before 100 km/h (Himalayan 411: 1.5 s quick to
  100 km/h against inSella's 11.8 s, 0.7 s slow after it), so it is the
  launch phase, not the engine. Otomotif's Racelogic test (PR 243) is the
  third test, and the bike stays quick on it.
- **Yamaha CP2.** Five of six bikes slow, Tenere 700 +0.56 and R7 +0.36 the
  largest. The CP2 bikes' redline comes from the class factor (peak-power rpm
  x 1.32); a sourced rev limit would be the first check.

The band median for 4-stroke twins up to 800 cc stays 2.05 with the three new
gearboxes; the 4-stroke fallback moves from 1.85 to 1.849 (no catalog bike
uses it).

## 6. Effect

Headline 0.2269 s over 284 runs on main, now 0.2268 over the same 284.

| Class | Before | After |
|---|---|---|
| litre-sport-600-1000 (Daytona 660) | 0.1733 | 0.1725 |
| adventure (V-Strom 800DE) | 0.2553 | 0.2522 |
| sport-twin-600-1300 (SV650) | 0.1728 | 0.1735 |
| touring (Tracer 9 GT) | 0.2205 | 0.2319 |

Touring moves past the 0.01 s tolerance on one bike's real gearing, recorded
with ALLOW_REGRESSION. Report `reports/acc_final_2026_12_15_platforms.json`.

## 7. Leads

- **Launch on the 776 twin and 660 triple.** Both engines lose 0.2-0.6 s to
  inSella before 100 km/h and none after it. A launch change is outside this
  lane's rules; a second source's 0-60 mph or 60 ft for these bikes (Cycle
  World's GSX-8S and Trident tests) would show whether it is inSella's launch
  or the bikes'. Otomotif times the four bikes it shares with inSella 0.0 to
  0.46 s quicker (PR 243), which points at inSella.
- **Benelli 502 twin.** A measured-power condition from inSella's own dyno,
  and any document with the gear ratios.
- **CP2 rev limit**, from a service manual or a published dyno run.
- **Tracer 9 GT drag or trim**: MotoStatz's test bike setup (cases fitted or
  not).
- **SV650 2016 top end**: a second measured test or a published dyno run.
- **MT-09 Y-AMT gearing.**
