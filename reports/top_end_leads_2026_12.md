# Top-end leads after the rev-limit fix (December 2026)

15 December 2026. Branch `claude/project-thread-ikgzgt`, on main after PR 218
(0.2179 s over 253 runs). Follows [rev_limits_2026_12.md](rev_limits_2026_12.md).

The top-end lane had four leads besides the rev limits: big inline-fours that
still trap low, drag-area outliers, Italian rated power and a boost model for
the Kawasaki H2 family. None of them has the per-bike evidence a data change
needs, so sections 1-7 change nothing in the catalog or the physics. Section
8 makes one catalog correction, the FTR 1200 S's tyres and drag area. This
note records what was checked, so the next pass starts from it.

## 1. Big inline-fours trapping low on measured power

With the test bike's own dyno power and scale weight, the Bandit 1250, B-King,
ZX-12R and ZX-14 still trap 2 to 7 km/h under the test. Three checks:

- **Top speed.** With Sport Rider's measured power and weight, the simulated
  top speeds of the CBR1100XX (175.7 vs 178.5 mph), ZX-12R (185.8 vs 185.6)
  and ZZR1400 (185.0 vs 184.5) match the magazine's. The drag areas and the
  power at peak are right for these bikes.
- **Curve shape above peak.** Over the 72 measured-power runs the trap error
  does not follow the share of the run spent above peak-power rpm
  (r^2 = 0.06), the redline-to-peak ratio (0.05) or the mean power fraction
  (0.0005).
- **Dependence on power, by source.** Trap error against measured wheel
  power, within each source's conditions profile:

| Conditions profile | Runs | Trap error | Slope per 100 whp | ET error | Slope per 100 whp |
|---|---|---|---|---|---|
| Sport Rider, 2,000 ft (to 2010) | 46 | -0.88 % | -2.71 % | +0.085 s | +0.185 s |
| Sport Rider, Fontana/Buttonwillow (2011+) | 20 | +0.67 % | -0.29 % | -0.081 s | -0.107 s |
| Cycle World print rows | 19 | +0.18 % | -1.45 % | -0.013 s | -0.196 s |

Only Sport Rider's 2,000 ft era shows the sim slower for more powerful bikes;
Cycle World's rows show the opposite and Sport Rider's later era shows
nothing. A physics gap would show in every source. This is the era offset
already recorded in [noise_floor_2026_12.md](noise_floor_2026_12.md), which
no parameter should absorb.

Raising the derived rev limit of the 111 four-cylinder or 900 cc+ sport bikes
without a sourced one by 4.5 % moves the headline 0.2179 -> 0.2178 s and by 9 % to
0.2185 s, so rev limits are not a lever for the sport classes either.

## 2. Drag-area outliers against Sport Rider's top speeds

Sport Rider printed a top speed for 24 benchmarked bikes that also carry its
dyno power and scale weight. The sim's top speed with those conditions:

| Bike | CdA (m^2) | Sport Rider (mph) | Sim (mph) | Sim - test | Sim rpm / redline | Sim speed at redline in top (mph) |
|---|---|---|---|---|---|---|
| Suzuki GSX-R 600 2006 | 0.286 | 158.8 | 163.7 | +4.9 | 0.95 | 177 |
| Suzuki GSX-R 750 2008 | 0.308 | 170.3 | 162.6 | -7.7 | 0.96 | 174 |
| Suzuki GSX-R 1000 2001 | 0.315 | 179.0 | 177.3 | -1.7 | 0.93 | 198 |
| Suzuki GSX-R 1000 2007 | 0.315 | 184.3 | 180.1 | -4.2 | 1.00 | 186 |
| Suzuki GSX-R 1000 2009 | 0.315 | 184.3 | 181.8 | -2.5 | 0.94 | 201 |
| Suzuki TL1000R 1998 | 0.322 | 163.8 | 151.9 | -11.9 | 0.97 | 160 |
| Yamaha YZF-R1 2002 | 0.299 | 169.0 | 167.0 | -2.0 | 0.97 | 177 |
| Yamaha YZF-R1 2004 | 0.299 | 184.0 | 179.9 | -4.1 | 1.00 | 185 |
| Yamaha YZF-R1 2007 | 0.317 | 179.9 | 181.8 | +1.9 | 0.84 | 226 |
| Yamaha YZF-R1 2009 | 0.290 | 182.1 | 184.8 | +2.7 | 0.99 | 195 |
| Yamaha YZF-R6 2006 | 0.272 | 162.8 | 162.8 | -0.0 | 0.92 | 182 |
| Honda CBR 1000RR Fireblade 2004 | 0.313 | 175.0 | 174.7 | -0.3 | 0.96 | 189 |
| Honda CBR1000RR 2008 | 0.313 | 178.3 | 183.8 | +5.5 | 0.99 | 193 |
| Honda CBR 600RR 2007 | 0.272 | 159.8 | 169.6 | +9.8 | 1.00 | 176 |
| Kawasaki Ninja ZX-6R 2003 | 0.286 | 158.5 | 164.7 | +6.2 | 0.86 | 196 |
| Kawasaki Ninja ZX-9R 2000 | 0.322 | 173.5 | 168.1 | -5.4 | 0.95 | 183 |
| Kawasaki Ninja ZX-10R 2004 | 0.317 | 186.0 | 179.3 | -6.7 | 0.96 | 194 |
| Kawasaki Ninja ZX-10R 2008 | 0.317 | 181.1 | 176.7 | -4.4 | 0.96 | 191 |
| KTM 1190 RC8 R 2009 | 0.326 | 174.6 | 175.5 | +0.9 | 0.95 | 192 |
| Kawasaki Ninja ZX-7R 2000 | 0.294 | 158.1 | 148.7 | -9.4 | 0.98 | 154 |
| Buell 1125R 2008 | 0.304 | 162.0 | 165.7 | +3.7 | 0.96 | 177 |
| Honda CBR900RR 1998 | 0.287 | 161.4 | 170.0 | +8.6 | 0.86 | 239 |
| Triumph Daytona 955i 2002 | 0.305 | 158.6 | 168.6 | +10.0 | 0.81 | 251 |
| Suzuki GSX-R 600 (2008-2010) 2008 | 0.228 | 157.5 | 173.0 | +15.5 | 1.00 | 177 |

What the table can and cannot say:

- **The 600s are not drag evidence.** Sport Rider marks its 2006 GSX-R600 and
  Daytona 675 top speeds "(gearing limited)", and its 600s top out at
  148-167 mph in every year from 1997 to 2010 whatever their power. The
  GSX-R600 2008-10's low CdA (0.228) cannot be judged from its 157.5 mph, and
  its quarter mile matches its test (ET -0.01 s, trap +0.2 km/h). It is left
  as it is.
- **The litre bikes' drag is consistent.** Where the top speed falls well
  below the rev limit, the drag area that would reproduce it is within a few
  per cent of the catalog's 0.29-0.33 m^2 (GSX-R1000 2001, R1 2007,
  CBR1000RR 2004, RC8 R).
- **Three bikes need more drag to match, by one figure each:** CBR900RR 1998,
  Daytona 955i 2002 and 1125R 2008 (about +15-20 % CdA). Their traps lean the
  same way. One top speed per bike, measured by a method the magazine never
  describes, is not enough to change a catalog value.
- **Three bikes cannot reach their measured top speed at all:** the ZX-7R,
  TL1000R and GSX-R750 2008 would need 13,590, 10,950 and 14,630 rpm in top
  gear against derived rev limits of 12,980, 10,450 and 14,520. All three run
  on unsourced gearing, which is the likelier fault.

Other drag suspects keep their values for the same reason (no measured top
speed or no measured power): KTM 990 RC R (0.390, a naked value on a
supersport, but its sim is already 0.29 s quick, so a supersport value would
widen the miss), RSV4 1100 Factory FW1A (0.231, against 0.29 on its 2021
sibling), Tracer 9 GT (0.312, below the naked MT-09 it shares an engine
with; its one MotoStatz run traps 11 km/h under the sim) and VMAX 1700
(Cd lowered from 0.85 to 0.55 in April 2026 on an unsourced "press kit and
MCN tunnel" note; its Cycle World test traps 4 km/h under the sim with
measured power and weight).

## 3. Rated power of modern superbikes

Bikes rated at 170 hp or more, trap error by whether the run uses the test
bike's measured power:

| Run uses | Model years | Runs | Trap error | ET error |
|---|---|---|---|---|
| Measured power | to 2010 | 21 | -1.67 % | +0.110 s |
| Measured power | 2011 on | 9 | -0.15 % | -0.132 s |
| Rated power | to 2010 | 9 | -1.34 % | +0.155 s |
| Rated power | 2011 on | 19 | +0.68 % | -0.038 s |

The newer bikes trap about 2 % higher than the older ones on rated power,
which fits newer claims being optimistic (Sport Rider measured Aprilia at
0.80 of rated, the US ZX-10R 2011-12 at 0.77 and the R1 2009-16 near 0.81,
against a median of 0.865). The rows that trap more than 3 % high on rated
power are the CBR1000RR-R SP 2020 and 2024, 1199 Panigale, Panigale V4,
Panigale V4R, H2R and M 1000 RR.

A catalog-wide switch to measured power was tried earlier and made the
headline worse (0.2108 -> 0.2133 s), so the fix has to be per bike: a
measured wheel power printed by the same test as the row. Most of these rows
cannot carry one. Panigale V4, Panigale V4R and CBR1000RR-R are among eleven
rows labelled "Cycle World YYYY" that the Cycle World pass did not find in
print (`scripts/cycle_world_tests.json`, `not_found`). They have been in the
benchmark list since the repository's first commit (November 2026), next to
the bare-year Sport Rider rows that later proved to be rounded
approximations. Two of them carry the same
figure, 9.95 s at 240 km/h, for two different bikes (Z H2 2020 and
CBR1000RR-R 2020), and most give the trap speed as a whole number in km/h,
where a Cycle World panel prints mph to two decimals. Cycle World's web
first-ride pages do not load from the container, so these rows were neither
confirmed nor replaced. They are the first thing to settle before any
per-bike power change in the 195 hp+ class.

## 4. A boost model for the H2 family

| Bike | Test | ET (test / sim) | Trap km/h (test / sim) |
|---|---|---|---|
| Ninja H2 2015 | MCN 2015 | 9.62 / 10.00 | 247 / 236.6 |
| Ninja H2R 2015 | MotoStatz, Dragy | 9.64 / 9.55 | 264 / 273.6 |
| Z H2 2020 | "Cycle World 2020" (not in print) | 9.95 / 10.21 | 240 / 227.5 |
| Ninja H2 SX 2018 | Cycle World 2018 | 10.04 / 9.98 | 232 / 232.1 |
| Ninja H2 SX SE+ 2024 | same row | 10.04 / 10.25 | 232 / 229.6 |

The errors point both ways: the H2 traps 10 km/h low and the H2R 10 km/h
high, and the H2 SX matches. A boost model would change the shape of the
curve the same way for all of them, so these rows cannot justify one. The
H2's catalog power is the 210 PS ram-air figure while the Z H2 and H2 SX use
200 PS; a measured wheel power for each test is the useful next datum.

## 5. Cruiser rows

The cruiser 700-1300 class's largest miss is the Scout Bobber 2025: a
TopSpeed.com aggregator figure of 12.70 s with no trap, against 11.61 s
simulated. The older, weaker 2015 Scout (100 hp, 256 kg) has a measured
11.93 s that the sim matches within 0.02 s. No measured test of the 1250 cc
Scout was found (Cycle World published only a dyno test of the 101 Scout).
The benchmark reviewer scores the row at z = +3.0 against a 3.5 cut, and
aggregator rows are not a holdable label, so it stays. A measured test of any
1250 cc Scout would replace it.

## 6. The big-four trap deficit is Sport Rider's 2,000 ft venue (15 December, round 3)

Measured on PR 223's tree. That tree adds 42 repeat Sport Rider tests, so
this check has 124 Sport Rider tests that carry the test bike's own dyno
power and scale weight. Every test is simulated under its venue's conditions
and scored on the trap convention its label gives.

**By power band and venue.** Below 120 hp at the wheel the simulation is
centred at both venues. Above 140 hp it traps low only at the Honda Proving
Center (HPCC), the 2,000 ft site Sport Rider used to 2010:

| Wheel power | HPCC (to 2010) | Fontana / Buttonwillow (2011+) |
|---|---|---|
| under 120 hp | 32 tests, trap +0.00 %, ET +0.046 s | 20 tests, trap +0.04 %, ET +0.030 s |
| 120-140 hp | 16 tests, trap -0.26 %, ET +0.091 s | 8 tests, trap +1.50 %, ET -0.095 s |
| over 140 hp | 36 tests, trap -2.21 %, ET +0.178 s | 12 tests, trap -0.65 %, ET -0.059 s |

The slopes per 100 hp at the wheel:

- HPCC: trap -4.03 %, ET +0.244 s.
- Fontana: trap -0.80 %, ET -0.066 s.
- Cycle World's 16 measured-power rows: trap +0.61 %, ET -0.179 s.

A missing high-speed force would show at every venue.

**The same bike at both venues.** Eight catalog bikes were tested by Sport
Rider at both venues, on the same dyno, at nearly the same measured power and
weight. The litre fours trap 2.3 to 4.3 % higher, relative to the simulation,
at HPCC than at Fontana:

- Hayabusa 2008: -2.3 %.
- YZF-R1 2009: -4.3 %.
- CBR1000RR 2008: -3.6 %.

The 600s and twins show no venue difference: CBR600RR -0.2 %, ZX-6R +1.2 %,
YZF-R6 -0.8 %, 848 +0.9 %, FZ1 +0.2 %.

Take the printed HPCC traps back off the NHRA speed factor (/1.0241):

- At 2,000 ft the litre fours trapped faster than the same bikes did near sea
  level in 2011+. R1: 140.3 to 143.8 mph at HPCC, 136.6 at Fontana. CBR1000RR:
  143.4 to 146.8 against 140.1. Hayabusa: 142.3 and 144.8 against 141.7.
- The 600s trapped 1 to 3 % slower at altitude, as the thinner air predicts.
  ZX-6R: 127.4 and 128.8 against 131.3.

A naturally aspirated bike cannot trap faster at 2,000 ft on the same power.
The extra speed of the HPCC litre passes comes from how or where they were
run. That cannot be checked:

- HPCC is a proving ground, not a drag strip.
- Neither Sport Rider's "Ask the Geek" column on its venues nor its archive
  page says how runs were timed or how speed was measured. Both were read
  again today.

**What this rules out.**

- *Drag area.* Sport Rider's measured top speeds of the CBR1100XX, ZX-12R and
  ZZR1400 match the simulation at the test bike's power (section 1).
- *Curve shape above peak.* No correlation over 72 runs (section 1).
- *Drivetrain loss.* A fixed percentage would show below 120 hp too.
- *Ram air.* Every catalog bike already carries the same small ram-air gain
  (+0.8 % power at 245 km/h). More of it would also lift the Fontana litre
  bikes, which already match.
- *Trap convention.* Sport Rider rows are scored on the 66 ft average. If
  HPCC used line speed, the sim would read about 0.9 % low for every bike,
  600s included, which the under-120 hp rows do not show.

**Cycle World's two hypersport tests.** The ZX-14R (3/12, 191.7 hp, 264 kg)
traps 7.3 km/h low. The H2 SX SE (web, 12/18, 166 hp, 269 kg) traps 7.5 km/h
low. Sport Rider's ZX-14R test at Fontana (6/12) traps only 3.2 km/h low,
and Motorcyclist's ZX-14 1.8 km/h high. Cycle World's venue and timing for
2012 and 2018 are not stated. Two rows with no stated conditions are not
enough for a physics change.

**Verdict.** The lane has run dry on evidence for a physics or catalog change
to the big fours' top end. Nothing is tuned. The 2,000 ft era offset stays,
as recorded in [noise_floor_2026_12.md](noise_floor_2026_12.md). The only
lever would be a statement from Sport Rider of how its HPCC runs were timed
and how long the course was.

## 7. Residuals with power and mass pinned (15 December, round 4)

Measured on PR 224's tree (0.2203 s over 255 runs). The sibling lane's PRs
215, 218, 221 and 223 added about 90 measured rows, so this is the first pass
with enough tests that carry the test bike's own dyno power and scale weight
to separate launch, shifting, drag and timing. The data: every test of weight
0.7 or more that a scored bike is averaged over, 269 tests in all, each
re-simulated under its stated conditions (bit-identical to the sweep). 138 of
them pin power and mass: 83 Sport Rider at the 2,000 ft site (to 2010), 36
Sport Rider at Fontana/Buttonwillow (2011+) and 19 Cycle World print rows.
Nothing was changed; this section records why.

**What is left at pinned power and mass.** ET error still follows trap error,
-0.077 s per 1 % of trap (t = -10.6), the top-end part. By source, at the
shipped launch constant:

| Source | Tests | ET error | Trap error |
|---|---|---|---|
| Sport Rider 2,000 ft, measured power | 83 | +0.112 s | -0.99 % |
| Sport Rider 2011+, measured power | 36 | -0.019 s | -0.02 % |
| Cycle World print, measured power | 19 | -0.031 s | -0.45 % |
| MotoStatz (Dragy) | 42 | +0.027 s | -0.25 % |
| Motorcyclist | 17 | +0.025 s | +0.27 % |
| inSella (logger, first motion, 400 m) | 16 | -0.003 s | none printed |

Only Sport Rider's 2,000 ft era sits off centre.

**Launch constant (0.80).** One step of +0.10 makes the sim 0.25 s quicker at
Sport Rider's 2,000 ft site and 0.05 s quicker on the inSella bikes. The
effect grows with power to weight: 0.03 s below 0.4 hp/kg, 0.32 s above 0.7.
The value that fits best:

- All 269 tests, with no source offsets: 0.83.
- The same tests without the 2,000 ft rows: 0.80.
- Within each source, with its offset removed:
  - Sport Rider 2,000 ft: 0.90.
  - Sport Rider 2011+: 0.75.
  - Cycle World: 0.70.
  - MotoStatz: 0.76.
  - Motorcyclist: 0.70.
  - All sources together: 0.78.

The held-out test fits the constant on two thirds of the bikes and scores
the other third, over 300 random splits:

| Fit | Constant chosen | Held-out ET gain | Splits that gain | Held-out trap gain |
|---|---|---|---|---|
| All tests, no offsets | 0.83 | +0.006 s | 85 % | +0.03 km/h |
| Without the 2,000 ft rows, no offsets | 0.80 | -0.003 s | 0 % | -0.00 km/h |
| All tests, source offsets | 0.78 | -0.002 s | 41 % | -0.03 km/h |
| Measured power and mass only, source offsets | 0.87 | -0.005 s | 20 % | +0.07 km/h |

The one split fixed in advance (seed 20261215) agrees. With no offsets the
constant goes to 0.82 and the held-out ET improves (0.2069 -> 0.1971 s).
With source offsets it goes to 0.74 and the held-out ET gets worse
(0.1977 -> 0.2060 s), as does the trap (3.85 -> 4.01 km/h).

The only gain comes from absorbing the 2,000 ft offset. Without those rows,
0.80 is already the best value. The 0.87-0.90 that the 2000s strip rows
seemed to call for is that venue, not the launch.

**Shift time.** Each 10 % of shift time is worth only 0.010-0.015 s. The two
fits run to opposite ends of the 0.7-1.3x grid: 0.70x with no offsets and
1.30x with them. Their held-out gains are +0.003 and +0.0015 s. Shift time
is not identified, so it stays.

**Drivetrain, wheelbase, tyre.** Each was tested alone, on the pinned tests,
with the trap term and source offsets:

| Term | Effect | t | Note |
|---|---|---|---|
| Shaft drive | -0.24 s | -2.0 | three bikes |
| Belt | -0.11 s | -0.9 | |
| Wheelbase | -1.13 s per m | -2.4 | +0.06 s (t +0.2) on the 100 tests without measured power |
| Rear tyre width | -0.28 s per 100 mm | -1.7 | |
| Triple | +0.12 s | +3.8 | the Daytona 675 alone |
| Gear count | | -1.9 | |
| Shift time | | -0.8 | |

Thirteen terms were tried, so one or two near |t| = 2 is chance. A
measured-power test is also no slower for a bike whose dyno peak sits above
or below the catalog's peak rpm: 119 Sport Rider tests, ET t = -0.35, trap
t = +0.86. The pattern under the 190-section and long-wheelbase splits is
litre bikes slightly quick against 600s slightly slow. That is the hp/kg
term the brief rules out, and the launch constant does not fix it out of
sample.

**Daytona 675 (2013), +0.47 s.** Its Sport Rider 7/13 run (10.32 s @
136.0 mph, 115.4 hp at the wheel, 418 lb) beats Sport Rider's own 675R test a
month later (8/13: 10.54 s @ 132.1 mph, 113.0 hp, 420 lb) by 0.22 s and
3.9 mph. The 675R has the same engine and nearly the same power and weight.

- Under the 675R test's conditions, the sim is +0.29 s with the trap 1.8 %
  low.
- Its gearing is the owner's handbook's.
- Its CdA (0.292 m^2) sits with the other 600 supersports (0.27-0.29).
- Its curve is synthetic. It peaks at 12,600 rpm and falls 37 % by the
  derived 14,249 rpm limit. Sport Rider's dyno found the peak at 13,200.

The peak-rpm check above says a dyno's peak rpm does not predict the error
in general, so the curve stays until a published dyno curve for this bike is
found. The older 675 triple (Street Triple 2007-12) scores +0.015 s.

**195 hp+ class, -0.083 s.** Split by test session:

| Session | Tests | ET error |
|---|---|---|
| Cycle World 2017-22 print | 5 | -0.445 s |
| Sport Rider 2015-16 | 4 | -0.226 s |
| Unverified Cycle World rows | 6 | -0.100 s |
| Everything else | 16 | +0.120 s |

"Everything else" is slow mostly on the hyperbikes: the H2 with no boost
model, the ZX-14R and the Hayabusa.

The same sessions read slow for small bikes too:

- Sport Rider 2015-16: YZF-R3 -0.35 s, GSX-S750 -0.28 s.
- Cycle World 2020-22: Nightster -0.44 s, Katana -0.31 s.

At matched trap, Sport Rider's 2011-14 tests sit at +0.058 s (26 tests),
and its 2015-16 tests at -0.225 s (10). Cycle World's measured-power rows
sit at +0.068 s before 2015 (7) and at -0.144 s from 2015 (12).

So the class's lean is two test sessions, the Cycle World 2019-22 and Sport
Rider 2011+ offsets that the brief rules out tuning for. It is not
superbike physics. Rider aids do not explain it, since the R3 and Nightster
have none.

**Drag area from Sport Rider's top speeds.** Sport Rider printed top speeds
only up to 2010, so all of them are 2,000 ft era. 47 tests of 37 bikes carry
one, each simulated at the test bike's power, weight and venue:

| What limits the top speed | Tests |
|---|---|
| Sim drag-limited in top gear, below 285 km/h | 22 |
| 285 km/h or more (the 299 km/h limiter zone) | 17 |
| Above the sim's top-gear limit (gearing) | 3 |
| Sim's terminal below top gear | 3 |
| Printed as limited | 2 |

Ten tests of eight bikes disagree by more than 10 km/h: CBR600RR (two),
YZF-R6 5SL, YZF-R6 13S (two), GSX-R600 2008-10, CBR900RR 1998, CBR954RR,
Daytona 955i and Street Triple 675. In all ten the sim is the faster one.

The drag area each test's top speed implies can be set against the one its
own trap implies. Over 25 drag-limited tests the top speed asks for 17.5 %
more than the catalog (median) and the trap asks for 7 % less. The two
correlate at only 0.46. Sport Rider's top speeds therefore run low against
its own traps, as its "gearing limited" notes suggest.

Giving each of the eight bikes the drag area its top speed asks for (x1.18
to x1.51) makes their quarter miles worse: ET on 24 of 29 tests, trap on 22
of 29.

Only the Daytona 955i comes close, with both of its tests, Sport Rider's and
Motorcyclist's, trapping 4.6-4.9 km/h high. Its top speed asks for x1.13
after the Sport Rider offset. That would halve both trap errors, but it
would leave ET where it is (0.028 -> 0.021 s weighted), on an offset fitted
from the same rows. That is not held-out support, so it stays.

**Verdict.** None of the three questions yields a change with held-out
support:

- The launch constant, 0.80, is right on every source except Sport Rider's
  2,000 ft era.
- Shift time is not identified.
- Drivetrain, wheelbase and tyre carry no signal beyond chance.
- The Daytona 675 and the 195 hp+ lean are test sessions.
- Sport Rider's top speeds do not pin drag area.

Nothing is tuned. A lever needs data the lane does not have: a published
dyno curve for the 2013 Daytona 675, a second top speed for the Daytona
955i, or Sport Rider's account of its 2,000 ft runs.

## 8. inSella's 400-1000 m segment, and the FTR 1200 S (15 December, round 5)

The inSella lane (PR 228) passed on a lead: on upright bikes and cruisers the
sim is 0.81 s quick over inSella's 400-1000 m segment (20 of 21 bikes), and
its speed at 1000 m is above inSella's measured top speed on 19 of 21. Read
literally, upright bikes carry too little drag in the catalog. This round
checks that reading. It ends in one catalog correction, the FTR 1200 S, and
no category-wide change.

**Method.** The 39 inSella tests that PR 228 binds as benchmarks, second
tests or calibration rows, re-simulated at inSella's own Dynojet wheel power,
from rest with no rollout, over 1000 m (`engine.run_distance(1000,
rollout_m=0)`, `split_at`). For each test, the drag-area multiplier that
reproduces the 400-1000 m segment time was solved by bisection.

**inSella is consistent with itself.** With the segment-matched drag, the
sim's top speed lands on inSella's measured top speed: median error
-0.2 km/h, mean absolute 4.3 km/h, 36 of 39 within 10 km/h. One drag factor
explains both the segment and the top speed. The factor is large, median
x1.28 of the catalog drag area (interquartile 1.13-1.45): adventure x1.17
(14 tests), naked x1.20 (12), cruiser x1.32 (8), sport x1.44 (3).

**The same bikes elsewhere do not ask for it.** Seven inSella bikes also have
a quarter-mile test with a trap speed in another source. The drag that
matches that trap, against the drag that matches inSella's segment (both
relative to today's catalog drag area, FTR already corrected):

| Bike | Other test | Trap error now | Drag for the trap | Drag for inSella | Ratio |
|---|---|---|---|---|---|
| MT-07 2018 | MCN, instrumented | +2.0 km/h | x1.08 | x1.19 | 1.10 |
| FTR 1200 S 2019 | MotoStatz, Dragy | 0.0 | x1.00 | x1.40 | 1.40 |
| Vulcan S 2015 | MotoStatz, GPS | -9.3 | x0.58 | x1.29 | 2.25 |
| Rocket 3 R 2020 | Cycle World 2020, tuned 17-pass best | +4.1 | x1.24 | x1.36 | 1.10 |
| CB500F 2019 | MotoStatz, GPS | -5.2 | x0.72 | x1.10 | 1.53 |
| Z900RS 2018 | MotoStatz 2022, Dragy | +2.5 | x1.12 | x1.55 | 1.38 |
| Nightster 2022 | Cycle World 3/22 | +2.7 | x1.11 | x1.39 | 1.25 |

inSella asks for 1.38 times the drag the other sources ask for (median; every
pair above 1.0). Across all other sources, naked-bike quarter-mile traps at
pinned power and mass are centred: +0.15 % on average over 52 tests. Raising
naked drag by inSella's x1.20 moves those traps to -2.1 % and makes ET worse
on 31 of the 52 (mean absolute 0.180 -> 0.209 s). Cruisers at x1.32: traps
-0.7 % -> -4.6 %, ET 0.35 -> 0.41 s over 7 tests. Adventure at x1.17:
+1.1 % -> -1.0 %, ET 0.216 -> 0.226 s over 4.

So the segment is an inSella offset, not a property of upright bikes. Why
inSella reads more drag is not settled. Its pages do not name rider, posture,
venue or wind, and a top speed run sitting up on a bike with no screen would
explain it, since the catalog drag areas are fitted to tucked quarter-mile
traps. Sport Rider's 2000s top speeds also asked for more drag than the same
tests' traps (x1.18, section 7). The headline scores quarter-mile times,
where held-out rows get worse when drag rises, so the catalog keeps
trap-fitted drag. inSella's 0-400 m split stays scored (it is centred,
PR 228); the 400-1000 m segment and the top speeds are not.

**FTR 1200 S: the one bike where both sources agree.** Before this round its
MotoStatz Dragy test trapped 8.0 km/h fast (+4.1 %, ET -0.21 s), and inSella
read the segment 1.18 s and the top speed 27 km/h quicker than the bike. The
sim's wheel power (110.3 hp) matches inSella's Dynojet figure (108.7 hp), so
power is not the cause. The catalog's tyres were: it carried 120/70ZR17 and
150/60R17, while the 2019 FTR 1200 S, the bike both tests ran, wears Dunlop
DT3-R 120/70R19 and 150/80R18 (Motorcycle.com's spec database for the 2019
FTR 1200 S; motorcyclespecs.co.za prints the same sizes, read separately).
The 17-inch rear made the overall gearing 12 % too short, so top gear ran
into the 10,065 rpm limiter at 223 km/h and hid the low drag.

With the tyres corrected the bike gets quicker still, which shows the drag
area was wrong as well. It was fitted to the MotoStatz trap: 0.385 -> 0.532
m2 (cd 0.74 -> 1.023 at the same 0.52 m2 frontal area, which is not
measured; cd carries the fitted value). inSella is held out of the fit:

| FTR 1200 S | MotoStatz ET | MotoStatz trap | inSella 0-400 m | inSella 400-1000 m | inSella top speed |
|---|---|---|---|---|---|
| Catalog before | -0.214 s | +8.0 km/h | -0.26 s | -1.18 s | +27.1 km/h |
| Tyres only | -0.306 | +8.6 | -0.35 | -1.44 | +43.0 |
| Tyres and drag area | -0.125 | 0.0 | -0.17 | -0.83 | +27.0 |

Both of inSella's measures that the fit did not see improve, and its top
speed returns to where it was, now on drag rather than on the rev limiter.
What is left of inSella's segment error (-0.83 s) is about its usual
offset. Pinned by `tests/test_ftr1200_drag_area.py`. Reference times
bit-identical. On main with PR 227 the headline moves 0.2203 -> 0.2199 s
over the same 255 runs (cruiser 700-1300 0.3261 -> 0.3132 s). Recorded on
main with PR 228: 0.2297 -> 0.2293 s over the same 267, cruiser 700-1300
0.3016 -> 0.2903 s, no other class moving
(`reports/acc_final_2026_12_15_ftr1200.json`).

**Not changed, and why.**

- Z900RS: MotoStatz trap +1.3 %, inside strip noise; its inSella ratio
  (1.38) is the source's usual offset.
- MT-07: more drag makes the MCN ET worse (sim already +0.03 s).
- Rocket 3 R: Cycle World's row is a tuned 17-pass best and the sim is
  already 0.15 s slow on it.
- Nightster: inSella's 0-400 m is already 0.55 s slow and the Cycle World
  row is a 2022 session (section 7).
- CB500F and Vulcan S: the other source's trap is slow, inSella's segment
  quick. The sources disagree, so neither is evidence.

**Single-source leads.** The bikes inSella asks the most drag for, well
beyond its usual x1.28: the Indian Challenger 2021 (x2.02 of 0.462 m2), the
Yamaha SR400 2016 (x1.90 of 0.320 m2) and the BMW R 1250 RT 2022 (x1.82 of
0.310 m2, low for a full-faired tourer). None has a second top-end test in
the corpus, so they are held until one agrees.

## Leads, in order

1. ~~Settle the eleven "Cycle World YYYY" rows that are not in print~~: done in
   PR 224 ([unverified_citations_2026_12.md](unverified_citations_2026_12.md)).
2. How Sport Rider timed its HPCC runs, and how long its trap was (section 6).
3. Cycle World's venue and timing for its 2012 ZX-14R and 2018 H2 SX tests.
4. Measured wheel power for the modern superbike rows that trap high on rated
   power, from the test that timed each row.
5. A measured quarter mile for the 1250 cc Scout.
6. Real gearing for the ZX-7R, TL1000R and GSX-R750 2008, whose measured top
   speeds are out of the sim's reach.
7. A second measured top speed, or a drag figure, for the CBR900RR, Daytona
   955i, 1125R, Tracer 9 GT and VMAX 1700 before changing their drag areas.
   It must not be a Sport Rider 2000s top speed: those read low against the
   same tests' traps (section 7).
8. A published dyno curve for the 2013-17 Daytona 675 (section 7).
9. A second source for the R 1250 RT, SR400 and Challenger drag areas
   (section 8). inSella's segment and top speeds cannot be that source on
   their own: they read about 1.38 times the drag of other tests.
10. How inSella runs its 1000 m and top-speed tests (rider posture, site,
   wind), which would say whether its drag offset is a convention.
