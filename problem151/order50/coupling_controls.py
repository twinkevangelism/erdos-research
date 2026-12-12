"""Random definition-level checks for the order-independent identities."""
from itertools import combinations
from random import Random
from sys import argv
from collections import Counter

rng = Random(151)
counts = Counter()


def subs(mask):
    small = mask
    while True:
        yield small
        if not small:
            break
        small = (small-1) & mask


def bits(mask):
    while mask:
        yield mask & -mask
        mask &= mask-1


def forbidden(graph, domain):
    for s in subs(domain):
        if s.bit_count() >= 2 and all(s & ~graph[x] == x for x in bits(s)):
            if not any(s & ~graph[x] == 0 for x in bits(domain ^ s)):
                yield s


def free(family, mask):
    return all(c & mask != c for c in family)


def tau(domain, rows):
    return min(s.bit_count() for s in subs(domain) if all(s & r for r in rows))


def run(n, p):
    u = (1 << n)-1
    g = {x: 0 for x in bits(u)}
    for x, y in combinations(g, 2):
        if rng.random() < p:
            g[x] |= y
            g[y] |= x
    cs = list(forbidden(g, u))
    good = {s for s in subs(u) if free(cs, s)}
    beta = max(map(int.bit_count, good))
    core = 0
    for c in cs:
        if c.bit_count() > 2:
            core |= c
    # Independently reconstruct the core without using maximality.
    tri = 0
    for a,b,c in combinations(bits(u), 3):
        if g[a]&b and g[a]&c and g[b]&c:
            tri |= a|b|c
    assert tri == core
    outside = u ^ core
    for v in bits(outside):
        for x in bits(g[v]):
            assert not (g[v] & g[x]) and (v|x) in cs
            counts['exterior incidences'] += 1
    js = list(forbidden(g, core))
    assert set(js) == {c for c in cs if not c & outside}
    ind = [a for a in subs(outside) if all(not (g[x] & a) for x in bits(a))]
    scores = {s: s.bit_count()+max(a.bit_count() for a in ind
               if all(not (g[x] & a) for x in bits(s))) for s in subs(core)}
    # Check all split choices, including nonoptimal and nonfree subsets.
    for s in subs(core):
        blocked = 0
        for x in bits(s):
            blocked |= g[x]
        for a in subs(outside):
            assert ((s|a) in good) == (free(js,s) and a in ind and not a & blocked)
            counts['splits'] += 1
    assert beta == max(val for s, val in scores.items() if free(js, s))
    for v in bits(outside):
        hood = outside & g[v]
        gain = max(s.bit_count() for s in subs(core) if free(js,s)
                   and all(not g[x] & hood for x in bits(s)))
        assert hood.bit_count()+gain <= beta
        counts['neighborhoods'] += 1
    for b in range(scores[0], n+1):
        demands = []
        for x in sorted(scores, key=int.bit_count):
            if scores[x] > b and free(demands, x):
                demands.append(x)
                assert scores[x] == b+1
                assert all(scores[x ^ i] == b for i in bits(x))
        assert (beta <= b) == all(not free(js, x) for x in demands)
        counts['caps'] += 1
    for q in cs:
        if q.bit_count() < 3:
            continue
        z = sum(x for x in bits(u ^ q) if not g[x] & q)
        y = u ^ q ^ z
        best = 0
        for w in subs(y):
            if w not in good:
                continue
            price = tau(q, [q & c for c in cs if q & c and not c & ~(q | w)])
            for f in subs(z):
                if f in good:
                    cost = tau(f, [f & c for c in cs if z & c and not c & ~(f | w)])
                    best = max(best, (q | w | f).bit_count()-price-cost)
        assert best == beta
        counts['coupled'] += 1
        for x, y in combinations(bits(q), 2):
            h = dict(g)
            h[x] ^= y
            h[y] ^= x
            new = list(forbidden(h, u))
            if all(s in good or not free(new, s) for s in subs(u)):
                continue
            counts['unsafe'] += 1
            e = x | y
            a = g[x] & g[y] & ~q
            for i, j in combinations(bits(q), 2):
                f = i | j
                b = g[i] & g[j] & ~q
                if not a & ~b:
                    assert (b & ~a).bit_count() >= (e & ~f).bit_count()
    counts['graphs'] += 1


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    # K3 with a noncanonical split. Both sides are triangle-free, but
    # each split predicts only one free vertex instead of two.
    tri = {x: 7^x for x in (1,2,4)}
    assert max(s.bit_count() for s in subs(7) if free(list(forbidden(tri,7)),s)) == 2
    for j in (1,3):
        js = list(forbidden(tri,j))
        assert max((s|a).bit_count() for s in subs(j) if free(js,s)
                   for a in subs(7^j) if a.bit_count() <= 1 and not (s and a)) == 1
    for _ in range(int(argv[1])):
        run(rng.randrange(4, 11), rng.uniform(.1, .9))
    print(counts)
