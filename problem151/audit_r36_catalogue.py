"""Audit the seven supplied order-17 graph6 records by the raw Ramsey definition."""

from collections import Counter
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_graph6(record):
    require(record and all("?" <= ch <= "~" for ch in record), "invalid graph6 characters")
    order = ord(record[0]) - 63
    require(order < 63, "expected a single-byte graph6 order")
    edge_count = order * (order - 1) // 2
    require(len(record) == 1 + (edge_count + 5) // 6, "incorrect graph6 length")
    payload = [ord(ch) - 63 for ch in record[1:]]
    bits = [(value >> shift) & 1 for value in payload for shift in range(5, -1, -1)]
    pairs = [(a, b) for b in range(order) for a in range(b)]
    require(not any(bits[edge_count:]), "nonzero graph6 padding")
    return order, {edge for edge, bit in zip(pairs, bits) if bit}


def rows_of(order, edges):
    rows = [0] * order
    for a, b in edges:
        rows[a] |= 1 << b
        rows[b] |= 1 << a
    return rows


def isomorphic(left, right):
    degree = ([r.bit_count() for r in left], [r.bit_count() for r in right])
    if sorted(degree[0]) != sorted(degree[1]):
        return False

    def extend(mapping, taken):
        if len(mapping) == len(left):
            return True
        choices = [(u, [v for v in range(len(right))
                        if v not in taken and degree[0][u] == degree[1][v]
                        and all(bool(left[u] & (1 << x)) == bool(right[v] & (1 << y))
                                for x, y in mapping.items())])
                   for u in range(len(left)) if u not in mapping]
        u, targets = min(choices, key=lambda item: len(item[1]))
        return any(extend(mapping | {u: v}, taken | {v}) for v in targets)

    return extend({}, set())


def independent_masks(order, edges, sizes):
    return {size: [sum(1 << v for v in selection)
                   for selection in combinations(range(order), size)
                   if not any(e in edges for e in combinations(selection, 2))]
            for size in sizes}


def check_triangle_free(order, edges):
    for triple in combinations(range(order), 3):
        require(not all(e in edges for e in combinations(triple, 2)), f"triangle {triple}")


def check_base(record):
    order, edges = read_graph6(record)
    require(order == 13 and all(r.bit_count() == 4 for r in rows_of(order, edges)),
            "expected a 4-regular order-13 base")
    check_triangle_free(order, edges)
    masks = independent_masks(order, edges, range(6))
    require(masks[4] and not masks[5], "order-13 independence number must be 4")
    choices = sorted(mask for size in range(5) for mask in masks[size])
    hits3 = [all(mask & a for a in masks[3]) for mask in range(1 << order)]
    hits4 = [all(mask & a for a in masks[4]) for mask in range(1 << order)]
    valid_pairs = triple_checks = completions = 0
    for i, j in combinations_with_replacement(range(len(choices)), 2):
        a, b = choices[i], choices[j]
        if a & b or not hits4[a | b]:
            continue
        valid_pairs += 1
        for c in choices[j:]:
            if c & (a | b) or not hits4[a | c] or not hits4[b | c]:
                continue
            triple_checks += 1
            completions += hits3[a | b | c]
    print(f"degree-three extension: {len(choices)} choices, {valid_pairs} surviving pairs, "
          f"{triple_checks} pair-compatible triples, {completions} completions")
    require(completions == 0, "found a degree-three extension")


def main():
    records = Path(sys.argv[1]).read_text(encoding="ascii").splitlines()
    require(len(records) == len(set(records)) == 7, "expected seven distinct records")
    graphs = []
    for record in records:
        order, edges = read_graph6(record)
        require(order == 17, "expected an order-17 record")
        check_triangle_free(order, edges)
        masks = independent_masks(order, edges, (5, 6))
        require(masks[5] and not masks[6], "order-17 independence number must be 5")
        rows = rows_of(order, edges)
        degree = [r.bit_count() for r in rows]
        require(min(degree) == 4, "order-17 minimum degree must be 4")
        graphs.append(rows)
        print(f"edges={len(edges)} degrees={tuple(sorted(Counter(degree).items()))} "
              f"independent5={len(masks[5])}")
    require(not any(isomorphic(a, b) for a, b in combinations(graphs, 2)),
            "catalogue contains isomorphic records")
    print("Seven pairwise nonisomorphic records meet the raw Ramsey definition")
    base, = Path(sys.argv[2]).read_text(encoding="ascii").splitlines()
    check_base(base)


if __name__ == "__main__":
    main()
