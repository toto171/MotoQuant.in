# Entry 150-200 cc: what the residual points at (December 2026)

Once the small-bike limiters were in (PR 278), the 150-200 cc class was the
worst of the drag classes: 0.390 s weighted mean error (bias +0.184 s, 11
runs, weight 8.3). Before adding more tests, this note checks what each
bike's residual points at. The candidates are:

- the test bike's dyno power against the catalog
- weight
- the source of the gearing
- the road-test source

It also records the one change the documents support: the XSR155's own
gearbox and red zone.

## 1. Where the class error sits

Sim minus test, first-motion unless stated otherwise, as recorded before this
change (`reports/acc_final_2026_12_15_small_limits_b2.json`):

| Bike | Test | Weight | Sim − test | Row conditions |
|---|---|---|---|---|
| MT-15 V2 | Otomotif Racelogic 17.3 (Indonesian bike, 2021) | 1.0 | +0.996 | none |
| Apache RTR 200 4V | Otomotif Racelogic 18.1 | 1.0 | −0.606 | dyno 17.55 whp, tester 57 kg |
| YZF-R15M | GridOto Racelogic 17.9 | 1.0 | +0.425 | dyno 15.67 whp |
| Pulsar NS200 (2012) | Otomotif Racelogic 17.3 | 1.0 | −0.247 | dyno 19.99 whp, tester 57 kg |
| Duke 200 | MotoStatz GPS (1 ft) | 1.0 | +0.241 | none |
| XSR155 | GridOto Racelogic 17.7 | 1.0 | +0.136 | none |
| YZF-R15 V4 | MotoStatz Dragy (1 ft) | 1.0 | +0.120 | none |
| YZF-R15 V3 | MotoStatz Dragy (1 ft) | 1.0 | +0.073 | none |
| Pulsar NS 200 (2017), RS 200, NS200 BS6 | DERIVED (0-100 km/h × 1.6) | 0.1 each | +0.92 to +1.51 | none |

- The three derived Bajaj rows add 0.047 s to the class mean.
- The MT-15 alone adds 0.12 s.

## 2. The XSR155

The XSR155 shares the R15 V3 / MT-15 155 cc VVA engine. Each candidate was
checked against a document or simulated with everything else held at the
catalog. All figures are first-motion over 402 m, run before this change:

| Lever | 0-60 km/h | 100 m | 201 m | 402 m |
|---|---|---|---|---|
| GridOto, printed | 3.9 | 7.0 @ 82.4 | 10.9 @ 100.5 | 17.7 @ 111.5 |
| catalog (limiter 10,500, 14/42) | 4.38 | 7.32 @ 81.2 | 11.30 @ 100.4 | 17.84 @ 118.6 |
| maker's gearbox | 4.38 | 7.33 @ 80.7 | 11.31 @ 100.2 | 17.85 @ 118.5 |
| + maker's red zone 11,000 (this change) | 4.34 | 7.29 @ 81.2 | 11.26 @ 100.6 | 17.77 @ 119.0 |
| maker's gearbox, 14/48 instead of 14/42 | 4.14 | 7.19 @ 81.8 | 11.16 @ 100.3 | 17.69 @ 119.4 |
| maker's gearbox, 60 kg tester | 4.20 | 7.21 @ 81.9 | 11.14 @ 101.5 | 17.61 @ 119.7 |
| maker's gearbox at the R15M's Sportisi 15.67 whp | 4.79 | 7.59 @ 78.1 | 11.70 @ 97.1 | 18.44 @ 115.0 |

What each lever shows:

- **Power.** The sim gives the XSR155 17.11 whp from its synthetic crank curve. The same engine in the R15M measured 15.67 whp on Otomotif's Sportisi Dynojet, which reads 0.82-0.87 of claim on every bike tested there. At that power the XSR155 would run 0.6 s slow. So the catalog power is not why the sim is slow; it is already generous. GridOto ran no dyno on its test bike, so no power condition is applied.
- **Weight.** The Thai owner's manual prints a curb weight of 134 kg, the catalog's figure. GridOto does not state the tester's weight, so the sim keeps its 75 kg rider. A 60 kg tester would take 0.25 s off, but it cannot be applied without a statement.
- **Gearing.** The catalog row carried a gearbox no document prints: 1.429, 1.160 and 0.963 for 3rd to 5th, with tooth counts such as "25/17.5". The Thai owner's manual B1V-F8199-E0 (July 2019) prints the R15 V3 box. Swapping it in moves the time by +0.016 s. The manual prints no primary or secondary reduction, and no document for the 14/42 sprockets was found. The R15 V3's Colombian and Malaysian manuals print 48/14. With 48/14 the XSR155 would be 0.16 s quicker, and the gain would sit in the first 100 m, where the gap is. This is the open data question.
- **Rev limit.** The maker's manual starts the red zone at 11,000 rpm, while GridOto names a 10,500 rpm limiter. A limiter 500 rpm below the maker's own red zone cannot both be right, and the maker's document outranks a remark in a road test. The entry now carries 11,000, with GridOto's figure in its note. The blind re-read confirmed the code, edition, red zone, gear ratios, curb weight and tyres.
- **Source.** The sim matches GridOto's speed at 100 m and 201 m to within 1.2 km/h, but arrives 0.32-0.40 s later. Past 201 m it gains 0.26 s and traps 7 km/h high. Time lost at matched speed is time lost in the first metres, which is either the launch or where the clock starts.

## 3. The first 100 m is not a source offset

Indonesian Racelogic tests that print speed at 100 m (catalog before this change, with
row conditions), sim minus test:

| Bike | hp (claim) | Δt at 100 m | Δv at 100 m (km/h) | Δt at 201 m |
|---|---|---|---|---|
| MT-15 (V2 row) | 18.1 | +0.68 | −3.5 | +0.89 |
| XSR155 | 19.0 | +0.32 | −1.2 | +0.40 |
| CBR150R (2022) | 17.1 | +0.24 | −2.2 | +0.31 |
| Duke 250 (2017) | 29.6 | +0.24 | −1.7 | +0.38 |
| CB150R (2021) | 16.0 | +0.15 | −0.6 | +0.19 |
| Supra GTR 150 | 15.8 | +0.13 | −0.3 | +0.13 |
| Gixxer SF 250 | 26.5 | +0.09 | +0.9 | −0.05 |
| Himalayan 411 | 24.3 | −0.01 | −1.3 | +0.03 |
| Interceptor 650 | 47.2 | −0.06 | +0.2 | −0.12 |
| Z650 | 68.3 | −0.22 | −0.5 | −0.30 |
| G310GS | 34.0 | −0.27 | +0.7 | −0.22 |

- A clock that starts after the first foot (rollout) or at a speed threshold would show on every bike from the source. It does not: the 650s and the G310GS are level or quick at 100 m.
- The bikes that lose time early are the high-revving 150s and the Duke 250. Of those 150s, only the Supra carries a power condition. The rest are on catalog power and the default 75 kg rider.
- This fits two things: riders who launch light bikes harder than heavier ones, and session spread. The same engine gives 0-60 km/h in 3.5 s (Otomotif MT-15), 3.9 s (GridOto XSR155) and 4.2 s (GridOto R15M), and 402 m in 17.3, 17.7 and 17.9 s. That is a 0.6 s spread over three tests of one engine.
- Nothing here is a per-source condition that a page states, so nothing is applied.

## 4. The other large residuals

- **MT-15 V2, +1.00 s.** An Indian catalog row (18.1 hp, 141 kg, CdA 0.80 × 0.46) is scored on Otomotif's test of the Indonesian MT-15. The Malaysian owner's manual BHM1 prints 133 kg and the same box. A 60 kg tester would take 0.23 s off, and the R15's drag 0.26 s. The rest is the launch spread above. A separate Indonesian/Malaysian MT-15 row with its own maker figures, like the CBR250RR split by year, is the data fix. It is not done here.
- **Apache RTR 200 4V, −0.61 s.** Measured power and the stated 57 kg tester take the sim from +0.48 s (catalog) to −0.61 s. Its catalog curve gives 15.5 whp against the 17.55 measured. It is quick from the first 100 m (−0.30 s at 100 m, no speeds printed).
- **R15M, +0.43 s.** On the measured 15.67 whp it is +0.43 s; on catalog power it would be +0.03 s. GridOto states no tester weight.
- **Duke 200, +0.24 s.** MotoStatz GPS run. No maker red zone was found for the Gen 2 bike (the 2013 tachometer is held).
- **Derived Bajaj rows, +0.92 to +1.51 s at weight 0.1.** The measured Pulsar NS200 2012 test (17.3 s) contradicts the derived 15.7 s rows for the same engine. The benchmark reviewer compares rows by power-to-weight, not by engine, so it keeps them.

## 5. Change and effect

- Changed: the XSR155's gearbox, in the catalog row and the Tier-1 table, and its red zone, 11,000 rpm in `sourced_rev_limits.py`.
- The intake review no longer flags the XSR155 or R15 V2 for sharing a gear set across engines, so the baseline shrinks by those two. The R15 V2 still carries the 1.429 / 1.160 / 0.963 box, which the R15 V1 service manual does not print. That is a lead.
- The full sweep moves only the XSR155: +0.136 s to +0.068 s.

| | Before | After |
|---|---|---|
| Headline (on top of the rev limits from 700 cc, PR 280) | 0.2232 s, bias +0.0084 | **0.2229 s**, bias +0.0081 |
| Entry 150-200 | 0.390 s, bias +0.184 | **0.381 s**, bias +0.176 |
| Within 0.10 s | 90 | 91 |

The pinned reference times are bit-identical.

## 6. Leads, in order

1. ~~An Indonesian/Malaysian MT-15 catalog row: the maker's power, its 133 kg curb weight and its sprockets. The Malaysian parts catalogue prints 14/52.~~ Done, section 7.
2. A document for the XSR155's and Indonesian R15's sprockets: an Indonesian parts catalogue or a Yamaha Indonesia spec sheet.
3. An engine-family check in the benchmark reviewer for derived rows, so that the Pulsar NS/RS 200 rows are held against the measured NS200 test.
4. A document for the R15 V2 gearbox.
5. A source that states the tester's weight for GridOto's XSR155 and R15M tests.

## 7. The Indonesian MT-15 (second change)

Both measured MT-15 tests are of the Indonesian bike (Otomotif's 2021 test,
17.30 s @ 114.3 km/h, and OtoRider's 2019 test, held by the outlier review),
but the catalog had only the Indian MT-15 V1 and V2. The 2021 test was scored
on the Indian V2: 141 kg, 18.1 hp and the Indian bike's measured wheel curve
(16.1 whp in the sim). That was the class's largest residual, +0.996 s.

The new row `MT-15 (Indonesia)` (2019-2024) takes every figure from Yamaha's
own documents, each read twice by a reader who had not seen the catalog:

| Figure | Value | Source |
|---|---|---|
| Power, torque | 14.2 kW (19.0 hp) @ 10,000; 14.7 Nm @ 8,500 | Yamaha Indonesia launch figures (detikOto, 18 Jan 2019; Otomotif) |
| Curb weight | 133 kg | Malaysian MTN155 owner's manual BHM-F8199-30, June 2020 |
| Gearbox | 2.833 / 1.875 / 1.364 / 1.143 / 0.957 / 0.840 | same manual |
| Tyres, wheelbase, bore x stroke | 110/70-17, 140/70-17; 1,335 mm; 58.0 x 58.7 mm | same manual |
| Red zone | 11,500 rpm ("High-r/min zone") | same manual, in `sourced_rev_limits.py` |
| Sprockets | 14/52 (93822-14800, B8D-F5452-00) | Malaysian MTN155 parts catalogue, June 2020 |
| Primary | 3.042 (73/24) | Malaysian R15 owner's manual B2S-F8199-30 (same engine) |

Effect, first motion against the printed splits of Otomotif's 2021 test:

| | 0-60 km/h | 100 m | 201 m | 402 m |
|---|---|---|---|---|
| Printed | 3.5 s | 6.7 s @ 82.7 | 10.6 s @ 99.6 | 17.3 s @ 114.3 |
| Indian MT-15 V2 row | 4.6 s | 7.38 s @ 79.2 | 11.49 s @ 96.6 | 18.30 s @ 113.7 |
| MT-15 (Indonesia) | 4.0 s | 7.07 s @ 82.0 | 11.03 s @ 100.3 | 17.60 s @ 117.7 |

The new row reaches 100 m at the printed speed but 0.37 s late, and from
there it holds pace (+0.43 s at 201 m, +0.30 s at 402 m, trap 3.4 km/h
fast). That is the same shape as the XSR155 in section 3: the rest of the
error is in the launch, not in power, weight or gearing.

Result: MT-15 +0.996 s to +0.296 s; entry 150-200 0.381 s to 0.297 s
(bias +0.176 to +0.091); headline 0.2226 to 0.2196 s over 286 runs
(bias +0.0078 to +0.0049), on top of the 689 cc red zones (PR 283). No
other class moved. The Indian V1 and V2 rows
are now unscored; the outlier hold on OtoRider's 2019 row moved with it
(`yamaha|mt-15 (indonesia)|2019 @ 19.60`).


## 8. Three launch candidates, checked held out

The MT-15 and the XSR155 both reach 100 m about 0.3-0.4 s late at the
printed speed. Three physical causes were checked, held out, against the
printed 0-60 km/h and 100 m splits of the 27 road-logger tests in
`reports/logger_splits_2026_12.json` (each row's stated conditions, first
motion; the MT-15 test on the new row). The baseline:

| Group | Tests | 0-60 km/h | 100 m | 402 m |
|---|---|---|---|---|
| up to 200 cc | 13 | +0.13 s | +0.08 s | -0.15 s |
| 200-300 cc | 8 | +0.11 s | +0.08 s | -0.05 s |
| over 300 cc | 6 | -0.11 s | -0.13 s | -0.27 s |

The high-revving 150s sit well above their group: MT-15 +0.50 / +0.37,
R15M +0.50 / +0.33, XSR155 +0.44 / +0.29, CBR150R +0.43 / +0.24 and
CB150R +0.44 / +0.15 (0-60 km/h / 100 m).

**1. Launch rpm.** The sim launches at the catalog's peak-torque rpm (8,500
on the MT-15 and the XSR155, 7,500 on the R15M) and holds it while the
clutch slips, until the clutch locks at about 30 km/h, 1.4 s in. While the
clutch slips the wheel gets the engine's torque at the held rpm, so the
peak-torque rpm is already the quickest launch the sim can make. Launching
higher or lower is slower:

| Launch rpm | up to 200 cc: 0-60 / 100 m | 200-300 cc: 0-60 / 100 m |
|---|---|---|
| peak torque (now) | +0.132 / +0.077 | +0.114 / +0.078 |
| 1.10 x peak torque | +0.137 / +0.089 | +0.120 / +0.093 |
| peak power | +0.155 / +0.116 | +0.139 / +0.122 |
| 0.85 x peak torque | +0.248 / +0.163 | +0.247 / +0.170 |

Rejected.

**2. Torque curve shape of the VVA engines.** The synthetic crank curve of
the MT-15 and the XSR155 against the measured wheel curve the catalog
carries for the R15 V3 (same engine), each as a share of its own peak:

| rpm | 5,000 | 6,000 | 7,000 | 7,500 | 8,000 | 8,500 | 9,000 | 10,000 | 11,000 |
|---|---|---|---|---|---|---|---|---|---|
| synthetic (MT-15, XSR155) | 0.74 | 0.87 | 0.95 | 0.98 | 0.99 | 1.00 | 0.97 | 0.92 | 0.80 / 0.69 |
| measured (R15 V3) | 0.84 | 0.88 | 0.98 | 1.00 | 0.99 | 0.98 | 0.95 | 0.90 | 0.63 |

The synthetic curve is low only below 7,000 rpm. The sim never runs there:
it launches at 8,500 and every shift lands between 8,100 and 9,300. Between 7,500
and 10,000 rpm the synthetic curve is level with or above the measured
one. Rejected.

**3. Clutch slip and heat.** The importer gives every bike the K5's plate
pack, so the MT-15's clutch can pass 374 Nm against 14.7 Nm of crank
torque and never limits. Over the 1.4 s slip it takes about 9 kJ into
500 J/K, about +18 K, far from the 250 °C fade. Every category profile has
over-clutching and the launch floor switched off. Nothing here binds on a
150. Rejected.

**What the trace shows instead.** When the clutch locks, the MT-15's
acceleration drops from 6.1 to 4.3 m/s². That is the engine's inertia
rejoining the bike: 0.00727 kg·m² seen through the 32.0:1 first-gear
reduction is about 76 kg on a 224 kg bike and rider. That is physics, but
the clutch basket's share (0.00155 kg·m²) is counted at crank speed,
although the basket turns at crank speed divided by the primary ratio
(3.042), so it should count about a ninth as much. Referred correctly on
every importer-built four-stroke, held out:

- Logger splits: up to 200 cc 0-60 km/h +0.13 to +0.05 s, 100 m +0.08 to
  +0.03 s; 402 m quicker by 0.08 s in every group (already quick there).
- Full weighted sweep: entry 150-200 0.297 to 0.260 s and 200-300 0.214
  to 0.205 s, but commuters 0.218 to 0.262 s (bias -0.18 to -0.26),
  adventure 0.252 to 0.275 s, headline 0.2200 to 0.2221 s, bias +0.005 to
  -0.040 s (measured on top of PR 282, before the 689 cc red zones).

Not applied: commuters move the wrong way, the headline gets worse, and it
would cover only about 0.05 s of the 0.3-0.4 s. The basket referral is a
lead for a physics-core pass, together with the gearbox shafts, which the
sim leaves out once the clutch locks.

**What fits the shape.** The sim is late to 100 m at the printed speed,
then gains to the finish and traps 3-7 km/h fast. A lighter tester than
the default 75 kg makes the launch quicker, and a road posture adds drag
later. Where Indonesian sources state the tester they have been 57-59 kg.
With 58 kg, held out, the MT-15 goes +0.50 / +0.37 / +0.30 to +0.24 /
+0.19 / -0.08 (0-60 / 100 m / 402 m) and the XSR155 +0.44 / +0.29 / +0.07
to +0.13 / +0.08 / -0.35. Neither the tester's weight nor the posture is
stated for these tests, so nothing is applied: benchmarks are simulated
only under the conditions their sources state.
