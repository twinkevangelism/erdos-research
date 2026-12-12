"""Solve the joint rooted extension for a specified family of avoiders.

Usage: python3 -OB joint.py 16 8 5,10 2,5,14
The points are 1-based. The maximum excludes the supplied avoiders.
"""
from functools import reduce
from itertools import combinations
from operator import and_
import sys


def solve(n, c, avoiders):
    if not 2 <= n <= 16 or c not in range(1, n+1):
        raise ValueError("use 2 <= n <= 16 and c in [n]")
    full, root = (1 << n)-1, 1 << (c-1)
    if not avoiders or len(set(avoiders)) != len(avoiders):
        raise ValueError("supply at least one avoider, all distinct")
    if any(not (0 < b <= full) or b & root for b in avoiders):
        raise ValueError("expected nonempty subsets avoiding c")
    ap = set()
    for i in range(n):
        for d in range(1, n+1):
            t = 0
            for j in range(i, n, d):
                t |= 1 << j
                ap.add(t)
    if any((a & b) not in ap for a, b in combinations(avoiders, 2)):
        raise ValueError("incompatible avoiders")
    outside = [1 << i for i in range(n) if 1 << i != root]
    core = reduce(and_, avoiders)
    forced = [root | p for p in outside if p & core]
    triples = [root | x | y for x, y in combinations(outside, 2)
               if all((x | y) & b for b in avoiders)]
    # For each baseline triple precompute the smallest AP containing it.
    hulls = {t: reduce(and_, (s for s in ap if s & t == t))
             for t in triples if t not in ap}
    large = []
    for r in range(root, full+1):
        if not (root & r) or r.bit_count() < 4:
            continue
        if not all((b & r) in ap for b in avoiders):
            continue
        if any(r & t == t and r & h != h for t, h in hulls.items()):
            continue
        large.append(r)
    rows = triples + sorted(large, key=int.bit_count)
    adj = [sum(1 << j for j, t in enumerate(rows)
               if t != s and (s & t) in ap) for s in rows]
    best = triples[:]
    nodes = 0

    def search(active, chosen):
        nonlocal best, nodes
        nodes += 1
        if len(chosen) > len(best):
            best = chosen[:]
        if len(chosen) + active.bit_count() <= len(best):
            return
        order = []
        rest, colour = active, 0
        while rest:
            colour += 1
            allowed = rest
            while allowed:
                bit = allowed & -allowed
                v = bit.bit_length()-1
                order.append((bit, v, colour))
                rest ^= bit
                allowed &= rest & ~adj[v]
        if len(chosen)<1: print("Greedy upper",len(forced)+colour)
        for bit, v, colour in reversed(order):
            if len(chosen)+colour <= len(best):
                return
            active ^= bit
            search(active & adj[v], chosen+[rows[v]])

    search((1 << len(rows))-1, [])
    answer = forced + best
    allrows = avoiders + answer
    if len(set(allrows)) != len(allrows) or any(
            (a & b) not in ap for a, b in combinations(allrows, 2)):
        raise ArithmeticError("invalid witness")
    return answer, len(forced)+len(triples), len(large), nodes


if __name__ == "__main__":
    n, c = map(int, sys.argv[1:3])
    avoiders = []
    for s in sys.argv[3:]:
        xs = [int(i) for i in s.split(",")]
        if len(set(xs)) != len(xs) or not all(1 <= i <= n for i in xs):
            raise ValueError("invalid input set")
        avoiders.append(sum(1 << (x-1) for x in xs))
    rows, base, large, nodes = solve(n, c, avoiders)
    print("Maximum rooted count", len(rows), "baseline", base,
          "retained large candidates", large, "search nodes", nodes)
    print("Rooted witness masks", *rows)
