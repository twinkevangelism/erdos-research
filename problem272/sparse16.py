"""AP-row independence after deleting all four kinds of trace column."""
from itertools import combinations

from kernel16 import AP, PRIME, interval


def rectangle(s):
    return tuple(interval(s + l*d, k - l - r, d)
                 for k, d in ((7, 2), (5, 3)) for l in (0, 1) for r in (0, 1))


# The two configurations from KERNEL16.md and the extra pairs of roots.
FORBIDDEN = {frozenset((interval(s, 9), interval(s + 2, 3, 2))) for s in range(8)}
FORBIDDEN.update(frozenset((interval(s, 10), interval(s + j, 2, 3)))
                 for s in (2, 3, 4) for j in (0, 3, 6))
FORBIDDEN.update(frozenset((interval(s, 7), interval(s + 2, 2, 2))) for s in range(10))
FORBIDDEN.update(frozenset((interval(s, 7, 2), interval(s + j, 2, 4)))
                 for s in range(4) for j in (0, 4, 8))
RECTANGLES = [rectangle(s) for s in range(4)]

ROWS = [m for k in range(3, 10) for m in AP[k]] + [interval(s, 10) for s in (2, 3, 4)]
SPARSE = {interval(s, k, 6*d // (k-1))
          for d in (1, 2) for s in range(16 - 6*d) for k in (3, 4)}
COLUMNS = [0] + [m for k in (1, 2, 3, 4) for m in AP[k] if m not in SPARSE]


def conflict(x, y):
    return not (x & y) or frozenset((x, y)) in FORBIDDEN


def subtract(t, p, a):
    """Sparse t - a*p, over the prime field."""
    out = t.copy()
    for c, v in p.items():
        w = (out.get(c, 0) - a*v) % PRIME
        if w:
            out[c] = w
        else:
            out.pop(c, None)
    return out


def relations(rows):
    """Track elementary row operations in coordinates labelled by -row."""
    basis = {}
    kernel = []
    for m in rows:
        t = {c: 1 for c in COLUMNS if c & m == c}
        t[-m] = 1
        while max(t) >= 0:
            k = max(t)
            if k not in basis:
                a = pow(t[k], -1, PRIME)
                basis[k] = {c: a*v % PRIME for c, v in t.items()}
                break
            t = subtract(t, basis[k], t[k])
        else:
            kernel.append({-c: v for c, v in t.items()})
    return kernel


def check(kernel):
    """Branch on an absent coordinate in one impossible support."""
    if not kernel:
        return 1
    support = set().union(*(t.keys() for t in kernel))
    block = next(((x, y) for x, y in combinations(sorted(support), 2)
                  if conflict(x, y)), None)
    if block is None:
        block = next((r for r in RECTANGLES if support.issuperset(r)), None)
    if block is None:
        raise ValueError(("unresolved support", sorted(support)))
    nodes = 1
    for m in block:
        p = next(t for t in kernel if m in t)
        inv = pow(p[m], -1, PRIME)
        smaller = [subtract(t, p, t[m] * inv % PRIME) if m in t else t
                   for t in kernel if t is not p]
        nodes += check(smaller)
    return nodes


def main():
    if PRIME != 1013 or any(PRIME % k == 0 for k in range(2, 32)):
        raise ValueError("modulus")
    if (len(ROWS), len(COLUMNS), len(SPARSE), len(AP[2])) != (169, 200, 28, 120):
        raise ValueError("catalogue")
    nodes = 0
    for p in [0] + AP[2]:
        rows = [m for m in ROWS if not p or not conflict(p, m)]
        if p:
            rows.append(p)
        nodes += check(relations(rows))
    print("121 pair cases, 200 columns,", nodes, "support nodes")


if __name__ == "__main__":
    main()
