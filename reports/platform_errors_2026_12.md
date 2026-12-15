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
- **CP2 rev limit**, from a service manual or a published dyno run. Section 9:
  a real limiter below the derived one would slow the simulation further, so
  it cannot close this slow miss.
- **Tracer 9 GT drag or trim**: done in section 9 (touring drag default).
- **SV650 2016 top end**: a second measured test or a published dyno run.
- **MT-09 Y-AMT gearing.**

## 8. Copied figures, caught by rule

Four bikes in this pass carried another model's engine or gearbox (sections 4
and 5). That is a class of intake defect, so `intake_review.review_spec` now
checks every catalog bike for it:

- `gear-set-of-another-engine`: an undocumented gear set equal to the
  documented (sourced) set of a bike on a different engine, when no
  documented bike of the same engine has it.
- `gear-set-shared-across-engines`: an undocumented gear set that an
  undocumented bike of a different engine also carries.
- `primary-of-another-engine`: an undocumented primary equal to another
  engine's. Round primaries (multiples of 0.05) are placeholders and ignored.
- `power-figures-of-another-engine`: rated power and torque, both with their
  rpm, identical to a different engine's.

"Same engine" means the same cylinder count and stroke type, and bore and
stroke within 0.6 mm (any maker, so KTM, Husqvarna and CFMoto engines group
together); without bore and stroke, the same maker and displacement within
15 cc. A bike with sourced gearing is not checked, because the simulation runs
it on its documents. Makers do share gearboxes between engines, so each
finding is a question for the documents, not a verdict. All findings are
flags (the bike is imported); `scripts/check_intake_review.py` pins them in
`tests/data/intake_review_baseline.json`, so a new copy fails CI.

The first run added 72 findings. Most of the power-figure findings were a
wrong bore and stroke that split one engine in two, and documents settled
them (each figure read twice):

| Bike | Was | Now | Sources |
|---|---|---|---|
| GSX-S1000 2021, GSX-S1000GX | 76.0 x 55.1 (GSX-R1000 L7) | 73.4 x 59.0 | suzukicycles.com 2025 spec pages and GX brochure; globalsuzuki.com |
| Ninja 400 | 71.0 x 80.0 | 70.0 x 51.8 | kawasaki.co.th; Kawasaki 2021 spec sheet |
| Speed 400 | 90.0 x 62.0, 40 hp | 89.0 x 64.0, 39.5 hp | Triumph UK and AU: "40 PS / 39.5 bhp" |
| Scrambler 400 X | 40 hp | 39.5 hp | Triumph UK and AU |
| YZF-R9 | stroke 58.6 | 62.1 | yamahamotorsports.com 2025 specs; Young Machine |
| Trident 800 | stroke 61.9 (the torque in lb-ft) | 55.7 | Triumph's Trident 800 page; Bennetts |
| 890 SMT, Norden 901 Expedition | 90.0 x 70.0, 88.0 x 91.3 | 90.7 x 68.8 | motorcycle.com 2027 SMT 890 spec; Husqvarna NZ |

The Speed 400 and Scrambler 400 X power and the Tracer 9 GT drag (section 9)
are the only changes here that move simulated times; bore and stroke only
group engines.

58 findings remain on 58 bikes, listed below. The GSX-R125 and Yamaha 125s
share 11 kW at 10,000 rpm and 11.5 Nm at 8,000 rpm by coincidence (both sit at
the A1 cap). The likeliest copies are the Raider R150 Fi carrying the gear
set of Kove's 450s and QJ's 800 (it is scored, +0.69 s), the 502C and TRK
502 carrying the 302's set, the Vitpilen 701 (a single) carrying the Norden
901's, and the RS 660 Extrema carrying a set that is not the documented RS
660's.

Undocumented set equal to a documented set of another engine:

- 2.846 / 2.125 / 1.631 / 1.3 / 1.09 / 0.964: CFMoto 700CL-X Sport (2022-2026)
- 2.785 / 2.052 / 1.714 / 1.5 / 1.347 / 1.208: Suzuki GSX-R 750 (2011-2024) (2011-2024); Suzuki GSX-R750 K5 (2005-2006)
- 2.929 / 2.056 / 1.619 / 1.333 / 1.154 / 1.037: CFMoto 450MT (2024-2026); Kawasaki Ninja ZX-25R (Indonesia) (2020-2026)
- 2.438 / 1.714 / 1.296 / 1.059 / 0.943 / 0.848: BMW R 1250 RT (2021-2024)

Undocumented set shared by bikes of different engines (one set, several engines):

- 2.917 / 1.938 / 1.5 / 1.227 / 1.053: Bajaj Avenger Cruise 220 (2015-2024); Bajaj Avenger Street 220 (2015-2024); Bajaj Pulsar 200 (2007-2012); Bajaj Pulsar F250 (2021-2024); Bajaj Pulsar N250 (2021-2024)
- 2.588 / 2.095 / 1.733 / 1.5 / 1.37 / 1.241: Suzuki GSX-R 1000 (2009-2011); Suzuki GSX-R1000R (2026) (2026); Suzuki GSX-S1000GX (2024-2026); Suzuki GSX-S950 (2022-2026) (2022-2026)
- 2.833 / 1.875 / 1.5 / 1.227 / 1.043 / 0.912: Mahindra Mojo XT300 (2015-2020); Yezdi Adventure (2022-2026); Yezdi Roadster (2022-2026); Yezdi Scrambler (2022-2026)
- 2.786 / 1.938 / 1.478 / 1.182 / 0.96 / 0.821: Benelli 302R (2017-2022); Benelli 502C (2020-2025); Benelli TNT 300 (2018-2022); Benelli TRK 502 (2017-2024)
- 2.75 / 2 / 1.667 / 1.444 / 1.304 / 1.208: Kove 450 Rally (2023-2026) (2023-2026); Kove 450RR (2023-2026) (2023-2026); QJ Motor SRK 800 RC (2023-2026) (2023-2026); Suzuki Raider R150 Fi (2017-2026) (2017-2026)
- 2.846 / 1.947 / 1.44 / 1.125 / 0.923: Benelli Imperiale 400 (2019-2024); Honda CB350RS (2021-2025); Honda H'ness CB350 (2020-2025)
- 2.6 / 1.947 / 1.619 / 1.4 / 1.25 / 1.148: CFMoto 1250TR-G (2021-2026) (2021-2026); Kove 800X (2023-2026) (2023-2026); Zontes 703F (2024-2026) (2024-2026)
- 3.269 / 2.066 / 1.481 / 1.174 / 0.978 / 0.826: Bajaj Dominar 250 (2020-2024); Bajaj Dominar 400 (2019-2024)
- 3.5 / 1.846 / 1.227 / 0.923 / 0.734: Bajaj Pulsar 220F (2007-2024); Yamaha FZ-X (2021-2024)
- 2.833 / 2.062 / 1.55 / 1.272 / 1.083 / 0.967: Benelli Leoncino 500 (2018-2026); QJ Motor SRK 400 (2022-2026)
- 2.833 / 1.875 / 1.429 / 1.16 / 0.963 / 0.84: Yamaha XSR155 (2019-2026); Yamaha YZF-R15 V2 (2011-2017)
- 2.833 / 1.937 / 1.5 / 1.227 / 1.043 / 0.912: Husqvarna Norden 901 (2022-2026); Husqvarna Vitpilen 701 (2018-2022)
- 2.461 / 1.555 / 1.19 / 0.961 / 0.821 / 0.74: Yamaha RD350 (1973-1975); Yamaha RD400 Daytona (1976-1979)
- 3.286 / 2.142 / 1.6 / 1.3 / 1.058: Bajaj Pulsar N150 (2022-2026); Bajaj Pulsar N160 (2023-2024)
- 2.769 / 1.778 / 1.318 / 1.04 / 0.875: Honda CB200X (2022-2026); Honda X-Blade 160 (2018-2024)
- 2.846 / 2.125 / 1.631 / 1.333 / 1.167 / 1.043: Aprilia RS 660 Extrema (2024-2025); Yamaha MT-07 SP (2021-2026)
- 2.6 / 1.882 / 1.562 / 1.333 / 1.192 / 1.095: QJ Motor SRK 921 (2025-2026) (2025-2026); Zontes GK350 (2022-2026) (2022-2026)

Primary:

- 3.273: KTM 160 Duke (2025-2026) (2025-2026)

Power and torque figures:

- 15 hp at 10000, 11.5 Nm at 8000: Suzuki GSX-R125 (2017-2026); Yamaha MT-125 (2020-2026); Yamaha XSR125 (2021-2026); Yamaha YZF-R125 (2019-2024)

## 9. The other flagged engines

Worked down the ranking (largest shared miss first), stopping each one when
documents confirmed the catalog.

- **Yamaha Tracer 9 GT drag.** The catalog gave it 0.60 x 0.52 = 0.312 m²
  ("full fairing"; it has a half fairing), below the naked MT-09's 0.421. It
  now has the touring default, 0.78 x 0.65 = 0.507 m², chosen without its
  test. MotoStatz's test (11.49 s at 190 km/h, top speed 214 km/h with or
  without the cases) asks for 0.507 m² from the trap and 0.55 m² from the top
  speed, and the MT-09 and XSR900, on the same engine data, trap within 3 to
  4 km/h of their tests at naked drag. Its error goes from -0.36 to -0.11 s,
  and the CP3 890 platform leaves the flagged list.
- **Benelli 502 twin.** Benelli's 2021 Leoncino 500 data sheet confirms the
  catalog: 35 kW (47.6 CV) at 8,500 rpm, 46 Nm at 6,000 rpm, 207 kg in
  running order, 69 x 66.8 mm. The 502C owner's manual gives 220 kg kerb
  (catalog 216 kg) and no ratios. The TRK 502 workshop manual's copies sit
  behind bot protection (manualshive, all-guidesbox) or a login (Scribd).
  The gearing stays a documented gap, now listed by the copy rule.
- **Harley-Davidson V-Rod.** H-D's 2003 VRSCA specification (Total
  Motorcycle reprint) confirms 115 hp at 8,250 rpm, 74 lb-ft at 7,000 rpm,
  279.4 kg in running order, 120/70-19 and 180/55-18 tyres, and the sourced
  gearing. The simulation is 0.6 s slow with its trap only 1.6 % low, so
  the time is lost before the trap. Its first gear is tall (10.97 overall,
  about 95 km/h at peak power), so the clutch slips for longer. That is the
  launch phase, not catalog data.
- **Yamaha CP2.** Yamaha's documents cover power, mass and gearing on the
  MT-07, R7 and Ténéré 700. The class-factor redline (peak-power rpm x 1.32)
  sits above the real limiter, which can only make the simulation quicker, so
  it cannot explain a slow miss. MT-07 and XSR700 are centred on three
  sources. The miss is on the Ténéré 700 (inSella, twice) and the R7
  (MotoStatz traps it at 187 km/h, 14 km/h over the MT-07's tests), so it
  belongs to those bikes or tests, not the engine.
- **Royal Enfield 411.** The claims were confirmed earlier. Its rev limit is
  derived (6,500 x 1.3 = 8,450 rpm), and no document for the LS410 limiter
  was found. A lower real limiter would slow the simulation, the direction
  both sources ask for: a lead.
- **Suzuki 645 twin.** The claims are confirmed, and the gearing was sourced
  in section 5. The SV650 MotoStatz trap (185 km/h) sits 12 km/h over the
  MT-07's and XSR700's tests at the same power.
- **Honda CBR1000RR 2008, Kawasaki ZX-14R 2012, Suzuki B-King and Hayabusa
  2008, Triumph Speed Triple 1050 2005.** Their Sport Rider and Cycle World
  rows run on the test bike's own measured wheel power and scale weight, so
  the catalog's claimed power does not enter, and their gearing is sourced.
  - CBR1000RR: three of its four tests are at Sport Rider's 2,000 ft venue
    (the trap-deficit pattern in `top_end_leads_2026_12.md`); the 2012
    Fontana test is +0.14 s.
  - Speed Triple: it traps 4 % fast on both tests, the measured-power row
    included. Triumph's 2005 sheet (Total Motorcycle and bikesales reprints)
    confirms the catalog's 130 PS at 9,100 rpm and 105 Nm at 5,100 rpm, and
    its 0.390 m² drag area sits at the median of the 202 nakeds' own values
    (0.384), so nothing in the catalog is contradicted.
  - Side finding on the CBR: Honda Australia's 2008 launch kit prints
    130.7 kW at 12,000 rpm and 113.8 Nm at 8,500 rpm. The catalog has 178 hp
    and 112 Nm at 9,500 rpm. The torque rpm is contradicted on two reads, but
    the power is not settled (the second read prints 133 kW). *Done
    (15 December):* the torque peak is at 8,500 rpm. The Nm and the power
    stay. The catalog simulation runs 0.03 s quicker (10.025 -> 9.995 s on
    the generic day). The scored rows hardly move (the Honda 76 x 55 mm
    platform +0.223 -> +0.221 s), because their tests run on the measured
    wheel power; the headline stays 0.2277 s over 286.
- **Kawasaki Z800, Yamaha R3, Yamaha 150 singles, Royal Enfield 650.**
  - Z800: its two tests disagree by 0.44 s (inSella -0.62, Otomotif -0.18).
  - R3: the gearing is sourced, and its two tests agree within 0.16 s.
  - MX King / Y15ZR: Otomotif's two tests differ by 0.7 s.
  - RE 650: both sources put it 0.2 to 0.3 s quick, and the gearing is
    sourced.

  None of these shows a catalog figure that documents contradict.

## 10. Power units, drag order and bore

The Speed 400's 40 PS was stored as 40 hp (section 8), and the Tracer 9 GT
had less drag area than the naked MT-09 on its engine (section 9). Both
kinds of error pass every range check and push in one direction, so each now
has a rule over the whole catalog and a CI guard. Measured on main after
PR 249 (0.2297 s over 286 runs).

### Power: PS or kW figures stored as hp

`scripts/check_power_units.py` reads the comments next to each catalog entry,
where the maker's figure is recorded. It flags an entry whose `peak_power_hp`
equals a PS or CV figure printed there, or a kW figure times 1.36 (PS) and
not times 1.341 (hp). Below about 8 kW the two cannot be told apart. A maker's
"hp" is often PS: BMW prints "100 kW (136 hp)" and Ducati "158.9 kW (216
hp)". `tests/test_power_units.py` fails on a new finding.

31 entries were flagged. 24 are converted to hp (kW x 1.341, or PS x
0.9863):

| Bike | Was | Now | Basis |
|---|---|---|---|
| Ducati Panigale V4 2025 | 216 | 213.1 | 158.9 kW |
| Kawasaki Ninja ZX-12R 2000-2006 | 178 | 175.7 | 131 kW (motorcyclespecs) |
| MV Agusta Dragster 800 RR | 140 | 138.1 | 103 kW (MV MY22 sheet) |
| Ducati Streetfighter V4 SP 2022 | 208 | 205.2 | 153 kW (Ducati) |
| MV Agusta Brutale 1000 RR Assen 2024 | 208 | 205.2 | 153.0 kW (MV MY24 sheet) |
| Kawasaki Ninja H2 SX 2018-2023 | 200 | 197.3 | 147.1 kW (mcnews.com.au) |
| BMW R 1250 RT 2021 | 136 | 134.1 | 100 kW (BMW UK) |
| Honda NT1100 2022 | 102 | 100.6 | 75 kW (Honda UK and EU press) |
| Aprilia RS 660 Extrema 2024 | 100 | 98.6 | 73.5 kW (Aprilia sheet) |
| Yamaha Tracer 7 2020 | 74 | 72.4 | 54.0 kW (CP2, as the MT-07 and R7 rows) |
| Royal Enfield Super Meteor 650 2023 | 47 | 46.4 | 34.6 kW (RE sheet, 47 PS) |
| Aprilia Tuono 457 | 47.6 | 46.9 | 35 kW (Piaggio) |
| BSA Gold Star 650 2022 | 45 | 44.25 | 33 kW (BSA) |
| Bajaj Pulsar NS160 2017 | 15.7 | 15.48 | 15.7 PS |
| Honda CB Hornet 160R 2016 | 15.06 | 14.85 | 15.06 PS |
| Bajaj Pulsar 150 2009 | 14.0 | 13.81 | 14 PS |
| Yamaha YZF-R125, XSR125, MT-125 | 15 | 14.75 | 11 kW (A1 cap) |
| Suzuki GSX-R125 2017 | 15 | 14.75 | 11 kW (A1 cap) |
| Husqvarna Svartpilen 125 2024 | 15 | 14.75 | 11 kW (A1 cap) |
| KTM RC 125 2017 | 14.5 | 14.35 | 10.7 kW (KTM EU) |
| Bajaj Freedom 125 2024 | 9.5 | 9.37 | 9.5 PS (Bajaj) |
| Yamaha Ténéré 700 World Raid | 72 | 72.4 | 72.4 hp (motorcycle.com) |

The Ténéré 700 World Raid went the other way: it is the hp figure, so the
correction is small and positive. Seven stay flagged in the script's `KNOWN`
list, because documents disagree on the figure or the market (GSX1400:
Europe 106 PS vs Suzuki Japan 100 PS; CL250: Japan 18 kW, not the stored
19.5 kW; MT-15 V1: 2019 launch 14.2 kW vs BS6 13.5 kW), or because no
maker's sheet was found (Apache RTR 180, Mavrick 440, Scram 450, Pulsar 125
Neon).

The rule sees only entries whose comments print the maker's figure. An
entry whose comment gives no PS or kW figure is not checked.

Scored tests that moved (simulated minus measured): Tuono 457 (inSella)
+0.18 -> +0.23 s, Super Meteor 650 (inSella) -0.31 -> -0.26, RS 660 Extrema
-0.19 -> -0.16, R 1250 RT -0.04 -> -0.01, Streetfighter V4 SP -0.17 ->
-0.16, Brutale 1000 RR (an unverified row) -0.04 -> -0.03, and the ZX-12R's
two Motorcyclist rows +0.02 s each. Rows that run on the test bike's measured
wheel power move 0.01-0.02 s the other way: the H2 SX's Cycle World 12/18 row
+0.12 -> +0.10, and the ZX-12R's Cycle World 6/00 and Sport Rider rows.

### Drag area against bodywork

`scripts/check_drag_order.py` checks the drag area the simulator uses
(`importer._build_aero_from_spec`) against three rules:

1. On one engine platform (`outlier_review.engine_signature`), a touring or
   adventure bike has no less drag area than a naked or faired sport
   sibling, and a naked bike no less than a faired sport sibling.
2. A touring, adventure or cruiser bike has no less drag area than the
   median faired sport bike (0.288 m²).
3. No bike with a rider has a Cd below 0.50, lower than a racer tucked
   behind a full fairing.

18 bikes were flagged. The 13 that have no measured test take their class
default, or the values of a sibling with the same bodywork:

| Bike | Was (m²) | Now (m²) | Basis |
|---|---|---|---|
| Triumph Tiger Sport 660 | 0.358 | 0.507 | touring default (Tracer 9 GT's trap matched it) |
| Triumph Tiger Sport 800 | 0.286 | 0.507 | touring default, as the Tiger Sport 660 |
| Suzuki GSX-S1000GX | 0.325 | 0.507 | touring default |
| Moto Guzzi V100 Mandello S | 0.253 | 0.507 | touring default; Cd 0.46 |
| Ducati Multistrada V2 S | 0.341 | 0.493 | adventure default |
| Triumph Scrambler 1200 XE | 0.360 | 0.493 | adventure default |
| KTM 250 Adventure | 0.360 | 0.476 | 390 Adventure's values |
| KTM 390 Adventure SW | 0.405 | 0.476 | 390 Adventure's values |
| KTM 890 Adventure R | 0.377 | 0.459 | 790 Adventure's values |
| KTM 990 Duke | 0.261 | 0.432 | naked default (below the 990 RC R) |
| Triumph Speed Twin 1200 RS | 0.310 | 0.418 | Speed Twin 1200's values |
| Jawa 42 Bobber | 0.260 | 0.522 | Perak's values (same engine, bobber body) |
| Triumph Speed Triple 1200 RR | 0.210 | 0.293 | sport default; Cd 0.42 |

The Speed Twin 1200's values are matched by both of its inSella tests
(-0.06 s, +0.04 s). The V100's entry cited an "MCN tunnel test" CdA of 0.32
m², which was not traced and did not match the stored pair. Its listed
220 km/h at 115 hp (motorradtest.de) implies about 0.5 m². A Cd of 0.42 is
the sub-500 cc faired-sport default that the importer dropped.

Five flagged bikes have a measured test, and they keep their value. Each is
listed with its reason in the script's `KNOWN`, so that a new violation
fails `tests/test_drag_order.py`:

- **Ninja H2 SX SE+**: Cycle World's trap is already 2.6 % above the
  simulated one, so more drag widens the gap. Boost is not modelled.
- **V-Strom 800DE** and **R 1300 GS**: the simulator is already 0.18 s and
  0.12 s slow of inSella's 0-400 m tests. Neither has a trap.
- **450MT**: inSella's 0-400 m test is matched at this value.
- **CB650F**: Otomotif's trap is 7.5 % below the simulated one. More drag
  would close the gap, but road-logger tests trap about that low on every
  bike (`reports/logger_splits_2026_12.md`).

No scored test moved.

The catalog prints no width or height, so frontal area cannot be checked
against the bike's dimensions.

Two full-fairing tourers pass the rules but sit low. The R 1250 RT is at
0.310 m², and its inSella 0-400 m test is matched (-0.01 s). The NT1100 is
at 0.330 m² and has no test. The touring class's own values have a median
of 0.38 m², level with the nakeds' median, while the touring default is
0.507 m². A trap or top speed at measured power for a full-fairing tourer
would settle it.

### Bore and stroke against displacement

The Duke 200 carried the 250 Duke's 72 x 61 mm. Its real 72 x 49 mm gives
the 199.5 cc that KTM prints (Wikipedia; KTM 2023 sheet). The Duke 250
carried 75 x 56 mm. Its real 72 x 61.1 mm (bikez; motorcyclespecs.co.za)
gives 248.8 cc. Stroke does not enter the simulation, but bore and stroke
define the engine platform for the copy rule and the outlier review. The
Duke 200 sat on the 250 Adventure's platform.

The validator only warns when bore x stroke x cylinders misses
`displacement_cc` by more than 5 %. 15 more entries miss by more than 2 %:

- ZX-6R 2009, on the 636's bore and stroke;
- ZX-6R 2024 (74 x 73.2 mm);
- RC 200 (the 250's);
- Himalayan 450 and Scram 450 (79 x 73 mm for 452 cc);
- Ninja 300 (65 x 70 mm);
- Xtreme 160R;
- Diavel V4 (the Panigale V4's 81 mm bore);
- Yezdi 250 Classic;
- Pulsar N160;
- Bear 650 (88 x 105.8 mm);
- SP 160;
- CBR900RR 1998;
- GSX-R 750 1985;
- Speed T4 (349 cc stored for a 398 cc engine);
- CB200X.

The MV Agusta Superveloce 1000 Serie Oro stores 3 cylinders for a
four-cylinder engine. Cylinder count and displacement do enter the
simulation. Section 11 fixes them.

### Effect

Headline 0.2297 s over 286 runs, now 0.2293 over the same 286 (bias -0.0176
-> -0.0170). The benchmark reviewer, re-run on the corrected catalog
(`check_benchmark_review.py --write`), no longer holds the Africa Twin
Adventure Sports owner timeslip (12.70 s at 166 km/h, weight 0.3). It sat at
-3.5 spreads, at the limit, and the corrected power of the reference bikes
moved it just inside. Scored, it is 0.84 s slower than the simulation, so the
recorded headline is 0.2301 s over 287 (bias -0.0180), and adventure 700+
goes 0.2522 -> 0.2658 over 16 (recorded with ALLOW_REGRESSION). The same
timeslip on the plain Africa Twin stays held at -3.9 spreads.

| Class | Before | After |
|---|---|---|
| litre-sport-195+ | 0.2128 | 0.2108 |
| mid-twin-500-700 | 0.4221 | 0.4158 |
| touring | 0.1783 | 0.1733 |
| sport-twin-600-1300 | 0.1813 | 0.1806 |
| big-road-1100+ | 0.1973 | 0.1976 |
| adventure (Africa Twin AS timeslip scored) | 0.2522 | 0.2658 |
| mid-twin-300-500 (Tuono 457) | 0.2879 | 0.2932 |

The Tuono 457 is the one bike that gets worse, by 0.05 s, on its maker's
35 kW. Report `reports/acc_final_2026_12_15_power_units.json`.

## 11. Bore, stroke and displacement

Bore squared, stroke, pi/4 and the cylinder count make the swept volume, so
the four figures check each other. `scripts/check_engine_geometry.py` flags an
entry whose swept volume misses `displacement_cc` by more than 1 %, and
`tests/test_engine_geometry.py` fails on any entry not in its `KNOWN` list.
Makers print bore and stroke to 0.1 mm and displacement to 1 cc, which allow
about 0.6 % on a 125 cc single: the Svartpilen 125 entry rounds KTM's
124.7 cc to 124. The validator only warns past 5 %, and a warning does not
stop an import.

### Fixed from documents

Each figure has two reads. Pulsar N160 and SP 160 have one read of bore and
stroke (BikeDekho), whose product matches the displacement that two other
sources print to 0.01 cc.

| Bike | Was | Now | Sources |
|---|---|---|---|
| Kawasaki Ninja ZX-6R 2009 | 68 x 43.8 mm (636 cc) | 67 x 42.5 mm, 599 cc | motorcyclespecs; bikez |
| Kawasaki ZX-6R 2024 | 74 x 73.2 mm (1,259 cc) | 67 x 45.1 mm, 636 cc | motorcyclespecs; Cycle News |
| KTM RC 200 | 72 x 61 mm (the 250's) | 72 x 49 mm | motorcyclespecs; BikeDekho |
| Royal Enfield Himalayan 450 | 79 x 73 mm; 40.0 hp @ 7,250, 40 Nm @ 5,550 | 84 x 81.5 mm; 39.5 hp (29.44 kW) @ 8,000, 40 Nm @ 5,500 | two RE technical sheets; motorcycle.com |
| Kawasaki Ninja 300 | 65 x 70 mm (465 cc) | 62 x 49 mm | Wikipedia; motorcycle.com |
| Ducati Diavel V4 | 81 x 53.5 mm; 168.0 hp | 83 x 53.5 mm; 165.7 hp (168 PS) | ducati.com (123.5 kW); motorcycle.com, bikez, Goodwood (168 PS) |
| Bajaj Pulsar N160 | 62 x 66 mm (199 cc) | 58 x 62.38 mm | BikeDekho; Bajaj and 91wheels print 164.82 cc |
| Royal Enfield Bear 650 | 88 x 105.8 mm (1,287 cc) | 78 x 67.8 mm | motorcyclespecs; BikeDekho |
| Honda SP 160 | 160 cc; 59.5 x 71.7 mm | 162.71 cc; 57.3 x 63.09 mm | 91wheels and BikeDekho (cc); BikeDekho |
| Honda CBR900RR 1998 | 70 x 57.8 mm (the 1992 engine) | 71 x 58 mm | Wikipedia; motorcyclespecs |
| Suzuki GSX-R 750 1985 | 71 x 59.6 mm (944 cc) | 70 x 48.7 mm | Wikipedia; bikez |
| Triumph Speed T4 | 349 cc, 90 x 62 mm, 28.6 hp, 31 Nm | 398.15 cc, 89 x 64 mm, 30.6 hp (22.8 kW) @ 7,000, 36 Nm @ 5,000 | triumphmotorcycles.in; BikeDekho |
| Honda CB200X | 57.3 x 63.8 mm (165 cc) | 61 x 63.1 mm | BikeDekho; bikez |
| MV Agusta Superveloce 1000 Serie Oro | 3 cylinders; 208.0 hp; 116 Nm @ 10,100 | 4 cylinders; 205.2 hp (153.0 kW); 116.5 Nm @ 11,000 | MV MY25 sheet; motorcyclespecs |
| Yezdi 250 Classic | 2 cylinders; 17 hp, 22 Nm | 1 cylinder; 13 hp, 20 Nm | CarToq; maxabout |

The Speed T4 entry's own header already said 398 cc, 31 PS and 36 Nm; only
the figures below it were another engine's. The Diavel V4 and Superveloce
power figures are the PS-as-hp error of section 10, which the power scan
missed because the comments did not print the maker's kW. The Yezdi Classic
is a two-stroke single with two exhaust pipes, which is likely where the
second cylinder came from; its rpm figures are kept, as maxabout prints two
different ones. Its one named part, Jolly Moto's JM-YEZDI-250 chambers, fitted
through an I2 rule and so lost the corrected bike; the rule now names I1, in
the seed and in the shipped database
(`scripts/patch_2026_12_15_engine_geometry.py`).

### Two drag areas the new platforms exposed

With their real bore and stroke, the Bear 650 joins the Royal Enfield 650
twins and the CB200X joins the Hornet 2.0. Both then broke the drag-order
rule of section 10, as adventure bodies with less drag area than a naked
sibling. Neither has a measured test. The Bear 650 takes the Interceptor
650's values (0.432 -> 0.456 m²; same engine and frame, no screen). The
CB200X takes the Hornet 2.0's Cd on its own frontal area (0.325 -> 0.400
m²).

### Still flagged

- **Hero Xtreme 160R**: 65 x 61.5 mm gives 204 cc for a 163 cc engine. Hero,
  autocarindia, BikeDekho and ultimatespecs print no bore or stroke.
- **Yezdi 250 Classic**: 58 x 65 mm is the 350 twin's; no source prints the
  250 single's.
- **Royal Enfield Scram 450**: not on sale. Royal Enfield's Scram 450 is
  announced for 2027 (Autocar India, Rushlane). The entry, with its 2024-2026
  band and its cited November 2024 press release and January 2025 MCN
  review, describes a bike that did not exist then. It should be removed
  like the six entries of 1 December, which is the owner's call already made
  for that case; it is left for its own change.
- **Eight entries 1-2 % off**: Speed Twin 900 (81 x 86 mm), Z 650 (68 x 88
  mm), Pulsar NS 200 and RS 200 (66 x 57.3 mm), Classic 350 Halcyon and Goan
  Classic 350 (78 x 72 mm), YZF-R15 V1 and V2 (57.3 x 58.7 mm). These are
  likely not the engines' figures, but no reads are in yet.

The scan cannot see a wrong pair whose product lands within 1 %. Entries
between 0.4 % and 1 % that look like that: SR400, Apache RTR 200 4V and RTR
160 4V, Pulsar P150 and 220F, Dominar 250, ZX-9R 1994, FZS 25, X-Blade 160
(60 x 57.8 mm for the 162.71 cc engine the SP 160 shares) and Passion XPro
110.

Leads outside geometry: the Pulsar N160 (Bajaj Sri Lanka 15.7 PS @ 8,750 and
14.65 Nm @ 6,750; the entry has 16.2 hp @ 8,000 and 14.8 Nm @ 6,500) and SP
160 (13.45 PS @ 7,500 and 14.58 Nm @ 5,500 at 91wheels; 14.5 hp @ 8,500 and
13.9 Nm @ 6,500 stored) power figures, and the Bear 650's (RE UK 34.9 kW @
7,150; 46.0 hp @ 7,250 stored), each with one read so far.

### Effect

Bore and stroke do not enter the simulation; they only decide engine
platforms. The copied-figures findings (`tests/data/intake_review_baseline.json`)
and the benchmark reviewer's holds do not change. Two scored bikes move:

- Himalayan 450: inSella's 0-400 m test, +0.359 -> +0.429 s. The maker's
  power peak at 8,000 rpm instead of 7,250 leaves less power in the
  midrange.
- Diavel V4: MCN's quarter mile, +0.293 -> +0.312 s.

Headline 0.2262 -> 0.2266 s over the same 288 runs (bias -0.0219 ->
-0.0215), measured on top of the Raider R150 and CBR250RR gearbox change
(PR 254). single-300-500 0.3561 -> 0.3600, cruiser-700-1300 0.2903 ->
0.2928. Both bikes were already slow in the simulation, and the corrected
figures make them slower; nothing was tuned to win it back.


## 12. Two entries with no bike behind them

The owner's rule of 1 December 2026 removes catalog entries that describe
no real motorcycle (`scripts/patch_2026_12_01_remove_phantoms.py`). The
platform pass found two more.

- **Yamaha MT-07 SP (2021-2026).** Yamaha's 2021 range has the MT-07 and
  the Tracer 7, XSR700 and YZF-R7 on its engine; the SP models are the
  MT-09 SP and MT-10 SP. moto-net wrote of "une hypothétique MT-07 SP" in
  December 2020, when Öhlins sold an aftermarket shock for the MT-07, and
  the kerb-weight pass found only the standard 2021 MT-07 page behind the
  entry. Its gear set was the RS 660 Extrema entry's, from another engine
  (section 8), with fourth to sixth gears unlike Yamaha's MT-07 document,
  and it was scored on a copy of Motorcycle Consumer News' MT-07 test.
- **Royal Enfield Scram 450 (2024-2026).** Not on sale: Autocar India,
  Rushlane and BikeDekho report it for an early-2027 launch, and the Scram
  on sale is the 440, which the catalog has. The November 2024 press release
  and January 2025 review the entry cited could not be traced. It had no
  bore and stroke a source prints (section 11) and an unsettled power unit
  (section 10).

Both entries carry tombstone comments in `known_bikes_extended.py`, and
`scripts/patch_2026_12_15_remove_phantoms.py` deletes their database rows
and everything that hangs off them (configs, dyno curves, provenance rows
and fitments), with the 12-01 patch's function. The two drop out of the
`KNOWN` lists of `check_power_units.py` and `check_engine_geometry.py`, and
the MT-07 SP's link to the MT-07 test leaves
`sweep_lib.SAME_PLATFORM_FALLBACKS`.

The copied-figures rule loses two findings with them
(`tests/data/intake_review_baseline.json`, 57 -> 55): the MT-07 SP's and
the RS 660 Extrema's shared gear set. The Extrema's set is still not the
documented RS 660 set and stays a lead (section 8); with no second entry
carrying it, the rule can no longer see it.

### Effect

The MT-07 SP's copied Motorcycle Consumer News row (12.13 s) simulated
about 0.1 s slow, closer than the class average: sport twins go from
0.1806 to 0.1823 s over 50 (was 51). With one reference row fewer
(177 -> 176), the benchmark reviewer's spreads move a little, and the
derived Tiger 900 GT Pro row (11.60 s at 202 km/h, weight 0.1) now sits
at +3.6 spreads on trap speed for its time, past the 3.5 cut, so it is held
(`scripts/benchmark_holds.json`): adventure 0.2505 -> 0.2522 s over 15.
All matches 0.2283 -> 0.2289 s over 286 (was 288; bias -0.0199 ->
-0.0204), measured on top of the Supra GTR 150 and Sonic 150R gearing
(PR 265). The Scram 450 had no test. The reference times are
bit-identical.
