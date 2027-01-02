# Rated power as a sourced field (December 2026)

## 1. Why

Four rating passes in a row found catalog rows whose `peak_power_hp` was a
PS or CV figure, a Kawasaki ram-air figure or a race-kit figure:

| Pass | Rows fixed |
|---|---|
| Units rule (PR 253) | 24 |
| Adventure (PR 301) | 9 |
| Litre sport 195 hp and up (PR 312) | 27 |
| Big-bike classes (PR 323) | 13 |

The unit rule from PR 253 (`scripts/check_power_units.py`) compares a row's hp
with the PS and kW figures printed in its comments. It cannot see a row whose
comments print nothing, and most rows print nothing. A rule that needs the
evidence to be present cannot catch the rows that lack it.

## 2. The field

A catalog row now records its maker's rating as its own field:

```python
"rated_power": {
    "kw": 118.0,
    "reads": [
        "BMW Motorrad UK K 1600 GT technical data: '118 kW (160 hp) at 6,750 rpm'",
        "Motorrad & Reisen K 1600 GT 2022-2023: '160 PS (118 kW) bei 6.750'",
    ],
},
```

- `kw` is the figure the maker states. Where a maker also prints a figure
  with ram air, `kw` is the static one, because the simulator adds ram air
  itself.
- `reads` lists two or more independent sources that print the figure.
- `spec_from_dict` derives `peak_power_hp` from the field as kW × 1.341,
  rounded to 0.1 hp (`motoquant/scraper/rated_power.py`). The simulator runs
  on the converted kW figure.
- The literal `peak_power_hp` stays in the row so the file still reads as a
  rating. It must equal the derived value.

Some makers print no kW at all: Harley-Davidson and Indian quote SAE hp for
the US. Such a row records `"hp"` with an `"hp_only"` reason instead of `kw`.
That keeps the unit explicit, and the residual table counts these rows
separately.

## 3. The gate

`scripts/check_rated_power.py` runs as `make rated-power`, as a CI step, and
in `tests/test_rated_power.py`. It fails on any of these:

- a row whose hp is not its field's conversion (`hp-not-derived`);
- a field without `kw`, or with `hp` but no reason (`rated-power-shape`);
- a field with fewer than two reads, or two reads that name the same source
  (`rated-power-reads`);
- a row with no field that is not listed in
  `tests/data/rated_power_unsourced.json` (`unsourced-not-listed`);
- a listed row that now has the field, or that no longer exists
  (`stale-unsourced`).

A new catalog row therefore arrives either with a sourced rating or on the
unsourced list, where it is counted.

## 4. What is sourced now

The 13 rows corrected in the big-bike pass (PR 323) carry the field. Every
other row is listed as unsourced, including those corrected in earlier
passes: their reads are in comments, not yet in the field. The gate prints
this table on every run:

| Class | Rows | Sourced kW | Maker prints hp only | Unsourced |
|---|---|---|---|---|
| litre_sport_600_1000 | 100 | 0 | 0 | 100 |
| sport_twin_600_1300 | 71 | 0 | 0 | 71 |
| single_300_500 | 53 | 0 | 0 | 53 |
| entry_200_300 | 42 | 0 | 0 | 42 |
| commuter_sub150 | 40 | 0 | 0 | 40 |
| entry_150_200 | 39 | 0 | 0 | 39 |
| adventure | 35 | 0 | 0 | 35 |
| litre_sport_195p | 35 | 0 | 0 | 35 |
| mid_twin_300_500 | 24 | 0 | 0 | 24 |
| two_stroke | 21 | 0 | 0 | 21 |
| mid_twin_500_700 | 15 | 0 | 0 | 15 |
| cruiser_1300p | 18 | 4 | 0 | 14 |
| big_road_1100p | 17 | 4 | 0 | 13 |
| cruiser_700_1300 | 14 | 1 | 0 | 13 |
| touring | 9 | 4 | 0 | 5 |
| small_i4_screamer | 4 | 0 | 0 | 4 |
| all | 537 | 13 | 0 | 524 |

The class passes that follow move rows from the list into the field, class
by class, from 500 cc up:

1. 600-1000 cc fours and triples.
2. Sport twins.
3. Middleweight twins.
4. Sport tourers.
5. The adventure, litre-sport and big-bike rows already read, whose reads
   only need moving into the field.
6. Unscored rows.

Each pass reports the residual again. Rows under 500 cc stay with the
measured-tests lane.

Reference times and accuracy are unchanged: the 13 rows' hp already equalled
the conversion.

## 5. Class pass: 600-1000 cc sport bikes, part 1 (Suzuki, Yamaha, Kawasaki)

Each row was read against the maker's own document where one could be
reached (the Suzuki digital archive, Yamaha Motor's global news pages for
the European models, Kawasaki Australia and UK specification pages), and
against a second, independent source (Motorrad & Reisen's model database,
motorcyclespecs, 1000PS with its "HP" read as PS). A second read within 1 %
of the maker figure is accepted and the read says so. Where markets print
different figures the European one is used. The figure is the static
rating: the sim adds ram air itself.

49 rows now carry the field. 45 ratings move:

| Row | Stored hp | Maker kW x 1.341 | What was stored |
|---|---|---|---|
| Ninja ZX-10R 2006 | 185 | 172.6 (128.7 kW) | ram-air figure, in PS |
| ZX-6R 2024 | 131 | 122.0 (91 kW) | above even the ram-air 129 PS |
| YZF-R6 (5SL) 2003 | 123 | 115.3 (86 kW) | ram-air figure, in PS |
| Ninja 1000 (Z1000SX) 2011 | 140 | 136.1 (101.5 kW) | above the 138 PS rating |
| GSX-R 1000 2003 | 164 | 161.7 (120.6 kW) | PS |
| FZR1000 EXUP 1989 | 145 | 142.1 (106 kW) | PS |
| YZF-R1 2007 | 180 | 177.5 (132.4 kW) | PS |
| YZF-R1 2004 | 172 | 169.5 (126.4 kW) | PS |
| Ninja ZX-10R 2004 | 175 | 172.6 (128.7 kW) | PS |
| YZF-R1 2009 | 182 | 179.6 (133.9 kW) | PS |
| GSX-R 1000 2001 | 160 | 157.8 (117.7 kW) | PS |
| GSX-R750 K5 2005 | 148 | 145.9 (108.8 kW) | PS |
| FZ1 Fazer 2006 | 150 | 147.9 (110.3 kW) | PS |
| YZF-R1 2002 | 152 | 149.9 (111.8 kW) | PS |
| Ninja ZX-9R 2000 | 143 | 140.8 (105 kW) | PS |
| Ninja ZX-10R 2008 | 182 | 185.5 (138.3 kW) | below the static rating |
| YZF-R6 2006 | 120 | 125.2 (93.4 kW) | below the 127 PS Yamaha re-rated it to |
| Ninja ZX-6R 2009 | 123 | 126.2 (94.1 kW) | below the static rating |

The other 27 moves are under 2 hp (GSX-S1000 and GSX-S1000GT 152 to 150.2,
MT-09 and MT-09 SP 119 to 117.3, GSX-S950 95 to 93.9, Z900 2020 125 to
123.6). The Z1000 2014 also takes the torque peak its two reads print,
7,300 rpm instead of 7,800, which the engine-rating gate had flagged
against the Ninja 1000SX's same engine.

Six rows stay on the unsourced list with a reason, because the sources
disagree or the row mixes two markets: GSX-S750 2015 (the 2015 US bike was
the renamed GSR750 at 106 PS; 114 PS is the 2017 model's), GSX-R 750 1985
(export 100 hp against 106 bhp; the archive prints the Japanese 77 PS),
Ninja ZX-6R 2003, ZX-7R 2000 and ZX-9R 1994 (sources disagree and no
Kawasaki document was read), and Z900 2025 (Kawasaki Australia 92.2 kW,
Motorrad & Reisen 91.3 kW for Euro 5+; the stored 123.0 hp matches
neither).

Effect: baselines bit-identical; part fits unchanged (37,776 with mod
section 52). The reseed changes 45 bike_models and bike_configs rows and 35
dyno_curves torque arrays, with no wheel-curve flag flipped. The class goes
from 0.1732 s to 0.1734 s (bias -0.0030 to -0.0027 s): most of its tests
carry the test bike's dyno power, so the ratings move only the shape of the
power curve. The ZX-6R 2024 moves most (+0.105 s, on a MotoStatz run of a
2021 bike), then the R6 2003 (-0.057 s).

The automated benchmark review (`scripts/benchmark_review.py`) fits the
measured tests on catalog power-to-weight, so 45 truer ratings move its fit.
The AfricaTwinForum 2020 timeslip on the CRF1100L Africa Twin Adventure
Sports (12.70 s at 166 km/h, weight 0.3) goes from -3.7 to -3.50 trap
spreads, just inside the 3.5 cut, and is scored again; the same timeslip
stays held on the base Africa Twin (-3.9). It has crossed this cut before
(reports/benchmark_source_check_2026_12.md). The sim is 0.88 s quick of it,
so adventure goes from 0.2623 s over 15 to 0.2767 s over 16 and the
headline from 0.2204 s over 283 runs to 0.2213 s over 284 (bias -0.0405 to
-0.0415 s). Recorded with `ALLOW_REGRESSION`: the dip comes from truer data
in the reviewer's reference fit, not from a model change. Report
`reports/acc_final_2026_12_16_sport_600_1000_ratings.json`. The flip itself
is what a hard cut does to a row inside the fit's own uncertainty; since the
same day such a row scores at the probability that it passes instead
(`reports/benchmark_review_stability_2026_12.md`).

Residual after part 1:

| Class | Rows | Sourced kW | Maker prints hp only | Unsourced |
|---|---|---|---|---|
| litre_sport_600_1000 | 100 | 49 | 0 | 51 |
| sport_twin_600_1300 | 71 | 0 | 0 | 71 |
| mid_twin_500_700 | 15 | 0 | 0 | 15 |
| touring | 9 | 4 | 0 | 5 |
| all | 537 | 62 | 0 | 475 |

Leads: the GSX-R 1000 2007 row's power peak is stored at 11,250 rpm, but
the Suzuki archive prints 12,000 rpm (the engine-rating gate holds it
against the 2009 row); the Ninja 1000SX's torque peak (7,300 rpm in the US
sheet its comment cites, 8,000 rpm in Motorrad & Reisen); the GSX-S1000
2021 archive block is the Japanese 110 kW against Europe's 112 kW, and the
Katana's 109 kW against the European press kit's 110 kW (the field uses
the European figures). Two rows store a power peak away from the rpm their
reads print: the Z1000SX 2011 at 10,000 rpm (reads 9,600) and the ZX-6R
2024 at 13,500 rpm (reads 13,000). A later step can carry the rated rpm
in the field so the gate holds it too.

## 6. Class pass: 600-1000 cc sport bikes, part 2a (Honda, Triumph)

Read the same way as part 1: the maker's document where one could be
reached (Honda Motor Europe press kits, Triumph's own specification pages)
and an independent second read (Motorrad & Reisen, motorcyclespecs), a
second read within 1 % accepted and noted. 27 rows now carry the field. 25
ratings move:

| Row | Stored hp | Maker kW x 1.341 | What was stored |
|---|---|---|---|
| CBR900RR 1998 | 130 | 126.2 (94.1 kW) | PS (one read's 130 PS, which its own 94.9 kW does not match) |
| CB1000 Hornet SP 2025 | 152 | 155.6 (116 kW) | the base Hornet's 152 PS |
| Daytona 675 2013 | 123 | 126.1 (94 kW) | below the 128 PS rating |
| CBR1000RR Fireblade SP 2017 | 192 | 189.1 (141 kW) | PS |
| CBR1000RR Fireblade 2004 | 172 | 169.5 (126.4 kW) | PS |
| CBR1000RR 2008 | 178 | 175.7 (131 kW) | PS |
| CBR929RR Fireblade 2000 | 152 | 149.9 (111.8 kW) | PS |
| CB1000 Hornet 2025 | 152 | 150.2 (112 kW) | PS |
| Speed Triple 1050 2005 | 129 | 127.3 (94.9 kW) | PS |
| Street Triple 765 RS 2020 | 123 | 121.4 (90.5 kW) | PS |
| CB1000R 2021 | 145 | 143.5 (107 kW) | PS |
| VFR800F Interceptor 2014 | 106 | 104.5 (77.9 kW) | PS |
| CBR650R 2019 and E-Clutch 2024 | 95, 95.2 | 93.9 (70 kW) | PS |

The other 11 moves are under 1 hp (Trident 800 113 to 114.0, Sprint ST
955i 118 to 117.3, Trident 660 80 to 80.5, Street Triple 765 R 118 to 118.4,
CBR600RR 2024 119 to 119.3, Daytona 660 93.7 to 93.9, Speed Triple 1050
2011 133 to 132.8, CB650R 94 to 93.9, RC213V-S 156.8 to 156.9, CB650F 2014
and 2017 to one decimal). The CBR 600RR 2007 and 2013 already stood at
their ratings.

Five rows stay unsourced with a reason: CBR900RR Fireblade 1992 (89.7 kW
against 92 kW, no Honda document read), CBR954RR 2002 (113 kW against
110 kW; Honda's Japanese page is the domestic bike), RC30 1988 and Daytona
955i 2002 (the same figure read as PS by one source and hp by the other,
no maker document read), and Street Triple 675 2007 (the second reads
match the French 106 ch version; the full version is 108 ch).

The CB650R 2021 now sits next to the CBR650R E-Clutch on one engine with
the torque peak 1,000 rpm apart; both are read (Honda's 2024 press kit
prints 63 Nm at 9,500 rpm for the 2024 engine, the 2021 CB650R's reads
8,500 rpm), so the engine-rating baseline records the pair with that
reason.

Effect: baselines bit-identical; part fits unchanged (37,789 with mod
section 54). The reseed changes 25 bike_models rows, 26 config and curve
rows and adds config version 1384 for the CB650F 2017, a market-split row
whose spec changed (the split patch makes a new version when it does). The
CBR1000RR 2008's library curve, a "wheel" curve that peaks at about 177 hp,
now fails the curve gate against the 175.7 hp rating (a wheel curve may not
peak above the crank rating) and the bike takes the synthetic curve; its
Sport Rider test runs on the test bike's own dyno power, so it moves
0.003 s. No bike's error moves by more than 0.03 s (CBR650R E-Clutch +0.029,
CBR650R +0.026, VFR800F +0.023). The class goes from 0.1734 s to 0.1739 s
(bias -0.0027 to -0.0013 s) and the headline from 0.2210 s to 0.2213 s over
290 runs, inside the tracker's tolerance. The benchmark review's shares
move with its fit (the Africa Twin Adventure Sports timeslip 0.52 to 0.57,
the RGV250 and Tiger 900 GT Pro estimates 0.47 and 0.48 to 0.52 each); under
the old hard cut the last two would have flipped from held to scored here.
Report `reports/acc_final_2026_12_16_honda_triumph_ratings.json`.

Residual after part 2a:

| Class | Rows | Sourced kW | Maker prints hp only | Unsourced |
|---|---|---|---|---|
| litre_sport_600_1000 | 100 | 76 | 0 | 24 |
| sport_twin_600_1300 | 71 | 0 | 0 | 71 |
| mid_twin_500_700 | 15 | 0 | 0 | 15 |
| touring | 9 | 4 | 0 | 5 |
| all | 538 | 91 | 0 | 447 |

The 24 left in the class are MV Agusta, Aprilia, BMW, Benelli, CFMoto and
QJ rows (part 2b) and the rows above whose sources disagree.

## 7. Class pass: 600-1000 cc sport bikes, part 2b (MV Agusta, Aprilia, BMW, Benelli, QJ Motor)

Read the same way: MV Agusta's own technical sheets where they could be
reached (the F3 RR MY23 and MY25 sheets, the Dragster 800 RR MY2017 and
MY21/22 sheets, the 2010 F4 sheet of 27/10/09), BMW's tables as Total
Motorcycle reprints them, and second reads from Motorrad & Reisen, motofichas,
Le Repaire des Motards, moto.it, motorcyclespecs, moto-data, 1000PS,
motorcycles.news, motorcycle.com and Visordown; a second read within 1 %
accepted and noted. 12 rows now carry the field. 11 ratings move:

| Row | Stored hp | Maker kW x 1.341 | What was stored |
|---|---|---|---|
| F4 1000 R 2010 (the 2010 F4's figures) | 186 | 183.7 (137 kW) | CV |
| RSV4 1000 2009 | 180 | 177.5 (132.4 kW) | CV |
| Tuono V4 Factory 2025 | 180 | 177.5 (132.4 kW) | CV |
| Tuono V4 1100 2021 | 175 | 172.6 (128.7 kW) | CV |
| S1000R 2021 | 165 | 162.3 (121 kW) | PS |
| F3 800 2014 | 148 | 145.9 (108.8 kW) | CV |
| F3 RR 2024 | 147 | 144.8 (108 kW) | CV |
| Brutale 800 Dragster 2016 | 140 | 138.1 (103 kW) | CV (the row's figures are the Dragster 800 RR's) |
| TNT 600i 2014 | 82 | 80.5 (60 kW) | CV |
| SRK 921 2025 | 127 | 126.1 (94 kW) | PS, rounded |
| SRK 800 RC 2023 | 123 | 123.2 (91.9 kW) | 125 PS as hp, rounded |

The Dragster 800 RR (2018-2026) already sat at 138.1 hp (103 kW); its reads
are now in the field.

The CFMoto 675SR-R stays unsourced with a reason: its rating differs by
market, 66 kW at 11,000 rpm in Motorrad & Reisen, Le Repaire des Motards and
motofichas against 70 kW at 10,250 rpm in Bennetts' UK review (70.8 kW at
11,000 rpm in motorcyclespecs), and no CFMoto document was read.

Rated rpm and torque that differ from the stored values are noted in the rows
and left for a rated-rpm pass, as in parts 1 and 2a: the F3 RR's stored
13,250 rpm is the racing kit's (MV rates the road bike at 13,000 rpm, 88 Nm
at 10,100 rpm, stored 10,600); the F4's three reads print 114 Nm at 9,500 rpm
(stored 9,200); the TNT 600i's two reads print 52 Nm at 10,500 rpm (stored
55 Nm, the later bike's figure); the Tuono V4 1100's rated rpm is printed as
11,000, 11,300 and 11,350 by three sources (stored 11,000).

Effect: baselines bit-identical; part fits unchanged (37,779 with mod section
55). The reseed changes 11 bike_models rows and their 11 config and curve
rows; no library curve changes hands. Seven scored bikes move. The four whose
Sport Rider tests carry the test bike's dyno power move by under 0.01 s, the
shape of the curve only (RSV4 -0.327 to -0.336 s, F4 -0.193 to -0.198 s, F3
800 -0.149 to -0.159 s, Tuono V4 1100 +0.032 to +0.024 s); the three scored
on tests without a dyno figure come closer (S1000R -0.057 to -0.038 s, F3 RR
-0.071 to -0.052 s, TNT 600i -0.336 to -0.272 s). The class goes from
0.1739 s to 0.1733 s (bias -0.0013 to -0.0009 s). On top of the Pulsar NS200
row (PR 334) the headline goes from 0.2202 s to 0.2201 s over 290 runs, bias
unchanged at -0.0403 s. The benchmark review's shares move with its fit by
at most 0.04 (the Africa Twin Adventure Sports timeslip 0.57 to 0.61 and the
base Africa Twin's 0.18 to 0.21, the RGV250 0.52 to 0.56, the Tiger 900 GT
Pro 0.52 to 0.48), which moves adventure from 0.2728 s to 0.2739 s and
two-stroke from 0.2888 s to 0.2891 s. Report
`reports/acc_final_2026_12_16_mv_aprilia_ratings.json`.

Residual after part 2b:

| Class | Rows | Sourced kW | Maker prints hp only | Unsourced |
|---|---|---|---|---|
| litre_sport_600_1000 | 100 | 88 | 0 | 12 |
| sport_twin_600_1300 | 71 | 0 | 0 | 71 |
| mid_twin_500_700 | 15 | 0 | 0 | 15 |
| touring | 9 | 4 | 0 | 5 |
| all | 538 | 103 | 0 | 435 |

The 12 left in the class are rows whose sources disagree or name another
market: CBR900RR 1992, CBR954RR 2002, RC30 1988, Daytona 955i 2002, Street
Triple 675 2007 (part 2a), GSX-R750 1985, GSX-S750 2015, ZX-6R 2003, ZX-7R
2000, ZX-9R 1994, Z900 2025 (part 1) and the CFMoto 675SR-R.

## 8. Class pass: sport twins 600-1300 cc, part 3a (the 26 scored rows)

The 26 twins that the headline scores were read first, the same way: makers'
documents where they could be reached (Yamaha's 2018 MT-07 factsheet, Ducati's
MY2016 Superbike catalogue, Aprilia's RS 660 sheet, KTM's 990 RC R
specification page, the Ducati sheet that mcnews.com.au prints for the
Streetfighter V2), and second reads from Motorrad & Reisen, Le Repaire des
Motards, motofichas, motorcyclespecs, Bennetts, bikesales.com.au and Total
Motorcycle; a second read within 1 % accepted and noted. moto-data.net prints
motorcyclespecs' figures with the same typos, so the two count as one read.
21 rows now carry the field. 13 ratings move:

| Row | Stored hp | Maker kW x 1.341 | What was stored |
|---|---|---|---|
| 1299 Panigale 2015 | 205 | 202.2 (150.8 kW) | CV |
| Streetfighter V2 2022 | 153 | 150.6 (112.3 kW) | CV |
| 1125R 2008 | 146 | 146.2 (109 kW) | US SAE hp, rounded |
| TL1000R 1998 | 135 | 133.2 (99.3 kW) | PS |
| 890 Duke R 2020 | 121 | 119.3 (89 kW) | PS |
| 890 Duke 2020 | 115 | 114.0 (85 kW) | PS |
| R nineT 2014 | 110 | 108.6 (81 kW) | PS |
| Tuono 660 2021 | 95 | 93.9 (70 kW) | CV |
| GSX-8S 2023 | 82 | 81.8 (61 kW) | rounded |
| SV650 2016 | 75.4 | 75.1 (56 kW) | |
| MT-07 2018 | 74 | 73.8 (55 kW) | rounded |
| Ninja 650 2020 | 68 | 67.3 (50.2 kW) | PS |
| Z650RS 2022 | 68 | 67.3 (50.2 kW) | PS |

Eight already sat at the maker's kW and now carry their reads: RS 660 2021
(73.5 kW), 959 Panigale 2016 (115.5 kW), 848 2008 (98.5 kW), 848 EVO 2011
(103 kW), 990 RC R 2025 (94 kW), YZF-R7 2022 (54 kW), CB750 Hornet 2023
(67.5 kW) and MT-07 2025 (54 kW).

Five stay unsourced, each with its reason in the list:

* 1199 Panigale 2012: 143-144 kW in both reads is 191.8-193.1 hp, which
  crosses `LITRE_SPORT_MIN_HP` (194), the line that keys the defaults.py curve
  shape for every category, and sits next to the GSX-R1000R 2026 (192.4). The
  line needs a decision before this row moves.
* 1098 2007: Motorrad & Reisen prints "160 PS ( 119 kW )" and Total Motorcycle
  119.3 kW for the 1098 S, both converting 160 as mechanical hp; 160 PS would
  be 117.7 kW, and no Ducati document was read.
* Monster 1200 2014: the bound MotoStatz test (August 2022) is a Monster
  1200 S claimed at 147 hp and 91 lb-ft, the 2017-on S (150 PS, 109.5 kW at
  9,250 rpm in Motorrad & Reisen); the row is the 2014 base bike (135 PS,
  99 kW at 8,750 rpm) and carries the later figures. It needs a split by
  rating, as the market-mismatch pass did for the T100.
* VTR1000 SP2 (RC51): motorcyclespecs prints 100 kW at 9,500 rpm and 105 Nm,
  Motorrad & Reisen 135 PS (99 kW) at 10,000 rpm and 102 Nm; no Honda document
  was read.
* 999 2003: the row runs 2003-2006 and spans the 2005 update. The 2003 bike is
  124 PS (90.5 kW at 9,500 rpm, 102 Nm at 8,000 in Motorrad & Reisen; 90.4 kW
  in motorcyclespecs) and the 2005 bike 140 PS (102.2 kW); the row carries
  140 hp at 9,750 rpm, and Sport Rider's tests of the '03 and the '05 bike,
  each with its measured wheel power, both bind to it. It needs a split by
  year.

Suzuki's digital archive prints the TL1000R at 68.4 kW (93 PS) and the
GSX-8S at 59 kW, the Japanese-market bikes; the European figures are used.
Rated rpm and torque that differ from the stored values are noted in the rows
and left for the rated-rpm pass: the 890 Duke R's torque at 7,750 rpm (stored
7,250), the TL1000R's 106 Nm at 7,500 rpm (stored 110 Nm at 7,000), the 990
RC R's 9,500 rpm and 103 Nm at 6,750 rpm in Motorrad & Reisen (stored 10,300
and 7,100).

Effect: baselines bit-identical; part fits unchanged (37,727 with mod section
57). The reseed changes 13 bike_models rows and their 13 config and curve
rows; no library curve changes hands. The 13 scored bikes move. The four whose
Sport Rider or Cycle World tests carry the test bike's dyno power move by
0.01 s or less, the shape of the curve only (1299 -0.419 to -0.429 s, R nineT
+0.280 to +0.268 s, TL1000R -0.048 to -0.058 s, 1125R +0.001 to +0.002 s); the
nine scored on tests without a dyno figure get 0.006 to 0.024 s slower (Ninja
650 +0.005 to +0.029 s, Z650RS -0.016 to +0.008 s, 890 Duke R -0.156 to
-0.134 s, Tuono 660 +0.185 to +0.207 s, Streetfighter V2 +0.100 to +0.119 s,
890 Duke -0.125 to -0.113 s, SV650 +0.347 to +0.357 s, MT-07 +0.012 to +0.019
s, GSX-8S +0.541 to +0.547 s). The class goes from 0.1749 s to 0.1759 s (bias
-0.0331 to -0.0311 s); the headline from 0.2201 s to 0.2202 s over 290 runs,
bias -0.0403 to -0.0398 s. The benchmark review's shares move with its fit by
at most 0.06 (Africa Twin Adventure Sports 0.61 to 0.55, Africa Twin 0.21 to
0.17, RGV250 0.56 to 0.51, Tiger 900 GT Pro 0.48 to 0.51, RS250 0.29 to
0.32), which moves adventure from 0.2739 s to 0.2724 s and two-stroke from
0.2891 s to 0.2887 s. Report `reports/acc_final_2026_12_16_sport_twin_ratings.json`.

Residual after part 3a:

| Class | Rows | Sourced kW | Maker prints hp only | Unsourced |
|---|---|---|---|---|
| litre_sport_600_1000 | 100 | 88 | 0 | 12 |
| sport_twin_600_1300 | 71 | 21 | 0 | 50 |
| mid_twin_500_700 | 15 | 0 | 0 | 15 |
| touring | 9 | 4 | 0 | 5 |
| all | 538 | 124 | 0 | 414 |

Of the 50 left in the class, five are the scored rows above; the other 45 are
not scored and come next (part 3b).

## 9. Class pass: sport twins 600-1300 cc, part 3b (the other 45 rows)

The remaining 45 rows of the class were read the same way: makers' documents
where they could be reached (Ducati's ducati.com and UK specification pages
and its 2018 Scrambler 1100 owner's manual, Triumph's UK and Australian
specification pages and its 2019 Speed Twin and Street Twin media kits, BMW's
UK and Irish technical data, KTM's 2023 890 SMT press kit and Australian 990
Duke page, Yamaha's 2022 Tracer 7 factsheet, Royal Enfield's EU sheet), and
second reads from Motorrad & Reisen, Le Repaire des Motards, motofichas,
moto.it, motorcyclespecs, Total Motorcycle and suzukicycles.org. Part 3a's
note that these 45 were not scored was wrong: 22 of them are (the class scores
48 bikes, 26 of them read in part 3a), and ten of those move here. 27 rows now
carry the field. 22 ratings move:

| Row | Stored hp | Maker kW x 1.341 | What was stored |
|---|---|---|---|
| RSV Mille 2001 | 138 | 125.2 (93.4 kW) | the 2004 RSV 1000 R's figure |
| 800NK 2023 | 100 | 93.9 (70 kW) | the Australian bike (74 kW) |
| Panigale V2 2020 | 155 | 152.9 (114 kW) | CV |
| 990 Duke 2024 | 123 | 121.4 (90.5 kW) | PS |
| Panigale V2 2025 | 120 | 118.0 (88 kW) | CV |
| Hypermotard 950 2019 | 114 | 112.6 (84 kW) | CV |
| Monster 937 2021 | 111 | 110.0 (82 kW) | CV |
| Monster 821 2017 | 109 | 110.5 (82.4 kW) | below the rating |
| R 12 nineT 2024 | 109 | 107.3 (80 kW) | PS |
| F 900 R 2020 | 105 | 103.3 (77 kW) | PS |
| F 900 XR 2020 | 105 | 103.3 (77 kW) | PS |
| 790 Duke 2018 | 105 | 103.3 (77 kW) | PS |
| 890 SMT 2023 | 105 | 103.3 (77 kW) | PS |
| Speed Twin 1200 RS 2024 | 105 | 103.5 (77.2 kW) | PS |
| Tuono 660 Factory 2022 | 100 | 98.6 (73.55 kW) | CV |
| Thruxton 1200 R 2016 | 97 | 95.9 (71.5 kW) | PS |
| Shiver 900 2017 | 95 | 93.9 (70 kW) | CV |
| GSX-8R 2024 | 82 | 81.8 (61 kW) | rounded |
| Bonneville T120 2016 | 80 | 78.9 (58.8 kW) | PS |
| Z650 2017 | 68.3 | 67.3 (50.2 kW) | PS |
| Speed Twin 900 2019 | 64.8 | 64.1 (47.8 kW) | |
| W800 2019 | 47.6 | 46.9 (35 kW) | PS |

Five already sat at the maker's kW and now carry their reads: RS 660 Extrema
2024 (73.5 kW), Bonneville T100 2017 (40.5 kW) and 2021 (47.8 kW), GSX-8T
2025 (61 kW) and Tracer 7 2020 (54 kW).

18 stay unsourced, each with its reason in the list:

* Six rows span a rating update and need a split by year: Tuono 1000 R 2006
  (133 PS in 2006, 139 PS in 2007; the bound Sport Rider test is a 2007 bike),
  1190 RC8 R 2009 (122.4 kW to 2010, 128.8 kW from 2011; Cycle World 2010 and
  Sport Rider 2012 tests both bind), XSR700 2018 (54.6 kW to 54 kW at Euro 5;
  the MotoStatz test is a 2022 bike), Scrambler Icon 800 2015 (75 PS to 73 PS
  at Euro 4; the row carries the 2018 figures), Speed Twin 1200 2019 (Triumph's
  2019 media kit 97 PS / 71.5 kW at 6,750 rpm, 100 PS at 7,250 from 2021;
  inSella's 2020 and 2023 tests sit one on each side) and 650NK 2023 (44.1 kW
  to 45 kW in 2024).
* Sources disagree on seven: RS 660 Factory 2025 (77.2 kW in Motorrad &
  Reisen; moto.it and motorcyclespecs print the 2021 RS 660's 73.5 kW beside
  105), 996 Biposto 1999 (81.8 kW against Total Motorcycle's 83.5 kW, which
  converts 112 as mechanical hp), Scrambler 1100 2018 (Ducati's manual prints
  63 kW but footnotes it as a roller-bench figure that homologation may not
  match; Motorrad & Reisen 61.7 kW), SV650X 2018 (Le Repaire des Motards
  76 ch, the SV650's 56 kW; Motorrad & Reisen 75 PS, 54.7 kW), the
  Interceptor 650 and Continental GT 650 2018 (47 PS printed as 35 kW and
  34.3 kW; Royal Enfield's EU sheet's 34.9 kW is the 2026 update) and the
  Commando 961 SP 2023 (Norton's 76.8 read as PS in two sources, 56.1 kW, and
  as hp in the row's own comment).
* The 700CL-X Sport 2022 has one read (Motorrad & Reisen 52 kW, against the
  stored 72.6 hp).
* Four were not read in this pass: Tesi 1D 1991, XB12R 2004, 1190RX 2014 and
  GT650R 2010.

The 800NK is the one market case: CFMoto Australia prints 74 kW (100.8 hp) at
9,000 rpm, the figure the row carried, while the European bike, the market of
inSella's test, is 70 kW (95 CV) in Le Repaire des Motards and Motorrad &
Reisen. Ducati's owner's manuals footnote that their power figure was measured
on a roller bench and that homologation figures may differ, so a gap between
Ducati's kW and Motorrad & Reisen's can be real; it is the Scrambler 1100's
reason. Rated rpm and torque that differ from the stored values are noted in
the rows and left for the rated-rpm pass: the RSV Mille's torque (97 or
103 Nm against 107), the Monster 821's (89.4 against 86 Nm), the Speed Twin
900's (Triumph 80 Nm at 3,800 rpm, stored at 5,900, power at 7,500 against
7,700), the W800's rated 6,000 rpm (stored 6,500) and the Z650's 8,500 rpm and
65.7 Nm at 7,000 (stored 8,000 and 63.8 at 6,700).

Effect: baselines bit-identical. The reseed changes 22 bike_models rows and
their 22 config and curve rows. Part fits are unchanged in number (37,728 with
mod section 58); the Bonneville T120 moves from the SuperTrapp universal
slip-on's "bikes from 80 hp" row to its "50.4-80 hp" row, the same product in
the next power band. Ten scored bikes move. Eight get closer: 800NK -0.151 to
-0.074 s, Z650 -0.417 to -0.382 s, W800 -0.315 to -0.276 s, F 900 R -0.248 to
-0.219 s, Thruxton 1200 R -0.606 to -0.585 s, Monster 937 -0.293 to -0.276 s,
Panigale V2 -0.148 to -0.133 s, RSV Mille -0.059 to -0.046 s; two drift away
by 0.02 s or less (790 Duke +0.175 to +0.194 s, GSX-8R +0.365 to +0.370 s).
The class goes from 0.1759 s to 0.1713 s (bias -0.0311 to -0.0254 s); the
headline from 0.2202 s to 0.2192 s over 290 runs, bias -0.0398 to -0.0386 s.
The benchmark review's shares move with its fit by at most 0.08 (Africa Twin
Adventure Sports 0.55 to 0.47, Africa Twin 0.17 to 0.13, RGV250 0.51 to 0.43,
RS250 0.32 to 0.27, Tiger 900 GT Pro 0.51 to 0.53, CB300F 0.89 to 0.86); no
row changes between held, weighted and full, so adventure goes from 0.2724 s
to 0.2705 s and two-stroke from 0.2887 s to 0.2883 s. Report
`reports/acc_final_2026_12_21_sport_twin_ratings_part3b.json`.

Residual after part 3b:

| Class | Rows | Sourced kW | Maker prints hp only | Unsourced |
|---|---|---|---|---|
| single_300_500 | 53 | 0 | 0 | 53 |
| entry_200_300 | 42 | 0 | 0 | 42 |
| commuter_sub150 | 41 | 2 | 0 | 39 |
| entry_150_200 | 39 | 0 | 0 | 39 |
| adventure | 35 | 0 | 0 | 35 |
| litre_sport_195p | 35 | 0 | 0 | 35 |
| mid_twin_300_500 | 24 | 0 | 0 | 24 |
| sport_twin_600_1300 | 71 | 48 | 0 | 23 |
| two_stroke | 21 | 0 | 0 | 21 |
| mid_twin_500_700 | 15 | 0 | 0 | 15 |
| cruiser_1300p | 18 | 4 | 0 | 14 |
| big_road_1100p | 17 | 4 | 0 | 13 |
| cruiser_700_1300 | 14 | 1 | 0 | 13 |
| litre_sport_600_1000 | 100 | 88 | 0 | 12 |
| touring | 9 | 4 | 0 | 5 |
| small_i4_screamer | 4 | 0 | 0 | 4 |
| all | 538 | 151 | 0 | 387 |

Of the 23 left in the class, six need a split by year and the rest need a
maker document or a third read. Next: mid twins 500-700 cc (15 rows).

## 10. Class pass: mid twins 500-700 cc

The class's 15 rows were read the same way: makers' documents where they
could be reached (Royal Enfield's technical specifications for the Bear 650
(UK), Classic 650, Shotgun 650 (Indonesia) and Super Meteor 650, Benelli's
502C and Leoncino press kits, Yamaha's 2020 Ténéré 700 factsheet, Triumph's
UK Tiger Sport 660 page), and second reads from Motorrad & Reisen,
motofichas, moto.it, soymotero and Le Repaire des Motards. Ten rows now carry
the field. Four ratings move:

| Row | Stored hp | Maker kW x 1.341 | What was stored |
|---|---|---|---|
| Tuareg 660 2022 | 79.1 | 78.9 (58.84 kW) | 59 kW, the same figure rounded |
| Bear 650 2024 | 46.0 | 46.8 (34.9 kW) | below the rating |
| Classic 650 2025 | 47.0 | 46.4 (34.6 kW) | PS |
| Leoncino 500 2018 | 47.0 | 46.9 (35 kW) | rounded |

Six already sat at the maker's kW and now carry their reads: 502C 2020
(35 kW), Vulcan S 2015 (45 kW), Shotgun 650 2024 and Super Meteor 650 2023
(34.6 kW), and the Ténéré 700 2019 and Ténéré 700 World Raid 2022 (54 kW).
The Bear 650 is the one row whose two reads differ: Royal Enfield's UK sheet
prints 47.4 PS (34.9 kW) at 7,150 rpm, Motorrad & Reisen 47 PS (34.6 kW),
within 1 %. Royal Enfield prints its torque at 5,150 rpm (stored 5,250), left
for the rated-rpm pass.

Five stay unsourced, each with its reason in the list:

* Three rows span a rating update and need a split by year: Versys 650 2015
  (69 PS, 51 kW to 2020; 67 PS, 49 kW from the 2021 Euro 5 bike; the row runs
  to 2024), V-Strom 650 2012 (69 PS to 2016, 71 PS, 52 kW from 2017; the row
  runs to 2023) and Tiger Sport 660 2022 (81 PS, 59.6 kW to 2025; the 2026
  bike is 95 PS, 69.9 kW at 11,250 rpm).
* Two have no maker kW and their sources disagree: Benda LFC 700 (Visordown
  83 bhp at 10,000 rpm for the standard tune, 1000PS 86 HP at 10,300) and
  Zontes 703F (1000PS 95 HP at 10,000 rpm, RideApart 100 hp at 9,000).

Effect: baselines bit-identical. The reseed changes four bike_models rows and
their four config and curve rows. Part fits are unchanged in number (37,263 after mod section 61);
the Tuareg 660 moves from the SuperTrapp universal slip-on's "bikes from
80 hp" row to its "50.4-80 hp" row, as the T120 did in section 9 (the band's
bound is the V85 TT's 59 kW, so 58.84 kW falls just below it). Three scored
bikes move, by 0.04 s or less: Tuareg 660 +0.408 to +0.413 s, Leoncino 500
-0.802 to -0.796 s, and Classic 650 +0.416 to +0.452 s (source weight 0.10);
the Bear 650 is not scored. The class goes from 0.3902 s to 0.3906 s (bias
-0.0668 to -0.0648 s); the headline stays at 0.2192 s over 290 runs, bias
-0.0386 to -0.0385 s. The benchmark review's shares do not change. Report
`reports/acc_final_2026_12_21_mid_twin_ratings.json`.

Residual after this pass:

| Class | Rows | Sourced kW | Maker prints hp only | Unsourced |
|---|---|---|---|---|
| single_300_500 | 53 | 0 | 0 | 53 |
| entry_200_300 | 42 | 0 | 0 | 42 |
| commuter_sub150 | 41 | 2 | 0 | 39 |
| entry_150_200 | 39 | 0 | 0 | 39 |
| adventure | 35 | 0 | 0 | 35 |
| litre_sport_195p | 35 | 0 | 0 | 35 |
| mid_twin_300_500 | 24 | 0 | 0 | 24 |
| sport_twin_600_1300 | 71 | 48 | 0 | 23 |
| two_stroke | 21 | 0 | 0 | 21 |
| cruiser_1300p | 18 | 4 | 0 | 14 |
| big_road_1100p | 17 | 4 | 0 | 13 |
| cruiser_700_1300 | 14 | 1 | 0 | 13 |
| litre_sport_600_1000 | 100 | 88 | 0 | 12 |
| mid_twin_500_700 | 15 | 10 | 0 | 5 |
| touring | 9 | 4 | 0 | 5 |
| small_i4_screamer | 4 | 0 | 0 | 4 |
| all | 538 | 161 | 0 | 377 |

The class's error is not in its ratings: they moved under 1 hp each. Its
largest misses are inSella's 0-400 m road tests (see the class note on the
validation page), which this pass does not touch. Next: the six sport-twin
and three mid-twin rows that need a split by year.

## 11. Split by year: Speed Twin 1200

The first of the rows that span a rating update. The catalog's Speed Twin 1200
ran 2019-2026 at 100 hp and 6,750 rpm, a mix of two ratings: Triumph rated
the 2019-2020 bike 97 PS (71.5 kW) at 6,750 rpm and 112 Nm at 4,950 (its
2019 media kit), the 2021 Euro 5 bike 100 PS (73.6 kW) at 7,250 rpm and
112 Nm at 4,250 (its 2021 media kit), and the 2025 bike 105 PS (77.2 kW) at
7,750 rpm (its UK specification page). Le Repaire des Motards prints the same
three generations (97 ch, 100 ch / 73,6 kW, 105 ch / 77,2 kW); Motorrad &
Reisen gives 100 PS from 2019, its 2019-2020 blocks carrying the 2021 figure.
inSella tested a 2020 bike and a 2023 bike, one on each side of the update.

The row is now three, each with its maker kW and two reads:

| Row | Rating | Torque | Mass | Scored on |
|---|---|---|---|---|
| Speed Twin 1200 (2019-2020) | 71.5 kW (95.9 hp) at 6,750 rpm | 112 Nm at 4,950 | 196 kg dry (as before) | inSella 2020 |
| Speed Twin 1200 (2021-2024) | 73.6 kW (98.7 hp) at 7,250 rpm | 112 Nm at 4,250 | 216 kg wet (Triumph) | inSella 2023 |
| Speed Twin 1200 (2025-2026) | 77.2 kW (103.5 hp) at 7,750 rpm | 112 Nm at 4,250 | 216 kg wet (Triumph) | not tested |

Gearing and chassis figures are the 2019 bike's on all three: no document
for a change was found. The split runs in `patch_2026_12_15_market_splits.py`
(first in the reseed chain), which narrows the old row in place, keeping its
id, and imports the two later rows; each new row has the old row's 61 part
fits. inSella's 2023 test, a second test of the old row until now, becomes
the 2021-2024 row's bound test.

Effect: baselines bit-identical. The 2019-2020 bike, scored on the 2020 test
alone, goes from -0.064 s (the mean of both tests) to -0.033 s; the 2021-2024
bike is -0.013 s. The class goes from 0.1713 s over 48 to 0.1671 s over 49
(bias -0.0254 to -0.0244 s); the headline from 0.2192 s over 290 to 0.2182 s
over 291, bias -0.0385 to -0.0383 s. Bike models 541 to 543, published tests
316 to 317. Report `reports/acc_final_2026_12_21_speed_twin_split.json`.

Left to split, from sections 9 and 10: Tuono 1000 R, 1190 RC8 R, XSR700,
Scrambler Icon 800, 650NK, Versys 650, V-Strom 650 and Tiger Sport 660. The
Tuono and RC8's tests carry Sport Rider's measured wheel power and weight, so
their split would move only curve shape.

## 12. Split by year: Versys 650 and V-Strom 650

Two rows from section 10 that spanned a rating change, split together.

**Versys 650.** The row ran 2015-2024 at 68.0 hp (the 69 PS figure read as
hp). Kawasaki rated the 2015-2020 bike 69 PS (51 kW) at 8,500 rpm and 64 Nm
at 7,000, and the 2021 Euro 5 bike 67 PS (49 kW) at 8,500 and 61 Nm at 7,000
(Motorrad & Reisen's year blocks; Le Repaire des Motards' 2015 fiche, 69 cv;
moto.it's 2021-24 listing, 67 CV / 49 kW). The only scored test is a 2017 one
(zeroto60times, weight 0.5).

**V-Strom 650.** The row ran 2012-2023 at 70.0 hp and 62 Nm, about the 2017
European rating. Suzuki's archive prints 49 kW at 8,800 rpm for the 2012
generation and 51 kW for 2017; Motorrad & Reisen prints 67 PS (49 kW) and
60 Nm at 6,400 for 2013-2016 and 71 PS (52 kW) for 2017-2020, 1000PS 67 PS
for 2015, and Le Repaire des Motards 71 cv for 2017-2020. Suzuki's 2012
European launch material printed 69 PS (50.7 kW), which Motorrad & Reisen's
2012 block and Le Repaire's 2012 fiche repeat; the later years' tables, which
cover the tested 2015 bikes, print 67 PS, and Suzuki's own archive 49 kW, so
the 2012-2016 row takes 49 kW. For 2017 on, Europe's 52 kW is used over the
archive's 51 kW, as for the GSX-S1000 (section 5). Both scored tests, inSella's
0-400 m and Motorcycle Consumer News' quarter mile quoted by zeroto60times,
are of 2015 bikes.

| Row | Rating | Torque | Scored on |
|---|---|---|---|
| Versys 650 (2015-2020) | 51 kW (68.4 hp) at 8,500 rpm | 64 Nm at 7,000 | zeroto60times 2017 |
| Versys 650 (2021-2024) | 49 kW (65.7 hp) at 8,500 rpm | 61 Nm at 7,000 | not tested |
| V-Strom 650 (2012-2016) | 49 kW (65.7 hp) at 8,800 rpm | 60 Nm at 6,400 | inSella 2015, MCN 2015 |
| V-Strom 650 (2017-2023) | 52 kW (69.7 hp) at 8,800 rpm | 62 Nm at 6,500 | not tested |

Gearing, mass and chassis figures are the earlier bikes' on all four. The
split runs in `patch_2026_12_15_market_splits.py`, as in section 11; each new
row has its old row's part fits (37,380 to 37,506). Akrapovic's full-system
table for the "Versys 650 (2020 on)" now takes in the 2021-2024 row, so the
mod catalog's twin / triple full-system line (`TWIN_TRIPLE_FULL_MIN_HP`,
the catalog power of the smallest bike tested) moves from 67.3 to 65.7 hp,
agreed with the mod audit; the class lists do not change.

Effect: baselines bit-identical. The V-Strom 650 2012-2016 row, 6 % less
powerful, goes from 0.21 s to 0.40 s slow on the mean of its two tests; the
Versys 650 from -0.072 s to -0.085 s. The class goes from 0.3906 s to 0.4087 s
over 10 (bias -0.0648 to -0.0484 s); the headline from 0.2182 s to 0.2188 s
over 291, bias -0.0383 to -0.0378 s (recorded with ALLOW_REGRESSION: the dip
comes from the maker figure). Bike models 543 to 545. Report
`reports/acc_final_2026_12_21_versys_vstrom_split.json`.

The V-Strom's slow miss is not its rating: inSella's road tests run slow of
the simulation for the Tuareg 660 and Ténéré 700 too (section 10). Left to
split: Tuono 1000 R, 1190 RC8 R, XSR700, Scrambler Icon 800, 650NK and Tiger
Sport 660.

## 13. Split by year: Monster 1200

From section 8's unsourced list: the row was named for the 2014 base bike but
carried the 2017 bike's figures, and its one test is of a 2017-on bike.
Ducati rated the 2014-2016 Monster 1200 135 PS (99 kW) at 8,750 rpm and
118 Nm at 7,250 (the 1200 S 145 PS), and the 2017 Euro 4 update 150 hp
(110.3 kW) at 9,250 rpm and 126.2 Nm at 7,750 for the 1200 and the 1200 S
alike (Ducati's specification page; Motorrad & Reisen's 2019 block, 109.5 kW;
motorcycle.com and MCNews for 2017). Motorrad & Reisen's 2017-2018 blocks
repeat the 2014 figures and are not used. Ducati also prints 108 kW (147 hp)
and 124 Nm, the claim MotoStatz quotes for its test bike, for years not
found; that is 2 % below the 110.3 kW used.

| Row | Rating | Torque | Mass | Scored on |
|---|---|---|---|---|
| Monster 1200 (2014-2016) | 99 kW (132.8 hp) at 8,750 rpm | 118 Nm at 7,250 | 215.5 kg (Sport Rider's 2014 1200 S, as before) | not tested |
| Monster 1200 (2017-2021) | 110.3 kW (147.9 hp) at 9,250 rpm | 126.2 Nm at 7,750 | 211 kg wet (2017 1200 S: motorcycle.com, Le Repaire des Motards) | MotoStatz |

Ducati's MY17 gearbox and sprocket document (`sourced_gearing.py`) applies to
the 2017 row; the 2014-2016 row keeps it too, as it had before the split. The
MotoStatz benchmark now names 2017, and the Termignoni full system's fit
check (mod audit section 60, a dealer page with no years) lists both rows.
The new row has the old row's 61 part fits (37,508 to 37,569 on main with mod section 65).

Effect: baselines bit-identical. The Monster 1200 goes from 0.033 s to
0.056 s quick (4.5 kg lighter, 2 hp less, 2 Nm more). The class goes from
0.1671 s to 0.1676 s over 49 (bias -0.0244 to -0.0249 s); the headline from
0.2188 s to 0.2189 s over 291, bias -0.0378 to -0.0379 s. Bike models 545 to
546. Report `reports/acc_final_2026_12_21_monster_1200_split.json`.

## 14. Split by year: XSR700

From section 9's split list, checked against the coordinator's test: a split
is worth it only where a scored test uses the catalog rating. MotoStatz's
XSR700 test (2022 bike, best of several Dragy runs) carries no measured wheel
power, so it does. The row ran 2018-2024 at 74.8 hp at 9,000 rpm and 68 Nm,
Yamaha's 2018-2020 rating with the PS read as hp. Yamaha Motor Europe's
factsheets print 55.0 kW (74.8 PS) at 9,000 rpm and 68.0 Nm at 6,500 for 2020
and 54.0 kW (73.4 PS) at 8,750 and 67.0 Nm at 6,500 for 2022 (the Euro 5 bike
from 2021); Motorrad & Reisen gives 74,8 PS (54,6 kW) for 2017-2018 and 73 PS
(54 kW) for 2021-2023.

| Row | Rating | Torque | Scored on |
|---|---|---|---|
| XSR700 (2018-2020) | 55.0 kW (73.8 hp) at 9,000 rpm | 68.0 Nm at 6,500 | not tested |
| XSR700 (2021-2024) | 54.0 kW (72.4 hp) at 8,750 rpm | 67.0 Nm at 6,500 | MotoStatz 2022 |

Yamaha's gearing (Japan's 2020 RM22J and 2022 RM41J press releases) and red
zone (2021 US and 2015 European owner's manuals) documents already covered
both generations; both rows carry them. Mass and chassis figures are the
2018 bike's on both. The new row has the old row's part fits (37,566 to
37,625 on main with mod section 66). Scrambler Icon 800, Tiger Sport 660 and 650NK, the other split
candidates, have no scored test and stay as leads.

Effect: baselines bit-identical. The XSR700 goes from 0.050 s quick to
0.026 s slow. The class goes from 0.1676 s to 0.1671 s over 49 (bias -0.0249
to -0.0232 s); the headline from 0.2189 s to 0.2188 s over 291, bias -0.0379
to -0.0376 s. Bike models 546 to 547. Report
`reports/acc_final_2026_12_21_xsr700_split.json`.



## 15. The rows still "not read yet" on scored bikes (24 December 2026)

The owner had three reading tasks done outside the repository (two reads of
each maker rating, with quotes and links): the scored rows under 500 cc, the
scored rows from 500 cc, and the rows earlier passes had left open because
their sources disagreed. The rules were the ones above: the maker's static
figure, the rating of the model year and market the scored test rode, two
sources from different publishers. 121 more rows now carry the field; 251 of
544 are still unsourced, 218 of them never read and nearly all unscored.
Power and torque speeds were corrected where the same documents print them.

73 ratings moved, 39 of them by about 1 % or more:

| Row | Stored hp | Now | Scored error |
|---|---|---|---|
| Kawasaki ZX-9R Ninja 1994 | 147.0 | 136.8 | +0.241 -> +0.213 s |
| Honda RC30 (VFR750R) 1988 | 118.0 | 110.0 | -0.854 -> -0.738 s |
| Kawasaki Z400 2019 | 45.0 | 46.9 | +0.225 -> +0.115 s |
| Yamaha YZF-R15 V2 2011 | 17.0 | 16.4 | -0.293 -> -0.298 s |
| Honda CBR954RR Fireblade 2002 | 154.0 | 148.9 | +0.045 -> +0.030 s |
| KTM Duke 200 2017 | 24.7 | 25.5 | +0.159 -> +0.015 s |
| Kawasaki Ninja ZX-6R 2003 | 120.0 | 116.7 | +0.058 -> +0.057 s |
| Indian FTR 1200 S 2019 | 123.0 | 120.0 | -0.182 -> -0.144 s |
| Kawasaki 750 H2 Mach IV 1972 | 74.0 | 72.4 | -0.086 -> -0.024 s |
| Harley-Davidson V-Rod Muscle 2009 | 122.0 | 119.3 | -0.268 -> -0.185 s |
| Yamaha RD350 1973 | 39.0 | 38.2 | -0.003 -> +0.090 s |
| Suzuki RGV250 Gamma 1991 | 62.0 | 60.7 | +0.584 -> +0.765 s |
| Honda CL500 2023 | 47.0 | 46.0 | -0.279 -> -0.193 s |
| TVS Apache RR 310 2018 | 34.2 | 33.5 | +0.020 -> +0.066 s |
| Harley-Davidson Nightster 2022 | 90.0 | 88.5 | -0.046 -> -0.073 s |
| Ducati Scrambler 1100 2018 | 86.0 | 84.5 | +0.062 -> +0.106 s |
| Bajaj Pulsar NS200 2012 | 23.5 | 23.1 | -0.070 -> -0.114 s |
| Honda CBR900RR Fireblade 1992 | 124.0 | 122.0 | +0.131 -> +0.115 s |
| Honda CB300F 2022 | 24.5 | 24.1 | +1.124 -> +1.195 s |
| Ducati 1199 Panigale 2012 | 195.0 | 191.8 | -0.006 -> +0.016 s |
| Bajaj Pulsar N250 2021 | 24.5 | 24.1 | +1.114 -> +1.182 s |
| Bajaj Pulsar F250 2021 | 24.5 | 24.1 | +1.495 -> +1.563 s |
| Suzuki Gixxer SF 250 2019 | 26.5 | 26.1 | -0.444 -> -0.479 s |
| Suzuki Gixxer 250 2019 | 26.5 | 26.1 | +0.048 -> +0.016 s |
| Royal Enfield Meteor 350 2020 | 20.2 | 19.9 | -0.029 -> +0.041 s |
| Royal Enfield Hunter 350 2022 | 20.2 | 19.9 | -0.271 -> -0.203 s |
| Royal Enfield Classic 350 2021 | 20.2 | 19.9 | not scored |
| Bajaj Dominar 400 2019 | 40.0 | 39.4 | not scored |
| BMW G310GS 2017 | 34.0 | 33.5 | -0.481 -> -0.433 s |
| Aprilia RS 457 2024 | 47.6 | 46.9 | -0.089 -> -0.048 s |
| Yamaha MT-03 2020 | 42.0 | 41.4 | -0.057 -> -0.017 s |
| Kawasaki Versys 1000 SE 2022 | 120.0 | 118.3 | not scored |
| Kawasaki Versys 1000 2019 | 120.0 | 118.3 | not scored |
| BMW R 1250 GS 2019 | 136.0 | 134.1 | -0.118 -> -0.101 s |
| Benelli 302R 2017 | 38.0 | 37.5 | -0.676 -> -0.596 s |
| Royal Enfield Himalayan 411 2016 | 24.3 | 24.0 | -0.374 -> -0.354 s |
| KTM RC 390 2022 | 43.4 | 42.9 | +0.607 -> +0.643 s |
| Kawasaki Ninja ZX-7R 2000 | 122.0 | 120.7 | +0.058 -> +0.106 s |
| Kawasaki Ninja 300 2013 | 38.5 | 38.9 | +0.059 -> +0.075 s |

(Error is simulated minus published time. The rows that already carry the
test bike's own dyno power move only through the shape of their curve.)

### Choices worth knowing

- **GSX-R1000 2017 stays at 148.6 kW.** Suzuki contradicts itself: the
  European launch figure is 148.6 kW (202 PS), its digital library prints
  145 kW (197 PS). The European press figure is the catalog's rule (section 5).
- **1199 Panigale: 143 kW (191.8 hp), was 195.** Sections 8 and 9 left it
  alone because it falls under the 194 hp line that picks the litre-sport
  curve shape. Measured, that is worth 0.02 s (0.006 s quick to 0.016 s slow),
  so the rating is applied and the line stays where it was.
- **RC30: 82 kW at 11,000 rpm, was 118 hp.** The kW is MOTORRAD's; Honda
  prints 112 CV. Honda's 7.1 kgm of torque is less than 82 kW needs at that
  speed, so the stored torque stays.
- **Z400: 35 kW.** The MotoStatz test names the 48 hp type; the European A2
  type is 33.4 kW.
- **Duke 200: 19 kW**, the export bike the test rode; KTM India prints 25 PS.
- **CB 300R, CL500, 450MT, FTR 1200 S and the Royal Enfield 350s** take the
  rating of the market their test was run in.
- Where two model years differ by less than 2 % the row keeps the year its
  test rode and a `note` in the field says so. Above 2 % the row needs a split
  by year; those 17 rows are listed in `rated_power_unsourced.json` and are
  the next step.

### Weak reads

Fifteen of the sourced rows rest on a weaker pair than the rule wants: no
maker document with a kW figure (two databases, or the Dutch vehicle
register), or a second read that repeats the maker's text. They carry a
`weak` note in the field and `scripts/check_rated_power.py` prints how many
there are, so a better document can replace them. The register is cited by
name only, because its pages are keyed by licence plate.

### Left open

- **GSX-R 750 1985:** two market versions (74 kW in central Europe, about
  105 bhp for Canada and most of Europe); the test does not say which it rode.
- **Ninja 400:** Canada 36 kW, Europe 33.4 kW, Japan 35 kW, one read each for
  the test bike's market.
- **RS250:** 41 kW and 40 kW in Germany, 47 to 52 kW elsewhere.
- **YZF-R15M:** the row is the Indian bike and both reads are Indonesian.

### Effect

Baselines are bit-identical. The headline goes from 0.2227 s to 0.2207 s over
290, bias -0.0353 to -0.0344 s. By class: entry 150-200 0.2875 to 0.2729,
cruisers 700-1300 0.2838 to 0.2734, 300-500 cc twins 0.2848 to 0.2751,
300-500 cc singles 0.3571 to 0.3521, 200-300 cc 0.1721 to 0.1675, two-strokes
0.2883 to 0.2944, litre sport 600-1000 0.1788 to 0.1778, sport twins 0.1738
to 0.1741. The two-strokes get worse: the RGV250 goes from 0.58 s to 0.77 s
slow, because its rated speed (and with it the tuned speed of its synthetic
curve) is 11,000 rpm, not 10,500, and its weight in the score is small. The
FTR 1200 S's drag area, fitted to its MotoStatz trap at 123 hp, was refitted
at 120 hp (0.532 to 0.502 m2). The JL chamber row for the RD350 is capped at
a fixed share of its smallest bike's rating and follows it (+8.63 to
+8.45 hp). The surrogate was retrained (v2.64), because 99 of 547 bikes had moved since v2.63. Report
`reports/acc_final_2026_12_24_rated_power.json`.

## 16. Split by year: the twenty rows section 15 left (24 December 2026)

Section 15 left rows whose maker changed the rating inside the row's years by
more than 2 %, and the gearing reads of the same day added two whose gearbox
changed (FJR1300, five gears to six in 2016) or whose engine did (GSX-R750,
K5 and K6). Twenty rows are now 42. The old row keeps its id and the first
generation's years; `scripts/patch_2026_12_15_market_splits.py` adds the rest.
The catalog has 569 bikes (547 before) on 566 specs.

| Bike | Generations and rating in hp (kW x 1.341) |
|---|---|
| BMW S1000XR | 2020-2023 162.3; 2024-2026 167.6 |
| Moto Guzzi V85 TT | 2019-2020 79.1; 2021-2023 75.1; 2024-2026 78.9 |
| Triumph Tiger 900 Rally | 2020-2023 93.9; Rally Pro 2024-2026 106.6 |
| Ducati Streetfighter V4S | 2024 205.2; 2025 211.1 |
| Kawasaki Ninja H2 | 2015-2016 197.4; 2017-2018 202.2; 2019-2023 228.0 |
| Suzuki SV650X | 2018-2020 75.1; 2021-2024 72.4 |
| Suzuki GSX-S750 | 2015-2016 104.6 (the GSR750 engine); 2017-2021 112.6 |
| Aprilia Tuono 1000 R | 2006 131.4; 2007-2010 136.8 |
| Ducati 999 | 2003-2004 122.0; 2005-2006 138.1 |
| KTM 1190 RC8 R | 2009-2010 167.6; 2011-2013 173.0 |
| Husqvarna 701 Supermoto | 2016 65.7; 2017-2023 73.8 |
| KTM 390 Adventure | 2020-2024 42.9; 2025-2026 44.3 |
| KTM 690 Duke R | 2012-2015 69.1; 2016-2017 73.8 |
| Bajaj Pulsar NS400Z | 2024 39.5; 2025-2026 42.4 |
| Hero Xpulse 200 | 2019 18.1; 2020-2021 17.8; 200 4V 2022-2025 18.9 |
| Hero XPulse 200T | 2021-2022 17.8; 200T 4V 2023-2026 18.9 |
| Bajaj Pulsar NS 200 | now ends in 2020, where the BS VI row starts |
| Ducati Panigale V4R | 2019-2022 217.2; 2023-2025 215.1 |
| Suzuki GSX-R750 | K5 2005 145.9; K6 2006-2007 147.9 |
| Yamaha FJR1300 | 2013-2015 144.2, five gears; 2016-2022 144.2, six gears |

**Tests follow the bike they rode.** The 2005 999 (Sport Rider 7/05), the 2012
RC8 R (9/12) and the 2006 GSX-R750 (12/06, with Motorcyclist 6/06 as its second
test) were second tests of the older row and now score rows of their own. The
2007 Tuono and the 2018 701 Supermoto tests move to the later row. The two
XPulse estimates come from a road test of the 4V bike and move with it; the
reviewer holds both, as before. Scored bikes: 290 to 293.

| Test | Before | Now |
|---|---|---|
| Ducati 999, 2003 | +0.064 (with the 2005 test) | +0.170 s |
| Ducati 999, 2005 | on the 2003 row | -0.129 s |
| KTM 1190 RC8 R, 2010 | -0.085 (with the 2012 test) | -0.015 s |
| KTM 1190 RC8 R, 2012 | on the 2009 row | -0.191 s |
| GSX-R750, 2004-2005 | -0.096 (with the 2006 tests) | +0.052 s |
| GSX-R750, 2006 | on the K5 row | -0.161 s |
| Aprilia Tuono 1000 R, 2007 | -0.081 | -0.120 s |

These tests carry the test bike's own dyno power, so the new rating moves only
the shape of the curve (and the gearing, for the GSX-R750).

**Parts.** The bike-named parts data (`fit_checks.py`, `named_fitment.py`,
`maker_lines*.py` and their evidence files) names the new rows. Where a maker's
page was on file and lists years, the new rows follow it: Akrapovič's slip-on
drops the 2015-2016 GSX-S750, Two Brothers' drops the K6 and LeoVince's lists
the K6. Everywhere else a new generation keeps the old row's fits, which no
page was read again for: a lead for the parts work.

**Other corrections in the same change.** The 2011 GSX-R750's power peak is at
13,200 rpm, as the Suzuki archive read on that row prints (12,800 was stored).
The RSV4 1100 Factory of 2025 loses its unsourced 168 kg dry weight; Aprilia
prints 204 kg wet. The Apache RTR 310 is a naked and the GSX-S1000GT a sport
tourer in the specs too, and the 990 RC R a sport bike in the database (audit
item D10). The V-Rod Muscle's two labels are left as they were.

**Still open.** The Rocket 3 Storm R's rev limit, a split of the Yezdi
Adventure, and the 990 RC R's year: KTM sells it as a 2026 model.

## 17. Follow-up: Classic 350 trims, Pulsar NS 200, RC30, V85 Strada (24 December 2026)

Leads from the measured tests (`reports/duet_measured_tests_2026_12.md`
section 8) that turned out to be catalog data.

**Classic 350 Halcyon and Goan Classic 350.** Both are Classic 350s, yet ran
0.6 s quicker. The gearbox and weight agreed; the drag area did not (0.84 x
0.42 m² against 0.92 x 0.60), nor did the engine: 78 x 72 mm at 9.2:1 is not
this one. Royal Enfield's Classic 350 sheet (India) and Goan Classic 350 sheet
(UK) both print 72 x 85.8 mm, 9.5:1, 14.87 kW at 6,100 rpm and 27 Nm at
4,000 rpm. Both rows carry those figures and the Classic 350's drag area. The
Halcyon also takes the Classic's 1,390 mm wheelbase and 120/80-18 rear tyre;
the Goan keeps its 130/90-16 (Royal Enfield India). All three now run within
0.03 s of each other, and the two trims score OtoRider's 2022 test of the
Classic 350, which counts once between them.

**Pulsar NS 200 (2017-2020).** The widest miss of the new tests: ZigWheels'
VBox test of February 2017 is 18.35 s at 112.9 km/h. The rating holds:
ZigWheels itself prints 23.52 PS at 9,500 rpm and 18.3 Nm at 8,000 rpm. So does
the gearbox, from the Malaysian owner's manual. What did not hold was the
rest of the row. The bike is the 2012 one relaunched, with a carburettor
(ZigWheels) and 72 x 49 mm at 11:1 (Bajaj's owner's manual), and had been
stored with injection, 66 x 57.3 mm and a drag area 15 % smaller than the 2012
row's. With the 2012 bike's drag area the miss falls from 1.34 to 1.17 s. The
rest stays as a recorded miss: Otomotif's test of the 2012 bike is matched to
0.02 s, and the two tests are 1 s apart on the same engine. The Pulsar RS 200
had the same wrong bore and stroke (Bajaj prints 72 x 49 mm for it too).

**Honda RC30.** Honda's release of 24 July 1987 prints 120/70-17 and 170/60R18
tyres, a 1,410 mm wheelbase and carburettors; the row had 16-inch tyres, a
rear wheel 7 % too small. The bike runs 0.04 s slower, 0.90 s quick of its two
Cycle World tests. What is left is the start: Cycle World (June 1990) blames
"the roadracing gearbox's ultra-tall first gear, which is taller than second
gear on most other bikes".

**Moto Guzzi V85 TT (2024-2026).** inSella timed the 2024 V85 Strada at 12.8 s
over 400 m. It is the road version of the same bike: Moto Guzzi's 2024 table,
as Total Motorcycle prints it, has one engine line (58.8 kW at 7,750 rpm,
83 Nm at 5,100 rpm), one set of gears and one tyre size for both, and 226
against 230 kg. It scores the V85 TT as a platform row (weight 0.5); the
simulation is 0.06 s slow. The same table prints the six tooth pairs of the
2019 manual, so the 2024 gearbox is no longer an assumption.

**Not changed.** The Kawasaki 750 H2 stays one row. Later bikes are rated 71 PS
instead of 74, but the sources put the change in 1973, 1974 or 1975 and no
Kawasaki document was found; Cycle World's March 1975 test (13.06 s) stays
recorded and unscored.

Headline 0.2411 s over 297 to 0.2399 s over 300, bias -0.0495 to -0.0485 s.
Adventure 0.2446 to 0.2380, entry 150-200 0.3871 to 0.3670, litre sport
600-1000 0.1865 to 0.1861, singles 300-500 0.4011 to 0.4008. Baselines
bit-identical. Report: `reports/acc_final_2026_12_24_followup.json`.

## 18. Duet's January ratings (2 January 2027)

Claude Duet read the maker's rating for 36 scored rows (round 2 task 2-7a).
31 rows now carry a `rated_power` field; the 18 where the stored figure was a
PS number, a launch figure or another market's moved:

| Bike | Was | Now | Why |
|---|---|---|---|
| Kawasaki Ninja 400 2018 | 48.3 hp | 44.8 hp (33.4 kW) | Canada's 36 kW; the scored test is inSella's Italian bike |
| CFMoto 675SR-R | 95 hp | 88.5 hp (66 kW), 68 Nm | fits no market; CFMoto UK and Germany print 66 kW, Australia 70 |
| Honda CBR250RR 2017 | 36.3 hp | 38.2 hp (28.5 kW), 23.3 Nm at 11,000 | the launch figure, later replaced by Honda's corrected rating |
| Honda CB150R StreetFire | 16.0 | 16.6 (12.4 kW) | Astra Honda |
| Fat Bob 114 | 94 hp, 160 Nm | 92.5 hp (69 kW), 155 Nm | the European rating beside the North American torque |
| Indian Challenger | 122 hp, 173.6 Nm | 120.8 hp (90.1 kW), 178 Nm | Indian's EMEA release, as the Italian test |
| Aprilia RS 660 Factory | 105 hp at 10,500 | 103.5 hp (77.2 kW) at 10,400, torque at 8,400 | PS figure |
| Tiger 900 GT Pro, ZRX1200R, CBR150R, Sonic 150R, Y15ZR, YZF-R3, Street Triple 675, 996 Biposto, ZX-25R | PS figure | maker kW | the same fix as sections 5-16 |
| Honda NSR250R SP 1990 | 45.0 hp, 38 Nm | 44.4 hp (45 PS, Honda prints PS only), 36.3 Nm | 3.7 kgm = 36.3 Nm |

Agreeing rows given the field: Africa Twin Adventure Sports, CBR1100XX 1997
(PS only), ZX-12R, Hayabusa 2021 and 25th Anniversary, Raider R150 Fi,
CBR250RR SP, RR Mono, YZF-R25, RSV4 1100 Factory 2025, H2 SX, Brutale 1000 RR
Assen, Tuono 457, YZF-R15 V3 (19.04 to 19.0; it runs on a measured curve).

**Market and year notes kept in the field, not split:** Africa Twin AS torque
112 Nm from 2024; H2 SX torque peak 8,500 rpm from 2022; ZX-25R 34.5 kW from
2025; CBR250RR SP 31 kW from September 2022; R15 V3 Indian BS6 bike 18.6 PS;
Challenger PowerPlus 112 from 2025 (no Indian kW read). Fat Bob 114 and ZX-25R
are marked weak (reprints of the maker's tables).

**Still unsourced, reasons rewritten:** GSX-R750 1985 (Suzuki's export
leaflet prints 73.6 kW, 100 PS; the stronger North American bike has no Suzuki
document; stored 108 hp had no support and is now Cycle World's 105 bhp for the
scored Canadian-spec test), RG500 (export 70 kW only in Bennetts and
Motorrad & Reisen), VMAX 1200 (full power only in Webike and Motorrad &
Reisen), RS250 (no Aprilia figure), YZF-R15M (the row is the Indian bike,
13.5 kW; the scored GridOto test is the Indonesian one, 14.3 kW).

**Kawasaki 750 H2.** Kawasaki's own 1973 H2A and 1974 H2B brochures print
71 hp, so the change came with the 1973 bike. The row stays at the 1972
figure, as both scored tests; splitting off 1973-1975 would let Cycle World's
March 1975 test score.

Headline 0.2229 s to 0.2222 s over 309 bikes (on top of the January measured
tests) with the gearing of `reports/gearing_sourcing_2026_12.md` batch 23.
Entry 200-300 0.2324 to 0.2546 s (the CBR250RR's corrected rating), commuter
0.3290 to 0.3178, mid twins 300-500 0.3176 to 0.3190, two-strokes 0.2110 to
0.1990, litre sport 600-1000 0.1787 to 0.1755, cruiser 1300+ 0.2018 to 0.1888.
The Ninja 400 moves from 0.20 s to 0.11 s quick on the mean of its tests. Report: `reports/acc_final_2027_01_02_gearing_ratings.json`.
