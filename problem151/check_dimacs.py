"""Replay the calibration CNFs with an installed Z3 shared library."""

import csv
import ctypes as c
from ctypes.util import find_library
from functools import partial
from itertools import combinations
from math import comb
import subprocess
import sys

if __package__:
    from .audit_r36_catalogue import rows_of
    from .omega4_probe import direct_is_free, mask_of
else:
    from audit_r36_catalogue import rows_of
    from omega4_probe import direct_is_free, mask_of


def read_calibration(file):
    """Require every labeled graph of orders 1 through 5 exactly once."""
    expected = {(n, mask) for n in range(1, 6) for mask in range(1 << comb(n, 2))}
    rows = csv.reader(file, strict=True)
    if next(rows, None) != ["n", "edge_mask", "beta"]:
        raise ValueError("expected CSV header n,edge_mask,beta")
    graphs = {}
    for row in rows:
        if len(row) != 3 or not all(s.isascii() and s.isdigit() for s in row):
            raise ValueError(f"line {rows.line_num}: expected three unsigned decimal integers")
        n, edge_mask, beta = map(int, row)
        key = (n, edge_mask)
        if key not in expected:
            raise ValueError(f"line {rows.line_num}: graph {key} out of range")
        if key in graphs:
            raise ValueError(f"line {rows.line_num}: duplicate graph {key}")
        if not 1 <= beta <= n:
            raise ValueError(f"line {rows.line_num}: beta {beta} out of range for graph {key}")
        graphs[key] = beta
    missing = expected - graphs.keys()
    if missing:
        raise ValueError(f"missing graph {min(missing)} ({len(missing)} missing in total)")
    return graphs


def check_free_numbers(graphs):
    """Cross-check the shared C++ clique enumeration from the definition."""
    for (n, edge_mask), beta in graphs.items():
        edges = (pair for bit, pair in enumerate(combinations(range(n), 2))
                 if edge_mask & (1 << bit))
        rows = rows_of(n, edges)
        expected = max(mask.bit_count() for mask in range(1 << n)
                       if direct_is_free(rows, mask))
        if beta != expected:
            raise ValueError(f"free-number mismatch: n={n} edge_mask={edge_mask} "
                             f"beta={beta} expected={expected}")


def load_z3():
    library = find_library("z3")
    if library is None:
        sys.exit("install the Z3 shared library to replay the DIMACS calibration")
    z3 = c.CDLL(library)
    z3.Z3_get_full_version.restype = c.c_char_p
    z3.Z3_mk_config.restype = c.c_void_p
    z3.Z3_mk_context.argtypes = [c.c_void_p]
    z3.Z3_mk_context.restype = c.c_void_p
    z3.Z3_del_config.argtypes = [c.c_void_p]
    z3.Z3_del_context.argtypes = [c.c_void_p]
    z3.Z3_eval_smtlib2_string.argtypes = [c.c_void_p, c.c_char_p]
    z3.Z3_eval_smtlib2_string.restype = c.c_char_p
    return z3


def solve(binary, z3, context, n, k, edges):
    execution = subprocess.run([binary, "dimacs", str(n), str(k)], input=edges,
                               capture_output=True, text=True, check=True)
    header, *lines = execution.stdout.splitlines()
    p, cnf, variables, clause_count = header.split()
    variables, clause_count = int(variables), int(clause_count)
    if (p, cnf) != ("p", "cnf") or variables < 1 or len(lines) != clause_count:
        raise ValueError(f"invalid DIMACS header or clause count: {header}")
    smt = ["(reset)", "(set-option :parallel.enable false)"]
    smt.extend(f"(declare-const x{i} Bool)" for i in range(1, variables + 1))
    for line in lines:
        *literals, end = map(int, line.split())
        if end != 0 or not literals or any(not 0 < abs(x) <= variables for x in literals):
            raise ValueError(f"invalid DIMACS clause: {line}")
        terms = [f"x{x}" if x > 0 else f"(not x{-x})" for x in literals]
        smt.append(f"(assert (or {' '.join(terms)}))")
    smt.append("(check-sat-using (then simplify sat))")
    result = z3.Z3_eval_smtlib2_string(context, "\n".join(smt).encode()).strip()
    if result not in (b"sat", b"unsat"):
        raise ValueError(f"unexpected Z3 result: {result!r}")
    return result == b"sat"


def replay(graphs, decide):
    checks = 0
    for (n, edge_mask), beta in graphs.items():
        edges = "\n".join(f"{u} {v}" for bit, (u, v) in enumerate(combinations(range(n), 2))
                          if edge_mask & (1 << bit))
        for k in range(1, n + 1):
            if decide(n, k, edges) != (k <= beta):
                raise ValueError(f"DIMACS mismatch: n={n} edge_mask={edge_mask} k={k} beta={beta}")
            checks += 1
    if checks != 5405:
        raise ValueError(f"expected 5405 decisions, checked {checks}")
    return checks


def check_controls(binary, decide):
    controls = [
        (0, 0, "", True, "empty order"),
        (4, 4, "", True, "edgeless"),
        (4, 3, "0 1\n0 2\n1 2\n", True, "triangle plus isolate"),
        (4, 4, "0 1\n0 2\n1 2\n", False, "triangle plus isolate"),
        (4, 3, "0 1\n0 2\n0 3\n1 2\n1 3\n", True, "diamond"),
        (4, 4, "0 1\n0 2\n0 3\n1 2\n1 3\n", False, "diamond"),
        (64, 63, "0 63\n", True, "bit 63"),
        (64, 64, "0 63\n", False, "bit 63"),
    ]
    for n, k, edges, expected, label in controls:
        result = subprocess.run([binary, "query", str(n), str(k)], input=edges,
                                capture_output=True, text=True, check=True).stdout.split()
        if decide(n, k, edges) != expected:
            raise ValueError(f"control {label}, k={k}: DIMACS mismatch")
        if expected:
            if result[:1] != ["FREE"]:
                raise ValueError(f"control {label}, k={k}: expected a free set")
            witness = [int(v) for v in result[1:]]
            if len(witness) != k or len(set(witness)) != k or any(v < 0 or v >= n for v in witness):
                raise ValueError(f"control {label}, k={k}: invalid witness {witness}")
            rows = rows_of(n, (map(int, line.split()) for line in edges.splitlines()))
            # Isolates cannot belong to a forbidden clique of size at least two.
            # Skipping them keeps the 64-vertex control a two-vertex check.
            selected = mask_of(v for v in witness if rows[v])
            if not direct_is_free(rows, selected):
                raise ValueError(f"control {label}, k={k}: witness contains a maximal clique")
        elif result != ["NO", "FREE", "SET"]:
            raise ValueError(f"control {label}, k={k}: expected no free set")
        verdict = "free set" if expected else "no free set"
        print(f"control {label}, n={n} k={k}: {verdict}")


def main():
    binary, calibration = sys.argv[1:]
    with open(calibration, newline="", encoding="ascii") as file:
        graphs = read_calibration(file)
    check_free_numbers(graphs)
    z3 = load_z3()
    cfg = z3.Z3_mk_config()
    context = z3.Z3_mk_context(cfg)
    z3.Z3_del_config(cfg)
    try:
        decide = partial(solve, binary, z3, context)
        checks = replay(graphs, decide)
        check_controls(binary, decide)
        print(f"Z3 {z3.Z3_get_full_version().decode()}: {checks} DIMACS decisions agree "
              f"on {len(graphs)} labeled graphs")
    finally:
        z3.Z3_del_context(context)


if __name__ == "__main__":
    try:
        main()
    except (csv.Error, ValueError) as error:
        sys.exit(str(error))
