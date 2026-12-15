# Why the sim is quick of the commuter tests (December 2026)

15 December 2026, on main after PR 264 (0.2283 s, bias -0.0199 s over 288
runs). Follows [gearing_sourcing_2026_12.md](gearing_sourcing_2026_12.md)
batches 20-21 and [logger_splits_2026_12.md](logger_splits_2026_12.md).

## Question

After batches 20 and 21 put five of the seven commuter tests on the makers'
own gearing documents, the class still ran quick: 0.281 s weighted error,
bias -0.274 s. Every one of the five bikes on documented gearing was quick
(mean -0.32 s), so gearing is not the cause. Seven of the class's eight
tests come from one source, the Indonesian Racelogic road tests (Otomotif and
GridOto). The eighth is an owner's timeslip of a Grom (weight 0.3).

The brief was to diagnose before tuning, in three steps: find where in the run
the time goes, check the drag area, and check the power at speed. A change
goes in only where an independent source supports it, and it must hold on
tests the change was not fitted to.

## 1. Where the time goes

The harness simulates each test the way the sweep scores it: the catalog
bike, the row's stated conditions, timed from first motion. It reads the sim's
0-60/80/100 km/h times and its 100/201/402 m splits, and compares them with
the figures each article prints in its Data Tes block (read once for
`logger_splits_2026_12.json`). A negative figure means the sim is quick.

| Commuter tests (Racelogic) | 0-60 km/h | 0-100 m | 100-402 m | 0-402 m | 0-100 km/h |
|---|---|---|---|---|---|
| All 8 | -0.02 | +0.01 | -0.33 | -0.32 | -1.11 |
| Without the Y15ZR 2015 session (7) | +0.11 | +0.07 | -0.29 | -0.22 | -0.79 |
| Same source, bikes over 25 hp (13) | -0.05 | -0.06 | -0.19 | -0.25 | -0.10 |

The launch is right. The sim reaches 60 km/h and 100 m within 0.1 s of the
printed times. The error appears above 60 km/h and grows with speed, which
points at drag or at power at high rpm. The same source shows the same pattern
on its bigger bikes, at about two thirds of the size.

The Y15ZR 2015 test (MX King 150, 8 April 2015) is the exception: it is slow
from the start (0-60 km/h 5.4 s against 4.7 s in the 2016 session of the
same bike from the same source, sim 4.5 s). The two sessions of one bike are
0.7 s apart over 402 m. The test unit's own dyno sheet in that article reads
12.24 hp at 8,400 rpm on a Dynomite at another workshop, about 11 % under
the sim's 13.8 hp at the wheel. It is not applied, because every wheel power
the conditions file holds was read on Sportisi's Dynojet 250i, and the two
dynos are not on one scale.

## 2. Drag area

The catalog gives the Indonesian underbones (Sonic, Supra GTR, Y15ZR, Raider)
a drag area of 0.30-0.33 m², the faired 150s 0.28 m² and the naked 150s
0.37 m². The catalog convention is bike plus rider in the riding tuck, on the
same scale as the GSX-R 1000 reference at 0.315 m². In a full-scale wind
tunnel (Warwick, four bikes, rider in leathers) a tucked rider measured
0.33 m² on a Ducati V4S and 0.42 m² on a Street Triple, and sitting upright
raised that by 35 to 54 %. On that evidence an underbone with no fairing is
closer to the naked figure than to the faired one. But the paper measured
none of these bikes, and no source states how the Indonesian testers sat.

Independent top speeds can pin the drag area where the bike reaches its top
speed below its limiter. The table checks two drag factors against every
held-out test of a 4-stroke of 200 cc or less: MotoStatz Dragy runs, top
speeds, and the Racelogic tests themselves.

| Change (all small 4T) | Racelogic tests (13) MAE / bias | MotoStatz R15 V3 / R15 V4 / Duke 200 | Top speed CBR150R / R15 V3 / Duke 200 GPS / Hornet 160R VBOX (km/h) |
|---|---|---|---|
| none | 0.386 / -0.183 | +0.07 / +0.12 / +0.16 | +5.9 / +1.0 / +5.7 / +5.9 |
| CdA x1.15 | 0.332 / -0.028 | +0.21 / +0.25 / +0.31 | 0.0 / -2.7 / -0.6 / +0.7 |
| CdA x1.30 | 0.317 / +0.125 | +0.34 / +0.38 / +0.45 | -5.0 / -8.5 / -5.9 / -3.8 |
| CdA x1.15, underbones only | 0.337 / -0.123 | unchanged | unchanged |
| power at the limiter x0.88 (ramp from peak) | 0.341 / -0.079 | +0.09 / +0.13 / +0.25 | +1.7 / +0.6 / +2.9 / +3.4 |

The held-out sources disagree. The top speeds favour about 15 % more drag,
but the only standing-start tests of the same engine family outside this
source, MotoStatz's Dragy runs, are already 0.07-0.16 s slow, and 15 % more
drag doubles that error. A steeper power falloff above peak fits the top
speeds without hurting those runs, but no measured wheel curve of a 150 cc
single gives its shape. Nothing here is changed.

## 3. Power at speed

**Wheel power.** Otomotif's Dynojet 250i readings at Sportisi (30 June 2016,
RON 92) put the K56 Sonic and Supra GTR at 14.18 and 14.41 hp at the wheel,
and the CB150R and CBR150R at 14.65 and 14.77 hp. The 2021 CBR150R read 15.10
hp (31 January 2021). The catalog's crank claims through the sim's driveline
give 14.25-15.46 hp. The sim does not overstate peak wheel power for this
class. The fixed parasitic loss does not need a small-bike case either: the
ratio of wheel to claimed power the sim gives these bikes (0.90) is at or
below what the dyno reads (0.91-0.94 for the Hondas).

**Rev limit.** The same dyno articles print where each engine's limiter cuts,
and the sim was far past it. The importer derives a small single's redline as
1.30 x its rated peak-power rpm: 11,700 rpm for the Hondas and 11,050 for
the R15 V2. The engines stop at 1.14 to 1.18 x:

| Bike | Rated peak | Class estimate | Measured limiter | Source |
|---|---|---|---|---|
| Honda Sonic 150R (Indonesia) | 9,000 | 11,700 | 10,300 | Otomotif dyno comparison, 30 Jun 2016 |
| Honda Supra GTR 150 (Indonesia) | 9,000 | 11,700 | 10,300 | same article |
| Honda CBR150R (Indonesia) 2021 | 9,000 | 11,700 | about 10,600 | Otomotif dyno test, 31 Jan 2021 |
| Yamaha YZF-R15 V2 | 8,500 | 11,050 | 10,000 | Autocar India review, carried by Motorcycle.com 1 Apr 2012 |

Each figure was read when found, read again blind by a second reader given
only the page and the model, and read a third time to record the sentence
(`motoquant/scraper/sourced_rev_limits.py`). Two figures were found and not
used: the CB150R's 10,800 rpm (read on the 2015 bike, while the catalog entry
is scored on the 2021 facelift) and the Indonesian All New R15's 11,200 rpm
(the catalog entry is the Indian V3). Both are listed in `HELD`.

The limiter is a property of the engine control unit measured on a dyno, not a
condition of the road runs, so it is independent of the Racelogic times. The
held-out check is the CBR150R's factory top speed of 135 km/h: the sim was
+5.9 km/h over it, because it held near-peak power to 11,141 rpm in sixth.
With the measured limiter it is -0.8 km/h. The MotoStatz rows do not move.

| Bike (Racelogic 402 m) | Before (s) | After (s) |
|---|---|---|
| Supra GTR 150 | -0.09 | +0.01 |
| Sonic 150R | -0.41 | -0.26 |
| CBR150R 2021 | -0.04 | +0.05 |
| YZF-R15 V2 | -0.28 | -0.22 |

## 4. Result, with and without the Racelogic source

| | Before | After |
|---|---|---|
| Headline (288 runs) | 0.2283 s, bias -0.0199 | 0.2271 s, bias -0.0183 |
| Headline with the Racelogic tests left out (264 bikes) | 0.2221, bias -0.0087 | 0.2221, bias -0.0087 |
| Racelogic tests only (29 bikes) | 0.3086, bias -0.158 | 0.2991, bias -0.145 |
| Commuter class (8) | 0.281, bias -0.274 | 0.243, bias -0.222 |
| Commuter class without Racelogic (Grom alone) | 0.479 | 0.479 |

Without the Racelogic source the commuter class holds only the Grom's
owner timeslip, so it has no figure of its own.

## 5. What is left, and why the class stays untuned

After the limiters, the commuter tests lose 0.26 s between 100 and 402 m
(seven tests, without the slow Y15ZR session). The same source's bigger
bikes lose 0.19 s, and the gap between the two is inside the 0.19 s pass
noise. Most classes this source covers run quick on it: single 300-500 -0.29
s, sport twins -0.37 s, 600-1000 fours -0.40 s, against -0.07, -0.01 and
+0.04 s for the other tests of the same classes. The exception is the
200-300 cc entry class (-0.04 s), whose rows carry the test bike's own dyno
power and the tester's weight. Over 402 m the same bike
differs by 0.7 s between two sessions of this source.

Another road test points the same way. Autocar India's run of the R15 V2
(0-60 km/h 5.02 s, 0-100 km/h 14.1 s) is slower than both Otomotif
(4.5/12.8 s) and the sim (4.64/12.32 s), and its gap also grows with speed.
So the remaining quick bias is shared by the road-test loggers (Otomotif,
GridOto, inSella, Autocar India) and absent from the strip and Dragy tests.
That fits the conditions those sources do not state: an upright or partly
tucked rider, a hot day (32 °C costs about 0.19 s), wind and road surface.
No source states them, so nothing is applied, and the class is left untuned.

## Leads

- A measured wheel curve of a 150 cc single beyond peak power would settle
  the falloff question (the 0.88 trial fits the top speeds and the Dragy
  rows).
- Limiters of the Y15ZR / MX King and Raider / Satria F150 FI: not found.
  Otomotif's dyno pages for those (Dynomite, Mainline) print none.
- Otomotif's 14 March 2017 dyno comparison prints the GSX-R150 at 12,400 rpm.
  The bike is not in the catalog.
- AHM claims 125 km/h for the 2021 CB150R (Otomotif, 14 May 2021). The sim
  gives 125.6 km/h, so it is not added to the top-speed table.
