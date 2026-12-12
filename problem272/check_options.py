"""Brute-force the possible non-AP additions to every proposed small-order AP layout."""
from itertools import combinations
from checker import is_ap
from classify import bad, layouts


def audit(n, m):
    offsets = [i-m for i in range(1, n+1) if i != m]
    large = [frozenset((0, *x)) for r in range(3, n) for x in combinations(offsets, r)]
    aps = {a for a in large if is_ap(sorted(a))}
    non = set(large) - aps
    for mandatory, optional in layouts(n, m):
        ap_options = set(optional) & aps
        if len(ap_options) > 1:
            raise ValueError('unexpected neutral step count')
        for chosen in [[], *[[a] for a in ap_options]]:
            fixed = mandatory + chosen
            covered = set.union(*(bad(s) for s in fixed))
            if len(fixed)-len(covered) != (n-1)//4:
                raise ValueError((n, m, 'incorrect AP contribution'))
            # Tightness forces one new bad pair and compatibility with
            # every AP member. Check this necessary condition on ALL sets.
            available = {a for a in non if all(is_ap(sorted(a & s)) for s in fixed)
                         and len(bad(a)-covered) == 1}
            expected = set(optional)-aps
            if available != expected:
                raise ValueError((n, m, available ^ expected))
    return len(large)


if __name__ == '__main__':
    for n in range(5, 16):
        lower = 2*((n-1)//4)
        rows = sum(audit(n, m) for m in range(1+lower, n-lower+1))
        print(f'n={n} large sets over eligible centres={rows}', flush=True)
