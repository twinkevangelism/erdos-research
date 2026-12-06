"""Independent deficit census and small marked-clique edge lower bounds."""

from collections import Counter
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
import json
from pathlib import Path


Q = frozenset(range(4))
PAIRS = tuple(map(frozenset, combinations(sorted(Q), 2)))
TRIPLES = tuple(map(frozenset, combinations(sorted(Q), 3)))
SINGLES = tuple(frozenset({i}) for i in sorted(Q))
TRACES = tuple(frozenset(i for i in Q if mask & (1 << i)) for mask in range(1, 15))


def labelled(cap, hit):
    """Choose deficits and shared-trace multisets, then fill the singletons."""
    slack = 4 * (3 * cap - hit)
    for deficits in product(range(cap + 1), repeat=4):
        left = slack - 3 * sum(deficits)
        if left < 0:
            continue
        for t in range(left // 5 + 1):
            for triples in combinations_with_replacement(TRIPLES, t):
                for p in range((left - 5 * t) // 2 + 1):
                    for pairs in combinations_with_replacement(PAIRS, p):
                        shared = pairs + triples
                        singles = [cap - deficits[i] - sum(i in m for m in shared) for i in range(4)]
                        if min(singles) < 0 or sum(singles) + p + t - max(singles) < hit:
                            continue
                        yield Counter(shared) + Counter(dict(zip(SINGLES, singles)))


def row(counts):
    return tuple(counts[m] for m in TRACES)


def orbit(counts):
    for p in permutations(sorted(Q)):
        yield row(Counter({frozenset(p[i] for i in m): n for m, n in counts.items()}))


def census():
    raw = [row(c) for c in labelled(6, 15)]
    assert len(raw) == len(set(raw)) == 979
    saved = json.loads(Path(__file__).with_name("profile_census.json").read_text())
    saved_profiles = [tuple(p) for p in saved["profiles"]]
    covered = []
    for p in saved_profiles:
        images = set(orbit(Counter(dict(zip(TRACES, p)))))
        assert p == min(images)
        covered.extend(images)
    assert len(saved_profiles) == 92
    assert len(covered) == len(set(covered)) and set(covered) == set(raw)
    assert all(sum(p) <= 37 for p in covered)
    print("Census independently covers 979 labelled profiles in 92 disjoint orbits")


def balanced_edges(order, parts):
    q, r = divmod(order, parts)
    return parts * q * (q - 1) // 2 + r * q


def exterior_minimum(order, c):
    a = [c[m] for m in SINGLES]
    traces = [m for m in PAIRS + TRIPLES if c[m]]
    b = [sum(n for m, n in c.items() if i in m) for i in range(4)]
    z = order - 4 - sum(c.values())
    fixed = 6 + sum(b) + balanced_edges(z, 3)
    saturated = [i for i in Q if b[i] == 3]
    demands = [(i, j) for i in saturated for j in Q if i != j and a[j] >= 2]
    needs = tuple(a[j] - 1 for _, j in demands)
    caps = tuple(c[m] * (6 - len(m)) for m in traces)

    # Each edge between trace classes is represented by the demands it can
    # discharge and one unit of capacity if it uses a shared slot.
    atoms = [[] for _ in demands]
    for left, right in combinations([m for m in SINGLES + tuple(traces) if c[m]], 2):
        cover = tuple(k for k, (i, j) in enumerate(demands)
                      if (left == SINGLES[j] and i in right)
                      or (right == SINGLES[j] and i in left))
        if not cover:
            continue
        budget = next((traces.index(m) for m in (left, right) if m in traces), None)
        for k in cover:
            atoms[k].append((cover, budget))

    @lru_cache(maxsize=None)
    def crossing(need, remaining):
        first = next((i for i, n in enumerate(need) if n), None)
        if first is None:
            return 0
        lower = 100
        for cover, budget in atoms[first]:
            if budget is not None and not remaining[budget]:
                continue
            after = tuple(n - int(n > 0 and j in cover) for j, n in enumerate(need))
            capacity = tuple(x - int(j == budget) for j, x in enumerate(remaining))
            lower = min(lower, 1 + crossing(after, capacity))
        return lower

    best = 100
    for shared_edges in product(*(range(1 + min(c[m] * z, cap))
                                   for m, cap in zip(traces, caps))):
        # A saturated link of three slots accepts at most three sole users.
        required = [max(0, 2 * z - 3 - sum(x for m, x in zip(traces, shared_edges) if i in m))
                    for i in saturated]
        if any(x > a[i] * min(z, 5) for i, x in zip(saturated, required)):
            continue
        capacity = tuple(cap - x for cap, x in zip(caps, shared_edges))
        best = min(best, fixed + sum(shared_edges) + sum(required) + crossing(needs, capacity))
    return best


def density():
    results = {}
    for n in (19, 20):
        patterns = {min(orbit(c)) for c in labelled(3, n - 12)}
        laws = {p: exterior_minimum(n, Counter(dict(zip(TRACES, p)))) for p in patterns}
        results[n] = min(laws.values())
        print(f"Order {n} with marked K4: {len(laws)} profiles, lower bound {results[n]}")
    assert results[19] >= 38 and results[20] >= 46


def exoo():
    jumps = {1, 3, 5, 12, 19}
    rows = [sum(1 << v for v in range(45) if (v - u) % 45 in jumps
                or (u - v) % 45 in jumps) for u in range(45)]
    assert all(not rows[u] & rows[v] for u, v in combinations(range(45), 2)
               if rows[u] >> v & 1)

    @lru_cache(maxsize=None)
    def alpha(mask):
        if not mask:
            return 0
        lead = mask & -mask
        rest = mask ^ lead
        return max(alpha(rest), 1 + alpha(rest & ~rows[lead.bit_length() - 1]))

    assert alpha((1 << 45) - 1) == 10
    print("Exoo's 45-vertex circulant is triangle-free with independence number 10")


if __name__ == "__main__":
    census()
    density()
    exoo()
