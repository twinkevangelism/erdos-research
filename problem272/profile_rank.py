"""Order-16 profile checks, adapted from residual/residual.py."""
from itertools import combinations
from math import comb

N, PRIME = 16, 1009


def mask(*args):
    return sum(1 << x for x in args)


APS = {k: [mask(*(a + j*d for j in range(k)))
           for d in range(1, N) for a in range(N - (k-1)*d)]
       for k in range(2, 11)}
APS[1] = [1 << x for x in range(N)]
ELEVEN = {((1 << 11) - 1) << j for j in range(6)}
COLUMNS = [0] + sum((APS[k] for k in range(1, 5)), [])


def check_diagonal():
    progs = set(sum(APS.values(), []))
    checked = 0
    for m in range(1, 1 << N):
        k = m.bit_count()
        if k > 11 or (k == 11 and m in ELEVEN):
            continue
        a, b, c, d, e = (sum(m & t == t for t in APS[j])
                         for j in (3, 4, 6, 7, 8))
        D = comb(k - 1, 2) - a - b - c
        q = D + d - e
        if m in progs:
            if q != 0:
                raise ValueError(("AP score", m))
        elif q <= 0:
            raise ValueError(("non-AP score", m, D, d, e))
        checked += 1
    print("Scores verified for", checked, "nonempty sets.")


def add(basis, m):
    row = [int(m & col == col) for col in COLUMNS]
    for j in range(len(row)):
        a = row[j]
        if a == 0:
            continue
        if j in basis:
            row = [(u - a*v) % PRIME for u,v in zip(row, basis[j])]
        else:
            scale = pow(a, -1, PRIME)
            basis[j] = [(u * scale) % PRIME for u in row]
            return True
    return False


def check_rank():
    base = {}
    for k in range(3, 9):
        for m in APS[k]:
            if not add(base, m):
                raise ValueError(("AP row", m))
    print("Full base rank", len(base), "modulo", PRIME)

    for triple in combinations(range(N), 3):
        triangle = base.copy()
        for x, y in combinations(triple, 2):
            if not add(triangle, mask(x,y)):
                raise ValueError(("triangle", triple, x, y))
    print("All", comb(N, 3), "triangle extensions have full rank.")

    for x in range(N):
        star = base.copy()
        leaves = [y for y in range(N) if y != x]
        for y in leaves:
            add(star, mask(x, y))
        r = min(x, N-1-x) // 2
        if len(base) + len(leaves) - len(star) != max(0, r-1):
            raise ValueError(("star rank", x, len(star)))
        for d in range(1, r+1):
            A, B, C, D, E = range(x-2*d, x+2*d+1, d)
            signed_masks = [(1,mask(A,B,C,D,E)), (-1,mask(A,B,C,D)),
                            (-1,mask(B,C,D,E)), (1,mask(B,C,D)),
                            (-1,mask(A,C,E)), (1,mask(A,C)), (1,mask(C,E))]
            for col in COLUMNS:
                if sum(t for t,m in signed_masks if m & col == col) != int(col in (0, 1 << x)):
                    raise ValueError(("window expansion", x, d, col))
    print("All 16 star extensions and signed windows verified.")


if __name__ == "__main__":
    check_diagonal()
    check_rank()
