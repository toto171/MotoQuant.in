# Rev limits of small and mid singles and twins (December 2026)

**Question (coordinator, 15 Dec 2026).** Four measured limiters on 150 cc
singles (PR 269) sat 6-10 % below the catalog's derived redline. Is the
derivation rule itself biased high for four-stroke singles and twins under
700 cc? If so, fix the rule on the sourced set, check it on bikes held out
of that set, and make sure a sourced limit always wins.

**Answer.** Yes. The importer put an unsourced small engine's rev limit at
x1.30 its rated peak-power rpm (x1.32 from 500 cc). The engines with a
printed or measured limit sit at a median of x1.15 under 500 cc and x1.08
from 500 cc. Moving the two factors to those medians, and adding 12
sourced rows, takes the headline from 0.2277 s to 0.2244 s over the same
286 runs (bias -0.019 s to +0.006 s). Simulated top speeds of these bikes
drop from 9.7 km/h fast to 5.1 km/h fast. The three pinned reference times
do not move.

## 1. What the rule does

`importer._build_engine_from_spec` sets `redline = peak_power_rpm x
factor` unless `sourced_rev_limits.py` has an entry for the exact catalog
bike. The redline is where the synthetic torque curve ends, where the
simulated rider shifts at the latest, and where the soft limiter starts
(full cut at x1.04). Before this change the factor was 1.30 for four-stroke
singles and twins under 500 cc and 1.32 for those of 500-700 cc. The 1.32
dates from April 2026, when it was raised from 1.22 to close a slow bias
on mid twins that predates real gearing data.

## 2. The sourced figures

Ratio = the printed figure / the rated peak-power rpm that the same source
or its maker prints. Every figure was read twice, the second time blind by
a reader given only the url and the model; all 22 documents read the
same as the first time.

| Engine | Figure | Kind | Source | x peak | Use |
|---|---|---|---|---|---|
| Honda Sonic 150R / Supra GTR 150 | 10,300 | limiter | Otomotif dyno 2016 | 1.144 | rows (PR 269) |
| Honda CBR150R (2021) | 10,600 | limiter | Otomotif dyno 2021 | 1.178 | row (PR 269) |
| Yamaha YZF-R15 V2 | 10,000 | limiter | Autocar India 2012 | 1.176 | row (PR 269) |
| Yamaha Y15ZR | 10,000 | red zone | owner's manual 2015 | 1.176 | row |
| Kawasaki Ninja RR Mono 250 | 10,500 | limiter | Otomotif test 2014 | 1.082 | row |
| Bajaj (Kawasaki) Pulsar 200NS | 10,700 | limiter | Otomotif 2015 | 1.126 | row |
| KTM Duke 250 (2021) | 10,400 | limiter | Otomotif test 2021 | 1.156 | row |
| KTM Duke 390 (2017) | 10,400 | limiter | Otomotif dyno 2017 | 1.156 | row |
| BMW G 310 R / G 310 GS | 10,800 | max engine speed | rider's manuals | 1.137 | rows |
| Honda CBR250RR (2017) | 14,100 | limiter | Otomotif dyno 2016 | 1.128 | row |
| Yamaha YZF-R25 | 14,000 | red zone | owner's manual 2015 | 1.167 | row |
| Yamaha MT-07 | 10,000 | red zone | manuals 2014 and 2017 | 1.111 | row |
| Yamaha Tenere 700 | 9,400 | red zone | manuals 2022 and 2024 | 1.044 | row |
| Suzuki SV650 / SV650X | 10,000 | max engine speed | owner's manual | 1.176 | rows |
| Royal Enfield INT650 / Continental GT | 7,500 | redline | Rider Magazine 2018 | 1.034 | rows |
| Honda CB150R (2015 and 2021) | 10,800 | limiter | Otomotif dyno 2016, test 2021 | 1.200 | row (section 7) |
| Yamaha XSR155 | 10,500 | limiter | GridOto test 2020 | 1.050 | row (section 7) |
| Suzuki Gixxer SF 250 / Gixxer 250 | 9,800 | limiter | GridOto test 2022 | 1.054 | rows (section 7) |
| Yamaha R15 V3 (Indonesia/Malaysia) | 11,200 / 11,500 | limiter / high-rpm zone | Otomotif 2017, manual 2018 | 1.12 / 1.15 | held: catalog V3 is Indian |
| Yamaha MT-15 (Malaysia) | 11,500 | high-rpm zone | manual 2020 | 1.150 | held: catalog MT-15 V2 is Indian |
| Yamaha YZF-R3 | 12,500 / 12,000 | red zone | Thai manual 2017 / EU manual 2021 | 1.163 / 1.116 | held: the two manuals disagree |
| Yamaha MT-25 | 14,000 | red zone | the R25's manual | 1.167 | held: no MT-25 document |
| Kawasaki Z650 / Ninja 650 (2017) | 10,500 / 9,500 | limiter / redline | Otomotif 2017 / Rider Magazine 2017 | 1.31 / 1.19 | held: the two disagree by 1,000 rpm |
| TVS Apache RR 310 (2026 manual) | 10,800 | track-mode limit | owner's manual | - | held: newer bike, other rating |
| Honda CBR250R (2014 facelift) | 10,500 | limiter | Otomotif dyno 2014 | - | held: paraphrase only, 2014 bike |
| Royal Enfield Himalayan 411 | 6,500 | redline | Otomotif test 2020 | 1.000 | held: not above rated peak rpm (section 7) |
| KTM Duke 200 (2013) | 10,500 | tachometer redline | Otomotif comparison 2013 | 1.050 | held: 2013 bike, entry runs into the second generation (section 7) |

Two kinds of figure are mixed: a limiter read on a dyno or a road test,
and a red-zone or maximum-speed figure printed by the maker. Where one
engine has both they do not agree in one direction (R15 V3: limiter 11,200
below a red zone of 11,500; Kawasaki 650: tachometer redline 9,500 below a
limiter of 10,500), so the two kinds are pooled. Under 500 cc the
limiters alone give a median of x1.14, the maker figures x1.17.

**Class medians (one figure per entry, on the catalog's rated peak rpm,
as `tests/test_sourced_rev_limits.py` computes them):** under 500 cc,
12 entries, median **x1.15** (x1.08-x1.18, plus the Duke 390 at x1.30
because the catalog rates its peak at 8,000 rpm where KTM prints 9,000).
From 500 cc, 4 entries, median **x1.08** (x1.03-x1.18). The 500-700 cc
spread is wide, and the held Kawasaki figures (x1.19 and x1.31) would move
the median to x1.11 if either were used, so a sourced row matters more
there than the class factor does.

## 3. Held-out check

Bikes with a sourced row keep it whatever the factor, so the factor can be
judged only on the 77 scored bikes of these classes that have none. Their
error under each candidate rule (headline scoring, each test under its
stated conditions):

| Factor <500 / 500-700 | Unsourced wMAE | Unsourced bias | Top speed (35) MAE / bias |
|---|---|---|---|
| 1.30 / 1.32 (old) | 0.310 | -0.053 | 10.8 / +9.7 km/h |
| 1.20 / 1.20 | 0.303 | -0.022 | 10.3 / +7.8 |
| 1.18 / 1.08 | 0.298 | +0.013 | 10.0 / +6.1 |
| **1.15 / 1.08 (sourced medians)** | **0.301** | **+0.033** | **9.8 / +5.1** |
| 1.15 / 1.11 | 0.300 | +0.023 | 9.9 / +5.5 |
| 1.12 / 1.08 | 0.306 | +0.054 | 9.7 / +4.0 |
| 1.10 / 1.10 | 0.310 | +0.062 | 9.9 / +3.4 |

The quarter-mile error is flat between x1.15 and x1.18 and the sourced
median sits in that flat bottom; 37 of the 77 bikes get closer and 36
further away, the gain coming from the bikes that were quick (Himalayan
411, Hunter 350, Scram 411, 502C, Apache RTR 310, Grom). Of the 35 bikes
with a measured top speed, 19 get closer and 6 further away. Top speeds keep improving below it, so
they were not used to pick the factor: they also carry drag and the road
test's posture (`reports/commuter_bias_2026_12.md`). The factor was set
from the sourced figures alone; the held-out bikes only confirm it.

On the 14 newly sourced scored bikes, the rows alone (old rule for every
other bike) move the error from 0.273 s to 0.253 s and the bias from
-0.078 s to +0.007 s.

## 4. Full sweep (all 286 headline runs)

| | Before (PR 271, `acc_final_2026_12_15_cbr1000rr.json`) | After (`acc_final_2026_12_15_small_rev_limits.json`) |
|---|---|---|
| Headline wMAE | 0.2277 s | **0.2244 s** |
| Headline bias | -0.0188 s | +0.0064 s |
| Unweighted MAE | 0.2475 s | 0.2478 s |
| Commuter under 150 cc (8) | 0.243 (-0.222) | 0.226 (-0.172) |
| Entry 150-200 (11) | 0.370 (+0.106) | 0.375 (+0.166) |
| Entry 200-300 (16) | 0.220 (-0.009) | 0.230 (+0.071) |
| Mid twin 300-500 (12) | 0.293 (-0.126) | 0.266 (-0.072) |
| Single 300-500 (22) | 0.360 (-0.085) | 0.350 (+0.021) |
| Mid twin 500-700 (10) | 0.416 (-0.099) | 0.407 (-0.013) |
| Sport twin 600-1300 (50) | 0.182 (-0.022) | 0.175 (+0.006) |

Other classes do not change. The pinned reference times (K5 10.0941 s,
R1 10.1380 s, Hayabusa 10.1133 s) are bit-identical.

Two entry classes get worse, both through bikes that were already slow:
the Pulsar NS 200 (+1.23 to +1.51 s), RS 200 (+1.18 to +1.45 s), NS200 BS6
(+0.77 to +0.92 s), FZ25 (+1.20 to +1.35 s), R15M and CBR 250R. A lower
limit cannot fix a bike that is already slow; those errors come from
elsewhere (section 6).

## 5. Checks added

`tests/test_sourced_rev_limits.py`:

* every entry's figure reaches the shipped `motoquant.db` (stock config
  redline), so an entry added without `make reseed` fails CI;
* each importer factor stays within 0.03 of the median of its class's
  sourced figures, so adding entries that move the median forces a re-fit;
* the existing checks (exact binding, quoted figure, above rated peak, used
  by `spec_to_bike_config`, held rows not applied) cover the 12 new rows.

## 6. What is left

* **Indian 200 cc singles run slow** (Pulsar NS/RS 200, FZ25, MT-15 V2,
  R15M: +0.4 to +1.5 s), more so now. Their tests and power ratings are
  the next thing to read; a lower limit is not their problem.
* **Kawasaki 650 family:** Otomotif reads the Z650's limiter at 10,500
  (x1.31), Rider gives the same engine a 9,500 redline (x1.19); the class
  factor puts it at 8,640, and the Ninja 650 2020 now simulates 185 km/h
  against a 208 km/h test. A Kawasaki document for the 2017+ engine would
  settle five catalog bikes (Ninja 650, Z650, Z650RS, Vulcan S, Versys 650).
* **RC 390 and Speed 400** top speeds also fall below their tests (161 vs
  175, 153 vs 170 km/h): limits for those two are the next to find.
* **Duke 390 (2017):** the catalog rates peak power at 8,000 rpm; KTM's
  claim, as Otomotif prints it, is 9,000.
* **YZF-R3:** Thai 2017 and EU 2021 manuals print 12,500 and 12,000. A US
  2015 manual would settle the catalog's row.
* **Big fours:** Yamaha's MT-09 (2021) red zone is 10,600 at a 10,000 rated
  peak, XSR900 GP and Tracer 9 GT+ 10,500: the top-end lane takes these.

## 7. Second batch: limits printed in the scored tests themselves

The tests that score the small bikes were read again for a limiter. Three
print one for the bike they test, and the figures go in as rows (each read
twice, the second time blind; all read the same):

* **Honda CB150R StreetFire (2021):** Otomotif's 21 May 2021 comparison with
  the MT-15, the test the entry is scored on: limiter at 10,800 rpm. The
  row was held because only the 2015 bike's figure (also 10,800) was known.
* **Yamaha XSR155:** GridOto's 30 March 2020 test, the test the entry is
  scored on: limiter at 10,500 rpm (x1.05). Lower than the R15 V3's and the
  MT-15's figures on the same 155 cc engine (both held, section 2), so it
  is used for the XSR155 only.
* **Suzuki Gixxer SF 250 / Gixxer 250:** GridOto's 31 May 2022 test of the
  SF: limiter at 9,800 rpm (x1.054); the naked bike has the same engine
  and rating.

Held: Otomotif's 2020 Himalayan 411 test gives a 6,500 rpm redline, the
rated peak-power rpm itself, so it cannot be the limit; and its 2013 Duke
200 comparison reads the tachometer's red line at 10,500 rpm on a 2013 bike,
where the catalog entry runs 2017-2023 into the second generation. The
same 2013 comparison gives the Pulsar 200NS limiter as 11,000 rpm, without
saying how it was read; the 2015 article about the limiter itself (10,700)
stays, with the other figure in its note.

With 15 entries under 500 cc the median ratio moves from x1.150 to
x1.144, inside the check's 0.03 band, so the factor stays at x1.15 and no
other bike moves.

**A second CBR250RR test.** MotoStatz timed "the new 2017 CBR250RR" at
14.55 s @ 92 mph (148.1 km/h) over the quarter mile (27 August 2022; Dragy,
1 ft rollout). It is added as a second test of the 2017-2019 entry, which
Otomotif's 2016 Racelogic test (14.7 s, first motion) was the only test of.
The simulation lands within 0.003 s of MotoStatz and 0.16 s slow of
Otomotif, so the bike is now scored 0.08 s slow on the mean of the two.

**A speedometer top speed.** On its 9,800 rpm limiter the Gixxer 250
tops out at 140 km/h in the simulation, against the 151 km/h top-speed
row (IndianAutosBlog, relaying a YouTuber's video with no method). That
figure is the speedometer's: GridOto's Gixxer SF 250 test prints "Top
speed di spidometer: 151 km/jam" next to "Top speed di Racelogic: 137,6
km/jam" (GPS). The row is removed from `scripts/topspeed_sweep.py`, as the
G 310 R's speedometer "160" was before it; 82 top-speed rows are scored,
mean error 9.6 to 9.7 km/h (the removed row had matched to 0.1 km/h).

Full sweep (on main after PR 275, 286 runs):

| | Before | After |
|---|---|---|
| Headline wMAE | 0.2243 s | 0.2238 s |
| Commuter under 150 cc | 0.226 (-0.172) | 0.218 (-0.181) |
| Entry 150-200 | 0.375 (+0.166) | 0.390 (+0.184) |
| Entry 200-300 | 0.230 (+0.071) | 0.214 (+0.075) |

Per bike: CB150R +0.14 to +0.08 s, CBR250RR +0.16 to +0.08 s (two tests),
Gixxer SF 250 -0.48 to -0.37 s, Gixxer 250 (derived row) 0.00 to +0.12 s,
XSR155 -0.02 to +0.14 s. The XSR155 now runs slow with its speed at 402 m
7 km/h above GridOto's printed figure, the pattern of the other
Indonesian road tests.

Not found: the Indian R15 V3, R15 V4, MT-15 V2 and FZ owner's manuals,
which would settle the held 155 cc rows, are on a host the workspace cannot
reach; the MT-15's own Otomotif test, the R15M/CBR150R GridOto test, the
Meteor 350 and Rebel 500 tests print no limiter figure.
