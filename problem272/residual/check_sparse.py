"""Finite checks for the trace lemma and the obstruction in SPARSE.md."""
from itertools import combinations


def ap(s):
    v = sorted(s)
    return len(set(b-a for a, b in zip(v, v[1:]))) <= 1


def check():
    q = frozenset(range(7))
    d3 = frozenset((0, 3, 6))
    d4 = frozenset((0, 2, 4, 6))
    traces = [frozenset(s) for i in range(8) for s in combinations(q, i) if ap(s)]
    for t in (d3, d4, q - {0}, q - {6}):
        if {s for s in traces if t <= s} != {t, q}:
            raise ValueError(("trace", t))

    left = q | {-2}
    right = q | {8}
    six = [left, right, q - {0}, q - {6}, frozenset((0, 1)), frozenset((0, 2))]
    if frozenset.intersection(*six) or not all(
        s & t and ap(s & t) for s, t in combinations(six, 2)
    ):
        raise ValueError("invalid six-row example")
    for s in (left, right):
        counts = tuple(sum(ap(a) for a in combinations(s, k)) for k in (3, 4, 6, 7, 8))
        if counts != (12, 6, 2, 1, 0):
            raise ValueError(("unexpected scores", counts))
    if any((u <= s) != (q <= s) for s in six for u in (d3, d4)):
        raise ValueError("unexpected sparse witness")

    coefficients = {}
    endpoints = {0, 6}
    for base, sign in ((q, 1), (d4, -1)):
        for trim in (set(), {0}, {6}, endpoints):
            coefficients[base - trim] = sign*(-1)**len(trim)
    family = list(coefficients) + [frozenset((2, 3)), frozenset((3, 4))]
    if len(set(family)) != 10 or frozenset.intersection(*family):
        raise ValueError("size or common point")
    if not all(s in traces for s in family):
        raise ValueError("row outside progression list")
    if not all(s & t and ap(s & t) for s, t in combinations(family, 2)):
        raise ValueError("invalid pair")
    for t in traces:
        if len(t) == 5:
            continue
        val = sum(c for s, c in coefficients.items() if t <= s)
        if val != int(t == d3 or t == q):
            raise ValueError(("residual column", t, val))
    if any((d3 <= s) != (q <= s) for s in family):
        raise ValueError("column mismatch")
    print(len(traces), "traces including empty, four exact identities.")
    print("Six-row example verified at the old threshold L_Q = 1.")
    print("Ten valid rows, only D3 and Q have nonzero signed sums.")


if __name__ == "__main__":
    check()
