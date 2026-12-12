"""Exhaustive integer checks of both moments and the blended projection.

Run with Python 3.10+ and no inputs. Generate every exceptional set from
unordered sums with repetition. All tests remain active under python -O.
"""

from collections import Counter
from itertools import combinations_with_replacement, product


def require(ok, label, *case):
    if not ok:
        raise ValueError(f"{label} failed for {case}")


def exceptional(a):
    pairs = list(combinations_with_replacement(a, 2))
    sums = Counter(x+y for x, y in pairs)
    repeated = [s for s, m in sums.items() if m > 1]
    if len(repeated) != 1:
        return None
    s, = repeated
    endpoints = {b for x, y in pairs if x+y == s for b in (x, y)}
    return s, tuple(sorted(endpoints)), tuple(b for b in a if b not in endpoints)


def relations(s, core, rest):
    # x=y is allowed. z and w are ordered and may coincide with x or y.
    pairs = list(combinations_with_replacement(rest, 2))
    hits = [(x, y, z, w) for x, y in pairs for z, w in product(rest, repeat=2)
            if x+y+z == s+w]

    # Signed supports. Choose D-R (not R-D) beside D+D-s so that overlap
    # would imply two representations of x+y = d+(s-r).
    rr = Counter(x-y for x in core for y in core if x != y)
    dd = Counter(x-y for x in rest for y in rest if x != y)
    dr = Counter(x-y for x in rest for y in core)
    rd = {-t for t in dr}
    shifted = Counter(x+y-s for x, y in pairs)
    case = s, core, rest
    require(all(v <= 2 for v in rr.values()), "core multiplicity", *case)
    for support in (dd, dr, shifted):
        require(0 not in support and all(v == 1 for v in support.values()),
                "simple support", *case)
    require(len(set(rr) | set(dd) | set(dr) | rd) == len(rr)+len(dd)+2*len(dr),
            "disjoint difference classes", *case)
    require(not (shifted.keys() & (rr.keys() | dr.keys())), "shifted sums", *case)
    require(Counter(w-z for _, _, z, w in hits)
            == Counter(shifted.keys() & dd.keys()), "collision support", *case)
    return hits


def multiply(x, y):
    """Multiply pairs representing a + b sqrt(17)."""
    a, b = x
    c, d = y
    return a*c + 17*b*d, a*d + b*c


def at_most(x, y):
    a, b = y[0]-x[0], y[1]-x[1]
    if a >= 0:
        return b >= 0 or a*a >= 17*b*b
    return b > 0 and a*a <= 17*b*b


def penalty(h, hits):
    # H = h P_h is integral.
    return sum(max(0, h-abs(z-w)) for _, _, z, w in hits)


def audit(n, s, core, rest, hits, h):
    case = n, s, core, rest, h
    r, d = len(core), len(rest)
    length = n+h-1
    ends = range(1, length+1)
    # Zero extend both windows. The reflected end may be outside [1,L].
    c = Counter(x+j for x in core for j in range(h))
    u = Counter(x+j for x in rest for j in range(h))
    star = s+h-1
    require(all(c[t] == c[star-t] for t in ends), "reflected core", *case)

    # m0 and m1 are twice the ordinary and reflected moments respectively.
    base = sum(c[t]**2 + 2*u[t]**2 for t in ends)
    cross = sum(c[t]*u[t] for t in ends)
    m0 = base + 4*cross
    m1 = base + 2*cross + sum(u[t]*u[star-t] for t in ends)
    cap = h*(2*h-2 + r + 2*d)  # 2h(h-1+Q)
    H = penalty(h, hits)
    require(m0 <= cap, "ordinary moment", *case)
    require(m1 <= cap + 2*H, "reflected moment", *case)

    # Compare in Q(sqrt(17)). 8 h^2 times the left side is
    # [h (2r-d+d sqrt(17))]^2. The length factor below is 4(L+alpha*a/2).
    mass = h*(2*r-d), h*d
    lhs = multiply(mass, mass)
    a = abs(s-n-1)
    factor = 4*length + 5*a, -a
    # 2[(1-alpha)m0 + alpha*m1] for alpha = (5-sqrt(17))/2.
    delta = m1-m0
    blend = 2*m0+5*delta, -delta
    require(at_most((2*lhs[0], 2*lhs[1]), multiply(factor, blend)),
            "projection onto the reflected overlap and tails", *case)
    rhs = multiply(factor, (cap + 5*H, -H))
    require(at_most(lhs, rhs), "blended bound", *case)
    return H


def controls():
    sample = exceptional((1, 3, 5, 6, 12))
    require(sample == (6, (1, 3, 5), (6, 12)), "control partition")
    hits = relations(*sample)
    require(hits == [(6, 6, 6, 12)], "control repeated entries")
    require(penalty(6, hits) == 0 and penalty(7, hits) == 1, "control cutoff")
    # Separate from the bounded sweep. The three choices of z give distances
    # 22, 56, 68 and weights 47, 13, 1 when h=69. Also 3*19=4+53
    # contributes weight 35.
    sample = exceptional((1, 2, 3, 7, 19, 53, 75))
    require(sample == (4, (1, 2, 3), (7, 19, 53, 75)), "larger partition")
    hits = relations(*sample)
    require(hits == [(7, 19, 53, 75), (7, 53, 19, 75),
                     (19, 19, 19, 53), (19, 53, 7, 75)],
            "control three distinct entries")
    require(audit(75, *sample, hits, 69) == 96, "control multiplicities")
    require(at_most((4, 0), (0, 1)) and at_most((0, 1), (5, 0))
            and not at_most((0, 1), (4, 0)) and not at_most((5, 0), (0, 1))
            and at_most((0, 0), (0, 0)), "quadratic comparison")


def main():
    controls()
    totals = Counter()
    fields = ("masks", "exceptional", "with_hits", "hits", "equal_xyz",
              "short", "positive_short", "long", "positive_long")
    print("N", *fields)
    for n in range(1, 17):
        counts = Counter()
        for mask in range(1 << n):
            counts["masks"] += 1
            a = tuple(i+1 for i in range(n) if mask & (1 << i))
            sample = exceptional(a)
            if sample is None:
                continue
            counts["exceptional"] += 1
            hits = relations(*sample)
            counts["with_hits"] += bool(hits)
            counts["hits"] += len(hits)
            counts["equal_xyz"] += sum(x == y == z for x, y, z, _ in hits)
            for h in range(1, 2*n+2):
                H = audit(n, *sample, hits, h)
                band = "short" if h <= n else "long"
                counts[band] += 1
                counts["positive_"+band] += H > 0
        require(counts["masks"] == 2**n and counts["short"] == n*counts["exceptional"]
                and counts["long"] == (n+1)*counts["exceptional"], "coverage", n)
        totals.update(counts)
        print(n, *(counts[k] for k in fields), flush=True)
    print("total", *(totals[k] for k in fields))


if __name__ == "__main__":
    main()
