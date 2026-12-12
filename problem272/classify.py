"""Generate the equality cases for the starred bound. Requires checker.py."""
from itertools import combinations, product
from math import comb, prod

from checker import is_ap, verify_witness


def windows(d, h):
    return [frozenset(i*d for i in range(-l, r+1))
            for l in range(h+1) for r in range(h+1) if l+r >= 3]


def bad(s):
    return {(x, y) for x, y in combinations(sorted(s-{0}), 2)
            if not is_ap(sorted((x, 0, y)))}


def layouts(n, m):
    if n < 5:
        raise ValueError("the classification is stated for n >= 5")
    k = (n-1)//4
    L, R = m-1, n-m
    D = min(L, R)
    if D < 2*k:
        return
    steps = range(1, k+1)
    choices = [[r for r in (2, 4, 6) if r*d <= D] for d in steps]
    for values in product(*choices):
        h = dict(zip(steps, values))
        if any(h[d] == 6 and h[2*d] == 2 for d in steps):
            continue
        required = [a for d in steps for a in windows(d, h[d])]
        optional = []
        if max(L, R) >= 2*(k+1):
            t = k+1 if L < R else -k-1
            optional.append(frozenset((-t, 0, t, 2*t)))
        for d in steps:
            for a in (-d, d):
                if h[d] == 2 and -L <= 4*a <= R:
                    optional.append(frozenset((0, a, 2*a, 4*a)))
                if h[d] == 4 and h[2*d] >= 4:
                    optional.append(frozenset((0, a, 2*a, 3*a, 4*a, 6*a)))
        yield required, optional


def families(n, m):
    offsets = [i-m for i in range(1, n+1) if i != m]
    for required, optional in layouts(n, m):
        for chosen in product((False, True), repeat=len(optional)):
            large = required + [a for a, yes in zip(optional, chosen) if yes]
            blocked = set.union(*(bad(a) for a in large))
            small = [frozenset((0, *t)) for k in range(3)
                     for t in combinations(offsets, k) if t not in blocked]
            masks = sorted(sum(1 << (x+m-1) for x in a) for a in small+large)
            yield dict(n=n, size=len(masks), masks=masks)


def count(n):
    if n < 5:
        raise ValueError("the classification is stated for n >= 5")
    k, r = divmod(n-1, 4)
    s = [1, 5]
    while len(s) < k.bit_length():
        s.append(9*s[-1]-16*s[-2])
    base = prod(s[(k//b).bit_length()-1] for b in range(1, k+1, 2))
    return base*((1, 2, 9, 16) if k % 2 else (1, 2, 5, 8))[r]


def main():
    for n in range(5, 21):
        size = 1+comb(n, 2)+(n-1)//4
        distinct = set()
        total = 0
        counts = {}
        for m in range(1, n+1):
            for obj in families(n, m):
                total += verify_witness(obj, n, size)["pairs_checked"]
                common = (1 << n)-1
                for a in obj["masks"]:
                    common &= a
                if common != 1 << (m-1):
                    raise ValueError("unexpected common point")
                distinct.add(tuple(obj["masks"]))
                counts[m] = counts.get(m, 0)+1
        if total != len(distinct)*comb(size, 2) or len(distinct) != count(n):
            raise ValueError("wrong number of families or intersections")
        print(f"n={n} size={size} distinct={len(distinct)} intersections={total} {counts}", flush=True)


if __name__ == "__main__":
    main()
