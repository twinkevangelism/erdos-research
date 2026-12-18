"""Modular check for unit vectors paired across the signed identity."""
from kernel16 import AP, PRIME, interval
from sparse16 import COLUMNS as SMALL, ROWS

COLUMNS = [0] + [m for k in (1, 2, 3, 4) for m in AP[k]]
BASE = [m for k in (3, 4, 5, 6, 7, 8, 10) for m in AP[k]]
EXCEPTIONAL = {interval(s + 3, 2, 3) for s in range(7)}


def insert(basis, row):
    while row:
        c = max(row)
        if c not in basis:
            inv = pow(row[c], -1, PRIME)
            basis[c] = {k: v*inv % PRIME for k, v in row.items()}
            return True
        factor = row[c]
        for k, v in basis[c].items():
            w = (row.get(k, 0) - factor*v) % PRIME
            if w:
                row[k] = w
            else:
                row.pop(k, None)
    return False


def incidence(m, columns=COLUMNS):
    return {c: 1 for c in columns if m & c == c}


def main():
    if PRIME != 1013 or any(PRIME % k == 0 for k in range(2, 32)):
        raise ValueError("modulus")
    basis = {}
    for m in BASE:
        if not insert(basis, incidence(m)):
            raise ValueError(("base", m))
    for s in range(14):
        for j in (0, 1):
            t, p = interval(s, 3), interval(s + j, 2)
            if t not in COLUMNS or p not in COLUMNS or not insert(basis, {t: 1, p: 1}):
                raise ValueError(("extension", t, p))
    if (len(COLUMNS), len(BASE), len(basis), len(AP[2])) != (228, 165, 193, 120):
        raise ValueError("catalogue")
    for p in AP[2]:
        if insert(basis.copy(), incidence(p)) != (p not in EXCEPTIONAL):
            raise ValueError(("pair", p))
    print("165 base rows and 28 extra rows independent, 7 exceptional pairs")


    # Test the left pairs on the smaller matrix of SPARSE16.md.
    small = {}
    for m in ROWS:
        insert(small, incidence(m, SMALL))
    for member in [0] + AP[2]:
        extended = small.copy()
        if member:
            insert(extended, incidence(member, SMALL))
        for s in range(14):
            if member == interval(s + 1, 2):
                continue
            t, p = interval(s, 3), interval(s, 2)
            if t not in SMALL or p not in SMALL or not insert(extended, {t: 1, p: 1}):
                raise ValueError(("small extension", member, s))
    print("One-sided extensions verified for all 121 pair cases")


if __name__ == "__main__":
    main()
