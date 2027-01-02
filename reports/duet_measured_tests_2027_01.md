# Duet's January 2027 measured tests

2 January 2027. Duet returned its January results in
`duet-pack/results-2027-01/` (project files). This pass applies the measured
tests: the round-1 batch's `results_A_tests.csv` and round 2's
`results_2-1.csv` (second tests for bikes missed by 0.2 s or more),
`results_2-2.csv` (tests for scored bikes with no measured test),
`results_2-3.csv` (Motorcycle Consumer News's Performance Index),
`results_2-4.csv` (fresh reads of twelve page scans) and `results_2-5a.csv`
(first tests for unscored bikes). The gearing and power results (B, 2-6a,
2-7a) are applied separately.

Data: `scripts/duet_measured_tests_2027_01.json` lists all 368 tests with
Duet's two reads, the rule applied and what was done. Guard:
`tests/test_duet_measured_tests_2027_01.py`.

## Result

| | Before | After |
|---|---|---|
| Headline (weighted mean abs error) | 0.2311 s over 300 bikes | **0.2229 s over 309 bikes** |
| Bias | −0.060 s | −0.072 s |
| Within 0.10 s / 0.20 s | 86 / 163 | 93 / 172 |
| Rows simulated under stated conditions | 201 | 287 |

No simulated time moved: the pinned reference times are bit-identical
(10.0798 / 10.1155 / 10.0834 s). Every change comes from the tests a bike is
scored against.

- **95 tests scored**: 10 first tests (BENCHMARKS) and 85 second tests.
  48 of them are Performance Index tests.
- **9 held rows corrected**: 7 re-cited, 1 relabelled as an estimate,
  1 removed.
- **11 already scored**, **28 the same test printed twice**, **225 not
  scored** (each with its reason in the data file).
- **Conditions**: 85 new condition rows and 3 updated rows
  (`scripts/benchmark_conditions.json`). They carry the test bike's weight,
  rear-wheel or dyno power, printed weather and the tester's weight.

## Publication rules

The rules were set from each publication's method and from the README's skip
notes, before any sim error was looked at.

| Publication | Weight | Timing | Distance | Conditions |
|---|---|---|---|---|
| Motorcycle Consumer News, Performance Index (Stalker radar, corrected) | 1.0 | rollout (US magazine) | 1/4 mile | wet weight, rear-wheel hp |
| Cycle World | 0.7 | rollout; 1-ft figure where printed | 1/4 mile | measured wet or tank-full weight, dyno hp |
| Motorcyclist (US, web era, "corrected") | 0.7 | rollout | 1/4 mile | full-tank scale weight, rear-wheel hp |
| MCN (UK) 2024 group test (logger and rider not named) | 0.7 | undocumented | 1/4 mile | none |
| MOTO (Greece) | 0.7 | undocumented | 400 m | scale weight, dyno hp |
| Moto.it, Italian print without a named device, Young Machine | 0.7 | undocumented | 400 m | printed weather, weight, wheel power |
| Bike India | 0.7 | undocumented | 1/4 mile | none |
| Otomotif, GridOto (before 2022), OtoRider: Racelogic | 1.0 | first motion | 402 m | stated tester weight |
| BikeDekho / ZigWheels, VBox named on the page | 1.0 | first motion | 1/4 mile | none |
| Bennetts, Bruce Dunn datalogger runs only | 1.0 | first motion | 1/4 mile | none |
| inSella prova with a named logger | 1.0 | first motion | 400 m | none |
| MotoStatz (Dragy), generation or year stated | 1.0 | device default | 1/4 mile | none |

Not scored:

- Racebox tests (Autofun, and Otomotif or GridOto from 2022), as
  `scripts/racebox_tests.json` says.
- Tests marked OTHER VERSION or OUTSIDE THE ROW YEARS, unless the test is the
  right bike and year for another catalog row. Then it is scored on that row.
- MotoStatz pages that state no year.
- Rows marked DO NOT SCORE, misprints, listings and reposts.
- Runs made in the cold or the wet.
- The 2-2 MCN (UK) figures, which one reader read through a page fetch. The
  README asks for them to be read by eye first.

### Performance Index details

- **Row year.** The row year is the printed model year. Where none is
  printed, it is the test issue's year, moved up one year when the issue came
  out before the catalog row starts (Ninja 300 12/12 and Daytona 955i 12/01).
- **Two editions.** The 2007/08 and 2014/15 editions both print the older
  tests. 27 duplicates count once, and the row cites the 2014/15 URL.
- **Skipped or held back.** The FZ1 '09 line is not scored, because it repeats
  the '06 figures. The R1200GS '13 and Speed Triple '09 are held back, because
  their cells look copied.
- **Already held.** Four rows already carried a Performance Index time cited
  second-hand: the Scout 2015, K1300S 2008, V-Rod 2002 and B-King 2008. They
  now cite the Index with its printed speed and conditions. The Scout's row
  goes from weight 0.7 to 1.0.

## Rows corrected

| Row | Was | Now | Why |
|---|---|---|---|
| Ninja H2 2015 | "MCN 2015" 9.62 s @ 247 | Cycle World 11/15, 9.62 s @ 152.01 mph, 529 lb tank-full | 9.62 s is CW's figure (MCN's page prints 9.87 s) |
| VFR800F 2014 | MotoStatz 11.14 s (2016) | Cycle World 7/14, 11.37 s @ 117.40 mph, 531 lb | MotoStatz's page is the 2002-2013 "800 VTEC" |
| 990 RC R 2025 | Corner Speed "road test" 11.2 s | the same figure, labelled as an estimate (0.1) | the page says "~11.2 seconds ... (estimated)" |
| 390 Duke Gen 3 2024 | MotoStatz 13.30 s | removed | the page describes the 373 cc bike of 2013 |
| RGV250 Gamma 1991 | InMoto 12.6 s @ 167.8 | Motosprint 12"59 @ 167.818, with 16 °C, 1016 hPa, 46 %, 164.5 kg, 57.1 hp | the same test, printed with its conditions |
| Scout, K1300S, V-Rod, B-King | the Performance Index second-hand | the Index with speed and conditions | see above |

The December data file (`scripts/duet_measured_tests.json`) marks its RGV250
row `superseded_by` this change.

## inSella

- **Z650.** inSella's 2023 test (12.2 s) scores the catalog's "Z 650"
  (2017-2024) as a second test. `scripts/insella_tests.json` had excluded it
  on 15 December because "the catalog carries no Z650". That was wrong: the
  catalog spells it "Z 650". The 2017 table (13.3 s) stays unscored because
  Duet's January read covered only the 2023 table. The 2017 table is also
  1.1 s slower than the 2023 table and 0.9 s slower than Cycle World 5/17
  (see Leads).
- **Bear 650.** Duet marked it CLEAN, but it stays excluded. The page carries
  the 2019 Interceptor 650's table.
- **GK350.** The Zontes GK350 (2022) is a new benchmark. The page prints no
  roll-on, braking or measured weight, so those fields are null.

## Where the error moved

The change is data only, so a bike moves only when its tests change.

| Class | Before | After | What moved it |
|---|---|---|---|
| Sport twins | 0.166 | 0.141 | GSX-8R and YZF-R7 on Cycle World's 1-ft figures and MCN (0.37 and 0.35 s slow, now within 0.12 s); Z 650 0.42 s quick, now 0.03 s slow |
| 500-700 twins | 0.452 | 0.367 | Tuareg 660 (Moto.it), Leoncino 500 (GridOto), Tiger Sport 660 (new, 0.41 s quick) |
| Singles 300-500 | 0.401 | 0.364 | RC 390 and 390 Adventure second tests; G 310 R (0.27 s quick) and GK350 (0.89 s slow) new |
| 195 hp and up | 0.218 | 0.186 | Ninja H2 re-cited (0.39 s slow, now 0.08 s quick) |
| 600-1000 sport | 0.186 | 0.179 | 22 bikes gain Performance Index tests (most run slow of them); VFR800F 0.39 s slow, now 0.03 s quick |
| Commuter < 150 | 0.275 | 0.329 | OtoRider's 2020 Supra GTR 150 (19.2 s), 1.1 s slower than the sim |
| 300-500 twins | 0.276 | 0.318 | MOTO (Greece) CB500X 15.10 s and SRK 400 14.71 s (new): sim 1.10 and 0.61 s quick |
| 200-300 entry | 0.218 | 0.232 | OtoRider's Gixxer SF 250 (17.7 s at an 80 kg tester): 0.48 s quick, now 0.88 s |
| Small-cc I4 | 0.232 | 0.332 | MCN's ZX-4RR 12.94 s |
| Two-stroke | 0.212 (bias −0.152) | 0.211 (bias −0.086) | printed weather, weight and wheel power; NS400R 0.07 s quick, now 0.35 s slow |

**By source.** The Performance Index runs 0.10 s slower than the sim on
average (56 tests, 0.205 s). That matches the Sport Rider pattern on the
2000-2010 litre fours: they trap low at the test bike's own dyno power.

**Accuracy record.** The regression is recorded with `ALLOW_REGRESSION`. Four
small classes worsen, each because of new measured tests the sim is quick of.

## Leads

- MOTO (Greece): both rows run 0.6 to 1.1 s slower than the sim, and MOTO
  names no device. The nearest comparison is the CB500F, with the same engine
  as the CB500X: Cycle World's 14.30 s sits 0.8 s quicker over a longer
  distance. If a MOTO test of a bike that other sources also tested shows a
  gap like Dueruote's, the source should follow the Dueruote rule (recorded,
  not scored). This has not been done here, because the rule was set before
  the error was seen.
- inSella's 2017 Z650 table (13.3 s): re-read the page before scoring it.
- The M 1000 R "MCN dragstrip test" 9.80 s (held, weight 1.0): MCN's page was
  not found.
- The YZF-R7 MotoStatz 11.64 s looks doubtful against Cycle World's 12.12 s
  and MCN's 12.73 s.
- The Streetfighter V4, MT-09 and other Cycle World rows labelled
  "unverified" stay at 0.5 until they are read in print. The MT-09's
  10.95 s is not on Cycle World's MT-09 SP page, which prints 11.22 s.
- The MCN (UK) 2-2 figures need a read by eye: Panigale V4 10.09, ZX-6R 2024
  10.98 and CBR650R E-Clutch 11.82.
- Cycle World 3/16 prints the Vulcan S Cafe (13.40 s) and the Bolt C-Spec
  (13.87 s) in the same table as the Forty-Eight.
- Cycle's RD350 test (14.12 s) exists only as a web retype.
- The MT-07 row is the 2015 FZ-07 Performance Index test. Check the row's
  citation.
- The Performance Index editions of 2010, 2012 and 2013 were found but not
  read (Wayback Machine only).
- The GK350 runs 0.89 s slow and the NS400R 0.35 s slow at their printed
  wheel power. Check the catalog power curve and the drag of both.
- The Supra GTR 150 and Gixxer SF 250 OtoRider tests both run about 0.4 s
  slower than the sim's other tests of those bikes. See
  `reports/logger_splits_2026_12.md` (road loggers lose time past 100 m).
