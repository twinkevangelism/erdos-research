"""Check the order-60 lower witness and replay the order-50 incidence ledger."""
from itertools import combinations
from pathlib import Path
import sys

import census
import jump
import swaps
import witnesses


def find(rows, available, need):
    if need == 0:
        return ()
    while available.bit_count() >= need:
        bit = available & -available
        available ^= bit
        v = bit.bit_length() - 1
        tail = find(rows, available & ~rows[v], need - 1)
        if tail is not None:
            return (v,) + tail
    return None


def main():
    if not __debug__:
        raise SystemExit("Enable assertions")
    lines = Path(__file__).with_name("ramsey60.txt").read_text().splitlines()
    assert len(lines) == 60 and all(len(line) == 60 for line in lines)
    rows = [int(line[::-1], 2) for line in lines]
    for i, row in enumerate(rows):
        assert not row & (1 << i)
        for j, other in enumerate(rows):
            assert (row >> j) % 2 == (other >> i) % 2
            if row & (1 << j):
                assert not row & other
    assert sum(row.bit_count() for row in rows) == 698
    def independent(group):
        return all(lines[i][j] == '0' for i, j in combinations(group, 2))

    for k in range(21):
        first = next((s for s in combinations(range(20), k) if independent(s)), None)
        assert first == find(rows, (1 << 20) - 1, k)
    print("pilot passed")
    if "--pilot" in sys.argv:
        return
    group = find(rows, (1 << 60) - 1, 12)
    assert len(group) == 12 and independent(group)
    assert find(rows, (1 << 60) - 1, 13) is None
    assert witnesses.independence(rows, (1 << 60) - 1) == 12
    print("order 60, 349 edges, alpha 12, zero-based witness", group)

    profiles, _ = census.census(7, 2)
    saved = Path(__file__).with_name("census.tsv").read_text()
    assert saved == "\n".join(census.ledger(profiles)) + "\n"
    for profile in profiles:
        excess = sum(count * (mask.bit_count() - 1)
                     for mask, count in enumerate(profile, 1))
        assert excess < 6
        shared = tuple(m for m,c in enumerate(profile,1) if m.bit_count()>1 for _ in range(c))
        assert jump.signatures(shared) is None
        sizes = tuple(sum(c for m,c in enumerate(profile,1) if m >> k & 1) for k in range(4))
        z = 46-sum(profile)
        spokes = swaps.spoke_test(shared, sizes, z)
        assert not (jump.signatures(shared) is not None and spokes)
    print(len(profiles), "orbits,", sum(profiles.values()), "labels, zero surviving")


if __name__ == "__main__":
    main()
