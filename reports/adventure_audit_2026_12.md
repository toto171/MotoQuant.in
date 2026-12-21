# Adventure 700 cc+: row-by-row audit against maker and test documents (December 2026)

Adventure has the largest gap to its noise floor among the big-bike classes,
with or without the source-period term (+0.130 s, +0.122 s with it;
`reports/noise_floor_2026_12.md`, section 11). This pass checks every scored
row the way the PS/kW and bore/stroke passes did: the rating, the weight the
test bike carried, the gearing, the rev limit and the drag figure, each
against a maker document or the test itself. It changes only what a document
supports. Nothing is tuned.

## 1. What was wrong

**Ratings stored as PS or CV and counted as hp (nine bikes).** European
makers print the metric horsepower (PS, CV) beside the kW figure. Nine rows
carried that number as `peak_power_hp`, which overstates the rating by 1.4 %.
Each now carries kW × 1.341, with both reads in a comment beside it.

| Bike | Stored | Maker kW | Now (hp) | First read | Second read |
|---|---|---|---|---|---|
| Honda X-ADV 750 (2021) | 58.0 | 43.1 | 57.8 | Honda Motor Europe 21YM press kit | Honda Motor Co. factbook, March 2021 (43 kW [58 PS]) |
| BMW S 1000 XR (2020) | 165.0 | 121 | 162.3 | mcnews.com.au 2020 launch data | moto-data.net s-1000xr-2020 |
| Ducati DesertX (2022) | 110.0 | 81 | 108.6 | ducati.com ww tech specs | ducati.com us tech specs |
| Ducati Multistrada V4 (2021) | 170.0 | 125 | 167.6 | Ducati Canada launch release | mcnews.com.au/?p=318591 |
| BMW F 850 GS (2018) | 95.0 | 70 | 93.9 | BMW Motorrad Malaysia tech data | motorradundreisen.de |
| BMW R 1300 GS (2024) | 145.0 | 107 | 143.5 | BMW Motorrad Australia tech data | motorradundreisen.de (106.7 kW) |
| Suzuki V-Strom 800DE (2023) | 84.0 | 62 | 83.1 | motorradundreisen.de | motofomo.com |
| Moto Guzzi V85 TT (2019) | 80.0 | 59 | 79.1 | visordown.com launch specs | motorcyclespecs.co.za |
| BMW R 1200 GS (2013) | 125.0 | 92 | 123.4 | moto-data.net r-1200gs-lc-2013 | soymotero.net |

BMW USA prints the R 1300 GS's 145 PS as "145 hp", which is how the rows
came to carry PS. The Tiger 900 Rally (93.9 hp = 70 kW) and the Transalp
(90.5 hp = 67.5 kW) were already in hp.

**The S 1000 XR's full-tank weight was filed as a dry weight.** BMW's 226 kg
is the road-ready figure ("Wet weight (full tank) Standard: 226 Kg",
mcnews.com.au; "Wet Weight: 226 kg", moto-data.net), and inSella quotes the
same 226 kg as declared. Filed in `dry_mass_kg`, it made the importer add
17 kg of fuel, oil and coolant a second time (KNOWN_TRAPS T28): the
simulated bike weighed 243 kg. The earlier kerb pass had left it out because
it found only BMW's current page, which is for the 2024 update. It now
carries 226 kg in `wet_mass_kg` (`scripts/published_kerb_weights.json`, 137
rows). BMW's road-ready figures are to EU 168/2013, which fills 90 % of the
tank; both reads label it a full tank, so it is taken as printed (the
difference is 1.5 kg).

**The X-ADV ran on a gearbox no Honda document prints.** The row carried an
NC750X cassette (3.071 ... 1.040), F16/R39 and the band-median primary 2.05,
cited to a "service manual" that was never read. It hit its limiter at
154 km/h, below the 165 km/h inSella measured. Honda Motor Co.'s X-ADV
factbook (8BL-RH10, March 2021) prints primary 1.921, gears 2.666, 1.904,
1.454, 1.178, 0.967, 0.815 and final 2.235 (38/17 inferred), and Honda's
X-ADV catalogue prints the same. Honda Motor Europe's 21YM press kit
describes the 2021 DCT's shorter 1st-3rd and taller 4th-6th gears but prints
no ratios, so the entry is `other_market` evidence (`sourced_gearing.py`).

## 2. A grip gate that keyed on the PS figure

`importer._build_tires_from_spec` gives cruisers and adventure bikes of
165 hp and up sport-radial grip (mu 1.32 for adventure instead of the
trail-tyre 1.15). The gate's comment names its members: the Multistrada V4,
the S 1000 XR, the Diavel V4 and the Rocket 3 Storm R, with the 1290 Super
Adventure R (160) and the Pan America (150) kept out. It was drawn when the
S 1000 XR carried BMW's 165 PS as hp. At 162.3 hp the S 1000 XR fell out of
it: the same bike on the same 120/70ZR17 and 190/55ZR17 sport tyres ran
0.17 s slower, which is the gate's step, not the 1.6 % of power. The gate is
now 162 hp. No catalog bike changes side (nothing in those categories rates
between 160 and 165 hp), and the reference bikes are sport bikes, so their
times do not move.

## 3. Row by row

Error is the scored simulation minus the test (negative = the simulation is
quick), before and after this change.

| Bike | Test | Rating | Weight as tested | Gearing | Rev limit | Drag (CdA m²) | Error before → after (s) |
|---|---|---|---|---|---|---|---|
| Moto Guzzi V85 TT 2019 | inSella 0-400 m | fixed (PS) | 229 kg kerb, Guzzi | sourced (primary 1.2778, final 4.125) | derived 8,525 | 0.493, no citation | −1.008 → −0.980 |
| Honda X-ADV 750 2021 | inSella 0-400 m (2025 bike) | fixed (PS) | 236 kg kerb, Honda EU | **fixed**: Honda factbook | derived 7,425 | 0.360, no citation | −0.464 → −0.519 |
| BMW F 850 GS 2018 | inSella 0-400 m (Rallye) | fixed (PS) | 229 kg, motorcycle.com | sourced | derived 9,075 | 0.493, no citation | −0.449 → −0.430 |
| Ducati Multistrada V4 2021 | MotoStatz Dragy; inSella (V4 S) | fixed (CV) | 240 kg kerb, Ducati 90 % fuel | sourced | derived 11,550 | 0.476, no citation | −0.382 → −0.366 |
| Ducati DesertX 2022 | MotoStatz Dragy | fixed (CV) | 223 kg, motorcycle.com | sourced, matches Ducati | derived 10,175 | 0.452, no citation | −0.230 → −0.207 |
| Suzuki V-Strom 1050 2020 | inSella 0-400 m (2023 SE) | 107 PS, part 2 | 247 kg = the 1050XT's | **wrong**, part 2 | derived 9,350 | 0.476, no citation | −0.200 → −0.200 |
| Triumph Tiger 900 Rally 2020 | inSella 0-400 m (Rally Pro) | in hp | 196 kg dry (Rally) | sourced | derived 9,625 | 0.476, no citation | −0.143 → −0.143 |
| Suzuki V-Strom 800DE 2023 | inSella 0-400 m | fixed (PS) | 230 kg curb, Suzuki | sourced | derived 9,350 | 0.365, no citation | +0.134 → +0.151 |
| BMW R 1300 GS 2024 | inSella 0-400 m (Option 719) | fixed (PS) | 238.4 kg, BMW Canada | sourced | derived 8,525 | 0.374, no citation | +0.094 → +0.101 |
| BMW R 1200 GS 2013 | Sport Rider 10/14 | fixed (PS); the row runs on SR's dyno power | SR scale 264 kg | sourced | derived 8,525 | 0.510, no citation | +0.079 → +0.063 |
| BMW S 1000 XR 2020 | inSella 0-400 m | fixed (PS) | **fixed**: 226 kg full tank | sourced | derived 12,100 | 0.437, no citation | −0.048 → −0.077 |
| Honda XL750 Transalp 2023 | inSella 0-400 m | in hp | 208.2 kg | sourced | derived 10,450 | 0.341, no citation | −0.006 → −0.006 |

Rev limits: every row uses the derived 1.10 × peak-power rpm. No maker
document with a red zone was found for any of them (BMW, Suzuki and Honda
owner's manuals print none or are truncated). Drag: no adventure CdA in the
catalog cites a measurement; they are class estimates, ordered by the
drag-order rule (`scripts/check_drag_order.py`). Nothing here was changed
for want of a document.

## 4. Effect

Headline 0.2198 s over 282 runs on top of the catalog rating check and the 848 split (PRs 299 and 303), unchanged to four places (0.2185 → 0.2186 s before those merged), bias −0.0407 s.
Adventure 0.2676 → 0.2681 s, bias −0.217 → −0.216 s. The ratings move each
bike 0.01 to 0.03 s slower, the S 1000 XR's weight makes it 0.03 s quicker,
and the X-ADV on Honda's gearbox runs 0.06 s quicker: its old set hit the
limiter in 6th, so the sim never reached the speed inSella's bike did. That
is the class's one worse row, and it is the truthful gearing. Report
`reports/acc_final_2026_12_16_adventure_audit.json`.

## 5. Tests that pinned the old figures

- The mod classes' large-bike bound (`parts/power_bands.LARGE_MIN_HP`) is
  defined as the catalog power of the smallest big bike tested, the V85 TT.
  It follows the bike to 79.1 hp. The Tuareg 660, which the catalog rating
  check (PR 299) moved to Aprilia's 59 kW = 79.1 hp, sits at the bound and
  stays in the large band, as it was at 80 (it had crossed into the middle
  band with PR 299 alone); no other bike rates between 79.1 and 80 hp.
- The gearing plausibility check caches each bike's simulated terminal speed;
  the nine bikes' entries were re-simulated (the X-ADV's from 155 to
  198 km/h). No bike is newly flagged.
- The report's top-speed block was re-measured (unchanged: 82 matched, mean
  9.5 km/h).

## 6. Part 2: the V-Strom 1050 split at 2023

The row ran 2020-2026 and was scored on inSella's 2023 V-Strom 1050 SE. It
carried a gearbox that matches neither of Suzuki's (2.687 ... 0.823 with
17/41) and the 1050XT's 247 kg. Suzuki changed the gearbox for 2023:
mcnews.com.au prints the new and previous sets side by side (primary 1.838
(57/31) on both; previous 3.000, 1.933, 1.500, 1.227, 1.086, 1.000 with
2.411 (41/17); new 2.666, 1.933, 1.500, 1.227, 1.086, 0.913 with 2.647
(45/17)), moto-data.net prints the same two sets, and MOTORRAD and Bennetts
describe the change (longer 1st and 6th, final 17/41 to 17/45). Suzuki's
2023 curb mass is 242 kg with a full tank (Suzuki NZ brochure 99999-A0025-221,
MCNews). Both generations are rated 79 kW at 8,500 rpm (Suzuki Hungary,
moto-data), so 105.9 hp; the row carried the 107 PS figure.

Following the T100 and CB650F precedent (`reports/market_mismatch_2026_12.md`),
the row is split (`scripts/patch_2026_12_15_market_splits.py`, which renames
the old row and adds the new one before the configs are reseeded):

| Row | Gearbox | Final | Rating | Weight | Scored on | Error (s) |
|---|---|---|---|---|---|---|
| V-Strom 1050 (2020-2022), DB id 221 | 3.000 ... 1.000 | 41/17 | 105.9 hp | 247 kg (the 1050XT's, kept) | FastestLaps / zeroto60, 11.56 s @ 184 km/h (aggregator, weight 0.5) | newly scored, +0.219 |
| V-Strom 1050 (2023-2026), new | 2.666 ... 0.913 | 45/17 | 105.9 hp | 242 kg, Suzuki | inSella 2023 SE, 12.1 s over 400 m | −0.200 → −0.151 |

inSella's test was a second test of the old row (`SECOND_TESTS`); it is now
the bound row of the 2023-2026 bike (`BENCHMARKS`), since no other test of
that bike exists. The FastestLaps row, filed as 2020, now binds the
2020-2022 bike, which no measured test covers, so it is scored on that
aggregator figure alone.

The two sourced gearboxes are also two votes in the big-twin band of
`importer._SOURCED_PRIMARY_BANDS` (four-strokes, two cylinders, 800 cc and
up), the primary given to bikes with no gearing document. The band has 68
votes and its middle pair straddles a gap (1.77, 1.8056), so its median moves
from 1.77 to 1.7878, as `tests/test_band_primary.py` requires when a sourced
gearbox is added. Twelve bikes take it (TL1000R, Thruxton 1200 R, Norden 901
and Expedition, 990 RC R, Tesi 1D, Nightster, 890 SMT, Scrambler 1200 XE,
R 1250 RT, Commando 961 SP, F 900 GS); the four that are scored each run
0.002-0.006 s slower, all from the quick side (Nightster −0.046 → −0.040,
R 1250 RT −0.054 → −0.048, 990 RC R −0.353 → −0.350, Thruxton 1200 R
−0.608 → −0.606). The reference times do not move.

Effect: headline 0.2198 s over 282 → 0.2196 s over 283, bias −0.0407 →
−0.0399 s. Adventure 0.2681 → 0.2623 s over 15, bias −0.216 → −0.195 s; its
gap to the noise floor 0.126 s (0.118 s allowing for the source of each
test). Top speed unchanged (82 matched, mean 9.4 km/h). Report
`reports/acc_final_2026_12_16_vstrom_split.json`.

What moved with it: the gearing plausibility check no longer flags the
V-Strom 1050 (the old set's terminal speed came in 5th; on Suzuki's sets
both bikes reach about 220 km/h in 6th), so 22 → 21 flagged, and the twelve
band bikes' cached terminal speeds were re-simulated (0.5-1.6 km/h lower,
none newly flagged); one more bike is in the large band of the universal
slip-on (278 → 279); the inSella row
is listed with the on-board logger rows (`tests/test_epoch2_data_timing.py`)
and as a benchmark in `scripts/insella_tests.json`; the catalog has 540 bikes
and 313 benchmark rows.

## 7. Leads, not fixed

- V85 TT: 1.0 s quick of inSella's test with no documented data error left
  (rating, weight and gearing are all sourced). The torque curve shape or the
  test is the next place to look.
- X-ADV: with Honda's gearbox the simulated top speed is 198 km/h (the old
  set capped it at 155 on the limiter); inSella measured 165. At the rated
  43 kW that speed needs a CdA near 0.6 m², and the catalog's uncited 0.36
  (0.62 × 0.58) is what the old gearing hid. Part of the 0.52 s is also the
  launch: the simulation launches at peak-torque rpm with a slipping clutch,
  while a dual-clutch gearbox engages under ECU control. Neither is changed
  without a measurement.
- DesertX: trap 11 km/h above MotoStatz's 178 km/h on Ducati's own rating,
  weight and gearing.
- Tiger 900 Rally: tested as the Rally Pro, 5 kg heavier than the Rally the
  row carries.
- Multistrada V4: Ducati's current page prints 229 kg wet without fuel for the
  base bike (245 kg full); the row's 240 kg is the 2021 kerb figure at 90 %
  fuel.
- V-Strom 1050: both bikes reach about 220 km/h in the simulation; inSella
  measured 199.5 km/h on the 2023 SE, 10 % lower. That is about the margin by
  which the simulation tops inSella's top speeds in general (its 400-1000 m
  segments and top speeds ask a CdA × 1.28, about 8-9 % in speed,
  `reports/top_end_leads_2026_12.md` section 8), so unlike the X-ADV's 20 % it
  does not single out this bike's uncited CdA (0.82 × 0.58 = 0.476). inSella
  top speeds are not used for CdA (same section). inSella also prints
  233 kg against Suzuki's declared 242; inSella states no test conditions
  (fuel included), so the row keeps Suzuki's kerb figure.
- V-Strom 1050 (2020-2022): the row keeps the 1050XT's 247 kg; the base
  bike's own kerb figure was not sourced in this pass, and the FastestLaps
  figure does not say which version was timed.
- The grip gate is still a power proxy for "ships on sport radials". The
  Diavel 1260 S (159 hp, 240/45ZR17) is on the cruiser default; a gate on
  the tyres would be the honest test, but it needs held-out support.
</content>
</invoke>

## 8. Where the X-ADV and V85 TT lose their time (21 December 2026)

inSella prints 0-100 km/h, 0-400 m, 0-1000 m and top speed for each test. Each
of its 44 scored bikes was simulated over 1,000 m on catalog data from first
motion (no rollout). Across the 44, the simulated 0-100 km/h time sits at the
measured one (median difference +0.01 s), so a large miss in that split points
at the bike or the test, not at how inSella's logger times a launch.

| | 0-100 km/h | 0-400 m | 0-1000 m | top speed |
|---|---|---|---|---|
| X-ADV 750, inSella 2025 | 5.3 s | 14.0 s | 27.5 s | 164.9 km/h |
| X-ADV 750, simulated | 5.13 s (−0.17) | 13.58 s (−0.42) | 25.87 s (−1.63) | 185.8 km/h at 1,000 m, still rising |
| V85 TT, inSella 2019 | 5.4 s | 13.9 s | 26.9 s | 193.7 km/h |
| V85 TT, simulated | 4.33 s (−1.07) | 12.92 s (−0.98) | 24.95 s (−1.95) | 187.4 km/h at 1,000 m |
| V85 Strada 2024, inSella (218 kg, 69 CV at the wheel) | 4.44 s | 12.84 s | 24.76 s | 195.2 km/h |

**X-ADV.** The launch costs little: the simulation is 0.17 s quick to
100 km/h, inside the spread of the other inSella bikes, so the dual-clutch
launch (the simulation slips a clutch at peak-torque rpm; a DCT engages
under ECU control, and the test does not say which mode it used) is not
where the 0.42 s goes. The rest is gained above 100 km/h, and the top speed
is 21 km/h or more over inSella's measured 164.9 km/h. That is the drag lead
in section 7: the catalog's uncited CdA of 0.36 m² (0.62 × 0.58) is below its
NC750X sibling's 0.46, and the measured top speed at the rated 43 kW asks
about 0.6. Final drive (38/17), primary and gearbox are Honda's factbook
figures and the tyres (120/70R17, 160/60R15) are the X-ADV's own, so nothing
in the gearing explains it. No document prints the drag, so nothing is
changed; a CdA fitted to the test would be a fitted term.

**V85 TT.** The whole 1.0 s is lost before 100 km/h (0-100 km/h 1.07 s, 0-400 m
0.98 s), so it is not drag, the 7,000-8,000 rpm limit or the high gears.
Rating (59 kW), kerb mass (229 kg; inSella weighed 224), the gearbox, primary
and shaft final drive (Piaggio service manual 2Q000400) are all sourced, and
inSella's own dyno run (68.1 CV at the wheel, 0.86 of the claim) is normal.
inSella's later test of the V85 Strada (2024 engine, 76 CV claimed, 218 kg)
ran 4.44 s, 12.84 s and 24.76 s, within 0.2 s of what the simulation gives the
2019 TT at every split. The 2019 page states no launch technique, mode or
mileage (Rider's first ride of the 2019 bike reports a rev limit held low
until the first service). The miss reads as that one launch, not as a
catalog or physics fault; the row stays scored, since a measured test is
never held by hand, and a second measured test of the TT would settle it.
