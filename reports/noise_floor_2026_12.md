# How close can each class get? The benchmark noise floor (December 2026)

The owner's goal is every drag-relevant class within 0.1 s (weighted mean
|sim ET - published ET|). On 8 December 2026, after PR #205, the headline was
0.2043 s. This note measures how much of each class's error any simulator
could remove against the rows the corpus holds, tests the catalog-wide
levers that were still open, and records what did and did not move.

Nothing here changes the physics, the catalog or the scored rows. The
reference times and `reports/accuracy/baseline.json` are untouched.

## 1. Two careful magazines, the same bike, 0.17 s apart

Motorcyclist's "Hard Numbers" table (`scripts/motorcyclist_tables.json`, 76
bikes, read twice) prints, per bike, the rear-wheel dyno peak, the scale
weight and a quarter mile corrected to sea-level standard conditions. That
is the same kind of record as Sport Rider's archive
(`scripts/sport_rider_tables.json`), and the two magazines tested many of
the same bikes.

- Three 2006 litre bikes carry the same pass in both tables: the two
  magazines shared those sessions. A fourth, the ZX-10R, differs only by
  rounding.
- 17 bikes have a separately timed pass in each table. The Motorcyclist
  time is 0.04 s slower on average, with a **mean absolute difference of
  0.17 s** (sd 0.21 s) and a trap sd of 2.6 %.
- 6 of those bikes carry the identical scale weight and dyno figure in both
  tables, so the measured bike was the same. Their times still differ by
  **0.15 s** on average (sd 0.14 s).
- The 2006 600s are the clearest case. Each was run by both magazines at
  the same weight and power. The Motorcyclist pass was slower by 0.19 to
  0.30 s, with 2 to 4 % less trap speed: CBR600RR +0.30 s, YZF-R6 +0.28 s,
  ZX-6R +0.26 s, GSX-R600 +0.21 s, Daytona 675 +0.19 s.

A row that is one pass from one session therefore carries about 0.15 s of
noise (the pair sd / sqrt 2). Against single rows, that alone gives an
expected absolute error of about 0.12 s **for a perfect simulator**.

## 2. Per-class floor

These estimates come from a separate analysis of the 236 scored rows. It
used Sport Rider's repeat tests of the same bike (38 pairs, per-run ET sd
0.147 s, and 0.090 s within the 2,000 ft era), cross-source pairs, and the
part of each residual that the trap residual explains.

| Class | Now | Floor estimate | 0.10 s reachable? |
|---|---|---|---|
| Litre hyper-sport (195 hp+) | 0.133 | 0.08-0.09 | Yes, just |
| 600-1000 sport | 0.161 | 0.10-0.12 | Borderline |
| Sport twins | 0.148 | 0.11-0.13 | No, with these rows |
| Big-bore road | 0.203 | 0.10-0.13 | Uncertain (n=9) |
| Singles, entry, mid twins, adventure, cruisers, two-strokes | 0.23-0.50 | Above 0.2 | No, with these rows |

The small classes are held up by row quality: estimates (weight 0.1),
aggregators, owner slips, and first-motion Racelogic runs. For example,
Sport Rider's own Ninja 300 ran 14.23 s in 2013 and 14.91 s in 2015.

## 3. What the residual is made of (drag classes, 136 rows, 0.148 s)

- **Top end, about 0.04 s.** This part is trap-correlated: power, mass and
  drag data. Across 218 rows the slope is -0.053 s per 1 % of trap, which
  matches the sim's own power sensitivity.
- **Source and era, about 0.02 s.** The family means are MotoStatz -0.05 s,
  Cycle World +0.04 s, Sport Rider 2,000 ft era +0.05 s and Sport Rider
  2011+ -0.07 s.
- **Launch-like scatter and noise, about 0.10 s.**

No structural launch pattern survives source dummies. Power-to-weight, sim
60 ft, mass, sourced gearing, twin, naked and model year all have
|t| <= 2.

## 4. Levers tested and dropped

Each lever was run as a full weighted sweep with the Rust core. None
changes the reference bikes; all were reverted.

| Lever | Result |
|---|---|
| Shrink the catalog's CdA spread 30 % toward 0.34 m2 | 0.2043 -> 0.2042 s (big-road and twins better, adventure and singles worse) |
| Rev limit at 1.15 x peak-power rpm for 700 cc+ non-cruisers (rule now 1.10) | 0.2045 s |
| The same at 1.20 x | 0.2060 s |
| Stretch every curve 50 % past peak power | 0.2123 s |
| Real rev limits on four big-bore road bikes (CB1100, Bandit 1250, B-King, ZRX1200R) | Each 0.02-0.08 s closer; sourcing yield is low (Wikipedia prints a limit for few models) |

Three leads were checked and closed:

- **"Light single launch".** The KTM 390 Duke Gen 3 is +0.47 s and the
  RC 390 +0.60 s, both from MotoStatz rows. MotoStatz's own page says its
  4.19 s 0-60 mph came from "an aggressive clutch launch at around 7,000
  rpm", and that a controlled launch gives the "mid-5-second range". The
  sim gives 5.28 s. The Motorcycle Consumer News Duke 390 row matches
  within 0.09 s. This is a source habit, not physics.
- **Sport Rider era split.** At equal dyno power and weight, Sport Rider's
  own table runs 3.4 % slower in ET from 2011 and drifts worse to 2016. The
  dyno figures did not change. The sim's altitude physics is consistent
  with the NHRA factors: they over-credit a traction-limited bike, and the
  sim already models that.
- **Drag area from top speed.** Sport Rider top speeds for 21 bikes, run at
  measured power and weight, scatter by +/-10 km/h around the sim with no
  category bias. The one outlier is the GSX-R600 2008-10 (CdA 0.228 m2).

## 5. What would actually lower the class errors

1. **More independent measured rows per bike.** Each row carries about
   0.15 s of noise. A bike tested by two independent sources and scored
   against their mean halves the noise variance. This is a metric change,
   and it is the owner's call. The Motorcyclist table adds a second
   session for about a dozen catalog bikes already scored against Sport
   Rider.
2. **Measured rows for the small classes.** Singles, entry, adventure and
   cruisers need instrumented tests to replace their estimate, aggregator
   and owner rows. Until then those classes cannot be judged against
   0.1 s.
3. **Per-bike top-end data for big-bore road.** Trap is -1.4 %, so
   sourced power, mass, CdA and real rev limits apply here, but only per
   bike. Any class parameter would be fitting nine rows.
4. **Cycle World's printed dyno and scale figures** as stated conditions
   for its rows. This is being done in the thread "Replace claimed weights
   with measured data".

Any hp/kg, wheelbase, twin or model-year launch term would be fitting noise.
So would any era offset that has no stated venue or weather behind it.

## 6. Result: scoring against the mean of independent tests (9 December)

The owner chose lever 1. A bike timed separately by two or more measured
sources is scored against their source-weighted mean, each test simulated
under its own conditions (`phys_weighted_sweep.tests_for`, metric
version 4). Sixteen of Motorcyclist's passes became second tests of catalog bikes
that already bind a row in the same model group; a pass that repeats a
listed row (the ZX-10R '06) is left out. Motorcyclist tested at Los
Angeles County Raceway: 2,710 ft by two racers who ran there (2,640 ft on
one list of tracks), corrected to 59 F and 29.92 inHg. The formula is not
printed, so the run is made at altitude and multiplied by the NHRA table,
as for Sport Rider and Cycle World.

| | before | after |
|---|---|---|
| headline (236 bikes) | 0.2045 s | 0.2038 s |
| 600-1000 cc sport (75) | 0.161 s | 0.159 s |
| sport twins (42) | 0.148 s | 0.144 s |
| big-bore road (9) | 0.203 s | 0.231 s |
| cruisers 700-1300 (9) | 0.309 s | 0.301 s |

Per bike, the two magazines disagree by as much as they did in section 2:
the R6 '06 is 0.08 s quick against Sport Rider and 0.37 s quick against
Motorcyclist, the FZ6 0.28 s quick and 0.16 s slow, the VMAX 1200 matches
Cycle World 1985 and is 0.49 s quick against Motorcyclist '03. The mean
removes part of that noise from the score; it does not change the sim.
