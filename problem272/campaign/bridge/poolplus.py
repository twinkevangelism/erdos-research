"""Local lower bound on triples with unfilled AP hull. See POOLPLUS.md."""
from functools import cache
from itertools import combinations
from math import comb, gcd

MAX_A = 100
MAX_E = 15


@cache
def _divisors():
    # Pairs (h,q) with delta = h*q, h >= 2, q >= 2.
    table = [[] for _ in range((MAX_E + 1) * MAX_A + 1)]
    for h in range(2, len(table) // 2 + 1):
        for delta in range(2 * h, len(table), h):
            table[delta].append((h, delta // h))
    return table


@cache
def _phi(t):
    return sum(gcd(i, t) == 1 for i in range(1, t + 1))


def _opposite(a):
    """Private core sites for two aligned marks of opposite side ranks i,j."""
    # If delta >= (i+j+1)*a all eligible strides h are >= a.
    most = [min(a, max(0, r - 1)) for r in range(MAX_E + 1)]
    div = _divisors()
    for delta in range(a + 3, (MAX_E + 1) * a):
        # A possible completion requires r=i+j >= q-floor((a-1)/h).
        upper = [0] * (MAX_E + 1)
        for h, q in div[delta]:
            t = (a - 1) // h
            r0 = max(2, q - t)
            if r0 <= MAX_E:
                upper[r0] += min(_phi(q), 1 + t)
        total = 0
        for r in range(2, MAX_E + 1):
            total += upper[r]
            if total > most[r]:
                most[r] = total
    return [max(0, a - g) for g in most]


def _aligned(a):
    """Upper bound on completed core pairs summed over each prefix of marks."""
    # best[i] maximizes over increasing gaps for i marks on a chosen side.
    best = [0] * (MAX_E + 1)
    multiples = [range(2 * h, a, h) if h else () for h in range(a)]
    for g in range(2, MAX_E * (a - 1) + 1):
        high = min(MAX_E, g - 1)
        exact = [0] * a
        # Compute counts of pairs of distances with gcd exactly h.
        free = 0
        options = []
        for h in range(a - 1, max(2, (g + MAX_E - 1) // MAX_E) - 1, -1):
            n = (g + a - 1) // h - (g - 1) // h
            count = n * (n - 1) // 2
            for t in multiples[h]:
                count -= exact[t]
            exact[h] = count
            if count and (g - 1) % h:
                if h >= g:
                    free += count
                else:
                    options.append((count, (g + h - 1) // h))
        options.sort(reverse=True)
        # Descending updates use a given gap at most once.
        for i in range(high, 0, -1):
            take = i - 1
            score = best[i - 1] + free
            if take:
                for count, first in options:
                    if first <= i:
                        score += count
                        take -= 1
                        if not take:
                            break
            if score > best[i]:
                best[i] = score
    for i in range(1, MAX_E + 1):
        best[i] = max(best[i], best[i-1])
    return best


@cache
def _row(a):
    c = comb(a, 2)
    best = _aligned(a)
    opp = _opposite(a)
    side = [i*c - best[i] + (a//2)*(max(0, i-1) + max(0, i-2))
            for i in range(MAX_E + 1)]
    both = [0] * (MAX_E + 1)
    for r in range(1, MAX_E + 1):
        both[r] = min(side[i] + side[r-i] +
                      sum(opp[x+y] for x in range(1, i+1)
                          for y in range(1, r-i+1))
                      for i in range(r//2 + 1))
    # Midpoint pairs and the step classes requiring another off-grid site.
    return tuple(min(both[r] + (e-r)*max(0, c-a//2-comb(e-r+2, 3)+(e-r))
                     for r in range(e+1)) for e in range(MAX_E+1))


def better(a, e):
    """Rigorous integer lower bound for core length a and defect e."""
    if not (2 <= a <= MAX_A and 1 <= e <= MAX_E):
        return 0
    return _row(a)[e]


def _check(end=12):
    # Independent exhaustive enumeration of all sets up to translation.
    # Directly enumerate APs and inspect the actual hull of every triple.
    from time import perf_counter
    start = perf_counter()
    table = [[better(a, e) for e in range(1, MAX_E+1)]
             for a in range(2, MAX_A+1)]
    print("cells", len(table)*MAX_E, "sum", sum(map(sum, table)),
          "seconds", round(perf_counter()-start, 3))
    aps = []
    for x, y in combinations(range(end), 2):
        for z in range(y, end, y-x):
            aps.append((1+(z-x)//(y-x), sum(1<<j for j in range(x,z+1,y-x))))
    triples = []
    for x, y, z in combinations(range(end), 3):
        step = gcd(y-x,z-y)
        triples.append(((1<<x)|(1<<y)|(1<<z), sum(1<<j for j in range(x,z+1,step))))
    count = 0
    for mask in range(1, 1 << end, 2):
        if mask.bit_count() < 3:
            continue
        a = max(k for k, ap in aps if mask & ap == ap)
        e = mask.bit_count() - a
        if e == 0:
            continue
        actual = sum(mask & abc == abc and mask & hull != hull for abc,hull in triples)
        if actual < better(a,e):
            raise RuntimeError((mask,a,e,actual,better(a,e)))
        count += 1
    print("translation representatives on",end,"sites",count,
          "passed, total seconds", round(perf_counter()-start,3))


if __name__ == "__main__":
    _check()
