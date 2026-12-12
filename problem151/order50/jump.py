"""Exact projection for a marked four-clique in a safe-deletion-minimal graph."""
from collections import Counter
from itertools import combinations_with_replacement, permutations, product
from pathlib import Path
import sys

Q = range(4)
PAIRS = [m for m in range(1, 15) if m.bit_count() == 2]
TRIPLES = [15 ^ (1 << i) for i in Q]
IMAGES = [(p, [sum(1 << p[i] for i in Q if m >> i & 1) for m in range(16)])
          for p in permutations(Q)]
PRICE = {30: 86, 31: 95, 32: 104, 33: 118, 34: 129, 35: 140}


def signatures(shared):
    caps = []
    for i in Q:
        seen = set()
        for j in Q:
            if i == j:
                continue
            pair = (1 << i) | (1 << j)
            common = tuple(k for k, m in enumerate(shared) if m & pair == pair)
            if common in seen:
                return None
            seen.add(common)
            if not common and (TRIPLES[i] not in shared or TRIPLES[j] not in shared):
                return None
    for m in shared:
        if m.bit_count() == 3:
            caps.append(6)
        else:
            private = any(TRIPLES[i] not in shared for i in Q if m >> i & 1)
            unique = sum(m & other == m for other in shared) == 1
            caps.append(7 if private and unique else 8)
    return caps


def window(shared, caps, sizes, z):
    low = []
    targets = []
    for i, s in enumerate(sizes):
        incident = [k for k, m in enumerate(shared) if m >> i & 1]
        def floor(m):
            return max(0, z + max(sizes[j] for j in Q if m >> j & 1) - 28)
        if any(floor(shared[k]) > caps[k] for k in incident):
            return None
        slots = (s - len(incident)) * max(0, z+s-28) + sum(floor(shared[k]) for k in incident)
        missed = (0, 2, 5, 8, 13, 17)[8-s]
        low.append(max(slots, z-missed, 2*(z-missed)-(9-s)*s))
        targets.append(max(2*PRICE.get(z+s, 0)-8*s, z*(z+s-28)))
    bounds = []
    for mask in range(1, 16):
        selected = [i for i in Q if mask >> i & 1]
        cap = 11*z + sum(max(0, (mask & m).bit_count()-1)*c for m, c in zip(shared, caps))
        bounds.append((selected, cap))
    # All inequalities become linear after expanding the max for each support.
    lower = max(0, z-8)
    upper = min((cap-sum(low[i] for i in group))//2 for group, cap in bounds)
    for i in Q:
        upper = min(upper, (8*z-low[i])//2)
    def feasible(e):
        needs = [max(h, g-2*e) for h, g in zip(low, targets)]
        return (all(x <= min(8*s, 8*z-2*e) for x, s in zip(needs, sizes))
                and all(2*e+sum(needs[i] for i in group) <= cap for group, cap in bounds))
    if lower > upper or not feasible(upper):
        # At upper all constant lower bounds fit. Each remaining inequality
        # with at least one density term gets weaker as e increases.
        return None
    while lower < upper and not feasible(lower):
        lower += 1
    return lower, upper


def audit(n):
    counts = Counter()
    ledger = []
    for w in range(6, 64-n):
        slack = 63-n-w
        deficits = [d for d in product(range(slack+1), repeat=4) if sum(d)-min(d) <= slack]
        for t in range(w//2+1):
            for pairs in combinations_with_replacement(PAIRS, w-2*t):
                for triples in combinations_with_replacement(sorted(TRIPLES), t):
                    shared = tuple(sorted(pairs+triples))
                    hits = [sum(m >> i & 1 for m in shared) for i in Q]
                    valid = [d for d in deficits if all(hits[i]+d[i] <= 8 for i in Q)]
                    counts['labelled'] += len(valid)
                    images = [(p, tuple(sorted(image[m] for m in shared))) for p, image in IMAGES]
                    if any(ms < shared for _, ms in images):
                        continue
                    stabilizer = [p for p, ms in images if ms == shared]
                    caps = signatures(shared)
                    for d in valid:
                        orbit = {tuple(d[i] for i in p) for p in stabilizer}
                        if min(orbit) != d:
                            continue
                        mult = len(orbit)*24//len(stabilizer)
                        counts['expanded'] += mult
                        counts['canonical'] += 1
                        if caps is None:
                            continue
                        counts['signatures'] += 1
                        sizes = tuple(8-v for v in d)
                        z = n-36+w+sum(d)
                        interval = window(shared, caps, sizes, z)
                        if interval:
                            counts['survive'] += 1
                            counts['live labels'] += mult
                            ledger.append((w, z, ''.join(map(str, d)), ''.join(format(m,'x') for m in shared),
                                           mult, *interval))
    assert counts['expanded'] == counts['labelled']
    print(n, counts, Counter((r[0],r[1]) for r in ledger))
    return ledger


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    for arg in sys.argv[1:]:
        n = int(arg)
        assert n in (53,54,55)
        rows = audit(n)
        if n != 55:
            output = 'W z deficits masks orbit minE maxE\n' + ''.join(
                ' '.join(map(str, row))+'\n' for row in rows)
            file = Path(__file__).with_name(f'jump{n}.txt')
            if file.exists():
                assert file.read_text() == output
            else:
                file.write_text(output)
