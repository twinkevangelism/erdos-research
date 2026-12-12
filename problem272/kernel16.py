"""Signed-rank kernel on the AP rows at order 16. No input files."""
from itertools import chain

N = 16
PRIME = 1013


def interval(start, length, step=1):
    if start < 0 or start + step * (length - 1) >= N:
        raise ValueError((start, length, step))
    return sum(1 << (start + step * i) for i in range(length))


AP = {1: [1 << x for x in range(N)]}
for length in range(2, 11):
    AP[length] = [interval(start, length, step)
                  for step in range(1, N)
                  for start in range(N - (length - 1) * step)]
COLUMNS = [0, *chain.from_iterable(AP[j] for j in (1, 2, 3, 4))]
ALL_COLUMNS = COLUMNS + AP[6] + AP[7] + AP[8]
# Reserve the ten alternate-point columns for cancellation in the rank bound.
SPARSE = {interval(s, 4, 2) for s in range(10)}
COLUMNS = [m for m in COLUMNS if m not in SPARSE]


def insert(basis, mask):
    """Echelon reduction modulo PRIME. Existing basis rows are immutable."""
    row = [int(mask & c == c) for c in COLUMNS]
    for j in range(len(row)):
        if not row[j]:
            continue
        if j not in basis:
            inv = pow(row[j], -1, PRIME)
            basis[j] = tuple(x * inv % PRIME for x in row)
            return True
        factor = row[j]
        row = [(x - factor * y) % PRIME for x, y in zip(row, basis[j])]
    return False


def relation(positive, negative):
    """Verify every column of a signed relation over the integers."""
    for c in ALL_COLUMNS:
        if sum(m & c == c for m in positive) != sum(m & c == c for m in negative):
            raise ValueError(("nonzero column", c, positive, negative))


def main():
    if any(PRIME % k == 0 for k in range(2, 32)):
        raise ValueError("modulus")
    if len(COLUMNS) != 218 or len(ALL_COLUMNS) != 271:
        raise ValueError("column count")
    basis = {}
    for j in (3, 4, 5, 6, 7, 8, 10):
        for m in AP[j]:
            if not insert(basis, m):
                raise ValueError(("dependent base row", j, m))
    if len(basis) != 165 or len(AP[9]) != 8:
        raise ValueError("row counts")
    for s in range(8):
        relation([interval(s, 9), interval(s + 1, 7),
                  interval(s, 4, 2), interval(s + 2, 4, 2)],
                 [interval(s, 8), interval(s + 1, 8),
                  interval(s, 5, 2), interval(s + 2, 3, 2)])
    exceptional = {interval(u + 3, 2, 3) for u in range(7)}
    if len(AP[2]) != 120 or len(exceptional) != 7:
        raise ValueError("pair counts")
    for pair in AP[2]:
        if insert(basis.copy(), pair) != (pair not in exceptional):
            raise ValueError(("pair extension", pair))
    for u in range(7):
        relation([interval(u + 3, 2, 3), interval(u, 4, 3),
                  interval(u, 9), interval(u + 1, 9)],
                 [interval(u, 3, 3), interval(u + 3, 3, 3),
                  interval(u, 10), interval(u + 1, 8)])
    print("165 independent rows in 218 columns modulo 1013")
    print("8 integer nine-term relations")
    print("120 pair extensions, 7 exceptional with integer relations")


if __name__ == "__main__":
    main()
