"""Exact local 20-attachment fibre test at the 18-edge equality."""

import argparse
from collections import Counter
from functools import lru_cache
from itertools import combinations
import json
from pathlib import Path
from time import monotonic

from attachment_masks import graph6_rows
from omega4_probe import maximal_cliques, vertices
from zero_slot_matching import matching_size, slot_choices


def free_seven(rows):
    full = (1 << len(rows)) - 1

    @lru_cache(None)
    def independent(available, needed):
        if needed == 0:
            return True
        while available.bit_count() >= needed:
            bit = available & -available
            available ^= bit
            if independent(available & ~rows[bit.bit_length() - 1], needed - 1):
                return True
        return False

    if independent(full, 7):
        independent.cache_clear()
        return True
    independent.cache_clear()
    cliques = tuple(sorted(maximal_cliques(rows), key=int.bit_count))

    @lru_cache(None)
    def visit(available):
        if available.bit_count() < 7:
            return False
        for clique in cliques:
            if available & clique == clique:
                return any(visit(available ^ (1 << v)) for v in vertices(clique))
        return True

    answer = visit(full)
    visit.cache_clear()
    return answer


def residual(rows, owners, pairs):
    result = list(rows) + [0] * 6
    slot = {u: 13 + i for i, u in enumerate(owners)}
    for u, a in slot.items():
        result[u] |= 1 << a
        result[a] |= 1 << u
    for v, pair in pairs:
        for u in vertices(pair):
            a = slot[u]
            result[v] |= 1 << a
            result[a] |= 1 << v
    return result


def extensions(rows, tally):
    required = {v for v, row in enumerate(rows) if row.bit_count() == 5}
    lone = tuple((v, w) for v, row in enumerate(rows) for w in vertices(row)
                 if v < w and not row & rows[w])
    for owners in combinations(range(13), 6):
        if not required.issubset(owners):
            continue
        targets, outsiders, _ = slot_choices(rows, owners, lone)
        if len(targets) < 7:
            continue
        choices = [sum(1 << j for j, pair in enumerate(targets) if not pair & rows[v])
                   for v in outsiders]
        if matching_size(choices, 7) < 7:
            continue
        tally["owner_sets"] += 1
        visitors = sorted(zip(outsiders, choices), key=lambda pair: pair[1].bit_count())

        def visit(index, unused, pairs):
            if index == len(visitors):
                yield residual(rows, owners, pairs)
                return
            v, allowed = visitors[index]
            chosen = allowed & unused
            while chosen:
                bit = chosen & -chosen
                chosen ^= bit
                yield from visit(index + 1, unused ^ bit,
                                 [*pairs, (v, targets[bit.bit_length() - 1])])

        yield from visit(0, (1 << len(targets)) - 1, [])


def screen(graph, limit):
    start = monotonic()
    rows = graph6_rows(graph)
    assert len(rows) == 13 and sum(row.bit_count() for row in rows) == 36
    tally = Counter()
    status = "excluded"
    for r in extensions(rows, tally):
        if tally["assignments"] == limit:
            status = "assignment-limit"
            break
        tally["assignments"] += 1
        if min(map(int.bit_count, r)) < 1 or max(map(int.bit_count, r)) > 6:
            tally["degree_failure"] += 1
            continue
        if not free_seven(r):
            status = "open"
            break
    return {"graph6": graph, "status": status, "tally": dict(tally),
            "elapsed": monotonic() - start}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("graphs", type=Path)
    p.add_argument("--limit", type=int, default=600)
    p.add_argument("--replay", type=Path)
    args = p.parse_args()
    if args.limit < 1:
        p.error("--limit must be positive")
    graphs = args.graphs.read_text().splitlines()
    if args.replay:
        expected = [json.loads(line) for line in args.replay.read_text().splitlines()]
        assert graphs == [row["graph6"] for row in expected]
        for graph, wanted in zip(graphs, expected, strict=True):
            found = screen(graph, args.limit)
            assert all(found[k] == wanted[k] for k in found if k != "elapsed")
        print(dict(Counter(row["status"] for row in expected)))
    else:
        for graph in graphs:
            print(json.dumps(screen(graph, args.limit)), flush=True)


if __name__ == "__main__":
    main()
