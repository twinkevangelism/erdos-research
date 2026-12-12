"use strict";

// Integer inequalities in COVER-SIX.md. Run with Node.js. No dependencies.
const floor = Math.floor, ceil = Math.ceil;
const square = k => floor(k * k / 4);
const H = n => 1 + n * (n - 1) / 2;
const B = n => H(n) + floor((n - 1) / 4);
const tally = {ordinary: 0, refined: 0, conflicts: 0, pairCases: 0};

function requireBound(value, target, label, n, r, p = 0) {
  if (value > target) {
    throw new Error(JSON.stringify({label, n, r, p, value, target}));
  }
}

for (let n = 15; n < 1200; ++n) {
  const target = H(n), intervals = square(n + 1) - 3;
  let sparse = 0;
  for (let d = 2; 2 * d < n; ++d)
    sparse += square(ceil(n / d) + 1) - 3;
  for (let r = 2; 6 * r <= n; ++r) {
    const q = n - r, K = ceil(q / 2), T0 = square(r);
    const g = k => square(n - k + 2) + r * (k - 1);
    const I = k => Math.max((r + 1) * q, g(k));
    let restricted = 0;
    for (let d = 2; 2 * d < n; ++d) {
      const t = ceil(n / d);
      const u = Math.min(floor((t + 1) / 2), ceil((r - 1) / d) + 1);
      restricted += Math.min(square(t + 1) - 3, u * (t - u + 1));
    }

    // A middle conflict and a near-layer row.
    if (r >= 6) {
      const J = Math.min(B(3 * r - 4), T0 + 16 * (3 * r - 6));
      const span = ceil((n - 4 * r + 12) / 2);
      for (const s of [span, q]) {
        const bound = sparse + I(s) + T0 + 2 * (s - 1) + J + 2 + r + 1;
        requireBound(bound, target, "conflict", n, r);
      }
      ++tally.conflicts;
    }

    const J = r === 2 ? 0 : B(2 * r - 2);
    const combined = Math.max(
      sparse + square(n + 1) + T0,
      sparse + I(K) + K * (r - 1),
      restricted + 2 * q * r
    );
    const base = combined + J + 2;
    if (base + n - 1 <= target) {
      ++tally.ordinary;
      continue;
    }
    requireBound(base + r + 1, target, "few pairs", n, r);
    ++tally.refined;
    for (let p = r + 2; p < n; ++p) {
      ++tally.pairCases;
      const inside = p > ceil(n / 2)
        ? Math.min(intervals, (n - p) * (p + 1) + square(n - p + 2))
        : intervals;
      requireBound(sparse + inside + T0 + 2 + p, target, "inner hub", n, r, p);
      const outside = Math.min(intervals, r * (q + 1) + square(n - p + 2));
      for (let k = 1; k <= q; ++k) {
        const bound = (k > K ? restricted : sparse) + Math.min(outside, I(k))
          + Math.max(T0, k * (r - 1)) + J + 2 + p;
        requireBound(bound, target, "outer hub", n, r, p);
      }
    }
  }
}
console.log(tally);
