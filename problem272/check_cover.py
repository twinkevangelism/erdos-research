"""Verify the elementary small cases in COVER.md. No third-party packages."""

from math import comb


def B(n):
    return 1 + comb(n, 2) + (n - 1) // 4


def check(n, r, sparse):
    q = n - r
    target = comb(n, 2) + 1
    intervals = (n + 1) ** 2 // 4 - 3
    if r == 1:
        if sparse + intervals + n - 1 > target:
            raise ArithmeticError(("full ground", n))
        return "full"
    heavy = B(3 * r - 3) if r >= 3 else 0
    outside = sparse + heavy + 2
    joint = max(
        (n + 1) ** 2 // 4 + r * r // 4,
        (r + 1) * n + q * (r - 1),
        (r + 2) ** 2 // 4 + r * (q - 1) + q * (r - 1),
    )
    if outside + joint + n - 1 <= target:
        return "coarse"
    if outside + joint + r + 1 > target:
        raise ArithmeticError(("few pairs", n, r))
    for p in range(r + 2, n):
        bound = intervals
        if p > (n + 1) // 2:
            bound = min(bound, (n - p) * (p + 1) + (n - p + 2) ** 2 // 4)
        if sparse + bound + 2 + r * r // 4 + p > target:
            raise ArithmeticError(("interior centre", n, r, p))
        interval_limit = r * (n - r + 1) + (n - p + 2) ** 2 // 4
        for k in range(1, q + 1):
            span = max((r + 1) * n, (n - k + 2) ** 2 // 4 + r * (k - 1))
            triples = max(k * (r - 1), r * r // 4)
            if outside + min(intervals, interval_limit, span) + triples + p > target:
                raise ArithmeticError(("exterior centre", n, r, p, k))
    return "refined"


if __name__ == "__main__":
    from collections import Counter

    tally = Counter()
    for n in range(15, 1200):
        sparse = sum(((n - 1) // d + 2) ** 2 // 4 - 3
                     for d in range(2, (n - 1) // 2 + 1))
        for r in range(1, n // 8 + 1):
            tally[check(n, r, sparse)] += 1
    print(tally)
