"""Replay occupied-slot matching tests using only a fixed zero graph."""

import argparse
import gzip
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations
import json
from math import comb
from pathlib import Path
from time import monotonic

from attachment_masks import graph6_rows
from omega4_probe import vertices


def matching_size(choices, target):
    owner = [-1] * max(choices, default=0).bit_length()
    # The largest integer mask also has a highest bit at least as large as
    # that of any other mask.
    def augment(v, seen):
        available = choices[v] & ~seen[0]
        while available:
            bit = available & -available
            available ^= bit
            if seen[0] & bit:
                continue
            seen[0] |= bit
            j = bit.bit_length() - 1
            if owner[j] < 0 or augment(owner[j], seen):
                owner[j] = v
                return True
        return False

    matched = 0
    for v in sorted(range(len(choices)), key=lambda v: choices[v].bit_count()):
        if augment(v, [0]):
            matched += 1
            if matched == target:
                break
    return matched


def slot_choices(rows, owners, lone):
    n = len(rows)
    references = sum(1 << v for v in owners)
    empty = 6 - len(owners)
    targets = [part for v, w in lone if (part := (1 << v) | (1 << w)) & references == part]
    targets.extend(1 << v for v in owners for _ in range(empty))
    targets.extend(0 for _ in range(2 * comb(empty, 2)))
    outsiders = [v for v in range(n) if not references & (1 << v)]
    return targets, outsiders, references


def witnesses(rows, upper):
    n = len(rows)
    if max(row.bit_count() for row in rows) > 5:
        return
    lone = tuple((v, w) for v, row in enumerate(rows) for w in vertices(row)
                 if v < w and not row & rows[w])
    required = {v for v, row in enumerate(rows) if row.bit_count() == 5}
    for u in range(max(0, 2 * n - upper), 7):
        target = max(0, 3 * n - 2 * u - upper)
        if target > n - u:
            continue
        for owners in combinations(range(n), u):
            if not required.issubset(owners):
                continue
            targets, outsiders, mask = slot_choices(rows, owners, lone)
            if len(targets) < target or any((rows[v] & mask).bit_count() > 4 for v in outsiders):
                continue
            if not target:
                yield mask, u, target
                continue
            choices = [sum(1 << k for k, part in enumerate(targets) if not part & rows[v])
                       for v in outsiders]
            if matching_size(choices, target) == target:
                yield mask, u, target



def options(rows, budget):
    n = len(rows)
    upper = budget - 3 * (2 * n - 6)
    degrees = tuple(row.bit_count() for row in rows)
    if max(degrees) > 5:
        return []
    required = {v for v, d in enumerate(degrees) if d == 5}
    lone = tuple((v, w) for v, row in enumerate(rows) for w in vertices(row)
                 if v < w and not row & rows[w])
    choices = []
    for u in range(max(0, 2 * n - upper), 7):
        target = max(0, 3 * n - 2 * u - upper)
        for owners in combinations(range(n), u):
            if not required.issubset(owners):
                continue
            targets, outsiders, mask = slot_choices(rows, owners, lone)
            if len(targets) < target or any((rows[v] & mask).bit_count() > 4 for v in outsiders):
                continue
            slots = [sum(1 << k for k, part in enumerate(targets) if not part & rows[v])
                     for v in outsiders]
            matched = matching_size(slots, len(outsiders))
            cost = max(2 * n - u, 3 * n - 2 * u - matched)
            if cost <= upper:
                choices.append((mask, cost))
    return choices


def coverage_obstruction(rows, budget):
    domain = options(rows, budget)
    if not domain:
        return {"reason": "no-reference-mask"}
    n = len(rows)
    lower = [max(0, row.bit_count() - 1) for row in rows]
    # The cheapest case in every anchor is 2*n-6. Charge the excess
    # to three, two or one additional weighted occurrences.
    for size in (0, 1, 2, 3):
        for subset in combinations(range(n), size):
            cut = sum(1 << v for v in subset)
            demand = sum(lower[v] for v in subset)
            for weight in range(1, 5):
                minimum = min(cost - weight * (cut & mask).bit_count() for mask, cost in domain)
                if 4 * minimum > budget - weight * demand:
                    return {"reason": "weighted-references", "cut": cut, "weight": weight,
                            "minimum": minimum, "demand": demand}
    return None



def equality_test(rows):
    """Exact four-anchor reference packing at 18 internal edges."""
    assert len(rows) == 13 and sum(row.bit_count() for row in rows) == 36
    budget = 81
    lower = [max(0, row.bit_count() - 1) for row in rows]
    assert sum(lower) >= 23
    if sum(lower) > 24:
        return {"domain": 0, "pair_sums": 0, "possible": False}
    domain = options(rows, budget)
    masks = [(sum(1 << (3 * v) for v in vertices(m)), cost) for m, cost in domain]
    pairs = {}
    for j, (left, a) in enumerate(masks):
        for right, b in masks[j:]:
            if a + b <= budget - 40:
                key = left + right
                pairs[key] = min(a + b, pairs.get(key, budget))
    base = sum(n << (3 * v) for v, n in enumerate(lower))
    targets = [base]
    if sum(lower) == 23:
        targets.extend(base + (1 << (3 * v)) for v, n in enumerate(lower) if n < 4)
    possible = any(a + pairs.get(target - value, budget) <= budget
                   for target in targets for value, a in pairs.items())
    return {"domain": len(domain), "pair_sums": len(pairs), "possible": possible}


def screen(graph):
    start = monotonic()
    rows = graph6_rows(graph)
    assert len(rows) == 13
    e = sum(row.bit_count() for row in rows) // 2
    upper = (9 * len(rows) - 2 * e) // 4
    result = next(witnesses(rows, upper), None)
    return {"graph6": graph, "edges": e, "anchor_upper": upper, "witness": result,
            "status": "open" if result is not None else "excluded",
            "elapsed": monotonic() - start}


def analyze(task):
    graph, edges, dense_equality, coupled = task
    result = screen(graph)
    if dense_equality and result["status"] == "open":
        result["equality"] = equality_test(graph6_rows(graph))
        if not result["equality"]["possible"]:
            result["status"] = "excluded"
    if coupled and result["status"] == "open":
        rows = graph6_rows(graph)
        decision = coverage_obstruction(rows, 9 * len(rows) - 2 * edges)
        if decision:
            result["status"] = "excluded"
            result["coupled"] = decision
    return result



def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input", type=Path)
    p.add_argument("--edges", default=14, type=int)
    p.add_argument("--replay", type=Path)
    p.add_argument("--coupled", action="store_true")
    p.add_argument("--workers", type=int, default=1)
    p.add_argument("--dense-equality", action="store_true")
    args = p.parse_args()
    if args.dense_equality and args.edges != 18:
        p.error("--dense-equality applies to 18 edges")
    records = [g for g in args.input.read_text().splitlines()
               if sum(row.bit_count() for row in graph6_rows(g)) == 2 * args.edges]
    if args.replay:
        if args.replay.suffix == ".gz":
            with gzip.open(args.replay, mode="rt") as packed:
                checkpoint = [json.loads(line) for line in packed]
        else:
            checkpoint = [json.loads(line) for line in args.replay.read_text().splitlines()]
        assert [r["graph6"] for r in checkpoint] == records
        tasks = [(g, args.edges, args.dense_equality, args.coupled) for g in records]
        counts = Counter()
        with ProcessPoolExecutor(max_workers=args.workers) as pool:
            for found, record in zip(pool.map(analyze, tasks, chunksize=16), checkpoint, strict=True):
                for key in found.keys() - {"elapsed"}:
                    assert json.dumps(found[key]) == json.dumps(record[key])
                counts[found["status"]] += 1
        print(dict(counts))
    else:
        tasks = [(graph, args.edges, args.dense_equality, args.coupled) for graph in records]
        if args.workers == 1:
            for task in tasks:
                print(json.dumps(analyze(task)), flush=True)
        else:
            with ProcessPoolExecutor(max_workers=args.workers) as pool:
                for found in pool.map(analyze, tasks, chunksize=16):
                    print(json.dumps(found), flush=True)


if __name__ == "__main__":
    main()
