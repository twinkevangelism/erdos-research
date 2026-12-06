"""Exact one-vertex attachment domains and weighted certificates for fixed zero graphs."""

import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from time import monotonic

from omega4_probe import vertices
from profile_support_certificates import CLP
from projection_certificates import check


def graph6_rows(record):
    n = ord(record[0]) - 63
    assert 1 <= n <= 62 and len(record) == 1 + (n * (n - 1) // 2 + 5) // 6
    assert all(63 <= ord(c) <= 126 for c in record)
    rows = [0] * n
    for bit, (u, v) in enumerate((u, v) for v in range(n) for u in range(v)):
        payload = ord(record[1 + bit // 6]) - 63
        if payload & (1 << (5 - bit % 6)):
            rows[u] |= 1 << v
            rows[v] |= 1 << u
    return tuple(rows)


def attachment_masks(rows, saturated_anchors, whole=False):
    """Check mixed seven-sets and, optionally, seven-sets wholly in Z."""
    n = len(rows)
    full = (1 << n) - 1
    cliques = {0: full}
    for mask in range(1, full + 1):
        first = (mask & -mask).bit_length() - 1
        rest = mask ^ (1 << first)
        if rest in cliques and rows[first] & rest == rest:
            cliques[mask] = rows[first] & cliques[rest]
    maximal = [clique for clique, common in cliques.items()
               if not common and clique.bit_count() >= 2]
    free_sixes = []
    for selected in combinations(range(n), 6):
        subset = sum(1 << v for v in selected)
        if all(c & subset != c for c in maximal):
            free_sixes.append(subset)
    destroyed = set()
    if whole:
        for vertices7 in combinations(range(n), 7):
            subset = sum(1 << v for v in vertices7)
            required = 0
            for c in maximal:
                if c & subset == c:
                    required |= c
            if required.bit_count() <= 6:
                destroyed.add(required)
        destroyed = {c for c in destroyed if not any(
            other != c and other & c == other for other in destroyed)}
    coverage = {
        clique: sum(1 << j for j, free in enumerate(free_sixes) if clique & free == clique)
        for clique in cliques if clique
    }
    full_cover = (1 << len(free_sixes)) - 1
    degree = tuple(row.bit_count() for row in rows)
    # When there are s exclusive saturated anchors, a zero of degree 9-s
    # uses exactly one slot at each of them. In the pure 13-zero case
    # every incident exterior slot is therefore isolated in its mask.
    tight = sum(1 << v for v, d in enumerate(degree) if d == 9 - saturated_anchors)
    possible = []
    for mask in range(full + 1):
        if mask.bit_count() > 6 or any(c & mask == c for c in destroyed):
            continue
        isolated = sum(1 << v for v in vertices(mask) if not (rows[v] & mask))
        if mask & tight & ~isolated:
            continue
        covered = 0
        for clique, common in cliques.items():
            if clique and clique & mask == clique and not common & mask:
                covered |= coverage[clique]
        if covered == full_cover:
            possible.append((mask, isolated))
    return possible, len(free_sixes)


def problem(record, whole=False):
    rows = graph6_rows(record)
    masks, sixes = attachment_masks(rows, 4, whole)
    # The supersets in these weighted tests are sufficient to replay each
    # rejection. Coordinates are exterior incidences and possible lone incidences.
    n = len(rows)
    budgets = []
    terms = []
    for v, neighbors in enumerate(rows):
        t = 1 << v
        degree = neighbors.bit_count()
        terms.extend([
            tuple(int(bool(m & t)) for m, _ in masks),
            tuple(-int(bool(m & t)) for m, _ in masks),
            tuple(-int(bool(m & t)) - int(bool(l & t)) for m, l in masks),
        ])
        budgets.extend([9 - degree, -4, -8])
    terms.append(tuple(m.bit_count() for m, _ in masks))
    budgets.append(9 * n - sum(row.bit_count() for row in rows))
    patterns = list(zip(*terms))
    constraints = [([(j, 1)], cap) for j, cap in enumerate(budgets)]
    return patterns, constraints, masks, sixes, rows


def screen(record, solver, whole=False):
    start = monotonic()
    patterns, constraints, masks, sixes, rows = problem(record, whole)
    if not masks:
        status, proof = "no-attachment", None
    else:
        proof = solver.find_weights(24, patterns, constraints)
        status = "weighted" if proof is not None else "open"
    return {"graph6": record, "whole": whole, "status": status, "proof": proof, "masks": len(masks),
            "free_sixes": sixes, "degree": sorted(row.bit_count() for row in rows),
            "elapsed": monotonic() - start}


def replay(record):
    patterns, constraints, masks, sixes, rows = problem(record["graph6"], record.get("whole", False))
    assert record["masks"] == len(masks) and record["free_sixes"] == sixes
    assert record["degree"] == sorted(row.bit_count() for row in rows)
    status = record["status"]
    if status == "no-attachment":
        assert not masks
    elif status == "weighted":
        assert masks
        proof = record["proof"]
        weights = proof["weights"]
        assert all(type(i) is int and type(w) is int for i, w in weights)
        assert check(24, len(masks), list(zip(*patterns)), [c for _, c in constraints],
                     weights) == (proof["minimum"], proof["budget"])
    else:
        assert status == "open"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("graphs", type=Path)
    parser.add_argument("--edges", type=int, default=14)
    parser.add_argument("--replay", type=Path)
    parser.add_argument("--whole", action="store_true")
    args = parser.parse_args()
    graphs = [line for line in args.graphs.read_text().splitlines()
              if sum(m.bit_count() for m in graph6_rows(line)) == 2 * args.edges]
    assert len(graphs) == len(set(graphs))
    if args.replay:
        evidence = [json.loads(line) for line in args.replay.read_text().splitlines()]
        assert graphs == [r["graph6"] for r in evidence]
        for record in evidence:
            replay(record)
        print(dict(Counter(r["status"] for r in evidence)))
    else:
        with TemporaryDirectory(prefix="attachment-masks-") as tmp:
            solver = CLP(Path(tmp) / "attachment.mps")
            for graph in graphs:
                record = screen(graph, solver, args.whole)
                print(json.dumps(record), flush=True)


if __name__ == "__main__":
    main()
