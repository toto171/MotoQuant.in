# Sourced gearing, December 2026

**Goal.** Replace inferred gearing with figures read from manufacturer
documents for every catalog bike, one brand batch at a time, and record what
each batch does to accuracy. The owner's decision (2026-12-01): apply the real
gearing as it arrives and accept a temporary accuracy dip; retune the class
knobs once all sourced gearing is in, so the remaining errors point at the
physics rather than at compensating knobs.

## How it works

- `motoquant/scraper/sourced_gearing.py` holds one entry per gearbox and
  final-drive combination: primary reduction, every gear ratio, final-drive
  teeth (or the shaft final ratio), the document it was read from and an
  evidence level. Bikes are matched on the exact catalog key
  `(manufacturer, model_name, year_from)`.
- `importer._build_drivetrain_from_spec` lets a sourced entry override the
  spec's own cassette, the spec primary and the Tier-1/Tier-2 lookups.
- `tests/test_sourced_gearing.py` checks that every entry binds to a real
  catalog bike, is physically sane, cites its document, matches the
  catalog's gear count, and reaches the simulator through the production path.

**Acceptable sources:** owner's and service manuals, manufacturer spec sheets,
press releases and parts catalogues. Aggregator sites only as a second
source. Where a document prints only the final ratio, the entry uses the
smallest sprocket pair that reproduces it and says so.

## Why the catalog's own cassettes are not trusted

Every catalog spec carries a `gear_ratios` list, but for most bikes it is a
family placeholder. Royal Enfield's own manual gives the Classic 350 a 2.313
primary and 2.615 / 1.706 / 1.300 / 1.040 / 0.875 gears; the catalog had 1.92
and 2.917 / 1.938 / 1.474 / 1.167 / 0.955. Applying batch 1 clears 41 of the
181 bikes the gearing plausibility gate flagged and flags none
(`tests/data/gearing_plausibility_baseline.json`: 181 → 140).

## Batch 1: the 53 bikes researched in November

The 32 entries from `reports/gearing_research_2026_11_10.json` (KTM 125-390,
Honda 250-500, Royal Enfield 350/411/450, TVS Apache and Raider, Hero Splendor
and Xtreme 160R, Yamaha R3/R25/MT-03/MT-25/FZ25, Suzuki Gixxer 150/250,
Kawasaki Z400 and Ninja 300, Triumph 400s, Bajaj Pulsar 150).

Weighted mean |ET error|, 263 matched runs (`make accuracy`):

| | Before | After |
|---|---|---|
| Overall | 0.2362 s | 0.2425 s |
| entry-150-200 | 0.6502 | 0.6704 |
| entry-200-300 | 0.3118 | 0.5227 |
| mid-twin-300-500 | 0.2595 | 0.2037 |
| single-300-500 | 0.6195 | 0.5823 |
| every other class | unchanged | unchanged |

The dip is the expected one (`reports/gearing_experiment_2026_11_10.md`): the
200–300 cc class knobs were fitted while those bikes carried gearing far too
tall (CBR300R primary 1.9 against Honda's 2.807), so they hold the bikes back;
with the real gearing the class turns from 0.25 s slow to 0.22 s quick on
average. The mid twins and 300–500 cc singles get better without a retune.

Per bike, simulated minus measured (instrumented rows have weight 1.0):

| Bike | Weight | Before | After |
|---|---|---|---|
| Honda CB500F | 1.0 | +0.43 | +0.14 |
| Kawasaki Z400 | 1.0 | +0.15 | +0.04 |
| Kawasaki Ninja 300 | 1.0 | −0.05 | −0.01 |
| KTM 390 Duke Gen 3 | 1.0 | +0.36 | +0.16 |
| TVS Apache RTR 200 4V | 1.0 | +0.64 | +0.60 |
| KTM Duke 390 (2017) | 1.0 | −0.39 | −0.37 |
| KTM RC 390 | 1.0 | +0.24 | +0.26 |
| KTM Duke 250 | 1.0 | −0.16 | −0.21 |
| KTM Duke 200 | 1.0 | −0.08 | −0.27 |
| Yamaha YZF-R3 | 1.0 | +0.20 | −0.36 |
| Yamaha MT-25 | 1.0 | +0.16 | −0.69 |
| Yamaha YZF-R25 (Indonesia) | 1.0 | +0.38 | −0.69 |
| Honda CBR300R | 1.0 | +0.11 | −0.73 |

The three 250–300 cc twins and the CBR300R that swing to about 0.7 s quick
are the clearest physics lead for the retune: correct gearing, and the model
still launches small bikes harder than the strip shows.

Data problem spotted on the way, not changed here: the Royal Enfield Classic
350 family is bound to a 22.5 s derived benchmark (weight 0.1) that no 350 cc
bike runs; the sim gives about 18 s.

## Later batches

Added below as each brand batch lands.
