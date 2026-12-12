"""Check common edge budgets of the marked-K4 residuals."""

from collections import Counter, defaultdict
from csv import DictReader
from itertools import combinations
from math import comb
import argparse
import json
from pathlib import Path

from incremental_probe import Session
from profile_screen import ANCHORS, MASKS, parameters

DENSE = {19: 37, 20: 44, 21: 51, 22: 60}
FIVE_FREE_DENSE = {15: 25, 16: 32, 17: 40}
MISSED = (22, 17, 13, 8, 5, 2, 0)



def support_edge_cap(profile, i, neighbors):
    if neighbors == 6:
        spokes = sum((mask.bit_count() - 1) * n for mask, n in zip(MASKS, profile)
                     if mask & (1 << i))
        return 6 - spokes
    if neighbors <= 4:
        return 0
    return comb(neighbors, 2)


def singleton_edge_cap(profile, i, size, neighbors):
    fixed_spokes = sum((mask.bit_count() - 1) * n for mask, n in zip(MASKS, profile)
                       if mask & (1 << i))
    link_cap = 6 - fixed_spokes if neighbors == 6 else int(neighbors == 5)
    return min(comb(size, 2), link_cap)


def intervals(profile, e, catalogue=None):
    a, b, z, _, _ = parameters(profile)
    degree_floor = max(0, (4 * z + sum(a) - 79) // 3)
    possible = [k for k in range(max(0, z - 17), 7)
                if e - k * degree_floor + comb(k, 2) >= FIVE_FREE_DENSE.get(z - k, 0)]
    if not possible:
        return None
    lower = [max(n * possible[0], z - MISSED[n]) if n else 0 for n in profile]
    upper = [6 * n for n in profile]
    for i, size in enumerate(a):
        low_edges = DENSE.get(z + size)
        m = (1 << i) - 1
        inside = singleton_edge_cap(profile, i, size, b[i])
        upper[m] = min(upper[m], 6 * z - 2 * e)
        lower[m] = max(lower[m], size * max(0, z + size - 18) - 2 * inside)
        if low_edges is not None:
            needed = low_edges - e
            if needed > 6 * size:
                return None
            lower[m] = max(lower[m], 2 * needed - 6 * size, needed - inside)
        if z + size == 22 and catalogue and size in catalogue:
            possible_cross = [cross for z_edges, a_edges, cross in catalogue[size]
                              if z_edges <= e and a_edges <= inside]
            if not possible_cross:
                return None
            lower[m] = max(lower[m], min(possible_cross))
    budget = 9 * z - 2 * e
    return lower, upper, budget


def bounds_for_profile(profile):
    _, b, z, _, _ = parameters(profile)
    anchors = sum(1 << i for i in ANCHORS if b[i] == 6)
    # Include all 15 nonempty subsets when every anchor is saturated.
    bounds = [(tuple((mask & subset).bit_count() for mask in MASKS),
               subset.bit_count() * (2 * z - 6), subset)
              for subset in range(1, 16) if subset & ~anchors == 0]
    for i in ANCHORS:
        live = [m for m in MASKS if profile[m - 1] and m & (1 << i)]
        for size in range(1, len(live) + 1):
            for types in combinations(live, size):
                need = z - MISSED[sum(profile[m - 1] for m in types)]
                if need > 0:
                    bounds.append((tuple(int(m in types) for m in MASKS),
                                   need, "union:" + ",".join(map(str, types))))
    small, extra = divmod(z, 6)
    min_edges = (6 - extra) * comb(small, 2) + extra * comb(small + 1, 2)
    return bounds, range(min_edges, 3 * z + 1)


def maximize(weights, lower, upper, budget):
    capacity = budget - sum(lower)
    score = sum(w * x for w, x in zip(weights, lower))
    for i in sorted(range(len(weights)), key=lambda i: -weights[i]):
        take = min(capacity, upper[i] - lower[i])
        score += weights[i] * take
        capacity -= take
    return score


def arithmetic(profile, catalogue=None):
    bounds, e_range = bounds_for_profile(profile)
    rejected, remaining = [], []
    for e in e_range:
        ranges = intervals(profile, e, catalogue)
        if ranges is None:
            rejected.append((e, "residual edge capacity"))
            continue
        lower, upper, budget = ranges
        if sum(lower) > budget or any(lo > hi for lo, hi in zip(lower, upper)):
            rejected.append((e, "total degree budget"))
            continue
        for weights, minimum, subset in bounds:
            maximum = maximize(weights, lower, upper, budget)
            if maximum < minimum:
                rejected.append((e, "weighted saturation", subset, maximum, minimum))
                break
        else:
            remaining.append(e)
    return rejected, remaining


def check_joint(profile, remaining, solver, milliseconds, catalogue=None):
    if not remaining:
        return "arithmetic-unsat"
    bounds, _ = bounds_for_profile(profile)
    names = [f"x{i}" for i in MASKS]
    problem = [f"(set-option :timeout {milliseconds})", "(set-option :parallel.enable false)",
               "(set-logic QF_LIA)", "(declare-const q Int)"]
    problem.extend(f"(declare-const {name} Int)" for name in names)
    cases = []
    for e in remaining:
        lower, upper, budget = intervals(profile, e, catalogue)
        conditions = [f"(= q {e})", f"(<= (+ {' '.join(names)}) {budget})"]
        conditions += [f"(<= {lo} {v} {hi})" for v, lo, hi in zip(names, lower, upper)]
        cases.append(f"(and {' '.join(conditions)})")
    problem.append(f"(assert (or {' '.join(cases)}))")
    for weights, minimum, _ in bounds:
        term = " ".join(f"(* {w} {v})" for w, v in zip(weights, names) if w)
        problem.append(f"(assert (>= (+ {term}) {minimum}))")
    problem.append("(check-sat)")
    return solver.evaluate("(reset)\n" + "\n".join(problem))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profiles", type=Path)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--arithmetic-only", action="store_true")
    parser.add_argument("--catalogue", type=Path)
    args = parser.parse_args()
    profiles = [tuple(p) for p in json.loads(args.profiles.read_text())["anchor_screen_survivors"]]
    catalogue = defaultdict(list)
    if args.catalogue is not None:
        with args.catalogue.open(newline="") as file:
            for row in DictReader(file):
                size, z, a, cross = (int(row[name]) for name in
                                     ("singleton_size", "zero_edges", "singleton_edges", "cross_edges"))
                catalogue[size].append((z, a, cross))
    solver = None if args.arithmetic_only else Session()
    totals, families = Counter(), Counter()
    evidence = []
    try:
        for profile in profiles:
            rejected, remaining = arithmetic(profile, catalogue)
            if solver is None:
                result = "uncertified" if remaining else "arithmetic-unsat"
            else:
                result = check_joint(profile, remaining, solver, 200, catalogue)
            assert result in ("arithmetic-unsat", "sat", "unsat", "unknown", "uncertified"), result
            totals[result] += 1
            _, b, z, p, t = parameters(profile)
            key = (24 - sum(b), p, t)
            families[key, result] += 1
            evidence.append({"profile": profile, "family": key, "excluded_edge_counts": rejected,
                             "remaining_edge_counts": remaining, "status": result})
    finally:
        if solver is not None:
            solver.close()
    if args.json:
        print(json.dumps(evidence))
    else:
        print(totals)
        for (key, result), count in sorted(families.items()):
            print(key, result, count)


if __name__ == "__main__":
    main()
