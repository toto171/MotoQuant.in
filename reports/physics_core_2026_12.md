# Physics core: tyre slip and one launch constant (December 2026)

Three changes to the run loop and one constant replace the thirteen launch
numbers that were fitted class by class in the 2026-11 epoch. On the 262
benchmarked runs the weighted quarter-mile error goes from 0.2434 s to
0.2362 s, the trap-speed error from 6.19 to 5.28 km/h, and the top-speed
error from 12.5 to 11.4 km/h. Eight classes are closer to their published
times and eight are further away. The three pinned reference times move by
design.

Everything here is measured with the shipped code on the catalog as it stands
after PR #191 (537 bikes). The sweep is
`reports/acc_final_2026_12_01_physics_core.json`; the one before it is
`reports/acc_final_2026_12_01_gearing_b8.json`.

## What was wrong

The sweep before this change had two faults that no class knob could fix.

- **Trap speeds were high everywhere.** The weighted trap bias was +3.88 km/h
  (+2.0 %), and it was positive in 14 of the 16 classes. The engine was geared
  straight to the road: a driven tyre was assumed to roll without slip, so
  every watt at the wheel became thrust.
- **The launch was fitted class by class.** Twelve profiles carried their own
  `wheelie_margin` (0.66 to 0.74 of the wheelie ceiling, held from rest to
  the 60-ft line) and the sport twins also carried a clutch-dump rpm
  (`launch_rpm_factor` 0.475). Each number was chosen to centre its class on
  the benchmarks. They did not describe anything that differs between a
  sport twin and a litre bike.

## What changed

All four changes are in `motoquant/physics.py` and, bit for bit, in
`rust/motoquant-core/src/engine.rs`. The resolved-config schema is 6.

1. **Tyre longitudinal slip.** A tyre only makes force while it slips. The
   loop reads the slip ratio kappa off the rising branch of the tyre's own
   Magic Formula curve, from the share of its peak force in use
   (`TireModel.slip_at`): `kappa = rho / (B C) + (kappa_peak - 1 / (B C)) s^3`
   with `s = 1 - sqrt(1 - rho)`. The closed form has the curve's initial
   stiffness and its peak slip (0.1233 for the default B 10, C 1.65, E -0.5)
   and stays within 2 % of the inverted curve in between. The slip is used
   twice. The driven wheel, and so the engine, turns `1 + kappa` faster than
   the road speed alone would give. And the power the slip dissipates,
   `kappa / (1 + kappa)` of the wheel power, does not reach the road.
2. **Tyre relaxation length.** The slip follows the force over 0.2 m of
   travel (`TYRE_RELAXATION_LENGTH_M`), integrated with an implicit step.
   Without it the slip of one step is set by the force of the step before,
   and an engine whose torque falls steeply with rpm oscillates from step to
   step. The sweep is the same to four decimals for 0.1, 0.2 and 0.4 m.
3. **One-sided clutch lock.** The launch clutch locks when the engine side
   comes down to the gearbox side. It could previously lock from below as
   well, which the higher wheel speed under slip would have triggered early.
4. **One launch-control constant.** While the launch clutch is still
   slipping the rider holds `LAUNCH_WHEELIE_CONTROL = 0.80` of the wheelie
   ceiling. Once the clutch has locked the bike runs to the ceiling itself.
   The constant is the same for every motorcycle. Every profile's
   `wheelie_margin` is now 1.0 (it stays wired as a multiplier on the
   constant) and the sport-twin clutch dump is retired.

The class grip values (`mu_peak_scale`) are exactly as they were. Retuning
them waits for the sourced-gearing work, by the owner's decision.

### The slip loss is charged to dyno curves too

28 catalog bikes and the three references carry a chassis-dyno torque curve
(measured at the wheel). A first version gave those curves the road slip
back, on the argument that the dyno drum had already measured the tyre. It
was rejected: thrust then falls as grip rises (more grip, less slip, smaller
refund), so track prep or a slick could slow a bike, and with a wheelie bar
fitted more grip gave a slower 60 ft. The loss is now charged to every
curve, as rolling resistance is. Track prep and slicks give a small gain on
every bike because they cut the slip: about 0.01 s for prep on a 200-310 cc
bike and 0.04 s for a slick on the Hayabusa.

## How the constant was chosen

One number, scanned on the full weighted sweep (262 runs) with everything
else as shipped:

| Share of the ceiling held | Weighted ET error | ET bias | Trap error | Trap bias |
|---|---|---|---|---|
| 0.70 | 0.3600 s | +0.234 s | 5.24 km/h | +0.47 km/h |
| 0.75 | 0.2678 s | +0.102 s | 5.25 km/h | +0.82 km/h |
| 0.78 | 0.2406 s | +0.034 s | 5.27 km/h | +0.99 km/h |
| 0.79 | 0.2373 s | +0.013 s | 5.28 km/h | +1.04 km/h |
| **0.80** | **0.2362 s** | **−0.007 s** | **5.28 km/h** | **+1.08 km/h** |
| 0.81 | 0.2371 s | −0.026 s | 5.29 km/h | +1.13 km/h |
| 0.82 | 0.2400 s | −0.045 s | 5.30 km/h | +1.17 km/h |
| 0.83 | 0.2443 s | −0.063 s | 5.30 km/h | +1.21 km/h |
| 0.85 | 0.2581 s | −0.097 s | 5.31 km/h | +1.29 km/h |
| 1.00 (no launch control) | 0.3940 s | −0.279 s | 5.42 km/h | +1.72 km/h |

The constant is fitted, and the sweep is sensitive to it: a change of 0.01
moves the whole catalog by about 0.02 s. It binds on small bikes as well as
big ones, because a slipping clutch at launch rpm delivers close to the
engine's peak torque from rest. It is one number in place of thirteen. 0.80
is also the value at which the largest miss among the three references is
smallest, so the reference profile carries no setting of its own.

## Results

Weighted sweep, 262 matched runs, 537 bikes.

| | Before | After |
|---|---|---|
| Weighted ET error | 0.2434 s | 0.2362 s |
| ET bias | −0.051 s | −0.007 s |
| Unweighted ET error | 0.3714 s | 0.3609 s |
| Runs within 0.05 s | 42 | 35 |
| Runs within 0.10 s | 79 | 76 |
| Runs within 0.20 s | 136 | 140 |
| Runs within 0.50 s | 218 | 222 |
| Runs within 1.00 s | 243 | 245 |
| Trap error (248 runs) | 6.19 km/h | 5.28 km/h |
| Trap bias | +3.88 km/h | +1.08 km/h |
| Top-speed error (83 benchmarks) | 12.5 km/h | 11.4 km/h |
| Top-speed bias | +7.6 km/h | +4.9 km/h |
| Top speeds within 10 km/h | 37 | 43 |

The closest matches thin out: 42 runs were within 0.05 s and 35 are now,
and 79 were within 0.10 s against 76 now. More runs are within 0.20 s,
0.50 s and 1.00 s. By bike, 125 runs are closer to their published time,
124 are further away and 13 are unchanged to 0.005 s.

### By class

Weighted ET error, with the bias in brackets (negative: the simulation is
quicker than the published time).

| Class | Runs | Before | After | Change |
|---|---|---|---|---|
| 600-1000 sport | 76 | 0.1529 s (−0.029) | 0.1563 s (+0.014) | +0.0034 |
| Sport twins 600-1300 | 44 | 0.1826 s (+0.034) | 0.1810 s (−0.025) | −0.0016 |
| Litre hyper-sport 195 hp+ | 28 | 0.1763 s (−0.026) | 0.1332 s (+0.025) | −0.0431 |
| Singles 300-500 | 17 | 0.5885 s (−0.343) | 0.5435 s (−0.095) | −0.0450 |
| Adventure | 17 | 0.4916 s (−0.426) | 0.4527 s (−0.361) | −0.0389 |
| Entry 200-300 | 14 | 0.5328 s (−0.247) | 0.4422 s (−0.101) | −0.0906 |
| Entry 150-200 | 12 | 0.6572 s (−0.325) | 0.6389 s (−0.187) | −0.0183 |
| Big-bore road 1100+ | 11 | 0.2363 s (+0.177) | 0.2445 s (+0.223) | +0.0082 |
| Two-stroke | 9 | 0.3242 s (+0.248) | 0.3619 s (+0.147) | +0.0377 |
| Cruiser 700-1300 | 9 | 0.3324 s (−0.046) | 0.3359 s (−0.019) | +0.0035 |
| Mid twins 300-500 | 8 | 0.2085 s (−0.126) | 0.2408 s (+0.058) | +0.0323 |
| Mid twins 500-700 | 6 | 0.1375 s (+0.025) | 0.2366 s (+0.210) | +0.0991 |
| Touring | 4 | 0.1227 s (−0.011) | 0.1859 s (+0.038) | +0.0632 |
| Cruiser 1300+ | 4 | 0.2212 s (−0.046) | 0.2405 s (+0.011) | +0.0193 |
| Small-cc I4 screamers | 2 | 0.2592 s (−0.205) | 0.1109 s (−0.029) | −0.1483 |
| Commuter under 150 | 1 | 1.1789 s (−1.179) | 1.0546 s (−1.055) | −0.1243 |

Five classes move by more than the tracker's 0.01 s tolerance and are
recorded as accepted dips in `reports/accuracy/history.jsonl`: mid twins
500-700, touring, two-stroke, mid twins 300-500 and cruiser 1300+. Touring,
cruiser 1300+ and two-stroke each lose a fitted launch margin (0.73, 0.73
and 0.66). The two mid-twin classes had none: they now carry the slip loss
and the launch constant like every other bike, and their simulated times
are 0.10 to 0.24 s slower than before.

## What the remaining error points at

- **Trap speed explains about a fifth of it.** Over the 248 runs with a
  published trap speed, a weighted fit of the relative ET error against the
  relative trap error has a correlation of −0.55 and brings the weighted ET
  error of those runs from 0.231 s to 0.184 s. A bike that traps low and runs
  slow has too little power or too much mass or drag in the catalog, which
  is a data fault, not a launch fault. Mid twins 500-700 trap 1.7 % low and
  big-bore road bikes 1.8 % low; with the trap error taken out their errors
  fall to 0.142 s and 0.141 s. Adventure bikes trap 4.0 % high and run
  0.36 s quick: their drag area or power figures need a sourced review.
- **Within-class scatter sets the floor.** If every class were given its
  own best constant time shift, the weighted error would only fall from
  0.2362 s to 0.223 s (the same floor was 0.227 s before this change). The
  rest is spread between bikes of the same class: the
  singles (0.54 s) and entry classes (0.44 and 0.64 s) carry many times
  converted from 0-100 km/h figures, and the two-stroke class includes an
  estimated NSR250R SP time that is 2.2 s away on its own.
- **Three of the six mid-twin 500-700 runs are derived**, the three Royal
  Enfield 650s at weight 0.1. They are 0.32 to 0.67 s slow against derived
  times.

## The pinned references

The references run on the same physics as the catalog, so they move. The new
pins are in `scripts/check_baselines.py` and `docs/INVARIANTS.md`.

| Bike | Before | After | Change | Published | After − published |
|---|---|---|---|---|---|
| GSX-R 1000 K5 | 10.0436 s | 10.1687 s | +0.1251 s | 9.97 s | +0.199 s |
| YZF-R1 4C8 | 10.1092 s | 10.2077 s | +0.0985 s | 10.30 s | −0.092 s |
| Hayabusa Gen1 | 10.1100 s | 10.1824 s | +0.0724 s | 10.40 s (owner figure) | −0.218 s |

No setting of the reference profile fits all three of the old bands: the K5
wants a harder launch and the other two a softer one. The K5 band in
`tests/test_validation.py` is widened to ±0.25 s with this residual written
next to it. All three references are mass-monotone from −20 to +20 kg.

## Mass gate

`scripts/check_mass_monotonicity.py` on the catalog: 2 bikes run quicker
with 10 kg more dry mass or slower with 10 kg less, down from 3.

| Bike | Step now | Before this change |
|---|---|---|
| Kawasaki Ninja H2R | −10 kg is 10.3 ms slower, +10 kg is 8.6 ms quicker | −10 kg 11.7 ms slower, +10 kg 9.7 ms quicker |
| Kawasaki Ninja ZX-10RR | −10 kg is 0.7 ms slower | monotone |
| Ducati Panigale V4R | monotone | −10 kg 2.6 ms slower, +10 kg 0.9 ms quicker |
| Ducati Streetfighter V4 | monotone | −10 kg 0.1 ms slower |

Both remaining bikes are wheelie-limited through first gear. There the
acceleration is set by the ceiling, not by the mass, and a lighter bike has
a higher combined centre of mass with the same rider on it, so a lower
ceiling. The rider-mass probes have no inversion before or after. The
sea-level dry-mass probe, which is not part of the gate, shows 6 bikes,
down from 9.

## Parity

- Python against the Rust core (`make native-parity`,
  `reports/native_parity_2026-12-01.json`): 1,947 of 1,947 cases agree with
  zero time difference, on every catalog bike at fixed and adaptive step,
  in the top-speed run and on 327 stress variants. 1,922 are bit-identical
  on every channel; the other 25 raise the same exception on both engines.
- Browser engine (`make wasm`): all 70 fixture cases agree on ET, trap
  speed and every split with zero difference. On an every-bike check (1,074
  runs) 1,073 times are identical and one differs by 3.6e-15 s. The engine
  speed now depends on the slip, so the rpm channel carries the same
  last-bit noise as the force channels (14 of the 70 fixture cases).
- `motoquant.db` is not changed by this work: a reseed on a copy only moved
  the `updated_at` stamps.

## Tried and not shipped

Each was measured on the weighted sweep with the slip model in place. The
launch-form and shift, rider and grip rows were measured on the prototype,
whose best figure was 0.2360 s.

| Idea | Result |
|---|---|
| Give chassis-dyno curves the road slip back | Thrust fell as grip rose: track prep could slow a bike, and with a wheelie bar more grip gave a slower 60 ft. |
| A per-bike "dyno-condition" slip to subtract | Needs a force share above 1 under the dyno's static load, and the fit was worse. |
| Hold the launch share from rest to the 60-ft line | 0.2578 s at its best value (0.78). |
| Hold the launch share for the whole run | 0.2439 s at its best value (0.84). |
| A longer shift time for every bike (150, 200, 250 ms) | 0.2463, 0.2738 and 0.3143 s; the trap bias goes negative. |
| Riding gear added to every rider (5 kg, 8 kg) | 0.2415 and 0.2488 s. |
| One grip scale on top of every class (×1.04, ×1.08) | 0.2338 and 0.2350 s: a gain of 0.002 s at most, with adventure worse. Left for the retune. |

## Next

1. Review the drag area and power figures of the adventure class against
   sourced data (trap +4.0 %, ET −0.36 s).
2. Flag benchmark rows whose ET and trap disagree with each other by more
   than any power or mass change can explain, starting with the weight 0.1
   rows, so that they stop setting class figures.
3. Retune the class grip values once the sourced gearing is in, with the
   launch constant held fixed.
