# Sourced gearing, December 2026

**Goal.** Replace inferred gearing with figures read from manufacturer
documents for every catalog bike, one brand batch at a time, and record what
each batch does to accuracy. The owner's decision (2026-12-01): apply the real
gearing as it arrives and accept a temporary accuracy dip; retune the class
knobs once all sourced gearing is in, so the remaining errors point at the
physics rather than at compensating knobs.

## How it works

- `motoquant/scraper/sourced_gearing.py` holds one entry per gearbox and
  final-drive combination: primary reduction, every gear ratio, final-drive
  teeth (or the shaft final ratio), the document it was read from and an
  evidence level. Bikes are matched on the exact catalog key
  `(manufacturer, model_name, year_from)`.
- `importer._build_drivetrain_from_spec` lets a sourced entry override the
  spec's own cassette, the spec primary and the Tier-1/Tier-2 lookups.
- `tests/test_sourced_gearing.py` checks that every entry binds to a real
  catalog bike, is physically sane, cites its document, matches the
  catalog's gear count, and reaches the simulator through the production path.

**Acceptable sources:** owner's and service manuals, manufacturer spec sheets,
press releases and parts catalogues. Aggregator sites only as a second
source. Where a document prints only the final ratio, the entry uses the
smallest sprocket pair that reproduces it and says so.

## Why the catalog's own cassettes are not trusted

Every catalog spec carries a `gear_ratios` list, but for most bikes it is a
family placeholder. Royal Enfield's own manual gives the Classic 350 a 2.313
primary and 2.615 / 1.706 / 1.300 / 1.040 / 0.875 gears; the catalog had 1.92
and 2.917 / 1.938 / 1.474 / 1.167 / 0.955. Applying batch 1 clears 41 of the
181 bikes the gearing plausibility gate flagged and flags none
(`tests/data/gearing_plausibility_baseline.json`: 181 → 140).

## Batch 1: the 53 bikes researched in November

The 32 entries from `reports/gearing_research_2026_11_10.json` (KTM 125-390,
Honda 250-500, Royal Enfield 350/411/450, TVS Apache and Raider, Hero Splendor
and Xtreme 160R, Yamaha R3/R25/MT-03/MT-25/FZ25, Suzuki Gixxer 150/250,
Kawasaki Z400 and Ninja 300, Triumph 400s, Bajaj Pulsar 150).

Weighted mean |ET error|, 263 matched runs (`make accuracy`):

| | Before | After |
|---|---|---|
| Overall | 0.2362 s | 0.2425 s |
| entry-150-200 | 0.6502 | 0.6704 |
| entry-200-300 | 0.3118 | 0.5227 |
| mid-twin-300-500 | 0.2595 | 0.2037 |
| single-300-500 | 0.6195 | 0.5823 |
| every other class | unchanged | unchanged |

The dip is the expected one (`reports/gearing_experiment_2026_11_10.md`): the
200–300 cc class knobs were fitted while those bikes carried gearing far too
tall (CBR300R primary 1.9 against Honda's 2.807), so they hold the bikes back;
with the real gearing the class turns from 0.25 s slow to 0.22 s quick on
average. The mid twins and 300–500 cc singles get better without a retune.

Per bike, simulated minus measured (instrumented rows have weight 1.0):

| Bike | Weight | Before | After |
|---|---|---|---|
| Honda CB500F | 1.0 | +0.43 | +0.14 |
| Kawasaki Z400 | 1.0 | +0.15 | +0.04 |
| Kawasaki Ninja 300 | 1.0 | −0.05 | −0.01 |
| KTM 390 Duke Gen 3 | 1.0 | +0.36 | +0.16 |
| TVS Apache RTR 200 4V | 1.0 | +0.64 | +0.60 |
| KTM Duke 390 (2017) | 1.0 | −0.39 | −0.37 |
| KTM RC 390 | 1.0 | +0.24 | +0.26 |
| KTM Duke 250 | 1.0 | −0.16 | −0.21 |
| KTM Duke 200 | 1.0 | −0.08 | −0.27 |
| Yamaha YZF-R3 | 1.0 | +0.20 | −0.36 |
| Yamaha MT-25 | 1.0 | +0.16 | −0.69 |
| Yamaha YZF-R25 (Indonesia) | 1.0 | +0.38 | −0.69 |
| Honda CBR300R | 1.0 | +0.11 | −0.73 |

The three 250–300 cc twins and the CBR300R that swing to about 0.7 s quick
are the clearest physics lead for the retune: correct gearing, and the model
still launches small bikes harder than the strip shows.

Data problem spotted on the way, not changed here: the Royal Enfield Classic
350 family is bound to a 22.5 s derived benchmark (weight 0.1) that no 350 cc
bike runs; the sim gives about 18 s.

## Later batches

Added below as each brand batch lands.

### Batch 2: 29 larger bikes (1 December 2026)

Research covered every catalog bike without sourced gearing in 19 brand
groups; it found documents for 42 gearboxes. Each entry was then re-read on
its cited page by a second, independent checker before it could land. The
web-fetch limit (about 100 page reads an hour, shared) stopped part of that
checking, so batch 2 applies the 25 entries (29 bikes) whose figures the
checker found printed on the page, and the rest wait for a second round.

Applied: Ducati Multistrada V4, Monster 1200, Scrambler 1100, 999, 1199
Panigale; MV Agusta Brutale 1000 RR and RR Assen; Honda NT1100, CL250,
CRF1100L Africa Twin and Adventure Sports, Rebel 1100, CBR1000RR-R Fireblade
SP (2020 and 2024); Kawasaki Ninja ZX-14R, Z900, Z900RS, Z H2; Yamaha VMAX
1700 (shaft: the printed 3.082 secondary), MT-10, FZ1 Fazer, FZ6 Fazer,
MT-07, YZF-R7; Suzuki GSX1400; KTM 890 Duke R; Husqvarna 701 Supermoto.
Sources: Honda and Yamaha Japan press releases, Kawasaki Australia spec
sheets, Suzuki's digital library, Ducati, KTM, Husqvarna and Yamaha owner's
manuals, MV Agusta spec sheets.

Weighted ET error 0.2425 → 0.2410 s (bias −0.040 → −0.037 s). The gearing
plausibility gate clears 5 more bikes (140 → 135 flagged).

| Bike | Weight | Before (s) | After (s) |
|---|---|---|---|
| Ducati Multistrada V4 | 1.0 | −0.52 | −0.29 |
| Ducati 1199 Panigale | 1.0 | −0.21 | −0.09 |
| KTM 890 Duke R | 1.0 | −0.15 | −0.07 |
| Yamaha MT-07 | 1.0 | +0.09 | +0.04 |
| Honda Rebel 1100 | 1.0 | +0.08 | +0.18 |
| Honda CBR1000RR-R Fireblade SP (2020) | 0.7 | −0.11 | −0.25 |
| Kawasaki Z H2 | 0.7 | +0.26 | +0.34 |
| Honda Africa Twin / Adventure Sports | 0.3 | −1.03 / −1.06 | −0.94 / −0.99 |
| Husqvarna 701 Supermoto | 0.5 | −0.98 | −1.08 |

The adventure class moves from 0.550 to 0.504 s (Multistrada V4 and Africa
Twin on their real gearing) but still runs about 0.44 s quick: a launch or
mass issue for the retune, not gearing. The Rebel 1100 moves the 700–1300 cc
cruiser class from 0.268 to 0.282 s, recorded under the owner's
apply-now decision.

Still waiting for a second check (fetch limit): Streetfighter V4/V4S,
Panigale V4, 1098, ZZR1400, ZX-12R, Z900 (2025), Ninja 1100SX, Ninja H2R,
Versys 650, ZX-6R (2024), MT-01, FJR1300, YZF-R1 (2009, 2015), MT-09 family,
XSR700, CBR650R family, GSF1250 Bandit, MV Superveloce/F4. Not applied: KTM
1190 RC8 R (only a 2014 manual, the catalog bike is 2009–2013) and the
FJR1300 (the catalog lists 6 gears; the 2013 model is a 5-speed).

### Batch 3: 25 more bikes (1 December 2026)

A second checking round, run once the fetch limit had reset, confirmed 18 of
the 19 entries batch 2 left waiting. Applied: Ducati Streetfighter V4 and
V4 S, Panigale V4, 1098; MV Agusta Superveloce 1000 Serie Oro and F4 RC;
Kawasaki ZZR1400, Ninja ZX-12R, Z900 (2025), Ninja 1100SX, Ninja H2R,
Versys 650, ZX-6R (2024); Yamaha MT-01, YZF-R1 (2009 and 2015), YZF-R1M,
XSR700, MT-09, MT-09 SP, XSR900; Honda CBR650R, CB650R, CBR650R E-Clutch;
Suzuki GSF1250 Bandit.

Held back: the FJR1300 (its 2013 document is a 5-speed, the catalog lists 6
gears; the catalog row needs splitting first) and the F4 1000 R (its gear
ratios sit on a manual page the checker did not open).

Weighted ET error 0.2410 → 0.2409 s (bias −0.037 → −0.038 s). The
plausibility gate clears 2 more bikes (135 → 133 flagged).

| Bike | Weight | Before (s) | After (s) |
|---|---|---|---|
| Kawasaki Ninja H2R | 1.0 | +0.01 | −0.30 |
| Yamaha MT-09 / MT-09 SP | 1.0 | +0.20 | +0.08 |
| Ducati Streetfighter V4 | 0.7 | −0.17 | +0.10 |
| Ducati Streetfighter V4 S | 0.5 | −0.15 | +0.08 |
| Ducati Panigale V4 | 0.7 | −0.28 | −0.18 |
| Yamaha YZF-R1M (2015) | 0.7 | −0.07 | −0.13 |
| Suzuki GSF1250 Bandit | 1.0 | +0.68 | +0.71 |

The H2R swinging to 0.3 s quick on its real gearing, and the Bandit 1250
still running 0.7 s slow, are leads for the 195 hp+ and big-road retune.

Mass-monotonicity gate: on their real gearing the Ninja H2R (8.7 ms) and the
Streetfighter V4 (0.1 ms) run slower 10 kg lighter, the same wheelie-limited
artefact the gate already accepts for the Panigale V4R and HP4 Race in the
litre_sport_195p class. They are listed in the gate tests as accepted under
the owner's apply-now decision, and belong to that class's retune.

### Batch 4: 18 more bikes (1 December 2026)

A third research round found documents for 20 more gearboxes; an
independent re-read confirmed 19 and corrected one. Applied: Kawasaki
Ninja H2 (2015) and Ninja 1000SX (2020); Aprilia RS 660; Ducati 848 EVO
(2008 and 2011 rows) and DesertX; BMW K1300S (shaft, angle drive × bevel
= 2.946); Harley-Davidson Fat Bob 114; MV Agusta F4 1000 R (2010), F3 800
and F3 RR; Indian Scout (2015) and Scout Bobber (2025); Buell 1125R;
Benelli TNT 600i; Royal Enfield Continental GT 650, Interceptor 650 and
Shotgun 650.

The four belt-drive bikes (Fat Bob, Scout, Scout Bobber, 1125R) carry
`"drive": "belt"` with their pulley teeth. `tests/test_sourced_gearing.py`
now has a belt branch in the sanity bounds and checks that the drive type
the physics runs (shaft, belt or chain) matches the document for every entry.

Held back, waiting for a better-matched document:

- Suzuki GSX-R 750 (1985), Honda CBR 600RR (2007 and 2013 rows) and Honda
  CB1100: the only documents found are Japanese-market spec sheets. The
  catalog figures are export bikes (the 1985 GSX-R 750 at 108 hp against
  the Japanese 77 PS), and export final drives often differ, so these wait
  for a US or European manual.
- Ducati Diavel V4 (2023): the only full gearing is the MY27 page. A Diavel
  V4 RS sheet prints a different 3rd gear and a 15-tooth front sprocket, so
  a 2023 document is needed before applying. On the MY27 figures the sim
  moved from 0.13 s to 0.34 s slow.

Weighted ET error 0.2411 → 0.2393 s (within 0.10 s: 78 → 80). The
plausibility gate clears one more bike (133 → 132 flagged).

| Bike | Weight | Before (s) | After (s) |
|---|---|---|---|
| Ducati DesertX | 1.0 | −0.43 | −0.28 |
| Ducati 848 EVO (2011) | 1.0 | −0.26 | −0.15 |
| Ducati 848 EVO (2008) | 1.0 | −0.11 | −0.03 |
| Kawasaki Ninja H2 | 1.0 | +0.43 | +0.32 |
| MV Agusta F4 1000 R | 1.0 | −0.20 | −0.14 |
| Indian Scout (2015) | 0.7 | +0.05 | −0.11 |
| Indian Scout Bobber (2025) | 0.5 | −0.99 | −1.18 |
| Benelli TNT 600i | 0.5 | −0.18 | −0.33 |

The cruiser-700-1300 class rises 0.282 → 0.301 s, recorded as an allowed
regression: the Scout Bobber was already a second quick on its old gearing,
so the gap is in its engine or mass data rather than its gearing. It joins
the retune leads with the Ninja H2 (0.3 s slow) and the TNT 600i.

Data lead: the importer's shaft table (`_SHAFT_BELT_FINAL_DRIVE`, token
`k1300`) gives the K1300 family the bare 2.82 bevel. The K1300S manual
prints an angle drive (1.045) ahead of it, so the true final reduction is
2.946. The K1300S now runs the document; other K1300 rows keep the table
value until a document for each is read.

### Batch 5: 19 more bikes (1 December 2026)

Research round 4 found documents for 24 gearboxes; the independent re-read
confirmed 19, corrected 2 and left 3 waiting. Applied: Hero Xpulse 200 and
XPulse 200T; Kawasaki Ninja ZX-10R (2006 and 2008 rows); Honda CBR929RR,
VTR1000 SP2, CBR1000RR Fireblade (2004), CBR1000RR (2008), CBR1000RR
Fireblade SP (2017); Ducati Monster 937, Panigale V2, Streetfighter V4 SP;
BMW S 1000 RR (2015 and 2019 rows), M 1000 RR, R 1200 GS (2013); Triumph
Trident 660; Yamaha YZF-R6 (5SL, 2003) and YZF-R6 (2006).

**Japanese-market documents.** Six findings came from Honda or Yamaha Japan
spec sheets only, so the re-read also searched for an export document. It
mattered: the American Honda 2004 CBR1000RR sheet prints a 16/41 final
drive against the Japanese 2.500, and the export 2008-2012 CBR1000RR owner's
manual prints a different 2nd-6th gear set (2.285 / 1.777 / 1.500 / 1.333 /
1.214 / 1.137) and a 2.625 final against the Japanese EBL-SC59's
1.631 / 1.333 / 1.137 / 1.033 / 0.967 and 2.562. Both rows use the export
figures. The 2017 Fireblade SP's export documents match its Japanese
release. The Tracer 9 GT, VFR800F and NS400R found no export document and
wait. Earlier batches took about 18 entries from Japanese sheets alone;
they are being checked against export documents next.

Also held: the CBR954RR (its manual page did not show 5th gear), the
690 Duke R (5th, 6th and the sprockets are on pages not yet read) and the
2007-2012 Street Triple (its handbook prints 1st as "2.615:1 (16/37)",
which contradicts itself).

Weighted ET error 0.2393 → 0.2424 s (bias −0.046 s), recorded as an allowed
regression under the owner's apply-now decision. The plausibility gate
clears two more bikes (132 → 130 flagged).

| Bike | Weight | Before (s) | After (s) |
|---|---|---|---|
| Honda VTR1000 SP2 (RC51) | 1.0 | +0.24 | +0.42 |
| Yamaha YZF-R6 (5SL, 2003) | 1.0 | +0.15 | +0.30 |
| Ducati Streetfighter V4 SP | 0.5 | −0.28 | −0.11 |
| Honda CBR1000RR (2008) | 0.7 | −0.21 | −0.33 |
| Honda CBR 1000RR Fireblade (2004) | 0.7 | −0.03 | −0.13 |
| Honda CBR 1000RR Fireblade SP (2017) | 0.7 | −0.11 | −0.19 |
| Ducati Panigale V2 | 1.0 | +0.18 | −0.13 |
| BMW M 1000 RR | 0.7 | +0.01 | +0.06 |
| Yamaha YZF-R6 (2006) | 1.0 | −0.08 | −0.03 |
| Hero Xpulse 200 | 0.1 | −3.38 | −3.91 |

Retune and data leads: the Hero Xpulse 200 and 200T run 3.9 and 4.2 s
quick against derived benchmarks of weight 0.1, which points at the
benchmark or the engine data, not gearing. The VTR1000 SP2 and the 5SL
R6 run 0.3-0.4 s slow on their documented gearing, and the three Honda
CBR1000RR rows run 0.13-0.33 s quick.

### Batch 6: export-market audit and 7 held bikes (1 December 2026)

Earlier batches took 18 entries from Japanese-market spec sheets alone.
Batch 5 showed that a Japanese sheet can differ from the export bike, so
each of those entries was checked against an export (US, EU or AU)
manufacturer document, and the 11 held bikes were searched again.

**Audit result.** Nine entries match export documents figure for figure,
and their entries now cite both (evidence `two_sources`): YZF-R1 (2009),
VMAX 1700, GSX1400, CBR1000RR-R SP (2024), MT-10, the CBR650R family,
XSR700, the Africa Twin family and NT1100. The MT-07, MT-09 family and
YZF-R7 export manuals confirm the gear sets but were not read through to
the primary and final drive. One entry differs: American Honda's 2021
CBR1000RR-R Fireblade SP sheet prints a 16/43 final drive, while the
Japanese and European 2020-21 bikes ran 16/40. The benchmark is a Cycle
World test, so the row now uses 16/43. No export document could be read
yet for the Bandit 1250, the 2015 R1, CL250, Z400 or the Gixxer 250
family; they keep their Japanese figures until one is.

**Held bikes now applied.** Each figure was re-read on its cited page by an
independent checker:

- CBR600RR (2013-2020): the 2015 American Honda owner's manual prints
  16/42 (2.625). The Japanese sheet prints 2.500 and the general-export
  manual 2.562; primary and gearbox are the same in all three. The US
  figure is used because the benchmark is a US test.
- CB1100 (2013): the 2013 American Honda manual prints 18/39, the same as
  the Japanese sheet (the EU press pack's 5th-gear pair 30/29 is a
  misprint).
- VFR800F (2014): US owner's manual, same as the Japanese RC79 sheet.
- NS400R (1985): Honda Italia's NS400R page (72 CV export bike), same as
  the Japanese figures.
- CBR954RR (2002): export service manual (final 43/16 against the Japanese
  41/16) plus the Fact Book for 5th gear.
- Diavel V4 (2023): Ducati's MY23 press spec sheet, the same figures as
  the MY27 page.
- 690 Duke R (2012): the 2015 KTM owner's manual covering the Duke and
  Duke R.

Still held: the 2007-2012 CBR600RR (no 2007-2012 export final drive yet),
the Tracer 9 GT (gears confirmed, primary and final not), the 1985
GSX-R750 and the 2007-2012 Street Triple.

Weighted ET error 0.2422 → 0.2426 s (bias −0.048 s). Cruiser 700-1300
moves 0.304 → 0.336 s because the Diavel V4 now runs Ducati's printed
gearing; it is recorded as an allowed regression under the owner's
apply-now decision. The plausibility gate clears one more bike
(130 → 129 flagged).

| Bike | Weight | Before (s) | After (s) |
|---|---|---|---|
| Ducati Diavel V4 (2023) | 1.0 | +0.12 | +0.34 |
| Honda CB1100 (2013) | 1.0 | +0.56 | +0.38 |
| Honda NS400R (1985) | 0.7 | +0.45 | +0.36 |
| Honda CBR954RR (2002) | 1.0 | −0.15 | −0.21 |
| Honda CBR600RR (2013) | 1.0 | −0.08 | −0.14 |
| Honda CBR1000RR-R SP (2020) | 0.7 | −0.25 | −0.20 |
| Honda VFR800F (2014) | 1.0 | +0.40 | +0.43 |
| KTM 690 Duke R (2012) | 0.5 | −0.66 | −0.66 |

Retune leads: the Diavel V4 runs 0.34 s slow on its documented gearing,
the VFR800F 0.43 s slow and the CB1100 0.38 s slow, so the big-bore and
cruiser classes look short of launch or power at the top of the range.

### Batch 7: 18 more bikes (1 December 2026)

Two research rounds covered the chunks that earlier rounds could not reach
before the fetch limit. Each finding was re-read on its cited page by an
independent checker; findings that came only from a Japanese-market sheet
were also searched against export documents.

Applied from export (US, EU or AU) documents: Kawasaki Z1000 (2014),
Ninja ZX-10R (2021), ZRX1200R, Ninja 400, Ninja 650 (2020), Z650 (2017)
and Z650RS, Versys 1000 (2019), Ninja ZX-4RR, W800 (2019); Yamaha VMAX 1200,
YZF-R1 (2004), SR400 (2014); Honda NC750X (2021, manual gearbox); BMW
R 1300 GS. Most Kawasaki figures come from Kawasaki Australia spec pages of
a later model year in the same generation.

Applied with the final drive confirmed on an export document and the gear
set from the Japanese sheet: Suzuki Hayabusa (2008; Suzuki's 2008 export
catalogue prints primary 83/52 and final 43/18), Honda CB1000R (2021) and
CB750 Hornet (American Honda prints 15/44 and 16/45).

Held: Suzuki TL1000R, RG500 Gamma and Honda RC30 (Japanese sheets only, no
export document found yet), and the BMW R 1250 GS, whose press-kit PDF now
redirects to a page without the specification table.

Weighted ET error 0.2437 → 0.2436 s (bias −0.048 s). No class crossed the
regression gate; 600-1000 sport rose 0.0017 s and the two small-cc I4 runs
0.0029 s, while singles fell 0.005 s and adventure 0.003 s.

| Bike | Weight | Before (s) | After (s) |
|---|---|---|---|
| Kawasaki W800 (2019) | 0.5 | +0.78 | +0.63 |
| Kawasaki Z1000 (2014) | 1.0 | +0.30 | +0.39 |
| Kawasaki Versys 1000 (2019) | 0.3 | −1.63 | −1.54 |
| Kawasaki Ninja ZX-10R (2021) | 0.7 | −0.22 | −0.18 |
| Yamaha SR400 (2014) | 0.5 | −0.13 | −0.06 |
| Yamaha YZF-R1 (2004) | 0.7 | −0.19 | −0.20 |
| Kawasaki Z650 (2017) | 0.5 | −0.004 | +0.017 |

Retune and data leads: the Versys 1000 runs 1.5 s quick against a 0.3-weight
benchmark, which points at the benchmark or the engine data; the W800 runs
0.6 s slow and the Z1000 0.4 s slow on their documented gearing.

### Batch 8: 20 more bikes (1 December 2026)

Three research rounds over the benchmarked bikes still without a document.
Each finding was re-read on its cited page by an independent checker, with
an extra market or generation check wherever the document was Japanese, a
later model year, or a different market from the benchmark.

Applied: BMW R nineT (US rider's manual, shaft 2.910) and S1000XR (2020
rider's manual); Ducati 959 Panigale and 1299 Panigale (Ducati's Italian
MY2016 catalogue; the January 2015 1299 catalogue prints the same figures);
Honda CBR600RR (2007; PC40 export manual for the gear set and primary,
American Honda's 2007 release for the US 42T rear, so 16/42 rather than the
export 16/41); Indian FTR 1200 S (2019 US spec page, primary from the 2022
owner's manual); Kawasaki Vulcan S (AU full-power and LAMS pages agree),
Ninja 1000 (2011 US manual; the primary from the 2015 manual reproduces the
printed 5.055 overall top-gear ratio) and Ninja ZX-10R (2013 US manual of
the 2011-2015 generation); Suzuki GSX-R600 (K6 export service manual
covering E-03) and GSX-R1000 (K3 export service manual; 2017 from the
Japanese GSX-R1000R sheet with primary and final confirmed on Suzuki's
export page); Triumph Street Triple 765 RS (2020-on handbook), Speed
Triple 1050 (03.2005 service manual plus handbook) and Tiger 900 Rally (2020
handbook); Yamaha YZF-R6 (2009 US manual of the 13S generation); Aprilia
RSV4 (2009 and 2021 service manuals) and RS250 (workshop manual); Hyosung
GT650R (service manual plus EFI owner's manual).

Not applied: the 2007 YZF-R1 (the catalog twin of the pinned 4C8 reference,
which a test keeps out of the table). Its US owner's manual prints 5th 30/22,
6th 33/26 and 45/17, where the pinned 4C8 config uses 1.348, 1.208 and 43/17;
the owner is deciding whether to move the pin.

Held: Kawasaki ZX-6R 2019 (the sheet is the 2024-on ZX636J), Yamaha R15 V4
(ASEAN manual only, no Indian document), Kawasaki Z H2 SE (Japanese page
only; the export base Z H2 sheet is identical), Suzuki GSX-R1000 2009 (only
the 2016 manual of that generation), Triumph Street Triple 675 2007 (the
handbook found is the 2013-on generation, and its 1st gear does not match
its own teeth), Yamaha FJR1300 2013 (the 2013 US manual prints a 5-speed;
the catalog row lists 6 gears for 2013-2022 and needs splitting).

Weighted ET error 0.2428 → 0.2434 s (bias −0.051 s). Litre-sport-195+ rose
0.0033 s, 600-1000 sport 0.0012 s and sport twins 0.0008 s; mid twins
500-700 fell 0.016 s and cruisers 700-1300 0.003 s.

| Bike | Weight | Before (s) | After (s) |
|---|---|---|---|
| Aprilia RSV4 1000 (2009) | 0.7 | −0.27 | −0.44 |
| Aprilia RSV4 Factory (2021) | 0.7 | −0.17 | −0.29 |
| Ducati 1299 Panigale (2015) | 0.7 | −0.11 | −0.02 |
| Aprilia RS250 (1995) | 0.1 | −0.11 | −0.04 |
| Triumph Street Triple 765 RS (2020) | 1.0 | +0.19 | +0.12 |
| Triumph Speed Triple 1050 (2005) | 0.7 | +0.009 | −0.073 |
| Honda CBR600RR (2007) | 1.0 | +0.08 | −0.03 |
| Kawasaki Vulcan S (2015) | 1.0 | +0.10 | +0.06 |
| Suzuki GSX-R1000 (2017) | 0.7 | −0.04 | −0.003 |

Retune and data leads: both RSV4 generations now run 0.3-0.4 s quick on
Aprilia's documented gearing, the 959 Panigale 0.34 s quick, the Hyosung
GT650R 0.48 s quick, and the R nineT and Ninja 1000 (2011) still 0.3 s slow.

### Batch 9: 5 more bikes (1 December 2026)

Research rounds 3 and 4 over the benchmarked bikes still without a
document, re-checked by an independent reader. Regenerated on top of the
physics-core change (reports/physics_core_2026_12.md), so the before and
after figures below are both on the new core.

Applied: Harley-Davidson Sportster S (MY2021 spec sheet: primary 49/89,
belt 80/34, overall ratios converted to internal; the EU specs page prints
the same primary and overall ratios); Honda NSR250R SP (1990 Japanese
release; the SP was a Japan-only model, and the standard NSR250R release
prints the same gearbox and reduction); Triumph Tiger 900 GT Pro (2024
handbook block headed GT and GT Pro) and Daytona 660 (handbook, ratios from
the printed teeth); Royal Enfield Classic 650 (UK owner's manual).

Held: Honda CB350RS 2021 (only the Japanese GB350 documents print ratios;
no Indian document found), BMW F 850 GS 2018 (the US press table prints the
transmission values once under the F 750 GS column, so they cannot be
attributed to the F 850 GS, and the rider's manual technical data could not
be read). The catalog already lists the Sportster S as belt drive.

Weighted ET error 0.2362 → 0.2353 s (bias −0.008 s). Two-stroke fell
0.034 s, adventure 0.001 s and cruisers 700-1300 0.001 s; mid twins 500-700
rose 0.0024 s.

| Bike | Weight | Before (s) | After (s) |
|---|---|---|---|
| Honda NSR250R SP (1990) | 0.1 | +2.21 | +0.67 |
| Triumph Tiger 900 GT Pro (2024) | 0.1 | −0.16 | −0.09 |
| Royal Enfield Classic 650 (2025) | 0.1 | +0.32 | +0.38 |
| Harley-Davidson Sportster S (2021) | 0.3 | +0.03 | +0.01 |
| Triumph Daytona 660 (2024) | 0.1 | +0.12 | +0.12 |

Retune and data leads: the NSR250R SP is still 0.67 s slow on Honda's own
gearing, which points at the two-stroke power model rather than the data;
the Classic 650 runs 0.38 s slow.

### Batch 10: 11 more bikes (2 December 2026)

Research round 5 moved on to catalog bikes without a published
quarter-mile benchmark, so this batch improves the simulator's inputs
without moving the measured ET accuracy. Every figure was re-read on its
cited page by an independent checker.

Applied: BMW M 1000 XR (BMW's 10/2023 launch press kit; rear 47 printed,
front 17 inferred from the printed 2.765), R 1300 R (4/2025 press kit,
shaft 2.909) and R 12 nineT (2024 US release, shaft 2.910; the same
gearbox and bevel as the first-generation R nineT); BSA Gold Star 650
(export owner's manual, 16/47 printed); Bimota Tesi H2 (owner's manual,
every ratio from the printed teeth, which reproduce the printed overall
top gear 5.110); CFMoto 300NK and 300SR (one entry, each manual read
separately), 450NK, 450SR, 800NK and 800MT Sport (owner's manuals; teeth
not printed, pairs reproduce the printed final ratios).

Held: Benda LFC 700 and Chinchilla 500 (the English manuals are
translations of the Chinese domestic manuals, citing GB standards and
China IV codes, with no export statement; Benda Germany's own LFC 700
manual is the next document to read); Buell XB12R Firebolt 2004-2010 (the
2005 service manual prints 2.69/1.85/1.43/1.18/1.00 and the 2007 manual
2.648/1.892/1.407/1.166/1.000 with the same primary and final, so the
catalog row spans two gear sets and needs splitting first).

Catalog note: the research chunk keys listed the R 12 nineT, R 18 and
R 1250 RT as chain drive, but the importer already gives all three shaft
drive; only the research worklist's labels were wrong.

Weighted ET error unchanged at 0.2353 s (no benchmarked bike moved).
Top-speed error 11.4 → 11.5 km/h: the Tesi H2 now reaches 289 km/h
against a claimed 299 km/h on Bimota's documented 18/44 final drive,
a lead for the top-end power and drag of supercharged bikes.

### Batch 11: 71 more bikes (6 December 2026)

Nine research rounds (waves 6 to 9 over the remaining chunks, then a
second pass over the chunks the first pass could not finish) and two
retry rounds on the open leads. Every figure was re-read on its cited page
by an independent checker; where a document was Japanese-market, a later
model year or another market than the benchmark, the checker also searched
for an export document of the same generation. Measured on the physics of
the wheel-dyno power change (#193).

Applied (63 entries): Ducati Hypermotard 950, Monster 821, Scrambler Icon
800, Panigale V4 (2025), Hypermotard 698 Mono, Streetfighter V2,
Multistrada V2 S and Panigale V2 (2025); EBR 1190RX; Harley-Davidson Iron
883 and Forty-Eight (belt final); Hero Karizma R, Glamour 125 and Xtreme
125R; Honda RC213V-S, XL750 Transalp, CB1000 Hornet and Hornet SP, CL500
and Monkey 125; Husqvarna Svartpilen 125; Indian Chief Dark Horse, Sport
Chief, Chief Bobber Dark Horse, Challenger and Pursuit Dark Horse; Jawa 42,
Perak and 42 Bobber; KTM 250 SX, 300 EXC TPI, 890 Adventure R, 790 Duke
(2018) and 890 Duke (2020); Kawasaki Eliminator 450, Ninja 500, Z500,
Ninja ZX-4R, Z750 (2007), Z800, Versys-X 300, KLR 650 (2022), W230,
KLX300, Ninja ZX-6R (2003), Ninja ZX-9R (2000) and Ninja ZX-10RR (2021);
MV Agusta Dragster 800 RR; Moto Guzzi V85 TT (shaft 8/33) and V100
Mandello S (shaft 3.167); Royal Enfield Bear 650, Scram 440, Thunderbird
350 (2012) and Super Meteor 650; Suzuki GSX-8S and GSX-8R, V-Strom 650
(2012) and GSX-R600 (K8); TVS Ronin 225; Triumph Speed Triple 1200 RS and
RR, Bonneville Bobber, Speed Triple 1050 (2011), Daytona 675 (2013) and
Street Triple 675 (2007); Yamaha YZF-R15 V1 and YZF-R6 (2017); BMW K1600
GT (2022, shaft 2.75) and S1000R (2021); Aprilia RSV Mille (2001) and
Tuono V4 1100 (2021).

Corrections the checkers or a second document made before applying: the
Panigale V4 2025 runs 16/41 (the MY27 sheet changes the final drive, so it
needs its own row); the Daytona 675 and the 2007 Street Triple handbooks
print "2.615 (16/37)" for first gear, which is inconsistent, and Triumph's
parts catalogues settle it (Daytona 37/16 = 2.3125, Street Triple 2.615
with a 34T output); the Speed Triple 1050 handbook prints "2.333 (18/43)"
and the parts catalogue gives the 42T rear; the ZX-10RR primary comes from
the ZX-10R sheet because the clutch housing (13095-0582) is shared.
The Indian Challenger and Pursuit manuals print the belt final ratio
(2.379) but not the pulley teeth, so their entry carries the ratio with no
teeth, as a shaft entry does, and keeps `"drive": "belt"`.
Catalog fix: the Glamour 125 is a five-speed, not a four-speed. The shaft
`final_ratio` test bound rises from 4.0 to 4.5 for the V85 TT's 4.125.

Held, with the next step for each:

- Row spans two gear sets and needs splitting first: Royal Enfield Bullet
  500 2008-2020 (pre-UCE and UCE), Suzuki GSX-S750 2015 (17/42 then 17/43
  from 2017), Yamaha FJR1300 2013-2022 (five-speed 2013 against a
  six-speed row), Honda CB125R 2018-2026 (OHC then DOHC), KTM 250 SX and
  300 EXC TPI rows cross the 2023 and 2024 redesigns (applied to the
  earlier generation, which the row's `year_from` names).
- Japanese-market documents only: Yamaha Tenere 700 (export manuals print
  the gears but not the primary or final), Honda RC30, CB400X, CRF250L,
  Suzuki GSX-R750 1985.
- Market or generation unproven: Yamaha R15 V4 (ASEAN service manual),
  Y15ZR V2, Honda CBR250RR (Malaysian manual prints first gear 3.181,
  Japanese 3.272), CBR600RR 2024 (the US bike is the carry-over), CB650F
  2014, X-ADV 750, Bajaj Pulsar NS200 (Indian rear sprocket), TVS Apache
  RR 310 (only the BS VI manual), KTM RC8 R 2009 (only the 2014 manual).
- Figure not printed: Kawasaki ZX-6R 2009 (primary), Hero Xpulse 210
  (final 3.28 with no realistic sprocket pair).

Weighted ET error 0.2192 → 0.2185 s (bias −0.0015 → −0.0014 s), 80 runs
within 0.10 s (was 78). Top-speed error unchanged at 11.7 km/h (bias +4.7
→ +5.0 km/h). The plausibility gate clears 12 more bikes (115 → 103
flagged). Mid twins 500-700 rise 0.2390 → 0.2634 s because the V-Strom 650
runs its documented gearing; it is recorded as an allowed regression under
the owner's apply-now decision (the class was already 0.21 s slow on
average).

| Bike | Weight | Before (s) | After (s) |
|---|---|---|---|
| Suzuki V-Strom 650 (2012) | 0.7 | +0.21 | +0.31 |
| BMW K1600 GT (2022) | 0.7 | +0.32 | +0.34 |
| Kawasaki Ninja ZX-9R (2000) | 1.0 | +0.52 | +0.46 |
| Royal Enfield Super Meteor 650 | 0.1 | +0.56 | +0.53 |
| KTM 790 Duke (2018) | 1.0 | +0.21 | +0.20 |
| Triumph Daytona 675 (2013) | 0.5 | +0.18 | +0.17 |
| KTM 890 Duke (2020) | 1.0 | −0.14 | −0.09 |
| Suzuki GSX-R600 (2008) | 1.0 | −0.10 | −0.06 |
| Aprilia RSV Mille (2001) | 1.0 | −0.14 | −0.10 |
| Yamaha YZF-R6 (2017) | 1.0 | −0.04 | −0.06 |
| Kawasaki Ninja ZX-10RR (2021) | 1.0 | +0.005 | −0.016 |
| BMW S1000R (2021) | 1.0 | −0.04 | −0.03 |
| Aprilia Tuono V4 1100 (2021) | 1.0 | +0.03 | −0.02 |
| Kawasaki Ninja ZX-6R (2003) | 1.0 | +0.04 | +0.02 |
| Triumph Street Triple 675 (2007) | 0.5 | −0.10 | −0.10 |

Retune leads: the V-Strom 650 and the K1600 GT get slower on their real
gearing and were already slow, which points at their power, mass or drag
figures rather than at gearing; the ZX-9R still runs 0.46 s slow and the
Super Meteor 0.53 s slow (against a 0.1-weight benchmark).

Reference-bike gearing, read for the retune report: the Hayabusa Gen1
reference matches Suzuki's 2001 owner's manual exactly. The K5 reference's
2nd-6th ratios (1.947 / 1.565 / 1.350 / 1.208 / 1.064) match neither the
K5 service manual (2.052 / 1.714 / 1.500 / 1.360 / 1.269) nor the K1-K4
manual; the R1 4C8 reference's 5th, 6th and final (1.348, 1.208, 43/17)
differ from Yamaha's manual (1.364, 1.269, 45/17). The pins are not
changed here; that waits for the owner's decision.

### Batch 12: 7 more benchmarked bikes (6 December 2026)

Round 12 went back over the 80 benchmarked bikes that still had no
document, with every earlier attempt passed to the researcher so it would
not repeat dead ends. Most of these bikes had already failed two passes;
manualslib.com also began refusing the fetcher, while its Spanish, French,
German and Mexican mirrors still serve the same manuals page by page.
Every figure was re-read on its cited page by an independent checker.

Applied: Yamaha YZF-R1 2002 (5PW service manual); Suzuki GSX-S1000GT
(Suzuki Italia's technical sheet, with the US 2022 specification printing
the same figures) and SV650X (export product information of 2017 and 2019
for primary 71/34 and final 46/15, the Japanese sheet of the same
generation for the gear set, as in batch 7); Aprilia Tuono 1000 R 2006
(owner's manual); BMW M 1000 R (BMW's US 2023 release for primary and
gears, the UK 2023 technical data for 17/47, and the MY2025 press kit,
which prints the same figures); KTM 1290 Super Duke R 2022 (2020 owner's
manual of the same generation) and RC 390 Gen 3 (2022 owner's manual of
the same generation).

Held, with the next step for each:

- Yamaha FJR1300 2013: the 2013 US owner's manual prints a five-speed
  (primary 1.563, gears 2.529 / 1.773 / 1.348 / 1.077 / 0.929, shaft
  2.698), while the catalog row runs 2013-2022 with six gears. The row
  needs splitting at the 2016 six-speed before either half can take a
  document.
- Japanese or other-market documents only: Suzuki V-Strom 800DE (the
  Japanese sheet prints everything; the US and global pages print only
  "6-speed"), Honda CBR250RR Indonesia (Japan's first gear changed from
  3.272 to 3.181 in 2020; no Astra Honda document found), Bajaj Pulsar NS200
  2012 (the Indonesian and Philippine service manual prints 14/39; Bajaj's
  Indian parts catalogue confirms only the 14T front).
- Later model year only: Kawasaki Z H2 SE (Kawasaki Europe's MY2026-27
  page), Suzuki GSX-R1000 2009 (a German GSX-R1000A manual of the
  2015-2016 end of the generation; the 2012 update is not shown to have
  kept the gearing).
- Provenance unproven: Ducati Multistrada V4 RS (a technical sheet hosted
  by moto.it with no Ducati marking; Ducati Poland's MY24 catalogue is
  the next document to read).
- Partial: KTM 790 Adventure (KTM's press sheet prints primary 39:75 and
  16:45 but no gears), KTM 1190 RC8 R 2009 (the 2009 manual on
  manualslib.mx prints primary 40:76; gear and chassis pages next).

Weighted ET error 0.2185 → 0.2187 s (bias −0.0014 → −0.0011 s). No class
crossed the regression gate: 300-500 singles rose 0.004 s (RC 390 Gen 3
+0.30 → +0.35 s on its documented 15/44) and 195 hp sport 0.001 s (M 1000 R
+0.31 → +0.34 s). Top-speed error 11.7 → 11.8 km/h.

| Bike | Weight | Before (s) | After (s) |
|---|---|---|---|
| KTM RC 390 Gen 3 | 0.5 | +0.30 | +0.35 |
| BMW M 1000 R (2023) | 1.0 | +0.31 | +0.34 |
| Suzuki SV650X (2018) | 0.5 | −0.20 | −0.17 |
| KTM 1290 Super Duke R (2022) | 0.7 | +0.005 | −0.012 |
| Suzuki GSX-S1000GT (2022) | 0.5 | −0.30 | −0.31 |
| Aprilia Tuono 1000 R (2006) | 1.0 | −0.31 | −0.32 |
| Yamaha YZF-R1 (2002) | 1.0 | +0.30 | +0.29 |

Retune leads: on documented gearing the M 1000 R runs 0.34 s slow and the
R1 2002 0.29 s slow, while the Tuono 1000 R and GSX-S1000GT run 0.3 s
quick; none of the four moved by more than 0.03 s, so their errors sit in
power, mass or the benchmark rather than in gearing.

### Batch 13: 16 bikes without a benchmark (6 December 2026)

Round 13 turned to the 179 catalog bikes that have neither a document nor
a drag-strip benchmark, five to a researcher, in four waves spaced for the
fetch budget. Every figure was re-read on its cited page by an independent
checker, with an export-market search wherever the document was Japanese
or of another market.

Applied: Honda CB650F 2014 (North American owner's manual, 2018 model
year of the same generation) and CB Hornet 160R (Honda India owner's
manual); Yamaha Tenere 700 (the 2020 export service manual BW3-F8197-E0,
which replaces the Japan-only primary and final held since batch 9);
Suzuki GSX-S125 (export sheets of 2018, 2019 and 2021 for primary 69/21
and final 45/14, the Japanese sheet of the same DL32B generation for the
gears, as in batch 7); BMW F 900 R and F 900 XR (BMW's US launch press
kit, one set of figures for both) and R 18 (BMW's launch kit: primary
1.16, universal shaft 3.091; the importer's estimated 2.75 bevel had been
chosen over an aggregator's 3.09, which the document now shows was
right); KTM 990 Duke (2024 owner's manual); Harley-Davidson Pan America
1250 (2021 specification sheet) and Low Rider ST (2025 sheet, belt 32/66;
the catalog row carried a 34-tooth front pulley); Hero Xpulse 210 (owner's
manual: primary 3.13, final 3.28 with no teeth printed and no realistic
sprocket pair that gives 3.28, so the entry carries the printed reduction
with no teeth, as the Indian Challenger's belt does); Royal Enfield Bullet
500 (the US and Euro IV owner's manuals of the export unit-construction
EFI engine, exported from 2008, final 2.235; Indian bikes ran 18/38);
Indian 101 Scout (2025 owner's manual, belt 29/66); Ducati Diavel 1260 S
(ducati.com technical data) and 996 Biposto (748/996 owner's manual, 996
column); MV Agusta Brutale 800 Dragster (2014 owner's manual of the Euro 3
generation, applied to the row's 2016 start).

Held, with the next step for each:

- Row spans two gear sets: MV Agusta Brutale 800 Dragster 2016-2023
  (applied to 2016; the MY2022 Dragster Rosso sheet prints a different
  gearbox, so the row needs splitting), Buell XB12R Firebolt 2004-2010
  (the 2005 owner's manual prints 2.69 / 1.85 / 1.43 / 1.18 / 1.00 and
  the 2006 and 2007 manuals 2.648 / 1.892 / 1.407 / 1.166 / 1.000, with
  the same 57/38 primary and 27/65 belt; no 2004 document).
- Japanese-market documents only: Honda H'ness CB350 and CB350RS (the
  Japanese GB350 sheets), CB125R, X-ADV, CB400X, CRF250L 2021; Suzuki
  GSX-8T (Suzuki USA confirms only the 525 chain); Suzuki GSX-R1000R 2026
  (Suzuki USA's 2027 brochure prints the 45/17 final but not the primary).
- Market or generation unproven: Honda Winner X (an English FS150F K
  manual, market not shown), CBR600RR 2024 (the US 2024 owner's manual
  prints first gear 2.750 against Japan's 2.615 for the new generation,
  with the same 2.111 primary and 16/42; the catalog row must say which
  generation it is).
- Document moved: BMW M 1000 RR 2025 (the press attachment now redirects
  to a newsroom article whose English PDF holds the table).
- No document prints the ratios: Bajaj owner's manuals (Avenger, Pulsar N,
  NS and P series, Freedom 125) give only "5 speed constant mesh"; Triumph
  handbook PDFs are cut off before the specifications when fetched; most
  Chinese brands (QJ, Kove, CFMoto, Benda, Zontes) publish no ratios.
- Catalog questions found on the way: the "Scram 450" 2024 row (452 cc,
  six speeds) matches no Royal Enfield model (Scram 440 or Guerrilla
  450?), and the TVS NTorq 125 is a CVT scooter while its row says five
  gears.

No benchmarked bike moves, so the weighted ET error stays 0.2187 s over
238 runs. Top-speed error 11.8 → 11.2 km/h: the Ducati 996 Biposto, which
stalled in its placeholder gearing at 208 km/h, now reaches 266 km/h
against a published 259; the CB Hornet 160R moves from +8.8 to +10.0 km/h.

| Bike | Simulated ET before (s) | After (s) | Trap after (km/h) |
|---|---|---|---|
| Suzuki GSX-S125 | 20.73 | 18.69 | 111.1 |
| Honda CB Hornet 160R | 19.32 | 18.55 | 110.4 |
| Hero Xpulse 210 | 17.04 | 16.62 | 122.1 |
| BMW R 18 | 13.99 | 13.41 | 158.8 |
| Harley-Davidson Low Rider ST | 12.76 | 12.50 | 171.4 |
| Royal Enfield Bullet 500 | 16.70 | 16.57 | 122.1 |
| Indian 101 Scout | 11.84 | 11.76 | 185.1 |
| BMW F 900 XR | 11.68 | 11.63 | 186.0 |
| Ducati Diavel 1260 S | 10.80 | 10.85 | 209.0 |
| KTM 990 Duke | 10.82 | 10.87 | 210.1 |
| Yamaha Tenere 700 | 12.83 | 12.89 | 164.9 |
| Ducati 996 Biposto | 11.25 | 11.29 | 198.0 |
| Honda CB650F (2014) | 11.94 | 11.97 | 186.2 |
| MV Agusta Brutale 800 Dragster | 10.78 | 10.79 | 212.0 |
| BMW F 900 R | 11.63 | 11.63 | 185.8 |
| Harley-Davidson Pan America 1250 | unchanged (the catalog already carried the sheet's figures) | | |

Retune leads: the R 18 now runs 13.41 s, inside the 13.5-13.7 s real
quarter the importer comment cited when it rejected 3.09; the 14.4 s that
comment reported for 3.09 does not reproduce on today's physics. The small singles
gain most (GSX-S125 −2.0 s, Hornet 160R −0.8 s) because their placeholder
gearing was far too tall; none has a benchmark yet.

### Batch 14: 8 bikes from open leads (6 December 2026)

Three short rounds went back to the leads that earlier passes had left one
page short, mostly KTM owner's manuals on the manualslib and manua.ls
mirrors and BMW documents that had moved to BMW's newsroom. Every figure
was re-read on its cited page by an independent checker.

Applied: KTM 1190 RC8 R 2009 (the 2009 EU/UK owner's manual: primary
40:76, gears 14:36 to 25:26, 17:37), 790 Adventure (2021 owner's manual of
the 2019-2022 generation; KTM's 2019 press sheet prints the same primary
and secondary), 690 SMC R (2021 owner's manual of the 2019-2024
generation) and 1290 Super Adventure R (2021 owner's manual; sixth gear
35:32 as printed); BMW M 1000 RR 2025 (BMW's US release of 30 October
2024; the cited Dutch attachment from batch 13 now redirects) and G 310 R
(BMW's international rider's manual of 10/2016: 16/40); Triumph
Bonneville T120 (2020 owner's handbook of the 2016 water-cooled
generation); Suzuki GSX-R125 (export sheets print primary 69/21 and final
45/14; the Japanese sheet of the same generation gives the gears, as for
the GSX-S125 in batch 13).

Catalog fix found on the way: the RC8 R row carried the base RC8's engine
(1148 cc, 103 x 68.6 mm); the RC8 R manual prints 1195 cc, 105 x 69 mm.

Held, with the next step for each:

- Ducati Multistrada V4 RS: the gear tooth pairs and the 1.8 primary are
  printed only on a moto.it sheet with no issuer; Ducati's MY24 catalogue
  confirms the 15/43 final, and ducati.com's technical tab did not serve
  its transmission section to the fetcher.
- Honda CB125R 2018: the Japanese release only; Honda's EU owner's manual
  (CBF125NA) is the right document, but its specifications page was not
  extracted.
- Harley-Davidson X440: H-D India's pages print the primary 2.308 and
  gears (with a sixth gear that differs from the X440T manual's), but no
  final drive; only the X440T owner's manual prints the final 2.60.
- KTM 390 Duke 2023 (2018 manual gives the gears 12:32 to 25:21 and
  primary 30:80; the secondary page is next), 390 Adventure SW, Husqvarna
  Norden 901 (primary 39:75 and final 16:45 only), Triumph Tiger Sport 660
  (the 2025 handbook's per-page viewers refuse the fetcher).

The 790 Adventure's new time shifted the adventure peer group enough for
the automated benchmark review (`scripts/benchmark_review.py`) to hold one
more row: the Honda CRF1100L Africa Twin Adventure Sports at 12.70 s and
166 km/h, the same figures as the Africa Twin row it already held (its
finish-line speed sits 3.5 robust spreads below measured bikes of its
power-to-weight ratio). Scored runs 238 → 237, recorded with
`ALLOW_REGRESSION` for the coverage drop. Weighted ET error 0.2187 →
0.2176 s, bias −0.0011 → +0.0004 s, 132 within 0.20 s (was 131); the
adventure class moves from 11 runs at 0.306 s to 10 at 0.266 s, mostly
from the hold. Top-speed error unchanged at 11.2 km/h.

| Bike | Weight | Before (s) | After (s) |
|---|---|---|---|
| KTM 790 Adventure (2019) | 0.1 | −0.235 | −0.157 |
| KTM 1190 RC8 R (2009) | 1.0 | +0.070 | +0.081 |

Bikes without a benchmark, simulated ET before → after: BMW G 310 R 16.89
→ 15.50 s, Suzuki GSX-R125 19.35 → 18.18 s, KTM 1290 Super Adventure R
10.98 → 11.15 s, 790 Adventure 11.91 → 12.01 s, Triumph Bonneville T120
12.84 → 12.91 s, BMW M 1000 RR 10.00 → 10.03 s, KTM 690 SMC R 12.05 →
12.04 s.

### Batch 15: 13 bikes from a second full pass (7 December 2026)

A second full research pass went over all 227 catalog bikes (scooters
aside) that still had no manufacturer document, each with the notes of
every earlier attempt, then followed up the partial finds. Every figure was
re-read on its cited page by an independent checker. New routes that paid
off: OEM parts catalogues that print tooth counts (Suzuki "NT", KTM and
Husqvarna sprocket sets, Kawasaki USA owner-center diagrams), BMW rider's
manuals read from the end of the PDF, and H-D service information pages.

Applied: Suzuki GSX-R1000 2007 (K7 export service manual 99500-39310-01E:
73/47; 41/16, 39/19, 36/21, 36/24, 34/25, 33/26; 43/17), Honda CBR600RR
2024 (US owner's manual and American Honda's spec release: the US bike keeps
the 2.750 first gear, while the Japanese 2023-12 release prints 2.615, so the
held Japanese set was wrong for this row), KTM 390 Duke 2023 (2018 owner's
manual of the 373 cc generation: 30:80, 12:32 to 25:21, 15:45), Husqvarna
Vitpilen 401 2020 (same gearbox in its own 2022 manual; 15/45 from the OEM
parts catalogue), Yamaha Super Tenere XT1200Z 2014 (the 2012 XT1200Z and
2017 XT1200ZE manuals print the same figures either side of the facelift),
Kawasaki Versys 1000 SE 2022 (2019 model information for the C and D codes;
Kawasaki USA's 2022 SE parts catalogue shows the same 15T and 43T
sprockets), Aprilia Tuareg 660 and Shiver 900 (EU owner's manuals), BMW G
310 GS (US rider's manual 12/2017), Triumph Bonneville T100 (2016/2017
Modern Classics handbook, 5-speed), Buell XB12R Firebolt 2004 (2005 owner's
manual and the 2004 specifications; belt), Harley-Davidson Breakout 117
(MY2025 spec sheet of the same generation, overall ratios converted as for
the Low Rider ST; belt) and Indian Chieftain Dark Horse (2023 rider's
manual, all models; Indian's spec page prints the same overall ratios;
belt).

Only the GSX-R1000 2007 carries a benchmark: +0.285 → +0.294 s at weight
1.0, so the weighted ET error moves 0.2176 → 0.2177 s (bias +0.0005 s) over
the same 237 runs. Its simulated top speed drops from 306.9 to 289.6 km/h
against a published 293, and the top-speed error falls from 11.2 to 11.1
km/h.

Bikes without a benchmark, simulated ET before → after: BMW G 310 GS 17.43
→ 15.80 s, KTM 390 Duke 13.97 → 13.84 s, Aprilia Tuareg 660 12.46 → 12.56
s, Indian Chieftain Dark Horse 13.40 → 13.33 s, Yamaha Super Tenere 11.97 →
12.02 s, Triumph Bonneville T100 13.52 → 13.48 s, Aprilia Shiver 900 11.64
→ 11.60 s, Husqvarna Vitpilen 401 13.85 → 13.88 s, Kawasaki Versys 1000 SE
11.63 → 11.61 s, Honda CBR600RR 2024 11.05 → 11.04 s. The Buell and the
Breakout already carried these figures.

Held, with the next step for each:

- Aprilia Tuono 660 2021: the 2021 service manual prints primary, gears and
  17/43 in a table shared with the RS 660, but Aprilia's press release says
  the Tuono's final drive is shorter than the RS 660's; needs the Tuono's
  own owner's manual or parts catalogue rear sprocket. Tuono 660 Factory:
  Piaggio prints a 16T pinion ("one less than Tuono 660"), the rear is not
  printed.
- Kawasaki Ninja ZX-25R (Indonesia) 2020: Kawasaki Thailand (2024) and
  Japan (2026) print 50/14, a magazine prints 48/14 for the 2020 Japanese
  bike; no 2020-2022 Indonesian document read.
- Kawasaki Z H2 SE 2024: only the MY2027 EU page prints the set; the 2024
  US parts catalogue confirms the 18T front only.
- Suzuki GSX-S750 2015: the 2011 GSR750 technical information and the US
  2016 parts catalogue agree on every gear; the US rear sprocket is unread
  (the 2017 update went to 17/43).
- Bajaj Pulsar NS200 2012: Kawasaki's Indonesia/Philippines service manual
  only; no Indian document prints the rear sprocket.
- Yamaha Tracer 9 GT 2021: Japanese primary and final only; export owner's
  manuals print the gears but not the reductions.
- Benda LFC 700 and Chinchilla 500: Chinese-market manuals only; Benda's EU
  manuals print no ratios.
- Partial, one document short: KTM 1390 Super Duke R EVO (secondary), 890
  SMT (gears), Husqvarna Svartpilen 401 and 250, Yamaha XSR900 GP and MT-10
  SP (recent Yamaha owner's manuals omit primary and secondary), Ducati
  Panigale V4 R 2019 (only MY2023 documents), Aprilia RS 660 Factory and
  Extrema.

Catalog questions found on the way (not changed here): the KTM 990 RC R row
says 889 cc where KTM prints 947 cc; no Yamaha document names an "MT-07 SP"
(2021); the FZR1000 EXUP is a 5-speed in period documents, the row says 6;
the Royal Enfield "Scram 450" (2024, 452 cc) is not a released model; the
XB12R Firebolt row (2004-2010) spans a gear change in 2006; the catalog
lists the Buell, Breakout 117 and Chieftain Dark Horse as chain drive while
their documents print a belt (the sourced entries run them as belts).

### Batch 16: 3 bikes from a third, targeted pass (7 December 2026)

A third pass went back to the 31 bikes whose documents were partial or
held, one targeted lead per bike, and re-checked every find on its cited
page with an independent checker.

Applied: Ducati Multistrada V4 RS 2024 (Ducati's own V4 RS catalogue,
Polish edition hosted by Ducati Polska: primary 1.8; 40/13, 36/16, 34/19,
31/21, 29/23, 27/25; 15/43, with the English MY24 catalogue confirming the
6-speed box and Z15/Z43; this replaces the held, unattributed moto.it
sheet), BMW F 850 GS 2018 (German rider's manual: primary 1.821; 2.833 to
0.968; secondary 2.588, 17/44; BMW Group's US press release of October 2018
prints the same primary, gears and secondary) and Husqvarna Svartpilen 401
2020 (2020 owner's manual: 30:80; 12:32 to 25:21; 15:45, the 373 cc
generation only).

Only the Multistrada V4 RS carries a benchmark: −0.527 → −0.375 s at weight
0.5, so the weighted ET error moves 0.2177 → 0.2173 s (bias +0.0009 s) over
the same 237 runs and the adventure class 0.266 → 0.250 s (bias −0.148 →
−0.132 s). Top-speed accuracy is unchanged at 11.1 km/h. Bikes without a
benchmark, simulated ET before → after: BMW F 850 GS 12.30 → 12.22 s,
Husqvarna Svartpilen 401 14.06 → 14.10 s.

Held after this pass, with what was learned:

- Suzuki GSX-S750 2015: an undated EU owner's manual prints the full set
  (78/42; 39/14, 39/19, 37/22, 29/20, 30/23, 31/27; 43/17), but the US 2016
  parts catalogue prints a different sixth gear (26/22) and the later parts
  carry new numbers, so the manual is a 2017-on document. The catalog row
  (2015-2021) needs a split at 2017.
- BMW R 1250 GS 2019: BMW's launch press kit prints primary 1.650, the six
  gears and a cardan ratio of 2.910, but the R 1250 RS rider's manual (same
  primary and gears) also prints a separate gearbox output stage of 1.061
  (35:33) next to its bevel. If the press kit's 2.910 is the bevel alone
  (32/11), the overall reduction is about 6 % shorter than the press kit
  suggests. This is being checked against the R 1250 GS and R 1300 GS
  rider's manuals before the R 1250 GS lands; the R 1300 GS and R 1300 R
  entries, which come from press kits, wait on the same answer.
- Honda CB125R 2018: only the Japanese release prints ratios; the EU owner's
  manual truncates before its specifications.
- KTM 1390 Super Duke R EVO: the non-EVO 2024 owner's manual prints 40:76
  and the gears; the secondary and a document covering the EVO are missing.
- Still no document: Aprilia Tuono 660 base and Factory final drives, RS 660
  Factory and Extrema gearboxes (Aprilia's Extrema sheet prints 17/43 only),
  RS 457 and Tuono 457, Kawasaki Z H2 SE (2024 US, Canadian and Latin
  American sheets print no ratios) and Ninja ZX-25R 2020, Suzuki Hayabusa
  gen 3, GSX-R600 and GSX-R750 2011-2024, Yamaha Tracer 9 GT, MT-15, MT-10
  SP and XSR900 GP, KTM 990 RC R and 890 SMT, Husqvarna Vitpilen 701 and
  Svartpilen 250, BMW G 310 RR, Bajaj Pulsar NS200 2012.

Catalog questions found on the way (not changed here): the Multistrada V4
RS row says 1158 cc where Ducati prints 1103 cc (the Desmosedici Stradale);
the R 1250 GS row says chain where BMW prints a cardan shaft; the
Svartpilen 401 row (2020-2024) spans the 2024 change to the 399 cc
generation.

### Batch 17: KTM 1390 Super Duke R EVO (7 December 2026)

KTM's 2024 owner's manual for the 1390 Super Duke R EVO (English) prints
primary 40:76; gears 12:35, 15:32, 18:30, 20:27, 23:27, 26:27; secondary
17:38. The non-EVO 2024 manual prints the same primary and gears. The bike
has no benchmark, so scored accuracy is unchanged (0.2173 s).

The BMW output-stage question from batch 16 is now partly settled: the
R 1300 GS rider's manual prints only the bevel, 2.909 (32/11), so the
press kits' 2.910 is the bevel alone. Whether the press-kit gear ratios
already include the R 1250 family's 35:33 output stage could not be read
from a GS document. Adding it moves the R 1200 GS and R 1300 GS by only
0.02-0.04 s, so the entries stay as printed and the question is carried
in `reports/gearing_final_report_2026_12.md`.

### Batch 18: fourth pass through the manualslib mirrors (10 December 2026)

A fourth pass over 25 benchmarked bikes still without a document, through
the manualslib mirror sites (manualslib.de, .es, .fr), manua.ls,
manualmachine and the OEM sites. manualslib.com itself blocks automated
reads from the cloud workspace, and that block was not worked around. Every
page below was re-read blind by an independent checker and matched digit
for digit.

- Suzuki B-King 2008: Spanish service manual (E-03, 28, 33), primary 83/52,
  the first-generation Hayabusa gear set, final 43/18.
- Suzuki Katana 2019: 2020 GSX-S1000S US owner's manual, primary 73/47,
  gears 41/16 to 33/26, final 44/17.
- Suzuki GSX-S1000 2021: German owner's manual (no year printed; its
  dimensions and 214 kg match the 2021 generation), the same drive train as
  the Katana.
- Kawasaki Ninja ZX-6R 2009: French workshop manual, ZX600R9F, primary
  76/40, gears 38/14 to 26/20, secondary 43/16, one drive train for every
  market.
- Kawasaki Ninja ZX-10R 2004: French workshop manual, ZX1000-C1, primary
  87/54, gears 38/15 to 30/23, secondary 39/17.
- Yamaha YZF-R15 V3 2018: Colombian owner's manual, primary 73/24, gears
  34/12 to 21/25, secondary 48/14. The catalog row already carried these
  figures, so this adds a citation only.

Catalog corrections from manufacturer specification pages:

- Ducati Multistrada V4 RS 2024: the row carried the 1158 cc V4 Granturismo
  engine. Ducati's V4 RS technical data (October 2023) prints 1103 cc,
  81 x 53.5 mm, 180 hp at 12,250 rpm and 118 Nm at 9,500 rpm.
- KTM 990 RC R 2025: the row carried 889 cc, 121 hp, 99 Nm and a naked
  category. KTM's specification page prints 947 cc, 127.84 PS and 103 Nm;
  bore and stroke (92.5 x 70.4 mm) and the 10,300 rpm power peak come from
  the Bennetts BikeSocial technical review. Its drag coefficient and
  frontal area are still naked-bike estimates.
- The belt and shaft questions from earlier batches (Buell XB12R, Breakout
  117, Chieftain Dark Horse, R 1250 GS) need no change: the importer
  already simulates those rows as belt or shaft drive.

Held after this pass:

- Market or year not proven: Suzuki GSX-R1000 2001 (only the K3 manual on
  the mirrors), Yamaha YZF-R15 V2 2011 (an August 2010 Indian owner's
  manual, which may be the V1's), Aprilia RS 660 Factory 2025 (the 2021 RS
  660 service manual, with a garbled table), Kawasaki ZX-6R 2019 (a
  magazine table only; Kawasaki's ZX636G/H owner's manual sits in a viewer
  that cannot be fetched).
- Partial documents: Honda CBR250RR (the Indonesian 2016 parts catalog
  prints gear teeth and the 14T drive sprocket, but not the primary driven
  gear or rear sprocket), Kawasaki ZX-9R 1997 (US parts fiche: gear teeth
  and three front sprockets), Harley-Davidson VRSCA 2005 and VRSCF 2010
  owner's manuals (overall ratios with the international and domestic
  columns scrambled in the text layer).
- Not a manufacturer document: Kawasaki ZX-25R (a Japanese magazine spec
  table), Yamaha FZR1000 EXUP 1989 (an enthusiast transcription that prints
  a five-speed box, supporting the row's gear-count question).
- No document found: GSX-R750 K5, TL1000R, ZX-7R, CBR900RR 1992 and 1998,
  Daytona 955i, YZF-R15 V4, MT-15 V2, Pulsar NS200 2012, Tuono 660.

The six new gearboxes also move the band medians that bikes without a
document take as their primary (`importer._SOURCED_PRIMARY_BANDS`, rebuilt
by `tests/test_band_primary.py`): singles under 200 cc 3.2614 → 3.25 (23
gearboxes), three- and four-cylinder bikes under 800 cc 1.8975 → 1.9 and
above 1.637 → 1.634. That moves a handful of undocumented bikes by a few
milliseconds; the Indonesian CBR150R and CB150R rows get 0.005 s slower.

Weighted ET error 0.2103 → 0.2108 s (bias +0.0011 → +0.0002 s, 241 runs,
measured on top of the Cycle World pass merged the same day). The ZX-6R
2009 improves by 0.048 s and the ZX-10R 2004 by 0.007 s. The Katana and
GSX-S1000 get 0.02 s and 0.01 s quicker against tests they already beat.
Most of the dip is the 990 RC R. With its corrected engine it runs 0.14 s
quicker than before against an 11.20 s road-test row (weight 0.7, no
trap), with its naked-bike drag still in place. Sourced bikes: 328 of 534
catalog bikes. 169 of the 241 scored runs are on sourced gearing; 72 are
not, 52 of them at weight 0.7 or more.


### Batch 19: the Raider R150 Fi and the CBR250RR by model year (15 December 2026)

The Raider R150 Fi became a scored bike on 15 December, through Otomotif's
2016 test of the Satria F150 FI (the same injected FU150 engine; see
`reports/se_asia_150_tests_2026_12.md`). Its catalog row carried a
600-class supersport cassette (2.75 / 2.0 / 1.667 / 1.444 / 1.304 / 1.208,
the R6 and CBR600RR set) with a 1.9 primary and 14/43 sprockets. First gear
ran to about 71 km/h at the power peak, and the simulation was 1.07 s
behind the printed 100 m split (`reports/logger_splits_2026_12.md`).

- Suzuki Raider R150 Fi 2017-2026: Suzuki Philippines' Raider R150 Fi
  owner's manual (FU150MF), SPECIFICATIONS. Primary 3.285 (69/21), gears
  2.923 (38/13), 1.933 (29/15), 1.476 (31/21), 1.217 (28/23), 1.045
  (23/22), 0.925 (25/27), final 2.714 (38/14), RK 428KLO chain, 116 links,
  curb mass 109 kg (the catalog's figure). Ratios are entered from the
  printed tooth counts. The edition year is not printed. Read twice, the
  second read blind.
- The catalog's 43T rear sprocket belongs to the carburetted Raider R150:
  Suzuki PH's FU150CD3/DX3 owner's manual prints primary 3.500 (70/20),
  2.750 to 0.800 and final 3.071 (43/14), a different gearbox.

With its own gearbox the Raider is 7.00 s at 100 m (printed 6.9 s) and
17.15 s at 402 m (printed 17.5 s). The 100 m deficit is gone. What is left
is the 0.45 s it gains between 100 and 402 m, the same pattern the other
Indonesian Racelogic tests show.

The new gearbox moves the band median that singles under 200 cc without a
document take as their primary (`importer._SOURCED_PRIMARY_BANDS`) from
3.25 back to 3.2614, and the four-stroke fallback from 1.849 to 1.85. That
moves 37 undocumented bikes by a few milliseconds.

**Honda CBR250RR (Indonesia), split by model year.** One catalog entry
covered 2017-2026 with the later SP's 42 hp, and a Tier-1 substring match
gave it the single-cylinder CBR250R's gearbox (1.9 primary, 14/38), which
ran first gear to about 102 km/h. The bike scored +0.51 s against
Otomotifnet's December 2016 test. Astra Honda sold three different machines
under the name, so the entry is now three:

| Catalog entry | Astra Honda rating | Gearbox (Honda Motor Co., Japan) |
|---|---|---|
| CBR250RR (Indonesia) 2017-2019 | 27.1 kW (36.8 PS) / 12,500, 22.5 Nm / 10,500, 165 kg | May 2017 press information (2BK-MC51): primary 2.781, gears 3.272 / 2.187 / 1.727 / 1.421 / 1.222 / 1.068, final 2.928 |
| CBR250RR SP (Indonesia) 2020-2022 | 30 kW (41 PS) / 13,000, 25 Nm / 11,000, 168 kg | 23 July 2020 release (2BK-MC51): first gear 3.181, the rest and the final unchanged |
| CBR250RR SP (Indonesia) 2023-2026 | 31 kW (42 PS) / 13,000, 25 Nm / 11,000, 168 kg (Honda Japan's figure) | January 2023 specification sheet (8BK-MC51): gears 3.272 / 2.285 / 1.772 / 1.428 / 1.208 / 1.041, final 3.000 |

The ratings were read twice each from two Indonesian reports of the
launches (detik and Otomotif for 2016 and 2020; Otomotif and autofun for
2022). The gearing is the maker's own, for the same MC51 engine and frame,
but from the Japanese market: no Astra Honda document printing it was
found. The entries carry a new evidence kind, `other_market`, so the
gearing table shows that. What the documents do not settle: the rear
sprocket. The final ratios are 41/14 and 42/14; Astra Honda's 2016 parts
catalog prints the 14T drive sprocket but not the rear, and a December 2026
search found no Indonesian source for it. The only disagreement between the
Japanese documents and a Malaysian manual of unstated year is first gear
(3.272 against 3.181), which follows the 2020 change. Each document was
read twice, the second read blind; the 2023 sheet's text layer prints the
labels apart from the values, so both reads matched them by position.

A second test now scores the 2020-2022 SP: Otomotif's September 2020 test
of the SP Quick Shifter, Racelogic on a straight of about 1.5 km, 14.5 s at
145.6 km/h, by a 59 kg tester (read twice, the second read blind). The same
full-test article prints the test unit's reading on Sportisi's Dynojet 250i
in Sport+ mode, 32.93 hp at the wheel, so both are row conditions, as on
the ZX-25R, R25 and MT-25 tests. Otomotif's 2016 test stays without a
power condition (`reports/noise_floor_2026_12.md` section 9: three modes
on the dyno, none named for the runs). The 2023 SP has no test.

| Split (sim / printed) | 2017 bike, 2016 test | SP QS, 2020 test |
|---|---|---|
| 0-60 km/h | 2.80 / 2.8 s | 2.74 / 2.6 s |
| 0-100 km/h | 6.43 / 6.2 s | 6.36 / 5.8 s |
| 0-100 m | 6.16 / 6.1 s | 6.13 / 6.1 s |
| 0-201 m | 9.46 / 9.3 s | 9.42 / 9.2 s |
| 0-402 m | 14.79 / 14.7 s, 147.1 / 144 km/h | 14.74 / 14.5 s, 148.1 / 145.6 km/h |

The 2017 bike goes from +0.51 s to +0.09 s. The SP lands +0.24 s slow;
on its rated power, without the dyno reading, it would be 0.39 s quick
and 8 km/h fast at 402 m, so the reading matters more than the gearbox
here. The sim does not model the SP's quick shifter, which may account for
part of the 0.24 s (its 0-100 km/h is 0.56 s behind).

The three MC51 gearboxes join the twin-under-300 cc band, whose median
primary goes from 3.087 to 2.9123 (six gearboxes), and the four-stroke
200-300 cc fallback from 2.8445 to 2.808. The only bike on the twin band
is the Hyosung GT250R 2008 (no document), which moves from -0.013 s to
+0.035 s against Sport Rider's test; no bike uses the fallback.

Held: an Astra Honda owner's manual, service manual or parts catalog that
prints the primary and the rear sprocket would supersede all three
CBR250RR entries. The 2023 SP's standard sibling (a new transmission and
final drive in 2022, ratios unpublished) is not in the catalog.

Weighted ET error 0.2301 s over 287 runs → 0.2262 s over 288 (bias
−0.0180 → −0.0219 s), measured on main after PR 253 and recorded in
`reports/acc_final_2026_12_15_gearing_b19.json`. Entry 200-300 goes from
0.256 s to 0.220 s (16 runs, bias −0.009 s), the commuter class from 0.280 s
to 0.234 s (bias −0.191 s), and adventure from 0.266 s to 0.251 s. The
adventure change is not this batch's data: the SP's test is a new reference
row for the benchmark review, whose refit holds the Africa Twin Adventure
Sports owner timeslip again (−3.6 spreads; PR 253's refit had let it in) and
scores the derived Tiger 900 GT Pro estimate (weight 0.1) again. Top-speed
error 10.2 → 10.1 km/h. Sourced bikes: 336 of 536 catalog bikes; 206 of the
288 scored runs are on sourced gearing.


### Batch 20: wheel sizes the importer could not read, the Y15ZR and the CBR150R (15 December 2026)

**Wheel radius.** The importer took each bike's rear rolling radius from its
tyre size with a pattern that matched only a three-digit metric width
("190/50ZR17", "120/70-17"). Every other size fell back to 0.302 m, the
default of a 190/50-17 superbike tyre. That hit 21 catalog bikes: the
80/90-17 rears of the Indonesian and Malaysian 150 cc underbones (Sonic
150R, Supra GTR 150, RS150R, Y15ZR, Exciter 150, Raider R150 Fi), the
80/100-18 and inch-size rears of Indian commuters and of the 1970s
two-strokes (RD400 Daytona 3.50-18, GT750 and H2 Mach IV 4.00-18, Yezdi
250 3.25-18), the KLX230 and KLX300 (4.10-18, 4.60-18) and the NTorq
scooter's 90/90-12. The Ninja H2R's slick, "190/650R17", was read as a
65 % sidewall (0.339 m) instead of its 650 mm overall diameter (0.325 m).
`importer.tire_rolling_radius_m` now reads two- and three-digit metric
widths, three-digit aspects, inch sizes (the full-profile series, section
height equal to width) and slick diameters, and a test checks that every
catalog rear size is read. The radius moves by 1 to 23 % on those bikes, but
times move little: the underbones gain 0.01 to 0.03 s, the RD400 loses
0.04 s, the GT750 gains 0.14 s. The three reference bikes use three-digit
sizes and are bit-identical.

**Yamaha Y15ZR (Malaysia) 2015-2020.** Hong Leong Yamaha Motor serves
Yamaha's T150 owner's manual (B17-F8199-30, first edition July 2015,
printed in Malaysia) as the Y15ZR manual. It prints primary 3.042 (73/24),
a five-speed box 34/12, 30/16, 30/21, 24/21, 22/23, final 3.000 (42/14),
"Curb weight: 115 kg" and a 120/70-17 rear tyre. The catalog row carried a
placeholder cassette (1.882, 1.400, 1.133, 0.956 in 2nd to 5th), no primary
(so the 3.26 band median), an 80/90-17 rear, and the 115 kg as a dry weight
from a launch report. All four now follow the manual (evidence
`oem_document`; wheelbase 1,290 mm too). Yamaha's March 2019 Y15ZR manual
(B17-F8199-31) and Yamaha Thailand's July 2017 T150 Exciter manual print the
same gearbox. The Y15ZR V2 row (2021-2026) keeps its placeholder: the
document closest to it is the 2019 manual.

The true data makes the sim quicker, not slower. The taller primary alone
moves the bike from -0.51 s to -0.45 s against Otomotif's two tests, but
reading 115 kg as kerb rather than dry takes 16 kg off the simulated bike
(-0.74 s alone). Together: -0.51 s to -0.70 s (19.3 s and 18.6 s printed,
17.90 s simulated).

**Honda CBR150R (Indonesia) 2021-2026.** No Astra Honda document printing
the gearing was found. Honda Motor Co.'s owner's manual for the Philippine
CBR150R (© 2016), the same K45 engine, prints reductions 3.260 / 3.000,
15T and 45T sprockets and gears 3.083, 1.941, 1.500, 1.227, 1.041, 0.923.
Honda's parts catalogue for the 2021 update (CBR150RM and CBR150RAM,
Philippines, issued 1 February 2021) lists the same K56 gears where its text
can be read: mainshaft 12T with countershaft first 37T (3.083), second 17T
and 33T (1.941), and a 23T primary drive gear (3.260 is 75/23). Its other
gears and the sprockets cannot be read, so the 2021 final drive is not
checked. Evidence `other_market`, as for the CBR250RR in batch 19; an
Indonesian document would supersede it. The row had a placeholder cassette
(2.833 ... 0.852) on 15/40 with no primary. GridOto's 2021 test: +0.13 s to
-0.04 s.

Both documents were read twice, the second read blind. The two gearboxes
join the singles-under-200 cc band, whose median primary goes from 3.2614 to
3.255; that moves the undocumented small singles by a millisecond or two.
The database patch `scripts/patch_2026_12_15_y15zr_rear_tyre.py` re-picks
the Y15ZR's OEM rear tyre for the new size.

Not found, again: a gear-ratio document for the Pulsar NS200 2012 (Bajaj's
global parts catalogue, revision February 2017, prints only the 14T output
sprocket and a 39T rear in the chain kit, which agrees with the Kawasaki
Indonesia service manual's 14/39 but leaves the gears), and for the MT-15
(Yamaha Malaysia, Thailand and India publish no MT-15 manual with ratios).
Honda's Philippine RS150R manual (© 2015, the Sonic 150R) exists but its
specification pages could not be read; the Sonic, Supra GTR 150 and CB150R
use K56 gear parts like the CBR150R, so their gearboxes are a lead.

Weighted ET error 0.2266 s → 0.2273 s over the same 288 runs (bias
−0.0215 → −0.0233 s), measured on main after PR 259 and recorded as an
allowed regression in `reports/acc_final_2026_12_15_gearing_b20.json`.
All of the rise is the commuter class, 0.234 s → 0.258 s (bias −0.191 →
−0.251 s): the Y15ZR goes from −0.51 s to −0.70 s, the Sonic 150R from
−0.26 s to −0.30 s and the Raider from −0.35 s to −0.38 s, while the
CBR150R goes from +0.13 s to −0.04 s. Six of the seven Indonesian
Racelogic tests now run quick (only the CB150R StreetFire is slow, by
0.03 s), which fits the logger-splits finding that these tests lose their
time past 100 m (`reports/logger_splits_2026_12.md`), not at the launch.
Two-strokes improve from 0.294 s to 0.290 s (the RD400 from −0.15 s to
−0.12 s), and the H2R moves by 2 ms. Top-speed error 10.1 → 10.3 km/h:
the taller inch-size rears let the RD400 (190.8 km/h simulated against
177) and the H2 Mach IV (217.6 against 201) run further before the rev
limit, which exposes the two-stroke top-end power that the top-end lane is
removing. Sourced bikes: 338 of 536 catalog bikes; 209 of the 288 scored
runs are on sourced gearing.

### Batch 21: the Supra GTR 150 and Sonic 150R on Astra Honda's parts catalogues (15 December 2026)

Honda's Motopub service hosts Astra Honda's parts catalogues for Indonesia.
The catalogues print tooth counts on the gear, clutch and sprocket lines, so
a gearbox can be read part by part.

**Honda Supra GTR 150 (Indonesia).** Catalogue 18K56G01 (FS150FG, type 3IN,
first issue 1 March 2016) prints:
- clutch outer 75T and primary drive gear 23T (primary 3.261);
- mainshaft 12T and countershaft first 37T;
- second 17T/33T, third and fourth 20T/22T against 30T and 27T, fifth 24T/25T,
  sixth 26T/24T;
- drive sprocket 15T and final driven sprocket 44T;
- tyres 90/80-17 and 120/70-17;
- a 428, 120-link chain.

The catalog row carried a placeholder cassette (2.833 ... 0.852), 15/42
sprockets, no primary (so the band median), and the Sonic's 70/90-17 and
80/90-17 tyres. The gearing and both tyres now follow the catalogue, with
evidence `oem_document`. The new database patch
`scripts/patch_2026_12_15_supra_gtr_tyres.py` re-picks the bike's OEM tyre
fitments. The catalogue covers the 2016 launch model. Otomotif's June 2016
test is of that bike, and the row's 2018-2024 band uses the same K56 engine.

**Honda Sonic 150R (Indonesia).** Catalogue 18K56GI1 (FS150G, 20 May 2015)
prints the same clutch, primary and gears, with two exceptions:
- the mainshaft third-and-fourth gear has no tooth count. It is the same
  part, 23451-K56-N00, that the Supra catalogue prints as 20T/22T, and every
  other gear part number is shared;
- the final drive is 15/42 on a 118-link chain.

The catalog row had the placeholder cassette, 15/39 sprockets and no primary.

Both catalogues were read twice, the second read blind. The ratios agree with
Honda's Philippine CBR150R manual (batch 20) to its three printed decimals,
so the three bikes share one gearbox. The new gearboxes move the
singles-under-200 cc band median primary from 3.255 to 3.2604.

**Result.** Both bikes get quicker against their Otomotif tests:
- Supra GTR 150: −0.03 s to −0.09 s;
- Sonic 150R: −0.30 s to −0.41 s.

Weighted ET error goes from 0.2276 s to 0.2283 s over the same 288 runs
(bias −0.0192 → −0.0199 s), measured on main after PR 263 and recorded as
an allowed regression in `reports/acc_final_2026_12_15_gearing_b21.json`. The commuter class goes from
0.258 s to 0.281 s (bias −0.251 → −0.274 s); no other class moves.

Five of the eight commuter rows now run on maker gearing documents: the
Y15ZR, Raider, Sonic, Supra and CBR150R. All five run quick, by 0.04 to
0.70 s (mean −0.32 s). The two bikes still on placeholder gearing are the
CB150R StreetFire (+0.02 s) and the R15 V2 (−0.28 s). The class's quick bias
therefore is not gearing. It matches the logger-splits finding: the
Indonesian Racelogic tests lose their time past 100 m, a drag- or
power-at-speed gap (`reports/logger_splits_2026_12.md`). With the gearing
now real, that gap is ready for the retune the gearing rule was waiting for.

### Batch 22: scored bikes still on placeholder gearing (24 December 2026)

The owner had the 57 scored rows without a sourced gearbox, and ten rows whose
sourced primary disagreed with their specification, read outside the
repository: gears, primary and final drive from maker documents, with quotes
and links. 51 entries joined `sourced_gearing.py`, and the later generations
split off the same day (`reports/rated_power_2026_12.md` section 16) share the
entries of their engine. Sourced bikes: 417 of 566 catalog specs; 268 of the
293 scored runs are on sourced gearing.

**Gear counts corrected.** The FZR1000 EXUP has five gears (six were stored);
the Pulsar NS 200 (2017) and RS 200 have six (five were stored).

**What the real boxes show.** Most runs move by less than 0.05 s. The larger
moves:

| Bike | Before | Now | Why |
|---|---|---|---|
| TVS Apache RR 310 | +0.066 | -0.519 s | primary 3.08 (2.0 stored) shortens every gear by about half |
| Yamaha RD500LC | +0.441 | +1.032 s | the real first gear is 2.400 (2.250 stored) |
| Bajaj Pulsar RS 200 | +1.251 | +0.702 s | six short gears for five tall ones |
| Bajaj Pulsar NS 200 (2017) | +1.465 | +0.971 s | the same box |
| Honda CB350RS | +0.087 | +0.393 s | Honda's box is about 30 % taller |
| Yamaha RD350 | +0.090 | -0.146 s | maker box, final drive and primary |
| TVS Apache RTR 310 | -0.420 | -0.609 s | as the RR 310 |
| Yamaha XSR155 | +0.008 | -0.152 s | 48-tooth rear sprocket (42 stored) |
| Benelli Leoncino 500 | -0.796 | -0.675 s | |

The placeholders of the RR 310, RD500LC and CB350RS hid errors that are now in
the open. The RD500LC's is the simulation's own: with the wide step from first
to second, its narrow two-stroke curve leaves the engine short of power on
both sides of the shift, and the run hangs near 100 km/h for two seconds. That
points at the two-stroke curve above the power peak, not at the gearbox.

Weighted ET error goes from 0.2207 s over 290 runs to 0.2234 s over 293 (bias
-0.0344 to -0.0357 s), recorded in
`reports/acc_final_2026_12_24_splits_gearing.json` together with the row
splits. Singles of 300 to 500 cc go from 0.352 to 0.381 s and two-strokes from
0.294 to 0.416 s; mid twins of 500 to 700 cc improve from 0.408 to 0.396 s and
the 150 to 200 cc class from 0.273 to 0.265 s.

**Not found** (no document with a full set): Bajaj Pulsar F250, N250, NS200
BS6 and NS400Z, Benelli 302R, Harley-Davidson V-Rod Muscle, Hyosung GT250R,
KTM 990 RC R, Kawasaki 750 H2 and Yamaha Tracer 7. The 2015-2016 GSX-S750 has
only part of its set in documents, so its specification carries the GSR750's
box and it is not counted as sourced. The 2007 YZF-R1 was read and is left
out: it is the catalog twin of the pinned reference bike.

**Rev limit.** The 2025 MT-07's owner's manual starts the red zone at
10,500 rpm, 1.20 times its rated speed. As the fifth sourced twin of 500 to
700 cc it moves that class's median, so the factor for bikes without a sourced
limit goes from 1.08 to 1.11 (`importer.MID_TWIN_REDLINE_FACTOR`). The scored
twins it touches get 0.03 to 0.04 s quicker.

### Batch 23: Duet's January gearing and maker documents (2 January 2027)

Source reading by Claude Duet (round 2 task 2-6a, 26 scored bikes, and the
maker-document batch of 1 January), every figure read twice; applied here
after checking each row's note. Entries at the end of `sourced_gearing.py`.

| Bike | Document | What was wrong |
|---|---|---|
| Aprilia RS 660 Extrema 2024 | RS 660 service manual 2Q000453; Extrema sheet prints 17/43 | 16/43 and a 2.846 first |
| Aprilia RS 660 Factory 2025 | the same manual (no Factory document) | 17/46 was the manual's first-gear pair |
| Aprilia Tuono 457 | RS 457 manuals; Piaggio: one more rear tooth (44) | every gear (first 2.769 against 3.308) |
| Bajaj Pulsar NS200 BS6 | export training notes (overall ratios), Indian BS6 parts catalogue 14/39 | 43-tooth rear |
| CFMoto 675SR-R | owner's manual, 675NK manual | 15/45 and five gears |
| Harley-Davidson V-Rod Muscle | H-D service information, overall ratios and 28/72 | 32/68 and every gear |
| Honda CB150R StreetFire | Honda parts catalogue K15G (2015), press 15/46 for 2019 and 2021 | 41-tooth rear, every gear |
| Honda CBR1100XX 1997 | US service manual (as the US tests) | nothing: figures now cited |
| KTM 990 RC R | 2026 owner's manual, 990 Duke manual | 17/45, every gear |
| Kawasaki 750 H2 | 1972 rider's handbook, H series shop manual | 39-tooth rear, every gear (overall first was right) |
| Kawasaki Ninja H2 SX 2018 / SE+ 2024 | 2018 and 2021 manuals / Kawasaki Australia 2024 and 2026 | 17/41 and 17/42, every gear |
| Kawasaki Ninja RR Mono | Kawasaki's sheet as reprinted twice | every gear |
| Kawasaki Ninja ZX-25R | Kawasaki Indonesia table as reprinted, Kawasaki Thailand | nothing: figures now cited |
| Suzuki GSX-R600 and GSX-R750 2011-2024 | L1 and L7 owner's manuals | GSX-R600 sixth (1.208, the 750's) |
| Suzuki GSX-S750 2015 | US parts catalogue, GSR750 sheet | nothing: figures now cited |
| Suzuki Hayabusa 2021, 25th Anniversary | M2 and M3 owner's manuals | nothing: figures now cited |
| Suzuki RG500 Gamma | service manual, Suzuki digital library | every gear |
| Yamaha RD400 | RD400C service manual, RD400(D) owner's manual | every gear and the 16-tooth front |
| BMW R 1200 GS 2013-2018 | US and EU rider's manuals | the 1.061 output stage (final 2.91 to 3.085) |

Two rows take maker figures as specification values rather than a sourced
entry, because one figure is still missing: the Hyosung GT250R (gears and the
46-tooth rear from two service manuals; no primary is printed, so the importer
keeps the sourced band median) and the Pulsar NS400Z 2024 (the Dominar 400's
gearbox and primary by shared part numbers; the 46-tooth rear is two parts
sellers' reading of Bajaj part JG141002, not a maker count).

**Year and market differences kept in one row.** Each entry carries the
version its scored test is: the CBR1100XX is the US bike (Europe 44/17), the
Ninja H2 SX 2018-2023 the 2018-2021 box (2022 on has a 2.429 second), the
ZX-25R the 2020-2022 bike (48-tooth rear; 50 from 2023), the RD400 the
1976-1977 US bike (Europe 1978 35/17; no Yamaha document for the 1979 RD400F
Daytona Special that Cycle World tested, whose rear a parts seller lists as
37T).

**Not applied.** BMW R 1300 GS: BMW's R 1300 GS Adventure media information
prints a further 1.184 stage with the same gears, and 1.479 x 1.184 equals the
R 1250 GS's 1.650 x 1.061, but no document for the standard GS prints it. It
would move the scored inSella test from +0.10 to +0.21 s, so the entry stays
at the printed figures with the stage in its note. Pulsar F250 and N250 (only
the 44-tooth rear is printed) and the Benelli 302R (only the 40-tooth rear)
stay on their specification gearing.

**Effect.** Weighted ET error 0.2229 s to 0.2222 s over 309 bikes (on top of
the January measured tests), with the
ratings of `reports/rated_power_2026_12.md` section 18
(`reports/acc_final_2027_01_02_gearing_ratings.json`). The larger moves:
RD400 +0.186 to -0.110 s, CB150R StreetFire +0.112 to -0.145 s, Tuono 457
+0.200 to +0.318 s (first gear 20 % shorter), Pulsar NS200 BS6 +0.890 to
+0.432 s (weight 0.1). The R 1200 GS output stage moves it +0.112 to +0.131 s.

**Band-median primary.** The new entries move the median primaries that bikes
with no gearing document take (`importer._SOURCED_PRIMARY_BANDS`, regenerated
by `tests/test_band_primary.py`): four-stroke twins 500-800 cc 1.9875 to 2.05,
triples to 800 cc 1.895 to 1.864, twins over 800 cc 1.77 to 1.7878, singles to
200 cc 3.25 to 3.26, and a first two-stroke triple band (2.2308, the RZV500R's
fallback). 70 undocumented bikes move by up to 3 %; among scored bikes only
the Benelli 302R moves (-0.606 to -0.589 s). The Tiger Sport 660 is newly
flagged tall-by-design by the gearing plausibility gate (baselined). The
Versys 650 2021 and V-Strom 650 2017 split rows take a new config version, as
the market-splits patch re-imports them on every reseed.
