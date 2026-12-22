# Audit data findings D1-D4: what was fixed and what was left (22 Dec 2026)

The codebase audit of 22 December 2026 raised four data-binding findings.
This note records how each one was handled. Only D1 and the dead part of D3
changed code. The rest are either negative results or leads that each need
a cited document per bike.

## D1: library dyno curves lent across generations (fixed)

Fixed in PR 369. A library curve now binds only inside its own key's year
range. See `library_curve_generations_2026_12.md`.

## D3: Tier-1 gearing that cannot match, and primaries that disagree

**Dead entries (removed).** `gear_ratios.lookup_gear_ratios` turns the maker
into a slug with underscores, so the Tier-1 keys `"mv agusta"` (F3 800) and
`"qj motor"` (SRK 400) never matched any bike. Both entries were removed
rather than repaired:

- The F3 800 already has sourced gearing, so the entry could never have
  been used even with the key fixed.
- The SRK 400 entry carries the Leoncino 500's gear ratios unchanged and
  cites nothing. Activating it would have put copied figures on a bike.

`tests/test_gearing_sanity.py::test_every_tier1_maker_key_can_match_a_catalog_bike`
now fails on any Tier-1 key that no catalog maker can produce. No simulated
time moved.

**Primary ratios that disagree with a same-engine sibling (lead).** Eighteen
bikes carry a Tier-1 primary that differs from the sourced primary of a
sibling with the same maker, bore, stroke and cylinder count. A shared engine
does not prove a shared primary drive (tunes and gearbox casings differ), so
none was copied across. Each one needs its own document. These are the scored
ones, with the ET change if the sibling's figure were right:

| Bike | Tier-1 primary | Sibling's sourced primary | ET change | Scored Δ now |
|---|---|---|---|---|
| Speed Twin 1200 2019 | 1.78 | 1.2568 (T120, Bobber) | +0.030 s | −0.033 s |
| Speed Twin 1200 2021 | 1.78 | 1.2568 | +0.108 s | −0.013 s |
| RSV4 1100 Factory FW1A 2025 | 1.872 | 1.6591 (RSV4 Factory 2021) | +0.040 s | −0.602 s |
| MT-09 Y-AMT 2024 | 1.861 | 1.68 (MT-09 2021) | −0.038 s | −0.183 s |
| MT-07 2025 | 1.866 | 1.925 (MT-07 2018) | +0.017 s | +0.102 s |
| Tuono 660 2021 | 1.75 | 2.0513 (RS 660) | +0.005 s | +0.207 s |
| GSX-R 1000 2001 / 2009, R1 2007, ZX-6R 2019, MT-10 SP | | | under 0.01 s | |

The largest move, Road Glide 2023 (primary 1.0 against the Low Rider ST's
1.3529, −0.35 s), is on a bike with no scored test.

## D2: category-default sprockets (lead)

Eight bikes run on category-default sprockets, among them the Benda LFC 700
with 29/68 belt pulleys on a chain bike. None of the eight has a scored test,
so fixing them changes no accuracy figure. Each one still needs a cited
sprocket count.

## D4: categories that fall through to the K5's grip (no change)

`importer._build_tires_from_spec` gives the muscle, sport_touring and
scooter categories the GSX-R 1000 K5's peak grip of 1.40. The CoG and
inertia tables fall back to the K5 values in the same way. Three of the five
bikes the audit named have a scored test. Mapping each one to its nearest
category would make all three worse:

| Bike | Category | Scored Δ now | Mapped to | Scored Δ after |
|---|---|---|---|---|
| ZZR1400 2006 | sport_touring | +0.169 s | touring | about +0.43 s |
| Sportster S 2021 | muscle | −0.153 s | cruiser | about +0.15 s |
| FTR 1200 S 2019 | muscle | −0.182 s | cruiser | about +0.13 s |

No document gives a grip figure for these bikes. The Sportster S's factory
tyre is a Dunlop GT503 radial, which reviews describe as a performance tyre
rather than a cruiser compound. The scored tests do not support any mapping,
and no document supports one either, so the fallthrough stays. The Aerox 155
and NTorq 125 have no scored test.
