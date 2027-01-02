# MotoQuant surrogate artifacts

The instant estimate on the website is a small neural network trained on the
physics engine's own results. It is a cache of the physics: **regenerate it in
the same change as anything that moves simulated times** (physics, defaults,
category profiles, importer, catalog data).

## Files

| Name | What it is | Size |
|---|---|---|
| `surrogate_numpy.npz` | **v2.67, the shipped model**: a numpy MLP served by the API and exported to the browser | 54 KB |
| `motoquant_surrogate_v2_67.npz` | v2.67 training dataset (9,506 rows × 26 features) | 673 KB |

Earlier models and datasets are in the git history; every version is
regenerable from the recipe below.

## How to regenerate

```bash
python scripts/surrogate_v2_gen.py plan  --workdir /tmp/surr
python scripts/surrogate_v2_gen.py run   --workdir /tmp/surr --budget 120   # repeat until ALL DONE
python scripts/surrogate_v2_gen.py merge --workdir /tmp/surr --out artifacts/surrogate/motoquant_surrogate_vX.npz
python scripts/train_surrogate_numpy.py --data artifacts/surrogate/motoquant_surrogate_vX.npz \
    --out artifacts/surrogate/surrogate_numpy.npz --hidden 128,64 --epochs 600 --restarts 3
make surrogate-web   # browser export + Python-vs-browser parity test
```

`tests/test_surrogate_numpy_artifact.py` (fast tier) fails once more than a
tenth of the catalog has a stock feature vector the shipped model was not
trained on, and when the dataset the model names is not in the tree.

## v2.67 (January 2, 2027)

Regen trigger: 20 sourced gearbox entries, a corrected R 1200 GS entry, 31 maker ratings and two
catalog gearboxes from Duet's January results (reports/gearing_sourcing_2026_12.md
batch 23, reports/rated_power_2026_12.md section 18), which moved the stock
feature vectors of about 40 bikes, and the band-median primary that
70 bikes with no gearing document take moved with the new entries. No physics change; the pinned references are
unchanged. Same recipe as v2.66 → 9,506 tasks, 9,506 valid rows; hidden 128,64,
600 epochs, 3 restarts.

| Metric (ET) | v2.66 | v2.67 |
|---|---|---|
| Holdout MAE | 47.0 ms (n=1,418) | 43.8 ms (n=1,418) |
| Holdout RMSE | 67.7 ms | 66.0 ms |
| Holdout R² | 0.9995 | 0.9995 |
| Trap MAE | 0.73 km/h | 0.74 km/h |

## v2.66 (December 25, 2026)

Regen trigger: the two-stroke torque curve changed
(reports/two_stroke_band_2026_12.md): it passes through both rated points,
the exhaust-valve band is wider and the two-stroke crank factor is 1.00, so
the 21 two-stroke bikes' simulated times moved (the RS250 by more than a
second). No four-stroke moved; the pinned references are unchanged. Same
recipe as v2.65 → 9,506 tasks, 9,506 valid rows; hidden 128,64, 600 epochs,
3 restarts.

| Metric (ET) | v2.65 | v2.66 |
|---|---|---|
| Holdout MAE | 48.5 ms (n=1,418) | 47.0 ms (n=1,418) |
| Holdout RMSE | 73.1 ms | 67.7 ms |
| Holdout R² | 0.9994 | 0.9995 |
| Trap MAE | 0.79 km/h | 0.73 km/h |

## v2.65 (December 24, 2026)

Regen trigger: twenty catalog rows split by model year and 51 sourced gearbox
entries (reports/rated_power_2026_12.md section 16,
reports/gearing_sourcing_2026_12.md batch 22), after which 182 of 569 bikes had
a stock feature vector v2.64 was not trained on. No physics change; the pinned
references are unchanged. Same recipe as v2.64 → 9,506 tasks, 9,506 valid
rows; hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.64 | v2.65 |
|---|---|---|
| Holdout MAE | 52.4 ms (n=1,375) | 48.5 ms (n=1,418) |
| Holdout RMSE | 87.4 ms | 73.1 ms |
| Holdout R² | 0.9992 | 0.9994 |
| Trap MAE | 0.81 km/h | 0.79 km/h |

## v2.64 (December 24, 2026)

Regen trigger: 121 catalog rows took their maker's kW rating
(reports/rated_power_2026_12.md section 15), after which 99 of 547 bikes had a
stock feature vector v2.63 was not trained on. No physics change; the pinned
references are unchanged. Same recipe as v2.63 → 9,220 tasks, 9,220 valid
rows; hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.63 | v2.64 |
|---|---|---|
| Holdout MAE | 51.5 ms (n=1,375) | 52.4 ms (n=1,375) |
| Holdout RMSE | 82.8 ms | 87.4 ms |
| Holdout R² | 0.9993 | 0.9992 |
| Trap MAE | 0.82 km/h | 0.81 km/h |

## v2.63 (December 22, 2026)

Regen trigger: the 22 December codebase audit (row O4). The changelog names
v2.61 and v2.62 for the catalog changes of 16 to 22 December, but neither was
committed: the tree shipped v2.60, trained on 540 bikes. Against today's 547
bike catalog, 222 bikes had a stock feature vector different from the one
v2.60 was trained on and 8 were not in its data at all. No physics change;
the pinned references are unchanged. Same recipe as v2.60 → 9,220 tasks,
9,220 valid rows; hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.60 | v2.63 |
|---|---|---|
| Holdout MAE | 50.8 ms (n=1,359) | 51.5 ms (n=1,375) |
| Holdout RMSE | 72.9 ms | 82.8 ms |
| Holdout R² | 0.9994 | 0.9993 |
| Trap MAE | 0.83 km/h | 0.82 km/h |

The holdout rows are each version's own, so the table compares like recipes,
not like bikes. On the shipped catalog, every stock bike against a full
simulation (547 bikes):

| Stock catalog, surrogate − simulation | v2.60 | v2.63 |
|---|---|---|
| ET MAE | 34.1 ms | 29.9 ms |
| ET RMSE | 59.8 ms | 46.2 ms |
| ET 99th percentile | 214 ms | 172 ms |
| ET worst | 606 ms (SR400) | 400 ms (VRSCA V-Rod) |
| Bikes off by more than 0.1 s | 27 | 17 |
| Trap MAE | 0.60 km/h | 0.50 km/h |

## v2.60 (December 15, 2026)

Regen trigger: catalog change. The Bonneville T100 and the CB650F are each
split into two entries by power rating (T100 2017-2020 at 55 PS @ 5,900
rpm and 2021-2026 at 65 PS @ 7,400; CB650F 2014-2016 at 64 kW and
2017-2018 at 66 kW), so the catalog grows from 538 to 540 bikes
(reports/market_mismatch_2026_12.md). No physics change; the pinned
references are unchanged. Same recipe as v2.59 → 9,113 tasks, 9,113 valid
rows; hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.59 | v2.60 |
|---|---|---|
| Holdout MAE | 50.7 ms (n=1,355) | 50.8 ms (n=1,359) |
| Holdout RMSE | 76.0 ms | 72.9 ms |
| Holdout R² | 0.9994 | 0.9994 |
| Trap MAE | 0.83 km/h | 0.83 km/h |

## v2.59 (December 15, 2026)

Regen trigger: a physics-core fix. The clutch basket sits on the gearbox
input shaft and turns at crank speed divided by the primary ratio, so its
inertia now counts at crank speed as I_basket / primary² (a crank-mounted
clutch, the air/oil-cooled BMW R twins and the air-cooled Guzzi, keeps the
full value). Almost every simulation gets 0.03 to 0.10 s quicker and the
pinned references move to K5 10.0798 s, R1 10.1155 s and Hayabusa 10.0834 s
(reports/clutch_basket_inertia_2026_12.md). Same recipe as v2.58 on 538
bikes → 9,087 tasks, 9,087 valid rows; hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.58 | v2.59 |
|---|---|---|
| Holdout MAE | 51.5 ms (n=1,355) | 50.7 ms (n=1,355) |
| Holdout RMSE | 81.3 ms | 76.0 ms |
| Holdout R² | 0.9993 | 0.9994 |
| Trap MAE | 0.82 km/h | 0.83 km/h |

## v2.58 (December 15, 2026)

Regen trigger: a new catalog bike, the Indonesian/Malaysian MT-15, on
Yamaha's own figures (Malaysian MTN155 owner's manual and parts catalogue:
133 kg, 14/52, 11,500 rpm red zone); its two Indonesian tests move to it
from the Indian MT-15 (reports/entry_150_200_diagnosis_2026_12.md section 7).
One stock config is added; the pinned references do not move. Same recipe as
v2.57 on 538 bikes → 9,087 tasks, 9,087 valid rows; hidden 128,64, 600
epochs, 3 restarts.

| Metric (ET) | v2.57 | v2.58 |
|---|---|---|
| Holdout MAE | 51.2 ms (n=1,351) | 51.5 ms (n=1,355) |
| Holdout RMSE | 82.0 ms | 81.3 ms |
| Holdout R² | 0.9993 | 0.9993 |
| Trap MAE | 0.87 km/h | 0.82 km/h |

## v2.57 (December 15, 2026)

Regen trigger: the 689 cc Yamaha twins' red zones from their own owner's
manuals (YZF-R7, XSR700 and Tracer 7 at 10,000 rpm, Ténéré 700 World Raid
at 9,400; reports/rev_limits_big_bikes_2026_12.md section 9). Four stock
configs move; the pinned references do not. Same recipe as v2.56: 537 bikes
→ 9,058 tasks, 9,058 valid rows; hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.56 | v2.57 |
|---|---|---|
| Holdout MAE | 52.2 ms (n=1,351) | 51.2 ms (n=1,351) |
| Holdout RMSE | 82.4 ms | 82.0 ms |
| Holdout R² | 0.9993 | 0.9993 |
| Trap MAE | 0.86 km/h | 0.87 km/h |

## v2.56 (December 15, 2026)

Regen trigger: the XSR155 takes the gearbox and the 11,000 rpm red zone of
Yamaha's 2019 owner's manual (B1V-F8199-E0) in place of an unsourced box and
a 10,500 rpm limiter remark (reports/entry_150_200_diagnosis_2026_12.md).
One stock config moves; the pinned references do not. Same recipe as v2.55:
537 bikes → 9,058 tasks, 9,058 valid rows; hidden 128,64, 600 epochs, 3
restarts.

| Metric (ET) | v2.55 | v2.56 |
|---|---|---|
| Holdout MAE | 50.8 ms (n=1,351) | 52.2 ms (n=1,351) |
| Holdout RMSE | 81.4 ms | 82.4 ms |
| Holdout R² | 0.9993 | 0.9993 |
| Trap MAE | 0.82 km/h | 0.86 km/h |

## v2.55 (December 15, 2026)

Regen trigger: rev limits from 700 cc (reports/rev_limits_big_bikes_2026_12.md).
Twenty bikes gain a printed red zone or measured limiter, three take a
same-engine sibling's printed limit, and cruisers, tourers and muscle bikes
from 1,200 cc without one derive x1.16 peak-power rpm (was x1.22 / x1.30).
The pinned references do not move. Same recipe as v2.54: 537 bikes → 9,058
tasks, 9,058 valid rows; hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.54 | v2.55 |
|---|---|---|
| Holdout MAE | 49.0 ms (n=1,351) | 50.8 ms (n=1,351) |
| Holdout RMSE | 77.6 ms | 81.4 ms |
| Holdout R² | 0.9994 | 0.9993 |
| Trap MAE | 0.86 km/h | 0.82 km/h |

## v2.54 (December 15, 2026)

Regen trigger: three more sourced rev limits for small singles, read in the
tests that score them (XSR155 10,500 rpm, CB150R StreetFire 2021 10,800,
Gixxer SF 250 and Gixxer 250 9,800; reports/rev_limits_small_bikes_2026_12.md
section 7). Four stock configs move; the pinned references do not. Same
recipe as v2.53: 537 bikes → 9,058 tasks, 9,058 valid rows; hidden 128,64,
600 epochs, 3 restarts.

| Metric (ET) | v2.53 | v2.54 |
|---|---|---|
| Holdout MAE | 52.9 ms (n=1,351) | 49.0 ms (n=1,351) |
| Holdout RMSE | 88.9 ms | 77.6 ms |
| Holdout R² | 0.9992 | 0.9994 |
| Trap MAE | 0.87 km/h | 0.86 km/h |

## v2.53 (December 15, 2026)

Regen trigger: Yamaha's 890 cc triple revs to the red zone its owner's
manual prints, in `motoquant/scraper/sourced_rev_limits.py` (MT-09 2021,
XSR900 2022 and Tracer 9 GT 2021 at 10,600 rpm, XSR900 GP 2024 at 10,500;
the importer had derived 11,000; reports/rev_limits_2026_12.md). No other
bike moves; the pinned references do not move. Same recipe as v2.52: 537
bikes → 9,058 tasks, 9,058 valid rows; hidden 128,64, 600 epochs, 3
restarts.

| Metric (ET) | v2.52 | v2.53 |
|---|---|---|
| Holdout MAE | 49.6 ms (n=1,351) | 52.9 ms (n=1,351) |
| Holdout RMSE | 76.4 ms | 88.9 ms |
| Holdout R² | 0.9994 | 0.9992 |
| Trap MAE | 0.85 km/h | 0.87 km/h |

## v2.52 (December 15, 2026)

Regen trigger: four-stroke singles and twins under 700 cc without a sourced
rev limit take x1.15 (under 500 cc) and x1.08 (500-700 cc) of their rated
peak-power rpm instead of x1.30 / x1.32, and 15 catalog bikes get a sourced
limit (reports/rev_limits_small_bikes_2026_12.md). 225 stock configs move;
the pinned references do not. Same recipe as v2.51: 537 bikes → 9,058
tasks, 9,058 valid rows; hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.51 | v2.52 |
|---|---|---|
| Holdout MAE | 51.9 ms (n=1,351) | 49.6 ms (n=1,351) |
| Holdout RMSE | 82.6 ms | 76.4 ms |
| Holdout R² | 0.9992 | 0.9994 |
| Trap MAE | 0.85 km/h | 0.85 km/h |

## v2.51 (December 15, 2026)

Regen trigger: the Honda CBR1000RR (2008-2012) takes its peak torque at
8,500 rpm instead of 9,500 (reports/platform_errors_2026_12.md section 9);
its catalog simulation runs 0.03 s quicker. No other bike moves; the pinned
references do not move. Same recipe as v2.50: 537 bikes → 9,058 tasks,
9,058 valid rows; hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.50 | v2.51 |
|---|---|---|
| Holdout MAE | 54.0 ms (n=1,351) | 51.9 ms (n=1,351) |
| Holdout RMSE | 85.0 ms | 82.6 ms |
| Holdout R² | 0.9992 | 0.9992 |
| Trap MAE | 0.84 km/h | 0.85 km/h |

## v2.50 (December 15, 2026)

Regen trigger: measured rev limiters for four 150 cc singles in
`motoquant/scraper/sourced_rev_limits.py` (Sonic 150R and Supra GTR 150 at
10,300 rpm, CBR150R 2021 at 10,600, YZF-R15 V2 at 10,000;
reports/commuter_bias_2026_12.md). No other bike moves; the pinned
references do not move. Same recipe as v2.49: 537 bikes → 9,058 tasks, 9,058
valid rows; hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.49 | v2.50 |
|---|---|---|
| Holdout MAE | 52.9 ms (n=1,351) | 54.0 ms (n=1,351) |
| Holdout RMSE | 83.7 ms | 85.0 ms |
| Holdout R² | 0.9992 | 0.9992 |
| Trap MAE | 0.87 km/h | 0.84 km/h |

## v2.49 (December 15, 2026)

Regen trigger: the Yamaha MT-07 SP and Royal Enfield Scram 450, catalog
entries with no real bike behind them, are removed
(reports/platform_errors_2026_12.md section 12). No other bike moves; the
pinned references do not move. Same recipe as v2.48: 537 bikes → 9,058
tasks, 9,058 valid rows; hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.48 | v2.49 |
|---|---|---|
| Holdout MAE | 50.6 ms (n=1,355) | 52.9 ms (n=1,351) |
| Holdout RMSE | 78.8 ms | 83.7 ms |
| Holdout R² | 0.9994 | 0.9992 |
| Trap MAE | 0.78 km/h | 0.87 km/h |

## v2.48 (December 15, 2026)

Regen trigger: gearing batch 21 (reports/gearing_sourcing_2026_12.md). The
Honda Supra GTR 150 and Sonic 150R (Indonesia) run the gearbox, primary and
sprockets in Astra Honda's parts catalogues, the Supra its catalogue tyres,
and the singles-under-200 cc band primary moves from 3.255 to 3.2604. The
pinned references do not move. Same recipe as v2.47: 539 bikes → 9,084
tasks, 9,084 valid rows; hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.47 | v2.48 |
|---|---|---|
| Holdout MAE | 54.2 ms (n=1,355) | 50.6 ms (n=1,355) |
| Holdout RMSE | 87.0 ms | 78.8 ms |
| Holdout R² | 0.9992 | 0.9994 |
| Trap MAE | 0.80 km/h | 0.78 km/h |

## v2.47 (December 15, 2026)

Regen trigger: the synthetic two-stroke torque curve lost its 1.10 (under
50 hp) / 1.07 (50-80 hp) power factor (reports/two_stroke_power_2026_12.md),
which lowers the curves of the 19 catalog two-strokes rated under 80 hp
without a measured dyno curve. The pinned references do not move. Same recipe
as v2.46: 539 bikes → 9,084 tasks, 9,084 valid rows; hidden 128,64, 600
epochs, 3 restarts.

| Metric (ET) | v2.46 | v2.47 |
|---|---|---|
| Holdout MAE | 49.2 ms (n=1,355) | 54.2 ms (n=1,355) |
| Holdout RMSE | 78.2 ms | 87.0 ms |
| Holdout R² | 0.9994 | 0.9992 |
| Trap MAE | 0.78 km/h | 0.80 km/h |

The holdout moves by about what one retrain moves it (v2.45 to v2.46 took
RMSE from 72.1 to 78.2 ms on a smaller data change).

## v2.46 (December 15, 2026)

Regen trigger: wheel radius and gearing batch 20
(reports/gearing_sourcing_2026_12.md). The importer now reads a rear
rolling radius from two-digit metric, inch and slick tyre sizes, which moves
21 small bikes, two-strokes and commuters and the Ninja H2R; the Yamaha
Y15ZR runs its owner's-manual gearbox, kerb weight and rear tyre, the Honda
CBR150R Honda's Philippine gearing; the singles-under-200 cc band primary
moves (3.2614 to 3.255). The pinned references do not move. Same recipe as
v2.45: 539 bikes → 9,084 tasks, 9,084 valid rows; hidden 128,64, 600
epochs, 3 restarts.

| Metric (ET) | v2.45 | v2.46 |
|---|---|---|
| Holdout MAE | 49.2 ms (n=1,355) | 49.2 ms (n=1,355) |
| Holdout RMSE | 72.1 ms | 78.2 ms |
| Holdout R² | 0.9995 | 0.9994 |
| Trap MAE | 0.77 km/h | 0.78 km/h |

## v2.45 (December 15, 2026)

Regen trigger: catalog bore, stroke and cylinders that did not make the
displacement (reports/platform_errors_2026_12.md section 11). The Himalayan
450 takes Royal Enfield's 39.5 hp at 8,000 rpm and 40 Nm at 5,500 rpm, the
Diavel V4 Ducati's 123.5 kW (165.7 hp), the Superveloce 1000 Serie Oro four
cylinders, 153.0 kW and 116.5 Nm at 11,000 rpm, the Yezdi 250 Classic one
cylinder, 13 hp and 20 Nm, the Speed T4 Triumph India's 398.15 cc, 31 PS and
36 Nm, the SP 160 162.71 cc; the Bear 650 and CB200X take same-body drag
figures. The pinned references do not move. Same recipe as v2.44: 539 bikes
→ 9,084 tasks, 9,084 valid rows; hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.44 | v2.45 |
|---|---|---|
| Holdout MAE | 50.0 ms (n=1,355) | 49.2 ms (n=1,355) |
| Holdout RMSE | 77.2 ms | 72.1 ms |
| Holdout R² | 0.9994 | 0.9995 |
| Trap MAE | 0.82 km/h | 0.77 km/h |

## v2.44 (December 15, 2026)

Regen trigger: gearing batch 19 (reports/gearing_sourcing_2026_12.md). The
Raider R150 Fi runs on its owner's-manual gearbox; the Honda CBR250RR
(Indonesia) is split into the 2017-2019 bike, the 2020-2022 SP and the
2023-2026 SP, each with its own rated power and Honda's gearing for the
engine; the twin-under-300 cc band primary moves (Hyosung GT250R). The
pinned references do not move. Same recipe as v2.43: 539 bikes → 9,084
tasks, 9,084 valid rows; hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.43 | v2.44 |
|---|---|---|
| Holdout MAE | 52.8 ms (n=1,351) | 50.0 ms (n=1,355) |
| Holdout RMSE | 79.4 ms | 77.2 ms |
| Holdout R² | 0.9993 | 0.9994 |
| Trap MAE | 0.81 km/h | 0.82 km/h |

## v2.43 (December 15, 2026)

Regen trigger: 24 catalog bikes whose rated power was a PS, CV or kW x 1.36
figure stored as hp, now converted to hp; 13 bikes whose drag area
contradicted their bodywork, now their class default or a same-body sibling's
values; the Duke 200 and Duke 250 bore and stroke
(reports/platform_errors_2026_12.md section 10). The pinned references do not
move. Same recipe as v2.42: 537 bikes → 9,058 tasks, 9,058 valid rows; hidden
128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.42 | v2.43 |
|---|---|---|
| Holdout MAE | 52.2 ms (n=1,351) | 52.8 ms (n=1,351) |
| Holdout RMSE | 86.0 ms | 79.4 ms |
| Holdout R² | 0.9992 | 0.9993 |
| Trap MAE | 0.84 km/h | 0.81 km/h |

## v2.42 (December 15, 2026)

Regen trigger: the Tracer 9 GT's drag area (0.312 m², below the naked MT-09,
now the touring default 0.507 m²) and the Speed 400 and Scrambler 400 X power
(40 -> 39.5 hp; 40 was Triumph's PS figure), from the copied-figures pass
(reports/platform_errors_2026_12.md sections 8-9). The pinned references do
not move. Same recipe as v2.41: 537 bikes → 9,058 tasks, 9,058 valid rows;
hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.41 | v2.42 |
|---|---|---|
| Holdout MAE | 51.5 ms (n=1,351) | 52.2 ms (n=1,351) |
| Holdout RMSE | 83.8 ms | 86.0 ms |
| Holdout R² | 0.9992 | 0.9992 |
| Trap MAE | 0.83 km/h | 0.84 km/h |

Reference sanity (surrogate − physics): K5 −0.030 / R1 +0.015 / Hayabusa
−0.076 s.

## v2.41 (December 15, 2026)

Regen trigger: the Daytona 660 2024's engine data from Triumph (it carried
another engine: now 74.04 x 51.1 mm, 95 PS at 11,250 rpm, 69 Nm at 8,250 rpm,
1,425.6 mm wheelbase), the makers' own gearing for the V-Strom 800DE, Tracer 9
GT and SV650 2016, and the 4-stroke fallback band primary 1.85 -> 1.849
(reports/platform_errors_2026_12.md). The pinned references do not move. Same
recipe as v2.40: 537 bikes → 9,058 tasks, 9,058 valid rows; hidden 128,64, 600
epochs, 3 restarts.

| Metric (ET) | v2.40 | v2.41 |
|---|---|---|
| Holdout MAE | 51.6 ms (n=1,351) | 51.5 ms (n=1,351) |
| Holdout RMSE | 76.6 ms | 83.8 ms |
| Holdout R² | 0.9993 | 0.9992 |
| Trap MAE | 0.86 km/h | 0.83 km/h |

Reference sanity (surrogate − physics): K5 +0.001 / R1 +0.002 / Hayabusa
−0.045 s.

## v2.40 (December 15, 2026)

Regen trigger: the Indian FTR 1200 S's tyres (the 2019 bike's 120/70R19 and
150/80R18, was 17-inch) and its drag area fitted to the MotoStatz Dragy trap
(0.385 -> 0.532 m2; reports/top_end_leads_2026_12.md section 8). The
pinned references do not move. Same recipe as v2.39: 537 bikes → 9,058 tasks, 9,058 valid rows;
hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.39 | v2.40 |
|---|---|---|
| Holdout MAE | 51.3 ms (n=1,351) | 51.6 ms (n=1,351) |
| Holdout RMSE | 84.8 ms | 76.6 ms |
| Holdout R² | 0.9992 | 0.9993 |
| Trap MAE | 0.83 km/h | 0.86 km/h |

Reference sanity (surrogate − physics): K5 +0.018 / R1 −0.002 / Hayabusa
−0.028 s.

## v2.39 (December 15, 2026)

Regen trigger: sourced rev limits for twelve big-bore road and cruiser bikes
(`motoquant/scraper/sourced_rev_limits.py`), the 2002 V-Rod's real gearing
and running-order weight, and the CBR1100XX's rated peak corrected to 164 PS
at 10,000 rpm (reports/rev_limits_2026_12.md). The pinned references do not
move. Same recipe as v2.38: 537 bikes → 9,058 tasks, 9,058 valid rows; hidden
128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.38 | v2.39 |
|---|---|---|
| Holdout MAE | 52.0 ms (n=1,351) | 51.3 ms (n=1,351) |
| Holdout RMSE | 81.1 ms | 84.8 ms |
| Holdout R² | 0.9993 | 0.9992 |
| Trap MAE | 0.82 km/h | 0.83 km/h |

Reference sanity (surrogate − physics): K5 −0.004 / R1 −0.001 / Hayabusa
−0.060 s.

## v2.38 (December 10, 2026)

Regen trigger: real gearing batch 18 (B-King, Katana, GSX-S1000 2021, ZX-6R
2009, ZX-10R 2004, YZF-R15 V3; reports/gearing_sourcing_2026_12.md), two
engine corrections (Multistrada V4 RS 1103 cc, KTM 990 RC R 947 cc) and the
band-median primaries regenerated from the larger sourced set, on top of the
entry-class changes. The pinned references do not move. Same recipe as
v2.37: 537 bikes → 9,058 tasks, 9,058 valid rows; hidden 128,64, 600 epochs,
3 restarts.

| Metric (ET) | v2.37 | v2.38 |
|---|---|---|
| Holdout MAE | 63.9 ms (n=1,351) | 52.0 ms (n=1,351) |
| Holdout RMSE | 105.1 ms | 81.1 ms |
| Holdout R² | 0.9988 | 0.9993 |
| Trap MAE | 0.93 km/h | 0.82 km/h |

Reference sanity (surrogate − physics): K5 −0.020 / R1 +0.017 / Hayabusa
−0.022 s.

## v2.37 (December 8, 2026)

Regen trigger: 5 more published kerb weights (Svartpilen 125/250, RC 390,
Benelli 302R, Superveloce 1000 Serie Oro;
reports/kerb_weights_published_2026_12.md). The pinned references do not
move. Same recipe as v2.36: 537 bikes → 9,058 tasks, 9,057 valid rows; hidden
128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.36 | v2.37 |
|---|---|---|
| Holdout MAE | 62.9 ms (n=1,351) | 63.9 ms (n=1,351) |
| Holdout RMSE | 107.4 ms | 105.1 ms |
| Holdout R² | 0.9987 | 0.9988 |
| Trap MAE | 0.93 km/h | 0.93 km/h |

Reference sanity (surrogate − physics): K5 −0.007 / R1 −0.007 / Hayabusa
−0.049 s.

## v2.36 (December 8, 2026)

Regen trigger: published kerb weights (reports/kerb_weights_published_2026_12.md):
130 more catalog bikes take a kerb weight their maker or a magazine printed
(read twice, normalised to a full tank) instead of a claimed dry weight plus
a fluid allowance, and 29 bikes that stored a cited kerb weight next to a dry
figure derived from it are built from the kerb weight. The pinned references
do not move. Same recipe as v2.35: 537 bikes → 9,058 tasks, 9,057 valid rows;
hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.35 | v2.36 |
|---|---|---|
| Holdout MAE | 63.1 ms (n=1,351) | 62.9 ms (n=1,351) |
| Holdout RMSE | 103.1 ms | 107.4 ms |
| Holdout R² | 0.9988 | 0.9987 |
| Trap MAE | 0.94 km/h | 0.93 km/h |

Reference sanity (surrogate − physics): K5 −0.022 / R1 −0.008 / Hayabusa
−0.057 s.

## v2.35 (December 8, 2026)

Regen trigger: measured kerb weights (reports/measured_bike_2026_12.md): 54
catalog bikes take the full-tank weight Sport Rider measured on its scale
instead of a claimed dry weight plus a fluid allowance, 13.6 kg more on
average. The pinned references do not move. Same recipe as v2.34: 537 bikes →
9,058 tasks, 9,057 valid rows; hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.34 | v2.35 |
|---|---|---|
| Holdout MAE | 64.7 ms (n=1,351) | 63.1 ms (n=1,351) |
| Holdout RMSE | 107.3 ms | 103.1 ms |
| Holdout R² | 0.9987 | 0.9988 |
| Trap MAE | 0.94 km/h | 0.94 km/h |

Reference sanity (surrogate − physics): K5 +0.046 / R1 −0.030 / Hayabusa
−0.015 s.

## v2.34 (December 7, 2026)

Regen trigger: sourced gearing batch 17 (reports/gearing_sourcing_2026_12.md):
manufacturer-document gearing for the KTM 1390 Super Duke R EVO. The pinned
references do not move. Same recipe as v2.33: 537 bikes → 9,058 tasks, 9,057
valid rows; hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.33 | v2.34 |
|---|---|---|
| Holdout MAE | 65.3 ms (n=1,351) | 64.7 ms (n=1,351) |
| Holdout RMSE | 112.7 ms | 107.3 ms |
| Holdout R² | 0.9986 | 0.9987 |
| Trap MAE | 0.92 km/h | 0.94 km/h |

Reference sanity (surrogate − physics): K5 +0.079 / R1 +0.009 / Hayabusa
−0.076 s, inside the range earlier versions showed (v2.27: R1 +0.058).

## v2.33 (December 7, 2026)

Regen trigger: sourced gearing batch 16 (reports/gearing_sourcing_2026_12.md):
manufacturer-document gearing for 3 more bikes from a third, targeted
research pass. The pinned references do not move. Same recipe as v2.32: 537
bikes → 9,058 tasks, 9,057 valid rows; hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.32 | v2.33 |
|---|---|---|
| Holdout MAE | 66.2 ms (n=1,351) | 65.3 ms (n=1,351) |
| Holdout RMSE | 115.7 ms | 112.7 ms |
| Holdout R² | 0.9985 | 0.9986 |
| Trap MAE | 0.97 km/h | 0.92 km/h |

Reference sanity (surrogate − physics): K5 +0.001 / R1 +0.002 / Hayabusa
−0.065 s.

## v2.32 (December 7, 2026)

Regen trigger: sourced gearing batch 15 (reports/gearing_sourcing_2026_12.md):
manufacturer-document gearing for 13 more bikes from a second full research
pass. The pinned references do not move. Same recipe as v2.31: 537 bikes →
9,058 tasks, 9,057 valid rows; hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.31 | v2.32 |
|---|---|---|
| Holdout MAE | 67.5 ms (n=1,351) | 66.2 ms (n=1,351) |
| Holdout RMSE | 109.8 ms | 115.7 ms |
| Holdout R² | 0.9987 | 0.9985 |
| Trap MAE | 0.92 km/h | 0.97 km/h |

Reference sanity (surrogate − physics): K5 +0.009 / R1 −0.012 / Hayabusa
−0.003 s.

## v2.31 (December 6, 2026)

Regen trigger: sourced gearing batch 14 (reports/gearing_sourcing_2026_12.md):
manufacturer-document gearing for 8 more bikes, and the KTM 1190 RC8 R's
engine corrected to 1195 cc. The pinned references do not move. Same
recipe as v2.30: 537 bikes → 9,058 tasks, 9,057 valid rows; hidden 128,64,
600 epochs, 3 restarts.

| Metric (ET) | v2.30 | v2.31 |
|---|---|---|
| Holdout MAE | 62.9 ms (n=1,351) | 67.5 ms (n=1,351) |
| Holdout RMSE | 108.5 ms | 109.8 ms |
| Holdout R² | 0.9987 | 0.9987 |
| Trap MAE | 0.93 km/h | 0.92 km/h |

Reference sanity (surrogate − physics): K5 −0.009 / R1 −0.037 / Hayabusa
−0.057 s.

## v2.30 (December 6, 2026)

Regen trigger: sourced gearing batch 13 (reports/gearing_sourcing_2026_12.md):
manufacturer-document gearing for 16 catalog bikes without a drag-strip
benchmark. The pinned references do not move. Same recipe as v2.29: 537
bikes → 9,058 tasks, 9,057 valid rows; hidden 128,64, 600 epochs, 3
restarts.

| Metric (ET) | v2.29 | v2.30 |
|---|---|---|
| Holdout MAE | 67.3 ms (n=1,351) | 62.9 ms (n=1,351) |
| Holdout RMSE | 110.6 ms | 108.5 ms |
| Holdout R² | 0.9987 | 0.9987 |
| Trap MAE | 0.90 km/h | 0.93 km/h |

Reference sanity (surrogate − physics): K5 +0.015 / R1 +0.013 / Hayabusa
+0.019 s.

## v2.29 (December 6, 2026)

Regen trigger: sourced gearing batch 12 (reports/gearing_sourcing_2026_12.md):
manufacturer-document gearing for 7 more benchmarked bikes. The pinned
references do not move. Same recipe as v2.28: 537 bikes → 9,058 tasks,
9,057 valid rows; hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.28 | v2.29 |
|---|---|---|
| Holdout MAE | 66.2 ms (n=1,351) | 67.3 ms (n=1,351) |
| Holdout RMSE | 113.3 ms | 110.6 ms |
| Holdout R² | 0.9986 | 0.9987 |
| Trap MAE | 0.93 km/h | 0.90 km/h |

Reference sanity (surrogate − physics): K5 +0.011 / R1 −0.017 / Hayabusa
−0.062 s.

## v2.28 (December 6, 2026)

Regen trigger: sourced gearing batch 11 (reports/gearing_sourcing_2026_12.md):
manufacturer-document gearing for 71 more bikes, 15 of them benchmarked.
The pinned references do not move. Same recipe as v2.27: 537 bikes → 9,058
tasks, 9,057 valid rows; hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.27 | v2.28 |
|---|---|---|
| Holdout MAE | 67.0 ms (n=1,351) | 66.2 ms (n=1,351) |
| Holdout RMSE | 116.7 ms | 113.3 ms |
| Holdout R² | 0.9985 | 0.9986 |
| Trap MAE | 0.95 km/h | 0.93 km/h |

Reference sanity (surrogate − physics): K5 +0.036 / R1 +0.006 / Hayabusa
−0.010 s.

## v2.27 (December 2, 2026)

Regen trigger: the wheel-dyno power change (a curve measured at the wheel
delivers its own power, launch clutch heat follows the torque the clutch
passes, and a library wheel curve may not peak above the rated crank power;
reports/wheel_dyno_power_2026_12.md). 35 catalog bikes' simulated times
moved, and the pinned references with them (10.1687 / 10.2077 / 10.1824 →
10.0798 / 10.1155 / 10.0834 s). Same recipe as v2.26: 537 bikes → 9,058
tasks, 9,057 valid rows; hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.26 | v2.27 |
|---|---|---|
| Holdout MAE | 70.1 ms (n=1,351) | 67.0 ms (n=1,351) |
| Holdout RMSE | 125.3 ms | 116.7 ms |
| Holdout R² | 0.9983 | 0.9985 |
| Trap MAE | 0.93 km/h | 0.95 km/h |

Reference sanity (surrogate − physics): K5 +0.034 / R1 −0.010 / Hayabusa
−0.021 s.

## v2.26 (December 2, 2026)

Regen trigger: sourced gearing batch 10 (reports/gearing_sourcing_2026_12.md):
manufacturer-document gearing for 11 more bikes, none of them benchmarked.
Same recipe as v2.25: 537 bikes → 9,058 tasks, 9,057 valid rows; hidden
128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.25 | v2.26 |
|---|---|---|
| Holdout MAE | 65.6 ms (n=1,351) | 70.1 ms (n=1,351) |
| Holdout RMSE | 113.8 ms | 125.3 ms |
| Holdout R² | 0.9986 | 0.9983 |
| Trap MAE | 0.95 km/h | 0.93 km/h |

Training-to-training spread: the dataset moved for 11 bikes only, so the
change in holdout error is restart noise of the same order as earlier
versions (v2.23 72.1 ms, v2.24 69.0 ms). Reference sanity (surrogate −
physics): K5 +0.016 / R1 +0.009 / Hayabusa +0.007 s.

## v2.25 (December 1, 2026)

Regen trigger: sourced gearing batch 9 (reports/gearing_sourcing_2026_12.md):
manufacturer-document gearing for 5 more bikes, on top of the v2.24 physics
core. Same recipe as v2.24: 537 bikes → 9,058 tasks, 9,057 valid rows;
hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.24 | v2.25 |
|---|---|---|
| Holdout MAE | 69.0 ms (n=1,351) | 65.6 ms (n=1,351) |
| Holdout RMSE | 117.4 ms | 113.8 ms |
| Holdout R² | 0.9985 | 0.9986 |
| Trap MAE | 0.96 km/h | 0.95 km/h |

Reference sanity (surrogate − physics): K5 +0.040 / R1 +0.029 / Hayabusa
−0.011 s.

## v2.24 (December 1, 2026)

Regen trigger: the physics-core change (tyre slip, tyre relaxation, one
launch-control constant in place of the fitted class launch numbers;
reports/physics_core_2026_12.md). Every simulated time moved, the pinned
references included (10.0436 / 10.1092 / 10.1100 → 10.1687 / 10.2077 /
10.1824 s). Same recipe as v2.23: 537 bikes → 9,058 tasks, 9,057 valid
rows; hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.23 | v2.24 |
|---|---|---|
| Holdout MAE | 72.1 ms (n=1,351) | 69.0 ms (n=1,351) |
| Holdout RMSE | 115.7 ms | 117.4 ms |
| Holdout R² | 0.9985 | 0.9985 |
| Trap MAE | 0.99 km/h | 0.96 km/h |

Reference sanity (surrogate − physics): K5 +0.002 / R1 +0.004 / Hayabusa
−0.020 s.

## v2.23 (December 1, 2026)

Regen trigger: sourced gearing batch 8 (reports/gearing_sourcing_2026_12.md):
manufacturer-document gearing for 20 more bikes. Same recipe as v2.22: 537
bikes → 9,058 tasks, 9,057 valid rows; hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.22 | v2.23 |
|---|---|---|
| Holdout MAE | 73.2 ms (n=1,351) | 72.1 ms (n=1,351) |
| Holdout RMSE | 121.3 ms | 115.7 ms |
| Holdout R² | 0.9984 | 0.9985 |
| Trap MAE | 0.99 km/h | 0.99 km/h |

Reference sanity (surrogate − physics): K5 +0.017 / R1 +0.016 / Hayabusa
−0.019 s.

## v2.22 (December 1, 2026)

Regen trigger: six catalog entries with no real bike behind them removed
and the Apache RTR 165 RP moved to its 2021-2022 band
(reports/kerb_weights_2026_12.md). Same recipe as v2.21: 537 bikes → 9,058
tasks, 9,057 valid rows (one perturbation of the Passion XPro 110 at 2,350 m
fell outside the ET range filter); hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.21 | v2.22 |
|---|---|---|
| Holdout MAE | 71.9 ms (n=1,367) | 73.2 ms (n=1,351) |
| Holdout RMSE | 113.3 ms | 121.3 ms |
| Holdout R² | 0.9986 | 0.9984 |
| Trap MAE | 1.00 km/h | 0.99 km/h |

Reference sanity (surrogate − physics): K5 +0.037 / R1 +0.031 / Hayabusa
−0.012 s.

## v2.21 (December 1, 2026)

Regen trigger: sourced gearing batch 7 (reports/gearing_sourcing_2026_12.md):
manufacturer-document gearing for 18 more bikes. Same recipe as v2.20: 543
bikes → 9,168 tasks, 9,168/9,168 valid rows; hidden 128,64, 600 epochs,
3 restarts.

| Metric (ET) | v2.20 | v2.21 |
|---|---|---|
| Holdout MAE | 72.1 ms (n=1,367) | 71.9 ms (n=1,367) |
| Holdout RMSE | 109.2 ms | 113.3 ms |
| Holdout R² | 0.9987 | 0.9986 |
| Trap MAE | 1.04 km/h | 1.00 km/h |

Reference sanity (surrogate − physics): K5 +0.084 / R1 +0.010 / Hayabusa
−0.037 s.

## v2.20 (December 1, 2026)

Regen trigger: published kerb weights, batch 5 (reports/kerb_weights_2026_12.md):
13 bikes held in earlier batches. Same recipe as v2.19: 543 bikes → 9,168
tasks, 9,168/9,168 valid rows; hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.19 | v2.20 |
|---|---|---|
| Holdout MAE | 72.2 ms (n=1,367) | 72.1 ms (n=1,367) |
| Holdout RMSE | 111.5 ms | 109.2 ms |
| Holdout R² | 0.9986 | 0.9987 |
| Trap MAE | 1.01 km/h | 1.04 km/h |

Reference sanity (surrogate − physics): K5 +0.025 / R1 −0.049 / Hayabusa
−0.021 s.

## v2.19 (December 1, 2026)

Regen trigger: published kerb weights, batch 4 (reports/kerb_weights_2026_12.md):
manufacturer kerb figures for 51 Royal Enfield, Jawa, Yezdi, Hero, TVS and
other flagged bikes. Same recipe as v2.18: 543 bikes → 9,168 tasks,
9,168/9,168 valid rows; hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.18 | v2.19 |
|---|---|---|
| Holdout MAE | 69.7 ms (n=1,367) | 72.2 ms (n=1,367) |
| Holdout RMSE | 108.5 ms | 111.5 ms |
| Holdout R² | 0.9987 | 0.9986 |
| Trap MAE | 0.99 km/h | 1.01 km/h |

Reference sanity (surrogate − physics): K5 −0.003 / R1 −0.045 / Hayabusa
−0.008 s.

## v2.18 (December 1, 2026)

Regen trigger: sourced gearing batch 6 (reports/gearing_sourcing_2026_12.md):
export-market audit of the Japanese-sourced gearing entries and seven held
bikes confirmed on export documents. Same recipe as v2.17: 543 bikes →
9,168 tasks, 9,168/9,168 valid rows; hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.17 | v2.18 |
|---|---|---|
| Holdout MAE | 70.6 ms (n=1,367) | 69.7 ms (n=1,367) |
| Holdout RMSE | 107.4 ms | 108.5 ms |
| Holdout R² | 0.9987 | 0.9987 |
| Trap MAE | 1.01 km/h | 0.99 km/h |

Reference sanity (surrogate − physics): K5 +0.039 / R1 +0.006 / Hayabusa
+0.002 s.

## v2.17 (December 1, 2026)

Regen trigger: published kerb weights, batch 3 (reports/kerb_weights_2026_12.md):
manufacturer kerb figures for 26 Suzuki, Triumph, BMW, Moto Guzzi and
Harley-Davidson bikes and seven cited Triumph dry weights. Same recipe as
v2.16: 543 bikes → 9,168 tasks, 9,168/9,168 valid rows; hidden 128,64, 600
epochs, 3 restarts.

| Metric (ET) | v2.16 | v2.17 |
|---|---|---|
| Holdout MAE | 71.1 ms (n=1,367) | 70.6 ms (n=1,367) |
| Holdout RMSE | 107.0 ms | 107.4 ms |
| Holdout R² | 0.9987 | 0.9987 |
| Trap MAE | 1.02 km/h | 1.01 km/h |

Reference sanity (surrogate − physics): K5 +0.044 / R1 −0.025 / Hayabusa
+0.003 s.

## v2.16 (December 1, 2026)

Regen trigger: sourced gearing batch 5 (reports/gearing_sourcing_2026_12.md):
manufacturer-document gearing for 19 more bikes. Same recipe as v2.15:
543 bikes → 9,168 tasks, 9,168/9,168 valid rows; hidden 128,64, 600
epochs, 3 restarts.

| Metric (ET) | v2.15 | v2.16 |
|---|---|---|
| Holdout MAE | 71.7 ms (n=1,367) | 71.1 ms (n=1,367) |
| Holdout RMSE | 110.9 ms | 107.0 ms |
| Holdout R² | 0.9986 | 0.9987 |
| Trap MAE | 1.03 km/h | 1.02 km/h |

Reference sanity (surrogate − physics): K5 +0.006 / R1 −0.040 / Hayabusa
−0.017 s.

## v2.15 (December 1, 2026)

Regen trigger: sourced gearing batch 4 (reports/gearing_sourcing_2026_12.md):
manufacturer-document gearing for 18 more bikes. Same recipe as v2.14:
543 bikes → 9,168 tasks, 9,168/9,168 valid rows; hidden 128,64, 600
epochs, 3 restarts.

| Metric (ET) | v2.14 | v2.15 |
|---|---|---|
| Holdout MAE | 74.9 ms (n=1,367) | 71.7 ms (n=1,367) |
| Holdout RMSE | 112.3 ms | 110.9 ms |
| Holdout R² | 0.9986 | 0.9986 |
| Trap MAE | 1.03 km/h | 1.03 km/h |

Reference sanity (surrogate − physics): K5 −0.014 / R1 −0.007 / Hayabusa
−0.021 s.

## v2.14 (December 1, 2026)

Regen trigger: published kerb weights, batch 2 (reports/kerb_weights_2026_12.md):
manufacturer kerb figures for 42 Kawasaki and Yamaha bikes, sourced ZRX1200R
gearing and the H2R's kW-derived power. Same recipe as v2.13: 543 bikes →
9,168 tasks, 9,168/9,168 valid rows; hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.13 | v2.14 |
|---|---|---|
| Holdout MAE | 74.2 ms (n=1,367) | 74.9 ms (n=1,367) |
| Holdout RMSE | 114.4 ms | 112.3 ms |
| Holdout R² | 0.9986 | 0.9986 |
| Trap MAE | 1.00 km/h | 1.03 km/h |

Reference sanity (surrogate − physics): K5 −0.067 / R1 +0.005 / Hayabusa
+0.011 s.

## v2.13 (December 1, 2026)

Regen trigger: published kerb weights, batch 1 (reports/kerb_weights_2026_12.md):
manufacturer kerb figures for 54 Honda and Bajaj bikes. Same recipe as
v2.12: 543 bikes → 9,168 tasks, 9,168/9,168 valid rows; hidden 128,64, 600
epochs, 3 restarts.

| Metric (ET) | v2.12 | v2.13 |
|---|---|---|
| Holdout MAE | 70.9 ms (n=1,367) | 74.2 ms (n=1,367) |
| Holdout RMSE | 105.6 ms | 114.4 ms |
| Holdout R² | 0.9988 | 0.9986 |
| Trap MAE | 0.98 km/h | 1.00 km/h |

Reference sanity (surrogate − physics): K5 −0.040 / R1 −0.046 / Hayabusa
−0.035 s.

## v2.12 (December 1, 2026)

Regen trigger: sourced gearing batch 3 (reports/gearing_sourcing_2026_12.md):
manufacturer-document gearing for 25 more bikes. Same recipe as v2.11:
543 bikes → 9,168 tasks, 9,168/9,168 valid rows; hidden 128,64, 600
epochs, 3 restarts.

| Metric (ET) | v2.11 | v2.12 |
|---|---|---|
| Holdout MAE | 69.3 ms (n=1,367) | 70.9 ms (n=1,367) |
| Holdout RMSE | 108.3 ms | 105.6 ms |
| Holdout R² | 0.9987 | 0.9988 |
| Trap MAE | 0.97 km/h | 0.98 km/h |

Reference sanity (surrogate − physics): K5 −0.020 / R1 +0.005 / Hayabusa
+0.018 s.

## v2.11 (December 1, 2026)

Regen trigger: sourced gearing batch 2 (reports/gearing_sourcing_2026_12.md):
manufacturer-document gearing for 29 more bikes. Same recipe as v2.10: 543
bikes → 9,168 tasks (149 perturbation bases); 9,168/9,168 valid rows (518
stock, 25 stock evaluation, 25 modified evaluation, 8,600 perturbations);
hidden 128,64, 600 epochs, 3 restarts.

| Metric (ET) | v2.10 | v2.11 |
|---|---|---|
| Holdout MAE | 72.1 ms (n=1,365) | 69.3 ms (n=1,367) |
| Holdout RMSE | 113.9 ms | 108.3 ms |
| Holdout R² | 0.9986 | 0.9987 |
| Trap MAE | 1.08 km/h | 0.97 km/h |

Reference sanity (surrogate − physics): K5 +0.008 / R1 +0.014 / Hayabusa
−0.015 s.

## v2.10 (December 1, 2026)

Regen trigger: sourced gearing batch 1 (reports/gearing_sourcing_2026_12.md):
manufacturer-document gearing for 53 small and mid bikes. Same recipe as
v2.9: 543 bikes → 9,152 tasks; 9,152/9,152 valid rows (518 stock, 25 stock
evaluation, 25 modified evaluation, 8,584 perturbations); hidden 128,64,
600 epochs, 3 restarts. Labels simulated with the Rust core, 20 s for all sims.

| Metric (ET) | v2.9 | v2.10 |
|---|---|---|
| Holdout MAE | 71.0 ms (n=1,365) | 72.1 ms (n=1,365) |
| Holdout RMSE | 109.7 ms | 113.9 ms |
| Holdout R² | 0.9987 | 0.9986 |
| Trap MAE | 1.01 km/h | 1.08 km/h |

Reference sanity (surrogate − physics): K5 −0.068 / R1 −0.033 / Hayabusa
−0.065 s.

## v2.9 (December 1, 2026)

Regen trigger: the 2026-12 data audit (reports/data_audit_2026_12_01.md):
25 kerb weights moved out of `dry_mass_kg`, the importer's wet-to-dry
conversion, Hayabusa and Panigale V4 spec fixes, nine new 2025-2026 models
(543 bikes) and the re-run round-3 tuner's sport-twin / other / cruiser
knobs. Same recipe as v2.8: 543 bikes → 9,152 tasks, cluster-stratified
(148 perturbation bases, 25 held-out evaluation bikes); 9,152/9,152 valid
rows (518 stock, 25 stock evaluation, 25 modified evaluation, 8,584
perturbations); hidden 128,64, 600 epochs, 3 restarts. Labels simulated
with the Rust core, 18 s for all sims.

| Metric (ET) | v2.8 | v2.9 |
|---|---|---|
| Holdout MAE | 76.6 ms (n=1,347) | 71.0 ms (n=1,365) |
| Holdout RMSE | 117.1 ms | 109.7 ms |
| Holdout R² | 0.9985 | 0.9987 |
| Trap MAE | 0.96 km/h | 1.01 km/h |

Reference sanity (surrogate − physics): K5 +0.025 / R1 −0.010 / Hayabusa
−0.055 s.

## v2.8 (November 10, 2026)

Regen trigger: the combined release (PR #126's physics epoch plus PR #127's
catalog clean-up to 534 bikes and the hot/cold-day power correction). Same
recipe as v2.7: 534 bikes → 9,035 tasks, cluster-stratified (148 perturbation
bases, 25 held-out evaluation bikes); 9,035/9,035 valid rows (509 stock, 25
stock evaluation, 25 modified evaluation, 8,476 perturbations); hidden 128,64,
600 epochs, 3 restarts. Labels simulated with the Rust core (bit-identical to
the Python reference), 24 s for all sims.

| Metric (ET) | v2.7 | v2.8 |
|---|---|---|
| Holdout MAE | 69.8 ms (n=1,363) | 76.6 ms (n=1,347) |
| Holdout RMSE | 107.0 ms | 117.1 ms |
| Holdout R² | 0.9989 | 0.9985 |
| Trap MAE | 1.02 km/h | 0.96 km/h |

Reference sanity (surrogate − physics): K5 +0.010 / R1 −0.018 / Hayabusa
+0.016 s. The small step back in ET error comes with a different catalog and
holdout set, so the two columns are not a like-for-like comparison.

## v2.7 (November 5, 2026) — 2026-10/11 accuracy-epoch regen

Regen trigger: the 2026-10/11 accuracy epoch (ADR-0002): combined bike +
rider CoG wheelie limit, drag pitch moment, tyre heat balance, 1-ft rollout
timing (ET = t(402.336 m) − t(0.3048 m)), the round-3 `wheelie_margin`
knob and every cluster re-selected from neutral; full reseed chain re-run
(reference rows now tagged `reference_litre_195p`). Pinned references moved
9.9331 / 10.1436 / 10.3633 → 10.0436 / 10.1092 / 10.1100 s. Standing
contract unchanged: **a surrogate is a cache of the physics — regenerate
after any reseed/retune, in the same session.**

FULL regeneration, same recipe (fresh `plan`: 541 bikes → 9,142 tasks,
cluster-stratified, 149 perturb bases / 25 eval bikes; 9,142/9,142 valid
rows — 516 stock + 25 stock_eval + 25 mod_eval + 8,576 perturb; hidden
128,64 · epochs 600 · restarts 3). Labels were simulated with
`motoquant.engine_select.make_engine` — the Rust core (bit-identical to the
Python reference on this host, `native.host_math()["exact"]`), 29 s wall for
all 9,142 sims on 4 cores (`scripts/surrogate_v2_gen.py` now uses
`make_engine`).

| Metric (ET)            | v2.6                  | v2.7                   |
|------------------------|-----------------------|------------------------|
| Holdout MAE            | 110.5 ms (n=1,361)    | **69.8 ms** (n=1,363)  |
| Holdout RMSE           | 174.9 ms              | **107.0 ms**           |
| Holdout R²             | 0.9962                | **0.9989**             |
| trap MAE               | 1.67 km/h             | **1.02 km/h**          |

The epoch's launch model (wheelie-limited, margin-held to 60 ft) is a
smoother function of the 26 features than the July/August traction-limited
launch with per-cluster grip correctors, and the round-3 knobs set rated
rubber (mu_peak_scale 1.0) everywhere, so the category-blind schema fits it
better. Reference sanity (surrogate − physics): K5 +0.033 / R1 +0.007 /
Hayabusa +0.017 s.

## v2.6 (August 8, 2026) — crank-semantics epoch regen

Regen trigger: the 2026-08-08 crank-semantics pass (synthetic catalog curves
declared crank + `_CRANK_MODE_RECAL`, cluster retune against the July-17
honest rows, catalog dedup, gearing fix for the 299-limited heavies,
fitment/quickshifter patches, full reseed). Standing contract unchanged:
**a surrogate is a cache of the physics — regenerate after any
reseed/retune, in the same session.**

**Web-export extension (2026-08-11):** the in-browser quick-sim assets
(`web/public/surrogate/model.json` + `bikes.json`, generated by
`scripts/gen_surrogate_web.py`, consumed by `web/lib/surrogate.js`) are a
cache of THIS artifact — regenerate them in the same session as any surrogate
or DB regen (`make surrogate-web`). Both files carry the npz sha256 and the
JS refuses a mismatched pair, so a forgotten regen degrades to server-only
rather than serving stale numbers. Parity contract: client == server
surrogate pipeline to <1e-9 s, pinned by tests/test_surrogate_web_export.py.

FULL regeneration, same recipe (541 bikes → 9,126 tasks, cluster-stratified;
9,124 valid rows; hidden 128,64 · epochs 600 · restarts 3):

| Metric (ET)            | v2.5                 | v2.6                  |
|------------------------|----------------------|-----------------------|
| Holdout MAE            | 105.5 ms (n=1,361)   | **110.5 ms** (n=1,361)|
| Holdout RMSE           | 254.3 ms             | **174.9 ms**          |
| Holdout R²             | 0.9914               | **0.9962**            |
| trap MAE               | 1.58 km/h            | **1.67 km/h**         |

RMSE nearly halved and R² recovered past the v2.4 level — the crank recal
made the power-to-wheel mapping more uniform across the catalog, which the
26-feature schema captures better than the July-13 state. MAE is flat-to-
slightly-worse (the per-cluster launch knobs remain category-dependent
dynamics the schema is blind to; category-aware features stay the v2.7
candidate). Reference sanity: K5 −0.016 / R1 +0.058 / Busa +0.021 s vs
physics.

## v2.5 (July 13, 2026) — physics-epoch + spec-fix regen

Regen trigger: the July-13 physics epoch (locked-clutch deceleration,
iterated weight-transfer→traction cap, slip-phase ram-air+parasitic,
front-wheel inertia radius, per-cluster mu_peak_scale recalibration) moved
the pinned baselines and every catalog bike; 56 spec fixes + full reseed on
top. Standing contract: **a surrogate is a cache of the physics —
REGENERATE AFTER ANY RESEED/RETUNE, in the same session.**

FULL regeneration, same recipe as v2.4 (541 bikes → 9,126 tasks, cluster-
stratified; 9,124 valid rows; hidden 160,96 · epochs 700 · restarts 2):

| Metric (ET)            | v2.4                 | v2.5                                    |
|------------------------|----------------------|------------------------------------------|
| Holdout MAE            | 89.2 ms (n=1,361)    | **105.5 ms** (n=1,361)                   |
| Holdout RMSE           | 191.6 ms             | **254.3 ms**                             |
| Holdout R²             | 0.9954               | **0.9914**                               |
| trap MAE               | 1.40 km/h            | 1.58 km/h                                |

The modest accuracy step back is expected: the epoch's converged traction
cap + shift-window deceleration add launch/shift dynamics the 26-feature
vector only partially encodes. References: K5 surrogate 10.028 vs physics
9.933 (+0.095), R1 +0.008, Hayabusa −0.039 — the optimizer's
full-sim-verify loop covers the K5-class residual as before.

## v2.4 (July 6, 2026) — taxonomy-v2 retune + reference-row fix

Regen trigger: the July-6 full-corpus accuracy overhaul (cylinder-aware
taxonomy v2 + per-cluster knob retune + cylinder-aware synthetic-curve tail
+ reference bike_configs category_tag fix + full reseed) moved runtime
physics for most of the catalog. Standing contract: **a surrogate is a cache
of the physics — REGENERATE AFTER ANY RESEED/RETUNE, in the same session.**

FULL regeneration (no transplant), same as v2.3: 541 bikes → 9,126 tasks
(148 perturb bases / 25 eval bikes), plan cluster-stratified on the NEW
12-cluster taxonomy (71 sport_twin_600_1300 / 47 single_300_500 /
4 small_i4_screamer members represented). 9,126/9,126 fresh sims, all valid
(516 stock + 25 stock_eval + 25 mod_eval + 8,560 perturb).

Same recipe (hidden 160,96 · epochs 700 · restarts 2 · split seed 42):

| Metric (ET)            | v2.3                 | v2.4                                    |
|------------------------|----------------------|------------------------------------------|
| Holdout MAE            | 87.7 ms (n=1,356)    | **89.2 ms** (n=1,361)                   |
| Holdout RMSE           | 354.2 ms             | **191.6 ms**                            |
| Holdout R²             | 0.9853               | **0.9954**                              |
| trap MAE               | 1.39 km/h            | 1.40 km/h                               |
| Envelope at stock      | 541/541              | **541/541**                             |

The RMSE nearly halved and R² improved because the July-6 retune smoothed
the launch-model behaviour the degenerate slow-regime rows used to hit.
Reference presets (surrogate − physics): K5 +0.078 / R1 +0.051 /
**Hayabusa −0.057** — the hand-curated Hayabusa preset's documented v2.2/v2.3
structural outlier (−0.307) is RESOLVED: its DB row previously carried
category_tag=NULL and dispatched into the wrong launch cluster; the July-6
reference-row patch fixed the dispatch, so the training data and the preset
now agree. Rollback: `cp surrogate_numpy_v2_3.npz.bak surrogate_numpy.npz`.

## v2.3 (July 4, 2026) — 541-bike catalog + shaft/belt gearing reseed

Regen trigger: 6 new bikes (bmids 4632–4637 — Kove 800X, Kove 450 Rally,
QJ Motor SRK 921, Zontes 703F, Benda Chinchilla 500, CFMoto 800MT Sport;
`bike_models` 535 → 541) plus this session's shaft/belt final-drive gearing
changes, which moved several bikes' stock configs. The standing contract:
**a surrogate is a cache of the physics — REGENERATE AFTER ANY RESEED/RETUNE,
in the same session.**

**FULL regeneration this time (no transplant).** Unlike v2.1/v2.2's smart
staleness-gated transplant, v2.3 re-simmed EVERY current bike and EVERY
perturbation fresh. This is the safest path on a grown catalog: it sidesteps
the PLAN NOTE hazard entirely (re-running `plan` re-shuffles eval/base roles,
which only invalidates rows when you TRANSPLANT them from the previous
dataset — with all rows freshly labelled, the reshuffle is harmless). Default
plan: 541 bikes → 9,094 tasks (146 perturb bases / 25 eval bikes); knob
streams keyed `rng(SEED + bmid)` / `rng(SEED + 7e6 + bmid)` as before.
**9,094/9,094 fresh sims, all valid** (516 stock + 25 stock_eval + 25 mod_eval
+ 8,528 perturb). ~4,240 core-seconds on a 4-core sandbox.

Same recipe (hidden 160,96 · epochs 700 · restarts 2 · split seed 42):

| Metric (ET)            | v2.2                 | v2.3                                    |
|------------------------|----------------------|-----------------------------------------|
| Holdout MAE            | 84.1 ms (n=1,426)    | **87.7 ms** (n=1,356)                   |
| Holdout RMSE           | 309.1 ms             | 354.2 ms                                |
| Holdout R²             | 0.9884               | 0.9853                                  |
| trap MAE               | 1.27 km/h            | 1.39 km/h                               |
| Envelope at stock      | 535/535              | **541/541** (incl. all 6 new bikes)     |

Comparable to v2.2, not degraded. The elevated RMSE is again driven by the
degenerate slow-regime rows flagged under v2.2 (litre bikes going SLOWER at
power_scale ≥ ~1.45 — the **PHYSICS FLAG below is still open**, not fixed
here; those rows are true labels and were kept).

The 6 new bikes predict tight against fresh physics on the production DB path
(surrogate − physics): Kove 800X −0.017 / Kove 450 Rally −0.036 / QJ SRK 921
+0.001 / Zontes 703F +0.018 / Benda Chinchilla 500 −0.007 / CFMoto 800MT
+0.013 s — all well inside the holdout MAE. Reference presets: K5 +0.085 s
(marginally past the informal ±0.05 gate, inside holdout MAE), R1 +0.000 s;
hand-curated Hayabusa preset −0.307 s (documented structural outlier).
`tests/test_surrogate_numpy_artifact.py` unaffected (physics baselines are
independent of the surrogate). Rollback:
`cp surrogate_numpy_v2_2.npz.bak surrogate_numpy.npz`.

## v2.2 (July 3, 2026) — 535-bike catalog + post-audit label refresh

Regen trigger: 34 new bikes (ids 4598–4631 — Harley/Indian cruisers, ZX-12R,
V-Max 1200, GSX-R600/750 L1, Kove/Benda/QJ/CFMoto/Zontes, Ninja 1100SX,
CBR600RR '24, Raider R150; `bike_models` 501 → 535) plus the same-day DB
reseed that corrected ~20 shaft/belt final-drive ratios (fabricated 2.471
chain gearing → real ratios). **The stock-probe audit then found the drift
was much wider: 131 of 501 old bikes were stale** — most of it from the
July 2 audit session (year-aware multi-generation reseed of 498 configs,
high-power cruiser/ADV grip gate, kerb→dry mass, benchmark spec corrections)
which was never followed by a surrogate regen. v2.1 had been serving stale
labels for ~100 bikes for a day. The standing contract stands: **a surrogate
is a cache of the physics — REGENERATE AFTER ANY RESEED/RETUNE, in the same
session.**

Smart regen (three staleness gates, then transplant):

* fresh STOCK sims for all 535 bikes → 122 old bikes moved >0.02 s (or had
  feature drift — final_drive_ratio / rolling radius / spec corrections);
* free perturb-row audit: 600 already-fresh perturbation rows diffed against
  their v2.1 counterparts (mean |dET| 1.7 ms) → 2 promotions;
* MAX-POWER probe on all 361 remaining kept bikes (worst residual before
  promotion 121.8 ms, mean 1.5 ms) → 7 promotions (Speed Triple 1200 RS/RR,
  RC8 R, Pan America, 1390 SDR EVO, R 1250 RT, GSX-R 600 K8 — invisible at
  stock, bind under the optimizer's power scaling);
* final split: **131 stale regenerated / 354 transplanted / 34 new / 25 eval**;
* 4,295 fresh sims total (535 stock + 25 mod_eval + 3,735 perturbation) and
  5,265 rows transplanted tid-aligned from v2.1. 9,560/9,560 rows valid
  (510 stock + 25 stock_eval + 25 mod_eval + 9,000 perturb).

PLAN NOTE (matters for the next regen): re-running `surrogate_v2_gen.py plan`
on a grown catalog re-shuffles the eval/base picks (the RNG consumes
differently) — a fresh plan would have flipped 198 old bikes' roles and
invalidated their transplantable rows for no physical reason. The v2.2 plan
was therefore built session-side with the v2.1 roles PRESERVED for all 501
old bikes (reconstruct roles from the previous dataset: eval = `stock_eval`
bmids, base = 28 perturb rows, other = 12 — per-bike knob streams are keyed
`rng(SEED + bmid)` / `rng(SEED + 7e6 + bmid)`, so a bike that keeps its role
keeps its exact knob sequence) and the 34 new bikes added as dense
perturbation bases (28 rows each — new structural territory earns dense
coverage). Plan: 9,560 tasks, 180 bases / 330 others / 25 eval.

Same recipe (hidden 160,96 · epochs 700 · restarts 2 · split seed 42):

| Metric (ET)            | v2.1                 | v2.2                                    |
|------------------------|----------------------|-----------------------------------------|
| Holdout MAE            | 58.5 ms (n=1,278)    | **84.1 ms** (n=1,426; 74.3 ms excl. the 2 pathological rows below) |
| Holdout RMSE           | 105.7 ms             | 309.1 ms (125.1 ms excl. pathological)  |
| Holdout R²             | 0.9987               | 0.9884                                  |
| trap MAE               | 0.91 km/h            | 1.27 km/h                               |
| 25 UNSEEN bikes, stock | 113.6 ms             | 180.1 ms                                |
| UNSEEN, +20 %/−8 kg    | 102.4 ms             | 147.5 ms                                |
| delta-sign agreement   | 25/25 (95.9 ms)      | 25/25 (delta MAE **84.4 ms** — better)  |
| Envelope at stock      | 501/501              | **535/535** (incl. Breakout 117's 240 tire) |

Reference presets: K5 +0.054 s (marginally past the informal ±0.05 gate,
inside holdout MAE), R1 +0.044 s; hand-curated Hayabusa preset −0.285 s
(documented structural outlier, was −0.336). Spot suite on the production DB
path: Hayabusa +0.017 / R15 V4 +0.112 / Duke 390 −0.001 / **ZX-12R +0.001 /
Breakout 117 +0.028 / Kove 450RR +0.002** — all far inside the 0.5 s gate.

**PHYSICS FLAG (found by this regen, NOT fixed — out of scope):** 9 fresh
rows (YZF-R1 '04-06, Panigale V4 '18-24, BMW R 18) collapse into a degenerate
slow regime at power_scale ≥ ~1.45: ET 18–22 s with trap 70–84 km/h on litre
bikes, and MORE power makes it SLOWER (R1 ×1.55 → 21.2 s, ×1.59 → 22.1 s;
reproducible, `finished_quarter=True`). v2.1's physics produced ZERO such
rows under the identical knob distribution — this regime is new since the
July 2 physics/reseed changes (grip-gate / launch-knob territory, likely a
wheelie-control or over-clutch spiral). The rows are true labels and were
kept (they account for most of the holdout MAE/RMSE increase). Prod exposure
is small — +45 %-power configs essentially only arise from boost kits, which
`SurrogatePredictor` always full-sims — but a physics session should
root-cause it.

Optimizer re-proof (4-core sandbox): Hayabusa ₹450k full_race **14.6 s**
(148 surrogate / 32 full-sim calls + 9 verify, 8 out-of-envelope), base
10.223 → 9.246 s (Δ −0.978 s), ₹449.8k spend, 6 parts, no duplicate
exclusives. `tests/test_surrogate_numpy_artifact.py` 8/8 green against the
new artifact. Rollback: `cp surrogate_numpy_v2_1.npz.bak surrogate_numpy.npz`.

## v2.1 (June 12, 2026) — same-night retrain after the physics retune — SUPERSEDED by v2.2

v2 was generated and the physics moved underneath it THE SAME NIGHT: the
per-cluster launch knobs were retuned (entry_150_200, entry_200_300,
mid_twin_300_500, other, cruiser_1300p in `category_profiles.py`) and the
R15/MT-15/RTR-200 family specs + DB rows were corrected + reseeded. The v2
labels went stale for every affected bike — the artifact regression suite
caught it (R15 V4, bike_id=81: surrogate 17.787 s vs fresh sim 18.296 s,
0.51 s off). **Lesson for future sessions: a surrogate is a cache of the
physics — REGENERATE AFTER ANY RESEED/RETUNE, in the same session.**

Smart regen (same plan, seed 42, task-identical to v2 — verified tid-for-tid):

* fresh STOCK sims for all 501 bikes → 31 moved >0.02 s vs the v2 dataset
  (15 litre_sport_600_1000, 7 entry_150_200, 5 litre_sport_195p, 2
  mid_twin_500_700, 1 entry_200_300, 1 other — the litre movers come from
  the same-night benchmark-audit spec corrections, not the launch knobs);
* second probe: every KEPT bike re-simmed at its MAX-POWER perturbation
  (launch-knob retunes can be invisible at stock but bind under the
  optimizer's power scaling) → worst residual 14 ms, **0 promotions**;
* regenerated: all 501 stock rows, all 50 eval rows (25 stock + 25
  "+20 %/−8 kg"), full perturbation sets for the 31 moved bikes, plus the
  447 probe rows — **1,593 fresh sims**; the 6,981 perturbation rows of
  two-point-verified kept bikes transplanted from the v2 shards tid-aligned.
  8,574/8,574 rows valid, kind mix identical to v2.

Same recipe (hidden 160,96 · epochs 700 · restarts 2 · split seed 42):

| Metric (ET)            | Holdout (1,278 rows) | 25 UNSEEN bikes, stock | UNSEEN, +20 %/−8 kg |
|------------------------|----------------------|------------------------|----------------------|
| MAE                    | **58.5 ms** (v2 74.6)| 113.6 ms (v2 166.6)    | 102.4 ms (v2 132.4)  |
| RMSE                   | 105.7 ms             | —                      | —                    |
| R²                     | 0.9987               | —                      | —                    |
| trap MAE               | 0.91 km/h            | —                      | —                    |
| delta-sign agreement   | —                    | 25/25 (delta MAE 95.9 ms) |                   |

All 501 bikes in-envelope at stock. Reference presets: K5 +0.018 s,
R1 −0.018 s (hand-curated Hayabusa preset −0.336 s — documented structural
outlier; the DB Hayabusa the optimizer uses is fine). Spot suite green:
Hayabusa/R15 V4/Duke 390 all within 0.5 s on the production DB path.

Optimizer re-proof (2-core sandbox): Hayabusa ₹450k full_race **15.4 s**
(148 surrogate / 34 sims), ₹446.8k spend, 8 parts, no duplicate exclusives;
Duke 390 ₹80k all **6.3 s** (87 surrogate / 7 sims), ₹80.0k spend, 7 parts.

(The trainer's 2 restarts take ~31 s each — in a 45 s-capped sandbox run
them in separate calls with the identical split, then export the better.)

## v2 (June 12, 2026) — catalog-wide envelope — SUPERSEDED by v2.1 (stale labels)

The v1 numpy model was trained on Sobol perturbations of the GSX-R 1000 K5
template only. **261 of 501 catalog bikes violated its FEATURE_BOUNDS at
STOCK** (aero_cd alone rejected 182 — the catalog carries faired-sport Cd
down to 0.30 while the v1 bounds started at 0.55), so `/api/optimize/build`
fell back to full RK4 sims for most of the catalog: 4–5 minutes per job on
Render's 0.5 CPU. The Hayabusa (bike_id=11, violations: peak_torque_nm +
aero_cd) was the original repro.

### What changed

* **Feature schema v2 — 26 features** (`surrogate_data.FEATURE_NAMES`):
  the 21 v1 features (14 base + 7 derived) survive as a FROZEN PREFIX, plus
  5 structural extras read straight off the BikeConfig: `n_gears`,
  `displacement_cc`, `launch_rpm`, `peak_torque_rpm`, `peak_power_rpm`.
  They disambiguate structurally different bikes (4-speed RX100 vs 6-speed
  R15; peaky 600 vs flat twin) — adding them cut holdout ET MAE ~20 %
  (entry-class clusters ~37 %). 21-input models keep working on `vec[:21]`.
* **`final_drive_ratio` feature now reads the EFFECTIVE ratio**
  (`drivetrain.final_ratio` property). v1 read the raw field, which sprocket
  teeth override — on the K5 template the sampled final drive never reached
  the physics, i.e. a dead training knob.
* **Embedded envelope**: the artifact carries `env_min`/`env_max` (train
  min/max over all 26 features, ±0.5 % pad). `api._check_envelope` and
  `build_optimizer._check_envelope` prefer it over the static
  FEATURE_BOUNDS table (which still guards v1-era models).
  **All 501 catalog bikes are in-envelope at stock.**
* **Boost/blind honesty in the optimizer** (`SurrogatePredictor`): boosted
  configs (`forced_induction.is_boosted`) and feature-blind-but-ET-relevant
  candidates (quickshifters, clutch kits, swingarm extensions — detected via
  a blind-signature compare against the baseline) are ALWAYS full-simmed;
  identical blind configs share one cached sim. The stock baseline is also
  full-simmed once and surrogate predictions are shifted into the true
  frame; selected parts get a full-sim verification + re-selection loop
  (≤3 rounds), so every part that spends budget carries its TRUE delta.

### Training data

Generated by `scripts/surrogate_v2_gen.py` over the production DB path
(`bike_configs` → `db_row_to_config`), engine defaults (fixed 1 ms RK4):

* 501 stock rows — one per current bike config;
* 8,048 local perturbations: 28 around 146 cluster-stratified base bikes +
  12 around every other bike. Knobs mirror the optimizer's reachable space:
  power/torque/dyno-curve scale ×0.92–1.62, mass −25…+10 kg, Cd ×0.85–1.15,
  frontal area ×0.93–1.07, tire mu ×0.96–1.12, rolling radius ×0.97–1.03,
  final drive ×0.87–1.18, altitude 0–2,500 m, reaction 50–550 ms;
* 25 cluster-stratified bikes held out entirely (stock + a "+20 % power /
  −8 kg" build) as the end-to-end eval set.

8,574/8,574 sims valid. Labels are bit-true `engine.run()` outputs.

### v2 quality

| Metric (ET)            | Holdout (1,278 rows) | 25 UNSEEN bikes, stock | UNSEEN, +20 %/−8 kg |
|------------------------|----------------------|------------------------|----------------------|
| MAE                    | **74.6 ms**          | 166.6 ms               | 132.4 ms             |
| RMSE                   | 178.2 ms             | —                      | —                    |
| R²                     | 0.9962               | —                      | —                    |
| trap MAE               | 1.30 km/h            | —                      | —                    |
| delta-sign agreement   | —                    | 25/25 (delta MAE 117 ms) |                    |

Reference presets: K5 +0.013 s, R1 −0.037 s (hand-curated Hayabusa preset
−0.279 s — structurally unlike its catalog twin; the DB Hayabusa the
optimizer actually uses predicts within 0.07 s). Inference ~0.1 ms.

Optimizer proof (this sandbox, 2 cores): Hayabusa ₹450k full_race
63.6 s → **16.9 s** (155 surrogate / 34 sims); Duke 390 ₹80k all
40.5 s → **7.0 s** (88 surrogate / 8 sims), top-4 parts identical to the
full-sim build, combined ET within 0.06 s.

### Regenerate

```bash
# 1. plan + generate (resumable — re-run `run` until ALL DONE)
python scripts/surrogate_v2_gen.py plan
python scripts/surrogate_v2_gen.py run --budget 300   # repeat / loop
python scripts/surrogate_v2_gen.py merge --out artifacts/surrogate/motoquant_surrogate_v2_8k5.npz

# 2. train (pure numpy — no sklearn/xgboost/torch needed)
python scripts/train_surrogate_numpy.py \
    --data artifacts/surrogate/motoquant_surrogate_v2_8k5.npz \
    --out  artifacts/surrogate/surrogate_numpy.npz \
    --hidden 160,96 --epochs 700 --restarts 2
```

Tests: `tests/test_surrogate_numpy_artifact.py` pins the artifact loading,
envelope coverage of Hayabusa/R15/Duke 390 stock, ≤0.5 s spot accuracy on
the production DB path, the v1 prefix contract, and the boosted-config
full-sim fallback.

### Known limitations (honest)

* Absolute ET on bikes with NO training rows (i.e. added to the catalog
  without retraining) runs ~165 ms MAE with occasional 0.5–1.0 s misses on
  structurally odd commuters — retrain after catalog expansions.
* Per-part deltas below ~30 ms are inside surrogate noise; the verify loop
  pins the SELECTED parts to true sims, but a borderline part can still be
  left out (measured cost on the Hayabusa proof: the full-sim build was
  0.46 s quicker COMBINED at equal spend, driven by gearing×power
  interactions that per-part scoring cannot see — in either path; the
  knapsack's own objective scored the surrogate build HIGHER).
* The 2-stroke cluster has only 21 bikes / ~370 rows; treat 2T predictions
  as ±0.15 s class.

## v1 (April 2026) — historical

The v1 XGBoost pickle (`motoquant_surrogate_v1_1k5.pkl`, 1.3 MB) was removed
in the June 12 2026 repo-hygiene pass: sklearn/xgboost are not in
`requirements-api.txt`, so it was unloadable on prod and never served.
Recoverable from git history (last present at commit dececb7). The numpy
artifacts below are the complete v1 record.

1.5k Sobol samples around the K5 template; holdout ET MAE 534.6 ms (XGB) /
~100 ms (numpy MLP on its own distribution). Served prod until June 12,
2026. Rollback: `cp surrogate_numpy_v1.npz.bak surrogate_numpy.npz`
(restores the K5-only envelope via the FEATURE_BOUNDS fallback — the
loader handles envelope-less artifacts transparently).

## Use from Python

```python
from motoquant.analysis.surrogate_numpy import NumpySurrogate
from motoquant.analysis.surrogate_data import config_to_feature_vector

surr = NumpySurrogate.load("artifacts/surrogate/surrogate_numpy.npz")
et_s, trap_mps = surr.predict_config(cfg)  # any BikeConfig
env_min, env_max = surr.envelope  # v2 artifacts only
```
