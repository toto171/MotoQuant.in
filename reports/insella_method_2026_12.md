# inSella's test method, and the headline by source (December 2026)

The top-end lane found that inSella's rows imply about 1.38 times the drag
area that other magazines' tests show on the same bikes
(`reports/top_end_leads_2026_12.md`, section 8, from PR 230). A source-wide
offset that large looks like a test-conditions signature. The owner's rule
is that each row is simulated under the conditions its source states. So
before more inSella rows land, this note records what inSella states about
its method, and adds a per-source line to the accuracy output.

## 1. What inSella states

Nothing beyond the instruments. Every test page carries three notes under
its "Rilevamenti" table:

- the data logger: "Acquisizione dati con CORRYS-DATRON DAS1A." (tests to
  2023) or "Acquisizione dati con sistema satellitare Leane – Suchy Data
  System." (from 2024);
- "Banco prova Dynojet's 150 Dynamometer." (the wheel power);
- "Bilancia Computer Scales Longacre 7263." (the weight).

Searched: the 77 inSella test pages read for rows in December 2026 (each
read twice), the site's test listings by brand, and two web searches for a
method page. No page has a "how we test" section or a method link, and no
caption or table note adds anything to the three lines above. Not stated:
venue, surface or altitude; weather; the rider, the rider's weight or kit,
or riding posture; fuel load; how many runs, in which directions, and how
they are combined; what starts the clock; any correction.

What the rows already encode is what the instrument implies: a standstill
start with no start beam, scored from first motion (basis
`onboard_logger`), over the sim's 400 m split.

The finding is recorded in `scripts/benchmark_conditions.json` under
`sources_without_stated_conditions`. No inSella row gets conditions, and
`test_a_source_that_states_nothing_has_no_conditions_rows` keeps it that way
until a page states something.

## 2. The headline by source

`scripts/accuracy_tracker.py` now reports the headline's tests by publisher
family (`sweep_lib.source_family`). For each family it gives the tests'
weighted error and bias, and the headline with that family's tests taken
out. A bike keeps its other tests; a bike with no other test drops out.
The breakdown is reported, not gated, and it goes into
`reports/accuracy/baseline.json` (`by_source`) and each history line.

Measured on the tree of 15 December after PR 230 (0.2293 s over 267 runs):

| Source | Tests | Error (s) | Bias (s) | Headline without it (s) | Runs without it |
|---|---|---|---|---|---|
| Sport Rider | 123 | 0.1839 | +0.0715 | 0.2509 | 216 |
| MotoStatz and other Dragy runs | 47 | 0.1640 | +0.0311 | 0.2445 | 227 |
| estimates and aggregators | 47 | 0.3081 | -0.0994 | 0.2233 | 220 |
| Cycle World | 42 | 0.2118 | +0.0102 | 0.2329 | 237 |
| inSella | 37 | 0.3500 | -0.1616 | 0.2093 | 236 |
| Indonesian press | 17 | 0.3549 | -0.1762 | 0.2184 | 252 |
| Motorcyclist | 17 | 0.2381 | +0.0199 | 0.2286 | 267 |
| Motorcycle Consumer News | 8 | 0.1302 | +0.1070 | 0.2347 | 262 |
| other | 7 | 0.3037 | -0.1157 | 0.2274 | 260 |
| owner timeslips | 5 | 0.2726 | -0.2277 | 0.2290 | 262 |
| MCN | 4 | 0.2789 | +0.2789 | 0.2279 | 264 |

## 3. How much of the rise is inSella's basis

- Without inSella's tests the headline is 0.2093 s over 236 bikes. Its
  rows account for about 0.020 s of the 0.2293 s, almost all of it from
  the 31 bikes that only inSella scores: singles, adventure bikes,
  cruisers and mid twins, the classes the rows were added to test.
- The mean offset is a small part of that. The sim is 0.162 s quick of
  inSella's 0-400 m times on average (median 0.189 s, spread 0.41 s). If
  every inSella test were moved by that mean, the headline would fall only
  from 0.2293 to 0.2255 s. The rest is spread: bikes on either side of the
  mean, as on any source.
- The offset is larger on the Corrsys-Datron tests (25 tests, -0.194 s) than
  on the Leane-Suchy ones (11, -0.102 s). With a spread of 0.41 s the
  difference is within noise.
- Only five bikes have both an inSella test and another measured test
  (FTR 1200 S, Vulcan S, Rocket 3 R, CB500F, Nightster). Their inSella
  error minus the other test's is -0.06 s on average (median -0.21 s,
  spread 0.48 s): too few pairs to separate the source from the bikes.

An upright or heavier rider, a soft launch, or a short run-up to speed
would each make inSella's 0-400 m slower and its 400-1000 m segment look
draggier. None is stated, so nothing is set. The by-source line keeps the
offset visible instead of letting a model change absorb it.
