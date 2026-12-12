"""Check the last minimum-residual cuts in the pure order-14 and order-16 profiles."""

from collections import defaultdict
from itertools import combinations
from pathlib import Path

from attachment_masks import graph6_rows
from sixteen import check_catalogue, independent, read_residual, relabelled


ROOT = Path(__file__).resolve().parent


def degrees(rows):
    return tuple(sorted(row.bit_count() for row in rows))


def catalogue(order, edges, count):
    path = ROOT / f"ramsey_37_{order}_{edges}.g6"
    graphs = [graph6_rows(line) for line in path.read_text().splitlines()]
    assert len(graphs) == count
    by_degree = defaultdict(list)
    for rows in graphs:
        assert len(rows) == order and sum(row.bit_count() for row in rows) == 2 * edges
        assert max(map(int.bit_count, rows)) <= 6
        assert all(not rows[v] & rows[w] for v, w in combinations(range(order), 2)
                   if rows[v] >> w & 1)
        assert not independent(rows, 7)
        group = by_degree[degrees(rows)]
        assert all(next(relabelled(rows, previous, rows), None) is None for previous in group)
        group.append(rows)
    return graphs


def zero_cuts(graphs, size, inside, cross, saturated=False):
    for rows in graphs:
        for slots in combinations(range(len(rows)), size):
            mask = sum(1 << a for a in slots)
            if sum((rows[a] & mask).bit_count() for a in slots) != 2 * inside:
                continue
            zeros = [z for z in range(len(rows)) if not mask >> z & 1]
            attachments = [rows[z] & mask for z in zeros]
            if sum(a.bit_count() for a in attachments) != cross:
                continue
            if saturated:
                sole = [a for a in attachments if a.bit_count() == 1]
                if not all(attachments) or len(sole) != len(set(sole)):
                    continue
            yield tuple(sum(1 << j for j, w in enumerate(zeros) if rows[z] >> w & 1)
                        for z in zeros)


def main():
    order19 = [read_residual(line.split()) for line in
               (ROOT / "ramsey_37_19_37.hex").read_text().splitlines()]
    check_catalogue(order19)
    order20 = catalogue(20, 44, 15)
    order21 = catalogue(21, 51, 4)
    small_cuts = defaultdict(list)
    for zero in zero_cuts(order19, 5, 1, 15):
        small_cuts[degrees(zero)].append(zero)
    large_cuts = list(zero_cuts(order20, 6, 0, 23, saturated=True))
    assert sum(map(len, small_cuts.values())) == 2188 and len(large_cuts) == 11
    for zero in large_cuts:
        assert all(next(relabelled(zero, candidate, zero), None) is None
                   for candidate in small_cuts[degrees(zero)])
    assert not list(zero_cuts(order21, 5, 1, 17))
    assert not list(zero_cuts(order21, 5, 1, 16))
    print("Order-19 and order-20 cuts: 2188 and 11, with no common zero graph")
    print("Order-21 cuts at 16 or 17 attachments: 0")


if __name__ == "__main__":
    main()
