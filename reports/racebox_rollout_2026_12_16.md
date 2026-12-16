# Racebox road tests: rollout not stated, not scored (16 December 2026)

## 1. Question

From 2022, Otomotif and GridOto time their road tests with a Racebox GPS
meter instead of a Racelogic box. Racebox's drag meter can start its clock at
first motion or after 1 ft of travel. To score these times the sim has to be
timed the same way, so the question is which setting each test used.

## 2. What Racebox documents

- The drag meter page of the user manual
  (https://www.racebox.pro/info/racebox-user-manual/drag-meter) says that
  distance runs such as the quarter mile "support 1ft Rollout", that with it
  enabled timing starts after the first foot of travel, and that the option is
  switched in the Drag Meter Settings. It does not say whether it is on or off
  out of the box.
- The settings page (https://www.racebox.pro/info/racebox-user-manual/settings)
  lists a "Foot Rollout" setting to enable or disable it. No default.
- The FAQ (https://racebox.pro/info/faq) says nothing about rollout.
- A search for a stated default on Racebox's own site and in reviews found
  none.

So Racebox's documents do not give a default.

## 3. What each test states

All three pages were read twice, the second read blind. The two reads agree
on every figure.

| Test | Bike | 402 m | Device | Rollout |
| --- | --- | --- | --- | --- |
| GridOto, 8 Sep 2023 | Super Meteor 650 | 15.24 s | "data dari Racebox" | not stated |
| Otomotif, 16 Dec 2022 | Hunter 350 | 18.71 s | "dites pakai Racebox" | not stated |
| GridOto, 20 Nov 2023 | CRF250L | 16.55 s @ 116.8 km/h | "diambil pakai Racebox" | not stated |

None states the rider's weight or the weather. The Super Meteor article says
0-60 km/h is timed from standstill ("dari keadaan diam"), which describes the
start of the run, not whether the first foot is counted. URLs and every
printed figure are in `scripts/racebox_tests.json`.

## 4. Decision

None of the three is scored. They are recorded in `scripts/racebox_tests.json`
with `"rollout": "unstated"` and `"decision": "excluded"`, the way inSella
tests whose conditions could not be established are recorded in
`scripts/insella_tests.json`.

Half weight was considered and not used. Any weight needs a timing
convention, and on these bikes the two conventions differ by 0.31 to 0.37 s
in the 16 December 2026 sweep (Super Meteor 650 14.50 / 14.82 s, Hunter 350
18.03 / 18.40 s, CRF250L 15.94 / 16.25 s). That is larger than these classes'
errors, so choosing a convention would decide the result.

`tests/test_racebox_tests.py` keeps it that way: a Racebox row may enter
BENCHMARKS or SECOND_TESTS only if its label states the rollout (a phrase
`sweep_lib.timing_convention_meta` reads as basis `label`, such as "1 ft
rollout" or "rollout off").

No scored time, catalog row or site figure changes.

## 5. Leads

- A later Otomotif or GridOto article that prints a Racebox screen with the
  rollout field, or states the setting in text, would let these rows in.
- The Super Meteor 650 and Hunter 350 are scored on inSella's 0-400 m tests
  (15.0 s and 18.6 s, first motion). The Racebox times are 0.24 s and 0.11 s
  slower over the slightly longer 402 m.
