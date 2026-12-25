# Mod audit, December 2026: mechanisms, build rules and exhaust evidence

The question for this audit: does every catalog part change a simulated
quarter mile only through what the real part changes (power, mass, gearing,
shift time, grip, geometry), and do the values have a source? Part 1 covers the
map of how mods are modelled, a run of every part on every bike it fits, and
the fixes that needed no new number (sections 1-3). Part 2 (section 4) sets
thirteen Akrapovič exhausts from Akrapovič's own dyno tables. Part 3
(sections 5 to 7) gives every engine-map device, every drop-in air filter,
every exhaust for bikes up to 50 hp and every slip-on for bikes from 80 hp the
measured gain of its class, section 8 stops four-stroke parts fitting
two-stroke bikes, and section 9 gives full systems on bigger inline fours,
twins and triples the gain Akrapovič's tables show for that layout. Section
11 writes into the data which values are still estimates (329 of the 516
parts that change the bike carry at least one) and fixes an exhaust that
fitted no bike. Section 12 withdraws the one kind of value physics does not
allow (the chain efficiency gains) and applies the same test to nitrous,
wheelie bars, batteries and clutches, which keep their values. Section 14
arms a nitrous shot only inside the window the kit makers' instructions give,
section 15 runs four builds that Cycle World tested, whole, against what
the magazine measured (a validation set, kept out of the headline), and
section 16 adds two Akrapovič tables for 62 hp parallel twins to the twin and
triple full-system class. Section 17 tests whether stacked power parts gain
the product of their factors: they do on nine published packages, except
full systems on litre superbikes, which their makers measure with a map and
which now carry that combined figure. Section 18 removes the recommender's
two breathing "synergy" labels, which the same packages contradict.
Section 19 narrows nine rows named for one bike that fitted other models of
the same maker and engine size to the bikes their makers list. Section 20 gives
the V-Strom 650 full system its own bike's Akrapovič table, and Termignoni's
Ducati system the median gain Ducati Performance and Termignoni print for
their systems with the map. Section 21 checks exhaust weights, SuperTrapp's
universal slip-on and two-stroke pipes against what is printed, and changes
no value. Section 22 narrows three more bike-named rows to their makers'
lists and checks the generic 1000 cc full systems on the supercharged H2s
and the Ninja 1000s. Section 23 holds the two-stroke expansion chambers
inside the largest chamber gain anyone has measured. Section 24 looks for
dyno tests of the Harley-Davidson and Indian cruiser exhausts and changes no
value. Section 25 types six air filter rows as what their makers sell, which
moves BMC's race filters, Sprint's P08 for the Panigale V4 and MWR's KTM 390
filter into the drop-in filter class and DNA's Stage 2 kit out of it.
Section 26 fits the MWR filter to the KTM 390s and Husqvarna 401s it is
named for, which its displacement range had left out. Section 27 removes five
rows that name a product no maker sells. Section 28 renames the Tiger 1200
"full system" to the slip-on Akrapovič sells for that bike and removes a
sixth row, the H'ness CB350 system. Section 29 searches the adventure and
cruiser exhaust rows the same way and removes ten more. Section 30 renames
ten others to the products their makers sell, six of which are slip-ons the
catalog had as full systems.
No published test was found for shift, launch, clutch, chain or traction
parts.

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
  source (see section 10); the two breathing pairs are removed in section 18.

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
Stage 2's fixed +10 hp was itself unsourced; section 5 replaces it with
the measured gain of a map. Guard: `tests/test_map_exhaust_slot.py` covers every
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

**No table found, values unchanged and unsourced** (the first four rows have
since taken the small-bike exhaust class gain, section 7):

* AKR-SO-KTM390 (390 Duke / RC): Akrapovič slip-ons exist as KTM PowerParts
  (93505999000, 94305999000), but no page found prints the dyno table.
* AKR-SO-AEROX (Aerox 155), AKR-RE650-SLP (Royal Enfield 650 twins),
  AKR-CB350-FULL (CB350 H'ness): no Akrapovič product found for these bikes;
  searches return other brands and unbranded copies sold as "Akrapovic". The
  CB350 row gave +18 %. Section 27 removes the Aerox and RE 650 rows after a
  second search, and section 28 the CB350 row: Akrapovič's only slip-on on
  that platform is listed for the Japanese GB350S.
* AK-TIGER1200-FS-TI: a Racing full system for the 2022-on Tiger 1200, which
  Akrapovič does not list; its only product for that bike is a slip-on
  (S-T12SO6-HJA, +0.3 %, -1.4 kg, read twice). Section 28 renames the row to
  that slip-on and gives it the table.
* The class-wide Akrapovič rows (any 600 or 1000 inline-four sport bike, a
  generic slip-on) stand for no single product, so no single table applies.

Guard: `tests/test_maker_dyno_exhausts.py` (both reads agree with the values,
the shipped rows carry them, the patch is idempotent and fixes an unpatched
copy, a fresh seed carries them, and through the simulator each part raises
peak power by exactly the printed ratio and mass by exactly the printed
weight change). Data: `scripts/patch_2026_12_15_maker_dyno.py`; the seed
applies the same values from `motoquant/database/seed_catalogs/maker_dyno.py`.

## 5. Part 3: engine-map devices from back-to-back dyno tests

The 46 parts that hold the engine-map slot (ECU flashes, replacement ECUs,
piggyback fuel controllers, fuel-management units) carried hand-picked power
figures: 35 a fixed +1.5 to +14 hp, 11 a factor of 1.01 to 1.05. A fixed
figure gives the same horsepower to a 15 hp single and a 200 hp four, so run
on every bike they fit (4,799 part-bike pairs) the devices gave:

| Bike peak power | Pairs | Gain before, median (max) | ET gain before, median (max) | ET gain now, median (max) |
|---|---|---|---|---|
| under 30 hp | 270 | +9.9 % (+41.2 %) | 0.62 s (2.12 s) | 0.25 s (0.31 s) |
| 30-60 hp | 537 | +5.3 % (+25.0 %) | 0.27 s (1.29 s) | 0.20 s (0.25 s) |
| 60-120 hp | 1,656 | +3.2 % (+16.4 %) | 0.10 s (0.76 s) | 0.11 s (0.26 s) |
| 120-170 hp | 1,270 | +2.2 % (+8.7 %) | 0.05 s (0.33 s) | 0.08 s (0.17 s) |
| over 170 hp | 1,066 | +1.8 % (+7.2 %) | 0.03 s (0.15 s) | 0.05 s (0.10 s) |

The largest were Power Commander PCVI Stage 2 Universal (+10 hp, +41 % on a
25 hp bike), the Race Dynamics flash for Indian bikes (+5 hp, median
+18.5 %), the RD NS200 and Duke 390 tunes (+16.5 % and +11.4 %) and the
Aracer RC Mini X (+11.4 %). In 180 optimizer builds (60 bikes from 12 to
306 hp, budgets of ₹50,000, ₹1.5 lakh and ₹4 lakh), PCVI Stage 2 was in 110.

**Evidence.** Published tests that run the same bike on the same dyno with and
without the device, everything else unchanged, both peak figures printed, on a
bike not sold with a restricted map:

| Test | Device | Before | After | Ratio |
|---|---|---|---|---|
| Yamaha YZF-R25 (OTOMOTIF 2015) | Daytona Pro ECU | 29.6 PS | 31.2 PS | 1.054 |
| Honda CBR250R 2011 (OTOMOTIF / MOTOR Plus 2012) | Vortex ECU | 23.94 hp | 24.47 hp | 1.022 |
| Yamaha V-Ixion 2013 (OTOMOTIF 2014) | aRacer RC Mini | 14.07 PS | 14.83 PS | 1.054 |
| Honda CB150R, cam, coil, pipe (OTOMOTIF 2013) | aRacer SpeedTek | 17.77 hp | 18.47 hp | 1.039 |
| Ducati Streetfighter V4 (Motorcycle.com 2021) | Stage 1 flash | 182 hp | 189 hp | 1.038 |
| Kawasaki ZX-10R 2006, slip-on, filter (Cycle World 2007) | race-kit ECU | 165.0 hp | 163.8 hp | 0.993 |
| H-D Low Rider S 2016, Bassani (Ultimate Motorcycling 2016) | Power Vision | 93.5 hp | 93.5 hp | 1.000 |

Median 1.038, range 0.993 to 1.054. Each test was read twice, the second time
by a reader that had only the url; both reads agree on every figure
(`scripts/mod_evidence_2026_12.json`, "map_devices", which also quotes the
torque and rpm). Peak torque moved by +0.5 to +5.7 % in the same tests.

Left out, with the reason recorded in the evidence file:

* **A device on top of a device:** a Yamaha R25 whose baseline already ran a
  tuned Power Commander V (GET ECU, +7.9 %).
* **Not shown to be the same bike or dyno:** KTM 390 Duke with Race Dynamics
  PowerTRONIC (+2.4 %, maker's dyno, page does not say the runs share a
  bike); Yamaha R1M flash (+3.2 %, runs not tied to one dyno); Kawasaki
  Ninja 250 2018 Woolich reflash; Ninja 250 2008-12 Power Commander (exhaust
  not stated, chain fault); Road Glide Power Commander III (exhaust not
  stated, O2 eliminators fitted with it).
* **A flash that lifts a restriction built into one market's map:**
  Panigale V4R 2024 (+7.5 %, top-end limiter removed), US ZX-4RR (+20 %),
  2025 CBR1000RR-R SP (+9.5 %), Tiger 1200 2022 (+18 %). Catalog bikes carry
  their unrestricted claimed power, so that gain is not theirs to add.

**Change.** Every engine-map device now carries 1.038 as its peak-power factor
(and the same factor on the display-only torque), as a whole-curve multiplier
like the exhausts in section 4. Hp and torque deltas go; any other value a row
carries stays (the Woolich flashes keep their rev limit and launch control,
Rapid Bike EVO its launch control). Stage 1 and Stage 2 flashes now carry the
same factor: the tests measure what a map adds to the hardware it runs on,
and what a Stage 2 map is written for (a full exhaust) is the exhaust part's
gain. Run on every bike again, every pair gains exactly +3.8 %; the median
quarter-mile gain is 0.094 s (0.067 s before) and the largest 0.31 s (2.12 s
before). Bikes over 120 hp gain a little more than before, small bikes far
less. In the same 180 optimizer builds, 147 still take a map device (159
before), now the cheapest one that fits (PCVI Stage 1 in 76). The optimized
times rise by a median 0.10 s: 0.27 s on bikes under 30 hp, 0.02 s over
120 hp, at most 1.33 s (a Bullet 500 that had taken +37 % from PCVI Stage 2).

**Limits.** Seven tests, four of them on 150-250 cc bikes from one
Indonesian magazine group, mostly on a dealer's or tuner's dyno, and two on
bikes over 150 hp. The median is a class figure, not a per-device one: a
device that adds nothing (the race-kit ECU) and one that adds 5 % get the same
factor. A per-device or per-engine figure needs isolated tests of that
device. Of the catalog's device brands only aRacer appears in a used test
(RC Mini, SpeedTek); the one Race Dynamics test was left out.

Guard: `tests/test_map_devices.py` (the tests in the module are the evidence
file's and both reads print their figures, the factor is their median, every
engine-map row in the catalog carries it and no fixed hp figure and keeps its
other values, through the simulator a device raises peak power by exactly the
factor on bikes from under 25 hp to over 150 hp, the patch is idempotent and
fixes an unpatched copy, a fresh seed carries the same values). Data:
`scripts/patch_2026_12_15_map_devices.py`; the seed applies the same values
from `motoquant/database/seed_catalogs/map_devices.py`.

## 6. Part 3: drop-in air filters from back-to-back dyno tests

The 19 replacement filter elements (the ones that go in the stock airbox,
specification type `drop_in` or `reusable_cotton`: K&N, BMC, DNA, Sprint,
Green, Pipercross, Malossi) carried a fixed +0.5 to +3.8 hp. Run on every
bike they fit (1,889 part-bike pairs):

| Bike peak power | Pairs | Gain before, median (max) | ET gain before, median (max) | ET gain now, median (max) |
|---|---|---|---|---|
| under 30 hp | 498 | +6.1 % (+15.8 %) | 0.40 s (1.30 s) | 0.10 s (0.14 s) |
| 30-60 hp | 371 | +2.8 % (+5.0 %) | 0.13 s (0.30 s) | 0.08 s (0.10 s) |
| 60-120 hp | 476 | +1.1 % (+2.5 %) | 0.04 s (0.15 s) | 0.05 s (0.10 s) |
| 120-170 hp | 304 | +0.7 % (+2.4 %) | 0.02 s (0.05 s) | 0.03 s (0.07 s) |
| over 170 hp | 240 | +0.5 % (+2.1 %) | 0.01 s (0.03 s) | 0.02 s (0.03 s) |

**Evidence.** Published tests that run the same bike on the same dyno with the
stock element and then the aftermarket one, nothing else changed (exhaust,
map, fuel, jetting, intake parts), with both peaks printed, or one peak and
the peak difference:

| Test | Filter | Before | After | Ratio |
|---|---|---|---|---|
| Suzuki GSX-R600 2014 (RideApart, K&N's dyno) | K&N Hi-Flow | 102.45 hp | 105.3 hp | 1.028 |
| the same bike, same day | K&N Race-Spec | 102.45 hp | 105.45 hp | 1.029 |
| Yamaha R15, Pro Speed exhaust in both runs (OTOMOTIF 2018) | Ferrox | 16.83 PS | 16.76 PS | 0.996 |
| TVS Ronin (Autofun 2023) | Ferrox | 19.99 hp | 20.93 hp | 1.047 |
| Honda Stylo 160 (Autofun 2024) | Ferrox | 12.31 hp | 12.54 hp | 1.019 |
| Yamaha YZF-R6, velocity stacks in both runs (Motorcycle.com 2016) | Sprint Filter | 102.68 - 0.08 hp | 102.68 hp | 1.001 |
| Suzuki GSX-S750 (Fast Bikes) | K&N | 104.3 bhp | 104.3 + 1.2 bhp | 1.012 |

The two GSX-R600 runs are one bike on one day on the filter maker's dyno, so
they count once (mean 1.029). Over the six bikes the median is **1.015**,
range 0.996 to 1.047. Every test but the GSX-R600's is a magazine's on a
tuning shop's dyno; without the filter maker's dyno the median is 1.012. Each test was read twice, the second time by a reader that
had only the url; both reads agree on every figure
(`scripts/mod_evidence_2026_12.json`, "drop_in_filters").

Left out, with the reason in the evidence file: the same GSX-R600 with an
Akrapovič and a self-learning Bazzaz auto-tune (the fuelling may have changed
with the filter); a YZ450F filter-and-cage kit whose page gives two
different gains; four tests where fuel, jetting, trumpets or the carburettor
changed with the filter; and six pages that print only charts or gains, test
a package, or test other bikes.

**Change.** Every drop-in element now carries 1.015 as its peak-power factor
(and the same factor on the display-only torque). The 0.15 to 0.35 kg that
ten rows take off is kept, unsourced. Pods, cones, the BMC "race kit", full
intakes and the two-stroke reed valves that share the slot keep their values:
no isolated test of one was found. Through the simulator every pair now gains
exactly +1.5 %; a drop-in takes at most 0.14 s off a quarter mile (1.30 s
before). Bikes over 60 hp gain a little more than before, small bikes much
less.

**Limits.** Six bikes and a spread from -0.4 % to +4.7 %, so the factor is
good to about a per cent. The median is a class figure: a product tested on
one bike (K&N elements, Sprint's P08) gets the same factor on every bike it
fits.

Guard: `tests/test_drop_in_filters.py` (the tests in the module are the
evidence file's and both reads print their figures; the factor is their
median over bikes, not over tests; every drop-in row carries it and no fixed
hp figure, keeps its mass change, and pods, cones, intakes and reeds are
untouched; through the simulator the factor holds on bikes from under 20 hp
to over 150 hp; the patch is idempotent and fixes an unpatched copy; a fresh
seed carries the same values). Data:
`scripts/patch_2026_12_15_drop_in_filters.py`; the seed applies the same
values from `motoquant/database/seed_catalogs/drop_in_filters.py`, and both
classes share `class_gain.py`.

## 7. Part 3: exhausts by bike size from back-to-back dyno tests

The aftermarket exhausts without a maker table of their own (every exhaust
row except the thirteen of section 4, the ones that carry their own ECU map
and the two-stroke expansion chambers) carried a fixed +1.2 to +13 hp, a far
bigger share of a small bike's power than of a big one's. Run on every bike
they fit, the two classes below (734 part-bike pairs):

| Class and bike peak power | Pairs | Gain before, median (max) | ET gain before, median (max) | ET gain now, median (max) |
|---|---|---|---|---|
| small, under 20 hp | 100 | +12.9 % (+27.8 %) | 0.89 s (2.22 s) | 0.43 s (0.57 s) |
| small, 20-35 hp | 82 | +7.4 % (+18.3 %) | 0.47 s (1.14 s) | 0.36 s (0.44 s) |
| small, 35-50.4 hp | 54 | +5.9 % (+7.6 %) | 0.28 s (0.44 s) | 0.28 s (0.39 s) |
| big slip-on, 80-120 hp | 62 | +3.1 % (+5.1 %) | 0.11 s (0.23 s) | 0.03 s (0.07 s) |
| big slip-on, 120-170 hp | 171 | +2.4 % (+5.3 %) | 0.05 s (0.16 s) | 0.02 s (0.07 s) |
| big slip-on, over 170 hp | 265 | +1.9 % (+4.7 %) | 0.03 s (0.09 s) | 0.01 s (0.04 s) |

**Evidence.** Published tests that run the same bike on the same dyno with the
stock exhaust and then the aftermarket one, nothing else changed (ECU map,
carburettor jetting, intake parts), the exhaust fitted as sold (inserts in),
with both peaks printed, or one peak and the printed change. They fall into
two groups by bike size, with no test bike between 50.4 and 80 hp (catalog
peak power):

| Bike (source) | Exhausts | Stock | Ratio per bike |
|---|---|---|---|
| Honda Monkey (Motorcycle.com 2019, stock ECU) | Akrapovič slip-on, full system | 7.94 hp | 1.114 (1.092, 1.136) |
| Kawasaki D-Tracker 150, 2011 (OTOMOTIF 2013, carburettor untouched) | Prospeed TX, dB killer and plug in | 9.11 dk | 1.012 |
| Suzuki Satria F150 FI (OTOMOTIF 2016) | Over Racing | 13 dk | 1.077 |
| Kawasaki Ninja RR Mono (OTOMOTIF 2014) | CLD, Over Racing, WRX, RX8 | 26 dk | 1.087 (1.062 to 1.103) |
| Yamaha YZF-R25 (OTOMOTIF 2014) | Scorpion (dB killer in), CLD Competition, CLD Monster, AR1 | 26.20 dk | 1.044 (1.032 to 1.058) |
| Kawasaki Ninja ZX-25R (OTOMOTIF 2020) | Akrapovič full system | 41.62 dk | 1.027 |
| Kawasaki Ninja 400, 2024 on (Akrapovič's table) | Akrapovič slip-on | 32.6 kW | 1.034 |
| CFMOTO 450SR / 450NK (Akrapovič's table) | Akrapovič slip-on | 33.7 kW | 1.062 |
| Moto Guzzi V85 TT (Akrapovič's table) | Akrapovič slip-on | 53.4 kW | 1.009 |
| Triumph Tiger 850 / 900 (Akrapovič's table) | Akrapovič slip-on | 69.6 kW | 1.004 |
| Yamaha XT1200Z Super Ténéré (Akrapovič's table) | Akrapovič slip-on | 75.4 kW | 1.007 |
| Suzuki V-Strom 1050 (Akrapovič's table) | Akrapovič slip-on | 76.3 kW | 1.004 |
| BMW R 1200 GS, 2010 on (MOTORRAD 2013) | 13 slip-ons from 13 makers | 79.7 kW | 0.980 (0.922 to 1.020) |
| BMW R1250GS (Akrapovič's table) | Akrapovič slip-on | 90.7 kW | 1.026 |
| Suzuki Hayabusa, 2024 on (Akrapovič's table) | Akrapovič slip-on | 136.2 kW | 1.007 |

Several exhausts on one bike count once, as their mean. For the eight bikes
whose catalog power is at most 50.4 hp (the CFMOTO 450SR is the largest) the
median is **1.053**, range 1.012 to 1.114; leave any one bike out and it stays
between 1.044 and 1.062; without Akrapovič's two tables it is 1.061. For slip-ons
on the seven bikes from 80 hp (the V85 TT is the smallest) the median is
**1.007**, range 0.980 to 1.026, and 1.005 to 1.007 leaving one out. Six of
those seven are Akrapovič's own tables; the one independent test, MOTORRAD's
thirteen road-legal silencers on one R 1200 GS, averages a 2.0 % loss, and only
three of the thirteen beat the stock silencer. So +0.7 % is if anything high.
Each page was read twice, the second time by a reader that had only the url;
both reads agree on every figure used (`scripts/mod_evidence_2026_12.json`,
"exhaust_classes"; the Akrapovič tables were read twice for section 4).

Left out, with the reason in the evidence file: a second R25 exhaust whose
every figure repeats the first's (a copy error), the R25 and D-Tracker
silencers with their inserts taken out, an NMAX test whose printed gain does
not match its own peaks, a carburetted Mio test whose jetting is not stated,
a ZX-4RR full system on the maker's own dyno (in the untested band, read
once), and an electronically switched R 1200 GS silencer with no power line.

**Change.** The 23 exhausts of any type whose fitting bikes all have at most
50.4 hp carry 1.053 as their peak-power factor; the 30 slip-ons whose fitting
bikes all have at least 80 hp carry 1.007 (and the same factor on the
display-only torque). Which rows those are is fixed by part number in
`seed_catalogs/exhaust_class.py`, so a fresh seed and the patch agree; the
guard test recomputes the lists from the catalog's fitment. The mass changes
35 of the rows carry (-1.5 to -8 kg) are kept, unsourced. Under 20 hp the
median quarter-mile gain halves (0.89 s to 0.43 s; the largest was 2.22 s,
the Daytona SE Asia system on a Splendor Plus, and no small-bike exhaust now
takes off more than 0.57 s); from 35 hp it is unchanged at 0.28 s, and a few
rows that gained under 5 % there now gain a little more. Big-bike slip-ons
now take a median 0.01 to 0.03 s off (at most 0.07 s), about a third of
before.

**Not changed.** Sixteen rows fit at least one bike between 50.4 and 80 hp
(the V-Strom 650, Versys 650 and Vulcan S systems, the cruiser-wide S&S
and Vance & Hines systems, the two Indian Chief systems, a Termignoni full
system, the universal SuperTrapp, and generic small-bike silencers that also
fit a 51 hp KTM 450 Rally or a 70 hp bike) and keep their values. So do the
37 full systems for bikes over 80 hp: only two tests of a full system on a
big bike were found here (Akrapovič's 2025 Hayabusa table, +4.3 %, and the
ZX-4RR above), too few for a class; section 9 later sources 27 of them from
Akrapovič's full-system tables. Four of the small rows,
and four of the untested ones, also fit two-stroke bikes, which a four-stroke
exhaust cannot; section 8 removes those fits, after which one of the
untested rows (Austin's "Racing 250cc Slip-On") fits only bikes up to 50 hp
and joins the small class (24 rows; 15 left in the gap). Section 11 later
adds the Hero Xtreme 160R full system, which fitted no bike until then (25
rows).

**Limits.** The small class spans 1.2 % to 11.4 % over eight bikes, so its
factor is good to a few per cent; the slip-on class rests on one maker's
tables plus one independent test. The tests are road-legal products with
their inserts in; race silencers without inserts were not tested separately
and get the same factor. Bike size is measured by catalog peak power, the
same scale as the bounds.

Guard: `tests/test_exhaust_class.py` (the module's tests are the evidence
file's, both reads print their figures and the borrowed Akrapovič tables were
read twice and need no map; each factor is the median over bikes; the class
lists are what the catalog's fitment gives at the bounds, and the bounds are
the catalog power of the 450SR and the V85 TT; every class row carries its
factor and no fixed hp figure and keeps its mass change, and the other
exhausts keep their values; through the simulator the factor holds on the
smallest and largest bike each row fits; the patch is idempotent and fixes an
unpatched copy; a fresh seed carries the same values). Data:
`scripts/patch_2026_12_15_exhaust_class.py`; the seed applies the same values
from `motoquant/database/seed_catalogs/exhaust_class.py`.

## 8. Fitment: four-stroke parts on two-stroke bikes

Family fitment rules match on maker, engine layout, displacement and
category. Twelve parts made for four-stroke engines had no stroke rule, so
they also reached the catalog's two-strokes in the same window (45
part-bike pairs): Red Baron's "Shorty Slip-On Indian 150-250" on an NSR250R
and a TZR250, Daytona's full system for SE Asian 150s on the Yamaha RX100,
RX135 and RXZ, the Race Dynamics ECU flash kit on an RD350 and an NS400R,
EJK's injector piggyback on seven carburetted two-strokes, and the HKS turbo
and Kraftwerks supercharger kits on the GT750 and the H2 Mach IV. None of
these can be fitted:

* a two-stroke's exhaust is an expansion chamber tuned to its port timing.
  The catalog sells chambers and their silencers as their own rows, with a
  two-stroke rule; the eight exhausts here are headers, link pipes or
  silencers made for four-stroke bikes (FMF's Powercore IV is its
  four-stroke line, SuperTrapp's universal slip-on is a four-stroke road
  silencer);
* a flash or an injector piggyback needs an injection ECU, and every
  two-stroke these two reached is carburetted;
* the two forced-induction kits are made for four-stroke sport bikes.

**Change.** Each of the twelve rows (`seed_catalogs/stroke_fitment.py`)
carries `stroke_type: 4` in its family match. Every four-stroke bike it
fitted still fits; only two-strokes drop out (`parts/compatibility.py` reads
a bike with no stroke field as a four-stroke). Nitrous kits keep reaching
two-strokes: nitrous is run on them. After the change no exhaust, engine-map
or turbo / supercharger row fits a two-stroke without a two-stroke rule, and
the guard test keeps it that way for new rows. One exhaust, Austin's "Racing
250cc Slip-On", lost eight two-strokes of up to 70 hp and now fits only bikes
up to 50 hp, so it takes the small-bike exhaust factor of section 7 (+5.3 %, in
place of +2.0 hp).

**Flagged, not changed.** Other fits look wrong but need each product's
fitment list as a source, which this change does not have (section 19 later
fixes the rows whose maker list could be read):

* bike-named rows from the Indian retailer catalog fit every bike of the
  same maker and displacement: the SC-Project R1 system fits the FZ1 Fazer,
  the Remus R1250GS slip-on fits the R 1250 RT, the HP Corse M1000RR slip-on
  fits the 2015-2018 S 1000 RR, the HP4 Race and the M 1000 XR, the
  Interceptor 650 slip-on fits the Shotgun 650 and Bear 650, and the NS200
  full system fits the 2007 Pulsar 200;
* the other way, Soupy's ZX-14 / ZZR1400 lowering links do not fit the
  catalog's ZZR1400;
* the catalog has no carburettor / injection field (every
  `engine_params.induction_type` is empty), so engine-map devices still fit
  carburetted four-strokes.

Guard: `tests/test_stroke_fitment.py` (every listed row carries the rule,
fits no two-stroke and lost only two-strokes; no exhaust, engine-map or
turbo / supercharger row reaches a two-stroke without a two-stroke rule; the
Austin slip-on carries the small-bike factor; the patch is idempotent and
fixes an unpatched copy; a fresh seed carries the same rule). Data:
`scripts/patch_2026_12_15_stroke_fitment.py`.

## 9. Part 3: full systems by engine layout from Akrapovič's tables

The full systems (headers, mid pipe and silencer) for bikes over 70 hp that
have no maker table of their own carried a fixed +3.5 to +13 hp. No
independent test met the rule (same bike and dyno, nothing else changed,
both peaks printed): magazine tests of full systems nearly always add a map,
an auto-tune or a fuel module, or print only a gain. Akrapovič prints a
stock-against-system table for many full systems, and twelve of those pages
say no remap is needed or say nothing about one:

| Bike (Akrapovič code) | Layout | Stock | System | Ratio |
|---|---|---|---|---|
| Honda CB650R / CBR650R (S-H6R11-AFT) | I4 | 61.3 kW | 64.7 kW | 1.055 |
| Kawasaki Z900 2017-2019 (E-K9R2 header, Slip-On Line) | I4 | 86.0 kW | 92.5 kW | 1.076 |
| Kawasaki Ninja ZX-6R 2024 on (S-K6R11-RC/1) | I4 | 86.5 kW | 92.2 kW | 1.066 |
| Kawasaki Z1000 2020 on (S-K10R8-ZC) | I4 | 94.9 kW | 102.7 kW | 1.082 |
| Suzuki Hayabusa 2025 on (S-S13R1-APLT, section 4) | I4 | 136.2 kW | 142.0 kW | 1.043 |
| Yamaha YZF-R7 (S-Y7R11-HAPT) | I2 | 51.8 kW | 52.7 kW | 1.017 |
| Yamaha MT-07 2021 on (S-Y7R2-AFC) | I2 | 52.1 kW | 53.8 kW | 1.033 |
| Suzuki GSX-8S / 8R (S-S8R1-EEC) | I2 | 58.2 kW | 61.9 kW | 1.064 |
| Triumph Trident 660 (S-T6R1-CQTBL) | I3 | 56.4 kW | 59.0 kW | 1.046 |
| Yamaha MT-09 2020 on (S-Y9R8-HEGEHT) | I3 | 81.5 kW | 82.6 kW | 1.013 |
| Yamaha MT-09 2025 on (S-Y9R15-HAPT/2) | I3 | 85.4 kW | 86.8 kW | 1.016 |
| Yamaha XSR900 2022 on (S-Y9R16-HDT/2) | I3 | 85.6 kW | 87.1 kW | 1.018 |

The inline fours gain more: their median is **1.066** (1.043 to 1.082), the
twins and triples' **1.018** (1.013 to 1.064), and every four beats five of
the seven twins and triples. All twelve together give 1.044. The three
Yamaha triples share one engine; counted once, the twin / triple median is
1.033. Each table was read twice, the second time by a reader that had only
the url, and both reads agree on every figure
(`scripts/mod_evidence_2026_12.json`, "full_systems"). Left out with the
reason: eight Akrapovič products whose pages say the system needs, or is
meant to run with, a remap (ZX-10R twice, CBR1000RR, GSX-R1000, S 1000 R/RR,
Z900RS, Street Triple 765, 790/890 Duke; the last two print no table), and
six magazine tests with an auto-tune, race fuel, an ignition module, a
recommended map or only a gain. The two closest to
the rule, an MCN YZF-R6 (+6.1 %) and a Bennetts YZF-R1M (+3.9 %; an air
filter may have changed as well), agree with the inline-four figure.

**Change.** The 21 full systems whose fitting bikes are all inline fours of
at least 94 hp (the CB650R's catalog power) carry 1.066; the 6 whose bikes
are all parallel twins or inline triples of at least 72.4 hp (the YZF-R7's)
carry 1.018 (`seed_catalogs/full_systems.py`). Run on every bike they fit
(405 pairs):

| Class | Pairs | Gain before, median (range) | ET gain before, median (max) | ET gain now, median (max) |
|---|---|---|---|---|
| inline four, 94-150 hp | 116 | +5.1 % (+3.8 to +13.3 %) | 0.12 s (0.48 s) | 0.15 s (0.37 s) |
| inline four, 150-200 hp | 158 | +5.5 % (+3.5 to +7.6 %) | 0.09 s (0.16 s) | 0.11 s (0.16 s) |
| inline four, over 200 hp | 124 | +4.7 % (+2.3 to +5.5 %) | 0.06 s (0.10 s) | 0.08 s (0.12 s) |
| twin / triple | 7 | +6.9 % (+5.2 to +7.5 %) | 0.17 s (0.28 s) | 0.05 s (0.10 s) |

Inline-four systems gain a little more than before, twin and triple systems
much less. The mass changes the rows carry are kept, unsourced. The full
systems for V-twins and V-fours (10 rows: cruisers, the FTR 1200, the 1290
Super Adventure, the V85 TT, the Panigale V4 R and RSV4 systems, and a
Termignoni system that fits both layouts) keep their values: no table for those
layouts was found without a remap (section 20 sources the Termignoni system
from the gains Ducati prints with the map). So do the two VMAX systems and the
R 1200 GS system, whose bikes the catalog codes as an inline four (the VMAX
is a V4) and an inline twin (the GS is a boxer).

**Limits.** Every figure is the exhaust maker's own, and for slip-ons that
maker's tables ran above the one independent test (section 7), so both
factors may be high. The twin / triple class rests largely on one Yamaha
engine. The 600 and 1000 cc rows that carry the inline-four factor were not
tested as such; their maker tables need a remap.

Guard: `tests/test_full_systems.py` (the tables are the evidence file's and
both reads print their figures; no used table needs a remap; each factor is
the median over bikes and the fours beat the twins and triples; the class
lists are what fitment, layout and the bounds give, less the rows coded with
the wrong layout; every class row carries its factor and keeps its mass
change, and V-twin and V-four systems are untouched; through the simulator
the factor holds; the patch is idempotent and fixes an unpatched copy; a
fresh seed carries the same factors). Data:
`scripts/patch_2026_12_15_full_systems.py`.

## 10. Not changed: values with no source (part 3 and later)

* **Power figures of V-twin, V-four and boxer full systems, of exhausts
  that fit bikes between 50 and 80 hp, and of every pod or cone filter, full
  intake, jet kit and two-stroke part.** Two-stroke chambers give +11-36 %.
  Part 2 (section 4) sourced the thirteen bike-specific Akrapovič exhausts
  that have a published table, sections 5 to 7 and 9 the engine-map devices,
  drop-in filters, small-bike exhausts, big-bike slip-ons and inline-four,
  twin and triple full systems as classes; the 13 V-twin, V-four, boxer and
  VMAX full systems, the 15 exhausts that fit a bike between 50.4 and 80 hp,
  and every intake and two-stroke power figure are still unsourced. That includes the
  BMC Race Air Filter (a "race kit" the row does not describe), the K&N,
  BMC, DNA, Sprint and KOSO pods and cones, the ProRam Hayabusa intake, the
  S&S Stealth air cleaner and the two-stroke reed valves, and the 0.15 to
  0.35 kg the filter rows take off, and the mass changes of every exhaust
  row outside section 4. The rev limits the Woolich
  flashes set are unsourced too. Leads for big-bike full systems are in the
  evidence file ("exhaust_classes", leads).
* **Exhaust + ECU synergy x1.10** and the other display-only synergy labels
  (the exhaust + ECU and exhaust + filter labels are removed in section 18).
* **Chains** (withdrawn in section 12): `chain_efficiency` x1.01-1.03 gave
  0.08 s on a 520 chain swap and 0.17-0.21 s for the EK 428 drag chain on
  8-20 hp singles, and did nothing on bikes with a wheel-dyno curve (the
  efficiency cancels). No measurement found: the one same-dyno chain swap found (a new D.I.D. 530
  O-ring chain and same-size sprockets on a ZX-11, motorcycle.com) went from
  120 to 118 hp, which the author puts down to the weather and a leaking head
  gasket, so it is not used; ProX's "40% less friction" for X-ring against
  O-ring is a maker's friction claim, not power. Many OEM chains come from
  the same makers (D.I.D., RK) as these rows.
* **Swingarm extensions**: -0.42 s to +0.68 s. A longer swingarm raises the
  wheelie limit and lowers the rear's static load, so a bike the simulator
  finds traction-limited gets slower (the 14-inch extension on a Hayabusa).
  No before/after timeslip found.
* **Clutch kits** change nothing in a quarter mile: the launch model does not
  read `mu_static`, `slipper_ratio`, `spring_preload_n` or a lockup clutch's
  `clutch_type`, so the MTC lockup clutches (a drag mod) do nothing.
* **Batteries**: every mass change is unsourced (up to 0.08 s). Two kinds look
  wrong on their face: the Yuasa YTZ10S row is labelled lithium and takes
  1.85 kg off, though the YTZ10S is the GSX-R1000's own sealed lead-acid type;
  and three lead-acid replacements (Amaron, Exide) add 0.45-0.85 kg.
* **Lowering kits and straps**: the CoG drops about half the ride-height drop
  (-0.02 to -0.13 s); no test.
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

## 11. Every value says whether it is sourced

The audit's rule is to mark a value with no source rather than guess a new
one. The mark now lives in the data: each parts row's `specifications`
carries `unsourced`, the sorted paths it writes that are neither the product
itself nor covered by a source mark
(`motoquant/database/seed_catalogs/value_sources.py`, applied by the seed and
by `scripts/patch_2026_12_15_value_sources.py`).

* **Product values** need no test: a sprocket's tooth count, a chain's link
  count, a swingarm extension's length, a fitted wheelie bar, quickshifter,
  air shifter, two-step, reed valve or expansion chamber, a slipper or
  lockup clutch's type, a turbo's boost type and intercooler type, and a
  nitrous kit's labelled shot.
* **Sourced values** are covered by a mark: `power_source` (a measured class
  gain, sections 5 to 7 and 9) covers power; `dyno_source` (a maker's dyno
  table, section 4) covers power and the maker's weight change.
* **Estimates** are everything else.

| Slot | Parts that change the bike | With an estimate | Estimated paths (rows) |
|---|---|---|---|
| exhaust | 134 | 87 | mass 70, power 39, tuned rpm 14 |
| sprocket | 59 | 0 | |
| ecu | 46 | 5 | rev limit 5, launch rpm 5 |
| air filter | 34 | 25 | power 15, mass 11 |
| boost kit | 31 | 25 | mass 25, boost 14, spool time 9, intercooler effectiveness 2 |
| brakes | 30 | 30 | mass 30 |
| suspension | 30 | 30 | mass 30 |
| chain | 19 | 4 | mass 4 (chain efficiency withdrawn, section 12) |
| clutch kit | 24 | 22 | engage rpm 9, spring preload 8, slipper ratio 7, mass 7, mu 4 |
| quickshifter | 24 | 24 | shift time 24, mass 5 |
| battery | 22 | 22 | mass 22 |
| fuel system | 14 | 14 | power 9, mass 5 |
| bodywork | 10 | 10 | mass 9, Cd 3, frontal area 2 |
| wheelie bar | 9 | 9 | mass 9 |
| swingarm extension | 8 | 0 | |
| lowering kit | 8 | 8 | CoG height 8, mass 2 |
| powervalve controller | 5 | 5 | power 5 |
| cylinder head | 4 | 4 | compression 4, power 4 |
| ignition | 4 | 4 | power 4 |
| exhaust servo | 1 | 1 | mass 1 |

In all, 516 parts change the bike, 329 of them carry at least one estimate,
and 76 carry an estimated power figure (522, 350 and 76 before section 12;
15 of the 19 chains write only their link count, which no physics reads). Most estimates are mass changes
(230 rows): no maker weight was read for them.

`tests/test_value_sources.py` is the reviewer: every path a part writes must
be classified (product or estimate) and must be a real config field, and
every row's mark must match what it writes, so a part added later with a new
kind of value, or a sourced value that loses its mark, fails until it is
dealt with. The counts above are pinned there.

**Fitment fix.** The Daytona full system for the Hero Xtreme 160R fitted no
bike: its family rule asked for a 428 chain, and the catalog's Xtreme 160R
runs a 520. An exhaust does not depend on the chain, so the key goes (seed
and patch). The system now fits its bike (15.2 hp) and joins the small-bike
exhaust class (section 7, now 25 rows): +1.8 hp (+11.8 %) becomes +5.3 %. It
was the only part in the catalog that fitted no bike; the test now checks
that none does. Thirteen other non-drivetrain rows (SE-Asian 150 ECU,
quickshifter, filter and exhaust rows, and bike-named exhausts for the R1,
GSX-R1000, Interceptor 650 and others) still use chain pitch to narrow their
fit, which works only while the catalog's chain data is right.

## 12. Withdrawn: values physics does not allow

The test for a value nobody has measured: if it stays inside what physics
allows, it keeps its number and its `unsourced` label (section 11); if
physics does not allow it, it is withdrawn. A withdrawn value leaves the
row's parameters, so the simulator stops applying it, and is kept in the
row's `specifications["withdrawn"]` with its column and rule
(`motoquant/database/seed_catalogs/withdrawn_values.py`, applied by the seed
and by `scripts/patch_2026_12_15_chain_efficiency.py`).

**Chain efficiency gains (21 chains).** Each multiplied the drivetrain's
chain efficiency by 1.01 to 1.03 (RK and EK X-rings 1.02, D.I.D. and Regina
O-rings 1.015, the 428 commuter chains 1.01, the drag chains 1.02-1.03). The
bike's own chain efficiency is 0.95 (small and mid sport and naked bikes) or
0.97, so the gain says a new sealed chain removes a fifth to nearly all of
the loss of the OEM sealed chain it replaces: x1.03 on 0.97 is 0.999, a
lossless chain. The OEM chains are the same O-ring and X-ring designs from
the same makers, and the one same-dyno chain swap found went the other way
and is confounded (section 10). The chains keep their link counts; the four
chain rows with a mass change keep it. Effect: a chain swap no longer takes
0.08 s off a 520 bike or 0.17-0.21 s off an 8-20 hp single; every chain now
changes the quarter mile by 0.000-0.009 s (the mass rows) or not at all.

**To reverse it**, run
`withdrawn_values.restore_withdrawn(conn, ["chain_efficiency"])` on the
database (it puts back each row's exact multiplier) and delete the rule from
`WITHDRAWALS`, or the next reseed withdraws it again; then run
`value_sources.apply_unsourced_marks(conn)` and put the pinned counts in
`tests/test_value_sources.py` back to 522 / 350.

`tests/test_withdrawn_values.py` pins the 21 old values, checks that no part
in the catalog writes a chain efficiency (a new part that does fails), that
restoring and withdrawing again gives the shipped rows exactly, and that a
fresh seed carries the withdrawal.

**The same test on nitrous, wheelie bars, batteries and clutches.**
Nitrous, wheelie bar and clutch values stay inside what physics allows and
keep their values and `unsourced` labels. Three battery savings break the
bound on the bikes the rows are sold for; their fitment and type now follow
the maker data and the savings are withdrawn. Reads are in
`scripts/mod_evidence_2026_12.json` ("bounds"), each figure read twice.

* **Nitrous shots** are the product (the jetting a kit is sold with) and
  stay. The largest shot against engine size is the NOS 20-shot on the Hero
  Xtreme 160R (163 cc, 15.2 hp): 35 hp is a brake mean effective pressure of
  about 23 bar, more than twice a road engine's, but inside what nitrous and
  boosted racing engines run, and Nitrous Express sells its single-cylinder
  kit jetted for 10, 15, 20 or 25 hp for "any single cylinder engine". The
  simulator has no engine-durability model, so it cannot say the engine
  breaks. Two leads: Nitrous Express says never to engage a system below
  3,000 rpm, and the simulator ramped the shot in from the start of the run
  at any rpm above 1,000 (section 14 now arms it only inside the makers'
  window); and six kits (NX 20, 40, micro 15 and dual 60, ZEX
  35 and 50) carry no mass although each has a bottle (the other eleven add
  3.5-6.5 kg, unsourced). A missing mass cannot be withdrawn, and no kit
  weight was found to put in.
* **Wheelie bars** raise the wheelie limit, which is physics. Every bar acts
  as 450 mm long (the config default); the 4 to 16 inch lengths in the
  names are not read, and no source says what those inches measure (the
  bar, or the reach behind the tyre), so the length is not changed.
* **Clutch kits** change nothing in a quarter mile (section 10). Their
  friction, spring and slipper values sit near the config defaults and stay
  labelled.
* **Batteries**: a battery cannot save more than the battery it replaces
  weighs. Three rows broke that bound on the bikes they are sold for, so
  their fitment and type follow the maker data and their savings are
  withdrawn (rule `battery_saving`, `seed_catalogs/battery_rows.py`,
  `scripts/patch_2026_12_15_batteries.py`):
  * Antigravity RE-START "BMW M1000RR", -2.2 kg: the M 1000 RR comes with
    BMW's M Lightweight Battery (lithium-ion, 12 V / 5 Ah, standard
    equipment), which weighs 1,288 g, so the saving is impossible on it. The
    row fitted the S 1000 RR, HP4 Race and M 1000 XR too; it now fits the
    two M 1000 RR entries it is named for (a new `models` key in family
    rules, `parts/compatibility.py`). The replacement's weight is not
    published, so no saving goes in.
  * Yuasa YTZ10S "lithium", -1.85 kg on the GSX-R1000: Yuasa's YTZ10S is an
    AGM battery weighing 3.2 kg, and Yuasa lists the YTX12-BS (9.2 lb,
    4.2 kg) for the 2001-04 GSX-R1000, the YT12A-BS (7.7 lb, 3.5 kg) for
    2005-16 and the YTZ10S itself for 2017-20, so it saves 1.0, 0.3 or 0 kg.
    The July 2026 retailer scrape had already found the row sold as AGM.
    The row is now named and typed AGM.
  * Motobatt MBTX20UHD (AGM, 6.5 kg), -2.0 kg on every bike from 300 cc: it
    replaces the 20 Ah batteries (YTX20L-BS, YTX20HL-BS, GYZ20HL and their
    YTX20 / YB16 forerunners). Yuasa lists those for the Harley-Davidson
    Softails of 1991-2022, the V-Rod of 2007-17, and Indian's Chief Dark
    Horse (2016-22) and Challenger (2020-22); in the catalog that is the
    Fat Bob 114, Street Bob 114, Low Rider S 117, Low Rider ST, V-Rod
    Muscle, Chief Dark Horse and Challenger, which it now fits. Those
    batteries weigh 13.9-15.7 lb (6.3-7.1 kg), so it changes the bike's
    weight by -0.6 to +0.2 kg, not -2.0. The dealer's own model list
    (Softail, Dyna, Sportster, FX to 2012, Gold Wing, Road Star and others)
    names no catalog bike in its years.
  The catalog has no OEM battery type or weight per bike, so the other
  battery mass changes stay estimates against an unknown; per-bike battery
  data would turn them into measured differences.

## 13. Stock-side leads seen on the way (other lanes)

* Benda LFC 700: stock 15.03 s, 13.21 s with any front sprocket fitted (the
  stock gearing looks wrong).
* Yezdi 250 Classic: trap 81 km/h.
* Honda CR500R geared low.

## 14. Nitrous: armed only where the makers allow

The simulator added a nitrous shot from the start of the run at any engine
speed above 1,000 rpm, kept it on through the rev limiter, and ramped it in
over 1.5 s. No instruction sheet describes that ramp. Eight documents from the
makers whose kits the catalog carries (Nitrous Express, NOS, ZEX), each read
twice (`scripts/mod_evidence_2026_12.json`, "nitrous_window"), give the rules
below, and the simulator now follows them in Python and in the Rust core.

| Rule | What the makers say | In the simulator |
|---|---|---|
| Arm at wide-open throttle | NX power-sports sheet: a wide-open-throttle micro-switch, or a TPS module at "90% or more"; NX 62110: the solenoid clicks above 90 % throttle; NOS: "only at wide-open throttle"; ZEX 82080 and 82239: a TPS switch at wide-open throttle | Every run is at wide-open throttle. While the launch holds a bike at its wheelie or grip limit, the extra torque is not passed to the tyre, as with a rider short of full throttle, so the shot changes nothing there (traction check below). |
| Not below 3,000 rpm | NX: "Never engage the system below 3,000 RPM's."; NOS: "at engine speeds above 3000 RPM" (ZEX's car kit says 2,500 rpm; its motorcycle sheet gives no figure) | `constants.N2O_MIN_RPM = 3000`: no shot below it (was 1,000 rpm) |
| Never on the rev limiter | ZEX 82080: "Don't activate or have the system activated when you hit the stock rev limiter."; NX 62110: "If the rev-limiter is engaged with the N2O system on, serious engine damage could result." | No shot above redline, where the soft cut starts (it stayed on through the cut) |
| Off during shifts | Not stated; closing the throttle for a shift opens the throttle switch | Already so: the engine makes no torque while shifting |
| Progressive controller | NX sells its controllers (PN 15957P, 15835P) as separate parts, "if traction is a problem"; no other document lists one | `n2o_ramp_duration_s` defaults to 0 s: the shot is full once armed. A config that sets a ramp time still ramps from the start of the run. No catalog kit sets one. |
| Wet or dry | Per kit | Each kit's `type` (wet, dry, dry plate, direct port, wet EFI) stays in its specifications; the model gives the same power either way |

Four rows have no maker sheet: the two DynoTune Harley kits (DynoTune sells
generic kits through eBay listings, and none found states a rule), the Schnitz
"Indian market" kit and the Holley "Sniper 75-Shot Hayabusa Direct" (neither
product was found; Holley's Sniper nitrous line is carbureted plate kits for
cars). They take the Nitrous Express and NOS rule.

**Not adopted: NX's RPM window switch.** The 62110 sheet says a window switch
"should be used to disengage the N2O system 200 RPM's before the rev-limiter
activates". The switch is a separate part (NX PN 18959), and many bikes shift
at redline in the simulator, so cutting 200 rpm early takes the shot off the
top of every gear: up to 0.35 s on a 51-pair sample (Kawasaki W800 with the
NOS 40-shot). It stays a lead, for a build that lists the switch.

**Stored configs.** Every catalog bike's stored config spelled out the old
1.5 s default, and that stored value is what a nitrous part meets on a catalog
bike, so the new default alone would not have reached the builds (and `db seed`
would have minted a new config version for every bike).
`scripts/patch_2026_12_15_nitrous_ramp.py` rewrites that one key to 0 in all
547 rows (last in `RESEED_CHAIN`); the rows are naturally aspirated, so no
stock time moves.

**What it changes on the builds.** 328 kit and bike pairs (17 kits, up to 25
fitted bikes each): median change 0.000 s, 274 within 0.005 s. 49 are quicker,
by up to 0.19 s, where the 1.5 s ramp held back a bike that is not held by
grip or wheelie at the launch: small bikes with a large shot (Bajaj Avenger
220 and Honda CB400X with the NOS 20-shot, -0.19 and -0.17 s) and Harleys
(Iron 883 and Road Glide with the NX V-twin Piranha, -0.14 and -0.13 s). Five
are slower, by up to 0.044 s, where the shot is now cut on the limiter in top
gear (Suzuki GT750 and Honda X-ADV 750 with the NOS 40-shot, +0.044 and
+0.041 s; TVS Apache RTR 160 4V with the NOS 20-shot, +0.037 s). Litre bikes
barely move, because they are held by grip or wheelie for longer than 1.5 s.

**Traction check: a shot in first gear.** The three reference bikes launch at
their wheelie limit (the K5's front tyre carries 47 N at its lightest in first
gear). With a 25, 50 or 100 hp shot from the start:

| Bike | 60 ft change | First gear (time to the stock 1-2 shift speed), 25 / 100 hp | Whole quarter, 25 / 100 hp | Shot in first gear only, 100 hp |
|---|---|---|---|---|
| GSX-R 1000 K5 | 0.000 s | -0.028 / -0.032 s | -0.19 / -0.39 s | -0.013 s |
| YZF-R1 4C8 | 0.000 s | -0.081 / -0.095 s | -0.24 / -0.55 s | -0.050 s |
| Hayabusa Gen1 | 0.000 s | -0.037 / -0.067 s | -0.23 / -0.63 s | -0.039 s |

The physics core shows it without any fitted term: the launch is capped at the
wheelie or grip limit, so the shot does nothing to the 60 ft time and four
times the shot buys almost nothing more in first gear; the gain comes from
the later gears. It cannot cost time here, because the launch model holds the
limit whatever the torque (a perfect clutch and throttle hand). A rider who
lets the tyre spin is not modelled; that is what NX's progressive controller
is sold for.

Nothing here moves a stock bike: the pinned reference times are bit-identical
and `make accuracy` matches the committed baseline. Python and the Rust core
give identical times on the full parity sweep (1,947 of 1,947 cases, every
catalog bike plus the stress set, which includes nitrous with and without a
ramp; `reports/native_parity_2026-12-15.json`). The browser engine's 70
fixture cases, regenerated with `make wasm`, also pick up catalog changes made
since their last regeneration. Guard:
`tests/test_nitrous_window.py` (window, instant shot, controller ramp, catalog
kits, two reads of every source, the traction check on the three reference
bikes).

## 15. Whole builds against published tests

Every check so far looked at one part. This one takes builds a magazine put
together and measured, fits the catalog's nearest parts to the catalog bike
the way the app does (`plan_build`, then `apply_part_to_config` in the planned
order), runs the result under the conditions the source states, and puts the
error next to the same bike's stock error. Where the source printed a stock
pass or a stock dyno peak from the same session, that is the stock error;
otherwise it is the headline's own bound row for the bike, under that row's
conditions.

**Tests.** Four Cycle World articles met the rule (scripts/build_tests.json;
each figure read twice, the second time by a reader that had only the url;
both reads agree on every scored figure):

* **Kawasaki ZX-10R 2011, "Kryptonite Express" (May 2011).** One stock and
  one built bike at Speedworld Raceway Park, Arizona, 1,300 ft, timed
  uncorrected on the same day: stock 9.93 s at 144.14 mph, built 9.40 s at
  154.22 mph (Rickey Gadson, 60 ft 1.62 s). The build: LeoVince
  GP Pro slip-on and a link pipe that drops the exhaust valve, Bazzaz Z-Fi,
  quick shifter and self-mapping module, secondary throttle plates removed,
  16/41 sprockets (stock 17/39), Brock's front lowering kit, a Roaring Toyz
  rear lowering link, fork tubes raised 1.25 in, the axle moved back, clutch
  springs and VP MR 12 race fuel. With the throttle plates out and nothing
  else changed, the trap rose to 145.21 mph.
* **Ducati 1098S with the Ducati Corse kit (June and August 2007).** Termignoni
  exhaust, kit air filter and ECU chip; 149.97 hp at the rear wheel and
  434 lb with a full tank (spec panel), 9.84 s at 145.64 mph and, in a later
  comparison, 9.79 s at 147.12 mph. No stock 1098 was run. Venue and weather
  are not stated.
* **Suzuki GSX-R1000 2009, Graves full system (May 2010).** Stainless Graves
  system tuned with a Dynojet Auto Tune: 158 hp at 11,600 rpm stock, 165 hp at
  12,500 rpm built. The system weighs 9.6 lb against the stock 29.4 lb.
* **Kawasaki ZX-10R 2006, "Quick Fix" (July 2007).** Stock ECU, LeoVince
  slip-ons and a Uni foam filter: 162.8 hp stock, 165.0 hp built.

Parts with a catalog counterpart are matched exactly where the product is in
the catalog (Bazzaz Z-Fi, Dynojet Auto Tune, Brock's radial lowering kit, the
sprockets) and otherwise by a part of the same kind, which carries its class
value; what has no counterpart is listed as not modelled.

**Results** (`reports/build_validation_2026_12.json`; err = sim - measured):

| Build | Stock error | Build error | Measured change | Sim change |
|---|---|---|---|---|
| ZX-10R 2011 drag build, same session | +0.255 s, -0.17 mph | +0.617 s, -7.08 mph | -0.530 s, +10.08 mph | -0.168 s, +3.17 mph |
| 1098S kit, mean of two passes | +0.062 s, -1.18 mph (Sport Rider's stock 1098) | +0.267 s, -0.02 mph | (no stock pass) | |
| 1098S at its measured 150 hp and 434 lb | | +0.377 s, -2.87 mph | | |

| Build | Measured gain at the dyno | Catalog gain | Difference |
|---|---|---|---|
| GSX-R1000 2009, full system + Auto Tune | +4.43 % | +10.65 % (1.066 x 1.038) | +6.2 points |
| ZX-10R 2006, slip-ons + filter | +1.35 % | +2.21 % (1.007 x 1.015) | +0.9 points |
| 1098S kit (peak, against the build's 149.97 hp) | | catalog build 160.2 hp (152.3 after section 20) | +6.8 % (+1.6 %) |

**What it shows.**

* *Power parts stacked together run high.* Both dyno builds gained less than
  the catalog's factors multiplied together. On the GSX-R1000 the full system
  and the tuner together made +4.4 %; the catalog's full-system factor alone is
  +6.6 % and the map device adds 3.8 % on top. The 1098S kit's catalog parts
  (a +10 hp Termignoni system and a +2.2 hp filter, both unsourced, and a map
  device) give the bike 160 hp at the wheel; Cycle World measured 150.
  (Section 20 gives the Termignoni system Ducati's printed gain with the map
  and skips the map device: 152.3 hp.)
* *The drag build gained far more than its catalog parts, because its biggest
  gains have no catalog part.* The stock ZX-10R ran within 0.17 mph of the
  sim's trap at this session, so the catalog's stock power is right for it.
  The build trapped 10.1 mph faster; the catalog build gives 3.2 mph. To trap
  154.2 mph the sim needs about 207 hp at the wheel on its sea-level day
  (197 hp at 1,300 ft), 26 % more than the stock bike's 163.7 hp and 21 % more
  than the catalog build's 171.2 hp. The article names where it came from: the
  stock ECU's throttle and exhaust-valve control "substantially limits
  top-end horsepower", and the build removed the secondary throttle plates and
  the exhaust valve and ran race fuel. Those are lifts of one model's own
  restrictions, which section 5 already keeps out of the map-device factor.
* *The drag set-up launches better than the sim gives it.* Even with the trap
  matched, the sim runs the build in 9.78 s, 0.38 s slower than the 9.40 s
  pass, and its 60 ft is 1.77 s against Gadson's 1.62 s. The sim's 60 ft
  moves only from 1.784 s stock to 1.769 s built: the catalog holds one
  lowering part per bike (front kit fitted, rear link not), and the moved axle
  and raised forks have no part.
* *The measured 1098S runs slow in the sim.* At the measured 150 hp and
  434 lb the sim traps 2.9 mph low and runs 0.38 s slow. The catalog build
  matches the trap only because it carries 10 hp more than the bike had. The
  pass's venue and weather are not stated, so part of this may be the day.

**Not changed.** Every finding rests on one test, and two of the four builds
include a tuner, which the class rules leave out. No value moves here. The
leads, for a later pass:

1. *Stacking:* find same-dyno tests of an exhaust plus a map device against
   stock, to decide whether a map device adds its full 3.8 % on top of an
   exhaust (section 5's tests measured devices on otherwise stock or already
   piped bikes).
2. *Restriction parts:* throttle-plate removal, exhaust-valve eliminators and
   link pipes, and flashes that lift a model's own limit (the catalog's servo
   eliminators are mass-only rows).
3. *Drag chassis set-up:* front and rear lowering share one slot; axle
   position and fork height have no part.
4. *Exhaust mass:* the Graves system is 8.98 kg lighter than the 2009
   GSX-R1000's stock system; the catalog's 1000 cc full systems carry
   -4.7 to -6.6 kg (unsourced). The catalog has no Graves part, so nothing is
   set from it.

Guard: `tests/test_build_validation.py` (every scored figure equals both reads;
the 1098S weight and power are the spec panel read twice; every named part
fits and is applied, or is skipped for the reason the test file states
(section 17); no benchmark row is one of these tests and the headline's
scripts never read them; the committed results are what a fresh run gives).
Regenerate with `python scripts/build_validation.py --write`. Stock times and
the headline do not move: nothing here is scored or fitted.

## 16. Full systems on 62 hp parallel twins

Section 7 left sixteen exhausts (fifteen after section 8) without a class
because they fit a bike between 50.4 and 80 hp, and section 9's twin and
triple class started at the YZF-R7's 72.4 hp. Two more of Akrapovič's
full-system tables cover that band, for the Kawasaki 650 parallel twin, and
both pages say the system needs no remap:

| Bike (Akrapovič code) | Layout | Stock | System | Ratio |
|---|---|---|---|---|
| Kawasaki Versys 650, 2020 on (S-K6R10-HEGEHT) | I2 | 45.7 kW | 48.3 kW | 1.057 |
| Kawasaki Ninja 650 / Z650, 2017 on (S-K6R13-AFCRT) | I2 | 45.7 kW | 48.2 kW | 1.055 |

Each was read twice, the second time by a reader that had only the url, and
both reads agree on every figure (`scripts/mod_evidence_2026_12.json`,
"full_systems"). Left out: Akrapovič's EC-approved Z650 system with its
catalyst (S-K6R14-HEGEHT/1), whose page prints only "+1.5 kW" and no peak;
against the racing system's stock figure that would be +3.3 %.

**Change.** The twin and triple class is now the median over nine bikes,
**1.033** (was 1.018 over seven; leave one bike out: 1.025 to 1.039; the
three Yamaha triples counted as one engine: 1.046; without the two Kawasaki
tables it is still 1.018). Its lower bound is the smallest tested bike's
catalog power, now 68.0 hp (Ninja 650 2020-2024 and Versys 650 2015-2024).
Every inline four still gains more than at least five of the nine twins and
triples; the four-cylinder factor stays 1.066.

At the new bound two more rows qualify by fitment and layout. One joins: the
LeoVince LV-10 full system for the Versys 650 (it carried +5.2 hp). The other,
SC-Project's CR-M system for the V-Strom 650, fits a bike the catalog codes as
a parallel twin; the V-Strom 650 is a 90-degree V-twin, a layout no table
covers, so it joins the rows coded with the wrong layout and keeps its value
(section 20 gives it its own bike's table). The Vulcan S system (61 hp) stays below the bound.

Run on every bike they fit (8 pairs), the seven class rows now take a median
0.09 s off the quarter mile (at most 0.15 s, the Arrow system on the Trident
660, which also carries -4.5 kg), against 0.05 s before; the Versys 650
system drops from 0.23 s (its fixed +5.2 hp was +7.6 %) to 0.10 s.

**Still in the 50-80 hp gap** (14 rows): the cruiser-wide S&S and Vance &
Hines systems and slip-ons (their smallest bikes are the Iron 883, 53 hp, and
the Forty-Eight, 66 hp), the two Indian Chief systems (79 hp), the V-Strom 650
slip-on and full system, the Vulcan S system, the Termignoni titanium system
(its smallest bike is the Scrambler Icon 800, 73 hp), the universal SuperTrapp
slip-on (397 bikes from 20 to 306 hp, which no single factor fits), and three
small-bike rows whose only bike above 50.4 hp is the 51 hp KTM 450 Rally.
Section 20 sources two of them, the V-Strom 650 and Termignoni systems.

Guard: `tests/test_full_systems.py` (tables equal the evidence file and both
reads; no used table needs a remap; the factor is the median over nine bikes;
the bound is the catalog power of the Ninja 650 and Versys 650; the class list
is what fitment and layout give, less the wrong-layout rows; every class row
carries 1.033). The shipped catalog was patched with the existing
`scripts/patch_2026_12_15_full_systems.py` and
`scripts/patch_2026_12_15_value_sources.py` (seven rows change; the Versys 650
system's power is no longer marked unsourced: 325 parts marked, 75 for power).
No stock bike moves: the reference times are bit-identical and `make accuracy`
matches the committed baseline.

## 17. Stacked power parts: the product holds, except on litre superbikes

Section 15 found stacked power parts too high: Cycle World's GSX-R1000 gained
+4.4 % from a full system and a tuner, and the catalog gave +10.7 %
(1.066 x 1.038). The app applies parts one after the other, so a build gains
the product of its parts' factors. This section tests that product on every
published package of breathing and fuelling parts found where the same bike
on the same dyno is measured before and after, and both peaks are printed
(`scripts/mod_evidence_2026_12.json`, "breathing_packages"; each figure read
twice, the second time by a reader that had only the url, and both reads agree
on every figure used).

**Packages against the product of the current class factors**
(`scripts/package_combination.py`; residual = ln(measured / product)):

| Package (dyno) | Parts added (class factors) | Measured | Product | Residual |
|---|---|---|---|---|
| Kawasaki Z800, stock (Dynojet 250i) | slip-on 1.007, filter 1.015, map device 1.038 | 1.0604 | 1.0609 | -0.05 % |
| Kawasaki Ninja RR Mono, stock (Dynojet 250i) | exhaust 1.053, map device 1.038 | 1.1273 | 1.0930 | +3.09 % |
| Yamaha MT-09 on an Akrapovič slip-on (Dynojet 250i) | filter, map device | 1.0672 | 1.0536 | +1.29 % |
| H-D Low Rider S 2016 on a Bassani system | map device | 1.0000 | 1.0380 | -3.73 % |
| Yamaha Super Ténéré 2014, stock "about 85 hp" | slip-on + mid pipe (full system 1.033), ECU map | 1.2118 | 1.0723 | +12.23 % |
| Suzuki GSX-R600 2014, stock (K&N's DynoJet) | Akrapovič full system 1.066, Bazzaz with auto-tune | 1.0725 | 1.1065 | -3.12 % |
| Suzuki GSX-R600 2014 on that build | K&N Hi-Flow 1.015 | 1.0135 | 1.0150 | -0.15 % |
| Yamaha YZF-R6 2025, Akrapovič table with the required Dynojet map | full system, map | 1.0677 | 1.1065 | -3.57 % |
| Honda Africa Twin 2025, Akrapovič table with the mandatory map | full system 1.033, map | 1.0954 | 1.0723 | +2.14 % |

The median residual is -0.05 % (mean +0.90 %). A diminishing factor `d` on
every part after the first (`r = f1 x prod(1 + d (f_i - 1))`), fitted to the
nine packages, comes out at **0.99**, and left out one package at a time it
predicts no better than the plain product (median absolute error 3.13 %
against 3.09 %; mean 3.75 % against 3.26 %). Without the Super Ténéré, whose
stock figure is approximate, `d` is again 0.99 (2.63 % against 2.62 %). A cap
on the total would only hurt: the largest measured gain, +21 %, is also the
one the product misses most from below. So **outside litre superbikes the
product stays**: these tests do not support a combination rule.

**Litre superbikes are different.** Their makers sell full systems with a map.
Of the Akrapovič tables found for sport-category four-cylinder bikes of 990
to 1,110 cc, six say the ECU "must be remapped", that remapping "is required"
or "mandatory", or that a special map "has to be used", and three only
recommend a remap. The six that require it measure the system and its map
together:

| Bike (Akrapovič code) | Stock | System + map | Ratio |
|---|---|---|---|
| Honda CBR1000RR 2019 (S-H10R8-APLT) | 130.3 kW | 133.0 kW | 1.0207 |
| Suzuki GSX-R1000 2024 (S-S10R11-APLT) | 134.6 kW | 137.4 kW | 1.0208 |
| Aprilia RSV4 1100 2021 (S-A10E9-RC, section 4) | 149.7 kW | 154.3 kW | 1.0307 |
| Kawasaki ZX-10R/RR 2021 (S-K10R10-RC) | 137.8 kW | 142.9 kW | 1.0370 |
| Kawasaki ZX-10R 2020 (S-K10R9-ZC) | 136.2 kW | 143.5 kW | 1.0536 |
| Honda CBR1000RR-R 2023 (S-H10E3-APLT, section 4) | 143.8 kW | 152.8 kW | 1.0626 |

Median **1.034**. Every one is below the 1.1065 the app gave a 1000 cc
full system with a map device, and below even the inline-four factor alone
(1.066). Left out one bike at a time, the median of the other five misses by
1.58 % (at most 3.04 %); the old product misses by 6.79 %. The three tables
that only recommend a remap (YZF-R1 2025, 139.9 to 143.0 kW; S1000RR 2021,
148.5 to 149.3 kW; the S1000R/RR Evolution system, 166.1 to 168.7 hp) are
left out, since their figures may be without one; with them the median would
be about +2.2 %.
The GSX-R1000 2024 and YZF-R6 2025 pages print the same "max gain" line
(+7.8 kW): it is the largest gain on the curve, not the peak difference, and
only the peaks are used.

**Change.** A third full-system class, *litre superbike*: a full system with
no maker table of its own whose fitting bikes are all sport-category inline
fours or V4s from 990 to 1,110 cc (tested bikes run from 998 to 1,099 cc;
the 1,103 cc Panigale V4 is inside) carries **1.034** and
`includes_ecu_map`, so it holds the engine-map slot as Akrapovič's maker rows
do (section 4, part 2). Twelve rows join
(`seed_catalogs/full_systems.LITRE_SUPERBIKE_FULL_SYSTEMS`): the ten 1000 cc
inline-four systems that carried the inline-four factor (generic 1000 cc
systems from Yoshimura, M4, Two Brothers, SC-Project and Akrapovič, and the
R1, S1000RR, GSX-R1000 and ZX-10R systems), and the Arrow Panigale V4 and
LeoVince RSV4 systems, whose +9.2 / +8.8 hp were unsourced. Their mass changes
stay. The inline-four class keeps 1.066 for the other eleven rows (600s,
nakeds, Hayabusa). (Section 19 later moves the SC-Project R1 system, which
had stayed out only because it also fitted the FZ1 Fazer: thirteen and ten.)

What the user sees: a map device after one of these systems is skipped with
the reason "the exhaust's power figure already includes an ECU map" (the
planner's wording for every map-holding exhaust now). As before, the first
part requested in a slot wins: asked for in the other order, the map device is
fitted and the system is skipped.

**Effect.** Run on every bike they fit (273 pairs), the twelve systems take a
median 0.054 s off the quarter mile (at most 0.107 s), against 0.097 s before
on their own and 0.148 s with a map device stacked. The whole-build check now
gives the Graves GSX-R1000 build +3.40 % at the dyno against Cycle World's
+4.43 % (was +10.65 %): the Auto Tune is skipped, the system's 1.034 stands
for both. The other three builds do not change.

**Synergy labels (next change).** The build recommender shows two breathing
"synergies" (`recommendations.SYNERGIES`, section 10): "Full exhaust + ECU
flash unlocks ~10% more power than either alone" (x1.10) and exhaust plus
high-flow filter (x1.05). They never touch a time, but they tell users that
the parts gain more together than apart. The packages say otherwise: `d` is
0.99, not above 1, and the K&N filter on the GSX-R600's piped and tuned
engine gained +1.35 %, about what a filter gains on a stock one. Section 18
removes them.

**Lead (not changed).** On the two 600 supersports the full system plus a
map measured about the inline-four factor alone (R6 2025 +6.8 %, GSX-R600
+7.3 %, against 1.066), so a map device on a 600 with a full system may add
little. Two packages are not enough to change the 600s' rule.

**Fitment lead.** The six generic "1000cc" full systems fit nine bikes no
1000 cc sportbike exhaust fits in practice: the supercharged H2, H2R, H2 SX,
Z H2 and Tesi H2, the Ninja 1000 / 1000SX sport tourers, the carburetted
FZR1000 EXUP and the M 1000 XR. They carried the inline-four factor there
before and carry the litre factor now; a header pattern is specific to an
engine, so these rows should fit by model, which needs the makers' fitment
lists.

**Effects the build set shows the sim lacks** (candidate parts, none added
here):

| Effect | Seen in | What a part needs before it carries a value |
|---|---|---|
| Restriction removal: secondary throttle plates out, exhaust valve deleted or held open | Kryptonite ZX-10R (trap 144.1 to 145.2 mph with the plates out alone) | same-bike, same-dyno or same-strip tests with only that change, per model (a model's own restriction is not a class); the catalog's servo eliminators stay mass-only until then |
| Derestriction flash (lifting a model's own rpm, gear or throttle limit) | Kryptonite ZX-10R ("substantially limits top-end horsepower") | the model's limit and a before/after dyno of the flash on that model; a value per model, not the map-device class (section 5 keeps such tests out) |
| Race fuel (VP MR 12 and similar) | Kryptonite ZX-10R | same-bike dyno or strip tests on pump and race fuel with the map unchanged; the sim also needs fuel as a run condition, since a race-fuel gain depends on compression and timing |
| Drag chassis set-up: rear lowering link together with a front kit, axle position, fork height | Kryptonite ZX-10R (60 ft 1.62 s against the sim's 1.77 s) | a slot rule that lets front and rear lowering be fitted together, and wheelbase / centre-of-mass values per part from the maker's geometry, checked against a 60 ft split |
| Exhaust mass from the maker | Graves GSX-R1000 (8.98 kg lighter, catalog stand-in 4.7 kg) | the system's and the stock system's printed masses per model |

**Not used** (in the evidence file with reasons): the Vulcan S package
(Termignoni slip-on and Power Commander, 52.88 to 53.35 dk; no exhaust class
covers a 61 hp bike), Bennetts' Fireblade figure (it is Akrapovič's printed
max-gain line), and packages with coils, CVT parts, engine internals,
non-drop-in intakes or no printed peaks.

Guards: `tests/test_package_combination.py` (every package figure read twice;
the class factors are the catalog's; the fit block is a fresh run; the product
is unbiased outside litre superbikes and no `d` beats it held out; the
litre-superbike median beats the old product held out by more than three
times), `tests/test_full_systems.py` (the litre tables equal the evidence file
and both reads; each requires its map, the two left out only recommend one;
the factor is the median over six bikes; the tested bikes lie inside the
bounds; the class list is what fitment gives;
every class row carries 1.034 and holds the engine-map slot; a map device
after one is skipped), `tests/test_map_exhaust_slot.py` (the map-holding
exhausts are the maker rows plus this class), and
`tests/test_build_validation.py` (the Graves Auto Tune is the one expected
skip). The shipped catalog was patched with the existing
`scripts/patch_2026_12_15_full_systems.py` and
`scripts/patch_2026_12_15_value_sources.py` (twelve rows change; the Panigale
V4 and RSV4 systems' power is no longer marked unsourced: 325 parts marked,
73 for power). No stock bike moves: the reference times are bit-identical and
`make accuracy` matches the committed baseline.

## 18. Breathing "synergy" labels removed

The build recommender lists "Parts that work well together" under a build
(the optimizer page, the chat's build card and the CLI), with a tooltip
"Combined effect" and a multiplier. Two of its pairs were breathing parts:

* exhaust + ECU, x1.10: "Full exhaust + ECU flash unlocks ~10% more power
  than either alone";
* exhaust + air filter, x1.05: "Better breathing: exhaust + high-flow filter
  complement each other".

Neither had a source (section 10), and section 17's packages contradict both.
Measured exhaust, filter and map packages gain the product of what each part
gains alone: the fitted factor on parts after the first is 0.99, not above 1.
A filter added to the GSX-R600's piped and tuned engine gained +1.35 %, about
what filters gain on stock engines (+1.5 %, section 6). On litre superbikes
the exhaust and map together gain less than the exhaust's own class value
(section 17). The app already multiplies the parts' gains, which is what the
packages measured, so a "synergy" note on top told users something the data
does not show. Both pairs are removed from `recommendations.SYNERGIES`. No time
changes: the labels never touched one.

The other pairs (boost kit + fuel system, boost kit + clutch, sprocket +
chain, wheelie bar + swingarm extension, nitrous + fuel system) stay, still
without a source. They read as advice that the parts belong together rather
than as a power claim, and no published test was found for any of them.

Guard: `tests/test_package_combination.py` (no pair of exhaust, filter and
engine-map parts is listed while the packages' fitted factor is at most 1)
and `tests/test_recommendations.py` (an exhaust, a filter and an ECU flash
together show no synergy).

## 19. Bike-named parts fit the bikes they are sold for

Many rows are named for one bike ("Slip-On BMW R1250GS", "Air Filter BMW
M1000RR") but fit by a family rule of maker, engine layout and displacement,
so they also reach other models with the same engine size. Section 8 listed
some; a scan of every family rule against the model its row names finds more.
The rule applied here: **a row keeps the bikes it is named for and the bikes
the maker's fitment list for that product names. It loses a bike that neither
names, and a named bike for which the maker sells a different part number.**
Each list was read twice: first by this audit, then by a reader that had only
the urls (one Vance & Hines page was found and read by a second reader's own
search). The reads are in `scripts/mod_evidence_2026_12.json`,
"named_fitment".

| Row | What the maker lists | Bikes it no longer fits |
|---|---|---|
| S&S Grand National cruiser system | Grand National systems for Harley-Davidson (Dyna, Softail) and Indian (Scout, FTR 1200) only | Ducati Diavel 1260 S, Moto Guzzi V100 Mandello S |
| Vance & Hines Hi-Output 2-into-1 | sold "for Harley"; the row's own rule text names Harley-Davidson and Indian | Diavel 1260 S, V100 Mandello S |
| SC-Project YZF-R1 full system | the FZ1 Fazer has its own SC-Project silencers (Y03A-01C, -01T, -21A) | FZ1 Fazer (2006-2015) |
| Remus R 1250 GS slip-on | R 1200 GS / R 1250 GS / Adventure; the R 1250 RT has its own (64583 088119) | R 1250 RT (2021-2024) |
| DNA M 1000 RR air filter | DNA P-BM10S20-0R: S 1000 RR from 2019, M 1000 RR 2021-24, M 1000 XR, S 1000 R, M 1000 R, S 1000 XR; the 2009-18 S 1000 RR, HP4 and 2025 M 1000 RR take other DNA filters | S 1000 RR (2015-2018), M 1000 RR (2025), HP4 Race |
| Arrow S 1000 RR Pro-Race full system | Arrow 71204CP: S 1000 RR 2019-2024 | M 1000 RR (both entries), HP4 Race, M 1000 XR |
| BMC Pulsar NS200 air filter | BMC FM828/20: Pulsar 200 NS / AS, 2012-2019 | Pulsar RS 200, Pulsar 200 (2007-2012) |
| KustomHub Pulsar NS200 full system | NS200 systems are sold for the NS 200 and RS 200 (LRL Rogue) | Pulsar 200 (2007-2012) |
| GPR Himalayan 411 / 450 slip-on | GPR's Evo4 for the Himalayan 410 / 411 lists no Scram; the Scram 411 has its own GPR silencers | Scram 411, Scram 440, Scram 450 |

The 2007-12 Pulsar 200 is the air-cooled two-valve DTS-i engine, not the
liquid-cooled NS200 engine. The named bike that goes, the 2025 M 1000 RR for
the DNA filter, is one DNA lists under another part. Where a list names a
bike the row's rule does not reach (the DNA filter's naked and adventure
BMWs), nothing is added: the row stays a filter for the sport-category bikes.
The BMC filter keeps the 2020-on NS200: the row is named for it and BMC names
no other part for it, though it lists FM828/20 only to 2019.

**One power value moves with the fit.** The SC-Project R1 system had stayed
out of the litre-superbike class (section 17) only because it also fitted the
FZ1 Fazer, a naked bike. Its bikes are now all YZF-R1s, so it joins the class:
1.034 with the engine-map slot, in place of the inline-four 1.066. On the five
R1 generations it fits it takes 0.060 to 0.082 s off the quarter mile, against
0.106 to 0.138 s before (stored catalog configs). The litre class has
thirteen rows, the inline-four class ten. No other value changes.

**Left as leads** (no maker list could be read; listed in the evidence file):
the HP Corse slip-on, Rapid Bike Easy, Translogic quickshifter, Radium
regulator and Gold Fren rotor named for the M 1000 RR, which also fit the
2015-18 S 1000 RR, HP4 Race and M 1000 XR (the DNA list shows the 2019-on
S 1000 RR shares the M 1000 RR's intake, so narrowing them to the name alone
could drop a real fit); the TTS S 1000 RR supercharger kit; the Velocity
Hayabusa turbo kit and the BMC Hayabusa filter on the B-King; the Akrapovič,
K&N and Power Commander rows named for the Interceptor 650, which also fit
the Shotgun, Bear, Classic and Super Meteor 650 (K&N ties RO-6518 to the
Interceptor and Continental GT, Dynojet sells its module for "650 Twins");
and Indian fitment for the Vance & Hines system. The non-drivetrain NS200
rows (shock, pads, clutch) still reach the old Pulsar 200; they change no
time.

No stock time moves; the accuracy sweep never fits a part. Guard:
`tests/test_named_fitment.py` (each row fits exactly the bikes in the
evidence, lost only the listed bikes and no named bike except one the maker
sells another part for; every source read twice; the patch is idempotent and
fixes an unpatched copy; a fresh seed carries the rules). Data:
`motoquant/database/seed_catalogs/named_fitment.py`,
`scripts/patch_2026_12_15_named_fitment.py` (last in the reseed chain).

## 20. Full systems on V-twins and V4s

Sections 9, 16 and 17 left V-twins, V4s and boxers untested. Akrapovič's
complete systems for those engines were searched on the same dealer reprints
(KTM 1290 / 1390, Suzuki SV650 and V-Strom 650, Ducati, Aprilia, BMW R nineT /
R 1250 GS / R 18, Harley-Davidson, Indian, Moto Guzzi, Yamaha XV950, Kawasaki
Vulcan, Honda Shadow). Two print a table. The V-Strom 650's (S-S6R9-WT,
49.6 to 53.0 kW, +6.9 %) has no remap text. The RSV4 / Tuono V4 2021 is
measured with a mandatory remap and is already a litre-superbike table. For
the rest Akrapovič sells slip-ons or headers only, or the pages print no
table.

**V-Strom 650.** The catalog's SC-Project system for the V-Strom 650 fits
that bike only, and the catalog codes the bike as a parallel twin (section
16 keeps it out of the twin class for that reason). It now takes its own
bike's table, ×1.069, in place of an unsourced +6.5 hp (+9.3 %). On the
catalog bike it takes 0.207 s off the quarter mile, against 0.271 s before.
Section 29 later removed this row: SC-Project sells no system for the
V-Strom 650. The Akrapovič table stays in `full_systems.py` and the
evidence file for a real V-Strom 650 system.

**Ducati.** Ducati Performance sells complete systems made by Akrapovič and
Termignoni, and Termignoni sells its own. Their pages print the gain at
maximum power, with the map that comes with the kit, rather than the two
peaks. Seven such figures were read twice (the second reader had only the
urls):

| Bike | System | Printed | Gain |
|---|---|---|---|
| Streetfighter V4 2020-22 | Akrapovič for DP, 96481653AA | Max Power +6 % | +6.0 % |
| Streetfighter V4 2023-24 | Akrapovič for DP, 96482251AA | Max. power +6.0 hp | +2.9 % (208 hp) |
| Panigale V2 2020-24 (955 cc) | Akrapovič for DP, 96481722AA | Max Power +3.0 cv | +1.9 % (155 cv) |
| Panigale V2 2025 on (890 cc) | DP, 96482461BA | MAX. POWER [HP] +5.5 | +4.6 % (120 hp) |
| Diavel 1260 2020-22 | Termignoni for DP, 96481862AA | Max Power +10 % | +10.0 % |
| Hypermotard 939 2016-18 | DP, 96480961A | power and torque +5 % | +5.0 % |
| Multistrada V4 2021 on | Termignoni, D23409400IGC | Pmax +9.8 hp at 10,750 rpm | +5.8 % (170 hp) |
| 1299 Panigale | Akrapovič for DP, 96480761B (section 4) | Max. power +3 % | +3.0 % |

A figure in hp or cv is taken against the catalog bike's claimed peak. The
two Streetfighter V4 generations count as one bike. The median over the seven
bikes is **+4.6 %**. Leaving any one bike out gives +4.5 % to +4.8 %, and the
percentage figures alone give +5.5 %. Not used: a Termignoni Panigale V4 page
("in the region of 6.5 %") and a Multistrada V4 page ("an increase of 14
horsepower"), which do not say where on the curve; Termignoni's Force system
for the 1199 / 1299 (+4.6 hp at 10,000 rpm, no map); and "max gain" figures,
which are the largest gain anywhere on the curve (section 4). The Streetfighter
V4 2023 page prints its maximum-power line in hp while every other line is a
percentage; both reads agree, so it is used as printed (without it the median
is +5.0 %).

These are maker claims, rounded, and the inclusion rule asks for two printed
peaks. The 1299 row has used the same kind of figure since section 4. They sit
above Akrapovič's measured litre-superbike figure with a map (+3.4 %, section
17) and below the inline-four factor without one (+6.6 %).

**Change.** The one full system that fits only Ducatis outside the classes
above, Termignoni's titanium system (`TERM-TI-FS`, every Ducati from 800 cc,
29 bikes), carries ×1.046 and `includes_ecu_map`, in place of a flat +10 hp
(`seed_catalogs/full_systems.DUCATI_FULL_SYSTEMS`). It now holds the
engine-map slot, as every kit in the table ships with its map. The flat
figure was +4.5 % on the 221 hp Panigale V4 R but +13.7 % on the 73 hp
Scrambler. Across the 29 bikes the median quarter-mile gain goes from 0.127 s
to 0.090 s, and the largest from 0.445 s (Scrambler 800) to 0.158 s.

**Whole build.** Cycle World's 1098S with the Ducati Corse kit (section 15)
used this row for the Termignoni exhaust and a Power Commander for the kit's
ECU chip. The planner now keeps the system and skips the map device, as it
does for the Graves GSX-R1000. The catalog build makes 152.3 hp at the wheel
against the 149.97 hp Cycle World measured (+1.6 %, was +6.8 %). Its time
error grows from +0.267 s to +0.362 s, because the sim already runs the
measured 1098S slow: +0.377 s at the measured 150 hp and 434 lb (section 15).

**Unchanged.** The cruiser V-twin systems (S&S, Vance & Hines, Rinehart), and
the KTM 1290 Super Adventure, Moto Guzzi V85 TT, BMW R 1200 GS and Yamaha
VMAX systems keep their unsourced values: no table was found on those
engines.

No stock time moves. Guard: `tests/test_full_systems.py`
(`TestDucatiAndVStrom`: the claims and the V-Strom table are the evidence
file, each read twice with its figure and its map; the median and the
leave-one-out range; the Ducati class is what fitment gives; the rows carry
their gains and the Ducati row the map slot). The planner's skip is pinned in
`tests/test_build_validation.py`. Data: `scripts/mod_evidence_2026_12.json`,
"v_twin_full_systems"; values applied by
`scripts/patch_2026_12_15_full_systems.py`.

## 21. Exhaust weights, the SuperTrapp universal slip-on and two-stroke pipes

Three checks closed with no catalog value changed. Each is recorded, so the
next change to these rows starts from the evidence.

**Exhaust weights.** 70 exhaust rows carry a weight saving nobody sourced.
Akrapovič's performance tables print the stock system's weight, its own
system's weight and the change. 23 tables were read twice, the second time
by a fresh reader with only the urls, and both reads agree to the printed
digit:

| Kind | Printed change |
|---|---|
| Full systems, litre sport fours (CBR1000RR 2019, ZX-10R 2020 and 2021, R1 2025, GSX-R1000 2024, S1000RR 2021) | -1.5 to -5.1 kg |
| Full systems, other fours (Z1000 2020, ZX-6R 2024, R6 2025, CB650R) | -9.6, -8.3, -6.1, -4.6 kg |
| Full systems, twins and triples (MT-09, Trident 660, GSX-8S, MT-07, R7, Versys 650, Ninja 650, V-Strom 650) | -0.7 to -4.3 kg |
| Slip-ons, litre fours (ZX-10R 2015, ZX-10R 2016 on, GSX-R1000 2011) | -1.2, -1.1, -4.8 kg |
| Slip-ons, R3 / MT-03 (two generations) | -1.9, -2.0 kg |

The generic rows sit inside these ranges. The 600 full systems carry -4.8
and -6.2 kg, the 1000 full systems -4.7 to -6.6 kg, and the big-four slip-ons
-2.0, -2.7 and -2.9 kg. Akrapovič's own generic rows sit at the medians of
Akrapovič's tables: the slip-on carries -2.7 kg against -2.55, and the 600
system -6.2 kg against -6.1. Changing them would move a few tenths of a
kilogram. The weight is a small share of a part's effect anyway. Taking each
row's weight saving out moves its quarter-mile gain by 0.003 to 0.071 s
(median 0.03 s). That is about 40 % of a big-bike slip-on's gain and 10 to
15 % on small bikes.

Three flags stay flags:

* The generic big-bike slip-ons (-2.7 and -2.9 kg) save more than the
  2.2-2.4 kg that the ZX-10R's stock silencer weighs from 2015 on. Most of
  the 85 bikes they fit have heavier silencers (the GSX-R1000 2011's is
  6.0 kg), so the figure is impossible on some fitted bikes but not on all.
  Section 12 withdraws a value only where physics rules it out, so this one
  stays.
* Two Brothers' R3 slip-on row (-2.5 kg) against the R3's 2.8 kg stock
  silencer implies a 0.3 kg silencer. Akrapovič's stainless one weighs
  0.9 kg.
* Product weights differ too much between makers for one maker's saving to
  stand in for another's. Akrapovič's R 1250 GS slip-on weighs 4.8 kg, while
  the Remus row's -2.5 kg implies 2.7 kg. A row is sourced only by its own
  maker's printed weight against a printed stock weight.

**SuperTrapp universal slip-on.** `ST-SLIP-U` adds a flat +1.8 hp to 397
four-stroke bikes from 300 cc, about 20 to 306 hp. The SuperTrapp tests that
turned up are on Harley-Davidson baggers with tunable discs and fuel tuners,
or print no peaks. Nothing was found for this product. On bikes of 80 hp
and more, +1.8 hp is +0.6 to +2.3 %, against the measured slip-on class of
+0.7 % (section 7). On bikes of 20 to 50 hp it is +3.6 to +9 %, around the
small-bike exhaust class of +5.3 %. The figure is physically bounded, so it
is kept and labelled unsourced.

**Two-stroke expansion chambers.** 13 chamber rows carry flat gains of +3 to
+22 hp (+6 to +36 %), unsourced. Their effect is the largest of any part
family: up to 1.75 s on an RX100. A two-stroke pipe is always fitted with the
jetting it needs, so the four-stroke rule against rejetting cannot apply.
Pipe tests are therefore taken as fitted, jetting included, as whole builds
in `scripts/build_tests.json` (section 15). Two were found and read twice.

* *Cycle World, March 1978.* A 1975 RD350, basically stock, ran 14.82 s at
  86.35 mph. With DG road chambers and the jetting they need (mains 105 to
  110, needle one notch richer, timing 2.2 mm), and nothing else changed, it
  ran 13.91 s at 92.30 mph. The catalog's RD350 chambers (+9 hp, +23 %)
  took 0.75 s off and added 4.0 mph in the sim, with the two-stroke
  curve's old 1.10 power factor (see below). The measured change is 0.91 s
  and 5.95 mph. The row is not too high: if anything, the
  measured trap gain points to more.
* *Motocross Action, 2023.* The TC250, which shares the KTM 250 SX's engine,
  went from 52.12 to 53.38 hp (+2.4 %) with FMF's Factory Fatty pipe and
  Powercore 2.1 silencer. The catalog's FMF row (a Gnarly pipe, +3 hp) gives
  +6.4 % on the 48 hp 250 SX. In the same article the KTM 300SX gained
  +5.7 % (54.96 to 58.08 hp), but the catalog has no 300SX. One flat figure
  cannot serve both bikes, and the measured pipe is a different FMF pipe. The
  row is kept and labelled.

The other eleven chamber rows (RX100, Yezdi, RD500, RG500, TZR250, KR-1S,
NS400R, RS125, the 250 V-twins, H2 750, GT750) keep their values. Tyga's
pages do not render as text, the Cycle News archive needs a login, and the
other pipe reviews found print no figures.

**Stock-side lead (not this lane).** The sim's stock RD350 runs 14.19 s at
95.7 mph with 41.0 hp at the wheel, from a 39 hp crank claim. Cycle World
measured 14.82 s at 86.35 mph in 1978 and 14.3 s at 89.9 mph in 1973 (the
headline's row). The two-stroke torque curve in `defaults.py` multiplies
torque by 1.10 below 50 hp, and by 1.07 from 50 to 80 hp, to close an
elapsed-time gap. The traps suggest the factor makes up for curve shape with
top-end power. The 250 SX shows the same pattern: 51.2 hp at the wheel from
a 48 hp claim. *Taken up in `reports/two_stroke_power_2026_12.md`:* the
factor is gone. The stock RD350 now runs 14.62 s at 92.5 mph with 37.2 hp at
the wheel (error -0.20 s and +6.2 mph against the 1978 test, was -0.63 s and
+9.3 mph), and the piped build 13.84 s (error -0.07 s, was -0.44 s with
the section 23 cap). The chambers now take 0.78 s and add 5.6 mph.

Guards: `tests/test_exhaust_weights.py` (the reads agree and add up, the
generic rows sit inside the printed ranges, and the flags hold) and
`tests/test_build_validation.py` (`TestTwoStrokePipes`). Data:
`scripts/mod_evidence_2026_12.json` ("exhaust_weights", "supertrapp",
"two_stroke_pipes") and `reports/build_validation_2026_12.json`.

## 22. Three more bike-named rows, and generic 1000 cc systems on the H2s and Ninja 1000s

**Three rows narrowed.** Section 19 left the BMC Hayabusa filter and the
Power Commander and K&N filter named for the Interceptor 650 as leads,
because no maker list could be read. Three lists now read, each twice (the
second reader had only the urls), and the section 19 rule applies:

| Row | What the maker lists | Bikes it no longer fits |
|---|---|---|
| BMC race filter, Hayabusa | BMC FM529/04RACE: Hayabusa 1300, 2008-2020; BMC sells FM204/11 for 1999-2007, FM01131RACE for 2021 on and FM530/04 for the B-King | Hayabusa Gen1, Hayabusa 2021-2024, Hayabusa 25th Anniversary, B-King |
| Dynojet Power Commander V, Interceptor 650 | 27-003: Continental GT 650 and Interceptor 650 | Shotgun 650, Bear 650, Classic 650, Super Meteor 650 |
| K&N air filter, Interceptor 650 | RO-6518: Interceptor 650, Continental GT 650, Bear 650 (and the 2026 Bullet 650, not in the catalog) | Shotgun 650, Classic 650, Super Meteor 650 |

The one named bike that goes, the 2021-on Hayabusa for the BMC filter, is
one BMC lists under another part. No class list depends on these rows'
bikes, so no value changes. Still leads: the M 1000 RR-named rows (Rapid
Bike lists its Easy KRBEA2-017 for the 2015-18 S 1000 RR only and no Easy
for the M 1000 RR was found; Translogic lists its quickshifter for the
"S 1000 RR / R / HP4 2008-2022", which covers the row's whole reach), the
TTS and Velocity forced-induction kits, the Vance & Hines Indian fitment,
and the Akrapovič row named for the Interceptor 650: a second search found
no Akrapovič product for any Royal Enfield 650, so it may describe a part
that does not exist.

**Generic 1000 cc full systems.** Six full-system rows carry no part number
and fit every sport-category inline four of 990 to 1,050 cc. That reaches
the supercharged Ninja H2, H2R, H2 SX, Z H2 SE and Tesi H2, the Ninja 1000
and 1000SX sport tourers, the FZR1000 EXUP and the M 1000 XR, as well as
the superbikes they are meant for (section 17 lead). Akrapovič sells
model-specific full systems for the H2 / H2R (Evolution S-K10E3-HX2C,
2015-2020) and the Ninja 1000 / Z1000 (Racing Line S-K10R6, and a 2014-19
system), so these are not fits to bikes that no full system exists for. A
generic row names no product, so no maker list can narrow it. **The fit
stays.** Whether Yoshimura, M4, Two Brothers and SC-Project each make one
for these bikes was not checked, and neither were the FZR1000 EXUP and the
M 1000 XR.

The litre factor (1.034, measured with a map) has no support on these
bikes, and none of the printed figures found can test it:

| Bike | What Akrapovič prints | Why it is not used |
|---|---|---|
| Ninja H2 / H2R | full system: +2.6 kW at 7,100 rpm, plug and play | a gain at 7,100 rpm, not peak to peak |
| Z H2 | header: 131.8 to 138.9 kW (x1.054), remap recommended | a header whose table names no silencer or map state |
| Ninja 1000 (Z1000SX) 2011 | full system: 91.9 to 103.2 kW (x1.123) | measured without the muffler insert |
| Ninja 1000 / Z1000 2014-19 | full system: 8.0 kW at 10,500 rpm | a gain line only |

Both system figures sit above 1.034, so a usable table would more likely
move these bikes out of the litre class than confirm it. Akrapovič's
systems also save 9.8 kg on the H2 and 9.85 kg on the Z1000SX, more than
any generic row carries (4.7 to 6.6 kg). Both are leads. One table does
meet the inclusion rule: Akrapovič's homologated H2 SX slip-on, plug and
play, measured on the same dyno as the stock bike, goes from 135.3 to
136.2 kW (x1.0067). The generic slip-ons that reach the H2 SX carry the
big slip-on class's 1.007 (section 7). That figure agrees with it.

No stock time moves. Guards: `tests/test_named_fitment.py` (the three rows
join the evidence checks; `TestGenericLitreSystems` holds the reads, the
printed ratios, the rule decisions and the unchanged fit). Data:
`motoquant/database/seed_catalogs/named_fitment.py`,
`scripts/patch_2026_12_15_named_fitment.py`, and
`scripts/mod_evidence_2026_12.json` ("named_fitment",
"generic_litre_full_systems").

## 23. Two-stroke chambers held inside the largest measured gain

Section 21 found one published test of a road bike's aftermarket chambers:
Cycle World's RD350 with DG chambers (March 1978), stock 14.82 s at
86.35 mph and 13.91 s at 92.30 mph with the pipes and the jetting and timing
they need, on the same day. The other chamber rows kept their figures,
labelled. The largest of them is the RX100 row: +4 hp on an 11 hp bike
(x1.36), worth 1.92 s on the stored RX100 config.

**The bound.** Trap speed goes with the cube root of power to weight, and
elapsed time with its inverse (Hale's relations). The RD350's chambers
therefore raised its power by (92.30 / 86.35)^3 = 1.221 by the trap, and
(14.82 / 13.91)^3 = 1.209 by the time. The two agree, and the larger is
the bound. This does not use the sim, whose stock RD350 is already 9 mph
fast at the trap (section 21's stock-side lead). Every other chamber test
found sits well inside it:

| Test | Power ratio |
|---|---|
| Cycle World 3/78, RD350, DG chambers plus jetting | 1.221 (trap), 1.209 (ET) |
| Otomotif, Ninja 150 RR (stock, Dynojet 250i), four chambers, plug and play | 1.075, 1.077, 1.111, 1.112 |
| Motocross Action 2023, TC250 / KTM 300SX, FMF pipe and silencer | 1.024, 1.057 |

The Ninja 150 RR test was read twice. The Indonesian university papers on
the RX-King 135 that a search turns up test drilled plates in the stock
silencer, not chambers, so they are not used.

**The cap.** A chamber row is a horsepower delta on every bike it fits. A
row that would raise the smallest bike it fits past the bound now takes
the largest delta that does not, and its torque delta shrinks in the same
proportion. Rows inside the bound keep their figures. Every value stays
marked unsourced: this is a bound, not a measurement. The old figure is
kept in `specifications["bounded"]`, and `restore_bounded` puts it back.

| Row | Smallest bike | Power delta | Power ratio, before and after | Quarter mile, before and after |
|---|---|---|---|---|
| Chambers RX100 / RX135 / RXZ | RX100, 11 hp | +4 to +2.43 hp | RX100 1.364 to 1.221; RX135 1.286 to 1.174; RXZ135 1.267 to 1.162 | RX100 -1.92 to -1.31 s; RX135 -1.77 to -1.18 s; RXZ135 -1.61 to -1.04 s |
| Tyga RD500LC / RZV500R | RZV500R, 64 hp | +22 to +14.16 hp | RZV500R 1.344 to 1.221; RD500LC 1.253 to 1.163 | RZV500R -1.22 to -0.86 s; RD500LC -0.73 to -0.55 s |
| Yezdi 250 chambers | 250 Classic, 13 hp | +4 to +2.87 hp | 1.308 to 1.221 | -1.25 to -0.93 s |
| JL RD350 / RD400 | RD350, 39 hp | +9 to +8.63 hp | RD350 1.231 to 1.221; RD400 1.205 to 1.196 | RD350 -0.79 to -0.76 s; RD400 -0.68 to -0.66 s |

The other ten rows already sit inside the bound, from x1.06 (the FMF
Gnarly) to x1.21 (the RG500 and H2 750 pipes). On the RD350 build test the
catalog's chambers now take 0.73 s and add 3.9 mph, against the measured
0.91 s and 5.95 mph (0.78 s and 5.6 mph once the two-stroke curve lost its
1.10 power factor, section 21). The RX100's capped gain is 6.3 % of its quarter
mile, about what the RD350 measured (6.1 %).

The Yezdi's 13 hp is the single-cylinder figure from the geometry pass
(`reports/platform_errors_2026_12.md` section 11); at the 17 hp the catalog
carried before, the same row sat just outside the bound. A cap is worked
out from the figure the row was written with, so a later change to a bike's
power re-caps it cleanly.

Caveats: one road-bike test sets the bound, and its figure includes the
jetting and timing the pipes need. The RZV500R is the 64 hp Japanese-market
model, so the cap on its row also holds the RD500LC to 1.163.

No stock time moves. Guard: `tests/test_chamber_bound.py` (the bound comes
from the twice-read Cycle World figures; the other tests sit inside it;
every chamber keeps every bike it fits inside the bound; capped rows name
their smallest bike and keep their old figures; the patch round-trips; a
fresh seed carries the caps). `tests/test_build_validation.py` pins the
RD350 result. Data: `motoquant/database/seed_catalogs/chamber_bound.py`,
`scripts/patch_2026_12_15_chamber_bound.py` (last in the reseed chain), and
`scripts/mod_evidence_2026_12.json` ("chamber_bound").

## 24. Cruiser exhausts on Harley-Davidson and Indian twins

Twelve exhaust rows fit only Harley-Davidson and Indian V-twins: the
cruiser-wide S&S Grand National and Vance & Hines systems and slip-ons, and
model rows for the Scout, FTR 1200, Chief and Low Rider ST. Nine carry a flat
horsepower figure with no source; three slip-ons carry the big slip-on class
(x1.007) from section 7.

| Row | Type | Value | Bikes | Power ratio on its bikes |
|---|---|---|---|---|
| S&S Grand National cruiser system | full | +4.0 hp | 19 (3 since section 56) | 1.033 (Challenger) to 1.075 (Iron 883); 1.039 to 1.043 since section 56 |
| Vance & Hines Hi-Output 2-into-1 | full | +3.5 hp | 19 (5 since section 57, 6 since section 58) | 1.029 (Challenger) to 1.066 (Iron 883); 1.034 to 1.038 (Road Glide) since section 58 |
| S&S Grand National, Scout | full | +6.5 hp | 1 | 1.065 |
| Vance & Hines Hi-Output, Scout (the Grenades 2-into-2 since section 58) | full | +3.5 hp | 1 | 1.035 |
| Vance & Hines 2-into-1, FTR 1200 | full | +5.8 hp | 1 | 1.047 |
| S&S Tracer Grand National, Chief | full | +8.5 hp | 3 | 1.070 (Sport Chief) to 1.108 (Chief Bobber Dark Horse) |
| Rinehart full system, Chief | full | +7.8 hp | 3 | 1.064 to 1.099 |
| S&S Grand National slip-on | slip-on | +3.5 hp | 23 (13 since section 55) | 1.023 (Pan America) to 1.066 (Iron 883); 1.029 (Sportster S) since section 55 |
| Vance & Hines PowerDual (a Touring head pipe since section 57) | slip-on (head pipe) | +2.8 hp | 23 (1 since section 57) | 1.019 (Pan America) to 1.053 (Iron 883); 1.030 (Road Glide) since section 57 |
| S&S slip-on Low Rider ST (the Slash Cut since section 59), Cobra Scout, S&S FTR 1200 | slip-on | x1.007 | 3, 1, 1 | 1.007 |

**What was looked for.** The rule sections 5 to 7 use: same bike, same
dyno, only the exhaust changed, both peaks printed (or one peak and the
printed difference). A figure measured with its fuel tune would go in the
engine-map slot, as Ducati's did in section 20. The search covered Cycle
World, Hot Bike, Motorcycle Cruiser, Motorcyclist, Motorcycle.com, Ultimate
Motorcycling, Common Tread, Fuel Moto University and the makers' pages.

**What was found.** Two tests isolate the exhaust, both Cycle World
evaluations of slip-ons on bone-stock, fuel-injected Twin Cam tourers, both
read twice:

| Test | Bike | Exhaust | Printed gain |
|---|---|---|---|
| Cycle World, September 2006 | 2006 Road King Classic | Samson Stealth slip-ons | almost 3 hp, slightly more than 6 ft-lb (stock not printed) |
| Cycle World, March 2009 | 2009 Ultra Classic, stock EFI map | Vance & Hines Monster Ovals | peak power almost 5 %, peak torque more than 9 % |

Nothing isolates a 2-into-1 or full system on any Harley or Indian. The
tests that come closest do not pass:

* Hot Bike's 2009 Street Glide went from 67.4 hp to 76.7 hp (x1.138) with
  Vance & Hines Power Duals and a FuelPak, but the second reader found a
  Drak air filter fitted in the same session: a package.
* Hot Bike's 1996 Road King gained 68 to 75 hp with a Rinehart 2-into-1, but
  from open, un-muffled duals on a rebuilt carburetted engine.
* Ultimate Motorcycling's 2016 Low Rider S made 93.5 hp with a Bassani Road
  Rage 3 on the stock map and on a Power Vision tune, against a stock
  83 hp whose source the article does not give (x1.127 if it was the same
  dyno).
* The rest are packages (exhaust, air cleaner, tune and often cams), charts
  without figures, or makers' average and "up to" gains. They are listed with
  reasons in the evidence file.

**Reading.** The two slip-on tests put a slip-on on a stock Harley tourer at
about +5 % peak power. The two flat-delta slip-on rows give 1.019 to 1.066
on their bikes, around that. No test exists on the engines the catalog
carries (Milwaukee-Eight, Revolution Max, Evolution Sportster, Thunder
Stroke, PowerPlus, Scout), so every value stays as it is and stays labelled.
The packages with a 2-into-1 gain 1.10 to 1.14, more than the full-system
rows (1.029 to 1.108), but none separates the exhaust from the rest.

**Lead.** The big slip-on class (x1.007) comes from tests on sport and
adventure bikes (the Hayabusa, Super Ténéré, V-Strom 1050 and R GS boxers),
whose stock silencers breathe more freely. Cycle World measured
about +5 % for slip-ons on two stock Harley tourers, so the class may not
carry over to the three cruiser slip-ons that use it. Those tests are on
pre-Milwaukee-Eight engines, so nothing is changed.

Nothing here moves a time. Guard: `tests/test_cruiser_exhausts.py` (the
evidence rows match the shipped catalog, the flat-delta rows stay marked
unsourced, the tests used were read twice and the rest say why they are not
used). Data: `scripts/mod_evidence_2026_12.json` ("cruiser_v_twin_exhausts").

## 25. Air filter rows typed as what their makers sell

Whether an air filter row carries the drop-in filter class of section 6
(x1.015) follows its specification type: an element that sits in the stock
airbox is a drop-in; pods, cones, airbox-lid kits and full intakes are a
different change and keep labelled values. Six rows were typed as products
their makers do not sell. Each maker or dealer page was read twice, the
second time by a reader with only the url
(`scripts/mod_evidence_2026_12.json`, "filter_types").

| Row | Typed as | What the maker sells | Before | Now |
|---|---|---|---|---|
| BMC Race Air Filter (sport bikes from 300 cc, 152 bikes) | race kit | a RACE panel element: BMC files FM527/04RACE under Engine Filter > Panel, "installed in the vehicle's original airbox to replace the OEM air filter" | +2.2 hp, unsourced | x1.015, drop-in class |
| BMC race filter, Hayabusa 2008-2012 (was "Race Hi-Flow RFD-180") | 180 mm cone | BMC FM529/04RACE (section 22), a panel filter for the original airbox | x1.028, unsourced | x1.015, drop-in class |
| DNA Stage 2 Filter (400 cc and up, 356 bikes) | drop-in | a kit "designed to replace the stock air filter and the stock plastic air box intake cover" that "eliminates the O.E.M. intake snorkel" | x1.015 as a measured class | x1.015 kept as a stand-in, unsourced |
| DNA Stage 2 Sport Cone Filter I4 600+ | foam cone | the same Stage 2 kit | x1.032, unsourced | unchanged; renamed Stage 2 Intake Kit |
| Sprint Filter P08, Panigale V4 | race cone | a "Direct OEM replacement" air filter (dealer page) | x1.03, unsourced | x1.015, drop-in class |
| MWR filter, KTM 390 / Husqvarna 401 | cone | MWR MC-050-15, the row's own retailer page: "perfectly interchangeable with the original, does not require modifications" | x1.02, unsourced | x1.015, drop-in class |

The drop-in class already covers race-grade elements: K&N's Race-Spec
element on the GSX-R600 (x1.029) is one of its tests. A lid kit is not a
drop-in, so the DNA Stage 2 row leaves the class. No lid-kit test was found,
so it keeps the factor it carried, now marked unsourced. Its catalog entry's
flat +1.5 hp would have been +6 % on a 24 hp single (0.39 s on the Scram
411), which is the scaling the drop-in class removed. The old types are kept
in `specifications["type_was"]`.

**Effect.** The BMC race filter gave its smallest bikes the most:
0.39 s on the Apache RR 310 (34 hp), 0.36 s on the G 310 RR and 0.35 s on
the 302R. It now gives them 0.09 s. Across its 152 bikes the median gain
goes from 0.034 s to 0.031 s; 66 of the largest bikes gain a little more
(at most +0.007 s, on the H2s and the Hayabusa). On the 2008-2012 Hayabusa
the BMC race filter now takes 0.025 s, not 0.047 s. The 1098S kit build of
section 15 uses the BMC race filter as its kit filter: 152.5 hp at the
wheel against the measured 149.97 (152.3 before). Sprint's P08 now takes
0.019 s on the Panigale V4, not 0.036 s; the MWR filter takes 0.058 s on
the one bike it fits, not 0.076 s. The Sprint dealer's "2.5 HP" is a bench
figure for an unnamed 1000 cc four "halfway through the power curve", not a
peak, so it is not used. No stock time moves.

**Leads.** The MWR row's 375-410 cc range left out every 373 cc KTM 390
and both Husqvarna 401s; section 26 fixes its fit. K&N's
RC-2910 for the R1 (typed a race kit) stays labelled: no page names it, and
K&N's RC numbers are its universal clamp-on range while its R1 elements are
YA- numbers.

Guard: `tests/test_filter_types.py` (the six rows and their types, the class
following the type, the evidence read twice, the patch idempotent and fixing
an unpatched copy, a fresh seed carrying the same rows). Re-pinned:
`tests/test_value_sources.py` (320 rows marked, 68 for power) and
`tests/test_drop_in_filters.py` (22 drop-in elements). Data:
`motoquant/database/seed_catalogs/filter_types.py` and
`scripts/patch_2026_12_15_filter_types.py` (last in the reseed chain).

## 26. The MWR KTM 390 filter fits the bikes it is named for

The MWR filter row is named "KTM 390 / Husqvarna 401" but fitted KTM and
Husqvarna singles of 375-410 cc. Every KTM 390 the catalog carries before
2024 and both Husqvarna 401s are 373 cc, so the row reached only the 399 cc
2024 390 Duke. This is the named-fitment rule of section 19 the other way
round: the row keeps the bikes it is named for and the bikes the maker's
list names. Two MWR lists were read twice
(`scripts/mod_evidence_2026_12.json`, "named_fitment"):

- MC-050-15 (the row's own retailer page): Duke 390 2012-2016 and RC 390
  2015-2020.
- MC-050-17-R (the Full Race element for the same airbox): Duke 390
  2017-2024 and RC 390 2017-2024.

Neither list names a Husqvarna 401, but the row's name does, and the 401s
share the 2017-on Duke intake. No MWR list names the 390 Adventure, so it
stays out. The displacement floor goes and the rule names eight models:
the three 373 cc Duke rows, the 399 cc 2024 Duke, the two RC 390 rows and
the Svartpilen and Vitpilen 401. `named_fitment.py` gains a `drop` key for
match keys a maker's list makes wrong (with the value the row was written
with, so the test can restore it).

**Effect.** The filter (drop-in class x1.015, section 25) now reaches seven
more bikes and takes 0.054-0.070 s on each. No stock time moves.

Guard: `tests/test_named_fitment.py` now checks gained bikes as well as
dropped ones: the MWR row gains exactly the seven listed bikes, each a
KTM 390 or a Husqvarna 401 the rule names. Data:
`motoquant/database/seed_catalogs/named_fitment.py`, applied by the
existing `scripts/patch_2026_12_15_named_fitment.py`.

## 27. Removed: parts rows with no real product

Five rows name a product that its maker does not sell. Each was looked for
twice. The second search was by a fresh reader given only the maker, the
product and the bike (`scripts/mod_evidence_2026_12.json`,
"phantom_parts"). Neither search found any of them. Following the owner's
rule for catalog bikes with no real bike behind them, the rows are removed.
The seed sources carry a tombstone comment where each row was, and
`scripts/patch_2026_12_15_remove_phantom_parts.py` deletes them from the
database. To restore one, put its seed entry back from git history and drop
it from `seed_catalogs/phantom_parts.py`.

| Row | Claimed | What the searches found |
|---|---|---|
| AKR-RE650-SLP | Akrapovič slip-on for the Royal Enfield 650 twins, +3.5 hp | no Akrapovič exhaust for any RE 650; RE's 650 slip-on partner is S&S, and LeoVince, SC-Project and GPR sell them |
| AKR-SO-AEROX | Akrapovič race slip-on for the Yamaha Aerox 155, +1.2 hp | Akrapovič's Yamaha scooter line is the X-MAX, TMAX and Tricity; Aerox results are unbranded "Akrapovic" copies |
| KN-RC2910-R1 | K&N "Power Kit RC-2910" for the YZF-R1, x1.025 | no K&N part RC-2910; K&N's RC numbers are universal clamp-on filters, and its R1 elements are YA-1004, YA-1007 and YA-1015 |
| PRM-HAYABUSA-INT | "ProRam" intake system for the Hayabusa, +4.2 hp | no ProRam Hayabusa intake, and no ProRam intake brand |
| SS-STEALTH-X440 | S&S Stealth air cleaner for the Harley-Davidson X440, +0.8 hp | S&S lists Stealth kits for Big Twins, Sportsters, the Street 500/750 and the Milwaukee-Eight only |

All five carried unsourced values, except the two Akrapovič rows. Those took
the small-bike exhaust class gain of section 7, which now has 23 rows. No
stock time moves.

Two more Akrapovič rows name a product Akrapovič does not sell, but the
second search found a related one. Section 28 renames the Tiger 1200 row to
the slip-on Akrapovič sells for that bike, and removes the CB350 row, whose
related product is listed for a bike the catalog does not carry.

Guard: `tests/test_phantom_parts.py` checks that:
- the rows are gone from the shipped database and from a fresh seed;
- the patch is idempotent and deletes the rows and their price records from
  a copy that still has them;
- each removal was searched for twice;
- no class list or named-fitment rule still names a removed row.

Re-pinned:
- `tests/test_exhaust_class.py`: 23 small-bike exhaust rows, 34 class rows
  with a mass change.
- `tests/test_value_sources.py`: 508 rows write a value, 315 are marked
  unsourced and 65 are marked for power.
- The catalog floors: 541 parts in `tests/test_seed_integrity.py` and
  `tests/test_fixwave_data_seed.py`; 9 non-drop-in intake rows in
  `tests/test_drop_in_filters.py`. The Aerox 155 (SE Asia) now has 18 parts
  and joins the documented low-count bikes in
  `tests/test_catalog_integration.py`.

## 28. The Tiger 1200 row is Akrapovič's slip-on; the CB350 row goes

Section 27's second searches found a related Akrapovič product for two
more rows. Under the coordinator's rule, a row is renamed when the maker
sells the product under another name or part number, and removed when it
does not. Reading the related products again settles which applies.

**AK-TIGER1200-FS-TI is renamed.** The row was a "Racing Full System Tiger
1200" for the 2022-on Tiger 1200 GT. Akrapovič sells no full system for
that bike. It sells the Slip-On Line (Titanium) S-T12SO6-HJA, listed for the
Tiger 1200 GT / Rally from 2022. Two dealer reprints of Akrapovič's table
agree:
- [2wheelshero](https://2wheelshero.com/products/akrapovic-s-t12so6-hja-triumph-tiger-1200gt-rally-2022-slip-on-exhaust-titanium),
  read by this audit.
- [accessoryinternational](https://www.accessoryinternational.com/product/akrapovic-s-t12so6-hja-slip-on-exhaust-titanium.html),
  read blind by a fresh reader given only the url.

Both print 99.3 kW stock and 99.6 kW with the slip-on, 3.77 kg and 2.35 kg,
a 1.4 kg saving, and "no remapping is needed". sportsbikeshop.co.uk prints
the same gains. The row now carries the table like the other Akrapovič rows
of section 4 (`maker_dyno.py`): x1.003 power and -1.4 kg. Before, it carried
the twin and triple full-system gain of section 16 (x1.033), and its seed
entry said +9.5 hp. It leaves that class, which keeps its factor (the class
is measured on other bikes' tables) and now holds 6 rows. The rename is
`seed_catalogs/exhaust_identity.py`, which the seed applies before the maker
tables and `scripts/patch_2026_12_15_exhaust_identity.py` applies to the
database. The part number stays as the catalog's key, and the old name and
type are kept in `specifications["renamed_from"]`. On the Tiger 1200 GT Pro
the part now gains 0.013 s over the quarter mile (0.066 s before). The row
keeps the full system's price (Rs 2.15 lakh), which is not sourced either way.

**AKR-CB350-FULL is removed.** The row was an Akrapovič full system fitted to
the H'ness CB350 and the CB350RS. The second search reported Akrapovič's
Slip-On Line (SS) S-H3SO12-HBFGSS as a "GB350S / CB350RS" part. Read again,
every dealer page lists it for the Honda GB350S (2025-26) only:
- [atomic-shop.eu](https://atomic-shop.eu/products/akrapovic-s-h3so12-hbfgss-exhaust-slip-on-line-ss-for-honda-gb350s-2025)
- [drivos.com](https://www.drivos.com/en/products/akrapovic-slip-on-line-ss-honda-gb350s-2025-2026)
- [motoee.com](https://motoee.com/product/akrapovic-s-h3so12-hbfgss-slip-on-line-muffler-honda-gb350s-25-26/)
- [grabadeal.nz](https://www.grabadeal.nz/collections/all/products/slip-on-muffler-gb350s-ak-s-h3so12-hbfgss)

None names the CB350RS, the H'ness CB350 or the GB350. A search for an
Akrapovič CB350RS slip-on finds none. The GB350S is the Japanese sister of
the CB350RS, but it is tuned differently (20.4 PS against 21 PS), and no page
says the two share an exhaust. The catalog does not carry the GB350S.
Renamed, the row would name the GB350S, and under the named-fitment rule of
section 19 it would fit no catalog bike. So the row is removed like those of
section 27 (`seed_catalogs/phantom_parts.py`, tombstone in
`indian_retailer_depth.py`). The GB350S slip-on is recorded in the evidence
file as the nearest real product. Its pages print only a mid-range gain
(+0.5 kW at 5,600 rpm against a stock GB350) and -0.8 kg, with no stock or
system maxima. If a maker or dealer list ever names the CB350RS, the row can
come back as that slip-on. Before, the CB350 row gave the H'ness 0.39 s
(the small-bike exhaust class, x1.053, and an unsourced -2.7 kg).

No stock time moves.

Also fixed: the parts count on the site and in the docs still said 546
after section 27. `scripts/audit_headline_stats.py --fix` sets it to the
catalog's 540.

Guard: `tests/test_exhaust_identity.py` checks that:
- the shipped row and a fresh seed carry the product's name, type and table;
- both reads of the table agree;
- the row is in no class list for rows without a table;
- the patch is idempotent and renames a copy that still has the old row.

`tests/test_phantom_parts.py` now covers six rows. It no longer requires its
patch to run last in the chain, only that no chain script inserts parts rows.

Re-pinned:
- `tests/test_full_systems.py`: 6 twin and triple full-system rows.
- `tests/test_exhaust_class.py`: 22 small-bike exhaust rows, 33 class rows
  with a mass change, and 17 full systems carrying a layout factor.
- `tests/test_value_sources.py`: 507 rows write a value and 314 are marked
  unsourced; still 65 are marked for power.
- `tests/test_maker_dyno_exhausts.py`: the one Akrapovič row with no table is
  the KTM 390 slip-on.
- The catalog floor is 540 parts.

## 29. Removed: ten adventure and cruiser exhaust rows with no real product

Sections 27 and 28 found phantom rows among parts that had been flagged.
This section searches every row of `seed_catalogs/adv_cruiser_exhausts.py`,
32 exhausts for adventure bikes, cruisers and big nakeds. The six Akrapovič
rows there carry tables already read (sections 4 and 28). The other 26 were
searched by this audit over the maker's and retailers' listings, and again
by fresh readers given only the maker, the product and the bike
(`scripts/mod_evidence_2026_12.json`, "phantom_parts" for the removed rows,
"adv_cruiser_sweep" for the rest).

Ten rows name a product that neither search found from the named maker for
the named bike. They are removed under the same rule as section 27: a
tombstone comment in the seed source, the part number in
`seed_catalogs/phantom_parts.py`, and
`scripts/patch_2026_12_15_remove_phantom_parts.py` deletes them and their
price records from the database. To restore one, put its seed entry back
from git history and drop it from `REMOVED_PARTS`.

| Row | Claimed | What the searches found | Gain it gave |
|---|---|---|---|
| SCP-CRM-VS650-FS | SC-Project "CR-M" carbon full system, V-Strom 650 | SC-Project's Suzuki pages list the V-Strom 800, 1000 and 1050, no 650; SC-Project has no CR-M line | 0.207 s (Akrapovič's V-Strom 650 table, section 20) |
| SCP-CRT-VER1K-FS | SC-Project CR-T titanium full system, Versys 1000 | SC-Project's CR-T items are for the Z900, Z1000, Z1100, Ninja 1100 SX and ZX-10R; its one Versys item is a 2007-11 Versys 650 silencer | 0.155 s on both Versys 1000s (inline-four class) |
| SCP-CRM-F850GS-FS | SC-Project "CR-M" carbon full system, F 850 GS | SC-Project's BMW page lists the F 650, F 800 and F 900 GS, no F 850 GS or F 750 GS | 0.089 s (twin and triple class) |
| LCE-VMAX1700-DRAG | "LCE Racing" drag exhaust, VMAX 1700 | no maker called LCE Racing; VMAX 1700 exhausts are Hindle, Akrapovič and Voodoo | 0.068 s (+6.8 hp, unsourced) |
| TBR-VMAX1700-M1FS | Two Brothers M-1 full system, VMAX 1700 | Two Brothers' only V-Max item is an instruction sheet for an "all years" system with one right-side canister, likely the V-Max 1200; its site search finds no VMAX | 0.075 s (+7.5 hp, unsourced) |
| AP-ROCKET3-FS | Agency Power full system, Rocket 3 (2020 on) | Agency Power sells car and UTV exhausts only | 0.074 s (twin and triple class) |
| TOCE-ROCKET3-SLIP | Toce slip-on, Rocket 3 (2020 on) | Toce's Triumph page lists the Street Triple 765 and Daytona 675 / Moto2 765 only | 0.016 s (big slip-on class) |
| FMF-502C-SLIP | FMF Powercore IV slip-on, Benelli 502C | FMF makes dirt bike and ATV exhausts; 502C slip-ons come from GPR and MIVV | 0.274 s (small-bike exhaust class) |
| VH-FTR1200-2IN1 | Vance & Hines 2-into-1 full system, FTR 1200 | no Vance & Hines FTR product; FTR systems come from S&S (slip-on), Toce, Zard and others | 0.123 s (+5.8 hp, unsourced) |
| COBRA-SCOUT-SLIP | Cobra "Speedster" slip-on, Scout | Cobra's Scout pages list bars, racks and backrests; its "Speedster" exhausts are Harley Softail parts | 0.033 s (big slip-on class) |

The gain is the quarter-mile time the row took off each bike it fitted, on
the database before this change. No stock time moves.

The removals leave real exhausts for every one of these bikes except the
Rocket 3 and the VMAX: the V-Strom 650 keeps Arrow's Race-Tech slip-on, the
FTR 1200 S&S's Grand National slip-on, and the Scout S&S's Grand National
system. The evidence file names the nearest real product for each removed
row. The Akrapovič V-Strom 650 table of section 20 stays in
`full_systems.VSTROM_650_TABLE` and the evidence file; with its row gone,
`SAME_BIKE_FULL_SYSTEMS` is empty.

Sixteen rows in that file are real. Ten name a real product under a
different name, part number or type: SC-Project's Norden 901 and KTM 1290
Super Adventure systems, Remus's R 1200 GS system, Agostini's V85 TT
system, Rinehart's and S&S's Chief systems, Vance & Hines's and Two
Brothers' Rebel 1100 rows, Two Brothers' Vulcan S row and LeoVince's
Versys 650 row. Several are slip-ons the catalog calls full systems. Under
the coordinator's rule they are renamed, not removed (section 30). Six are right as
they are: Arrow's V-Strom 650 slip-on, HP Corse's Tiger 900 and 1290 Super
Adventure slip-ons, SC-Project's Africa Twin slip-on, and S&S's Scout system
and FTR 1200 slip-on.

Also fixed: `scripts/audit_headline_stats.py --fix` sets the parts count on
the site and in the docs to the catalog's 530.

Guard: `tests/test_phantom_parts.py` now covers sixteen rows, with the same
checks as section 27 (gone from the shipped database and a fresh seed,
searched twice, named in no class list or fitment rule).

Re-pinned:
- `tests/test_full_systems.py`: 9 inline-four and 4 twin and triple
  full-system rows.
- `tests/test_exhaust_class.py`: 21 small-bike exhaust rows, 28 big
  slip-ons, at least 40 other exhausts, 13 full systems carrying a layout
  factor and at least 11 carrying a fixed figure.
- `tests/test_value_sources.py`: 497 rows write a value, 311 are marked
  unsourced and 62 are marked for power.
- The catalog floor is 530 parts.

## 30. Ten adventure and cruiser rows renamed to the products their makers sell

Section 29 found ten rows that name a real maker's product for the right
bike, but under the wrong name or type. Under the coordinator's rule they are
renamed (`seed_catalogs/exhaust_identity.py`), as the Tiger 1200 row was in
section 28. Each product page was read by this audit and again by a fresh
reader given only the urls. The two reads agree on type, part number and
fitment (`scripts/mod_evidence_2026_12.json`, "adv_cruiser_sweep",
"renamed").

| Row | Was | Is | Type | What changes |
|---|---|---|---|---|
| SCP-CRM-NORDEN-FS | SC-Project CR-M full system, Norden 901 | SC-Project Rally Raid titanium slip-on HU08A-100T | full → slip-on | twin / triple class ×1.033 → big slip-on class ×1.007: 0.093 → 0.020 s |
| SCP-CRT-1290SAR-FS | SC-Project CR-T full system, 1290 Super Adventure | SC-Project Adventure titanium slip-on KTM18A-88T (2021-24, no remap) | full → slip-on | +10.2 hp, unsourced → ×1.007: 0.114 → 0.013 s |
| REM-R1200GS-FS | Remus stainless full system, R 1200 GS | Remus 8 2.0 slip-on 0582783 088022 (2013-18) | full → slip-on | +4.8 hp, unsourced → ×1.007: 0.096 → 0.018 s |
| AGO-V85TT-FS | Agostini full system, V85 TT | Agostini oval stainless slip-on (Euro 4 2019-20, Euro 5 2021-23) | full → slip-on | +5.5 hp, unsourced → ×1.007: 0.315 → 0.034 s |
| VH-REBEL1100-HO | Vance & Hines Hi-Output full system, Rebel 1100 | Vance & Hines Hi-Output slip-on 48427 (muffler and mid-pipe) | full → slip-on | twin / triple class ×1.033 → ×1.007: 0.102 → 0.022 s |
| RH-CHIEF-FS | Rinehart Racing full system, Chief | Rinehart 4 in. slip-on mufflers 500-1501 / 500-1500 | full → slip-on | none: also fits the 79 hp Chief Bobber Dark Horse, so it keeps +7.8 hp, unsourced |
| SS-CHIEF-GN-TRACE | S&S "Tracer Grand National", Chief Dark Horse | S&S Qualifier 2-into-1 full system 550-1115 (2022-24) | full | none: keeps +8.5 hp, unsourced |
| TBR-REBEL1100-M2 | Two Brothers M-2 slip-on, Rebel 1100 | Two Brothers Comp-S slip-on 005-5400499 | slip-on | none: already in the big slip-on class |
| TBR-VULCAN-S-M2 | Two Brothers M-2 full system, Vulcan S | Two Brothers Comp-S 2-into-1 full system 005-4200199 | full | none: keeps +3.8 hp, unsourced (61 hp, below the twin and triple class) |
| LV-VER650-FS | LeoVince LV-10 full system, Versys 650 | LeoVince LV ONE EVO full system 14379E (2021-23) | full | none: stays in the twin and triple class |

Times are the quarter-mile gain on each catalog bike the row fits; the
Norden row's two bikes move alike. No stock time moves.

A row's class follows from its type and its bikes' power, as section 7 set
it: a slip-on on bikes of at least 80 hp takes the median of the big
slip-on tests (×1.007), and a slip-on that also fits a bike between 50 and 80
hp keeps its value. Five of the six slip-ons qualify. Of their old values,
the three hand-written ones (+4.8 to +10.2 hp, 4 % to 7 %) were a full
system's guess for a slip-on, and the two class values were for a full
system. The R 1200 GS row was the last full system on a bike whose layout
the catalog codes wrongly (a boxer coded I2), so `LAYOUT_CODED_WRONG` is now
empty. The twin and triple full-system class keeps its factor and now has
two rows.

The rows keep their prices, which are full-system prices for several of
them and are not sourced either way. Product details the pages print are
set where the row had them wrong: the Norden slip-on is titanium, the KTM
slip-on weighs 3.8 kg, and the S&S and Two Brothers systems are stainless.

Recorded, not used:
- **Printed weights.** The KTM slip-on saves 2.8 kg (6.6 kg stock, 3.8 kg),
  the Norden slip-on 0.9 kg, and the Two Brothers Vulcan S system 12 lb
  (22 lb stock, 10 lb). Remus's retailer copy says 2 lb. The rows carry no
  mass change today. Adding one needs a source mark for a weight alone
  (today only a maker dyno table covers mass), which is a change of its own.
- **Power claims.** SC-Project prints "+1.5 hp at 6,700 rpm" for the Norden
  slip-on, a mid-curve gain. Remus's retailer copy prints +3.6 hp with no
  stock figure. Neither is a maximum against a maximum, so neither is used.
- **The Two Brothers Vulcan S table.** Two Brothers prints 56.24 hp stock
  and 62.48 hp with the system (×1.111). Neither its page nor its
  instruction sheet says whether a fuel tune was fitted, and the system is a
  102 dB race pipe. It stays a lead.

Guard: `tests/test_exhaust_identity.py` now covers all eleven renames. It
checks that:
- the shipped and freshly seeded rows agree;
- each rename was read twice;
- slip-ons are in no full-system class;
- the five new big slip-ons carry ×1.007, and the Chief row keeps its
  marked value;
- the patch renames an old copy of the KTM row.

`scripts/patch_2026_12_15_exhaust_identity.py` now also runs the exhaust and
full-system class passes. It changes only the ten rows in the database.

Re-pinned:
- `tests/test_exhaust_class.py`: 33 big slip-ons; at least 35 other
  exhausts; 11 full systems carrying a layout factor and at least 7 a fixed
  figure.
- `tests/test_full_systems.py`: 2 twin and triple full-system rows.
- `tests/test_value_sources.py`: 308 rows marked unsourced, 59 for power.

## 31. SC-Project rows checked against SC-Project's own site

Sections 29 and 30 found that several SC-Project rows name lines or systems
SC-Project does not make. This section checks every remaining SC-Project row
against the maker's own shop and dealer sites (shop.sc-project.com,
dealer.sc-project.com), which list each bike's products with their part
codes. Each row was read by this audit and again by a fresh reader given only
the maker, product and bike (`scripts/mod_evidence_2026_12.json`,
"phantom_parts" for removals, "sc_project_rows" for renames). The
coordinator's rule from section 27 applies: a row is removed when neither
search finds the product, and renamed when SC-Project sells it for a bike the
row fits under another name.

Removed (tombstoned in `seed.py`, listed in `seed_catalogs/phantom_parts.py`,
deleted by `scripts/patch_2026_12_15_remove_phantom_parts.py`):

| Row | Claimed | What SC-Project sells | Quarter-mile gain it gave |
|---|---|---|---|
| SC-SC1R-KTM | SC1-R slip-on, KTM / Husqvarna / Bajaj 200-400 cc | No exhaust for any KTM 390 / 250, RC 390 or Bajaj; its SC1-R KTM codes are for the 790 Duke and larger. "SC Project style" cans sold in India are other makers' replicas | 0.21-0.42 s on 21 bikes (median 0.32 s), small-exhaust class ×1.053 |
| SCP-CRM-1K | "CR-M" full system, generic 1000 cc | No CR-M line exists. The GSX-R1000 (2017-2020) and YZF-R1 pages list slip-ons only | 0.016-0.107 s on 42 bikes, litre-superbike class ×1.034 with the map |
| SCP-1K-GP-C | "GP" full carbon system, generic 1000 cc | No full system for the GSX-R1000 or the 1998-2014 R1. The only GP item there is the GP70-R titanium silencer S16A-T70T (GSX-R1000 2017-2020) | 0.021-0.079 s on 42 bikes, same class |

The 1000 cc bikes keep the other generic litre full systems (Yoshimura, M4,
Two Brothers, Akrapovič), and the KTM 390s keep Akrapovič's Slip-On Line
and the LeoVince rows. Every bike these rows fitted still has at least two
exhaust rows.

Renamed (`seed_catalogs/exhaust_identity.py`):

| Row | Was | Is | What changes |
|---|---|---|---|
| SCP-R1-FULL | "CR-M Full Yamaha YZF-R1 (998cc)", full system | Pair of Oval carbon slip-ons Y09A-12C, YZF-R1 2009-2014 | Litre-superbike full system ×1.034 with the map becomes a big slip-on ×1.007: 0.064 → 0.021 s on the 2009-2014 R1. The R1 4C8 and the 2002-2008 R1s lose the row (0.060-0.082 s), because SC-Project sells no exhaust for an R1 before 2009 |
| SCP-M02-38C | "CR-T Carbon — Brutale 800 Dragster (race)" | CR-T titanium M08D-LT36T with welded link pipe, Dragster 800 (racing only) | Name and material only: it stays a race slip-on in the big slip-on class (0.025 s on both Dragsters) |

The R1 row's fit now comes from `seed_catalogs/named_fitment.py` (the 2009-2014
R1 only). Section 19 had kept every R1 on the strength of SC-Project's
2015-2016 R1 page, whose de-cat silencers are another product. A renamed row
that is not a full system no longer carries the ECU-map flag. Where a row has
a named-fitment entry, its description is the fitment note rather than the
identity note.

The Dragster's carbon CR-T is real but under another code. M02A-38C is filed
for the Brutale 800 (2012-2015), and that bike is not one the row fits; the
row fits the Brutale 800 Dragster (2016-2023) and the Dragster 800 RR
(2018-2026). So, as in section 28, the related product is not the rename. The
product on SC-Project's Dragster 800 page is the titanium M08D-LT36T. That
page prints no model years, so its fit on the RR is not confirmed (lead).

Real and kept as named: SCP-T25-D38, the Speed Triple titanium twin CR-T
T25A-D38TR. Leads, not changed here:
- SC-Project's MV SC1-R (M08B-91C) is listed for the F3 800 (2017-2024);
  one retailer also lists the Brutale 800 (2013-2022). The row's fit is
  left as is.
- SCP-AFTATWIN-SLIP is generic. SC-Project sells H36A-85T / 101T / 122T and
  H49A codes for the 2024 Africa Twin.

Recorded for a later change (printed stock and SC-Project weights; the rows'
mass changes stay marked unsourced, since `value_sources.SOURCE_MARKS` has no
mark for a weight alone):

| Code | Bike | Stock kg | SC-Project kg | Change | Row's change |
|---|---|---|---|---|---|
| M09A-T68C | MV 1000 | 4.5 | 0.9 | -3.6 | -4.0 |
| T25A-D38TR / D38CR | Speed Triple | 2.9 | 1.7 | -1.2 | -4.0 |
| T25A-102C | Speed Triple | 2.9 | 2.1 | -0.8 | -3.0 |
| M08B-91C | F3 800 | 7.1 | 4.0 | -3.1 | -2.5 |
| M08D-LT41TR (S1) | Dragster 800 | 7.1 | 1.35 | -5.75 | (no row) |

These were read once, except M08D-LT41TR, which only the second reader saw.
They need a blind second read before use.

Guard:
- `tests/test_phantom_parts.py` covers the three removals: no row shipped
  or freshly seeded, no code names them, each searched twice, and the patch
  is idempotent.
- `tests/test_exhaust_identity.py` covers the two renames. Both reads are
  checked, a slip-on sits in no full-system class, and a row with a
  named-fitment entry takes its description from it.
- `tests/test_named_fitment.py` drops the R1 4C8 and the 2002-2008 R1s. A row
  whose name gives one generation names only that generation.

Re-pinned:
- `tests/test_full_systems.py`: 10 litre-superbike rows.
- `tests/test_exhaust_class.py`: 20 small exhausts, 34 big slip-ons.
- `tests/test_value_sources.py`: 494 rows writing a value, 306 marked.
- `tests/test_exhaust_weights.py`: the generic 1000 cc range check drops the
  SC-Project row.
- Catalog floors: 527 parts.

The parts count on the site and in the docs now says 527. No stock time
moves.

## 32. Exhaust weights their makers print

Several makers print the stock silencer's weight next to their own product's
on the product page ("Stock 2,9 Kg / SC 1,7 Kg"). Six exhaust rows had a mass
change written when they were catalogued, or none at all, for a product whose
page prints both weights. Each page was read by this audit and again by a
fresh reader given only the maker, product and bike, and both reads print the
same weights (`scripts/mod_evidence_2026_12.json`, "printed_weights"). A row
takes the printed change only when every catalog bike it fits is a bike the
page names.

| Row | Product | Printed (stock / product) | Mass change was → is | Quarter-mile gain was → is |
|---|---|---|---|---|
| SCP-M09-T68C | SC-Project CR-T M2 carbon M09A-T68C, Brutale 1000 RR | 4.5 / 0.9 kg | -4.0 → -3.6 kg | 0.016-0.017 → 0.016 s |
| SCP-T25-D38 | SC-Project Twin CR-T titanium T25A-D38TR, Speed Triple 1200 RS / RR | 2.9 / 1.7 kg | -4.0 → -1.2 kg | 0.024 → 0.016 s |
| SCP-T25A-102C | SC-Project SC1-R GT carbon T25A-102C, Speed Triple 1200 RS / RR | 2.9 / 2.1 kg | -3.0 → -0.8 kg | 0.021 → 0.014-0.015 s |
| SCP-CRT-1290SAR-FS | SC-Project Adventure titanium KTM18A-88T, 1290 Super Adventure | 6.6 / 3.8 kg | none → -2.8 kg | 0.013 → 0.024 s |
| SCP-CRM-NORDEN-FS | SC-Project Rally Raid titanium HU08A-100T, Norden 901 | 3.6 / 2.7 kg | none → -0.9 kg | 0.020-0.021 → 0.026 s |
| TBR-VULCAN-S-M2 | Two Brothers Comp-S full system 005-4200199, Vulcan S | 22 / 10 lb | none → -5.4 kg | 0.268 → 0.310 s |

The two Speed Triple slip-ons were credited with three to five times the
weight their maker says they save. The two adventure slip-ons and the Vulcan
S system had no mass change at all.

The rows carry the new source mark `weight_source`, which covers the mass
path alone (`value_sources.SOURCE_MARKS`). They also carry the product's
printed weight as `weight_kg` (the Norden row had 3.9 kg, the page prints
2.7), and the replaced guess in `mass_was`. Their power values keep the
sources they had. The three SC-Project slip-ons on the Brutale and Speed
Triples are now fully sourced. The Vulcan S row's +3.8 hp stays marked
unsourced: Two Brothers' table on the same page (56.24 → 62.48 hp) does not
say whether a fuel tune was fitted.

Not applied:
- SCP-SC1R-MV-B3. M08B-91C prints 7.1 / 4.0 kg, but its page names only
  the F3 800 (2017-2024). The row also fits the Brutale 800 Dragster, the
  Dragster 800 RR and the F3 RR, and SC-Project sells other codes for the
  Dragster. So the row keeps its -2.5 kg, marked unsourced. Narrowing its
  fit is a lead.
- M08D-LT41TR, SC-Project's S1 for the Dragster 800, prints 7.1 / 1.35 kg
  (seen by the second reader only). No catalog row is this product.

Code:
- `seed_catalogs/printed_weights.py`: the printed weights, a seed hook
  before the unsourced marks, and
  `scripts/patch_2026_12_15_printed_weights.py`, last in `RESEED_CHAIN`.
  Two Brothers prints pounds, converted at 0.45359237 kg/lb and rounded to
  0.1 kg.
- Guard `tests/test_printed_weights.py` checks that:
  - both reads print the module's weights;
  - every fitted bike is one the page names;
  - the shipped and freshly seeded rows carry the change and the mark;
  - the patch is idempotent and fixes an unpatched copy.

Re-pinned:
- `tests/test_exhaust_class.py`: 35 class slip-ons with a mass change.
- `tests/test_value_sources.py`: 303 rows marked unsourced.
- `tests/test_exhaust_identity.py`: its old-copy check now runs the
  printed-weights step that follows in the chain.

No stock time moves.

## 33. Removed: fifteen two-stroke parts rows with no real product

Every one of the 42 rows in the two-stroke catalog (`seed_catalogs/two_stroke.py`)
was searched twice for a real product. Each search was a fresh reader, run
separately, given only the maker, the product and the bike. Where both were
thin I searched again. Fifteen rows name a product that neither reader found
from the named maker. Under the coordinator's rule from section 27 they are
removed: tombstoned in the seed source, listed in
`seed_catalogs/phantom_parts.py` and deleted by
`scripts/patch_2026_12_15_remove_phantom_parts.py`. Each can be restored from
git. The evidence is in `scripts/mod_evidence_2026_12.json` under
"phantom_parts" and "two_stroke_sweep".

| Row | Claimed | What the searches found | Quarter-mile gain it gave |
|---|---|---|---|
| MT-VF3-GP250 | Moto Tassinari VForce 3 reed cage, RGV250 / NSR250 | VForce 3 is listed for motocross two-strokes only | 0.12-0.19 s |
| BAR-REED-RX | Barikit reed kit, RX100 / RX135 | Barikit makes scooter reeds; the RX-135 kit found is Moto Tassinari's | 0.14-0.18 s |
| NOVA-SAPC-RGV-VJ22 | Nova Racing SAPC controller, RGV250 VJ22 | Nova Racing makes gearboxes; the VJ22 controller found is Zeeltronic's PDCI-20V | 0.14 s |
| MILL-KTM-300-HEAD | Millennium Technologies "Mill-Tek" head, KTM 300 | Millennium plates cylinders; no Mill-Tek head | 0.04-0.08 s |
| WIS-HEAD-RD-350 | Wiseco head insert, RD350 | Wiseco sells RD pistons and gaskets, no head insert | 0.09-0.12 s |
| ATH-CR500-HEAD | Athena big-bore head, CR500R | Athena sells CR500R gaskets, no head | 0.04 s |
| TM-RGV250-HEAD | TM Racing race head, RGV250 | nothing from TM for the RGV250 | 0.10 s |
| HPI-STATOR-RS-GP | HPI stator + CDI, RS125 / RS250 | HPI's ignitions are for scooters and the CR500 | 0.24 s |
| REX-CR500-IGN | Rex's Speedshop ignition, CR500R | none for the CR500 (the CR500 ignition found is HPI's) | 0.03 s |
| VAPE-RX-CDI | Vape CDI, RX100 / RX135 | Vape lists RD, R5, DS7 and DT ignitions | 0.11-0.14 s |
| DJ-2T-RD-400 | Dynojet Stage 2 kit, RD350 / RD400 | no RD kit; Dynojet's kit 4304 is for the RZ350, a bike the row does not fit | 0.12-0.15 s |
| DJ-2T-RGV-250 | Dynojet Stage 3 kit, RGV250 | no RGV250 kit | 0.12 s |
| DJ-2T-RS125 | Dynojet Stage 2 kit, RS125 | no RS125 kit | 0.24 s |
| RDS-JET-RX | "RD Stuff" jet kit, RX100 / RX135 | no such maker | 0.13-0.16 s |
| ZT-PPV-RCV-MC21 | Zeeltronic RC-Valve controller, NSR250R MC21 | none for the MC21; its RC-Valve sub-controller is an HRC part | 0.19 s |

Each removed row carried a hand-written power factor of ×1.015 to ×1.035,
marked unsourced. Together on one bike they could stack to several tenths of
a second.

Kept, as real products under the name given: JL's RD350 / RD400 chambers,
Tyga's TZR250 3MA chambers, FMF's Gnarly (KTM 250 / 300) and Fatty (CR500R),
Moto Tassinari's VForce 4 (KTM), Boyesen's RAD Valve (CR500R), the VForce 3
for the RS125, and JD Jetting's KTM kit.

Not removed yet, so that their bikes are not left without an exhaust: eight
expansion-chamber rows whose product neither reader found. They are
Higgspeed's H2 750 set, Tyga's RD500 and KR-1S sets, Jolly Moto's RX100 and
Yezdi 250 sets, DEP's "S7" for the RS125, Moto Carrera's RG500 pipes and
MAC's GT750 set. Removing them would leave eleven two-stroke bikes with no
exhaust row, which three coverage tests forbid. Real chambers from other
makers exist for some of these bikes (Delkevic for the H2 750 and GT750, Jim
Lomas for the RZ500, Giannelli and Athena for the RS125), and none were found
for others. How to handle them is a separate change.

Renamed later, because the maker sells the product under another name:
- Zeeltronic's controllers for the RS125 / RS250 (PDCI-12, PDCI-20V), the
  KR-1S (PCDI-10VT) and the YPVS engines (PPV-RZ2 / RZ3, PDCI-11VT).
- Vape's RD ignition (CDI Racing Ignition, 71 02 599).
- Boyesen's RD reeds. Its Power Reeds list the liquid-cooled RD350 YPVS,
  not the air-cooled RD350 / RD400.
- The Keihin PWK 38 "kit". It is the 1996-99 KTM 250 SX / 300 EXC's stock
  carburettor.

Left open: Arrow's 250 chambers (only Arrow silencers were found), Tyga's
NS400R set (a category exists that neither reader could list), and the
Mikuni / Keihin carburettor rows. Those carburettors are universal products,
not bike kits.

Re-pinned:
- `tests/test_two_stroke.py`: at least 27 two-stroke parts.
- `tests/test_drop_in_filters.py`: at least 7 other intake rows.
- `tests/test_value_sources.py`: 479 rows writing a value, 288 marked, 44
  for power.
- Catalog floors: 512 parts.
- `scripts/patch_2026_07_13_scrape_data.py` repriced the VForce 3 row from a
  dollar price. It now skips that row, like the other removed rows, so its
  test expects 204 repriced rows instead of 205.

The parts count on the site and in the docs now says 512. No stock time
moves.

## 34. Two-stroke chambers: the maker who sells them

Section 33 left eight expansion-chamber rows whose product neither reader
found. Removing them all would have left eleven two-stroke bikes with no
exhaust row. The coordinator's rule for these, its call and reversible:
- remove a phantom chamber, but put in a real chamber where a maker's or
  dealer's page names the exact bike;
- keep the real chamber's figures unsourced and inside the ×1.2213 chamber
  bound;
- since small chamber makers are thinly indexed, read the named maker's own
  site before removing a row.

That last check changed two findings. Both of section 33's readers missed
two small makers that do exist:
- Higgspeed: Blackpool, UK.
- JollyMoto: sold with JL Exhausts by Moto Legend s.r.o., Czech Republic.

Every product below was read by me and again by a fresh reader given only
the url. Both reads print the same maker, product code, fitment and price.
The evidence is in `scripts/mod_evidence_2026_12.json` under
"chamber_makers".

Real as named: **HIG-KAW-H2-750**. Higgspeed lists "H2 - 1972-1975"
expansion chambers, from £650 ex VAT. The row stays as it is.

Renamed to the chamber a maker sells for the bike
(`seed_catalogs/chamber_makers.py`, patch
`scripts/patch_2026_12_15_chamber_makers.py`):

| Row was | Why it goes | Row is now | Page says it fits | Price printed |
|---|---|---|---|---|
| Tyga RD500LC / RZV500R chambers | Tyga lists nothing for the RD500, RZV500 or RZ500 | JL Exhausts CY180GP, GP-style chambers (JL-CY180GP) | "all Yamaha RZ/RD500 1984-1986" | €1,141 ex VAT |
| Jolly Moto RX100 / RX135 / RXZ chambers | JollyMoto lists no Yamaha RX exhaust | Tyga EXCS-0050 stainless chamber kit (TYGA-EXCS-0050) | "RX-Z 135" | MYR 2,464.83 (webike.my) |
| DEP "S7" RS125 chamber | DEP makes off-road pipes; no RS125 chamber, no S7 | Giannelli PACK00938, chamber and aluminium silencer (GIA-PACK00938) | RS 125 2T 1995-2011 | €321.50 (50factory) |
| Tyga KR-1S chambers | Tyga's Kawasaki range has no KR-1S | Jollymoto JK0950SS (JOLLY-JK0950SS) | "all Kawasaki KR1S 250cc" (title: 1991-92) | €748 ex VAT |
| Moto Carrera RG500 quad pipes | no exhaust maker of that name | Jollymoto JS0600SS (JOLLY-JS0600SS) | "all models of Suzuki RG500/400 1985-87" | €1,233 ex VAT |
| MAC GT750 3-into-3 | MAC sells no GT750 chambers | Delkevic PR2809 chrome 3-into-3 (DLK-PR2809) | GT750 L, M, A, B (1974-77) | $869.99 |

Each row keeps its catalog id. These change:
- part number, maker and name;
- fitment wording;
- price: the printed price, converted at the 15 December rates from
  exchange-rates.org and run through the landed-cost helper as an import;
- retailer and url.

What the row was written as is kept in `specifications["replaced_from"]`.

A row fits only the catalog bikes its page names:
- JL's set for the RD500LC: the page does not name the RZV500R.
- Tyga's kit for the RX-Z 135: the page does not name the RX100 or the
  Indian RX135.

Two years mismatches are noted, not acted on. The catalog's GT750 spans
1971-77 and Delkevic lists the 1974-77 bikes. The KR-1S spans 1990-92 and
Jollymoto's title says 1991-92, although its text says "all KR1S".

The power, torque and mass figures are kept as shipped. They stay marked
unsourced. Two rows had been capped in section 23 on a bike they no longer
fit:

| Row | Capped on | Figures kept | Gain on the bike it now fits |
|---|---|---|---|
| RD500 | RZV500R | 14.16 hp / 6.44 Nm | ×1.163 on the RD500LC |
| RX | RX100 | 2.43 hp / 1.22 Nm | ×1.162 on the RX-Z 135 |

Capping them again on their new smallest bike would raise them to the bound
(19.25 hp and 3.31 hp) with nothing measured behind it. So they keep these
figures and leave the cap list. The figures they were written with are kept
in `replaced_from["kept_cap"]`.

Removed: **JM-YEZDI-250**. JollyMoto sells no Jawa or Yezdi exhaust, and no
chamber for the Yezdi 250 Classic was found from any maker. It is listed in
`phantom_parts.py`.

No maker's or dealer's page lists a chamber for four catalog bikes, so they
now have no exhaust row:
- RZV500R;
- RX100;
- RX135 (5-speed India);
- Yezdi 250 Classic.

They are listed in `chamber_makers.NO_CHAMBER_BIKES`, and the coverage tests
take them as a known gap.

Effect on the quarter mile:
- Every bike that keeps a chamber keeps the gain it had:
  - RD500LC 0.546 s
  - RX-Z 135 1.038 s
  - RS125 1.382 s
  - KR-1S 0.486 s
  - RG500 0.386 s
  - GT750 0.415 s
- The four bikes above lose a chamber option they could not buy:
  - RZV500R 1.016 s
  - RX100 1.441 s
  - RX135 1.233 s
  - Yezdi 250 Classic 1.037 s

Re-pinned:
- `tests/test_two_stroke.py`: at least 26 two-stroke parts. Its bike query
  now carries `model_name`, which exact-model fitment needs.
- Coverage gaps: `KNOWN_EXHAUST_GAPS` gains the four bikes, and
  `KNOWN_LOW_PART_COUNT` gains the RX100 (18 parts).
- `tests/test_chamber_bound.py`: 13 chamber rows. Its re-cap check uses the
  JL RD350 row.
- `tests/test_engine_geometry.py`: the Yezdi rule now finds no row.
- `tests/test_fixwave_data_parts.py`: at least 13 pipes and 17 pipe-bike
  pairs.
- `tests/test_printed_weights.py`: its patch must come after the
  exhaust-identity patch, not last. The chamber patch now ends the chain.
- value_sources: 478 rows writing a value, 287 marked, 43 for power.
- Catalog floors: 511 parts.

The new guard is `tests/test_chamber_makers.py`. No stock time moves.

## 35. Two-stroke electronics and reeds: the product the maker sells

Section 33 found five more two-stroke rows naming a product their maker
does not sell under that name. In each case the maker does sell a product
of the same kind for the bike. Under the coordinator's phantom rule (its
call, reversible), such a row is renamed rather than removed.

Each product below was read by me and again by a fresh reader given only
the maker and the bikes. Both reads print the same product code, fitment
and price, and neither found a power figure on any page. The evidence is in
`scripts/mod_evidence_2026_12.json` under "two_stroke_renames".

| Row was | Why it goes | Row is now | Page says it fits | Regular price |
|---|---|---|---|---|
| Zeeltronic RAVE controller, RS125 / RS250 | no stand-alone RAVE controller | Zeeltronic PDCI-12, programmable ignition with a RAVE output (ZT-PDCI-12-RS125) | RS 125 95-05; a Euro 3 version lists 2006-10 | €457.32 (motoracingshop) |
| Zeeltronic KIPS controller, KR-1S | no stand-alone KIPS controller | Zeeltronic PCDI-10VT KR1S, ignition with power-valve drive (ZT-PCDI-10VT-KR1S) | KR1S 1990, 1991, 1992 | €391.99 |
| Zeeltronic "PPV-YZR" YPVS controller, RD500LC / TZR250 | no PPV-YZR | Zeeltronic PCDI-24VT, ignition with power-valve drive (ZT-PCDI-24VT-RD500) | RD 500 and RZ 500, 84-86 | €450.79 |
| Vape "digital" CDI, RD350 / RD400 | Vape's RD units are neither digital nor programmable | Vape 71 05 799 00, CDI ignition and 150 W charging system (VAPE-7105799-RD) | RD250/350/400, R5, DS7 | $899.95 (economycycle) |
| Boyesen Super Stock reeds, RD350 / RD400 | no Super Stock reed for the air-cooled RD | Boyesen Power Reeds 757 (BOY-PR-757-RD) | RD250/350/400, RD250/350LC | $69.99, two sets |

Choices worth knowing:
- Vape also sells a race-only RD ignition (71 02 599, "no generator for
  charging or lights"). The catalog's RD350 and RD400 are road bikes, so
  the row is the unit with lighting and charging.
- Boyesen's 732 Power Reeds are for the water-cooled RZ350, RD350 YPVS and
  LC400, not the air-cooled bikes this row fits.
- Section 33's lead pointed at Zeeltronic's PPV-RZ power-valve controller
  for the Yamaha row. Its 2007 manual names the RD500 and TZR servos, but
  its successor, the PPV-RZ3, names only the RZ350. The dealer page that
  sold the PPV-RZ2 now sells the RD350 YPVS ignition. The unit sold for the
  RD500 today is the PCDI-24VT.

Each row keeps its catalog id. Its part number, name, fitment wording,
price, retailer and url change. What it was written as is kept in
`specifications["replaced_from"]` (`seed_catalogs/two_stroke_renames.py`,
patch `scripts/patch_2026_12_15_two_stroke_renames.py`). Prices are the
regular printed price, not the sale price, converted at the 15 December
rates and run through the landed-cost helper as an import.

The power and torque factors are kept as shipped (×1.02 to ×1.03) and stay
marked unsourced.

Fitment changes on one row only. The Yamaha row reached the RD500LC, the
RZV500R and the TZR250 reverse-cylinder. The PCDI-24VT page names the RD 500
and RZ 500 but not the RZV500R, and Zeeltronic sells another unit for the
TZR250 3MA (PDCI-11VT). So the row now fits the RD500LC alone. Neither
dropped bike has another power-valve or ignition row. The PDCI-11VT is a
real product, but it was not added as a row, because its factor would be
unsourced.

One years mismatch is noted, not acted on: the catalog RS125 spans
1995-2012, and the two PDCI-12 units cover 1995-2010.

Effect on the quarter mile:
- Every bike that keeps the row keeps its gain:
  - RS125 0.284 s
  - KR-1S 0.107 s
  - RD500LC 0.126 s
  - RD350 0.092 s (ignition) and 0.115 s (reeds)
  - RD400 0.120 s (ignition) and 0.149 s (reeds)
- The RZV500R loses a 0.163 s option and the TZR250 a 0.144 s option. No
  page lists the row's product for either bike.

Re-pinned:
- `tests/test_chamber_makers.py`: its patch must run after the cap,
  removal and weight patches, not last. This section's patch now ends the
  chain.
- `scripts/patch_2026_07_13_scrape_data.py`: the July scrape priced three
  of these rows as the product they were written as. Its USD reprice now
  skips them (`RENAMED_IN_CATALOG_IDS`), so the chain no longer writes the
  old price back. `tests/test_patch_2026_07_13.py` counts 201 rows.
- `tests/test_catalog_integrity_2026_07_06.py`: the YPVS controller check
  looks the row up by its new name and allows the RD500LC only.
- The parts count is unchanged at 511.

The new guard is `tests/test_two_stroke_renames.py`. No stock time moves.

## 36. Two-stroke carburettor rows: universal carbs and rows no bike could take

Four two-stroke rows named a carburettor "for" one bike. In each case the
maker sells only a universal carb that no maker or dealer page lists for
that bike. I asked the coordinator how to treat these. Its rule, its call
and reversible:
- a universal part stays only if the bike's induction can physically take
  it and its size suits the engine;
- one that stays is named honestly as the universal part, marked "universal,
  adapted fit" and unsourced, and fits that bike only;
- otherwise it is a phantom and is removed.

Each row was read by me and again by a fresh reader given only the maker,
the carb and the bikes. Neither found a page naming the bike, and no page
prints a power figure. The evidence is in `scripts/mod_evidence_2026_12.json`
under "phantom_parts" (removed rows) and "two_stroke_renames" (kept rows).

Removed (`phantom_parts.py`):
- **KEI-PWK-38-KTM**, a Keihin PWK 38 "KTM 300 EXC" carb.
  - It fit the catalog's 300 EXC TPI (2018-24) and 250 SX (2020-24).
  - KTM's own data prints a Dellorto 39 mm throttle body with Continental
    TPI injection for the 300 EXC TPI, and a Mikuni TMX 38 for the 250 SX
    up to 2022, which is injected from 2023.
  - The PWK 38 is listed as the stock carb of the 1996-99 KTMs, and the
    dealer page the July scrape priced it from lists Honda and Suzuki ATVs.
  - So no bike the row fit has a carb this replaces as an upgrade.
- **MIK-VM-34-RD500**, Mikuni VM 34 "twin carbs" for the RD500LC / RZV500R.
  - The VM34 is a single universal carb; the July scrape's page lists it
    for GX390 and Predator small engines.
  - The RD500 runs four 26 mm Mikunis.
  - One or two 34 mm carbs are the wrong count and size for that V4.

Kept as the universal carb, fitting one bike (`two_stroke_renames.py`):

| Row was | Row is now | Why it stays | Price printed |
|---|---|---|---|
| Keihin "PWK 28 Carb Kit RS125" | Keihin PWK 28 flat-slide carburettor (1000-29S-B000), universal, adapted fit (KEI-PWK28-UNIV-RS125) | Keihin lists it for off-road two-stroke singles of 80-200 cc; the RS 125's stock carb is a 28 mm Dell'Orto | $337.00 (Dime City Cycles) |
| Mikuni "TMX 38 Flat-Slide Carb CR500R" | Mikuni TMX 38 flat-slide carburettor kit (TMX38-27-K), universal, adapted fit (MIK-TMX38-UNIV-CR500) | Mikuni sells it for "250cc race engines"; the CR500R's stock carb is a 38 mm Keihin flat-slide | $299.22 regular (Happy Trail) |

Notes on the kept rows:
- Dennis Kirk lists Mikuni's TMX 38 under the 2001 CR500R as a "possible
  fit", as it lists every universal carb, with no exact fit. That listing is
  not taken as fitment evidence.
- The TMX kit's 44 mm spigot was not checked against the CR500R's intake
  boot. "Adapted fit" covers that.
- Both keep the factors they shipped with (PWK 28 ×1.025; TMX 38 ×1.035
  power, ×1.03 torque). These stay unsourced.

The July scrape had priced the removed KTM row and both kept rows. Its USD
reprice now skips the KTM row, through `REMOVED_FROM_CATALOG_IDS`, and the
kept rows, through `RENAMED_IN_CATALOG_IDS`. The patch
`scripts/patch_2026_12_15_two_stroke_renames.py` now also runs the phantom
removal, so one patch carries sections 35 and 36.

Effect on the quarter mile:
- The kept rows keep their gains: RS125 0.238 s, CR500R 0.044 s.
- Options that are gone:
  - KTM 300 EXC TPI: 0.097 s
  - KTM 250 SX: 0.048 s
  - RD500LC: 0.126 s
  - RZV500R: 0.163 s

The same test applies to the K&N RC-2910 "R1" clamp-on lead from section
25. That is next.

Re-pinned:
- parts 509 (`MIN_CATALOG_PARTS`, the fresh-seed floor, the site and docs);
- two-stroke parts at least 24;
- value_sources: 476 rows writing a value, 285 marked, 41 for power;
- `tests/test_patch_2026_07_13.py`: USD reprice total 198.

The guard `tests/test_two_stroke_renames.py` now also checks the universal
marking and the two removals. No stock time moves.

## 37. The last two-stroke chamber rows: Tyga's 250 sets, no NS400R chamber

Two chamber rows were left from section 33, where neither reader could
settle them. I read each maker's own shop this time, since small chamber
makers are thinly indexed (the coordinator's chamber rule, section 34). Tyga's
product pages render only a title and a price, but its shops' WooCommerce
Store API returns each product's full record. A fresh reader given only the
product urls read the three Tyga pages again and printed the same products,
codes, SKUs and prices.

**ARR-GP250-PIPE**, "Arrow Expansion Chambers RS250 / RGV250 / NSR250".
- The row named one chamber set for three different bikes: the catalog's
  RGV250 Gamma (1991-1996), NSR250R SP (1990-1993) and RS250 (1995-2002).
- Arrow sells street silencers for these bikes (rrd-preparation.com) and no
  chambers. Both section 33 readers and a third fresh reader found none.
- The July 2026 scrape had noted an "Arrow part 51019SU" chamber for the
  RGV250. Searched by that code, it turns up nowhere. The Arrow codes found
  in that series are silencers.
- Tyga's own shop (tygaeurope.com) sells a GP-style stainless chamber set,
  both chambers exiting right, for each of the three bikes:

| Bike | Tyga set | Price printed | Catalog row |
|---|---|---|---|
| Aprilia RS250 | EXCS-0008 (apr-10024) | EUR 723.57 ex VAT | the Arrow row, renamed (TYGA-EXCS-0008) |
| Suzuki RGV250 VJ22 | EXCS-0010 (suz-10024) | EUR 723.57 ex VAT | added (TYGA-EXCS-0010) |
| Honda NSR250 MC21 | EXCS-0006A (hon-10606) | EUR 793.04 ex VAT | added (TYGA-EXCS-0006A) |

- Each set has the chambers, manifolds, flanges, springs and a silencer
  clamp. Silencers are sold separately: the pages say to order two with
  every set.
- The pages name no years. VJ22 is the 1991-1996 RGV250 and MC21 the
  1990-1993 NSR250R, the catalog's two rows. The MC21 page says the set fits
  the MC21 only.
- The Arrow row is now Tyga's RS250 set, fitting the RS250 only. The VJ22
  and MC21 sets are rows of their own (`SPLIT_CHAMBERS` in
  `chamber_makers.py`), each fitting its one bike. The chamber rule allows
  this: put in a real chamber where a maker's page names the exact bike.
- All three keep the Arrow row's figures: +8 hp, +4 Nm, −2.8 kg, tuned peak
  11,200 rpm. None of these was measured, so they stay marked unsourced. On
  each bike they sit inside the chamber bound of ×1.2213 (section 23):
  RS250 ×1.114, RGV250 ×1.129, NSR250R SP ×1.178.
- The pages print set weights of 4.87 kg (VJ22) and 5.02 kg (MC21). The RS250
  record says 4.87 kg, but the fresh reader's fetch of that page read 1 kg.
  No stock chamber weight is printed, so the mass delta stays as shipped and
  unsourced, and no set weight is catalogued.
- Prices are converted at the 15 December rates and landed as imports,
  ₹1,10,079 for each EUR 723.57 set and ₹1,20,616 for the MC21 set.

**TYGA-NS400R-EX**, "Tyga Expansion Chambers Honda NS400R". Removed
(`phantom_parts.py`).
- Both Tyga shops' product records list only silencers for the NS400R:
  - the "Silencer stainless set, Bolt on replacement, Honda NS400R"
    (EXPS-0169, EUR 805.79 ex VAT, 3.6 kg);
  - single silencers EXSL-0138L/R/TR on tyga-performance.com.
- A fresh reader given only the maker, the product and the bike found no
  NS400R chamber from Tyga, from JL Exhausts / Jollymoto, or from anyone
  else.
- A silencer is not a chamber, so this is not a rename. The NS400R joins
  `NO_CHAMBER_BIKES`, the catalog bikes with no exhaust row.

Effect on the quarter mile, on each bike's stored catalog config:
- The three 250s keep their gains, each from its own Tyga row:
  - RS250: 0.432 s
  - RGV250 Gamma: 0.475 s
  - NSR250R SP: 0.874 s
- The NS400R loses its 0.415 s option.

The evidence is in `scripts/mod_evidence_2026_12.json`:
- "chamber_makers": "renamed" and "split" for the Tyga rows;
- "phantom_parts": the NS400R row;
- "chamber_bound": the three rows replace the Arrow row.

How the change is applied:
- `scripts/patch_2026_12_15_chamber_makers.py` renames the Arrow row and
  adds the two sets as copies of it. It finds rows by part number, so a
  second run changes nothing.
- The seed builds the same three rows from the Arrow row's dict
  (`seed_entry` and `split_entry`).
- The July scrape never priced either row, so its reprice lists do not
  change.

Re-pinned:
- parts 510 (`MIN_CATALOG_PARTS`, the fresh-seed floor, the site and docs);
- two-stroke parts at least 25;
- chamber rows 14, pipe rows at least 14, pipe-bike pairs at least 16;
- value_sources: 477 rows writing a value, 286 marked, 42 for power.

This closes the two-stroke chamber rows of section 33. No stock time moves.

## 38. Removed: the KOSO "SE Asia 150" cone filter

KOSO-CONE-SEA was the last pod or cone filter in the catalog. Its row read
"Cone Intake Filter SE Asia 150", +0.8 hp, unsourced. Its fit rule was
"428 chain, up to 165 cc", which takes in 58 catalog bikes:
- Indian commuters from the 97 cc Hero Splendor Plus up;
- the 125 cc Europeans;
- the Yamaha R15 and MT-15 family;
- the Southeast Asian 150s;
- the RX100 and RX135 two-strokes.

Most of these bikes are fuel-injected. On its stored config, each gained
0.26 to 0.87 s over the quarter mile, median 0.39 s. That is the largest
unsourced gain left on the small bikes: Splendor Plus 0.87 s, Pulsar 150
0.43 s, Y15ZR 0.35 s, R15 V4 0.29 s.

What KOSO sells:
- I found two kinds of KOSO filter, and neither is a cone for these bikes:
  - KOSO Europe's "Racing Air-System 35 mm" (KO-E003G2335B), a 90° pod that
    maxiscoot lists for Dell'Orto 12-21 mm, Gurtner 12-16 mm, TK 12-16 mm and
    Mikuni VM20 carbs on "most scooter models";
  - KOSO North America's racing air filters and covers for the Honda Grom
    and Monkey.
- The July 2026 scrape found KOSO racing filters only for scooters of the
  Cygnus, BWS and NMAX class, and called the part number synthetic.
- A fresh reader, given only the maker, the product type and the bikes,
  found no KOSO page or dealer page naming any 125-165 cc motorcycle for a
  KOSO pod or cone. KOSO's Taiwan site did not load for either of us.

The coordinator's universal-part rule (section 36) decides this row. A
universal part stays only where the bike's induction can take it at a
sensible size. KOSO's universal pod is sized for small scooter carbs, and
none of the 58 bikes runs one; most have a throttle body and an airbox
carrying the intake sensors. KOSO's Grom filter fits the catalog's Grom
MSX125, which this row never fit (it runs a 420 chain), so it is no rename.
The row is removed as a phantom (`phantom_parts.py`, tombstoned in
`seed.py`). The evidence is in `scripts/mod_evidence_2026_12.json` under
"phantom_parts".

What the removal means:
- No pod or cone filter row is left. The intake options on these bikes are
  now the drop-in filters, whose class gain of ×1.015 is measured (section 7).
- Three bikes now match 18 parts rather than 19: the Splendor Plus, GSX-S125
  and Svartpilen 125. `test_minimum_parts_per_bike` drops its floor to 18.
  The same thing happened in July, when phantom fitments were removed from
  the small commuters.

Re-pinned:
- parts 509 (`MIN_CATALOG_PARTS`, the fresh-seed floor, the site and docs);
- air-filter rows outside the drop-in class at least 6;
- value_sources: 476 rows writing a value, 285 marked, 41 for power.

The July scrape never priced the row, so its reprice lists do not change.
No stock time moves.

## 39. Generic exhausts: real universal parts, each bike's own class gain

Four generic exhaust rows fitted every bike in a displacement window and gave
each the same flat horsepower, all unsourced:

| Row | Claimed | Fit | Flat figure |
|---|---|---|---|
| AU-RACE-300 | Austin "Racing Slip-On 300cc+" | 53 singles, 280-450 cc | +1.8 hp, -2.5 kg |
| FMF-PC4-SM | FMF "Powercore IV Silencer Small-cc" | 117 singles, 150-450 cc | +1.5 hp, -1.8 kg |
| AR-IND400 | Arrow "Indian 400cc Street Full System" | 11 singles, 380-450 cc | +2.5 hp, -3.0 kg |
| ST-SLIP-U | SuperTrapp "Slip-On Universal" | 397 road bikes from 300 cc | +1.8 hp |

A flat figure is a different percentage on every bike: +1.5 hp is +11 % on
the 13 hp Honda Unicorn and +3 % on a 51 hp single, and +1.8 hp is +9 % on a
20 hp Royal Enfield and +0.6 % on a 306 hp superbike. No silencer behaves
like that. On their stored configs the four rows gave up to 0.83 s
(FMF on the Unicorn), 0.80 s (Arrow on the SR400), 0.70 s (Austin) and
0.65 s (SuperTrapp on the Thunderbird 350) over the quarter mile.

**The rule (coordinator's call, 15 Dec 2026, reversible).**
- A generic row whose maker sells no universal product of that kind is a
  phantom and is removed.
- A generic row naming a real universal product stays. It is renamed as that
  product, marked "universal, adapted fit", and fits the four-stroke road
  bikes in its range.
- Its gain is a percentage, not flat horsepower: the measured exhaust class
  of the bike it is fitted to.
- A CI check holds every generic power part at or under its measured class on
  every bike it fits.

**Removed (searched twice, `phantom_parts.py`, tombstoned in `seed.py`).**
- **Austin Racing** sells no universal slip-on. Its site lists bike-specific
  exhausts, dB killers, an O2 bung, a servo eliminator, the ATOM tuning
  device and springs. Of the 53 fitted bikes, only the KTM Duke 390 has an
  Austin exhaust.
- **Arrow** sells no universal full system, and no full system for any of the
  11 fitted bikes. It sells bike-specific slip-ons for the Speed 400 and
  Scrambler 400 X (71974PRI/PRN), the 2024 Duke 390 (71972 series) and the
  Kove 450 Rally (Indy Race, with mid-pipe 72193PD). Its universal silencer
  (54 mm, four-strokes 125-1200 cc) is a silencer, not a full system, so the
  row is no rename.

**Renamed as the real universal part (`seed_catalogs/universal_exhausts.py`).**
- **FMF PowerCore 4 universal spark-arrestor slip-on, 040633.** The maker's
  page lists "Universal Application", 4.7 lb (2.13 kg) and USD 359.99 (sold
  out), for closed-course use. Two dealers print the inlet: 1.5 to 2.0 in
  tubing. FMF sells the same can for the 149 cc CRF150F, so it suits singles
  from 150 cc. The fit keeps four-stroke singles of 150-450 cc in the road
  categories. The one scooter, the Aerox 155, leaves: a scooter's header and
  silencer are one piece, with no joint to slip onto. The -1.8 kg mass change
  stays, unsourced.
- **SuperTrapp 4 in aluminium universal slip-on silencer, 412-17500.** It has
  a 1.75 in inlet and is also sold in 1.5, 2.0 and 2.5 in. Eastern
  Performance lists USD 268.95 and "universal mounting hardware included";
  FortNine lists the four inlet sizes. The fit is unchanged: four-stroke road
  bikes from 300 cc.

**One row per power band (`parts/power_bands.py`).** The measured exhaust
classes (section 7) split by the bike's catalog peak power:
- bikes up to 50.4 hp gain ×1.053;
- slip-ons on bikes from 80 hp gain ×1.007;
- nothing between was tested.

The fitment engine gained one key, `power_band` ("small", "between",
"large"), read from the bike's catalog peak power with the same bounds as
the classes. Each universal part is one row per band:

| Band | FMF | SuperTrapp | Gain |
|---|---|---|---|
| up to 50.4 hp | FMF-PC4-SM, 115 bikes | ST-SLIP-U-S, 81 bikes | ×1.053 (measured) |
| 50.4-80 hp | FMF-PC4-SM-MID, Kove 450 Rally | ST-SLIP-U-MID, 38 bikes | ×1.03 (stand-in) |
| from 80 hp | — | ST-SLIP-U, 278 bikes | ×1.007 (measured) |

Every bike sees exactly one row of each part, and it carries that bike's own
class gain. The 50.4-80 hp rows carry ×1.03, the midpoint of the two measured
gains, so they are bounded by both. They are marked unsourced, with the basis
in `specifications["gain_basis"]`. Splitting by band is the alternative the
coordinator accepted to resolving the gain inside the simulation, which
would have meant changes in the bridge, the API, the ROI code and the web
catalog. The Kove 450 Rally (51.0 hp) is the only single above 50.4 hp, so it
keeps both parts through the "between" rows. It is not dropped.

**What the change does to quarter-mile gains (stored configs):**
- FMF: before, 0.07-0.83 s (median 0.42); now 0.21-0.44 s (median 0.37) on
  the small band, 0.07 s on the Kove. The Unicorn falls 0.82 → 0.42 s. The
  390 Adventure rises 0.21 → 0.29 s, because ×1.053 is more than +1.5 hp on a
  43 hp bike.
- SuperTrapp: before, 0.004-0.65 s; now 0.19-0.39 s on the small band, 0.06-0.17 s
  between, 0.004-0.05 s from 80 hp. Big bikes lose up to 0.10 s, since +1.8 hp
  was up to +2.3 % and the class is +0.7 %.

**CI guard (`tests/test_generic_power_rows.py`).** For every generic row, one
whose fit names no maker or model, the guard fails when:
- the row writes a fixed horsepower;
- the row belongs to a kind no class covers;
- any fitted bike gets more than the measured class for that kind and that
  bike.

The class ceilings are:
- exhausts by power band (full systems by the layout classes of sections 9 and 17);
- drop-in filters ×1.015;
- engine-map devices ×1.038.

On the database before this section, the guard fails on all four rows. Now
all 59 generic power rows pass (58 before: two removed, three band rows added).

**Other changes:**
- The July 2026 scrape's USD reprice skips the renamed FMF row (id 71,
  `RENAMED_IN_CATALOG_IDS`); its count goes 198 → 197. The other three rows
  were never priced by the scrape.
- The Interceptor 650 swap-repair case (`test_analysis_fixes_2026_11.py`) is
  re-picked. The case now uses SuperTrapp's small-band row (598) at
  ₹42,074. There the bucket rounding rejects exhaust plus K&N filter by
  ₹9.23, and only the swap pass finds that build.

Re-pinned:
- parts 510;
- small-bike exhaust class 22 rows, big slip-on class 35;
- class rows with a mass change 36;
- fixed-hp full systems at least 6;
- value_sources: 477 rows writing a value, 284 marked, 39 for power;
- the two-stroke rename patch is no longer last in the chain.

No stock time moves. The evidence is in `scripts/mod_evidence_2026_12.json`
under "universal_exhausts" and "phantom_parts".

Leads:
- The other generic class rows already carry a measured class factor
  (sections 5 to 9). Examples: AU-250-RACE, FMF-300-FULL, DAY-TPS-150,
  the I4 and litre system rows, the ECU piggybacks and the AF-* filters.
  None has been checked against the first rule, that its maker sells a
  universal product of that kind.
- On twins with two silencers, the SuperTrapp part needs two cans.

## 40. SC-Project rows: the products and bikes SC-Project lists

Sections 31 and 32 left three leads on SC-Project rows. Each was read on
SC-Project's own shop (shop.sc-project.com; the dealer site mirrors it), then
again by a fresh reader given only the maker, the product and the bike. Both
reads agree on every figure below.

| Row | Was | Is | Fit was → is | Mass change was → is | Quarter-mile gain was → is |
|---|---|---|---|---|---|
| SCP-SC1R-MV-B3 | "SC1-R Carbon — F3 800 / Brutale 800" | SC1-R carbon M08B-91C, Euro 4 | F3 800, F3 RR, Brutale 800 Dragster, Dragster 800 RR → F3 800, F3 RR (unverified) | -2.5 (unsourced) → -3.1 kg (printed 7.1 / 4.0 kg) | 0.023-0.025 → 0.026-0.027 s |
| SCP-AFTATWIN-SLIP | "Slip-On Africa Twin" (titanium, 2.5 kg) | Rally Raid titanium H36A-101T / H49A-101T, racing only | Africa Twin and Adventure Sports (no change) | none → -2.7 kg (printed 5.5 / 2.8 kg) | 0.019 → 0.038 s |
| SCP-M02-38C | CR-T titanium M08D-LT36T (section 31) | same | both Dragsters; the rule now names them; Dragster 800 RR unverified | -3.0 (unsourced, no change) | 0.026-0.027 s (no change) |

**The SC1-R.** SC-Project lists the SC1-R carbon M08B-91C (Euro 4, €1,420)
for the "F3 800 (2017 - 2024) - EAS ABS - RC" only. Its MV Agusta menu has
nine entries. The Brutale (2016-2024) and Dragster 800 pages each list one
CR-T and no SC1-R. So the row no longer fits the two Dragsters, which keep
SC-Project's CR-T (SCP-M02-38C). The row's Euro 4 homologation and carbon
body match M08B-91C, not the racing-only high-mount cans (M08B-HT91C/T,
€880) on the same model page. A US retailer lists an SC1-R for the Brutale
800 of 2013-2022, but SC-Project's own Brutale pages do not, and the catalog
has no plain Brutale 800.

The F3 RR stays. SC-Project has no F3 RR entry, and its F3 800 entry runs
to 2024, when MV Agusta sold the F3 800 as the F3 RR (Arrow lists its F3
800 system as "2022/2024"). The page does not name the RR, so that fit is
marked unverified (below). Dropping it would have left the F3 RR with no
exhaust but the universal SuperTrapp. The printed weight change applies to
both bikes: `printed_weights.py` now accepts a bike the page's year range
covers (`covered`), but only when the row marks that bike unverified.

**The Africa Twin row.** SC-Project's Honda menu has "CRF1100L AFRICA TWIN
(2020 - 2023) - ADVENTURE" and "(2024 - 2026) - ADVENTURE", and no separate
Adventure Sports entry. So both catalog models (each 2020-2026) are the
bikes it names. The generic row is the Rally Raid titanium slip-on (€670,
racing only), for two reasons:
- it is the only SC-Project titanium silencer sold under one name for both
  generations (H36A-101T for 2020-2023, H49A-101T for 2024-2026);
- it is the nearest to the row's 2.5 kg (2.8 and 2.3 kg).

The row takes the 2020-2023 code's printed change, -2.7 kg (5.5 → 2.8 kg).
The 2024 code prints -2.8 kg (5.1 → 2.3 kg). SC-Project's power figures are
mid-curve (+2.5 hp at 4,200 rpm on H49A-101T, +2.7 hp at 5,000 rpm on the
Euro 5 Adventure can), not the gain at peak power (7,500 rpm). So the row
keeps the big slip-on class, ×1.007, as section 20 ruled.

**Unverified fits.** Under the coordinator's maker-line ruling (15 Dec), a
fit kept without the maker's list naming the bike is marked in the data.
`seed_catalogs/fit_checks.py` writes `specifications["fit_check"]` on each
row it covers:
- `checked`: the bikes the maker's list was read for;
- `unverified`: the fitted bikes it was not read for;
- `basis`: the list read;
- `unverified_why`: why the unverified bikes are kept.

The two lists together are exactly the bikes the row fits on the shipped
catalog. `tests/test_fit_checks.py` fails if a fit changes, or the rule
starts to catch another bike, until that bike is listed. Section 41 uses the
same mark for fits extrapolated from a sample of a maker's catalogue.

| Row | Checked | Unverified |
|---|---|---|
| SCP-SC1R-MV-B3 | F3 800 (2014-2025) | F3 RR (2024-2026) |
| SCP-M02-38C | Brutale 800 Dragster (2016-2023) | Dragster 800 RR (2018-2026): the page prints no years |
| SCP-AFTATWIN-SLIP | CRF1100L Africa Twin, Adventure Sports | none |

Code:
- `named_fitment.py`: the SC1-R rule names the F3 800 and F3 RR; the CR-T
  rule names its two Dragsters, so a Brutale 800 added later does not take
  the Dragster's part (SC-Project sells the Brutale M08C-LT36T);
- `exhaust_identity.py`: the two renames;
- `printed_weights.py`: the two rows, and the `covered` key;
- `fit_checks.py`, with a seed hook after the printed weights;
- `scripts/patch_2026_12_15_sc_project_fitment.py`, last in `RESEED_CHAIN`.

No class list changes: every fitted bike makes at least 80 hp, and the three
rows stay in the big slip-on class. Re-pinned:
- class rows with a mass change 37;
- value_sources: 283 marked (the SC1-R mass is now sourced);
- the universal-exhaust patch is no longer last in the chain.

No stock time moves. The evidence is in `scripts/mod_evidence_2026_12.json`
under "sc_project_fitment", "named_fitment" and "printed_weights".

Leads:
- Prices are unchanged: the SC1-R row's estimated ₹137,000 and the Africa
  Twin row's ₹125,000. SC-Project prints €1,420 and €670.
- A page that names the F3 RR or the Dragster 800 RR would settle those fits.
- SC-Project's S1 for the Dragster 800 (M08D-LT41TR, 7.1 → 1.35 kg) has no
  catalog row.

## 41. Generic maker-line exhausts: five rows with no maker's product removed

Section 39 settled the generic rows that stand for one universal part. 54
generic power rows were left that stand for a maker's line of bike-specific
parts: an "Akrapovič 600 cc full system" fitted to every 600 cc four, a
"K&N drop-in" fitted to every bike in a window. The coordinator's ruling of
15 December (23:22 UTC) governs them. A row stays where the maker sells that
kind of part for the fitted bike, and its fit is narrowed to what the
maker's catalogue lists. It is removed only when the maker sells the kind
for none or almost none of the bikes it fits. Fits may be checked on a
sample, as long as the extrapolated ones are marked unverified in the data
(`fit_checks.py`, section 40).

This first part takes the exhaust rows whose maker fails the test outright.
Each was searched by the audit and again by a fresh reader given only the
maker, the product and the bikes. Both reads agree.

| Row | Claimed | Fit | Finding | Quarter-mile gain (min / median / max) |
|---|---|---|---|---|
| ASH-RACE-1K | Asheville "Race Slip-On 1000cc", ×1.007 | 42 sport fours 990-1050 cc | no exhaust maker of that name; Asheville is a city | 0.004 / 0.010 / 0.017 s |
| MIV-600-FS | MivaCorp "Full System 600cc", ×1.066 | 16 sport fours 550-650 cc | no exhaust maker of that name (Miva is e-commerce software; Mivv is another company) | 0.122 / 0.135 / 0.289 s |
| YOSH-R77-600 | "Yosh" "R-77 600cc Slip-On", ×1.007, ₹2,800 | the same 16 | an unbranded replica can on IndiaMART (1 kg, no fitment, no size); Yoshimura's own R-77D for the GSX-R600/750 is USD 719 | 0.013 / 0.015 / 0.032 s |
| AU-250-RACE | Austin "Racing 250cc Slip-On", ×1.053 | 42 four-strokes 240-320 cc | Austin Racing lists one of the 42 (the ZX-25R) and no universal part | 0.263 / 0.303 / 0.340 s |
| FMF-300-FULL | FMF "Powercore 300cc Full", ×1.053 | 30 road singles 280-370 cc | FMF sells no full system for any of them; its 300 cc four-stroke parts are for dirt bikes | 0.267 / 0.315 / 0.392 s |

The gains are each fitted bike's gain from the row on its stored config,
before removal.

**Asheville and MivaCorp.** Neither name is an exhaust maker, so there is no
product to narrow the fit to. Reading MivaCorp as Mivv would be a guess at a
different company.

**The "Yosh" R-77.** The July 2026 scrape matched the row to an IndiaMART
listing (PGX Auto Accessories, New Delhi): an "R-77 Yoshimura" style can at
₹2,800, with no fitment, no inlet size and no claim to be genuine. Yoshimura
sells R-77 slip-ons for named bikes only: the R-77D for the 2011-24
GSX-R600/750 (SKU 1160023220) costs USD 719, and for the ZX-6R it lists an
AT2 3/4 system instead. The row names neither the genuine part nor a fit
Yoshimura lists, so it is no rename. The real Yoshimura 600 rows
(YO-R77-600-SS) are narrowed in the next part.

**Austin's 250.** austinracing.com's exhaust menu lists, of the 42 fitted
bikes, only the Kawasaki Ninja ZX-25R (2020-2026). Its Duke 250 entry is for
2024-2026, and the catalog's Duke 250 is 2017-2023. One bike of 42 is
"almost none". The ZX-25R keeps its other small-class exhausts (Yoshimura's
TRC slip-on among them).

**FMF's 300.** FMF's catalogue is off-road. Its parts near these bikes are
the PowerCore 4 HEX slip-on 042387 for the 2020-21 KLX300R and the slip-on
041624 for the CRF250F/300F, both dirt bikes. The July scrape repriced the
row from a Parts Giant page, "FMF PowerCore 4 Full Exhaust System" at USD
269.99. Re-read on 16 December, that page lists only the Honda TRX90EX /
TRX90X FourTrax 90 ATV, so the price was never this row's. FMF's universal
PowerCore 4 (040633) stays as FMF-PC4-SM (section 39).

**Three bikes left without an exhaust.** Austin's row was the only exhaust
of three small twins. The SuperTrapp universal starts at 300 cc, the FMF
universal fits singles, and the catalog keeps at least one exhaust per bike.
Each now has the slip-on its maker or a dealer lists for it by name, read
twice (`seed_catalogs/small_twin_exhausts.py`):

| Bike | Row | Product | Price | Listed for | Mass change | Gain |
|---|---|---|---|---|---|---|
| Ninja 300 (2013-2024) | LV-15205BU | LeoVince LV-10 black stainless 15205BU | USD 339.95, Cycle Gear, in stock | Ninja 300 2013-2017 | none (no stock weight printed) | 0.268 s |
| Versys-X 300 (2017-2024) | YOSH-14360BJ520 | Yoshimura R-77 stainless 14360BJ520 | USD 519, Yoshimura | Versys-X 300 2017-2022 | -1.8 kg (Yoshimura prints 4 lb) | 0.291 s |
| GT250R (2008-2016) | TBR-005-2160405V-S | Two Brothers M-2 flange-on 005-2160405V-S | ₹38,000, Moto Central, sold out | GT250R 2007-2015 | none | 0.325 s |

The three bikes make 28-39 hp, so each row carries the measured small-bike
exhaust class, ×1.053, like the row it replaces. Each bike's time is
therefore unchanged, except the Versys-X 300, which now also takes the
printed weight saving (0.264 → 0.291 s). The catalog rows run past the
listed years (the Ninja 300 and Versys-X 300 were sold on in India; the
GT250R row includes 2016); the model is the one the page names. Each row
fits its named bike only (fitment key `models`).

Code:
- `phantom_parts.py`: the five removals, with tombstones in `seed.py`;
- class lists: AU-250-RACE and FMF-300-FULL out of `SMALL_EXHAUSTS` and
  `FOUR_STROKE_ONLY`; ASH-RACE-1K and YOSH-R77-600 out of `LARGE_SLIP_ONS`;
  MIV-600-FS out of `FULL_I4_SYSTEMS`; the three new rows into
  `SMALL_EXHAUSTS`;
- `small_twin_exhausts.py`, with a seed hook after the universal exhausts,
  and `scripts/patch_2026_12_15_small_twin_exhausts.py`, last in
  `RESEED_CHAIN` (it also reruns the phantom removal, the class pass and the
  unsourced marks);
- the July scrape patch skips the two removed rows it priced (ids 181 and
  190): its INR reprice now skips `REMOVED_FROM_CATALOG_IDS` as the USD
  reprice does.

Re-pinned:
- parts 510 → 508 (`MIN_CATALOG_PARTS`, the fresh-seed floor, headline
  stats);
- small exhaust class 23, big slip-ons 33, inline-four full systems 8, full
  systems by layout 10, class rows with a mass change 38;
- generic power rows ≥ 54; value_sources rows writing values 475;
- July scrape: INR reprice 71, USD reprice 196;
- `test_stroke_fitment` takes Red Baron's shorty slip-on as its small-class
  example.

No stock time moves. The evidence is in `scripts/mod_evidence_2026_12.json`
under "phantom_parts" and "small_twin_exhausts"; the guard is
`tests/test_small_twin_exhausts.py`.

Still to do under the same ruling:
- the big maker lines (Yoshimura, Akrapovič, Two Brothers, LeoVince, Arrow,
  M4) and Daytona's 150 cc full system (Daytona sells "GP Taper" systems for
  Indonesian Yamahas; "TPS" was not found): narrow each fit to the maker's
  catalogue;
- the generic air filter rows (K&N, BMC, DNA, Sprint, Green);
- the generic ECU and fuel device rows.

## 42. The 600 cc maker lines: each fits the bikes its maker lists

Five exhaust rows stand for a maker's line of bike-specific 600 cc parts.
Two fitted every sport inline four of 550-750 cc (22 catalog bikes, from the
1985 GSX-R750 to the 2026 CBR600RR), three every one of 550-650 cc (16).
Under the ruling quoted in section 41, each row now fits the bikes for which
its maker, or a dealer selling the maker's part, lists that kind of part,
current or closeout. Every maker sells the kind for most of the bikes, so no
row is removed.

Every fitted bike was read, none extrapolated. The audit read Yoshimura's
shop search and dealer listings (RevZilla, Cycle Gear, J&P Cycles and
others) and Akrapovič's fitting sheets. A fresh reader was then given only
the maker, the kind and the bike list. It found discontinued systems the
first read had missed, because Yoshimura's shop shows only its current
catalogue: the R55 for the GSX-R600/750, the TRC for the 2009-12 ZX-6R, the
RS-5 race system for the 2007-08 CBR600RR, and Akrapovič's 2006-07 GSX-R
sheets. A bike goes when neither read found a listing of the kind. On
16 December a page naming each kept bike was found again and is cited in
the evidence. Two kept bikes are marked unverified (`fit_checks.py`):

- the CBR650R E-Clutch keeps Two Brothers' Tarmac system, whose listing
  names the CBR650R without model years and not the E-Clutch;
- the 2011-24 GSX-R600 keeps the LeoVince slip-on. One read reported a
  LeoVince Factory S for the 2011-17 GSX-R600, but no page naming it was
  found again; LeoVince does sell a Factory S for the 2013-17 ZX-6R, which
  the read may have confused with it.

| Row | Was | Keeps | Loses | Gain lost (min / median / max) |
|---|---|---|---|---|
| YO-R77-600-SS, renamed "Full System 600 Supersport (R-77, R55, AT2, RS-5, TRC or Cyclone, by bike)" | "R-77 600cc Full Stainless", 22 bikes | 13: GSX-R600 2006-24 (R55, R77), GSX-R750 1985-87 (Cyclone), 2008-10 (R55) and 2011-24 (R77), R6 2006-22 (AT2), CBR600RR 2007-26 (RS-5), ZX-6R 2009-12 (TRC) | 9: CBR650R and E-Clutch (no Yoshimura exhaust), ZX-6R 2003-04 and ZX-7R (RS-3 slip-ons only), ZX-6R 2019-on (an AT2 3/4 system, no headers), R6 2003-05, GSX-R750 2005-06, RC30 | 0.136 / 0.163 / 0.352 s |
| AK-600-FS-TI, Akrapovič Racing Line | 22 bikes | 11: GSX-R600 2006-10, GSX-R750 2008-10, R6 2006-22, CBR650R and E-Clutch, ZX-6R 2009-on | 11: every CBR600RR (Evolution only), GSX-R600/750 2011-24 (slip-ons only), ZX-6R 2003-04, R6 2003-05, ZX-7R, GSX-R750 1985-87 and 2005-06, RC30 | 0.138 / 0.159 / 0.267 s |
| AK-600-EVO-FS, Akrapovič Evolution Line | 16 bikes | 9: GSX-R600 2006-10, R6 2006-22, CBR600RR 2007-26, ZX-6R 2009-12 | 7: CBR650R and E-Clutch, ZX-6R 2019-on (Racing Line only), GSX-R600 2011-24 (slip-ons only), ZX-6R 2003-04, R6 2003-05 | 0.129 / 0.137 / 0.289 s |
| TBR-M2-CBR600, renamed "Full System 600 Supersport (M-2, S1R or Tarmac, by bike)" | "M-2 Full System 600 Supersport", 16 bikes | 14: GSX-R600 2006-24, CBR600RR 2007-26, R6 2006-22 (M-2, S1R to 2020), ZX-6R 2009-on (S1R), CBR650R (Tarmac), E-Clutch unverified | 2: ZX-6R 2003-04 and R6 2003-05 (only slip-ons found) | 0.129 / 0.131 / 0.133 s |
| LV-R6-SLIP, renamed "Slip-On 600 Supersport (LV-10, LV Corsa, LV One or GP, by bike)" | "LV-10 Slip-On 600 Supersport", 16 bikes | 12: ZX-6R 2009-on (LV-10), R6 2006-22 (LV Corsa), CBR600RR 2007-26 (LV One), GSX-R600 2006-10 (GP Style, GP Pro), GSX-R600 2011-24 unverified | 4: CBR650R and E-Clutch (LeoVince lists the LV-14 R full system and no slip-on; its LV Pro for the CB650R is a full system too, corrected in section 44), ZX-6R 2003-04, R6 2003-05 | 0.013 / 0.024 / 0.032 s |

The gain lost is what the row gave each removed bike on its stored config.
The CBR650R keeps Akrapovič's Racing Line and Two Brothers' Tarmac. A full
system gives it 0.29-0.35 s against 0.12-0.16 s on the 600s from the same
class factor; why was not examined here (a lead).

**Values.** No value changes. The four full systems stay in
`FULL_I4_SYSTEMS` (×1.066 with no remap) and the slip-on in
`LARGE_SLIP_ONS` (×1.007); every bike they keep makes 95 hp or more (the
classes start at 94 and 80 hp), so no class list changes. Three rows are
renamed because they stand for several product lines; Akrapovič's names
already say Racing or Evolution.

**Bikes left without a full system.** The 2003-05 R6, 2003-04 ZX-6R,
ZX-7R, 2005-06 GSX-R750 and RC30 keep only slip-ons: the generic 600-1000
cc slip-on rows (Akrapovič, Two Brothers, LeoVince, to be read in the next
part) and SuperTrapp's universal. The 2003-05 R6 keeps only SuperTrapp's.

Code:
- `seed_catalogs/maker_lines.py` (`MAKER_LINES`: per row the kind, the new
  name, the listing for each kept bike, the unverified bikes and why, the
  removed bikes and what was found, the pages), with a seed hook after the
  named fitment and `scripts/patch_2026_12_16_maker_lines.py`, last in
  `RESEED_CHAIN`; each row's rule gains `models`, and
  `specifications["maker_line"]` records the kind, the bikes not listed and
  the old name;
- `fit_checks.py` takes the rows' checked and unverified bikes from it;
  `tests/test_fit_checks.py` reads the fit checks of every evidence section;
- the July 6 catalog patch, which renamed the Two Brothers and LeoVince rows
  in 2026, skips them under their new names instead of warning.

Re-pinned: generic power rows ≥ 49 (the five rows now name their bikes).

No stock time moves; the baselines are bit-identical and accuracy matches
the committed baseline. The evidence is in `scripts/mod_evidence_2026_12.json`
under "maker_lines"; the guard is `tests/test_maker_lines.py`.

Still to do under the same ruling: the litre maker lines (Yoshimura, M4,
Two Brothers, Akrapovič, Arrow and LeoVince rows on 42 sport fours of
990-1050 cc, three slip-on rows on 87 bikes of 600-1000 cc, Yoshimura's
1200 Alpha), Daytona's 150 cc full system, the generic air filter rows and
the generic ECU and fuel device rows.

## 43. The litre maker lines: each fits the bikes its maker lists

Seven exhaust rows stand for a maker's line of bike-specific litre parts:
Yoshimura, M4, Two Brothers and Akrapovič full systems, and Arrow, Two
Brothers and LeoVince slip-ons. Each fitted every sport inline four of
990-1050 cc: 42 catalog bikes, from the 1989 FZR1000 to the Ninja H2R and
the 2026 GSX-R1000R. Under the ruling quoted in section 41, each row now
fits the bikes for which its maker, or a dealer selling the maker's part,
lists that kind of part, current or closeout. Every maker sells the kind for
a real share of the bikes, so no row is removed; the M4 and Two Brothers
full systems keep 7 and 6 bikes.

No bike was sampled: every bike was read for every row. The audit read the
makers' own sites and indexes (Two Brothers' instruction index lists its
discontinued products; Akrapovič's fitting and instruction sheets), the
whole M4 stock at Bayside Performance (188 items) and dealer listings. Fresh
readers were given only the maker, the kind and the bikes. The first set
ran out of searches part way, so a second set re-read every bike the first
had not searched and the audit would drop (the evidence lists which). They
found four things the audit had missed: Akrapovič's Racing and Evolution
systems for the 2007-08 GSX-R1000 and its Evolution system for the
2015-20 H2 and H2R, a 2015-on Yoshimura R-77 system for the S1000RR, and
LeoVince's SBK Factory Evo II slip-on for the 2007-08 R1. Two LeoVince fits
come from Cycle World builds already in `scripts/build_tests.json`: a 2006
ZX-10R on LeoVince Factory slip-ons (July 2007) and a 2011 ZX-10R on a
LeoVince GP Pro slip-on (May 2011). A bike goes when neither read found the
kind for it.

A kept bike is unverified (`fit_checks.py`) where the only listing ties the
part to the bike's years without naming the bike or its years exactly:

- M4: the ZX-10RR (M4 names the 2021-26 ZX-10R only) and the 2019-24
  S1000RR (a header kit and a slip-on, not one system);
- Akrapovič: the Z H2 SE and the M 1000 XR (slip-ons plus a header kit);
- Arrow, Two Brothers and LeoVince slip-ons: the 2026 GSX-R1000R (their
  ranges end at 2023 or 2025 on the same platform); Two Brothers also the
  ZX-10RR (its dB Pro names the ZX-10R, ABS and KRT);
- LeoVince: the 2005-06 GSX-R1000 (both reads saw an SBK page without years
  linking a 2005-06 item), the 2009-11 GSX-R1000 (a marketplace title only)
  and the Z H2 SE (the LV Pro names the Z H2).

A listing that names the model without years is not enough where the model
spans generations: Arrow's Race-Tech page for "the ZX-10R" and Two Brothers'
undated "CBR1000RR Full System" sheet (its dated one is 2008-11) are
recorded but do not keep the 2008-10 ZX-10R or the 2004-07 CBR1000RR.

| Row | Was | Keeps | Loses | Gain lost (min / median / max) |
|---|---|---|---|---|
| YO-R77-1K-SS, renamed "Full System 1000 Superbike (R-77, TRC, RS5, AT2 or Alpha, by bike)" | "R-77 1000cc Full Stainless" | 11: GSX-R1000 2007-08 (TRC), 2009-11 (R-77), 2017-23 and 2026 (AT2), R1 and R1M 2015-19 (Alpha), CBR1000RR 2004-07 (RS5), 2008-12 (R77) and SP 2017-19 (Alpha T), ZX-10R 2008-10 (TRC, R-77), S1000RR 2015-18 (R-77) | 31: older GSX-R1000s, R1s to 2014 and ZX-10Rs other than 2008-10 (bolt-ons, slip-ons or 3/4 systems without headers), CBR1000RR-R, the H2 family, the S1000RR from 2019, BMW's M bikes and HP4 Race, both Ninja 1000s (slip-ons), MV Agustas, FZR1000 | 0.018 / 0.060 / 0.103 s |
| M4-GP-1K-TI, renamed "Full System 1000 Superbike (titanium or stainless, by bike)" | "GP-M4 Full Titanium 1000cc" | 7: GSX-R1000 2007-08, 2009-11, 2017-23 and 2026, ZX-10R 2021-24; ZX-10RR and S1000RR 2019-24 unverified | 35: slip-ons, bolt-ons or half systems only for the rest (R1, CBR, ZX-10R to 2015), nothing for the others | 0.017 / 0.062 / 0.108 s |
| TBR-M2-1K-FS, renamed "Full System 1000 Superbike (M-2 or V.A.L.E., by bike)" | "M-2 Full System 1000cc" | 6: GSX-R1000 2007-08 and 2009-11, R1 2009-14, CBR1000RR 2008-12, ZX-10R 2008-10, S1000RR 2015-18 | 36: slip-ons only for the other GSX-R1000s, R1s, CBR1000RRs, ZX-10Rs and the Ninja 1000; nothing for the rest | 0.017 / 0.058 / 0.105 s |
| AK-1K-FS-TI, renamed "Full System 1000 Superbike (Racing or Evolution Line, by bike)" | "1000cc Full System Titanium" | 24: GSX-R1000 from 2007, R1 and R1M from 2009, CBR1000RR from 2008 and both RR-Rs, ZX-10R from 2008 and ZX-10RR, H2 and H2R, S1000RR from 2015, M1000RR both, Ninja 1000; Z H2 SE and M 1000 XR unverified | 18: GSX-R1000 2001-06, R1 2002-08 and 4C8, CBR1000RR 2004-07, ZX-10R 2004-07 (slip-ons or nothing), H2 SX and Ninja 1000SX (slip-ons), Tesi H2, HP4 Race, MV Agustas, FZR1000 | 0.040 / 0.054 / 0.081 s |
| AR-SLIP-1K-TI, renamed "Slip-On 1000 Superbike (Thunder, Race-Tech, Indy Race, Pro-Race or Pista, by bike)" | "Slip-On 1000cc Ti" | 25: GSX-R1000 2005-08 and 2017-23, R1 from 2004 and R1M, every CBR1000RR and RR-R, ZX-10R 2006-07, 2011-15 and from 2021 with the RR, S1000RR from 2015, M1000RR both, M 1000 XR, Ninja 1000SX; GSX-R1000R 2026 unverified | 17: GSX-R1000 2001-04 and 2009-11, R1 2002-03, ZX-10R 2004-05 and 2008-10, the H2 family, HP4 Race, Ninja 1000 (Arrow lists the Z1000), MV Agustas, FZR1000 | 0.004 / 0.011 / 0.017 s |
| TBR-M2-1K-SO, renamed "Slip-On 1000 Superbike (M-2, V.A.L.E., S1R or dB Pro, by bike)" | "M-2 1000cc Slip-On" | 25: every GSX-R1000 to 2023, every R1 and the R1M, CBR1000RR 2004-12 and SP 2017-19, every ZX-10R, S1000RR 2015-18, Ninja 1000; ZX-10RR and GSX-R1000R 2026 unverified | 17: CBR1000RR-R, the H2 family, S1000RR from 2019 and BMW's M bikes, HP4 Race, Ninja 1000SX, MV Agustas, FZR1000 | 0.004 / 0.010 / 0.017 s |
| LV-1K-SLIP, renamed "Slip-On 1000 Superbike (LV-10, LV Corsa, LV One, Factory, GP Pro or SBK, by bike)" | "LV-10 1000cc Slip-On" | 23: GSX-R1000 2017-23, R1 from 2007 and 4C8, R1M, CBR1000RR 2008-12, SP 2017-19 and RR-R 2020-23, ZX-10R 2006-07, 2011-15 and from 2021 with the RR, S1000RR from 2015, M1000RR both, both Ninja 1000s; GSX-R1000 2005-06 and 2009-11, GSX-R1000R 2026 and Z H2 SE unverified | 19: GSX-R1000 2001-04 and 2007-08, R1 2002-06, CBR1000RR 2004-07, RR-R 2024-25 (LeoVince lists 2020-23), ZX-10R 2004-05 and 2008-10, H2, H2R, H2 SX, Tesi H2, HP4 Race, M 1000 XR (LeoVince lists the S 1000 XR), MV Agustas, FZR1000 | 0.004 / 0.011 / 0.016 s |

The gain lost is what the row gave each removed bike on its stored config
(sim on main 2cdd934). The largest full-system losses are on the 140 hp
Ninja 1000s and the FZR1000 (about 0.1 s), whose class gain is the same
percentage as a superbike's.

**Values.** No value changes. The four full systems stay in
`LITRE_SUPERBIKE_FULL_SYSTEMS` (×1.034, measured with the maker's map) and
the slip-ons in `LARGE_SLIP_ONS` (×1.007). The class lists are by part
number and every kept bike was in the class before, so no class list
changes. The rows are renamed because each stands for several product
lines.

**Bikes left without a full system.** The FZR1000, Ninja H2 SX, Tesi H2,
Ninja 1000SX and the three MV Agustas (F4 1000 R, F4 RC, Superveloce Serie
Oro) had full systems only through these generic rows. They keep the
generic 600-1000 cc slip-on rows (Akrapovič, Two Brothers, LeoVince, to be
read next) and SuperTrapp's universal; the Ninja 1000SX also keeps the
Arrow and LeoVince rows. Every other litre bike keeps a full system, from
these rows or a bike-specific one (YSM-GSXR1K-RACE, YO-R1-R77,
AK-CBR1K-FULL, TRM-ZX10R-FULL, AR-S1KRR-PR, YO-RS400-BMW).

Code:
- `seed_catalogs/maker_lines_litre.py` (`LITRE_LINES`, the 42 bikes in
  `LITRE_BIKES`; each entry names its section), merged into `MAKER_LINES`
  in `maker_lines.py`, which now writes each row's own section into its
  marks; the seed hook and `scripts/patch_2026_12_16_maker_lines.py` apply
  both sections;
- `tests/test_maker_lines.py` covers both sections: each row settles every
  bike of its old window once, fits exactly its kept bikes, keeps its class,
  and the evidence holds the same lists; the magazine builds' fits are
  pinned;
- `reports/build_validation_2026_12.json` regenerated: only the Yoshimura
  row's new name moves, in one skip note.

Re-pinned: generic power rows ≥ 42 (the seven rows now name their bikes).

No stock time moves; the baselines are bit-identical. The evidence is in
`scripts/mod_evidence_2026_12.json` under "litre_maker_lines" (rows, fit
checks, the second reads, the bikes left without a full system).

Leads: the MV Agusta F4s and the H2 SX have real full systems from other
makers (no catalog row); the generic 600-1000 cc slip-on rows (AK-SLIP-TI-S,
TBR-M1-SS, LV-10-TI-S on 87 bikes) are next, then Yoshimura's 1200 Alpha,
Daytona's 150 cc full system, the generic air filter rows and the generic
ECU and fuel device rows.

## 44. The generic sport slip-ons: each fits the bikes its maker lists

Three exhaust rows stand for a maker's slip-ons: Akrapovič
(`AK-SLIP-TI-S`, "Slip-On Sport Titanium"), Two Brothers (`TBR-M1-SS`,
"M-1 Slip-On Stainless") and LeoVince (`LV-10-TI-S`, "LV-10 Slip-On
Titanium"). Each fitted every sport or naked inline four of 600-1050 cc: 87
catalog bikes, from the 1985 GSX-R750 and the RC30 to the 2026 CB1000
Hornet and QJ SRK 921. Under the ruling quoted in section 41, each row now
fits the bikes for which its maker, or a dealer selling the maker's part,
lists a slip-on, current or closeout. Akrapovič sells no "Slip-On Sport"
and Two Brothers has no "M-1" line, so all three are renamed for the kind.
Every maker sells slip-ons for a real share of the bikes, so no row is
removed.

No bike was sampled: every bike was read for every row (261 bike-maker
pairs). The audit read Akrapovič's 2024 distributor catalogue (Parts
Europe) and its fitting and instruction sheets, Two Brothers' instruction
index and product pages, LeoVince's product pages and dealer listings.
Seven fresh readers, given only the maker, the kind and the bikes, re-read
the 118 pairs the audit found nothing for. They found three listings the
audit had missed (Two Brothers' M2 for the 2003-04 ZX-6R, Akrapovič's
Slip-On Line for the Z800, Two Brothers' S1R for the 2011-on GSX-R750) and
an undated Akrapovič listing for the FZ6 Fazer S2. Finding the cited pages
again for this report turned up six more listings that name bikes exactly
(the evidence lists them).

A bike stays when a page names it with years that overlap the catalog row,
as in sections 42 and 43. Four fits are unverified:

- the GSX-R750 K5 row on all three: each maker lists its slip-on for the
  2006-07 GSX-R750 (K6), a different generation from the K5;
- Akrapovič on the 2026 GSX-R1000R (its slip-ons are listed for 2017-2025
  and for 2027) and the FZ6 Fazer (the listing names the FZ6 Fazer S2,
  without years);
- Two Brothers on the MT-10 SP (listed for the MT-10 2018-2025; the SP is
  not named).

**One row per maker and kind.** The litre rows of section 43 already stand
for Two Brothers' and LeoVince's slip-ons on 25 bikes each, and LeoVince's
600 cc row (section 42) for the 2019-on ZX-6R. These bikes leave the generic
rows (50 fits), so the catalog does not offer the same maker's slip-on twice
at two prices; the reason names the row that keeps them, and the guard test
checks that it does.

| Row | Was | Keeps | Loses | Gain lost (min / median / max) |
|---|---|---|---|---|
| AK-SLIP-TI-S, renamed "Slip-On Sport (Slip-On Line, GP or Megaphone, by bike)" | "Slip-On Sport Titanium", 87 bikes | 57: GSX-R1000 2005-11 and 2017-23, R1 from 2004 and R1M, MT-10 and SP, every CBR1000RR and RR-R, CB1000R, both CB1000 Hornets, ZX-6R from 2019, every ZX-10R and the RR, H2 and H2 SX, Z H2 and SE, Z750, Z800, Z900s, Z900RS, Z1000, both Ninja 1000s, S1000RR from 2015, M1000RR both, S1000R, M 1000 R, M 1000 XR, Katana, GSX-S750/950/1000, GSX-R750 2008-on, FZ1 Fazer; GSX-R1000R 2026, GSX-R750 K5 and FZ6 Fazer unverified | 30: the Honda 650 fours (Racing Line full systems only), GSX-R1000 2001-04, R1 2002-03, ZX-6R 2003-04, ZX-7R, ZX-9Rs, CBR900RR/929/954, 1985-87 GSX-R750, FZR1000, RC30, H2R, HP4 Race, the MV Agustas, Benelli, QJ, Tesi H2 | 0.003 / 0.027 / 0.069 s |
| TBR-M1-SS, renamed "Slip-On Sport (M-2, V.A.L.E., S1R, dB Pro, Hurricane or flange-on, by bike)" | "M-1 Slip-On Stainless", 87 bikes | 18: GSX-R750 2008-on, MT-10, FZ1 Fazer, FZ6 Fazer, CBR929RR and 954RR (flange-on), the 2003-04 and 2019-on ZX-6Rs, ZX-7R, ZX-9R 2000-03, Z750, Z800, Z900 2020-24, Z1000; MT-10 SP and GSX-R750 K5 unverified | 69: 25 litre bikes held by TBR-M2-1K-SO; none for BMW from 2019, the GSX-S and Katana, CBR1000RR-R, CB1000R 2018-on, the Hornets, the 650s (full systems), the H2 family, Ninja 1000SX, Z900RS, Z900 2025, the older and Italian bikes, QJ | 0.003 / 0.017 / 0.059 s |
| LV-10-TI-S, renamed "Slip-On Sport (LV-10, LV One, LV Pro, LV Corsa, Nero or GP Pro, by bike)" | "LV-10 Slip-On Titanium", 87 bikes | 22: GSX-R750 2008-10, GSX-S750/950/1000, Katana, MT-10 and SP, FZ1 Fazer, FZ6 Fazer, CB1000R, both Hornets, Z750, Z800, both Z900s, Z900RS, Z1000, Z H2, S1000R, M 1000 R; GSX-R750 K5 unverified | 65: 23 litre bikes held by LV-1K-SLIP and two ZX-6Rs by LV-R6-SLIP; the 650s (full systems), GSX-R1000 2001-08, R1 2002-06, CBR1000RR 2004-07, RR-R 2024-25, ZX-10R 2004-05 and 2008-10, the H2 family, M 1000 XR (LeoVince lists the S 1000 XR), GSX-R750 2011-on, the older and Italian bikes, Benelli, QJ | 0.003 / 0.019 / 0.072 s |

The gain lost is what the row gave each removed bike on its stored config
(sim on main 217cf09). The largest are on the 650 cc Hondas, the Benelli
TNT 600i and the QJ SRK 921 (0.057-0.072 s), where the rows' mass saving
and the same x1.007 are a bigger share of a slower bike; the smallest is
on the H2R (0.003 s). A bike held by another row of the same maker keeps
the same power gain through that row.

**Values.** No value changes. The three rows stay in `LARGE_SLIP_ONS`
(x1.007) and keep their mass deltas; every kept bike makes more than the
class floor (79.1 hp), so no class list changes.

**Correction to section 42.** LeoVince's LV Pro 14300E for the CB650R,
which section 42 called a slip-on, is a full system (the page's product
type and box contents); the reason the CBR650R left `LV-R6-SLIP` is
reworded. No fit changes.

**Bikes left with only a universal exhaust.** Fifteen bikes now have no
maker's exhaust row and keep only SuperTrapp's universal (`ST-SLIP-U`):
the CB650R and both CB650Fs, the 1992-99 CBR900RRs, the 1994-97 ZX-9R, the
FZR1000, the RC30, the MV Agusta F4 1000 R, F4 RC and Superveloce, the
Tesi H2, the Benelli TNT 600i and both QJ SRKs. Their makers' readers found
no slip-on from these three; the 650s have full systems from all three
makers (the 600 cc full-system rows fit the CBR650R only).

Code:
- `seed_catalogs/maker_lines_slipons.py` (`SLIPON_LINES`, the 87 bikes in
  `SLIPON_BIKES`), merged into `MAKER_LINES` in `maker_lines.py`; the seed
  hook and `scripts/patch_2026_12_16_maker_lines.py` apply it;
- `tests/test_maker_lines.py` covers section 44: each row settles all 87
  bikes once, fits exactly its kept bikes, keeps its class, the evidence
  holds the same lists, and a bike removed because another row stands for
  the same maker's slip-on is kept by that row.

Re-pinned: generic power rows ≥ 39 (the three rows now name their bikes).

No stock time moves; the baselines are bit-identical. The evidence is in
`scripts/mod_evidence_2026_12.json` under "slipon_maker_lines" (rows, fit
checks, the second reads, the citation pass, the bikes left with only a
universal exhaust).

Leads: the CB650R and CB650F have Akrapovič Racing Line, Two Brothers
Tarmac and LeoVince full systems that name them, but the 600 cc
full-system rows fit sport bikes only; the MV Agusta F4s and the older
fours have no maker row. Next: Yoshimura's 1200 Alpha, Daytona's 150 cc
full system, the generic air filter rows and the generic ECU and fuel
device rows.

## 45. Yoshimura's big-four full systems: each fits the bikes Yoshimura lists

Two exhaust rows stand for Yoshimura's full systems on the big inline
fours. `YO-1200-ALPHA` ("1200cc Alpha Full Ti") fitted every inline four of
1,150-1,350 cc: 12 catalog bikes, the four Hayabusa rows, the FJR1300,
Bandit 1250, B-King, K1300S, Norton V4SV, ZX-12R, VMAX 1200 and ZRX1200R.
`YO-HAYA-R77-TI` ("R-77 Hayabusa Full Titanium") fits the four Hayabusa
rows. Yoshimura does sell an Alpha T Works full system (the July 2026
scrape priced it from RevZilla at USD 839), but for litre superbikes, not
for any of these bikes. Under the ruling quoted in section 41, each row now
fits the bikes for which Yoshimura, or a dealer selling its part, lists a
full system, current or closeout, and both are renamed for the lines they
stand for.

No bike was sampled: both rows were read for every bike, from Yoshimura
R&D's and Yoshimura Japan's pages and dealer listings. A fresh reader,
given only the maker, the kind and the seven bikes the audit found nothing
for, found nothing either (17 searches, 13 fetches): slip-ons only for the
FJR1300, Bandit 1250, B-King and ZX-12R, and no Yoshimura exhaust at all
for the K1300S, V4SV or VMAX 1200. A trap for later reads: Yoshimura R&D's
product addresses say "exhaust-system" for slip-ons too (the 2008-20
Hayabusa R-77 and the FJR1300A pages are slip-ons); the title decides.

Yoshimura sells a full system for every Hayabusa generation: the RS-3 for
1999-2007, the R55 and the Tri-Oval titanium Cyclone for 2008 on, the R-77
dual, the AT2 and Yoshimura Japan's HEPTA FORCE for 2021 on. These are the
Hayabusa row's; as in section 44 (one row per real product per bike), the
Hayabusas leave the 1,150-1,350 cc row. That row keeps the ZRX1200R, for
which Yoshimura Japan lists two titanium Cyclone full systems (ZRX1200R to
2008, ZRX1200S, ZRX1200 DAEG). One fit is unverified: the Hayabusa row on
the 2024 25th Anniversary edition (the listings name the Hayabusa
2022-2024, not the edition).

| Row | Was | Keeps | Loses | Gain lost (min / median / max) |
|---|---|---|---|---|
| YO-HAYA-R77-TI, renamed "Full System Hayabusa (RS-3, R55, Tri-Oval Cyclone, R-77, AT2 or HEPTA FORCE, by generation)" | "R-77 Hayabusa Full Titanium", 4 bikes | 4: Hayabusa Gen1, 2008-2012, 2021-2024; 25th Anniversary unverified | none | none |
| YO-1200-ALPHA, renamed "Full System 1200 (Titanium Cyclone or R-77S Cyclone, by bike)" | "1200cc Alpha Full Ti", 12 bikes | 1: ZRX1200R | 11: the four Hayabusas (held by the Hayabusa row); FJR1300, Bandit 1250, B-King, ZX-12R (slip-ons only); K1300S, V4SV, VMAX 1200 (none) | 0.105 / 0.136 / 0.265 s |

The gain lost is what the row gave each removed bike on its stored config
(sim on main 712e5fa). The Hayabusas lose nothing: the Hayabusa row gives
them the same x1.066 and its mass saving (0.127-0.168 s). The seven other
bikes lose a full system they could not buy from Yoshimura; the largest is
the Bandit 1250 (0.265 s), the smallest the V4SV (0.105 s).

**Values.** No value changes. Both rows stay in `FULL_I4_SYSTEMS`
(x1.066) with their mass deltas, so no class list changes. The 1,150-1,350
cc row keeps its price, which is the Alpha T Works listing's, not that of
Yoshimura Japan's ZRX1200R Cyclone (its page could not be fetched).

**Bikes left without a full system.** The FJR1300, Bandit 1250, B-King,
K1300S, V4SV, ZX-12R and VMAX 1200 now keep only SuperTrapp's universal
(`ST-SLIP-U`). Other makers sell full systems for some of them (Akrapovič
for the K1300S, Hindle for the ZX-12R and VMAX, ASAHINA Racing for the
ZX-12R, r's gear for the VMAX); adding rows for them is a lead, not part of
this section.

Code:
- `seed_catalogs/maker_lines_big_fours.py` (`BIG_FOUR_LINES`, the 12 bikes
  in `BIG_FOUR_BIKES`), merged into `MAKER_LINES` in `maker_lines.py`; the
  seed hook and `scripts/patch_2026_12_16_maker_lines.py` apply it;
- `tests/test_maker_lines.py` covers section 45: the two rows settle the 12
  bikes, the Hayabusas stay on the Hayabusa row only, and the four
  Hayabusas removed from the 1,150-1,350 cc row are kept there (54 such
  fits now).

Re-pinned: generic power rows ≥ 38 (the 1,150-1,350 cc row now names its
bike).

No stock time moves; the baselines are bit-identical. The evidence is in
`scripts/mod_evidence_2026_12.json` under "big_four_maker_lines" (rows,
fit checks, the second read, the bikes left without a full system).

Leads: the Norton V4SV (id 329) and Yamaha VMAX 1200 (id 4611) are V4s
stored as inline fours, which is why the row fitted them; the Arrow
Hayabusa row (`AR-HAYA-PR-TI`) is the next bike-named row to read. Next:
Daytona's 150 cc full system, the generic air filter rows and the generic
ECU and fuel device rows.

## 46. Daytona's 150 cc exhaust: the row fits the Yamahas Daytona lists

`DAY-TPS-150` ("TPS Full System SE Asia 150", Daytona, retailer "Daytona
Thailand", x1.053 in `SMALL_EXHAUSTS`, -3 kg) fitted every four-stroke of
up to 165 cc on a 428 chain: 55 catalog bikes, from the Splendor Plus and
the Indian 125s to the SE Asian 150s and the European 125s. It gave each
of them 0.40-0.57 s, the largest gain of any generic row read so far, and
for 33 of them it was the only exhaust.

No Daytona exhaust is called "TPS". Daytona Indonesia's "TPS" is a
throttle position sensor, and no "Daytona Thailand" was found. Daytona
Indonesia (PT Daytona Azia, whose exhausts are made in Indonesia under
Daytona Japan's supervision) sells GP Taper exhausts. Its current
catalogue lists them for scooters only, but Yamaha Indonesia has sold
them as accessories: the GP Taper and GP Taper Slash for the All New R15
(2017), the GP Taper for the MT-15 (2019), part 90798-C0284 for the
XSR155 and 90798-C0283, a full exhaust system, for the WR155 (not in this
row's fit). A dealer lists GP Taper Exhaust System 4505 for the All New
R15 VVA, Daytona's own pages name a "GP Taper R15" and a GP Taper system
for the Jupiter MX King, and a 2014 launch article describes Daytona's
racing exhaust for the R15 and Vixion (it writes "GT Taper Competition").
Under the maker-line ruling quoted in section 41 the row stays, fitted to
the bikes these pages name, and is renamed "GP Taper Exhaust 150 (GP
Taper, Slash or Short, by bike)".

Every bike was read; none was sampled. A fresh reader, given only the
maker, the kind and the 55 bikes, found the same (19 searches, 15
fetches): the sensor, the R15, MX King, XSR155 and WR155 listings, and no
Daytona exhaust for any Honda, Suzuki, Indian or European bike. Two traps:
cheap Indonesian "Daytona" mufflers are a style name on multi-fit pipes,
and India's "Daytona exhaust" for the R15 is an Xtremeonlinestore
slip-on.

| Fit | Bikes |
|---|---|
| Listed (3) | YZF-R15 V2 (2011-2017), YZF-R15 V3 (2018-2021), MT-15 (Indonesia) (2019-2024) |
| Unverified (5) | MT-15 V1 and V2 (the listings name the Indonesian MT-15, not India's); XSR155 (part number, no years); Y15ZR (Malaysia) and Exciter 150 (Vietnam) (Daytona's MX King page, this bike's Indonesian name, could not be opened again and gives no years) |
| Removed (47) | 29 Indian-market bikes (Bajaj, Hero, Honda, Suzuki, TVS and Yamaha India, the FZ-X and R15 V1 among them), 7 European 125s and 6 SE Asian Hondas, with no Daytona exhaust found; the R15 V4 and R15M (the listings name the 2017 generation); the Y15ZR V2 and Exciter 155 (155 VVA generation); the Raider R150 Fi ("Daytona" Satria pipes are a style name) |

Removing the 47 fits takes 0.409-0.571 s (median 0.452 s) off what each
bike's mods could reach; the largest is the Splendor Plus, the smallest
the Exciter 155. The 8 kept bikes keep 0.396-0.438 s (sim on main
712e5fa).

**Values.** No value changes. Whether the R15 and MT-15 GP Taper includes
the header is not established (the shop titles say muffler); the class
does not depend on it, because every fitted bike is under 50.4 hp and so
in `SMALL_EXHAUSTS` (x1.053) either way. The row keeps its price and mass,
neither of which is Daytona's: Yamaha Indonesia sold the GP Taper at Rp
1.46-1.65 million (2017-2019), not INR 14,500.

**Bikes left without an exhaust.** 32 bikes had no other exhaust row: the
FZ-X, FZ-S FI V3, YZF-R15 V1, YZF-R125, MT-125, XSR125, Y15ZR V2, the
Hondas (RS150R, Winner X, Supra GTR 150, Sonic 150R, CB150R, CBR150R,
Shine 125, SP 125, CB125R), Bajaj's Pulsar 150, P150, N150, N125, NS125,
125 Neon and Freedom 125, Hero's Splendor Plus, Glamour 125, Passion XPro 110 and
Xtreme 125R, TVS's Raider 125, Suzuki's GSX-S125, GSX-R125 and Raider
R150 Fi and the Husqvarna Svartpilen 125. They are
listed in `NO_EXHAUST_BIKES` and in the catalog tests' known exhaust
gaps. The Splendor Plus, GSX-S125 and Svartpilen 125 drop to 17 parts and
join the low-part-count list. Real exhausts exist for several of them
(Akrapovič, Arrow and Mivv for the Yamaha 125s, Yoshimura's R-77S for the
GSX-R125 and GSX-S125, a Tanio system for the CB125R, Yoshimura Japan for
the YZF-R15, Akrapovič for the 2011-16 CBR150R); adding rows for them is
the next section.

Code:
- `seed_catalogs/maker_lines_daytona.py` (`DAYTONA_LINES`, the 55 bikes in
  `DAYTONA_BIKES`, the 32 in `NO_EXHAUST_BIKES`), merged into
  `MAKER_LINES` in `maker_lines.py`; the seed hook and
  `scripts/patch_2026_12_16_maker_lines.py` apply it (DB part 241 only);
- `tests/test_maker_lines.py` covers section 46: the row settles the 55
  bikes, keeps "GP Taper" in its name and loses "TPS", and the bikes left
  with no exhaust are exactly `NO_EXHAUST_BIKES`;
- `tests/test_stroke_fitment.py`: a four-stroke-only row narrowed to named
  bikes keeps its stroke rule as a guard that drops nothing.

Re-pinned: generic power rows ≥ 37 (the row now names its bikes).

No stock time moves; the baselines are bit-identical and accuracy matches
its baseline. The evidence is in `scripts/mod_evidence_2026_12.json` under
"daytona_maker_lines" (the row, fit checks, the second read, the bikes
left without an exhaust, leads).

Next: real exhaust rows for the bikes left without one, then the Arrow
Hayabusa row, the generic air filter rows and the generic ECU rows.

## 47. Parts whose fit used engine layout as a stand-in for a kind of bike

The engine-layout audit (top-end lane, `reports/engine_layouts_2026_12.md`)
found 13 catalog bikes stored with the wrong layout: the Honda RC30, a V4,
and the Suzuki RG500 Gamma, a square four, as inline fours; the Suzuki
RGV250, Honda NSR250R SP and Aprilia RS250, 90° two-stroke V-twins, and
eight BMW boxers as parallel twins. Parts fitment is the only thing that
reads the layout, and many family rules use it as a stand-in for a kind of
bike ("I4" for a sport bike, "I1"/"I2" for a small one, "I2"/"V2" for an
adventure bike). Correcting the 13 layouts would drop 50 fits and add one,
so the audit held them for this section.

Each moved fit was read against the maker's or a dealer's listing for the
bike. A blind second reader, given only the maker, the kind of part and the
bike for the 20 pairs the first read found nothing for, found two more
(Race Tech's 1991-95 RGV250 fork kits and a Shorai LFX battery listed for the
RS250 2000-04) and a Bitubo fork spring kit for the RC30; the other 17 stayed
unfound (22 searches, 12 fetches).

| Bike | Kept (listed / unverified) | Dropped when the layout is corrected |
|---|---|---|
| RC30 (V4) | EBC CK clutch plates (listed); Vesrah pads (JL listed, RJL not named), K-Tech shock (35DDS Pro listed, not the DDS Razor), K-Tech RDS (cartridges listed, not springs), Bitubo (spring kit listed, not the XXF31): unverified | the five inline-four engine parts (STM slipper clutch, DNA Stage 2 intake, Healtech, Dynojet and RapidBike quickshifters); Andreani, YSS and Hyperpro (VFR750F only); Antigravity ATX-12 (the RC30 takes its ATZ10) |
| RG500 (square four) | EBC HH pads (FA103HH listed); its own Jollymoto chambers; Brembo RCS master cylinder and Woodcraft clip-ons (universal, installable: Woodcraft sells the RG500's 38 mm size): unverified | Vesrah, K-Tech (2), Hyperpro, Rizoma mirror plates, Shorai LFX14A5 and Antigravity ATX-12 (it takes a 5 Ah battery), ZEX 400-600 cc four-cylinder nitrous |
| RGV250, NSR250R SP, RS250 (V2) | Race Tech fork kits on all three (listed); HEL lines on the RGV250 (VJ21 listed) and RS250 (no years) and the Shorai on the RS250 (model not named): unverified | HEL on the NSR250R; Shorai LFX09A2 on the NSR250R and RGV250; Antigravity small-case on all three; NOS commuter nitrous on the NSR250R |
| R1200GS, R 1250 GS, R 1250 RT, R 1300 GS (boxers) | Wilbers rear shocks (R 1250 GS, R 1250 RT, R 1300 GS listed; R1200GS unverified, only the Adventure LC named); Moto-Master Flame discs (R 1250 GS, R 1300 GS listed; R1200GS and R 1250 RT unverified); their own Akrapovič and Remus slip-ons | none |

Kept fits (22) are named in the rule's new `also_models` key
(`parts/compatibility.py`): a bike named there fits whatever the rest of the
rule says, so these fits no longer depend on the stored layout. Four rows
named for one bike (Akrapovič S-B12SO23-HAAT and Remus R 1250 GS slip-ons,
Remus R 1200 GS slip-on, Jollymoto RG500 chambers) stop naming a layout:
their maker, size, category and model already pin the bike. Zeeltronic's
RS 125 ignition controller is narrowed to the RS 125, so the RS250 does not
gain it as a V-twin. The other four BMW boxers (R nineT, R 1300 R, R 18,
R 12 nineT) move nothing.

No fit changes while the layouts stand as stored (37,783 fits before and
after on the shipped catalog). With the documents' layouts applied, exactly
the 24 dropped fits go and nothing is gained; the guard test checks both, so
the engine-layout audit can apply the held layouts.

**Values.** No value changes. The dropped fits include power parts (the ZEX
and NOS nitrous kits, the DNA intake kit) and lithium batteries; they go only
when the layouts are corrected.

Code:
- `motoquant/parts/compatibility.py`: `FitmentMatch.also_models`;
- `seed_catalogs/layout_proxies.py` (`CORRECTED_LAYOUTS`, `KEPT`, `DROPPED`,
  `RULE_FIXES`); the seed hook after the maker lines and
  `scripts/patch_2026_12_16_layout_proxies.py`, last in `RESEED_CHAIN`;
- `tests/test_layout_proxies.py`.

DB: 18 parts rows change (rules and the `layout_proxy` mark); nothing else.
No stock time moves; the baselines are bit-identical and accuracy matches
its baseline. The evidence is in `scripts/mod_evidence_2026_12.json` under
"layout_proxies".

Lead: the chassis rows here (K-Tech, Bitubo, Andreani, YSS, Hyperpro,
Vesrah, EBC, HEL, Race Tech, Shorai, Antigravity, Woodcraft, Rizoma,
Moto-Master, Wilbers) are generic rows whose whole fit is still a stand-in
window; only the 13 bikes above were read. They carry no power and change no
time, so they rank below the power rows.

## 48. Real exhausts for the small singles Daytona's row left without one

Section 46 narrowed Daytona's "TPS Full System SE Asia 150", a product
Daytona does not sell, to the Indonesian Yamahas its GP Taper exhausts are
listed for, and 32 small four-strokes were left with no exhaust row
(`maker_lines_daytona.NO_EXHAUST_BIKES`, a documented gap in
`tests/test_catalog_integration.py`). This section gives each of them the
exhaust its maker or a dealer lists for it by name, one row per real
product. Batch 48a covers the seven European 125s; the SE Asian 150s and the
Indian commuters follow.

| Bike(s) | Product | Price read | Mass change | Quarter-mile gain |
|---|---|---|---|---|
| YZF-R125 2019-24, MT-125 | Mivv GP Pro black stainless full system Y.067.LXBP | EUR 462.18 incl. VAT (WRS) | -2.80 kg (Mivv: stock 5.10, Mivv 2.30 kg) | 0.458 s, 0.446 s |
| XSR125 | Mivv GP carbon full system Y.075.L2SC | EUR 551.00 before VAT (Mivv) | none printed | 0.387 s |
| GSX-R125, GSX-S125 | Mivv GP Pro black stainless full system S.055.LXBP | EUR 401.54 incl. VAT (WRS) | -1.60 kg (Mivv: stock 4.70, Mivv 3.10 kg) | 0.412 s, 0.423 s |
| CB125R | Mivv GP Pro carbon full system H.077.L2P | EUR 451.20 incl. VAT (WRS) | -1.00 kg (Mivv: stock 4.00, Mivv 3.00 kg) | 0.392 s |
| Svartpilen 125 (2024-) | GPR M3 Inox slip-on HU.59.M3.INOX | USD 445.00 (GPR Exhausts Direct) | none (GPR prints the part's 1.5 kg only) | 0.381 s |

How the fits were read. Mivv's own pages name the YZF-R125 2019-2024, the
XSR 125 2022-2024, the GSX-S 125 and the CB 125 R 2021-2024. WRS, an Italian
dealer, lists the same Y.067.LXBP for the MT-125 2020-2024 and the same
S.055.LXBP (same EAN) for the GSX-R 125 2017-2020, so those two fits rest on
the dealer's listing. Every catalog row overlaps the listed years (the
section 44 overlap rule). The CB125R row's 14.7 hp is the 2021 engine, the
one H.077.L2P is listed for. The Svartpilen 125 row is the 2024 bike: Mivv's
X-M1 HU.005.LC4B is listed for the 2021-2023 Svartpilen 125 only, so it was
not used. A fresh reader given only the ten urls read the same codes, bikes,
years, prices and weights.

Kind. Mivv calls each of its systems both a "full system" (its line field)
and a slip-on (its description). Each needs Mivv's separate catalyst for road
approval, so it replaces the header: full system here. The class does not
depend on it: every bike makes about 15 hp, so each row carries the
small-bike exhaust class (x1.053, section 7), as every exhaust on a bike up
to 50.4 hp does.

Price. Mivv's own pages print prices before VAT, three of them without a
currency symbol, so the price is the dealer's (EUR incl. VAT) wherever WRS
lists the code; the XSR125's is Mivv's list price, which prints the euro.

**Values.** The power gain is the class median, not Mivv's bench figures:
+0.50 hp on the YZF-R125 (+4.0 %), +1.90 hp on the GSX-S 125 (+16.2 %) and
+1.80 hp on the CB 125 R (+15.0 %). Two of the three are above the largest
independent back-to-back test in the class (+11.4 %); they are kept in the
evidence as a lead. A mass change is written only where Mivv prints one.

Not used: LeoVince LV One Evo 14365EK for the MT-125 (price printed without a
currency; it prints -1.78 kg), LeoVince LV-10 15246 for the CB125R
(discontinued, not road-approved).

Code:
- `seed_catalogs/small_single_exhausts.py` (`SMALL_SINGLE_EXHAUSTS`,
  `COVERED_BIKES`); the seed hook after the small-twin slip-ons and
  `scripts/patch_2026_12_16_small_single_exhausts.py`, last in
  `RESEED_CHAIN`;
- the five part numbers join `exhaust_class.SMALL_EXHAUSTS`;
- the covered bikes leave `KNOWN_EXHAUST_GAPS`, and the GSX-S125 and
  Svartpilen 125 (back at 18 parts) leave `KNOWN_LOW_PART_COUNT`;
- `tests/test_small_single_exhausts.py`.

DB: five parts rows added (ids 603-607); nothing else. Fits 37,759 to 37,766
(on main after the engine layouts were stored, PR 318): the seven bikes gain
one exhaust each and no other fit moves. No stock time
moves; the baselines are bit-identical and accuracy matches its baseline.
The evidence is in `scripts/mod_evidence_2026_12.json` under
"small_single_exhausts".

Left (25 bikes): the SE Asian 150s (CBR150R, CB150R StreetFire, Sonic 150R,
Supra GTR 150, RS150R, Winner X, Y15ZR V2, YZF-R15 V1, Raider R150 Fi), the
FZ-X and FZ-S FI V3, and the Indian commuters (Pulsar 150, P150, N150, N125,
NS125, 125 Neon, Shine 125, SP 125, Splendor Plus, Glamour 125, Passion XPro
110, Xtreme 125R, Raider 125, Freedom 125).

## 49. Removed: Red Baron's shorty slip-on, a maker that does not exist

Red Baron's "Shorty Slip-On Indian 150-250" (Rs 8,500 from "Red Baron
India") fitted every four-stroke of 150-250 cc from Bajaj, TVS, Yamaha,
Honda, Hero, KTM and Husqvarna: 61 bikes, from the Pulsar N160 to the KTM
250 Adventure. It carried the small-bike exhaust class (x1.053) and an
unsourced -1.8 kg, worth 0.293 to 0.428 s (median 0.384 s) on its bikes, one
of the largest gains of any generic row. The July 2026 scrape had already
found no such product ("likely catalog fabrication").

The audit searched for a Red Baron exhaust, muffler or silencer for the
Pulsar, Apache, Duke 200 and the other bikes, and for a Red Baron accessories
brand in India: nothing. A fresh reader given only the maker, the product and
the bikes ran eight more searches in English and Hindi, across marketplaces
and the xBhp and Team-BHP forums: no maker, brand or seller called Red Baron
sells any motorcycle exhaust. The nearest names are Baron Custom Accessories
(US cruiser parts), Red Rooster Performance and Barrel Exhaust, none of which
sells this product. Following the phantom rule (sections 27 to 29), the row
is removed (`phantom_parts.py`) and its seed entry is a tombstone.

Three bikes had no other exhaust row. Each gets the slip-on its maker lists
for it, read twice:

| Bike | Product | Price read | Mass change | Quarter-mile gain |
|---|---|---|---|---|
| YZF-R25 (Indonesia) 2014-18 | LeoVince LV Pro slip-on 14124E | USD 522.45 (549.95 less 5 %, out of stock) | none (only the part's 4.19 lb printed) | 0.289 s |
| MT-25 | LeoVince LV-10 slip-on 15212U | USD 302.05 (317.95 less 5 %) | -1.51 kg ("-3.33 lb vs the OEM") | 0.317 s |
| Aerox 155 | Red Rooster Performance Luna (matte) | Rs 13,500, in stock | none printed | 0.355 s |

LeoVince's US pages list each code for that bike only (YZF-R25 2014-2018,
MT-25 2015-2018). Red Rooster lists Luna as its only Aerox 155 exhaust,
"designed exclusively for the Yamaha Aerox", a bolt-on onto the stock
setup; the page says neither slip-on nor full system, so slip-on is the
audit's reading. India's Aerox 155 is the SE Asian scooter. Each row
carries the small-bike class; Red Rooster's "up to 10 %" claim is not used.

The other 58 bikes keep FMF's small-band universal slip-on, and those that
have them their bike-specific rows (Kustom Hub NS200, the Daytona GP Taper
Yamahas, Red Rooster's R15 V4 row, Austin's CBR250RR, Daytona Sports'
Xtreme 160R). No bike is left without an exhaust row.

Code:
- `seed_catalogs/phantom_parts.py` (`REMOVED_PARTS`); the tombstone in
  `seed.py`; the row leaves `SMALL_EXHAUSTS` and `FOUR_STROKE_ONLY`
  (`tests/test_stroke_fitment.py` and `tests/test_exhaust_class.py` now use
  FMF's small-band row as their example);
- the three rows in `seed_catalogs/small_single_exhausts.py` (section 49) and
  `SMALL_EXHAUSTS`; `scripts/patch_2026_12_16_red_baron_phantom.py`, last in
  `RESEED_CHAIN`;
- `tests/test_small_single_exhausts.py`.

DB: part 238 removed, parts 608-610 added; nothing else. Fits 37,766 to
37,708 (61 lost, 3 gained). No stock time moves; the baselines are
bit-identical and accuracy matches its baseline. The evidence is in
`scripts/mod_evidence_2026_12.json` under "phantom_parts" and
"small_single_exhausts".

Lead: Red Rooster's current catalogue lists no exhaust for any R15 (its
Yamaha entry is the Aerox 155), so its "R15 V4" slip-on row (4 bikes) is the
next to check, with the other Indian rows that fit by a size window (Kustom
Hub NS200, TFC Apache RR 310, Daytona Sports Xtreme 160R, Zard and HP Corse
Royal Enfield 350s).

## 50. Removed: five Indian small-bike exhausts no maker sells

Section 49's lead. The Indian retailer catalog (`indian_retailer_depth.py`)
holds five exhausts for small Indian bikes, each fitted by a size window and
each carrying the small-bike exhaust class (x1.053) and an unsourced mass
change. The July 2026 scrape found none of them (four "sku_exists low", Red
Rooster's "medium" because the brand is real).

| Row | Claimed | Bikes | Gain on each |
|---|---|---|---|
| RRP-EX-R15V4-SLP | Red Rooster Performance slip-on, R15 V4, Rs 17,500, -2.4 kg | R15 V3, R15 V4, R15M, Exciter 155 | 0.395-0.407 s |
| KH-EX-NS200-FULL | KustomHub full system, Pulsar NS200, Rs 22,500, -3.1 kg | Pulsar NS200 x3, RS 200 | 0.380-0.446 s |
| TFC-APACHE310-FULL | TFC full system, Apache RR 310, Rs 24,500, -2.5 kg | Apache RR 310 | 0.383 s |
| DYS-XTREME160-FULL | "Daytona Sports" full system, Xtreme 160R, Rs 9,500, -1.9 kg | Xtreme 160R | 0.421 s |
| TSL-CB300R-SLP | Trishul slip-on, CB300R, Rs 16,500, -2.1 kg | CB 300R | 0.296 s |

The audit read Red Rooster's full catalogue (230 items): its Models filter
lists no R15, R15M, MT-15 or Exciter, and its one Yamaha product is the
Aerox 155 "Luna" that section 49 added. Two searches each for a KustomHub,
TFC, Daytona Sports or Trishul exhaust found no maker of those names, and
their retailer sites did not answer (trishul.in is a construction machinery
dealer). A fresh reader given only the maker, product and bike ran 34
searches across the five and found the same. Red Rooster sells nothing for
the R15, and none of the other four makers sells an exhaust. Following the
phantom rule (sections 27 to 29), the five rows are removed
(`phantom_parts.py`), and their seed entries become tombstones.

Every bike they fitted keeps FMF's small-band universal slip-on, and the
Apache RR 310 also keeps SuperTrapp's, so no bike is left without an exhaust
row. The KustomHub row's fit came from section 19, which read it off Barrel
Exhaust's "Rogue" page at LRL Motors. That evidence row stays in the
"named_fitment" record, marked "removed".

Real products found along the way, left as leads (none fills a gap):
- Pulsar NS / RS 200: Barrel Exhaust "Rogue" PR-00104, Rs 18,999 at LRL
  Motors (bend pipe and a sub-header with a built-in resonator, 2.8 kg; the
  page never says full system).
- CB300R: Two Brothers slip-on 005-51804-HU, $439.98, 2019-22, "11 lbs.
  lighter than stock" (one read); Akrapovič P674059, $658.92, out of stock.
- 2023 YZF-R15: Yoshimura Japan GP-Magnum full system 110A-36A-5U80B, no
  price printed.
- Apache RR 310: Akrapovič Racing Line full system, Rs 55,000 (a 2018 news
  report; current sale not confirmed).
- Xtreme 160R: no real maker's exhaust found.

Two blog pages (`pulsar-ns200-vs-apache-rtr-200`,
`honda-hornet-2-0-vs-pulsar-ns200`) still name KustomHub as an NS200 parts
source. That is site copy, so it is left as a lead.

Code:
- `seed_catalogs/phantom_parts.py` (`REMOVED_PARTS`), with tombstones in
  `indian_retailer_depth.py`;
- the rows leave `SMALL_EXHAUSTS` and `named_fitment.NAMED_FITMENT`;
- `tests/test_value_sources.py` uses FMF's small-band row where it used the
  Xtreme 160R row;
- `scripts/patch_2026_12_16_indian_phantom_exhausts.py`, last in
  `RESEED_CHAIN`;
- `tests/test_indian_phantom_exhausts.py`.

DB: parts 466, 467, 480, 481 and 482 are removed with their prices, and
nothing else changes. Fits fall from 37,708 to 37,697 (11 lost, none gained).
The catalog drops from 515 to 510 parts, the SMALL class from 30 rows to 25,
and the value_sources count from 482 to 477 writing rows (282 to 277
marked). No stock time moves: the baselines are bit-identical, and accuracy
matches its baseline. The evidence is in `scripts/mod_evidence_2026_12.json`
under "phantom_parts".

Lead: the Royal Enfield 350 rows (Zard conical, HP Corse Hydroform, 7 bikes
each), the RE 650 rows (Arrow, S&S) and Akrapovič's KTM 390 slip-on fit by a
size window. Their makers are real, so the next check is each maker's own
list.

## 51. Five removed rows restored as unverified

Sections 49 and 50 removed six exhaust rows because two searches, the second
of them blind, found no such product. The coordinator then asked for each
removal to be re-checked: did the search actually read a source that would
show the product, or did it only fail to find one? Small Indian exhaust
makers often sell only through their own site, marketplaces (Flipkart,
Amazon.in, IndiaMART) and Instagram. A web search that finds nothing there
does not show that no such seller exists. The rule from this section on
(coordinator's call, reversible): a row is removed only where a source that
would show the product could be read and does not show it. Where no such
source could be read, the row stays and is marked unverified.

| Row | What was read | What could not be read | Outcome |
|---|---|---|---|
| Red Rooster "R15 V4" slip-on | Red Rooster's full catalogue (230 items, no R15, R15M, MT-15 or Exciter in its Models filter); its Yamaha page (the Aerox 155 Luna only); three dealers' Red Rooster lists (Bandidos Pitstop 67 items, Motodrift 14, LRL Motors 12), none with an R15 exhaust | n/a | stays removed |
| Red Baron shorty slip-on (61 bikes) | web, forum and IndiaMART directory results, none naming Red Baron | Flipkart, Amazon.in and IndiaMART product pages (automated reads refused); the row gives no web address | restored, unverified |
| KustomHub Pulsar NS200 system | web, Instagram, Facebook, JustDial and YouTube results, none naming KustomHub | customhub.in (the row's site) did not answer | restored, unverified |
| TFC Apache RR 310 system | the same channels; RR 310 results name only Akrapovič and SC-Project | tfcexhausts.in did not answer | restored, unverified |
| "Daytona Sports" Xtreme 160R system | the same channels; "Daytona" results are R15 style silencers and car exhausts | daytonasports.in did not answer | restored, unverified |
| Trishul CB300R slip-on | trishul.in is a construction machinery dealer; IndiaMART results name Trishul Engineers, Pune, a maker of industrial silencers | Trishul Engineers' IndiaMART pages (automated reads refused) | restored, unverified |

The one Red Rooster R15 product found anywhere is a 2013 article
(bikeadvice.in) on a turbo kit for the R15 V1 / V2 that would include a
custom exhaust. The row fitted the R15 V3 and later, so that does not change
the outcome.

The five rows come back with their old ids, fit, class gain (x1.053) and
unsourced mass changes, exactly as they stood before removal. Each now
carries `specifications["product_check"]`: status "unverified", the audit
section, what was searched and what could not be read
(`seed_catalogs/unverified_parts.py`). The section 49 slip-ons for the
YZF-R25, MT-25 and Aerox 155 stay, since they are real products for those
bikes. Their "added" note now says the Red Baron row was not found, rather
than that it does not exist.

Code:
- `seed_catalogs/unverified_parts.py` (`UNVERIFIED_PARTS`, `ROWS`,
  `apply_unverified_parts`), with a seed hook before the unsourced marks;
- the seed entries come back in `seed.py` and `indian_retailer_depth.py`;
- the rows return to `SMALL_EXHAUSTS`, Red Baron to `FOUR_STROKE_ONLY`, and
  KustomHub to `NAMED_FITMENT`;
- `phantom_parts.py` keeps only Red Rooster's row from sections 49-50, and
  its docstring states the rule;
- `scripts/patch_2026_12_16_unverified_parts.py`, last in `RESEED_CHAIN`;
- `tests/test_unverified_parts.py`; `tests/test_indian_phantom_exhausts.py`
  now holds only the Red Rooster row.

DB: parts 238, 467, 480, 481 and 482 are back with the same values plus the
mark. Parts 608-610 change only their "added" note. Fits go from 37,697 to
37,765 (68 gained: 61 Red Baron, 7 for the four Indian rows), and parts from
510 to 515. Test counts return to their section 49 values: the SMALL class
has 30 rows, 41 rows carry a mass change, 482 rows write values and 282 of
them are marked. No stock time moves: the baselines are bit-identical and
accuracy matches its baseline. The evidence is in
`scripts/mod_evidence_2026_12.json`: "unverified_parts" holds the five rows
with their section 49-50 records and the section 51 re-check, and
"phantom_parts" keeps Red Rooster's row with its re-check.

Lead: the same question applies to the earlier removals of small makers whose
sellers' channels may not have been read (for example LCE Racing, section
29; Toce, section 29; the two-stroke rows of section 33). Removals of large
makers with readable catalogues (Akrapovič, SC-Project, Yoshimura, FMF)
stand.

## 52. Removals of sections 29 and 33 re-checked for a readable source

Section 51's rule (coordinator's call, reversible) is applied here to the
earlier removals of small makers. A row stays removed only where a source
that would show the product could be read and does not show it. Where no such
source could be read, the row comes back marked unverified. Where the maker
or the product turns out to exist, the row comes back under the real
product's name. The 26 rows are the ten adventure and cruiser exhausts of
section 29 and the sixteen two-stroke parts of sections 33 and 34. The audit
read each one again, and a blind reader given only the maker, the product and
the bike read them in a separate run. The evidence file gives each row's
re-check ("recheck").

Out of scope: rows removed on other grounds (Keihin's PWK 38 and Mikuni's
VM34 under the universal-part rule, Tyga's NS400R silencer, which is not a
chamber), and SC-Project's sport rows of sections 29 and 31, which were
settled on SC-Project's own shop.

| Row | What was read | What could not be read | Outcome |
|---|---|---|---|
| SC-Project V-Strom 650, Versys 1000 and F 850 GS systems | SC-Project's own shop pages for each bike | n/a | stay removed |
| "LCE Racing" VMAX 1700 drag exhaust | eBay's VMAX 1700 (2017) exhaust category, 483 listings, whose brand filter names VooDoo, Yamaha, Delkevic, Rider, Vertex, Hindle and ThunderMax; RevZilla and Cycle Gear (Hindle, Akrapovič) | no maker or address exists to read | stays removed |
| Two Brothers VMAX 1700 full system | Two Brothers' instruction-sheet list: one "Yamaha V-Max Full System", year "All" (header 005-2401N, right-side canister) | Two Brothers' Yamaha product collections returned empty pages | restored, unverified |
| Agency Power Rocket 3 system | agencypower.com: car and UTV exhausts only | n/a | stays removed |
| Toce Rocket 3 slip-on | Toce's Triumph page: no Rocket 3 | n/a | stays removed |
| FMF Benelli 502C slip-on | fmfracing.com: off-road fitments only | n/a | stays removed |
| Vance & Hines FTR 1200 system | V&H's Indian exhaust category: Scout slip-ons only; its site search for "FTR" finds no products | n/a | stays removed |
| Cobra Scout slip-on | Cobra USA's Scout pages: bars, racks and backrests, no exhaust | n/a | stays removed |
| Nova RGV250 power-valve controller | Nova Racing's site and its Bennetts profile: gearboxes and clutches | n/a | stays removed |
| Millennium KTM 300 head | millennium-technologies.com: its two-stroke work is cylinder porting | n/a | stays removed |
| Wiseco RD350 head | wiseco.com: RD350 pistons and a gasket, no head | n/a | stays removed |
| Athena CR500 head | RevZilla's 2001 CR500R parts (2,051 products): no head; Athena sells CR500R gaskets | n/a | stays removed |
| TM Racing RGV250 head | TM Racing's site: parts for its own bikes and karts | n/a | stays removed |
| Rex's CR500 ignition | rexs-speedshop.com search for "CR500": no products | n/a | stays removed |
| Vape RX CDI | vape.eu's Yamaha catalogue, all 47 products: RS100/125 is followed by SR500, no RX | n/a | stays removed |
| Dynojet RD400, RGV250 and RS125 jet kits | dynojet.com's Yamaha list (the RZ350, no RD), Suzuki list (240 models, no RG or RGV) and Aprilia list (41 models, no RS125) | n/a | stay removed |
| Jolly Moto Yezdi 250 chambers | jl-exhausts.com, the maker's own site (section 34): no Jawa, Yezdi or CZ exhaust | n/a | stays removed |
| Moto Tassinari VForce 3 cage, RGV250 / NSR250 | Moto Tassinari's VForce3 list: part numbers only (Honda 11, Suzuki 7) | its per-make filters and search (automated reads refused); dealer fitment tables (loaded by script) | restored, unverified |
| Barikit RX100 / RX135 reeds | web results: Barikit reeds for scooter engines and the YFZ350 Banshee | barikit.com (automated reads refused) | restored, unverified |
| RD Stuff RX jet kit | web results: no seller of that name | the row names no web address; marketplaces and social pages | restored, unverified |
| "HPI Racing" stator + CDI, RS125 / RS250 | HPI's webshop (Horse Power Ignition, Belgium), RS 125 page: 068K057 ignition kit, EUR 188; its RS 250 page lists only the RR825 regulator | n/a | restored as HPI's 068K057, RS 125 only |
| Zeeltronic RC-Valve controller, NSR250R MC21 | Zeeltronic's PDCI-NS1V page: supported bikes Honda RS250 and NSR250, with an MC21 wiring diagram | n/a | restored as the PDCI-NS1V |

**Two rows name a real product.** Section 33's readers searched for "HPI
Racing" and found HPI's scooter, KTM and CR500 ignitions. The maker is HPI
(Horse Power Ignition) in Belgium. Its webshop lists for the RS 125
(1996-2005) the 068K057 kit (inner rotor, stator and an analogue CDI) at
EUR 188, beside a 210K057 ignition-and-lighting kit (EUR 195), a CD8101D
digital CDI (EUR 185) and a G811 generator (EUR 95). Its RS 250 page lists
only a regulator. The row comes back as "068K057 Inner-Rotor Ignition Kit
(rotor, stator, CDI) Aprilia RS 125", brand HPI, at EUR 188 landed
(Rs 28,841). It now fits the RS 125 only, where it used to fit the RS 250
too. The CDI is analogue, so the "programmable" spec is gone. The x1.025
power factor stays, marked unsourced: HPI prints no gain.

Section 33 found a Zeeltronic PDCI-NS1V manual but read the NSR250 MC21 as
not covered. The PDCI-NS1V product page names the NSR250 and carries a wiring
diagram for the MC21. It is a programmable ignition with power-valve control,
not a stand-alone RC-Valve controller. The row comes back as "PDCI-NS1V
Programmable Ignition + Power Valve Controller Honda NSR250", fitting the
NSR250R SP as before. No dealer prints its price. The price used is the
regular price of Zeeltronic's two-channel V-twin unit, the PDCI-20V for the
RGV250 / RS250, at Moto Racing Shop (EUR 466.65, Rs 71,108 landed). The row
marks it `price_estimated`. The x1.03 factors stay, marked unsourced: the
page claims a spark energy (>50 mJ), not a gain.

Both rows keep their old part numbers and carry
`specifications["replaced_from"]` with the old brand and name. Their
`product_check` status is "listed", with the maker's page.

**Two Brothers' VMAX row.** Two Brothers' sheet list has one V-Max full
system, "Year: All", with one right-side canister. The audit reads Two
Brothers' part-number series (005-23804 is the 2008 TMAX) as pointing to a
2009-on bike. The blind reader leans to the 1985-2007 V-Max 1200, because the
sheet mentions no O2 sensor or EXUP. The product pages that would settle it
returned empty, so the row comes back unverified, as "V-Max Full System
VMAX 1700". Its window now names the V4 layout, which the VMAX has carried
since the top-end lane's layout fix (PR 314); the old I4 window would fit
nothing. The 1670-1690 cc window keeps it off the VMAX 1200, for which the
fit is not shown either.

**LCE Racing stays removed although the blind reader could not settle it.**
No result anywhere names a maker called LCE Racing, so there is no maker's
site that could have been missed. The lists that would carry a VMAX 1700
drag exhaust (eBay's VMAX 1700 category and the two large US dealers) were
read and show none.

Gains, each on the fitted bike's stored config: Two Brothers' system 0.075 s
on the VMAX 1700; Moto Tassinari's cage 0.121 s (RGV250) and 0.186 s
(NSR250R SP); Barikit's reeds 0.140-0.182 s and RD Stuff's jet kit
0.126-0.164 s on the RX100, RX135 and RXZ135; Zeeltronic's unit 0.186 s on
the NSR250R SP; HPI's kit 0.239 s on the RS 125.

Code:
- `seed_catalogs/unverified_parts.py`: six entries and rows; an entry can
  carry its audit section and status "listed" with the maker's page;
- `phantom_parts.py` drops the six part numbers (41 remain) and its docstring
  records section 52;
- the seed entries come back in `two_stroke.py` (HPI and Zeeltronic under
  their real names) and `adv_cruiser_exhausts.py` (Two Brothers, V4 window);
- `tests/test_unverified_parts.py` covers the six rows, the renamed rows'
  fit and old names, and the twenty re-checks of rows that stay removed.

DB: parts 323, 440, 443, 446, 453 and 459 are back with their old ids. Fits
go from 37,765 to 37,776 (11 gained: the VMAX 1700 1, the RGV250 and NSR250R
SP 2, the RX100, RX135 and RXZ135 3 each for Barikit and RD Stuff, the
NSR250R SP 1 for Zeeltronic, the RS 125 1 for HPI). Parts go from 515 to 521.
`scripts/audit_headline_stats.py --fix` sets 521 on the site and in the docs.
Re-pinned in `tests/test_value_sources.py`: 488 rows write values, 288 are
marked, 45 marked for power. No stock time moves: the baselines are bit-identical and accuracy matches its
baseline.

Leads:
- Cobra Sport (UK, a different company from Cobra USA) sells a full system
  for the Indian Scout Bobber 2017-23, MCINDB1001, GBP 1,192.50, 6 kg against
  14 kg stock. That is a new row, not a restore.
- HPI's 210K057 ignition-and-lighting kit is a second RS 125 product.
- Zeeltronic's PDCI-20V lists the RGV250 and the RS250, which share an engine.
- If Two Brothers' V-Max system turns out to be the 1200's, the row should
  move to the VMAX 1200.

## 53. The Royal Enfield 350 slip-ons of seed.py

Two rows in `seed.py` fitted every Royal Enfield single of 340-400 cc by a
displacement window: Zard's "Conical" slip-on and HP Corse's "Hydroform RE
350 Series" slip-on. That put each on seven bikes: the Classic 350, Meteor
350, Hunter 350, Thunderbird 350, Bullet 350 (2023), Goan Classic 350 and
Classic 350 Halcyon. The audit read both makers' own Royal Enfield lists, and
a blind reader given only the maker and the bikes read them again in a
separate run. The evidence file gives both reads for each row.

| Row | What was read | Outcome |
|---|---|---|
| Zard "Conical" slip-on | Zard's Royal Enfield category, all three pages (31 items, model filter of 15 models); the Conical's own page: ZRE533S10SSR, Bullet 350 / 500 2006-2009, EUR 424 | narrowed to the Bullet 500 (2008-2020), which overlaps those years |
| Zard, Meteor 350 | Zard's page: ZRE010S10SSR-B, Meteor 350 2021-2024, EUR 342, racing version -1.5 kg | added |
| Zard, HNTR 350 | Zard's page: ZRE004S10SSR-B, HNTR 350 2022-2024, EUR 342, racing version -1.5 kg; Norman Hyde (UK) lists it too | added |
| HP Corse "Hydroform RE 350 Series" | HP Corse's model list (Royal Enfield: Himalayan 450, Himalayan 410 2017-2020, Guerrilla 450); WRS's HP Corse page (the same three) | removed |

**Zard.** Zard's Royal Enfield list has one item each for the Bullet 350 /
500 (the 2006-2009 Conical), the Bullet 500 Trials, the Classic 500, the
HNTR 350 and the Meteor 350, and nothing for the Classic 350, Thunderbird
350, Goan Classic 350, Classic 350 Halcyon or the 2023 Bullet 350. The
Conical's page names the Bullet 350 and 500 of 2006-2009. The catalog has no
Bullet 350 of those years; its Bullet 500 (2008-2020) overlaps them, which
counts as listed (coordinator's year-overlap rule). The row now fits that
bike only, through `named_fitment.py`, and keeps its price and its unsourced
values. The Meteor 350 and the HNTR 350 get Zard's own slip-ons as new rows
in `small_single_exhausts.py`: EUR 342 each on Zard's shop (VAT not stated,
Rs 52,201 landed), import only, racing version (not homologated), -1.5 kg as
Zard prints. Zard also claims +0.4 hp for the racing version (+0.2 and
+0.1 hp for the E5 versions); the rows carry the small-bike exhaust class
gain instead, like the other rows of that module.

**HP Corse.** HP Corse makes no Royal Enfield 350 exhaust. Its own model
list and its dealer WRS name the Himalayan 450, the Himalayan 410 and the
Guerrilla 450 only. Its Hydroform silencers are listed for other makers'
bikes (Aprilia RSV4, Triumph Street Triple, MV Agusta F3, BMW R nineT, Honda
Hornet 600). Both sources were read, so the row is removed, not marked
unverified (section 51's rule). It is tombstoned in `phantom_parts.py`.

Gains, each on the fitted bike's stored config: Zard's Conical 0.361 s on the
Bullet 500; Zard's Meteor 350 slip-on 0.413 s; its HNTR 350 slip-on
0.365 s. The seven 350s lose the Conical (0.384-0.442 s each) and HP Corse's
row (0.390-0.448 s each). The Classic 350, Thunderbird 350, Bullet 350
(2023), Goan Classic 350 and Classic 350 Halcyon keep two exhausts each,
FMF's and SuperTrapp's universal slip-ons.

Code:
- `seed.py`: HP Corse's entry replaced by a tombstone comment;
  `phantom_parts.py` lists it (42 removals);
- `named_fitment.py`: the Conical adds the Bullet 500 by name and drops the
  340-400 cc window;
- `small_single_exhausts.py`: the two Zard rows (section 53);
- `exhaust_class.py`: the two Zard rows join the small exhaust class, HP
  Corse's leaves it;
- tests: `test_named_fitment.py` (the Conical's dropped and gained bikes),
  `test_small_single_exhausts.py` (Zard's rows fit only the Meteor 350 and
  Hunter 350).

DB: part 245 (HP Corse) removed; parts 611 and 612 (Zard) added; part 244
(Conical) fits the Bullet 500 only. Fits go from 37,776 to 37,765 (14 lost,
3 gained). Parts go from 521 to 522; `scripts/audit_headline_stats.py --fix`
sets 522 on the site and in the docs. Re-pinned: 31 small class rows and 42
rows with a mass change (`tests/test_exhaust_class.py`), 489 rows write
values and 287 are marked (`tests/test_value_sources.py`), 522 parts
(`tests/test_seed_integrity.py`). No stock time moves: the baselines are bit-identical and accuracy matches its
baseline.

Leads:
- Zard's Bullet 500 Trials slip-on (ZRE540S10SSR, EUR 787, -3.6 kg,
  +0.7 hp, 2019-2020) and Classic 500 slip-on (2017-2020); the catalog has
  no Bullet 500 Trials or Classic 500 row.
- LeoVince's Classic Racer (Classic 350 / Meteor 350 2021-2023) and GP One
  (Hunter 350) slip-ons would give the Classic 350 a real row.

## 54. The Royal Enfield 650 twin exhausts of seed.py

Two exhaust rows in `seed.py` fitted every Royal Enfield twin of 640-660 cc:
S&S's "Grand National Slip-On RE 650" and Arrow's "RE 650 Full System". The
catalog has six such twins: the Interceptor 650, Continental GT 650, Super
Meteor 650, Shotgun 650, Bear 650 and Classic 650. The audit read S&S's and
Royal Enfield's own pages, Royal Enfield's 2026 UK accessory catalogue and
two Royal Enfield dealers' exhaust lists. A blind reader given only the maker
and the bikes read them again in a separate run. The evidence file gives both
reads ("re650_exhausts", "named_fitment", "printed_weights").

| Row | What was read | Outcome |
|---|---|---|
| S&S "Grand National Slip-On RE 650" | S&S's 50-state muffler set for the "650 Twins" (1740024/B, USD 899.99, 2019-2022); S&S's tapered cone page (stock 22.4 lb, US compliant 10.8 lb, race only 9 lb); Royal Enfield's accessory 1990462, the same set, for the INT 650 and Continental GT 650; S&S's race-only and international sets (550-0770, 550-1101, 550-0855) at dealers, for the same two bikes | renamed to S&S's tapered cone slip-ons; fit narrowed to the Interceptor 650 and Continental GT 650; S&S's printed weight |
| Arrow "RE 650 Full System" | Royal Enfield's 2026 UK catalogue (its one Arrow product is the Himalayan 450 Rally silencer, co-developed with Arrow); Cafe Twin's 20 exhausts for the Interceptor / Continental GT 650 (no Arrow, although Cafe Twin sells Arrow's Himalayan silencer); ARH Custom's 7 Royal Enfield exhausts | kept, marked unverified: arrow.it could not be read |

**S&S.** S&S makes no Grand National for Royal Enfield; its Grand National
is a Harley-Davidson and Indian muffler. For the "650 Twins" S&S sells
tapered cone slip-ons. The row's retailer sells the 50-state set 1740024/B,
which Royal Enfield sells as accessory 1990462 and lists for the Interceptor
650 and Continental GT 650. S&S lists nothing for the Super Meteor, Shotgun,
Bear or Classic 650. One dealer's title for the race-only set 550-1101 adds
"Super Meteor models", but its fitment list names the Interceptor and
Continental GT only. The row is renamed "Tapered Cone Slip-On Mufflers
(50-State) Interceptor / GT 650" through `exhaust_identity.py`, and its fit
names the two bikes through `named_fitment.py`. S&S prints the stock pair at
22.4 lb and the US-compliant set at 10.8 lb, so the row's unsourced -3.5 kg
becomes -5.3 kg (`printed_weights.py`). Royal Enfield's page claims a 20 %
weight reduction, which does not match S&S's figures (52 %); the row takes
S&S's. The race-only set (9 lb) would be -6.1 kg. The class gain stays.

**Arrow.** Arrow's only Royal Enfield product found is the Himalayan 450's
Rally silencer. Royal Enfield's catalogue and two dealers' lists show no
Arrow exhaust for a 650 twin, and neither reader's searches found one. But
Arrow's own catalogue, the source that would settle it, could not be read:
arrow.it's robots.txt did not answer, twice. Cycle Gear's 2023 Interceptor
650 page also counts one "Arrow Exhaust" item that the page did not show.
Under the coordinator's rule, an unreachable settling source only marks a row
unverified. The row keeps its fit and values and carries the
`product_check` mark through a new list, `UNSETTLED_PARTS` in
`unverified_parts.py`: rows that were never removed, marked without
"removed_in".

Gains, each on the fitted bike's stored config: S&S's slip-ons 0.359 s on the
Continental GT 650 and 0.360 s on the Interceptor 650, up from 0.332 and
0.333 s with the old -3.5 kg. The Shotgun, Bear, Classic and Super Meteor 650
lose S&S's row (0.314-0.333 s each). They keep Arrow's row (0.266-0.286 s,
unverified) and SuperTrapp's universal slip-on.

Code:
- `exhaust_identity.py`: the S&S row's real name, type and notes;
- `named_fitment.py`: the S&S row names the Interceptor 650 and Continental
  GT 650 and drops the 640-660 cc window;
- `printed_weights.py`: S&S's printed weights (pounds);
- `unverified_parts.py`: `UNSETTLED_PARTS` with Arrow's row; `mark()` and
  `apply_unverified_parts` handle rows that were never removed;
- `scripts/patch_2026_12_16_unverified_parts.py` (last in the chain) now also
  runs the exhaust identity and printed-weights passes;
- tests: `test_named_fitment.py` (S&S's dropped bikes),
  `test_exhaust_identity.py` and `test_printed_weights.py` (through the
  evidence), `test_unverified_parts.py` (`TestUnsettled`).

DB: parts 248 (S&S) and 182 (Arrow) change. Fits go from 37,793 to 37,789 on
main after the Supra GTR 150 split (PR 329): 4 lost, none gained. Parts stay at 522. Re-pinned in
`tests/test_value_sources.py`: 286 rows marked unsourced (S&S's mass change
is now sourced). No stock time moves: the baselines are bit-identical and
accuracy matches its baseline.

Leads:
- If arrow.it becomes readable, settle Arrow's row: remove it if Arrow lists
  no Royal Enfield 650 product.
- Real Interceptor / Continental GT 650 exhausts not in the catalog: Zard's
  2-into-1 and Flat Track systems, Mass's Hot Rod, Ixil's Ironhead,
  LeoVince's Classic Racer (15007U), S&S's Qualifier 2-into-1 (550-1029 /
  550-1031).

## 55. S&S's Grand National slip-on on Harley-Davidson and Indian cruisers

`seed.py`'s "Grand National Slip-On (HD/Indian V-Twin)" (`SS-GN-RE`, +3.5 hp
and +2.5 Nm, both unsourced) fitted every Harley-Davidson and Indian V-twin
from 800 cc: 23 bikes. S&S sells Grand National slip-ons per model family,
so the audit read S&S's own product pages and its 2024-2026 Indian lists, and
dealer listings where S&S's pages name a family or a year range. A fresh
reader given only the maker, the product line and the bikes searched on its
own; a second fresh reader re-read every page from its address alone. The
evidence file gives the reads ("named_fitment", "gn_slip_ons").

| Bikes | What was read | Outcome |
|---|---|---|
| Iron 883, Forty-Eight (2016-2022) | S&S 550-1001 "for 2014-Up H-D Sportster Models", USD 1,040.95 | kept |
| Nightster (2022-2026) | S&S 550-1074, "MY 2022-2024 Nightster", USD 510.95 | kept |
| Sportster S (2021-2024) | 550-1111, "all '21 to '24 Sportster RH1250 models" (Lifestyle Cycles, USD 1,108.76) | kept |
| Street Bob 114, Low Rider S 117, Low Rider ST, Breakout 117 | ARH Custom's list for 550-0754B (Breakout 117 2023-2026, Low Rider S 117 and ST 2022-2024, Street Bob 114 2021-2024); J&P Cycles' 550-1159 for the 2025-2027 Street Bob, Low Rider S and ST | kept |
| Fat Bob 114 (2018-2026) | RevZilla "Grand National Slip-On Mufflers For Harley Softail Fat Bob 2018-2023", USD 731.95 | kept |
| Road Glide (2023-2026) | S&S 550-0693 / 550-0694 "for 2017-Up Touring M8 engines except trike models" | kept |
| Scout (2015-2024) | RevZilla "Grand National Slip-On Mufflers For Indian Scout 2019-2024"; S&S's Scout feature page, 2015-2023 | kept |
| Scout Bobber, 101 Scout (2025-2026) | S&S 550-1121 "on all 2025 Indian Scout Models", USD 469.95, "40% weight savings over stock" | kept |
| Pan America 1250 | S&S sells it its own slip-on, 550-1081 (USD 895.95, "19% weight savings"), not a Grand National | dropped |
| V-Rod Muscle, VRSCA V-Rod | RevZilla's V-Rod exhaust list (85 items; the S&S item found is an exhaust stud) and J&P Cycles' V-Rod pages (Bassani, Akrapovič, Rinehart): no Grand National | dropped |
| Chief Dark Horse, Chief Bobber Dark Horse, Sport Chief, Challenger, Chieftain Dark Horse, Pursuit Dark Horse | S&S's own 2024, 2025 and 2026 Indian lists: Grand National only for the Scout and FTR 1200; Qualifier systems, Broadhead and Fishtail slip-ons for the rest | dropped |
| FTR 1200 S | S&S's FTR Grand National slip-on (550-0854) is already its own row, `SS-FTR1200-SLIP` (section 24) | dropped: one row per product per bike |

A family name ("2014-Up Sportster", "2017-Up Touring M8", "all 2025 Indian
Scout Models") and year overlap count as listed, as in sections 42-44. The
fresh search found the Fat Bob, Nightster, Sportster S, Street Bob, both Low
Riders and the Scouts; it did not reach S&S's shop pages (robots.txt did not
answer) and found nothing for the Breakout, Iron 883, Forty-Eight or Road
Glide, which the audit's pages name. Neither search found a Grand National
for any dropped bike. `named_fitment.py` names the 13 bikes and drops the
800 cc floor.

Values do not change. The 13 kept bikes gain 0.075-0.362 s as before; the
dropped fits were worth 0.046-0.157 s. Each dropped bike keeps other
exhausts (Vance & Hines PowerDual, SuperTrapp's universal slip-on; the Indian
Chiefs and the Challenger family also S&S's Grand National full-system row,
the Chiefs S&S's Qualifier; the FTR its own S&S slip-on).

Code:
- `named_fitment.py`: `SS-GN-RE` names the 13 bikes and drops the 800 cc
  floor; the patch chain already runs named fitment last;
- tests: `test_named_fitment.py` (the 10 dropped bikes); section 24's
  evidence row for the slip-on (`cruiser_v_twin_exhausts`, checked by
  `test_cruiser_exhausts.py`) now records 13 bikes and a smallest power ratio
  of 1.029 (Sportster S), with a note of the narrowing.

DB: part 183 changes. Fits go from 37,789 to 37,779: 10 lost, none gained.
Parts stay at 522. No stock time moves: the baselines are bit-identical and
accuracy matches its baseline.

Leads:
- S&S's Grand National full-system row (`SS-GN-CRUISE`) still fits the
  Chief, Challenger, Chieftain and Pursuit, for which S&S's Indian lists show
  no Grand National system, only Qualifiers: the next row.
- Vance & Hines PowerDual (`VH-PD-2IN1`) fits the V-Rods, FTR 1200 S and Pan
  America; its fitment is not read yet.
- `SAS-LRST-SLP` ("S&S Slip-On Low Rider ST (1868cc)"): S&S sells Grand
  National, Slash Cut and Slash Down slip-ons for the M8 Softail; which one
  the row is stays unsettled.
- S&S slip-ons not in the catalog: Pan America 550-1081, Challenger and
  Chieftain Broadhead (550-1075 / 550-1076) and Fishtail (550-1077).
- Only relative weight savings are printed (40 % for the 2025 Scout, 19 %
  for the Pan America), so the row's mass stays as it was.

## 56. S&S's Grand National full system on Harley-Davidson and Indian cruisers

`seed.py`'s "Grand National Cruiser Full System" (`SS-GN-CRUISE`, +4 hp and
+3 Nm, both unsourced, 6.5 kg) fitted every Harley-Davidson and Indian
V-twin cruiser and tourer from 800 cc: 19 bikes after section 19. S&S makes
two Grand National full systems: the 2-2 for the M8 Softail and the 2-1 for
the Indian Scout. The audit read S&S's product pages and exhaust lists and
three dealers' pages for the 2-2. A fresh reader given only the maker, the
product line and the bikes searched on its own; a second fresh reader
re-read every page from its address. The evidence file gives the reads
("named_fitment", "gn_full_systems").

| Bikes | What was read | Outcome |
|---|---|---|
| Fat Bob 114 (2018-2026) | S&S's 2-2 550-0816A, "2018-'19 HD Street Bob, Low Rider, Slim, Fat Bob, & Deluxe models"; its Fat Bob version 550-0781A (2018-19); PartsGiant FXFBS 2018-2023 | kept |
| Low Rider S 117 (2022-2026), Street Bob 114 (2021-2026) | S&S's page and CARB EO K-010-7 cover 2018-19 Softails only; PartsGiant lists FXLRS 2020-2024, American Classic Motors "2018-2026 Softail, Street Bob, Low Rider, Slim, Fat Bob & Deluxe" | kept, marked unverified (`fit_checks.py`) |
| Scout (2015-2024) | S&S's 2-1 4111-266, "all 2015-2023 Indian Scout models", is already row `SS-SCOUT-GN` | dropped: one row per product per bike |
| Iron 883, Forty-Eight | S&S sells the Sportster its SuperStreet 2-1 (550-0952A), no Grand National | dropped |
| Road Glide (2023-2026) | S&S's Touring systems are the Sidewinder, Swindler and El Dorado | dropped |
| Chief Dark Horse, Chief Bobber DH, Sport Chief, Challenger, Chieftain DH, Pursuit DH | S&S's Indian lists: Qualifier 2-1 systems; Grand National only for the Scout and FTR 1200 (section 55) | dropped |
| Nightster, Low Rider ST, Breakout 117, VRSCA V-Rod, Scout Bobber and 101 Scout (2025-2026) | no Grand National system on any S&S or dealer page either reader found (S&S's 2025-2026 Scouts get Grand National slip-ons only) | dropped |

The 2-2's later years come from dealers: S&S's own page and its CARB order
name the 2018-19 Softails, which leaves the 2020-on Low Rider S and the
2021-on Street Bob 114 named only by dealers. They stay, marked unverified
with the reason (`fit_checks.py`, a mark section 40 introduced for the same
case). PartsGiant's 2-into-2 list also names the Dyna (not in the catalog)
and the FTR 1200, for which S&S's own lists show only the Grand National
slip-on; the FTR is not added.

Values do not change. The three kept Softails gain 0.166-0.185 s as before;
the 16 dropped fits were worth 0.134-0.513 s (the Iron 883 and Forty-Eight
the most). Each dropped bike keeps other exhausts: Vance & Hines's
Hi-Output 2-into-1 and PowerDual, SuperTrapp's universal slip-on, and, for
most, S&S's Grand National slip-on (section 55), the Scout its Grand
National 2-1 row and the Chiefs S&S's Qualifier.

Code:
- `named_fitment.py`: `SS-GN-CRUISE` names the three Softails and drops the
  800 cc floor;
- `fit_checks.py`: the Low Rider S 117 and Street Bob 114 marked unverified;
- `scripts/patch_2026_12_16_unverified_parts.py` now runs the fit-check
  pass after named fitment (the seed already does);
- tests: `test_named_fitment.py` (the 16 dropped bikes; the Grand National
  system now fits Harley-Davidsons only), `test_fit_checks.py` (through the
  evidence), and section 24's row in `cruiser_v_twin_exhausts` (3 bikes,
  ratios 1.039-1.043).

DB: part 68 changes. Fits go from 37,779 to 37,763: 16 lost, none gained.
Parts stay at 522. No stock time moves: the baselines are bit-identical and
accuracy matches its baseline.

Leads:
- S&S full systems not in the catalog: SuperStreet 2-1 for the 2014-2022
  Sportster (550-0952A, USD 1,540.95) and the M8 Softail (550-0846B),
  Sidewinder and Swindler for M8 Touring, Qualifier 2-1 for the Indian
  Challenger, Pursuit and Chieftain.
- Vance & Hines's Hi-Output 2-into-1 (`VH-HO-2IN1`) and PowerDual
  (`VH-PD-2IN1`) still fit by rule; their fitment is the next read.

## 57. Vance & Hines's Hi-Output 2-into-1 and Power Duals on Harley-Davidson and Indian twins

Two `seed.py` rows fitted Harley-Davidson and Indian V-twins by rule:
"Hi-Output 2-into-1 Cruiser" (`VH-HO-2IN1`, full system, +3.5 hp and
+2.5 Nm, both unsourced, 7.2 kg) fitted the 19 cruisers and tourers from
800 cc that section 19 left it, and "PowerDual 2-into-1" (`VH-PD-2IN1`,
slip-on, +2.8 hp and +2.2 Nm, unsourced) every V-twin from 800 cc of
either maker, 23 bikes. The audit read Vance & Hines's product pages, its
Harley-Davidson and Indian exhaust lists, a Vance & Hines catalogue of
about 2018, and J&P's fitment lists. A fresh reader given only the maker,
the two product lines and the bikes searched on its own; a second fresh
reader re-read every page from its address. The evidence file gives the
reads ("named_fitment", "vh_cruiser_exhausts").

**Hi-Output 2-into-1.** Vance & Hines's only 2-into-1 called Hi-Output is
now the Stainless 2-1 Hi-Output (27331 brushed, 47331 black, USD 1,594.95),
"developed exclusively for the Milwaukee-Eight Softail platform". The
catalogue's Hi-Output 2-into-1 Short fitted 1986-2017 Softails and
2006-2017 Dynas, none of which the catalog has. Neither the catalogue nor
Vance & Hines's current lists show a Hi-Output 2-into-1 for the Sportster,
Nightster, Sportster S, Touring, V-Rod or Pan America, and its Indian list
holds two Scout slip-ons.

| Bikes | What was read | Outcome |
|---|---|---|
| Fat Bob 114, Street Bob 114, Low Rider S 117, Low Rider ST | Vance & Hines's table: Fat Bob 114 2018-2024, Street Bob 114 2021-2024, Low Rider S 2020-2024, Low Rider ST 2022-2024; J&P's page for 27331 / 47331 lists the same four | kept |
| Breakout 117 (2023-2026) | Vance & Hines's table names the Breakout 2018-19 and 2023-24; J&P's page for the same part numbers says it "will not fit Fat Boy or Breakout models" | kept, marked unverified (`fit_checks.py`) |
| Iron 883, Forty-Eight, Nightster, Road Glide, VRSCA V-Rod | no Hi-Output 2-into-1 on any list read (the 2-1s sold for those families are the Upsweep, Gaslighter and Supersport) | dropped; the Road Glide restored in section 58 |
| Scout, Scout Bobber, 101 Scout, Chief Dark Horse, Chief Bobber DH, Sport Chief, Challenger, Chieftain DH, Pursuit DH | Vance & Hines's Indian list: Hi-Output and Twin Slash 3" slip-ons for the Scout only | dropped |

**Power Duals.** Vance & Hines sells no 2-into-1 or slip-on called
PowerDual. Its Power Duals are head pipes for Harley-Davidson Touring, sold
without mufflers to pair with its Touring slip-ons: 16332 for 2009-2016 and
16371 / 46371 for 2017-2025 (USD 1,374.95; the catalogue's 16871 / 46871
and 16832 / 46832 before that). J&P's list for 16371 / 46371 names the
Road Glide and Road Glide Special 2017-2023, Road Glide ST 2022-2023 and
Road Glide Limited 2020-2024; Vance & Hines excludes the 2023 CVO 121 VVT
and Trikes. The row is renamed to that head pipe (`exhaust_identity.py`,
type `head_pipe`, the old name and type kept in `renamed_from`) and fits
the Road Glide (2023-2026), listed by year overlap. A head pipe is in no
slip-on or full-system class, so it keeps its flat figure, marked
unsourced: Vance & Hines prints a dyno chart with no numbers. The other 22
bikes go; none of them is a Touring model.

Values do not change. The five kept Softails gain 0.148-0.168 s with the
Hi-Output as before, and the Road Glide 0.158 s with the head pipe. The
dropped fits were worth 0.122-0.461 s (Hi-Output) and 0.037-0.293 s
(PowerDual), the Iron 883 and Forty-Eight the most. Every dropped bike
keeps another exhaust: SuperTrapp's universal slip-on for all, S&S's Grand
National slip-on for most Harleys and Scouts, the Scout its Grand National
2-1 and Vance & Hines Hi-Output rows, the Chiefs S&S's Qualifier and
Rinehart's slip-ons, the FTR its S&S slip-on. The V-Rods, Pan America,
Challenger, Chieftain and Pursuit are left with SuperTrapp's only.

Code:
- `named_fitment.py`: `VH-HO-2IN1` names the five M8 Softails and
  `VH-PD-2IN1` the Road Glide; both drop the 800 cc floor;
- `fit_checks.py`: the Breakout 117 marked unverified on the Hi-Output;
- `exhaust_identity.py`: `VH-PD-2IN1` is the Power Duals head pipe;
- `scripts/patch_2026_12_16_unverified_parts.py` already runs all three
  passes;
- tests: `test_named_fitment.py` (the dropped bikes; both rows now fit
  Harley-Davidsons only), `test_exhaust_identity.py` (the rename's two
  reads), `test_fit_checks.py` (through the evidence), and section 24's
  rows in `cruiser_v_twin_exhausts` (5 bikes, ratios 1.034-1.037; 1 bike,
  1.030).

**Correction (section 58).** The Road Glide should not have been dropped:
Vance & Hines also sells the Hi-Output RR, a 2-into-1 for M8 Touring listed
for the 2017-2023 Road Glide, which this section did not read. Section 58
restores the fit.

DB: parts 69 and 184 change. Fits go from 37,763 to 37,727: 36 lost, none
gained. Parts stay at 522. No stock time moves: the baselines are bit-identical and accuracy matches its
baseline.

Leads:
- `VAH-SCOUT-HIO` ("Hi-Output 2-into-1 Indian Scout Bobber (1133cc)"):
  Vance & Hines's Indian list shows Scout slip-ons only; the row's product
  is unread.
- Vance & Hines systems not in the catalog: Gaslighter 2-1, Supersport 2-1
  and Pro Pipe for M8 Softail and Touring, Stainless 2-1 Upsweep for the
  Sportster.
- A fresh seed gives `VH-HO-2IN1` a mass change of -6.8 kg against the
  shipped -7.3 kg (on main before this section too); both are unsourced.
- The V-Rods, Pan America, Challenger, Chieftain and Pursuit have only
  SuperTrapp's universal slip-on: S&S's Pan America slip-on (550-1081),
  Qualifier and Broadhead systems are the leads from sections 55-56.

## 58. The Road Glide's Hi-Output RR, and the Scout row is the Hi-Output Grenades

Section 57 left one lead: the row "Hi-Output 2-into-1 Indian Scout Bobber
(1133cc)" (`VAH-SCOUT-HIO`, full system, +3.5 hp and +2.9 Nm, -1.5 kg, all
unsourced, USD 899.99), which fits the Scout (2015-2024) only. Reading
Vance & Hines's Scout and Touring pages for it turned up an error in
section 57. A fresh reader given only the maker, the Scout and the Road
Glide searched on its own; a second fresh reader re-read every page from
its address. The evidence file gives the reads ("vh_scout_rr" and the two
"named_fitment" rows).

**The Road Glide (a correction to section 57).** Vance & Hines sells a
second Hi-Output 2-into-1: the Hi-Output RR (27321 brushed, 47321 black,
USD 1,704.95; 27321-22 / 47321-22 for 2017-2022 at USD 1,759.95), headers
stepping from 1.75 in. to 2.0 in. into one collector and a mid-length
4 in. megaphone. Its table lists the Road Glide 2017-2023, Road Glide
Limited 2020-2024, Road Glide ST 2022-2023 and Road Glide Ultra 2017-2019,
and excludes the stretched-bag FLTRXS / FLHRXS family. Fortnine sells 27321
as the "2-into-1 Hi-Output RR PCX" for M8 Touring with standard saddlebags,
and the blind reader found it as the "Hi-Output 2-into-1 Mid Length".
Section 57 had read only the Softail system and dropped the Road Glide.
The rule names it again (2023 overlaps the catalog's Road Glide 2023-2026)
and `fit_checks.py` lists it as checked. The fit is worth 0.267 s, as
before section 57; the row's ratio on the Road Glide is 1.038.

**The Scout row.** Vance & Hines sells no 2-into-1 for the Scout. Its
Hi-Output system for the 2015-2019 Scout is the Hi-Output Grenades 2-into-2
(18554 chrome, USD 899.99, sold out at Lion Parts; 18654 black): front and
rear head pipes, heat shields and two three-step Grenade mufflers, per
Vance & Hines's instruction sheet, which also warns it does not fit with
Indian's accessory passenger pegs. The maker's other Scout exhausts are
slip-ons: the Twin Slash 3 in. (18323 / 48323, Scout family 2015-2024) and,
for the 2025 Scouts, a Hi-Output slip-on (18627 / 48627). The row is
renamed to the Grenades (`exhaust_identity.py`, still a full system, the
old name kept in `renamed_from`). Its rule already reached the Scout
(2015-2024) alone, listed 2015-2019 by year overlap, and now names it. Its
price already matched the Grenades'; the power, torque and mass stay as
they were, unsourced: no page prints a figure. The Scout gains 0.177 s
with it, unchanged.

Code:
- `named_fitment.py`: `VH-HO-2IN1` adds the Road Glide and the Hi-Output
  RR's two pages; `VAH-SCOUT-HIO` names the Scout with the Grenades'
  pages;
- `fit_checks.py`: the Road Glide checked on the Hi-Output;
- `exhaust_identity.py`: `VAH-SCOUT-HIO` is the Hi-Output Grenades;
- tests: `test_named_fitment.py` (the Road Glide no longer dropped;
  `VAH-SCOUT-HIO` drops none), `test_exhaust_identity.py` (the rename's
  two reads), and section 24's row in `cruiser_v_twin_exhausts` (6 bikes,
  ratios 1.034-1.038).

DB: parts 69 and 478 change. Fits go from 37,727 to 37,728: the Road Glide
regains the Hi-Output. Parts stay at 522. No stock time moves: the
baselines are bit-identical and accuracy matches its baseline.

Leads:
- The Hi-Output RR also lists the Road Glide ST, Road Glide Ultra and CVO
  Road Glide Limited, which the catalog does not hold.
- The 2025-on Scouts (Scout Bobber, 101 Scout) have a Vance & Hines
  Hi-Output slip-on the catalog does not hold.
- No Vance & Hines page read prints a power, torque or weight figure for
  the Grenades, the RR or the Softail Hi-Output.

## 59. S&S's "Low Rider ST" slip-on is its Slash Cut

The row "Slip-On Harley-Davidson Low Rider ST (1868cc)" (`SAS-LRST-SLP`,
S&S, slip-on, the x1.007 large slip-on class gain, -2.0 kg unsourced)
named no product, and its 1868cc is the 114 cu in engine, not the Low
Rider ST's 117 (1923cc). Its rule, Harley-Davidson V-twin cruisers of
1900-1940 cc, fits the three 117 cu in Softails: the Low Rider ST, the Low
Rider S 117 and the Breakout 117. A fresh reader given only the maker and
the three bikes searched on its own; a second fresh reader re-read every
page from its address. The evidence file gives the reads ("ss_slash_cut"
and the "named_fitment" row).

S&S sells two street-legal slip-ons for those bikes:

| Product | What was read | In the catalog |
|---|---|---|
| Grand National, 550-0754B (2018-2024 M8 Softail; 550-1159 / 550-1160 from 2025) | ARH Custom's list: Low Rider S 117 and Low Rider ST 117 2022-2024, Breakout 117 2023-2026 (section 55) | row `SS-GN-RE` |
| Slash Cut 50-state, 550-0752B black / 550-0753B chrome (USD 1,199.95) | S&S: "2018-2022 Softail Street Bob, Low Rider, Slim, Fat Boy & Breakout", not the Fat Bob, Sport Glide or FXDR, CARB EO K-010-23; ARH Custom: Low Rider S 117 and Low Rider ST 117 2022-2024, Breakout 117 2023-2026; Biohazard Cycles: Low Rider S and ST to 2023, Breakout 2023 | this row |

The Slash Cut Race (550-0735 / 550-0736, J&P) is a race-only version, not
for bikes with a factory 2-into-1 and not listed for the Low Rider ST.
With one row per product per bike, and the Grand National already a row,
this row is the Slash Cut: `exhaust_identity.py` renames it "Slash Cut
Slip-Ons (50-State) M8 Softail" (the old name kept in `renamed_from`), and
`named_fitment.py` names the three bikes its rule already reached.
`fit_checks.py` lists the Low Rider ST and Low Rider S 117 as checked:
S&S's 2018-2022 Low Riders are, in 2022, the S and the ST, and both
dealers name them. The Breakout 117 is unverified: S&S's page stops at
2022 (the Breakout 114), and only the two dealers name the 2023-on bike.

Values do not change: the class gain gives each bike 0.034-0.035 s, and
no page prints a weight for the mufflers (Biohazard's 16.4 lb is a
shipping weight), so -2.0 kg stays unsourced.

Code:
- `exhaust_identity.py`: `SAS-LRST-SLP` is the Slash Cut;
- `named_fitment.py`: the row names its three bikes, with six pages;
- `fit_checks.py`: Low Rider ST and Low Rider S 117 checked, Breakout 117
  unverified;
- tests: `test_named_fitment.py` (the row drops none),
  `test_exhaust_identity.py` (the rename's two reads), `test_fit_checks.py`
  (through the evidence).

DB: part 477 changes. Fits stay at 37,728 and parts at 522. No stock time
moves: the baselines are bit-identical and accuracy matches its baseline.

Leads:
- A current S&S listing for the 2023-on Breakout 117 would settle its mark.
- The 2025-on Grand National (550-1159 / 550-1160) lists the Low Rider S
  and ST but not the Breakout; `SS-GN-RE` keeps the Breakout 117 on
  550-0754B's 2023-2026 listing.

## 60. Termignoni's Ducati full system: which Ducatis it is listed for

The row "Titanium Full System" (`TERM-TI-FS`, Termignoni, the Ducati
full-system class gain of section 20, x1.046 with the map) fits every
Ducati from 800 cc, 29 bikes. A fresh reader given only the maker and the
29 bikes searched dealer pages; a second fresh reader re-read the 17 pages
it used from their addresses. Both reads agree. Termignoni's own catalogue
(about 30 pages with no brand filter; its shop shows four Ducati items) was
not read through, so absence is not shown for any bike and none is
dropped. `fit_checks.py` marks each bike instead.

| Bikes | Termignoni complete system read | Mark |
|---|---|---|
| 848, 848 EVO | Complete Exhaust Titanium (collectors 96031010B, silencers 96198709B) | checked |
| 959, 1199, 1299 Panigale | Full System Racing (D155COLLT); Force D17009400ITC, 1199 / 1299 2012-2017 | checked |
| Panigale V2 2020-2024, Streetfighter V2, Multistrada V2 S | SBK Replica / WSS D22009400TNC, 2021-2024 | checked |
| Panigale V4 2018-2024, Panigale V4R | WSBK D20009400TNT (V4 / S / R 2018-2024); 4 Uscite D18209401ITX (V4 R) | checked |
| Panigale V4 (2025) | Stainless Complete D23109400ITC, V4 / S 2025 | checked |
| Streetfighter V4, Streetfighter V4S | WSBK D20509400TNT, Streetfighter V4 / S 2020-2024 | checked |
| Monster 1200 | Carbon Racing Full System 96481211A | checked |
| Scrambler Icon 800 | Complete Exhaust Racing 96480691A, 2015-2020 | checked |
| Hypermotard 950 | Ducati Performance by Termignoni 96481601A, 2019-2023 | checked |
| Multistrada V4 | Complete + Upmap D21109440ITC, 2020-2024 | checked |
| Diavel V4 | "Semi-full" D22209440ITI (collectors, decat, silencer), 2023-on | checked |
| Diavel 1260 S | Ducati Performance by Termignoni 96481862AA, 2020-2022 | checked |
| Monster 937, DesertX | only slip-on silencers (96481843AA; 96482052AA) | unverified |
| 1098, 999, 996, Monster 821, Scrambler 1100, Multistrada V4 RS, Streetfighter V4 SP, Panigale V2 2025 | nothing found (the Streetfighter V4 SP is not named; the V4 / S system would fit it by family) | unverified |

Values do not change. The pages print gains from +4.6 hp at peak (1199 /
1299 Force) to +14 hp (V4 R, Multistrada V4), +27.7 hp (2025 V4) and +10 %
(Diavel 1260), each with its own map and test; section 20's median over
seven Ducatis stays the row's figure.

Code: `fit_checks.py` (19 checked, 10 unverified). Evidence key
"termignoni_ducati" (both reads of each page, the not-found list). DB:
part 188 changes. Fits stay at 37,728 and parts at 522. No stock time
moves: the baselines are bit-identical and accuracy matches its baseline.

Leads:
- Termignoni's catalogue or Ducati Performance's accessory pages would
  settle the ten unverified bikes, and could drop the Monster 937 and
  DesertX if they show slip-ons only.

## 61. Turbo and supercharger kits whose makers sell no motorcycle kit

Four of the catalog's turbo and supercharger rows fitted every bike above
a displacement: HKS's "GT Turbo Kit 10 PSI" (every four-stroke from 600 cc,
304 bikes), Vortech's "V3 Supercharger Moto Kit" (from 1000 cc, 103 bikes),
The Blower Shop's "500+ HP Supercharger" (from 1200 cc, 54 bikes) and
Kraftwerks' "C-1 Supercharger Kit" (four-strokes from 500 cc, 317 bikes).
HKS's "Turbo Kit Yamaha R1 / MT-10" (2015-on R1, R1M, MT-10, MT-10 SP) was
checked with them. A July 2026 parts scrape
(`reports/scrape_2026_07_10/parts_web_data.json`) had already found none of
them. The audit read each maker's own pages, and a fresh reader given only
the maker and the product searched again.

| Row | What was read | Result |
|---|---|---|
| `HKS-GT-10`, `HKS-R1-TURBO` | HKS's own turbo range (Sports Turbine, Full Turbine, Bolt On, GT kits) and supercharger kits; hksusa.com's products | car kits only: removed |
| `VOR-V3-MOTO` | Vortech's own site (home page, shop page 2 of 13, site search for "motorcycle"); Summit Racing's Vortech kits | car, truck and head units only: removed |
| `BS-500HP-SC` | The Blower Shop's own home page; Hardin Marine's and JEGS's lists of its blowers | Roots blowers for car and marine V8s: removed |
| `KW-C1-KIT` | CARiD's Kraftwerks superchargers (Rotrex car kits); a 2014 report of Kraftwerks' "HDBlower" for Harley-Davidson Big Twins; a dealer's 1999-2017 Twin Cam kit (150-16-1000C) | no "C-1" product, and the one motorcycle kit found fits no catalog bike, but kraftwerksusa.com refused automated reads: kept, marked unverified |

Following the reachability rule of section 51, a row goes only where the
maker's own range was read and lacks the product. For HKS, Vortech and The
Blower Shop it was; for Kraftwerks it was not, so its row stays with its
fit and values and carries the unverified mark (`UNSETTLED_PARTS`, as
Arrow's Royal Enfield 650 row in section 54).

The removed rows' quarter-mile gains on their fitted bikes' stored configs
were large: HKS's 600 cc kit 0.28 to 3.39 s (median 1.16 s), Vortech's
0.27 to 1.59 s (median 0.82 s), The Blower Shop's 0.48 to 2.46 s (median
1.36 s), HKS's R1 kit 0.40 to 0.74 s. The named kits from real motorcycle
turbo makers (Velocity Turbo, ORP and Schnitzer for the Hayabusa, Garrett
for the ZX-14R and Panigale V4, TTS for the S 1000 RR, Trask for the M8 and
V-twins) are not touched here.

Code:
- `phantom_parts.py`: the four removed rows, with what each claimed and why
  it goes; tombstones in `seed.py` and `drag_specific.py`;
- `unverified_parts.py`: `KW-C1-KIT` in `UNSETTLED_PARTS`;
- `stroke_fitment.py` no longer lists `HKS-GT-10`;
  `scripts/patch_2026_10_24_parts_data.py` no longer sets the HKS R1 kit's
  boost (the row is gone);
- tests: `test_unverified_parts.py` (unsettled rows read from their own
  evidence sections), re-pins in `test_value_sources.py` (485 rows with a
  writing, 282 marked) and `test_seed_integrity.py` (518 parts); three
  optimizer tests that used the HKS or Blower Shop kit as their turbo use
  Schnitzer's or Velocity Turbo's Hayabusa kit instead.

Evidence: "phantom_parts" rows for the four removals (both reads, gains);
"boost_kits" (the unsettled Kraftwerks row, leads). DB: parts 137, 138, 139
and 338 removed, part 140 marked. Fits 37,728 -> 37,263, parts 522 -> 518.
No stock time moves: the baselines are bit-identical and accuracy matches
its baseline.

Leads:
- ProCharger sells supercharger kits for the Hayabusa and the
  Harley-Davidson M8 Touring and Softail: real rows that could stand where
  the generic ones were.
- If kraftwerksusa.com becomes readable and lists only the Twin Cam kit,
  `KW-C1-KIT` fits no catalog bike and goes.
- The named kits listed above have not been checked against their makers.

## 62. ProCharger's M8 Touring supercharger for the Road Glide

Section 61 removed three generic boost rows whose makers sell no
motorcycle kit. This section adds a real kit where the maker's own page
names a catalog bike and prints the boost.

ProCharger's High Output Intercooled Tuner Kit 1BL600-XX
(procharger.com/?p=34853) is for the 2023.5-2026 Harley-Davidson M8
Touring models with the 117 and 121 cu in engines: the 2024-on Road Glide
(FLTRX) and Street Glide (FLHX), the 2023-on CVO Road Glide and Street
Glide, and the 2024-on CVO Road Glide ST. It uses a B-1 centrifugal
supercharger with a dry belt drive and an air-to-air intercooler. Kits
start at USD 7,395, without injectors, tuning or fuel parts. ProCharger's
launch post for the same kit (procharger.com/?p=34995) prints 10 psi and
"up to 75% more horsepower". Neither page prints a kit weight.

The new row `PCH-1BL600-M8T` (`maker_boost_kits.py`) fits the catalog's
"Road Glide (2023-2026)", the 117 cu in bike, by year overlap. It writes
the printed boost (10 psi = 0.689 bar, centrifugal, intercooled). A new
source mark, `boost_source`, marks that boost as sourced. The row writes
no mass change, as no weight is printed (the rule of section 48). On the
Road Glide's stored config the kit takes 1.76 s off the quarter mile.
Trask's 8 psi Assault turbo takes 2.13 s and its 6 psi Tornado 1.86 s;
both carry an unsourced mass change and both stay as they are.

Not added:
- ProCharger's 2017-2023 M8 Touring kit (1BL500 / 1BL512, 10 psi), which
  fits no catalog bike;
- an M8 Softail kit, which ProCharger does not list (its Softail kits stop
  at 2007-2017);
- the DAS Stage I Hayabusa kit built on a ProCharger C-1
  (procharger.com/?p=7398), whose page prints no boost, years, part number
  or price.

Code:
- `maker_boost_kits.py`, with a seed hook and the
  `patch_2026_12_16_unverified_parts.py` pass;
- `value_sources.SOURCE_MARKS["boost_source"]`;
- `test_maker_boost_kits.py`;
- re-pins: 486 rows with a writing, 519 parts.

Evidence key "maker_boost_kits". DB: part 613 added. Fits 37,263 ->
37,264, parts 518 -> 519. No stock time moves: the baselines are bit-identical and accuracy matches its
baseline.

## 63. Two turbo kits named for one bike that no maker sells

Section 61 removed generic boost rows. This section checks the first two
of the boost rows that name one bike. Both were looked for twice: by the
audit, then by a fresh reader given only the maker, product and bike.

| Row | Claimed | Fitted | Gain (s) | Finding |
|---|---|---|---|---|
| `ORP-TT-GSXR-DRAG` | ORP Twin-Turbo Hayabusa Drag Kit, 12 psi, Rs 8,00,000 | Hayabusa Gen1, 2008-2012, 2021-2024, 25th Anniversary | 0.70-1.02 | no maker called ORP found |
| `GARRETT-G25-PANI-V4` | Garrett G25 Turbo Ducati Panigale V4, 6 psi, Rs 4,00,000 | Panigale V4 2018-2024, 2025 | 0.30-0.34 | Garrett sells turbos, not motorcycle kits |

ORP: searches for ORP with twin turbo and Hayabusa find no maker of that
name. The Hayabusa turbo kits they do find are single-turbo kits from
other makers: RCC's Stage 1 and Stage 2 (turbokits.com) and HTP
Performance's "HyperBusa". None is a twin-turbo kit, so the row is not
renamed to one of them.

Garrett: Garrett's own performance catalogue lists turbochargers,
intercoolers, wastegates and car kits. Garrett's own article on the turbo
Hayabusa says HTP "engineered and manufactured" the kit and Garrett
supplied the turbo and wastegate. No Panigale V4 turbo kit from any maker
was found.

Both rows are removed (`phantom_parts.REMOVED_PARTS`, tombstones in
`drag_specific.py`). Their entries in the October 2026 forced-induction
patch (`patch_2026_10_24_parts_data.py`) go too. Its idempotence test now
uses Velocity's Hayabusa kit.

Next in this group: Schnitzer's Hayabusa row and the "Turbo By Garrett"
ZX-14R row. Neither maker sells the kit; RCC sells a real kit for both
bikes, so they are candidates for a rename. After those: Velocity's
Stage 1 fit (listed for 1999-2014), TTS's S1000RR kit and Trask's
V-twin rows.

Code and re-pins: 484 rows with a writing, 280 marked, 517 parts.

Evidence: "phantom_parts" rows. DB: parts 337 and 339 removed. Fits
37,264 -> 37,258, parts 519 -> 517. No stock time moves: the baselines
are bit-identical and accuracy matches its baseline.

## 64. The ZX-14R turbo row is RCC's kit; Schnitzer's Hayabusa row is unverified

Section 63 removed two named turbo kits that no maker sells. This section
reads the next two. Each was searched by the audit and again by a fresh
reader.

**"Turbo By Garrett" "Garrett ZX-14R Turbo System"** (fits the Ninja
ZX-14R (2012-2023)). Garrett sells turbochargers to kit makers and no
motorcycle kit: its own performance catalogue was read in section 63, and
two searches found no Garrett ZX-14R kit. RCC Turbos' own ZX14 page
(rccturbos.com/products/current-turbo-kits/kawasaki-zx14) lists the
Kawasaki ZX14 Stage 1 Turbo System RCC-ZX14-S1 at USD 6,100 for the
2006-2026 ZX14. The July 2026 parts scrape had already named it as the
real product, built on a Garrett turbo. As with the chamber rows of
section 34, the row becomes that kit. It keeps its catalog id and fit.
Its part number (now `RCC-ZX14-S1`), maker, name, price and retailer
change, and `specifications["replaced_from"]` keeps what it was written
as. RCC prints no boost and no weight, so the row keeps the 14 psi
(0.965 bar) and +15 kg it was written with, marked unsourced. The
ZX-14R's quarter-mile time with the kit does not move. Mechanism:
`maker_boost_kits.REPLACED_BOOST_KITS` and `apply_replaced_boost_kits`
(seed hook and `patch_2026_12_16_unverified_parts.py` pass). The July
2026 scrape patch no longer reprices the row from its USD 5,800 guess
(`RENAMED_IN_CATALOG_IDS`).

**Schnitzer "Turbo Kit Hayabusa"** (fits 4 Hayabusas). No Schnitzer
Hayabusa turbo kit was found. AC Schnitzer's motorcycle range found is
BMW accessories. Schnitz Racing's products found are nitrous, fuel and
drag parts. The July 2026 scrape guessed Schnitz, but the "Stage 1 / 2 /
Ultra" names it gave are RCC's. Schnitz Racing's own site returned only
its title and AC Schnitzer's shop was not opened, so the row stays with
its fit and values, marked unverified (`unverified_parts.UNSETTLED_PARTS`).

Leads for the Hayabusa: RCC sells a Stage 1 kit for each generation.
- 1999-2007: SKU 2410, USD 4,889, a Garrett 50-trim turbo, "250 Hp on
  pump fuel", no boost printed.
- 2008-2020: the page heading was readable, but its details were not.
- 2022-on: GEN3-BUSA-TURBO, USD 5,879, "4 psi of boost as a bolt on
  kit", standalone ECU required.

The 2022-on kit prints its boost and could be added for the 2021-2024
and 25th Anniversary rows. Velocity's Stage 1 row (sold for 1999-2014)
also fits the third-generation bikes and the B-King.

Evidence key "boost_kits" ("unsettled", "replaced"). DB: part 97
rewritten, part 96 marked. Fits stay at 37,506 (after the Speed Twin,
Versys 650 and V-Strom 650 splits) and parts at 517. No stock time
moves: the baselines are bit-identical and accuracy matches its
baseline.

## 65. RCC's turbo kit for the third-generation Hayabusa

Section 64 found RCC Turbos' Stage 1 kits for each Hayabusa generation.
Only the 2022-on kit's page prints a boost, so it is the one added.

RCC's "2022+ Hayabusa Stage 1 RCC Turbo Kit" (SKU GEN3-BUSA-TURBO, USD
5,879 on turbokits.com) is a custom Garrett 50 trim turbo with a 38 mm
Tial external wastegate. It needs a standalone ECU, sold separately
(USD 3,295). The page says "we recommend only running 4 psi of boost as a
bolt on kit" and claims "230 Hp on pump fuel without any engine work".
Its contents list no intercooler. The page was read by the audit and
again by a reader given only the url.

The new row `RCC-GEN3-BUSA-S1` (`maker_boost_kits.py`) fits the
catalog's "Hayabusa (2021-2024)" and "Hayabusa 25th Anniversary (2024)"
by year overlap. It writes the printed boost, 4 psi (0.276 bar), as a
turbo with no intercooler, marked sourced (`boost_source`). The spool
time is the model's default. It writes no mass change, because the
page's "Weight 95" has no unit. The kit's price is for the kit alone.

| Bike | Gain (s) | Schnitzer row (12 psi, unverified) |
|---|---|---|
| Hayabusa (2021-2024) | 0.47 | 0.82 |
| Hayabusa 25th Anniversary (2024) | 0.61 | 1.02 |

The module's rows can now be turbos and can lack an intercooler.
Before, each row was a centrifugal supercharger with an air-to-air
intercooler.

Not added: RCC's 1999-2007 Stage 1 (SKU 2410, USD 4,889), whose page
prints no boost, and the 2008-2020 kit, whose page details could not be
read. The Velocity Stage 1 row stays as it is. Its only sources are a
forum thread behind a human check and an old news item. Velocity Racing
has no reachable shop.

Re-pins: 485 rows with a writing, 518 parts. DB: part 614 added. Fits
37,506 -> 37,508, parts 517 -> 518. No stock time moves: the baselines
are bit-identical and accuracy matches its baseline.

## 66. Trask's V-twin turbo row: the bikes Trask lists

`TRASK-VT-TURBO`, "Trask Turbo System Harley / Indian V-Twin", is a
maker-line row: a 7.5 psi turbo, a liquid intercooler and +10 kg, all
unsourced. It fitted all 23 Harley-Davidson and Indian V-twins in the
catalog from 800 to 1,950 cc. Trask's own pages were read by the audit
and again by a fresh reader:

- The systems page lists Stage 1 (from USD 6,500, 88-114 cu in and
  1200 cc motors, 8 psi) and Stage 2 (from USD 7,800, 117 cu in and
  larger). It also names Assault, OG, Fury, Assassin, Dyna, Typhoon and
  Sportster systems. It gives their fit as "all Delphi EFI H-D models
  including: 2002-2017 Twin Cams, 2017-2026 Milwaukee 8s, 2007-2022 Evo
  Sportsters".
- The Sportster kit TM-SP2207 (USD 6,500) "Fits 2007+ Harley-Davidson
  Sportster models". The systems page says it is "designed for 1200cc or
  larger models".
- Trask also has a V-Rod turbo kit page (8 lbs on pump fuel).

Following the maker-line rule:

| Bikes | Count | Fit |
|---|---|---|
| M8 Softails and Road Glide, Forty-Eight, V-Rod and V-Rod Muscle | 9 | kept, checked |
| Iron 883 | 1 | kept, unverified: "1200cc or larger" on one Trask page, "2007+ Sportster" on the other |
| Indian Scout family, FTR 1200 S, Chiefs, Challenger, Pursuit | 10 | kept, unverified: no Indian turbo kit was found, but Trask's Indian / Victory collection could not be read |
| Sportster S, Nightster, Pan America (Revolution Max) | 3 | dropped: not among the engines Trask lists |

Mechanism: `named_fitment.NAMED_FITMENT["TRASK-VT-TURBO"]` and
`fit_checks.FIT_CHECKS["TRASK-VT-TURBO"]`. The October 2026 patch's
1,950 cc cap (`patch_2026_10_24_parts_data.py`) leaves alone a Trask row
whose rule names models. The row's values stay as shipped, marked
unsourced. It is no one product, so Trask's printed 8 psi is not written.

Leads:
- Trask's Stage 1 and Stage 2 as their own rows for the M8 bikes, beside
  the Assault and Tornado rows.
- The V-Rod kit's price and years.
- Trask's Indian collection, when it can be read.

Evidence: a "named_fitment" row and the key "trask_turbo". DB: part 341
narrowed and marked. Fits 37,569 -> 37,566, parts stay at 518. No stock
time moves: the baselines are bit-identical and accuracy matches its
baseline.

## 67. The TTS supercharger row for the S 1000 RR: TTS sells no BMW kit

The last boost row named for one bike claimed "TTS Supercharger BMW
S1000RR": a "Lysholm screw" blower at 5 psi with an air-to-air
intercooler, +7.5 kg, Rs 4,50,000 from "TTS Performance Germany". It fitted
the S 1000 RR (2015-2018 and 2019-2024), M1000RR, HP4 Race and M 1000 XR,
for a simulated gain of 0.30 to 0.45 s.

TTS Performance is real. It is TTS Performance Parts Ltd of Silverstone,
UK, and it sells Rotrex centrifugal supercharger kits for motorcycles
(the "SuperBusa" is its own Hayabusa build). Two lists of its kits were
read:

- Rotrex's own page of motorcycle kits says "The MC Kits are offered by
  TTS Performance parts in UK" and names Harley-Davidson, Honda, Kawasaki,
  Suzuki, Triumph and Yamaha models. It names no BMW.
- TTS's own shop lists 19 bike kits under a menu of Harley, Hayabusa,
  Honda, Kawasaki, Triumph, Suzuki and Yamaha. It has no BMW category or
  product.

Every TTS kit is a Rotrex centrifugal unit, not a screw blower. A fresh
reader, given only the maker and bike, read TTS's home and supercharger
pages and found no S 1000 RR supercharger or turbo kit for sale from any
maker. The one S 1000 RR turbo it found was a one-off custom build.

| Row | Claimed | Fitted | Gain (s) | Finding |
|---|---|---|---|---|
| `TTS-SC-S1000RR` | TTS Supercharger BMW S1000RR, 5 psi screw, Rs 4,50,000 | S 1000 RR 2015-2018, 2019-2024, M1000RR, HP4 Race, M 1000 XR | 0.30-0.45 | TTS lists no BMW kit; no S 1000 RR kit from any maker |

The row is removed (`phantom_parts.REMOVED_PARTS`, a tombstone in
`drag_specific.py`), and its entry in the October 2026 forced-induction
patch goes too. No real kit exists for the same bike, so there is nothing
to rename it to.

Leads: TTS sells kits for catalog bikes that have no supercharger row:
the GSX-R1000 K1-K8, CBR1000RR, 2007-08 R1, ZX-14, B-King, Rocket 3,
Thruxton RS, M8 Touring and Softail, and V-Rod. The shop prints prices,
but no boost or weight was read. Those would be new rows, after the
nitrous rows are checked.

Code and re-pins: 484 rows with a writing, 279 marked, 517 parts.

Evidence: a "phantom_parts" row. DB: part 340 removed. Fits 37,625 ->
37,620 (on main after the XSR700 split), parts 518 -> 517. No stock time moves: the baselines are
bit-identical and accuracy matches its baseline.

## 68. Holley's "Sniper" Hayabusa nitrous row: Sniper kits are car kits

This section starts on the nitrous rows that the boost rows came in with.
The first is `HOLLEY-SNIPER-75-GSXR`, "Holley Sniper 75-Shot Hayabusa
Direct": a 75 hp direct-port shot with a 2.5 kg bottle, +5.8 kg, Rs 65,000.
It fitted the four Hayabusas, for a simulated gain of 0.47 to 0.62 s.

Holley sells nitrous under its NOS brand. NOS's "Sniper" kits are car kits:

- 07001NOS is a plate kit for square-bore four-barrel carburettors (JEGS:
  "Semi Universal", 100-150 hp).
- 07006NOS is one of the "8 cylinder Multi-Fit Sniper Wet EFI nitrous kits".

NOS's motorcycle kit for big fours is 03008NOS, "Four-cylinder, Four stroke
engines over 700cc, includes 2 lb blue bottle". It is a wet fogger kit with
36, 48, 60 and 68 hp jets and a 125 hp maximum, and it names no bike. A fresh
reader, given only the maker and product, found the same: no Sniper kit and
no Holley or NOS kit for a motorcycle by name.

| Row | Claimed | Fitted | Gain (s) | Finding |
|---|---|---|---|---|
| `HOLLEY-SNIPER-75-GSXR` | Holley Sniper 75-Shot Hayabusa Direct, Rs 65,000 | Hayabusa Gen1, 2008-2012, 2021-2024, 25th Anniversary | 0.47-0.62 | NOS Sniper kits are car kits; no Hayabusa kit |

The row is removed (`phantom_parts.REMOVED_PARTS`, a tombstone in
`drag_specific.py`). Its entry in the December nitrous-model patch
(`patch_2026_12_15_mod_physics.py`) goes too. It is not renamed to 03008NOS:
`NOS-WET-60-LITRE` already stands for that kit on all four Hayabusas, and a
bike gets one row per real product.

Leads for the other nitrous rows:
- The NOS 20-shot "commuter" and 40-shot "mid-size" rows: NOS's motorcycle
  line is sold by engine type, and only the four-cylinder kit was read.
- ZEX's dry 30-shot "Sport 400-600": ZEX's sportbike kit pages did not load.
- Nitrous Express's "Wet 50-Shot R1 Kit": Nitrous Express sells four-cylinder
  sportbike kits (62000, dry, "ANY Sportbike air lid") and Hayabusa spray
  bars (62201). No R1-named wet kit was found yet.
- Schnitz's "Indian Market Kit": Schnitz Racing's own site could not be read.

Code and re-pins: 483 rows with a writing, 278 marked, 516 parts, 16
nitrous kits (`test_nitrous_window`). The optimizer swap-repair test's
pool takes NOS's litre kit (331) in place of the removed row.

Evidence: a "phantom_parts" row. DB: part 333 removed. Fits 37,620 ->
37,616, parts 517 -> 516. No stock time moves: the baselines are
bit-identical and accuracy matches its baseline.

## 69. Two nitrous kits named for a bike or a market that no maker sells

| Row | Claimed | Fitted | Gain (s) | Finding |
|---|---|---|---|---|
| `NX-WET-50-R1` | Nitrous Express Wet 50-Shot R1 Kit, Rs 42,000 | YZF-R1 1998-2019, R1M | 0.28-0.52 | Nitrous Express names no R1 kit |
| `SCHNITZ-NX-50-INDIA` | Schnitz Racing NX 50-Shot Indian Market Kit, Rs 38,000 | Royal Enfield 650 twins, YZF-R3, MT-03, RD350, RD400 | 2.37-3.41 | Schnitz sells Nitrous Express and MPS kits only |

**Nitrous Express R1 kit.** Nitrous Express's own motorcycle pages list 20
kits. Only three name a bike: the 2008-on Hayabusa and the ZX-14 (billet
spray bars) and the 2001-on Harley Softail (dry plate). The rest are sold by
cylinder count, such as the four-cylinder dry kit 62000, which fits "any
Sportbike air lid" with jets from 15 to 200 hp. A fresh reader found no R1
kit either. Two rows already stand for Nitrous Express's four-cylinder kits
(`NX-20-WET` and `NX-40-DRY`), and both fit every R1 that this row fitted.
A bike gets one row per real product, so the row is removed, not renamed.

**Schnitz "Indian Market Kit".** Schnitz Racing's home page returns only its
title. Its store's nitrous-kit page was read whole and lists thirteen kits.
Nine are Nitrous Express wet kits sold by cylinder count or engine type, and
four are MPS Spyder dry kits for the ZX-10R, ZX-14R, GSX-R and Hayabusa.
There is no Schnitz-made kit and nothing for the Royal Enfield, Hero, Bajaj,
TVS or R3. A fresh reader found the same brands and no Indian-market kit.
The row's 2.4-3.4 s gains were among the largest of any part.

Both rows are removed (`phantom_parts.REMOVED_PARTS`, tombstones in
`drag_specific.py`), and so are their entries in the December nitrous-model
patch.

## 70. NOS's and ZEX's nitrous rows are the kits those makers sell

Three nitrous rows name kits their makers do not sell: a NOS "commuter" kit,
a NOS "mid-size" kit and a ZEX "Sport 400-600" kit. Each maker does sell a
real kit for some or all of the same bikes. Following the precedent of
section 64, each row becomes that kit (`maker_boost_kits.REPLACED_BOOST_KITS`).
It keeps its part number, its shot and its mass, and the maker's own number
goes in the specifications. A new `match` key narrows the fit to the engines
the maker names. A row whose kit has no USD price read keeps its shipped
price.

| Row | Now | Maker's terms | Shot kept | Fit |
|---|---|---|---|---|
| `NOS-WET-20-COMMUTER` | NOS 03001NOS Motorcycle/ATV 4-Stroke Fogger, 1 cylinder | "For Engines Over 250CC"; jets 9/12/15/17 hp, max 40; CAD 1,276.08 | 20 hp | 86 -> 18: single-cylinder four-strokes of 250 cc and up |
| `NOS-WET-40-MID` | NOS 03003NOS Motorcycle/ATV 4-Stroke Fogger, 2 cylinder | "For Engines Over 500CC"; jets 18/24/30/34 hp, max 50; USD 631.65 | 40 hp | 36 -> 25: two-cylinder four-strokes of 500 cc and up |
| `ZEX-DRY-30-SPORT` | ZEX 82080 Dry Sport EFI Sportbike system | "Fits all EFI-equipped sportbikes"; 30-60 hp; USD 497.47 | 30 hp | 20, unchanged |

Each shot lies inside the maker's printed range. The commuter row's 20 hp is
above NOS's largest included jet (17 hp) but under its 40 hp maximum, so it
stays, as the row's value. The twins under 500 cc, the singles under 250 cc,
and the two-stroke twins and triples leave: NOS's kits are for four-strokes
of those sizes. No NOS kit for three cylinders was found. The NSR250R SP no
longer needs its section 47 layout note, because no layout reaches it now.
The readings: NOS 03001NOS on jbspowercentre.com and in its manual; 03003NOS
on etektuning.com and a UK reseller; ZEX 82080 and 82239 on frsport.com. A
fresh reader confirmed each (evidence "boost_kits", "replaced").

Leads:
- New rows for kits that name catalog bikes: Nitrous Express's billet spray
  bars for the 2008-on Hayabusa (62201) and the ZX-14 (62203), and MPS Spyder
  dry kits for the ZX-10R, ZX-14R, GSX-R and Hayabusa.
- A USD price for 03001NOS.
- Whether `ZEX-50-MOTO` is ZEX's 82239 (50-200 hp, four-cylinder EFI
  sportbikes).

Code and re-pins:
- 481 rows with a writing, 276 marked, 514 parts.
- 14 nitrous kits (`test_nitrous_window`; floor 14 in `test_mod_physics`).
- The layout-proxy list and its evidence lose the NSR250R SP entry.
- `tests/test_maker_boost_kits.py` gets `TestNitrousReplaced`.
- The July 2026 scrape patch leaves row 332 alone (`RENAMED_IN_CATALOG_IDS`,
  194 USD reprices). That scrape had found ZEX's own page for a 5 lb-bottle
  variant of the same dry sportbike kit (82381, USD 499.95).

Evidence: "phantom_parts" rows for the two removals, and "boost_kits",
"replaced" rows for the three kits. DB: parts 334 and 335 removed; 329, 330
and 332 renamed, with 329 and 330 narrowed. Fits 37,616 -> 37,520, parts
516 -> 514. No stock time moves: the baselines are bit-identical and accuracy
matches its baseline.

## 71. The "Velocity Turbo" Hayabusa row is Velocity Racing's Stage I kit for the 1999-2007 bike

`VT-STAGE1-GSXR` named a "Velocity Turbo Stage 1 Hayabusa Kit": a GT2560R
turbo at 6.5 psi with an air-to-air intercooler, +8.5 kg, USD 3,795. It
fitted all five 1,299-1,341 cc Suzuki fours (the four Hayabusas and the
B-King), with gains of 0.55-0.83 s. None of those values was sourced.

No maker called "Velocity Turbo" was found. Velocity Racing did sell turbo
kits:
- A 2009 news item describes its plug-and-play "Stage 1 Turbo" on "the
  custom Garrett T-28 Turbo". The web address it gives now belongs to a
  karting team.
- Its GSX-R1000 kit was reported at 8 psi and about USD 4,000.

A fresh reader, given only the maker and the product, found the kit at a
Dutch reseller (G3 Turbo). It is the "Velocity Racing Suzuki GSXR 1300
Hayabusa (99-07) Stage I Turbo Kit", built on a custom Garrett T-28. The
page prints "6 psi boost op pomp gas" and "8 psi boost op race gas", and the
audit re-read it. The kit's contents list no intercooler, and the page
prints no price. Kits are made to order in 4-12 weeks.

The row becomes that kit, by the section 64 rule:
- **Fit:** narrowed from 5 bikes to the 1999-2007 Hayabusa (catalog
  "Hayabusa GSX1300R Gen1").
- **Boost:** the printed pump-gas 6 psi (0.414 bar), marked sourced.
- **Intercooler:** dropped. The model reads "none", which takes the full
  charge-heat penalty.
- **Spool time and mass:** kept, unsourced.
- **Price:** the shipped price stays, since none is printed.
- **Gain on the Gen1:** 0.640 -> 0.606 s.

`REPLACED_BOOST_KITS` entries may now carry `overrides`, the printed values
written over the row's (None drops a key). They may also carry `specs` and a
`sourced` list, which removes keys from the unsourced mark. The October 2026
FI patch now names the row "Velocity Racing" at 6 psi with no intercooler,
so a re-run agrees.

## 72. ZEX's "50 HP" row is its 82239 direct-port kit for four-cylinder EFI sportbikes

`ZEX-50-MOTO`, "Motorcycle 50 HP Kit", fitted every sport row from 1000 cc
(26 bikes, including V-twins, V4s, a triple and two carburetted fours).
ZEX sells no "50 HP" 1000 cc kit. Its sportbike kit from 50 hp is the
82239 EFI Sportbike Direct Port system:
- "Tunable from 50-200 additional HP".
- "Fits all 4 cyl. EFI-equipped sportbikes".
- USD 1,112.29 at frsport.com, sold out.

A fresh reader found the same kit in ZEX's 2011 catalogue and on Summit
Racing ("Works with all 4-cylinder sport bikes"). Neither search found a ZEX
50 hp 1000 cc kit, or the 35 hp "universal" kit of row `ZEX-35-UNI`.

The row becomes 82239:
- **Shot:** 50 hp kept, the bottom of the kit's range.
- **Price:** USD 1,112.29.
- **Fit:** narrowed from 26 to the 10 fuel-injected four-cylinder sport rows
  from 1000 cc. These are the four Hayabusas, the K1300S, the Ninja
  1000/1000SX/1100SX, the ZX-12R and the ZX-14R.
- **Gains:** 0.35-0.69 s.

Leads:
- `ZEX-35-UNI` ("Universal Nitrous Kit 35 HP", sport rows from 700 cc). No
  such ZEX kit was found. Its nearest real kit is 82080 (30-60 hp, all EFI
  sportbikes), which already stands as `ZEX-DRY-30-SPORT` for 20 other bikes.
  Settling it means merging the two rows, or renaming it for the bikes it
  fits.
- ZEX 82075, the 1999-2007 Hayabusa dry kit (30-60 hp), could be a new row.
- Velocity Racing's GSX-R1000 kit (8 psi, about USD 4,000 in 2009) is not
  in the catalog. Its maker no longer sells it, so it is not a row candidate.

Code and re-pins (sections 71-72):
- `tests/test_maker_boost_kits.py` gets `TestVelocityAndZex82239`.
- The July 2026 scrape patch leaves rows 336 and 141 alone
  (`RENAMED_IN_CATALOG_IDS`, 192 USD reprices).

Evidence: "boost_kits", "replaced" rows for both kits. DB: parts 336 and 141
are rewritten; fits 37,520 -> 37,500, parts 514. No stock time moves: the
baselines are bit-identical and accuracy matches its baseline.

## 73. Close-out, December 2026: what is audited and what is left

This section ends the December mod audit lane before the holidays. It is a
map for whoever picks the work up again, and it changes no data.

**Where the catalog stands** (after section 72): 514 parts, 37,500
part-bike fits. After sections 74-75: 510 parts, 37,178 fits, 477 writing
rows, 275 of them with an unsourced value. After section 76: 508 parts,
36,570 fits, 475 writing rows, 275 marked. After section 77: 506 parts,
36,084 fits, 473 writing rows, 275 marked. After section 78: 504 parts,
35,918 fits, 471 writing rows, 275 marked. After section 82: 505 parts,
34,867 fits, 472 writing rows, 255 marked.
- 481 rows write a value into the simulator. 276 of them still carry at
  least one value marked unsourced (`specifications.unsourced`, section 11).
- 14 rows carry a product mark: 12 "unverified", where the settling source
  could not be read, and 2 "listed".
- The stock reference times never moved. Every change in sections 1-72 kept
  the baselines bit-identical and accuracy at its baseline.

**What is audited:**
- **How parts reach the simulator, and the value rules** (sections 1-18):
  - the exhaust, map, filter and full-system gains are tied to makers'
    dyno tables and back-to-back tests;
  - values physics does not allow are withdrawn;
  - nitrous is armed only in the makers' window;
  - stacked parts follow the product rule.
- **Fitment** (19-24, 39-48, 53-60): bike-named rows fit the bikes their
  makers list. Generic and maker-line exhausts (600 cc, litre, sport
  slip-ons, Yoshimura, Daytona, SC-Project, Termignoni Ducati, S&S, Vance &
  Hines, Royal Enfield) are narrowed to the makers' catalogues. Extrapolated
  fits are marked rather than guessed.
- **Phantom rows** (27-38, 49-52, 61-72): rows naming products no maker
  sells are removed, or renamed to the real product for the same bikes.
  Unreadable sources leave a row marked unverified, not removed. This covers
  two-stroke parts, small-maker Indian and SE Asian exhausts, adventure and
  cruiser exhausts, every turbo and supercharger row, and the NOS, ZEX,
  Holley and Schnitz nitrous rows.

**What is left, roughly in order of payoff:**
1. **Remaining nitrous rows:** done in sections 74-75, all but
   `ZEX-35-UNI`. It matches no ZEX kit found, and its nearest kit, 82080,
   needs a fuel-injection field to fit (section 75).
2. **Trask's M8 rows:** done in section 75. Both are listed, at their
   printed prices; the Tornado's boost is not printed.
3. **Generic maker-line rows that still fit 300-400 bikes:** Rapid Bike EVO
   done in section 76 (one row, Dimsport's model list, no launch control).
   Dynojet's Power Commander done in section 77 (one PC6 row, Dynojet's
   makes, sampled dealer pages, 257 bikes unverified).
   K&N's replacement filter done in section 78 (one row, K&N's makes,
   294 bikes checked on K&N's make pages, 147 unverified).
   Left:
   - **Hyperpro** (`HPR-PROG-SPRING`, every bike from 250 cc), skipped.
     The row writes no value into the simulator (no multiplier, delta or
     override), so narrowing it moves no time and only changes the parts
     list.
   - The two Power Commander V rows (one a subset of the other).
   - The other Rapid Bike rows (`RB-RACING`, Easy, QS4), against the same
     Dimsport list.

   Narrow each to its maker's catalogue, the method of sections 42-44 and
   76-78.
4. **The 276 rows with unsourced values.** By category, the largest groups
   are exhausts 66, brakes 30, suspension 30, clutch kits 19, quickshifters
   19, batteries 19 and air filters 18. Most are mass changes or small power
   figures that no maker prints. They stay labelled as long as they are
   physically bounded (the section 11 rule).
5. **New-row leads**, which would add real kits rather than fix rows:
   - TTS Rotrex supercharger kits for catalog bikes (section 67);
   - ZEX 82075 (1999-2007 Hayabusa dry), NX billet spray bars 62201 and
     62203, and MPS Spyder kits (sections 70 and 72);
   - Trask Stage 1/2 rows for the M8 (section 66);
   - Cobra's Scout Bobber system and HPI's RS 125 kit (section 52 leads).
6. **Unverified marks to settle** if their sources become readable: Arrow
   RE 650 (arrow.it), Kraftwerks (kraftwerksusa.com), Schnitzer Hayabusa
   (schnitzracing.com), and the five Indian small-bike rows of section 51.

The working notes for every section are in the project memory files
"motoquant-mod-*", and the evidence for each changed value is in
`scripts/mod_evidence_2026_12.json`.

## 74. Nitrous Express's motorcycle catalogue, read whole

Nitrous Express's own motorcycle category was read in full: two pages, 36
kits. It names only three bikes or bike families:
- billet spray bars for the 2008-on Hayabusa and for the ZX-14;
- a dry plate kit for the 2001-up Harley Softail.

Every other kit is sold by cylinder count: Moto 4, the 2- and 4-cylinder
dry kits, and the Proton, Mainline, Piranha and SSV families. A fresh reader,
given only the maker and the products, found the same.

| Row | Claimed | What NX sells | Done | Gains (s) |
|---|---|---|---|---|
| `NX-20-WET` | "Motorcycle 20 HP Wet Kit", 114 sport rows from 600 cc | no 20 hp wet kit; wet kits by cylinder count, no shot named | removed | 0.10-0.99 |
| `NX-MICRO-15` | "Micro Bottle 15 HP Kit", 114 rows | no micro-bottle kit (smallest bottle 1.0 lb) | removed | 0.08-0.81 |
| `NX-DUAL-60` | "Dual-Stage 60 HP Kit", 19 rows from 1100 cc | no dual-stage kit | removed | 0.21-1.34 |
| `NX-60022P` | "V-Twin Piranha Wet Kit", 22 Harley-Davidson and Indian twins | 60022P is the single-nozzle Piranha "for 2-cylinder engines with a single carburetor" (Summit Racing; NX page 2, USD 1,076.16) | removed: every fitted bike is fuel injected | 0.46-2.01 |
| `NX-40-DRY` | "40 HP Dry Kit", 85 sport rows from 800 cc | 62000-1.0P "Motorcycle 4-Cylinder Dry System", "any Sportbike air lid", jets 15-200 hp, USD 457.41 | renamed; fit 85 -> 52 four-cylinder rows; shot 40 kept (between the 25 and 50 hp jets) | 0.18-0.63 |

The July 2026 scrape had already matched `NX-40-DRY` to 62000-1.0P.

`NX-62110-2.5P` is listed as sold. NX's "Dry Nitrous Plate System for
2001-Up Harley Softail" costs USD 763.20-890.61 by bottle option and is
jetted 10-50 hp; its instructions name P#62110-2.5P. The row's 30 hp and USD
811.53 lie inside those ranges, and it keeps its five M8 Softails (evidence
"boost_kits", "checked").

## 75. NOS's litre row, DynoTune's Harley kits and Trask's M8 turbos

- **`NOS-WET-60-LITRE` is NOS 03008NOS.** Section 68 found this kit:
  "Four-cylinder, Four stroke engines over 700cc", a wet fogger with jets of
  36/48/60/68 hp and a 125 hp maximum. It costs USD 1,699.95 at
  etektuning.com. The row takes its name and price and keeps its 60 hp jet.
  Its fit is limited to four-cylinder four-strokes; no three-cylinder row was
  fitted, so the 55 bikes stay.
- **`DT-HD-EFI-1B` / `DT-HD-EFI-2B` are DynoTune 602.71 / 602.72.** DynoTune's
  own pages call them dry kits, not wet. They print "This is a nitrous system
  for Harley and Victory efi motorcycles", jets of 15/30/40 hp and "up to an
  additional 80HP". The single kit is USD 349 and the twin USD 549 (list
  599). The 10 Indian rows leave each fit, and the type becomes dry. The
  twin's 50 hp is above the largest jet but under the printed 80 hp, so it
  stays as the row's value. Gains: 0.68-2.02 s (single, 11 bikes) and
  0.80-2.26 s (twin, 10 bikes).
- **`TRASK-ASSAULT-M8` is listed.** Trask's Softail and Touring "Assault Turbo
  System" pages give Stage 1 at USD 6,500 and Stage 2 at USD 7,800, M8 Gen 1
  and 2, no intercooler on the M8, and "8lbs of boost on 91 octane pump
  fuel". A reseller prints USD 6,490, 8 psi and a modified Garrett GT22. The
  row's 8 psi and USD 6,490 match print. Its specification text ("Garrett
  G-series", "ThunderMax ECM included") is wrong but writes nothing to the
  simulator.
- **`TRASK-TORNADO-M8` is listed.** The Tornado kit is TM-7600, USD 5,999.95,
  for the 2017-2025 Softail and Touring with Garrett internals, and needs a
  ThunderMax sold separately. No boost is printed, so the row's 6 psi stays
  unsourced.

Code and re-pins (sections 74-75):
- 477 rows with a writing, 275 marked, 510 parts.
- 10 nitrous kits (`test_nitrous_window`, floor 10 in `test_mod_physics`).
- 19 boost and nitrous rows in `test_fixwave_data_parts`.
- The forced-induction optimizer tests use ZEX's 82239 (141) in place of
  the dual-stage row (143).
- The July 2026 scrape patch skips 577 as removed and 99, 579 and 580 as
  renamed (188 USD reprices).
- The old patches drop the removed rows.
- `tests/test_maker_boost_kits.py` gets `TestNitrous74And75`.

DB: parts 98, 142, 143 and 577 are removed, and 99, 331, 579 and 580 are
rewritten. Fits 37,500 -> 37,178, parts 514 -> 510. No stock time moves: the
baselines are bit-identical and accuracy matches its baseline.

With this, every nitrous and boost row has been checked against its maker
except `ZEX-35-UNI`. No ZEX 35 hp "universal" kit was found; its nearest kit,
ZEX's 82080 for all EFI sportbikes, is already the row `ZEX-DRY-30-SPORT`.
Settling it means deciding which sport rows are fuel injected, which the
catalog does not record.

## 76. Rapid Bike's EVO: one row, the models Dimsport lists, no launch control

This is the first maker line of close-out item 3 (section 73). The catalog
had three rows for one product, Dimsport's Rapid Bike EVO fuel controller:

| Row | Name | Fit | Price |
|---|---|---|---|
| `RB-EVO-UNIV` (54) | "EVO Fuel Injection Controller", launch control (`staging.two_step`) | every four-stroke from 300 cc, 403 bikes | Rs 48,500 |
| `RB-EVO-EFI` (115) | "EVO EFI Tuning Module" | every four-stroke from 250 cc, 414 bikes | Rs 48,500, same BikeGear page |
| `RB-EVO` (410) | "Evo Piggyback", fuel and ignition maps, "traction_control_ready" | sport singles, twins and fours of 150-400 cc, 33 bikes | Rs 48,500 |

All three carried the same map-device factor (x1.038, section 12), so 432
bikes had the EVO and most of them had it twice or three times.

**What Dimsport sells.** Dimsport's EVO page lists:
- injection on the stock injectors (up to eight), auto-adaptive from the
  stock lambda signal;
- multiple maps and an optional quick shifter;
- "raising RPM limiter (up to 1000 rpm)" and removing the speed limiter.

It lists no launch control, ignition control or traction control. Those
are features of the Rapid Bike Racing module (launch control "requires
YOUTUNE"), which is its own row, `RB-RACING`. No module is sold as "EVO EFI
Tuning Module" or "Evo Piggyback"; dealers use such titles for the plain EVO.

Dimsport's Rapid Bike application list sells add-on modules (an EVO, EVO 2
or Easy kit, by bike) per make and model, without years:
- 31 makes, with no Harley-Davidson, Indian, Bajaj, Hero, TVS, Jawa, Yezdi,
  Hyosung, Mahindra, QJ Motor, Zontes, Benda, Bimota, Norton, BSA or EBR.
- Royal Enfield's page names only the Continental GT 500.
- MV Agusta's names only the Brutale 990 and 1090.
- Suzuki's 14 models have no Hayabusa, B-King, GSX1400, Katana or Gixxer.

A fresh reader given only the urls returned the same makes, models and
counts for all 18 pages (evidence "named_fitment", "rapid_bike_evo").

**Done:**
- `RB-EVO-EFI` and `RB-EVO` are removed as second and third rows for the
  same product (`phantom_parts.py`; one row per product per bike).
- `RB-EVO-UNIV` fits the models Dimsport names (`named_fitment.py`): 403 ->
  242 bikes. A listed model keeps every catalog generation that is fuel
  injected; the carburetted GSX-R 750 (1985-87) and VMAX 1200 go.
- Seven 249-296 cc bikes the list names join the row. These are the
  Indonesian CBR250RR (three rows), ZX-25R and R25, the Ninja 300 and the
  CRF300L Rally, which only the duplicates reached before.
- 17 bikes named only by a sibling, variant or market name are marked
  unverified (`fit_checks.py`). These include "Thruxton/Scrambler" (no
  engine size), "GB 350" for the H'ness CB350, "CMX 1100 REBEL DCT",
  "Z 1000 SX Ninja" for the Ninja 1000SX, and the Factory, SE, SP, World
  Raid, E-Clutch and Y-AMT versions.
- The EVO loses its launch control and its "launch_control" feature
  (`map_devices.UNLISTED_FEATURES`). The two-step held launch at the
  engine's peak-torque rpm, where the simulator launches anyway, so no kept
  bike's time moves.

Gains (s, the x1.038 factor on each stored config):

| | Bikes | Min | Median | Max |
|---|---|---|---|---|
| kept by `RB-EVO-UNIV` | 242 | 0.043 | 0.096 | 0.256 |
| dropped from `RB-EVO-UNIV` | 168 | 0.023 | 0.116 | 0.284 |
| `RB-EVO-EFI` (removed) | 414 | 0.023 | 0.101 | 0.284 |
| `RB-EVO` (removed) | 33 | 0.138 | 0.217 | 0.282 |

Code and re-pins:
- 475 rows with a writing (275 marked, unchanged); 508 parts.
- 44 engine-map rows (`test_map_devices`).
- The July 2026 scrape patch skips 115 and 410 as removed (69 INR reprices).
- `TestTwoStepHoldRpm` keeps its guard on the EVO row with a two-step put
  back, since no catalog row now carries a bare two-step.
- `test_phantom_parts` matches whole part numbers (`RB-EVO` is gone,
  `RB-EVO-UNIV` stays).
- New `tests/test_rapid_bike_evo.py`.

DB: parts 115 and 410 are removed and 54 is rewritten. Fits 37,178 ->
36,570, parts 510 -> 508. The baselines are bit-identical and accuracy
matches its baseline.

Leads:
- Dimsport's per-model pages (years, and EVO vs EVO 2 vs Easy part
  numbers) were not read.
- The same list would narrow `RB-RACING` (67 sport fours and V4s, including
  Hayabusas and MV Agusta F3/F4s), `RBE-M1KRR-EASY` and `RB-QS4-USB`.

## 77. Dynojet's Power Commander: one PC6 row, the makes Dynojet serves, sampled by bike

This is the second maker line of close-out item 3 (section 73). Dynojet's
fuel controller had three rows that overlapped:

| Row | Name | Fit | Price |
|---|---|---|---|
| `DJ-PCVI-S1` (49) | "Power Commander PCVI Stage 1 Universal" | every four-stroke from 400 cc, 357 bikes | Rs 17,800, a PCV dealer page |
| `DJ-PCVI-S2` (50) | "Power Commander PCVI Stage 2 Universal" | the same 357 bikes | Rs 17,800, the same page |
| `DJ-PC6` (408) | "Power Commander 6 (PC6)", fuel and ignition maps, "launch_control" | I4/V4 sport and naked bikes of 400-1100 cc, 108 bikes | USD 449.99 |

All three carried the map-device factor (x1.038, section 12). So 357
bikes had the Power Commander two or three times.

**What Dynojet sells.** Its current fuel controller is the Power
Commander 6, sold per bike. Dealer pages are named
"dynojet-power-commander-6-<make>-<model>-<years>" (RevZilla, J&P Cycles,
Cycle Gear). Dynojet sells no "PCVI" and no Power Commander "stages". The
PCVI rows' price and page are a Power Commander V's.
- fortnine's PC6 page: "fuel injection tuning device", fuel and timing
  "(where applicable)", pairs with the Autotune, Quickshifter or POD-300.
  It lists 24 makes and no launch control.
- Dynojet's own brand list (dynojet.com/parts, 37 brands) has no QJ Motor,
  Norton, Benda, Hero, BSA or Zontes. Benelli, Bimota, Buell, EBR, Hyosung
  and Kove are on it, but not on fortnine's PC6 list.

A fresh reader given only the urls returned the same brand list, the same
fortnine text and makes, and confirmed 72 of the 73 sampled dealer pages.
The YZF-R6 2006-2007 page now serves a category page (evidence
"named_fitment", "dynojet_pc6").

**Done:**
- `DJ-PCVI-S1` and `DJ-PCVI-S2` are removed (`phantom_parts.py`). No such
  product is sold; they were copies of the PC6.
- `DJ-PC6` takes their bikes through a models list (`named_fitment.py`):
  108 -> 336 bikes. Two groups go:
  - the six makes absent from Dynojet's brand list (10 bikes, including
    the QJ Motor SRKs the old rule reached);
  - eleven carburetted bikes (CBR900RR 1992-99, RC30, CBR1100XX 1997-98,
    ZX-7R, both ZX-9Rs, ZRX1200R, FZR1000 EXUP, VMAX 1200, GSX-R 750
    1985-87), since a fuel-injection tuner cannot fit them.
- 79 bikes are checked: a sampled dealer PC6 page names the model with
  years overlapping the catalog row (evidence `dealer_pages`). The other
  257 are extrapolated from the make and marked unverified (`fit_checks.py`).
  A page naming only a variant (V-Strom 1050 XT, Hypermotard 950 SP, 996
  S/SPS) does not check the base model.
- The PC6 loses its "launch_control" feature
  (`map_devices.UNLISTED_FEATURES`); no listing read names it. It set no
  override, so no time moves.

Gains (s, the x1.038 factor on each stored config):

| | Bikes | Min | Median | Max |
|---|---|---|---|---|
| kept by `DJ-PC6` | 336 | 0.023 | 0.094 | 0.252 |
| lost every Dynojet row | 21 | 0.067 | 0.101 | 0.258 |
| `DJ-PCVI-S1`/`S2` (removed) | 357 | 0.023 | 0.094 | 0.258 |

The PC6 had the same factor before and after, so no kept bike's gain
changed.

Code and re-pins:
- 473 rows with a writing (275 marked, unchanged); 506 parts.
- 42 engine-map rows; 31 generic power rows.
- The July 2026 scrape patch skips 49 and 50 as removed (67 INR reprices).
- Optimizer, outlaw and quick-sim tests that used parts 49/50 now use 408.
- New `tests/test_dynojet_pc6.py`.

DB: parts 49 and 50 are removed and 408 is rewritten. Fits 36,570 ->
36,084, parts 508 -> 506. The baselines are bit-identical and accuracy
matches its baseline.

Leads:
- `DJ-PCV-ENTRY` (I2 300-500 cc, 25 bikes) is a subset of `DJ-PCV-SMALL`.
  These are two Power Commander V rows on the same bikes, and Dynojet now
  sells the PC6 for some of them (G310R, KTM 390, Ninja 400/500).
- `DJ-AUTOTUNE` and `DJ-PCQS` (every four-stroke from 600 cc) are PC6
  accessories, so their fit could follow `DJ-PC6`'s.
- The 257 unverified bikes would each need a per-bike PC6 search. Harley's
  PC6 is sold "for Harley" without a model list in the sample.

## 78. K&N's replacement air filter: one row, the makes K&N lists, read by make page

This is the third maker line of close-out item 3 (section 73). K&N's
motorcycle filter had three generic rows, all typed as drop-in filters
(the x1.015 class, section 14):

| Row | Name | Fit | Price |
|---|---|---|---|
| `KN-DROP` (87) | "Drop-In Air Filter" | every bike from 300 cc, 412 bikes | Rs 3,790 |
| `KN-CRUISE` (91) | "Cruiser Air Filter" | every cruiser, 48 bikes | Rs 7,200 |
| `AF-KN-SM` (230) | "Replacement Air Filter Indian 150-400" | four-strokes of 145-400 cc, 147 bikes | Rs 4,300 |

Together they reached 512 bikes. 14 of those also had a bike-named K&N
row (`KAN-R15V4-RF`, `KAN-RE650-RF`, `KAN-CB300R-AF`, `KAN-ZX10R-AF`), so
they had the same product twice.

**What K&N sells.** K&N sells one "Replacement Air Filter" per bike,
with part numbers by make (HA-, KA-, SU-, YA-, HD-, RO-, BA-, KT-).
- There is no "Cruiser Air Filter". On knfilters.com, "V-Twin & Cruiser"
  is a category, and the filters in it are per-bike parts such as HD-0910
  and HD-9608.
- There is no "Indian 150-400" range either. Indian-market bikes have
  per-bike filters (BA-3717 for the Dominar 400, KT-1217 for the KTM
  125/250/390 Duke, RO-3522 for the Meteor and Classic 350), and Indian
  dealers list them per bike.
- K&N's manufacturer list (knfilters.com/air-filters/search-by-manufacturer,
  stored copy of 26 Oct 2026) has 18 of the catalog's makes. Benelli, Hero,
  Hyosung, Jawa, Kove, Mahindra, MV Agusta, QJ Motor, TVS, Yezdi, Zontes,
  Benda, BSA, Bimota and EBR are not on it.

A fresh reader given only the url returned the same list. A second fresh
reader searched for both product names and found neither (evidence
"phantom_parts").

**Done:**
- `KN-CRUISE` and `AF-KN-SM` are removed (`phantom_parts.py`). They were
  copies of K&N's per-bike filter under names K&N does not sell.
- `KN-DROP` takes the bikes of all three rows through a models list
  (`named_fitment.py`): 412 -> 441 bikes. Two groups go:
  - 57 bikes of the 15 makes K&N does not list;
  - 14 bikes a bike-named K&N row already fits (one row per product per
    bike).

  It gains 77 bikes that only the removed rows reached: bikes under 300
  cc, and cruisers.
- Each of the 441 models was checked against K&N's make page
  (knfilters.com/air-filters/<make>) by two readers working blind to each
  other. Reader 1 used .com, and .ca for BMW. Reader 2 used .co.uk and could
  not load BMW. Results:

  | Reader 1 | Reader 2 | Models |
  |---|---|---|
  | listed | listed | 294 |
  | not listed | not listed | 83 |
  | listed | unread (BMW) | 27 |
  | variant | variant | 23 |
  | variant | listed | 6 |
  | variant | not listed | 4 |
  | not listed | variant | 3 |
  | not listed | listed | 1 |

  The 294 found by both are checked (`fit_checks.py`). The other 147 stay
  fitted and are marked unverified.

  Bikes both readers missed are not removed. The make pages list several
  hundred models, and the readers read them through a summarising tool.
  Some misses have K&N filters at dealers: the TL1000R has SU-0015, and
  the Ninja H2 SX has a page on knfilters.co.uk. A miss is therefore not a
  reachable source showing absence.

Gains (s, the drop-in factor on each stored config):

| | Bikes | Min | Median | Max |
|---|---|---|---|---|
| kept by `KN-DROP` | 441 | 0.009 | 0.046 | 0.127 |
| lost every generic K&N row | 71 | 0.019 | 0.084 | 0.110 |
| `KN-CRUISE` (removed) | 48 | 0.030 | 0.080 | 0.114 |
| `AF-KN-SM` (removed) | 147 | 0.056 | 0.096 | 0.127 |

All three rows carried the same factor, so no kept bike's best K&N gain
changed. The 71 bikes that lost every generic row include the 14 that keep
their bike-named K&N filter. The other 57 keep the other makers' generic
filters.

Code and re-pins:
- 471 rows with a writing (275 marked, unchanged); 504 parts; 20 drop-in
  filter rows; 28 generic power rows.
- The July 2026 scrape patch skips 91 and 230 as removed (66 INR
  reprices). The July 2026 catalog-integrity test drops the Indian 150-400
  filter from its stroke-gated list.
- The optimizer swap-repair case on the Interceptor 650 now uses K&N's own
  Interceptor filter (485, RO-6518), with the budget raised by the Rs 3,010
  price difference.
- `tests/test_named_fitment.py` pins the 48 bikes `KN-DROP` lost and the 77
  it gained.

DB: parts 91 and 230 are removed and 87 is rewritten. Fits 36,084 ->
35,918, parts 506 -> 504. The baselines are bit-identical and accuracy
matches its baseline.

Leads:
- The 83 models both readers missed. A per-model search
  (knfilters.com/air-filters/<make>/<model>) would settle each one.
- BMW was read once; a second read of its make page would check 27 bikes.
- Hyperpro (`HPR-PROG-SPRING`) is skipped. It writes no value into the
  simulator, so narrowing it moves no time.

## 79. Five full systems' mass changes: the seed now gives what ships

The codebase audit's fresh-build test (`tests/test_fresh_build_reproduces_catalog.py`,
audit report 2026-12-22, row "part physics values") found five full systems
whose mass change in the shipped database is exactly 0.5 kg away from what
a build from scratch gives. The cause is two estimates of the stock system
weight:
- The seed's formula takes a flat stock weight: 10.5 kg for a full system
  and 14 kg for a cruiser system. It subtracts the part's weight and clamps
  the result to 1-8 kg.
- The June 2026 fitment patch (`patch_2026_06_11_parts_fitment.py`, step P)
  wrote per-row values with a stock weight per class: a 600 cc four ~10 kg,
  the Hayabusa ~11 kg, and the Vance & Hines cruiser 2-into-1 ~14.5 kg. Its
  values are the ones that ship.

| Row | Part weight | Seed formula | Shipped |
|---|---|---|---|
| `YO-R77-600-SS` | 5.2 | -5.3 | -4.8 |
| `AK-600-FS-TI` | 3.8 | -6.7 | -6.2 |
| `YO-HAYA-R77-TI` | 3.8 | -6.7 | -7.2 |
| `AR-HAYA-PR-TI` | 4.1 | -6.4 | -6.9 |
| `VH-HO-2IN1` | 7.2 | -6.8 | -7.3 |

None of these stock weights is printed by a maker, and every one of these
mass changes is already marked unsourced (section 11). So neither number is
better sourced than the other. The per-class figures are the more specific
estimate, and they are what users and the accuracy figures have been using,
so they stay.

**Done:** the seed takes the June stock weights for these five rows
(`seed.py`, `_STOCK_SYSTEM_KG`). The fresh-build test's open set
`PART_MASS_OPEN` is now empty, so any new difference fails. No database
value changes, so no time moves.

Lead: a maker that prints both the system weight and the stock weight
(Akrapovič's product pages give "weight vs stock" for some bikes) would let
these become sourced values.

## 80. The 473 unverified fits, read again one by one

Sections 42-46, 55-60, 66 and 76-78 kept 473 part and bike pairs on 22 rows
that no page read had named, marked unverified. Each has now been read
again, bike by bike: the maker's own model list or product page first, then
dealers, with the url, the page's words and the years written down
(`scripts/mod_fitment_reads_2026_12.json`). The audit opened five of the
cited pages itself (Termignoni's Ducati list, Dynojet's Indian index, Trask's
turbo page, K&N UK's Ducati list, M4's 2020 S 1000 RR page) and found the
same 16, 58, 250 and 3 entries and the same wording.

The rule for each pair:
- **Checked**: a maker's or a dealer's page names the bike for that part,
  with years overlapping the catalog row. 185 pairs. For 86 of them the page
  covers only part of the row's years; the years are in the reads file.
- **Dropped**: the list that would show the bike was read and it is not
  there, and a separate search for a dealer page naming it found none.
  236 pairs.
- **Still unverified**: 52 pairs, each with its reason in `fit_checks.py`. A
  dealer names the bike against the maker's list; or only the plain model
  is listed, for the same years; or the listing stops a year short; or the
  list that would show it could not be read.

| Row | Unverified before | Checked | Kept unverified | Dropped | Fits |
|---|---|---|---|---|---|
| `DJ-PC6` Dynojet Power Commander 6 | 257 | 117 | 18 | 122 | 336 -> 214 |
| `KN-DROP` K&N replacement filter | 147 | 55 | 6 | 86 | 441 -> 355 |
| `RB-EVO-UNIV` Rapid Bike EVO | 17 | 2 | 6 | 9 | 242 -> 233 |
| `TRASK-VT-TURBO` | 11 | 0 | 0 | 11 | 20 -> 9 |
| `TERM-TI-FS` Termignoni, Ducati | 10 | 2 | 4 | 4 | 30 -> 26 |
| `DAY-TPS-150` | 5 | 1 | 4 | 0 | 8 |
| `LV-1K-SLIP` | 4 | 2 | 2 | 0 | 23 |
| `AK-SLIP-TI-S` | 3 | 3 | 0 | 0 | 57 |
| `AK-1K-FS-TI` | 2 | 0 | 0 | 2 | 24 -> 22 |
| `M4-GP-1K-TI` | 2 | 0 | 1 | 1 | 7 -> 6 |
| `TBR-M1-SS` | 2 | 1 | 0 | 1 | 18 -> 17 |
| `LV-R6-SLIP`, `YO-HAYA-R77-TI` | 1 each | 1 each | 0 | 0 | 12, 4 |
| `SS-GN-CRUISE`, `TBR-M2-1K-SO` | 2 each | 0 | 2 each | 0 | 3, 25 |
| `AR-SLIP-1K-TI`, `LV-10-TI-S`, `SAS-LRST-SLP`, `SCP-M02-38C`, `SCP-SC1R-MV-B3`, `TBR-M2-CBR600`, `VH-HO-2IN1` | 1 each | 0 | 1 each | 0 | unchanged |

What the lists show:
- **Dynojet** lists something else for 25 of the dropped bikes: a Power Vision
  for 13 (late Harley-Davidsons, Hondas and CFMotos, two Indians) and a Power
  Commander V or III, often discontinued, for 12 (the Buell 1125R, the 1098,
  the B-King). It has no PC6 for any catalog Bimota, Buell, EBR, Hyosung or Moto Guzzi.
- **K&N**'s US, UK and Chile sites list the same models; the 86 are on none
  of those read.
- **Dimsport** gives the 2025 RS 660 and Tuono V4, the Rebel 1100, the H'ness
  (as the GB 350) and the CBR650R E-Clutch its Smart2, and the V-Strom 1050
  its Easy, not the EVO.
- **Trask**'s turbo page names no Indian, and its Sportster kit is "designed
  for 1200cc or larger models", so the Iron 883 goes too.
- **Termignoni** lists 16 Ducati models, none of them the four dropped. The
  Multistrada V4 RS's racing system is Akrapovič's. The DesertX's 96482052AA,
  which section 60 took for a silencer, is Ducati's "Racing complete exhaust
  system", made by Termignoni. The row's rule now names its bikes.

No dropped bike is left without a part of the same kind: every one keeps a
fuel tuner, an air filter, an exhaust or a turbo kit of another maker
(`tests/test_fitment_reads_2026_12.py`). No part's value changes, so no
kept build's time moves.

The Cycle World 1098S build test (section 15) used the PC6 as the stand-in
for Ducati's kit ECU chip; Dynojet makes none for the 1098, so the stand-in
is now the Rapid Bike EVO, which Dimsport lists for it. The planner skips
either one for the exhaust's own map, so the result is the same.

DB: eight rows' rules and 13 rows' marks. Fits 35,918 -> 35,682, parts 504.
The baselines are bit-identical and accuracy matches its baseline.

Leads:
- Dynojet Power Vision 3 / 4 as its own row for the bikes it is sold for.
- Rapid Bike Smart2 and Easy as their own rows.
- The Trask row's name still says "Harley / Indian"; section 82 settles it
  with the row's boost figure.

## 81. Batteries sold by case size: the bikes that carry the size, the weight they save

A lithium battery replaces one lead-acid case size, and it saves that
battery's weight less its own. Eleven rows named a size or a bike, fitted
every bike of an engine class and wrote an unsourced saving. Shorai's
LFX21A6 fitted 67 fours; none carries a battery that size, and the 3.2 kg it
took off a 2015 R1 is more than the R1's own battery weighs (2.1 kg).

Two sources settle such a row, each read twice
(`scripts/mod_evidence_2026_12.json`, "battery_fit"):
- **Which bikes**: Yuasa's 2023 application guide prints the stock battery
  by model and year. A bike redesigned after 2022 is left out.
- **How much**: the maker's page prints the lithium battery's weight, Yuasa's
  catalogue the lead-acid one's (with acid).

| Row | Replaces (kg) | Its weight | Fits | Mass change was | is |
|---|---|---|---|---|---|
| `SH-LFX09A2` Shorai LFX09A2-BS12 | YTX7A-BS (2.6) | 0.6 | 74 -> 1 (KLX 230) | -2.2 | -2.0 |
| `SH-LFX14A5` Shorai LFX14A5-BS12 | YTX14AH-BS (4.9) | 1.1 | 35 -> 1 (Indian Scout) | -2.8 | -3.8 |
| `SH-LFX21A6` Shorai LFX21A6-BS12 | YTX20CH-BS (6.1) | 1.4 | 67 -> 1 (Rocket 3 R) | -3.2 | -4.7 |
| `EX-ETX36A` EarthX ETX36C | YTX20CH-BS (6.1) | 1.8 | 4 -> 1 (Rocket 3 R) | -3.9 | -4.3 |
| `AG-ATX12` Antigravity ATX12-RS | YTX12-BS (4.2) | 1.2 | 30 -> 14 | -3.2 | -3.0 |
| `AG-ATX20` Antigravity ATX20-RS | YTX20HL-BS (6.3) | 1.7 | 62 -> 1 (V-Rod Muscle) | -3.8 | -4.6 |
| `AG-ATX30` Antigravity ATX30-HD | YIX30L (9.9) | 3.5 | 283 -> 1 (Road Glide) | -2.2 | -6.4 |
| `SHR-HAYABUSA-LFX` Shorai LFX14A1-BS12 | YT12A-BS (3.5) | 0.9 | 1 (1999-2007) | -2.85 | -2.6 |
| `SHR-PANIV4R-LFX` Shorai LFX14A2-BS12 | YT9B-BS (3.4) | 0.7 | 2 -> 1 (Panigale V4 2018-2024) | -2.1 | -2.7 |
| `AGV-R1-RESTART` Antigravity ATZ10-RS | YTZ10S (3.2) | 1.2 | 7 -> 4 (R1 2004-2014) | -2.2 | -2.0 |
| `AGV-R1-AT12BS` Antigravity AT12-BS-RS (new) | YT12B-BS (4.1) | 1.1 | 1 (R1 2002-2003) | | -3.0 |
| `AGV-R1-ATZ7` Antigravity ATZ7-RS (new) | YTZ7S (2.1) | 0.6 | 2 (R1 2015-2019, R1M) | | -1.5 |
| `EXD-RE650-IND` Exide Xplore XLTX14 | YTX14-BS (4.6) | 5.0 | 6 -> 2 (Interceptor / Continental GT 650) | +0.85 | +0.4 |

What the pages corrected:
- Antigravity's ATX30-HD has no RE-START function and costs USD 629.99; the
  ATX30-RS is another, lighter battery. EarthX lists an ETX36C and an ETX36D
  and no ETX36A.
- Antigravity advises against its RE-START batteries on V-twins over 103
  cubic inches, so `AG-ATX20` skips the big twins with a 20 Ah battery.
- Shorai's Panigale battery goes on the V4. Ducati's V4 R has a lithium
  battery as standard, so the row named for it saved nothing there.
- Yamaha has given the R1 three battery sizes, so one row becomes three.

**Two rows removed.** Amaron's "Li-Ion Hi-Performance" (134 bikes) and
"Lithium LFP Battery 150-400cc Indian" (140 bikes): Amaron's two-wheeler
page, read twice, has one range, the lead-acid PRO RIDER, and a second
search found no Amaron lithium battery on any dealer's page.

No bike is left without a battery to choose
(`tests/test_battery_fit.py`). The bikes a size row no longer fits keep the
range rows (Shorai LFX Sport, SSB Ultra, Antigravity small-case, Ballistic
EVO3), whose savings stay marked unsourced.

A battery is worth hundredths: the Rocket 3 R gains 0.022 s (was 0.015), the
Road Glide 0.063 s (0.022), the 2015 R1 0.002 s (0.004).

Leads:
- The range rows save more than the stock battery weighs on bikes with a
  YTZ7S (2.1 kg) or smaller. Section 87 takes that saving out and adds a row
  per stock size instead.

## 82. Values their makers print: seven weights, two power gains, three boosts, two shift kits

A search for all 385 unsourced values found a published figure for 36.
The audit opened each page again before writing its value; the other 349 stay
marked unsourced (`specifications["unsourced"]`). The batteries among the 36
are section 81's.

**Weights** (`printed_weights.py`):

| Row | Page prints | Mass change was | is |
|---|---|---|---|
| `LV-14444E` LeoVince, 800NK | 2.55 kg, 0.35 kg under the OEM | -2.5 | -0.35 |
| `MISTRAL-V85TT-E5` Mistral, V85 TT | 2.3 kg under the original | -2.0 | -2.3 |
| `REM-R1250GS-SLP` Remus, R 1250 GS | 2 lb saved | -2.5 | -0.9 |
| `TBR-S1R-R3` Two Brothers, R3 / MT-03 | 6 lb stock, 3.25 lb | -2.5 | -1.2 |
| `YOSH-19450BP520` Yoshimura, 450NK / 450SR | 8.4 lb stock, 4.7 lb | -2.0 | -1.7 |
| `ZTPH502SSR` Zard, Rocket 3 R | 5.5 kg, 7 kg saved | -8.0 | -7.0 |
| `YOSH-11211AP520` Yoshimura AT2, Hayabusa 2021 on (new) | 42.8 lb stock, 14.3 lb | -7.2 | -12.9 |

LeoVince's row had taken the silencer's own weight for its saving. Zard's
kit "does not fit with E5+ models", so it leaves the 2024 Rocket 3 Storm R,
for which Zard sells another.

**Power.** Two dealers print Arrow's figures for the V-Strom 650 silencer:
+3.5 hp and +2.35 Nm (was +3.2 and +2.0, unsourced). Yoshimura prints "almost
4%" power and "over 2%" torque for its AT2 full system on the 2021-on
Hayabusa, so that system is a row of its own, and the row that stands for
Yoshimura's other Hayabusa systems keeps the 1999-2020 bikes.

**Boost.** RCC's Stage 1 kit for the 2012-on ZX-14R runs 4 psi with no
intercooler, on a stock engine. The row wrote 14 psi and an intercooler, both
carried over from the kit it replaced (section 64). Its gain falls from
0.714 s to 0.438 s. Trask presets its two Harley turbos at 8 psi: the M8
Assault already wrote that, the V-twin system wrote 7.5 psi. The latter's
name drops "Indian" (section 80).

**Air shifters.** MPS prints how long its boxes cut the engine: 60 ms on the
button kit, 75 ms to start with on the automatic, never under 50. The rows
wrote 55 and 40 ms for the whole shift. A shift cannot be shorter than the
cut, so they now write the cut. The rest of the shift is not published and
the values stay marked.

Simulated gain, before and after:

| Part | Bike | was (s) | is (s) |
|---|---|---|---|
| RCC Stage 1 turbo | Ninja ZX-14R (2012-2023) | 0.714 | 0.438 |
| Trask V-twin turbo | Fat Bob 114 | 1.400 | 1.451 |
| MPS automatic air shifter | Hayabusa Gen1 | 0.111 | 0.072 |
| MPS button air shifter | Hayabusa Gen1 | 0.094 | 0.089 |
| Yoshimura full system | Hayabusa (2021-2024) | 0.168 | 0.141 |
| Two Brothers S1R | YZF-R3 | 0.305 | 0.284 |
| LeoVince LV One | 800NK | 0.036 | 0.021 |
| Arrow silencer | V-Strom 650 | 0.142 | 0.154 |
| Remus slip-on | R 1250 GS | 0.031 | 0.022 |

DB: parts 504 -> 505, fits 35,682 -> 34,867. 472 rows write a value, 255 of
them marked (was 275). Stock bikes do not move: the baselines are
bit-identical and accuracy matches its baseline.

Printed but not used:
- Two Brothers' Vulcan S system, +6.24 hp: the page still does not say if a
  fuel tune was fitted (section 30).
- TYGA's RGV250 exhausts, +4.7 hp: only in a chart image, read once. The
  row's +8 hp stays marked.
- Yoshimura's R-77 600 row and five more maker-line rows: the maker prints a
  saving per bike and the row writes one for all.
- MPS's RSR module: 0 to 150 ms with no setting printed.
- DNA's Stage 2 kit and Galfer's Wave rotor: one bike each, close to what
  the rows write.

## 83. 35 rows their makers do not sell, thirteen that stay unverified

The Duet reads for task 4 could not find 81 rows' products under the names
they carry. The audit searched each a second time. A row goes only when a
source that would show the product was read and does not show it, and a second
search found none either (the rule of section 51). Each row's reads are in
`scripts/mod_evidence_2026_12.json`, "phantom_parts" and "product_leads".

**Removed** (`phantom_parts.py`):

| Kind | Rows |
|---|---|
| Second row for one product | `TRG-R1-QS`, `TL-QS3-BD` (Translogic sells one quickshifter, row `TL-INTELLI-I4`); `DJ-QEM-I4` (`DJ-PCQS`); `HT-IO-HAYABUSA-QS` (`HEALTECH-IQSE1-I4`) |
| Quickshifters | `TRG-M1KRR-QS`, `TL-INT-SEA`, `DJ-QEM-ENTRY`, `QS-BON-10` |
| Clutches | `EBC-CARBON`, `BAR-PANIV4R-SIN`, `HN-BILLET-1K`, `HINSON-BTL-KTM-390` |
| Exhausts | `HPC-M1KRR-SLP`, `VH-ELIM-X440`, `AR-RE650-FS` |
| Suspension | `KT-35R-COIL`, `KYB-GSXR1K-REAR`, `SHW-RE650-REAR`, `AND-PANIV4R-REAR`, `GF-LOWER-KIT` |
| Fuel | `ARO-GSXR1K-RAIL`, `BSH-PANIV4R-PUMP`, `BSH-R1-PUMP`, `RAD-HAYABUSA-REG`, `RAD-M1KRR-REG` |
| Brakes, chain, bodywork | `BYB-HAYABUSA-330`, `GLF-M1KRR-280`, `IRC-520-120-PS`, `CBN-CF-RC390` |
| Wheelie bars | `BR-DRAG-14`, `SCH-WB-6IN`, `VD-WB-4IN` |
| Air filter and reeds | `DNA-STAGE2-I4`, `BAR-REED-RX`, `MT-VF3-GP250` |

Three of these had been kept as unverified because the maker's own catalogue
could not be read (sections 52 and 54). The Duet reads opened them: Arrow's
brand list has no Royal Enfield, Barikit's 2023 catalogue has no RX100 or
RX135 reed, and none of Moto Tassinari's VForce3 pages for Honda and Suzuki
names the NSR250 or RGV250.

What the removals leave without a choice: 38 bikes of about 150 cc have no
quickshifter, 42 sport bikes no lowering kit, and the RX100 no reed kit.
Every bike keeps at least one exhaust, clutch and brake option it had before.

**Unverified** (`unverified_parts.py`, `UNSETTLED_PARTS`): `SLX-NS200-ORG`,
`SLX-RE650-ORG`, `PCR-PANIV4R-AF`, `YSS-APACHE310-REAR`, `KYB-NS200-REAR`,
`NSF-PANIV4R-QS`, `GPTECH-QS-V4`, `SPE-GSXR1K-QS`, `HM-QS-VT`,
`FCC-TD-RE650`, `MR-DRAG-VALVE`, `HDM-SKID-ADV` and `LIP-520-120-STD`. Two
searches found none of them, but the maker's own site or range could not be
read. They keep their fit and values and carry the mark.

## 84. 22 rows become the product their maker sells

Where the maker, or the maker the row meant, sells a real product of the same
kind for the same bikes, the row is that product now. It keeps its part
number, except the turbo kit, and records the old name.

| Row | Was | Is |
|---|---|---|
| `TL-INTELLI-I4` | IntelliShift Sport I4 | Intellishift QSXi, for the bikes on Translogic's list |
| `RB-QS4-USB` | RapidBike QS4 USB | Bazzaz QS4 USB, 17 catalog rows a dealer names |
| `QS-HM-4` | HM QS Mid-Range | HM Quickshifter Plus |
| `EBC-GSXR1K-CK-HD`, `EBC-R1-CK-HD` | EBC CK Heavy-Duty | EBC SRK (CK is plates only) |
| `YY-DRAG-SLP` | Yoyodyne Drag Slipper Kit | Yoyodyne DR1 drag clutch, Hayabusa and B-King |
| `PG-WING-CARBON` | Puig Carbon Winglets | Puig Downforce side spoilers |
| `PUIG-RACE-IN-SPT` | Puig Race Windscreen Indian 200-400 | Puig Z-Racing windscreen, by bike |
| `MPS-HBUSA-WB`, `SCH-RS3-GSX`, `OE-WHEELIE-RV` | MPS, Schnitz, Orient Express bars | Pingel bars for the Hayabusa, GSX-R1000 and R1 |
| `DAI-530-120-VX2` | Daido 530 VX2 O-ring | D.I.D 530VX3 X-ring |
| `BR-RCS-1516` | Brembo RCS 15x16 | Brembo 15 RCS |
| `EBC-GG-PAD` | EBC GG organic pads | EBC FA (GG is a friction rating) |
| `GF-SD-SOLID` | Galfer SD Solid | Galfer solid-mount DF rotor |
| `KT-DDS-RAZOR` | K-Tech DDS Razor | K-Tech 35DDS Pro |
| `SR-REARSETS-UNI` | Sato universal rearsets | Sato rear sets, by bike |
| `LEO-RSV4-LVONE` | LV One full system, RSV4 | Factory S slip-on 8439S, -7.74 kg printed |
| `YOSHI-TRC-ZX25R` | TRC slip-on, ZX-25R | Yoshimura Japan R-77S titanium full system, 8.6 to 4.1 kg printed |
| `ARR-PANI-V4R-FULL` | full system, V4 R | Arrow 71253CP, Panigale V4 2025 only |
| `GPR-EVO4-HIM` | GP Evo4 Himalayan | Furore Evo4 (411) or Dune (450) |
| `SCH-TURBO-HAYA`, now `RCC-BUSA08-S1` | Schnitzer Turbo Kit | RCC Stage 1, sold by Schnitz Racing, 2008-2020 |

**Values the real product contradicts are gone.** Puig prints downforce for
the spoilers and "Without losing Cx" for the screens, so neither cuts drag
now; the spoilers also no longer shrink the frontal area or save weight.
Yoyodyne's DR1 is not a slipper, so its slipper ratio goes. RCC's kit runs
the 4 psi Schnitz Racing recommends, not 12 psi, and has no intercooler.
Woolich lists no launch control for the 2005-06 GSX-R1000 or the first
Hayabusa, so those three flashes lose it (`map_devices.py`).

Simulated gain, before and after:

| Part | Bike | was (s) | is (s) |
|---|---|---|---|
| RCC Stage 1 turbo | Hayabusa (2008-2012) | 0.698 | 0.400 |
| Woolich flash | GSX-R 1000 K5/K6 | 0.103 | 0.058 |
| LeoVince Factory S | RSV4 1000 (2009-2014) | 0.068 | 0.033 |
| Yoshimura R-77S | Ninja ZX-25R | 0.295 | 0.328 |
| Puig side spoilers | CBR1000RR (2008-2012) | 0.009 | 0.000 |
| Puig screen | Ninja 400 | 0.012 | 0.000 |

The first Hayabusa's flash is worth the same 0.069 s without launch control.

DB: parts 505 -> 470, fits 36,333 -> 34,285 (counted on the
569 bikes left by the model-year splits of the same day; 34,867 on the 547
before them). 434 rows write a value, 216 of them marked (was 472 and 255). Stock bikes do not move: the baselines are
bit-identical and accuracy matches its baseline.

Leads (real products the catalog lacks):
- Dynojet's stand-alone quickshifter for the Scout 2015-2019.
- STM's slipper clutch for the KTM 390.
- RCC's billet fuel rail for the 2007-08 GSX-R1000 and its first-generation
  Hayabusa kit `RCC-BUSA99-S1`.
- Pingel's wheelie bars for the ZX-14 and ZX-10R.
- The generic 8, 10 and 12 inch wheelie bars name no maker and were not
  looked at.

## 85. Six products the catalog lacked

Section 84 left these as leads. Each was read twice on a maker's or dealer's
page (`scripts/mod_evidence_2026_12.json`, "gap_rows"; module `gap_rows.py`).

| Row | Product | Fits | Price | Simulated gain (s) |
|---|---|---|---|---|
| `HT-IQSE1-SMALL` | HealTech iQSE-1 | 14 small bikes HealTech lists | USD 367.99 | 0.050 to 0.104 |
| `DJ-4-133` | Dynojet stand-alone quickshifter 4-133 | Scout 2015-2024 | USD 469.99 | 0.043 |
| `STM-FKT-S100` | STM S100 slipper clutch | 390 Adventure, Duke 390 (2017-2023) | EUR 1,029.74 | 0 |
| `RCC-0708BFR` | RCC billet fuel rail | GSX-R 1000 2007-2008 | USD 255 | 0 |
| `PIN-WB-ZX14` | Pingel wheelie bar | ZX-14R, ZZR1400 | estimated | 0.34 to 0.37 |
| `PIN-WB-ZX10R` | Pingel wheelie bar | five ZX-10R rows | estimated | 0.33 to 0.56 |

What is not printed stays marked: both quickshifters' shift times (HealTech
and Dynojet print none) and the weight of both Pingel bars. The slipper clutch
sets only the clutch type and the rail sets nothing, and neither moves the
simulated time. Pingel's
prices are estimates, because its pages print none.

Bikes with no quickshifter: 92 -> 78. HealTech's list does
not name the rest: every Bajaj, Hero and TVS under 195 cc, the Gixxers, the
Indonesian and Vietnamese 150s, the YZF-R15 V4 and the ZX-25R among them.
They keep the gap. The KTM 250 SX takes HealTech's iQSE-3, whose price was not
found.

## 86. Lowering links, by bike

Soupy's Performance prints each kit's drop, price and bikes. Seventeen rows,
one per maker and drop, cover 141 bikes. Each row's price is one kit's; the
evidence file has every bike's.

| Drop | Centre of mass | Rows (bikes) |
|---|---|---|
| 4 in | -40 mm | Aprilia 6, BMW 1, Ducati 12, Honda 22, Kawasaki 26, Suzuki 24, Triumph 4, Yamaha 27 |
| 3 in | -30 mm | BMW 1, Suzuki 2, Triumph 3, Yamaha 2 |
| 2 in | -25 mm | Kawasaki 2 |
| 1.4 or 1.5 in | -18 or -20 mm | BMW 2, Kawasaki 2, Yamaha 2 |
| 1 in | -12.5 mm | BMW 3 |

The drop is printed; the centre-of-mass change is the catalog's convention for
such a drop and is marked unsourced. The links are fitted at the rear only.

Bikes with no lowering kit: 527 -> 411; sport bikes 163 -> 111. The rest were
not found in either read, and keep the gap.

A lower bike gains where the front wheel limits the launch: about 0.07 to
0.14 s on sport bikes. On the Transalp, V-Strom, Tiger 900 and FJR1300 the kit
costs 0.04 to 0.05 s, because the rear tyre limits them and a lower bike puts
less weight on it.

## 87. Batteries by stock size; four range savings withdrawn

`SH-LFX-SPORT`, `SSB-ULTRA`, `AG-SMALL` and `BL-EVO3` name a battery range, fit
68 to 431 bikes each and took 2.5 to 3.5 kg off every one. Some of those bikes
carry a battery of 1.6 to 2.7 kg. The four rows stay to choose, and their mass
change is withdrawn (`withdrawn_values.py`, "battery_range_saving").

Fourteen rows replace it, one per lead-acid size and Antigravity RE-START
battery, on 141 bikes. As in section 81, Yuasa's guide says which bike has
which size, and both weights are printed.

| Row | Replaces | Fits | Mass change (kg) |
|---|---|---|---|
| `AG-AT7B-YT7B` | YT7B-BS | 2 | -2.0 |
| `AG-AT7B-YT9B` | YT9B-BS | 4 | -2.7 |
| `AG-AT12BS-YT12B` | YT12B-BS | 15 | -3.0 |
| `AG-AT12BS-YT14B` | YT14B-BS | 2 | -3.5 |
| `AG-ATX12-YTX14` | YTX14-BS | 14 | -3.4 |
| `AG-ATX12-YTX14H` | YTX14H-BS | 4 | -3.6 |
| `AG-ATZ7-YTZ5S` | YTZ5S | 1 | -1.0 |
| `AG-ATZ7-YTX7L` | YTX7L-BS | 2 | -1.9 |
| `AG-ATZ7-YTZ7S` | YTZ7S | 5 | -1.5 |
| `AG-ATZ10-YTX9` | YTX9-BS | 29 | -1.8 |
| `AG-ATZ10-YTZ10S` | YTZ10S | 38 | -2.0 |
| `AG-ATZ10-YT12A` | YT12A-BS | 14 | -2.3 |
| `AG-ATZ10-YTZ12S` | YTZ12S | 3 | -2.5 |
| `AG-ATZ10-YTZ14S` | YTZ14S | 8 | -2.7 |

## 88. The generic wheelie bars run at their own length

`WB-8IN`, `WB-10IN` and `WB-12IN` never wrote their length, so all three ran at
the simulator's default of 450 mm and the shortest, being lightest, was the
best of them. Each now writes the length it is sold as (203, 254 and 305 mm).
Over the bikes each fits, the simulated gain falls on 36 of 96, 9 of 27 and 1
of 10. The most is the 8 inch bar on the 2005-06 GSX-R1000: 0.85 -> 0.62 s.

The three rows name no maker and keep the "Generic" label, with their weight
marked unsourced. The Pingel rows write no length, because Pingel's pages
print none, so they still run at the default.

DB: parts 470 -> 507, fits 34,285 -> 34,592 (569 bikes). 466 rows write a
value, 233 of them marked (was 434 and 216). Stock bikes do not move.

Leads:
- HealTech iQSE-3 for the KTM 250 SX (no price found).
- HTP fuel rail HTP-S1078-FR for the 2007-08 GSX-R1000 (USD 269); Vortex
  lowering links such as LL483 for the 2011-15 ZX-10R; Mizu 25 mm kit for the
  RS 660 and Tuono 660; RCC's first-generation Hayabusa kit `RCC-BUSA99-S1`.
- Batteries left out: YTZ8V bikes (Yuasa prints only "6 lbs"), and the YZF-R3,
  MT-03, Monkey and 401s, where the two reads differ.
