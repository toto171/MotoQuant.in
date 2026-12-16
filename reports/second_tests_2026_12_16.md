# Second tests for bikes with one measured test (16 December 2026)

A bike's noise floor is set by the bikes that have two or more separately
timed measured tests: their spread is the pass-to-pass noise that the class
floor is built from (`reports/noise_floor_2026_12.md`). This batch adds second
tests where a source not yet used prints one, and fixes one row that scored a
bike on the wrong generation's test. Data only: no physics, catalog or
importer change, so the reference times do not move.

## 1. Where one test is all there is

Scored bikes with exactly one measured test, by class (from the sweep on
main at 1ceefa4):

| Class | Bikes with one test |
|---|---|
| litre-sport-600-1000 | 48 |
| sport-twin-600-1300 | 40 |
| litre-sport-195+ | 20 |
| single-300-500 | 18 |
| adventure | 12 |
| mid-twin-300-500 | 9 |
| entry-150-200 | 8 |
| entry-200-300 | 7 |
| cruiser-700-1300 | 7 |
| commuter-sub150 | 7 |
| two-stroke | 6 |
| mid-twin-500-700 | 5 |
| touring | 4 |
| big-road-1100+ | 3 |
| cruiser-1300+ | 3 |
| small-i4-screamer | 2 |

The sources searched were the Sport Rider archive rows not yet used
(listed in `reports/sport_rider_second_tests_2026_12.md`), Otomotif and
GridOto test rides, and MCN where the figures can be read.

## 2. Rows added

All figures were read twice, the second read blind by a separate reader,
and agree.

| Bike (catalog row) | Test | ET / trap | Conditions |
|---|---|---|---|
| Kawasaki Z1000 2014 | Sport Rider 7/14, Z 1000 ABS ('14) | 10.76 s @ 126.1 mph | Fontana/Buttonwillow profile; test bike 222.7 kg wet (491 lb), 125.8 hp at the wheel |
| KTM 1190 RC8 R 2009-2015 | Sport Rider 9/12, RC8R ('12) | 10.47 s @ 137.3 mph | Fontana/Buttonwillow profile; 145.3 hp at the wheel. Weight not used: the dyno table prints 450 lb wet against 447 lb empty, 1.4 kg of fuel, which cannot be a full tank |
| Ducati 1098 2007 | Sport Rider 9/07, 1098S ('07) | 10.015 s @ 143.94 mph | 2,000 ft profile, corrected; 198.7 kg wet (438 lb), 142.3 hp at the wheel. The 1098S has the 1098's engine, rating and gearing (precedent: the 1299 Panigale S scores the 1299) |
| KTM Duke 250 2017-2023 | Otomotif, New KTM Duke 250 tested 2017 | 16.1 s @ 128.7 km/h over 402 m | Timed from first motion (Racelogic); the test bike's 25.6 hp Dynojet reading |

The Sport Rider dyno rows were found under spellings the performance table
does not use ("Z1000 ABS" against "Z 1000 ABS", "RC8 R" against "RC8R"),
which is why an earlier pass listed them as having no dyno row.

The Otomotif Duke 250 figures come from its 2021 New Duke 250 article
(`otomotifnet.gridoto.com/read/233015152`), which quotes the team's own 2017
run ("0-402 m: 16,1 detik (@128,7 km/j)") and the bike's 25.6 hp dyno run.
The dyno figure is taken as hp unconverted, as for the CB150R, R15M and
Supra GTR 150 rows.

## 3. The Duke 250 was scored on the first generation's test

The Duke 250's only row, Otomotif's Sentul test (15.5 s at 132.4 km/h), is
dated March 2016 and is of the first-generation Duke 250: the article gives
31.1 dk and 139 kg dry and calls it a twin of the Duke 200. The catalog
carries only the 2017-2023 bike (the new frame and engine), and the row had
been filed as 2017, so it scored that bike. It is now filed under 2016 and
labelled first-generation, which leaves it unscored (no catalog row covers
2016), and the 2017-2023 bike is scored on the 2017 test above. The sourced
10,400 rpm limiter for the 2017-2023 bike already came from the 2021
article, so nothing else crossed generations.

## 4. Results

| Bike | Tests (sim − test) | Bike scored on the mean |
|---|---|---|
| Z1000 2014 | Cycle World 8/14 +0.35 s, Sport Rider 7/14 +0.04 s | +0.19 s (was +0.35 s) |
| 1098 2007 | Sport Rider 7/07 +0.02 s, 9/07 +0.12 s | +0.07 s (was +0.02 s) |
| 1190 RC8 R | Cycle World 2010 +0.00 s, Sport Rider 9/12 −0.17 s | −0.09 s (was +0.00 s) |
| Duke 250 | Otomotif 2017 +0.06 s | +0.06 s (was +0.35 s on the 2016 test) |

The two Z1000 tests of the same model year are 0.38 s apart; the simulation
sits on Sport Rider's.

Accuracy (`reports/acc_final_2026_12_16_second_tests.json`):

- Headline 0.2196 s → 0.2183 s over 283 matched, bias −0.0394 → −0.0414 s;
  92 within 0.10 s (was 91), 157 within 0.20 s (was 155).
- entry-200-300 0.1972 → 0.1724 s, gap to floor 0.048 → 0.022 s.
- litre-sport-600-1000 0.1752 → 0.1732 s, floor 0.1198 → 0.1188 s.
- sport-twin-600-1300 0.1720 → 0.1749 s, floor 0.1376 → 0.1351 s (the RC8 R
  moves from a near-exact single test to the mean of two that disagree).
- Pairs behind the noise floor 137 → 140; pass noise 0.1800 → 0.1794 s.
- Tests simulated under stated conditions 181 → 185.

## 5. Looked at and not added

- Yamaha R15 V3, Otomotif 2017 (17.5 s at 120.5 km/h): the catalog band
  starts in 2018, but the V3 went on sale in Indonesia in January 2017.
  Using the test needs the band moved to 2017 and every key that names 2018
  moved with it (sourced gearing and rev limits, top-speed sweep, gearing
  plausibility baseline, review holds, sweep snapshot, stock times, a
  database patch). Left as a lead.
- Otomotif 390 Adventure 11.7 s (a misprint) and Continental GT 650 (the
  tester reports a slipping clutch): already excluded.
- Panigale V2 2021: the test bike wore an Akrapovic full system.
- Z650 2021 article: reprints the 2017 test (13.1 s at 165.6 km/h), already
  used. Pulsar NS200 17.3 s is the 2013 comparison with the Duke 200,
  reprinted in 2016. ZX-25R (GridOto 2020) and R25 (Sentul 2014) articles
  reprint passes already used.
- Racebox rows (Super Meteor 650 GridOto 15.24 s, Hunter 350): Racebox's
  manual states no rollout default, so the timing convention is unknown.
- MotoStatz Ninja 400 and Trident 660: the pages name no device, and the
  site's method page says runs may not be stock, so the labels stay
  aggregator.
- Young Machine 2018 and 2020 tests are 0-1000 m with no exact times.
- No Otomotif test found in band for the Duke 390 2017, ZX-4RR, CBR500R,
  CB500 or Duke 200.
- Sport Rider rows left: R6 '09 (the bike already has five tests), R1 '05
  5/06 (no dyno row), R1 LE '06, and the quickshifter variants (Daytona
  675R, 848 Corse SE), 1199 R and Monster 1200 S.

## 6. Site figures

The headline figures were re-synced with `scripts/audit_headline_stats.py`.
Figures that tool does not check were brought in line by hand: the class
rows on the landing page, whitepaper and validation docs (the whitepaper's
adventure and touring rows still showed an older sweep), the top-10 table
(the ZX-10RR and RS 660 had entered it in earlier sweeps without the table
following), the count of tests run under stated conditions, the generic-day
figure, and the match counts in the FAQ answer and the landing-page lede.
