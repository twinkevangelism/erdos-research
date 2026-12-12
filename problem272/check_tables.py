"""Small arithmetic tables in STAR.md and CLASSIFICATION.md, using integer arithmetic."""
from fractions import Fraction
from itertools import combinations
from math import comb, gcd

primes = [p for p in range(2, 33) if all(p % j for j in range(2, p))]
values = [comb(n, 2) - sum(comb(n//p, 2) for p in primes) - (n*n//4+n-3)
          for n in range(4, 33)]
if values != [0, 1, -1, 1, 0, 1, -1, 3, -1, 4, 2, 2, 1, 8, 2, 10, 6, 7, 5,
              15, 7, 14, 12, 16, 12, 25, 10, 24, 23]:
    raise ValueError(values)
if sum(Fraction(1, p) for p in primes if p <= 29) <= Fraction(3, 2):
    raise ValueError('reciprocal sum')
if sum(Fraction(1, p*p) for p in primes[:4])+Fraction(1, 27) != Fraction(60667, 132300):
    raise ValueError('square reciprocal bound')
excess = {}
for n, delta in enumerate(values, 4):
    for u in range(2, n//2+1):
        v = n-u
        if n*n//4-u*v+delta > 0:
            continue
        coords = [i for i in range(-u, v+1) if i]
        coprime = sum(gcd(i, j) == 1 for i, j in combinations(coords, 2))
        excess[u, v] = u*v+n-2-coprime
if excess != {(2, 2): 1, (2, 4): 0, (3, 3): 0, (4, 4): 1, (4, 6): 0,
              (5, 5): -4, (5, 7): -7, (6, 6): 1}:
    raise ValueError(excess)
print('Prime table verified, full-rectangle excesses', excess)
