"""Necessary test on overlapping maximum four-cliques. No solver dependencies."""
from itertools import combinations
from collections import defaultdict
from pathlib import Path
import sys

from jump import Q, IMAGES, PAIRS, TRIPLES, signatures, window, audit


def index(rows):
    result = defaultdict(set)
    for _, _, ds, traces, *_ in rows:
        for p, image in IMAGES:
            d = tuple(int(ds[p.index(i)]) for i in Q)
            masks = sorted(image[int(m, 16)] for m in traces)
            # Last anchor replaces the old omitted anchor. Old anchor sees 012.
            if 7 not in masks:
                continue
            core = tuple(m for m in masks if (m & 7).bit_count() >= 2)
            result[d[:3], core].add((d[3], tuple(masks.count(m) for m in (9, 10, 12))))
    return result


def spoke_test(ms, sizes, z):
    orders = [z+s for s in sizes]
    if max(orders) >= 35:
        return False
    for i in Q:
        if orders[i] < 34:
            continue
        bit = 1 << i
        slots = [m for m in ms if m & bit]
        slots += [bit]*(sizes[i]-len(slots))
        must = sum(1<<j for j in Q if j != i and orders[j] == 34)
        def allowed(m, neighbor):
            return m != bit or any((neighbor | other) & must == must for other in slots)
        partners = 15 ^ bit
        for x,y in combinations(slots,2):
            if (x & y).bit_count() < 3 and allowed(x,y) and allowed(y,x):
                partners &= (x | y)
        if partners:
            return False
    return True


def old_zero_cap(deficit, assigned, pairs):
    """Bound the old zero degree after replacing the omitted anchor.

    The remainder counts both old zeros and neighbors attached only to
    the omitted anchor. The latter are invisible on the retained triple.
    """
    return 8 - deficit - len(assigned) - sum(pairs)


def possible(row, table, refine=None):
    _, z, ds, traces, *_ = row
    d = tuple(map(int, ds))
    sizes = tuple(8-i for i in d)
    ms = tuple(int(m, 16) for m in traces)
    if not spoke_test(ms, sizes, z):
        return False
    caps = signatures(ms)
    slots = range(len(ms))
    edges = [(i,j) for i,j in combinations(slots,2) if (ms[i]&ms[j]).bit_count()==2]
    # Identical triple slots are nonadjacent by the clique cap.
    triples = [i for i in slots if ms[i].bit_count()==3]
    for mask in range(1 << len(edges)):
        adj = [set() for m in ms]
        for k,(i,j) in enumerate(edges):
            if mask >> k & 1:
                adj[i].add(j)
                adj[j].add(i)
        def blocked(pair):
            # Q itself can obstruct.
            if all(TRIPLES[i] in ms for i in Q if pair >> i & 1):
                return True
            for i,m in enumerate(ms):
                if m & pair != pair:
                    continue
                # A second shared slot adjacent on this pair could obstruct.
                if any(ms[j] & pair == pair for j in adj[i]):
                    return True
                if m == pair:
                    return True  # possible isolated triangle
                # The third anchor and i give a four-clique. Both faces
                # opposite the pair endpoints need an exterior extension.
                if all(any(ms[j] & (m ^ (1<<k)) == m ^ (1<<k) for j in adj[i])
                       for k in Q if pair >> k & 1):
                    return True
            return False
        if not all(map(blocked, PAIRS)):
            continue
        bound = [min(caps[i], 11-ms[i].bit_count()-len(adj[i]),
                     min(8-sum(bool(ms[j] & 1<<k) for j in adj[i])
                         for k in Q if ms[i] >> k & 1)) for i in slots]
        for i in triples:
            retained = [k for k in Q if ms[i] >> k & 1]
            core = [7]
            for j in slots:
                if j==i:
                    continue
                m = sum(1<<r for r,k in enumerate(retained) if ms[j] >> k & 1)
                if m.bit_count()>=2:
                    core.append(m + 8*(j in adj[i]))
            key = tuple(d[k] for k in retained), tuple(sorted(core))
            options = table.get(key, ())
            if not options:
                break
            bound[i] = min(bound[i], max(old_zero_cap(dx, adj[i], pairs)
                                         for dx,pairs in options))
        else:
            if refine is not None and not refine(d, ms, adj, bound, table):
                continue
            if window(ms,bound,sizes,z):
                return True
    return False


def reduce_rows(rows, factory=None):
    while True:
        table = index(rows)
        refine = factory(rows) if factory else None
        new = [r for r in rows if possible(r,table,refine)]
        print(len(new), 'orbits', sum(r[4] for r in new), 'labels')
        if new == rows:
            return new
        rows = new


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    for arg in sys.argv[1:]:
        n = int(arg)
        assert n in (53,54)
        final = reduce_rows(audit(n))
        content = 'W z deficits masks orbit initial_minE initial_maxE\n' + ''.join(
            ' '.join(map(str,row))+'\n' for row in final)
        path = Path(__file__).with_name(f'iterated{n}.txt')
        if path.exists():
            assert path.read_text() == content
        else:
            path.write_text(content)
