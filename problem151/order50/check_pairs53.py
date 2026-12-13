"""Small exact controls for MIXED53.md and PAIRS53.md. No dependencies."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
from check_order54 import check, maximal, subsets

price = {31: 95, 32: 104, 33: 118, 34: 129}


def large_fibres():
    count = 0
    for d in combinations_with_replacement(range(5), 4):
        for w in range(6, 10):
            z = 17 + w + sum(d)
            if z < 26 or z + 8 - min(d) > 34:
                continue
            lower = sum(price[z+8-u] for u in d)
            loss = {3: 2, 4: 4}.get(sum(bool(u) for u in d), 0)
            saving = 0 if z == 27 else min(12, 6 + 2*(10-w))
            upper = 14*(z+w) + 32 - sum(d) + sum(u*(6-u) for u in d) + loss - saving
            check(upper < lower, (d, w, upper, lower))
            count += 1
    check(count == 8, count)
    for missed in range(5):
        for k in range(5-missed):
            for groups in combinations_with_replacement(range(1, 4), k):
                if missed + sum(groups) > 4:
                    continue
                required = 2*missed + sum(groups) - groups.count(3)
                actual = 2*min(3, missed + k)
                check(required <= actual + max(0, missed-2), (missed, groups))
    for r in range(31, 34):
        for k in range(35-r):
            check(price[r+k]-8*k-price[r] >= 3*k-2*(r == 31), (r, k))


def links(extra, threshold):
    # Partners 0..2, first ports 3..5. An extra slot 6 belongs to partner 0.
    groups = [{3}, {4}, {5}]
    if extra:
        groups[0].add(6)
    slots = set.union(*groups)
    partners = frozenset(range(3))
    count = 0
    for H, a, A, L in product(range(3, 22), range(8), range(6), range(4)):
        if not extra and a:
            continue
        if 2*(H-3)+a+A+3*L < threshold and A*(3-L) <= H+a:
            check(A <= 1, (H, a, A, L))
    for active in (set(), {7}):
        pairs = [frozenset(e) for e in combinations(sorted(slots | active), 2)
                 if set(e) != {3, 6}]
        for edges in subsets(pairs):
            degree = Counter(v for edge in edges for v in edge)
            if any(not degree[i] for i in {3, 4, 5} | active):
                continue
            arrows = sum(any(not any(frozenset((p, v)) in edges for p in group)
                             for v in active) for group in groups)
            cost = 2*(sum(degree[p] for p in (3, 4, 5))-3) + degree[6] + len(active) + 3*arrows
            if cost >= threshold:
                continue
            link = set(edges) | {frozenset(e) for e in combinations(partners, 2)}
            link.update(frozenset((i, p)) for i, group in enumerate(groups) for p in group)
            vertices = partners | slots | active
            required = [c for c in maximal(vertices, link) if c != partners]
            # Every isolated inactive singleton can be added to the selection.
            check(all(any(v in e for e in link) for v in vertices), 'omitted isolate')
            check(any(not any(e <= keep for e in link) and all(c & keep for c in required)
                      for keep in subsets(vertices)), (edges, groups))
            count += 1
    check(count == 7, (extra, count))
    return count


def ledger():
    data = Path(__file__).with_name('mixed53.txt').read_text().splitlines()[1:]
    check(len(data) == 11, len(data))
    survivors, triples, pairs = [], 0, 0
    for line in data:
        w, z, ds, masks, orbit, *_ = line.split()
        d, w, z = list(map(int, ds)), int(w), int(z)
        if z < 25:
            survivors.append((w, z, ds, masks, int(orbit)))
            continue
        check(z == 25, line)
        if any(int(m, 16).bit_count() == 3 for m in masks):
            check((masks, ds) == ('35679ac', '0000'), line)
            check(4*price[33] == 14*z+2*(6*7+2*5)+17+1, line)
            triples += 1
            continue
        check(set(masks) == set('3569ac'), line)
        sizes = [sum(int(m, 16) >> i & 1 for m in masks) for i in range(4)]
        lower = sum({3: 6, 4: 3}.get(s, 0) for s in sizes)
        budget = 14*(z+w)+32-sum(d)+sum(u*(5-u) for u in d)-12+2*(max(d)==2)
        upper = budget - sum(price[z+8-u] for u in d)
        check(lower > upper, (line, lower, upper))
        pairs += 1
    check((triples, pairs) == (1, 7), (triples, pairs))
    check(survivors == [(6, 23, '0000', '3569ac', 1), (6, 24, '0001', '3569ac', 4),
                        (7, 24, '0000', '33569ac', 6)], survivors)
    print('After the written exclusions: 3 profiles, 11 labels')


if __name__ == '__main__':
    large_fibres()
    print('8 large-fibre bounds; low-cost links for 111 and 211:', links(False, 6), links(True, 3))
    ledger()
