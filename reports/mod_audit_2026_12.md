# Mod audit, December 2026: part 1, mechanisms and build rules

The question for this audit: does every catalog part change a simulated
quarter mile only through what the real part changes (power, mass, gearing,
shift time, grip, geometry), and do the values have a source? Part 1 covers the
map of how mods are modelled, a run of every part on every bike it fits, and
the fixes that needed no new number. Part 2 (power-mod evidence) and part 3
(shift, launch and traction evidence) follow in later changes.

Nothing here moves a stock bike: the accuracy sweep never fits a part. The
three pinned reference times are bit-identical and `make accuracy` matches the
committed baseline.

## 1. How a part reaches the simulator

* A part row carries up to three dictionaries of config paths:
  `param_overrides` (absolute values), `param_deltas` (added) and
  `param_multipliers` (multiplied). `bridge.apply_part_to_config` applies them.
  A change to `engine.peak_power_hp` on a naturally aspirated part scales the
  whole torque curve by new/old peak. A part that writes `forced_induction.*`
  gets its power from the boost or nitrous model instead (its hp delta is
  dropped with a warning).
* No part value in the catalog cites a source. 72 parts carry a retailer URL;
  some point at another product (the Akrapovič "1000cc Full System Titanium"
  links to a Hayabusa system). The tyre table's grip values are estimates
  (confidence 0.5-0.65, no source).
* The optimizer (`roi`) allows one part per physical slot (exhaust, engine
  map, clutch, shifter, battery, chain, front and rear sprocket, forced
  induction, wheelie bar, swingarm, lowering, and per-axle brake and
  suspension slots) and applies a build in one canonical order (naturally
  aspirated parts first, then boost; cheapest first; then id).
* `recommendations.SYNERGIES` (for example "exhaust + ECU x1.10") is shown to
  users as a combined-effect label but never applied to a time. It has no
  source (see section 5).

## 2. Every part on every bike

`apply_part_to_config` was run for each of the 546 parts on each of the 534
bikes it fits (38,906 runs, native engine). The parts below had an effect with
no physical path, or a rule let a build carry two parts in one place.

## 3. Fixed in this change

### Build rules (code)

| Rule | Before | After |
|---|---|---|
| One part per slot | The optimizer obeyed it; `POST /api/simulate` and the other sim routes, the chat agent and the CLI applied every requested part. Two exhausts, nitrous next to a turbo, or a fuel controller next to a Power Commander all went on, the later part erasing or stacking on the earlier. | `parts/build.plan_build`, used by the sim routes, the agent and the CLI: the first requested part in a slot is fitted, a later one is reported as `slot_taken`. `GET /api/parts` sends each part's `slot` and the web picker uses it (it also lacked the nitrous/forced-induction alias). |
| One order | The agent applied parts in the order named, so a +10 hp delta and a x1.032 multiplier gave a different time from the simulator's. | Every surface applies the optimizer's canonical order. |
| Engine-map slot | A fuel controller filed under fuel_system (Bazzaz, HealTech iFlash, AEM Infinity) stacked with a Power Commander or ECU flash. | It shares the engine-map slot. |
| 'ecu' category | Two-stroke race heads, CDIs, power-valve controllers, an exhaust-servo eliminator and two steering dampers were filed under 'ecu', so each blocked every ECU tune. | Each has its own slot (cylinder head, ignition, power-valve controller, exhaust servo, steering damper). |
| Rear-tyre swap | Six code paths (sim routes, agent, NL query, outlaw drag tyre, CLI) wrote the new tyre's table grip into the config. The stock grip is a different scale: for 471 bikes the tyre they leave the factory on is listed at another grip, so fitting the bike's own OEM tyre made 337 bikes quicker (up to 0.37 s, KTM 1290 Super Adventure R: stock 1.15, OEM tyre 1.35) and 133 slower (up to 0.67 s). | Grip scales by the ratio of the new tyre to the bike's OEM rear tyre (`tire_repo.swapped_rear_mu`). The OEM tyre is a no-op; the best drag tyre's median gain over 217 bikes is 0.036 s (was 0.035), largest 0.30 s (was 0.32). A bike with no OEM tyre on file keeps the old reading. |

### Part data (`scripts/patch_2026_12_15_mod_physics.py`, 44 parts, seed sources carry the same values)

ET gain is stock minus modified, over every bike the part fits (n, median,
largest).

| Part(s) | Problem | Fix | ET gain before -> after |
|---|---|---|---|
| GPR V5 Stabiliser Racing, GPR Stabiliser EVO RE650 | Steering dampers filed under 'ecu' that set the launch rpm to 3,500/4,000 | No modifier, filed under suspension | V5: median 0, worst -0.73 s (bikes with a stock two-step) -> 0 |
| Öhlins STX rear shock | Multiplied tyre grip by 1.02 | Grip multiplier removed, -0.8 kg kept | 0.013 -> 0.004 s |
| Öhlins TTX36 and nine bike-specific rear shocks | Lowered the CoG by 2 % or 5-12 mm | CoG change removed, masses kept | TTX36 0.031 -> 0.003 s; litre-bike shocks 0.03 -> 0.00 s |
| Galfer Lowering Kit Rear, Brock's Lowering Linkage | CoG -10 % and -12 % (60-70 mm) from a 30 mm and 25 mm rear drop | CoG -15 mm and -12.5 mm: half the stated drop, the ratio the lowering_kit parts already use; moved to lowering_kit | 0.132 -> 0.037 s, 0.120 -> 0.023 s |
| Eleven nitrous kits (NOS, ZEX, Holley, NX, Schnitz, DynoTune) | Shot added as a naturally aspirated power gain (scales the whole curve) | On the nitrous model like the other six kits; bottle masses kept | Medians move by under 0.05 s (20-shot commuter kit 3.27 -> 3.19 s) |
| NX Dual-Stage 60 HP | 60 hp per stage x 2 stages = 120 hp | 30 hp per stage, the kit's own 60 hp shot | 0.67 -> 0.46 s |
| Eight quickshifters | Shift time as a delta off stock; five bike-specific ones were written as 110 ms minus their stated time | Absolute shift time: the stated 50-55 ms; the three regional ones keep 100 ms minus their delta (60/65/70 ms) | Regional unchanged; bike-specific within 0.03 s |
| Two pumps, three bike-specific pumps/rail, surge tank, three injector sets | Added 1-5 hp or 3-4 % | Power removed, masses kept | 0.013-0.088 s -> 0 |

Sources for the fuel-hardware change, each read twice (the second read by a
separate reader with only the URL):
"Installing higher flowing fuel injectors alone will not increase horsepower."
(FIVE-O Motorsport, fuel injector FAQ,
https://www.fiveomotorsport.com/fuel-injector-faq). Ford Performance's EFI
Tech Tips say larger injectors alone will NOT create extra horsepower and rate
fuel pumps by the "Safe Horsepower Capacity" they can support
(https://performanceparts.ford.com/download/pdfs/EFI_TechTips.pdf). No
before/after source was found for pumps, rails or surge tanks; they are
removed because a part that raises what the fuel system can deliver does not
change what the stock map asks for.

Guards: `tests/test_mod_physics_2026_12.py` (every nitrous kit on the nitrous
model with stages x shot = its stated shot; every shifter sets an absolute
time, the stated one where stated; fuel delivery hardware writes no engine
path; suspension writes no grip, launch, power or drivetrain path; only
lowering parts move the CoG; the damper leaves a two-step bike's time alone;
slot and order rules; the OEM tyre is a no-op through `POST /api/simulate`;
the fresh seed equals the patched catalog).

## 4. Not changed: values with no source (parts 2 and 3)

* **Power figures of every exhaust, ECU flash/piggyback, air filter, jet kit
  and two-stroke part.** Fixed-hp universal parts give implausible percentage
  gains on small bikes: Power Commander PCVI Stage 2 Universal +10 hp is up to
  +41 % (bikes from 400 cc); Race Dynamics ECU Flash for Indian bikes +5 hp up
  to +29 %; RD NS200 tune +16.5 % (-1.04 s); universal air filters up to
  +16 %; Daytona full system for SE Asia 150s +11-28 %; Akrapovič CB350
  +18 %; two-stroke chambers +11-36 %. Litre-bike exhausts sit at 3-7 %.
  Akrapovič publishes per-product gains ("power gain +X kW at rpm", the largest
  gain anywhere on the curve, measured with a Dynojet remap), which part 2 will
  use; stacking exhaust + tune is part of that check.
* **Exhaust + ECU synergy x1.10** and the other display-only synergy labels.
* **Chains**: `chain_efficiency` x1.01-1.03 gives 0.08 s on a 520 chain swap
  and 0.17 s for the EK 428 drag chain, and does nothing on bikes with a
  wheel-dyno curve (the efficiency cancels). No measurement found.
* **Quickshifter and air-shifter times** (40-70 ms) and the stock 100 ms; no
  factory quickshifter is modelled.
* **Wheelie bars**: every bar acts as 450 mm long; the 4-inch to 16-inch
  lengths in the names are ignored (0.35-0.57 s gain).
* **Nitrous**: six kits carry no bottle mass; shot size is not limited by
  engine size (the NOS 20-shot "commuter" kit takes 3.2 s off 150 cc bikes).
* **Tyre table grip values** (sport median 1.35, drag 1.85, slick 1.75).
* **Doubtful products**: Galfer Lowering Kit Rear (Galfer makes brakes), NOS
  "Wet System 20-Shot Commuter Kit", Schnitz "NX 50-Shot Indian Market Kit",
  the steering dampers' "launch_assist" feature list.

## 5. Stock-side leads seen on the way (other lanes)

* Benda LFC 700: stock 15.03 s, 13.21 s with any front sprocket fitted (the
  stock gearing looks wrong).
* Yezdi 250 Classic: trap 81 km/h.
* Honda CR500R geared low.
