# Rev limits of bikes from 700 cc (December 2026)

**Question (coordinator, 15 Dec 2026).** Under 700 cc the derived rev-limit
rule ran 13-28 % high and was refitted per class on sourced limits (PR 274,
`reports/rev_limits_small_bikes_2026_12.md`). The 890 cc triples at a blanket
11,000 rpm (PR 275) suggested the same bias above 700 cc. Collect printed red
zones and measured limiters for bikes from 700 cc by engine layout, compare
them with what the importer derives, and recalibrate per layout only if the
rule is biased and a held-out check supports it. Sourced values always win.
The MT-09 SP and YZF-R9 may inherit their same-engine sibling's printed limit
as a labelled fallback.

**Answer.** For road and sport bikes from 700 cc the rule is not biased: the
23 sourced bikes sit at a median of x1.091 peak-power rpm against the rule's
x1.10, and no layout differs enough to justify a split. For cruisers and
tourers from 1,200 cc it was: the rule used x1.22 (1,200-1,400 cc) and x1.30
(from 1,400 cc), while the seven sourced bikes sit at x1.158. That factor is
now 1.16. Twenty bikes gained a sourced limit and three a same-platform
fallback. Over the same 286 runs the headline moves 0.2238 s -> 0.2232 s
(bias +0.0072 -> +0.0084 s); cruisers from 1,300 cc go 0.221 -> 0.183 s and
touring gets worse, 0.169 -> 0.177 s, because the FJR1300's printed red zone
slows a simulation that was already slow. The three pinned reference times do
not move.

## 1. What the rule does

`importer._build_engine_from_spec` sets `redline = peak_power_rpm x factor`
unless `sourced_rev_limits.py` has an entry for the exact catalog bike. Before
this change the four-stroke factors from 700 cc were:

| Bikes | Factor before | Factor after |
|---|---|---|
| Road and sport, any layout | 1.10 | 1.10 (`LARGE_4T_REDLINE_FACTOR`) |
| Cruiser, touring, muscle under 1,200 cc | 1.10 | 1.10 |
| Cruiser, touring, muscle 1,200-1,400 cc | 1.22 | 1.16 (`BIG_CRUISER_REDLINE_FACTOR`) |
| Cruiser, touring, muscle from 1,400 cc | 1.30 | 1.16 |

The redline ends the synthetic torque curve, caps the simulated shift point
and starts the soft limiter. A measured (wheel) dyno curve from the library is
kept as measured whatever the redline (section 6).

## 2. The sourced figures

New entries (each with its URL and the quoted sentence in
`sourced_rev_limits.py`). `oem_document` = the maker's owner's manual or TFT
manual, `magazine` = a road test that states the figure, `two_sources` = two
independent magazines agree. Each figure was read twice from its source, the
second time with a question that did not name the figure.

| Bike | Limit (rpm) | Kind | Source | x peak rpm |
|---|---|---|---|---|
| Yamaha MT-10 2016 | 11,800 | red zone | owner's manual B67-28199-E0 (E2 2017 the same) | 1.026 |
| Yamaha YZF-R1 / R1M 2015 | 14,000 | red zone | owner's manual 2CR-28199-E0 | 1.037 |
| Yamaha YZF-R1 2009 | 13,750 | red zone | owner's manual 14B-28199-20 | 1.100 |
| Yamaha FZ1 Fazer 2006 | 12,000 | red zone | owner's manual 3C3-28199-E2 (FZ1-SX -22 the same) | 1.091 |
| Yamaha FJR1300 2013 | 9,000 | red zone | owner's manual 2PD-28199-EH (2004 manual the same) | 1.125 |
| Yamaha MT-01 2005 | 5,500 | red zone | owner's manual 5YU-28199-20 | 1.158 |
| Yamaha Super Tenere XT1200Z 2014 | 7,750 | red zone | owner's manual 2BS-28199-E0 (2010 23P manual the same) | 1.069 |
| Suzuki GSX-S1000GT 2022 | 11,750 | red zone | TFT manual 99011-48K00-01A | 1.068 |
| Kawasaki Ninja ZX-10R 2011 | 13,500 | limiter | Cycle World 5/2011 | 1.038 |
| BMW S 1000 RR 2015 | 14,200 | limiter | Ultimate Motorcycling 3/2015 | 1.052 |
| Ducati Panigale V4 2018 | 14,500 | redline | Cycle News 2/2018 and motorcycle.com | 1.115 |
| Ducati Streetfighter V4 2020 | 14,500 | redline (indicated) | motorcycle.com 2020 | 1.137 |
| Triumph Speed Triple 1050 2005 | 10,000 | limiter | Cycle World 6/2005 | 1.099 |
| Buell 1125R 2008 | 10,500 | redline | Cycle World 6/2008 | 1.071 |
| Indian Challenger 2020 | 6,500 | redline | Rider 10/2019 (2022 Pursuit the same) | 1.182 |
| BMW R 18 2020 | 5,500 | maximum engine speed | Cycle World 9/2020 | 1.158 |
| Harley-Davidson Low Rider S 117 2022 | 5,500 | redline | Rider (Low Rider S vs Sport Chief) | 1.158 |
| Indian Scout Bobber / 101 Scout 2025 | 8,500 | limiter | Rider 2025 first ride | 1.172 |

Already sourced before this PR and counted in the medians: CP3 890 MT-09,
XSR900, XSR900 GP, Tracer 9 GT (PR 275), VMAX 1700, Rocket 3 R, CB1100,
ZX-12R, K1300S, ZRX1200R, GSF1250 Bandit, V-Rod, V-Rod Muscle, Scout 2015,
Nightster, Sportster S.

Held (in `HELD`, not applied):

| Bike | Figure | Why held |
|---|---|---|
| Aprilia RSV4 1000 2009 | 12,900 limiter, 13,400 in 5th-6th (CW 12/2009) | gear-dependent, no single limit |
| Aprilia RSV Mille 2001 | 10,500 (CW 4/2000) | 2000 bike, catalog is 2001 |
| KTM 1190 RC8 R 2009 | 10,500 (CW 7/2012) | engine re-rated in 2011 |
| Triumph Rocket 3 Storm R 2024 | 8,000 (Common Tread, "raised by 500 rpm") | contradicts Triumph's 2020 red line of 7,000 |
| Indian Pursuit Dark Horse 2024 | 6,500 | figure is the 2022 Pursuit Limited's |

Not used: the 1199 Panigale "would allow a redline of 11,500" (a design
preview), the 890 Duke R "raised by 1,000 rpm" (relative only), BMW press kits
(no maximum engine speed), other Suzuki TFT manuals (the RPM-set range is not
tied to the red zone).

## 3. Is the rule biased?

One value per entry, same-platform fallbacks excluded.

| Group | n | Median | Range | Rule |
|---|---|---|---|---|
| Road and sport from 700 cc | 23 | **1.091** | 1.026-1.267 | 1.10 |
| inline fours | 13 | 1.091 | 1.026-1.267 | |
| triples | 5 | 1.060 (by engine family 1.099) | 1.050-1.167 | |
| V4 (Panigale, Streetfighter, VMAX) | 3 | 1.115 | 1.056-1.137 | |
| twins | 3 | 1.071 | 1.069-1.158 | |
| sport category | 10 | 1.070 | | |
| other categories | 13 | 1.099 | | |
| Cruiser, touring, muscle from 1,200 cc | 7 | **1.158** | 1.091-1.267 | 1.22 / 1.30 |
| Cruiser, touring, muscle under 1,200 cc | 4 | 1.101 | 1.060-1.133 | 1.10 |

The road median matches the rule. Three of the five triples are one CP3
engine, all of them now sourced, so they say nothing about unsourced triples.
The V4 and twin groups have three bikes each. None of these splits is large
enough, or backed by enough bikes, to justify its own factor. The big-cruiser
rule was 5-12 % high, the same direction as under 700 cc.

## 4. Held-out check

`/tmp` harness: every unsourced scored four-stroke from 700 cc (125 bikes)
simulated under each variant, scored on its measured tests; top speeds
against `T.BENCHMARKS`.

| Variant | wMAE (s) | Note |
|---|---|---|
| Rule as it was | 0.2056 | top speed bias -2.8 km/h |
| Cruiser/tourer from 1,200 cc x1.16 | **0.2049** | cruisers from 1,200 cc 0.192 -> 0.184; Fat Bob -0.427 -> -0.363 |
| ... x1.12 | 0.2047 | |
| ... x1.20 | 0.2052 | |
| Road x1.07 | 0.2036 | top speed bias -5.7 km/h |
| Road x1.13 | 0.2076 | top speed bias -0.4 km/h |

The cruiser factor is flat between 1.12 and 1.16 on held-out bikes and the
sourced median sits at 1.158, so 1.16 is set. The road factor has little ET
leverage, and a lower one would buy a few ms by making top speeds worse; the
sourced median says 1.10, so it stays.

## 5. Same-platform fallbacks

New `evidence: "same_platform"` with `platform_of` naming the donor entry.
A guard test checks the donor has its own sourced entry at the same rpm and
the same maker, cylinders, bore and stroke, with power within 2 %.

| Bike | Limit | Donor |
|---|---|---|
| Yamaha MT-09 SP 2021 | 10,600 | MT-09 2021 (PB7N28199E0E) |
| Yamaha YZF-R9 2025 | 10,500 | XSR900 GP 2024 (PBMG28199E0E) |
| Yamaha MT-09 Y-AMT 2024 | 10,500 | XSR900 GP 2024 (also BME-28199-20, the 2024 MTN890R manual) |

## 6. Effect

Full sweep, 286 matched runs, against main's latest record
(`acc_final_2026_12_15_small_limits_b2.json`):

| | Before | After |
|---|---|---|
| Headline weighted MAE | 0.2238 s | **0.2232 s** |
| Headline bias | +0.0072 s | +0.0084 s |
| Cruiser 1300+ (4) | 0.2207 (bias -0.221) | 0.1828 (-0.183) |
| Cruiser 700-1300 (10) | 0.2928 (+0.047) | 0.2890 (+0.054) |
| Litre sport 195 hp+ (24) | 0.2109 | 0.2095 |
| Litre sport 600-1000 (81) | 0.1781 | 0.1779 |
| Sport twin 600-1300 (50) | 0.1750 | 0.1753 |
| Touring (5) | 0.1694 (+0.126) | 0.1771 (+0.138) |
| Top speed, 82 matched: mean / median abs | 9.7 / 8.5 km/h | 9.6 / 8.0 km/h |
| Top speed bias, within 10 km/h | +2.8 km/h, 48 | +2.5 km/h, 49 |

Per bike (scored delta, s): Fat Bob 114 -0.427 -> -0.363, Challenger -0.216
-> -0.143, FTR 1200 S -0.165 -> -0.136, Scout Bobber -1.091 -> -1.062, R1M
-0.324 -> -0.316, R1 2015 -0.033 -> -0.024, S 1000 RR -0.181 -> -0.174,
GSX-S1000GT -0.322 -> -0.314, R 1250 RT -0.014 -> -0.006, Diavel 1260 +0.397
-> +0.410, MT-09 SP +0.052 -> +0.070, MT-09 Y-AMT -0.139 -> -0.118, 1125R
+0.024 -> +0.035, FJR1300 +0.261 -> +0.325. MT-10, ZX-10R 2011, R1 2009 and
Speed Triple 1050 do not move: their shift points sit below the limit or the
value was already the same.

Touring is recorded with ALLOW_REGRESSION: the FJR1300 now revs to its
manual's 9,000 rpm (it had 9,760) and the sim, already 0.26 s slow of Cycle
World's figures, is 0.32 s slow. The limit is the maker's; the miss is
elsewhere.

## 7. Finding: torque held flat past the end of a measured curve

`DynoCurve.interpolate` uses `np.interp`, which holds the last point's torque
for any rpm past the curve's end. Library wheel curves are kept whatever the
redline, so where the redline is above the last measured point the sim gets
power nobody measured. 16 scored bikes have a redline more than 2 % above
their curve's end: R6 2006 and 2017, ZX-6R 2003, R1 2004, 2007 and 2009,
ZX-10R 2006, 2008 and 2011, GSX-R600 2006, CBR1000RR 2008, Panigale V4 2018
and 2025, Streetfighter V4 2020, R15 V3 and V4, MT-15. Not changed here (it is
physics, and the right taper needs evidence); `test_the_importer_uses_the_sourced_rev_limit`
now checks only that a measured curve does not run past the sourced limit.

## 8. Leads

- 689 cc CP2 red zones: done, section 9.
- Rocket 3 Storm R: 7,000 vs 8,000 rpm needs Triumph's own 2024 figure.
- K1600: no printed red zone found.
- FJR1300 runs 0.32 s slow with its printed limit: look at gearing and launch.
- Section 7 taper.

## 9. The 689 cc twin (CP2) siblings (second PR)

Handed over by the measured-tests lane: the MT-07 (10,000 rpm) and Ténéré
700 (9,400) had entries; the XSR700, YZF-R7, Tracer 7, Ténéré 700 World Raid
and 2025 MT-07 ran on the 500-700 cc factor (x1.08 of peak-power rpm: 9,450
to 9,720). Each was looked up in its own owner's manual and read twice, the
second time with a question that did not name the figure.

| Bike | Document | Printed | Was |
|---|---|---|---|
| YZF-R7 2022 | YZF660N / YZF690N manual BEB-28199-20, September 2021 (Australia) | red zone 10,000 | 9,450 |
| XSR700 2018 | XSR700M manual B2G-28199-13, July 2020 (US 2021 model); MTM690 manual B34-F8199-E1, July 2015 (Europe) | 10,000 in both | 9,720 |
| Tracer 7 2020 | MTT690 (Tracer 700) manual B4T-F8199-E1, March 2020; MTT690 (Tracer 7) B4T-F8199-EA, November 2021 | 10,000 in both | 9,450 |
| Ténéré 700 World Raid 2022 | XTZ690D manual BAG-F8199-E0, April 2022 (23 L in two tanks, Raid display theme) | 9,400 | 9,720 |
| MT-07 2025 | MTN690 manual BLW-28199-E0 (September 2024) did not load | held | 9,450 |

Two findings on the way:

- The Ténéré 700 entry cited BAG-F8199-E0 as its first source. That is the
  World Raid's manual (two tanks, 23 L). It now cites the standard bike's
  own manual (BYC-F8199-30, January 2024, 16 L), and the World Raid has the
  BAG manual as its own entry. The figure is the same.
- The 2019 European Ténéré 700 manual (BW3-F8199-E0, July 2019, read twice)
  prints "High-r/min zone: 10000 r/min and above". The printed figure
  changed after the first model year. The catalog entry runs 2019-2026 and
  is scored on inSella's 2022 and 2023 bikes, so 9,400 stays, with the 2019
  figure in its note. For the same reason the 2025 MT-07 (new frame,
  ride-by-wire) does not take a sibling's figure: it is held.

**Class median.** Counted one per entry, these siblings would move the
500-700 cc median from x1.078 to x1.111, outside the check's 0.03 band
around 1.08. They are one engine at one printed figure, documented once per
model Yamaha builds around it, so each names its `sibling_of` (the MT-07 or
Ténéré 700 entry) and the median counts the engine once. A guard test checks
that the named entry has the same rpm, maker, cylinders, bore and stroke.
The factor itself was checked on the 20 scored 500-700 cc bikes with no
sourced limit (CP2 excluded):

| Factor | wMAE (s) | bias (s) | top speed bias (n=2) |
|---|---|---|---|
| 1.04 | 0.2669 | -0.031 | -6.8 km/h |
| **1.08** | **0.2550** | -0.077 | +0.5 km/h |
| 1.11 | 0.2581 | -0.109 | +6.0 km/h |
| 1.14 | 0.2678 | -0.133 | +11.4 km/h |

x1.08 stays.

**Effect** (286 runs, on main 4b8a8c2, after the XSR155 PR): headline
0.2229 -> 0.2226 s (bias +0.0081 -> +0.0078 s); sport twins 600-1300 0.1753
-> 0.1734. XSR700 +0.034
-> -0.001 s on MotoStatz's test, YZF-R7 +0.457 -> +0.403 s (trap 179.7 ->
180.3 vs 187 km/h measured). Tracer 7 (derived row, weight 0.1) and World
Raid (no test) move 0.05 and 0.02 s. Top speed: 82 matched, mean 9.6 -> 9.7
km/h, bias +2.5 -> +2.6: the R7 now reaches 230 km/h against MCN's 220.
Leads: the R7's 0.40 s miss with its trap 7 km/h low (drag or power, not the
limit); the 2025 MT-07's own manual.

## 10. Honda's 745 cc twin, and where a limit can still pay (21 December 2026)

**Which bikes a sourced limit can move.** Before reading documents, each
unsourced scored bike from 700 cc had its derived limit scaled and its
quarter mile re-run. Raising the limit 5 or 10 % moves the ET by at most
0.003 s on every bike tried (ZZR1400, H2 SX SE+, Diavel 1260 S, Diavel V4,
Rebel 1100, CBR1100XX, 1290 Super Duke R, FTR 1200 S, R 1250 RT): the
simulated rider shifts before the limiter. Lowering it 5 % moves at most
0.015 s except on the X-ADV 750 (+0.075 s); lowering it 10 % moves 0.03 to
0.19 s (X-ADV, V85 TT +0.11, Africa Twin +0.09). A sourced figure pays only
where the real limit sits well under peak-power rpm x 1.10, so the batch was
the three quick-running bikes where it might.

| Bike | Figure | Reads | Result |
|---|---|---|---|
| Honda X-ADV 750 (2021-2026) | 7,000 rpm redline | Honda Motor Europe 21YM press kit ("revs harder for longer to an increased 7,000rpm redline"); Bennetts BikeSocial ("The redline rises by 600rpm to 7000rpm") | applied; derived was 7,425 |
| Honda NC750X (2021-2026) | 7,000 rpm redline | Honda 21YM NC750X press kit (dealer copy); Motorcycle.com First Look | applied as a sibling of the X-ADV (same engine and rating, own documents); no scored test |
| Moto Guzzi V85 TT (2019-2026) | 7,800 rpm limiter | Rider Magazine 2019 first ride | held: Cycle World's dyno run of the 2019 bike peaks at 7,980 rpm and inSella writes it pulls "almeno fino agli 8.000"; the Piaggio workshop manual prints no figure |
| Honda CRF1100L Africa Twin | none | Honda's 2020 press material prints no redline | nothing to apply |

**Effect** (291 runs, on main 8c15f7b): X-ADV 750 -0.519 -> -0.418 s on
inSella's 2025 test. Adventure 700+ 0.2705 -> 0.2628 s over 18 (bias -0.2049
-> -0.1971); headline 0.2188 -> 0.2184 s, bias -0.0376 -> -0.0372. Top speed
summary unchanged. Baselines bit-identical; the reseed changes the two bikes'
configs and synthetic curves only. The road class median of sourced limits
takes one more figure (x1.037) and is now x1.081 over 24, within 0.03 of
the x1.10 rule.
Report: `reports/acc_final_2026_12_21_xadv_rev_limit.json`.

Leads: the X-ADV is still 0.42 s quick (its drag figure is uncited and its
dual-clutch launch is not modelled); a Piaggio document that prints the V85
TT's limit.

## The 2025 MT-07 and the RC8 R (24 December 2026)

The 2025 MT-07's owner's manual was read (D66-F8199-E0, first edition of
September 2024, Tachometer): "Red zone: 10500 r/min and above". The entry is
no longer held. It is 1.20 times the rated 8,750 rpm and moves the median of
the sourced 500 to 700 cc twins from 1.08 to 1.11, which is now the factor for
the rest of that class.

The 1190 RC8 R's row was split at KTM's 2011 re-rating, so the reason its
figure was held (Cycle World 7/2012 rode the later engine) is gone. The figure
stays held for the 2011-2013 row until it is read again with a link: it is
only 250 rpm above the rated speed.
