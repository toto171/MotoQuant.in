# Measured tests from Duet task 3 (24 December 2026)

The owner ran task 3 of the Duet pack: find measured quarter-mile or 0-400 m
tests for the bikes scored only on estimates, aggregator figures or owners'
runs. The results hold 127 tests of 48 bikes, each read twice. This is what
was done with them. The data, test by test with both reads, is
`scripts/duet_measured_tests.json`; `tests/test_duet_measured_tests.py` ties
it to the rows in `scripts/validation_sweep.py`.

## 1. Result

* 71 tests are labelled right bike and year, and one more fits another
  catalog entry (Otomotif's 2015 Versys 650). Of these 72, **31 are scored**
  (22 as rows, 9 as second tests), 7 were already in the corpus and 34 are
  recorded but not scored (18 of them Dueruote's, section 2).
* 11 bikes left an estimate, an aggregator figure or an owner's run for a
  measured test; 4 bikes are scored for the first time (2021 Hayabusa and
  its 25th Anniversary edition, 2019 Dominar 400, Classic 350).
* Two rows that scored a bike on another bike's time are gone (Versys 1000
  and Versys 1000 SE), and the RD500LC's Cycle figure, a Japanese-market
  RZV500R, gave way to Motociclismo's test of the European bike (section 5).
* The figures below are on the catalog as split by model year the same day
  (PR 385). Each test sits on the row of its own model year: Cycle World's
  2016 701 Supermoto on the 2016 row, ZigWheels' 2017 Pulsar NS 200 on the
  2017-2020 row.
* No simulated time moved. The 266 bikes whose tests did not change score
  0.2191 s before and after. The headline went from **0.2234 s over 293 to
  0.2411 s over 297** (bias -0.0357 to -0.0495 s), because the 26 bikes whose
  tests changed now count at a combined weight of 16.1 instead of 8.4, and
  the simulation is further from their measured tests (0.498 s) than it was
  from their estimates (0.319 s). Section 6 has the classes.

## 2. One rule per publication

Each rule was settled on what the publication says about its method and on
how its tests of a bike agree with other publications' tests of the same
bike, before the error against the simulation was looked at.

| Publication | Scored | Rule | Evidence |
|---|---|---|---|
| Dueruote (Italy) | no | Recorded, not scored. | Its test pages name no timing device, track, rider or load: the R 1250 GS page (re-read 2026-12-24) states only a weather table ('Condizione della prova') and that all its measurements are made with a full tank. Against other publications' tests of the same 11 bikes its 0-400 m is slower on 10, by about 0.4 s on average (R 1250 GS +0.55 s against inSella, R1200GS +0.4, Africa Twin +0.8, GSX-S1000GT +0.6, CBR250R +0.6, Thruxton R about +0.55 against Cycle World, 701 Supermoto about +0.3, V-Strom 650 +0.3, Hayabusa +0.4 against Bennetts, V85 TT -0.15), and its exit speeds are about 2.5 % lower. A source that states no method and sits half a second from the instrumented tests cannot be given a timing convention without choosing the result (the rule scripts/racebox_tests.json applies to Racebox rows). Settled on the method statements and the test-against-test comparison, before any sim error was looked at. |
| inSella (Italy) | yes | The existing rule: 'prova' pages with a Rilevamenti table and a named logger, timed from first motion over 400 m, weight 1.0, no conditions (scripts/insella_tests.json). Summary pages ('quanto fa', used-bike guides) are not scored. |  |
| Otomotif, GridOto, OtoRider (Indonesia) | yes | The existing rule: Racelogic tests, timed from first motion over 402 m, weight 1.0; a stated tester weight and Dynojet 250i power are row conditions. |  |
| ZigWheels and BikeDekho (India, one test team) | yes | Timed from first motion (Racelogic VBox default; no rollout setting stated anywhere). Weight 1.0 where the test's own page names the VBox, 0.7 (magazine) where the page names no device. | The team's road tests name the meter in 2017 ('Strapping on our VBox equipment', Pulsar NS 200), 2018 ('Putting the 250 Duke through the VBox performance test') and 2021 ('our V-BOX testing data'). The 2017 FZ25, 2019 Dominar 400, 2019 CB300R, 2019-20 BikeDekho table and 2021 F250 pages name none (re-read 2026-12-24). |
| Bennetts BikeSocial (UK) | yes | Only the tests by its professional tester (Bruce Dunn) with a datalogger on a runway are scored: weight 1.0, timed from first motion (an on-board GPS logger, no start beam: the basis inSella's rows have), quarter mile. No weight or dyno conditions: the pages do not say what the 'measured' figures include. Features ridden by their author are not scored. | 2021 Hayabusa page: '2D GPS datalogger', the 0.8-mile runway at Sywell Aerodrome, a stock bike (re-read 2026-12-24). The three UK MCN rows already in the corpus are by the same tester and stay on the undocumented default, because their labels cite no page that names the logger: a lead. |
| Cycle World (US) | yes | The existing rule: magazine tier 0.7, North-American rollout, quarter mile; a strip named in the test is a strip row. The dyno figure is a row condition; 'Cycle World Measured Wet Weight' is used as printed; a 'Dry weight' is not used without the printed fuel capacity; a full test-conditions block (1970s) is used. Tests from March 2008 to May 2011 fall under the high-desert profile. |  |
| Motorcycle Consumer News (US) | yes | The existing tier for a read primary: instrumented 1.0, North-American rollout. The Performance Index states 'measured by Stalker radar' and 'corrected for altitude and barometric pressure', so no weather is set; its wet weight and rear-wheel power are row conditions. |  |
| Motociclismo, Motosprint, InMoto (Italy, print road tests) | yes | Their own measured 0-400 m with the exit speed: scored over 400 m against the sim's 400 m split and its speed at 400 m. Timing convention undocumented (the default). Weight 1.0 where the page names its timing equipment (Motociclismo 12-1985: Nord Electronic), else 0.7. Stated load and weather are row conditions. |  |
| Young Machine (Japan) | yes | Its own measured 0-400 m at JARI: scored over 400 m, timing undocumented (the default), weight 0.7 (no instrument named). The page says surface, temperature and rider differ between its tests and states none for this one. |  |
| Bike magazine (UK) | no | One test in the results, which its own source calls compromised: not scored. |  |
| Sport Rider / Motorcyclist (US) | yes | Existing rows; nothing new in the results. |  |

Two reads of one publication count as one source, so no test is scored
twice. Italian and Japanese tests time 400 m and are scored against the
simulation's 400 m split and its speed at 400 m; Indonesian tests time 402 m.

## 3. Tests scored

`sim - test` is the simulated time under the test's own timing, distance and
stated conditions, minus the printed time.

| Bike (row year) | Publication | Printed | Distance | Timing | Weight | sim - test (s) |
|---|---|---|---|---|---|---|
| Suzuki RG500 (1985) | Motociclismo (Italy) | 11.402 s @ 191.490 km/h | 400 m | rollout 1ft (undocumented) | 1.0 | -0.33 |
| Suzuki RG500 (1986) | Motosprint (Italy) | 11.23 s @ 193.909 km/h | 400 m | rollout 1ft (undocumented) | 0.7 | -0.27 |
| BMW R 1250 GS (2023) | Bennetts BikeSocial (tester Bruce Dunn) | 11.22 s @ 123.5mph | 402 m | first motion (onboard logger) | 1.0 | +0.30 |
| BMW R 1250 GS (2021) | Cycle World | 12.02 s @ 117.19 mph | 402 m | rollout 1ft (na magazine) | 0.7 | -0.68 |
| BMW R 1250 GS (2019) | inSella (Italy) | 11.3 s | 400 m | first motion (onboard logger) | 1.0 | +0.18 |
| BMW R1200GS (2014) | Cycle World | 11.07 s @ 119.44 mph | 402 m | rollout 1ft (na magazine) | 0.7 | +0.18 |
| Royal Enfield Classic 350 (2022) | OtoRider | 19.8 s | 402 m | first motion (device default) | 1.0 | -0.72 |
| Bajaj Dominar 400 (2019) | ZigWheels | 15.53 s @ 134.48kmph | 402 m | first motion (device default) | 0.7 | -0.50 |
| Bajaj Pulsar NS 200 (2017) | ZigWheels (India) | 18.35 s @ 112.90kmph | 402 m | first motion (device default) | 1.0 | -1.34 |
| Benelli TNT 600i (2014) | inSella (Italy) | 13.2 s | 400 m | first motion (onboard logger) | 1.0 | -0.63 |
| Honda CB 300R (2019) | ZigWheels | 15.57 s @ 132.21kmph | 402 m | first motion (device default) | 0.7 | -0.25 |
| KTM Duke 250 (2018) | BikeDekho (India) | 16.45 s @ 124.97kmph | 402 m | first motion (device default) | 1.0 | -0.59 |
| Royal Enfield Continental GT 650 (2019) | Cycle World | 13.89 s @ 96.46 mph | 402 m | rollout 1ft (na magazine) | 0.7 | +0.06 |
| Suzuki Gixxer 250 (2019) | BikeDekho (India) | 16.98 s @ 119.94kmph | 402 m | first motion (device default) | 0.7 | -0.54 |
| Yamaha FZ25 (2017) | ZigWheels | 17.32 s @ 117.22kmph | 402 m | first motion (device default) | 0.7 | +0.30 |
| Aprilia RS250 (1998) | InMoto (Italy) | 12.5 s @ 172,5 km/h | 400 m | rollout 1ft (undocumented) | 0.7 | +1.02 |
| Honda CBR 250R (2011) | Cycle World | 16.15 s @ 77.54 mph | 402 m | rollout 1ft (na magazine) | 0.7 | -0.43 |
| Honda CBR 250R (2013) | Cycle World | 15.96 s @ 77.69 mph | 402 m | rollout 1ft (na magazine) | 0.7 | -0.23 |
| Honda CBR 250R (2011) | Motorcycle Consumer News | 16.32 s @ 75.83 mph | 402 m | rollout 1ft (na magazine) | 1.0 | -0.08 |
| Honda CBR 250R (2011) | inSella (Italy) | 16.5 s | 400 m | first motion (onboard logger) | 1.0 | -0.51 |
| Honda RC30 (VFR750R) (1990) | Cycle World | 12.07 s @ 124.13 mph | 402 m | rollout 1ft (strip beam) | 0.7 | -1.05 |
| Honda RC30 (VFR750R) (1988) | Cycle World | 11.84 s @ 120 mph | 402 m | rollout 1ft (na magazine) | 0.7 | -0.82 |
| Kawasaki 750 H2 Mach IV (1972) | Cycle World | 12.72 s @ 103.80 mph | 402 m | rollout 1ft (na magazine) | 0.7 | -0.95 |
| Triumph Thruxton 1200 R (2016) | Cycle World | 11.66 s @ 115.45 mph | 402 m | rollout 1ft (na magazine) | 0.7 | -0.07 |
| Yamaha RD500LC (1984) | Motociclismo (Italy) | 11.955 s @ 183.673 km/h | 400 m | rollout 1ft (undocumented) | 0.7 | +0.80 |
| Husqvarna 701 Supermoto (2016) | Cycle World | 12.50 s @ 105.39 mph | 402 m | rollout 1ft (na magazine) | 0.7 | -0.48 |
| Bajaj Pulsar F250 (2021) | ZigWheels | 17.19 s | 402 m | first motion (device default) | 0.7 | -0.30 |
| Suzuki RGV250 Gamma (1991) | InMoto (Italy) | 12.6 s @ 167,8 Km/h | 400 m | rollout 1ft (undocumented) | 0.7 | +1.18 |
| Suzuki Hayabusa (2021) | Bennetts BikeSocial (tester Bruce Dunn) | 9.89 s @ 146.3mph | 402 m | first motion (onboard logger) | 1.0 | +0.44 |
| Suzuki Hayabusa (2021) | Young Machine | 10.017 s | 400 m | rollout 1ft (undocumented) | 0.7 | +0.01 |
| Kawasaki Versys 650 (2015) | Otomotif / Otomotifnet | 13.9 s | 402 m | first motion (device default) | 1.0 | -0.71 |

Conditions the pages state are in `scripts/benchmark_conditions.json` (12
new rows): the test bike's dyno power for eight Cycle World tests, with the
measured wet weight where the page prints one (R 1250 GS 12/21, 750 H2 3/72,
whose 1972 panel also gives the rider's weight, half a tank and the weather);
Motorcycle Consumer News's wet weight and rear-wheel power; the tester's
weight and the Dynojet reading in Otomotif's Versys 650 test; the weighed
bike and rider in Motociclismo's RG500 test and the weather in Motosprint's.

## 4. Tests not scored

| Bike | Publication | Printed | Why |
|---|---|---|---|
| BMW R 1250 GS (2019) | Bennetts BikeSocial (Simon Hargreaves) | 11.7 s @ 118.4mph | A feature ridden by its author with a VBOX Sport, who calls himself 'ham-fisted at standing starts'; 0.48 s slower than the same site's professional tester on the same model. The Bruce Dunn test is the one scored. |
| BMW R 1250 GS (2019-2020) | Dueruote (Italy) | 12.0 s @ 190,2 km/h | Dueruote names no timing device, track, rider or load (rule 'dueruote'). |
| BMW R 1250 GS (2022) | Dueruote (Italy) | 11.7 s @ 191,6 km/h | Dueruote names no timing device, track, rider or load (rule 'dueruote'). |
| BMW R1200GS (2018) | Bennetts BikeSocial (Simon Hargreaves) | 12.04 s @ 113.2mph | The same feature as the R 1250 GS row above (author riding, VBOX Sport, 12.04 s for the 2018 R1200GS): not the site's professional test. |
| BMW R1200GS (2013) | Dueruote (Italy) | 12.1 s @ 185,4 km/h | Dueruote names no timing device, track, rider or load (rule 'dueruote'). |
| BMW R1200GS (2015) | Dueruote (Italy) | 12.3 s @ 187,8 km/h | Dueruote names no timing device, track, rider or load (rule 'dueruote'). |
| BMW R1200GS (2014) | Motorcyclist / Sport Rider (sister titles, one test) | 11.33 s @ 122.9 mph | Already in the corpus. Already in the corpus: the Sport Rider 10/14 second test of the R1200GS (11.33 s) is this pass (Motorcyclist and Sport Rider shared the test). |
| BMW R1200GS (2013) | inSella (Italy) | 11.8 s | Printed in a used-bike guide, not on a 'prova' page with its Rilevamenti table and logger line. |
| Honda CRF1100L Africa Twin (2020) | Dueruote (Italy) | 13.5 s @ 170,3 km/h | Dueruote names no timing device, track, rider or load (rule 'dueruote'). |
| Honda CRF1100L Africa Twin (2021) | Dueruote (Italy) | 12.4 s @ 173,1 km/h | Dueruote names no timing device, track, rider or load (rule 'dueruote'). |
| Honda CRF1100L Africa Twin (2020) | inSella (Italy) | 11.6 s | The Africa Twin DCT in Urban trim with its top box: a variant with luggage (the trim rule of scripts/insella_tests.json). |
| KTM 790 Adventure (2019) | Dueruote (Italy) | 12.1 s @ 174,7 km/h | Dueruote names no timing device, track, rider or load (rule 'dueruote'). |
| Kawasaki Versys 1000 SE (2022) | Dueruote (Italy) | 12.0 s @ 183,0 km/h | Dueruote names no timing device, track, rider or load (rule 'dueruote'). |
| Suzuki V-Strom 650 (DL650) (2020) | Dueruote (Italy) | 13.4 s @ 157,7 km/h | Dueruote names no timing device, track, rider or load (rule 'dueruote'). |
| Suzuki V-Strom 800DE (2023) | inSella (Italy) | 12.2 s | Already in the corpus. Already in the corpus (V-Strom 800DE, inSella 12.2 s, second test). |
| Royal Enfield Classic 650 (2025) | inSella (Italy) | 14.92 s | A 'quanto fa' summary page, not a 'prova' page: no logger line, and such pages have disagreed with their tests before. |
| Honda CB650R (2021) | Dueruote (Italy) | 12.3 s @ 177,3 km/h | Dueruote names no timing device, track, rider or load (rule 'dueruote'). |
| KTM Duke 250 (2019 (New Duke 250)) | Gridoto (same publisher group as Otomotif) | 16.1 s @ 128,7 km/jam | Already in the corpus. Already in the corpus (Otomotif's 2017 test of the New Duke 250, 16.1 s @ 128.7 km/h; GridOto's 2019 page reprints it). |
| Royal Enfield Continental GT 650 (2021) | Otomotif / Otomotifnet | 15.5 s @ 140,3 km/jam | Left out on 2026-12-15 (reports/otomotif_test_rides_2026_12.md): the tester reports the clutch slipping in the run. |
| Suzuki GSX-S1000 (2021) | inSella (Italy) | 10.04 s | Left out on 2026-12-15: the 10,04 s cell sits on a table that shares its other cells with the GSX-S1000 GT page and is 3.1 robust deviations quick of its own 0-100 km/h and 0-1000 m (scripts/insella_tests.json). |
| Yamaha MT-03 (2025 (picture file named "2025 Yamaha MT-03 Ice Storm"; text gives no year)) | inSella (Italy) | 14.04 s | A 'quanto fa' summary page, not a 'prova' page: no logger line, and such pages have disagreed with their tests before. |
| Honda CBR 250R (2013) | Dueruote (Italy) | 17.1 s @ 119,4 km/h | Dueruote names no timing device, track, rider or load (rule 'dueruote'). |
| Honda CBR 250R (2014) | Otomotif / Otomotifnet | 16.2 s | Already in the corpus. Already in the corpus (Otomotif's New CBR250R test, 16.2 s). |
| Honda CBR 250R (2011-2013 (previous CBR250R, exact year not stated)) | Otomotif / Otomotifnet | 16.3 s | Quoted second-hand, and the tested year is not exact. |
| Honda CBR 250R (2013) | Sport Rider | 15.84 s @ 79.16 mph | Already in the corpus. Already in the corpus (Sport Rider 4/13, 15.84 s). |
| Honda NS400R (1985) | Motosprint (Italy) | 12.06 s @ 178.133 km/h | Conflicts with the row the bike is scored on (13.03 s @ 164.2 km/h from the same archive's table): 12,06 s at 178,133 km/h needs about 74 % of the bike's own dyno peak as mean power, where the same magazine's RG500 test needs 65 %. A lead, not a row, until one of the two is traced to its issue. |
| Kawasaki 750 H2 Mach IV (1975) | Cycle World | 13.06 s @ 99.55 mph | The 1975 bike is the later 71 bhp version; the catalog has one H2 entry at the 1972 rating (74 hp). A lead for a row split, not a test of the catalog bike. |
| Suzuki GSX-S1000GT (2022) | Dueruote (Italy) | 11.1 s @ 212,3 km/h | Dueruote names no timing device, track, rider or load (rule 'dueruote'). |
| Suzuki GSX-S1000GT (2022) | inSella (Italy) | 10.5 s | Left out on 2026-12-15: the GT with its cases, on a 2024 reprint of the 2022 table (scripts/insella_tests.json). |
| Triumph Daytona 675 (2013) | Sport Rider | 10.32 s @ 136.0 mph | Already in the corpus. Already in the corpus (Sport Rider 7/13, 10.32 s). |
| Triumph Thruxton 1200 R (2016) | Dueruote (Italy) | 12.5 s @ 177,7 km/h | Dueruote names no timing device, track, rider or load (rule 'dueruote'). |
| Kawasaki Versys 650 (2022-2025 (not stated; article 25 April 2025, picture files dated 2022)) | inSella (Italy) | 13.7 s | A summary page, not a 'prova' page: no logger line. |
| Husqvarna 701 Supermoto (2017) | Dueruote (Italy) | 13.1 s @ 166,5 km/h | Dueruote names no timing device, track, rider or load (rule 'dueruote'). |
| KTM 690 Duke R (2013) | Dueruote (Italy) | 12.7 s @ 168,2 km/h | Dueruote names no timing device, track, rider or load (rule 'dueruote'). |
| Suzuki Hayabusa (2021-on) (2021) | Bike magazine (UK), Michael Neeves | 10.36 s @ 145.9mph | The source itself says the run was about 0.4 s slower than the bike can do, from two runs. |
| Suzuki Hayabusa (2021-on) (2021) | Dueruote (Italy) | 10.3 s @ 229,1 km/h | Dueruote names no timing device, track, rider or load (rule 'dueruote'). |
| Suzuki Hayabusa (2021-on) (2021) | ZigWheels (India) | 10.78 s @ 218.73kmph | Run in the monsoon; the source says conditions were far from perfect. |
| Suzuki Hayabusa (2021-on) (2022) | Cycle World | no exact time @ 145 mph | No exact time: the page says only 'low 10s'. |
| Moto Guzzi V85 TT (2019-2023) (2019) | Dueruote (Italy) | 14.0 s @ 155,1 km/h | Dueruote names no timing device, track, rider or load (rule 'dueruote'). |
| Moto Guzzi V85 TT (2019-2023) (2021-2022) | Dueruote (Italy) | 13.5 s @ 155,5 km/h | Dueruote names no timing device, track, rider or load (rule 'dueruote'). |
| Moto Guzzi V85 TT (2019-2023) (2019) | inSella (Italy) | 13.9 s | Already in the corpus. Already in the corpus (V85 TT, inSella 13.9 s). |

The other 55 tests in the results are labelled a different model year,
variant or market by the results themselves and are not listed.

## 5. Existing rows the results questioned

* **Kawasaki Versys 1000 2019 and Versys 1000 SE 2022, 12.96 s @ 160 km/h, 'KawasakiVersysForum owner timeslip (12.96s @ 99.15 mph)'.** 12.96 s @ 99.15 mph is Motorcycle Consumer News's November 2007 test of the Versys 650, as its Performance Index (Winter 14/15) prints it: 'Versys 650 | 11/07 | ... 58.7 | 41.5 | 453 | 46.5 | 117 | 4.86 | 14.19 | 12.96 | 99.15'. Read twice on 2026-12-24. Both rows removed (another bike's time). The benchmark review had held both, so no score changes.
* **Yamaha RD500LC 1985, 11.77 s @ 188.3 km/h, 'Cycle magazine 1984-85 (via Hagerty retrospective; US-market RZ500 = RD500LC export spec)'.** The Hagerty piece the label cites says Cycle's 11.77 s @ 117 mph was run on a Japanese-market RZV500R (aluminium frame, 173 kg dry, 7 kg lighter than the RD). Re-read on 2026-12-24. The state of tune of that bike is not known, so the pass fits neither catalog entry for certain. Row removed; the RD500LC is scored on Motociclismo's test of the European bike.
* **MV Agusta F3 RR 2024, 10.5 s.** No test of the F3 RR exists in the results either; the row has been labelled unverified (weight 0.5) since 2026-12-15. None.
* **Royal Enfield Classic 350 2021, DERIVED 22.5 s.** OtoRider measured 19.8 s. The derived row stays in the group (weight 0.1, held by the benchmark review); the bike is scored on the measured row.
* **Derived or aggregator rows of the Pulsar NS 200 (15.7 s), Dominar 400 (13.2 s), CB 300R (15.1 s), Gixxer 250 (16.1 s), Pulsar F250 (15.0 s), R 1250 GS (11.3 s).** Each bike has a measured test of the same model year in the results. Replaced by the measured row of that year.
* **Aggregator rows of the R1200GS 2014 (11.07 s), Continental GT 650 2019 (13.9 s), 701 Supermoto 2018 (12.5 s), RC30 1989 (11.8 s).** Each is a copy of a printed Cycle World test in the results (5/14, Issue 3 2019, 6/16 web, 2/88). Re-cited to the printed test with its exact figures, speed and year.

## 6. Accuracy

Weighted sweep, metric version 7, `reports/acc_final_2026_12_24_duet_measured_tests.json`
against `reports/acc_final_2026_12_24_splits_gearing.json`. Reference times
bit-identical (10.0798 / 10.1155 / 10.0834 s).

| | Before | After |
|---|---|---|
| Headline | 0.2234 s over 293 | 0.2411 s over 297 |
| Bias | -0.0357 s | -0.0495 s |
| Summed weight | 240.1 | 250.9 |
| 266 bikes with unchanged tests | 0.2191 s | 0.2191 s |
| 26 bikes whose tests or weights changed | 0.319 s at weight 8.4 | 0.498 s at weight 16.1 |
| 5 bikes scored for the first time | | 0.502 s at weight 3.6 |
| Bikes on a measured test (weight 0.7 or more) | 223 | 240 |
| Finish-speed error | 3.85 km/h | 3.92 km/h |
| Within 0.10 / 0.20 s | 87 / 162 | 83 / 158 |
| Tests run under stated conditions | 187 | 199 |
| Generic day throughout | 0.2479 s | 0.2589 s |
| Pass noise (tests of one bike) | 0.181 s over 137 pairs | 0.211 s over 162 pairs |

The fifth first-time bike is the 2016 701 Supermoto: Cycle World's test of
the 2016 bike scores the 2016 row, and the 2017-2023 row, which had been
scored on an aggregator's copy of that test, is no longer scored.

| Class | n | Before (s) | After (s) | What moved it |
|---|---|---|---|---|
| two-stroke | 9 | 0.4157 | 0.5911 | RS 250 +1.02 and RGV250 +1.18 on InMoto's tests (estimates counted 0.02 and 0.06 before); 750 H2 -0.49 on two tests; RD500LC +0.80 on Motociclismo's test (+1.03 on the Cycle figure) |
| entry-150-200 | 10 | 0.2648 | 0.3871 | 2017-2020 Pulsar NS 200 -1.34 on ZigWheels' VBox test (estimate +0.97 at weight 0.1 before) |
| mid-twin-500-700 | 10 | 0.3961 | 0.4517 | Versys 650 -0.71 on Otomotif's test (aggregator -0.11 at half weight before) |
| entry-200-300 | 17 | 0.1654 | 0.2164 | CB300R, FZ25, Pulsar F250, Gixxer 250 on Indian tests; second tests of the Duke 250 and CBR250R |
| single-300-500 | 21 to 23 | 0.3813 | 0.4011 | Classic 350 -0.72 and Dominar 400 -0.50 scored for the first time; 2016 701 Supermoto -0.48 |
| big-road-1100+ | 9 to 11 | 0.1666 | 0.1878 | 2021 Hayabusa +0.26 on two tests, 25th Anniversary +0.44 |
| litre-sport-600-1000 | 81 | 0.1778 | 0.1865 | RC30 -0.93 on two Cycle World tests; TNT 600i -0.63 on inSella's |
| adventure | 18 | 0.2568 | 0.2446 | R 1250 GS +0.00 on three tests at full weight |
| sport-twin-600-1300 | 51 | 0.1732 | 0.1662 | Continental GT 650 +0.06, Thruxton 1200 R -0.07 on Cycle World's tests |

The other seven classes did not move. The class noise floors rose with the
pass noise (new second tests are further apart than the Sport Rider repeats
that set it before: the CBR250R's six tests span 0.66 s, the 750 H2's two
0.72 s, the R 1250 GS's three 0.8 s), so the gap to the floor shrank for the
classes whose error did not change.

By source family, the new ones: ZigWheels and BikeDekho 7 tests, bias
-0.51 s, error 0.59 s; Bennetts 3 scored bikes, +0.37 s. Both are small
samples. The headline without ZigWheels and BikeDekho is 0.2338 s.

The Pulsar NS 200 is the widest miss among the new tests. Otomotif timed
the 2012 bike at 17.3 s and the simulation matches it; ZigWheels timed the
2017 bike at 18.35 s. Two measured tests of nominally the same machine are a
second apart, and the 2017-2020 row has only the slower one.

## 7. What could not be re-read

24 of the tests were read again in the applying session and agree with the
results; 21 of the 31 scored tests are among them. The other 10 scored
tests rest on the two reads made for the results, because their source is a
page scan or a site that cannot be opened from the cloud container:

* Suzuki RG500, Motociclismo (Italy) 12-1985: Not re-read here: the source is a page scan (image) that this workspace cannot open. Rests on the two Duet reads.
* Suzuki RG500, Motosprint (Italy) Undated scan, pp. 68-72, three-bike test with GSX-R750 and GSX-R1100; text refers to changes made "dalla fine del 1985": Not re-read here: the source is a page scan (image) that this workspace cannot open. Rests on the two Duet reads.
* BMW R1200GS, Cycle World May 2014, p. 52-56, "Class Warfare" comparison, panel on p. 56: Not re-read here: the source is a page scan (image) that this workspace cannot open. Rests on the two Duet reads.
* Royal Enfield Classic 350, OtoRider 29 April 2022: Not re-read here: the site refuses fetches from this workspace. Rests on the two Duet reads.
* Honda CBR 250R, Cycle World April 2011, p.74 (comparison test pp.70-74): Not re-read here: the source is a page scan (image) that this workspace cannot open. Rests on the two Duet reads.
* Honda CBR 250R, Cycle World March 2013, p.38 (comparison test pp.34-38): Not re-read here: the source is a page scan (image) that this workspace cannot open. Rests on the two Duet reads.
* Honda RC30 (VFR750R), Cycle World June 1990, p.66 (comparison test pp.61-70): Not re-read here: the source is a page scan (image) that this workspace cannot open. Rests on the two Duet reads.
* Honda RC30 (VFR750R), Cycle World February 1988, p.65 (test pp.58-65): Not re-read here: the source is a page scan (image) that this workspace cannot open. Rests on the two Duet reads.
* Kawasaki 750 H2 Mach IV, Cycle World March 1972, p.37 (road test pp.34-37): Not re-read here: the source is a page scan (image) that this workspace cannot open. Rests on the two Duet reads.
* Yamaha RD500LC, Motociclismo (Italy) 10-1984 (result reprinted in 12-1985, p.135): Not re-read here: the source is a page scan (image) that this workspace cannot open. Rests on the two Duet reads.

## 8. Leads

* Moto Guzzi V85 TT: three tests of the 2019-2023 bike agree (inSella 13,9 s; Dueruote 14,0 and 13,5 s), and inSella's 2024 V85 Strada, with variable valve timing, ran 12,8 s. The catalog entry was split by year on 24 December 2026 (2019-2020, 2021-2023, 2024-2026), so the 2019 test no longer scores the later bikes. The 2024-2026 row has no test: the Strada is the road version of the V85 TT (cast wheels, less bodywork), a variant, and would need a platform-sibling entry to score it.
* Kawasaki 750 H2: Cycle World's March 1975 test (13.06 s) is of the later 71 bhp version; the catalog has one entry at 74 hp.
* Honda RC30: the sim is 0.8 to 1.1 s quick of both printed Cycle World tests (catalog 110 hp since the 24 December rating pass; the panels give a claimed 112 bhp) with a finish speed within a few km/h. The text blames an 80-mph first gear: the launch, not the power, is the gap.
* Honda NS400R: Motosprint's 12,06 s at 178,133 km/h against the 13.03 s @ 164.2 km/h the bike is scored on; neither is traced to an issue.
* Motorcycle Consumer News Performance Index (Winter 14/15) lists an R1200GS '13 test (8/13, 11.8 s @ 116.69 mph) and a Versys 650 '12 test (6/12, 12.66 s @ 100.62 mph). Read once only, and the R1200GS row repeats its neighbours' power and weight cells: not used.
* BikeDekho's 15 July 2020 table also prints a Dominar 250 quarter mile (17.70 s @ 118.46 km/h); the catalog's Dominar 250 has no test. Read once here and not in the results: not used.
* The three UK MCN rows (ZZR1400 2006, Ninja H2 2015, Diavel V4 2023) are by the tester whose Bennetts pages name an on-board GPS datalogger. If their MCN pages name it too, they belong on first motion like the Bennetts rows.
* Royal Enfield Classic 350 Halcyon and Goan Classic 350 simulate 0.6 s quicker than the Classic 350 they are trims of (18.4 against 19.0 s from first motion): the three catalog entries disagree on something other than paint. Until that is settled they keep the derived 2021 row (held) and do not borrow OtoRider's measured test, which would put the Halcyon 1.4 s quick.
* Two-stroke 250s: the sim is 1.0 to 1.2 s slow of InMoto's RS 250 and RGV250 tests over 400 m while its speed at 400 m is within 3 km/h of the printed one: the time is lost early in the run, not in power.
* Kawasaki 750 H2: Cycle World's 12.72 s @ 103.8 mph and the 12.0 s the bike was scored on are 0.7 s apart for the same model year; the 12.0 s row is cited through Wikipedia and has no speed.
