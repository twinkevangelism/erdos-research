"""Small cross-check using sets, all permutations and Floyd-Warshall."""
from itertools import combinations, permutations
from pathlib import Path
import json
from screen import screen, induced_path, graph


def require(ok, data):
    if not ok:
        raise ValueError(data)


def powerset(S):
    for k in range(len(S)+1):
        for c in combinations(S, k):
            yield set(c)


def check(n, E):
    V = set(range(n))
    A = {i: set() for i in V}
    for u, v in E:
        A[u].add(v)
        A[v].add(u)

    def connected(S):
        seen = {min(S)}
        for _ in S:
            seen.update(set.union(*(A[i] for i in seen)) & S)
        return seen == S

    if not connected(V):
        return 0
    actual = screen(n, E)
    k = min(len(S) for S in powerset(V) if len(S) == n-1 or
            (len(S) < n-1 and not connected(V-S)))
    tree = max(len(S) for S in powerset(V) if S and connected(S)
               and sum(len(A[i] & S) for i in S) == 2*(len(S)-1))
    path = lambda p: all(v in A[u] for u, v in zip(p, p[1:]))
    hp = any(path(p) for p in permutations(V))
    longest = max(len(S) for S in powerset(V) if S and
                  sum(len(A[i] & S) for i in S) == 2*(len(S)-1)
                  and any(path(p) for p in permutations(S)))
    c4 = any(path(p) and p[0] in A[p[-1]] for p in permutations(V, 4))
    d = [[0 if i == j else 1 if j in A[i] else n for j in range(n)] for i in range(n)]
    for t in range(n):
        for i in range(n):
            for j in range(n):
                d[i][j] = min(d[i][j], d[i][t]+d[t][j])
    radius = min(map(max, d))
    even = max(sum(x % 2 == 0 for x in row) for row in d)
    second = sorted(map(len, A.values()))[1]
    total = sum(max(len(S) for S in powerset(A[v]) if all(A[i].isdisjoint(S)
                for i in S)) for v in V)
    need = radius + (1 if c4 else (total+n-1)//n)
    expected = (hp, k, tree >= k+3, even, second, radius, c4, need, longest >= need)
    got = (actual['hamiltonian_path'], actual['connectivity'], bool(actual['disqualifying_tree']),
           actual['max_even'], actual['degree_rank_2'], actual['radius'], actual['has_C4'],
           actual['path_target'], bool(actual['sufficient_induced_path']))
    require(expected == got and not actual['candidates'], (n, E, expected, got))
    return 1


def main():
    counts = [sum(check(n, e) for e in powerset(list(combinations(range(n), 2))))
              for n in range(2, 6)]
    require(counts == [1, 4, 38, 728], counts)
    for data, target in [(json.loads(Path(__file__).with_name('petersen.json').read_text()), 5),
                         (dict(n=5, edges=[(v, (v+1)%5) for v in range(5)]), 4)]:
        result = screen(**data)
        require(result['path_target'] == target and result['sufficient_induced_path']
                and not induced_path(graph(**data), target+1), result)
    b = screen(12, [(i, j) for i in range(5) for j in range(5, 12)])
    require(not b['hamiltonian_path'] and b['connectivity'] == 5 and
            len(b['disqualifying_tree']) == 8 and b['max_even'] == 7
            and b['degree_rank_2'] == 5 and not b['candidates'], b)
    for n, e in [(2, []), (2, [(0, 1), (1, 0)]), (2, [(0, 0)]), (2, [(0, 2)])]:
        try:
            graph(n, e)
        except ValueError:
            continue
        raise ValueError(e)
    print(sum(counts), 'connected labelled graphs, two tight paths, K(5,7) and four input checks passed')


if __name__ == '__main__':
    main()
