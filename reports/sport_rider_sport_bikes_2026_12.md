# Sport Rider tests for sport bikes without a measured row (December 2026)

15 December 2026. Second batch from Sport Rider's archive table, after
`reports/sport_rider_second_tests_2026_12.md` (PR 218), on the same recipe.
Rows in `scripts/validation_sweep.py` (6 `BENCHMARKS` rows, 10 `SECOND_TESTS`),
conditions in `scripts/benchmark_conditions.json`, archive entries in
`scripts/sport_rider_archive.json`, guard `tests/test_sport_rider_second_tests.py`
(both batches). Sweep report `reports/acc_final_2026_12_15_sport_bikes.json`.

## Source and recipe

Every figure is a cell of `scripts/sport_rider_tables.json` (the whole archive,
transcribed twice and independently on 8 December 2026; the two reads agree in
every numeric cell). The rows are generated from the cells, not typed:

- ET as printed; trap = mph x 1.609344, rounded to 0.1 km/h.
- Label `Sport Rider M/YY, <printed> (Cycle World sportbike-performance-numbers, timing-strip)`
  (weight 1.0, strip beam, 1 ft rollout, quarter mile).
- Venue profile by issue: to 2010 the Honda Proving Center (2,000 ft, printed
  corrected to sea level), from 2011 Fontana or Buttonwillow (printed as run).
- Test bike: full-tank scale weight and peak rear-wheel power from the dyno
  table row of the same bike and issue, when the full-minus-empty fuel is 8 to
  18 kg. One row fails that check (ZX-14R 6/12: 562 lb wet, 547 lb tank empty,
  6.8 kg apart, less than its 22 L tank holds), so it carries only the power.

This batch covers sport bikes the catalog carries that had no measured row:
bikes with no row at all, bikes bound to an aggregate figure, and bikes whose
only measured test was a 0.7-weight road test.

## Rows

| Bike (catalog) | Sport Rider row | Issue | ET @ trap | How it is used |
|---|---|---|---|---|
| BMW S 1000 RR 2015-18 | S 1000 RR ('15) | 9/15 | 10.19 @ 151.46 mph | new BENCHMARKS row |
| Yamaha YZF-R1M 2015-23 | YZF-R1M ('15) | 1/16 | 10.45 @ 146.23 | new BENCHMARKS row |
| Ducati 1098 2007-08 | 1098 ('07) | 7/07 | 10.178 @ 139.92 | new BENCHMARKS row |
| Suzuki GSX-R 600 2011-24 | GSX-R600 ('11) | 8/11 | 10.63 @ 129.5 | new BENCHMARKS row |
| Suzuki GSX-R 600 2011-24 | GSX-R600 ('13) | 8/13 | 10.68 @ 130.7 | second test |
| Suzuki GSX-R 750 2011-24 | GSX-R750 ('11) | 9/11 | 10.40 @ 134.7 | new BENCHMARKS row |
| Suzuki GSX-R 750 2011-24 | GSX-R750 ('14) | 5/14 | 10.45 @ 132.7 | second test |
| Ducati 996 Biposto 1999-2001 | 996 ('99) | 4/99, 10/00 | 10.61 @ 130.15 | new BENCHMARKS row |
| Triumph Daytona 675 2013-17 | Daytona 675 ('13) | 7/13 | 10.32 @ 136.0 | second test (bound row is an aggregate) |
| Triumph Street Triple 675 2007-12 | Street Triple ('08) | 5/08 | 11.11 @ 121.3 | second test (bound row is an aggregate) |
| Suzuki Hayabusa 2008-12 | Hayabusa ('08) | 4/08 | 9.68 @ 148.3 | second test |
| Suzuki Hayabusa 2008-12 | GSX1300R Hayabusa ('09) | 9/09 | 9.96 @ 145.8 | second test |
| Suzuki Hayabusa 2008-12 | GSX1300R Hayabusa ('12) | 6/12 | 9.89 @ 141.7 | second test |
| Yamaha YZF-R1 2015-19 | YZF-R1 ('15) | 9/15 | 10.31 @ 148.12 | second test |
| Yamaha YZF-R1 2015-19 | YZF-R1 ('16) | 9/16 | 10.36 @ 147.0 | second test |
| Kawasaki ZX-14R 2012-23 | ZX-14R ('12) | 6/12 | 9.69 @ 148.7 | second test (power only) |

Cells that need a word: the 996's issue cell lists 4/99 and 10/00, and the dyno
table prints that bike's test as 4/99, which the label uses. The 7/13 Daytona
675 dyno row prints no model year (as the 4/13 Ninja 300 row did).

The Daytona 675 aggregate row (10.70 s) said Sport Rider's 10.32 s run had been
"set aside as a pro-rider outlier" (an October 2026 relabel). Every Sport Rider
row comes from the same testers, so that is no reason to drop one, and a
measured pass outranks an aggregate: the run is now a second test, the bike is
scored on it, and the aggregate's label no longer makes that claim.

**Left out:** 1098S ('07) and 1098R ('08, '09), and the Daytona 675R ('13):
variants the catalog does not carry (other suspension, and in the 1098R's case
another engine). Sport Rider's S 1000 RR tests of 2010-2014: no catalog entry
holds those model years. The remaining second tests for bikes that already
have a measured strip test (about 40 rows in the 600-1000 and sport-twin
classes) are the next batch.

## Result

No sim changed. Headline 0.2179 s over 253 bikes (main after PR 218) →
**0.2172 s over 259** (bias −0.0051 → −0.0031 s); within 0.20 s 138 → 141,
within 0.10 s 77 → 78. Stated-conditions tests 114 → 130. Recorded with
`ALLOW_REGRESSION`: the 600-1000 class gained measured tests the sim runs slow
on.

| Class | Error before | Error after | Bias after | Floor | Gap |
|---|---|---|---|---|---|
| 600-1000 sport (I4/triple) | 0.159 (75) | 0.163 (77) | +0.032 | 0.143 | +0.01 |
| Sport twins 600-1300 | 0.139 (40) | 0.139 (42) | +0.013 | 0.150 | −0.01 |
| Litre ≥195 hp | 0.204 (26) | **0.200** (28) | −0.069 | 0.145 | +0.06 |

The 195 hp class's bias moved past −0.05 s, so the validation page no longer
marks it closed (rule: |bias| ≤ 0.05 s and error ≤ 0.30 s).

Per test (sim minus Sport Rider, s; trap difference sim minus test, km/h):

| Bike | Test | Sim − test | Trap | Bike's score before → after |
|---|---|---|---|---|
| S 1000 RR 2015 | 9/15 | −0.18 | −4.5 | new, −0.18 |
| YZF-R1M | 1/16 | −0.32 | +0.6 | new, −0.32 |
| YZF-R1 2015 | 9/15, 9/16 (CW 7/15 +0.30) | −0.13, −0.17 | −5.3, −4.2 | +0.30 → −0.03 |
| Hayabusa 2008 | 4/08, 9/09, 6/12 (CW 3/08 +0.05) | +0.26, +0.04, +0.25 | −6.9, −5.5, −0.7 | +0.05 → +0.16 |
| ZX-14R 2012 | 6/12 (CW 3/12 +0.42) | +0.23 | −3.2 | +0.42 → +0.31 |
| 1098 | 7/07 | +0.06 | −1.9 | new, +0.06 |
| 996 Biposto | 4/99 | +0.22 | −1.7 | new, +0.22 |
| GSX-R 600 2011 | 8/11, 8/13 | +0.27, +0.19 | +0.1, −0.9 | new, +0.23 |
| GSX-R 750 2011 | 9/11, 5/14 | +0.23, +0.11 | −0.5, +5.2 | new, +0.17 |
| Daytona 675 2013 | 7/13 | +0.47 | −8.4 | +0.18 (aggregate) → +0.47 |
| Street Triple 675 | 5/08 | +0.02 | +3.1 | −0.04 (aggregate) → +0.02 |

## Pass noise

Pass noise 0.196 s over 46 pairs → **0.190 s over 58 pairs**: the new pairs
(GSX-R600 10.63/10.68, GSX-R750 10.40/10.45, the Hayabusa's and R1's) are
tighter than the average, so every class floor fell by about 0.005 s.

## Leads

- **Daytona 675 (2013)**: 0.47 s slow with the trap 8.4 km/h low at the test
  bike's own 115.4 hp and 190 kg. The catalog's drag area is 0.68 x 0.43 =
  0.29 m², against 0.24 m² for the GSX-R600 that matches its tests on trap.
  Sent to the top-end lane as a drag-area suspect.
- **Modern superbikes**: Sport Rider's 2015-2016 tests of the S 1000 RR, R1
  and R1M are 0.13-0.32 s slower than the sim, like Cycle World's 2019-2022
  tests (0.3-0.57 s). On the R1M the trap matches, so the time is lost early:
  launch and wheelie control of 200 hp bikes as tested, not top end.
- **Hayabusa Gen 2**: two of Sport Rider's three tests 0.25 s quicker than the
  sim with the trap 6-7 km/h above it; Cycle World's 3/08 test is within 0.05 s.
  Another top-end case, like the B-King (same engine family).

## Next

Second tests for bikes that already have one measured strip test (600-1000 and
sport twins: CBR1000RR '05/'07/'09/'10/'12, ZX-10R '05/'07/'09/'10/'12, YZF-R6
and R1 years, 848, 999, RSV Mille, RC51 and others), as a separate batch.
