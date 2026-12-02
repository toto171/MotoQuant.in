# Benchmark source check: do the rows say what their source says

1 December 2026. Follows `reports/benchmark_review_2026_12.md`, which checked
the estimates and owner runs against the measured tests. This report checks
the measured rows against the page they cite. No simulated time changes in
this work. What changes is what 21 benchmark rows say.

## What was checked

Sport Rider's performance archive is one page:
<https://www.cycleworld.com/sport-rider/tech/sportbike-performance-numbers/>.
It lists every bike the magazine tested from 1996 to 2017 with the issue,
the quarter-mile time and the finish-line speed. 53 benchmark rows name
Sport Rider. Each was compared with the archive. The archive was read twice
by two independent readers, and the two reads agree on every row used here.

## What was found

**35 rows match it.** They carry the archive's time, and its speed
converted to km/h. All but three of them name the archive page in their
label.

**14 rows labelled only "Sport Rider" and a year are not the published
tests.** Their values are round (10.00, 10.20, 10.30) and differ from the
archive by up to 0.47 s. One of the fourteen, the Triumph Speed Triple, is
right. Eleven of the other thirteen are below, with three more Sport Rider
rows that were also off; the last two cite tests that do not exist.

| Bike | Row before | Sport Rider archive | Sim | Sim minus row, before | after |
|---|---|---|---|---|---|
| Suzuki GSX-R 1000 (2007) | 10.00 s @ 239 km/h | 9.741 s @ 240.3 km/h (7/07) | 10.12 s | +0.12 s | +0.38 s |
| Suzuki GSX-R 1000 (2009) | 10.00 s @ 239 km/h | 9.77 s @ 238.2 km/h (8/09) | 10.10 s | +0.10 s | +0.33 s |
| Suzuki GSX-R 1000 (2003) | 10.10 s @ 236 km/h | 10.09 s @ 227.6 km/h (8/03) | 10.26 s | +0.16 s | +0.17 s |
| Suzuki GSX-R 1000 (2001) | 10.20 s @ 235 km/h | 10.10 s @ 228.0 km/h (6/01) | 10.32 s | +0.12 s | +0.22 s |
| Honda CBR1000RR (2008) | 10.20 s @ 238 km/h | 9.73 s @ 237.9 km/h (6/08) | 10.02 s | −0.18 s | +0.29 s |
| Honda CBR 1000RR Fireblade (2004) | 10.30 s @ 234 km/h | 10.16 s @ 228.7 km/h (6/04) | 10.23 s | −0.07 s | +0.07 s |
| Ducati 1299 Panigale (2015) | 9.95 s @ 238 km/h | 10.36 s @ 239.5 km/h (9/15, Panigale S) | 9.87 s | −0.08 s | −0.49 s |
| Yamaha YZF-R1 (2004) | 10.30 s @ 238 km/h | 9.93 s @ 237.2 km/h (6/04) | 10.24 s | −0.06 s | +0.31 s |
| Yamaha YZF-R1 (2009) | 10.20 s @ 240 km/h | 9.82 s @ 232.1 km/h (7/09) | 10.20 s | +0.00 s | +0.38 s |
| Kawasaki Ninja ZX-9R (2000) | 10.50 s @ 230 km/h | 10.06 s @ 223.6 km/h (4/00) | 10.58 s | +0.08 s | +0.52 s |
| Aprilia RSV4 1000 (2009) | 10.40 s @ 230 km/h | 10.38 s @ 225.5 km/h (6/10, RSV4 R) | 10.08 s | −0.32 s | −0.30 s |
| Kawasaki Ninja ZX-6R (2009) | 10.69 s @ 211 km/h | 10.57 s @ 212.3 km/h (6/09) | 10.84 s | +0.15 s | +0.27 s |
| Suzuki GSX-S1000 (2021) | 10.60 s @ 214 km/h | 10.64 s @ 213.5 km/h (1/16, GSX-S1000F) | 10.49 s | −0.11 s | −0.15 s |
| Suzuki GSX-S1000GT (2022) | 10.60 s @ 214 km/h | same test, as a platform row | 10.34 s | −0.26 s | −0.30 s |

The RSV4 row paired the RSV4 R's time with the RSV4 Factory's speed. The
archive has no 2009 RSV4 test; the R of 6/10 is used.

**Two rows cited tests that do not exist.**

- Suzuki Hayabusa (2021), "Sport Rider 2021", 9.75 s @ 248 km/h. Sport
  Rider's last test in the archive is dated 3/17. No test with these figures
  was found. The row is removed, and the 2021 Hayabusa and its 25th
  Anniversary edition have no benchmark until a measured test is read.
- Honda CBR 1000RR Fireblade SP (2017), "Sport Rider 2017", 10.10 s @
  238 km/h. The archive has no 2017 Fireblade. The row now carries
  MotoStatz's own run on the 2017 CBR1000RR, read twice. That page gives two
  times for the run, 10.17 s in the text and 10.09 s in its table, both at
  151 mph. The text figure is used, at aggregator weight (0.5).

**Two rows the benchmark review had flagged carried figures that could not
be traced.**

- Suzuki TL1000R (1998), "Cycle World 1998", 10.50 s @ 231 km/h. The
  archive's 12/98 test is 10.75 s @ 209.6 km/h, and the row now carries it.
  The review flagged the 231 km/h; the new row passes.
- Kawasaki Ninja 1000 (2011). The row had been changed from Sport Rider's
  11.30 s to an "MCN 2011" time of 10.40 s while keeping Sport Rider's
  finish-line speed, so its time and speed came from two runs. The MCN
  figure could not be found. The row is restored to the archive test,
  11.30 s @ 198.7 km/h. Sport Rider tested the model twice more (11.24 s in
  12/14 and 11.00 s in 1/16). The sim runs 10.70 s, so this row is now a
  0.60 s miss. MotoStatz timed the 2022 Ninja 1000SX at 10.81 s.

**Three archive rows that were already right are relabelled** to name their
issue, so every archive row has the same label and the same weight: Ninja
ZX-10R (2004 and 2011) and Speed Triple 1050 (2005).

## What it does to the accuracy figures

| | Before | After |
|---|---|---|
| Matched runs | 240 | 238 |
| Weighted ET error | 0.2129 s | 0.2272 s |
| Weighted bias | +0.0085 s | +0.0112 s |
| Within 0.10 / 0.20 / 0.50 s | 75 / 138 / 217 | 71 / 127 / 211 |
| Finish-line speed error (weighted) | 5.09 km/h | 4.90 km/h |
| Litre sport 600-1000 | 0.1563 s (bias +0.014) | 0.1906 s (bias +0.038) |
| Sport twins 600-1300 | 0.1803 s (bias −0.024) | 0.1893 s (bias −0.042) |
| Big-bore road 1100+ | 0.2445 s over 11 | 0.2385 s over 9 |
| Adventure | 0.2657 s (bias −0.150) | 0.3060 s (bias −0.195) |
| Entry 150-200 | 0.5347 s over 8 | 0.5400 s over 9 |

The time error rises because the approximate rows sat closer to the sim
than the real tests do: over the 17 changed rows the mean miss goes from
0.13 s to 0.29 s. The speed error falls, because the real rows carry real
finish-line speeds.

The adventure and entry 150-200 figures move for a different reason. The
benchmark review measures each row against the spread of the measured rows,
and that spread changed with the corrections (time, in log units, 0.0232
to 0.0265; finish-line speed over mean speed 0.0329 to 0.0284). Four rows that sat near the cut
crossed it: the Africa Twin Adventure Sports timeslip and the Pulsar NS 200
(2017) estimate are scored again, and the Tiger 900 GT Pro and Daytona 660
estimates are now held. The Africa Twin Adventure Sports row is the same
timeslip that stays held for the standard Africa Twin: the heavier bike's
row is 3.48 spreads out and the standard bike's 3.63, with the cut at 3.5.
A row near the cut can cross it whenever the measured rows change.

## What the corrected rows say about the physics

**The launch constant does not move.** With the corrected rows, the
weighted error against `LAUNCH_WHEELIE_CONTROL` is 0.244 s at 0.76, 0.223 s
at 0.80, 0.233 s at 0.84 and 0.261 s at 0.88. 0.80 stays.

**Sport Rider's own tests of one model differ by more than the sim misses
them.** The ten litre-bike tests of 2004 to 2009 in the corpus ran 9.73 to
10.16 s at 229 to 240 km/h, and the sim is 0.07 to 0.44 s slower than each. From 2011 the same magazine
timed the same models slower:

| Model | Earlier test | Later test | Difference |
|---|---|---|---|
| Honda CBR1000RR | 9.73 s @ 147.8 mph (6/08) | 10.20 s @ 140.1 mph (9/12) | 0.47 s |
| Yamaha YZF-R1 | 9.82 s @ 144.2 mph (7/09) | 10.51 s @ 136.6 mph (9/12) | 0.69 s |
| Suzuki GSX-R1000 | 9.77 s @ 148.0 mph (8/09) | 10.12 s @ 142.9 mph (9/12) | 0.35 s |

The sim's times for these bikes (10.0 to 10.2 s) sit between the two sets.
The finish-line speeds differ by 5 to 8 mph between the sets. A launch
does not change the finish-line speed that much, so the later runs differ
in more than the start. The archive page does not say how the runs were
timed or corrected.
No one launch constant fits both sets, and the page gives no ground for
choosing one.

## What is still unchecked

- **25 rows labelled "Cycle World" and a year**, scored for 31 bikes
  (Panigale V4, S 1000 RR, YZF-R1 2015 and others). Most of their values
  are round too (9.95 @ 240, 10.05 @ 238), and they are the rows the sim
  matches best (0.12 s). There
  is no single archive page for them; each needs its road test read. Until
  then they score as they are.
- **The three reference bikes' published times.** The site says the K5 ran
  9.97 s (Cycle World), the YZF-R1 4C8 10.30 s (Sport Rider) and the first
  Hayabusa 10.40 s (Cycle World). The archive has the GSX-R1000 of 2005 at
  9.79 s @ 148.4 mph, the YZF-R1 of 2007 at 9.86 s @ 147.0 mph and the
  Hayabusa of 1999 at 9.97 s @ 144.80 mph. The R1 figure is contradicted;
  the two Cycle World figures could not be read (the magazine's road-test
  archive refuses automated readers). The pinned sim times
  (10.1687, 10.2077, 10.1824 s) do not depend on these and are unchanged.
- **The Hayabusa of 2021.** Cycle World's test of 8 June 2021 ("2022 Suzuki
  Hayabusa First Track and Performance Test") is the one to read; its text
  did not load from the container.

## What keeps it from happening again

`scripts/sport_rider_archive.json` holds the 52 archive rows the benchmarks
cite. `tests/test_benchmark_sources.py` (fast tier) fails when a row that
names Sport Rider has no archive entry, carries a different time or speed,
or is labelled with a bare year.
