"""Bounded joint-realizability SAT experiments for marked K4 profiles."""

import argparse
from collections import Counter
from itertools import combinations, islice, permutations
import json
from pathlib import Path
import subprocess
import sys
from threading import Timer
from time import monotonic

from pysat.card import CardEnc
from pysat.formula import IDPool
from pysat.solvers import Solver

from omega4_probe import add_edge, direct_is_free, edge_list, maximal_cliques, score, vertices
from profile_screen import ANCHORS, MASKS, parameters
from residual_count import DENSE, arithmetic, singleton_edge_cap


ORDER = 41
FULL = tuple(range(ORDER))
ZERO_PROFILE = [6, 6, 0, 6, 0, 0, 0, 6, 0, 0, 0, 0, 0, 0]
FIBRE_PATTERNS = (
    (), ((0, 1),), ((0, 1), (1, 2)), ((0, 1), (1, 2), (0, 2)),
    ((0, 1), (2, 3)), ((0, 1), (1, 2), (2, 3)),
    ((0, 1), (1, 2), (2, 3), (0, 3)),
    ((0, 1), (1, 2), (2, 3), (3, 4), (0, 4)),
)


def fibre_graphs():
    return sorted({tuple(sorted(tuple(sorted((order[a], order[b]))) for a, b in edges))
                   for edges in FIBRE_PATTERNS for order in permutations(range(6))})


def graph6_edges(record, scope):
    if len(record) != 1 + (len(scope) * (len(scope) - 1) // 2 + 5) // 6:
        raise ValueError("incorrect graph6 length")
    if ord(record[0]) - 63 != len(scope) or any(not 63 <= ord(c) <= 126 for c in record):
        raise ValueError("invalid graph6 payload")
    pairs = ((a, b) for b in scope for a in scope if a < b)
    return {pair for bit, pair in enumerate(pairs)
            if (ord(record[1 + bit // 6]) - 63) & (1 << (5 - bit % 6))}


class Encoding:
    def __init__(self, profile, zero_graph=None, fixed_four=False, min_zero_edges=None):
        self.profile = profile
        self.zero_graph = zero_graph
        self.fixed_four = fixed_four
        self.min_zero_edges = min_zero_edges
        self.pool = IDPool()
        self.true = self.pool.id()
        self.clauses = [[self.true]]
        self.z = tuple(range(4, 4 + 37 - sum(profile)))
        self.trace = [None] * 4 + [0] * len(self.z)
        self.groups = {}
        for mask, n in zip(MASKS, profile):
            self.groups[mask] = tuple(range(len(self.trace), len(self.trace) + n))
            self.trace.extend([mask] * n)
        assert len(self.trace) == ORDER
        self.edges = {}
        for a, b in combinations(FULL, 2):
            if b < 4:
                literal = self.true
            elif a < 4:
                literal = self.true if self.trace[b] & (1 << a) else -self.true
            else:
                literal = self.pool.id()
            self.edges[a, b] = literal
        self.single = tuple(self.groups[1 << i] for i in ANCHORS)
        self.support = tuple(tuple(v for v in FULL[4:] if self.trace[v] & (1 << i)) for i in ANCHORS)
        self.residuals = tuple(self.z + a for a in self.single)
        self.full_pure = all(mask.bit_count() == 1 or not n for mask, n in zip(MASKS, profile))
        self.maximal = {}
        self.build()
        if zero_graph is not None:
            self.fix_zero_graph(zero_graph)

    def edge(self, a, b):
        return self.edges[min(a, b), max(a, b)] if a != b else -self.true

    def edge_vars(self, scope):
        return [self.edge(a, b) for a, b in combinations(scope, 2)]

    def neighbors(self, vertex, scope):
        return [self.edge(vertex, x) for x in scope if x != vertex]

    def clause(self, literals):
        if self.true not in literals:
            self.clauses.append([x for x in literals if x != -self.true])

    def conjunction(self, terms):
        if -self.true in terms:
            return -self.true
        terms = [term for term in terms if term != self.true]
        if len(terms) <= 1:
            return terms[0] if terms else self.true
        answer = self.pool.id()
        for term in terms:
            self.clause([-answer, term])
        self.clause([answer, *(-term for term in terms)])
        return answer

    def atmost(self, literals, bound, guard=None):
        bound -= literals.count(self.true)
        variables = [x for x in literals if abs(x) != self.true]
        prefix = [] if guard is None else [-guard]
        if bound < 0:
            self.clause(prefix)
        elif bound < len(variables):
            block = CardEnc.atmost(lits=variables, bound=bound, vpool=self.pool).clauses
            if prefix:
                for clause in block:
                    self.clause(prefix + clause)
            else:
                self.clauses.extend(block)

    def atleast(self, literals, bound, guard=None):
        self.atmost([-x for x in literals], len(literals) - bound, guard)

    def between(self, literals, lower, upper):
        self.atleast(literals, lower)
        self.atmost(literals, upper)

    def can_be_clique(self, clique):
        return all(self.edge(a, b) != -self.true for a, b in combinations(clique, 2))

    def global_blocker(self, scope, clique):
        """Return an indicator implying maximality in the given induced graph."""
        key = (scope, clique)
        if key not in self.maximal:
            answer = self.pool.id()
            for edge in self.edge_vars(clique):
                self.clause([-answer, edge])
            for x in scope:
                if x not in clique:
                    self.clause([-answer, *(-self.edge(x, y) for y in clique)])
            self.maximal[key] = answer
        return self.maximal[key]

    def require_clique(self, scope, subset):
        self.clause([self.global_blocker(scope, clique)
                     for k in range(2, min(4, len(subset)) + 1)
                     for clique in combinations(subset, k) if self.can_be_clique(clique)])

    def forbid_five(self, subset):
        self.clause([-x for x in self.edge_vars(subset)])

    def lex_degrees(self, fibre, scope):
        for a, b in zip(fibre, fibre[1:]):
            left, right = self.neighbors(a, scope), self.neighbors(b, scope)
            self.atmost(left + [-x for x in right], len(right))

    def build(self):
        a, b, z, _, _ = parameters(self.profile)
        for v in FULL[4:]:
            self.between(self.neighbors(v, FULL), 5, 9)
            self.atmost(self.neighbors(v, self.z), 6)
        degrees = self.edge_vars(self.z)
        _, permitted = arithmetic(self.profile)
        if self.min_zero_edges is not None:
            permitted = [e for e in permitted if e >= self.min_zero_edges]
        if not permitted:
            self.clause([])
            return
        self.between(degrees, min(permitted), max(permitted))
        for e in range(min(permitted) + 1, max(permitted)):
            if e not in permitted:
                branch = self.pool.id()
                self.atmost(degrees, e - 1, branch)
                self.atleast(degrees, e + 1, -branch)
        for i, residual in enumerate(self.residuals):
            residual_min = max(0, len(residual) - 18)
            for v in residual:
                self.between(self.neighbors(v, residual), residual_min, 6)
            if len(residual) in DENSE:
                self.atleast(self.edge_vars(residual), DENSE[len(residual)])
            self.atmost(self.edge_vars(self.single[i]), singleton_edge_cap(self.profile, i, a[i], b[i]))
            if b[i] == 6:
                self.saturated_anchor(self.support[i], self.z)
        self.lex_degrees(self.z, self.z)
        for fibre in self.groups.values():
            self.lex_degrees(fibre, self.z)
        if self.full_pure:
            self.pure_fibres(b)

    def saturated_anchor(self, support, zero):
        for v in zero:
            self.clause(self.neighbors(v, support))
        for a in support:
            unique = []
            for v in zero:
                sole = self.conjunction([self.edge(v, a),
                                         *(-self.edge(v, w) for w in support if w != a)])
                unique.append(sole)
                endpoints = tuple(sorted((v, a)))
                self.clause([-sole, self.global_blocker(FULL, endpoints)])
            self.atmost(unique, 1)

    def pure_fibres(self, b):
        labelled = fibre_graphs()
        for i, fibre in enumerate(self.single):
            if b[i] != 6:
                continue
            patterns = []
            pair_order = list(combinations(range(6), 2))
            for shape in labelled:
                choice = self.pool.id()
                patterns.append(choice)
                for a, b1 in pair_order:
                    edge = self.edge(fibre[a], fibre[b1])
                    self.clause([-choice, edge if (a, b1) in shape else -edge])
            self.clause(patterns)
            for j, other in enumerate(self.single):
                if j == i:
                    continue
                unconnected = []
                for v in other:
                    no_cross = self.conjunction([-self.edge(v, a) for a in fibre])
                    unconnected.append(no_cross)
                    # With no cross edge, the sole attachment to N(i) is q_j.
                    self.clause([-no_cross, self.global_blocker(FULL, (j, v))])
                self.atmost(unconnected, 1)
        for v in self.z:
            blockers = []
            for i, fibre in enumerate(self.single):
                options = []
                for k in range(1, min(3, len(fibre)) + 1):
                    for subset in combinations(fibre, k):
                        maximal = self.global_blocker(FULL, (i, *subset))
                        options.append(self.conjunction([maximal, *self.neighbors(v, subset)]))
                blockers.append(-self.conjunction([-option for option in options]))
            low_degree = self.pool.id()
            incident = self.neighbors(v, FULL)
            self.atmost(incident, 6, low_degree)
            self.atmost(incident + [-blocker for blocker in blockers], 9, -low_degree)

    def fix_zero_graph(self, record):
        edges = graph6_edges(record, self.z)
        degree = Counter(v for pair in edges for v in pair)
        old_order = sorted(self.z, key=lambda v: degree[v])
        relabel = dict(zip(old_order, self.z))
        edges = {tuple(sorted((relabel[a], relabel[b]))) for a, b in edges}
        for pair in combinations(self.z, 2):
            literal = self.edge(*pair)
            self.clause([literal if pair in edges else -literal])
        for selected in combinations(self.z, 6):
            if all(pair not in edges for pair in combinations(selected, 2)):
                for v in FULL[4 + len(self.z):]:
                    self.require_lone(v, selected)
        for selected in combinations(self.z, 5):
            if any(pair in edges for pair in combinations(selected, 2)):
                continue
            for fibre in self.single:
                for a, b in combinations(fibre, 2):
                    maximal_options = [tuple(sorted(vertices))
                                       for v in selected for vertices in ((a, v), (b, v), (a, b, v))]
                    self.clause([self.global_blocker(FULL, clique) for clique in maximal_options])
        if self.fixed_four:
            for selected in combinations(self.z, 4):
                if any(pair in edges for pair in combinations(selected, 2)):
                    continue
                for fibre in self.single:
                    for triple in combinations(fibre, 3):
                        options = [tuple(sorted((v, *part))) for v in selected
                                   for size in range(1, 4) for part in combinations(triple, size)]
                        self.clause([self.global_blocker(FULL, clique) for clique in options])

    def require_lone(self, v, independent_six):
        blockers = [self.global_blocker(FULL, tuple(sorted((v, s)))) for s in independent_six]
        self.clause(self.edge_vars(independent_six) + blockers)

    def cut(self, kind, index, subset):
        assert tuple(sorted(set(subset))) == subset and set(subset) <= set(FULL)
        if kind == "five":
            assert len(subset) == 5
            self.forbid_five(subset)
        elif kind == "residual":
            assert 0 <= index < 4 and len(subset) == 7 and set(subset) <= set(self.residuals[index])
            self.require_clique(self.residuals[index], subset)
        elif kind == "global":
            assert len(subset) == 10
            self.require_clique(FULL, subset)
        elif kind == "lone":
            assert index in FULL[4 + len(self.z):] and len(subset) == 6 and set(subset) <= set(self.z)
            self.require_lone(index, subset)
        else:
            raise ValueError(f"unknown cut: {kind}")

    def graph(self, model):
        positives = {literal for literal in model if literal > 0}
        rows = [0] * ORDER
        for (a, b), literal in self.edges.items():
            if (literal > 0) == (abs(literal) in positives):
                add_edge(rows, a, b)
        return rows


def query(executable, rows, scope, target):
    index = {v: i for i, v in enumerate(scope)}
    edges = [f"{index[a]} {index[b]}\n" for a, b in edge_list(rows)
             if a in index and b in index]
    result = subprocess.run([executable, "query", str(len(scope)), str(target)],
                            input="".join(edges), capture_output=True, text=True, check=True)
    tokens = result.stdout.split()
    if tokens == ["NO", "FREE", "SET"]:
        return None
    assert tokens[0] == "FREE"
    local = list(map(int, tokens[1:]))
    assert len(local) == len(set(local)) == target and all(0 <= v < len(scope) for v in local)
    localized = [sum(1 << index[w] for w in scope if rows[v] & (1 << w)) for v in scope]
    assert direct_is_free(localized, sum(1 << x for x in local))
    return tuple(sorted(scope[x] for x in local))


def find_lone_cuts(encoding, rows):
    exterior = FULL[4 + len(encoding.z):]
    lone = {v: sum(1 << z for z in encoding.z
                   if rows[v] & (1 << z) and not (rows[v] & rows[z])) for v in exterior}
    for selected in combinations(encoding.z, 6):
        if any(rows[a] & (1 << b) for a, b in combinations(selected, 2)):
            continue
        selection = sum(1 << x for x in selected)
        for v in exterior:
            if not (selection & lone[v]):
                yield "lone", v, selected


def find_cuts(encoding, rows, executable, lone_scan):
    if lone_scan:
        yield from islice(find_lone_cuts(encoding, rows), 48)
    for clique in maximal_cliques(rows):
        if clique.bit_count() >= 5:
            yield "five", 0, tuple(list(vertices(clique))[:5])
    for i, scope in enumerate(encoding.residuals):
        witness = query(executable, rows, scope, 7)
        if witness is not None:
            yield "residual", i, witness
    local = score(rows)
    if local is not None and local[1] is not None:
        selected = local[1]
        assert selected.bit_count() == 10 and direct_is_free(rows, selected)
        yield "global", 0, tuple(vertices(selected))
    else:
        witness = query(executable, rows, FULL, 10)
        if witness is not None:
            yield "global", 0, witness


def solve_bounded(encoding, executable, seconds, per_solve, limit, solver_name, lone_scan):
    start = monotonic()
    known = set()
    model = None
    records = []
    with Solver(name=solver_name, bootstrap_with=encoding.clauses) as solver:
        result = "model-limit"
        for _ in range(limit):
            remaining = seconds - (monotonic() - start)
            if remaining <= 0:
                result = "total-timeout"
                break
            timer = Timer(min(per_solve, remaining), solver.interrupt)
            timer.start()
            try:
                answer = solver.solve_limited(expect_interrupt=True)
            finally:
                timer.cancel()
                timer.join()
            solver.clear_interrupt()
            if answer is None:
                result = "solve-timeout"
                break
            if answer is False:
                result = "unsat"
                break
            model = encoding.graph(solver.get_model())
            fresh = list(dict.fromkeys(find_cuts(encoding, model, executable, lone_scan)))
            assert not (set(fresh) & known)
            if not fresh:
                result = "no-free-set-oracle"
                break
            start_clauses = len(encoding.clauses)
            for kind, index, subset in fresh:
                encoding.cut(kind, index, subset)
            solver.append_formula(encoding.clauses[start_clauses:])
            known.update(fresh)
            records.append(fresh)
    counts = Counter(kind for batch in records for kind, _, _ in batch)
    return {"profile": encoding.profile, "zero_graph": encoding.zero_graph,
            "fixed_four": encoding.fixed_four, "min_zero_edges": encoding.min_zero_edges,
            "status": result, "elapsed": monotonic() - start,
            "variables": encoding.pool.top, "clauses": len(encoding.clauses), "cuts": records,
            "cut_totals": dict(counts), "last_model_edges": edge_list(model) if model else None}


def reconstruct(record):
    encoding = Encoding(record["profile"], record.get("zero_graph"), record.get("fixed_four", False),
                        record.get("min_zero_edges"))
    for batch in record["cuts"]:
        for kind, index, subset in batch:
            encoding.cut(kind, index, tuple(subset))
    assert (encoding.pool.top, len(encoding.clauses)) == (record["variables"], record["clauses"])
    return encoding


def write_dimacs(encoding, output):
    print(f"p cnf {encoding.pool.top} {len(encoding.clauses)}", file=output)
    for clause in encoding.clauses:
        print(*clause, 0, file=output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", type=json.loads, default=ZERO_PROFILE)
    parser.add_argument("--seconds", type=float, default=120)
    parser.add_argument("--per-solve", type=float, default=5)
    parser.add_argument("--models", type=int, default=150)
    parser.add_argument("--oracle", default=".scratch/erdos151-search")
    parser.add_argument("--solver", default="g4")
    parser.add_argument("--zero-graph6", help="fix the zero-fibre graph, up to relabelling")
    parser.add_argument("--min-zero-edges", type=int, help="restrict the zero-edge range")
    parser.add_argument("--lone-scan", action="store_true")
    parser.add_argument("--fixed-four", action="store_true",
                        help="require blockers for fixed independent four-sets")
    parser.add_argument("--proof-output", type=Path,
                        help="generate an ASCII DRAT proof from a replayed UNSAT checkpoint")
    parser.add_argument("--replay", type=Path, help="rebuild a saved CNF in DIMACS format")
    args = parser.parse_args()
    if args.fixed_four and args.zero_graph6 is None:
        parser.error("--fixed-four requires --zero-graph6")
    if args.proof_output is not None and args.replay is None:
        parser.error("--proof-output requires --replay")
    if args.replay is not None:
        record = json.loads(args.replay.read_text())
        encoding = reconstruct(record)
        write_dimacs(encoding, sys.stdout)
        if args.proof_output is not None:
            if record["status"] != "unsat":
                parser.error("proof generation requires an UNSAT checkpoint")
            with Solver(name="g4", bootstrap_with=encoding.clauses, with_proof=True) as solver:
                if solver.solve():
                    raise RuntimeError("the replayed problem is satisfiable")
                proof = solver.get_proof()
                assert proof and proof[-1] == "0"
                args.proof_output.write_text("\n".join(proof) + "\n")
    else:
        encoding = Encoding(args.profile, args.zero_graph6, args.fixed_four, args.min_zero_edges)
        print(json.dumps(solve_bounded(encoding, args.oracle, args.seconds, args.per_solve,
                                       args.models, args.solver, args.lone_scan)))


if __name__ == "__main__":
    main()
