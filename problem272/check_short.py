"""Finite diagonal audit at orders 13 and 14, allowing all pair members."""
from itertools import combinations
from math import comb


def is_ap(row):
    return bool(row) and len({y - x for x, y in zip(row, row[1:])}) <= 1


def check(n, expected_aps, expected_zeros, expected_positive):
    universe = tuple(range(1, n + 1))
    lengths = (3, 4, 6, 7)
    aps = {k: [frozenset(t) for t in combinations(universe, k) if is_ap(t)]
           for k in lengths}
    counts = tuple(len(aps[k]) for k in lengths)
    if counts != expected_aps:
        raise ValueError((n, counts))
    zeros = positive = 0
    for size in range(1, n + 1):
        for row in combinations(universe, size):
            points = frozenset(row)
            if any(t <= points for t in aps[7]):
                continue
            value = comb(size - 1, 2) - sum(
                t <= points for k in (3, 4, 6) for t in aps[k]
            )
            if value < 0 or (value == 0) != is_ap(row):
                raise ValueError((n, row, value))
            if value == 0:
                zeros += 1
            else:
                positive += 1
    if (zeros, positive) != (expected_zeros, expected_positive):
        raise ValueError((n, zeros, positive))
    print(f"n={n} progs_7={counts[-1]} checked={zeros + positive} "
          f"AP_zero={zeros} non_AP_positive={positive}")


if __name__ == "__main__":
    check(13, (36, 22, 11, 8), 175, 7716)
    check(14, (42, 26, 13, 10), 204, 15427)
