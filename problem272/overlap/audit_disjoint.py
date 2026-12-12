"""Independent spot checks for the AP counts in the disjoint-pair test."""
from itertools import combinations, product
from math import gcd


def demand(condition, evidence):
    if not condition:
        raise ValueError(evidence)


def test(n):
    points = range(1, n+1)
    # List progressions using endpoints, with step given by any divisor.
    aps = []
    for a, b in combinations(points, 2):
        for d in range(1, b-a+1):
            if (b-a) % d == 0:
                aps.append((set(range(a, b+1, d)), d, a % d))

    def g(row):
        return gcd(*(t-min(row) for t in row))

    def through(row):
        return sum((1+(min(row)-1)//d)*(1+(n-max(row))//d)
                   for d in range(1, g(row)+1) if g(row) % d == 0)

    count = 0
    for quad in combinations(points, 4):
        adjust = through(quad)-sum(map(through, combinations(quad, 3)))
        for b in quad[1:]:
            left = {quad[0], b}
            right = set(quad)-left
            exact = [(a,d,r) for a,d,r in aps if a & left and a & right]
            raw = adjust+sum(map(through, product(left, right)))
            demand(raw == len(exact), (n, quad, b, raw, len(exact)))
            loss = 0
            direct = 0
            for d in range(2, (n-1)//2+1):
                freq = [0]*d
                for l in range(1, n-2*d+1):
                    eligible = set(range(l, n+1, d))
                    if not (eligible & left and eligible & right):
                        continue
                    r = max(l+2*d, min(eligible & left), min(eligible & right))
                    freq[l % d] += 1+(n-r)//d
                loss += sum(freq)-max(freq)
                counts = [0]*d
                for a, step, r in exact:
                    if step == d and len(a) >= 3:
                        counts[r] += 1
                demand(freq == counts, (n, quad, d, b, freq, counts))
                direct += sum(counts)-max(counts)
            demand(loss == direct, (n, quad, b, loss, direct))
            count += 1
    print(n, count, "passed")


for order in range(4, 17):
    test(order)
