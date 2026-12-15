# A third MT-15 test and five Indonesian commuter tests (December 2026)

The 150-200 cc entry class has been the weakest drag class for months, and
most of its error came from one article. Both catalog MT-15s were scored on
OtoRider's 19.6 s test (2019), which two other measured tests of the same
155 cc engine contradict. The best lever was a third measured MT-15 test.
The commuter class had four rows, one of them an owner timeslip, so it was
not yet a measurement of the class.

This pass adds six rows from Otomotif (Indonesia), all timed with a
Racelogic box:

- one MT-15 test;
- five tests of four Indonesian 150 cc commuters.

Every page was read twice. The second read was blind: a fresh agent got only
the URL and the bike's name.

## Reads and decisions

| Row | Source | 0-402 m | Speed at 402 m | Binds |
|---|---|---|---|---|
| Yamaha MT-15 2021 | Otomotif, "Adu Akselerasi dan Top Speed All New CB150R dan MT-15, Menang Mana?" (21 May 2021) | 17.3 s | 114.3 km/h | MT-15 V2 (2021-24), in range |
| Yamaha Y15ZR 2015 | Otomotif, "Data Lengkap Test Ride Yamaha MX King 150, 201 Meter Dalam 12 Detik" (8 April 2015) | 19.3 s | not printed | Y15ZR (2015-20), in range |
| Yamaha Y15ZR 2016 | Otomotif, "Ini Dia 25 Motor Terkencang Di Bawah 250cc Versi OTOMOTIF" (28 June 2016), MX King 150 | 18.6 s | not printed | Y15ZR, second test |
| Suzuki Raider R150 Fi 2016 | the same list, "All New Suzuki Satria F150" | 17.5 s | not printed | Raider R150 Fi (2017-26), same-platform fallback |
| Honda Sonic 150R 2016 | the same list, "New Honda Sonic 150R" | 18.4 s | not printed | Sonic 150R (2015-22), in range |
| Honda Supra GTR 150 2016 | Otomotif, "Hasil Test Ride Lengkap Honda Supra GTR 150..." (19 June 2016) | 18.2 s | 111.5 km/h | Supra GTR 150 (2018-24), same-platform fallback |

Both reads agree on every figure.

**MT-15.** The article's MT-15 block prints 0-60 km/h in 3.5 s, 0-100 km/h
in 10.7 s, 0-100 m in 6.7 s (82.7 km/h), 0-201 m in 10.6 s (99.6 km/h) and
0-402 m in 17.3 s (114.3 km/h). It does not say when the MT-15 was timed or
which model year it was. The CB150R half of the article is Otomotif's
27 May 2021 test, which is already a row. So the MT-15 row carries the
article's year, 2021, and binds the 2021-24 catalog MT-15. The 2019-20
MT-15 keeps OtoRider's 2019 row. No rider weight, venue or dyno figure is
given for the MT-15.

**MX King 150 = Y15ZR.** The Jupiter MX King 150 is Yamaha Indonesia's name
for the 150 cc liquid-cooled underbone that Malaysia sells as the Y15ZR
(149.7 cc, 15.4 PS claim, the same frame). The catalog has it as the Y15ZR,
so both MX King tests score that entry. One more catalog entry, the Exciter
150 (Vietnam), is the same machine. It is not bound: the benchmark review
holds a time that one publisher gives for two catalog bikes.

The April 2015 test and Otomotif's MX King vs Satria F150 comparo of
24 April 2015 print the same figures, so they are one test. The June 2016
list's MX King times (18.6 s, 0-201 m 11.5 s) are not those (19.3 s, 0-201 m
12 s). The list keeps each bike's best run, so this is a later session and
a second test of the same bike. The two dyno readings of the bike disagree
(12.24 hp on a Dynomite, 13.56 hp on a Dynojet 250i), so no power condition
is set.

**The 2016 list.** The list states its method: a Racelogic Performance Box,
at least five runs per bike on a 1 km track, best run kept. Its rows that
are already in the corpus all match their own articles: the Ninja RR Mono
(15.8 s), CBR250R (16.2 s), Apache RTR 200 4V (18.1 s), Pulsar 200NS (17.3 s)
and the 2014 R15 (18.5 s). No separate article was found for the Satria F150
FI or the Sonic 150R, so their rows cite the list.

The "All New" Satria F150 is the fuel-injected model. Otomotif's
16 February 2016 article gives its claim as 13.6 kW at 10,000 rpm and its
fuel system as injection, so it was on sale by then. It is the bike sold
elsewhere from 2017 as the Raider R150 Fi.

The Supra GTR 150 is not on the list, although Otomotif had timed it nine
days earlier. A magazine's lead time would explain that. The list does not
contradict the test.

**Fallbacks.** The catalog's Raider R150 Fi starts in 2017 and its Supra GTR
150 in 2018, while both tests are from 2016. Each pair is the same engine
and frame, so each catalog bike borrows its 2016 test through
`sweep_lib.SAME_PLATFORM_FALLBACKS`. That list exists for this case, and a
test checks every entry in it.

**Conditions.** The Supra GTR article gives the test bike's power on
Sportisi Motorsport's Dynojet 250i: 14.41 hp at 8,600 rpm. That is the same
dyno as the CB150R and R15 rows, and it is now a row condition
(`scripts/benchmark_conditions.json`). The article does not say "at the
wheel", but a Dynojet 250i measures at the rear wheel. No other row states a
rider weight or venue.

Every binding change is one of the five intended. All 534 catalog bikes'
tests were compared before and after: nothing else moved. The benchmark
review holds no new row and releases none.

## Result

`reports/acc_final_2026_12_15_se_asia_150.json`

| | Before | After |
|---|---|---|
| Headline | 0.2293 s over 267 | 0.2303 s over 271 |
| Same 267 bikes | 0.2293 s | 0.2278 s |
| Weighted bias | -0.029 s | -0.019 s |
| Entry 150-200 (12 bikes) | 0.512 s, bias -0.302 | 0.479 s, bias -0.055 |
| Commuter under 150 | 0.177 s over 4 | 0.280 s over 8 |
| Indonesian press (22 tests) | bias -0.176 s | bias -0.058 s |

The headline rises by 0.001 s, so the change was recorded with
`ALLOW_REGRESSION`. The rise comes from four commuters scored for the first
time. On the same 267 bikes the headline falls by 0.0015 s, all of it from
the MT-15 V2.

Per bike (sim minus test, first motion):

| Bike | Error |
|---|---|
| MT-15 V2 (Otomotif 17.3 s) | +1.00 s, speed at 402 m -0.6 km/h |
| MT-15 V1 (OtoRider 19.6 s, unchanged) | -1.39 s |
| Supra GTR 150 (with its dyno power) | -0.01 s, speed at 402 m +3.6 km/h |
| Sonic 150R | -0.26 s |
| Y15ZR / MX King 150 (mean of 19.3 and 18.6 s) | -0.50 s (-0.85 and -0.15) |
| Raider R150 Fi / Satria F150 FI | +0.69 s |

The Supra GTR enters the ten closest matches at -0.009 s, and the Ninja 650
drops out of them. The top-ten mean goes from ±0.012 s to ±0.011 s.

## What the MT-15 test says

Two measured tests of the same machine are now 2.3 s apart, and the sim sits
between them. Otomotif's splits show where the gap to the sim builds:

| | 100 m | 201 m | 402 m |
|---|---|---|---|
| Otomotif | 6.7 s @ 82.7 | 10.6 s @ 99.6 | 17.3 s @ 114.3 |
| Sim (first motion) | 7.38 s @ 79.2 | 11.49 s @ 96.6 | 18.30 s @ 113.7 |
| Gap | 0.68 s | 0.89 s | 1.00 s |

Most of the gap builds in the first 100 m, and the finish-line speed agrees.
That is the shape of a launch or low-gear difference, not a top-end one. The
sim reaches 60, 80 and 100 km/h in 4.6, 7.7 and 12.5 s; Otomotif prints 3.5,
6.2 and 10.7 s. For 0-100 km/h, BikeDekho (India) timed 12.08 s, close to the
sim, and OtoRider 15.8 s.

The other three measured tests of the 155 cc engine score the R15 V3
(17.62 s), the R15M (17.9 s) and the XSR155 (17.7 s). All three land within
about 0.3 s of the sim, so the Otomotif MT-15 time agrees with its siblings and
OtoRider's does not. In the sim, the catalog MT-15 runs 0.25 s behind the
R15 V3. That gap comes almost entirely from its drag area: 0.80 × 0.46 m²
against the R15's 0.63 × 0.45 m². Giving it the R15's drag area gives
18.04 s. Mass (141 kg) and the 52-tooth sprocket move it by less than
0.2 s.

Nothing in the catalog changes. A single test contradicted by another
measured test is not enough to re-fit a bike. This is a lead for a fourth
source.

## Leads and dead ends

- No separate Otomotif article was found for the 2016 Satria F150 FI and
  Sonic 150R times, nor for the 2016 MX King session. Searches of
  otomotifnet.gridoto.com turned up only first rides, dyno comparisons and
  the list.
- Otomotif's Supra GTR 150 test (18.2 s at 111.5 km/h) lands on the sim, but
  the sim's speed at 402 m is 3.6 km/h above Otomotif's. Earlier Indonesian
  rows show the same thing: the source's speeds run low, not the model.
- The 2016 list also times the Verza 150, Vario 150, MegaPro FI, Xabre,
  V-Ixion, Burgman 200, Inazuma and Estrella. None of them is a catalog bike.
- The catalog's Raider R150 Fi and Supra GTR 150 entries start a year or two
  after the Indonesian launch. Their bands could start earlier, but only with
  a sourced launch date.
- A fourth measured MT-15 test would settle which of the two is right.
  Candidates are an Indian magazine with a quarter-mile figure (Autocar India
  and BikeDekho print 0-100 km/h only) or a Dragy run.
