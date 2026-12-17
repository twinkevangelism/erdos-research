"""Check graph witnesses and a DPLL refutation without importing a SAT solver."""
from itertools import combinations
import json
from pathlib import Path
import sys


def check(ok, context):
    if not ok:
        raise ValueError(context)


def verify(record):
    p = record['profile']
    n, k = p['n'], p['k']
    check(type(n) is int and type(k) is int and 4 <= n <= 16 and 1 <= k <= 5, p)
    r = k+2
    check(n >= 2*k+2 and len(p['rows']) == n-r, p)
    check(all(type(x) is int and 0 <= x < 2**r for x in p['rows']), p)
    supports = {v: {c for c in range(r) if mask >> c & 1}
                for v, mask in enumerate(p['rows'], r)}
    variables = list(combinations(range(r, n), 2))
    ids = {e: i for i, e in enumerate(variables, 1)}
    clauses = []
    for c in range(r):
        if sum(c in s for s in supports.values()) < k:
            clauses.append([])
    for v, s in supports.items():
        incident = [i for edge, i in ids.items() if v in edge]
        required = k-len(s)
        if required > len(incident):
            clauses.append([])
        elif required > 0:
            clauses += list(map(list, combinations(incident, len(incident)-required+1)))
    for (u, v), i in ids.items():
        exclusive = len(supports[u] ^ supports[v])
        if exclusive > k:
            clauses.append([-i])
        if supports[u] & supports[v] and exclusive >= k:
            clauses.append([i])

    def satisfies(clause, model):
        return any(bool(model >> (abs(lit)-1) & 1) == (lit > 0) for lit in clause)

    def connected(vertices, adjacency):
        reached = {min(vertices)}
        queue = list(reached)
        for v in queue:
            for w in adjacency[v]:
                if w in vertices and w not in reached:
                    reached.add(w)
                    queue.append(w)
        return reached == vertices

    for event in record['events']:
        model = event['model']
        check(type(model) is int and 0 <= model < 2**len(variables), event)
        check(all(satisfies(c, model) for c in clauses), 'event model violates prior clauses')
        adjacency = {v: set() for v in range(n)}
        for v, s in supports.items():
            adjacency[v].update(s)
            for c in s:
                adjacency[c].add(v)
        for (u, v), i in ids.items():
            if model >> (i-1) & 1:
                adjacency[u].add(v)
                adjacency[v].add(u)
        if event['kind'] == 'tree':
            seq = event['vertices']
            vertices = set(seq)
            check(len(seq) == len(vertices) == k+3 and vertices <= set(range(n)), event)
            edges = sum(v in adjacency[u] for u, v in combinations(vertices, 2))
            check(edges == len(vertices)-1 and connected(vertices, adjacency), event)
            learned = [(-i if model >> (i-1) & 1 else i)
                       for (u, v), i in ids.items() if u in vertices and v in vertices]
        elif event['kind'] == 'cut':
            deleted, part = event['removed'], set(event['part'])
            check(len(deleted) == len(set(deleted)) == k-1 and set(deleted) <= set(range(n)), event)
            rest = set(range(n))-set(deleted)
            check(set() < part < rest, event)
            other = rest-part
            check(all(not adjacency[u] & other for u in part), event)
            learned = [i for (u, v), i in ids.items()
                       if (u in part and v in other) or (v in part and u in other)]
        elif event['kind'] == 'path':
            seq = event['vertices']
            check(len(seq) == n and set(seq) == set(range(n)), event)
            path_edges = [tuple(sorted(e)) for e in zip(seq, seq[1:])]
            check(all(v in adjacency[u] for u, v in path_edges), event)
            learned = [-ids[e] for e in path_edges if e in ids]
        else:
            raise ValueError(event)
        check(not satisfies(learned, model), 'learned clause keeps its model')
        clauses.append(learned)

    nodes = 0

    def verify_node(node, assignment):
        nonlocal nodes
        nodes += 1
        check(nodes <= 100000 and type(node) is dict, 'invalid proof node')
        assignment = assignment.copy()
        for lit in node['units']:
            check(type(lit) is int and 1 <= abs(lit) <= len(variables), lit)
            check(abs(lit) not in assignment, 'reassigned unit')
            justified = False
            for c in clauses:
                if any(abs(x) in assignment and assignment[abs(x)] == (x > 0) for x in c):
                    continue
                remaining = [x for x in c if abs(x) not in assignment]
                if remaining == [lit]:
                    justified = True
                    break
            check(justified, 'unjustified unit')
            assignment[abs(lit)] = lit > 0
        if 'conflict' in node:
            check(set(node) == {'units', 'conflict'} and node['conflict'] is True, node)
            check(any(all(abs(x) in assignment and assignment[abs(x)] != (x > 0)
                          for x in c) for c in clauses), 'missing conflict')
        else:
            check(set(node) == {'units', 'split', 'positive', 'negative'}, node)
            v = node['split']
            check(type(v) is int and 1 <= v <= len(variables) and v not in assignment, v)
            verify_node(node['positive'], {**assignment, v: True})
            verify_node(node['negative'], {**assignment, v: False})

    check(record['status'] == 'proof_produced' and 'proof' in record, 'no refutation')
    verify_node(record['proof'], {})
    return dict(events=len(record['events']), clauses=len(clauses), proof_nodes=nodes)


if __name__ == '__main__':
    print('Verified', verify(json.loads(Path(sys.argv[1]).read_text())))
