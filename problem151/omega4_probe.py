"""Bounded search of two degree sequences using neighborhood free-set constraints."""

import argparse
from collections import defaultdict
from itertools import combinations
from math import exp
from random import Random
import subprocess


def vertices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def mask_of(values):
    return sum(1 << value for value in values)


def add_edge(rows, a, b):
    rows[a] |= 1 << b
    rows[b] |= 1 << a


def edge_list(rows):
    return [(a, b) for a in range(len(rows)) for b in vertices(rows[a]) if a < b]


def maximal_cliques(rows):
    def visit(clique, pending, visited):
        if not (pending | visited):
            if clique.bit_count() >= 2:
                yield clique
            return
        pivot = max(vertices(pending | visited),
                    key=lambda v: (rows[v] & pending).bit_count())
        for v in vertices(pending & ~rows[pivot]):
            bit = 1 << v
            yield from visit(clique | bit, pending & rows[v], visited & rows[v])
            pending ^= bit
            visited |= bit

    yield from visit(0, (1 << len(rows)) - 1, 0)


def local_data(rows, cliques):
    universe = (1 << len(rows)) - 1
    blockers = [0] * len(rows)
    pair_cliques = defaultdict(list)
    for clique in cliques:
        for x in vertices(clique):
            anchors = universe
            for y in vertices(clique ^ (1 << x)):
                anchors &= rows[y]
            for v in vertices(anchors):
                blockers[v] |= 1 << x
        for x, y in combinations(vertices(clique), 2):
            pair_cliques[x, y].append(clique ^ (1 << x) ^ (1 << y))
    return blockers, pair_cliques


def score(rows):
    cliques = list(maximal_cliques(rows))
    if max(map(int.bit_count, cliques), default=0) != 4:
        return None
    blockers, pair_cliques = local_data(rows, cliques)
    universe = (1 << len(rows)) - 1
    failures9 = failures8 = four_support_gap = 0
    first_free = None
    for v, neighborhood in enumerate(rows):
        degree = neighborhood.bit_count()
        extensions = universe & ~(neighborhood | blockers[v])
        if degree == 9:
            failures9 += extensions.bit_count()
            if extensions and first_free is None:
                first_free = neighborhood | (extensions & -extensions)
        elif degree == 8:
            for a, b in combinations(vertices(extensions), 2):
                if not any(rest & ~neighborhood == 0 for rest in pair_cliques[a, b]):
                    failures8 += 1
                    if first_free is None:
                        first_free = neighborhood | (1 << a) | (1 << b)
            if extensions.bit_count() == 4:
                supports = sum((rows[s] & extensions).bit_count() >= 2
                               for s in vertices(neighborhood))
                four_support_gap += max(0, 6 - supports)
    return (failures9, failures8, four_support_gap), first_free


def direct_is_free(rows, selected):
    """Check every possible forbidden clique inside a small given selection."""
    for size in range(2, selected.bit_count() + 1):
        for clique in combinations(vertices(selected), size):
            if not all(rows[a] & (1 << b) for a, b in combinations(clique, 2)):
                continue
            if not any(all(neighbors & (1 << v) for v in clique) for neighbors in rows):
                return False
    return True


def check_local_control():
    rows = [0] * 13
    for a, b in combinations(range(4), 2):
        add_edge(rows, a, b)
    for i in range(4):
        add_edge(rows, 4 + i, 4 + (i + 1) % 4)
        for x in range(4):
            if x != i:
                add_edge(rows, 4 + i, x)
    for v, trace in [(8, (0, 2)), (9, (1, 3))]:
        for x in trace:
            add_edge(rows, v, x)
    for v in range(4, 12):
        add_edge(rows, v, 12)
    neighborhood = rows[12]
    cliques = list(maximal_cliques(rows))
    assert max(map(int.bit_count, cliques)) == 4
    blockers, pair_cliques = local_data(rows, cliques)
    assert ((1 << 13) - 1) & ~(blockers[12] | neighborhood) == 15
    assert sum((rows[v] & 15).bit_count() >= 2 for v in vertices(neighborhood)) == 6
    for x in range(4):
        assert direct_is_free(rows, neighborhood | (1 << x))
    for x, y in combinations(range(4), 2):
        assert any(rest & ~neighborhood == 0 for rest in pair_cliques[x, y])
        assert not direct_is_free(rows, neighborhood | (1 << x) | (1 << y))
    print("local control: four admissible extensions, six supports, six blocked pairs")


def seed_graph(near_nine):
    rows = [0] * 41
    for i in range(41):
        for jump in (1, 2, 3, 10):
            add_edge(rows, i, (i + jump) % 41)
    if near_nine:
        for i in range(20):
            add_edge(rows, i, i + 20)
    return rows


def switch_edges(rows, edges, rng):
    (a, b), (c, d) = rng.sample(edges, 2)
    if len({a, b, c, d}) != 4 or (a < 4 and b < 4) or (c < 4 and d < 4):
        return None
    if rng.randrange(2):
        c, d = d, c
    if rows[a] & (1 << c) or rows[b] & (1 << d):
        return None
    changed = rows.copy()
    for x, y in [(a, b), (c, d)]:
        changed[x] ^= 1 << y
        changed[y] ^= 1 << x
    add_edge(changed, a, c)
    add_edge(changed, b, d)
    return changed


def graph6(rows):
    bits = [int(bool(rows[v] & (1 << u)))
            for v in range(len(rows)) for u in range(v)]
    bits += [0] * (-len(bits) % 6)
    return chr(63 + len(rows)) + "".join(
        chr(63 + sum(bits[i + j] << (5 - j) for j in range(6)))
        for i in range(0, len(bits), 6)
    )


def run(near_nine, proposals, solver):
    seed = 15109 if near_nine else 15108
    rng = Random(seed)
    rows = seed_graph(near_nine)
    start = score(rows)
    if start is None:
        print(f"seed={seed} invalid seed clique number; zero proposals")
        return
    current, first_free = start
    best, best_rows, best_free = current, rows, first_free
    edges = edge_list(rows)
    evaluated = accepted = k5_rejected = 0
    for step in range(proposals):
        changed = switch_edges(rows, edges, rng)
        if changed is None:
            continue
        result = score(changed)
        if result is None:
            k5_rejected += 1
            continue
        evaluated += 1
        costs, free = result
        delta = sum(costs) - sum(current)
        temperature = max(0.5, 6 * (1 - step / proposals))
        if delta <= 0 or rng.random() < exp(-delta / temperature):
            accepted += 1
            rows, current = changed, costs
            edges = edge_list(rows)
        if sum(costs) < sum(best):
            best, best_rows, best_free = costs, changed, free
        if sum(costs) == 0:
            break
    print(f"seed={seed} proposals={step + 1} evaluated={evaluated} "
          f"k5_rejected={k5_rejected} accepted={accepted} start={start[0]} best={best}")
    print(f"best_graph6={graph6(best_rows)}")
    if best_free is not None:
        assert best_free.bit_count() == 10 and direct_is_free(best_rows, best_free)
        print("directly_checked_free10=" + ",".join(map(str, vertices(best_free))))
    elif solver:
        edges_input = "".join(f"{a} {b}\n" for a, b in edge_list(best_rows))
        try:
            exact = subprocess.run([solver, "query", "41", "10"], input=edges_input,
                                   text=True, capture_output=True, check=True, timeout=5)
            print(f"exact_query={exact.stdout.strip()}")
        except subprocess.TimeoutExpired:
            print("exact_query=timeout after 5 seconds")
    else:
        print("exact_query=solver path required for zero local score")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--proposals", type=int, default=500)
    parser.add_argument("--solver", help="path to the fixed-graph search executable")
    args = parser.parse_args()
    if args.proposals < 1:
        parser.error("--proposals must be positive")
    check_local_control()
    for near_nine in (False, True):
        run(near_nine, args.proposals, args.solver)


if __name__ == "__main__":
    main()
