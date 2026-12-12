#!/usr/bin/env python3
"""Generate certificates for min_{12 <= m <= N} D(m,m). Run from the repo root.

Record positions are hints from A401479. Neither the hints nor the numerical
optimizer are trusted. profile.py independently verifies the entire envelope.
"""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import platform
import time
import warnings

import numpy as np
import scipy
from scipy.optimize import Bounds, LinearConstraint, milp

import solver

RECORDS = (12, 32, 34, 39, 53, 55, 60, 69, 84, 109, 113, 209, 210, 224, 228,
           233, 238, 240, 268, 273)


def suggest(n, target):
    """Just get a feasible candidate with the prescribed size or better."""
    edges = solver.conflicts(n)
    rows = np.zeros((len(edges) + 1, n))
    for row, edge in zip(rows, edges):
        row[np.array(edge) - 1] = -1
    rows[-1] = 1
    budget = int(n * (1 - target))
    with warnings.catch_warnings():
        warnings.filterwarnings("ignore", message="Unrecognized options detected")
        r = milp(np.zeros(n), integrality=1, bounds=Bounds(0, 1),
                 constraints=LinearConstraint(rows, -np.inf,
                                              [-1] * len(edges) + [budget]),
                 options=dict(threads=1, random_seed=0, time_limit=60))
    if r.x is None:
        raise RuntimeError(f"No candidate at {n}, no inference: {r.message}")
    return [i for i, v in enumerate(r.x, 1) if v <= .5]


def generate(dest, last):
    dest.mkdir(exist_ok=True, parents=True)
    records, extra = {}, {}
    for n in RECORDS:
        if n > last:
            break
        solver.solve(n, n, dest)
        records[n] = json.loads((dest / f"M{n}_N{n}.json").read_text())
    pool = [d["witness"] for d in records.values()]
    for m in range(last, 11, -1):
        target = min(Fraction(*r["optimum"]) for n, r in records.items() if n <= m)
        if any(sum(x <= m for x in a) >= target * m for a in pool):
            continue
        t = time.monotonic()
        a = suggest(m, target)
        if len(a) < target * m:
            raise RuntimeError("candidate too small")
        pool.append(a)
        extra[m] = sorted(set(range(1, m + 1)) - set(a))
        print(f"extra endpoint {m} size={len(a)} target={target} "
              f"seconds={time.monotonic()-t:.4f}", flush=True)
    (dest / "extra.json").write_text(json.dumps(extra, separators=(",", ":")) + "\n")
    print(f"records={len(records)} extras={len(extra)} covered=12..{last}")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path, default=Path("problem1206/envelope"))
    p.add_argument("--last", type=int, default=256, choices=[128, 256, 300])
    args = p.parse_args()
    print(f"Python {platform.python_version()}, numpy {np.__version__}, "
          f"scipy {scipy.__version__}, threads=1 seed=0")
    start = time.monotonic()
    generate(args.out, args.last)
    print(f"total seconds={time.monotonic()-start:.4f}")
