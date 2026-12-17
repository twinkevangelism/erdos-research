"""Independent quotient-orbit coverage and definition-level sample checks."""
from itertools import combinations, permutations
import json
from pathlib import Path
import sys

from screen import graph, traceable


def require(ok, context):
    if not ok:
        raise ValueError(context)


def quotient(code, q=6):
    a = [set() for _ in range(q)]
    for bit, (u, v) in enumerate(combinations(range(q), 2)):
        if code >> bit & 1:
            a[u].add(v)
            a[v].add(u)
    return a


def connected(a):
    reached, queue = {0}, [0]
    for u in queue:
        for v in a[u]-reached:
            reached.add(v)
            queue.append(v)
    return len(reached) == len(a)


def expand(record):
    a = quotient(record['code'])
    classes = [i for i, size in enumerate(record['sizes']) for _ in range(size)]
    edges = [(u, v) for u, v in combinations(range(len(classes)), 2)
             if (classes[v] in a[classes[u]] if classes[u] != classes[v]
                 else record['flags'] >> classes[u] & 1)]
    return dict(n=len(classes), edges=edges)


def verify(path):
    lines = [json.loads(line) for line in path.read_text().splitlines()]
    require({kind: sum(x['kind'] == kind for x in lines)
             for kind in ['quotient', 'sample', 'progress', 'summary']} ==
            dict(quotient=112, sample=128, progress=112, summary=1),
            'missing or duplicate records')
    qs = [x for x in lines if x['kind'] == 'quotient']
    require(len(qs) == 112, 'wrong quotient count')
    expected = {code for code in range(2**15) if connected(quotient(code))}
    covered = set()
    positions = list(combinations(range(6), 2))
    for i, q in enumerate(qs):
        require(q['index'] == i, 'quotient order mismatch')
        a = quotient(q['code'])
        orbit = {sum(1 << bit for bit, (u, v) in enumerate(positions)
                     if p[v] in a[p[u]]) for p in permutations(range(6))}
        require(q['code'] == min(orbit) and q['orbit'] == len(orbit), 'bad orbit')
        require(covered.isdisjoint(orbit), 'overlapping orbits')
        covered.update(orbit)
    require(covered == expected and len(expected) == 26704, 'incomplete quotient catalogue')
    samples = [x for x in lines if x['kind'] == 'sample']
    todo = {(q['code'], sizes, flags) for q in qs[::7]
            for sizes in [(1, 1, 1, 1, 1, 7), (2, 2, 2, 2, 2, 2)]
            for flags in [0, 21, 42, 63]}
    passing_samples, nontraceable_samples = 0, 0
    for sample in samples:
        key = sample['code'], tuple(sample['sizes']), sample['flags']
        require(key in todo, 'duplicate or unexpected sample')
        todo.remove(key)
        data = expand(sample)
        a = graph(**data)
        n = data['n']
        d = [[0 if u == v else 1 if a[u] >> v & 1 else n
              for v in range(n)] for u in range(n)]
        for w in range(n):
            for u in range(n):
                for v in range(n):
                    d[u][v] = min(d[u][v], d[u][w]+d[w][v])
        even = max(sum(x % 2 == 0 for x in row) for row in d)
        second = sorted(row.bit_count() for row in a)[1]
        hp = traceable(a)
        require((sample['even'], sample['second'], sample['path']) ==
                (even, second, int(hp)), 'sample disagreement')
        require(hp or even > second+1, 'sample is a potential counterexample')
        passing_samples += even <= second+1
        nontraceable_samples += not hp
    require(not todo and len(samples) == 128, 'missing samples')
    require(passing_samples and nontraceable_samples, 'one-sided controls')
    progress = [x for x in lines if x['kind'] == 'progress']
    require(len(progress) == 112, 'incomplete search')
    previous_passing = 0
    for i, row in enumerate(progress, 1):
        require(row['completed_quotients'] == i and row['assignments'] == i*462*64,
                'coverage counter mismatch')
        require(previous_passing <= row['passing'] <= row['assignments'], 'invalid passing count')
        previous_passing = row['passing']
    summary = lines[-1]
    require(summary == dict(kind='summary', quotient_total=112, completed_quotients=112,
                           compositions=462, assignments=112*462*64,
                           passing=previous_passing, candidates=0), 'bad final summary')
    require(all(x['kind'] in {'quotient', 'sample', 'progress', 'summary'} for x in lines),
            'unexpected record or candidate')
    return dict(quotients=112, labelled_quotients=len(expected), assignments=112*462*64,
                samples=len(samples), passing_samples=passing_samples,
                nontraceable_samples=nontraceable_samples, passing=previous_passing)


if __name__ == '__main__':
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('counterexamples/evidence/blowups189/full.jsonl')
    print('Checked orbit coverage and samples:', verify(path))
