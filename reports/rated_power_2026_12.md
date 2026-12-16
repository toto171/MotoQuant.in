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
