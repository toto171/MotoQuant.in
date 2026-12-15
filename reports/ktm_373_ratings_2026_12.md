# KTM 373 cc single: rated rpm (December 2026)

Four catalog entries share KTM's 373 cc single (89 x 60 mm): the Duke 390
(2017-2023), the RC 390 (2022-2024), the Husqvarna Svartpilen 401 and the
Vitpilen 401 (2020-2024). All four had the same rating: 43.5 hp, with peak
power at 8,000 rpm and peak torque (37 Nm) at 6,500 rpm. The other entries
for this engine (390 Adventure, Duke 390 2013-2016) carry KTM's rpm.

Two things were wrong:

- **The rpm.** No KTM figure prints 8,000 or 6,500 rpm. KTM's launch data
  prints 32 kW (44 PS) at 9,000 rpm and 37 Nm at 7,000 rpm.
- **The power unit.** 43.5 is the 44 PS read as hp; 32 kW is 42.9 hp. This
  is the PS-as-hp error that `scripts/check_power_units.py` looks for. The
  gate could not see it until the kW figure was written next to the entry.

KTM's and Husqvarna's own spec pages print power and torque without rpm, so
the rpm comes from magazines printing the maker's data at launch. A blind
second reader re-read each page and agreed on every figure.

| Entry | Source | Printed |
|---|---|---|
| Duke 390 2017-2023 | MOTORRAD, "KTM 390 Duke (2017)", 8 Nov 2016, Technische Daten | 32 kW (44 PS) bei 9000/min; 37 Nm bei 7000/min |
| (same) | moto.it EICMA report, 8 Nov 2016 | 44 CV (32 kW) a 9.000 giri/min (no torque) |
| RC 390 2022-2024 | MOTORRAD, "KTM RC 390: In Modena gefahren", 4 Sep 2021 | 44 PS bei 9000/min; 37 Nm bei 7000/min |
| Svartpilen 401, Vitpilen 401 | Motorrad & Reisen, 8 Feb 2022 (model year 2022) | 44 PS (32 kW) bei 9.000 U/min; 37 Nm bei 7.000 U/min |

The entries now carry these ratings:

- 42.9 hp at 9,000 rpm and 37 Nm at 7,000 rpm.
- The RC 390 carries 43.4 hp, because its source prints 44 PS only.

The catalog was reseeded. Only these four rows' rating columns, configs and
dyno curves change.

What the rpm moves:

- A later power peak raises the derived rev limit (1.15 x peak rpm) from
  9,200 to 10,350 rpm on the RC 390, Svartpilen 401 and Vitpilen 401.
- The Duke 390 keeps its printed 10,400 rpm limiter (Otomotif 2017 test).

## Result

| | Before | After |
|---|---|---|
| Headline (282 runs) | 0.2193 s, bias −0.0399 | 0.2185 s, bias −0.0396 |
| Single 300–500 (21) | 0.355 s, bias −0.060 | 0.345 s, bias −0.056 |
| RC 390 2022 (MotoStatz 13.16 s) | +0.66 s | +0.61 s |
| Duke 390 2017 (MCN 14.0 s) | −0.18 s | −0.05 s |
| Top speed (82 rows) | MAE 9.7 km/h, bias +2.6 | MAE 9.5, bias +2.7 |

Both measured bikes move toward their tests. On the Duke 390 the torque peak
moving to 7,000 rpm costs more low down than the later power peak gains.

- Reference times: bit-identical.
- Surrogate: regenerated (v2.61).
- Report: `reports/acc_final_2026_12_15_ktm_373_ratings.json`.

## What is left on this engine

The family still scatters. The RC 390 is 0.61 s slow of MotoStatz, and the
390 Adventure 0.40 s slow of inSella. The 399 cc 390 Duke Gen 3 is 0.48 s
slow of MotoStatz. The 2013 Duke 390 is 0.23 s quick of inSella.

Leads:

- The 390 Duke Gen 3 rating: catalog 44 hp at 8,500 rpm, 39 Nm at 6,500.
- The catalog's "390 Duke (2023-2024)" entry overlaps both the 2017-2023
  Duke 390 and the Gen 3. It carries 46 hp, a figure KTM printed for no
  373 cc Duke.
- The RC 390 kerb weight: 172 kg in the catalog, 164 kg fully fuelled in
  MOTORRAD's launch report.
