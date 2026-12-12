"""Replay the residual catalogue and degree-budget exclusions at 15 and 16."""

import argparse
from collections import defaultdict
from itertools import combinations, combinations_with_replacement
import json
from pathlib import Path



def read_residual(words):
    encoded = 0
    for word in words:
        encoded = (encoded << 32) | int(word, 16)
    assert len(words) == 6 and encoded.bit_length() <= 171
    rows = [0] * 19
    for bit, (u, v) in enumerate(combinations(range(19), 2)):
        if encoded >> (170 - bit) & 1:
            rows[u] |= 1 << v
            rows[v] |= 1 << u
    return tuple(rows)


def independent(rows, size):
    def search(allowed, left):
        if not left:
            return True
        while allowed.bit_count() >= left:
            bit = allowed & -allowed
            allowed ^= bit
            if search(allowed & ~rows[bit.bit_length() - 1], left - 1):
                return True
        return False

    return search((1 << len(rows)) - 1, size)


def relabelled(source, target, vector):
    """Yield degree vectors under all exact isomorphisms source → target."""
    degrees = tuple(row.bit_count() for row in target)
    permutation = [-1] * len(source)

    def visit(unused):
        if not unused:
            result = [0] * len(vector)
            for i, j in enumerate(permutation):
                result[j] = vector[i]
            yield tuple(result)
            return
        assigned = [(i, j) for i, j in enumerate(permutation) if j >= 0]
        domains = {}
        for i, j in enumerate(permutation):
            if j < 0:
                domains[i] = [v for v in unused if source[i].bit_count() == degrees[v]
                              and all((source[i] >> a & 1) == (target[v] >> b & 1)
                                      for a, b in assigned)]
        i = min(domains, key=lambda v: len(domains[v]))
        for j in domains[i]:
            permutation[i] = j
            yield from visit(unused - {j})
            permutation[i] = -1

    yield from visit(set(range(len(target))))


def check_catalogue(catalogue):
    assert len(catalogue) == 11
    by_degrees = defaultdict(list)
    for rows in catalogue:
        assert sum(row.bit_count() for row in rows) == 74
        assert all(not rows[a] & rows[b] for a, b in combinations(range(19), 2)
                   if rows[a] >> b & 1)
        assert not independent(rows, 7)
        key = tuple(sorted(row.bit_count() for row in rows))
        assert all(next(relabelled(rows, old, (0,) * 19), None) is None
                   for old in by_degrees[key])
        by_degrees[key].append(rows)


def partitions(rows, edges):
    for slots in combinations(range(19), 6):
        boundary = sum(1 << a for a in slots)
        inside = [(a, b) for a, b in combinations(slots, 2) if rows[a] >> b & 1]
        if len(inside) != 16 - edges:
            continue
        zeros = tuple(z for z in range(19) if not (boundary >> z & 1))
        neighborhoods = [rows[z] & boundary for z in zeros]
        degrees = tuple(p.bit_count() for p in neighborhoods)
        if not all(degrees) or sum(degrees) != 21:
            continue
        sole = [p for p in neighborhoods if p.bit_count() == 1]
        if len(sole) != len(set(sole)):
            continue
        zero = tuple(sum(1 << j for j, w in enumerate(zeros) if rows[z] >> w & 1)
                     for z in zeros)
        yield zero, degrees, slots


def classes(records):
    groups = defaultdict(list)
    for key, rows, degrees in records:
        groups[tuple(sorted(row.bit_count() for row in rows))].append((key, rows, degrees))
    for group in groups.values():
        while group:
            key, rows, degrees = group.pop()
            vectors = set(relabelled(rows, rows, degrees))
            remaining = []
            for other, candidate, values in group:
                transferred = set(relabelled(candidate, rows, values))
                if transferred:
                    vectors.update(transferred)
                else:
                    remaining.append((other, candidate, values))
            group = remaining
            yield key, rows, sorted(vectors)


def analyse(catalogue):
    check_catalogue(catalogue)
    records = []
    counts = []
    for i, rows in enumerate(catalogue, 1):
        parts = list(partitions(rows, 16))
        adjacent = list(partitions(rows, 15))
        counts.append({"catalogue": i, "six_slots": len(parts),
                       "six_owners": sum(degrees.count(1) == 6 for _, degrees, _ in parts),
                       "adjacent_slot_cuts": len(adjacent),
                       "15_edge_cuts": sum(degrees.count(1) == 5 for _, degrees, _ in adjacent)})
        records.extend(((i, slots), zero, vector) for zero, vector, slots in parts)
    assert len(records) == 111
    assert not any(row["15_edge_cuts"] for row in counts)
    rejected = []
    for key, rows, vectors in classes(records):
        witnesses = []
        for a, b, c in combinations_with_replacement(range(len(vectors)), 3):
            # A fourth saturated anchor still needs at least one neighbor.
            witness = next((v for v, row in enumerate(rows)
                            if row.bit_count() + vectors[a][v] + vectors[b][v] + vectors[c][v] >= 9),
                           None)
            assert witness is not None
            witnesses.append((a, b, c, witness))
        rejected.append({"catalogue": key[0], "slots": key[1],
                         "options": vectors, "degree_witnesses": witnesses})
    return {"residual_counts": counts, "zero_classes": rejected}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--replay", type=Path)
    args = p.parse_args()
    catalogue = [read_residual(line.split()) for line in
                 Path(__file__).with_name("ramsey_37_19_37.hex").read_text().splitlines()]
    result = analyse(catalogue)
    if args.replay:
        assert json.loads(args.replay.read_text()) == json.loads(json.dumps(result))
        print(sum(r["six_slots"] for r in result["residual_counts"]), "independent slot cuts",
              sum(r["adjacent_slot_cuts"] for r in result["residual_counts"]), "adjacent slot cuts")
        print(f"{len(result['zero_classes'])} zero classes",
              sum(len(c["options"]) for c in result["zero_classes"]), "attachment profiles",
              sum(len(c["degree_witnesses"]) for c in result["zero_classes"]), "excluded triples")
    else:
        print(json.dumps(result, separators=(",", ":")))


if __name__ == "__main__":
    main()
