# Real gearing: closing report and where the simulation still misses (December 2026)

This report closes the gearing-sourcing work of December 2026: batches 1 to
17 (PRs #177 to #202). Owner's brief: real gearing for every catalog bike,
read from manufacturer documents. Apply it even if accuracy dips. Retune the
classes only once all real data is in, then report where the simulation
still misses, to guide the physics-core work. The batch-by-batch record,
with every source and hold, is `reports/gearing_sourcing_2026_12.md`.

## 1. Where the data stands

> **Update, 10 December 2026.** A fourth pass through the manualslib mirror
> sites (batch 18 in `reports/gearing_sourcing_2026_12.md`) added six bikes
> and corrected the Multistrada V4 RS and KTM 990 RC R engine data. Sourced
> bikes are now 328 of 534. 169 of the 241 scored runs are on sourced
> gearing, and 72 are not, 52 of them at weight 0.7 or more. The lists in
> section 5 are as of 7 December.

- **322 of 534 catalog bikes** now run on primary, gearbox and final-drive
  ratios read from a manufacturer document. Each entry in
  `motoquant/scraper/sourced_gearing.py` cites its document and URL. An
  independent checker re-read every figure on its cited page before it
  landed.
- **167 of the 237 scored benchmark runs** are on sourced gearing. The
  other 70 are listed in section 5. 52 of them carry weight 0.7 or more.
- Three full research passes went over every bike without a document: one
  per brand, then a second full pass, then a targeted third pass on 31
  partial or held bikes. What remains is mostly blocked by what
  manufacturers publish, not by search effort:
  - Bajaj, TVS, Hero, CFMoto, Zontes and Yezdi owner's manuals print no
    ratios.
  - Recent Yamaha EU owner's manuals omit the primary and secondary.
  - Several bikes have Japanese-market documents only, and export final
    drives are known to differ.
- Acceptance rules held throughout:
  - The document must match the catalog bike's market and generation. A
    later model year of the same generation is acceptable.
  - A Japanese gear set is accepted only when an export document confirms
    the primary and final.
  - A catalog row spanning two gear sets gets its `year_from` generation
    only.

## 2. What real gearing did, on the same physics and corpus

A counterfactual sweep switched sourced gearing off and kept everything
else equal, so this is the effect of the gearing alone: same physics, pins,
benchmarks and holds.

| | Placeholder gearing | Real gearing |
|---|---|---|
| Weighted ET error (237 runs) | 0.2189 s | **0.2173 s** |
| Weighted ET bias | +0.026 s | **+0.001 s** |
| Weighted trap error (223 runs) | 4.80 km/h | 4.78 km/h |

| Class | N | Placeholder: error / bias | Real: error / bias |
|---|---|---|---|
| Adventure 700+ | 10 | 0.325 / −0.210 | **0.250 / −0.132** |
| Mid twins 300-500 | 8 | 0.336 / +0.232 | **0.241 / +0.058** |
| Two-strokes | 8 | 0.392 / +0.182 | **0.331 / +0.120** |
| Big road 1100+ | 9 | 0.252 / +0.252 | 0.227 / +0.225 |
| Sport twins 600-1300 | 42 | 0.192 / −0.038 | 0.185 / −0.037 |
| Cruisers 1300+ | 4 | 0.258 / −0.006 | 0.246 / +0.016 |
| Litre sport 195 hp+ | 28 | 0.135 / +0.004 | 0.133 / +0.015 |
| Sport 600-1000 | 75 | 0.176 / +0.032 | 0.176 / +0.026 |
| Singles 300-500 | 12 | 0.309 / +0.072 | 0.310 / +0.082 |
| Touring | 4 | 0.186 / +0.038 | 0.186 / +0.038 |
| Small I4 screamers | 2 | 0.108 / −0.032 | 0.111 / −0.029 |
| Mid twins 500-700 | 6 | 0.270 / +0.208 | 0.263 / +0.237 |
| Entry 150-200 | 9 | 0.500 / −0.252 | 0.503 / −0.279 |
| Cruisers 700-1300 | 9 | 0.295 / −0.029 | **0.335** / −0.020 |
| Entry 200-300 | 10 | 0.270 / +0.261 | **0.388 / −0.187** |
| Commuter under 150 | 1 | 0.588 / +0.588 | **1.055 / −1.055** |

Reading:

- **The headline barely moved, but the bias went to zero.** Placeholder
  gearing was not random. Family ratios were tuned against benchmarks in
  earlier epochs, so in several classes they were hiding other errors.
  Real gearing removes the cover.
- **Entry 200-300 flipped from 0.26 s slow to 0.19 s quick.** The old
  ratios were too tall and offset a top-end error. These bikes now trap
  2 % fast, which points at power or drag data, not gearing (section 3).
  The commuter row (one bike) and the cruisers 700-1300 behave the same way.
- **Adventure, mid twins 300-500 and two-strokes improved by 0.06 to
  0.10 s.** These are the classes where placeholders were furthest from
  the real ratios.

Over the whole month the tracked headline went from 0.2362 s (263 runs, 1
December) to 0.2173 s (237 runs). Most of that came from the other December
work that ran alongside the gearing:

- the benchmark review and source check;
- the physics-core tyre slip and launch constant;
- wheel-dyno power;
- published kerb weights.

See `reports/accuracy/history.jsonl`. Top-speed error against 83 published
top speeds is 11.1 km/h (bias +5.4 km/h).

## 3. Where the simulation still misses

The analysis covers the 167 scored runs on sourced gearing (error 0.203 s,
bias +0.010 s). No benchmark row prints a 60 ft time, so each bike's error
was split in two:

1. The torque curve was scaled until the simulated trap matched the
   published trap. The ET change this causes is the **top-end part**.
2. What remains is the **launch part**. It also holds mid-run error and
   benchmark noise, so it is a remainder, not a measurement.

The scripts and full tables are kept outside the repository, with the data
used for this report.

### 3.1 Class biases are top-end misses

| Class (sourced) | n | ET bias | Trap bias | Top-end part | Launch part | Power scale to match trap |
|---|---|---|---|---|---|---|
| Sport 600-1000 | 52 | +0.03 | +0.7 % | −0.05 | +0.08 | 0.98 |
| Sport twins | 32 | −0.05 | +1.2 % | −0.07 | +0.02 | 0.97 |
| Litre 195 hp+ | 24 | +0.04 | +0.4 % | −0.01 | +0.03 | 0.99 |
| Entry 200-300 | 9 | −0.33 | +2.0 % | **−0.35** | +0.03 | 0.94 |
| Big road 1100+ | 7 | +0.25 | −1.8 % | **+0.19** | +0.06 | 1.06 |
| Singles 300-500 | 8 | +0.10 | −0.2 % | +0.02 | **+0.25** | 1.01 |
| Cruisers 700-1300 | 6 | −0.10 | +0.8 % | −0.10 | **+0.15** | 0.99 |
| Mid twins 300-500 | 6 | +0.14 | −2.1 % | **+0.23** | −0.09 | 1.07 |
| Adventure | 7 | −0.15 | +2.6 % | **−0.20** | +0.05 | 0.92 |
| Mid twins 500-700 | 6 | +0.24 | −1.6 % | **+0.20** | +0.04 | 1.06 |

Every large class bias is a top-end miss, which comes from power, mass or
drag figures. Only the singles 300-500 and the cruisers 700-1300 miss at
the launch, and both have small samples.

Error budget on sourced runs with a trap:

| Fix | Error |
|---|---|
| Today | 0.195 s |
| Best constant shift per class (the ceiling of a class retune) | 0.167 s |
| Every bike's trap matched | 0.166 s |
| Both | 0.143 s |

About 0.14 s is bike-to-bike scatter that neither a retune nor better power
data can reach.

### 3.2 What the residuals follow, and what they do not

Gearing no longer explains anything. Top-gear ratio, rpm at the trap, gear
at the trap and first-gear speed all correlate under 0.1 with the residual.
The signals that remain:

- **Trap residual (r = −0.65, 0.059 s per 1 %).** Each bike's power, mass
  or drag figures.
- **Italian makers.** 30 measured rows trap 2.2 % fast and run 0.15 s
  quick, with an implied power scale of 0.94. Japanese bikes are at 1.00.
  This looks like optimistic rated power, which is data, not physics.
- **2000s strip-timed sport rows.** 30 rows have a launch part of
  +0.17 s, an implied launch constant of 0.87. Dragy rows from 2018 on give
  −0.05 s, which matches today's 0.80. All three pinned reference bikes
  match their printed magazine tests at about 0.905. Era, rider and venue
  move together in this corpus, so it cannot say which of them is the cause.
- **Wheel-dyno curves vs synthetic curves.** Wheel curves run +0.15 s
  against −0.01 s for synthetic ones. All ten wheel-curve strip rows are
  positive, which overlaps the strip-era signal above.
- **CdA spread.** The trap residual falls with ln CdA at −3.4 ± 1.5 % per
  unit, against the model's own −9.6. Bikes under 0.30 m² trap 1.6 % fast
  and those over 0.42 m² trap 1.2 % slow. Perhaps 35-60 % of the catalog's
  CdA spread is spurious.
- **Trap convention.** The sim reports speed at the line. A drag strip
  reports the average over the last 66 ft, which is about 0.6 % lower on
  every bike.

### 3.3 The largest single-bike misses on real gearing

| Bike | Miss (s) | Likely cause |
|---|---|---|
| Suzuki Bandit 1250 2007 | +0.73 | Top end: traps 180 km/h vs 193; needs ×1.2 power. Rated 98 hp, CdA 0.44. |
| Kawasaki Ninja 1000 2011 | −0.60 | The benchmark (11.30 s at 198.7 km/h) contradicts the same engine's other rows (Ninja 1000SX 2020 −0.10, Z1000 2014). |
| Indian Scout Bobber 2025 | −1.16 (w 0.5) | Aggregator row with no trap; the Scout 2015 on the same platform is −0.07. |
| Honda CBR300R 2014 | −0.57 | Top end, traps 3.3 % fast. Power or drag data. |
| Yamaha MT-25 / YZF-R25 2014 | −0.54 / −0.53 | MT-25 top end; R25 traps right and is already advisory. |
| KTM RC 390 2022 | +0.49 | Launch part +0.31; Dragy row disagrees with the same engine's Duke 390 row (−0.11). |
| Ducati 1299 Panigale 2015 | −0.49 | Traps 4 % fast: rated power. |
| TVS Apache RTR 200 4V 2016 | +0.48 | Wheel curve peaks at 16 hp against 20.2 hp rated. |
| Kawasaki ZX-9R 2000 / Z1000 2014 | +0.46 / +0.39 | Launch: the 2000s strip pattern; Z1000 sim 0-60 mph 2.98 s vs printed 2.5. |
| Honda CB1100 2013 | +0.46 | Top end +0.28, launch +0.18; sim 0-60 mph 3.67 s vs printed 3.3. |
| Hyosung GT650R 2010 | −0.59 (w 0.7) | Traps 6.9 % fast: second-hand 73.5 hp figure overstated. |
| Honda VFR800F 2014 | +0.41 | Traps 5 % slow; 198 km/h is high for 106 hp and 317 kg. Row or power. |
| Kawasaki Ninja H2 / Z H2 | +0.38 | Trap 4-5 % slow; the configs carry no supercharger boost model. |

## 4. What to work on next, ranked

These gains are linearised from per-bike runs and fitted on the same data,
so read them as upper bounds.

**Data (largest gains, no physics change):**

1. Rated power of Italian bikes. A 0.94 scale takes the whole corpus from
   0.2173 to about 0.210 s, the largest single gain found. Replace rated
   figures with published wheel-dyno runs where they exist, rather than
   applying a scale.
2. Benchmark rows that contradict their siblings (Ninja 1000 2011, RC 390
   2022, Scout Bobber 2025, VFR800F 2014). Route them through the
   automated benchmark review.
3. Kerb weights for the 108 sourced bikes still on claimed dry mass, and
   power or curve figures for the Bandit 1250, CBR300R, MT-25, GT650R and
   Apache RTR 200 4V.

**Physics core:**

1. **Launch of 100 hp+ bikes on drag strips.** The best-characterised
   strip rows want a launch constant of 0.87-0.90, not 0.80. The constant
   only acts above about 60 hp. Below 40 hp, class grip sets the launch.
   - Alone, the change gains little, because those rows also trap high.
   - Combined with the data fixes above, it reaches about 0.186 s on
     sourced runs.
   - Against it: the Hayabusa reference is only 0.08 s slow to 60 mph.
   - Falsifiable test: collect printed 0-60 mph and 1/8-mile figures for
     the Sport Rider and Cycle World rows before changing anything. Seven
     rows exist today.
2. **Score strip traps as a 66 ft average.** This changes no ET. Trap bias
   on sourced runs goes from +0.63 % to +0.40 %. Test: strip and Dragy
   trap biases should converge.
3. **CdA spread.** Test against the 83 published top speeds: the residual
   should show the same sign against ln CdA, with a steeper slope.
4. **A power-independent driveline loss for small bikes.** Bikes under
   40 hp run 0.21 s quick, all top end. Low confidence: the implied power
   scale does not rise cleanly with power.
5. **Supercharged bikes** (Ninja H2 family). There is no boost model.

**Class retune (after the above):** the remaining class knob is grip for
singles 300-500, cruisers, adventure and mid twins. Its ceiling is about
0.03 s on sourced runs. Retuning now would refit data errors into
constants.

## 5. Open items

**BMW water-cooled boxer output stage.** The R 1250 RS rider's manual prints
a separate gearbox output stage of 1.061 (35:33) and a 31/11 bevel. The R
1300 GS manual prints only its 32/11 bevel (2.909), so the press kits'
2.910 is the bevel alone. Whether the press-kit gear ratios already include
the output stage could not be read from a GS document. Adding the stage
moves the R 1200 GS 2013 and R 1300 GS by only 0.02-0.04 s, so the entries
stay as printed. The R 1250 GS is held on this question.

**Pinned reference bikes.** `defaults.py` is unchanged; the owner's
decision is still pending.

- **Hayabusa Gen1:** matches the 2001 owner's manual exactly.
- **GSX-R1000 K5:** primary and final match the K5 service manual, but its
  2nd-6th gears match neither the K5 manual nor the K1-K4 manual. The K5
  manual's 2nd-6th equal the K7's.
- **YZF-R1 4C8:** 5th, 6th and the final drive differ from the 2007 and
  2008 US owner's manuals.

**Benchmarked bikes still without a document (70).** Those at weight 1.0:

- **Suzuki:** GSX-R750 2008, GSX-R1000 2001 and 2009, TL1000R, GSX-S1000
  2021, Katana 2019, B-King, GSX-R750 K5, GSX-R750 1985, GSX-S750 2015.
- **Yamaha:** YZF-R1 2007 (the R1 pin's catalog twin, deliberately kept out
  of the table), YZF-R15 V3 and V4, MT-15 V1 and V2, FZR1000 EXUP, Tracer 9
  GT, MT-07 SP 2021, MT-09 Y-AMT.
- **Kawasaki:** Ninja ZX-6R 2009 and 2019, ZX-10R 2004, ZX-7R 2000, ZX-9R
  1994, Ninja ZX-25R Indonesia, Ninja H2 SX SE+ 2024, Ninja H2 SX.
- **Others:** H-D V-Rod Muscle, Aprilia Tuono 660, RS 660 Factory and
  Extrema, Bajaj Pulsar NS200 2012, Honda CBR250RR Indonesia, CBR900RR 1992
  and 1998, Triumph Daytona 955i.

The reason each is held, and the next step, is in the sourcing report.

**Catalog questions (none changed here).**

Displacement or drive type wrong:

- KTM 990 RC R: the row says 889 cc, KTM prints 947 cc.
- Ducati Multistrada V4 RS: the row says 1158 cc, Ducati prints 1103 cc.
- BMW R 1250 GS: the row says chain, the bike has a shaft.
- Buell XB12R, H-D Breakout 117 and Indian Chieftain Dark Horse: the rows
  say chain, the documents print a belt.
- TVS NTorq 125: the row says five gears, the scooter has a CVT.
- Yamaha FZR1000 EXUP: the row says six gears, period documents print five.

Models that may not exist:

- Yamaha "MT-07 SP" 2021: no Yamaha document names it.
- Royal Enfield "Scram 450" 2024: not a released model.

Rows spanning two gear sets, which need splitting:

- Yamaha FJR1300 (five-speed 2013, six-speed from 2016).
- Suzuki GSX-S750 (a different sixth gear from 2017).
- Buell XB12R (gear change in 2006).
- MV Agusta Dragster 800 (new gearbox for MY2022).
- Royal Enfield Bullet 500 (UCE engine from 2008).
- Honda CB125R (DOHC from 2021).
- Husqvarna Svartpilen 401 (399 cc from 2024).
- KTM 390 Duke (399 cc from 2024).
