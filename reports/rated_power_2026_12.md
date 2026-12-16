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
