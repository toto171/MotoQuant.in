# Top-end leads after the rev-limit fix (December 2026)

15 December 2026. Branch `claude/project-thread-ikgzgt`, on main after PR 218
(0.2179 s over 253 runs). Follows [rev_limits_2026_12.md](rev_limits_2026_12.md).

The top-end lane had four leads besides the rev limits: big inline-fours that
still trap low, drag-area outliers, Italian rated power and a boost model for
the Kawasaki H2 family. None of them has the per-bike evidence a data change
needs, so nothing in the catalog or the physics changes here. This note
records what was checked, so the next pass starts from it.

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
