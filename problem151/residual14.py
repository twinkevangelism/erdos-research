"""Fixed-zero relaxation retaining only one or four singleton residuals."""

import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
from time import monotonic
from threading import Timer
from concurrent.futures import ProcessPoolExecutor
import sys

from pysat.solvers import Solver

from attachment_masks import graph6_rows
from realize_k4 import Encoding, FULL, ZERO_PROFILE, fibre_graphs, graph6_edges, write_dimacs


class ResidualEncoding(Encoding):
    def __init__(self, graph, fibres, min_free=4, density=False, retain=False):
        self.fibres = fibres
        self.min_free = min_free
        self.density = density
        self.retain = retain
        super().__init__(ZERO_PROFILE, graph)

    def build(self):
        fixed = graph6_edges(self.zero_graph, self.z)
        degrees = Counter(v for e in fixed for v in e)
        relabel = dict(zip(sorted(self.z, key=lambda v: degrees[v]), self.z))
        self.fixed = {tuple(sorted((relabel[a], relabel[b]))) for a, b in fixed}
        for a, b in combinations(self.z, 2):
            self.edges[a, b] = self.true if (a, b) in self.fixed else -self.true
        self.zero_rows = {v: {w for w in self.z if self.edge(v, w) == self.true}
                          for v in self.z}
        self.maximum = 117 - 2 * len(self.fixed)
        self.fibre_incidence = []
        self.cliques = [part for k in range(1, 5) for part in combinations(self.z, k)
                        if self.can_be_clique(part)]
        maximal = [set(part) for part in self.cliques if len(part) >= 2
                   and not any(set(part) <= self.zero_rows[v] for v in self.z)]
        self.zero_cover = []
        if self.retain:
            for selected in combinations(self.z, 7):
                subset = set(selected)
                self.zero_cover.append(tuple(tuple(sorted(c)) for c in maximal if c <= subset))
            # Each C has the same meaning in every clause. Keep only inclusion-minimal
            # lists of maximal zero cliques to avoid redundant clauses.
            by_size = sorted(set(self.zero_cover), key=lambda c: (len(c), c))
            minimal = []
            for row in by_size:
                current = frozenset(row)
                if not any(old <= current for old in minimal):
                    minimal.append(current)
            self.zero_cover = [tuple(sorted(row)) for row in minimal]
        self.free_sets = {k: [s for s in combinations(self.z, k)
                             if all(not c <= set(s) for c in maximal)]
                          for k in range(self.min_free, 7)}
        if max(map(len, self.zero_rows.values())) > 5:
            self.clause([])
            return
        for fibre in self.single[:self.fibres]:
            self.build_fibre(fibre)
            self.fibre_incidence.append([self.edge(v, a) for v in self.z for a in fibre])
        self.atmost(self.fibre_incidence[0], self.maximum // 4)
        if self.retain:
            scope = self.z + tuple(v for fibre in self.single[:self.fibres] for v in fibre)
            for choices in self.zero_cover:
                self.clause([self.global_blocker(scope, c) for c in choices])
        if self.fibres == 4:
            for v in self.z:
                self.atmost(self.neighbors(v, FULL[4 + len(self.z):]),
                            9 - len(self.zero_rows[v]))
            for left, right in zip(self.fibre_incidence, self.fibre_incidence[1:]):
                self.atmost(left + [-edge for edge in right], len(right))

    def tight_density(self, scope):
        edges = self.edge_vars(scope)
        # At order 19, beta <= 6 and a K4 force at least 38 edges.
        fours = [self.conjunction(self.edge_vars(c)) for c in combinations(scope, 4)
                 if self.can_be_clique(c)]
        has_four = -self.conjunction([-c for c in fours])
        self.atleast(edges, 38, has_four)
        triangular = []
        for a, b in combinations(scope, 2):
            if self.edge(a, b) == -self.true:
                continue
            possible = [self.conjunction([self.edge(a, c), self.edge(b, c)])
                        for c in scope if c not in (a, b)]
            has_neighbor = -self.conjunction([-t for t in possible])
            triangular.append(self.conjunction([self.edge(a, b), has_neighbor]))
        for upper in (37, 38, 39):
            bigger = self.pool.id()
            self.atleast(edges, upper + 1, bigger)
            guard = self.conjunction([-has_four, -bigger])
            self.atmost(triangular, 2 * (upper - 37), guard)

    def build_fibre(self, fibre):
        scope = self.z + fibre
        for v in scope:
            self.between(self.neighbors(v, scope), 1, 6)
        self.atleast(self.edge_vars(scope), 37)
        if self.density:
            self.tight_density(scope)
        self.atleast([self.edge(v, a) for v in self.z for a in fibre], 20)
        self.lex_degrees(fibre, self.z)
        patterns = []
        for shape in fibre_graphs():
            use = self.pool.id()
            patterns.append(use)
            for a, b in combinations(range(6), 2):
                edge = self.edge(fibre[a], fibre[b])
                self.clause([-use, edge if (a, b) in shape else -edge])
        self.clause(patterns)
        for v in self.z:
            self.clause(self.neighbors(v, fibre))
        sole = {}
        for a in fibre:
            for v in self.z:
                use = self.conjunction([self.edge(v, a),
                                        *(-self.edge(v, b) for b in fibre if b != a)])
                sole[a, v] = use
                self.clause([-use, self.global_blocker(scope, (v, a))])
                if len(self.zero_rows[v]) == 5:
                    for b in fibre:
                        if a != b:
                            self.clause([-use, -self.edge(a, b)])
            self.atmost([sole[a, v] for v in self.z], 1)
        for a, b in combinations(fibre, 2):
            visits = [self.conjunction([self.edge(z, a), self.edge(z, b),
                                        *(-self.edge(z, w) for w in fibre if w not in (a, b))])
                      for z in self.z]
            self.atmost(visits, 2)
            for v in self.z:
                self.atmost(visits, 1, sole[a, v])
                self.atmost(visits, 1, sole[b, v])
            active = -self.conjunction([-visit for visit in visits])
            for v in self.z:
                for w in self.z:
                    if v != w and (w not in self.zero_rows[v] or self.zero_rows[v] & self.zero_rows[w]):
                        self.clause([-active, -sole[a, v], -sole[b, w]])
        for k, selections in self.free_sets.items():
            for selected in selections:
                zero_parts = [part for part in self.cliques if len(part) < 4
                              and all(v in selected for v in part)]
                for chosen in combinations(fibre, 7 - k):
                    candidates = [self.global_blocker(scope, part + slots)
                                  for size in range(1, min(3, len(chosen)) + 1)
                                  for slots in combinations(chosen, size) for part in zero_parts
                                  if size + len(part) <= 4]
                    self.clause(candidates)

    def fix_zero_graph(self, record):
        pass


def solve(task):
    graph, fibres, seconds, min_free, density, retain = task
    start = monotonic()
    e = ResidualEncoding(graph, fibres, min_free, density, retain)
    with Solver(name="g4", bootstrap_with=e.clauses) as solver:
        timer = Timer(seconds, solver.interrupt)
        timer.start()
        initial = monotonic()
        try:
            status = solver.solve_limited(expect_interrupt=True)
        finally:
            timer.cancel()
            timer.join()
    return {"graph6": graph, "fibres": fibres, "min_free": min_free, "density": density, "retain": retain,
            "status": "unsat-unverified" if status is False else "sat-relaxation" if status else "timeout",
            "variables": e.pool.top, "clauses": len(e.clauses), "elapsed": monotonic() - start,
            "solve_elapsed": monotonic() - initial}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input", type=Path, nargs="?")
    p.add_argument("--edges", type=int, default=14)
    p.add_argument("--fibres", type=int, choices=(1, 4), default=1)
    p.add_argument("--workers", type=int, default=4)
    p.add_argument("--seconds", type=float, default=4)
    p.add_argument("--min-free", type=int, choices=(3, 4, 5, 6), default=4)
    p.add_argument("--tight-density", action="store_true")
    p.add_argument("--retain-zero-cliques", action="store_true")
    p.add_argument("--dimacs")
    p.add_argument("--proof-solver", default="g4")
    p.add_argument("--proof", type=Path)
    args = p.parse_args()
    if args.dimacs:
        e = ResidualEncoding(args.dimacs, args.fibres, args.min_free, args.tight_density,
                            args.retain_zero_cliques)
        write_dimacs(e, sys.stdout)
        if args.proof:
            with Solver(name=args.proof_solver, bootstrap_with=e.clauses, with_proof=True) as solver:
                if solver.solve():
                    raise ValueError("expected UNSAT")
                proof = solver.get_proof()
                assert proof and proof[-1] == "0"
                args.proof.write_text("\n".join(proof) + "\n")
        return
    if args.input is None:
        p.error("supply a graph6 catalogue or --dimacs")
    graphs = [g for g in args.input.read_text().splitlines()
              if sum(row.bit_count() for row in graph6_rows(g)) == 2 * args.edges]
    tasks = [(g, args.fibres, args.seconds, args.min_free, args.tight_density, args.retain_zero_cliques) for g in graphs]
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        for record in pool.map(solve, tasks):
            print(json.dumps(record), flush=True)


if __name__ == "__main__":
    main()
