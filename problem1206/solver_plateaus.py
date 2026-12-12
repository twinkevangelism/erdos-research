#!/usr/bin/env python3
"""Locate changes in D(12,N) by optimizing over the last prefix."""
import argparse
import json
from pathlib import Path
import sys
import time
import warnings

import numpy as np
import scipy
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import lil_matrix

from solver import budgets, conflicts, cost, encode, solve, suggest, thresholds

warnings.filterwarnings("ignore", message="Unrecognized options detected")
SETTINGS = dict(threads=1, random_seed=0, mip_rel_gap=0, time_limit=90)


def right_end(M, N, edges, d):
    """Greatest r <= N attaining at least d; the next plateau starts at r+1."""
    budget = budgets(M, N, d)
    endpoints = sorted({max(M, e[-1]) for e in edges})

    def feasible(n):
        active = [e for e in edges if e[-1] <= n]
        prefixes = [m for m in range(M, n + 1) if m == n or budget[m + 1] > budget[m]]
        A = lil_matrix((len(active) + len(prefixes), n), dtype=float)
        for i, e in enumerate(active):
            for v in e:
                A[i, v - 1] = -1
        for i, m in enumerate(prefixes, len(active)):
            A[i, :m] = 1
        rhs = np.r_[np.full(len(active), -1), [budget[m] for m in prefixes]]
        result = milp(np.zeros(n), integrality=1, bounds=Bounds(0, 1),
                      constraints=LinearConstraint(A.tocsc(), -np.inf, rhs),
                      options=SETTINGS)
        if result.status not in (0, 2):
            raise RuntimeError(result.message)
        return result.status == 0

    # A new obstruction can arise only at a new conflict endpoint.
    # This locates a candidate plateau. The verifier checks both ends.
    lo, hi = -1, len(endpoints) - 1
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if feasible(endpoints[mid]):
            lo = mid
        else:
            hi = mid
    return endpoints[hi] - 1


def discover(N):
    """Descend by constant intervals. This phase only proposes witness data."""
    M = 12
    start = time.monotonic()
    intervals = []
    while N >= M:
        step = time.monotonic()
        edges = conflicts(N)
        witness = suggest(M, N, edges)
        d = cost(M, N, set(range(1, N + 1)) - set(witness))
        q = next(v for v in thresholds(M, N) if v > d)
        print(f"N={N} d={d} next={q} seconds={time.monotonic()-step:.6f}", flush=True)
        end = right_end(M, N, edges, q)
        print(f"first={end+1} total_seconds={time.monotonic()-start:.6f}", flush=True)
        intervals.insert(0, dict(M=M, first=end+1, last=N, optimum=encode(d), witness=witness))
        N = end
    return intervals


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("certificates"))
    parser.add_argument("--limit", type=int, default=256)
    parser.add_argument("--manifest", type=Path,
                        help="reuse interval and witness suggestions, rebuilding all upper proofs")
    parser.add_argument("--find-only", action="store_true",
                        help="write only the proposed intervals and witnesses")
    args = parser.parse_args()
    if args.limit < 12:
        parser.error("--limit must be >=12")
    print(sys.version)
    print(f"numpy={np.__version__} scipy={scipy.__version__} threads=1 seed=0")
    start = time.monotonic()
    args.output.mkdir(parents=True, exist_ok=True)
    if args.manifest:
        intervals = json.loads(args.manifest.read_text())
    else:
        intervals = discover(args.limit)
    if intervals[-1]["last"] != args.limit:
        parser.error("manifest endpoint differs from --limit")
    data = json.dumps(intervals, separators=(",", ":")) + "\n"
    (args.output / "plateaus.json").write_text(data, encoding="utf-8")
    print(f"intervals={len(intervals)} seconds={time.monotonic()-start:.6f}", flush=True)
    if args.find_only:
        return
    checkpoints = {12, 16, 32, 64, 128, 256}
    for item in intervals:
        lo, hi = item["first"], item["last"]
        # The right-end witness restricts to every earlier prefix in the
        # interval. Each certificate has its own exact threshold successor.
        targets = {lo} | {n for n in checkpoints if lo <= n <= hi}
        for n in sorted(targets):
            solve(12, n, args.output, item["witness"])
    print(f"completed intervals={len(intervals)} seconds={time.monotonic()-start:.6f}")


if __name__ == "__main__":
    main()
