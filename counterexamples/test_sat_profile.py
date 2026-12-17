import copy
import json
from itertools import combinations
from pathlib import Path
import unittest
from sat_profile import base_clauses, clause, graph, tree, cut, path, proof_tree
from check_sat_profile import verify


def connects(g, s):
    queue = [min(s)]
    for v in queue:
        queue.extend(w for w in g[v] & s if w not in queue)
    return set(queue) == s


def witness_holds(g, event):
    if event['kind'] == 'tree':
        s = set(event['vertices'])
        return sum(v in g[u] for u,v in combinations(s,2)) == len(s)-1 and connects(g,s)
    if event['kind'] == 'cut':
        part = set(event['part'])
        other = set(range(len(g)))-part-set(event['removed'])
        return all(not g[u] & other for u in part)
    return all(v in g[u] for u,v in zip(event['vertices'],event['vertices'][1:]))


def satisfies(c, model):
    return any(bool(model >> (abs(x)-1) & 1) == (x > 0) for x in c)


class Checks(unittest.TestCase):
    def test_all_small_clauses(self):
        events = 0
        for m in (2,3):
            n = m+3
            for code in range(2**(3*m)):
                p = dict(n=n,k=1,rows=[code >> (3*i) & 7 for i in range(m)])
                formula = base_clauses(p)
                graphs = [graph(p,model) for model in range(2**(m*(m-1)//2))]
                for model,g in enumerate(graphs):
                    t = tree(g,4)
                    if min(map(len,g)) >= 1 and t is None:
                        self.assertTrue(all(satisfies(c,model) for c in formula))
                    e = dict(model=model)
                    c = cut(g,0)
                    if t is not None:
                        e.update(kind='tree',vertices=t)
                    elif c:
                        e.update(kind='cut',removed=c[0],part=c[1])
                    else:
                        h = path(g)
                        self.assertIsNotNone(h)
                        e.update(kind='path',vertices=h)
                    learned = clause(p,e)
                    for other,alternate in enumerate(graphs):
                        if not satisfies(learned,other):
                            self.assertTrue(witness_holds(alternate,e))
                    events += 1
        self.assertEqual(events,4224)

    def test_certificate_and_mutations(self):
        record = json.loads((Path(__file__).parent/'evidence/sat/n14-k3-91256-proof.json').read_text())
        self.assertEqual(verify(record),dict(events=5,clauses=47,proof_nodes=1))
        variants = []
        a=copy.deepcopy(record); a['events'][0]['vertices'][0]=a['events'][0]['vertices'][1];variants.append(a)
        a=copy.deepcopy(record); a['proof']['units'][0]*=-1;variants.append(a)
        a=copy.deepcopy(record); a['proof']['units']=[];variants.append(a)
        a=copy.deepcopy(record); a['events'][0]['model']=2**100;variants.append(a)
        for bad in variants:
            with self.assertRaises(ValueError):
                verify(bad)
        # A redundant two-way split checks both verifier branches.
        branch=copy.deepcopy(record)
        old=branch['proof']
        branch['proof']=dict(units=[],split=1,positive=old,negative=copy.deepcopy(old))
        self.assertEqual(verify(branch)['proof_nodes'],3)
        branch['proof']['negative']['units']=[]
        with self.assertRaises(ValueError):
            verify(branch)

    def test_dpll_controls(self):
        proof,nodes=proof_tree([[1,2],[-1,2],[1,-2],[-1,-2]])
        self.assertEqual(nodes,3)
        self.assertIn('split',proof)
        with self.assertRaises(ValueError):
            proof_tree([[1,2]])
        with self.assertRaises(TimeoutError):
            proof_tree([[1],[-1]],max_nodes=0)


if __name__ == '__main__':
    unittest.main()
