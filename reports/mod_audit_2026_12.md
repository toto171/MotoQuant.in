# Mod audit, December 2026: mechanisms, build rules and exhaust evidence

The question for this audit: does every catalog part change a simulated
quarter mile only through what the real part changes (power, mass, gearing,
shift time, grip, geometry), and do the values have a source? Part 1 covers the
map of how mods are modelled, a run of every part on every bike it fits, and
the fixes that needed no new number (sections 1-3). Part 2 (section 4) sets
thirteen Akrapovič exhausts from Akrapovič's own dyno tables. Part 3 (shift,
launch and traction evidence) follows in a later change.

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

## 4. Part 2: exhausts from the maker's dyno table

Akrapovič prints, for each exhaust it sells, a table from its own dyno: the
stock bike's maximum power, the maximum with the system, the largest gain
anywhere on the curve, and the weights of the stock and Akrapovič systems.
akrapovic.com refused automated reads on 15 December (robots.txt
unreachable), so the figures come from dealer pages that reprint the table
(2Wheels Hero, Accessory International, Ducati Performance's own listing on
ducatiparts-online.com, RevZilla for a second Hayabusa generation). Every
figure was read twice, the second time by a reader that had only the URL;
the two reads agree on every value used. Both reads, the quotes and the URLs
are in `scripts/mod_evidence_2026_12.json`.

**How a table becomes a part.** The simulator applies a naturally aspirated
power part by scaling the whole torque curve, so the part carries the ratio
of the two printed maxima (system max / stock max) as a multiplier, and the
printed weight change as a mass delta. The max-gain column is recorded but
not used: it is the gain at the one rpm where it is largest, often mid-range
(the Fireblade system gains 11.9 kW at 8,100 rpm and 9.0 kW peak to peak), so
as a whole-curve factor it would overstate. The catalog rows fit a model
family (every Hayabusa, every CBR1000RR since 2004) while Akrapovič sells one
system per generation; each row takes the current titanium product of the
type it names. A second Hayabusa table (the 2008-on Racing system, 1.052 single
muffler, 1.050 dual) is recorded as corroboration next to the 1.043 used.

ET gain is stock minus with the part, median over the bikes it fits (n).

| Part | Akrapovič product | Catalog before (power on the bikes it fits, mass) | Akrapovič table (power, mass) | ET gain before -> after |
|---|---|---|---|---|
| Racing Full System Hayabusa | S-S13R1-APLT | +6.1 to +7.1 %, -6.8 kg | +4.3 %, -14.0 kg | 0.135 -> 0.115 s (4) |
| Evolution Slip-On Hayabusa | S-S13SO4-HRAATBL | +2.5 to +2.9 %, none | +0.7 %, -3.9 kg | 0.050 -> 0.025 s (4) |
| Full System Panigale | Ducati 96480761B | +4.4 to +4.6 %, none | +3.0 % (printed as a percentage), -1.7 kg | 0.065 -> 0.048 s (2) |
| CBR1000RR Racing Full | S-H10E3-APLT | +4.6 to +5.8 %, none | +6.3 %, -2.8 kg | 0.072 -> 0.083 s (5) |
| RSV4 Racing Full | S-A10E9-RC | +5.0 to +6.1 %, none | +3.1 %, -3.5 kg | 0.062 -> 0.042 s (3) |
| Slip-On Line Ninja 400/Z400 | S-K4SO7-HRT | +6.6 to +7.1 %, -3.0 kg | +3.4 %, -1.3 kg | 0.296 -> 0.164 s (2) |
| Titanium Slip-On V-Strom 1050 | S-S10SO18-HAFT | +4.2 %, none | +0.4 %, -1.3 kg | 0.119 -> 0.027 s (1) |
| Titanium Slip-On R1200/R1250GS | S-B12SO23-HAAT | +4.0 to +4.4 %, none | +2.6 %, -0.4 kg | 0.102 -> 0.068 s (2) |
| Titanium Slip-On Tiger 900 | S-T9SO3-HRT | +4.6 to +5.3 %, none | +0.4 %, -2.3 kg | 0.124 -> 0.025 s (2) |
| Titanium Full System Africa Twin | S-H11R3-WT | +8.4 %, none | +9.5 %, -4.9 kg | 0.222 -> 0.283 s (2) |
| Titanium Slip-On Super Tenere XT1200 | S-Y12SO2-HAAT | +4.6 %, none | +0.7 %, -2.0 kg | 0.126 -> 0.031 s (1) |
| Slip-On Line Titanium, V85 TT | S-MG8SO1-HFTT | +3.8 %, -2.5 kg | +0.9 %, -2.5 kg | 0.209 -> 0.077 s (1) |
| Slip-On Line Carbon, 450SR / 450NK | S-CF4SO1-APC | +5.0 to +5.3 %, -2.5 kg | +6.2 %, -2.7 kg | 0.284 -> 0.337 s (2) |

What the tables say about the catalog's habits:

* **Slip-ons were written at +4-7 %.** Akrapovič's own tables give +0.4 to
  +3.4 % for seven of the eight, and +6.2 % only for the CFMoto 450 (a small
  engine with a restrictive stock silencer). The median slip-on gain in the
  tables is +0.7 %: on a modern Euro 5 bike a slip-on is mostly a weight and
  sound part.
* **Full systems are +3 to +9.5 %**, and the two largest (Fireblade +6.3 %,
  Africa Twin +9.5 %) are measured with an ECU remap Akrapovič calls
  mandatory. The RSV4 system needs one too, and the Panigale kit ships with an
  up-map key. These four parts are marked `includes_ecu_map` in their specs.
* **Weight was missing.** Nine of the thirteen rows carried no mass change;
  the Hayabusa system saves 14 kg (the catalog said 6.8).

**Stacking, fixed.** A remap is part of four of these figures, and the
engine-map slot was separate from the exhaust slot, so an ECU flash fitted
next to one of them added its own gain on top of a figure that already
contains a map. An exhaust whose specs carry `includes_ecu_map` now holds
both slots: `roi.exclusive_slot` gives it `exhaust+ecu`, and
`roi.slot_atoms` reads that as two slots.

* The sim routes, the chat agent and the CLI (`parts/build.plan_build`) fit
  the first of the two parts requested and skip the other as `slot_taken`,
  saying the exhaust's figure is measured with its own ECU map.
* The optimizer's knapsack folds the exhaust and engine-map groups into one
  choice group: any single part, or any plain exhaust with any engine-map
  part. The next-upgrade and swap passes treat a shared slot as taken.
* The web picker's selection replaces whatever holds either slot.

On the 12 bikes these four exhausts fit (4 budgets from ₹1.5 lakh to ₹50
lakh, two profiles: 96 builds), the optimizer paired the map exhaust with
Dynojet's PCVI Stage 2 in 34 builds before the rule and in none after. Those
34 builds now take a plain exhaust with the same PCVI. The joint-sim ETs
move by -0.045 to +0.151 s (the Africa Twin builds lose the most). The PCVI
Stage 2's fixed +10 hp is itself unsourced (section 5), so it is the next
value to check. Guard: `tests/test_map_exhaust_slot.py` covers every
surface, including the knapsack against brute force on 300 random
instances.

**Fitment, fixed.** Six of these rows had a family rule (maker, engine,
displacement) that also reached generations the product was never made for.
The Hayabusa system measured on the 2021-on bike was fitted to the 1999 and
2008 Hayabusas with that bike's ratio and weight saving. Each row now fits
the model years that two dealer pages list for its maker code
(`maker_dyno.MAKER_FITMENT`). Each page was read twice, the second time by a
reader given only the url (`scripts/mod_evidence_2026_12.json`, "fitment").

| Part | Maker code | Fitted before | Fits now |
|---|---|---|---|
| AK-HAYA-FS-TI | S-S13R1-APLT | Hayabusa 1999, 2008, 2021, 2024 25th | 2021-2024 and 25th Anniversary |
| AK-HAYA-SLIP | S-S13SO4-HRAATBL | the same four | the same two |
| AK-CBR1K-FULL | S-H10E3-APLT | CBR1000RR 2004, 2008, 2017 SP, RR-R 2020, RR-R 2024 | RR-R 2020-2023 and 2024-2025 |
| AK-RSV4-FULL | S-A10E9-RC | RSV4 1000 2009, Factory 2021, 1100 Factory 2025 | Factory 2021-2024 |
| AK-PANIGALE-FS | 96480761B | 1199 and 1299 Panigale | 1299 Panigale |
| AK-R12GS-SLIP-TI | S-B12SO23-HAAT | R 1200 GS 2013 and R 1250 GS 2019 | R 1250 GS |

* **RSV4:** no page lists S-A10E9-RC for the 2025 update. RevZilla's
  2021-2026 range is for its titanium sibling, S-A10E10-RT.
* **Panigale:** the pages list the 959 and the 1299 for the Panigale code,
  but its table is the 1299's, so the row is not opened to the 959.
* **Older bikes:** they keep the class-wide and other-brand exhausts.
* **Gen2 Hayabusa candidate:** Akrapovič's system for it (S-S13R2-RC,
  132 → 138.9 kW, -15.9 kg, read twice) is in the evidence file as a
  candidate row for the 2008 Hayabusa. It needs a price source first.
* **Tests:** four tests fitted the 2021 system to the 1999 or 2008 Hayabusa.
  They now use the 2021 bike.

Guard: `tests/test_maker_fitment.py`. Data:
`scripts/patch_2026_12_15_maker_fitment.py`; the seed applies the same
rules.

**No table found, values unchanged and unsourced:**

* AKR-SO-KTM390 (390 Duke / RC): Akrapovič slip-ons exist as KTM PowerParts
  (93505999000, 94305999000), but no page found prints the dyno table.
* AKR-SO-AEROX (Aerox 155), AKR-RE650-SLP (Royal Enfield 650 twins),
  AKR-CB350-FULL (CB350 H'ness): no Akrapovič product found for these bikes;
  searches return other brands and unbranded copies sold as "Akrapovic". The
  CB350 row is the one giving +18 % in section 5.
* AK-TIGER1200-FS-TI: a Racing full system for the 2022-on Tiger 1200, which
  Akrapovič does not list; its only product for that bike is a slip-on
  (S-T12SO6-HJA, +0.3 %, -1.4 kg, read twice).
* The class-wide Akrapovič rows (any 600 or 1000 inline-four sport bike, a
  generic slip-on) stand for no single product, so no single table applies.

Guard: `tests/test_maker_dyno_exhausts.py` (both reads agree with the values,
the shipped rows carry them, the patch is idempotent and fixes an unpatched
copy, a fresh seed carries them, and through the simulator each part raises
peak power by exactly the printed ratio and mass by exactly the printed
weight change). Data: `scripts/patch_2026_12_15_maker_dyno.py`; the seed
applies the same values from `motoquant/database/seed_catalogs/maker_dyno.py`.

## 5. Not changed: values with no source (part 3 and later)

* **Power figures of every exhaust, ECU flash/piggyback, air filter, jet kit
  and two-stroke part.** Fixed-hp universal parts give implausible percentage
  gains on small bikes: Power Commander PCVI Stage 2 Universal +10 hp is up to
  +41 % (bikes from 400 cc); Race Dynamics ECU Flash for Indian bikes +5 hp up
  to +29 %; RD NS200 tune +16.5 % (-1.04 s); universal air filters up to
  +16 %; Daytona full system for SE Asia 150s +11-28 %; Akrapovič CB350
  +18 %; two-stroke chambers +11-36 %. Litre-bike exhausts sit at 3-7 %.
  Part 2 (section 4) sourced the thirteen bike-specific Akrapovič exhausts
  that have a published table; every other exhaust, ECU, intake and
  two-stroke power figure is still unsourced. Seven of Akrapovič's eight
  slip-on tables came in far below the catalog's +4-7 %, which suggests
  other slip-on rows are high too, but no other maker's table was read.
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

## 6. Stock-side leads seen on the way (other lanes)

* Benda LFC 700: stock 15.03 s, 13.21 s with any front sprocket fitted (the
  stock gearing looks wrong).
* Yezdi 250 Classic: trap 81 km/h.
* Honda CR500R geared low.
