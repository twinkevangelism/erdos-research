#!/usr/bin/env python3
"""Find and certify finite simultaneous prefix densities for Erdős #1206(ii)."""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
import gzip
import json
from pathlib import Path
import sys
import time


def conflicts(n):
    pairs = defaultdict(list)
    edges = []
    for y in range(1, n + 1):
        for x in range(1, y + 1):
            bucket = pairs[x**3 + y**3]
            for a, b in bucket:
                edges.append(tuple(sorted({a, b, x, y})))
            bucket.append((x, y))
    return edges  # ordered by largest member


def cost(M, N, omitted):
    return min(Fraction(m - sum(v <= m for v in omitted), m)
               for m in range(M, N + 1))


def thresholds(M, N):
    return sorted({Fraction(k, m) for m in range(M, N + 1)
                   for k in range(m + 1)})


def budgets(M, N, d):
    return {m: m * (d.denominator - d.numerator) // d.denominator
            for m in range(M, N + 1)}


def exhaustive(M, N, edges, d):
    """Return a tuple of omissions if feasible, else a refutation tree."""
    budget = budgets(M, N, d)

    def visit(omitted, available):
        spent = {m: sum(v <= m for v in omitted) for m in budget}
        for m in budget:
            if spent[m] > budget[m]:
                return dict(prefix=m, packing=[])
        if not available:
            return omitted

        # Each disjoint unhit edge costs another omission by its endpoint.
        packing, used = [], set()
        for edge in available:
            if used.isdisjoint(edge):
                packing.append(edge)
                used.update(edge)
                m = max(M, edge[-1])
                if spent[m] + len(packing) > budget[m]:
                    return dict(prefix=m, packing=packing)

        # Omitting any member of a remaining conflict suffices to hit it.
        # Branches overlap, but every feasible completion is covered.
        degree = Counter(v for e in available for v in e)
        edge = max(available, key=lambda e: sum(degree[v] for v in e))
        children = {}
        for v in sorted(edge, key=lambda v: (-degree[v], -v)):
            child = visit(omitted + (v,), [e for e in available if v not in e])
            if isinstance(child, tuple):
                return child
            children[v] = child
        return dict(edge=edge, children=[children[v] for v in edge])

    return visit((), edges)


def small(M, N, edges, values):
    # The empty witness and the impossible index past 1 are sentinels.
    lo, hi = 0, len(values)
    omitted, proof = tuple(range(1, N + 1)), None
    while lo + 1 < hi:
        idx = (lo + hi) // 2
        test = exhaustive(M, N, edges, values[idx])
        if isinstance(test, tuple):
            lo, omitted = idx, test
        else:
            hi, proof = idx, test
    return omitted, proof


def suggest(M, N, edges):
    """Search the minimax MILP to get a candidate witness."""
    import warnings
    import numpy as np
    from scipy.optimize import Bounds, LinearConstraint, milp
    from scipy.sparse import lil_matrix
    warnings.filterwarnings("ignore", message="Unrecognized options detected")
    # Variable x_v is 1 iff omitted. Minimize t with prefix sums <= m*t.
    A = lil_matrix((len(edges) + N - M + 1, N + 1), dtype=float)
    for i, e in enumerate(edges):
        for v in e:
            A[i, v - 1] = -1
    for i, m in enumerate(range(M, N + 1), len(edges)):
        A[i, :m], A[i, -1] = 1, -m
    rhs = np.r_[np.full(len(edges), -1), np.zeros(N - M + 1)]
    obj = np.r_[np.zeros(N), 1]
    result = milp(obj, integrality=1 - obj, bounds=Bounds(0, 1),
                  constraints=LinearConstraint(A.tocsc(), -np.inf, rhs),
                  options=dict(threads=1, random_seed=0, mip_rel_gap=0, time_limit=120))
    if not result.success:
        raise RuntimeError(result.message)
    return [v for v in range(1, N + 1) if result.x[v - 1] < 0.5]


def large(M, N, edges, values, witness=None):
    """Use floating point for suggestions only, then make an integer proof."""
    import warnings
    import numpy as np
    import scipy
    from scipy.optimize import linprog
    from scipy.sparse import csc_matrix

    settings = dict(threads=1, random_seed=0)
    # SciPy forwards these options directly to HiGHS.
    warnings.filterwarnings("ignore", message="Unrecognized options detected")
    print(f"numpy={np.__version__} scipy={scipy.__version__} threads=1 seed=0")

    def matrix(prefixes):
        A = np.zeros((len(edges) + len(prefixes), N + 1), dtype=np.int64)
        for i, e in enumerate(edges):
            A[i, [v - 1 for v in e]] = -1
        for i, m in enumerate(prefixes, start=len(edges)):
            A[i, :m], A[i, -1] = 1, -1
        return A

    obj = np.zeros(N + 1)
    obj[-1] = 1
    if witness is None:
        witness = suggest(M, N, edges)
    omitted = set(range(1, N + 1)) - set(witness)
    optimum = cost(M, N, omitted)
    successor = next(v for v in values if v > optimum)
    print(f"candidate={optimum} testing={successor}", flush=True)

    # At successor, equal budgets need only be imposed on the latest prefix
    # within each constant run. Minimize a common additive budget relaxation.
    budget = budgets(M, N, successor)
    prefixes = [m for m in budget if m == N or budget[m + 1] > budget[m]]
    rhs = np.array([-1] * len(edges) + [budget[m] for m in prefixes])
    A = csc_matrix(matrix(prefixes))
    columns = A[:, :-1].T
    bounds = np.array([(0., 1.)] * N + [(-np.inf, np.inf)])

    def certify(marginals, unhit):
        # Obtain small integer weights by scaling the suggested LP dual.
        # If w >= 0 and min_x w'Ax > w'rhs then no solution exists, with x
        # ranging over the box given by the fixed assignments. The min is
        # computed columnwise. All checks here use bounded integer arithmetic.
        weights = np.maximum(0, -marginals)
        weights[:len(edges)] *= unhit
        scales = np.r_[np.arange(1, 41), 100, 1000, 10000, 1000000]
        if weights.max() <= 0:
            raise RuntimeError("empty dual")
        w = np.rint(weights[:, None] / weights.max() * scales).astype(np.int64)
        coef = columns @ w
        lower = np.where(bounds[:-1, 0, None] == 1, coef,
                         np.where(bounds[:-1, 1, None] == 0, 0, np.minimum(coef, 0)))
        valid = np.flatnonzero(lower.sum(axis=0) > rhs @ w)
        if not len(valid):
            raise RuntimeError("could not convert dual to an integer proof")
        selected = w[:, valid[0]].tolist()
        return dict(weights=[[e, z] for e, z in zip(edges, selected) if z],
                    budgets=[[m, z] for m, z in zip(prefixes, selected[len(edges):]) if z])

    def visit(out, kept):
        unhit = [out.isdisjoint(e) for e in edges]
        for e, active in zip(edges, unhit):
            if active and kept.issuperset(e):
                return dict(weights=[[e, 1]], budgets=[])
        result = linprog(obj, A, rhs, bounds=bounds, options=settings)
        if not result.success:
            raise RuntimeError(result.message)
        if result.fun > 1e-8:
            return certify(result.ineqlin.marginals, unhit)

        # Favor fractional vertices in many unhit edges. Both children
        # are required, so the LP has no authority over completeness.
        degree = Counter(v for e, active in zip(edges, unhit) if active for v in e)
        choices = [(degree[i + 1] * x * (1 - x), -i)
                   for i, x in enumerate(result.x[:-1]) if 1e-6 < x < 1 - 1e-6]
        if not choices:
            raise RuntimeError("no split found, candidate may be suboptimal")
        i = -max(choices)[1]
        v = i + 1
        bounds[i] = 1
        omit = visit(out | {v}, kept)
        bounds[i] = 0
        keep = visit(out, kept | {v})
        bounds[i] = (0, 1)
        return dict(vertex=v, omit=omit, keep=keep)

    return omitted, visit(set(), set())


def encode(q):
    return [q.numerator, q.denominator] if q is not None else None


def solve(M, N, output, witness=None):
    start = time.monotonic()
    edges, values = conflicts(N), thresholds(M, N)
    if N <= 64:
        omitted, proof = small(M, N, edges, values)
    else:
        omitted, proof = large(M, N, edges, values, witness)
    optimum = cost(M, N, omitted)
    successor = next((v for v in values if v > optimum), None)
    if (successor is None) != (proof is None):
        raise ValueError("inconsistent optimum")
    if any(set(omitted).isdisjoint(e) for e in edges):
        raise ValueError("unhit conflict")
    witness = sorted(set(range(1, N + 1)) - set(omitted))
    result = dict(M=M, N=N, optimum=encode(optimum), next=encode(successor),
                  witness=witness, proof=proof)
    path = output / f"M{M}_N{N}.json"
    data = json.dumps(result, separators=(",", ":")) + "\n"
    if M != N and len(data) > 100_000:
        path = path.with_suffix(".json.gz")
        path.write_bytes(gzip.compress(data.encode(), mtime=0))
    else:
        path.write_text(data, encoding="utf-8")
    print(f"M={M} N={N} edges={len(edges)} optimum={optimum} next={successor}"
          f" bytes={len(data)} seconds={time.monotonic()-start:.6f}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--controls", action="store_true",
                        help="certify every 1 <= M <= N <= 16")
    parser.add_argument("--output", type=Path, default=Path("certificates"))
    parser.add_argument("--start", type=int, default=12, help="first prefix M")
    parser.add_argument("N", nargs="*", type=int, help="last prefix (repeatable)")
    args = parser.parse_args()
    if args.controls:
        cases = [(m, n) for n in range(1, 17) for m in range(1, n + 1)]
    else:
        cases = [(args.start, n) for n in args.N]
    if not cases or not all(1 <= m <= n for m, n in cases):
        parser.error("specify --controls or valid N values")
    args.output.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    print(sys.version)
    for m, n in cases:
        solve(m, n, args.output)
    print(f"completed={len(cases)} seconds={time.monotonic()-start:.6f}")


if __name__ == "__main__":
    main()
