# Rev limits for big-bore road and cruiser bikes (December 2026)

15 December 2026. Branch `claude/project-thread-ikgzgt`, on main after PR 214
(0.2108 s, bias +0.0002 s over 241 runs).

## Why

After the gearing, kerb-weight and Cycle World passes, the big-bore road class
(1100 cc and up) was the drag class furthest from its noise floor: 0.228 s
weighted error against a 0.122 s floor, predicted slow by +0.176 s, with the
trap speed about 1.4 % low ([noise_floor_2026_12.md](noise_floor_2026_12.md)
§ levers). A low trap with the test bike's own dyno power and scale weight
(Bandit 1250, CB1100, ZX-12R and CBR1100XX all carry them) points at how the
engine is used above peak power, not at the rated power.

The importer did not know where any of these engines stop. It derived the
redline from the rated peak-power rpm and one factor per engine class:
x1.10 for big four-strokes, x1.22 for 1200-1400 cc cruisers and x1.30 above
1,400 cc. Real big-bore engines spread far around that. The Bandit 1250 peaks
at 7,500 rpm and revs to 9,500 (x1.27), so the sim cut it at 8,250 and shifted
it early in every gear. The V-Rod Muscle peaks at 8,250 and its limiter is at
9,000 (x1.09), so the class factor let it rev to 10,065. The redline sets where
the synthetic torque curve ends, where the simulated rider shifts and where the
limiter cuts, so the error went straight into the trap speed.

## What changed

**Sourced rev limits** (`motoquant/scraper/sourced_rev_limits.py`). For every
benchmarked bike in the two cruiser classes and big-bore road, the rev limit
was looked for in the owner's manual, the press kit or a magazine road test of
that bike. A figure is used only if it sits above the catalog's rated
peak-power rpm. Each was read three times: when found, blind by a second
reader given only the page and the model, and once more to record the
sentence. The importer uses the figure in place of the class estimate;
matching is on the exact catalog key. Where a page prints both a red line and
the point the limiter cuts, the cut is used (ZX-12R: red line 11,500, cutout
12,200), because the sim's redline is where its limiter starts.

| Bike | Rated peak (rpm) | Class estimate | Sourced | ET error, before -> after (s) | Trap error (km/h) |
|---|---|---|---|---|---|
| Suzuki GSF1250 Bandit 2007 | 7,500 | 8,250 | 9,500 (owner's manual "do not exceed"; Rider "redline") | +0.35 -> +0.25 | -6.6 -> -5.3 |
| Honda CB1100 2013 | 7,500 | 8,250 | 8,500 (Honda press pack "revs to") | +0.28 -> +0.25 | -3.1 -> -2.6 |
| BMW K1300S 2008 | 9,250 | 10,175 | 11,000 (rider's manual, maximum engine speed) | +0.05 -> +0.01 | +1.4 -> +2.0 |
| Kawasaki ZX-12R 2000 | 10,500 | 11,550 | 12,200 (Cycle World 6/00, electronic cutout) | +0.21 -> +0.18 | -5.7 -> -5.2 |
| Kawasaki ZRX1200R 2001 | 8,500 | 9,350 | 10,500 (Motorcycle.com, ZRX1200S) | +0.26 -> +0.20 | -3.7 -> -2.9 |
| Yamaha VMAX 1700 2009 | 9,000 | 9,900 | 9,500 (owner's manual red zone) | -0.22 -> -0.19 | +6.1 -> +4.0 |
| Triumph Rocket 3 R 2020 | 6,000 | 6,600 | 7,000 (Triumph media kit) | +0.18 -> +0.15 | +3.1 -> +4.1 |
| H-D VRSCA V-Rod 2002 | 8,250 | 9,075 | 9,000 (Cycle World 11/01, limiter) | +0.61 -> +0.62 (with the fixes below) | -3.8 -> -3.0 |
| H-D V-Rod Muscle 2009 | 8,250 | 10,065 | 9,000 (RevZilla review) | -0.29 -> -0.23 | +0.8 -> +0.2 |
| H-D Sportster S 2021 | 7,500 | 9,150 | 9,500 (RideApart, rev limit) | -0.09 -> -0.10 | -0.6 -> -0.5 |
| H-D Nightster 2022 | 7,500 | 8,250 | 8,500 (Cycle World dyno test) | -0.43 -> -0.44 | +2.5 -> +2.7 |
| Indian Scout 2015 | 8,100 | 8,910 | 9,000 (Cycle World 11/14) | +0.03 -> +0.02 | no trap |

Found and not used (`HELD` in the module): the B-King's "11,000-rpm rev
range" in Cycle World 2/08, which also reports a gear-dependent limiter (9,300
rpm in fifth, 8,600 in sixth) that one sim redline cannot represent; the VMAX
1200's 2002 US owner's manual red zone of 8,500 rpm, below the catalog's
rated peak of 9,000. No figure was found for the CBR1100XX (one spec page
prints both 10,800 and 11,800), the 1290 Super Duke R 2022, FTR 1200 S, Rebel
1100, Diavel V4, Scout Bobber 2025 or Fat Bob 114; they keep the class
estimate.

**Three catalog corrections** found on the way, each read twice:

* H-D VRSCA V-Rod 2002 gearing. The catalog carried Sportster-like ratios
  (3.25 ... 1.04). H-D's specification tables (2002 and 2003 VRSCA, as
  reprinted by Total Motorcycle) print primary 117/64, belt 72/30 and overall
  ratios 10.969 / 7.371 / 5.900 / 5.095 / 4.563, which is 2.50 / 1.68 / 1.345 /
  1.161 / 1.04 inside the box: first gear was 30 % too short. Now a
  `sourced_gearing.py` entry.
* H-D VRSCA V-Rod 2002 weight. The same tables print 279.4 kg in running order
  beside the 270.4 kg dry figure the catalog used; the running-order figure is
  now the bike's kerb weight (`scripts/published_kerb_weights.json`, taken as
  printed like the other H-D running-order rows).
* Honda CBR1100XX 1997. Honda's 1996 factbook prints 164 PS at 10,000 rpm
  (DIN) and 12.7 kg-m at 7,250 rpm; Cycle World 10/96 gives the same claim as
  162 hp at 10,000. The catalog had 164 hp at 9,500. Now 161.8 hp at
  10,000 rpm; its row moved +0.27 -> +0.23 s.

## Result

Reference times bit-identical (K5 10.0941 s, R1 10.1380 s, Hayabusa
10.1133 s).

| | Before | After |
|---|---|---|
| Headline, weighted mean abs ET error (241 runs) | 0.2108 s | 0.2090 s |
| Bias | +0.0002 s | -0.0009 s |
| Big-bore road 1100+ (9) | 0.2283 s, bias +0.176, gap to floor +0.106 | 0.1954 s, bias +0.143, gap +0.073 |
| Cruiser 1300+ (3) | 0.2749 s | 0.2578 s |
| Cruiser 700-1300 (9) | 0.3327 s | 0.3261 s, gap +0.144 |
| Trap, weighted mean abs | 4.09 km/h | 4.07 km/h |
| Top speed vs published (83) | mean 10.4, median 9.0 km/h | mean 10.3, median 8.4 km/h |

No other class moved. Measured again on top of the inSella tests (PR 215, 252 runs) the
headline goes 0.2205 -> 0.2188 s (bias -0.0033 -> -0.0043 s) with the same class
figures. Report `reports/acc_final_2026_12_15_rev_limits.json`;
top speed `reports/sweep_topspeed_2026-12-15.json`; surrogate v2.39.

## Tried and dropped in the same pass

* **Sport Rider's dyno power at catalog level** (62 bikes with a Sport Rider
  rear-wheel figure, applied to the catalog bike rather than as a test
  condition): headline 0.2108 -> 0.2133 s. It fixes the Italian bikes' traps
  but makes their ETs worse (1199 Panigale +0.03 -> +0.20 s), so the Italian
  rated-power question needs per-bike evidence, not a blanket swap.
* **The tester's measured peak-power rpm** to reshape the curve for the 66
  rows that print one: 0.2108 -> 0.2106 s, inside the noise. Sport Rider's
  peak rpm sits at 0.99 of the catalog's on the median; only the Bandit is off
  (8,850 measured against 7,500 rated).
* **V-Rod gearing alone** made the 2002 V-Rod slower (+0.61 -> +0.66 s): the
  real first gear is taller. Its two magazine tests agree (11.31 and 11.38 s)
  and its trap is within 3 km/h, so its 0.6 s miss is in the launch, which
  this lane does not tune.

## What is left in the class

* Bandit 1250 2007 (+0.25 s, trap -5.3 km/h) with Sport Rider's dyno power
  and scale weight. The test bike was the half-faired 1250S; the catalog
  carries the naked Bandit's drag area (Cd x A 0.437). A faired-variant drag
  figure is the next lever.
* ZX-12R (+0.18 s, trap -5.2 km/h) with Cycle World's 156.6 hp at the wheel;
  its drag area already matches its 187 mph top speed.
* CB1100 (+0.25 s, trap -2.6 km/h) with Cycle World's measured bike.
* Sport Rider passed more big-road bikes than are bound (B-King '08, ZX-12R
  '01 and '05, CBR1100XX '97 and '99, K1300S '09); adding them as second tests
  is with the "Add measured tests for weak classes" lane.

## Yamaha's 890 cc triple (later the same day)

The importer gives a 700 cc-and-up four-stroke road engine 1.10 x its rated
peak-power rpm, so every 890 cc CP3 bike in the catalog revved to 11,000 rpm.
The owner's manuals print where the tachometer's red zone starts, and they
put it lower, at 1.05-1.06 x the rated 10,000 rpm:

| Catalog bike | Document | Red zone |
|---|---|---|
| MT-09 (2021) | MTN890 owner's manual, Yamaha Motor Europe, 1st edition August 2020 | 10,600 r/min |
| XSR900 (2022) | MTM890N owner's manual, 1st edition December 2021 (Australian edition) | 10,600 r/min |
| Tracer 9 GT (2021) | MTT890D Bedienungsanleitung, Yamaha Motor Europe, November 2020 | 10,600 U/min |
| XSR900 GP (2024) | MTM890D owner's manual, Yamaha Motor Europe, December 2023 | 10,500 r/min |

Each figure was read twice from its document, the second time with a
question that did not name the figure. The 2024 engine prints 10,500 in every
manual found (the 2024 MT-09 manual, MTN890R; the 2023 Tracer 9 GT+,
MTT890D-K; the XSR900 GP). Not applied, and listed in `HELD`:

* **MT-09 SP (2021).** The MT-09 manual covers the MTN890 only. The SP's own
  US manual is on manuals.online, but the page with the tachometer did not
  load, and manualshive's copy is behind bot protection.
* **MT-09 Y-AMT (2024).** The 2024 MT-09 manual (10,500) and Common Tread's
  2024 first ride ("10,500-rpm redline") are both the manual-gearbox bike.
* **YZF-R9 (2025).** No manual readable from here.

Effect (each bike's own tests, sim minus test):

| Bike | Test | Before | After |
|---|---|---|---|
| MT-09 2021 | Cycle World 2021 (unverified, weight 0.5) | +0.046 s | +0.064 s |
| MT-09 SP 2021 (unchanged entry, same row) | Cycle World 2021 | +0.052 s | +0.052 s |
| XSR900 2022 | MotoStatz 2022 Dragy | -0.159 s | -0.143 s |
| Tracer 9 GT 2021 | MotoStatz Dragy | -0.106 s | -0.088 s |
| XSR900 GP 2024 | MotoStatz XSR900 platform row (weight 0.5) | -0.421 s | -0.397 s |

Traps fall 0.2-0.5 km/h. Measured on top of the small-bike rev limits (PR
274), the headline goes 0.2244 -> 0.2243 s over 286 (bias +0.0064 ->
+0.0066 s, within 0.10 s 89 -> 90); touring 0.1733 -> 0.1694 s,
600-1000 cc sport 0.1784 -> 0.1781 s. The top-speed summary is unchanged:
the triple reaches its top speed in sixth at about 10,100 rpm, below the red
zone. The synthetic power curve now ends at the red zone, so it falls off a
little sooner past the 10,000 rpm peak (MT-09 238.2 -> 237.1 km/h). The benchmark review holds the
same rows. Report `reports/acc_final_2026_12_15_cp3_rev_limits.json`.
