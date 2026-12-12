"""Check the two pinned adjacency arrays independently of the Palomar proof trees."""

from itertools import combinations
from pathlib import Path
import re
import sys


def vertices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def independence(rows, remaining):
    if not remaining:
        return 0
    v = max(vertices(remaining), key=lambda x: (rows[x] & remaining).bit_count())
    if not rows[v] & remaining:
        return remaining.bit_count()
    rest = remaining ^ (1 << v)
    return max(1 + independence(rows, rest & ~rows[v]), independence(rows, rest))


def verify(root, order, first, alpha):
    file = root / "Proofs" / f"RamseyBound{order}.lean"
    match = re.search(rf"h3Rows{order} : Array Nat :=\s*#\[([\d,\s]+)\]", file.read_text())
    rows = [int(item) for item in match[1].split(",")]
    assert len(rows) == order
    for v, row in enumerate(rows):
        assert 0 <= row < 1 << order and not row & (1 << v)
        for w in vertices(row):
            assert rows[w] & (1 << v) and not row & rows[w]
    brute = max(mask.bit_count() for mask in range(1 << 12)
                if all(not rows[i] & (1 << j) for i, j in combinations(vertices(mask), 2)))
    assert independence(rows, (1 << 12) - 1) == brute
    for n in range(first, order + 1):
        subset = (1 << n) - 1
        edges = sum((rows[v] & subset).bit_count() for v in range(n)) // 2
        actual = independence(rows, subset)
        print(f"source={order} n={n} edges={edges} alpha={actual}")
        assert actual == alpha


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    verify(Path(sys.argv[1]), 46, 41, 10)
    verify(Path(sys.argv[1]), 52, 50, 11)
