"""Definition-level screening for three Written on the Wall II questions."""
from itertools import combinations
from pathlib import Path
import json
import sys


def bits(mask):
    while mask:
        b = mask & -mask
        yield b.bit_length()-1
        mask ^= b


def graph(n, edges):
    if type(n) is not int or not 2 <= n <= 18:
        raise ValueError("require 2 <= n <= 18")
    adj = [0]*n
    for u, v in edges:
        if not all(type(x) is int and 0 <= x < n for x in (u, v)):
            raise ValueError("invalid vertex")
        if u == v or adj[u] >> v & 1:
            raise ValueError("loop or duplicate edge")
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    if not connected(adj, (1 << n)-1):
        raise ValueError("require connected graph")
    return adj


def connected(adj, mask):
    left = mask
    frontier = mask & -mask
    while frontier:
        left &= ~frontier
        following = 0
        for v in bits(frontier):
            following |= adj[v]
        frontier = following & left
    return not left


def masks(n, size):
    for c in combinations(range(n), size):
        yield sum(1 << i for i in c)


def connectivity(adj):
    n = len(adj)
    full = (1 << n)-1
    delta = min(row.bit_count() for row in adj)
    for k in range(1, delta):
        if any(not connected(adj, full ^ m) for m in masks(n, k)):
            return k
    return delta


def tree_at(adj, size):
    for m in masks(len(adj), size):
        if (sum((adj[i] & m).bit_count() for i in bits(m)) == 2*(size-1)
                and connected(adj, m)):
            return list(bits(m))
    return None


def traceable(adj):
    # ends[S] records all possible last vertices of paths on exactly S.
    ends = [0] * (1 << len(adj))
    for v in range(len(adj)):
        ends[1 << v] = 1 << v
    for s in range(1, len(ends)):
        for v in bits(ends[s]):
            for w in bits(adj[v] & ~s):
                ends[s | (1 << w)] |= 1 << w
    return bool(ends[-1])


def distances(adj, v):
    d = [-1]*len(adj)
    d[v] = 0
    queue = [v]
    for u in queue:
        for w in bits(adj[u]):
            if d[w] == -1:
                d[w] = d[u]+1
                queue.append(w)
    return d


def induced_path(adj, size):
    def extend(v, forbidden, remaining):
        if remaining == 1:
            return [v]
        for w in bits(adj[v] & ~forbidden):
            tail = extend(w, forbidden | adj[v] | (1 << v), remaining-1)
            if tail:
                return [v] + tail
    for v in range(len(adj)):
        found = extend(v, 0, size)
        if found:
            return found
    return None


def screen(n, edges):
    a = graph(n, edges)
    rows = [distances(a, v) for v in range(n)]
    r = min(map(max, rows))
    even = max(sum(d % 2 == 0 for d in row) for row in rows)
    degrees = sorted(row.bit_count() for row in a)
    k = connectivity(a)
    tree = tree_at(a, k+3)
    hp = traceable(a)
    c4 = any((u & v).bit_count() >= 2 for u, v in combinations(a, 2))
    # In the C4 branch the conjecture's exponent is zero.
    extra = n if c4 else sum(degrees) - sum(
        (a[v] & a[u]).bit_count() for v in range(n) for u in bits(a[v]))//2
    need = r + (extra + n - 1)//n
    path = induced_path(a, need)
    return dict(hamiltonian_path=hp, connectivity=k, disqualifying_tree=tree,
                max_even=even, degree_rank_2=degrees[1], radius=r, has_C4=c4,
                path_target=need, sufficient_induced_path=path,
                candidates=[i for i, ok in [(199, not hp and tree is None),
                            (189, not hp and even <= degrees[1]+1),
                            (133, path is None)] if ok])


if __name__ == "__main__":
    print(json.dumps(screen(**json.loads(Path(sys.argv[1]).read_text())), indent=2))
