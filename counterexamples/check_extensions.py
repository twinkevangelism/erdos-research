"""Compare each sample with the full twelve-vertex endpoint DP."""
from pathlib import Path
from itertools import combinations, product
import json
import sys
from screen import traceable

root = Path(__file__).resolve().parent
logs = Path(sys.argv[1]) if len(sys.argv)>1 else root/'evidence'
petersen = {tuple(sorted(e)) for e in json.loads((root/'petersen.json').read_text())['edges']}
cycle = lambda n: [(v, (v+1) % n) for v in range(n)]
prism = cycle(5) + [(u+5,v+5) for u,v in cycle(5)] + [(u,u+5) for u in range(5)]
bases = [petersen, set(combinations(range(10),2))-petersen, prism, cycle(10),
         list(product(range(4), range(4,10)))]
expected = [40, 10, 10, 3962, 73728]
sample_count = 0
for i, base in enumerate(bases):
    *samples, summary = (logs/f'{i}.log').read_text().splitlines()
    total = 1024**2 - 1 + 1023**2  # joined new pair or separate attachments
    if summary != (f'core {i} masks 2097152 connected {total} spanning {total-expected[i]} '
                   f'nontraceable {expected[i]} among_them_k_ge_3 {37496 if i == 4 else 0} candidates 0'):
        raise ValueError(summary)
    todo = set(product([0,7,341,1023],[0,2,17,341,1024,2047]))
    for line in samples:
        name, j, a, b, hp = line.split()
        if name != 'sample' or int(j)!=i or hp not in ('0','1'):
            raise ValueError(line)
        a,b = int(a),int(b)
        todo.remove((a,b))
        edges = list(base) + [(v,10) for v in range(10) if a>>v&1]
        edges += [(v,11) for v in range(11) if b>>v&1]
        adj = [0]*12
        for u,v in edges:
            adj[u]|=1<<v
            adj[v]|=1<<u
        if traceable(adj) != bool(int(hp)):
            raise ValueError(line)
        sample_count += 1
    if todo:
        raise ValueError(todo)
print('Matched',sample_count,'path checks and all five summaries.')
print('Nontraceable connected cases with multiplicity:',sum(expected))
