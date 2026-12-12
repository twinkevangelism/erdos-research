"""Audit all retained 14-edge zero graphs in the common adjacency model."""

import argparse
from concurrent.futures import ProcessPoolExecutor
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
import sys
from threading import Timer
from time import monotonic

from pysat.solvers import Solver

from attachment_masks import graph6_rows, replay
from realize_k4 import Encoding, FULL, ZERO_PROFILE, graph6_edges, write_dimacs
from residual_count import DENSE, support_edge_cap


class FixedSupportEncoding(Encoding):
    """Use fixed zero edges before constructing the cardinality counters."""

    def build(self):
        edges = graph6_edges(self.zero_graph, self.z)
        degree = Counter(v for pair in edges for v in pair)
        relabel = dict(zip(sorted(self.z, key=lambda v: degree[v]), self.z))
        self.zero_edges = {tuple(sorted((relabel[u], relabel[v]))) for u, v in edges}
        for a, b in combinations(self.z, 2):
            self.edges[a, b] = self.true if (a, b) in self.zero_edges else -self.true
        for v in self.z:
            if len(self.z) == 13 and degree[v] > 5:
                self.clause([])
        super().build()
        for index, support in enumerate(self.support):
            residual = self.z + support
            for v in residual:
                self.between(self.neighbors(v, residual), max(0, len(residual) - 18), 6)
            if len(residual) in DENSE:
                self.atleast(self.edge_vars(residual), DENSE[len(residual)])
            if len(support) >= 4:
                cap = support_edge_cap(self.profile, index, len(support))
                self.atmost(self.edge_vars(support), cap)
        self.saturated_zero_coverage()

    def saturated_zero_coverage(self):
        for u in self.z:
            high = self.pool.id()
            self.atmost(self.neighbors(u, FULL), 8, -high)
            self.atleast(self.neighbors(u, FULL), 9, high)
            for v in self.z:
                if u == v or self.edge(u, v) == self.true:
                    continue
                common = [(w, self.conjunction([self.edge(u, w), self.edge(v, w)]))
                          for w in FULL[4:] if w != u and w != v]
                common = [(w, witness) for w, witness in common if witness != -self.true]
                witnesses = [witness for _, witness in common]
                self.clause([-high, *witnesses])
                # The one-common-neighbor case forces that edge to be lone.
                for i, (w, witness) in enumerate(common):
                    if self.true not in witnesses[:i] + witnesses[i + 1:]:
                        maximal = self.global_blocker(FULL, tuple(sorted((v, w))))
                        self.clause([-high, -witness, maximal,
                                     *witnesses[:i], *witnesses[i + 1:]])

    def fix_zero_graph(self, record):
        all_cliques = [c for k in range(1, 5) for c in combinations(self.z, k)
                       if self.can_be_clique(c)]
        zero_maximal = [c for c in all_cliques if len(c) >= 2
                        and not any(all(self.edge(v, a) == self.true for a in c)
                                    for v in self.z if v not in c)]
        forbidden = tuple(set(c) for c in zero_maximal)
        exterior = FULL[4 + len(self.z):]
        supports = {2: [], 3: []}
        for size in supports:
            supports[size] = sorted({t for support in self.support for t in combinations(support, size)})
        for size in (6, 5, 4):
            if size == 4 and not self.fixed_four:
                continue
            need = 7 - size
            selections = [(v,) for v in exterior] if need == 1 else supports[need]
            for subset in combinations(self.z, size):
                selected = set(subset)
                if any(c <= selected for c in forbidden):
                    continue
                zero_parts = [c for c in all_cliques if len(c) < 4 and all(v in selected for v in c)]
                for slots in selections:
                    options = [tuple(sorted(c + part)) for j in range(1, need + 1)
                               for part in combinations(slots, j) for c in zero_parts
                               if len(c) + j <= 4 and self.can_be_clique(c + part)]
                    self.clause([self.global_blocker(FULL, c) for c in options])


RESTRICTIONS = "common adjacency, fixed zero edges, shared support density, saturated zero pairs, mixed maximal cliques for free 4/5/6 sets"


def solve_one(task):
    record, seconds, fixed_four = task
    start = monotonic()
    graph = record["graph6"]
    info = {"graph6": graph, "restrictions": RESTRICTIONS,
            "fixed_four": fixed_four, "proof_replayed": False}
    if record["status"] != "open":
        replay(record)
        return {**info, "status": "arithmetic-excluded", "proof_replayed": True,
                "elapsed": monotonic() - start, "dependencies": ["attachment-mask ledger"]}
    encoding = FixedSupportEncoding(ZERO_PROFILE, graph, fixed_four)
    with Solver(name="g4", bootstrap_with=encoding.clauses) as solver:
        timer = Timer(seconds, solver.interrupt)
        timer.start()
        search_time = monotonic()
        try:
            result = solver.solve_limited(expect_interrupt=True)
        finally:
            timer.cancel()
            timer.join()
        status = "unsat-unverified" if result is False else (
            "initial-relaxation-sat" if result is True else "timeout")
        model = encoding.graph(solver.get_model()) if result is True else None
    return {**info, "status": status, "elapsed": monotonic() - start,
            "solve_elapsed": monotonic() - search_time, "variables": encoding.pool.top,
            "clauses": len(encoding.clauses), "dependencies": ["RUP replay"] if result is False else
            ["joint extension and separation"] if result is True else ["solver cap"],
            "model": model}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, nargs="?")
    parser.add_argument("--seconds", type=float, default=6)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--without-four", action="store_true")
    parser.add_argument("--dimacs", help="graph6 record to regenerate directly")
    parser.add_argument("--proof-solver", default="g4")
    parser.add_argument("--proof", type=Path, help="generate a proof for a DIMACS instance")
    args = parser.parse_args()
    if args.dimacs:
        encoding = FixedSupportEncoding(ZERO_PROFILE, args.dimacs, not args.without_four)
        write_dimacs(encoding, sys.stdout)
        if args.proof:
            with Solver(name=args.proof_solver, bootstrap_with=encoding.clauses, with_proof=True) as solver:
                if solver.solve():
                    raise ValueError("expected UNSAT")
                proof = solver.get_proof()
                assert proof and proof[-1] == "0"
                args.proof.write_text("\n".join(proof) + "\n")
        return
    if args.input is None:
        parser.error("supply an attachment ledger or --dimacs")
    records = [json.loads(l) for l in args.input.read_text().splitlines()]
    assert len(records) == len({r["graph6"] for r in records})
    for record in records:
        rows = graph6_rows(record["graph6"])
        assert len(rows) == 13 and sum(d.bit_count() for d in rows) == 28
    tasks = [(r, args.seconds, not args.without_four) for r in records]
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        for result in pool.map(solve_one, tasks):
            print(json.dumps(result), flush=True)


if __name__ == "__main__":
    main()
