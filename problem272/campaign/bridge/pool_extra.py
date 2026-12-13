"""Optional rational-step refinement. See POOL_EXTRA.md. Standard library."""
from functools import cache
from math import comb, gcd
from poolplus import MAX_A, MAX_E, _aligned, _opposite


@cache
def _per_point(a, R, q):
    """Filled core pairs through one point of reduced denominator q."""
    limit = R//(q-1)
    if limit == 0:
        return 0
    return sum(comb(1+min(limit,(a-1)//r),2)
               for r in range(1,a) if gcd(r,q)==1)


@cache
def _half(a, H):
    """Filled pairs summed over the H half-integral exterior points."""
    if H == 0:
        return 0
    # Distinct half-integer centers have these possible midpoint counts.
    mid = sum(sorted((min(j+1,a-1-j) for j in range(a-1)),
                     reverse=True)[:H])
    # Opposite-parity weighted cut on the sorted half-integers.
    twice = sum((H-d)*(H-d+1)*(H-d+3) for d in range(1,H,2))
    return min(mid+twice//2, H*_per_point(a,H,2))


@cache
def _grid(a, R):
    """Unfilled core pairs summed across the R off-grid points."""
    odd = max((_per_point(a,R,q) for q in range(3,R+2,2)),default=0)
    even = max((_per_point(a,R,q) for q in range(4,R+2,2)),default=0)
    even = min(even, sum(comb(1+(j+1)//3,2) for j in range(1,R)))
    mx = 0
    for H in range(R+1):
        nonhalf = R-H
        other = min(odd, sum(2*comb(1+(j+1)//2,2)
                             for j in range(1,nonhalf)))
        mx = max(mx, _half(a,H) + nonhalf*max(even,other))
    baseline = R*(comb(a,2)-a//2-comb(R+2,3)+R)
    return max(0, baseline, R*comb(a,2)-mx)


@cache
def _both(a):
    c = comb(a,2)
    best = _aligned(a)
    opp = _opposite(a)
    side = [i*c-best[i]+(a//2)*(max(0,i-1)+max(0,i-2))
            for i in range(MAX_E+1)]
    return tuple(min(side[i]+side[r-i]+sum(
                     opp[x+y] for x in range(1,i+1) for y in range(1,r-i+1))
                     for i in range(r//2+1)) for r in range(MAX_E+1))


def extra(a, e):
    """Integer lower bound, at least better(a,e). Does not alter baseline."""
    if not (2 <= a <= MAX_A and 1 <= e <= MAX_E):
        return 0
    both = _both(a)
    return min(both[r]+_grid(a,e-r) for r in range(e+1))


if __name__ == "__main__":
    # Reuse the independent all-subset control with the optional function.
    import poolplus
    poolplus.better = extra
    poolplus._check(12)
    print("S=21", [extra(21-e,e) for e in range(1,11)])
