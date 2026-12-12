"""Exact labelled construction for a 20-attachment fibre at e(Z)=18."""

import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path

from attachment_masks import graph6_rows
from omega4_probe import vertices


# Each lists the paths between vertices 0 and 1.
THETAS = (((0, 1), (0, 2, 3, 1), (0, 4, 5, 1)),
          ((0, 2, 1), (0, 3, 1), (0, 4, 5, 1)))


def theta_data(paths):
    edges = sorted(tuple(sorted(pair)) for path in paths for pair in zip(path, path[1:]))
    edge_masks = [(1 << a) | (1 << b) for a, b in edges]
    wedges = [(x, y, edge_masks[x] & ~edge_masks[y], edge_masks[y] & ~edge_masks[x])
              for x, y in combinations(range(7), 2) if edge_masks[x] & edge_masks[y]]
    assert len(wedges) == 10
    alpha = [0] * 64
    for mask in range(64):
        sub = mask
        while sub:
            if all(sub & edge != edge for edge in edge_masks):
                alpha[mask] = max(alpha[mask], sub.bit_count())
            sub = (sub - 1) & mask
    return edges, edge_masks, wedges, alpha


def crossing_masks(wedges, orient):
    cross = [0] * 7
    for k, (x, y, opposite_x, opposite_y) in enumerate(wedges):
        if orient & (1 << k):
            cross[x] |= opposite_y
        else:
            cross[y] |= opposite_x
    return cross


def forced_endpoints(edge_masks, alpha, cross):
    """Every deficient independent-set choice must contain the one X edge."""
    forced = 127
    occupied = [0] * 128
    neighbors = [0] * 128
    deficient = []
    for mask in range(1, 128):
        v = (mask & -mask).bit_length() - 1
        rest = mask & (mask - 1)
        occupied[mask] = occupied[rest] | edge_masks[v]
        neighbors[mask] = neighbors[rest] | cross[v]
        if mask.bit_count() + alpha[occupied[mask] & ~neighbors[mask]] > occupied[mask].bit_count():
            forced &= mask
            deficient.append(mask)
            if forced.bit_count() < 2:
                break
    return forced, deficient


def encode_graph(order, edges):
    mask = sum(1 << (b * (b - 1) // 2 + a) for a, b in edges)
    result = [chr(order + 63)]
    for k in range(0, order * (order - 1) // 2, 6):
        result.append(chr(63 + sum(((mask >> (k + j)) & 1) << (5 - j) for j in range(6))))
    return "".join(result)


def enumerate_cases():
    survivors = []
    stats = []
    for shape, paths in enumerate(THETAS):
        edges, masks, wedges, alpha = theta_data(paths)
        count = Counter()
        for orient in range(1 << len(wedges)):
            cross = crossing_masks(wedges, orient)
            if any(alpha[c] != c.bit_count() for c in cross):
                count["triangle_on_owner_edge"] += 1
                continue
            if sum(c.bit_count() for c in cross) != 10:
                raise AssertionError("wedge witnesses overlap")
            forced, deficient = forced_endpoints(masks, alpha, cross)
            if forced.bit_count() < 2:
                count["deficient_sets"] += 1
                continue
            possible_edges = [(x, y) for x, y in combinations(vertices(forced), 2)
                              if not (masks[x] & masks[y] or cross[x] & cross[y])]
            if not possible_edges:
                count["edge_would_make_triangle"] += 1
                continue
            count["surviving_orientations"] += 1
            for x, y in possible_edges:
                zero = edges + [(u, v + 6) for v, c in enumerate(cross) for u in vertices(c)]
                zero.append((x + 6, y + 6))
                residual = zero + [(u, u + 13) for u in range(6)]
                residual += [(v + 6, u + 13) for v, c in enumerate(masks) for u in vertices(c)]
                survivors.append({"shape": shape, "orientation": orient, "outside_edge": (x, y),
                                  "zero": encode_graph(13, zero),
                                  "residual": encode_graph(19, residual),
                                  "deficient_masks": deficient})
                count["surviving_constructions"] += 1
        stats.append(dict(count))
    return {"counts": stats, "survivors": survivors}



def other_owner_sets(rows):
    for owners in combinations(range(13), 6):
        if owners == tuple(range(6)):
            continue
        mask = sum(1 << u for u in owners)
        if any(row.bit_count() == 5 and not (mask >> v & 1) for v, row in enumerate(rows)):
            continue
        if sorted((rows[v] & mask).bit_count() for v in owners) != [2, 2, 2, 2, 3, 3]:
            continue
        outside = [v for v in range(13) if not (mask >> v & 1)]
        if sum((rows[v] & ~mask).bit_count() for v in outside) != 2:
            continue
        edges = [(u, v) for u, v in combinations(owners, 2) if rows[u] >> v & 1]
        if any(rows[u] & rows[v] for u, v in edges):
            continue
        yield mask, outside, edges


def matching_cnf(rows, mask, outside, edges):
    """A perfect matching subject to the mandatory wedge constraints."""
    parts = [(1 << u) | (1 << v) for u, v in edges]
    clause = []
    allowed = {}
    for i, x in enumerate(outside):
        allowed[x] = []
        for j, (u, v) in enumerate(edges):
            local = rows[x] & mask
            if not local & parts[j] and local & ~(rows[u] | rows[v]) == 0:
                allowed[x].append((j, 1 + 7 * i + j))
        ids = [variable for _, variable in allowed[x]]
        clause.append(ids)
        clause.extend([-p, -q] for p, q in combinations(ids, 2))
    for x, y in combinations(outside, 2):
        for a, p in allowed[x]:
            for b, q in allowed[y]:
                if a == b or (parts[a] & parts[b] and (
                    rows[x] >> y & 1 or bool(rows[x] & parts[b]) == bool(rows[y] & parts[a])
                )):
                    clause.append([-p, -q])
    return clause


def unit_conflict(clauses, negate=()):
    values = set(negate)
    if any(-lit in values for lit in values):
        return True
    while True:
        size = len(values)
        for clause in clauses:
            if any(lit in values for lit in clause):
                continue
            open_literals = [lit for lit in clause if -lit not in values]
            if not open_literals:
                return True
            if len(open_literals) == 1:
                values.add(open_literals[0])
        if len(values) == size:
            return False


def generate_rup(clauses):
    if unit_conflict(clauses):
        return [[]]
    from pysat.solvers import Solver
    with Solver(name="g4", bootstrap_with=clauses, with_proof=True) as solver:
        if solver.solve():
            raise ValueError("alternate owner matching exists")
        proof = []
        for line in solver.get_proof():
            if not line.startswith("d "):
                *lits, end = map(int, line.split())
                assert end == 0
                proof.append(lits)
    return proof


def replay_rup(clauses, proof):
    assert proof and proof[-1] == []
    for added in proof:
        assert all(type(lit) is int and 1 <= abs(lit) <= 49 for lit in added)
        assert unit_conflict(clauses, (-lit for lit in added))
        clauses.append(added)


def occurrence_obstruction(rows):
    # The first six vertices are the unique possible owner set at
    # each of at least three anchors. One anchor is still unrestricted.
    for v in range(6, 13):
        if rows[v].bit_count() >= 3:
            return {"needs_two": v}
    required = [v for v, row in enumerate(rows)
                if (v >= 6 and row.bit_count() >= 2) or row.bit_count() == 5]
    assert len(required) > 6
    return {"fourth_slots": required}


def certify(result):
    for record in result["survivors"]:
        rows = graph6_rows(record["zero"])
        proofs = {}
        for mask, outside, edges in other_owner_sets(rows):
            proofs[str(mask)] = generate_rup(matching_cnf(rows, mask, outside, edges))
        record["matching_proofs"] = proofs
        record["occurrence_obstruction"] = occurrence_obstruction(rows)
    return result


def replay(result, evidence):
    assert result["counts"] == evidence["counts"]
    certified = Counter()
    for candidate, saved in zip(result["survivors"], evidence["survivors"], strict=True):
        assert candidate == {k: saved[k] for k in candidate}
        rows = graph6_rows(candidate["zero"])
        proofs = saved["matching_proofs"].copy()
        for mask, outside, edges in other_owner_sets(rows):
            proof = proofs.pop(str(mask))
            replay_rup(matching_cnf(rows, mask, outside, edges), proof)
            certified["alternate_owner_masks"] += 1
            certified["rup_steps"] += len(proof)
        assert not proofs
        obstruction = occurrence_obstruction(rows)
        assert obstruction == saved["occurrence_obstruction"]
        certified[next(iter(obstruction))] += 1
    print(evidence["counts"], dict(certified))



def direct_forced(edges, slots, cross):
    """Independent audit via all independent zero sets and slot unions."""
    rows = [0] * 13
    for u, v in edges:
        rows[u] |= 1 << v
        rows[v] |= 1 << u
    for x, c in enumerate(cross, 6):
        rows[x] = c
        for u in vertices(c):
            rows[u] |= 1 << x
    slot_masks = [(1 << u) for u in range(6)] + slots
    independent = [True] * (1 << 13)
    neighbor_slots = [0] * (1 << 13)
    forced = 127
    for mask in range(1, 1 << 13):
        rest = mask & (mask - 1)
        v = (mask ^ rest).bit_length() - 1
        independent[mask] = independent[rest] and not rows[v] & rest
        if independent[mask]:
            neighbor_slots[mask] = neighbor_slots[rest] | slot_masks[v]
            if mask.bit_count() > neighbor_slots[mask].bit_count():
                forced &= mask >> 6
    return forced


def audit():
    checked = 0
    for paths in THETAS:
        edges, slots, wedges, alpha = theta_data(paths)
        for orient in range(1024):
            cross = crossing_masks(wedges, orient)
            if any(alpha[c] != c.bit_count() for c in cross):
                continue
            fast, _ = forced_endpoints(slots, alpha, cross)
            direct = direct_forced(edges, slots, cross)
            assert fast == direct or max(fast.bit_count(), direct.bit_count()) < 2
            checked += 1
    print(f"Direct independent-set audit agrees on {checked} orientations")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--replay", type=Path)
    p.add_argument("--certify", action="store_true")
    p.add_argument("--audit", action="store_true")
    args = p.parse_args()
    if args.audit:
        audit()
        return
    result = enumerate_cases()
    if args.replay:
        replay(json.loads(json.dumps(result)), json.loads(args.replay.read_text()))
    else:
        print(json.dumps(certify(result) if args.certify else result, separators=(",", ":")))


if __name__ == "__main__":
    main()
