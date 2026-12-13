"""Joint pivot bounds for the near-AP population. See DYADIC.md.

w is a lower bound on the span of a chosen interval family's union.
M is an upper bound on the number of missing rectangle cells.
Use w=0 for no interval information. The code uses integer arithmetic.
"""
from functools import lru_cache
from math import isqrt


def _slots(n, outside, threshold, missing):
    """Eligible sites in FRINGE.md, where threshold equals n - L."""
    if threshold >= n:
        return 0
    g = threshold - outside
    if g <= 0:
        return n
    rem = g*g - missing
    if rem > 0:
        return min(n, outside + 2*g - 1 - isqrt(4*rem - 1))
    return min(n, outside + g + missing//g)


@lru_cache(maxsize=250000)
def mark(n, a, k, top, w, M):
    """Bound the sum of mark counts for cores of at least a+1 sites.

    The stated argument requires a >= 2*k+1.
    """
    if k < 1 or a < 2*k+1:
        raise ValueError("the pivot bound needs k >= 1 and a >= 2*k+1")
    if top < a+2:
        return 0
    D = (n-1)//a
    D2 = (n-1)//(2*a-k)
    r1 = a-k-2
    r2 = 2*a-2*k-2
    outside = n-w-1
    # For incoming discount q a chain rooted at d costs at most
    # min(direct-q, max(whole, high-q)). Store all three alternatives
    # and the single-slot count until the parent determines q.
    chains = [None]*(D+1)
    total = 0
    for d in range(D, 0, -1):
        first = _slots(n, outside, r1*d+2, M)
        second = _slots(n, outside, r2*d+2, M) if d <= D2 else 0
        cap = first + second
        child_free = child_paid = 0
        e = 2*d
        if e <= D:
            dl, whole, high, first_e = chains[e]
            child_free = min(dl, max(whole, high))
            if k == 1:
                error = 2 + 2*(d % 2 == 0)
            else:
                # The marked row at e has a core of step e, but must
                # be hit by marks eligible at d. Conversely the union
                # of the left d-cores is hit by marks eligible at e.
                hit_e = min(top, k + (first+2*e-2)//e)
                hit_d = min(top-1, (first_e+2*d-2)//d)
                error = max(k*hit_e, 2*(k-1)*hit_d)
                error += 2*k*sum(d % r == 0 for r in range(2,k+2))
            q = max(0, second-error)
            child_paid = min(dl-q, max(whole, high-q))
        if not first:
            # There are no marks at this step. No incoming discount
            # is needed, since V_(d/2) is a subset of U_d.
            dl = whole = high = child_free
        else:
            # Unconditional residual, or low depth versus high depth,
            # with C0=s*o as in MARKS.md and the FRINGE.md refinement.
            b = (n-1)//d+1
            o = 1 + (d <= D2)
            X = min(b, (first+2*d-2)//d)
            s = min(top, X+k)
            freq = min((n-1)//(a-k), n*o//(a+1))
            ell = 1 + (b-a-1)//(a-k)
            inside = 0
            if b >= 2*a+2:
                inside = (min(2,X)*((b-3)//a)
                          + max(0,X-2)*((b-4)//a) + k*(ell-1))
            other = 0
            if d > 1:
                other = min(X*freq, 2*k*X*o + k*(freq-1)-1,
                            (2*k-1)*X*ell + k*(freq-1))
                if k == 1:
                    other = min(other, max(X*ell, freq))
            whole = k*(2*(k+1)*s*o + k*(freq-1)-1) + child_free
            direct = k*(4*(k+1)*s*o + k*(freq-1)-1)
            dl = direct + cap + child_paid
            high = k*(inside+other) + cap + child_paid
        if d % 2:
            total += min(dl, max(whole, high))
        else:
            chains[d] = dl, whole, high, first
    return total
