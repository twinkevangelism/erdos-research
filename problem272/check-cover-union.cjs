"use strict";

// Arithmetic for COVER-UNION.md. Run with Node.js. No dependencies.
const floor = Math.floor, ceil = Math.ceil;
const square = k => floor(k * k / 4);
const pairs = k => k * (k - 1) / 2;
const B = k => 1 + pairs(k) + floor((k - 1) / 4);
const tally = {ordinary: 0, refined: 0, pairCases: 0};

function requireBound(value, target, label, n, r, p = 0) {
  if (value > target)
    throw new Error(JSON.stringify({label, n, r, p, value, target}));
}

for (let n = 15; n < 2400; ++n) {
  const target = 1 + pairs(n), intervals = square(n + 1) - 3;
  let sparse = 0;
  for (let d = 2; 2 * d < n; ++d)
    sparse += square(ceil(n / d) + 1) - 3;
  for (let r = 3; 8 * r <= n; ++r) {
    const q = n - r, J = B(3 * r - 3 - (q % 2 === 0 ? 1 : 0));
    const joint = Math.max(square(n + 1), (r + 1) * q + (q - 1) * r);
    const base = sparse + joint + pairs(r) + J + r;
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
      requireBound(sparse + inside + pairs(r) + r + p, target, "inner hub", n, r, p);
      const outside = Math.min(intervals, r * (q + 1) + square(n - p + 2));
      for (let k = 1; k <= q; ++k) {
        const span = Math.max((r + 1) * q, square(n - k + 2) + r * (k - 1));
        const bound = sparse + Math.min(outside, span)
          + pairs(r) + (k - 1) * r + J + r + p;
        requireBound(bound, target, "outer hub", n, r, p);
      }
    }
  }
}
console.log(tally);
