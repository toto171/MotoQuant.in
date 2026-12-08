# Published kerb weights for dry-built bikes (8 December 2026)

Follow-up to `reports/measured_bike_2026_12.md`. Before this change 222 of
the 534 catalog bikes were simulated from a claimed dry weight plus the
importer's generic fluid allowance (8 kg + 0.009 kg per cc, 7 to 22 kg). That
allowance is the same for every bike, and many of the "dry" figures were not
dry weights at all. After it, 87 bikes are still built that way.

## What changed

| Change | Bikes | File |
|---|---|---|
| Kerb weight a maker or magazine printed, read twice | 130 | `scripts/published_kerb_weights.json` |
| Sport Rider scale weight PR 204 missed by name matching | 8 | `scripts/measured_kerb_weights.json` (now 62) |
| Cited kerb weight stored next to a dry figure derived from it; the derived dry figure is dropped | 29 | `scripts/dropped_derived_dry.json` |

`scripts/apply_kerb_weights.py` writes each row into the spec files (a
comment quoting the source, and `wet_mass_kg`) and, with `--check`, fails if a
row is not applied. Guards: `tests/test_published_kerb_weights.py`,
`tests/test_measured_kerb_weights.py`.

## How a figure was accepted

- First read: a research pass copied the figure's line verbatim with its
  label, the fuel state it names and the tank size. Only labelled kerb, curb,
  wet, ready-to-ride, running-order or with/without-fuel figures count; a bare
  "weight" or a dry figure does not.
- Second read: a separate agent given only the URL and the model reported
  every weight line on the page, blind to the first read. A row lands only
  when both reads print the same figure (within 1 kg across units).
- Fill: the figure is normalised to a full tank at 0.74 kg/L (90 % fill: +10 %
  of the tank; "without fuel": + the whole tank). 79 rows print a wet figure
  with no fill stated and are taken as printed.
- The figure must be for a model year inside the entry's year range and the
  same update. 30 found figures are held in `not_used` with the reason (later
  update, variant, reads that disagree, a catalog entry that looks wrong).

## What it did to the bikes

Against the dry-plus-allowance mass they had, the 130 bikes moved by 0.0 kg
on average but by up to 29 kg lighter and 104 kg heavier: 37 are more than
5 kg lighter and 34 more than 5 kg heavier. Many stored "dry" figures were
kerb figures already (Benelli, QJ, CFMoto, Harley-Davidson, some BMW, Ducati
and Aprilia), so the allowance counted fuel and fluids twice; others were
true dry figures 10 to 35 kg short of the running bike. The Indian Pursuit
Dark Horse stored 290 kg for a 416 kg bagger.

The 29 "both" bikes stored the maker's kerb weight and a dry figure someone
had derived from it by subtracting estimated fluids. The importer prefers the
dry figure, so they ran on the estimate plus the generic allowance (between
13 kg light and 15 kg heavy). They now run on the cited figure. Four of them
(Z900 2020, Dominar 400, Dominar 250, Africa Twin Adventure Sports) stored the
kerb weight without a citation; it is now cited and read twice.

## Accuracy

Headline 0.2049 s → **0.2043 s** over 236 matched runs (one fewer: the
benchmark review now holds the Pulsar RS 200's 15.70 s), bias +0.0056 →
+0.0075 s, finish speed 4.35 → 4.30 km/h. Recorded with
`make accuracy-update ... ALLOW_REGRESSION` because three small classes got
worse on sourced data:

- Singles 300 to 500 cc 0.310 → 0.338 s. The KTM 390s now carry KTM's own
  kerb weights and are heavier. Their MotoStatz rows (Dragy, best of many
  runs) were already quicker than the sim: the 390 Duke Gen 3 runs 0.47 s
  slow with its trap speed matched to 0.2 km/h, which points at the launch of
  a light single, not at its power.
- Cruiser 1300+ 0.274 → 0.285 s (Fat Bob 114 on H-D's running-order weight).
- Small-cc I4 0.234 → 0.249 s (ZX-25R 1 kg lighter; two rows).

Adventure 0.250 → 0.246, cruiser 700 to 1300 0.335 → 0.308, litre 195 hp+
0.135 → 0.133 s. Reference pins are bit-identical. Report:
`reports/acc_final_2026_12_08_kerb_weights.json`; surrogate v2.36.

## Catalog entries that look wrong (not changed here)

- KTM 990 RC R 2025: stored as an 889 cc naked; the real bike is a 947 cc
  supersport.
- KTM 890 Duke 2020: its old dry figure was the 890 Duke R's.
- CFMoto 675SR-R: first sold as a 2025 model; the entry starts in 2024.
- Honda CB400X "2023-2026": replaced by the NX400 from 2024.
- KTM 250 SX / 300 EXC TPI listed as adventure bikes; 250 SX spans two
  generations.
- CFMOTO Canada's spec sheets label dry weights as "curb" on several models.

## Still open

- 87 bikes still dry-built. 16 were never reached because the shared fetch
  budget ran out (four Triumphs, four MV Agustas, V-Rod, Svartpilen 125,
  RC 125, RC 390 Gen 3, Benelli 302R, Yezdi 250 Classic, Bimota Tesi 1D,
  Scram 450); most of the rest are classic two-strokes and Asian-market 150s
  whose period weights are printed only in magazine panels.
- Cycle World panels (scale weights and dyno figures for its benchmark rows)
  need a second read in the browser.

## Addendum: second batch (same day)

5 more bikes the first pass never reached take a published kerb weight, read
twice: Husqvarna Svartpilen 125 and 250, KTM RC 390 ("Gen 3" entry), Benelli
302R and MV Agusta Superveloce 1000 Serie Oro (135 rows). Held: Thruxton
1200 R (Cycle World's riding impression prints "dry weight 469 lb" without
saying it weighed the bike), F4 1000 R (Sport Rider weighed the base F4),
RC 125 2017 (the only figure is for the 2022 redesign). Headline 0.2043 →
0.2045 s; mid twins 300 to 500 cc 0.234 → 0.245 s because the 302R is 5.7 kg
lighter and its only benchmark, an aggregator row, was already 0.4 s slower
than the sim. Report `reports/acc_final_2026_12_08_kerb_weights_b2.json`,
surrogate v2.37. Catalog suspects found on the way: the Royal Enfield
"Scram 450" (2024-2026) is an upcoming 2027 model, and the RC 390 "Gen 3"
entry is the 2022 bike carried over (duplicate).
