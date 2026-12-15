# Sport Rider tests for entry, mid-twin, adventure, big-road and touring bikes (December 2026)

15 December 2026. Follows the inSella batch (`reports/insella_tests_2026_12.md`)
and sits on top of the sourced rev limits of PR 217 (`reports/rev_limits_2026_12.md`).
Rows in `scripts/validation_sweep.py` (13 `SECOND_TESTS`, 1 `BENCHMARKS` row),
conditions in `scripts/benchmark_conditions.json`, guard
`tests/test_sport_rider_second_tests.py`. Sweep report
`reports/acc_final_2026_12_15_sport_rider.json`.

## Source

Sport Rider's two archive tables (quarter mile, and dyno and scale weight for
every bike the magazine tested from 1996 to 2017) were transcribed twice,
independently, on 8 December 2026 into `scripts/sport_rider_tables.json`, and the
two transcriptions agree in every numeric cell. The 52 rows a benchmark already
cited were bound then. This batch takes every remaining row whose bike the
catalog carries in the tested model year, for the classes this lane works on
(entry, mid twins, adventure) and the big-road and touring bikes. No figure was
typed by hand: the rows are built from the table cells, and the guard test
checks each one against the cell it came from.

Each test is simulated the way the earlier Sport Rider rows are:

- **Venue**: issues to 2010 at the Honda Proving Center (2,000 ft, printed
  corrected to sea level with the NHRA factors), issues from 2011 at Fontana or
  Buttonwillow (printed as run). The profiles are the existing ones in
  `benchmark_conditions.json`.
- **Test bike**: the full-tank scale weight and peak rear-wheel power of the
  dyno-table row for the same bike and issue. Every row in this batch has both
  (full-minus-empty fuel between 8 and 18 kg, horsepower and torque cells not
  swapped).
- **Timing**: strip beam, 1 ft rollout, quarter mile.

## Rows

| Bike (catalog) | Sport Rider row | Issue | ET @ trap | How it is used |
|---|---|---|---|---|
| Hyosung GT250R 2008-16 | GT250R ('13) | 4/13 | 16.28 @ 79.1 mph | new BENCHMARKS row: no row before |
| Honda CBR 250R 2011-19 | CBR250R ('13) | 4/13 | 15.84 @ 79.2 | second test |
| Kawasaki Ninja 300 2013-24 | Ninja 300 | 4/13 | 14.01 @ 91.5 | second test |
| Kawasaki Ninja 300 2013-24 | Ninja 300 ('13) | 8/13 | 14.23 @ 89.9 | second test |
| Kawasaki Ninja 300 2013-24 | Ninja 300 ('15) | 9/15 | 14.91 @ 89.77 | second test |
| Yamaha YZF-R3 2015-22 | YZF-R3 ('15) | 9/15 | 14.49 @ 91.07 | second test |
| BMW R1200GS 2013-18 | R 1200 GS ('14) | 10/14 | 11.33 @ 122.9 | second test (bound row is an aggregator listing) |
| Suzuki B-King 2008-12 | B-King ('08) | 3/08 | 9.84 @ 140.4 | second test |
| Kawasaki ZX-12R 2000-06 | ZX-12R ('01) | 10/02 | 9.95 @ 144.4 | second test |
| Kawasaki ZX-12R 2000-06 | ZX-12R ('05) | 10/05 | 10.17 @ 141.1 | second test |
| Honda CBR1100XX 1997-98 | CBR1100XX ('97) | 2/97 | 10.43 @ 132.6 | second test |
| BMW K1300S 2008-16 | K1300S ('09) | 9/09 | 10.46 @ 137.6 | second test |
| Kawasaki ZZR1400 2006-11 | ZX-14R ('06) | 8/06 | 9.689 @ 145.9 | second test (the 2006 bike is the ZX-14; the table prints "R") |
| Kawasaki ZZR1400 2006-11 | ZX-14 ('08) | 4/08 | 9.73 @ 146.6 | second test |

Two cells need a word. The 4/13 Ninja 300 performance row prints no model
year; the dyno table prints the same issue's bike as ('13). The GT250R's issue
cell reads 41377, a spreadsheet date serial (13 April 2013); the dyno table
prints that bike's issue as 4/13.

Second tests leave the binding (and the holds and benchmark review keyed on it)
unchanged; `phys_weighted_sweep.tests_for` adds them to the bike's measured
tests. The seventh field names the issue (`"sport rider 4/13"`), so two tests of
one model year stay apart.

**Left out:** CBR1100XX ('99), RC 390 ('15), CBR500R ('13), Ninja 650 ('12,
'14), FZ-07 ('15), FZ-09 ('14, '15), SV650S ('04), DL650 V-Strom ('08) and
Versys ('08): the catalog entry of that model starts after the tested year.
CBR650F ('14): a faired bike the catalog does not carry (its CB650F is the
naked one). The 2015 lightweight comparisons by Cycle World and Motorcyclist
print their figures only in the magazine pages, which this workspace cannot
read, so no stated weather was found for the 9/15 session.

## Result

No sim changed. Headline 0.2188 s over 252 bikes (main after PR 217) →
**0.2179 s over 253** (bias −0.0043 → −0.0051 s). Recorded with `ALLOW_REGRESSION` because two
classes got more measured tests and a larger error.

| Class | Error before | Error after | Bias after | Floor | Gap |
|---|---|---|---|---|---|
| Adventure 700+ | 0.294 | **0.264** | −0.158 | 0.157 (new) | +0.12 |
| Entry 200-300 | 0.237 (14) | **0.224** (15) | +0.060 | 0.138 | +0.06 |
| Big-bore road 1100+ | 0.195 | **0.194** | +0.104 | 0.124 | +0.07 |
| Mid twins 300-500 | 0.267 | 0.282 | −0.086 | 0.134 | +0.14 |
| Touring | 0.217 | 0.237 | +0.073 | 0.136 | +0.10 |

Adventure now has a noise floor: with the R 1200 GS measured, 81 % of the
class's weight is on measured tests (the floor needs 75 %).

Per test (sim minus Sport Rider, s; trap difference, km/h):

| Bike | Sport Rider test | Sim − test | Trap | Bike's score before → after |
|---|---|---|---|---|
| GT250R | 4/13 | −0.01 | +1.3 | new, −0.01 |
| CBR 250R | 4/13 | +0.36 | +1.1 | −0.08 → +0.14 |
| Ninja 300 | 4/13, 8/13, 9/15 | +0.46, +0.24, −0.34 | −1.4, +1.2, +0.4 | +0.07 → +0.11 |
| YZF-R3 | 9/15 | −0.35 | +2.3 | −0.18 → −0.26 |
| R 1200 GS | 10/14 | +0.11 | −9.1 | +0.44 → +0.11 |
| B-King | 3/08 | +0.35 | −6.8 | +0.29 → +0.32 |
| ZX-12R | 10/02, 10/05 | +0.13, −0.13 | −5.6, +1.0 | +0.18 → +0.10 |
| CBR1100XX | 2/97 | −0.05 | +4.7 | +0.23 → +0.07 |
| K1300S | 9/09 | −0.29 | −4.8 | +0.01 → −0.14 |
| ZZR1400 | 8/06, 4/08 | +0.24, +0.28 | −1.9, −5.6 | +0.11 → +0.19 |

## Pass noise

The tracker's pass noise (the spread between one bike's measured tests) went
from 0.165 s over 23 pairs to **0.196 s over 46 pairs**, so every class floor
rose by 0.01 to 0.03 s and every gap shrank by the same amount without any
change to the simulation. The new pairs are mostly one magazine testing the same
model in different sessions: Sport Rider's three Ninja 300 tests span 0.9 s
(14.01 to 14.91 s) with the same dyno power within 1 hp, and the ZX-12R's five
tests give 10 pairs. Pooling per bike instead of per pair gives 0.185 s over 25
bikes (figures before PR 217's rev limits), so the pair count is not what
moves it. The number is an upper bound by
design (it also holds condition differences the sim models imperfectly).

## Leads

- **B-King**: both measured tests 0.29-0.35 s slow, and Sport Rider's trap is
  6.8 km/h above the sim at the test bike's own weight and power. Top end, as
  the big-bike lane found (its rev limit is held: the limiter is gear
  dependent).
- **ZX-14 (ZZR1400)**: Sport Rider's two tests are 0.24-0.28 s quicker than the
  sim with the trap 2-6 km/h above it, while Motorcyclist's is within 0.10 s.
  Another top-end case for the big-bike lane.
- **R 1200 GS**: within 0.11 s on time, but the trap is 9.1 km/h under Sport
  Rider's. Adventure bikes ran quick on time and slow on the 400-1000 m segment
  in the inSella batch too: the drag or high-rpm power of upright bikes is the
  common thread.
- **Small bikes in Sport Rider's 2013 tests** (CBR250R, Ninja 300) run 0.24 to
  0.46 s slower in the sim than Sport Rider printed, with the trap matched
  within 1.4 km/h; its 2015 comparison runs the other way (Ninja 300 and R3
  0.34-0.35 s quick). Session-to-session spread in one magazine, not a class
  pattern.

## Next

Sport Rider rows for sport bikes not scored yet (S 1000 RR 2015-18, YZF-R1M,
1098, GSX-R600 and GSX-R750 2011+, 996) and second tests for the 600-1000 and
195 hp+ classes, as a separate batch.
