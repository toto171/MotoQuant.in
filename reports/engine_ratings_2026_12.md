# Catalog rating check: power, torque and rpm agree (December 2026)

The KTM 373 cc fix (`reports/ktm_373_ratings_2026_12.md`) found four
catalog rows whose rated rpm no KTM document prints. This pass looks for the
same kind of error across the whole catalog. It adds a CI rule,
`scripts/check_engine_ratings.py`, and fixes 15 rows from maker documents.

## 1. The rules

Each catalog row carries peak power P at rpm n_p and peak torque T at rpm
n_t. Power is torque times engine speed, so two bounds always hold:

- **Torque at the power peak.** P / omega(n_p) is the torque the engine
  makes at its power peak. It cannot exceed peak torque T.
- **Power at the torque peak.** T x omega(n_t) is the power the engine makes
  at its torque peak. It cannot exceed peak power P.
- **Order.** The power peak sits above the torque peak (n_p > n_t).

Makers round their figures, so the first two allow 1 % slack.

Two more rules use the catalog against itself:

- **Same engine, different rpm.** Two rows of one maker that share an
  engine and print the same power and torque (within 1 %) must print the
  same rpm (within 3 %). The rule uses the engine identity of the intake
  reviewer (`intake_review._same_engine`: same cylinders and stroke type,
  bore and stroke within 0.6 mm). It flags both rows, because the check
  cannot tell which one is right.
- **Overlapping rows.** Two rows with the same model name whose years
  overlap must not carry different ratings.

A fifth rule compares each row with its maker's document, where one has
been read.

## 2. Maker documents and the torque band

`scripts/maker_ratings.json` lists 30 catalog rows with the rating their
maker prints. Each entry gives the figure in the printed unit (kW, PS, bhp),
both rpm, the document's name, its URL and the quoted line. A blind second
reader re-read all 22 documents fetched for this pass and agreed on every
figure. The rule fails when a row drifts more than 1 % from its document.

The registry also sets the plausible range for the third check the brief
asks for. The ratio r = (P / omega(n_p)) / T is how much of its peak torque
an engine still makes at its power peak. The band for an engine type is the
lowest r among that type's documented rows, once a type has at least 8 of
them. No band is set by hand.

| Engine type | Documented rows | Lowest r (band) |
|---|---:|---:|
| Four-stroke single | 14 | 0.821 |
| Four-stroke twin | 9 | 0.771 |
| Four-stroke triple, four and up | 5 | none yet |

A row whose r falls below its band is flagged. A documented row is held to
its document instead, so the band cannot flag the row it came from.

## 3. The first scan

Before the fixes, the check flagged 64 catalog rows (74 findings):

| Rule | Findings |
|---|---:|
| Same engine, different rpm | 28 |
| Torque at the power peak above peak torque | 21 |
| Differs from the maker's document | 13 |
| Torque fraction below the documented band | 5 |
| Overlapping rows | 4 |
| Power at the torque peak above peak power | 3 |

No row put its power peak below its torque peak.

42 of the 64 rows score a test. Each scored bike carries the same share of
the headline (0.42 %) unless its test is a lower-tier source, so the ranking
that matters is by class. In the two weakest classes, nothing broke a hard
rule. Their errors were power read in the wrong unit and ratings no
document prints:

| Class (mean error before) | Rows flagged | What was wrong |
|---|---|---|
| Mid twins 500-700 (0.386 s) | Tuareg 660, 502C, Vulcan S (and the Ténéré 700, 0.8 % off, inside the tolerance) | Power stored in PS or CV as hp |
| Singles 300-500 (0.345 s) | SR400, Scram 411, Guerrilla 450, Vitpilen 701 | SR400 rating wrong at both peaks; the others PS as hp |

The other scored rows flagged were the 959 Panigale, RS 660, ZX-4RR, CBR
250R and 1290 Super Duke R (torque at the power peak above peak torque) and
the Apache RTR 200 4V (torque figure and rpm). The ZX-4R does not score a
test but shares the ZX-4RR's flag.

## 4. What was fixed

Every figure comes from the maker's document or the maker's figures as a
magazine printed them at launch (`scripts/maker_ratings.json` has the URL
and quote for each).

| Row | Was | Now | Document |
|---|---|---|---|
| Ducati 959 Panigale 2016 | 157 hp; 102 Nm @ 8,000 | 154.9 hp (115.5 kW) @ 10,500; 107.4 Nm @ 9,000 | Ducati MY2016 Superbike catalogue (Nov 2015) |
| TVS Apache RTR 200 4V 2016 | 16.8 Nm @ 6,000 | 18.1 Nm @ 7,000 | TVS figures for the carburetted bike, BikeWale, 21 Jan 2016 |
| Honda CBR 250R 2011 | 26 hp @ 8,000; 22.6 Nm @ 6,500 | 26 hp @ 8,500; 23.0 Nm @ 7,000 | Honda Japan release, 15 Mar 2011 (20 kW / 27 PS @ 8,500; 23 Nm @ 7,000) |
| Kawasaki Ninja ZX-4RR 2023 | 77 hp; 37.2 Nm @ 11,000 | 76.4 hp (57.0 kW) @ 14,500; 39.0 Nm @ 13,000 | Kawasaki Motors UK specification (static figure) |
| Kawasaki Ninja ZX-4R 2024 | 77 hp; 37.2 Nm @ 11,000 | 73.8 hp (55.0 kW) @ 14,500; 37.6 Nm @ 12,500 | Kawasaki ZX-4R product spec sheet (static figure) |
| Kawasaki Vulcan S 2015 | 61 hp | 60.3 hp (45.0 kW) | Kawasaki Motors Europe 2017 brochure |
| Royal Enfield Scram 411 2022 | 24.3 hp | 24.0 hp (17.88 kW) | Royal Enfield specification |
| Royal Enfield Guerrilla 450 2024 | 40.02 hp | 39.5 hp (29.44 kW) | Royal Enfield specification |
| Benelli 502C 2020 | 47.5 hp | 46.9 hp (35 kW) | Benelli press kit |
| Husqvarna Vitpilen 701 2018 | 75 hp | 73.8 hp (55 kW) | Motorrad & Reisen, maker data |
| Yamaha SR400 2014 | 20 hp @ 5,500; 33 Nm @ 4,000 | 22.9 hp (17.1 kW) @ 6,500; 27.4 Nm @ 3,000 | Yamaha Motor Italia brochure, European relaunch |
| KTM 1290 Super Duke R 2022 | 180 hp @ 9,000 | 177.0 hp (132 kW) @ 9,500 | Motorrad & Reisen, maker data |
| Aprilia RS 660 2021 | 100 hp | 98.6 hp (73.5 kW) | Aprilia 2022 specification sheet |
| Aprilia Tuareg 660 2022 | 80 hp | 79.1 hp (59 kW) | Aprilia specification sheet |
| Yamaha Ténéré 700 2019 | 73 hp | 72.4 hp (54.0 kW) | Yamaha Motor Europe 2019 factsheet |

Notes:

- The Kawasaki figures are the static ones. The sim adds ram air itself
  (`submodels/aero.py`), so the ram-air figure (58.7 kW on the ZX-4RR) would
  count it twice.
- The ZX-4R document is a Canadian Kawasaki sheet served from the
  Australian site. The figures are the same as other markets' sheets.
- The 959 document says its figures were measured on an inertial dyno.
- The Ténéré 700 factsheet is the Euro 4 version, which matches the
  2019 row. The 73 hp was within the 1 % tolerance, but the row now carries
  the kW figure.
- At 79.1 hp the Tuareg 660 falls below the 80 hp floor of the universal
  slip-on rows' top power band (`motoquant/parts/power_bands.py`) and takes
  the middle band's row instead.

The catalog was reseeded on main's database. Only these 15 rows' rating
columns, configs and dyno curves change (14 dyno curves: the Apache runs on
its library curve).

## 5. What moves

Held out on the full sweep, before recording. The three reference times
are bit-identical (10.0798 / 10.1155 / 10.0834 s).

| Bike | Class | Before | After |
|---|---|---:|---:|
| Aprilia RS 660 | sport twin | -0.029 | -0.002 |
| Aprilia Tuareg 660 | mid twin 500-700 | +0.385 | +0.408 |
| Benelli 502C | mid twin 500-700 | -0.652 | -0.619 |
| Ducati 959 Panigale | sport twin | -0.220 | -0.239 |
| Honda CBR 250R | entry 200-300 | +0.231 | +0.143 |
| Husqvarna Vitpilen 701 | single 300-500 | -0.193 | -0.166 |
| KTM 1290 Super Duke R | big road | +0.012 | -0.009 |
| Kawasaki Ninja ZX-4RR | small four | -0.073 | -0.280 |
| Kawasaki Vulcan S | mid twin 500-700 | +0.043 | +0.067 |
| Royal Enfield Guerrilla 450 | single 300-500 | +0.376 | +0.423 |
| Royal Enfield Scram 411 | single 300-500 | -0.242 | -0.189 |
| Yamaha SR400 | single 300-500 | -1.160 | -1.240 |
| Yamaha Ténéré 700 | mid twin 500-700 | +0.445 | +0.462 |

The Apache does not move: it runs on the wheel power its test measured.

| Class | Before | After |
|---|---:|---:|
| Mid twins 500-700 | 0.3860 | 0.3902 |
| Singles 300-500 | 0.3446 | 0.3481 |
| Entry 200-300 | 0.2049 | 0.1972 |
| Small fours | 0.1281 | 0.2319 |
| Sport twins | 0.1701 | 0.1699 |
| Big road 1100+ | 0.1751 | 0.1749 |
| **Headline (282 bikes)** | **0.2185** | **0.2194** |

The headline bias goes from -0.0396 to -0.0403 s. Within 0.10 s: 93 -> 92;
within 0.20 s: 154 -> 155. Top speed over 82 rows: mean error 9.5 -> 9.4 km/h.
Recorded in `reports/acc_final_2026_12_16_engine_ratings.json`.

The headline gets worse, and the change is recorded with that reason. Every
new figure is the maker's own. Two things stand out:

- **The power-unit fixes take power away.** The bikes that were already
  slow (Tuareg 660, Ténéré 700, Guerrilla 450) get slower. That points the
  rest of their error away from rated power. Section 7 lists what to check
  next.
- **The SR400 gets quicker.** Its old figures were 20 hp at 5,500 rpm and
  33 Nm at 4,000 rpm; no Yamaha document prints them. Yamaha prints 17.1 kW
  at 6,500 rpm and 27.4 Nm at 3,000 rpm, so the rated power goes up by
  2.9 hp. The test this bike scores against (16.70 s) was already quicker
  than measured bikes of its power-to-weight ratio. With the true rating it
  no longer stands out, so the benchmark reviewer drops it from the
  advisory list (`scripts/benchmark_holds.json`). That changes no score.

## 6. The ZX-4RR launches at its torque peak

The ZX-4RR moves 0.21 s, although its power changes by 0.6 hp and its
peak torque by 1.8 Nm. Nearly all of the move is the launch. With no two-step, the sim starts the run with the
engine at its peak-torque rpm (`submodels/staging.py`). Kawasaki's 13,000
rpm torque peak replaced 11,000, so the sim now drops the clutch 2,000 rpm
higher. Held out on the new rating, the 400 m from first motion:

| Launch | 400 m | 60 ft |
|---|---:|---:|
| 13,000 rpm (peak torque, as run) | 12.420 s | 2.147 s |
| 11,000 rpm (two-step at the old figure) | 12.599 s | 2.203 s |
| Old rating, as run (11,000 rpm) | 12.627 s | |

The inSella test prints 12.7 s. Launching at the torque peak suits most
engines, but on a 399 cc four that peaks at 13,000 rpm it is a launch no
road tester uses. This is a gap in the physics, not in the data, so it is
left as is and passed on as a lead.

## 7. Open flags

51 findings stay open in `tests/data/engine_ratings_baseline.json`, each
with its reason. CI fails on any new one, and on a baseline entry that no
longer fires. Ranked by what scores on them:

| Row(s) | Rule | Scored error |
|---|---|---|
| Suzuki SV650 2016 / SV650X 2018 | same engine, different rpm | +0.35 / -0.20 |
| Suzuki GSX-R1000 2007 / 2009 | same engine, different rpm | +0.31 / +0.26 |
| BMW S 1000 RR 2015 / 2019, M1000RR 2021 | same engine, different rpm | -0.21 / -0.42 / -0.57 |
| Harley-Davidson Fat Bob 114 / Street Bob 114 | same engine, different rpm | -0.39 |
| Royal Enfield Interceptor / Continental GT / Classic 650 | same engine, different rpm | -0.16 / +0.26 / +0.42 (Classic: derived row) |
| Suzuki GSX-R750 K5 / GSX-R 750 2011 | same engine, different rpm | -0.10 / +0.14 |
| Yamaha YZF-R6 (5SL) 2003 | torque at the power peak | +0.12 |
| Suzuki GSX-R 750 1985 | torque at the power peak | -0.18 |
| Ducati Streetfighter V4 / V4S | same engine, different rpm | -0.10 / -0.11 |
| Kawasaki Ninja H2 SX / Z H2 | same engine, different rpm | +0.09 |
| Ducati 848 EVO 2008 / 2011 | overlapping rows (resolved, section 10) | -0.10 / -0.08 |
| KTM Duke 390 2017 / 390 Duke 2023 | overlapping rows (resolved, section 10) | -0.05 |
| Honda CBR900RR 1998 | power at the torque peak | +0.04 |
| Kawasaki Ninja ZX-10RR 2021 | torque at the power peak | -0.03 |
| Aprilia RS 660 Factory 2025 | torque at the power peak | +0.02 |
| Honda CB150R StreetFire (Indonesia) / RS150R | same engine, different rpm | +0.01 |

The Pulsar NS 200 and RS 200 (+1.47 / +1.40 s) are derived rows with
little weight. Unscored or held rows still open include the Tuono 660
Factory, Dominar 250 and 400, Honda SP160 and
X-Blade 160, Norden 901 Expedition, Chief Bobber Dark Horse, Jawa 42,
KLR 650 2022, Kove 450 Rally and Mojo XT300.

Three two-strokes stay open with a stated reason: the RD350, RD400 Daytona
and Yezdi 250 Classic carry period claims, and no readable maker document
was found (see `reports/platform_rows_2026_12.md` on two-stroke sources).

The two overlapping-row pairs are duplicates. They are resolved in
section 10, which leaves 47 open findings.

## 8. Leads

- **Ténéré 700 and Tuareg 660 run slow** (+0.46 and +0.41 s). Rated power is
  now the maker's, so check weight as tested, gearing and rev limit against
  maker documents next.
- **Launch rpm on high-revving small fours** (section 6). The rule "launch
  at the torque peak" is a physics-core question.
- **SR400 at -1.24 s.** The rating is now Yamaha's. The test (16.70 s) is
  quick for a 22.9 hp bike; its source and conditions are the next check.
- **Same-engine pairs.** Each needs the maker's document for one year to
  settle which rpm is right.
- **Bands for fours and triples.** Five documented rows so far; three more
  documents set a band.
- **Speed Twin 900 2019.** Power at the torque peak is 2 % over peak power.
  Triumph is likely to print 80 Nm at 3,800 rpm; no document was read.
- **BMW G 310 GS 2017.** The row has 9,500 rpm; BMW Australia prints
  25 kW at 9,250 rpm for the current bike. The 2017 document was not
  reachable (BMW press links redirect).

## 9. How to run it

```bash
make engine-ratings                                   # ~2 s, runs in CI
python scripts/check_engine_ratings.py --write-baseline  # after a reviewed fix
```

A row added to `scripts/maker_ratings.json` needs the printed unit, both
rpm, the document's name and URL, and the quoted line. The tests are in
`tests/test_engine_ratings.py`.

## 10. Duplicate rows (follow-up)

The overlap rule found two pairs. Both are resolved, and their four
baseline entries are gone.

**Ducati 848.** The entry named "848 EVO", 2008-2013 (model code 848), was
the plain 848 of 2008-2010 under the EVO's name, beside the real 848 EVO
entry (2011-2013). It carried the EVO's rating: 140 hp at 10,500 rpm and
98 Nm at 9,750, where its own comment showed the torque peak had once been
8,250. The two Ducati documents:

| Row | Was | Now | Document |
|---|---|---|---|
| 848, 2008-2010 (was "848 EVO" 2008-2013) | 140 hp @ 10,500; 98 Nm @ 9,750 | 132.1 hp (98.5 kW) @ 10,000; 96 Nm @ 8,250 | 2008 Ducati Superbike range copy ("134hp (98.5kW) at 10,000 rpm", "9.8kgm (96Nm) at 8250 rpm"); Motorrad & Reisen, 2010 |
| 848 EVO, 2011-2013 | 140 hp; 97 Nm @ 9,500 | 138.1 hp (103 kW) @ 10,500; 98 Nm @ 9,750 | Total Motorcycle's 2012 specifications; Ducati's launch claim (bikesales.com.au, 21 Jul 2010); Motorrad & Reisen, 2011-2013 |

A blind second reader re-read all five pages and agreed on every figure.
The range copy prints no issuer beyond its "DUCATI SUPERBIKE" header, and
Total Motorcycle does not say its table is Ducati's; the launch claim and
Motorrad & Reisen print the same figures.

The database row is renamed in place to "848 (2008-2010)", so its id and
page stay (`scripts/patch_2026_12_16_duplicate_rows.py`, which runs before
the reseed: the reseed matches a row to the spec with the widest year
overlap and would otherwise give the old row the EVO's spec). Its keyed
data follows the name: the shared gearbox entry (the 2008 and 2012-2013
manuals print the same box), Sport Rider's scale weight and test
conditions.

Until now both entries bound the "848 EVO" group, so the 848 was scored on
the mean of Sport Rider's 7/08 test of the 848 and its 1/11 test of the
EVO. Sport Rider's 7/08 row is now the 848's own test, and each bike is
scored on its own machine. Both tests carry Sport Rider's measured wheel
power, so the rating mostly moves the curve's shape and the launch rpm.

| Bike | Before | After |
|---|---:|---:|
| Ducati 848 (2008) | -0.039 (mean with the EVO's test) | -0.166 (7/08) |
| Ducati 848 EVO (2011) | -0.080 | -0.104 (1/11) |

**KTM "390 Duke" (2023-2024).** This entry was the 373 cc Duke 390 entered
twice: the same 373 cc engine, KTM's 2018 owner's manual gearbox and Rider
Magazine's 2018 kerb weight, under another name. The 2023 bike is the last
year of "Duke 390" 2017-2023, and the 2024 bike is the 399 cc third
generation ("390 Duke Gen 3"). It carried 46 hp, which no KTM figure for
the 373 cc engine prints, and no test scored on it. It is removed with its
database row, its copy of the gearbox entry and its copy of the kerb
weight. The MWR filter row no longer names it. The chat now resolves "my
390 duke" to the Duke 390 2017-2023.

Because its gearbox entry was a copy, the median primary of documented
300-500 cc singles had counted KTM's box twice. Without it the median goes
from 2.6061 to 2.5865, and 14 singles of that size with no gearing document
get a 0.75 % shorter primary. Two of them score a test, both derived rows:
the Pulsar NS400Z (+0.474 to +0.482 s) and the Apache RTR 310 (-0.353 to
-0.343 s).

**Effect.** Held out on the full sweep, the headline goes from 0.2194 to
0.2198 s over 282 bikes, and sport twins from 0.1699 to 0.1720 s. Both
moves come from each 848 now being scored on its own test. Singles 300-500
stay at 0.348 s. The reference times are bit-identical. Recorded on main
after PR 299 (with the reason) in
`reports/acc_final_2026_12_16_duplicate_rows.json`; top speed is unchanged.

## 11. Ténéré 700 and Tuareg 660 run slow (follow-up)

Both bikes are scored on inSella's instrumented 0-400 m tests (Corrsys-Datron
DAS-1, first motion): the Tuareg 660 on the 2022 test (12.3 s) and the
Ténéré 700 on the 2022 and 2023 tests (12.5 and 12.6 s). The sim is slow on
all three: +0.41 s for the Tuareg and +0.46 s for the Ténéré, after the
rating fixes of section 4. Before blaming the source, each input was checked
against the maker's documents.

| Input | Ténéré 700 | Tuareg 660 | Verdict |
|---|---|---|---|
| Rating | 54.0 kW @ 9,000; 68 Nm @ 6,500 (Yamaha Europe 2019 factsheet) | 59 kW @ 9,250; 70 Nm @ 6,500 (Aprilia spec sheet) | Matches since section 4 |
| Weight | 205 kg kerb (Yamaha's table, webBikeWorld) | 203.7 kg (Motorcycle.com); Aprilia brochure 10/2021 "Peso ODM 204 kg" | Matches |
| Gearing | Service manual BW3-F8197-E0: primary 77/40, box 37/13 ... 27/28, final 46/15 | 2021 owner's manual: primary 80/39, box 37/13 ... 23/22, final 42/15 | Matches |
| Rev limit | Red zone 9,400 (Yamaha owner's manual BYC-F8199-30) | Derived, 9,990 (no Aprilia figure found) | Not the lever (below) |

The rev limit was tested held out. Raising it moves the 400 m time by at
most 0.08 s (Tuareg 10,500 rpm: -0.023 s, 11,000: -0.044 s; Ténéré 10,000:
-0.050 s, 10,500: -0.077 s). The inSella 2023 Ténéré page prints 196.5 kg
"in ordine di marcia" on its scale, against 205 kg declared. Its basis is
not stated, and the lighter figure would be worth about 0.04 s. Weight is
not the lever either.

**Where the time goes.** inSella prints splits beside the 400 m, so the sim
can be compared along the run:

| Bike | | 0-100 km/h | 0-400 m | 0-1000 m |
|---|---|---:|---:|---:|
| Tuareg 660 | sim | 4.35 s | 12.71 s | 24.49 s |
| | inSella 2022 | 3.8 s | 12.3 s | 24.1 s |
| Ténéré 700 | sim | 4.56 s | 13.01 s | 25.14 s |
| | inSella 2022/2023 (mean) | 4.05 s | 12.55 s | 24.7 s |

The sim is about 0.5 s behind by 100 km/h and then holds the gap to
1,000 m. The time is lost at the launch, before 100 km/h. This is the
opposite of the logger-splits finding (`reports/logger_splits_2026_12.md`):
there the sim matches road-logger tests to 100 m and gains time after it.
So that finding does not explain these two bikes.

The launch trace shows why. Both bikes run on the adventure grip default
(`importer.py`: mu_peak 1.15, "knobby/trail rubber"). With that grip they
are traction-limited from standstill to about 45 km/h, at 0.83-0.85 g,
with the front wheel still loaded (about 390-490 N). After the clutch locks, the
traction-limited acceleration falls to about 0.62-0.65 g. inSella's
0-100 km/h times need an average of 0.70-0.75 g.

Held out, a grip of 1.30 takes 0.31 s off the Ténéré's 400 m and 0.24 s off
the Tuareg's (0-100 km/h 4.17 and 4.04 s). This is not a class-wide fix.
The same change across the 22 scored adventure bikes on 1.15 hardly moves
the slow singles (Himalayan 450 +0.47 s: -0.03 s; 390 Adventure +0.40 s:
-0.04 s). It pushes bikes that are already quick further out: F850GS
-0.45 s by -0.20 s, DesertX -0.23 s by -0.24 s, X-ADV -0.46 s by -0.18 s.
No maker document gives a tyre's grip, so nothing was changed. The open
question is a physics one: what grip the dual-purpose tyres these two ship
on actually give on tarmac, and whether the ~0.15 s left after that is
clutch lock-up (the drop in acceleration at lock is the engine-inertia
lead in `reports/entry_150_200_diagnosis_2026_12.md`, section 8).

**Lead.** The Moto Guzzi V85 TT is 1.01 s quick on its inSella test
(13.90 s), the largest adventure error. It was not part of this pass.

Follow-up: `reports/launch_limits_2026_12.md` labels the binding limit for
every scored adventure bike. The quick F850GS, X-ADV and DesertX are
grip-bound on the same default, so grip by tyre type was not supported.
