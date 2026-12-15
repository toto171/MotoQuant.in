# Otomotif test rides of bigger bikes (December 2026)

Thread "Add measured tests for weak classes", 15 December 2026. This adds
second measured tests for single-test bikes that weigh most on the headline
error, and a first measured test for one unscored single.

## Source

Otomotif (Indonesia, otomotifnet.gridoto.com) prints a "Data Tes" block
with its full test rides. The block gives 0-60, 0-80 and 0-100 km/h, plus
0-100 m, 0-201 m and 0-402 m with the speed at each distance. Each article
names a Racelogic box. The corpus already scores Otomotif's 150-250 cc tests
from first motion (`sweep_lib.timing_convention`). The bigger bikes it sold
in Indonesia from 2013 on had not been searched before.

None of these articles states venue, weather or rider weight. Each names a
fuel (RON 92 to 95), which is not a sim input, so `benchmark_conditions`
gets no new entries.

Every figure was read twice. The second read was blind: a separate reader
got only the URLs. The two reads agree on every number used here.

## Rows added

| Bike (catalog) | Otomotif article | 0-201 m | 0-402 m | Use |
|---|---|---|---|---|
| Kawasaki Z800 2013-16 | 28 Aug 2013 | 7.7 s | 11.8 s (no speed) | second test |
| Honda CMX500 Rebel 2017-26 | 12 May 2017 | 9.3 s @ 122.3 | 14.8 s @ 142.7 km/h | second test |
| Royal Enfield Interceptor 650 2018-24 | 14 Dec 2020 | 9.4 s @ 122.6 | 14.7 s @ 144.7 km/h | second test |
| Royal Enfield Himalayan 411 2016-23 | 23 Oct 2020 (ABS update) | 11.0 s @ 100.4 | 17.7 s @ 121 km/h | second test |
| BMW G310GS 2017-26 | 1 Nov 2020 comparison | 10.2 s @ 113.6 | 16.3 s @ 125.7 km/h | first test |

The Himalayan table is reprinted unchanged in the 1 November comparison, so
it is one session. The G 310 GS table in that comparison is headed "Data Tes
BMW G 310 R", but the article, its title and its top speed (145.7 km/h by
Racelogic) are the G 310 GS's. The row follows the article.

The blind reader flagged the Z800's 201-402 m interval (4.1 s, about
176 km/h average) as implausible. The simulation's own interval for the
catalog Z800 is 4.07 s (7.55 s at 201 m, 11.62 s at 402 m, 193 km/h), and
the article reports about 200 km/h by 500 m. So the figures fit, and the row
is used.

## Left out

- **KTM 390 Adventure** (13 Oct 2020, reprinted 1 Nov 2020). The table prints
  0-402 m 11.7 s @ 143 km/h after 0-201 m 9.3 s @ 123.8 km/h. Covering
  201 m at those speeds takes about 5.4 s, so 11.7 s is a misprint. The
  likely 14.7 s is not used, because the figure is not guessed.
- **Royal Enfield Continental GT 650** (4 Jun 2021, 15.5 s @ 140.3 km/h).
  The tester writes that the clutch "terasa sedikit selip" (felt slightly
  slippy) and that this may have slowed the times. A faulty test bike is
  left out under the same rule as one with luggage or an aftermarket
  exhaust.
- **Kawasaki W800** (28 Nov 2016, 14.4 s @ 150.9 km/h). This is the
  2011-16 generation. The catalog carries only the 2019-on W800 (new frame,
  18-inch front wheel). The page names no timing device either.
- **Honda CMX500 Rebel page 1 and 2, BMW G 310 R (2017 first ride and 2021
  test ride), Pulsar 220F (2011), Apache RTR 160 4V (2018 first ride),
  GSX-S150 (2017)** print no instrumented figures. The Pulsar 135 LS (2010,
  19.5 s) is not in the catalog.

## Result

Full sweep on the native core, five chunks, then report.

| | before | after |
|---|---|---|
| Headline (weighted mean abs error) | 0.2287 s / 283 | **0.2269 s / 284** |
| Bias | -0.0120 s | -0.0111 s |
| Mid twins 300-500 | 0.313 s / 12 | 0.288 s / 12 |
| Singles 300-500 | 0.377 s / 20 | 0.371 s / 21 |
| 600-1000 sport | 0.176 s / 80 | 0.173 s / 80 |
| Sport twins 600-1300 | 0.1734 s | 0.1728 s |

No other class changed. The run was recorded without ALLOW_REGRESSION
(`reports/acc_final_2026_12_15_otomotif.json`). The benchmark review is
unchanged: 20 held, one engine-family outlier, and no new duplicate figure.

Per bike, simulation minus test (negative means the simulation is quick):

| Bike | inSella | Otomotif | Scored (mean) |
|---|---|---|---|
| Z800 | -0.62 | -0.18 | -0.40 |
| CMX500 Rebel | -0.89 | -0.43 | -0.66 |
| Interceptor 650 | -0.33 | -0.28 | -0.30 |
| Himalayan 411 | -0.68 | -0.21 | -0.45 |
| G 310 GS | - | -0.52 (trap 131.4 vs 125.7 km/h) | -0.52 |

## What it says

- On all four bikes both outlets timed, Otomotif's time is quicker than
  inSella's: by 0.40 s (Z800), 0.40 s (Rebel), 0.0 s (Interceptor) and
  0.40 s (Himalayan). inSella times 400 m rather than 402 m, which accounts
  for only about 0.01 s of that. This is more evidence that inSella's
  standing starts read slow on the bikes it alone scores (its bias is
  -0.105 s over 56 tests; reports/insella_method_2026_12.md). It is not a
  reason to offset its rows: four pairs is too few, and the Interceptor pair
  agrees exactly.
- The simulation still runs quick of both tests on all four bikes. Otomotif's
  splits follow the simulation's to within 0.25 s at 100 m and 201 m for
  the Himalayan, Interceptor and Z800 (sim 7.04/10.95, 5.97/9.16 and
  5.02/7.55 s against 7.1/11.0, 6.1/9.4 and 5.1/7.7 s). For the Rebel, the
  gap grows from 0.07 s at 100 m to 0.43 s at 402 m, while the simulated
  speed is 4.6 km/h high at 402 m: power or drag at speed, not the launch.
- The G 310 GS runs 0.52 s quick, with the simulated speed at 402 m
  5.7 km/h high. Otomotif's bike gains only 12 km/h between 201 m and 402 m
  (113.6 to 125.7 km/h), which points at its power above 110 km/h. This is
  one test, so treat it as a lead (catalog power curve or CdA for the 313 cc
  BMW/TVS engine), not a finding.

## Leads not followed here

- Other Otomotif/GridOto big-bike test rides may exist for catalog bikes
  (Versys 650, Ninja 650, CB500X, Z900). The searches in this pass found no
  Data Tes block for them.
- A corrected 390 Adventure figure would need another Otomotif page that
  prints it.
