"""Produce and replay exact arithmetic obstructions for zero-neighborhood projections."""

import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations
import json
from math import gcd, lcm
from pathlib import Path
import re

from incremental_probe import Session
from profile_projection import linear_sum, rows_and_bounds
from profile_screen import MASKS, parameters
from residual_count import arithmetic, bounds_for_profile, intervals


def inequalities(profile, e, z, resources, rows, lone_linear=False):
    lower, upper, _ = intervals(profile, e)
    j_of = {r[:2]: j for j, r in enumerate(resources)}
    constraints = {}

    def add(caps, coefficients, budget):
        if z * max(caps) > budget:
            key = tuple(caps)
            if key not in constraints or budget < constraints[key][1]:
                constraints[key] = (coefficients, budget)

    for j, (kind, param, cap) in enumerate(resources):
        if kind == "trace":
            m, = param
            cap = min(cap, upper[m - 1])
            if lower[m - 1]:
                add([-r[j] for r in rows], [(j, -1)], -lower[m - 1])
        if kind == "degree":
            cap = 6 * z - 2 * e
            add([-r[j] for r in rows], [(j, -1)], -cap)
        add([r[j] for r in rows], [(j, 1)], cap)
    for weights, need, _ in bounds_for_profile(profile)[0]:
        terms = [(j_of["trace", (m,)], -weights[m - 1])
                 for m in MASKS if profile[m - 1] and weights[m - 1]]
        add([sum(r[j] * w for j, w in terms) for r in rows], terms, -need)
    if lone_linear:
        _, b, _, _, _ = parameters(profile)
        saturated = [i for i, d in enumerate(b) if d == 6]
        for i in saturated:
            one = j_of["once", (i,)]
            two = j_of["twice", (i,)]
            terms = [(one, 7), (two, 2)]
            add([sum(row[j] * w for j, w in terms) for row in rows], terms, 60)
        credits = j_of["credits", ()]
        for size in range(1, len(saturated) + 1):
            for anchors in combinations(saturated, size):
                terms = [(credits, -1)]
                for i in anchors:
                    terms.extend([(j_of["once", (i,)], 10), (j_of["twice", (i,)], 2)])
                add([sum(row[j] * w for j, w in terms) for row in rows], terms, 60 * size)
    return [(coefficients, budget) for coefficients, budget in constraints.values()]


def values(rows, constraints):
    return [tuple(sum(row[i] * w for i, w in terms) for row in rows)
            for terms, _ in constraints]


def check(z, m, costs, budgets, weights):
    """Verify a strict integer obstruction, including when Python runs with -O."""
    # CLP.find_weights retries after AssertionError on a rounded candidate.
    if type(z) is not int or z < 0 or type(m) is not int or m <= 0:
        raise AssertionError("invalid projection dimensions")
    if len(costs) != len(budgets):
        raise AssertionError("mismatched cost and budget counts")
    if not isinstance(weights, (list, tuple)) or not weights:
        raise AssertionError("expected a nonempty sequence of weights")
    seen = set()
    for pair in weights:
        if not isinstance(pair, (list, tuple)) or len(pair) != 2:
            raise AssertionError("expected an index and a weight")
        i, w = pair
        if type(i) is not int or not 0 <= i < len(costs) or i in seen:
            raise AssertionError("expected distinct in-range integer indices")
        if type(w) is not int or w <= 0:
            raise AssertionError("expected positive integer weights")
        if (type(budgets[i]) is not int or len(costs[i]) != m or
                any(type(c) is not int for c in costs[i])):
            raise AssertionError("expected one integer budget and m integer costs")
        seen.add(i)
    minimum = min(sum(w * costs[i][j] for i, w in weights) for j in range(m))
    budget = sum(w * budgets[i] for i, w in weights)
    if z * minimum <= budget:
        raise AssertionError("weighted minimum does not exceed the budget")
    return minimum, budget


def find_certificate(z, m, costs, budgets, solver, milliseconds):
    names = [f"a{i}" for i in range(len(costs))]
    plan = [f"(set-option :timeout {milliseconds})", "(set-option :parallel.enable false)",
            "(set-logic QF_LRA)"]
    for name in names:
        plan.extend((f"(declare-const {name} Real)", f"(assert (>= {name} 0))"))
    for row in range(m):
        terms = linear_sum((v, z * column[row] - cap)
                           for v, column, cap in zip(names, costs, budgets))
        plan.append(f"(assert (>= {terms} 1))")
    plan.append("(check-sat)")
    status = solver.evaluate("(reset)\n" + "\n".join(plan))
    assert status in ("sat", "unsat", "unknown"), status
    if status != "sat":
        return None
    model = solver.evaluate(f"(get-value ({' '.join(names)}))")
    parsed = re.findall(r"\(a(\d+)\s+(\(/ [\d.]+ [\d.]+\)|[\d.]+)\)", model)
    assert len(parsed) == len(names), model
    rational = []
    for index, number in parsed:
        if number.startswith("("):
            _, a, b = number[1:-1].split()
            w = Fraction(a) / Fraction(b)
        else:
            w = Fraction(number)
        if w:
            rational.append((int(index), w))
    scale = lcm(*(w.denominator for _, w in rational))
    integers = [(i, int(w * scale)) for i, w in rational]
    common = gcd(*(w for _, w in integers))
    return [(i, w // common) for i, w in integers]


def generate(inputs, milliseconds, seed, lone_linear):
    session = Session()
    reports = []
    try:
        for state in inputs:
            if state["status"] != "unsat":
                continue
            p = state["profile"]
            _, todo = arithmetic(p)
            z, resources, patterns = rows_and_bounds(p)
            rows = list(patterns)
            saved = {item["edges"]: item for item in seed.get(tuple(p), ())}
            row = {"profile": p, "proved": [], "unresolved": []}
            for e in todo:
                if e in saved:
                    row["proved"].append(saved[e])
                    continue
                constraints = inequalities(p, e, z, resources, rows, lone_linear)
                costs = values(rows, constraints)
                budgets = [b for _, b in constraints]
                weights = find_certificate(z, len(rows), costs, budgets, session, milliseconds)
                if weights is None:
                    row["unresolved"].append(e)
                    continue
                minimum, budget = check(z, len(rows), costs, budgets, weights)
                row["proved"].append({"edges": e, "weights": weights,
                                      "minimum": minimum, "budget": budget})
            reports.append(row)
    finally:
        session.close()
    return reports


def replay(reports, lone_linear=False):
    tally = Counter()
    seen = set()
    for row in reports:
        p = row["profile"]
        if len(p) != len(MASKS) or any(type(n) is not int or n < 0 for n in p):
            raise AssertionError("invalid profile counts")
        key = tuple(p)
        if key in seen:
            raise AssertionError("duplicate projection profile")
        seen.add(key)
        _, todo = arithmetic(p)
        calculated = {item["edges"] for item in row["proved"]}
        pending = set(row["unresolved"])
        if (any(type(e) is not int for e in calculated | pending) or
                calculated & pending or calculated | pending != set(todo) or
                len(calculated) != len(row["proved"]) or len(pending) != len(row["unresolved"])):
            raise AssertionError("proved and unresolved edges must partition the edge counts")
        z, resources, patterns = rows_and_bounds(p)
        rows = list(patterns)
        for item in row["proved"]:
            constraints = inequalities(p, item["edges"], z, resources, rows, lone_linear)
            minimum, budget = check(z, len(rows), values(rows, constraints),
                                    [b for _, b in constraints], item["weights"])
            if (type(item["minimum"]) is not int or type(item["budget"]) is not int or
                    (minimum, budget) != (item["minimum"], item["budget"])):
                raise AssertionError("incorrect recorded minimum or budget")
            tally["verified_edge_counts"] += 1
        tally["excluded_profiles" if not pending else "unresolved_profiles"] += 1
        tally["unresolved_edge_counts"] += len(pending)
    return tally


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--replay", action="store_true")
    parser.add_argument("--lone-linear", action="store_true")
    parser.add_argument("--seed-certificate", type=Path)
    parser.add_argument("--milliseconds", type=int, default=250)
    args = parser.parse_args()
    if args.replay:
        reports = json.loads(args.input.read_text())
        if not isinstance(reports, list) or not reports:
            parser.error("expected a nonempty list of projection profiles")
        print(dict(replay(reports, args.lone_linear)))
    else:
        entries = [json.loads(l) for l in args.input.read_text().splitlines()]
        seed = {}
        if args.seed_certificate is not None:
            previous = json.loads(args.seed_certificate.read_text())
            replay(previous, args.lone_linear)
            seed = {tuple(item["profile"]): item["proved"] for item in previous}
        result = generate(entries, args.milliseconds, seed, args.lone_linear)
        replay(result, args.lone_linear)
        print(json.dumps(result))


if __name__ == "__main__":
    main()
