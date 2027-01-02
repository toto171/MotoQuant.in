import Link from 'next/link';
import SiteNav from '../../components/SiteNav';
import SiteFooter from '../../components/SiteFooter';
import { Reveal } from '../../components/Reveal';
import ScoreboardDigits from '../../components/ScoreboardDigits';
import { OG_IMAGE } from '../StructuredData';

export const metadata = {
  title: { absolute: 'Whitepaper: the physics behind MotoQuant' },
  description:
    'How the MotoQuant quarter-mile simulator works: 15 sub-models, RK4 integration at 1 ms, and validation against 338 published tests weighted by source quality.',
  alternates: { canonical: 'https://motoquant.in/whitepaper' },
  keywords: [
    'motoquant whitepaper',
    'motorcycle physics engine whitepaper',
    'motorcycle quarter mile calculator',
    'rk4 motorcycle simulation',
    '15 sub-model drag simulator',
    'motorcycle drag racing physics paper',
  ],
  openGraph: {
    title: 'Whitepaper: the physics behind MotoQuant',
    description:
      '15 sub-models integrated with RK4 at 1 ms, a cylinder-aware 16-cluster taxonomy, and validation weighted by source quality. CI holds the reference bikes to four decimals.',
    url: 'https://motoquant.in/whitepaper',
    type: 'article',
    images: [OG_IMAGE],
  },
};

const ABSTRACT = `MotoQuant predicts motorcycle quarter-mile drag-racing elapsed times from first principles. The model couples 15 independent sub-models through a fixed-step fourth-order Runge–Kutta integrator running at one-millisecond resolution: engine torque (Willans friction), rear-tyre grip with load sensitivity and thermal evolution, gear-shift and clutch slip dynamics, weight transfer and rider centre-of-gravity shift, aerodynamic drag with per-bike Cd × A, environmental conditions (density altitude, surface μ, ambient temp), and parasitic loss budget. In the 15 December 2026 sweep the model is checked against 338 published standing-start tests, weighted by source quality (309 matches to catalog bikes), across a cylinder-aware 16-cluster taxonomy, each simulated under the test conditions its source states. Overall weighted bias is −0.073 s and the weighted mean absolute error is 0.22 s. Litre sport bikes, where most benchmarks come from instrumented magazine tests, are off by 0.19 to 0.22 s on average (weighted); across the ten cleanest validated runs the mean absolute error is ±0.004 s. CI holds three reference baselines (GSX-R 1000 K5, YZF-R1 4C8 and Suzuki Hayabusa Gen1) exactly to the fourth decimal place; they move only in a deliberate accuracy pass backed by a full sweep.`;

const SECTIONS = [
  {
    id: 'introduction',
    n: '1',
    title: 'Introduction',
    body: [
      'Motorcycle drag racing in India has grown fast at Aamby Valley (Lonavala, Maharashtra), MMRT Chennai, the Buddh International Circuit, Kari Motor Speedway (Coimbatore), and the Hyderabad strips. The community has outgrown the available tooling: spreadsheet calculators that treat power-to-weight as the sole input, regression-based estimators trained on limited international data, and per-bike rules of thumb that fail to generalise across mass, aero, gearing, traction, and venue conditions.',
      'MotoQuant is built to fill that gap: an open simulator that anyone can audit, in which every coefficient traces back to a physical measurement rather than a fitted curve. This paper sets out the architecture, the validation method, and the remaining error we benchmark every release against.',
    ],
  },
  {
    id: 'architecture',
    n: '2',
    title: 'Architecture',
    body: [
      'The simulator is a fixed-step fourth-order Runge–Kutta integrator over the bike state vector ⟨x, v, ω_e, T_tire, T_clutch, gear⟩. Each timestep evaluates 15 coupled sub-models that share state through the bike configuration. The integration step is fixed at dt = 1 ms; an adaptive step-size variant is available for clutch-slip-dominated regions where the engine RPM derivative changes faster than the tyre temperature derivative.',
    ],
    list: {
      title: 'The 15 sub-models',
      items: [
        'engine: 3D torque curve (Willans friction model), peak-power and peak-torque RPM, redline, idle, two-stroke expansion-chamber resonance for piston-port engines',
        'forced_induction: turbo, supercharger, nitrous; boost ramp, mechanical loss, injection windows',
        'drivetrain: gear ratios, primary/final drive, clutch slip ratio, shift time',
        'clutch: basket inertia, slipper-clutch ramp, engagement RPM and curve, lockup transition',
        'chain: drive efficiency, sprocket geometry, chain pitch (428 / 520 / 525 / 530)',
        'tire: peak friction coefficient with load sensitivity, tread temperature (heat balance and optimum window), pressure from temperature and track preparation; longitudinal slip read off the rising branch of the Pacejka Magic Formula curve with a relaxation length, which sets the wheel and engine speed and the power lost in the contact patch',
        'aero: drag coefficient × frontal area per-bike (Cd × A from 0.20 to 0.60 m² across the catalog)',
        'weight_transfer: longitudinal load shift, front/rear normal force, traction limit',
        'rider_dynamics: centre-of-gravity shift on launch and during run, tucked / sit-up Cd × A transition',
        'staging: staged-position rollout (~1 ft), reaction-time floor, two-step launch RPM',
        'environmental: air density ρ, density altitude, ambient and track temp, wind, surface grip',
        'braking: μ-limited deceleration, brake bias, fade (used for shutdown after the 402 m line)',
        'wheelie: front-wheel lift detection, wheelie-bar logic for drag-prep builds, and one launch-control constant (0.80 of the wheelie ceiling held while the launch clutch slips)',
        'parasitic: alternator, oil pump, water pump, valvetrain power draw',
        'rolling_resistance: Crr per surface and pressure',
      ],
    },
  },
  {
    id: 'category-profiles',
    n: '3',
    title: 'Category-flavoured physics',
    body: [
      'A single set of physics constants would either over-tune for litre-class superbikes (which dominate published benchmarks) or under-tune for small-cc commuters where engine inertia, basket inertia, and chassis fluid mass are systematically smaller. Every catalog bike is auto-tagged into one of a cylinder-aware 16-cluster taxonomy (litre_sport_195p, litre_sport_600_1000, sport_twin_600_1300, mid_twin_500_700, mid_twin_300_500, single_300_500, small_i4_screamer, entry_200_300, entry_150_200, two_stroke, cruiser_1300p, adventure, touring, cruiser_700_1300, big_road_1100p, commuter_sub150, plus an other fallback), with per-cluster knobs for over-clutching factor, engine-deceleration limit, parasitic loss multiplier, and launch RPM floor. The July 2026 revision split twins, singles, and small-cc I4 screamers out of the original displacement-only buckets, after the sweep showed sport twins simming ~0.2 s fast and small-cc I4s ~1.1 s slow. It then re-centred every cluster against the full weighted corpus. In December 2026 the old catch-all “other” cluster was split by bike type, because its residuals cancelled out: adventure bikes simulate about half a second quick while heavy road fours simulate about 0.2 s slow. The new classes keep the old knobs until they are retuned on sourced gearing data.',
      'The dispatch is backward compatible: bikes built before the taxonomy existed reproduce their pre-April-30 results bit-exactly through an "unknown" profile that keeps the legacy code path. Our three reference baselines (K5, R1, Hayabusa) drifted by 0.0000 s over the whole taxonomy roll-out.',
    ],
  },
  {
    id: 'validation',
    n: '4',
    title: 'Validation methodology',
    body: [
      'The 15 December 2026 sweep benchmarks against 338 published standing-start elapsed times (309 matched to a catalog bike) where the bike, year range, and venue conditions are unambiguous. Most are quarter-mile times; inSella\'s Italian road tests time a standing 400 m from rest, and the sim is scored over the same 400 m from first motion, as it is for the Italian and Japanese print tests that time 400 m. An automated review holds 10 further matches: estimates, owner runs and citations nobody can find in print or online whose time or finish-line speed is more than 3.5 robust standard deviations from what the measured tests show for that power-to-weight ratio, beyond the uncertainty of that fit, or whose time and speed the same source also gives for a different bike. Seven more sit within the fit\'s own uncertainty of that cut (about a third of a standard deviation) and are scored at the probability that they pass, between 0.14 and 0.98 of their source weight, so that a correction to unrelated bikes that nudges the fit no longer flips them in or out (reports/benchmark_review_stability_2026_12.md). It also holds one measured test that sits more than five group spreads from the other measured tests of the same engine, each bike simulated (OtoRider\'s 19.6 s MT-15, 1.5 s from the five others; reports/platform_outliers_2026_12.md). Each source is graded by quality and weighted by grade:',
    ],
    list: {
      title: 'Source-quality weights',
      items: [
        'instrumented (Cycle World, Sport Rider, Motorcyclist with timeslip photo): weight 1.0',
        'magazine (MCN, RideApart, BikeWale published article): weight 0.7',
        'aggregator (FastestLaps, MotoStatz): weight 0.5',
        'forum or unverified timeslip: weight 0.3',
        'unknown / single-source: weight 0.5',
        'derived (0–100 km/h × 1.6 multiplier with declared ±0.7 s): weight 0.1',
      ],
    },
    extra: [
      'Per-cluster bias and weighted MAE are reported with N (sample size), so you can judge which clusters are statistically meaningful. Derived benchmarks (mostly Indian small-cc entries) carry a declared ±0.7 s uncertainty and are down-weighted to 0.1 for that reason.',
    ],
  },
  {
    id: 'results',
    n: '5',
    title: 'Results',
    table: {
      head: ['Cluster', 'N', 'Weighted bias', 'Weighted |Δ|'],
      rows: [
        ['Litre Sport ≥195 hp',          '24',  '−0.117 s', '0.187 s'],
        ['Litre Sport 600–1000 (I4/I3)', '81',  '+0.005 s', '0.175 s'],
        ['Sport Twin 600–1300',          '51',  '−0.029 s', '0.141 s'],
        ['Mid-Twin 500–700',             '11',  '−0.149 s', '0.365 s'],
        ['Mid-Twin 300–500',             '14',  '−0.209 s', '0.319 s'],
        ['Single 300–500',               '26',  '−0.125 s', '0.364 s'],
        ['Entry 200–300',                '17',  '−0.181 s', '0.255 s'],
        ['Entry 150–200',                '13',  '−0.122 s', '0.348 s'],
        ['Small-cc I4 screamer',         '2',   '−0.171 s', '0.310 s'],
        ['Two-stroke',                   '9',   '−0.117 s', '0.199 s'],
        ['Cruiser 1300+',                '4',   '−0.189 s', '0.189 s'],
        ['Adventure 700+',               '19',  '−0.166 s', '0.239 s'],
        ['Big-bore road 1100+',          '11',  '+0.059 s', '0.177 s'],
        ['Cruiser 700–1300',             '12',  '−0.009 s', '0.267 s'],
        ['Touring',                      '6',   '+0.033 s', '0.174 s'],
        ['Commuter <150',                '9',   '−0.314 s', '0.318 s'],
        ['All clusters · weighted',      '309', '−0.073 s', '0.22 s'],
      ],
    },
    body: [
      'The most accurate of the larger clusters are the sport twins (−0.029 s weighted bias, 0.141 s weighted MAE over 51 matches) and the 600–1000 cc fours and triples (+0.005 s, 0.175 s over 81). The 200–300 cc entry bikes, at 0.165 s until the measured tests of 24 December 2026 replaced their estimates, are at 0.255 s over 17 (reports/duet_measured_tests_2026_12.md, reports/duet_measured_tests_2027_01.md; Honda\'s corrected rating for the 2017 CBR250RR, reports/rated_power_2026_12.md section 18). The 195 hp and up group (−0.117 s, 0.187 s over 24) is wider since its Cycle World rows became the printed tests (December 2026), and since the Cycle World citations that are in neither print nor a readable web copy were downweighted or, where one figure was given for two different bikes, held: the 2019–2022 Cycle World tests run 0.3 to 0.57 s slower than the sim with the trap speed close, and nothing printed says how they were timed; Sport Rider\'s 2015–2016 superbike tests run 0.13 to 0.32 s slower than the sim as well. All three sit within the spread that one magazine shows between its own tests of the same model: in Sport Rider the Honda CBR1000RR ran 9.73 s in 2008, 10.20 s in 2012 and 10.33 s in 2014. Across the ten cleanest validated runs the mean absolute error is ±0.004 s. Overall weighted bias is −0.073 s, so the model runs slightly quick on average (on the tests other than the road-logger sources that run slower than the sim past 100 m, inSella and the Indonesian and Indian logger tests, the bias is +0.005 s), and 172 of the 309 matched benchmarks fall within ±0.20 s (94 within ±0.10 s, 53 within ±0.05 s). Where a source states how its test was run (199 tests: the track altitude and altitude correction of Sport Rider and Cycle World, the tester\'s weight in nine Indonesian tests and the test bike\'s dyno power in eleven, for 127 Sport Rider tests and 27 Cycle World tests the test bike\'s own scale weight and dyno power, or the dyno power alone where the printed weight cannot be used, and for 16 Motorcyclist tests at Los Angeles County Raceway the track altitude, sea-level correction and scale weight), the bike is simulated that way; scored on one generic sea-level day with the catalog\'s bike instead, every match together gives 0.260 s. A bike that was timed in separate sessions is scored against the weighted mean of its tests, because one pass carries about 0.2 s of noise of its own (0.21 s over the 162 pairs of measured tests of one bike) (reports/noise_floor_2026_12.md). The rest of the error has two sources. One is benchmark quality: the small-cc clusters include derived benchmarks with a declared ±0.7 s uncertainty, and two instrumented tests of the same 157 cc engine differ by 2.3 s (the slower one is now held as an outlier of its engine). The other is the model and its catalog data: big-bore road bikes run about 0.07 s slow, adventure bikes and big cruisers about 0.2 s quick, and upright 300–700 cc twins and singles miss both ways (inSella\'s standing 400 m tests of the Benelli 480s, the Rebel 480 and the SR400 run 0.6 to 1.2 s quick, and over the 400 to 1000 m that follow the sim was 0.81 s quick on average across that batch of tests before the December 2026 rev-limit change, which points at drag or power at speed on upright bikes; Otomotif\'s Racelogic tests of the Rebel 480, Z800, Himalayan 411 and Interceptor 648 print times up to 0.4 s quicker than inSella\'s tests of the same bikes), and many small bikes still run a generic primary gear ratio (reports/gearing_experiment_2026_11_10.md).',
    ],
  },
  {
    id: 'baselines',
    n: '6',
    title: 'Reference baselines',
    body: [
      'Three bikes are reference baselines. The test suite requires each one to reproduce exactly, to the fourth decimal place, on every commit:',
    ],
    table: {
      head: ['Bike', 'Year', 'Power', 'Reference ET', 'Δ (current)'],
      rows: [
        ['Suzuki GSX-R 1000 K5',  '2005', '178 hp', '10.0798 s', '±0.0000 s'],
        ['Yamaha YZF-R1 4C8',     '2007', '180 hp', '10.1155 s', '±0.0000 s'],
        ['Suzuki Hayabusa Gen1',  '1999', '197 hp', '10.0834 s', '±0.0000 s'],
      ],
    },
    body2: [
      'These baselines were last re-pinned on 5 November 2026 by the 2026-10/11 accuracy epoch, which moved them from 9.9331 / 10.1436 / 10.3633 s with a full weighted sweep as evidence (since that epoch, ET is timed from the 1-ft rollout beam, as at a drag strip). Between deliberate passes like that one they do not move. A golden-file regression test over the full catalog backs them up, and a change of a ten-thousandth of a second in any of the three fails CI.',
    ],
  },
  {
    id: 'reproducibility',
    n: '7',
    title: 'Reproducibility',
    body: [
      'MotoQuant is open to external audit. The simulator code, all sub-model coefficients, the 569-bike catalog, the 507-part library, and every venue\'s seasonal weather profile are inspectable. Every parts ROI calculation is deterministic for a given bike configuration and venue conditions. We publish:',
    ],
    list: {
      title: '',
      items: [
        'reports/ directory with full validation sweeps (JSON + Markdown summaries), one report per release',
        'tests/: about 6,200 tests covering catalog integrity, physics, API, and silent-failure detection across all 569 bikes',
        '/docs/validation: the complete benchmark table with per-bike sources',
        '/validation: the interactive real-vs-simulated accuracy explorer',
        'CLAUDE.md: the project diary, with every design decision and trade-off recorded chronologically',
      ],
    },
    extra: [
      'External calibration is supported through the Phase 3 import pipeline. The hosted service accepts Dragy GPS logs (CSV / JSON / VBO) and dyno sheets (DynoJet, generic metric, MoTeC) with full SAE J1349 atmospheric correction, and overlays each real run against the simulation split by split. The offline engine toolchain also parses ECU logs (Woolich Racing, Power Commander PC-Link, MoTeC i2) and includes an auto-calibrator that fits Cd and μ-peak jointly via differential evolution followed by Nelder–Mead refinement.',
    ],
  },
  {
    id: 'limitations',
    n: '8',
    title: 'Known limitations',
    body: [
      'The two-stroke cluster carries a −0.152 s weighted bias and a 0.212 s weighted |Δ|. In December 2026 its synthetic curve first lost a 1.10 power factor that had matched elapsed times by making more power at the wheel than the maker claims at the crank (reports/two_stroke_power_2026_12.md), which left the cluster slow and pointed at a powerband with too little area. The curve was then rebuilt to pass through both of the maker\'s rated points, torque and power, with an exhaust-valve band set from a top-gear roll-on and a top speed measured on an Aprilia RS250 rather than from any standing-start time, and the cluster went from 0.591 s to 0.212 s (reports/two_stroke_band_2026_12.md). Its rows now trap 3 to 11 km/h high, which is unsourced drag areas and period power claims, row by row. The Indian and Indonesian entry cluster (entry-150-200) has the largest weighted |Δ| of any cluster with more than two benchmarks, 0.560 s, with a bias of −0.324 s. Its instrumented rows miss in both directions: two tests of the same 155 cc engine differ by 2 s. In December 2026 the bikes with no gearing document stopped borrowing a litre-class primary reduction (1.85–1.9 on 150 cc singles whose documented siblings run 2.8–3.7) and take the median primary of the documented gearboxes in their band; that removed most of a slow bias that had been hiding a fast one, and the small-engine power uplift came down from 1.13 to 1.05 to match. Closing the rest needs per-bike Dragy / VBox-measured stock data and gearing documents for the benchmarked small bikes (reports/noise_floor_2026_12.md, section 8).',
      'The cruiser 1300+ cluster has only N=5 and the small-cc I4 screamer cluster only N=2, too few for statistically meaningful conclusions. The Apache RTR 200 4V is a documented outlier: the simulator gives 18.95 s against an instrumented 18.1 s, a 0.85 s miss on a high-confidence row; we have not adjusted the model on the strength of one data point.',
    ],
  },
  {
    id: 'roadmap',
    n: '9',
    title: 'Roadmap',
    body: [
      'Three open work items, in priority order: (1) instrumented Dragy or VBOX timeslips for small bikes and two-strokes, to replace derived benchmark entries; (2) sourced primary gear ratios for small bikes, applied together with a re-tune of the small-bike launch and drivetrain losses, because applying the sourced gearing alone made the weighted error worse (reports/gearing_experiment_2026_11_10.md); (3) a launch model fitted to measured 60-ft times.',
      'Timeslips reach the project through the "Submit a timeslip" form on GitHub. A maintainer reviews each one before it joins the benchmark set, and every accepted instrumented run tightens the weighted sweep.',
    ],
  },
  {
    id: 'citation',
    n: '10',
    title: 'Citation',
    body: [
      'If you reference this whitepaper or use MotoQuant results in your own analysis, cite it as:',
    ],
    citation: 'Singh, R. & Desai, A. (2026). MotoQuant: A first-principles drag-racing physics engine for motorcycles. Pune, India. https://motoquant.in/whitepaper',
  },
];

function Section({ s }) {
  return (
    <section id={s.id} className="scroll-mt-24 mb-16">
      <div className="flex items-baseline gap-4 mb-5">
        <span className="font-mono text-white/60 text-sm tabular-nums">§{s.n}</span>
        <h2 className="font-display font-bold text-2xl md:text-3xl tracking-tight text-white">
          {s.title}
        </h2>
      </div>
      {s.body && s.body.map((p, i) => (
        <p key={`b${i}`} className="text-white/75 leading-relaxed mb-4">
          {p}
        </p>
      ))}
      {s.list && (
        <div className="card my-6 p-5">
          {s.list.title && (
            <div className="mb-3 text-sm font-semibold text-white/80">
              {s.list.title}
            </div>
          )}
          <ul className="space-y-2 text-sm text-white/65 leading-relaxed">
            {s.list.items.map((item, i) => (
              <li key={i} className="flex gap-3">
                <span className="text-white/60 shrink-0">›</span>
                <span>{item}</span>
              </li>
            ))}
          </ul>
        </div>
      )}
      {s.table && (
        <div className="card my-6 p-0 overflow-hidden">
          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead>
                <tr className="bg-white/[0.03] border-b border-white/10">
                  {s.table.head.map((h, i) => (
                    <th
                      key={i}
                      className="text-left px-4 py-3 text-xs font-medium text-white/60 whitespace-nowrap"
                    >
                      {h}
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {s.table.rows.map((row, i) => {
                  const isOverall = row[0]?.includes?.('All clusters');
                  return (
                    <tr
                      key={i}
                      className={[
                        'border-b border-white/5 last:border-0',
                        isOverall ? 'bg-white/[0.04]' : '',
                      ].join(' ')}
                    >
                      {row.map((cell, j) => (
                        <td
                          key={j}
                          className={[
                            'px-4 py-3 whitespace-nowrap',
                            j === 0 ? 'text-white/85' : 'text-white/65 font-mono tabular-nums',
                            isOverall ? 'font-semibold text-white' : '',
                          ].join(' ')}
                        >
                          {cell}
                        </td>
                      ))}
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        </div>
      )}
      {s.body2 && s.body2.map((p, i) => (
        <p key={`b2${i}`} className="text-white/75 leading-relaxed mb-4">
          {p}
        </p>
      ))}
      {s.extra && s.extra.map((p, i) => (
        <p key={`e${i}`} className="text-white/75 leading-relaxed mb-4">
          {p}
        </p>
      ))}
      {s.citation && (
        <pre className="card my-4 p-5 text-sm font-mono text-white/75 whitespace-pre-wrap break-words leading-relaxed">
          {s.citation}
        </pre>
      )}
    </section>
  );
}

export default function WhitepaperPage() {
  return (
    <div className="min-h-screen bg-asphalt-0 text-white">
      <SiteNav />

      <main id="main" className="pt-32 pb-20 px-6">
        <article className="max-w-4xl mx-auto">
          {/* Cover */}
          <Reveal>
          <div className="mb-16 pb-12">
            <div className="text-sm text-white/60 mb-4">
              Whitepaper · Version 1.0 · April 30, 2026 · validation data: November 2026 sweep
            </div>
            <h1 className="font-display font-bold text-4xl sm:text-5xl lg:text-6xl tracking-tight text-white mb-6">
              MotoQuant:<br />A first-principles drag-racing <span className="text-accent">physics engine</span> for motorcycles
            </h1>
            <p className="text-white/65 text-base mb-2">
              Ritwik Singh &nbsp;·&nbsp; Arya Desai
            </p>
            <p className="text-white/60 text-sm font-mono">
              MotoQuant &middot; Pune, India &middot;{' '}
              <a href="mailto:motoquant@gmail.com" className="text-white/70 hover:text-white transition-colors">
                motoquant@gmail.com
              </a>
            </p>

            {/* Top-level stats — timing-board tiles, regenerated from the
                24 December 2026 sweep (reports/acc_final_2027_01_02_gearing_ratings.json): 329 benchmarks,
                300 matches, weighted bias −0.049 s. Same corpus as /features and
                /docs/validation. */}
            <div className="mt-10 grid grid-cols-2 sm:grid-cols-4 gap-3">
              {[
                { seg: '15', label: 'Sub-models' },
                { seg: '541', label: 'Catalog bikes' },
                { seg: '290', label: 'Weighted benchmarks' },
                { seg: '−0.073', post: 's', label: 'Weighted bias' },
              ].map(t => (
                <div key={t.label} className="card p-4">
                  <div className="flex items-end justify-center gap-1">
                    {t.pre && <span className="font-mono text-sm text-white/60 mb-0.5">{t.pre}</span>}
                    <ScoreboardDigits value={t.seg} h={24} label={`${t.pre || ''}${t.seg}${t.post || ''}`} />
                    {t.post && <span className="font-mono text-sm text-white/60 mb-0.5">{t.post}</span>}
                  </div>
                  <div className="label-mono mt-2 text-center">{t.label}</div>
                </div>
              ))}
            </div>
            <div className="centerline mt-12" aria-hidden="true" />
          </div>
          </Reveal>

          {/* Abstract */}
          <section id="abstract" className="mb-16 scroll-mt-24">
            <p className="mb-6 rounded-xl border border-accent/25 bg-accent/5 px-4 py-3 text-base leading-relaxed text-white/85">
              <strong className="font-semibold text-white">In short:</strong> MotoQuant predicts a motorcycle&apos;s
              quarter-mile time from physics, not from a fitted curve. This paper explains how it works, how we
              check it against 311 published results, and where it is still weak.
            </p>
            <h2 className="mb-3 font-display text-xl font-semibold text-white">Abstract</h2>
            <p className="text-white/75 leading-relaxed text-base border-l-2 border-accent/60 pl-5">
              {ABSTRACT}
            </p>
          </section>

          {/* Table of contents */}
          <nav id="toc" className="mb-16 scroll-mt-24">
            <h2 className="mb-3 font-display text-xl font-semibold text-white">Contents</h2>
            <ol className="space-y-2 columns-1 sm:columns-2 gap-x-10">
              {SECTIONS.map(s => (
                <li key={s.id} className="flex items-baseline gap-3 break-inside-avoid">
                  <span className="font-mono text-white/60 text-sm tabular-nums">§{s.n}</span>
                  <a
                    href={`#${s.id}`}
                    className="text-white/75 hover:text-white transition-colors text-sm"
                  >
                    {s.title}
                  </a>
                </li>
              ))}
            </ol>
          </nav>

          {/* Sections */}
          {SECTIONS.map(s => <Section key={s.id} s={s} />)}

          {/* Footer / next steps */}
          <div className="mt-20 pt-10 border-t border-white/5">
            <h2 className="mb-3 font-display text-xl font-semibold text-white">Continue reading</h2>
            <div className="grid sm:grid-cols-3 gap-4">
              <Link href="/docs/physics" className="group card card-hover p-5">
                <div className="font-display font-semibold text-white group-hover:text-accent transition-colors">
                  How the physics works →
                </div>
                <div className="text-sm text-white/65 mt-1">Each sub-model in detail.</div>
              </Link>
              <Link href="/docs/validation" className="group card card-hover p-5">
                <div className="font-display font-semibold text-white group-hover:text-accent transition-colors">
                  Accuracy data →
                </div>
                <div className="text-sm text-white/65 mt-1">Per-bike benchmark table.</div>
              </Link>
              <Link href="/simulator" className="group card card-hover border-accent/40 p-5">
                <div className="font-display font-semibold text-accent">Open the simulator →</div>
                <div className="text-sm text-white/65 mt-1">Try the engine yourself.</div>
              </Link>
            </div>
          </div>
        </article>
      </main>

      <SiteFooter />
    </div>
  );
}
