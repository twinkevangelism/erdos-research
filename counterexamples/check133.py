"""Definition-level candidate checks and independent small-generator coverage."""
from itertools import combinations, permutations
import json
from pathlib import Path
import hashlib
import re


def require(ok, context):
    if not ok:
        raise ValueError(context)


def decode(s):
    n = ord(s[0])-63
    require(2 <= n <= 16 and len(s) == 1+(n*(n-1)//2+5)//6, 'invalid graph6')
    require(all(63 <= ord(c) <= 126 for c in s), 'invalid graph6 byte')
    bits = ''.join(f'{ord(c)-63:06b}' for c in s[1:])
    return n, [(u, v) for bit, (u, v) in
               zip(bits, ((u, v) for v in range(1, n) for u in range(v))) if bit == '1']


def encode(n, edges):
    edges = {tuple(sorted(e)) for e in edges}
    bits = ''.join('1' if (u, v) in edges else '0'
                   for v in range(1, n) for u in range(v))
    bits += '0'*(-len(bits) % 6)
    return chr(n+63)+''.join(chr(63+int(bits[i:i+6], 2)) for i in range(0, len(bits), 6))


def analyse(n, edges):
    a = {v: set() for v in range(n)}
    for u, v in edges:
        require(0 <= u < n and 0 <= v < n and u != v and v not in a[u], 'invalid edge')
        a[u].add(v)
        a[v].add(u)
    require(all(len(a[u] & a[v]) <= 1 for u, v in combinations(range(n), 2)), 'contains C4')
    eccentricities = []
    for start in a:
        d, queue = {start: 0}, [start]
        for u in queue:
            for v in a[u]:
                if v not in d:
                    d[v] = d[u]+1
                    queue.append(v)
        require(len(d) == n, 'disconnected graph')
        eccentricities.append(max(d.values()))
    local_sum = 0
    for neighbors in a.values():
        local_sum += max(size for size in range(len(neighbors)+1)
                         if any(all(v not in a[u] for u, v in combinations(s, 2))
                                for s in combinations(neighbors, size)))
    longest = 1
    for size in range(n, 1, -1):
        found = False
        for seq in combinations(range(n), size):
            vertices = set(seq)
            degrees = [len(a[v] & vertices) for v in seq]
            if sorted(degrees) != [1, 1]+[2]*(size-2):
                continue
            reached, queue = {seq[0]}, [seq[0]]
            for u in queue:
                for v in (a[u] & vertices)-reached:
                    reached.add(v)
                    queue.append(v)
            if reached == vertices:
                found = True
                break
        if found:
            longest = size
            break
    radius = min(eccentricities)
    return dict(n=n, radius=radius, local_sum=local_sum, longest_path=longest,
                counterexample=n*(longest-radius) < local_sum)


def catalogue(path):
    positions = list(combinations(range(6), 2))
    expected = set()
    for code in range(2**15):
        a = [set() for _ in range(6)]
        for bit, (u, v) in enumerate(positions):
            if code >> bit & 1:
                a[u].add(v)
                a[v].add(u)
        if any(len(a[u] & a[v]) > 1 for u, v in positions):
            continue
        reached, queue = {0}, [0]
        for u in queue:
            for v in a[u]-reached:
                reached.add(v)
                queue.append(v)
        if len(reached) == 6:
            expected.add(code)
    covered, count = set(), 0
    for line in path.read_text().splitlines():
        encoded, length, payload = line.split()
        n, edges = decode(encoded)
        require(n == 6, 'wrong control order')
        a = [set() for _ in range(n)]
        for u, v in edges:
            a[u].add(v)
            a[v].add(u)
        orbit = {sum(1 << bit for bit, (u, v) in enumerate(positions)
                     if p[v] in a[p[u]]) for p in permutations(range(6))}
        require(covered.isdisjoint(orbit), 'duplicate graph orbit')
        covered.update(orbit)
        checked = analyse(n, edges)
        require(not checked['counterexample'], 'control candidate')
        length, payload = int(length), int(payload)
        vertices = [(payload >> (4*i)) & 15 for i in range(length)]
        require(2 <= length <= n and len(set(vertices)) == length and max(vertices) < n,
                'invalid path vertices')
        require(all((v in a[u]) == (j == i+1)
                    for i, u in enumerate(vertices) for j, v in enumerate(vertices) if i < j),
                'invalid induced path')
        require(n*(length-checked['radius']) >= checked['local_sum'], 'insufficient certificate')
        count += 1
    require(covered == expected and count > 0, 'incomplete order-six generator coverage')
    return dict(representatives=count, labelled_graphs=len(expected))


def replay(directory):
    manifest = json.loads((directory/'manifest.json').read_text())
    require(manifest['target'] == 133 and manifest['orders'] in
            [list(range(2, maximum+1)) for maximum in (12, 13, 14)], 'wrong planned domain')
    require(set(manifest['source_sha256']) ==
            {'search133.cpp', 'verify133.cpp', 'check133.py', 'run133.py'}, 'wrong source list')
    for name, expected in manifest['source_sha256'].items():
        actual = hashlib.sha256((Path('counterexamples')/name).read_bytes()).hexdigest()
        require(actual == expected, f'source changed: {name}')
    require(manifest['generator']['archive_sha256'] ==
            '9fc4edae04f88a0f5883985be3b39cf7f898fd6cc96e96b9ee25452743cc1b5b',
            'different generator archive')
    completed = []
    for i, case in enumerate(manifest['cases']):
        name = 'equality' if i == 0 else f'n{i+1}'
        require(case['name'] == name, 'case gap or reordering')
        if case['status'] != 'complete':
            require(i == len(manifest['cases'])-1, 'skipped incomplete case')
            break
        require(case['search_exit_code'] == case['verification_exit_code'] == 0 and
                case.get('generator_exit_code', 0) == 0, 'unsuccessful process')
        count = case['graphs']
        summary = json.loads((directory/(name+'-search.stderr')).read_text().splitlines()[-1])
        require(summary == dict(status='complete', graphs=count) and count > 0, 'bad search summary')
        orders = {'5': 1, '10': 1} if i == 0 else {str(i+1): count}
        verified = json.loads((directory/(name+'-verification.json')).read_text())
        require(verified == dict(verified=count, orders=orders), 'verification mismatch')
        if i:
            message = (directory/(name+'-generator.stderr')).read_text()
            match = re.search(r'>Z\s+(\d+)\s+graphs generated', message)
            require(match is not None and int(match.group(1)) == count, 'generator count mismatch')
            completed.append(i+1)
    require(completed == manifest['orders'][:len(completed)], 'noncontiguous coverage')
    require(len(completed) <= len(manifest['orders']), 'exceeded planned domain')
    control = catalogue(directory/'n6.cert') if 6 in completed else None
    require(control is None or control == manifest['small_catalogue'], 'catalogue mismatch')
    return dict(completed_orders=completed, small_catalogue=control)


if __name__ == '__main__':
    import sys
    if len(sys.argv) == 3 and sys.argv[1] == '--catalogue':
        print('Checked', catalogue(Path(sys.argv[2])))
    elif len(sys.argv) == 3 and sys.argv[1] == '--replay':
        print('Checked', replay(Path(sys.argv[2])))
    else:
        data = json.loads(Path(sys.argv[1]).read_text())
        print(json.dumps(analyse(data['n'], data['edges']), indent=2))
