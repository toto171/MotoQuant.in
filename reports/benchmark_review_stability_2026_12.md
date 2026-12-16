# Benchmark review: rows near the cut (December 2026)

The automated benchmark review (`scripts/benchmark_review.py`) judges every
estimate, owner run and unverified citation against a fit of the measured
tests on catalog power-to-weight, and held any whose time, finish-line speed
or speed ratio sat more than 3.5 robust spreads from it. Two rating passes on
16 December 2026 corrected the power of bikes that have nothing to do with
those rows, moved the fit, and moved three of them across the cut. This note
lists the rows near the cut, says why they flip, and records the change that
stops it: a row the data cannot call either way now scores at the
probability that it passes.

## What flipped

Three states of the catalog: before the 600-1000 cc rating pass (PR 331),
after it (main), and with the Honda and Triumph ratings of part 2 applied.
`s` is the decisive check's score in spreads, in the direction that counts;
`sd` is the fit's own uncertainty of that score (below); `kept` is the share
of its source weight the row now keeps. Every holdable row within 0.5 of
the cut in any of the three states is listed.

| Row | Label | Check | s before / main / part 2 | sd | Hard cut | Kept |
|---|---|---|---|---|---|---|
| Honda CRF1100L Africa Twin 2020 | owner run | trap | 3.93 / 3.90 / 3.81 | 0.38 | held throughout | 0.13 / 0.15 / 0.20 |
| Bajaj Pulsar F250 2021 | derived | time | 3.77 / 3.81 / 3.76 | 0.38 | held throughout | 0.24 / 0.21 / 0.24 |
| Aprilia RS250 1995 | estimate | trap | 3.73 / 3.70 / 3.62 | 0.36 | held throughout | 0.26 / 0.29 / 0.37 |
| Suzuki RGV250 Gamma 1991 | derived | trap | 3.57 / 3.54 / 3.46 | 0.35 | held, held, **scored** | 0.43 / 0.46 / 0.55 |
| Triumph Tiger 900 GT Pro 2024 | derived | ratio | 3.52 / 3.53 / 3.45 | 0.34 | held, held, **scored** | 0.48 / 0.46 / 0.56 |
| Honda CRF1100L Africa Twin Adventure Sports 2020 | owner run | trap | 3.52 / 3.50 / 3.42 | 0.34 | held, **scored**, scored | 0.47 / 0.51 / 0.60 |
| Yamaha FZ25 2017 | derived | time | 3.08 / 3.12 / 3.08 | 0.34 | scored throughout | 0.89 / 0.87 / 0.89 |
| Honda CB300F 2022 | derived | trap | 3.11 / 3.07 / 2.99 | 0.35 | scored throughout | 0.87 / 0.89 / 0.94 |

Eight rows sit within 0.5 of the cut; three flipped under the hard cut, each
by moving less than 0.1 while the fit's uncertainty at that point is about
0.35. The Africa Twin Adventure Sports timeslip had crossed the cut three
times before this month as measured tests were added
(`web/app/docs/validation/page.js`, adventure note). Across all 159 checks
of holdable rows, one rating pass moved a score by a median of 0.02 to 0.03
spreads, 0.06 to 0.09 at the 90th percentile and 0.13 to 0.33 at most.

## Why

The reference is the measured rows only (source weight 0.7 and up). Every
row the review can hold weighs less (unverified 0.5, owner run 0.3, derived
and estimate 0.1), so the rows being judged never shape the fit: fitting on
measured tests only, one of the two options asked about, is already the
rule and cannot be the fix. The fit moves because its x axis is catalog
power over mass, and correcting a measured bike's catalog power moves that
bike along the axis. That is the fit becoming truer; the problem is only
that a hard cut turns a small, legitimate move of the fit into a full
change of weight for a row that sits at the cut.

## What was tried

- **A fixed band with half weight** (rows within 0.35 of the cut keep half
  their weight): the flips move to the band's edges. On these states the
  FZ25 sits at 3.08 against an edge of 3.15 and the base Africa Twin at 3.81
  against 3.85, so the next pass flips those instead, and the band's width
  is a choice, not something the data gives.
- **Hysteresis** (a held row stays held until it is well inside): the
  decision then depends on the order of past edits, not on the data.
- **Weight from the fit's own uncertainty (adopted).** The fit is an
  estimate, so a row's score is uncertain by an amount the fit states. A
  holdable row keeps `Phi((3.5 - s) / sd)` of its source weight, the
  probability under that uncertainty that its decisive check is inside the
  cut: one half at the cut, all of it three uncertainties inside, nothing
  three beyond. The cut stays 3.5 (Iglewicz and Hoaglin), and the width
  comes from the fit, computed the way the spread itself is. As `sd` goes to
  zero it is the old hard cut.

`sd` has two parts, both in spreads: the least-squares curve's prediction
error at the row's power-to-weight (`v' C v / sigma^2`, `C` the
coefficient covariance) and the error of the MAD spread itself
(`z^2 x 1.36 / n`, the MAD's large-sample variance for normal residuals).
It is computed, so the review stays deterministic. Against a bootstrap of
the reference rows (400 resamples) the computed value runs at 0.89 of the
bootstrap's for the checks beyond 2.5 spreads (0.73 to 1.06 from the 10th
to the 90th percentile), so it is if anything slightly narrow.

A row that keeps less than 0.01 is held as before; one that keeps 0.99 or
more scores in full; between the two it is listed under `weighted` in
`scripts/benchmark_holds.json` with its factor, and
`phys_weighted_sweep.bind`/`tests_for` scale the bound row's weight by it
(`sweep_lib.review_weights`). A row that repeats another bike's figures in
the same source is still held outright, and a measured row is never
weighted. The gate (`scripts/check_benchmark_review.py`) compares each
holdable row's share in the file with the review's and fails only when one
differs by more than 0.1, so a pass that nudges the fit does not ask for a
rewrite and one that moves a share materially does.

## Effect

Nothing in the catalog or the physics changes; baselines are bit-identical.
On main after the Supra GTR 150 split (PR 329, whose GridOto test joins the
reference: 176 rows), 14 rows are held (19 before) and 9 weighted: the
Africa Twin Adventure Sports timeslip at 0.52 (it was scored in full), the
RGV250 Gamma 0.47, the Tiger 900 GT Pro 0.48, the RS250 0.27, the Pulsar
F250 0.18 and the same timeslip on the base Africa Twin 0.15 (these five
were held), the FZ25 0.85, the CB300F 0.86 and the Pulsar N250 0.96 (scored
in full before). This does not re-hold the Africa Twin row: it keeps half
its weight, and five held rows come part of the way back. (The one added
measured test moved the Adventure Sports timeslip from 3.50 to 3.48 and the
RGV250 and Tiger from 3.54 and 3.53 to 3.52 and 3.51: under the hard cut,
every new test was another chance to flip them.)

Headline 0.2212 s over 285 runs to 0.2210 s over 290 (bias -0.0423 to
-0.0418 s); adventure 0.2767 s over 16 to 0.2717 s over 18, two-stroke
0.2861 s over 7 to 0.2886 s over 9, entry 200-300 cc 0.1724 s over 16 to
0.1715 s over 17. The metric version goes to 5, since a source's weight can
now be scaled by the review. Report
`reports/acc_final_2026_12_16_review_weights.json`.

The point is stability. On one fixed set of simulations (main's), the
headline that the review's decisions alone produce across the three states:

| | Before PR 331 | Main | Part 2 applied | Swing |
|---|---|---|---|---|
| Hard cut | 0.2204 (283) | 0.2213 (284) | 0.2214 (286) | 0.0010 |
| Weighted | 0.2210 (289) | 0.2210 (289) | 0.2212 (289) | 0.0002 |

The swing the review puts into the headline falls five-fold and the count
stops moving. Under the hard cut the Honda and Triumph ratings would have
flipped two more rows (RGV250, Tiger 900 GT Pro); under the weights the
largest move of any row's share across both passes is 0.13 (the Africa Twin
Adventure Sports timeslip, 0.47 to 0.60, 0.04 in weight units).

## Leads

- The Africa Twin timeslip is one forum row bound to two catalog bikes; a
  measured test of either is the real fix, and would leave the review
  nothing to decide.
- The three derived small-bike rows near the cut (FZ25, CB300F, Pulsar
  N250) are the weak-classes lane's to replace with measured tests.
