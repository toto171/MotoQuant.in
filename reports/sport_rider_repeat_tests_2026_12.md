# Repeat Sport Rider tests of sport bikes (December 2026)

15 December 2026. Third batch from Sport Rider's archive table, after
`reports/sport_rider_second_tests_2026_12.md` (PR 218) and
`reports/sport_rider_sport_bikes_2026_12.md` (PR 221), on the same recipe. 42
`SECOND_TESTS` rows in `scripts/validation_sweep.py`, conditions in
`scripts/benchmark_conditions.json`, guard `tests/test_sport_rider_second_tests.py`
(all three batches, 72 rows). Sweep report
`reports/acc_final_2026_12_15_sport_repeats.json`.

## What was added

Every row of the table (transcribed twice, both reads agreeing) for a sport bike
that already had one measured strip test, where the row is the same model in
the catalog entry's model years, a separate pass from those already listed, and
has a dyno row for its issue. Each is simulated at the venue of its issue and at
the test bike's full-tank scale weight and dyno power.

| Catalog bike | Sport Rider tests added |
|---|---|
| GSX-R 600 2006-07 / 2008-10 | '07 5/07; '09 6/09 |
| GSX-R 1000 2001-02 / 2003-04 / 2007-08 | '02 8/02; '04 6/04; '08 6/08 |
| GSX-R750 K5 2005-06 | '06 12/06 |
| TL1000R 1998-2003 | '98 10/98 |
| YZF-R1 2007-08 / 2009-14 | '07 3/07; '10 6/10, '12 9/12 |
| YZF-R6 5SL 2003-05 / 2006-07 | '03 6/03, '04 8/04; '06 7/06 |
| YZF-R6 13S 2008-16 | '08 4/08 and 7/08, '10 8/10, '13 8/13 |
| FZ1 Fazer 2006-15 | '11 8/11 |
| CBR 1000RR 2004-07 / 2008-12 | '05 5/05, '07 7/07; '09 8/09, '10 6/10, '12 9/12 |
| CBR 600RR 2007-12 / 2013-20 | '08 7/08, '09 6/09, '11 8/11; '13 8/13 |
| CBR954RR 2002-03 | '02 8/02 |
| RC51 2002-06 | '05 7/05 |
| ZX-6R 2003-04 / 2009-12 | '04 8/04; '10 10/10, '11 8/11 |
| ZX-9R 1994-97 / 2000-03 | '97 10/97; '02 8/02 |
| ZX-10R 2004-05 / 2006-07 / 2008-10 / 2011-15 | '05 5/05; '07 7/07; '09 8/09, '10 6/10; '12 9/12 |
| Ninja 1000 2011-19 | '15 1/16 |
| 848 EVO 2008-13 | 848 '08 7/08 |
| 999 2003-06 | '05 7/05 |

One test bike carries only its power (YZF-R6 4/08: 428 lb wet and 420 lb tank
empty, 3.6 kg apart, less than a full tank).

**Left out:** variants the catalog does not carry (YZF-R1 LE, YZF-R6S,
CBR600RR C-ABS, RSV Mille R and R Factory, 848 EVO Corse SE, 1199 Panigale R,
Monster 1200 S, 1098S, 1098R, Daytona 675R, and the R1M's test on the R1);
rows with no dyno row for their issue (YZF-R1 '05 5/06, YZF-R6 '09 06/09,
Z 1000 ABS '14, RC8R '12); the CBR954RR 6/02 row, which prints the same trap
speed to 0.01 mph as the 8/02 row and whose dyno row is misprinted, so it may be
the same pass; and the YZF-R1 '07 cell printed again under "3/07, 7/07".

A test fixture in `tests/test_benchmark_conditions.py` used the 2007-08
GSX-R1000 as a one-test bike; it now has two, so the fixture uses the 2009-11
GSX-R1000 instead.

## Result

No sim changed. Headline 0.2172 s over 259 bikes (main after PR 221) →
**0.2164 s over 259** (bias −0.0031 → −0.0021 s); within 0.10 s 78 → 77, within
0.20 s 141. Stated-conditions tests 130 → 172; bikes with several measured
tests 30 → 54. Recorded with `ALLOW_REGRESSION` for a +0.0004 s move in
600-1000 sport.

| Class | Error before | Error after | Bias after | Floor | Gap |
|---|---|---|---|---|---|
| 600-1000 sport | 0.163 | 0.164 | +0.041 | 0.108 | +0.05 |
| Sport twins | 0.139 | **0.136** | +0.006 | 0.124 | +0.01 |
| Litre ≥195 hp | 0.200 | **0.195** | −0.076 | 0.123 | +0.08 |

**Pass noise** went from 0.190 s over 58 pairs to **0.163 s over 125 pairs**:
Sport Rider's repeat tests of one model are closer to each other than the
cross-magazine pairs were, so every class floor fell by 0.02 to 0.035 s and
every gap grew by as much. The sport twins are no longer inside their floor
(gap +0.01). The floor is now measured mostly on Sport Rider pairs, so it is
closer to one magazine's session-to-session spread than to the spread between
magazines.

## What the repeat tests show

Per bike, the mean over its tests (sim minus test, s):

- **2004-2010 litre fours run slow with a low trap.** CBR1000RR 2008-12
  +0.30 (four tests, trap −1 to −14 km/h), ZX-10R 2008-10 +0.22 (trap −3 to
  −10), GSX-R1000 2007-08 +0.33 (trap −8 on both), YZF-R1 2007-08 +0.25
  (−7, −9), CBR1000RR 2004-07 +0.20, ZX-9R 1994-97 +0.26. All are at the test
  bike's own scale weight and dyno power, so the shortfall is power at speed or
  drag. A chassis dyno does not see ram-air pressure, which all of these bikes
  use: a lead for the top-end lane.
- **The 600s scatter both ways** by up to 0.2 s with the trap close (YZF-R6
  13S +0.02 over five tests; CBR600RR 2007-12 +0.12; ZX-6R 2009-12 +0.16;
  YZF-R6 2006-07 −0.18).
- **Later tests of a model often run slower than the earlier ones** (YZF-R1
  '12 10.51 s against '09-'10 9.82 s; CBR1000RR '12 10.20 against '10 9.67;
  ZX-10R '12 10.33 against '11 10.08): from 2011 Sport Rider ran at lower,
  hotter tracks and printed passes as run. The venue profile models the
  altitude change but not the track surface.
- Twins: the 999 moves from +0.27 to +0.09 s and the TL1000R to −0.01 s.

## Next

The sport classes are at or near their floor, so further rows there mostly
tighten the floor estimate. The lane goes back to the classes with the largest
gaps: entry 150-200, entry 200-300, two-strokes, cruisers, commuters and
small fours, and the question of scoring 0-100 km/h, 60 ft or 1/8 mile where a
good source prints no quarter mile.
