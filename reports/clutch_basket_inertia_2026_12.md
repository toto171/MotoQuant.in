# Clutch-basket inertia: referred through the primary (December 2026)

Thread "Fix top-end error on big bikes", 15 December 2026. The lead came from
the 150-200 cc diagnosis (`reports/entry_150_200_diagnosis_2026_12.md`,
section 8). This change is to the physics core, so the reference bikes are
re-pinned (ADR-0002).

## 1. The fault

The clutch basket sits on the gearbox input shaft, and the primary gear drives
it from the crank. It turns at crank speed divided by the primary ratio, so its
kinetic energy at crank speed ω is ½·I_b·(ω/p)². That is an equivalent crank
inertia of I_b / p². The sim added I_b at crank speed in all three places
that use it:

* `DrivetrainModel.effective_mass`: the engine side rejoins the vehicle once
  the clutch locks, as (I_e + I_b)·(i_total / r_w)².
* `physics.run`: while the launch clutch slips, the engine side is integrated
  on its own as I_e_local = I_e + I_b.
* `native.py`: the resolved config hands Rust `basket_inertia_kgm2`, and
  `engine.rs` adds it to the engine inertia for the slip phase.

The overstatement grows with the primary ratio. Small singles run primaries
of about 3 and carry the biggest share:

| Bike | primary | I_e | I_b at basket speed | I_b at crank, now | engine-side mass in 1st, before → after |
|---|---|---|---|---|---|
| MT-15 V2 | 3.042 | 0.0057 | 0.0016 | 0.00017 | 75.6 → 61.2 kg |
| CBR150R (Indonesia) 2021 | 3.260 | 0.0056 | 0.0015 | 0.00014 | 68.3 → 55.2 kg |
| Ninja 400 2018 | 2.219 | 0.0136 | 0.0040 | 0.00081 | 68.0 → 55.7 kg |
| MT-07 2025 | 1.866 | 0.0205 | 0.0069 | 0.00198 | 67.3 → 55.3 kg |
| R 1250 GS 2019 | 1.588 | 0.0341 | 0.0125 | 0.00497 | 58.6 → 49.1 kg |
| GSX-R 1000 K5 (reference) | 1.553 | 0.040 | 0.010 | 0.00415 | 53.0 → 46.8 kg |
| Hayabusa Gen1 (reference) | 1.596 | 0.055 | 0.015 | 0.00589 | 74.0 → 64.4 kg |

(Inertias in kg·m². "Engine-side mass" is (I_e + I_b)·(i_1 / r_w)², the mass
the engine adds to the bike once the clutch locks in first gear.)

## 2. The fix

`BikeConfig.basket_inertia_at_crank()` returns I_b / p², or I_b when
`clutch.basket_on_crankshaft` is set. All three consumers call it. `native.py`
passes that same float to Rust as `basket_inertia_kgm2`, so `engine.rs`
adds the same number and is not changed. The source fingerprint is the same,
and the parity fixtures were regenerated: 70/70 cases under node (wasm) and
`cargo test` pass.

**Clutches on the crankshaft.** A car-style single-disc dry clutch bolted to
the crank turns at crank speed. The catalog's "primary" for those bikes is
the gearbox's own input stage. `importer._clutch_on_crankshaft` sets the flag
for air- or oil-cooled two-cylinder BMW R models and Moto Guzzis. In the
catalog these are the R nineT, R 12 nineT, R 18 and V85 TT, and none of them
moves.

* BMW air/oil boxers. BMW technical data reads "Hydraulically operated
  single-disc dry clutch" (R nineT, bmw-motorrad.ee; R 12 nineT,
  bmw-motorrad.co.uk; R 18 press kit). The plate sits between the engine and
  the separate gearbox, which has to come off to reach it
  (forums.bmwmoa.org thread 44302; bmwmotorcycletech.info/clutch.htm).
* Liquid-cooled boxers (R1200GS 2013, R 1250, R 1300) keep the referral. Cycle
  World's January 2013 technical preview ("A cooler boxer") says the crank
  drives two concentric shafts below it. The inner shaft carries the power aft
  to the new wet clutch, and the outer one, the balance shaft, is the one
  "driven at crank speed". BMW's integrated-transmission page describes "a
  multi-disc oil bath clutch" inside the engine housing.
* Moto Guzzi V85 TT. The E4/E5 engine workshop manual lists "Clutch-crankshaft
  screws M8" and says "Insert the spacer plate on the crankshaft"
  (thisoldtractor.com/mg_manuals). The V100 Mandello's hydraulic multi-plate
  wet clutch sits behind a 31/48 primary, so it keeps the referral.

**Bikes that do not move.** The Harley-Davidson Road Glide 2023 does not move
either, because its gearing is a Tier-1 lookup placeholder with primary 1.000
(see the leads in section 7).

**New DB field.** The DB's clutch blobs carry the new field, so
`motoquant.db` is reseeded. Nothing else in the blobs changed.

Guard: `tests/test_clutch_basket_referral.py`. It checks the referral, that a
crankshaft clutch keeps its inertia, the locked engine term, the value native
hands Rust, the MT-15 first gear, and the four flagged bikes.

## 3. Inertia defaults against real components

Published component inertias are scarce. Here is what was found:

| Source | Value | Catalog default for that kind of engine |
|---|---|---|
| Padova 2018, "The effect of engine spin direction on the dynamics of powered two wheelers" (research.unipd.it): a 200 kW, 250 kg-with-rider sport model, primary 1.559 | engine spin inertia 0.016 kg·m² | litre I4: 0.032 (importer), 0.040 (K5 hand-built) |
| Electric Motion trials-motor page: flywheels of 125-300 cc two-stroke trials singles, built heavy on purpose | 0.0074 to 0.0114 kg·m² (flywheel alone; Sherco 125 measured 0.0076) | 125 cc 2T: about 0.003 |

No measured clutch-basket inertia was found. A physical estimate for a litre
four's basket, plates, hub and pressure plate is about 0.010 to 0.016 kg·m²
at basket speed: a ~1.8 kg basket with its driven gear at ~70 mm, ~1.0 kg of
friction plates and ~0.7 kg of steels at 50-70 mm. The 0.010 default is at the
low end of that, so the default was a basket-speed figure all along.

`_engine_inertia_from_spec` is calibrated on a "published Hayabusa 0.040
kg·m²" that has no citation, and no such figure was found. The one measured
sport-bike value is half the litre default. As a sensitivity check on the
PR 283 catalog, halving every engine inertia moves the headline from 0.2246
to 0.2557 s and the bias to −0.140 s. Every class gets quicker, and every
class gets worse except big-road, two-stroke and cruiser-700-1300. With one read and that answer,
nothing is changed. It stays a lead.

## 4. Effect per class

The sweep covers 535 bikes on the PR 285 catalog. The before column is main
2d82b3d, and the after column is this change. Cells give n, weighted MAE (s)
and bias (s).

**All tests (the headline):**

| Class | n | before | after |
|---|---|---|---|
| **ALL** | 286 | 0.2196, +0.0049 | **0.2217, −0.0410** |
| adventure | 15 | 0.2522, −0.179 | 0.2727, −0.224 |
| big-road-1100+ | 9 | 0.1976, +0.106 | 0.1787, +0.074 |
| commuter-sub150 | 8 | 0.2176, −0.181 | 0.2618, −0.259 |
| cruiser-1300+ | 4 | 0.1828, −0.183 | 0.2203, −0.220 |
| cruiser-700-1300 | 10 | 0.2890, +0.054 | 0.2790, +0.006 |
| entry-150-200 | 11 | 0.2969, +0.091 | 0.2600, +0.013 |
| entry-200-300 | 16 | 0.2139, +0.075 | 0.2049, +0.001 |
| litre-sport-195+ | 24 | 0.2095, −0.082 | 0.2276, −0.113 |
| litre-sport-600-1000 | 81 | 0.1779, +0.032 | 0.1757, −0.003 |
| mid-twin-300-500 | 12 | 0.2659, −0.072 | 0.2848, −0.135 |
| mid-twin-500-700 | 10 | 0.4069, −0.013 | 0.3983, −0.067 |
| single-300-500 | 22 | 0.3503, +0.021 | 0.3546, −0.049 |
| small-i4-screamer | 2 | 0.1383, +0.138 | 0.1281, +0.056 |
| sport-twin-600-1300 | 50 | 0.1734, +0.004 | 0.1772, −0.036 |
| touring | 5 | 0.1771, +0.138 | 0.1814, +0.103 |
| two-stroke | 7 | 0.3081, +0.199 | 0.2861, +0.154 |

**Without the road-logger sources** (inSella, Otomotif, GridOto and OtoRider
tests dropped; a bike with other tests is scored on those):

| Class | n | before | after |
|---|---|---|---|
| **ALL** | 214 | 0.1954, +0.0408 | **0.1936, +0.0007** |
| adventure | 6 | 0.2081, −0.146 | 0.2476, −0.205 |
| commuter-sub150 | 1 | 0.3089, −0.309 | 0.3781, −0.378 |
| cruiser-1300+ | 3 | 0.2363, −0.134 | 0.2427, −0.170 |
| cruiser-700-1300 | 9 | 0.3097, −0.037 | 0.3095, −0.083 |
| entry-150-200 | 6 | 0.2492, +0.249 | 0.1737, +0.174 |
| entry-200-300 | 10 | 0.2767, +0.146 | 0.2573, +0.071 |
| litre-sport-600-1000 | 75 | 0.1661, +0.041 | 0.1641, +0.008 |
| mid-twin-300-500 | 7 | 0.2990, +0.046 | 0.2996, −0.020 |
| mid-twin-500-700 | 5 | 0.3026, +0.295 | 0.2714, +0.241 |
| single-300-500 | 10 | 0.3789, +0.183 | 0.3683, +0.112 |
| sport-twin-600-1300 | 38 | 0.1304, +0.025 | 0.1330, −0.014 |
| touring | 4 | 0.2235, +0.176 | 0.2160, +0.145 |

The classes without logger tests (big-road, litre-sport-195+, small-i4 and
two-stroke) are the same in both tables.

**What it shows.**

* Every bike but the five above gets quicker: median −0.048 s, at most
  −0.10 s. The change is largest below 500 cc (median −0.080 s below 200 cc and
  −0.068 s at 200-499 cc) and about −0.04 s above 500 cc. The 60 ft barely
  moves (median −1 ms), because the launch is grip- and wheelie-limited and
  the gain comes after the clutch locks.
* On the tests without the road-logger offset, the error falls from 0.1954 to
  0.1936 s, and the bias goes from +0.041 to +0.001 s. The headline worsens,
  from 0.2196 to 0.2217 s, because the road-logger sources already ran slower
  than the sim. That is their known quick offset past 100 m
  (`reports/logger_splits_2026_12.md`), and it grows as the sim gets quicker.
  Seven of the 8 commuters and 9 of the 15 adventure bikes are scored on
  logger tests alone.
* Some classes that were already quick on non-logger tests get quicker. These
  are adventure (6), litre-sport-195+ (24), cruiser-1300+ (3) and mid-twin
  300-500. The physics is right, so whatever made them quick was hidden by the
  phantom mass: power, drag or mass data in those classes. Nothing is fitted
  to absorb it.
* The trap error goes from 3.74 to 3.78 km/h, and the trap bias from −0.35 to
  +0.15 km/h. Top speed is unchanged (9.7 km/h, bias +2.6), because inertia
  does not set it.

## 5. The launch constant, held out

`LAUNCH_WHEELIE_CONTROL` was set with the extra mass in place, so it was
scanned again. The 286 scored bikes were split into two folds by a hash of
the bike, and each fold's best value was scored on the other fold. Cells
give weighted MAE and bias (s).

| W | all | fold 0 | fold 1 | no logger: all | fold 0 | fold 1 |
|---|---|---|---|---|---|---|
| 0.76 | 0.2334, +0.029 | 0.2255 | 0.2407 | 0.2101, +0.090 | 0.2001 | 0.2197 |
| 0.78 | 0.2232, −0.008 | 0.2115 | 0.2341 | 0.1963, +0.044 | 0.1829 | 0.2092 |
| 0.79 | **0.2216**, −0.025 | **0.2092** | 0.2332 | 0.1939, +0.023 | **0.1804** | 0.2068 |
| **0.80** | 0.2217, −0.041 | 0.2096 | **0.2329** | **0.1937, +0.002** | 0.1819 | 0.2052 |
| 0.81 | 0.2231, −0.056 | 0.2122 | 0.2332 | 0.1955, −0.017 | 0.1862 | **0.2044** |
| 0.82 | 0.2260, −0.071 | 0.2163 | 0.2350 | 0.1990, −0.036 | 0.1920 | 0.2058 |
| 0.84 | 0.2336, −0.099 | 0.2257 | 0.2410 | 0.2089, −0.072 | 0.2055 | 0.2122 |

* **All tests.** Fold 0 picks 0.79, which scores 0.2332 on fold 1 against
  0.2329 at 0.80. Fold 1 picks 0.80.
* **Without the logger tests.** Fold 0 picks 0.79, which scores 0.2068 on
  fold 1 against 0.2052 at 0.80. Fold 1 picks 0.81, which scores 0.1862 on
  fold 0 against 0.1819 at 0.80.
* **Result.** Neither fold's own choice beats 0.80 on the other fold, and the
  full minimum of the no-logger view sits at 0.80. **The constant stays
  0.80.** With the old crank-speed basket the same scan put the minimum at
  0.81 (all 0.2191; no logger 0.1949). The extra mass had been pulling the
  constant up slightly. The fix brings the minimum back onto the shipped
  value, with no retune.

## 6. Reference bikes

| Reference | before | after | published |
|---|---|---|---|
| GSX-R 1000 K5 | 10.0941 s | **10.0798 s** | 9.79 s @ 148.4 mph (Sport Rider 5/05) |
| YZF-R1 4C8 | 10.1380 s | **10.1155 s** | 9.86 s @ 147.0 mph (Sport Rider 3/07) |
| Hayabusa Gen1 | 10.1133 s | **10.0834 s** | 9.86 s @ 145.80 mph (Cycle World 6/99) |

The three now run 0.29, 0.26 and 0.22 s slower than their tests (they were
0.30, 0.28 and 0.25), with traps 0.4, 4.5 and 1.6 km/h low. Pins were updated
in `scripts/check_baselines.py`, docs, site pages and the tests that pin the
moved values. Those tests are:

* the wet K5 converged-cap pin, re-measured at 0-4 refinement passes:
  11.8897 / 12.7005 / 12.9939 / 13.0889 / 13.1187 s;
* the round-2 knob goldens;
* `ROUND2_KNOBS_TODAY`;
* the two-stroke and no-silent-failure bands.

Recorded as `reports/acc_final_2026_12_15_clutch_basket.json`, with
ALLOW_REGRESSION: the physics is right, and the headline is 0.002 s worse
only through the logger sources' known offset.

`reports/build_validation_2026_12.json` was regenerated: the stock and build
times move 0.01 to 0.04 s quicker, and no finding of
`reports/mod_audit_2026_12.md` section 15 changes.

## 7. Leads

1. **Harley-Davidson Road Glide 2023 gearing is a placeholder.** The Tier-1
   lookup gives gears 3.627 … 0.840 with primary 1.000, so the overall 1st is
   7.04 and the overall 6th 1.63. H-D prints overall ratios: 9.311 … 2.79 for
   the M8 117 Softails. The bike is unscored. Its sibling Softails are sourced
   from H-D spec sheets, and the Road Glide needs its own.
2. **Litre engine inertia.** The importer formula's 0.040 calibration point
   is uncited, and the one measured sport-bike value found is 0.016. A second
   measured value is needed before anything moves.
3. **Gearbox-side inertia is not modelled.** That covers the clutch hub, the
   steel plates, the input and output shafts and the gears. A per-gear term
   would need component data that was not found.
4. **The quick classes on non-logger tests** (adventure, litre-sport-195+,
   cruiser-1300+) now show their data error without the phantom mass to hide
   it.
5. **Scooters.** The two catalog scooters (Aerox 155, NTorq 125) are
   simulated as five-speed geared bikes with a placeholder primary, not as a
   CVT. Neither is scored.
