# Benchmark rows scored on another bike's test (December 2026)

Follow-up to `reports/market_mismatch_2026_12.md`. That audit compared each
test's market and model year with the catalog row it scores. This one looks
at the rows that score a bike on a different model's test: the rows whose
source names a "platform" or "baseline" bike, which `sweep_lib.source_quality`
caps at weight 0.5. A sibling's test is only evidence for a bike that has
the sibling's engine and tune. Where the timed machine had another engine, a
different power rating, or a time that someone moved by hand, the row was
scoring the catalog bike against a number no one measured.

Weighted sweep on main after PR 290: **0.2193 s over 282 runs** (was 0.2193
over 286), weighted bias −0.040 s. Report:
`reports/acc_final_2026_12_15_platform_rows.json`.

## 1. Gate: two new rules in `scripts/check_benchmark_market.py`

The market gate (PR 289) had three rules. Two more now run in CI with the
same baseline file (`tests/data/benchmark_market_baseline.json`):

- **platform.** Every scored row whose label names a platform or baseline
  bike must name a timed machine in `PLATFORM_SIBLINGS`. That entry gives
  the sibling's catalog row, its displacement and rated power, its measured
  time and the URL that prints it. The rule fails the row when:
  - the sibling's engine differs (displacement more than 1 % apart), or
  - its tune differs (rated power more than 5 % apart), or
  - the row's time is not the sibling's measured time (a time moved by hand
    is an estimate and must say DERIVED, weight 0.1).
  Rows at derived weight (0.1) are exempt: they already say they are
  estimates.
- **year.** A row that binds in range but whose label names no year within
  one year of the catalog row's span is flagged. The label years read are
  4-digit years, magazine issues (`1/16`, `3/2017`) and `('16)`; ISO dates
  are skipped. Platform rows are left to the platform rule.

Six findings remain, all accepted in the baseline with a reason: the four
from PR 289 and two year findings:

| Row | Why it stays |
|---|---|
| Tuono V4 1100 2021 @ 10.30 | Sport Rider/Cycle World 2016 Factory test, same 1077 cc V4 at 175 hp |
| GSX-S1000 2022 @ 10.64 | Sport Rider 1/16 GSX-S1000F; 145 PS against 152 PS (+4.8 %), same frame, inside the 5 % rule |

## 2. Rows removed or relabelled

| Row | Was | Timed machine | Why | Action |
|---|---|---|---|---|
| Tuono 660 Factory 2022 | 11.33 s, "Tuono 660 platform" | Tuono 660, 95 hp | Factory makes 100 hp (+5.3 %) | removed |
| RC 390 Gen 3 2024 | 13.16 s | RC 390 2022, 43.5 hp | Gen 3 makes 46 hp (+5.7 %) | removed |
| Multistrada V4 RS 2024 | 10.82 s | Multistrada V4, 1158 cc | RS has the 1103 cc Desmosedici Stradale | removed |
| 890 SMT 2023 | 11.20 s | 890 Duke, 11.00 s | time moved by hand; SMT rated 105 hp against the Duke's 115 | removed |
| Street Triple 765 R 2023 | 10.90 s | 765 RS, MotoStatz 10.79 s | time moved by hand for the R's lower power | relabelled DERIVED (0.1) |
| F3 RR 2024 | 10.5 s, "Cycle World" | F3 800 | FastestLaps' quote, not in Cycle World's table (Sport Rider prints the F3 800 at 10.62 s) | labelled unverified (0.5) |

`NOT_SAME_MACHINE` in `scripts/sweep_lib.py` now keeps the Multistrada V4 RS,
Tuono 660 Factory and RC 390 Gen 3 from binding their siblings' rows by
name. `tests/test_benchmark_market.py::test_removed_platform_rows_stay_out`
checks the four rows stay out.

The platform rows that pass name the timed machine: ZX-6R 2024 on the 2019
ZX-6R, Z650RS on the Z650's MotoStatz test, XSR900 GP on the XSR900,
Streetfighter V4 S and V4 SP on the Streetfighter V4's MotoStatz 10.20 s
(variant not named), GSX-S1000GT on the GSX-S1000 and Versys 1000 SE on the
Versys 1000.

## 3. New measured tests: inSella, adventure

From inSella's crossover listing, read twice, with a blind re-read by a
second reader that agreed on every figure (`scripts/insella_tests.json`):

| Bike | Published | 400 m | Wheel power | Sim | Delta |
|---|---|---|---|---|---|
| Multistrada V4 S 2021 | 17 Aug 2021 | 11.1 s | 147.9 CV @ 10,500 | 10.69 s | −0.41 s |
| V-Strom 650 XT 2015 | 18 Jul 2015 | 13.0 s | 65.1 CV @ 8,800 | 13.12 s | +0.12 s |

Both are second tests. The Multistrada V4 is now scored on the mean of
MotoStatz (−0.35 s) and inSella (−0.41 s): −0.38 s. Two sources agreeing
that the sim is quick points at the catalog bike, not the test. The
V-Strom 650 is scored on MCN data (+0.34 s) and inSella (+0.12 s): +0.21 s.

Left unread or excluded, with reasons in the file's `left_out_unread`:
DCT and luggage variants (Africa Twin DCT Urban and AS DCT, Tiger 1200 Rally
Explorer, R 1250 GS Adventure, Multistrada V2 S Travel, V85 TT Travel), the
Tiger Sport 800 "quanto fa" page (version and instruments not stated), and
tests outside the catalog's years (Tiger 900 GT Pro 2022, Versys 1000 2015,
Super Ténéré 2010). The 890 Adventure 2021 test (11.7 s) waits on gearing:
the catalog has only the 890 Adventure R.

## 4. Two-strokes: no readable primary source found

- Cycle World's archive pages for the GT750 (12/71) and H2 (3/72, 3/75)
  print the article text only; the figures sit in the spec panels, which
  are images.
- motorcyclespecs' figures cite no named test, and its RS250 figures repeat
  across model years.
- Wikipedia and MotoStatz have nothing for the catalog's two-strokes.

Nothing was added. Leads: the Cycle World print spec panels, Motosprint's
1989 and 1991 RGV250 tests, Tuttomoto's RS250 test, Japanese 0-400 m
magazine tests of the 45 PS 250s.

## 5. Results

| Class | n | Weighted MAE | Bias |
|---|---|---|---|
| Adventure 700+ | 15 → 14 | 0.273 → 0.268 s | −0.224 → −0.217 s |
| Mid twin 500–700 | 10 | 0.398 → 0.386 s | −0.067 → −0.080 s |
| Single 300–500 | 22 → 21 | 0.355 → 0.355 s | −0.049 → −0.060 s |
| Sport twin 600–1300 | 50 → 48 | 0.1675 → 0.1701 s | −0.029 → −0.030 s |
| 600–1000 | 81 | 0.1745 → 0.1752 s | −0.001 → −0.001 s |
| All, weighted | 286 → 282 | 0.2193 → 0.2193 s | −0.039 → −0.040 s |

Coverage drops by four rows on purpose (recorded with ALLOW_REGRESSION).
Two-stroke and litre 195+ are unchanged. No catalog, DB or physics change:
the reference times, the surrogate and top speed do not move.

## 6. Leads

- Multistrada V4: quick on both tests by 0.35 to 0.41 s. Its catalog power,
  mass or gearing.
- 890 Adventure: the standard bike's gearing, then inSella's 2021 test.
- Tiger Sport 800: inSella's full test page, if it states the version.
- Africa Twin manual-gearbox test on inSella.
- Two-stroke print spec panels (section 4).
