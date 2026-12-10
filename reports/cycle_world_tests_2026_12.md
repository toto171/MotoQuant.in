# Cycle World benchmark rows against the printed tests (December 2026)

Follows `reports/measured_bike_2026_12.md` (Sport Rider's scale weights and
dyno figures as row conditions) and `reports/benchmark_source_check_2026_12.md`
(Sport Rider rows against the archive).

## What was read

Every benchmark row naming Cycle World, 49 in all, was looked up in the
magazine archive (magazine.cycleworld.com, page images of the printed issue).
34 were found in print. Each was read twice: once from the data panel or
specification page, and a second time blind by a separate reader who was given
only the bike and the issue. The two reads agree on every figure used. The
reads, the row before and after, and the decision for each row are in
`scripts/cycle_world_tests.json`.

Four rows that name Cycle World cite Sport Rider's table (1125R, F3 800,
1190 RC8 R, FZ6). They are covered by `tests/test_benchmark_sources.py` and
were left alone. Eleven rows were not found in print and are probably web-only
tests (Ninja H2 SX 2018, Z H2, ZX-10R 2021, CBR1000RR-R, Panigale V4 and V4R,
Streetfighter V4, MT-09 2021, 1290 Super Duke R 2022, Brutale 1000 RR, F3 RR).
They are unchanged and listed under `not_found`.

## What was wrong

The rows from before 2014 matched print. The bare "Cycle World YYYY" rows from
2015 to 2022 did not:

| Row | Was | Printed |
|---|---|---|
| GSX-R 1000 2017 | 9.95 s @ 240 km/h | 10.44 s @ 144.13 mph (the test bike was the GSX-R1000R) |
| S 1000 RR 2019 | 9.85 @ 243 | 10.35 @ 149.7 mph (2020 model) |
| M 1000 RR 2021 | 9.80 @ 245 | 10.43 @ 147.12 mph |
| RSV4 Factory 2021 | 10.05 @ 238 | 10.43 @ 149.85 mph |
| MT-10 2016 | 10.35 @ 228 | 10.77 @ 130.30 mph (FZ-10) |
| YZF-R1 2015 | 10.10 @ 242 | 9.83 @ 149.91 mph |
| Nightster 2022 | 11.99 @ 177.6 | 12.52 @ 109.31 mph |

Traps: VMAX 1700, CBR954RR and FJR1300 had none, and the data panel prints
one. The Z900's 198 km/h was the FZ-09's trap from the same table (the Z900's
is 125.06 mph). The Z1000's came from the "127.5" horsepower line (the trap
is 129.88 mph). The CBR1100XX trap was 136.45 mph. Every kept row's trap is
now the printed mph × 1.609344.

Three rows were modified bikes and are removed. The S 1000 RR 2015 and YZF-R1M
2015 rows were GPS (VBox) runs on the NAS Lemoore runway, on a race-kit ECU
with an Akrapovic exhaust and on a track ECU. The 1098 2007 row was a 1098S
with Ducati Corse's Termignoni kit.

Three rows carry the tested year. The Z900 test bike is a 2017, and the 2020
catalog entry borrows it through `SAME_PLATFORM_FALLBACKS`, which now also
accepts a `(make, model, year_from)` key. The key keeps the 2025 update from
borrowing it. The K1600 GT (2013) and GT650R (2006) tests are older than their
catalog entries and are now unmatched.

## The test bike as conditions

Where the panel gives the bike's weight and a dyno figure, the row is
simulated with them, as the Sport Rider rows are:

- "Weight: tank full" and "Cycle World Measured Wet Weight" (2021-22; the
  prose calls it "ready to ride") are used as printed.
- In the 2000s-2020 panels "Dry weight" means the fuel is drained and the
  other fluids are in. The 2019 test says "on an empty tank", and the 2020
  Katana's dry 456 lb sits beside "475 pounds fully fueled". The printed fuel
  capacity is added at 0.74 kg/L.
- A dry weight with no fuel capacity printed is not used (Hayabusa 2008,
  Z1000, R nineT, CBR954RR, ZRX1200R).

20 rows carry the weight, and 16 of them the dyno power. The M 1000 RR's
161.3 hp is not used, because the same magazine measured 179.2 hp on the same
model weeks later. The RD350 row also carries the 1973 spec page's test
conditions: 50 ft, 66 F, 29.70 inHg, a half tank, and the rider (test weight
475 lb minus curb weight 344 lb).

## Result

Headline 0.2003 → 0.2103 s over 241 matches (was 245), bias +0.0086 →
+0.0011 s. Trap error 4.20 → 4.10 km/h. The automated benchmark review
releases one held row (FZ25 2017, which sat just past the cut) because its
reference set changes; entry 200-300 goes 0.226 → 0.237 s over 14 rows. Recorded as an allowed regression: the
old rows were rounded figures that sat closer to the sim than the tests did.

| Class | Before | After |
|---|---|---|
| Litre sport 195 hp+ | 0.133 s (28) | 0.204 s (26) |
| Sport twins 600-1300 | 0.144 (42) | 0.136 (40) |
| Cruiser 700-1300 | 0.294 | 0.333 |
| Two-stroke | 0.255 | 0.294 |
| Sport 600-1000 | 0.159 (75) | 0.159 (75) |
| Cruiser 1300+ | 0.285 (4) | 0.275 (3) |
| Big-bore road 1100+ | 0.232 | 0.228 |
| Touring | 0.203 | 0.216 |

Residuals of the corrected rows (sim minus print, stated conditions):

| Row | Δ ET | Δ trap |
|---|---|---|
| S 1000 RR 2019 | −0.39 s | +3.0 km/h |
| M 1000 RR 2021 | −0.53 | +10.3 |
| RSV4 Factory 2021 | −0.52 | +4.0 |
| Katana 2020 | −0.29 | +0.1 |
| Nightster 2022 | −0.43 | +2.5 |
| GSX-R 1000 2017 | −0.22 | −0.2 |
| MT-10 2016 | −0.07 | +3.0 |
| Z900 2017 | +0.07 | −0.9 |
| YZF-R1 2015 | +0.30 | −3.5 |
| ZX-14R 2012 | +0.42 | −7.3 |

## What it points at

From 2019 to 2022, Cycle World's tests run 0.3 to 0.57 s slower than the sim,
with the trap close. That pattern fits a slow launch on an unprepared
surface, or timing from first motion, rather than missing power. The Katana
prose says only "at our testing facility". Nothing printed says how these
runs were timed, so no convention is applied. It is the lead for the litre
class. A statement from Cycle World about its timing since 2018 would settle
it.

The 2012 ZX-14R and the 2015 R1 go the other way, and so do several pre-2000
fours (CBR1100XX, FZR1000, ZX-12R), which run 0.2 to 0.4 s slow. That
matches Sport Rider's era split in `reports/measured_bike_2026_12.md`.
