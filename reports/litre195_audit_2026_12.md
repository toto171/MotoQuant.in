# Litre sport 195 hp and up: row-by-row audit against maker and test documents (December 2026)

After the adventure pass, the litre-sport class (sport and naked fours from
195 hp) has the largest gap to its noise floor among the big-bike classes
(+0.102 s with the source-period term; `reports/noise_floor_2026_12.md`,
section 11, and `reports/adventure_audit_2026_12.md`). This pass checks each
of the class's 35 catalog rows, 24 of them scored, the way the PS/kW,
bore/stroke and adventure passes did: the rating, the weight the test bike
carried, the gearing, the rev limit and the drag figure, each against a
maker document or the test itself. It changes only what a document
supports. Nothing is tuned.

## 1. What was wrong: the ratings

European and Japanese makers print the metric horsepower (PS, CV) beside the
kW figure, and Kawasaki prints a second figure with ram air. 27 rows in and
next to the class carried one of those numbers as `peak_power_hp`, or an
rpm that no source prints. Each now carries the maker's static kW × 1.341
(the simulator adds ram air itself, `motoquant/submodels/aero.py`), with the
rpm and torque the documents print. Each new figure was read in two sources;
both are in a comment beside it, and 16 rows with a maker document or a
magazine printing the maker's launch data are registered in
`scripts/maker_ratings.json`, so `scripts/check_engine_ratings.py` holds
them to it.

| Bike (row) | Stored | Maker | Now | Reads |
|---|---|---|---|---|
| Suzuki GSX-R 1000 (2017-2023) | 202 hp | 148.6 kW @ 13,200 | 199.3 hp | Suzuki press information PDF; moto-data |
| Suzuki Hayabusa (2008-2012) | 197 hp | 145 kW @ 9,500 | 194.4 hp | suzukicycles.org; Motorrad & Reisen |
| Yamaha YZF-R1 (2015-2019) | 200 hp | 147.1 kW @ 13,500 | 197.3 hp | Yamaha global news, 4 Nov 2014; moto-data |
| Yamaha YZF-R1M (2015-2023) | 200 hp, 113.0 Nm | 147.1 kW, 112.4 Nm | 197.3 hp, 112.4 Nm | same |
| Kawasaki ZX-10R (2011-2015) | 207 hp, 115.2 Nm (ram air) | 147.1 kW, 114.3 Nm @ 11,500 | 197.3 hp, 114.3 Nm | Visordown 2011 spec box; moto-data |
| Kawasaki ZX-10R (2021-2024) | 213 hp (ram air) | 149.3 kW @ 13,200 | 200.2 hp | moto-data; MCNews ?p=321051 |
| Kawasaki ZX-10RR (2021-2024) | 214 hp @ 13,000, 115 Nm @ 11,500 (ram air, base bike's rpm) | 150 kW @ 14,000, 111.8 Nm @ 11,700 | 201.2 hp @ 14,000 | moto-data; MCNews ?p=321051 |
| Kawasaki Ninja H2 (2015-2023) | 207 hp (ram air) | 147.2 kW @ 11,000 | 197.4 hp | Kawasaki 2015 press kit; iamabiker spec sheet |
| Kawasaki ZX-14R (2012-2023) | 200 hp | 147.2 kW @ 10,000 | 197.4 hp | Asphalt & Rubber (Kawasaki Europe); bikesales |
| BMW S 1000 RR (2015-2018) | 199 hp | 146 kW @ 13,500 | 195.8 hp | MCNews ?p=45928; moto-data |
| BMW S 1000 RR (2019-2024) | 210 hp @ 13,750 | 152 kW @ 13,500 | 203.8 hp @ 13,500 | BMW press release T0286297EN; motorradonline |
| BMW M1000RR (2021-2024) | 212 hp | 156 kW @ 14,500 | 209.2 hp | Cycle News 2021; moto-data (2023 kept 156 kW: motorradonline) |
| BMW M 1000 RR (2025) | 212 hp, torque @ 12,500 | 160 kW @ 14,500, 113 Nm @ 11,100 | 214.6 hp, torque @ 11,100 | BMW AU and UK technical data; motorcyclespecs, moto-data (torque @ 11,000) |
| BMW M 1000 R (2023-2026) | 207 hp, torque @ 11,000 | 154 kW @ 13,750, 113 Nm @ 11,100 | 206.5 hp, torque @ 11,100 | BMW AU and UK technical data; MCNews ?p=402109 |
| BMW M 1000 XR (2024-2026) | 201 hp @ 13,750 | 148 kW @ 12,750 | 198.5 hp @ 12,750 | BMW UK; Motorrad & Reisen |
| BMW HP4 Race (2017-2018) | 215 hp | 158 kW @ 13,900 | 211.9 hp | motorradonline; 1000PS |
| Honda CBR1000RR-R SP (2020-2023) | 217 hp | 160 kW @ 14,500 | 214.6 hp | Motorrad & Reisen; moto-data |
| Honda CBR1000RR-R SP (2024-2025) | 215 hp @ 14,500, torque @ 12,500 | 160 kW @ 14,000, 113 Nm @ 12,000 | 214.6 hp @ 14,000 | MCNews ?p=453506; Honda UK |
| Ducati Panigale V4 R (2019-2025) | 221 hp | 162 kW @ 15,250 | 217.2 hp | Cycle News, 4 Nov 2018; motorcyclespecs |
| Ducati Panigale V4 (2018-2024) | 214 hp | 157.5 kW @ 13,000 | 211.2 hp | Ducati spec sheet (J&P Cycles PDF); moto-data |
| Ducati Streetfighter V4 (2020-2024) | 208 hp, torque @ 8,750 | 153 kW @ 12,750, 123 Nm @ 11,500 | 205.2 hp, torque @ 11,500 | MCNews ?p=284980; moto-data |
| Ducati Streetfighter V4 S (2024-2025) | 208 hp | 153 kW @ 13,000 | 205.2 hp | MCNews ?p=403515; moto-data |
| MV Agusta Brutale 1000 RR (2019-2024) | 208 hp @ 13,450 | 153 kW @ 13,000 | 205.2 hp @ 13,000 | MV MY21/22 and MY24 sheets; moto-data, Cycle News |
| MV Agusta Brutale 1000 RR Assen (2024-2025) | @ 13,250 | 153 kW @ 13,000 | @ 13,000 | moto-data; motorcyclespecs (MV MY24 RR sheet the same) |
| MV Agusta F4 RC (2017-2019) | 212 hp @ 13,600 (race kit) | road 151 kW @ 13,450 | 202.5 hp @ 13,450 | MV F4 RC brochure; moto-data |
| Aprilia RSV4 Factory (2021-2024) | 217 hp @ 13,200 | 159.6 kW @ 13,000 | 214.0 hp @ 13,000 | Motorrad & Reisen; Aprilia via Visordown |
| Aprilia RSV4 1100 Factory FW1A (2025-2026) | 220 hp @ 13,200, torque @ 11,000 | 161.8 kW @ 13,100, 125 Nm @ 10,800 | 217.0 hp @ 13,100 | motofichas; Cycle News, Motorcycle.com (Aprilia India's sheet prints 13,000 rpm, 127 Nm) |

Checked and left as they were: Panigale V4 2025 (158.9 kW), Streetfighter
V4 SP (153 kW @ 13,000), Superveloce 1000 Serie Oro (153 kW), Z H2, Z H2 SE
and H2 SX (147.1 kW), H2R (228 kW) and the Tesi H2 (170 kW, the 2023-on
figure; Motorrad & Reisen and motorcyclespecs).

The rating gate's 4T-4cyl band (torque at the power peak over peak torque)
became active with these rows: 21 documented fours, lowest 0.865 (ZX-14R).
It flags four rows from other classes whose ratings are unread (CBR900RR
1998, Norton V4SV, GSF1250 Bandit 2007, GSX-S950); they are in the gate's
baseline with that reason. The Streetfighter V4 and CBR1000RR-R pairs are
same engines rated at different rpm because their makers moved the peaks
(2023 and 2024 updates); both pairs are in the baseline with the documents.

## 2. The class line moves from 195 to 194 hp

The class was drawn at 195 hp (`category_profiles.derive_category_tag`, and
the litre torque-curve shape in `defaults.py`) when the catalog stored most
of these bikes' PS figures as hp. At 145 kW the Hayabusa 2008 is 194.4 hp,
and it would have left the class for big-road-1100+ (grip scale 1.07 instead
of 1.00, and the 1.8 curve shape instead of 2.2). The line is now
`category_profiles.LITRE_SPORT_MIN_HP = 194.0`, used in all three places. The
highest sport or naked four outside the class is the 2026 GSX-R1000R at
192.4 hp, so every catalog bike keeps its class and its curve shape (checked
over all 537 catalog rows, before and after), as the grip gate's move from
165 to 162 hp did in the adventure pass. The tag and class names keep
"195". `make baselines` is bit-identical (10.0798 / 10.1155 / 10.0834 s).

## 3. Weight, gearing, rev limit, drag

| Scored row | Test (weight) | Weight used | Gearing | Rev limit |
|---|---|---|---|---|
| RSV4 1100 Factory FW1A 2025 | CW Issue 2 2022, the 2021 RSV4's test (fallback) | test bike | not sourced | derived |
| M1000RR 2021 | CW Issue 2 2022 | test bike | BMW media information 10/2020 | derived |
| RSV4 Factory 2021 | CW Issue 2 2022 | test bike | Aprilia service manual | derived |
| Ninja H2 2015 | MCN 2015 | Kawasaki curb 238 kg | two sources | derived |
| YZF-R1M 2015 | SR 1/16 | test bike | Yamaha Japan release | 14,000 sourced |
| S 1000 RR 2019 | CW 9/19 | test bike | BMW media information | derived |
| M 1000 R 2023 | MCN dragstrip | BMW 199 kg fully fuelled | two sources | derived |
| S 1000 RR 2015 | SR 9/15 | test bike | BMW media information 09/2014 | 14,200 sourced |
| Ninja ZX-14R 2012 | CW 3/12, SR 6/12 | test bike | Kawasaki owner's manual | derived |
| GSX-R 1000 2017 | CW 11/17 | test bike | two sources | derived |
| Panigale V4 R 2019 | CW 2019 (unverified, 0.5) | Ducati kerb 193 kg | not sourced | derived |
| Streetfighter V4 SP 2022 | MotoStatz | Ducati kerb | two sources | derived |
| Ninja H2R 2015 | MotoStatz | Kawasaki curb 216 kg | Kawasaki AU | derived |
| Panigale V4 2018 | CW 2018 (unverified, 0.5) | Ducati kerb 198 kg | Ducati spec | 14,500 sourced |
| Hayabusa 2008 | CW 3/08, SR 4/08, 9/09, 6/12 | test bike | two sources | derived |
| Ninja H2 SX 2018 | CW web 12/18 | test bike 269 kg | not sourced | derived |
| Streetfighter V4 S 2024 | MotoStatz | Ducati kerb 197.5 kg | two sources | derived |
| Streetfighter V4 2020 | CW 2020 (unverified, 0.5) | Ducati kerb 201 kg | two sources | 14,500 sourced |
| Ninja ZX-10R 2021 | CW 2021 (unverified, 0.5) | Kawasaki curb 207 kg | Kawasaki AU | derived |
| Brutale 1000 RR Assen 2024 | CW 2019 (unverified, 0.5) | MV running order + fuel | MV sheet | derived |
| YZF-R1 2015 | CW 7/15, SR 9/15, 9/16 | test bike | Yamaha Japan release | 14,000 sourced |
| Ninja ZX-10RR 2021 | MotoStatz | Kawasaki curb 207 kg | two sources | derived |
| Ninja ZX-10R 2011 | SR 7/11, 9/12 | test bike | Kawasaki owner's manual | 13,500 sourced |
| Brutale 1000 RR 2019 | CW 2019 (unverified, 0.5) | MV running order + fuel | MV sheet | derived |

Every weight is the test bike's measured weight or the maker's kerb figure
(MV's running-order mass without fuel plus a full tank). 30 of the 35 class rows run on a sourced gearbox; three
scored rows do not (Panigale V4 R, the RSV4 FW1A and the H2 SX), nor do
the Z H2 SE and HP4 Race. Six rows
carry a sourced rev limit; the rest use the derived ×1.10 of the rated
power rpm (`importer.LARGE_4T_REDLINE_FACTOR`), so the rpm corrections above
move those limits with them. No maker publishes a drag coefficient for these
bikes and none of the class's CdA values cites one; on the strip tests the
class's trap speeds are right (`reports/quick_classes_split_2026_12.md`), so
drag is not what the class's error points at.

## 4. Effect

Recorded in `reports/acc_final_2026_12_16_litre195_ratings.json` and
`reports/accuracy/baseline.json`:

| | Before | After |
|---|---|---|
| Headline (283 matched) | 0.2196 s, bias −0.0399 | 0.2196 s, bias −0.0394 |
| Litre sport 195+ (n 24) | 0.2280 s, bias −0.1125 | 0.2281 s, bias −0.1058 |
| Gap to floor (term) | +0.102 s | +0.107 s |
| Top speed (82 matched) | MAE 9.4 km/h, bias +2.8 | MAE 9.4 km/h, bias +2.7 |

Most scored rows in the class carry the test bike's own dyno power as a row
condition, so their rating moves only the shape of the synthetic curve. The
rows that run on the rating move by 0.01 to 0.05 s: the ZX-10R 2021 −0.094
→ −0.045 s (trap 242.4 → 239.5 km/h, measured 241), the ZX-10RR −0.028 →
0.000 s, the Brutale 1000 RR −0.040 → −0.012 s, the H2 +0.364 → +0.391 s.
The ZX-14R 2012 moves +0.271 → +0.312 s: at its static 147.2 kW the importer
no longer accepts the 2006-2011 library curve (`dyno_curves.dyno_kawasaki_zx14r`,
a 198 whp estimate for the 1352 cc engine reached through the ±3-year
fallback, `importer._library_curve_plausible`), and the 2012 bike takes the
synthetic curve. No bike changes class.

## 5. What the class's error is now

The rows that set the class's error are the same as before the audit, and
none is a rating:

- Cycle World Issue 2 2022 (M1000RR, RSV4 Factory, and the RSV4 FW1A scored
  on the same test): sim 0.55 to 0.60 s quick with the trap close. Both
  rows carry the same 10.43 s. Cycle World 9/19 S 1000 RR: −0.43 s.
  Sport Rider 2015-2016 (R1M −0.34 s, S 1000 RR 2015 −0.22 s). These are the
  session groups `reports/quick_classes_split_2026_12.md` found quick on
  every bike; the source-period term covers Sport Rider 2015+ and does not
  separate Cycle World 2017-2022 by row.
- Slow side: the H2 2015 (+0.39 s, trap 11 km/h low on MCN's 247 km/h), the
  ZX-14R (+0.31 s) and the M 1000 R (+0.29 s, MCN, no trap printed).

## 6. Leads

- **H2 2015 test provenance.** The row is labelled "MCN 2015" but the
  catalog comment cites Cycle World 2015 (9.62 s at 152.01 mph) and Cycle
  World's own rear-wheel dyno of that bike, 189.8 hp. If the test is Cycle
  World's, it should carry that dyno power as a row condition, as the six
  rows in `reports/quick_classes_split_2026_12.md` do.
- **Rows that span a rating update:** Panigale V4 R 2019-2025 (Euro 5 from
  2021: 160.4 kW @ 15,500, 111.3 Nm @ 12,000, Ducati scheda), Streetfighter
  V4 2020-2024 (2023: 13,000 / 9,500 rpm), Ninja H2 2015-2023 (the 2019
  update raised the rating; the row's comment gives 231 PS), Tesi H2
  2021-2026 (2021-2022: 166.4 kW, Motorrad & Reisen).
- **F4 RC weight.** `dry_mass_kg` 175 is the race-kit figure; moto-data
  prints 183 kg for the street bike (one read).
- **RSV4 FW1A** is scored on the 2021 RSV4 Factory's test through
  `SAME_PLATFORM_FALLBACKS`, which counts one test twice in the class.
- **Rows outside this class that look the same, not read in this pass:**
  1199 Panigale 2012 (195 hp, sport twin), 1299 Panigale 2015 (205 hp),
  ZZR1400 2006 (197 hp, touring) and CBR1000RR SP 2017 (192 hp) store
  round figures that look like PS or ram-air numbers. The 194 hp line also
  sets the torque-curve shape for every category (`defaults.py`), so a
  1199 Panigale rated below 194 hp would change curve shape; the 2026
  GSX-R1000R sits at 192.4 hp.
- **Gearing not sourced** on three scored rows: Panigale V4 R, RSV4 FW1A,
  H2 SX.
