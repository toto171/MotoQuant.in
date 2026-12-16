// The "10 closest matches" table on the landing page and /docs/validation,
// computed from the sweep data (app/validation/accuracy_data.json) at build
// time: the ten smallest differences between the simulated and the published
// time, among benchmarks that are not derived estimates or unverified
// citations. The table used to be typed by hand and fell behind the sweep
// more than once; computed here, it follows every regenerated sweep.
// scripts/audit_headline_stats.py computes the same mean for the
// "average error, 10 best" figures the pages quote in text.
//
// It imports nothing, so scripts/lib.test.mjs can load it from source.

export const TOP_TEN_EXCLUDED = ['derived', 'unverified'];

export function topTen(data, n = 10) {
  return data.bikes
    .filter((b) => !TOP_TEN_EXCLUDED.includes(b.quality))
    .slice()
    .sort((a, b) => a.abs_delta - b.abs_delta)
    .slice(0, n)
    .map((b, i) => ({
      rank: i + 1,
      name: `${b.make} ${b.model}`,
      year: b.year,
      cc: `${b.disp_cc} cc`,
      target: b.real_et,
      sim: b.sim_et,
      delta: b.delta,
      source: b.source,
    }));
}

// Mean absolute difference of the rows topTen() returns, in seconds.
export function topTenMean(rows) {
  if (!rows.length) return 0;
  return rows.reduce((s, r) => s + Math.abs(r.delta), 0) / rows.length;
}
