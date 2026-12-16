# Supra GTR 150: one catalog entry per maker rating, and a second test (16 December 2026)

## 1. Why

The catalog had one Supra GTR 150 (Indonesia) entry, 2018-2024, rated
15.8 hp at 9,000 rpm and 13.8 Nm at 6,500 rpm. Neither figure is Astra
Honda's, and the bike went on sale in May 2016, not 2018. Otomotif's June 2016
test could score it only through a same-platform fallback
(`scripts/sweep_lib.py`). GridOto's February 2020 test of the refreshed bike
(reports/commuter_second_tests_2026_12_16.md, section 2) was held until the
entry's years were right, because an in-range test would have displaced
that fallback.

## 2. What the documents say

Every page was read twice, the second time blind by a separate reader given
only the URL. The two reads agree on every figure.

| Bike | Page | Power | Torque |
| --- | --- | --- | --- |
| 2016 launch | detik oto, 24 May 2016 (d-3216364), launch in Bogor that day | "hingga 11,6 kW (15,9 PS) / 9.000 rpm" | not printed |
| 2016 launch | Otomotif, 24 May 2016 (231126411) | "15,74 dk @ 9.000 rpm" | "13,5 Nm @ 6.500 rpm" |
| 2016 launch | paultan.org, 31 May 2016 | "15.9 PS at 9,000 rpm" | "13.5 Nm at 6,500 rpm" |
| 2019 refresh | Otomotif, 23 Sep 2019 (231861274) | "12,0 kW (16,3 PS)/9.000 rpm" | not printed |
| 2019 refresh | detik oto, 23 Sep 2019 (d-4717822) | "12,0 kW (16,3 PS)/9.000 rpm" | not printed |
| 2019 refresh | paultan.org, 26 Sep 2019 | "16.3 PS at 9,000 rpm" | "14.2 Nm at 6,500 rpm" |
| current | Wahana Honda (Astra Honda main dealer) spec page, undated | "12,0 kW (16,3 PS) / 9.000 rpm" | "14,2 Nm (1,45 kgf.m) / 6.500 rpm" |

The 2016 kW figure and Otomotif's 15,74 dk are the same power (11.6 kW is
15.77 PS). The "15,9 PS" printed beside 11,6 kW is not a conversion of it, so
the catalog uses the kW.

The pages do not agree on what changed in 2019. paultan.org says "Aside from
the cosmetic changes, all other things remain the same", while Astra Honda
rates the refreshed bike 3.4 % higher in power and 5 % higher in torque. The
Indonesian articles say only that the engine's performance is kept. Each
period gets the maker's own rating; nothing else is changed between them.

## 3. Changes

- **Catalog** (`motoquant/scraper/known_bikes.py`). Two entries replace the
  old one: 2016-2018 at 11.6 kW (15.6 hp) and 13.5 Nm @ 6,500, and 2019-2024
  at 12.0 kW (16.1 hp) and 14.2 Nm @ 6,500. Each carries the `rated_power`
  field with two reads. Gearing, tyres and the 119 kg curb weight are the same
  on both. The weight comes from the Wahana page, which is the current bike's;
  no 2016 page read prints one.
- **Database.** `scripts/patch_2026_12_16_supra_gtr_split.py`, in
  `RESEED_CHAIN` before `reseed_configs_from_specs`, renames the old row in
  place to "Supra GTR 150 (Indonesia) (2019-2024)" (same id, 258) and imports
  the 2016-2018 entry (id 4653) with its OEM tyres. Ignoring timestamps, the
  tracked database differs from main only in these two rows, their configs
  and curves, the new row's tyre fitments and provenance, and the name on
  Daytona's GP Taper row (mod audit section 46). The catalog goes from 540
  to 541 bikes.
- **Gearing and rev limit.** Astra Honda's 2016 parts catalogue (FS150FG)
  gearing entry lists both entries. No catalogue for the 2019 bike was found,
  so the 2019 entry is listed on paultan.org's word. The limiter Otomotif
  measured on the 2016 bike (10,300 rpm) stays on the 2016 entry only. The
  2019 entry is rated 3.4 % higher, outside the same-platform rule's 2 %, so
  it keeps the derived redline (1.15 × 9,000 = 10,350 rpm).
- **Tests.** The same-platform fallback is removed, and Otomotif's 2016 test
  now scores the 2016-2018 entry in range. GridOto's test is a new
  `BENCHMARKS` row, "GridOto Racelogic instrumented 402m test (Indonesia,
  2/2020)", 18.30 s at 107.5 km/h. It is timed from first motion, and its
  page prints the refreshed bike's 16,1 dk and 14,2 Nm, so it scores the
  2019-2024 entry. The page prints no tester weight and no dyno run.
- **Registry and caches.** `scripts/maker_ratings.json` gains both ratings
  (paultan.org's launch data, power in PS and torque). Also regenerated: the
  gearing plausibility baseline's two terminal keys, the regression snapshot,
  the stock leaderboard, the browser bike export and the bike-id list. The
  surrogate model is not retrained here, as for the other catalog changes
  since v2.60 (the V-Strom 1050 split among them).

## 4. Result

Reference times are bit-identical (K5 10.0798 s, R1 10.1155 s, Hayabusa
10.0834 s). Figures are on main after the 600-1000 cc rating pass (PR 331);
before it, the same change took the headline from 0.2204 s over 283 to
0.2203 s over 284.

| | Before | After |
| --- | --- | --- |
| Headline weighted mean abs error | 0.2213 s over 284 | 0.2212 s over 285 |
| Weighted bias | −0.0415 s | −0.0423 s |
| Commuter under 150 cc | 0.2962 s (n 8), bias −0.2669 | 0.2862 s (n 9), bias −0.2604 |
| Supra GTR 150, Otomotif 6/2016 | −0.08 s (2018 entry, fallback) | −0.06 s (2016 entry) |
| Supra GTR 150, GridOto 2/2020 | not scored | −0.23 s, trap 114.9 vs 107.5 km/h |

The 2016 test runs on its own dyno power (14.41 hp on Otomotif's Dynojet, a
row condition), so its new rating moves it only through the shape of the
curve. The 2020 test is 0.23 s quick, and the sim's 402 m speed is 7.4 km/h
over the printed one. That is the drag-like shape of the other Indonesian
road tests (reports/logger_splits_2026_12.md), not a launch error. The bias
moved because a truthful test was added, and the change was recorded with
ALLOW_REGRESSION.

Record: `reports/acc_final_2026_12_16_supra_gtr_split.json`. The top-speed
block is copied from the previous record.

## 5. Leads

- A 2016 Astra Honda document with the launch bike's curb weight, and a
  parts catalogue for the 2019 bike. Either would replace a carried-over
  figure.
- Otomotif measured the 2016 bike's limiter. A dyno run of the 2019 bike
  would say whether the higher rating changed it.
