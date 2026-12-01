# Bike data audit and model additions, 2026-12-01

Goal: add current models, fix wrong data in the existing catalog, and bring
simulated quarter-mile times closer to published runs, overall and per class.

Accuracy is measured the usual way (`scripts/phys_weighted_sweep.py`): every
catalog bike that binds to a published standing quarter-mile under the
`epoch` binding policy, weighted by source quality (instrumented 1.0,
magazine 0.7, aggregator 0.5, forum 0.3, derived 0.1). The number is the
weighted mean of |simulated ET − published ET|, in seconds. The pinned
references (GSX-R 1000 K5 10.0436 s, YZF-R1 4C8 10.1092 s, Hayabusa Gen1
10.1100 s) are bit-identical at every step.

## Result

Weighted mean |error| in seconds, weighted bias (sim − published) in
brackets, on the same 263 matched runs. Lower is better; no class got worse.

| Class | n | Before | After data fixes | After retune | Change |
|---|---|---|---|---|---|
| 600–1000 cc sport (I4/triple) | 76 | 0.146 (-0.016) | 0.145 (-0.019) | 0.145 (-0.019) | -0.001 |
| Sport twins 600–1300 cc | 44 | 0.208 (-0.001) | 0.202 (-0.014) | 0.199 (+0.033) | -0.009 |
| Other (adventure, touring, naked) | 41→42 | 0.367 (+0.154) | 0.362 (+0.155) | 0.315 (-0.054) | -0.052 |
| Litre sport, 195 hp and up | 29→28 | 0.171 (-0.011) | 0.165 (-0.024) | 0.165 (-0.024) | -0.007 |
| Singles 300–500 cc | 17 | 0.620 (-0.265) | 0.620 (-0.265) | 0.620 (-0.265) | +0.000 |
| Entry 200–300 cc | 14 | 0.325 (+0.265) | 0.312 (+0.252) | 0.312 (+0.252) | -0.013 |
| Entry 150–200 cc | 13 | 0.651 (-0.106) | 0.650 (-0.170) | 0.650 (-0.170) | -0.001 |
| Two-strokes | 9 | 0.339 (+0.259) | 0.339 (+0.259) | 0.339 (+0.259) | +0.000 |
| Twins 300–500 cc | 8 | 0.355 (+0.189) | 0.260 (+0.093) | 0.260 (+0.093) | -0.096 |
| Twins 500–700 cc | 6 | 0.199 (+0.135) | 0.169 (+0.038) | 0.169 (+0.038) | -0.030 |
| Cruisers 1300 cc+ | 4 | 0.220 (+0.034) | 0.220 (+0.034) | 0.183 (-0.070) | -0.037 |
| Small-cc fours | 2 | 0.270 (-0.195) | 0.270 (-0.195) | 0.270 (-0.195) | +0.000 |
| **All matched runs** | 263 | **0.2495** (+0.0226) | **0.2440** (+0.0115) | **0.2362** (-0.0109) | **-0.0133** |

- Overall error fell from **0.2495 s to 0.2362 s (−5.3 %)**, and the bias
  moved from +0.023 s to −0.011 s. 139 runs now land within 0.20 s (was
  130), 78 within 0.10 s (was 72).
- Trap speed is unchanged within noise: weighted |error| 6.10 → 6.07 km/h.
  Top speed is unchanged (83 benchmarks, mean |error| 12.7 km/h).
- Two cluster counts moved by one: the Hayabusa 25th Anniversary now has
  the Gen3's real 187.7 hp, so it left "195 hp and up" for "other".
- The pinned references are bit-identical (10.0436 / 10.1092 / 10.1100 s).
- The dry-mass monotonicity gate shows the same two pre-existing inversions
  as before this work (Panigale V4R, HP4 Race), no new ones, and one fewer
  at sea level with a heavier rider.
- Singles 300–500 cc and Entry 150–200 cc are still the weakest classes
  (0.62 and 0.65 s). Their error is dominated by derived benchmarks (0–100
  km/h × 1.6, weight 0.1) and a few instrumented Indonesian Racelogic tests
  that disagree with each other (MT-15 19.6 s vs R15 V3 17.6 s, same
  engine). The tuner found no knob setting that beats neutral there under
  cross-validation, so they were left alone rather than over-fitted.

"After data fixes" was measured before the Hayabusa 25th Anniversary
geometry fix (0.2439 s with it).

## 1. Data fixes (every change cites its source in the code)

### Kerb weights stored as dry mass (25 bikes)

The recurring defect: Japanese and Indian manufacturers publish only a kerb
(curb, wet, full-tank) weight, and that figure had been entered in
`dry_mass_kg`. The importer then added fuel, oil and coolant on top, so the
simulated bike was 10–25 kg too heavy and ran slow. Each entry now carries
the published figure as `wet_mass_kg`.

| Bike | Old "dry" kg | Published kerb kg | Source |
|---|---|---|---|
| Suzuki Hayabusa (2021) | 264.0 | 264.0 | Suzuki "Curb weight 264kg" (globalsuzuki.com/globalnews/2021/0205a.html). |
| Yamaha YZF-R1 (2015) | 199.0 | 199.0 | Yamaha 199 kg wet (motorcycle.com 2015 YZF-R1 specs: "Wet Weight 439 lb / 199.1 kg"). |
| Yamaha YZF-R6 (2017) | 190.0 | 190.0 | Yamaha 190 kg wet (moto-data.net yzf-600-r6-2017: "Wet Weight 190 kg"). |
| Yamaha YZF-R15 V4 (2021) | 142.0 | 141.0 | Yamaha India 141 kg kerb (autocarindia.com yzf-r15-v4 specifications: "Kerb Weight 141 kg"). |
| Yamaha MT-15 V2 (2021) | 142.0 | 141.0 | Yamaha India 141 kg kerb (autocarindia.com mt-15-v2 specifications: "Kerb Weight 141 kg"). |
| Honda CBR 250R (2011) | 160.0 | 162.0 | Honda US 2013 CBR250R: "Curb Weight 357 pounds" (161.9 kg, full tank; totalmotorcycle.com spec block). |
| Kawasaki Z 650 (2017) | 187.0 | 187.0 | Kawasaki 187 kg wet (motorcycle.com 2017 Z650 ABS specs: "Wet Weight 412.3 lb / 187 kg"). |
| Yamaha YZF-R7 (2022) | 188.0 | 188.0 | Yamaha 188 kg wet (motorcyclespecs.co.za yamaha_r7_22: "Wet Weight 188 kg"). |
| Yamaha XSR900 (2022) | 193.0 | 193.0 | Yamaha 193 kg wet (moto-data.net xsr-900-2022: "Wet Weight 193 kg"). |
| Kawasaki Vulcan S (2015) | 226.0 | 226.0 | Kawasaki US Vulcan S ABS spec sheet: "Curb Weight 498.3 lb" (226.0 kg, full tank). |
| Suzuki SV650 (2016) | 197.0 | 197.0 | Suzuki 197 kg curb ABS / 195 kg non-ABS (suzukicycles.org SV650 2017-on spec). |
| Suzuki Katana (2019) | 215.0 | 215.0 | Suzuki 215 kg curb (cyclechaos Suzuki Katana 2019+: "Curb (wet) weight 215 kg"). |
| Yamaha YZF-R3 (2015) | 167.0 | 167.0 | Yamaha 167 kg wet (moto-data.net yzf-r3-2015: "Wet Weight 167 kg"). |
| Yamaha MT-03 (2020) | 168.0 | 168.0 | Yamaha 168 kg kerb with ABS (1000ps.com model 2250 MT-03 2020: "Kerb Weight (with ABS) 168 kg"). |
| Honda CB1100 (2013) | 237.0 | 245.0 | Honda US 2013 CB1100 spec release: "Curb Weight 540 pounds" (244.9 kg, full tank). |
| Yamaha FJR1300 (2013) | 289.0 | 289.0 | Yamaha EU FJR1300A factsheet: "Wet weight (including full oil and fuel tank) 289 kg". |
| Kawasaki Versys 650 (2015) | 216.0 | 216.0 | Kawasaki 216 kg wet (motorcycle.com 2015 Versys 650 ABS specs: "Wet Weight 476.3 lb / 216 kg"). |
| Kawasaki Ninja 1000 (Z1000SX) (2011) | 229.0 | 228.0 | Kawasaki 228 kg wet, 231 kg ABS (moto-data.net ninja-1000-2011). |
| Kawasaki Z400 (2019) | 167.0 | 165.0 | Kawasaki US Z400 ABS spec sheet: "Curb Weight 363.8 lb" (165.0 kg, full tank). |
| Suzuki V-Strom 650 (DL650) (2012) | 214.0 | 220.0 | Suzuki 220 kg kerb with ABS (1000ps.com V-Strom 650 2012: "Kerb Weight (with ABS) 220 kg"). |
| Suzuki V-Strom 1050 (2020) | 247.0 | 247.0 | Suzuki "Curb Weight 247 kg" (suzukicycles.org V-Strom 1050XT 2020-2022). |
| Kawasaki ZX-6R (2024) | 140.0 | 196.0 | Kawasaki US 2024 Ninja ZX-6R spec sheet: "Curb Weight 432.2 lb (non-ABS)" (196.0 kg). The old 140 kg had no source and was below even the dry weight. |
| Suzuki Hayabusa 25th Anniversary (2024) | 221.0 | 264.0 | Gen3 Hayabusa, "Curb Weight 264 kg" (suzukicycles.org GSX1300R Hayabusa 3, 2021-2024 listings). |
| Suzuki SV650X (2018) | 199.0 | 198.0 | Suzuki "Curb mass 198 kg" (globalsuzuki.com 2022 SV650X). |
| Honda CBR 600RR (2013-2020) (2013) | 186.0 | 186.0 | Honda US 2013 CBR600RR spec release: "Curb Weight 410 pounds" (186.0 kg, full tank, non-ABS). |

### Other spec errors

- **Hayabusa Gen3 (2021) and 25th Anniversary (2024):** peak power is
  140 kW = 187.7 hp at 9,700 rpm. The Gen3 had 190 (the PS figure) and the
  25th Anniversary 199 hp with no source, which put an identical bike in a
  different physics class. The 25th Anniversary also had 83 × 77 mm
  bore/stroke (1,666 cc), a 1,445 mm wheelbase and an 18-inch front tyre;
  it now carries the Gen3 figures it shares (81 × 65 mm, 1,480 mm,
  120/70ZR17). Sources: globalsuzuki.com 2021 launch release,
  suzukicycles.org.
- **Ducati Panigale V4 (2025):** gear ratios, primary, sprockets (16/41),
  wheelbase (1,485 mm), rear tyre (200/60ZR17), torque and mass re-entered
  from the published spec (motorcyclespecs.co.za, Cycle News). The old
  entry's cassette was not Ducati's. Year band extended to 2026.

### Importer: wet-to-dry conversion

When only a kerb mass is published, `_build_chassis_from_spec` derived dry
mass as kerb − 25 kg, then added back its own fluid model
(8 + 0.009 × cc kg, clipped 7–22). On a 150 cc bike that is ~9 kg of
fluids, so the sim carried ~16 kg less than the kerb weight; on a litre
bike ~8 kg less. It now subtracts the same fluid payload it adds back, so
the sim carries exactly kerb + rider.

## 2. New models (9)

In `motoquant/scraper/known_bikes_2026_dec.py`, imported into the catalog by
`scripts/patch_2026_12_01_new_models.py` (last in `make reseed`):

| Bike | Engine | Kerb kg | Sim ET (s) |
|---|---|---|---|
| Suzuki GSX-8T (2025-2026) | 776 cc, 81.8 hp @ 8500, 78 Nm | 201 | 11.94 |
| Suzuki GSX-R1000R (2026) | 998.6 cc, 192.4 hp @ 13200, 110 Nm | 203 | 9.88 |
| Triumph Trident 800 (2026) | 798 cc, 113 hp @ 10750, 84 Nm | 197.8 | 11.23 |
| Yamaha MT-07 (2025-2026) | 689 cc, 72.4 hp @ 8750, 68 Nm | 183 | 12.27 |
| Kawasaki Z900 (2025-2026) | 948 cc, 123 hp @ 9500, 99.1 Nm | 212.1 | 11.03 |
| BMW R 1300 R (2025-2026) | 1300 cc, 144.8 hp @ 7750, 149 Nm | 239 | 10.88 |
| Aprilia Tuono V4 Factory (2025-2026) | 1099 cc, 180 hp @ 11800, 121 Nm | 211 | 10.30 |
| KTM 160 Duke (2025-2026) | 164.2 cc, 19 hp @ 9500, 15.5 Nm | 147 | 16.92 |
| Royal Enfield Scram 440 (2025-2026) | 443 cc, 25.4 hp @ 6250, 34 Nm | 196 | 16.65 |

Engine and mass figures come from the manufacturer or a named spec site per
entry. Gearing is the published cassette where one exists, otherwise a named
same-engine sibling's. None of these model-years has an instrumented
quarter-mile yet, so they carry no benchmark rows and do not enter the
accuracy number.

**Held back:** Triumph Thruxton 400 and TVS Apache RTX 300. Neither has a
published primary ratio or gearbox, and the Tier-2 fallback gearing fails
`scripts/check_gearing_plausibility.py` for both. Their sourced engine and
mass figures are recorded in the module docstring for when gearing appears.

## 3. Recalibration

`scripts/tune_epoch3_2026_11_03.py tune` re-run unchanged on the corrected
data: grouped 5-fold cross-validation, the one-standard-error rule toward
neutral knobs, and the hard ±10 kg dry-mass monotonicity gate. It searched
8,283 knob sets (about 243,000 simulations on the Rust core).

| Class | Knobs before | Tuner's choice | Applied |
|---|---|---|---|
| 600–1000 cc sport | margin 0.72 | margin 0.72 | unchanged |
| Sport twins 600–1300 | margin 0.75, clutch dump 0.50 × redline | margin 0.74, 0.475 × redline | yes |
| Other | grip 1.00, margin 0.66 | grip 1.07, margin 0.73 | yes |
| Cruisers 1300+ (thin, donor "other") | neutral | grip 1.07, margin 0.73 | yes, it improves the cluster's own rows |
| Litre sport 195 hp+ | margin 0.69 | grip 1.05, margin 0.97, clutch 0.475 | **no** |
| Two-strokes | margin 0.66 | margin 0.66 | unchanged |
| Singles, entry, mid twins, small fours | neutral | neutral | unchanged |

The "195 hp and up" choice was rejected: no margin-only point passes the
gate because of the two pre-existing inversions, so the tuner fell back to
its escape family, whose cross-validated error (0.528 s) is more than twice
the current setting's (0.250 s) and which takes that class from 0.165 s to
0.452 s in-sample. The current setting is kept; fixing the two inverted
bikes' data is the better route.

"Other" is the grip + margin set the November round had already found
within one standard error of its pick; with the corrected masses the
margin-only option no longer passes the gate.

## 4. Can we mine accurate data for every bike?

Short answer: engine output and kerb mass, yes for nearly every current
bike, but not unattended. Gearing and quarter-mile truth, no.

**What can be mined well**

- Peak power, torque, rpm, displacement, bore/stroke, kerb mass, wheelbase
  and tyre sizes are on manufacturer pages for almost every current model,
  and on 1000ps.com, moto-data.net, motorcyclespecs.co.za and Autocar India /
  ZigWheels for older and Indian-market bikes.

**Why it cannot be fully automatic**

- *Mass labels are inconsistent.* The same number is called dry, wet, kerb,
  curb, "ready to ride" or "without fuel" by different sources. The same
  310 kg VMAX figure is labelled wet on one site and dry on another. This is
  exactly the defect that put 25 kerb weights in the dry field. Every mined
  mass needs a label rule and a cross-check against a second source.
- *Market variants differ.* Power differs by market (Panigale V4 216 hp EU
  vs 209 hp US), as does ABS / non-ABS mass. A scraper must pin the market.
- *Pages contradict themselves.* The Scram 440 page lists both 179 and
  196 kg; the Thruxton 400 spec page shows 349 cc for a 398 cc engine.
- *Gearing is rarely published.* 476 of 540 catalog bikes have no published
  primary ratio, and 181 are flagged by the gearing plausibility gate.
  Gearing is the biggest remaining source of per-bike error and cannot be
  mined for most bikes; it comes from workshop manuals, owner forums or
  same-engine siblings.
- *Quarter-mile truth cannot be mined for all bikes.* The catalog has 250
  benchmark rows matched to 263 of 540 catalog bikes: 108 instrumented, 58 magazine,
  37 aggregator, 8 forum and 39 derived from 0–100 km/h times. Indian outlets
  publish only 0–100 km/h, and 2025–26 models have no tests yet.

**Access.** This cloud environment cannot reach spec sites directly; pages
were read through web search and fetch, one at a time. bikez.com blocks
scrapers (docs/SCRAPING.md). A mining pipeline should run from an operator
machine.

**Recommended pipeline:** mine engine and mass from two independent sources
per bike, normalise mass labels with explicit rules (kerb vs dry vs "without
fuel"), auto-accept when the sources agree within 2 %, and queue
disagreements for a human. Treat gearing and ET benchmarks as curated data,
not mined data.
