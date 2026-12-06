"""Definition-level shared-slot checks and deliberate certificate corruptions."""

import argparse
from collections import Counter
import gzip
from itertools import combinations, product
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from profile_shared_slots import repeated_owners


ROOT = Path(__file__).resolve().parent


def maximal_cliques(order, edges):
    def clique(vertices):
        return all(pair in edges for pair in combinations(sorted(vertices), 2))

    universe = set(range(order))
    return [frozenset(s) for k in range(2, order + 1) for s in combinations(range(order), k)
            if clique(s) and all(not clique((*s, v)) for v in universe.difference(s))]


def insertion_controls():
    checked = 0
    for size in (3, 4):
        q = set(range(size))
        v, a, b = range(size, size + 3)
        full = 1 << size
        for ma, mb, external in product(range(full - 1), range(full - 1), range(8)):
            edges = set(combinations(range(size), 2))
            edges.update((i, w) for w, m in [(a, ma), (b, mb)]
                         for i in q if m >> i & 1)
            edges.update(t for j, t in enumerate(combinations((v, a, b), 2)) if external >> j & 1)
            maximal = maximal_cliques(size + 3, edges)

            def free(s):
                return not any(c <= s for c in maximal)

            s = {w for w in (a, b) if (v, w) in edges}
            beta = max(k for k in range(size + 4)
                       if any(free(set(t)) for t in combinations(range(size + 3), k)))
            deficit = beta - len(s)
            sole = {}
            active = {}
            for i in q:
                seen = {w for w in s if (i, w) in edges}
                if len(seen) == 1:
                    w, = seen
                    sole[i] = w
                    if any((i, u) in edges and tuple(sorted((u, w))) in edges
                           for u in (a, b) if u != w):
                        active[i] = w
                        assert free(s | {i})
            trace = {a: ma, b: mb}
            profile_count = Counter(trace.values())
            adjacency_count = Counter(trace[w] for w in s)
            profile = [profile_count[m] for m in range(1, 15)]
            incidence = [adjacency_count[m] for m in range(1, 15)]
            columns = {("trace", (m,)): m - 1 for m in range(1, 15)}
            for k in range(1, size + 1):
                for indices in combinations(sorted(q), k):
                    slots = [sole[i] for i in indices if i in sole]
                    repeat = len(slots) - len(set(slots))
                    assert repeated_owners(incidence, columns, profile, indices) == repeat
                    chosen = [active[i] for i in indices if i in active]
                    groups = len(set(chosen))
                    assert len(chosen) - groups <= repeat
                    if k < size:
                        assert groups <= deficit
                    elif size == 4:
                        assert 3 * groups <= 4 * deficit
            checked += 1
    # The two owners of slot 4 have different extenders 5 and 6.
    # No extender sees both anchors, so the joint insertion fails.
    control = set(combinations(range(4), 2)) | {(0, 4), (1, 4), (0, 5),
                                                (1, 6), (4, 5), (4, 6), (4, 7)}
    maximal = maximal_cliques(8, control)
    assert not any(c <= {0, 4} or c <= {1, 4} for c in maximal)
    assert frozenset({0, 1, 4}) in maximal
    print(f"{checked} small graphs checked; the shared-slot collision control fails joint insertion")
    # Four different sole slots. Extenders 9 and 10 meet opposite
    # pairs of anchors. The center 8 has deficit three for threshold eight.
    sharp = set(combinations(range(4), 2))
    for i in range(4):
        extender = 9 + i // 2
        sharp.update({(i, i + 4), (i + 4, 8), (i, extender), (i + 4, extender)})
    maximal = maximal_cliques(11, sharp)
    beta = max(k for k in range(12) if any(
        all(not c <= set(s) for c in maximal) for s in combinations(range(11), k)))
    neighborhood = {4, 5, 6, 7}
    assert beta == 7 and all(not any(c <= neighborhood | {i} for c in maximal)
                             for i in range(4))
    assert frozenset(range(4)) in maximal
    print("All-four correction is sharp on an 11-vertex control")

    triangle = set(combinations(range(3), 2)) | {(3, 8)}
    for i in range(3):
        extender = 7 + i // 2
        triangle.update({(i, i + 3), (i + 3, 6), (i, extender), (i + 3, extender)})
    maximal = maximal_cliques(9, triangle)
    assert not any(all(not c <= set(s) for c in maximal) for s in combinations(range(9), 6))
    slots = {3, 4, 5}
    assert all(not any(c <= slots | {i, j} for c in maximal)
               for i, j in combinations(range(3), 2))
    print("The three-group, deficit-two exception is sharp on a nine-vertex control")


def rejection(command, expected):
    result = subprocess.run(command, text=True, capture_output=True, timeout=30)
    assert result.returncode != 0 and expected in (result.stderr + result.stdout), result


def corruption_controls(checker):
    with TemporaryDirectory(prefix="erdos151-mutations-") as tmp:
        folder = Path(tmp)
        modified = folder / "weights.jsonl"
        stage = ROOT / "profile_shared_slot_certificates.jsonl"
        rows = [json.loads(line) for line in stage.read_text().splitlines()]
        # Keep the rest of the domain and proof schema intact.
        rows[0]["cases"][0]["weights"][0][1] = -1
        modified.write_text("".join(json.dumps(row) + "\n" for row in rows))
        rejection([sys.executable, str(ROOT / "profile_shared_slots.py"), "--replay", str(modified)],
                  "AssertionError")
        rows = [json.loads(line) for line in stage.read_text().splitlines()]
        rows[0]["cases"][0]["edges"] += 1
        modified.write_text("".join(json.dumps(row) + "\n" for row in rows))
        rejection([sys.executable, str(ROOT / "profile_shared_slots.py"), "--replay", str(modified)],
                  "AssertionError")
        case = json.loads((ROOT / "zero13/cases.jsonl").read_text().splitlines()[0])
        ledger = folder / "cases.jsonl"
        ledger.write_text(json.dumps(case) + "\n")
        with gzip.open(folder / case["proof"], "wt") as out:
            out.write("0\n")
        rejection([sys.executable, str(ROOT / "replay_zero13.py"), str(checker),
                   "--cases", str(ledger)], "NOT VERIFIED")
    print("Rejected corrupt weight, edge-count binding and RUP proof")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--drat-trim", type=Path)
    args = parser.parse_args()
    insertion_controls()
    if args.drat_trim:
        corruption_controls(args.drat_trim)
