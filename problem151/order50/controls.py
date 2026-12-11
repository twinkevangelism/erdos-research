"""Direct small-graph tests of safe deletion and the marked-clique inequalities."""

from functools import lru_cache
from itertools import combinations
import sys


def bits(mask):
    while mask:
        v = mask & -mask
        yield v
        mask ^= v


@lru_cache(maxsize=4096)
def forbidden(rows, vertices):
    maximal = []
    clique = vertices
    while clique:
        if clique.bit_count() >= 2:
            common = vertices
            for v in bits(clique):
                row = rows[v.bit_length() - 1]
                if clique & ~(row | v):
                    break
                common &= row
            else:
                if not common:
                    maximal.append(clique)
        clique = (clique - 1) & vertices
    return maximal


def beta(rows, vertices):
    blocks = forbidden(rows, vertices)
    best = 0
    mask = vertices
    while mask:
        if mask.bit_count() > best and all(c & mask != c for c in blocks):
            best = mask.bit_count()
        mask = (mask - 1) & vertices
    return best


def check(rows):
    vertices = (1 << len(rows)) - 1
    neighbors = {v: rows[v.bit_length() - 1] for v in bits(vertices)}
    blocks = forbidden(rows, vertices)
    b = beta(rows, vertices)
    assert all(row.bit_count() <= b for row in rows)
    safe = set()
    for x, y in combinations(neighbors, 2):
        if not neighbors[x] & y:
            continue
        kept = vertices & ~(x | (neighbors[x] & ~neighbors[y]))
        assert beta(rows, kept) < b
        changed = list(rows)
        changed[x.bit_length() - 1] ^= y
        changed[y.bit_length() - 1] ^= x
        after = forbidden(tuple(changed), vertices)
        actual = all(any(c & d == d for d in after) for c in blocks)
        predicted = all(c.bit_count() >= 3 and any(
            all(d == c or (c ^ v) & ~d for d in blocks) for v in (x, y))
            for c in blocks if c & x and c & y)
        assert predicted == actual
        if actual:
            safe.add(x | y)
    tested = 0
    for clique in blocks:
        q = clique.bit_count()
        if q < 3:
            continue
        tested += 1
        exterior = vertices ^ clique
        anchors = list(bits(clique))
        support = {i: neighbors[i] & exterior for i in anchors}
        traces = {v: neighbors[v] & clique for v in bits(exterior)}
        zeros = sum(v for v in traces if not traces[v])
        z = zeros.bit_count()
        a = b - q + 1
        twice_e = sum((neighbors[v] & zeros).bit_count() for v in bits(zeros))
        excess = sum(max(0, t.bit_count() - 1) for t in traces.values())
        if q >= 4 and excess < 2 * q - 2:
            assert any(edge & clique == edge for edge in safe)
        for i in anchors:
            signatures = [support[i] & support[j] for j in anchors if i != j]
            for x, y in combinations([j for j in anchors if j != i], 2):
                if not (support[x] ^ support[y]) & support[i]:
                    assert (i | x) in safe and (i | y) in safe
            if not safe:
                assert len(set(signatures)) == q - 1
        crossing = {}
        lower = {}
        demand = {}
        for i, group in support.items():
            r = zeros | group
            assert beta(rows, r) <= a
            size = group.bit_count()
            deficit = a - size
            missed = sum(v for v in bits(zeros) if not neighbors[v] & group)
            assert beta(rows, missed) <= deficit
            hits = z - missed.bit_count()
            lower[i] = max(hits, 2 * hits - (deficit + 1) * size)
            crossing[i] = sum((neighbors[v] & group).bit_count() for v in bits(zeros))
            demand[i] = sum((neighbors[v] & r).bit_count() for v in bits(r)) - a * size
            assert lower[i] <= crossing[i] and demand[i] <= twice_e + crossing[i]
        chosen = clique
        while chosen:
            budget = b * z + sum(max(0, (t & chosen).bit_count() - 1)
                                 * min(a, b - t.bit_count()) for t in traces.values())
            assert twice_e + sum(crossing[i] for i in bits(chosen)) <= budget
            k = chosen.bit_count()
            assert sum(demand[i] + (k - 1) * lower[i] for i in bits(chosen)) <= k * budget
            chosen = (chosen - 1) & clique
    return tested, len(safe)


def run(n):
    pairs = list(combinations(range(n), 2))
    tested = deletions = 0
    for mask in range(1 << len(pairs)):
        rows = [0] * n
        for pos, (i, j) in enumerate(pairs):
            if mask & (1 << pos):
                rows[i] |= 1 << j
                rows[j] |= 1 << i
        marks, safe = check(tuple(rows))
        tested += marks
        deletions += safe
    print(f"n={n} graphs={1 << len(pairs)} marks={tested} safe={deletions}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    for order in range(1, 6 if sys.argv[1:] == ["--pilot"] else 7):
        run(order)
