"""Check every potential Hall obstruction to the non-AP matching on [3] to [9].

Each vertex is a non-AP through a specified pair. A clique is an
admissible subfamily. Checking every clique tests the union condition on
all subfamilies, which is equivalent to existence of the matching.
"""
from itertools import combinations
from math import comb


def is_ap(mask):
    points = [i for i in range(mask.bit_length()) if (mask >> i) & 1]
    return all(z - y == y - x for x, y, z in zip(points, points[1:], points[2:]))


def verify(n):
    ap = [is_ap(mask) for mask in range(1 << n)]
    families = 0
    maximum = 0
    for x, y in combinations(range(n), 2):
        pair = (1 << x) | (1 << y)
        rows = [s for s in range(1 << n) if (s & pair) == pair and not ap[s]]
        higher = [sum(1 << j for j in range(i + 1, len(rows)) if ap[s & rows[j]])
                  for i, s in enumerate(rows)]

        def visit(candidates, used, size):
            nonlocal families, maximum
            while candidates:
                bit = candidates & -candidates
                candidates ^= bit
                i = bit.bit_length() - 1
                union = used | (rows[i] ^ pair)
                if union.bit_count() < size + 1:
                    raise ValueError((n, x, y, size + 1, union))
                families += 1
                maximum = max(maximum, size + 1)
                visit(candidates & higher[i], union, size + 1)

        visit((1 << len(rows)) - 1, 0, 0)
    if n % 2 == 0 and maximum != n - 2:
        raise ValueError("missed sharp example")
    return families, maximum


def first_hit(n, r, s):
    """First-hit bound for r points, each with an avoider of size <= s."""
    return sum(comb(n-i, 2) - comb(max(0, n-i-s), 2) for i in range(1, r+1))


def ap_bound(n):
    return max(3, n-1) + sum(((n-1)//d+2)**2//4-3 for d in range(1, (n-1)//2+1))


def threshold(n, r):
    room = 1 + comb(n, 2) - ap_bound(n)
    return max(s for s in range(n) if first_hit(n, r, s) <= room)


if __name__ == "__main__":
    for n in range(3, 10):
        print(n, *verify(n))
    print("n AP_bound max_s_for_r=1,2,3,4")
    for n in (16, 32, 64, 128, 256, 512, 1024):
        print(n, ap_bound(n), *(threshold(n, r) for r in range(1, 5)))
