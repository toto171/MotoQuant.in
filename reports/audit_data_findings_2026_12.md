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

**Speed Twin 1200 2021-2024 (sourced, 22 Dec).** Two Triumph owner's
handbooks print the whole drivetrain for this row: 3850499-EN (01.2024,
p.219) and 3850307-EN (03.2023, pp.202-203). Both give primary 93/74,
gears 49/14, 45/18, 37/20, 37/25, 35/27 and 34/29, and final drive 42/16. That
is the T120's primary and gearbox with a shorter final drive. The Tier-1 set
the row carried (primary 1.78, gears 2.937 to 0.991, final drive 17/43) was
wrong in every figure, not just the primary. The inSella 2023 test moves from
−0.013 to +0.019 s. The 2019-2020 and 2025 rows still carry the Tier-1 set:
each needs its own generation's handbook.

The largest move, Road Glide 2023 (primary 1.0 against the Low Rider ST's
1.3529, −0.35 s), is on a bike with no scored test.

## D2: category-default sprockets (lead)

Eight bikes run on category-default sprockets, among them the Benda LFC 700
with 29/68 belt pulleys on a chain bike. None of the eight has a scored test,
so fixing them changes no accuracy figure. Each one still needs a cited
sprocket count.

## D5: Rocket 3 R and Storm R gearing (sourced, 22 Dec)

The Rocket 3 R row had chain teeth 18/47 with a 1.64 primary on a shaft-drive
bike, and the Storm R had a different, uncited gear set. Three Triumph owner's
handbooks print one gearbox for both:

- 3855646-EN (01.2020, Rocket 3 R and GT), p.174.
- 3850193-EN (02.2022, Rocket 3 R and GT), p.188.
- 3850803-EN (09.2025, Storm R and Storm GT), p.202. The US edition
  (3850803-US-EN) prints the same table on p.200.

All three give primary 1.246 (71/57); gears 43/18, 46/25, 41/29, 37/33, 35/36
and 31/37; and final drive 2.846 (37/13) through a bevel-geared crown wheel and
pinion. Both rows now carry that set. The Rocket 3 R's scored tests move from
−0.046 to −0.129 s, and the cruiser 1300+ class goes from 0.195 to 0.219 s.
With the taller gearing the bike now runs past its 225 km/h factory top speed,
so the top-speed mean goes from 9.6 to 9.9 km/h. The Storm R has no scored test.

## A copied benchmark row: YZF-R15 V4 2021 (removed, 22 Dec)

The V4 row ("MotoStatz 2021, 17.62 s at 118 km/h") had the same figures as the
V3 row ("MotoStatz 2020"). MotoStatz has one R15 page
(motostatz.com/yamaha-r15-top-speed-acceleration/). It quotes Yamaha's
18 hp at 10,000 rpm and 10.4 lb-ft at 8,500 rpm, which is the BS6 R15 V3's
rating: Yamaha Motor India's release of 9 December 2019 gives 18.6 PS at
10,000 rpm and 14.1 Nm at 8,500 rpm. The V4 makes its 14.2 Nm at 7,500 rpm. The
test is therefore the V3's. It stays on the V3 row, and the V4 row is removed.
`check_benchmark_review.py --write` rewrote the holds file: the reference fit
loses one row, so a few weighted factors move by 0.01 to 0.07. The 150-200 cc
class goes from 0.258 s over 11 bikes to 0.288 s over 10.

## Band medians and the headline

The new entries move two sourced median primaries, which
`tests/test_band_primary.py` regenerates. Four-stroke twins over 800 cc go from
1.7878 to 1.77, used by 12 undocumented bikes. Triples over 800 cc go from
1.634 to 1.632, used by 10. No scored bike moves by more than 0.006 s.

All of these together, scored on metric version 7, take the headline from
0.2215 s over 291 matches to 0.2227 s over 290. The bias goes from −0.0346 to
−0.0353. The reference times stay bit-identical. Stamp:
`reports/acc_final_2026_12_22_audit_data_fixes.json`.

## D6 and D10 (leads)

- **D6:** the RSV4 1100 Factory 2025 keeps a dry 168 kg where a wet 204 kg is
  also stated. It needs a sourced kerb weight.
- **D10:** category, `year_to` or `model_code` drift on seven rows (V-Rod
  Muscle, Panigale V4 2025, KTM 990 RC R, Apache RTR 310, GSX-S1000GT, Yezdi
  Adventure, Hunter 350). Each one needs a read, not a rule.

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
