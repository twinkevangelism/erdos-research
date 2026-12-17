"""Bounded witness-guided SAT search on one marked independent-set profile."""
from collections import Counter
from itertools import combinations
import argparse
import json
from pathlib import Path
import time


def require(ok, message):
    if not ok:
        raise ValueError(message)


def validate(p):
    n, k, rows = p['n'], p['k'], p['rows']
    require(type(n) is int and type(k) is int and 4 <= n <= 16 and 1 <= k <= 5, p)
    r = k + 2
    require(n >= 2*k+2 and len(rows) == n-r, p)
    require(all(type(x) is int and 0 <= x < 2**r for x in rows), p)


def pairs(p):
    return list(combinations(range(p['k']+2, p['n']), 2))


def base_clauses(p):
    validate(p)
    r, k, n = p['k']+2, p['k'], p['n']
    edges = pairs(p)
    clauses = []
    for col in range(r):
        if sum(row >> col & 1 for row in p['rows']) < k:
            clauses.append([])
    for v in range(r, n):
        incident = [i+1 for i, edge in enumerate(edges) if v in edge]
        need = k - p['rows'][v-r].bit_count()
        if need > len(incident):
            clauses.append([])
        elif need > 0:
            clauses.extend(map(list, combinations(incident, len(incident)-need+1)))
    for i, (u, v) in enumerate(edges, 1):
        a, b = p['rows'][u-r], p['rows'][v-r]
        diff = (a ^ b).bit_count()
        if diff > k:
            clauses.append([-i])
        if a & b and diff >= k:
            clauses.append([i])
    return clauses


def graph(p, assignment):
    g = [set() for _ in range(p['n'])]
    r = p['k']+2
    for v, mask in enumerate(p['rows'], r):
        for u in range(r):
            if mask >> u & 1:
                g[v].add(u)
                g[u].add(v)
    for i, (u, v) in enumerate(pairs(p)):
        if assignment >> i & 1:
            g[u].add(v)
            g[v].add(u)
    return g


def component(g, vertices):
    seen = {min(vertices)}
    queue = list(seen)
    for v in queue:
        for u in (g[v] & vertices) - seen:
            seen.add(u)
            queue.append(u)
    return seen


def tree(g, size):
    for seq in combinations(range(len(g)), size):
        s = set(seq)
        if sum(len(g[v] & s) for v in s) == 2*(size-1) and component(g, s) == s:
            return list(seq)


def cut(g, size):
    for removed in combinations(range(len(g)), size):
        remaining = set(range(len(g))) - set(removed)
        part = component(g, remaining)
        if part != remaining:
            return list(removed), sorted(part)


def path(g):
    n = len(g)
    adj = [sum(1 << v for v in a) for a in g]
    ends = [0] * (1 << n)
    for s in range(1, 1 << n):
        b = s
        while b:
            vbit = b & -b
            v = vbit.bit_length()-1
            previous = s ^ vbit
            if not previous or ends[previous] & adj[v]:
                ends[s] |= vbit
            b ^= vbit
    if not ends[-1]:
        return None
    s = (1 << n)-1
    v = (ends[-1] & -ends[-1]).bit_length()-1
    out = []
    while s:
        out.append(v)
        s ^= 1 << v
        if s:
            options = ends[s] & adj[v]
            v = (options & -options).bit_length()-1
    return out[::-1]


def clause(p, event):
    edges = pairs(p)
    assignment = event['model']
    require(type(assignment) is int and 0 <= assignment < 1 << len(edges), event)
    g = graph(p, assignment)
    if event['kind'] == 'tree':
        s = set(event['vertices'])
        require(len(s) == p['k']+3 and s <= set(range(p['n'])), event)
        require(sum(len(g[v] & s) for v in s) == 2*(len(s)-1) and component(g, s) == s,
                'invalid tree')
        result = [-(i+1) if assignment >> i & 1 else i+1
                  for i, (u, v) in enumerate(edges) if u in s and v in s]
    elif event['kind'] == 'cut':
        removed, part = set(event['removed']), set(event['part'])
        remaining = set(range(p['n'])) - removed
        require(len(removed) == p['k']-1 and removed <= set(range(p['n'])), event)
        require(set() < part < remaining, event)
        other = remaining - part
        require(all(not g[v] & other for v in part), 'invalid cut')
        result = [i+1 for i, (u, v) in enumerate(edges)
                  if (u in part and v in other) or (v in part and u in other)]
    elif event['kind'] == 'path':
        seq = event['vertices']
        require(len(seq) == p['n'] and set(seq) == set(range(p['n'])), event)
        used = {tuple(sorted((u, v))) for u, v in zip(seq, seq[1:])}
        require(all(v in g[u] for u, v in used), 'invalid path')
        result = [-(i+1) for i, edge in enumerate(edges) if edge in used]
    else:
        raise ValueError(event)
    require(all(bool(assignment >> (abs(lit)-1) & 1) != (lit > 0) for lit in result),
            'clause does not reject its model')
    return result


def proof_tree(clauses, seconds=30, max_nodes=100000):
    deadline = time.monotonic()+seconds
    nodes = 0

    def assign(formula, lit):
        return [[x for x in c if x != -lit] for c in formula if lit not in c]

    def prove(formula):
        nonlocal nodes
        nodes += 1
        if nodes > max_nodes or time.monotonic() > deadline:
            raise TimeoutError('DPLL proof budget')
        units = []
        while True:
            if any(not c for c in formula):
                return dict(units=units, conflict=True)
            require(formula, 'DPLL found a satisfying assignment')
            unit = next((c[0] for c in formula if len(c) == 1), None)
            if unit is None:
                break
            units.append(unit)
            formula = assign(formula, unit)
        frequency = Counter(abs(x) for c in formula for x in c)
        split = max(frequency, key=frequency.get)
        return dict(units=units, split=split,
                    positive=prove(assign(formula, split)),
                    negative=prove(assign(formula, -split)))
    result = prove(clauses)
    return result, nodes


def solve(p, seconds, steps):
    import z3
    clauses = base_clauses(p)
    variables = [z3.Bool(f'e{i}') for i in range(1, len(pairs(p))+1)]
    solver = z3.Solver()

    def add(c):
        solver.add(z3.Or(*[variables[x-1] if x > 0 else z3.Not(variables[-x-1]) for x in c]))
    for c in clauses:
        add(c)
    events = []
    started = time.monotonic()
    status = 'interrupted'
    candidate = None
    for _ in range(steps):
        remaining = seconds - (time.monotonic()-started)
        if remaining <= 0:
            break
        solver.set(timeout=max(1, int(remaining*1000)))
        result = solver.check()
        if result == z3.unsat:
            status = 'unverified_unsat'
            break
        if result == z3.unknown:
            status = 'unknown'
            break
        model = solver.model()
        assignment = sum(1 << i for i, v in enumerate(variables)
                         if z3.is_true(model.eval(v, model_completion=True)))
        g = graph(p, assignment)
        event = dict(model=assignment)
        t = tree(g, p['k']+3)
        if t is not None:
            event.update(kind='tree', vertices=t)
        else:
            c = cut(g, p['k']-1)
            if c:
                event.update(kind='cut', removed=c[0], part=c[1])
            else:
                h = path(g)
                if h:
                    event.update(kind='path', vertices=h)
                else:
                    status, candidate = 'candidate', assignment
                    break
        learned = clause(p, event)
        clauses.append(learned)
        add(learned)
        events.append(event)
    output = dict(profile=p, solver='z3 '+z3.get_version_string(), status=status,
                  events=events, seconds=round(time.monotonic()-started, 4))
    if candidate is not None:
        from screen import screen
        g = graph(p, candidate)
        checked = screen(p['n'], [(u,v) for u in range(p['n']) for v in g[u] if u < v])
        require(199 in checked['candidates'] and checked['connectivity'] >= p['k'],
                'independent candidate check failed')
        output['candidate'] = candidate
        output['independent_check'] = checked
    if status == 'unverified_unsat':
        try:
            output['proof'], output['proof_nodes'] = proof_tree(clauses)
            output['status'] = 'proof_produced'
        except TimeoutError:
            pass
    return output


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('profile', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--seconds', type=float, default=120)
    parser.add_argument('--steps', type=int, default=1000)
    args = parser.parse_args()
    require(0 < args.seconds <= 300 and 0 < args.steps <= 10000, 'invalid budget')
    result = solve(json.loads(args.profile.read_text()), args.seconds, args.steps)
    args.output.write_text(json.dumps(result, separators=(',', ':'))+'\n')
    print(result['status'], len(result['events']), 'events',
          result.get('proof_nodes', 0), 'proof nodes', result['seconds'], 'seconds')
