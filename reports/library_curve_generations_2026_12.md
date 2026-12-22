# Library dyno curves stay with their own generation (22 December 2026)

Codebase audit finding D1 (`/mnt/project-files/audit-2026-12-22/findings.md`).
Report: `reports/acc_final_2026_12_22_library_curve_generations.json`.

## What changed

`motoquant/scraper/dyno_curves.py` `get_dyno_curve` had a third lookup tier:
any key of the same model whose year range was within 3 years of the bike's
first year. It lent a curve to the next generation of the bike:

| Bike | Curve it took | Rated | Curve peak | ET without it |
|---|---|---|---|---|
| Suzuki Hayabusa 2021-2024 (Gen3) | Hayabusa Gen2 (2008-2018) | 187.7 hp @ 9,700 | 180.1 whp | +0.211 s |
| Suzuki GSX-R 1000 2007-2008 (K7) | GSX-R 1000 K5 (2005-2006) | 182.4 hp @ 11,250 | 171.2 whp | +0.138 s |
| Suzuki GSX-R 1000 2009-2011 (K9) | GSX-R 1000 K5 | 182.4 hp @ 12,000 | 171.2 whp | +0.102 s |
| Yamaha YZF-R1 2004-2006 (5VY) | R1 4C8 (2007-2008) | 169.5 hp | 155.0 whp | +0.043 s |
| Yamaha YZF-R1 2009-2014 (1KB) | R1 4C8 | 179.6 hp | 155.0 whp | −0.055 s |
| Kawasaki ZX-10R 2011-2015 | ZX-10R Gen3 (2008-2010) | 197.3 hp | 163.7 whp | −0.080 s |
| Ducati Panigale V4 2025-2026 | Panigale V4 (2018-2024) | 213.1 hp | 187.8 whp | −0.002 s |

Each is another engine (the 1KB R1 is the first crossplane-crank R1 after the
4C8's flat crank; the 5VY is the earlier flat-crank engine; the 2011 ZX-10R
and the 2021 Hayabusa are new engines). The tier is removed; those seven bikes
take the synthetic curve built from their own rated power and torque, as
every bike without a library curve does. A test pins it
(`tests/test_epoch_data_curves.py::test_a_library_curve_binds_only_inside_its_own_year_range`).

## Effect

Quarter mile, simulated the way the sweep scores each test:

- GSX-R 1000 2007 +0.312 → +0.388 s, 2009 +0.261 → +0.316 s
- YZF-R1 2004 +0.144 → +0.175 s, 2009 +0.152 → +0.146 s
- ZX-10R 2011 −0.023 → +0.003 s
- Hayabusa Gen3 and Panigale V4 2025 have no scored test.

600-1000 cc sport 0.1733 → 0.1754 s over 81 (bias −0.0009 → +0.0012);
195 hp and up 0.2281 → 0.2270 over 24; headline 0.2190 → 0.2196 s over 291,
bias −0.0380 → −0.0372. Recorded with ALLOW_REGRESSION: a curve measured on
another engine is not that bike's data. The two GSX-R 1000s now sit with the
other big fours that run slow on their synthetic curve (see
`reports/quick_classes_split_2026_12.md` and the top-end lane's notes on why
big fours trap low); fixing that is a physics question, not a reason to keep
another engine's curve. Reference bikes are bit-identical (the K5, R1 4C8 and
Gen1 Hayabusa bind exactly or not at all). The reseed changes seven dyno-curve
rows and nothing else. The mod lane's build validation
(`reports/build_validation_2026_12.json`) was rewritten: its stock ZX-10R 2011
now runs 10.094 s at 169.4 whp instead of 10.173 s at 156.1 whp, and its
stock GSX-R 1000 2009 10.135 s at 164.2 whp instead of 10.034 s at 171.2 whp.

## Not done: the keys that never bind

The audit also found keys that never match a catalog name (`gsx-r 1000` K6
code, `cbr600rr`, `s1000rr`, `rsv4`) and catalog rows that would bind a curve
if the names were normalised (S 1000 RR 2015 −0.148 s and 2019 −0.084 s,
CBR 600RR, R6 13S, GSX-R 600 2008). They stay unbound. The library curves
carry no citation (their docstrings print a round "published" figure, and
several say they are crank figures), and their keys span generations (the
`s1000rr` key runs 2015-2024 across the 2019 ShiftCam engine, `yzf-r6` runs
2006-2024, `cbr600rr` 2003-2017). Binding more bikes to them would extend
unsourced data, so they wait for a measured wheel curve per generation.
