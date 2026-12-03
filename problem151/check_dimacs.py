"""Replay the calibration CNFs with an installed Z3 shared library."""

import csv
import ctypes as c
from ctypes.util import find_library
from itertools import combinations
import subprocess
import sys

binary, calibration = sys.argv[1:]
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


def solve(context, n, k, edges):
    execution = subprocess.run([binary, "dimacs", str(n), str(k)], input=edges,
                               capture_output=True, text=True, check=True)
    header, *lines = execution.stdout.splitlines()
    p, cnf, variables, clause_count = header.split()
    variables, clause_count = int(variables), int(clause_count)
    assert (p, cnf) == ("p", "cnf") and len(lines) == clause_count
    smt = ["(reset)", "(set-option :parallel.enable false)"]
    smt.extend(f"(declare-const x{i} Bool)" for i in range(1, variables + 1))
    for line in lines:
        *literals, end = map(int, line.split())
        assert end == 0 and literals and all(0 < abs(x) <= variables for x in literals)
        terms = [f"x{x}" if x > 0 else f"(not x{-x})" for x in literals]
        smt.append(f"(assert (or {' '.join(terms)}))")
    smt.append("(check-sat-using (then simplify sat))")
    result = z3.Z3_eval_smtlib2_string(context, "\n".join(smt).encode()).strip()
    assert result in (b"sat", b"unsat"), result
    return result == b"sat"


cfg = z3.Z3_mk_config()
context = z3.Z3_mk_context(cfg)
z3.Z3_del_config(cfg)
try:
    checks = 0
    with open(calibration, newline="") as file:
        for row in csv.DictReader(file):
            n, edge_mask, beta = (int(row[key]) for key in ("n", "edge_mask", "beta"))
            edges = "\n".join(f"{u} {v}" for bit, (u, v) in enumerate(combinations(range(n), 2))
                              if edge_mask & (1 << bit))
            for k in range(1, n + 1):
                assert solve(context, n, k, edges) == (k <= beta), (n, edge_mask, k)
                checks += 1
    print(f"Z3 {z3.Z3_get_full_version().decode()}: {checks} DIMACS decisions agree")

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
        assert solve(context, n, k, edges) == expected, (label, k)
        if expected:
            assert result[0] == "FREE"
            witness = [int(v) for v in result[1:]]
            assert len(witness) == len(set(witness)) == k and all(0 <= v < n for v in witness)
        else:
            assert result == ["NO", "FREE", "SET"]
        verdict = "free set" if expected else "no free set"
        print(f"control {label}, n={n} k={k}: {verdict}")
finally:
    z3.Z3_del_context(context)
