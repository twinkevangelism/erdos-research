"""Pair bounds in BONUS.md. Only small integer arithmetic, no solver."""
from functools import lru_cache
from math import gcd


@lru_cache(maxsize=None)
def _phi(d):
    return sum(gcd(i, d) == 1 for i in range(1, d + 1))


@lru_cache(maxsize=None)
def _prefix(q):
    # F_q(u), for 0 <= u <= 12.
    result = [0]
    for i in range(1, 13):
        result.append(result[-1] + (gcd(i, q) == 1))
    return tuple(result)


@lru_cache(maxsize=None)
def _states(g):
    """Return one (inside sites, missing labels, active sources) per downset."""
    div = [d for d in range(1, g + 1) if g % d == 0]
    parents = {d: [d // p for p in div if d % p == 0 and p > 1
                   and _phi(p) == p - 1] for d in div}
    out = {1: 0}
    result = []

    def visit(i, sites, missing):
        if i == len(div):
            result.append((sites, missing, tuple((q, t) for q, t in out.items() if t)))
            return
        d = div[i]
        below = parents[d]
        allowed = all(q in out for q in below)
        visit(i + 1, sites, missing + (allowed and len(below) >= 2))
        if allowed:
            out[d] = 0
            for q in below:
                out[q] += 1
            visit(i + 1, sites + _phi(d), missing)
            for q in below:
                out[q] -= 1
            del out[d]

    visit(1, 2, 0)
    return tuple(result)


@lru_cache(maxsize=None)
def _prefix_cost(q, cap, length):
    f = _prefix(q)
    return min(f[u] + f[length - u]
               for u in range(max(0, length - cap), min(cap, length) + 1))


@lru_cache(maxsize=8)
def table(n, v=2):
    """Return [cap][gap] for 1..12 and 1..n-1. Index zero is unused.

    Each bucket must use w >= v ground points and every row must have
    size >= v. Use the default v=2 if enforcing neither extra condition.
    The upper bound on the bucket's capped defect sum is w + table(n,v)[cap][gap].
    """
    if not 2 <= v <= n <= 805:
        raise ValueError("need 2 <= v <= n <= 805")
    ans = [[0] * n for _ in range(13)]
    for g in range(1, n):
        # A source q uses spacing g/q. Both sides together have at most
        # this many q-grid positions before the cap is applied.
        spans = {q: (n - 1 - g) // (g // q) for q in range(1, g) if g % q == 0}
        states = _states(g)
        for k in range(1, 13):
            lengths = {q: min(2 * k, s) for q, s in spans.items()}
            costs = {q: _prefix_cost(q, k, b) for q, b in lengths.items()}
            best = -max(2, v - k)
            for sites, missing, active in states:
                gross = k * missing
                occupied = sites
                for q, t in active:
                    gross += t * lengths[q]
                    occupied += costs[q]
                best = max(best, gross - max(occupied, v - k + 1))
            ans[k][g] = best
    return tuple(tuple(row) for row in ans)


if __name__ == "__main__":
    for n in (100, 300, 500, 805):
        a = table(n)
        count = sum(len(_states(g)) for g in range(1, n))
        print("n", n, "downsets", count, "maxima for K=1..12",
              [max(row[1:]) for row in a[1:]])
