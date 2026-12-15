# Cycle World citations nobody can find, and figures copied between bikes (December 2026)

Thread "Fix top-end error on big bikes", 15 December 2026. Follows the
Cycle World print pass (`reports/cycle_world_tests_2026_12.md`), which found
34 of 49 "Cycle World" benchmark rows in the printed magazine and listed 11
that it could not find (`scripts/cycle_world_tests.json`, `not_found`).

## 1. Tracing the 11 rows

Where each row was looked for:

- Cycle World's print archive: done in the print pass.
- cycleworld.com:
  - Story pages (`/story/...`) return only the headline and site chrome to a fetch.
  - Some older pages load in full.
- Cycle World's Ten Best features for 2018, 2020 and 2021.
- Wikipedia's list of the fastest production motorcycles by acceleration.
- Searches for each bike's figure.
- web.archive.org and archive.ph are blocked from this workspace.

| Row | Figure | Result |
|---|---|---|
| Ninja H2 SX 2018 | 10.04 s @ 232 km/h | **Found.** The web article covers the 2018 Kawasaki Ninja H2 SX SE as Best Open-Class Streetbike (Justin Dawes, 13 Dec 2018). |
| Z H2 2020 | 9.95 s @ 240 | Not found |
| CBR1000RR-R 2020 | 9.95 s @ 240 | Not found |
| Ninja ZX-10R 2021 | 10.00 s @ 241 | Not found |
| Panigale V4 2018 | 10.00 s @ 240 | Not found |
| Panigale V4R 2019 | 10.05 s @ 238 | Not found |
| Streetfighter V4 2020 | 10.10 s @ 235 | Not found |
| MT-09 2021 | 10.95 s @ 204 | Not found |
| 1290 Super Duke R 2022 | 10.15 s @ 230 | Not found |
| Brutale 1000 RR 2019 | 10.15 s @ 240 | Not found |
| F3 RR 2024 | 10.5 s (F3 800) | Already labelled a platform substitution (weight 0.5). Left as is. |

The untraced rows share three signs of one import:

- Round km/h traps.
- The years in their labels.
- One figure, 9.95 s @ 240 km/h, appears three times. The Z H2 and the
  CBR1000RR-R carry it. So did the 2017 GSX-R1000 row before print showed
  Cycle World's test was 10.44 s @ 144.13 mph.

That is a template, not three tests.

### H2 SX 2018

The article was read three times, and the reads agree. The second read was
blind, given only the URL and the bike. The third read checked the timing
method. The article gives:

- 10.04 s, "crossing the line at an absurd 144 mph" (231.7 km/h).
- 0-60 mph in 2.98 s.
- A 594 lb wet weight (269.4 kg).
- 166 hp and an 89 lb-ft torque plateau, recorded on the CW dyno.

Kawasaki claims about 197 hp at the crank, so the 166 hp is rear-wheel power.

The article does not say how or where the run was timed. The label keeps
"timing-strip" from the original row, because the print pass keeps each
row's timing basis (`tests/test_benchmark_conditions.py` checks this).

The test bike's weight and power are now the row's conditions, like the 20
printed tests. The weight is taken as a full tank, as Cycle World's 2021-22
"Measured Wet Weight" is.

At those conditions the simulation is 0.12 s slow, with its trap 7.5 km/h low.
Before, at the catalog's weight and power, it was 0.06 s quick with the trap
matched. The 2024 H2 SX SE+, which binds the same row, goes from 0.21 s to
0.33 s slow.

Cycle World's ZX-14R test (3/12, 191.7 hp, 264 kg) shows the same miss:
+0.42 s, trap 7.3 km/h low (Sport Rider's 6/12 test of the same bike, at
its own dyno power and scale weight: +0.23 s, trap 3.2 km/h low). The two tests agree with each other. Scaling
the ZX-14R's 152.8 mph by power to weight to the 1/3 gives 145.6 mph for the
H2 SX; Cycle World printed 144. So it is the simulation, at Cycle World's
measured power, that traps low on big fours. That is the next item in this
lane.

## 2. The rule: an unverified citation is not a measured row

- `sweep_lib.source_quality` scores a label containing "unverified" 0.5
  (`unverified`). This check comes after derived and estimate and before the
  outlet tiers, so a "timing-strip" or "Cycle World" token no longer lifts
  the label to 1.0 or 0.7.
- Timing conventions still come from the label, so the timing basis does not
  change.
- `unverified` is in `benchmark_review.HOLDABLE_LABELS`. Such a row is held
  when it contradicts the measured tests, and it is not part of the reference
  fit, whose minimum weight is 0.7.
- The nine untraced Cycle World rows end in "; unverified: not in Cycle
  World's print archive and no readable web copy". Their figures are
  unchanged.
- `cycle_world_tests.json` keeps each row's old label as `source_before`.
- A guard test checks that every `not_found` row is unverified or a platform
  substitution and keeps its timing basis.

## 3. Reviewer signal: one figure for different bikes in one source

`benchmark_review.duplicate_rows` looks at BENCHMARKS and SECOND_TESTS. It
finds two rows that:

- belong to different bikes (manufacturer and model);
- come from the same publisher (the label's leading words);
- carry the same time;
- carry the same speed, within 0.05 km/h.

Platform substitutions, derived rows and estimates are skipped. A flagged
row is held if its label is holdable, and advisory if it is measured.

| Pair | Figure | Outcome |
|---|---|---|
| "Cycle World 2020" Z H2 and CBR1000RR-R | 9.95 s @ 240 | Held: 4 bindings (Z H2 2020, Z H2 SE 2024, CBR1000RR-R SP 2020 and 2024) |
| MotoStatz Ninja ZX-6R 2019 and ZX-6R 2024 | 10.74 s @ 216 | Both rows cite the same page, which names no model year; its photos were uploaded in June 2021. The 2024 row is now a platform substitution (0.5), and the 2019 row keeps the test. |
| MotoStatz R15 V3 2020 and R15 V4 2021 | 17.62 s @ 118 | Advisory. See below. |
| Sport Rider GSX-R1000 2001 and YZF-R1 2002 | 10.1 s @ 228 | A real coincidence in print: 141.7 and 141.75 mph. The R1 trap now carries the printed precision (228.1). |

The R15 pair is one undated MotoStatz page, "Yamaha R15 Top Speed &
Acceleration":

- 17.62 s @ 74 mph.
- It names no generation.
- It calls the 155 cc VVA engine "new" and quotes a claimed 18 hp at
  10,000 rpm and 10.4 lb-ft at 8,500 rpm.
- It gives a measured 16 hp at the rear wheel.

The claim fits the V4 on power and torque, but the V3 on the torque rpm. So
the generation stays open. Both rows stay measured and are marked advisory.

## 4. Accuracy

| | Weighted mean \|error\| | Runs | Bias |
|---|---|---|---|
| main after PR 221 | 0.2172 s | 259 | −0.0031 s |
| this change | 0.2212 s | 255 | −0.0022 s |

This was recorded as an allowed regression from more truthful data. The
change splits into three parts:

- Holding the four bindings of the template: +0.0010 s.
- Downweighting the untraced rows: +0.0022 s. They sat close to the
  simulation (Brutale −0.007, Streetfighter V4 −0.031, ZX-10R −0.072 s).
- Scoring the H2 SX at its measured test bike: +0.0008 s.

Changes by class:

| Class | Before | After |
|---|---|---|
| 195 hp and up | 0.200 s over 28 | 0.219 s over 24; measured share 0.95 → 0.77 |
| Touring (H2 SX SE+) | 0.237 s | 0.270 s |
| 600-1000 sport (MT-09 rows, ZX-6R 2024) | 0.163 s | 0.166 s |
| Big-bore road (1290 Super Duke R) | 0.194 s | 0.197 s |

Scored on the generic day instead, the change is 0.241 → 0.245 s.

The site's "10 closest matches" table now leaves out unverified citations, as
it leaves out derived rows (`scripts/audit_headline_stats.py`). The Brutale
1000 RR row drops out, the RSV Mille comes in, and the mean is ±0.013 → ±0.014 s.

## 5. Leads

1. The big-four trap deficit at Cycle World's measured power. The H2 SX
   (−7.5 km/h) and ZX-14R (−7.3 km/h) traps are low with weight and dyno power
   both measured. The next step is to separate dyno basis, curve shape above
   peak, drivetrain loss and CdA.
2. A third, dated test of the R15 V3 or V4 would decide which bike the
   MotoStatz figure belongs to.
3. Cycle World story pages might load from another network or a cached copy.
   Any of the nine rows found in a readable copy gets two blind reads and its
   conditions, and loses the "unverified" label.
