# inSella 0-400 m tests, third batch: naked and retro twins, triples, adventure bikes (December 2026)

Follows `reports/insella_tests_2026_12.md` (the source, first-motion timing
scored on the sim's 400 m split, the first 16 tests),
`reports/insella_tests_batch2_2026_12.md` (25 more pages and the table
consistency check) and `reports/insella_method_2026_12.md` (inSella states no
venue, weather, rider or fuel, so no conditions are set on its rows, and the
headline is reported by source). This batch reads 28 inSella road-test pages
of catalog bikes that had no measured test, or only an estimate, an owner
timeslip or an aggregator figure.

## Reads and decisions

Every page was read twice, the second time blind by a separate reader given
only the URL and the bike (`scripts/insella_tests.json`, `first_read` and
`second_read`). Every measured cell agrees between the two reads. Tests to
2023 name a Corrsys-Datron DAS-1 optical sensor, tests from 2024 a
Leane / Suchy GPS logger.

| Decision | Rows | Bikes |
|---|---|---|
| Benchmark row | 18 | S 1000 XR 2020, R 1300 GS 2024 (Option 719 Tramuntana), Tuono 457, CB750 Hornet, CB1000R (Black Edition), Daytona 660, Trident 660, Speed Twin 1200 (2020), F 900 R, W800, Streetfighter V2, GSX-8R, GSX-8S, Z800, Bonneville T100 (Black), 675SR-R, 800NK (Advanced), MT-07 2025 |
| Second test | 1 | Speed Twin 1200 (2023, next to the 2020 test) |
| Excluded | 9 | below |

Trim rule used: a trim with the same engine, gearing and tyres as the catalog
bike is the catalog bike (Black Edition, Advanced, Option 719, Black); a test
bike carrying luggage or an extra-cost exhaust is not.

Five rows replace a weaker binding: the S 1000 XR's owner timeslip (weight
0.3), the R 1300 GS's and CB1000R's DERIVED estimates (0.1), the Trident 660's
MotoStatz figure (0.5) and the W800's FastestLaps figure for the W800 Cafe
(0.5). The other 13 bikes had no benchmark.

The 2025 MT-07 has a new frame, so its row is bound as "MT-07 (2025-2026)"
and the MT-07 SP (2021-2026) keeps its MCN 2018 fallback;
`tests/test_insella_tests.py` pins that.

Excluded:

- **S 1000 XR 2024.** The test bike carried the M pack (Akrapovič silencer,
  forged wheels) and its cases; the 2020 test is used.
- **V100 Mandello S, 2023 page.** Hard side cases fitted on the test bike.
  The 2024 page reprints the same test with cells changed and another logger
  named.
- **CB650R, 2020 page.** No model-year line; most likely a 2019-2020 bike,
  and the catalog entry covers 2021-2025.
- **Trident 660, 2022 page.** Reprints the 2021 table cell for cell.
- **F 900 XR 2022.** Optional cases fitted; sidebar weight 8 kg over the
  declared.
- **GSX-S1000 GT, 2022 and 2024 pages.** Cases fitted; the 2024 page is a
  reprint with one cell changed and another logger named.
- **GSX-S1000 2021.** Its top speed, 0-1000 m and braking equal the GT
  page's, and its 0-400 m (10.04 s) is 3.1 robust SDs quick of what its own
  0-100 km/h and 0-1000 m predict. Doubtful table, no row.

The Speed Twin 1200 2023 page prints the same two roll-on cells as the CB750
Hornet page; its times, top speed and braking are its own, and the roll-ons
are not used.

Every table in use passes the batch-2 consistency check (0-400 m against its
own 0-100 km/h and 0-1000 m, leave-one-out, 3.5 robust SDs).

## Result

| | Before | After |
|---|---|---|
| Headline (weighted mean abs ET error) | 0.2303 s, 271 bikes | 0.2336 s, 284 bikes |
| Bias | -0.0187 s | -0.0178 s |
| The same 271 bikes | 0.2303 s | 0.2286 s |
| inSella tests (by source) | 37, bias -0.162 s, 0.350 s | 56, bias -0.105 s, 0.320 s |
| Headline without inSella | 0.2110 s, 240 bikes | 0.2111 s, 235 bikes |
| Within 0.10 / 0.20 s | 83 / 146 | 86 / 152 |
| Pass noise (same-bike pairs) | 0.176 s, 130 pairs | 0.175 s, 131 pairs |

| Class | Before | After | Noise floor, gap |
|---|---|---|---|
| Sport twins 600-1300 | 0.141 s, 42 bikes, bias -0.004 | 0.173 s, 51 bikes, bias -0.011 | 0.134 s, gap +0.04 |
| 600-1000 fours and triples | 0.166 s, 77 bikes | 0.176 s, 80 bikes | 0.117 s, gap +0.06 |
| Mid twins 300-500 | 0.329 s, 11 bikes | 0.313 s, 12 bikes | 0.130 s, gap +0.18 |
| Adventure 700+ | 0.284 s, 15 bikes | 0.255 s, 15 bikes | 0.140 s, gap +0.11 |

The headline rose because 13 more bikes are scored against a measurement at
all; the bikes that moved to a better test improved, so the same 271 bikes
went from 0.2303 s to 0.2286 s. Recorded with `ALLOW_REGRESSION`. The sport
twins stay closed (bias within 0.05 s, error within 0.30 s) but are no longer
at their noise floor. Adventure improved: the S 1000 XR lands within 0.02 s
and the R 1300 GS 0.12 s slow, against an owner timeslip and an estimate
before.

Per bike, from first motion (sim minus test, s), with the sim's speed at
1000 m against the top speed inSella measured (km/h). Catalog conditions:
inSella states none.

| Bike | Test | 0-400 m | 0-100 km/h | 0-1000 m | 400-1000 m | Sim at 1000 m | Test top speed |
|---|---|---|---|---|---|---|---|
| Honda CB1000R 2021 | CB 1000 R Black Edition 2021 | +0.06 | +0.06 | -0.24 | -0.31 | 245 | 233 |
| Suzuki GSX-8S 2023 | GSX-8S 2023 | +0.58 | +0.51 | +0.71 | +0.13 | 201 | 212 |
| Suzuki GSX-8R 2024 | GSX-8R 2025 | +0.40 | +0.65 | -0.10 | -0.50 | 208 | 209 |
| Triumph Trident 660 2021 | Trident 660 2021 | +0.25 | +0.42 | +0.05 | -0.20 | 202 | 203 |
| Triumph Daytona 660 2024 | Daytona 660 2024 | +0.46 | +0.51 | +0.30 | -0.16 | 210 | blank |
| Kawasaki Z800 2013 | Z800 2013 | -0.62 | -0.44 | -1.23 | -0.60 | 221 | 211 |
| Kawasaki W800 2019 | W800 2020 | -0.28 | -0.46 | -0.80 | -0.53 | 168 | 171 |
| BMW F900R 2020 | F 900 R (2021 page) | -0.20 | -0.29 | -0.29 | -0.09 | 220 | 230 |
| BMW S1000XR 2020 | S 1000 XR 2020 | -0.02 | -0.02 | +0.00 | +0.02 | 252 | 251 |
| BMW R 1300 GS 2024 | R 1300 GS 2024 | +0.12 | +0.19 | -0.43 | -0.55 | 246 | 230 |
| Triumph Speed Twin 1200 2019 | Speed Twin 2020 | -0.06 | +0.11 | -0.51 | -0.45 | 217 | 211 |
| Triumph Speed Twin 1200 2019 | Speed Twin 1200 2023 | +0.04 | +0.11 | -0.41 | -0.45 | 217 | 210 |
| Honda CB750 Hornet 2023 | Hornet 750 2023 | +0.16 | +0.16 | -0.40 | -0.56 | 228 | 204 |
| Ducati Streetfighter V2 2022 | Streetfighter V2 2022 | +0.14 | +0.23 | -0.62 | -0.76 | 265 | 248 |
| Triumph Bonneville T100 2017 | T100 Black (2018 page) | -1.00 | -0.61 | -2.83 | -1.83 | 192 | 167 |
| CFMoto 800NK 2023 | 800NK Advanced 2024 | -0.10 | +0.32 | -1.01 | -0.91 | 219 | 205 |
| Aprilia Tuono 457 2025 | Tuono 457 2025 | +0.18 | +0.44 | -0.82 | -1.00 | 190 | 177 |
| CFMoto 675SR-R 2024 | 675SR-R 2025 | -0.15 | +0.27 | -1.45 | -1.30 | 244 | 209 |
| Yamaha MT-07 2025 | MT-07 2025 | +0.12 | +0.17 | -0.12 | -0.25 | 198 | 192 |

Over the 400-1000 m segment the sim is 0.54 s quick on average (17 of 19),
and on 13 of 18 tables the sim's speed at 1000 m is above inSella's top
speed, as in the first two batches. The top-end lane showed that this is one
drag offset in inSella's own long-distance figures, which other sources'
trap speeds on the same bikes do not share
(`reports/top_end_leads_2026_12.md`), so these columns are not used for drag.
The 0-100 km/h error follows the 0-400 m error closely here (r 0.89).

## Leads

- **Suzuki's 776 cc twin.** The GSX-8S and GSX-8R, one engine, run 0.58 and
  0.40 s slow, already 0.5 to 0.65 s slow to 100 km/h: a lead for that
  engine's catalog torque curve or gearing, not for the class.
- **Triumph's 660 triple.** The Daytona 660 and Trident 660 run 0.46 and
  0.25 s slow, both already slow to 100 km/h. Same pattern, same engine.
- **Bonneville T100.** 1.0 s quick at 400 m and 2.8 s quick at 1000 m, with
  the sim 25 km/h above inSella's top speed: like the batch-2 SR400 and
  Rebel 500 and the V85 TT, a slow upright retro bike in inSella's hands.
  Its catalog power and gearing deserve a check before anything else.
- **Z800 and CFMoto 675SR-R** run quick (0.62 and 0.15 s at 400 m); the
  675SR-R's sim reaches 244 km/h at 1000 m against a 209 km/h top speed.

## Files

- `scripts/validation_sweep.py`: 18 BENCHMARKS rows and 1 SECOND_TESTS row,
  each with the page's figure and URL in a comment.
- `scripts/insella_tests.json`: both reads, the decision and its reason for
  all 28 pages.
- `tests/test_insella_tests.py`, `tests/test_epoch2_data_timing.py`: the new
  rows are pinned as onboard-logger, first-motion rows; the MT-07 SP is not
  scored on the 2025 MT-07 test.
- `scripts/benchmark_holds.json`: the CB750 Hornet and Daytona 660 holds are
  released, because a measured row now binds those bikes.
- `reports/acc_final_2026_12_15_insella_batch3.json`, `reports/accuracy/`.
