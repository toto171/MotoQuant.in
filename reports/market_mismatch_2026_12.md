# Tests against the bike they timed: market and model-year audit (December 2026)

The MT-15 fix (PR 285) moved one class by 0.08 s. An Indian catalog row had
been scored on two Indonesian tests of a different bike, worth 0.7 s on that
bike. This note sweeps every scored test for the same kind of mismatch:

- the market the test bike was sold in against the catalog row's market;
- the test bike's model year and generation against the catalog row's years.

It matters where power, weight, gearing or the emissions tune differ by
market (Indian, Indonesian, EU and US versions; A2-restricted and full
power; before and after Euro 5).

It also adds a gate, `scripts/check_benchmark_market.py`, so a new row or a
catalog edit cannot bring the mismatch back unseen.

## 1. Method

The headline sweep scores 380 tests (`phys_weighted_sweep.tests_for` over
the catalog). For each one this audit listed:

- the source's market: the country the source string names, or else the
  publication's home market (Otomotif and GridOto Indonesia, inSella Italy,
  Sport Rider, Cycle World and Motorcyclist US, MCN UK, AMCN Australia).
  Aggregators (MotoStatz, FastestLaps, Dragy timeslips) have no stated
  market;
- the test year against the catalog row's years;
- for the 56 inSella tests and the Sport Rider rows with a measured bike,
  the test bike's own dyno peak (power and rpm) against the catalog row's
  rating.

Then each pair where versions could differ was checked against what the
maker publishes for each market and year.

## 2. What matched

Most cross-market pairs are the same machine:

- Indonesian tests of Indian-built bikes: R15 V2 2014, NS200 2012, Duke 250,
  Gixxer SF 250, G 310 GS, Himalayan, Meteor 350, Interceptor 650.
- Indonesian tests of Thai-built bikes: CB650F, Z800, Z650, Rebel 500.
- inSella tests of Indian-built Royal Enfield, KTM and Triumph 400 bikes.
- US tests of global bikes.

Where a source printed its own dyno run, the peak rpm lands within 15 % of
the catalog rating on 52 of the 56 inSella tests. Three of the four that
don't are flat-topped curves whose power still matches the rating: the
Himalayan 450, the Transalp and the 800NK.

Ten tests score a catalog row outside its years. Each of them is an entry
in `SAME_PLATFORM_FALLBACKS` that names a reason (same engine and frame, or
a trim). None crosses a market.

## 3. Two catalog rows carried a later year's rating

### Triumph Bonneville T100

One 2017-2026 entry carried the 2021 Euro 5 rating, 65 PS at 7,400 rpm,
with the 2017 dry weight. Its only test is inSella's 2018 T100 Black,
which ran 14.4 s, 1.00 s slower than the sim.

Triumph's tables for the 2017 and 2019 bike give a different engine:

- "55 PS / 54 bhp (40.5 kW) @ 5,900 rpm"
- "80 Nm @ 3,230 rpm"
- "Dry Weight 213 kg"

These are the European and US/Canadian tables as Total Motorcycle reprints
them. inSella's own Dynojet run of the test bike peaked at 6,000 rpm with
53.0 CV at the wheel. That fits 55 PS at 5,900 rpm (0.96 of the rating,
peak rpm +2 %). It does not fit 65 PS at 7,400 rpm (0.80 of the rating,
peak rpm -19 %).

The entry is now two:

- 2017-2020, on the 55 PS figures above. Its gearing is the 2016/2017
  owner's handbook, already in `sourced_gearing.py`.
- 2021-2026, on Triumph's own page: "65 PS / 64.1 bhp (47.8 kW) @ 7400
  rpm", "80 Nm @ 3750 rpm", "Wet Weight 228 kg". The 2021 handbook was not
  read, so the 2017 handbook's gearing is carried over and labelled as
  such.

### Honda CB650F

One 2014-2018 entry carried 67 kW. Neither Honda document prints that
figure:

- The 2014 and 16YM Honda Motor Europe press packs give "64kW @
  11,000min-1", "63Nm @ 8,000min-1", "Kerb Weight 206kg (ABS: 208kg)".
- Honda Austria's brochure printed 03/2017 gives "66 kW (90 PS) / 11.000
  min-1", "64 Nm / 8.000 min-1", "Gewicht vollgetankt 208 kg".

Otomotif's test is of a 2015 bike (November 2015), so it is a 64 kW
machine. The entry is now 2014-2016 (64 kW, 63 Nm) and 2017-2018 (66 kW,
64 Nm). Both carry the 2018 owner's manual gearing, the same 2014-2018
generation.

### Checks on both

A separate reader read every figure above a second time, blind (given only
the URLs and the fields to copy), and agreed on all of them.

`scripts/patch_2026_12_15_market_splits.py` narrows each database row to
its first generation and imports the later one. The patch keeps the
existing row's id. It runs first in `RESEED_CHAIN`, before
`reseed_configs_from_specs`, for two reasons:

- The reseed binds a row to the spec with the widest year overlap, and the
  old 2017-2026 T100 row overlaps the 2021-2026 spec more than the
  2017-2020 one.
- The new rows then get every later patch, like any catalog bike.

## 4. Checked, no change

**Kawasaki Ninja 400 (inSella 2018, -0.27 s).** The catalog has the
North American rating, "36 kW {49 PS} / 10,000 rpm". The European table
says "33.4 kW {45 PS} / 10,000 rpm" (both as reprinted by Total
Motorcycle). But inSella's Dynojet read the Italian test bike at 46.2 CV
at the wheel, which is more than the European crank figure. So the test
bike shows no restriction, and setting 45 PS on the row would contradict
the test's own measurement. No change.

**Kawasaki Z400 (MotoStatz 2019, +0.29 s).** The catalog has 45 hp.
MotoStatz states no market, and its tests include bikes never sold in the
US (R15 V3/V4, CBR250RR), so the version it timed is unknown.

**Ducati Monster 1200 (MotoStatz, row year 2014, +0.01 s).** The catalog
row (2014-2021) carries the MY17 rating (150 hp at 9,250) and MY17 gearing.
The row's year 2014 was picked to fit the catalog ("year_hint"); the
MotoStatz page states no model year and quotes "a claimed 147 horsepower".
That is the 2017-on 1200 S figure; the 2014 1200 S was rated 145 hp. So
the test and the rating probably agree. The 2014-2016 bike is not
separately in the catalog (lead).

**RS 660 Extrema and Factory (MotoStatz 2021 RS 660 test).** These score a
standard 2021 RS 660 through `SAME_PLATFORM_FALLBACKS` (lighter trims, same
engine). The Factory row is rated 105 hp against the tested bike's 100.
They are allowlisted fallbacks; whether a rating that differs by 5 % still
counts as the same platform is a lead.

**Pre and post Euro 5 rows tested on one side.** Twenty catalog rows span
2020/2021 with a test on one side. Their makers publish the same rating, or
one within 3 %, for both: MT-07, XSR700, SV650, Z650, Z900RS, CBR650R,
R nineT, Katana, F850GS, Tenere 700, V-Strom 650, FJR1300, GSX-R600/750,
ZX-14R, Panigale V2, Ninja 300, Vulcan S, W800 and Leoncino 500. The T100
was the exception.

## 5. The gate

`scripts/check_benchmark_market.py` (CI step "Benchmark market gate",
`make benchmark-market`, about a second, no simulation) checks every scored
test three ways:

| Rule | Fires when |
|---|---|
| `market` | the test's market differs from the market the catalog row is named for ("Y15ZR (Malaysia)") or stated for in `CATALOG_ROW_MARKETS` (the Indian R15M, R15 V4, MT-15 V1/V2) |
| `sibling` | the test's market has its own row of the same model and the test is scored on another one |
| `engine` | the source measured the test bike: its peak rpm is more than 15 % from the rated rpm AND its wheel power is outside 0.82-1.03 of the rated crank power |

Findings are compared with `tests/data/benchmark_market_baseline.json`,
where each accepted finding says why the test stays on its row. A new
finding fails, and so does a baselined one that stops firing.

What it says now (4 findings, all baselined):

- Y15ZR (Malaysia): two Otomotif tests of the MX King 150. That is
  Yamaha Indonesia's name for the same bike.
- YZF-R15M (India): GridOto's Indonesian test. Power comes from the test
  bike's own dyno run, set as a row condition.
- Nightster: inSella's dyno peaks early and low against the only rating
  the catalog has.

What it would have said before:

- on main before this change, `engine` on the 2018 T100 test against the
  2017-2026 row (-19 % rpm, 0.80 of the rating);
- before PR 285, `market` on both Indonesian MT-15 tests against the
  Indian MT-15 V2.

`tests/test_benchmark_market.py` pins both cases.

## 6. Result

Recorded on main after the clutch-basket change (PR 287), 286 runs.
The catalog goes from 538 to 540 bikes; the two new later-year rows have
no test of their own.

| | Before | After |
|---|---|---|
| Headline weighted mean abs error | 0.2217 s | 0.2197 s |
| Weighted bias | −0.041 s | −0.039 s |
| 600-1000 cc sport (81) | 0.1757 s, bias −0.003 | 0.1742 s, bias −0.001 |
| Sport twins 600-1300 cc (50) | 0.1772 s, bias −0.036 | 0.1689 s, bias −0.027 |
| Bonneville T100, inSella 2018 (0-400 m) | −1.02 s | −0.65 s |
| CB650F, Otomotif 2015 (402 m) | −0.66 s | −0.55 s |

- The CB650F's simulated speed at 402 m drops from 191 to 188.5 km/h,
  against 177.5 km/h printed.
- Top speed is unchanged: 82 rows, mean error 9.7 km/h, bias +2.6.
- The reference times are bit-identical, and the surrogate is regenerated
  as v2.60.
- Report: `reports/acc_final_2026_12_15_market_splits.json`.

The T100 is still 0.65 s quick of inSella's test. That matches what
inSella's tests of other upright bikes show (Leoncino, 502C, Rebel, SR400:
0.6 to 1.1 s quick), which `reports/insella_method_2026_12.md` traces to a
drag-like loss the source does not explain.

## 7. Leads

- Indonesian R15M / R15 V4 gearing and kerb weight. The Indonesian bike
  shares the MT-15 (Indonesia) engine rating (14.2 kW); the test runs
  +0.42 s on the Indian row even with its own dyno power.
- The 2014-2016 Monster 1200 and 1200 S as their own entries (135 and
  145 hp, MY14 gearing), from Ducati's MY14 documents.
- The 2021 T100 owner's handbook, for the Euro 5 bike's gearing.
- Where MotoStatz tests: its rows carry no market, so the `market` rule
  cannot see them.

## 8. Follow-up: rows scored on another bike's test

`reports/platform_rows_2026_12.md` checks the rows that score a bike on a
sibling's test. Four were timed on another engine or tune, or on a time
moved by hand, and are removed; two are relabelled. The gate gains a
`platform` and a `year` rule.
