"""Exact zero-trace neighborhood relaxation for marked K4 incidence profiles."""

import argparse
from collections import Counter
from itertools import combinations, product
import json
from math import comb, prod
from pathlib import Path
import re

from incremental_probe import Session
from profile_screen import ANCHORS, MASKS, parameters
from residual_count import intervals, bounds_for_profile, singleton_edge_cap


MISSED_LIMIT = (22, 17, 13, 8, 5, 2, 0)
CATALOGUE_DEGREE_LIMITS = ((0, 12), (2, 4))


def potential_extensions(counts):
    copies = [m for m, count in zip(MASKS, counts) for _ in range(count)]
    traces = set()
    for size in (1, 2, 3):
        for subset in combinations(copies, size):
            common = 15
            for mask in subset:
                common &= mask
            if common and size + common.bit_count() <= 4:
                traces.add(common)
    return tuple(all(any((m & ~w) == 0 for m in traces)
                     for w in MASKS if w.bit_count() == cells)
                 for cells in (1, 2, 3))


def rows_and_bounds(profile, catalogue_degrees=False, support_subsets=False):
    a, b, z, _, _ = parameters(profile)
    live = tuple(m for m in MASKS if profile[m - 1])
    columns = tuple(tuple(m for m in live if m & (1 << i)) for i in ANCHORS)
    resources = [("trace", (m,), profile[m - 1] * 6) for m in live]
    for i in ANCHORS:
        if b[i] == 6:
            resources.extend(("unique", (i, m), profile[m - 1]) for m in columns[i])
        for amounts in product(*(range(profile[m - 1] + 1) for m in columns[i])):
            size = sum(amounts)
            if size == 0 or MISSED_LIMIT[size] >= z:
                continue
            weight = 1
            parts = tuple((m, amount) for m, amount in zip(columns[i], amounts) if amount)
            for m, amount in parts:
                weight *= comb(profile[m - 1], amount)
            resources.append(("miss", parts, weight * MISSED_LIMIT[size]))
        if support_subsets and b[i] == 6:
            for amounts in product(*(range(profile[m - 1] + 1) for m in columns[i])):
                size = sum(amounts)
                if not 2 <= size <= 5:
                    continue
                parts = tuple((m, amount) for m, amount in zip(columns[i], amounts) if amount)
                weight = prod(comb(profile[m - 1], amount) for m, amount in parts)
                resources.append(("exact", (i, parts), size * weight))
                resources.extend(("slot", (i, parts, m), size * amount * weight)
                                 for m, amount in parts)
    small, extra = divmod(z, 6)
    min_edges = (6 - extra) * comb(small, 2) + extra * comb(small + 1, 2)
    resources.append(("degree", (), 6 * z - 2 * min_edges))
    for i in ANCHORS:
        if b[i] == 6:
            resources.extend((("once", (i,), 6), ("twice", (i,), z)))
    resources.append(("credits", (), 24 * z))
    order22 = [i for i in ANCHORS if catalogue_degrees and z + a[i] == 22]
    for i in order22:
        resources.extend((("residual4", (i,), 2), ("residual5", (i,), 12)))
    degree_index = next(i for i, r in enumerate(resources) if r[0] == "degree")
    limits = tuple(limit for _, _, limit in resources)
    patterns = {}
    local_caps = tuple(range(profile[m - 1] + 1) for m in live)
    zeros = [0] * 14
    for counts in product(*local_caps):
        exterior = sum(counts)
        if exterior > 9:
            continue
        x = zeros.copy()
        for m, k in zip(live, counts):
            x[m - 1] = k
        into = tuple(sum(x[m - 1] for m in col) for col in columns)
        if any(b[i] == 6 and into[i] == 0 for i in ANCHORS):
            continue
        lower = max(0, 5 - exterior, *(z + a[i] - 18 - x[(1 << i) - 1] for i in ANCHORS))
        upper = min(6, 9 - exterior, *(6 - x[(1 << i) - 1] for i in ANCHORS))
        if lower > upper:
            continue
        ext = potential_extensions(x) if exterior + upper >= 7 else ()
        static = []
        for kind, param, _ in resources[:degree_index]:
            if kind == "trace":
                static.append(x[param[0] - 1])
            elif kind == "unique":
                i, m = param
                static.append(int(into[i] == 1 and x[m - 1] == 1))
            elif kind == "miss":
                static.append(prod(comb(profile[m - 1] - x[m - 1], amount)
                                   for m, amount in param))
            elif kind == "exact":
                i, parts = param
                static.append(int(into[i] == sum(amount for _, amount in parts)
                                  and all(x[m - 1] == amount for m, amount in parts)))
            else:
                i, parts, slot_trace = param
                in_parts = sum(x[m - 1] for m, _ in parts) == into[i]
                fits = in_parts and all(x[m - 1] <= amount for m, amount in parts)
                static.append(x[slot_trace - 1] * prod(
                    comb(profile[m - 1] - x[m - 1], amount - x[m - 1])
                    for m, amount in parts
                ) if fits else 0)
        for d in range(lower, upper + 1):
            degree = d + exterior
            if degree >= 7 and not ext[9 - degree]:
                continue
            occupied = [into[i] for i in ANCHORS if b[i] == 6]
            two = tuple(x for count in occupied for x in (int(count == 1), int(count == 2)))
            residual_counts = tuple(int(d + x[(1 << i) - 1] <= cutoff)
                                    for i in order22 for cutoff in (4, 5))
            features = (*static, 6 - d, *two, d * occupied.count(1), *residual_counts)
            if all(cost <= cap for cost, cap in zip(features, limits)):
                patterns.setdefault(features, (d, tuple(x)))
    return z, resources, patterns


def linear_sum(terms):
    terms = [f"(* {coefficient} {name})" if coefficient != 1 else name
             for name, coefficient in terms if coefficient]
    return f"(+ {' '.join(terms)})" if len(terms) > 1 else (terms[0] if terms else "0")


class AggregateSolver:
    def __init__(self):
        self.session = Session()
        self.session.evaluate("(set-option :parallel.enable false)\n")

    def close(self):
        self.session.close()

    def solve(self, profile, z, resources, patterns, edge_counts, milliseconds):
        variables = [f"x{i}" for i in range(len(patterns))]
        totals = [f"t{j}" for j in range(len(resources))]
        patterns = list(patterns)
        statements = ["(reset)", f"(set-option :timeout {milliseconds})",
                      "(set-option :parallel.enable false)", "(set-logic QF_LIA)"]
        for name in variables:
            statements.extend((f"(declare-const {name} Int)", f"(assert (>= {name} 0))"))
        statements.append(f"(assert (= {linear_sum(zip(variables, [1] * len(variables)))} {z}))")
        keys = {}
        for j, (kind, param, bound) in enumerate(resources):
            name = totals[j]
            keys[kind, param] = name
            terms = linear_sum((v, row[j]) for v, row in zip(variables, patterns))
            statements.extend((f"(define-fun {name} () Int {terms})", f"(assert (<= {name} {bound}))"))
        degree = keys["degree", ()]
        cases = []
        for e in edge_counts:
            lower, upper, _ = intervals(profile, e)
            terms = [f"(= {degree} {6 * z - 2 * e})"]
            terms.extend(f"(<= {lower[m - 1]} {keys['trace', (m,)]} {upper[m - 1]})"
                         for m in MASKS if profile[m - 1])
            cases.append(f"(and {' '.join(terms)})")
        statements.append(f"(assert (or {' '.join(cases)}))")
        bounds, _ = bounds_for_profile(profile)
        for weights, target, _ in bounds:
            expr = linear_sum((keys["trace", (m,)], weights[m - 1])
                              for m in MASKS if profile[m - 1])
            statements.append(f"(assert (>= {expr} {target}))")
        _, b, _, _, _ = parameters(profile)
        edge_budgets = []
        for i in ANCHORS:
            if b[i] != 6:
                continue
            l = f"l{i}"
            edge_budgets.append(l)
            u, w = keys["once", (i,)], keys["twice", (i,)]
            statements.extend((f"(declare-const {l} Int)", f"(assert (>= {l} 0))"))
            for occupied in range(7):
                other = 6 - occupied
                unoccupied_capacity = occupied * other + 2 * comb(other, 2)
                statements.append(f"(assert (=> (= {u} {occupied}) "
                                  f"(and (<= (- {w} {unoccupied_capacity}) {l}) "
                                  f"(<= {l} {occupied**2 // 4}))))")
        if edge_budgets:
            load = linear_sum((name, 2) for name in edge_budgets)
            statements.append(f"(assert (<= {load} {keys['credits', ()]}))")
        a, b, _, _, _ = parameters(profile)
        for i in ANCHORS:
            if ("residual4", (i,)) not in keys:
                continue
            low4, low5 = keys["residual4", (i,)], keys["residual5", (i,)]
            cross = keys["trace", (1 << i,)]
            inside = singleton_edge_cap(profile, i, a[i], b[i])
            need = f"(- {6 * a[i] - 2 * inside} {cross})"
            options = []
            for h4, h5 in CATALOGUE_DEGREE_LIMITS:
                left4, left5 = f"(- {h4} {low4})", f"(- {h5} {low5})"
                parts = [f"(<= {low4} {h4})", f"(<= {low5} {h5})"]
                parts += [f"(<= {need} (+ {first} {second}))"
                          for first in (a[i], left4) for second in (a[i], left5)]
                options.append(f"(and {' '.join(parts)})")
            statements.append(f"(assert (or {' '.join(options)}))")
        statements.append("(check-sat)")
        status = self.session.evaluate("\n".join(statements))
        assert status in ("sat", "unsat", "unknown"), status
        if status != "sat":
            return status, []
        model = self.session.evaluate(f"(get-value ({' '.join(variables)}))")
        counts = {int(index): int(count) for index, count in re.findall(r"\(x(\d+) (\d+)\)", model)}
        assert len(counts) == len(variables) and sum(counts.values()) == z
        return status, [(counts[i], patterns[i]) for i in range(len(patterns)) if counts[i]]


def screen(profile, edge_counts, solver, milliseconds, catalogue_degrees=False,
           support_subsets=False):
    z, resources, patterns = rows_and_bounds(profile, catalogue_degrees, support_subsets)
    if not patterns:
        return {"status": "excluded-no-row"}
    bounds = [r[-1] for r in resources]
    for i, bound in enumerate(bounds):
        minimum = min(row[i] for row in patterns)
        if minimum * z > bound:
            return {"status": "excluded-weighted", "weights": [[i, 1]], "minimum": minimum,
                    "budget": bound}
    status, selected = solver.solve(profile, z, resources, patterns, edge_counts, milliseconds)
    if status != "sat":
        return {"status": status, "row_patterns": len(patterns)}
    chosen = [(count, *patterns[row]) for count, row in selected]
    e = check_model(profile, edge_counts, z, resources, patterns, chosen)
    return {"status": status, "row_patterns": len(patterns), "edges_in_zero": e, "rows": chosen}


def check_model(profile, edge_counts, z, resources, patterns, chosen):
    by_neighbors = {neighbors: row for row, neighbors in patterns.items()}
    assert all(type(count) is int and count > 0 for count, _, _ in chosen)
    assert sum(count for count, _, _ in chosen) == z
    selected = [(count, by_neighbors[degree, tuple(trace)]) for count, degree, trace in chosen]
    bounds = [r[-1] for r in resources]
    used = [sum(n * row[i] for n, row in selected) for i in range(len(bounds))]
    assert all(x <= cap for x, cap in zip(used, bounds))
    counts = {(kind, param): used[j] for j, (kind, param, _) in enumerate(resources)}
    deficit = counts["degree", ()]
    assert deficit % 2 == 0
    e = (6 * z - deficit) // 2
    assert e in edge_counts
    lower, upper, _ = intervals(profile, e)
    x = [counts.get(("trace", (m,)), 0) for m in MASKS]
    assert all(lo <= actual <= hi for lo, actual, hi in zip(lower, x, upper))
    assert all(sum(w * actual for w, actual in zip(weights, x)) >= need
               for weights, need, _ in bounds_for_profile(profile)[0])
    forced_lone = 0
    for i in ANCHORS:
        if ("once", (i,)) in counts:
            u, w = counts["once", (i,)], counts["twice", (i,)]
            need = max(0, w - u * (6 - u) - 2 * comb(6 - u, 2))
            assert need <= u**2 // 4
            forced_lone += need
    assert 2 * forced_lone <= counts["credits", ()]
    a, b, _, _, _ = parameters(profile)
    for i in ANCHORS:
        if ("residual4", (i,)) not in counts:
            continue
        low4, low5 = counts["residual4", (i,)], counts["residual5", (i,)]
        cross = x[(1 << i) - 1]
        inside = singleton_edge_cap(profile, i, a[i], b[i])
        need = 6 * a[i] - cross - 2 * inside
        assert any(low4 <= h4 and low5 <= h5
                   and need <= min(a[i], h4 - low4) + min(a[i], h5 - low5)
                   for h4, h5 in CATALOGUE_DEGREE_LIMITS)
    return e


def replay_models(inputs, model_path, catalogue_degrees, support_subsets):
    expected = {tuple(item["profile"]): item["remaining_edge_counts"] for item in inputs}
    verified = Counter()
    for line in model_path.read_text().splitlines():
        entry = json.loads(line)
        profile = tuple(entry["profile"])
        edge_counts = expected.pop(profile)
        status = entry["status"]
        if status == "sat":
            z, resources, patterns = rows_and_bounds(profile, catalogue_degrees, support_subsets)
            assert len(patterns) == entry["row_patterns"]
            e = check_model(profile, edge_counts, z, resources, patterns, entry["rows"])
            assert e == entry["edges_in_zero"]
            verified["checked_models"] += 1
        else:
            verified[f"reported_{status}"] += 1
    assert not expected
    return verified


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profiles", type=Path)
    parser.add_argument("--milliseconds", type=int, default=200)
    parser.add_argument("--catalogue-degrees", action="store_true")
    parser.add_argument("--support-subsets", action="store_true")
    parser.add_argument("--replay-models", type=Path)
    args = parser.parse_args()
    inputs = [p for p in json.loads(args.profiles.read_text())
              if p["status"] in {"sat", "uncertified"}]
    if args.replay_models is not None:
        print(dict(replay_models(inputs, args.replay_models, args.catalogue_degrees,
                                 args.support_subsets)))
        return
    solver = AggregateSolver()
    try:
        for data in inputs:
            profile = data["profile"]
            screen_result = screen(profile, data["remaining_edge_counts"], solver, args.milliseconds,
                                   args.catalogue_degrees, args.support_subsets)
            print(json.dumps({"profile": profile, **screen_result}), flush=True)
    finally:
        solver.close()


if __name__ == "__main__":
    main()
