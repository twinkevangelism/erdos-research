"""Exact small rectangle checks and arithmetic for the omission bounds.
No input files, floating point, network, nonstandard modules or asserts.
"""
from fractions import Fraction as Q
from math import gcd


def require(ok, info):
    if not ok:
        raise ArithmeticError(info)


def rectangles():
    # Rectangles with both sides nonempty and t < 320.
    # X[l][r] counts coprime mixed pairs of magnitudes <= l, <= r.
    x = [[0] * 320 for _ in range(320)]
    same = [0] * 320
    for l in range(1, 320):
        same[l] = same[l-1] + sum(gcd(i, l) == 1 for i in range(1, l))
        for r in range(1, 320):
            x[l][r] = (x[l-1][r] + x[l][r-1] - x[l-1][r-1]
                       + (gcd(l, r) == 1))
    records = {10: [], 8: []}
    count = 0
    for l in range(1, 160):
        for r in range(max(l, 3-l), 320-l):
            count += 1
            d = (l+1)*(r+1) - (5 if l == 1 else 6)
            p = same[l] + same[r] + x[l][r] - (2 if l == 1 else 3)
            for q in records:
                score = q*d - (q-1)*p
                if score > (records[q][-1][2] if records[q] else 0):
                    if records[q] and records[q][-1][0] == l:
                        records[q].pop()
                    records[q].append((l, r, score))
    print("Rectangles checked", count)
    for q, record in records.items():
        total, previous = Q(0), 0
        for l, r, value in record:
            total += Q(value-previous, q*l)
            previous = value
        print("q", q, "record (l,r,value)", record, "sum", total)
        require(total == {10: Q(59,40), 8: Q(941,480)}[q], (q,total))
    # For t>=320, C >= 0.292 t^2 - 0.68 t -1.
    sigma = sum(Q(1,k*k) for k in (2,3,5,7)) + Q(1,27)
    sigma -= sum(Q(1,k*k) for k in (6,10,14))
    require((1-sigma)/2 >= Q(292,1000), sigma)
    require(2*sum(Q(1,k) for k in (6,10,14)) <= Q(68,100), "linear")
    require(Q(55,10000)*320 > Q(1595,1000), "tail")


def thresholds():
    for q, error, cuts in [
        (10, Q(13,16), [(344,567),(187,411)]),
        (8, Q(1031,960), [(323,501),(198,377)]),
        (2, Q(1,8), [(44,89),(15,58)]),
    ]:
        for empty in [False, True]:
            def bound(n):
                u = Q(3*n-8,10)
                w = n-1 if empty else u
                return 2+w+u*(u-1)/(2*q)-error*(n-1)
            for k, n in enumerate(cuts[empty], 1):
                require(bound(n) >= k*n and bound(n+1)-bound(n) >= k,
                        (q, empty, k, n, bound(n)))
                print("q", q, "empty transversal graph", empty, "r >", k, "n for n >=", n)


if __name__ == "__main__":
    rectangles()
    thresholds()
