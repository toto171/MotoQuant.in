# inSella 0-400 m tests of singles, adventure bikes and mid twins (December 2026)

Follows `reports/noise_floor_2026_12.md`: the classes with no noise floor
(singles, adventure, mid twins) needed measured tests, not tuning. This batch
adds 16 measured tests from inSella, an Italian magazine whose road tests
print instrumented acceleration, and teaches the sweep to score a test timed
over a standing 400 m at 400 m.

## The source

Each inSella road test ("prova") has a "Rilevamenti" table: top speed,
0-400 m, 0-1000 m, 0-100 km/h, roll-ons from 50 km/h over 400 m and 1000 m,
rear-wheel power on a Dynojet 150 and braking from 100 km/h, with a sidebar
weight from a Longacre scale. The page names its logger: a Corrsys-Datron
DAS-1 optical speed-over-ground sensor on tests to 2023, a Leane / Suchy Data
System GPS logger from 2024. No page states the rider, fuel load, venue,
surface or weather. No speed at 400 m is printed.

25 tests of catalog bikes (or near variants) were read. 24 were read twice,
the second time blind by a separate reader given only the URL and the bike.
The two reads agree on every measured figure of every page. The reads, the
decision for each page and the reason are in `scripts/insella_tests.json`,
checked by `tests/test_insella_tests.py`.

What was used:

| Bike (catalog entry) | Test | 0-400 m | Row |
|---|---|---|---|
| KTM Duke 390 (2013-2016) | 2013 | 14.40 s | new bike |
| KTM 390 Adventure | 2021 | 13.97 | new bike |
| Royal Enfield Himalayan 411 | 2018 | 18.10 | new bike |
| Royal Enfield Himalayan 450 | 2024 | 14.60 | new bike |
| Royal Enfield Guerrilla 450 | 2025 | 14.50 | new bike |
| Royal Enfield Hunter 350 (page: HNTR 350) | 2025 | 18.60 | new bike |
| Triumph Speed 400 | 2024 | 14.70 | replaces a DERIVED row |
| Honda XL750 Transalp | 2023 | 11.90 | new bike |
| Triumph Tiger 900 Rally (tested: Rally Pro) | 2020 | 12.10 | was held (DERIVED row) |
| Moto Guzzi V85 TT | 2019 | 13.90 | new bike |
| Aprilia Tuareg 660 | 2022 | 12.30 | new bike |
| Yamaha Tenere 700 | 2022, 2023 | 12.50, 12.60 | new bike, two tests |
| Kawasaki Ninja 400 | 2018 | 13.70 | second test (bound row MotoStatz, weight 0.5) |
| Honda CB500F | 2022 | 13.80 | second test (with MotoStatz's GPS test) |
| Suzuki V-Strom 800DE | 2023 | 12.20 | second test (bound row FastestLaps, weight 0.5) |

Left out: the Multistrada V2 S (the page tested the "Traveller" pack), the
Versys 650 Grand Tourer (panniers and top box), the Z650 (the catalog carries
only the Z650RS), the Tuareg 660 2023 page (it reprints the 2022 table), and
tests outside the catalog's model years or of variants the catalog does not
carry (listed in the JSON with reasons). The MT-07, Z900RS SE and Tracer 7
were read for the timing check and are not bound in this batch: their classes
already have measured rows. The Tenere 700 World Raid (220 kg against 205 kg
in the catalog) would have bound to the Tenere 700 tests by name, so
`sweep_lib.NOT_SAME_MACHINE` now keeps it off them.

inSella's dyno reads 0.82 to 1.03 of the maker's claim (Sport Rider's averages
0.865), and its weights rarely say what was in the tank, so neither is used as
a row condition. Every row runs on the generic day with the catalog bike.

## How the rows are timed

**Distance.** A row whose label names "0-400 m" is scored on the sim's 400 m
split of the same run (`sweep_lib.distance_for_source`, `timed_split`; the
sweep stores `sim_et_400m` and `sim_et_400m_first_motion`). 400 m is 2.3 m
short of the quarter mile, worth 0.05 to 0.08 s on these bikes. Every other
row is unchanged to the bit. The cluster sweep, both cluster tuners, the
epoch tuners and the conditions tuner read 400 m rows the same way. The
benchmark review fits quarter-mile times only, so it leaves the 400 m rows
out (they are measured, so they could only be advisory anyway).

**Start.** inSella's logger runs from standstill with no start beam, and the
1-ft rollout is a North-American drag-strip convention, so the rows are timed
from first motion (`timing_convention_meta` basis `onboard_logger`). The 19
tests of catalog bikes agree: the sim is 0.02 s quick of them on average from
first motion (sd 0.40 s) and 0.31 s quick with the rollout. The two bikes
also timed by MotoStatz (Dragy, 1-ft rollout) agree better under first
motion: the CB500F's two tests sit 0.21 s apart that way and 0.50 s apart
with the rollout, the Ninja 400's 0.48 s against 0.78 s. Against the other
measured rows of the singles and 300-500 cc twins the sim is slow or centred,
not 0.3 s quick.

## Result

| | Before | After |
|---|---|---|
| Headline (weighted mean abs ET error) | 0.2108 s, 241 bikes | 0.2205 s, 252 bikes |
| The same 241 bikes | 0.2108 s | 0.2103 s |
| The 11 bikes scored for the first time | (none) | 0.394 s |
| Pass noise (same-bike pairs) | 0.169 s, 21 pairs | 0.165 s, 23 pairs |

| Class | Before | After | Noise floor, gap |
|---|---|---|---|
| Singles 300-500 | 0.370 s, 12 bikes, no floor | 0.360 s, 18 bikes | 0.132 s, gap +0.23 |
| Mid twins 300-500 | 0.267 s, 8 bikes, no floor | 0.267 s, 8 bikes | 0.122 s, gap +0.13 |
| Mid twins 500-700 | 0.263 s, 6 bikes, no floor | 0.329 s, 8 bikes | 0.121 s, gap +0.23 |
| Adventure 700+ | 0.240 s, 10 bikes, no floor | 0.294 s, 13 bikes | no floor (74 % measured, needs 75 %) |

The headline rose because 11 bikes in the weakest classes are now scored
against a measurement at all. Recorded with `ALLOW_REGRESSION`. Three of the
four classes now have a floor, so their gap to it is measurable for the first
time: about 0.13 to 0.23 s. The pooled pass noise treats every source alike;
inSella is one pass per bike on the road, so the true floor of these classes
is probably higher than the pooled figure.

Per bike, 400 m from first motion (sim minus test):

| Bike | 400 m | 0-100 km/h | 0-1000 m | 400-1000 m segment |
|---|---|---|---|---|
| KTM Duke 390 2013 | -0.22 | -0.57 | -0.07 | +0.15 |
| KTM 390 Adventure 2021 | +0.38 | +0.56 | +0.09 | -0.29 |
| RE Himalayan 450 2024 | +0.36 | +0.37 | +0.01 | -0.35 |
| Triumph Speed 400 2024 | -0.08 | +0.22 | -1.20 | -1.12 |
| RE Guerrilla 450 2025 | +0.33 | +0.63 | +0.36 | +0.03 |
| RE Hunter 350 2025 | -0.37 | -2.26 | -1.87 | -1.49 |
| RE Himalayan 411 2018 | -0.68 | -1.28 | -1.13 | -0.45 |
| Honda XL750 Transalp 2023 | +0.05 | +0.28 | -0.87 | -0.92 |
| Triumph Tiger 900 Rally 2020 | -0.10 | +0.13 | -0.53 | -0.43 |
| Moto Guzzi V85 TT 2019 | -1.01 | -1.09 | -2.02 | -1.01 |
| Suzuki V-Strom 800DE 2023 | +0.22 | +0.29 | -0.30 | -0.52 |
| Kawasaki Ninja 400 2018 | -0.32 | -0.09 | -1.21 | -0.89 |
| Honda CB500F 2022 | +0.12 | +0.25 | -0.24 | -0.36 |
| Aprilia Tuareg 660 2022 | +0.37 | +0.50 | +0.23 | -0.14 |
| Yamaha Tenere 700 2022 | +0.50 | +0.47 | +0.43 | -0.07 |
| Yamaha Tenere 700 2023 | +0.40 | +0.57 | +0.23 | -0.17 |
| Yamaha MT-07 2021 (check only) | +0.10 | +0.03 | -0.14 | -0.23 |
| Kawasaki Z900RS 2023 (SE, check only) | -0.36 | -0.01 | -1.54 | -1.18 |
| Yamaha Tracer 7 2023 (check only) | -0.05 | +0.09 | -0.46 | -0.40 |

## Leads

- **Engine families.** The 452 cc Royal Enfield single (Himalayan 450,
  Guerrilla 450) runs +0.33 and +0.36 s, the 373 cc KTM single in the 390
  Adventure +0.38 s, the CP2 twins (Tuareg 660, Tenere 700) +0.37 to +0.50 s:
  the same sign within each engine, so their catalog power curves or gearing
  are the place to look, not the class settings. The older Royal Enfield
  singles (Himalayan 411, Hunter 350) run quick.
- **Moto Guzzi V85 TT.** 1.0 s quick over 400 m and 2.0 s over 1000 m, with
  the test bike's wheel power at 0.84 of the claim (normal for inSella's
  dyno). Its catalog gearing or torque curve is the first suspect. The
  measurement stands.
- **Top end.** Over the 400-1000 m segment, where the bikes run 130-190 km/h,
  the sim is 0.52 s quick on average (sd 0.46, 15 of 19 quick) although it is
  centred over the first 400 m. That points at aerodynamic drag or high-rpm
  power on these upright road bikes, or at the tester's posture on the road.
  Passed to the top-end lane.

## Secondary metrics: proposal

inSella prints 0-100 km/h and 0-1000 m alongside the 0-400 m. Neither goes
into the headline.

- **0-100 km/h** correlates 0.78 with the 400 m error and scatters twice as
  much (sd 0.75 s against 0.40 s over a quarter of the time): it measures the
  same launch with the shift points around 100 km/h on top. It is a launch
  diagnostic only.
- **0-1000 m**, read as the 400-1000 m segment (0-1000 m minus 0-400 m), is
  independent of the launch: the bike is at speed and the time is set by
  power against drag. That makes it a clean top-end check, comparable to the
  trap speed on a quarter-mile row. Proposed: a separate, unscored
  `segment_400_1000` comparison in the sweep report for rows that print both
  times, read by the top-end work and not mixed into the ET headline. Before
  it is used to move drag figures, the posture question needs an answer
  (inSella's tester on the road against Sport Rider's tucked runs at a strip).

## Next

- More inSella tests for the classes still short: adventure needs one more
  measured bike for a floor; the brand listings (`/marca/<brand>/prova`)
  mostly hold older tests, so each test needs its own page.
- inMoto (Italy) runs its own acceleration tests at Parma airport; not read yet.
- A third measured MT-15 / R15 V3 test was searched for again and not found
  (Otomotif's 2016 lists have no MT-15; Autocar India and BikeDekho print
  0-100 only).
