"""Arithmetic and small-graph controls for ORDER54.md. Run with Python 3.11+."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
from witnesses import independence

Q = range(4)
PAIRS = tuple(map(frozenset, combinations(Q, 2)))
TRIPLES = tuple(map(frozenset, combinations(Q, 3)))
PRICE = {32: 104, 33: 118, 34: 129, 35: 140}


def check(test, detail):
    if not test:
        raise ValueError(detail)


def subsets(vertices):
    for k in range(len(vertices) + 1):
        yield from map(frozenset, combinations(vertices, k))


def maximal(vertices, edges):
    for c in subsets(vertices):
        if len(c) < 2 or not all(frozenset(e) in edges for e in combinations(c, 2)):
            continue
        if not any(all(frozenset([x, y]) in edges for y in c) for x in vertices if x not in c):
            yield c


def lifts(vertices, old, new):
    hits = list(maximal(vertices, new))
    return new < old and all(any(h <= c for h in hits) for c in maximal(vertices, old))


def small_graphs():
    # Local test: the only old cliques we need to hit are through the center.
    # The other three anchors have no common extension outside Q.
    # No vertex beyond the link can extend a clique containing the center.
    marginal = 0
    for active in (0, 1):
        ports = range(3)
        slots = range(3 + active)
        edges = list(combinations(slots, 2))
        for internal in subsets(edges):
            deg = Counter(v for edge in internal for v in edge)
            if any(not deg[i] for i in slots):
                continue
            H = sum(deg[i] for i in ports)
            L = sum((i, 3) not in internal for i in ports) if active else 0
            if 2*active + 4*H + 9*L > 24:
                continue
            # vertices 0..2 ports, 3..7 singletons, 8..10 partners, 11 anchor
            v = range(12)
            T = frozenset(range(8, 11))
            link = set(map(frozenset, internal)) | set(map(frozenset, combinations(T, 2)))
            link.update(frozenset([p, p+8]) for p in ports)
            spokes = {frozenset([i, 11]) for i in range(11)}
            old = link | spokes
            # Every retained spoke will be maximal, all isolated singletons stay.
            required = [c for c in maximal(v, old) if 11 in c]
            for keep in subsets([*slots, *T]):
                if any(edge <= keep for edge in link):
                    continue
                retain = keep | frozenset(range(3+active, 8))
                new = link | {e for e in spokes if e & retain}
                # Outside the link, other maximal link cliques might extend.
                # Only retained spokes and the opposite face T are guaranteed.
                hits = [e for e in new if 11 in e]
                if not T & keep:
                    hits.append(T)
                if all(any(h <= c for h in hits) for c in required):
                    check(active or len(internal) == 2, 'unexpected deletion')
                    break
            else:
                check(not active and len(internal) == 3 and H == 6, internal)
                marginal += 1
    check(marginal == 1, marginal)
    # L(K5), with edges of K5 represented as sets of labels.
    vertices = tuple(map(frozenset, combinations(range(5), 2)))
    full, kept = set(), set()
    for a, b in combinations(vertices, 2):
        if a & b:
            full.add(frozenset([a, b]))
            if (sum(a ^ b) - 2*sum(a & b)) % 5 == 0:
                kept.add(frozenset([a, b]))
    before = Counter(map(len, maximal(vertices, full)))
    after = Counter(map(len, maximal(vertices, kept)))
    check(before == {3: 10, 4: 5} and after == {2: 10}, (before, after))
    check(lifts(vertices, full, kept), 'line graph deletion')
    print('Link exceptions and all 15 maximal cliques of L(K5) checked')


def insertion():
    for missing in range(3):
        for length in range(5-missing):
            for groups in combinations_with_replacement((1, 2, 3), length):
                if missing + sum(groups) <= 4:
                    check(2*min(3, missing + length) >=
                          2*missing + sum(groups) - groups.count(3), (missing, groups))
    for k in range(3):
        check(2*(PRICE[32+k] - 8*k - 104) >= 9*k, k)


def budgets():
    rows = Counter()
    for d in product(range(3), repeat=4):
        D = sum(d)
        for W in range(6, 9):
            if D + W - min(d) > 8:
                continue
            z = 18 + W + D
            lower = sum(PRICE[z+8-v] for v in d)
            if W == 6:
                upper = 14*z + 108 + sum((1+v)*(5-v) for v in d) - 24
                check((upper >= lower) == (D == 0), (d, lower, upper))
                rows[W, D, lower, upper] += 1
                continue
            for t in range(W//2 + 1):
                for triples in combinations_with_replacement(TRIPLES, t):
                    for pairs in combinations_with_replacement(PAIRS, W-2*t):
                        traces = triples + pairs
                        sig = {p: tuple(j for j, m in enumerate(traces) if p <= m)
                               for p in PAIRS}
                        if any(len({sig[p] for p in PAIRS if i in p}) < 3 for i in Q):
                            continue
                        private = {p for p in PAIRS if any(frozenset(Q)-{i} not in triples
                                                           for i in p)}
                        if any(not sig[p] for p in private):
                            continue
                        u = sum(len(sig[p]) == 1 and p in pairs for p in private)
                        b = [8-d[i]-sum(i in m for m in traces) for i in Q]
                        if min(b) < 0:
                            continue
                        weighted = sum((1+s)*k for s, k in zip(d, b))
                        raw = 2*(11*z + 8*W - 4*t - u) - 8*z + weighted + t
                        upper = 14*(z+W) + 32 + 6*D - 6*t - 2*u
                        check(raw <= upper < lower, (d, traces, raw, upper, lower))
                        rows[W, D, lower, upper] += 1
    check({k[:2] for k in rows} == {(6,0),(6,1),(6,2),(7,0),(7,1),(8,0)}, rows)
    print('Budget checks:', sum(rows.values()), 'labelled cases, only W=6, D=0 remains')


def ramsey():
    lines = Path(__file__).with_name('ramsey60.txt').read_text().splitlines()
    check(len(lines) == 60 and all(len(s) == 60 and set(s) <= set('01') for s in lines),
          'matrix shape')
    rows = [int(s[:54][::-1], 2) for s in lines[:54]]
    for i, x in enumerate(rows):
        check(not (x >> i) & 1, i)
        for j, y in enumerate(rows):
            check((x >> j) & 1 == (y >> i) & 1, (i, j))
            check(not ((x >> j) & 1 and x & y), 'triangle')
    for n in range(1,13):
        ref = max(len(s) for s in subsets(range(n))
                  if all(lines[i][j] == '0' for i, j in combinations(s, 2)))
        check(independence(rows, (1 << n)-1) == ref, n)
    alpha = independence(rows, (1 << 54)-1)
    check(alpha <= 12, alpha)
    print('Triangle-free restriction to 54 vertices, independence number', alpha)


if __name__ == '__main__':
    small_graphs()
    insertion()
    budgets()
    ramsey()
