# Second tests for single-test commuter and 150-200 cc bikes (16 December 2026)

## 1. Scope

Of the 19 scored bikes in the commuter (under 150 cc) and entry 150-200 cc
classes, 17 were scored on one test. Otomotif, GridOto and Autofun Indonesia
were searched for a second test of each, along with the Otomotif quickest-bike
lists of 2014 and 2016. Every page used here was read twice, the second time
blind by a separate reader given only the URL. Both reads agree on every
figure.

## 2. What was found

| Bike (catalog) | Page | Device | 402 m | Decision |
| --- | --- | --- | --- | --- |
| CB150R StreetFire (Indonesia) | GridOto, 12 Jan 2018 (Otomotif re-posted the same table, 231151174) | "Racelogic Performance Box" | 18.6 s @ 111.2 km/h | **Added**: second test |
| Raider R150 Fi (Satria F150 FI) | Otomotif, 11 Mar 2016, injected vs carburetted Satria, Sentul | Racelogic | 17.5 s (115.5 km/h) | **Same session** as the 2016 list row (17.5 s, 201 m 10.9 s in both). The row now cites it, with its speed and tester |
| Supra GTR 150 (Indonesia) | GridOto, 29 Feb 2020 | Racelogic named for the top speed only | 18.3 s @ 107.5 km/h | Held for a separate change (sec. 4) |
| YZF-R15M | Autofun, 15 Jun 2022 (also 18 May 2022) | Racebox | 18.43 s | Recorded, not scored: no rollout stated |
| CBR150R (Indonesia) | Autofun, 15 Jun 2022 (also 30 Nov 2021) | Racebox | 18.41 s | Recorded, not scored |
| Supra GTR 150 (Indonesia) | Autofun, 12 May 2023 (also 4 May 2023) | Racebox | 17.88 s @ 109.1 km/h | Recorded, not scored |
| Y15ZR (MX King 150) | Autofun, 12 May 2023 | Racebox | 17.97 s @ 112.9 km/h | Recorded, not scored |

These were checked and give nothing new:

- **Apache RTR 200 4V.** Otomotif's January 2016 first ride (231123642)
  prints only a top speed. The scored comparison (231124191) reads 18.1 s,
  so the old note that one rendering said 18.3 is settled.
- **Otomotif's 14 August 2014 list (231043223).** It prints 402 m times only.
  The R15 (18.5 s) and the Pulsar 200NS (17.3 s) are the tests already
  scored. The Duke 200 (16.5 s), CB150R (18.2 s) and CBR150R (18.4 s) were
  tested before the catalog entries' first years (2017, 2017 and 2021). The
  CB150R and CBR150R are earlier generations. The Duke 200 is the same
  first-generation machine as the 2017 entry (see the leads).
- **GridOto's 2022 R15M test (223247870).** It prints 0-60, 0-100 and 201 m
  times only. It is the session of the R15M row already scored.
- **The first CBR150R ride (232511617) and the Supra GTR first impressions
  (232044557).** Neither prints any timed figures.
- **MotorPlus, January 2018, Satria F150 injected vs carburetted.** It names
  the Racelogic and a 173 cm / 65 kg tester but prints no figures.
- **detik, April 2016.** Its 201 m drag runs name no timing equipment and
  identify only the Satria F150.

## 3. Changes

- **CB150R StreetFire (Indonesia).** GridOto's test is a `BENCHMARKS` row
  for 2018. It is timed from first motion (Racelogic, Indonesian outlet) and
  carries no conditions: the page states no rider, venue or dyno. The bike is
  now scored on two tests: Otomotif 2021 at +0.01 s (with that test bike's
  15.01 hp on Otomotif's dyno) and GridOto 2018 at +0.20 s (on the catalog's
  14.39 hp at the wheel). The mean is +0.11 s.
- **Raider R150 Fi.** The row cites Otomotif's 11 March 2016 test. It
  carries the printed 115.5 km/h, and the tester ("berpostur 173 cm 64 kg")
  becomes a row condition in `scripts/benchmark_conditions.json`. With the
  lighter rider the sim is quicker: −0.35 s becomes −0.50 s. The sim's
  402 m speed is not used for the score.
- **Autofun.** Autofun's method page (27 March 2021) says it times with a
  Racebox and does not say whether a 1 ft rollout is used. Its four tests of
  catalog bikes are recorded in `scripts/racebox_tests.json` as "excluded",
  under the Racebox rule (reports/racebox_rollout_2026_12_16.md). Each
  appears in two Autofun articles with the same figures, so each is one
  session. Autofun gives its rider as 75 kg for the R15M and CBR150R tests
  (76 kg in the CBR150R's own article). That makes them the only Indonesian
  tests here run with the sim's default rider. They are 0.4-0.5 s slower
  than GridOto's 2022 runs of the same two bikes.

## 4. Supra GTR 150: held for a band change

The catalog entry runs from 2018, but Astra Honda's parts catalogue is dated
1 March 2016 and Otomotif tested the bike in June 2016. That 2016 test
reaches the entry only through `SAME_PLATFORM_FALLBACKS`, and an
out-of-range fallback is scored alone. If GridOto's in-range 2020 test were
added as it stands, it would take the binding and the 2016 test (which
carries its own dyno power) would drop out. Moving the entry's first year to
2016 lets both score. That rename touches several files, as the R15 V3 one
did (PR 320), so it goes in its own change.

## 5. Effect

`reports/acc_final_2026_12_16_commuter_second_tests.json`:

| | Before | After |
| --- | --- | --- |
| Headline (283 runs) | 0.2193 s, bias −0.0404 | 0.2203 s, bias −0.0406 |
| Commuter under 150 cc (8) | 0.2618 s, bias −0.2589 | 0.2962 s, bias −0.2669 |
| Entry 150-200 cc (11) | 0.2893 s | 0.2893 s |
| Within 0.10 s | 91 | 90 |
| Rows with stated conditions | 185 | 186 |

The regression comes from truthful data: one more measured test, and one
tester's weight that the source prints. It is recorded with
`ALLOW_REGRESSION`. No physics or catalog value changes, and the baselines
are bit-identical.

## 6. Leads

- **Otomotif's testers are light.** Every Otomotif test in the corpus that
  names its tester names 57-65 kg. Ten rows now carry that weight (R25,
  MT-25, ZX-25R, Z650, CB650F, Apache, NS200, the 2014 R15, CBR250RR SP and
  the Satria). A tester of 173 cm and 64-65 kg appears in Otomotif's 2014
  R15 and 2016 Satria tests and in MotorPlus's 2018 Satria test. The other
  Indonesian rows run at the default 75 kg.
  A lighter rider would close the R15 V3's 2017 gap
  (reports/r15_v3_siblings_2026_12_16.md: 65 kg is −0.25 s). It would widen
  the commuters' quick bias, though: on the Raider, 64 kg moved −0.35 s to
  −0.50 s. Stating no rider leaves the rows at the default.
- **CB150R wheel power.** The catalog simulates 14.39 hp at the wheel.
  Otomotif's 2021 test bike made 15.01 hp on its Dynojet, and at that power
  the 2018 test would sit near −0.09 s.
- **Supra GTR 150 band to 2016 (sec. 4).** The Raider R150 Fi has the same
  shape: the Indonesian Satria F150 FI went on sale in February 2016 and the
  entry starts in 2017. There is no second Satria test to unlock, though.
- **Duke 200.** Otomotif's 2014 list times the first-generation Duke 200 at
  16.5 s. The catalog entry starts in 2017 and is scored on MotoStatz alone.
  Before that test can count, someone needs to check whether the 2017 update
  changed the machine.
