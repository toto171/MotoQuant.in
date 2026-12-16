# Which limit binds at the launch (December 2026)

Coordinator brief, 16 December 2026, after the Ténéré 700 and Tuareg 660
finding (`reports/engine_ratings_2026_12.md`, section 11). The brief asked
three things. First, which limit binds at the launch for each scored
adventure bike: grip, wheelie or the engine. Second, if the slow bikes are
grip-bound and the others are not, whether grip by OEM tyre type, with
sourced values, improves the class held out. Third, the same table for the
weakest classes by their gap to the noise floor.

Nothing in the simulator or the catalog changed. This is a record of what
binds and of a negative result.

## 1. Method

Every scored bike is simulated stock, timed from first motion, on main at
b5312eb (headline 0.2198 s over 282). The run uses the Python engine, which
is bit-identical to the native one. Each step up to 100 km/h is labelled by
what holds the drive force:

- **grip**: the drive force equals the rear tyre's peak force (`traction_pct`
  at 100).
- **wheelie**: the net acceleration equals the wheelie ceiling
  (`max_accel_before_wheelie`). While the launch clutch slips it is held at
  0.80 of that ceiling (`LAUNCH_WHEELIE_CONTROL`).
- **engine/clutch**: neither cap is reached, so the engine through the clutch
  and gearing delivers less than the tyre or the wheelie limit could take.

"Binds first" is the label that holds most of the first second. The shares
are fractions of the time to 100 km/h, with shift steps left out. Three
held-out sensitivities give the 400 m change from first motion:

- the bike's grip x1.13 (1.15 to 1.30);
- the launch wheelie margin at 1.0 instead of 0.80;
- the whole torque curve +5 %.

"Error" is the scored delta (sim minus test, weighted test mean) from the
sweep, and "Weight" is the row weight.

## 2. Adventure bikes

All 24 scored bikes of category adventure, whichever class scores them:

| Bike | Class | Test | Error (s) | Weight | Grip | Binds first | Share of 0-100 km/h: grip / wheelie / engine | Grip +13 % | Launch margin 1.0 | Power +5 % |
|---|---|---|---:|---:|---:|---|---|---:|---:|---:|
| Royal Enfield Himalayan 450 2024 | single-300-500 | inSella | +0.47 | 1.0 | 1.15 | engine/clutch | 0.00 / 0.00 / 0.97 | -0.03 | +0.00 | -0.26 |
| KTM 390 Adventure 2020 | single-300-500 | inSella | +0.40 | 1.0 | 1.15 | engine/clutch | 0.05 / 0.04 / 0.88 | -0.04 | -0.00 | -0.20 |
| CFMoto 450MT 2024 | mid-twin-300-500 | inSella | -0.04 | 1.0 | 1.15 | engine/clutch | 0.01 / 0.00 / 0.95 | -0.03 | +0.00 | -0.22 |
| Royal Enfield Scram 411 2022 | single-300-500 | inSella | -0.19 | 1.0 | 1.15 | engine/clutch | 0.00 / 0.00 / 0.98 | -0.02 | +0.00 | -0.32 |
| Royal Enfield Himalayan 411 2016 | single-300-500 | inSella | -0.37 | 1.0 | 1.15 | engine/clutch | 0.00 / 0.00 / 0.98 | -0.02 | +0.00 | -0.32 |
| BMW G310GS 2017 | single-300-500 | Otomotif | -0.48 | 1.0 | 1.15 | engine/clutch | 0.00 / 0.00 / 0.97 | -0.02 | +0.00 | -0.28 |
| Moto Guzzi V85 TT 2019 | adventure | inSella | -1.01 | 1.0 | 1.15 | engine/clutch | 0.08 / 0.00 / 0.90 | -0.03 | +0.00 | -0.21 |
| Yamaha Tenere 700 2019 | mid-twin-500-700 | inSella | +0.46 | 1.0 | 1.15 | grip | 0.52 / 0.00 / 0.44 | -0.31 | -0.01 | -0.15 |
| Aprilia Tuareg 660 2022 | mid-twin-500-700 | inSella | +0.41 | 1.0 | 1.15 | grip | 0.55 / 0.00 / 0.40 | -0.24 | -0.02 | -0.14 |
| Suzuki V-Strom 650 (DL650) 2012 | mid-twin-500-700 | MCN (US) | +0.21 | 0.7 | 1.15 | grip | 0.49 / 0.00 / 0.47 | -0.23 | +0.00 | -0.15 |
| Suzuki V-Strom 800DE 2023 | adventure | inSella | +0.13 | 1.0 | 1.15 | grip | 0.50 / 0.00 / 0.45 | -0.15 | -0.01 | -0.14 |
| BMW R 1300 GS 2024 | adventure | inSella | +0.09 | 1.0 | 1.15 | grip | 0.56 / 0.34 / 0.08 | -0.10 | -0.04 | -0.09 |
| BMW R1200GS 2013 | adventure | Sport Rider | +0.08 | 1.0 | 1.15 | grip | 0.59 / 0.08 / 0.30 | -0.11 | -0.02 | -0.12 |
| Honda XL750 Transalp 2023 | adventure | inSella | -0.01 | 1.0 | 1.15 | grip | 0.55 / 0.09 / 0.34 | -0.11 | -0.01 | -0.12 |
| BMW R 1250 GS 2019 | adventure | derived | -0.12 | 0.1 | 1.15 | grip | 0.87 / 0.00 / 0.10 | -0.22 | -0.03 | -0.10 |
| Triumph Tiger 900 Rally 2020 | adventure | inSella | -0.14 | 1.0 | 1.15 | grip | 0.48 / 0.15 / 0.34 | -0.10 | -0.02 | -0.13 |
| Suzuki V-Strom 1050 2020 | adventure | inSella | -0.20 | 1.0 | 1.15 | grip | 0.71 / 0.00 / 0.26 | -0.14 | -0.00 | -0.12 |
| Ducati DesertX 2022 | adventure | MotoStatz | -0.23 | 1.0 | 1.15 | grip | 0.70 / 0.00 / 0.28 | -0.24 | -0.02 | -0.11 |
| BMW F850GS 2018 | adventure | inSella | -0.45 | 1.0 | 1.15 | grip | 0.61 / 0.00 / 0.37 | -0.20 | -0.01 | -0.13 |
| Honda X-ADV 750 2021 | adventure | inSella | -0.46 | 1.0 | 1.15 | grip | 0.32 / 0.00 / 0.62 | -0.18 | -0.01 | -0.15 |
| BMW S1000XR 2020 | adventure | inSella | -0.05 | 1.0 | 1.32 | wheelie | 0.10 / 0.63 / 0.28 | -0.03 | -0.36 | -0.09 |
| Kawasaki Versys 650 2015 | mid-twin-500-700 | aggregator | -0.07 | 0.5 | 1.15 | wheelie | 0.11 / 0.34 / 0.51 | -0.06 | -0.03 | -0.15 |
| KTM 790 Adventure 2019 | adventure | derived | -0.15 | 0.1 | 1.15 | wheelie | 0.13 / 0.38 / 0.44 | -0.09 | -0.09 | -0.14 |
| Ducati Multistrada V4 2021 | adventure | MotoStatz | -0.38 | 1.0 | 1.32 | wheelie | 0.34 / 0.58 / 0.05 | -0.10 | -0.28 | -0.08 |

Thirteen bikes are grip-bound at the launch, four wheelie-bound and seven
engine-bound.

- **Grip-bound (13).** These are all twins or boxers of 58-145 hp on the
  class default grip of 1.15. Their weighted mean error is -0.015 s, with a
  weighted mean |error| of 0.240 s and a spread (sd) of 0.29 s. The slow
  ones are grip-bound, and so are the quick ones:
  - slow: Ténéré 700 +0.46, Tuareg 660 +0.41, V-Strom 650 +0.21,
    V-Strom 800DE +0.13;
  - quick: F850GS -0.45, X-ADV -0.46, DesertX -0.23, V-Strom 1050 -0.20,
    Tiger 900 Rally -0.14.

  Grip sensitivity hardly separates them. The three most grip-sensitive
  bikes are the Ténéré, the Tuareg and the DesertX (-0.24 to -0.31 s at
  1.30), and they sit at +0.46, +0.41 and -0.23. Across the 13 the
  correlation between error and grip sensitivity is -0.31.
- **Wheelie-bound (4).** The S1000XR and Multistrada V4 are on the sport
  grip given from 162 hp (1.32); the Versys 650 and 790 Adventure have
  shorter wheelbases. Here the launch margin is what binds: at 1.0 it takes
  0.36 and 0.28 s off the S1000XR and the Multistrada.
- **Engine/clutch-bound (7).** These are the 24-43 hp singles, the 450MT and
  the V85 TT. Grip and wheelie limits are worth at most 0.04 s on them. The
  largest adventure error, the V85 TT at -1.01 s, is engine-bound: about
  24 % less power would match its test.

**The brief's condition does not hold.** The slow bikes are grip-bound, but
so are the bikes that run quick, at the same default grip. Grip per bike
would have to go up for the Ténéré and Tuareg and down for the F850GS,
X-ADV and DesertX.

**Grip by OEM tyre type was not tested, because no grip value is sourced.**
The mod audit lists the tyre table's grip values as estimates with no
source (`reports/mod_audit_2026_12.md`, sections 1 and 10: confidence
0.5-0.65). The catalog's OEM tyre rows are placeholders. For example, the
Ténéré 700 and Tuareg 660 are listed on a "Battlax" sport tyre at 1.35. The
stock simulation does not read those rows; only the tyre swap does, as a
ratio. Values by tyre type would therefore have to be chosen, and choosing
them against these times is the tuning the brief rules out.

**One common grip value for the grip-bound group does not help either.** A
linear fit on the 13 grip-bound bikes, using each bike's own grip
sensitivity, finds a best common step of x1.095. In sample it lowers the
weighted |error| from 0.240 to 0.234 s. Left one bike out at a time it
raises it to 0.33 s. The group's bias is already near zero (-0.015 s); its
error is spread between bikes, not offset as a class. This agrees with the
physics-core pass, where one grip scale on top of every class gained
0.002 s at most, with adventure worse (`reports/physics_core_2026_12.md`).

Verdict: nothing changes. The class default grip is not hiding a per-bike
difference that the launch can show. Bikes on the same grip, grip-bound in
the same way, sit 0.9 s apart.

## 3. The weakest classes by gap to the noise floor

By gap to the noise floor (recorded baseline, with the source-period term),
the weakest classes are mid twins 500-700 (0.280 s, 10 bikes) and singles
300-500 (0.204 s, 21 bikes). Adventure is sixth (0.122 s).

**Mid twins 500-700** (weighted |error| 0.390 s):

| Bike | Class | Test | Error (s) | Weight | Grip | Binds first | Share of 0-100 km/h: grip / wheelie / engine | Grip +13 % | Launch margin 1.0 | Power +5 % |
|---|---|---|---:|---:|---:|---|---|---:|---:|---:|
| Royal Enfield Shotgun 650 2024 | mid-twin-500-700 | derived | +0.69 | 0.1 | 1.20 | engine/clutch | 0.00 / 0.00 / 0.97 | -0.02 | +0.00 | -0.27 |
| Royal Enfield Classic 650 2025 | mid-twin-500-700 | derived | +0.42 | 0.1 | 1.20 | engine/clutch | 0.00 / 0.00 / 0.97 | -0.02 | +0.00 | -0.27 |
| Royal Enfield Super Meteor 650 2023 | mid-twin-500-700 | inSella | -0.23 | 1.0 | 1.20 | engine/clutch | 0.00 / 0.00 / 0.97 | -0.02 | +0.00 | -0.27 |
| Benelli 502C 2020 | mid-twin-500-700 | inSella | -0.62 | 1.0 | 1.20 | engine/clutch | 0.00 / 0.00 / 0.97 | -0.02 | +0.00 | -0.26 |
| Benelli Leoncino 500 2018 | mid-twin-500-700 | inSella | -0.80 | 1.0 | 1.30 | engine/clutch | 0.00 / 0.00 / 0.96 | -0.02 | +0.00 | -0.25 |
| Yamaha Tenere 700 2019 | mid-twin-500-700 | inSella | +0.46 | 1.0 | 1.15 | grip | 0.52 / 0.00 / 0.44 | -0.31 | -0.01 | -0.15 |
| Aprilia Tuareg 660 2022 | mid-twin-500-700 | inSella | +0.41 | 1.0 | 1.15 | grip | 0.55 / 0.00 / 0.40 | -0.24 | -0.02 | -0.14 |
| Suzuki V-Strom 650 (DL650) 2012 | mid-twin-500-700 | MCN (US) | +0.21 | 0.7 | 1.15 | grip | 0.49 / 0.00 / 0.47 | -0.23 | +0.00 | -0.15 |
| Kawasaki Vulcan S 2015 | mid-twin-500-700 | MotoStatz | +0.07 | 1.0 | 1.20 | grip | 0.34 / 0.00 / 0.61 | -0.07 | +0.00 | -0.17 |
| Kawasaki Versys 650 2015 | mid-twin-500-700 | aggregator | -0.07 | 0.5 | 1.15 | wheelie | 0.11 / 0.34 / 0.51 | -0.06 | -0.03 | -0.15 |

| Binds first | Bikes | Weighted mean | Weighted mean abs | Share of class abs error |
|---|---:|---:|---:|---:|
| grip | 4 | +0.293 | 0.293 | 38 % |
| wheelie | 1 | -0.072 | 0.072 | 1 % |
| engine/clutch | 5 | -0.482 | 0.552 | 61 % |

**Singles 300-500** (weighted |error| 0.348 s):

| Bike | Class | Test | Error (s) | Weight | Grip | Binds first | Share of 0-100 km/h: grip / wheelie / engine | Grip +13 % | Launch margin 1.0 | Power +5 % |
|---|---|---|---:|---:|---:|---|---|---:|---:|---:|
| Bajaj Pulsar NS400Z 2024 | single-300-500 | derived | +0.48 | 0.1 | 1.15 | engine/clutch | 0.00 / 0.00 / 0.97 | -0.02 | +0.00 | -0.27 |
| Royal Enfield Himalayan 450 2024 | single-300-500 | inSella | +0.47 | 1.0 | 1.15 | engine/clutch | 0.00 / 0.00 / 0.97 | -0.03 | +0.00 | -0.26 |
| Royal Enfield Guerrilla 450 2024 | single-300-500 | inSella | +0.42 | 1.0 | 1.15 | engine/clutch | 0.00 / 0.00 / 0.97 | -0.03 | +0.00 | -0.26 |
| KTM 390 Adventure 2020 | single-300-500 | inSella | +0.40 | 1.0 | 1.15 | engine/clutch | 0.05 / 0.04 / 0.88 | -0.04 | -0.00 | -0.20 |
| Honda CB350RS 2021 | single-300-500 | inSella | +0.09 | 1.0 | 1.15 | engine/clutch | 0.00 / 0.00 / 0.97 | -0.02 | +0.00 | -0.31 |
| TVS Apache RR 310 2018 | single-300-500 | aggregator | +0.02 | 0.5 | 1.15 | engine/clutch | 0.00 / 0.00 / 0.99 | -0.01 | +0.00 | -0.31 |
| Royal Enfield Meteor 350 2020 | single-300-500 | Otomotif | -0.03 | 1.0 | 1.20 | engine/clutch | 0.00 / 0.00 / 0.98 | -0.01 | +0.00 | -0.36 |
| Royal Enfield Scram 411 2022 | single-300-500 | inSella | -0.19 | 1.0 | 1.15 | engine/clutch | 0.00 / 0.00 / 0.98 | -0.02 | +0.00 | -0.32 |
| Royal Enfield Hunter 350 2022 | single-300-500 | inSella | -0.27 | 1.0 | 1.15 | engine/clutch | 0.00 / 0.00 / 0.98 | -0.02 | +0.00 | -0.34 |
| TVS Apache RTR 310 2024 | single-300-500 | derived | -0.34 | 0.1 | 1.15 | engine/clutch | 0.00 / 0.00 / 0.97 | -0.02 | +0.00 | -0.28 |
| Royal Enfield Himalayan 411 2016 | single-300-500 | inSella | -0.37 | 1.0 | 1.15 | engine/clutch | 0.00 / 0.00 / 0.98 | -0.02 | +0.00 | -0.32 |
| BMW G310GS 2017 | single-300-500 | Otomotif | -0.48 | 1.0 | 1.15 | engine/clutch | 0.00 / 0.00 / 0.97 | -0.02 | +0.00 | -0.28 |
| Yamaha SR400 2014 | single-300-500 | inSella | -1.24 | 1.0 | 1.20 | engine/clutch | 0.00 / 0.00 / 0.97 | -0.02 | +0.00 | -0.32 |
| KTM RC 390 2022 | single-300-500 | MotoStatz | +0.61 | 1.0 | 1.15 | wheelie | 0.07 / 0.21 / 0.69 | -0.04 | -0.01 | -0.18 |
| KTM 390 Duke Gen 3 2024 | single-300-500 | MotoStatz | +0.48 | 1.0 | 1.15 | wheelie | 0.08 / 0.19 / 0.67 | -0.05 | -0.07 | -0.18 |
| Triumph Speed 400 2023 | single-300-500 | inSella | -0.05 | 1.0 | 1.15 | wheelie | 0.07 / 0.16 / 0.72 | -0.08 | -0.04 | -0.20 |
| KTM Duke 390 2017 | single-300-500 | MCN (US) | -0.05 | 1.0 | 1.15 | wheelie | 0.08 / 0.21 / 0.67 | -0.05 | -0.09 | -0.18 |
| Husqvarna Vitpilen 701 2018 | single-300-500 | aggregator | -0.17 | 0.5 | 1.40 | wheelie | 0.06 / 0.40 / 0.48 | -0.03 | -0.27 | -0.14 |
| KTM 690 Duke R 2012 | single-300-500 | aggregator | -0.18 | 0.5 | 1.40 | wheelie | 0.00 / 0.42 / 0.53 | -0.02 | -0.26 | -0.15 |
| KTM Duke 390 2013 | single-300-500 | inSella | -0.23 | 1.0 | 1.15 | wheelie | 0.08 / 0.22 / 0.66 | -0.05 | -0.08 | -0.18 |
| Husqvarna 701 Supermoto 2016 | single-300-500 | aggregator | -0.66 | 0.5 | 1.40 | wheelie | 0.04 / 0.43 / 0.48 | -0.03 | -0.27 | -0.14 |

| Binds first | Bikes | Weighted mean | Weighted mean abs | Share of class abs error |
|---|---:|---:|---:|---:|
| wheelie | 8 | +0.038 | 0.296 | 32 % |
| engine/clutch | 13 | -0.110 | 0.380 | 68 % |

In both classes most of the error is on bikes that are engine-bound from
the launch. For them grip and the wheelie limit are worth 0.01-0.03 s, so
the launch model is not the lever. For each such bike, the power change
that would match its test, from the +5 % sensitivity, is:

| Bike | Error (s) | Power to match the test |
|---|---:|---:|
| Yamaha SR400 2014 | -1.24 | -19 % |
| Moto Guzzi V85 TT 2019 (adventure) | -1.01 | -24 % |
| Benelli Leoncino 500 2018 | -0.80 | -16 % |
| Benelli 502C 2020 | -0.62 | -12 % |
| BMW G310GS 2017 | -0.48 | -9 % |
| Royal Enfield Himalayan 450 2024 | +0.47 | +9 % |
| Royal Enfield Guerrilla 450 2024 | +0.42 | +8 % |
| KTM 390 Adventure 2020 | +0.40 | +10 % |

None of these is a power figure: the error could equally be mass, drag,
gearing or the test. The two Benelli 500 twins share one engine and both
are quick on inSella by 0.6-0.8 s. The two Royal Enfield 452 cc singles are
both slow on inSella by 0.4-0.5 s.

Wheelie-bound singles are the KTM 373/399 cc family, the 690/701 singles and
the Speed 400. Here the launch margin binds. The RC 390 (+0.61) and 390
Duke Gen 3 (+0.48), both on MotoStatz Dragy runs, are slow, while the two
Duke 390 rows sit at -0.05 and -0.23 s. Grip binds on no single.

## 4. Leads

- Engine-bound engine pairs that miss in the same direction on the same
  source:
  - Benelli 500 twin, quick: Leoncino 500 -0.80, 502C -0.62. The TRK 502
    shares the engine but scores no test.
  - Royal Enfield 452 cc single, slow: Himalayan 450 +0.47, Guerrilla 450
    +0.42.

  Check each pair's rating, kerb and gearing against the maker's documents
  first, and inSella's dyno where it prints one. Checked in section 6:
  no catalog figure is wrong; each test bike's wheel power explains the
  direction of its error.
- SR400 (-1.24) and V85 TT (-1.01): the two largest engine-bound errors.
  Rating, gearing and weight are sourced on both (SR400 in
  `reports/engine_ratings_2026_12.md`; V85 TT in the adventure audit, PR 301, open).
- Adventure tyre grip on tarmac: a sourced figure per tyre (for example dry
  braking deceleration from a tyre test) would be needed before any grip by
  tyre type can be tested.

## 5. How to reproduce

The harness was a scratch script; it is not in the repository. To rebuild
it, run `MotoQuantEngine` (not the native engine) on `spec_to_bike_config`
for each bike that `phys_weighted_sweep.scored_deltas` scores, with
`rollout_m=0.0`. Label each step as in section 1, comparing `r.a * G`
against `max_accel_before_wheelie(v, t, F_drag)` x `launch_wheelie_margin`,
and against the full ceiling. For the sensitivities:

- multiply `cfg.tires.mu_peak` by 1.13;
- set `engine.launch_wheelie_margin = 1.0` before `run`;
- scale `cfg.engine.dyno_curve.torque_nm` by 1.05.

## 6. Follow-up: the Benelli 500 twins and the Royal Enfield 452 singles

The leads in section 4 were checked in this order: the low-rpm part of the
curve, primary and first-gear ratios, launch rpm and clutch, weight as
tested, and published wheel dynos. No catalog figure is wrong against a
maker document, so nothing changed. Simulated times are on the reference
day from first motion; "speed at 1,000 m" is the sim's speed at the end of
its 1,000 m run, while inSella's top speed is the bike's maximum.

| Bike | Source | 0-100 km/h | 0-400 m | 0-1000 m | Speed (km/h) |
|---|---|---|---|---|---|
| Leoncino 500 | sim | 5.70 | 14.25 | 27.65 | 169 at 1,000 m |
| | inSella 2018 | 6.3 | 15.05 | 29.9 | 154 top speed |
| 502C | sim | 6.09 | 14.58 | 28.67 | 159 at 1,000 m |
| | inSella 2020 | 6.5 | 15.2 | 29.9 | 159.7 top speed |
| Himalayan 450 | sim | 6.60 | 15.07 | 29.66 | 154 at 1,000 m |
| | inSella 2024 | 6.1 | 14.6 | 29.4 | 156.5 top speed |
| | Autocar India | 6.35 | | | |
| Guerrilla 450 | sim | 6.45 | 14.92 | 29.17 | 158 at 1,000 m |
| | inSella | 5.8 | 14.5 | 28.6 | 165.2 top speed |
| | Autocar India, damp | 6.59 | | | |
| | Autocar India, Apex, dry | 6.34 | | | |

**Low-rpm curve.** The synthetic curve ramps torque down below 0.6 x the
peak-torque rpm: the RE 452 single has 6.9 Nm at 2,000 rpm and 22.9 Nm at
3,000 rpm against 40 Nm at its peak. Autocar India's in-gear roll-ons show
that is too weak. Integrating the sim's own curve, mass, gearing and drag in
one gear gives, for the Guerrilla 450:

| Roll-on | Engine rpm | Sim curve | Autocar, damp (12 Jun 2025) | Autocar, Apex, dry (10 Oct 2026) |
|---|---|---|---|---|
| 20-50 km/h, 2nd | 2,130-5,330 | 3.04 s | 2.13 s | 1.98 s |
| 30-70 km/h, 3rd | 2,480-5,800 | 4.20 s | 3.55 s | 2.78 s |
| 50-80 km/h, 4th | 3,330-5,320 | 3.45 s | 3.44 s | 3.38 s |

From 3,300 rpm the curve and the test agree; below 3,000 rpm the curve has
too little torque. A standing start never runs there: the launch holds the
engine at its peak-torque rpm while the clutch slips, and the lowest rpm in
any of the four 1,000 m runs is 5,500 (RE) or 6,000 (Benelli). Removing the
ramp leaves every 0-100 km/h and 0-400 m time unchanged to the millisecond.
So the low-rpm shape costs no scored time; it matters only to in-gear
acceleration, which no benchmark scores.

**Gearing.** Both RE bikes take primary, gearbox and sprockets from their
owner's manuals (`sourced_gearing.py`). The Benelli 500 twins have no maker
gearing document in the catalog. The Leoncino 500's set in
`gear_ratios.py` is the QJ SRK 400's, and the 502C has its own set on the
500-800 cc twin band primary (2.05). Benelli's Leoncino 500 owner's manual
and the MY 2021 Leoncino 500 and TRK 502 X technical sheets print no
ratios. The TRK 502 and 502C service manuals are on hosts this project does
not use (one is blocked, one answers with bot protection). Scaling the
overall gearing by 0.9 or 1.1 moves the 0-400 m time by 0.04-0.13 s, so
gearing cannot explain -0.62 or -0.80 s.

**Launch rpm and clutch.** Moving the launch floor from the peak-torque rpm
to 5,000, 6,500 or 7,500 rpm changes 0-400 m by at most 0.10 s, and the
stock floor is the quickest of the four on every bike. Not the lever.

**Weight as tested.** The catalog carries each maker's kerb weight
(Himalayan 450 196 kg, Guerrilla 450 185 kg, Leoncino 500 207 kg, 502C
216 kg). Cycle World weighed its Himalayan 450 at 441 lb (200 kg) on its
scales. inSella's scale figures sit 5-8 kg under kerb for three of the four,
fuel unstated, and are not used (`reports/insella_tests_2026_12.md`).

**Wheel dynos.** Cycle World measured the Himalayan 450 at 37.44 hp at
7,700 rpm and 27.38 lb-ft (37.1 Nm) at 5,840 rpm on its Dynojet 250i
(cycleworld.com, 6 Feb 2025); the chart is an image only, so no curve can
be taken from it. inSella's own dynos, against the sim's wheel power for
each catalog row:

| Bike | Sim wheel hp | inSella wheel | Ratio | Cycle World |
|---|---|---|---|---|
| Leoncino 500 | 42.9 | 40.9 CV (40.3 hp) | 0.94 | |
| 502C | 43.8 | 41.4 CV (40.8 hp) | 0.93 | |
| Himalayan 450 | 35.0 | 37.6 CV (37.1 hp) | 1.06 | 37.44 hp (1.07) |
| Guerrilla 450 | 34.3 | 38.1 CV (37.6 hp) | 1.10 | |

The direction of every error follows its test bike's power: the RE singles
make 6-10 % more at the wheel than the sim gives them and the sim is slow,
the Benelli twins 6-7 % less and the sim is quick. A +5 % torque step is
worth -0.26 s at 400 m on all four, so the dyno gap covers most or all of
the RE error and 40-60 % of the Benelli error. Most of what is left on the
Leoncino grows past 400 m: its sim passes inSella's 154 km/h top speed
before 1,000 m.

It is not applied. Cycle World timed no run of the Himalayan 450, so there
is no Cycle World row to carry the reading the way the Cycle World dyno
rows do. Put on inSella's row, it would be another test's bike as a row
condition, and it reads the same as inSella's own dyno of the test bike.
inSella's dyno is not a row condition (`reports/insella_tests_2026_12.md`,
`reports/insella_tests_batch2_2026_12.md`): it reads 0.82-1.03 of the
makers' claims, and a held-out trial on the 55 inSella rows with a dyno
reading (15 Dec 2026) cut the mean error only from 0.319 to 0.307 s with
the spread unchanged. It helped the Leoncino and 502C there too. One bike
on which two dynos agree does not change that.

**Two road tests of one model disagree as much as the sim does.** On
0-100 km/h inSella is 0.25 s quicker than Autocar India on the Himalayan
450 and 0.54 s quicker on the Guerrilla 450 (Autocar's dry Apex run). The
sim is 0.25 and 0.11 s slower than Autocar and 0.50 and 0.65 s slower than
inSella. Autocar prints no 400 m time, so its runs cannot be benchmark rows.

Every sourced figure in this section (the Cycle World dyno and weight, both
Autocar Guerrilla 450 tables and the Autocar 0-100 km/h list) was read
twice, the second time blind.

**Leads.**
- The low-rpm ramp in `_synthetic_torque_curve` (`defaults.py`): too weak
  below about 3,000 rpm on the RE 452 single by Autocar's roll-ons. It
  moves no scored time; it would matter to any in-gear or roll-on output.
- A Benelli 500 twin gearbox document (TRK 502 or 502C service manual,
  or a parts catalogue with tooth counts) from a host the project uses.
- Leoncino 500 drag: CdA 0.426 against the 502C's 0.528, and the sim passes
  the test bike's top speed before 1,000 m. Neither figure is sourced.
