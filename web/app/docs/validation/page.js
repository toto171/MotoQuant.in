import Link from 'next/link';
import { OG_IMAGE } from '../../StructuredData';
import accuracyData from '../../validation/accuracy_data.json';
import { topTen } from '../../../lib/topTen';

export const metadata = {
  title: 'Validation data',
  description: '319 published tests (293 matched). Weighted bias −0.036s, weighted mean absolute error 0.22s, top-10 mean error ±0.005s, and where small bikes still miss.',
  alternates: { canonical: 'https://motoquant.in/docs/validation' },
  openGraph: {
    title: 'Validation data',
    description:
      '319 published tests (293 matched). Weighted bias −0.036s, weighted mean absolute error 0.22s, top-10 mean error ±0.005s, and where small bikes still miss.',
    url: 'https://motoquant.in/docs/validation',
    type: 'article',
    images: [OG_IMAGE],
  },
  keywords: [
    'motorcycle simulator accuracy',
    'drag simulator validation india',
    'quarter mile simulator benchmark',
    'motorcycle physics simulation accuracy',
    'validated drag racing model',
    'hayabusa simulator validation',
    'gsxr 1000 k5 reference baseline',
    'r1 4c8 baseline',
    'motoquant accuracy report',
    'cycle world quarter mile timeslip database',
  ],
};

// Top-10 cleanest validated runs, computed from the sweep data at build time
// (lib/topTen.js: the 10 smallest |Δ| among benchmarks that are not derived
// estimates or unverified citations; the same rows as the landing page).
const TOP10 = topTen(accuracyData);

// Per-cluster weighted bias and weighted |Δ|, 15 December 2026 sweep
// (reports/accuracy/baseline.json, clusters; classes as split on 1 December
// 2026). N is the number of matches.
// Badge rule: "Closed" = weighted |bias| ≤ 0.05s AND weighted |Δ| ≤ 0.30s.
const CLUSTERS = [
  { name: '600–1000cc sport (I4/triple)', bias: '+0.002s', status: 'closed', note: 'N=81 · weighted |Δ| 0.178s. The largest cluster, and the one where test conditions matter most: Sport Rider ran its tests 2,000 ft up and corrected them to sea level until 2010, then moved to lower tracks and stopped correcting, and it weighed and dyno-tested the bikes it ran. Simulated the same way, with the test bike\'s own weight and power, its 39 earlier rows miss by 0.16 s instead of 0.22 s. Sport Rider\'s tests of the 2011–2024 GSX-R600 and GSX-R750 (two each) were added in December 2026, their first rows: the simulation is 0.11 to 0.27 s slow on them, with the trap speed within 1 km/h on three of the four. The Daytona 675 is scored on Sport Rider\'s 2013 test instead of an aggregate figure and runs 0.47 s slow with its trap 8 km/h low on the test bike\'s own dyno power, which points at its catalog drag or power curve; the 2008 Street Triple lands within 0.02 s of Sport Rider\'s test. Most bikes in the class are also scored on Sport Rider\'s other tests of the same model since December 2026 (up to five each), which leaves the class\'s error where it was but shows a pattern: the 2004–2010 litre fours (CBR1000RR, ZX-10R, GSX-R1000, YZF-R1) run 0.2 to 0.5 s slow on them with the trap speed 4 to 14 km/h low at the test bike\'s own weight and dyno power, a lead for their power at speed (a chassis dyno does not see ram-air pressure), while the 600s scatter both ways by up to 0.2 s with the trap close. A third batch of inSella 0-400 m tests, also December 2026, scored the CFMoto 675SR-R (0.15 s quick), the Daytona 660 (0.46 s slow) and the Z800 (0.62 s quick) for the first time, and moved the CB1000R from a derived estimate to a measured test (0.06 s slow) and the Trident 660 from an aggregator figure to inSella\'s test (0.25 s slow). Otomotif\'s 2013 Racelogic test of the Z800 (11.8 s over 402 m) was added as a second test: the simulation is 0.18 s quick of it, and the bike is scored 0.40 s quick on the mean of the two. Otomotif\'s 2015 test of the CB650F, the class\'s first row for it, runs 0.55 s slower than the simulation, with the simulated speed at 402 m 11 km/h above the printed 177.5 km/h. Since December 2026 that test is scored on the 2014–2016 CB650F at Honda\'s 64 kW; the catalog had carried 67 kW for 2014–2018, a figure no Honda document prints (the 2017–2018 bike is rated 66 kW and is its own entry; reports/market_mismatch_2026_12.md). Sport Rider\'s 2014 test of the Z1000 (10.76 s, at the test bike\'s weight and dyno power) was added in December 2026 as a second test: the simulation is 0.04 s slow of it and 0.35 s slow of Cycle World\'s, and the bike is scored 0.19 s slow on the mean of the two (reports/second_tests_2026_12_16.md). In December 2026 the 2023 Street Triple 765 R row, MotoStatz\'s 765 RS time moved by hand for the R\'s lower power, was relabelled a derived estimate, and the F3 RR row, an aggregator\'s quote of the F3 800, was marked unverified (reports/platform_rows_2026_12.md). Later that month the class\'s Suzuki, Yamaha and Kawasaki rows took the maker\'s static kW rating, read in two documents each: 45 of 49 ratings moved, most because a PS or ram-air figure had been stored as hp (the 2006 ZX-10R from 185 to 172.6 hp, the 2024 ZX-6R from 131 to 122.0 hp, the 2003 R6 from 123 to 115.3 hp). Most of the class\'s tests carry the test bike\'s dyno power, so the ratings move only the shape of the power curve, and the class went from 0.1732 s to 0.1734 s (reports/rated_power_2026_12.md). The Honda and Triumph rows followed the same day (25 of 27 ratings moved: the 1998 CBR900RR from 130 to 126.2 hp, the 2017 Fireblade SP from 192 to 189.1 hp, the 2013 Daytona 675 up from 123 to 126.1 hp), and the class went to 0.1739 s; no bike moved by more than 0.03 s. The MV Agusta, Aprilia, BMW, Benelli and QJ rows followed (11 of 12 moved: the 2010 F4 from 186 to 183.7 hp, the 2009 RSV4 from 180 to 177.5 hp, the 2021 S1000R from 165 to 162.3 hp); the CFMoto 675SR-R stays on its stored figure because its maker\'s rating differs by market (66 or 70 kW). The bikes tested with their own dyno power moved by under 0.01 s, the S1000R, F3 RR and TNT 600i, which are not, came 0.02 to 0.06 s closer, and the class went to 0.1733 s. On 22 December 2026 the GSX-R 1000 K7 and K9 and the R1 5VY and 1KB stopped borrowing another generation\'s library dyno curve and run on their own rating: the class went from 0.173 s to 0.175 s (reports/library_curve_generations_2026_12.md). On 24 December 2026 the last scored rows without a source were read: the ZX-9R went from 147 to 136.8 hp, the RC30 from 118 to 110.0 (0.74 s quick instead of 0.85 s) and the CBR954RR from 154 to 148.9, and the class went from 0.179 s to 0.178 s (reports/rated_power_2026_12.md section 15).' },
  { name: 'Sport twins 600–1300cc', bias: '−0.029s', status: 'closed', note: 'N=51 · weighted |Δ| 0.173s. Closed in December 2026, when the Sport Rider rows took the test bike\'s measured weight and dyno power: several of these twins weigh more and make less than their catalog figures. Sport Rider\'s tests of the 2007 1098 and the 1999 996 were added the same month, the first rows for both: the simulation is 0.06 s and 0.22 s slow on them. Second Sport Rider tests of the TL1000R, RC51, 848 and 999 were added too; the 999 moved from 0.27 s slow to 0.09 s. The Royal Enfield Interceptor 650 is scored on measured tests instead of a derived estimate since December 2026, inSella\'s 0-400 m test and Otomotif\'s 2020 Racelogic test (14.7 s each), and runs 0.11 s quick on their mean. A third batch of inSella tests the same month scored nine more twins, which raised the class\'s error from 0.141 s to 0.173 s: the Speed Twin 1200 (two tests, within 0.01 s of their mean), the CFMoto 800NK (0.10 s quick), the 2025 MT-07, the Streetfighter V2 and the CB750 Hornet (0.12 to 0.16 s slow), the F 900 R (0.20 s quick), the GSX-8R and GSX-8S (0.40 and 0.58 s slow, on one 776 cc engine) and the Bonneville T100 (1.0 s quick). The T100 entry had carried the 2021 Euro 5 rating (65 PS at 7,400 rpm) for 2017–2026; inSella\'s 2018 test bike, whose dyno run peaks at 6,000 rpm, is the 2017–2020 bike Triumph rates at 55 PS at 5,900 rpm. Split by rating in December 2026, it runs 0.65 s quick and the class went from 0.177 s to 0.169 s (reports/market_mismatch_2026_12.md). The W800 moved from an aggregator figure for the W800 Cafe to inSella\'s test and runs 0.28 s quick. The Z650 moved from an aggregator figure to Otomotif\'s 2017 Racelogic test (13.1 s), which the simulation runs 0.37 s quick of. Since December 2026 the MT-07, SV650 and Royal Enfield 650 twins rev to the limit their maker\'s manual or a road test prints, and twins of 500 to 700 cc with no printed limit to 1.08 times their peak-power rpm instead of 1.32, the median of the printed ones: the class went from 0.182 s to 0.175 s and its bias from −0.022 s to +0.006 s (reports/rev_limits_small_bikes_2026_12.md). The XSR700 and YZF-R7 then took the 10,000 rpm red zone their own owner\'s manuals print (the rule had given them 9,720 and 9,450): the XSR700 lands on MotoStatz\'s test and the R7 runs 0.40 s slow of it, and the class went to 0.173 s. Two rows that scored a bike on another model\'s test were removed in December 2026: the Tuono 660 Factory on the Tuono 660\'s time (100 against 95 hp) and the 890 SMT on the 890 Duke\'s time moved by hand (reports/platform_rows_2026_12.md). The entry named 848 EVO for 2008–2013 was the plain 848 under the EVO\'s rating; since December 2026 it is the 848 of 2008–2010 on Ducati\'s 98.5 kW and 96 Nm at 8,250 rpm, and each 848 is scored on its own Sport Rider test instead of the mean of both: the 848 runs 0.17 s quick of its 7/08 test, the EVO 0.10 s quick of its 1/11 test, and the class went from 0.170 s to 0.172 s (reports/engine_ratings_2026_12.md). Sport Rider\'s tests of the 2007 1098S and the 2012 RC8 R were added later that month as second tests of the 1098 and the 1190 RC8 R (the 1098S has the 1098\'s engine, rating and gearing): the 1098 is scored 0.07 s slow on its two tests and the RC8 R 0.09 s quick, and the class went to 0.175 s (reports/second_tests_2026_12_16.md). The same day the 26 scored twins were read against their makers\' figures: 13 ratings moved to the maker\'s kW × 1.341 (most had stored the PS or CV figure as hp, such as the 890 Duke R\'s 121 and the Streetfighter V2\'s 153), which made the twins tested without dyno power up to 0.024 s slower, and the class went to 0.176 s. Five are left as they are until their sources agree or the row is split: the 1199 Panigale, the 1098, the Monster 1200 (scored on a test of the later 1200 S), the RC51 and the 999 (whose row spans the 2005 update) (reports/rated_power_2026_12.md). On 21 December 2026 the other 45 twins were read the same way and 22 more ratings moved, among them the 2001 RSV Mille (138 hp, the 2004 RSV 1000 R\'s figure, to 125.2) and the CFMoto 800NK (100 hp, the Australian bike\'s 74 kW, to the European bike\'s 70 kW, 93.9 hp, which brings it from 0.15 s to 0.07 s quick of inSella\'s test); the class went to 0.171 s. 18 rows stay unsourced, six of them because the row spans a rating update and needs splitting by year (reports/rated_power_2026_12.md section 9). The first split, the same day, is the Speed Twin 1200: Triumph rated the 2019-2020 bike 97 PS at 6,750 rpm, the 2021 Euro 5 bike 100 PS at 7,250 and the 2025 bike 105 PS at 7,750, and the one row carried 100 PS at 6,750 rpm. It is now three rows, inSella\'s 2020 test scores the first (0.03 s quick) and its 2023 test the second (0.01 s quick), and the class went to 0.167 s over 49 (reports/rated_power_2026_12.md section 11). The Monster 1200 row was split at Ducati\'s 2017 update the same way: it carried the 2017 bike\'s 150 hp under the 2014 base bike\'s name, and MotoStatz\'s test bike, a 2017-on 1200 S, now scores the 2017-2021 row at Ducati\'s 110.3 kW and 211 kg (0.06 s quick; 0.03 s before), and the class went to 0.168 s (section 13). The XSR700 followed: its row carried Yamaha\'s 2018-2020 rating, and MotoStatz\'s 2022 test bike is the 2021 Euro 5 one at 54.0 kW and 8,750 rpm; it went from 0.05 s quick to 0.03 s slow and the class back to 0.167 s (section 14). On 24 December 2026 the 1199 Panigale took Ducati\'s 143 kW (195 to 191.8 hp; 0.02 s slow) and the Royal Enfield 650s and the Scrambler 1100 their makers\' kW (reports/rated_power_2026_12.md section 15). On 24 December 2026 the 999 and the 1190 RC8 R were split at their re-ratings, so Sport Rider\'s tests of the 2005 999 (0.13 s quick) and the 2012 RC8 R (0.19 s quick) score rows of their own (reports/rated_power_2026_12.md section 16).' },
  { name: 'Litre sport ≥195 hp', bias: '−0.078s', status: 'open', note: 'N=24 · weighted |Δ| 0.218s. Wider since December 2026, when its Cycle World rows became the printed tests: the old rows were rounded figures that sat close to the simulation. Five “Cycle World” rows that are in neither the print archive nor a readable web copy now weigh 0.5, and the Z H2 and CBR1000RR-R rows, which carried one and the same 9.95 s at 240 km/h, are held and not scored. The 2018 Ninja H2 SX is scored at the 269 kg and 166 hp dyno power of Cycle World\'s test bike and runs 0.10 s slow with its trap 7 km/h low. The 2019–2022 Cycle World tests (S 1000 RR, M 1000 RR, RSV4 Factory) run 0.4 to 0.57 s slower than the simulation with the trap speed close, and nothing printed says how they were timed. Each magazine\'s own earlier tests show the same gap: Cycle World\'s 2015 YZF-R1 ran 9.83 s at the same trap speed, about 150 mph, and Sport Rider\'s 2015 Ninja 300 ran 0.7 to 0.9 s slower than its 2013 tests of the same bike at the same trap. The test conditions each source states are applied to both sets, and none explains the gap (reports/quick_classes_split_2026_12.md). Sport Rider\'s 2015–2016 tests run slower than the simulation too: the 2015 S 1000 RR and the YZF-R1M, scored for the first time on them, are 0.22 s and 0.34 s quick, which took the class\'s bias past −0.05 s, so it is no longer marked closed. The 2015 YZF-R1 is now scored on the mean of Cycle World\'s 9.83 s and Sport Rider\'s 10.31 and 10.36 s and lands within 0.06 s; the Hayabusa (three Sport Rider tests) and the ZX-14R run 0.14 s and 0.31 s slow. The 2011 ZX-10R, with Sport Rider\'s 2012 test added, lands within 0.02 s. Since the December 2026 litre-sport audit, 27 ratings in and next to the class are the makers\' static kW (most had carried PS, CV or the ram-air figure as hp, the F4 RC its race-kit figure); the class moved by under 0.01 s, because most of its tests carry the test bike\'s own dyno power (reports/litre195_audit_2026_12.md).' },
  { name: 'Cruiser 1300+', bias: '−0.219s', status: 'open', note: 'N=4 · weighted |Δ| 0.219s, 0.08 s above its noise floor. Predicted quick. The VMAX 1700 and Rocket 3 R rev to their published red line (9,500 and 7,000 rpm) since December 2026, and the Challenger to the 6,500 rpm Rider printed. Cruisers and tourers from 1,200 cc with no printed red line rev to 1.16 times their peak-power rpm (the median of the seven that have one; the rule had used 1.22 to 1.30), which took the Fat Bob 114 from 0.43 to 0.36 s quick. inSella\'s 0-400 m tests added the Indian Challenger (a Dark Limited, now 0.14 s quick) and a second test of the Rocket 3 R: the bike is scored on the mean of the two. Since December 2026 the Cycle World test runs on the test bike\'s own 134.7 hp dyno figure (the catalog claims 165 hp): the trap lands within 1.3 km/h, and the pass, the best of 17 by a professional drag racer on a prepared strip, is 0.23 s quicker than the simulation, while inSella\'s test is 0.24 s slower. The VMAX 1700 runs on its Cycle World test bike\'s dyno power and weight, and its trap is still 4.5 km/h high: its catalog drag area (0.32 m²) cites a source that could not be found (reports/quick_classes_split_2026_12.md). Since 22 December 2026 the Rocket 3 R and Storm R run on the gearbox three Triumph owner\'s handbooks print (primary 71/57, shaft final drive 37/13) instead of chain teeth no Triumph document prints, and the Rocket 3 R went from 0.05 to 0.13 s quick (reports/audit_data_findings_2026_12.md). Four matches, so treat it as indicative.' },
  { name: '500–700cc twin', bias: '−0.043s', status: 'open', note: 'N=10 · weighted |Δ| 0.396s, 0.29 s above its noise floor. Misses both ways. inSella\'s 0-400 m tests of the Aprilia Tuareg 660 and the Yamaha Ténéré 700 (two tests, 2022 and 2023) run 0.41 s and 0.46 s slow, while its tests of the Benelli Leoncino 500 and 502C and the Royal Enfield Super Meteor 650, added in December 2026, run 0.75 s, 0.62 s and 0.19 s quick (the Super Meteor on Royal Enfield\'s 34.6 kW since December 2026; its 47 was PS). Past 400 m the simulation pulls further ahead: over inSella\'s 400 to 1000 m segment (checked before the rev-limit change below) it is 1.5 s quick of the Leoncino and 0.9 s quick of the 502C and Super Meteor, and its speed at 1000 m is above the top speed inSella measured, a lead for these upright bikes\' drag or power at speed. The Vulcan S is scored on the mean of MotoStatz\'s test (0.31 s slow) and inSella\'s (0.13 s quick). The V-Strom 650 got 0.09 s slower on its manufacturer\'s gearing (December 2026), which points at its power, mass or drag figures. Since December 2026 the Ténéré 700 revs to its owner\'s manual\'s 9,400 rpm red zone, and the twins with no printed limit to 1.08 times their peak-power rpm instead of 1.32: the derived limits had sat 13 to 28 % above the printed ones and put top speeds about 10 km/h high. The class went from 0.416 s to 0.407 s and its bias from −0.099 s to −0.013 s (reports/rev_limits_small_bikes_2026_12.md). inSella\'s 2015 test of the V-Strom 650 XT (13.0 s over 400 m) was added as a second test in December 2026: the simulation is 0.12 s slow of it and the bike is scored 0.21 s slow on the mean of its two tests. Since December 2026 the Tuareg 660, Ténéré 700, 502C and Vulcan S carry their makers\' kW figures (they had PS or CV stored as hp), found by the catalog rating check: the Tuareg and Ténéré lost under 1 hp each and ran about 0.02 s slower, and the class went from 0.386 s to 0.390 s (reports/engine_ratings_2026_12.md). In the December 2026 rated-power pass ten of the class\'s rows were read against two sources each: the Tuareg 660 took Aprilia\'s exact 58.84 kW (78.9 hp; the 59 kW was that figure rounded), the Leoncino 500 Benelli\'s 35 kW and the Classic 650 Royal Enfield\'s 34.6 kW, and the class moved from 0.3902 s to 0.3906 s (reports/rated_power_2026_12.md, section 10). The Versys 650 and V-Strom 650 rows were then split by year at their makers\' rating changes: every test scored on either is of the earlier bike, and the V-Strom 650 2012-2016 row took Suzuki\'s 49 kW (it carried 70 hp, the 2017 European figure). It is now scored 0.40 s slow, and the class went from 0.3906 s to 0.4087 s (section 12).' },
  { name: '200–300cc entry', bias: '−0.047s', status: 'closed', note: 'N=17 · weighted |Δ| 0.165s, 0.02 s above its noise floor. The R25, MT-25 and ZX-25R tests are simulated with the test bike\'s own dyno power (about 0.83 of the claimed figure) since December 2026. Three Indonesian Racelogic tests and a second CBR250R and MT-25 test were added in December 2026, and the bikes with no gearing document now take the median primary reduction of documented gearboxes of their size instead of a litre-class one. Sport Rider\'s own tests of the CBR250R and Ninja 300 (simulated at each test bike\'s scale weight and dyno power) were added the same month, and the Hyosung GT250R is scored for the first time, 0.10 s slow of its Sport Rider test. Sport Rider\'s three Ninja 300 tests span 0.9 s (14.01 to 14.91 s), more than the simulation\'s miss on any of them. The Gixxer SF 250 moved from a derived estimate to GridOto\'s 2022 test (16.7 s): the simulation matches its 0-100 m time but runs 0.37 s quick over 402 m on the 9,800 rpm limiter that test prints, with its speed 6.5 km/h above the printed one. The Honda CBR250RR was split by model year the same month: the 2017–2019 bike, on Astra Honda\'s 36.8 PS and Honda\'s own gearbox for the engine instead of the later SP\'s 42 hp and the single-cylinder CBR250R\'s gearbox, went from 0.51 s to 0.09 s slow of Otomotif\'s 2016 test (0.16 s on the 14,100 rpm limiter that test\'s dyno run shows; MotoStatz\'s Dragy run of a 2017 bike, 14.55 s, was added as a second test, and the simulation lands within 0.01 s of it, so the bike is scored 0.08 s slow on the mean of the two), and Otomotif\'s 2020 test of the SP Quick Shifter scores the 2020–2022 SP for the first time: at its tester\'s 59 kg and the test bike\'s 32.93 hp dyno reading it runs 0.23 s slow, with the speed at 402 m 2.5 km/h high. Since December 2026 the R25, the 2017 CBR250RR, the Ninja RR Mono and the Duke 250 rev to the limit their owner\'s manual or an Otomotif dyno run prints, and bikes with no printed limit to 1.15 times their peak-power rpm instead of 1.30, the median of 12 engines under 500 cc with a printed limit: the R25 and MT-25 land within 0.01 s, the Duke 250 runs 0.40 s slow, and the class went from 0.220 s to 0.230 s with its bias from −0.009 s to +0.071 s, then to 0.214 s with the Gixxer 250 test\'s limiter and the second CBR250RR test (reports/rev_limits_small_bikes_2026_12.md). The Duke 250 had been scored on Otomotif\'s 2016 test of the first-generation bike (31.1 PS, 139 kg dry), filed as 2017; since December 2026 that test is filed under 2016 and the 2017–2023 Duke 250 is scored on Otomotif\'s own 2017 test of the new bike (16.1 s at 128.7 km/h, with its 25.6 hp Dynojet reading as a condition), which it runs 0.06 s slow of, and the class went to 0.172 s (reports/second_tests_2026_12_16.md). On 24 December 2026 ten of the class\'s ratings took their makers\' kW, all but one within 2 % of the old figure, and the class went from 0.172 s to 0.168 s (reports/rated_power_2026_12.md section 15).' },
  { name: 'Singles 300–500cc', bias: '−0.052s', status: 'open', note: 'N=21 · weighted |Δ| 0.381s, 0.24 s above its noise floor. Seven inSella 0-400 m tests were added in December 2026 (six bikes scored for the first time, and the Speed 400 on a measured test instead of an estimate). They split by engine: the 452 cc Royal Enfield Himalayan 450 and Guerrilla 450 and the KTM 390 Adventure run 0.44 to 0.54 s slow, the Royal Enfield Himalayan 411 and Hunter 350 0.21 to 0.55 s quick, which points at those engines\' catalog figures rather than at the class. A second batch the same month added the Royal Enfield Scram 411 (0.18 s quick, on the Himalayan 411\'s engine), the Honda CB350RS, scored on inSella\'s test of its GB350S sister (0.16 s slow), and a second test of the Yamaha SR400, which the simulation runs 1.24 s quick of (1.10 s before the SR400 took Yamaha\'s rating, below): inSella\'s SR400 reached 125 km/h, 6 km/h above the speed the simulation reaches at 400 m. Otomotif\'s Racelogic tests added a second Himalayan 411 test (17.7 s over 402 m, 0.08 s quick of it, so the bike is now scored 0.31 s quick on the mean of the two) and the first measured test of the BMW G 310 GS (16.3 s, 0.41 s quick, with the simulated speed at 402 m 4.5 km/h high), and the first test of the Royal Enfield Meteor 350 (19.1 s, within 0.03 s of it). Five derived estimates that contradict the measured tests are held by the benchmark review. Since December 2026 the G 310 R and G 310 GS rev to BMW\'s printed maximum engine speed (10,800 rpm), and singles with no printed limit to 1.15 times their peak-power rpm instead of 1.30: the class went from 0.360 s to 0.350 s and its bias from −0.085 s to +0.021 s (reports/rev_limits_small_bikes_2026_12.md). The RC 390 Gen 3 row, which scored the 2024 bike on the earlier RC 390\'s time (46 against 43.5 hp), was removed in December 2026 (reports/platform_rows_2026_12.md). The 373 cc KTM single in the Duke 390, RC 390, Svartpilen 401 and Vitpilen 401 entries had carried peak power at 8,000 rpm and peak torque at 6,500, a rating no KTM figure prints; it runs to KTM\'s 9,000 and 7,000 rpm since December 2026, which moved the RC 390 from 0.66 s to 0.61 s slow of MotoStatz\'s test and the Duke 390 from 0.18 s to 0.05 s quick of Motorcycle Consumer News\' (reports/ktm_373_ratings_2026_12.md). The SR400 had carried 20 hp at 5,500 rpm and 33 Nm at 4,000, figures no Yamaha document prints; it runs on Yamaha\'s 17.1 kW at 6,500 rpm and 27.4 Nm at 3,000 since December 2026, and the Scram 411, Guerrilla 450 and Vitpilen 701 on their makers\' kW figures (reports/engine_ratings_2026_12.md). The Vitpilen 701 was scored on an aggregator\'s copy of Cycle World\'s February 2018 test; since December 2026 it is scored on the printed test, 12.1 s at 112.6 mph, with the bike Cycle World measured (362 lb with full fluids, 71.0 hp on its dyno), which the simulation runs 0.44 s quick of (0.17 s quick on the generic day). On 24 December 2026 the Royal Enfield 350s, the Himalayan 411, the G 310 GS and the TVS and KTM singles took their makers\' kW, and the class went from 0.357 s to 0.352 s (reports/rated_power_2026_12.md section 15). The same day the makers\' gearboxes went in: the Apache RR 310 runs 0.52 s quick on TVS\'s primary (0.07 s slow on a placeholder) and the CB350RS 0.39 s slow on Honda\'s (0.09 s), and the class went to 0.381 s (reports/gearing_sourcing_2026_12.md batch 22).' },
  { name: '300–500cc twin', bias: '−0.127s', status: 'open', note: 'N=12 · weighted |Δ| 0.276s, 0.14 s above its noise floor. The Ninja 400 is scored on inSella\'s 0-400 m test since December 2026 (0.27 s quick; MotoStatz\'s aggregator row had it 0.17 s slow), and the CB500F on the mean of MotoStatz\'s and inSella\'s tests. The YZF-R3 is scored on the mean of MotoStatz\'s test and Sport Rider\'s 2015 test (0.29 s quick of the latter, at that bike\'s scale weight and dyno power). inSella\'s tests of the Honda Rebel 500 and CL500 and the CFMoto 450MT were added in December 2026: the 450MT lands within 0.01 s, the Rebel runs 0.76 s quick and the CL500 0.22 s quick, though both carry the same 471 cc engine and inSella timed them 0.9 s apart (at 39 and 43 CV on its dyno). Otomotif\'s 2017 Racelogic test of the Rebel (14.8 s over 402 m) was added as a second test: the simulation is 0.30 s quick of it, and the Rebel is scored 0.53 s quick on the mean of the two. inSella\'s TRK 502 test is not used: its printed 0-400 m does not fit the same table\'s 0-100 km/h and 0-1000 m. inSella\'s test of the Aprilia Tuono 457 was added in a third batch; on Piaggio\'s rated 35 kW (its 47.6 was CV) it runs 0.26 s slow. Two of the twelve are aggregator rows; the Benelli 302R row gives a 120 km/h trap speed, far below what a bike of its power reaches. Since December 2026 twins under 500 cc with no printed rev limit rev to 1.15 times their peak-power rpm instead of 1.30 (the YZF-R3\'s owner\'s manuals print 12,000 and 12,500 rpm, so it waits for a third source): the class went from 0.293 s to 0.266 s and its bias from −0.126 s to −0.072 s (reports/rev_limits_small_bikes_2026_12.md). On 24 December 2026 the Z400 took Kawasaki\'s 35 kW for the 48 hp type MotoStatz rode (45 to 46.9 hp, 0.12 s slow instead of 0.23 s) and the CL500, 302R, MT-03 and RS 457 their makers\' kW, and the class went from 0.285 s to 0.275 s (reports/rated_power_2026_12.md section 15).' },
  { name: '150–200cc entry', bias: '+0.029s', status: 'closed', note: 'N=10 · weighted |Δ| 0.265s (unweighted 0.424s). Wide spread against the instrumented Racelogic rows. Since 22 December 2026 the YZF-R15 V4 is no longer scored: its MotoStatz row copied the V3\'s 17.62 s, and MotoStatz\'s one R15 page quotes the BS6 V3\'s rating (18.6 PS at 10,000 rpm, 14.1 Nm at 8,500 rpm), so that run stays on the V3 alone (reports/audit_data_findings_2026_12.md). Since 16 December 2026 the 2012 Pulsar NS200 is scored as Otomotif\'s June 2013 Racelogic test (17.3 s): the 2016 Apache comparison it was cited from reprints that test\'s eight figures, so the 57 kg rider of the 2016 session no longer applies. The NS200 went from 0.33 s quick to 0.07 s quick and the class from 0.289 s to 0.258 s (reports/ns200_2013_test_2026_12_16.md). Since 16 December 2026 the YZF-R15 V3 entry starts in 2017, when Yamaha launched it in Indonesia, so Otomotif\'s June 2017 Racelogic test of the Indonesian bike (17.5 s) is scored beside MotoStatz\'s Dragy run (17.62 s): the simulation matches MotoStatz and runs 0.48 s slow of Otomotif, and the class went from 0.260 s to 0.289 s (reports/r15_v3_band_2026_12_16.md). The MT-15 has two measured tests 2.3 s apart, both of the Indonesian bike. Since December 2026 that bike has its own catalog entry on Yamaha\'s Malaysian owner\'s manual and parts catalogue (133 kg, 14/52, 11,500 rpm red zone) instead of the Indian MT-15\'s figures: Otomotif\'s 2021 test (17.3 s) is 0.30 s quicker than the simulation (1.0 s on the Indian bike), all of it lost in the first 100 m, and the four other tests of the same 155 cc engine run 0.07 to 0.43 s slow of the simulation. The engine-family review holds OtoRider\'s 2019 article (19.6 s): it sits 2.1 s from the median of the five other measured tests of that engine, nine times their spread, and the same article\'s 0-100 km/h and XSR155 run are slow too. The Indian MT-15s are not scored. With their testers\' dyno power the Apache (and its 57 kg rider) runs 0.69 s quick and the R15M 0.34 s slow, though the R15M\'s trap speed is within 2.4 km/h. GridOto\'s XSR155, the same engine, runs 0.07 s slow on the gearbox and 11,000 rpm red zone of Yamaha\'s 2019 owner\'s manual; the test names a 10,500 rpm limiter, which the maker\'s red zone contradicts. Since December 2026 the 2012 Pulsar NS200 revs to the 10,700 rpm limiter Otomotif\'s dyno run shows, and bikes with no printed limit to 1.15 times their peak-power rpm instead of 1.30: the measured bikes got 0.08 to 0.12 s slower, and the class went from 0.370 s to 0.375 s with its bias from +0.106 s to +0.166 s, to 0.390 s on the limiter GridOto\'s XSR155 test names, to 0.381 s on the maker\'s red zone and gearbox, and to 0.297 s with the Indonesian MT-15 on its own figures (reports/entry_150_200_diagnosis_2026_12.md). The rest of the gap on the high-revving 150s is in the first 100 m; launch rpm, the torque curve and the clutch were checked and are not it. The Indian 200 cc bikes (Pulsar NS and RS 200, Duke 200, R15M) now run slow, a lead for their power or gearing figures (reports/rev_limits_small_bikes_2026_12.md). On 24 December 2026 the class\'s ratings were read against their makers: the Duke 200 went to the 25.5 hp export rating its test bike has and runs 0.02 s slow instead of 0.16 s, the Pulsar NS200 to 23.1 hp, and the class went from 0.288 s to 0.273 s (reports/rated_power_2026_12.md section 15). With their makers\' gearboxes the class went to 0.265 s: the Pulsar NS 200 and RS 200 have six gears, not five (reports/gearing_sourcing_2026_12.md batch 22).' },
  { name: 'Small-cc I4 screamers', bias: '−0.048s', status: 'open', note: 'N=2 · weighted |Δ| 0.232s. Two matches. The ZX-4RR is scored on inSella\'s 0-400 m test since December 2026. It ran 0.07 s quick of it until it took Kawasaki\'s rating (39.0 Nm at 13,000 rpm; it had 37.2 Nm at 11,000). The simulation starts the run at the torque peak, now 2,000 rpm higher, and runs 0.28 s quick: a launch question for the physics, not the data (reports/engine_ratings_2026_12.md). Simulated with its tester\'s 60 kg and the 41.62 hp its test bike made on Otomotif\'s dyno, the ZX-25R lands within 1.2 km/h of the printed trap speed but 0.27 s slow on time.' },
  { name: '2-stroke vintage', bias: '+0.260s', status: 'open', note: 'N=9 · weighted |Δ| 0.416s, trap error 7.4 km/h. In December 2026 the synthetic two-stroke curve lost a 1.10 power factor that had put more power at the wheel than the maker claims at the crank; times went from slightly quick to slow while traps came 3 km/h closer. The RD350 row, Cycle World\'s February 1973 test with its printed weather, half tank and 131 lb rider, is now 0.07 s slow with a trap 7.5 km/h high, and Cycle World\'s 1978 RD350 test, which nothing was fitted to, went from 0.63 s quick to 0.20 s quick. The RGV250 Gamma and RS250 estimates, held by the benchmark review because their finish-line speeds are low for their power, sit within the review\'s own uncertainty of its cut and have been scored at a share of their weight since 16 December 2026, 0.43 and 0.27 since the sport-twin ratings of 21 December moved the review\'s fit (reports/benchmark_review_stability_2026_12.md). On 24 December 2026 the RGV250 took its export rating at 11,000 rpm (0.77 s slow instead of 0.58 s), and the RD350 and the 750 H2 their makers\' ratings, and the class went from 0.288 s to 0.294 s (reports/rated_power_2026_12.md section 15). With Yamaha\'s own gearboxes the same day the RD350 runs 0.15 s quick and the RD500LC 1.03 s slow (0.44 s before), and the class went to 0.416 s. The RD500LC\'s real first gear leaves a wide step to second that the simulated power curve cannot bridge: a lead for the two-stroke curve above its peak (reports/gearing_sourcing_2026_12.md batch 22).' },
  { name: 'Adventure 700cc+', bias: '−0.191s', status: 'open', note: 'N=18 · weighted |Δ| 0.257s, 0.12 s above its noise floor (0.11 s allowing for the source of each test). Predicted quick. inSella\'s 0-400 m tests added the Transalp (within 0.05 s), the Tiger 900 Rally (0.10 s quick, replacing a held estimate) and the V85 TT, which runs 1.0 s quick of its test and 2.0 s quick over 1000 m with its wheel power at a normal share of the claim. All of that time is lost before 100 km/h, and inSella\'s own 2024 test of the V85 Strada matches the simulation of the TT within 0.2 s at every split, so the 2019 launch is the likely outlier (reports/adventure_audit_2026_12.md section 8). The V-Strom 800DE is scored on inSella\'s test instead of an aggregator figure (and runs on Suzuki\'s own gearing since December 2026; it had carried a gearbox that matches no Suzuki document), and the R 1200 GS on Sport Rider\'s 2014 test (0.11 s slow, at that bike\'s scale weight and dyno power) instead of an aggregator figure that had it 0.44 s slow; with it, enough of the class is measured to have a noise floor. A second batch of inSella tests added the BMW F 850 GS (on the Rallye\'s test) and the Honda X-ADV, both 0.4 s quick, and the V-Strom 1050 (on the SE\'s test). A third batch replaced an owner timeslip for the S 1000 XR and a derived estimate for the R 1300 GS (0.10 s slow). A December 2026 audit of the class against maker documents found nine ratings stored in PS or CV and counted as hp (now kW × 1.341, about 1.4 % less), the S 1000 XR\'s full-tank weight filed as a dry weight, so that it ran 17 kg heavy (it is now 0.08 s quick), and the X-ADV on a gearbox no Honda document prints, which hit the limiter at 154 km/h; on the gearbox in Honda\'s factbook it runs 0.52 s quick and reaches 198 km/h against inSella\'s 165, which points at its uncited drag figure (it is only 0.17 s quick to 100 km/h, so its dual-clutch launch, which is not modelled, costs little; reports/adventure_audit_2026_12.md). On 21 December 2026 the X-ADV took the 7,000 rpm redline Honda prints for the 2021 engine (the limit derived from its rated rpm was 7,425) and runs 0.42 s quick; the class went from 0.271 s to 0.263 s over 18 (reports/rev_limits_big_bikes_2026_12.md). The V-Strom 1050 row was then split at 2023, when Suzuki changed first and sixth gear and the final drive (17/41 to 17/45): the 2023-2026 bike, on that gearbox and Suzuki\'s 242 kg, runs 0.15 s quick of inSella\'s test, and the 2020-2022 bike, on its own Suzuki gearbox, is scored on an aggregator figure (weight 0.5) and runs 0.22 s slow of it. Both reach about 220 km/h in the simulation against inSella\'s measured 199.5 km/h, about the margin by which the simulation tops inSella\'s top speeds in general. Owner timeslips whose finish-line speeds are far below what measured bikes of that power-to-weight ratio reach, and estimates that contradict the measured tests, are held by the benchmark review. Rows near the cut can cross it whenever a new measured test moves the review\'s reference fit: the Africa Twin Adventure Sports owner timeslip (12.70 s at 166 km/h, which the simulation runs 0.84 s quicker than) crossed inside it in December 2026, when corrected catalog power moved the fit, and back out the same day, when the CBR250RR SP\'s test was added, which also brought the derived Tiger 900 GT Pro estimate (weight 0.1) back inside. That estimate is held again since the MT-07 SP, a catalog entry with no real bike behind it, left the reference fit. The Africa Twin timeslip crossed inside again on 16 December 2026, at 3.50 spreads against the 3.5 cut, when the 600-1000 cc sport bikes took their maker\'s kW rating, and is scored since: the simulation is 0.88 s quicker than it, and the class went from 0.262 s over 15 to 0.277 s over 16 (reports/rated_power_2026_12.md). Since the same day a row that close to the cut is neither held nor scored in full: it keeps the probability that it passes, given the uncertainty of the fit it is judged against, as its share of its weight, so the timeslip scores at 0.47 of its weight on the Adventure Sports and 0.13 on the base Africa Twin, and the Tiger 900 GT Pro estimate at 0.53 (after the 600-1000 cc sport ratings and the sport-twin ratings of 16 and 21 December moved the fit); the class is 0.271 s over 18 (reports/benchmark_review_stability_2026_12.md). Split out of “Other” in December 2026. The Multistrada V4 RS row, which scored the 1103 cc RS on the 1158 cc Multistrada V4\'s time, was removed the same month, and inSella\'s 2021 test of the Multistrada V4 S (11.1 s over 400 m) was added as the V4\'s second test: the simulation is 0.41 s quick of it and 0.38 s quick on the mean of the two (reports/platform_rows_2026_12.md).' },
  { name: 'Big-bore road 1100cc+', bias: '+0.054s', status: 'open', note: 'N=9 · weighted |Δ| 0.167s, 0.07 s above its noise floor. Predicted slow (B-King, Bandit 1250, CB1100). Since December 2026 the Bandit, CB1100, K1300S, ZX-12R and ZRX1200R rev to the limit their owner\'s manual, press kit or road test prints instead of a class estimate (the Bandit revs to 9,500 rpm, not 8,250), which took 0.03 s off the class; the Bandit and ZX-12R still trap 5 km/h low. The VMAX 1200 is scored against two magazine tests that are 0.51 s apart, so the model cannot match both. Sport Rider\'s tests of the B-King, ZX-12R (two), CBR1100XX and K1300S were added in December 2026 as second tests, each at the test bike\'s scale weight and dyno power: the CBR1100XX lands within 0.05 s of Sport Rider\'s test, the B-King stays 0.35 s slow with its trap 7 km/h low, and the K1300S is 0.32 s quick of Sport Rider\'s test and within 0.01 s of MCN\'s. Split out of “Other”.' },
  { name: 'Cruiser 700–1300cc', bias: '+0.034s', status: 'closed', note: 'N=10 · weighted |Δ| 0.278s, 0.10 s above its noise floor. The 2002 V-Rod runs 0.62 s slow on two magazine tests that agree, with its trap speed within 3 km/h: the miss is in the launch, not the top end. The Nightster is scored on the mean of Cycle World\'s 2022 test (12.52 s, not 11.99 s), which the simulation, given the test bike\'s weight and dyno power, runs 0.44 s quick, and inSella\'s 2023 test (11.90 s), which it runs 0.32 s slow: two measured tests 0.62 s apart. inSella\'s tests added the Diavel 1260 S (0.36 s slow on Ducati\'s 117 kW, which the catalog had carried as 159 hp) and a second test of the FTR 1200 S (0.18 s quick, MotoStatz\'s 0.10 s, since the FTR carries its 2019 tyres and a drag area fitted to MotoStatz\'s trap). Split out of “Other”. On 24 December 2026 the V-Rod Muscle (122 to 119.3 hp), the FTR 1200 S (123 to 120 hp) and the Nightster (90 to 88.5 hp) took their makers\' ratings, and the class went from 0.284 s to 0.273 s (reports/rated_power_2026_12.md section 15).' },
  { name: 'Touring', bias: '+0.029s', status: 'closed', note: 'N=6 · weighted |Δ| 0.180s, 0.05 s above its noise floor. Six matches, so treat it as indicative. The BMW R 1250 RT, on inSella\'s 0-400 m test and BMW\'s 100 kW (its 136 was metric hp), lands within 0.02 s. The ZZR1400 (ZX-14) is scored on four tests since December 2026, two of them Sport Rider\'s, which the simulation runs 0.18 and 0.21 s slow on Kawasaki\'s 139.5 kW without ram air (the catalog had carried the 197 hp ram-air figure). The 2024 Ninja H2 SX SE+ is scored on Cycle World\'s 2018 H2 SX SE test, at that bike\'s 269 kg and 166 hp dyno power, and runs 0.30 s slow with its trap 6 km/h low. The Tracer 9 GT runs on Yamaha\'s own gearbox since December 2026 (it had carried the 847 cc MT-09\'s). Its drag area was 0.312 m², below the naked MT-09\'s; it now has the touring default, 0.507 m², chosen without its test, and lands 0.09 s quick of MotoStatz\'s test at the test\'s 190 km/h trap. It also revs only to the 10,600 rpm where its owner\'s manual starts the red zone (the class rule had given it 11,000). The FJR1300 likewise revs to its manual\'s 9,000 rpm red zone (the rule had given it 9,760), which leaves it 0.30 s slow of Cycle World\'s figures: a truthful limit on a simulation that was already slow. On 24 December 2026 the FJR1300 split into its five-speed (2013-2015) and six-speed (from 2016) versions, 0.25 s slow on Yamaha\'s gearbox, and the GSX-S1000GT, a sport tourer, moved into this class from the 600–1000 cc sport bikes (0.28 s quick).' },
  { name: 'Commuter under 150cc', bias: '−0.248s', status: 'open', note: 'N=9 · weighted |Δ| 0.275s, 0.14 s above its noise floor. An owner timeslip (Grom, 0.38 s quick) and ten Indonesian Racelogic tests of eight catalog bikes: the CBR150R 0.04 s quick, the 2016 Supra GTR 150 0.06 s quick on Otomotif\'s test and the 2019 one 0.23 s quick on GridOto\'s February 2020 test (Astra Honda rated the two 11.6 kW and 12.0 kW, so the catalog carries one entry each, reports/supra_gtr_split_2026_12_16.md), the CB150R StreetFire 0.11 s slow on the mean of Otomotif\'s 2021 test (+0.01) and GridOto\'s 2018 test (+0.20) (the 2021 CB150R and the 2016 Supra with Otomotif\'s dyno power), the 2014 R15 0.29 s quick, the Sonic 150R 0.35 s quick, the Satria F150 FI (the catalog\'s Raider R150 Fi) 0.50 s quick with the 64 kg tester Otomotif names, and the MX King 150 (the catalog\'s Y15ZR) 0.68 s quick on the mean of two Otomotif tests 0.7 s apart. Seven of the tests were added in December 2026; Autofun\'s Racebox tests of the CBR150R, Supra GTR 150 and MX King 150 state no rollout and are not scored (reports/commuter_second_tests_2026_12_16.md). Since December 2026 five of these bikes run on maker documents: the Raider and the Y15ZR on their owner\'s manuals, the CBR150R on Honda Philippines\' manual for the same engine, and the Supra and the Sonic on Astra Honda\'s parts catalogues. The Raider had carried a 600-class supersport cassette and ran 0.69 s slow; the Y15ZR manual gives 115 kg as curb weight, which had been stored as dry. All five then ran quick, so the class bias is not gearing. A split-by-split check found the launch right: the simulation reaches 60 km/h and 100 m within 0.1 s of the printed times and gains its time above 60 km/h. Part of that was the rev limit: Otomotif\'s dyno tests print the Sonic\'s and Supra\'s limiter at 10,300 rpm and the 2021 CBR150R\'s at about 10,600, and Autocar India the R15\'s at 10,000, where the catalog had let them rev to 11,050-11,700. On the measured limiters the class went from 0.281 s to 0.243 s, and the CBR150R\'s top speed matches Honda\'s 135 km/h. The Y15ZR then took its owner\'s manual\'s 10,000 rpm red zone, and the bikes with no printed limit (the Raider, the CB150R and the Grom) 1.15 times their peak-power rpm instead of 1.30, the median of 12 engines under 500 cc with a printed limit: the class went to 0.226 s and its bias from −0.222 s to −0.172 s. Otomotif\'s 2021 test of the CB150R prints its limiter at 10,800 rpm, which took the class to 0.218 s (reports/rev_limits_small_bikes_2026_12.md). The rest of the bias matches what these road tests show on bigger bikes, while the Dragy runs of the same engines (R15 V3, R15 V4) run slightly slow, so no drag or power change is made (reports/commuter_bias_2026_12.md).' },
];

export default function ValidationPage() {
  return (
    <article>
      <header className="mb-12">
        <p className="eyebrow mb-2">Accuracy</p>
        <h1 className="font-display font-bold text-3xl md:text-4xl text-white mb-4 tracking-tight">Benchmark results, December 2026</h1>
        <p className="text-white/70 text-base leading-relaxed mb-5">
          Results of the 15 December 2026 sweep against 319 published tests, weighted by source quality
          (286 matches to catalog bikes): the headline numbers, the bias of each class of bike, and how the
          comparison is made.
        </p>
        <p className="rounded-xl border border-accent/25 bg-accent/5 px-4 py-3 text-base leading-relaxed text-white/85">
          <strong className="font-semibold text-white">In short:</strong> we compare the simulator with real
          timeslips from magazines and instrumented tests. On average it lands within about a quarter of a
          second, and it is neither systematically quick nor slow. Small bikes and two-strokes are the weakest
          spot, and we say so below.
        </p>
        <Link
          href="/validation"
          className="mt-4 inline-flex items-center gap-2 text-brand-accent hover:text-white transition-colors font-mono text-sm"
        >
          Open the interactive accuracy explorer
          <span aria-hidden="true">→</span>
        </Link>
      </header>

      {/* Headline stats */}
      <section className="mb-14">
        <h2 className="font-display font-bold text-2xl text-white mb-6">Overall results (293 matched benchmarks)</h2>
        <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 mb-8">
          {[
            { num: '0.22s', label: 'Weighted |Δ|' },
            { num: '0.180s', label: 'Median |Δ|' },
            { num: '−0.036s', label: 'Weighted bias (sim − real)' },
            { num: '±0.005s', label: 'Top-10 mean error' },
          ].map((s, i) => (
            <div key={i} className="card p-4 border-brand-orange/20 text-center">
              <div className="font-display font-bold text-xl text-brand-orange tabular-nums">{s.num}</div>
              <div className="text-xs text-white/60 mt-1">{s.label}</div>
            </div>
          ))}
        </div>
        <div className="grid grid-cols-2 sm:grid-cols-4 gap-3">
          {[
            { num: '87', label: 'Within ±0.10s' },
            { num: '162', label: 'Within ±0.20s' },
            { num: '256', label: 'Within ±0.50s' },
            { num: '284', label: 'Within ±1.00s' },
          ].map((s, i) => (
            <div key={i} className="card p-4 text-center">
              <div className="font-display font-bold text-xl text-white tabular-nums">{s.num}<span className="text-white/60 text-sm">/293</span></div>
              <div className="text-xs text-white/60 mt-1">{s.label}</div>
            </div>
          ))}
        </div>
      </section>

      {/* Reference baselines */}
      <section className="mb-14">
        <h2 className="font-display font-bold text-2xl text-white mb-4">Reference baselines</h2>
        <p className="text-white/60 text-sm mb-6">
          Three hand-built configurations in <code className="font-mono text-brand-accent break-words">defaults.py</code> anchor the physics.
          CI holds them to four decimals: a code change that moves any of them by 0.0001 s fails, unless it is a
          deliberate accuracy pass backed by a full sweep. They are simulated at sea level, 25 °C and 50 % humidity.
          The targets are the magazines' own tests: Sport Rider of May 2005 for the K5, Sport Rider of March 2007
          for the R1 and Cycle World of June 1999 for the Hayabusa. The simulation runs 0.22 to 0.29 s slower than
          each of them.
        </p>
        <div className="card border-brand-orange/20 overflow-x-auto">
         <div className="min-w-[440px]">
          <div className="grid grid-cols-[1fr_90px_90px_90px] gap-4 px-5 py-3 border-b border-brand-orange/20 bg-white/[0.02] text-xs font-medium text-white/60">
            <div>Bike</div>
            <div className="text-right">Target</div>
            <div className="text-right">Simulated</div>
            <div className="text-right">Δ</div>
          </div>
          {[
            { name: 'GSX-R 1000 K5 (2005)', target: 9.790, sim: 10.080, delta: +0.290 },
            { name: 'YZF-R1 4C8 (2007)', target: 9.860, sim: 10.115, delta: +0.255 },
            { name: 'Hayabusa Gen1 (1999)', target: 9.860, sim: 10.083, delta: +0.223 },
          ].map((b, i) => (
            <div key={i} className="grid grid-cols-[1fr_90px_90px_90px] gap-4 px-5 py-3 border-b border-white/[0.04] last:border-0">
              <div className="font-display font-semibold text-white text-sm">{b.name}</div>
              <div className="text-right font-mono text-white/70 tabular-nums text-sm">{b.target.toFixed(3)}s</div>
              <div className="text-right font-mono text-white tabular-nums text-sm">{b.sim.toFixed(3)}s</div>
              <div className="text-right font-display font-bold tabular-nums text-sm text-brand-accent">
                {b.delta > 0 ? '+' : ''}{b.delta.toFixed(3)}s
              </div>
            </div>
          ))}
         </div>
        </div>
      </section>

      {/* Top 10 */}
      <section className="mb-14">
        <h2 className="font-display font-bold text-2xl text-white mb-4">Top 10 most accurate bikes</h2>
        <p className="text-white/60 text-sm mb-6">
          The 10 smallest errors among published (non-derived) benchmarks, leaving out citations nobody could find in print or online: top-10 mean absolute error ±0.010s.
          Sources: Cycle World, Sport Rider, MotoStatz, inSella and Otomotif. Conditions: race fuel,
          professional rider, ideal strip.
        </p>
        <div className="card border-brand-orange/20 overflow-hidden">
          <div className="hidden md:grid grid-cols-[36px_1fr_100px_100px_90px_130px] gap-3 px-5 py-3 border-b border-brand-orange/20 bg-white/[0.02] text-xs font-medium text-white/60">
            <div>#</div><div>Bike</div><div className="text-right">Target</div>
            <div className="text-right">Simulated</div><div className="text-right">Δ</div><div className="text-right">Source</div>
          </div>
          {TOP10.map(b => {
            const abs = Math.abs(b.delta);
            const color = abs < 0.05 ? 'text-brand-accent' : abs < 0.10 ? 'text-brand-green' : 'text-brand-amber';
            const sign = b.delta > 0 ? '+' : '';
            return (
              <div key={b.rank} className="md:grid md:grid-cols-[36px_1fr_100px_100px_90px_130px] md:gap-3 px-5 py-4 border-b border-white/[0.04] last:border-0 hover:bg-brand-orange/[0.02] transition-colors">
                {/* Mobile */}
                <div className="md:hidden flex justify-between items-start mb-2">
                  <div className="flex gap-2 items-center">
                    <span className="font-bold text-brand-orange font-display">#{b.rank}</span>
                    <span className="font-bold text-white text-sm">{b.name}</span>
                  </div>
                  <span className={`font-display font-bold text-sm tabular-nums ${color}`}>{sign}{b.delta.toFixed(3)}s</span>
                </div>
                <div className="md:hidden grid grid-cols-3 gap-2 text-xs">
                  <div><div className="text-white/60 text-xs">Year</div><div className="text-white/80 font-mono">{b.year}</div></div>
                  <div><div className="text-white/60 text-xs">Target</div><div className="text-white/80 font-mono tabular-nums">{b.target.toFixed(2)}s</div></div>
                  <div><div className="text-white/60 text-xs">Sim</div><div className="text-white/80 font-mono tabular-nums">{b.sim.toFixed(2)}s</div></div>
                </div>
                <div className="md:hidden mt-1.5 text-xs text-white/60">{b.cc} · {b.source}</div>
                {/* Desktop */}
                <div className="hidden md:block font-bold text-brand-orange font-display">{b.rank}</div>
                <div className="hidden md:block">
                  <div className="font-bold text-white text-sm">{b.name}</div>
                  <div className="font-mono text-xs text-white/60">{b.year} · {b.cc}</div>
                </div>
                <div className="hidden md:block text-right font-mono text-white/70 tabular-nums text-sm">{b.target.toFixed(2)}s</div>
                <div className="hidden md:block text-right font-mono text-white tabular-nums text-sm font-semibold">{b.sim.toFixed(2)}s</div>
                <div className={`hidden md:block text-right font-display font-bold tabular-nums text-sm ${color}`}>{sign}{b.delta.toFixed(3)}s</div>
                <div className="hidden md:block text-right text-xs text-white/60 self-center">{b.source}</div>
              </div>
            );
          })}
        </div>
      </section>

      {/* Per-cluster bias */}
      <section className="mb-14">
        <h2 className="font-display font-bold text-2xl text-white mb-4">Per-cluster bias</h2>
        <p className="text-white/60 text-sm mb-6">
          Positive bias means the simulator predicts slower than reality. Clusters follow a cylinder-aware
          16-cluster taxonomy that splits twins, singles and small four-cylinder bikes out of plain
          displacement buckets. A cluster is marked <span className="text-brand-accent">Closed</span> only when its
          weighted bias is inside ±0.05s <em>and</em> its weighted |Δ| is inside 0.30s, so a centred cluster that
          still scatters widely stays <span className="text-brand-amber">Open</span>. Five clusters are closed: the
          two entry classes and the 700–1300 cc cruisers crossed the line in December 2026, when the clutch
          basket's inertia started counting through the primary ratio. That fix made almost every simulation
          0.03 to 0.10 s quicker (most on small bikes), so bike-level misses quoted in the notes below are from
          before it; the class figures are current (reports/clutch_basket_inertia_2026_12.md). The
          small-bike, single and two-stroke clusters are open, with biases of up to a quarter of a second in
          either direction; the known causes are listed under Known limitations below. The old “Other” bucket was
          split by bike type in December 2026: its adventure bikes run about half a second quick and its heavy road
          fours about 0.2 s slow, errors that used to cancel out in one number.
        </p>
        <div className="card border-brand-orange/20 overflow-hidden">
          {CLUSTERS.map((c, i) => (
            <div key={i} className="flex items-center justify-between gap-4 px-5 py-3.5 border-b border-white/[0.04] last:border-0">
              <div className="flex-1">
                <div className="font-display font-semibold text-sm text-white">{c.name}</div>
                <div className="text-xs text-white/60 mt-0.5">{c.note}</div>
              </div>
              <div className="flex items-center gap-3 shrink-0">
                <span className={`font-display font-bold tabular-nums text-sm ${
                  c.status === 'closed' ? 'text-brand-accent' :
                  c.status === 'good' ? 'text-brand-green' : 'text-brand-amber'
                }`}>{c.bias}</span>
                <span className={`px-2 py-0.5 rounded text-xs font-medium ${
                  c.status === 'closed' ? 'bg-brand-accent/10 text-brand-accent' :
                  c.status === 'good' ? 'bg-brand-green/10 text-brand-green' :
                  'bg-brand-amber/10 text-brand-amber'
                }`}>
                  {c.status === 'closed' ? 'Closed' : c.status === 'good' ? 'Good' : 'Open'}
                </span>
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* Methodology */}
      <section className="mb-14">
        <h2 className="font-display font-bold text-2xl text-white mb-4">Methodology</h2>
        <div className="space-y-4 text-white/75 text-base leading-relaxed">
          <p>
            <strong className="text-white">Benchmark sources:</strong> Published magazine timeslips from Cycle World,
            Sport Rider, MCN, Motorcyclist and BikeWale, Indonesian and Italian magazine tests (Otomotif, GridOto,
            inSella), and Indian community strip records from MotoStatz, Facebook drag groups and published drag
            event results. All benchmarks are for a professional rider, race fuel and an ideal strip unless noted
            otherwise. inSella times a standing 400 m, not a quarter mile, with an on-board logger from a standstill,
            so its tests are scored on the simulation&apos;s 400 m time from first motion.
          </p>
          <p>
            <strong className="text-white">Simulation conditions:</strong> Where a source says how its test was run,
            the benchmark is simulated that way. That covers 186 tests so far. Sport Rider tested at a
            2,000 ft track until 2010 and printed its passes corrected to sea level with the NHRA altitude factors,
            so those bikes are simulated at 2,000 ft and the result is multiplied by the same factors; from 2011 it
            ran at lower tracks and printed the pass as run. Cycle World did the same from a 2,600 ft site between
            2008 and 2011. Sport Rider also weighed each test bike with a full tank and ran it on a dyno, so its 127
            tests are simulated at that weight and that rear-wheel power instead of the catalog&apos;s, and so are 21 Cycle World tests whose data panel (or, for the 2018 Ninja H2 SX, web article) prints the bike&apos;s weight and dyno figure. Motorcyclist
            timed its test bikes at Los Angeles County Raceway, about 2,700 ft up, and printed them corrected to
            sea-level standard conditions; its 16 tests are simulated at that altitude, corrected the same way, at the
            magazine&apos;s scale weight. Nine Indonesian tests state the tester&apos;s weight, and eleven give the test bike&apos;s rear-wheel power (ten on Otomotif&apos;s Dynojet), which is used the same way as Sport Rider&apos;s. A speed printed by a drag strip is
            the average over the last 66 ft, and the simulation is read the same way. Every other benchmark is
            simulated on one generic day: sea level (1013.25 hPa), 25 °C, 50 % humidity, no wind, a 75 kg rider and a
            full tank, the conditions the three reference bikes are pinned at. Scored on that generic day throughout,
            the same 293 matches miss by 0.244 s instead of 0.223 s. Bikes use their stock configuration from the
            seeded database, with no per-bike tuning of Cd or μ.
          </p>
          <p>
            <strong className="text-white">Bikes tested more than once:</strong> One magazine pass carries about
            0.15 s of noise of its own: two magazines that weighed and dyno-tested the same bike alike still printed
            times 0.15 s apart on average. So a bike that was timed in separate sessions by measured sources (70 of the 291)
            is scored against the weighted mean of their tests, each simulated under its own conditions, and the same
            pass printed twice counts once. The Target column then shows that mean. The other way round, one
            published test that several catalog variants are scored on (one Aprilia RS 660 pass stands for the RS 660,
            the Factory and the Extrema) counts once in the totals: its weight is split between those bikes.
          </p>
          <p>
            <strong className="text-white">Matching:</strong> Benchmarks are matched to bikes with a word-boundary
            regex to prevent false positives (YZF-R1 ≠ YZF-R15). Year ranges are respected: a 2009 benchmark does not
            match a 2015 model that shares a name but has different internals.
          </p>
          <p>
            <strong className="text-white">Known limitations:</strong> Small bikes are the weakest class, and many
            still carry a known gearing limitation, documented in{' '}
            <a
              href="https://github.com/toto171/MotoQuant.in/blob/main/reports/gearing_experiment_2026_11_10.md"
              className="text-brand-accent underline underline-offset-2"
              rel="noopener"
            >
              the repository
            </a>
            . The other cause is thin data: few instrumented timeslips exist for small bikes and two-strokes, so their
            clusters lean on derived benchmarks with a declared ±0.7 s uncertainty. If you have a Dragy run, upload the
            CSV on the simulator&apos;s My data tab to see your real run against the simulation, and send it in with the
            &ldquo;Submit a timeslip&rdquo; form on GitHub so it can join the benchmark set.
          </p>
          <p>
            <strong className="text-white">Regression testing:</strong> Every change to the physics code runs
            <code className="font-mono text-brand-accent mx-1">scripts/check_baselines.py</code>, which holds the three reference bikes
            to the fourth decimal, and
            <code className="font-mono text-brand-accent mx-1">tests/test_regression_snapshot.py</code>, which re-simulates a
            stratified sample of about 35 catalog bikes against stored results to within 2 ms. The same snapshot
            covers every catalog bike when run with <code className="font-mono text-brand-accent">MOTOQUANT_SLOW_TESTS=1</code>.
          </p>
        </div>
      </section>

      {/* Next */}
      <div className="pt-8 border-t border-brand-orange/10">
        <div className="label-mono mb-4">Next</div>
        <div className="grid sm:grid-cols-2 gap-4">
          <Link href="/docs/getting-started" className="card card-hover block p-4 group">
            <div className="font-display font-bold text-white mb-1 group-hover:text-brand-orange transition-colors">Getting started →</div>
            <div className="text-xs text-white/60">Run your first simulation in under 60 seconds.</div>
          </Link>
          <Link href="/simulator" className="card card-hover block p-4 group">
            <div className="font-display font-bold text-white mb-1 group-hover:text-brand-orange transition-colors">Try the simulator →</div>
            <div className="text-xs text-white/60">534 bikes, free in the browser, no account needed.</div>
          </Link>
        </div>
      </div>
    </article>
  );
}
