# Big-bike ratings and the cruiser 700-1300 cc rows (December 2026)

The adventure and litre-sport passes (`reports/adventure_audit_2026_12.md`,
`reports/litre195_audit_2026_12.md`) found ratings stored in the wrong unit:
PS or CV figures, or Kawasaki's ram-air figure, carried as hp. The other
big-bike classes had not had that pass: cruisers from 1,300 cc, big-bore road
bikes, touring bikes, and the 700-1,300 cc cruisers. This pass reads their
ratings against maker documents, then audits, row by row, the big-bike class
with the largest remaining gap to its noise floor. It changes only what a
document supports. Nothing is tuned, and the simulator is unchanged.

## 1. Every class: error, floor and gap, both ways

The noise floor carries a source-period term since PR 298
(`reports/noise_floor_2026_12.md`, section 11). It is estimated only from
bikes tested in more than one source-period, kept only where it lowers the
leave-one-bike-out disagreement, and it touches neither the simulation nor
the headline. The table gives each class's floor and gap without the term and
with it, after this pass, ranked by the gap with the term. Classes whose error
moved show the change.

| Class | n | Error (s) | Bias (s) | Floor (s) | Gap (s) | Floor with term (s) | Gap with term (s) |
|---|---|---|---|---|---|---|---|
| mid-twin-500-700 | 10 | 0.390 | −0.067 | 0.127 | 0.282 | 0.128 | 0.281 |
| single-300-500 | 21 | 0.348 | −0.054 | 0.141 | 0.218 | 0.161 | 0.198 |
| mid-twin-300-500 | 12 | 0.285 | −0.135 | 0.128 | 0.150 | 0.135 | 0.143 |
| adventure | 15 | 0.262 | −0.195 | 0.140 | 0.126 | 0.144 | 0.122 |
| commuter-sub150 | 8 | 0.262 | −0.259 | 0.138 | 0.119 | 0.135 | 0.121 |
| two-stroke | 7 | 0.286 | +0.154 | 0.144 | 0.124 | 0.148 | 0.119 |
| litre-sport-195+ | 24 | 0.228 | −0.106 | 0.132 | 0.124 | 0.150 | 0.106 |
| entry-150-200 | 11 | 0.289 | +0.042 | 0.139 | 0.115 | 0.147 | 0.106 |
| **cruiser-700-1300** | 10 | 0.2785 → 0.2804 | +0.006 → +0.008 | 0.130 | 0.099 | 0.137 | 0.092 |
| **big-road-1100+** | 9 | 0.1749 → 0.1732 | +0.069 → +0.068 | 0.111 | 0.074 | 0.113 | 0.072 |
| cruiser-1300+ | 4 | 0.209 | −0.209 | 0.135 | 0.074 | 0.152 | 0.057 |
| **touring** | 5 | 0.1803 → 0.1828 | +0.104 → +0.107 | 0.129 | 0.054 | 0.139 | 0.044 |
| litre-sport-600-1000 | 81 | 0.173 | −0.003 | 0.119 | 0.049 | 0.129 | 0.039 |
| sport-twin-600-1300 | 48 | 0.175 | −0.033 | 0.136 | 0.039 | 0.149 | 0.026 |
| entry-200-300 | 16 | 0.172 | −0.032 | 0.126 | 0.021 | 0.156 | −0.008 |
| small-i4-screamer | 2 | 0.232 | −0.048 | — | — | — | — |

Adventure and litre-sport have had their pass. Among the big-bike classes
that had not, cruiser 700-1300 has the largest gap either way (0.099 s, 0.092
s with the term), so it gets the row-by-row audit (section 4).

## 2. What was wrong: the ratings

Of the catalog rows in the four classes, 34 were read against
published figures, with two sources for every value that changed. 13 carried
a PS or CV figure, or a ram-air figure, as hp. Each
now carries the maker's static kW × 1.341, with the rpm and torque the
documents print. Both reads are quoted in a comment beside the value. The
simulator adds ram air itself (`motoquant/submodels/aero.py`), so a Kawasaki
row carries the static figure. Eight rows with a maker document, or a
magazine printing the maker's launch data, are registered in
`scripts/maker_ratings.json`, so `scripts/check_engine_ratings.py` holds them
to it.

| Bike (row) | Class | Stored | Maker | Now | Reads |
|---|---|---|---|---|---|
| Kawasaki ZZR1400 (2006) | touring | 197 hp (ram air) | 139.5 kW @ 9,500 | 187.1 hp | motorcyclespecs (with and without ram air); bikesales |
| Kawasaki Ninja H2 SX SE+ (2024) | touring | 200 hp | 147.1 kW @ 11,000, 137.3 Nm @ 8,500 | 197.3 hp | Kawasaki Australia 2024 spec sheet*; Motorrad & Reisen |
| Yamaha FJR1300 (2013) | touring | 146 hp | 107.5 kW @ 8,000 | 144.2 hp | Yamaha Europe FJR1300AE factsheet*; Motorrad & Reisen |
| BMW K1600 GT (2022) | cruiser 1300+ | 160 hp | 118 kW @ 6,750 | 158.2 hp | BMW Motorrad UK technical data*; Motorrad & Reisen |
| BMW K1300S (2008) | big-road | 175 hp | 129 kW @ 9,250 | 173.0 hp | Motorrad & Reisen; motorcyclespecs |
| Suzuki GSF1250 Bandit (2007) | big-road | 98 hp, torque @ 3,750 | 72 kW @ 7,500, 108 Nm @ 3,700 | 96.6 hp, torque @ 3,700 | suzukicycles.org; Motorrad & Reisen |
| KTM 1390 Super Duke R EVO (2024) | big-road | 190 hp | 139.8 kW @ 10,000 | 187.5 hp | KTM technical specifications (190 PS); Motorrad & Reisen |
| Suzuki GSX-S1000GX (2024) | touring | 152 hp | 112 kW @ 11,000 | 150.2 hp | suzukicycles.org; motorcyclespecs |
| BMW R 1300 R (2025) | big-road | 144.8 hp (108 kW) | 107 kW @ 7,750 | 143.5 hp | BMW Motorrad UK technical data*; motorcyclespecs press text |
| Yamaha MT-01 (2005) | cruiser 1300+ | 90 hp, 150.0 Nm | 66.3 kW @ 4,750, 150.1 Nm | 88.9 hp, 150.1 Nm | Yamaha global showroom*; motorcyclespecs |
| BMW R 18 (2020) | cruiser 1300+ | 91 hp | 67 kW @ 4,750 | 89.8 hp | BMW press release T0307047EN*; BMW Motorrad UK |
| Triumph Rocket 3 Storm R (2024) | cruiser 1300+ | 182 hp, 221 Nm | 134 kW @ 7,000, 225 Nm @ 4,000 | 179.7 hp, 225 Nm | Triumph UK specification*; Motorrad & Reisen |
| Ducati Diavel 1260 S (2019) | cruiser 700-1300 | 159 hp | 117 kW @ 9,500 | 156.9 hp | MCNews ?p=246699 (Ducati launch data)*; motorcyclespecs |

\* registered in `scripts/maker_ratings.json`.

One more row moved without a rating change: the Norton V4SV's peak torque is
at 9,000 rpm (bikesales, Motorrad & Reisen, Bennetts all print 125 Nm @
9,000), not 9,500. Its power stays at 185: Norton is quoted at 185 hp or bhp,
Motorrad & Reisen prints 185 PS (135 kW) and moto-data 136 kW, and no Norton kW
figure was read, so hp or PS is not settled. That is now an open entry in
`scripts/check_power_units.py`.

The rating gate gained one baselined finding: the H2 SX SE+ (2024) and the H2
SX (2018-2023) now share figures at different torque rpm. Both are right:
Kawasaki's 2022 update moved peak torque from 9,500 to 8,500 rpm, and the
2018-2023 row spans the change.

None of these crosses a class line or the importer's 162 hp grip gate.

### Checked and left as they were

- **Within rounding of the maker's kW:** Speed Triple 1200 RR and RS (177.6
  bhp; stored 178 and 177), CB1100 (66 kW = 88.5; stored 89), Rebel 1100 (64
  kW = 85.8; stored 86; Visordown, motorcyclespecs), Diavel V4 (124 kW in
  MCNews and Cycle News, 123.6 kW stored as 165.7), B-King (135 kW, 181),
  Bonneville Bobber (76.9 bhp), VMAX 1200 (108 kW = 145 hp).
- **US claims that differ from European sets (a market question, not a unit
  error):** Challenger (Indian US 122 hp and 128 lb-ft; Australia 90.1 kW and
  178 Nm), V-Rod Muscle (122 hp US; Motorrad & Reisen 89 kW), VRSCA V-Rod
  (115 hp US; 84 kW in European sheets), Scout Bobber 2025 (105 hp US),
  Sportster S (Harley-Davidson's own "121 HP / 90 kW", rounding).
- **Figures that disagree between sources:** ZRX1200R (83, 88.9 and 90 kW are
  all printed; it scores on Cycle World's dyno power anyway), FTR 1200 S (Kiwi
  Rider prints 91.7 kW / 123 hp and 120 Nm, Motorrad & Reisen 88.3 kW for 2019
  and 90.5 kW for 2021 with 117 Nm, 1000PS 120 hp and 115 Nm), Fat Bob 114
  (one European read, 94 PS / 69 kW; Harley-Davidson US prints only J1349
  torque).
- **No maker power figure exists:** Sport Chief (Indian prints only torque;
  the stored 122 hp is the PowerPlus engine's figure), Chief Dark Horse, Chief
  Bobber Dark Horse and Chieftain Dark Horse (79 to 94 hp in three rows, no
  document for any).

Not re-read in this pass (from memory of maker figures they look consistent
with kW × 1.341, but that is not a read): Breakout, Low Rider S and ST, Road
Glide, Street Bob, Forty-Eight, Iron 883, Nightster, Pursuit Dark Horse, 101
Scout, Scout 2015, CFMoto 1250TR-G, CBR1100XX, ZX-12R, Hayabusa (two rows),
1290 Super Duke R, Rocket 3 R, VMAX 1700, R 1250 RT, NT1100, V100, Tracer 9
GT and GSX1400 (already an open entry in `scripts/check_power_units.py`).

## 3. Effect

Reference times are bit-identical. The headline is unchanged (0.2193 s over
283 runs; bias −0.0404 → −0.0403 s). Six scored bikes moved, all by less than
0.02 s, because most of their tests carry the test bike's own dyno power, so a
rating changes only the curve's shape:

| Bike | Class | Before (s) | After (s) |
|---|---|---|---|
| BMW K1300S | big-road | −0.164 | −0.159 |
| Suzuki GSF1250 Bandit | big-road | +0.209 | +0.201 |
| Ducati Diavel 1260 S | cruiser 700-1300 | +0.345 | +0.361 |
| Kawasaki Ninja H2 SX SE+ | touring | +0.303 | +0.298 |
| Kawasaki ZZR1400 | touring | +0.161 | +0.169 |
| Yamaha FJR1300 | touring | +0.291 | +0.304 |

Big-road 0.1749 → 0.1732 s, cruiser 700-1300 0.2785 → 0.2804 s, touring
0.1803 → 0.1828 s. The two classes that got worse did so on truthful data:
the Diavel, ZZR1400 and FJR1300 were already slow and are now simulated on
less power, which is what their makers state. Recorded with
`make accuracy-update`. Reseeding a copy of main's database changes the 14
rows' `bike_models` ratings, config blobs and synthetic curves and nothing
else; no wheel curve is rejected and the parts fits are unchanged (37,708).

## 4. Cruiser 700-1300, row by row

Ten scored bikes. For each: its tests, its error, and what was checked (rating,
weight, gearing, tyres, the test row).

| Bike | Tests | Error (s) | What was checked | Finding |
|---|---|---|---|---|
| Indian Scout Bobber (2025) | TopSpeed.com aggregator summary, 12.70 s, no trap (weight 0.5) | −1.09 | Rating 105 hp (US claim), kerb from Motorcycle.com, gearing sourced | The only test is an aggregator figure that no TopSpeed page found here repeats. The benchmark reviewer puts it 2.8 robust sigma slow for its power to weight, under the 3.5 hold line. Kept (no rule holds it); it is 0.55 s of the class's 2.21 s weighted error. |
| Harley-Davidson VRSCA V-Rod (2002) | Motorcyclist Hard Numbers 11.31 s @ 115.0 mph (scale weight 620 lb); MCN 11.38 s via Wikipedia (its 185 km/h trap is a forum figure) | +0.60 | Rating 115 hp, sourced gearing (H-D spec reprints), sourced rev limit, scale weight | Slow with the trap about 2.6 km/h low. Motorcyclist printed 109.3 hp at the wheel, but which of its two dynos measured it is marked only in colour, so it is not used. With it, the trap comes out 1.5 km/h high and the error falls to +0.36 s on that test (+0.43 s for the bike): the power deficit is real, and what remains is in the launch. Not applied: the dyno is unknown. |
| Ducati Diavel 1260 S (2019) | inSella 0-400 m 10.6 s | +0.36 | Rating now 117 kW (was CV), sourced gearing, published kerb, tyres | Runs on cruiser grip (mu 1.20) because the importer's grip gate uses power (162 hp) as a stand-in for sport radials. It wears the same Pirelli Diablo Rosso III 240/45 ZR17 rear as the Diavel V4, which the gate does admit (mu 1.40). On that grip it would be +0.19 s, about the size of inSella's source-period offset (its times read 0.19 s quick). Not applied: one scored bike, nothing held out. |
| Harley-Davidson V-Rod Muscle (2009) | Rider Magazine 2/2009, 11.875 s @ 114.1 mph | −0.27 | Rating 122 hp (US; Europe 89 kW = 119.4 hp), sourced rev limit; gearing and weight not sourced | Quick, trap within 0.6 km/h: the launch reads quick. Left (the rating is a market set, section 2); its gearing and weight are leads. |
| Ducati Diavel V4 (2023) | MCN 2023, 10.3 s, no trap | +0.24 | Rating 123.6 kW (124 kW in two reads), sourced gearing, published kerb, mu 1.40 | Nothing found. |
| Indian FTR 1200 S (2019) | MotoStatz Dragy 11.2 s @ 193 km/h; inSella 0-400 m 11.5 s | −0.18 | Rating (sources disagree, section 2), tyres and drag area (fixed in PR 230), sourced gearing | The trap matches MotoStatz, where the sim is 0.14 s quick; inSella's 0-400 m test reads 0.22 s quick, about that source's offset. Nothing to change. |
| Honda Rebel 1100 (2021) | Owner Dragy run 12.14 s @ 170 km/h (Sport mode) | +0.12 | Rating (64 kW in two reads), sourced gearing, published kerb | Trap 4.5 km/h high, ET slow: the launch is 0.44 s slow. The source does not say whether the bike was the DCT or the manual; the catalog runs the manual. Lead. |
| Harley-Davidson Sportster S (2021) | HDForums timeslip 11.10 s @ 122 mph (weight 0.3) | −0.15 | Rating (H-D 90 kW), sourced gearing and rev limit | Trap matches. Nothing to change. |
| Harley-Davidson Nightster (2022) | Cycle World 3/22, 12.52 s @ 109.3 mph (scale weight, 78.5 hp wheel); inSella 0-400 m 11.9 s | −0.04 | Test conditions, sourced rev limit; gearing not sourced | Two measured tests 0.62 s apart; the sim sits between them (−0.49 and +0.28). Nothing to change. |
| Indian Scout (2015) | MCN 11.93 s (second-hand) | −0.01 | — | Nothing found. |

What the class's error is made of: two rows carry over half of it. The Scout
Bobber's aggregator figure is 0.55 s of the 2.21 s weighted sum (without it
the class would be at 0.226 s, 0.10 s above its floor), and the V-Rod's
measured slowness is 0.42 s. Neither has a documented fix. The class bias is
near zero (+0.008 s): bikes miss both ways, mostly in the launch.

## 5. Leads

- **Grip gate by tyre, not power.** The 162 hp gate's own comment names the
  tyres (Diablo Rosso III, 240-section rears) as its reason. A rule keyed on
  the documented tyre would admit the Diavel 1260 S (counterfactual +0.36 →
  +0.19 s). It needs a second scored bike on such tyres to hold out first;
  the catalog has none (the Diavel 1200 and XDiavel are not in it).
- **V-Rod power.** Which dyno Motorcyclist used for the 4/02 V-Rod (a page
  image would show the colour). If it is the Dynojet, 109.3 hp at the wheel
  is about 120 hp at the crank, against the 115 hp claim.
- **V-Rod and Rebel 1100 launch.** With the trap right, both are 0.44-0.45 s
  slow before the top end. The V-Rod's peak torque is at 7,000 rpm, where the
  sim launches without a two-step. The Rebel's source does not name the
  gearbox.
- **Scout Bobber 2025.** A measured test of the 1250 Scout family (101 Scout,
  Sport Scout, Scout Classic share the engine) would replace the aggregator
  figure.
- **V-Rod Muscle** gearing and kerb weight are unsourced; **Nightster** gearing
  is unsourced.
- **Ratings still open:** Norton V4SV hp or PS; Sport Chief and the Chief
  Dark Horse family (no maker power figure); Harley-Davidson and Indian US
  versus European sets (Fat Bob 114, Challenger, both V-Rods); FTR 1200 S
  (three kW figures); the 18 rows not yet re-read.
