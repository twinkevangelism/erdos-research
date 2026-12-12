"""Incremental free-set separation on two bounded switch families."""

import argparse
import ctypes
from ctypes.util import find_library
from itertools import combinations
import json
from pathlib import Path
import re
import subprocess

from audit_r36_catalogue import read_graph6, require, rows_of
from omega4_probe import direct_is_free, mask_of, maximal_cliques, vertices


class Session:
    def __init__(self):
        library = find_library("z3")
        if library is None:
            raise RuntimeError("install the Z3 shared library")
        self.z3 = ctypes.CDLL(library)
        self.z3.Z3_mk_config.restype = ctypes.c_void_p
        self.z3.Z3_mk_context.restype = ctypes.c_void_p
        self.z3.Z3_mk_context.argtypes = [ctypes.c_void_p]
        self.z3.Z3_del_config.argtypes = [ctypes.c_void_p]
        self.z3.Z3_del_context.argtypes = [ctypes.c_void_p]
        self.z3.Z3_eval_smtlib2_string.argtypes = [ctypes.c_void_p, ctypes.c_char_p]
        self.z3.Z3_eval_smtlib2_string.restype = ctypes.c_char_p
        self.z3.Z3_get_full_version.restype = ctypes.c_char_p
        config = self.z3.Z3_mk_config()
        self.context = self.z3.Z3_mk_context(config)
        self.z3.Z3_del_config(config)

    def evaluate(self, program):
        output = self.z3.Z3_eval_smtlib2_string(self.context, program.encode())
        return output.decode().strip()

    def close(self):
        self.z3.Z3_del_context(self.context)


def edge(a, b):
    return min(a, b), max(a, b)


def choose_switches(edges, target):
    options = []
    active = sorted(e for e in edges if e[1] >= 4)
    for first, second in combinations(active, 2):
        a, b = first
        c, d = second
        if len({a, b, c, d}) != 4:
            continue
        for x, y in (c, d), (d, c):
            added = tuple(sorted((edge(a, x), edge(b, y))))
            if any(e in edges for e in added):
                continue
            weight = sum(set(e) <= target for e in added)
            options.append((-weight, (first, second), added))
    taken = set()
    switches = []
    for _, removed, added in sorted(options):
        changes = set(removed + added)
        if not changes & taken:
            switches.append((removed, added))
            taken |= changes
            if len(switches) == 8:
                break
    return switches


def realize(base, switches, model):
    edges = base.copy()
    for i, (removed, added) in enumerate(switches):
        if model & (1 << i):
            edges.difference_update(map(tuple, removed))
            edges.update(map(tuple, added))
    return edges


def negate(term):
    if term == "true":
        return "false"
    if term == "false":
        return "true"
    return f"(not {term})"


def connective(op, terms, identity, absorbing):
    terms = set(terms)
    if absorbing in terms:
        return absorbing
    terms.discard(identity)
    if len(terms) <= 1:
        return next(iter(terms), identity)
    return f"({op} {' '.join(sorted(terms))})"


def AND(terms):
    return connective("and", terms, "true", "false")


def OR(terms):
    return connective("or", terms, "false", "true")


def separation_formula(edge_terms, order, kind, subset):
    def term(a, b):
        return edge_terms[edge(a, b)]

    def is_clique(clique):
        return AND(term(a, b) for a, b in combinations(clique, 2))

    if kind == "K5":
        return negate(is_clique(subset))
    maximal = []
    for size in range(2, 5):
        for clique in combinations(subset, size):
            inside = is_clique(clique)
            if inside == "false":
                continue
            maximal.append(AND([inside, *(negate(AND(term(v, w) for w in clique))
                for v in range(order) if v not in clique)]))
    return OR(maximal)


def check_selection(selection, size, order):
    require(len(selection) == len(set(selection)) == size, f"expected {size} distinct vertices")
    require(all(type(v) is int and 0 <= v < order for v in selection),
            "selection contains an invalid vertex")


def find_free_set(solver, order, edges):
    text = "".join(f"{a} {b}\n" for a, b in sorted(edges))
    result = subprocess.run([solver, "query", str(order), "10"], input=text,
                            capture_output=True, text=True, check=True, timeout=5)
    words = result.stdout.split()
    if words == ["NO", "FREE", "SET"]:
        return None
    require(words and words[0] == "FREE", "unexpected fixed-graph solver output")
    selection = tuple(map(int, words[1:]))
    check_selection(selection, 10, order)
    require(direct_is_free(rows_of(order, edges), mask_of(selection)),
            "solver selection contains a maximal clique")
    return selection


def read_base(record):
    order, base = read_graph6(record)
    require(order == 41 and all(e in base for e in combinations(range(4), 2)),
            "expected an order-41 graph with a marked K4")
    return order, base


def replay(family):
    order, base = read_base(family["base"])
    switches = family["switches"]
    require(len(switches) <= 8, "too many switches")
    seen = set()
    for raw_removed, raw_added in switches:
        removed, added = set(map(tuple, raw_removed)), set(map(tuple, raw_added))
        require(len(raw_removed) == len(removed) == len(raw_added) == len(added) == 2,
                "switch must remove and add two distinct edges")
        require(removed <= base and not (added & base), "switch disagrees with base")
        require(sorted(v for e in removed for v in e) == sorted(v for e in added for v in e),
                "switch changes degrees")
        changes = removed | added
        require(all(type(a) is int and type(b) is int and 0 <= a < b < order and b >= 4
                    for a, b in changes), "invalid or marked edge in switch")
        require(not (seen & changes), "switches share an edge")
        seen |= changes
    uncovered = set(range(1 << len(switches)))
    rows = {m: rows_of(order, realize(base, switches, m)) for m in uncovered}
    for cut in family["cuts"]:
        kind, subset, witness = cut["kind"], cut["set"], cut["model"]
        require(kind in ("K5", "free10"), "unknown cut kind")
        check_selection(subset, 5 if kind == "K5" else 10, order)
        if kind == "K5":
            rejects = {m for m in uncovered if all(rows[m][a] & (1 << b)
                        for a, b in combinations(subset, 2))}
        else:
            mask = mask_of(subset)
            rejects = {m for m in uncovered if direct_is_free(rows[m], mask)}
        require(type(witness) is int and witness in rejects,
                f"cut does not reject a previously uncovered model {witness}")
        uncovered -= rejects
        cut["replay_removed"] = len(rejects)
    family["replay_remaining"] = len(uncovered)
    if family["status"] == "unsat":
        require(not uncovered, f"unsat claim leaves {len(uncovered)} uncovered assignments")
    else:
        require(family["status"] in ("unknown", "model-cap", "fixed-graph-timeout",
                                     "candidate-needs-independent-check"), "unknown probe status")
    return family


def solve_family(record, solver):
    order, base = read_base(record)
    control = find_free_set(solver, order, base)
    require(control is not None, "missing free ten-set in control graph")
    switches = choose_switches(base, set(control))
    names = [f"x{i}" for i in range(len(switches))]
    terms = {e: ("true" if e in base else "false") for e in combinations(range(order), 2)}
    for name, (removed, added) in zip(names, switches):
        terms.update({e: negate(name) for e in removed})
        terms.update({e: name for e in added})
    session = Session()
    family = {"base": record, "switches": switches, "z3": session.z3.Z3_get_full_version().decode(),
              "cuts": [], "status": "model-cap"}
    try:
        response = session.evaluate("(set-option :timeout 5000)\n(set-option :parallel.enable false)\n" +
                                    "\n".join(f"(declare-const {name} Bool)" for name in names))
        require(not response, f"Z3 setup failed: {response}")
        for _ in range(16):
            status = session.evaluate("(check-sat)")
            if status != "sat":
                require(status in ("unsat", "unknown"), f"unexpected Z3 status: {status}")
                family["status"] = status
                break
            model = dict(re.findall(r"\((x\d+) (true|false)\)",
                                    session.evaluate(f"(get-value ({' '.join(names)}))")))
            require(model.keys() == set(names), "unexpected Z3 switch model")
            bits = sum(1 << i for i, name in enumerate(names) if model[name] == "true")
            edges = realize(base, switches, bits)
            rows = rows_of(order, edges)
            large = next((tuple(vertices(c))[:5] for c in maximal_cliques(rows)
                          if c.bit_count() >= 5), None)
            if large is not None:
                kind, cut_set = "K5", large
            else:
                try:
                    free = find_free_set(solver, order, edges)
                except subprocess.TimeoutExpired:
                    family["status"] = "fixed-graph-timeout"
                    break
                if free is None:
                    family["status"] = "candidate-needs-independent-check"
                    family["candidate_model"] = bits
                    break
                kind, cut_set = "free10", free
            family["cuts"].append({"kind": kind, "set": cut_set, "model": bits})
            formula = separation_formula(terms, order, kind, cut_set)
            response = session.evaluate(f"(assert {formula})")
            require(not response, f"Z3 rejected the cut: {response}")
    finally:
        session.close()
    return replay(family)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--solver")
    parser.add_argument("--seeds", default="problem151/omega4_probe.log")
    parser.add_argument("--replay", type=Path)
    args = parser.parse_args()
    if args.replay:
        families = json.loads(args.replay.read_text())
        require(isinstance(families, list) and families, "expected a nonempty family list")
        print(json.dumps([replay(family) for family in families], indent=2))
    elif args.solver:
        records = [line.split("=", 1)[1] for line in Path(args.seeds).read_text().splitlines()
                   if line.startswith("best_graph6=")]
        require(len(records) == 2, "expected two seed records")
        print(json.dumps([solve_family(record, args.solver) for record in records], indent=2))
    else:
        parser.error("provide --solver or --replay")


if __name__ == "__main__":
    main()
