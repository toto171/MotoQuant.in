# Splitting the "other" class, 2026-12-01

The old `other` physics class was a catch-all for every bike that fit no
other rule: adventure bikes, tourers, mid-size cruisers, big-bore road fours
and sub-150 cc commuters. Its single error figure (0.315 s weighted |ET
error|, bias −0.054 s over 42 runs) hid opposite biases that cancelled out.
This change splits it by bike type. It moves no simulated time.

## What changed

`motoquant/category_profiles.py::derive_category_tag` routes bikes that
used to reach `other` into five new classes. Every branch above them is
unchanged, so no bike outside the old `other` moves class.

| New class (tag) | Rule (only for bikes that used to be `other`) | Catalog bikes |
|---|---|---|
| `commuter_sub150` | under 150 cc, any category | 41 |
| `adventure` | category adventure | 34 |
| `touring` | category touring or sport_touring | 9 |
| `cruiser_700_1300` | category cruiser or muscle | 14 |
| `big_road_1100p` | category sport or naked, 1100 cc and up | 17 |
| `other` (fallback) | anything else | 0 today |

Each new class carries exactly the knobs `other` had (grip ×1.07, wheelie
margin 0.73, the December data-audit choice). Every catalog bike simulates
bit-identically before and after, and the pinned references are unchanged
(10.0436 / 10.1092 / 10.1100 s). `motoquant.db` changes only in
`category_tag` for 115 current configurations.

## Before and after, per class

Weighted mean |sim ET − published ET| and weighted bias (sim − published),
epoch rules, same 263 matched runs (`reports/accuracy/baseline.json`).

| Class | Runs | Weighted |error| (s) | Bias (s) |
|---|---|---|---|
| `other` before the split | 42 | 0.315 | −0.054 |
| Adventure 700 cc+ | 17 | 0.550 | −0.484 |
| Big-bore road 1100 cc+ | 11 | 0.251 | +0.196 |
| Cruiser 700–1300 cc | 9 | 0.268 | −0.061 |
| Touring | 4 | 0.118 | −0.011 |
| Commuter under 150 cc | 1 | 0.934 | +0.934 |
| **All matched runs** (unchanged) | 263 | 0.2362 | −0.0109 |

What the split shows:

- **Adventure bikes simulate quick** (bias −0.48 s). Both instrumented
  rows agree (Multistrada V4 −0.52 s, DesertX −0.43 s, Dragy, weight 1.0),
  as do the owner timeslips. The single `other` setting was a compromise
  between these and the big road bikes.
- **Big-bore road fours simulate slow** (+0.20 s): Bandit 1250 +0.68 s and
  CB1100 +0.56 s lead, the Hayabusa Gen3 is +0.19 s.
- **Cruisers and tourers** sit close to centred.
- **Commuters** have one bound row (an owner timeslip of a 10 hp Grom,
  weight 0.3), which says nothing about the class.

## Why there is no retune yet

The obvious next step is to retune adventure and big-road on their own rows
(both clear the tuner's threshold of 8 rows and 6 distinct benchmarks). It
is deliberately not done: the owner wants classes refitted only after the
sourced gearing data from service manuals is in, so the knobs do not absorb
gearing errors. Most of these bikes still run inferred gearing, which can
move a bike by tenths of a second. When the gearing work is done:

1. re-run the round-3 tuner (`scripts/tune_epoch3_2026_11_03.py tune`)
   restricted to the classes to refit, with thin-class donors registered
   first (touring ← big_road_1100p; commuter_sub150 neutral);
2. keep its rules: grouped 5-fold cross-validation, the one-standard-error
   rule toward neutral, the hard ±10 kg dry-mass gate;
3. record the result with `make accuracy-update NOTE="..."`.

## Per-bike residuals

Sim − published ET under each row's timing convention; weight is the source
weight (instrumented 1.0, magazine 0.7, aggregator 0.5, forum 0.3,
derived 0.1).

#### `adventure`

| Bike | Year | Sim − published (s) | Weight |
|---|---|---|---|
| Kawasaki Versys 1000 | 2019 | -1.540 | 0.3 |
| Kawasaki Versys 1000 SE | 2022 | -1.515 | 0.3 |
| Honda CRF1100L Africa Twin Adventure Sports | 2020 | -1.063 | 0.3 |
| Honda CRF1100L Africa Twin | 2020 | -1.031 | 0.3 |
| Ducati Multistrada V4 RS | 2024 | -0.597 | 0.5 |
| Ducati Multistrada V4 | 2021 | -0.522 | 1.0 |
| Honda NC750X | 2021 | -0.460 | 0.1 |
| Ducati DesertX | 2022 | -0.432 | 1.0 |
| Suzuki V-Strom 800DE | 2023 | -0.379 | 0.5 |
| KTM 790 Adventure | 2019 | -0.233 | 0.1 |
| BMW S1000XR | 2020 | -0.191 | 0.3 |
| Triumph Tiger 900 GT Pro (2024-2026) | 2024 | -0.190 | 0.1 |
| BMW R 1300 GS | 2024 | -0.110 | 0.1 |
| BMW R 1250 GS | 2019 | -0.107 | 0.1 |
| Suzuki V-Strom 1050 | 2020 | +0.016 | 0.5 |
| Triumph Tiger 900 Rally | 2020 | +0.126 | 0.1 |
| BMW R1200GS | 2013 | +0.363 | 0.5 |

#### `big-road-1100+`

| Bike | Year | Sim − published (s) | Weight |
|---|---|---|---|
| KTM 1290 Super Duke R | 2022 | -0.314 | 0.7 |
| BMW K1300S | 2008 | -0.025 | 1.0 |
| Honda CBR1100XX Super Blackbird (1997-1998) | 1997 | +0.014 | 0.7 |
| Yamaha VMAX 1200 (1985-2007) | 1985 | +0.016 | 0.7 |
| Kawasaki Ninja ZX-12R (2000-2006) | 2000 | +0.020 | 0.7 |
| Suzuki Hayabusa | 2021 | +0.186 | 0.7 |
| Suzuki B-King | 2008 | +0.202 | 1.0 |
| Kawasaki ZRX1200R (2001-2008) | 2001 | +0.209 | 0.7 |
| Suzuki Hayabusa 25th Anniversary | 2024 | +0.321 | 0.7 |
| Honda CB1100 | 2013 | +0.564 | 1.0 |
| Suzuki GSF1250 Bandit | 2007 | +0.684 | 1.0 |

#### `cruiser-700-1300`

| Bike | Year | Sim − published (s) | Weight |
|---|---|---|---|
| Indian Scout Bobber | 2025 | -0.993 | 0.5 |
| Harley-Davidson V-Rod Muscle | 2009 | -0.329 | 1.0 |
| Indian FTR 1200 S | 2019 | -0.308 | 1.0 |
| Harley-Davidson Sportster S | 2021 | +0.041 | 0.3 |
| Indian Scout | 2015 | +0.053 | 0.7 |
| Honda Rebel 1100 | 2021 | +0.082 | 1.0 |
| Ducati Diavel V4 | 2023 | +0.125 | 1.0 |
| Harley-Davidson Nightster | 2022 | +0.136 | 0.7 |
| Harley-Davidson VRSCA V-Rod | 2002 | +0.519 | 0.7 |

#### `touring`

| Bike | Year | Sim − published (s) | Weight |
|---|---|---|---|
| Yamaha Tracer 9 GT | 2021 | -0.238 | 1.0 |
| Kawasaki ZZR1400 | 2006 | +0.007 | 1.0 |
| Kawasaki Ninja H2 SX SE+ | 2024 | +0.049 | 1.0 |
| Yamaha FJR1300 | 2013 | +0.201 | 0.7 |

#### `commuter-sub150`

| Bike | Year | Sim − published (s) | Weight |
|---|---|---|---|
| Honda Grom MSX125 | 2022 | +0.934 | 0.3 |
