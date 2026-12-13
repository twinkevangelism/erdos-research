"""Independent count of cross-incidence orbits, before testing pairs of rows."""
from collections import Counter
from functools import cache
from itertools import combinations
from math import comb, factorial, gcd, prod
from pathlib import Path


@cache
def classes(n):
    # Classify by the cycle containing label zero, then permute the rest.
    if not n:
        return Counter({(): 1})
    out = Counter()
    for a in range(1, n+1):
        choices = comb(n-1, a-1)*factorial(a-1)
        for suffix, number in classes(n-a).items():
            out[tuple(sorted((a,)+suffix))] += choices*number
    return out


@cache
def choices(rows, b, threshold):
    coeff = [1]
    for a in rows:
        g = gcd(a, b)
        step = a//g
        for _ in range(g):
            coeff = [x+y for x,y in zip(coeff+[0]*step, [0]*step+coeff)]
    return sum(coeff[max(0, threshold):])


def fixed(rows, cols, k):
    # Exclude full rows by inclusion-exclusion on the row cycles.
    count = 0
    for j in range(len(rows)+1):
        for keep in combinations(rows, j):
            threshold = k - (sum(rows)-sum(keep))
            count += (-1)**(len(rows)-j)*prod(choices(keep,b,threshold) for b in cols)
    return count


def count_profiles(n, k):
    r = k+2
    m = n-r
    fixed_sum = sum(p*q*fixed(rows,cols,k)
                    for rows,p in classes(m).items() for cols,q in classes(r).items())
    answer, rem = divmod(fixed_sum, factorial(m)*factorial(r))
    if rem:
        raise ValueError('non-integral average')
    return answer


if __name__ == '__main__':
    for k in range(1, 6):
        count = count_profiles(12,k)
        print(k, count)
