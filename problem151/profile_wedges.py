"""Exact weighted certificates with occupied-slot wedge bounds."""

import argparse
from collections import Counter
from itertools import combinations_with_replacement
import json
from math import comb
from pathlib import Path
from tempfile import TemporaryDirectory

from profile_screen import ANCHORS, MASKS, parameters
from profile_support_certificates import CLP
from projection_certificates import check, values
from residual_count import DENSE
from shared_residuals import constraints_for, full_support_rows


ROOT = Path(__file__).resolve().parent


def open_cases():
    for line in (ROOT / "shared_residual_certificates.jsonl").read_text().splitlines():
        record = json.loads(line)
        profile = record["profile"]
        if parameters(profile)[2] != 13:
            edges = [case["edges"] for case in record["cases"] if case["proof"] is None]
            if edges:
                yield profile, edges


def occupied_pairs(z, edges):
    """Upper double-user counts indexed by the number of occupied slots."""
    limits = []
    for owners in range(7):
        vacant = 6 - owners
        remainder = max(0, z - owners - 6)
        maximum = -1
        for lone in range(owners * owners // 4 + 1):
            degree, high = divmod(2 * lone, owners) if owners else (0, 0)
            wedges = (owners - high) * (degree * (degree - 1) // 2)
            wedges += high * (degree * (degree + 1) // 2)
            if lone + wedges + remainder <= edges:
                maximum = max(maximum, lone)
        pair_limit = maximum + owners * vacant + 2 * comb(vacant, 2)
        limits.append(min(z - owners, pair_limit) if maximum >= 0 else -1)
    return limits


def wedge_constraints(profile, z, edges, resources):
    limits = occupied_pairs(z, edges)
    by_kind = {r[:2]: i for i, r in enumerate(resources)}
    _, b, _, _, _ = parameters(profile)
    valid = [(u, w) for u, w in enumerate(limits) if w >= 0]
    result = []
    for i in ANCHORS:
        if b[i] != 6:
            continue
        one = by_kind["once", (i,)]
        two = by_kind["twice", (i,)]
        support = [(by_kind["trace", (m,)], -1)
                   for m in MASKS if m & (1 << i) and profile[m - 1]]
        demand = min(3 * z - 2 * u - w for u, w in valid)
        result.append((support, -max(2 * z - 6, demand)))
        for slope in range(13):
            result.append(([(one, slope), (two, 1)],
                           max(slope * u + w for u, w in valid)))
    return result


def pure_budgets(profile, edges):
    """All excess-free upper budgets for pure profiles, using sorted saturated fibres."""
    _, b, z, pairs, triples = parameters(profile)
    assert pairs == triples == 0
    saturated = b.count(6)
    unsaturated_cost = sum(max(0, DENSE[z + size] - edges - int(size == 5))
                           for size in b if size < 6)
    budget = 9 * z - 2 * edges - unsaturated_cost
    minimum = DENSE[z + 6] - edges
    limits = occupied_pairs(z, edges)
    slots_needed = (0, 2, 3, 3, 4, 5)
    cost = {}
    for x in range(max(2 * z - 6, minimum - 5), budget + 1):
        owner_counts = [u for u, w in enumerate(limits) if w >= 0 and
                        3 * z - 2 * u - w <= x]
        if owner_counts:
            cost[x] = max(0, slots_needed[max(0, minimum - x)] - 6 + min(owner_counts))
    survivors = []
    for counts in combinations_with_replacement(cost, saturated):
        deficit = budget - sum(counts)
        if deficit >= 0 and sum(cost[x] for x in counts) <= deficit + deficit // 3:
            survivors.append(list(counts))
    return survivors


def process(profile, pending, solver=None, proofs=None):
    z, resources, rows = full_support_rows(profile)
    records = []
    for j, edges in enumerate(pending):
        constraints = constraints_for(profile, edges, z, resources, rows)
        constraints += wedge_constraints(profile, z, edges, resources)
        budgets = [budget for _, budget in constraints]
        if solver:
            proof = solver.find_weights(z, rows, constraints)
            weights = proof["weights"] if proof else None
        else:
            assert proofs[j]["edges"] == edges
            weights = proofs[j]["weights"]
        if weights is None:
            bounds = None
        else:
            assert all(type(i) is int and type(w) is int for i, w in weights)
            bounds = list(check(z, len(rows), values(rows, constraints), budgets, weights))
        survivors = None
        if parameters(profile)[3:] == (0, 0):
            survivors = pure_budgets(profile, edges)
        records.append({"edges": edges, "weights": weights, "bounds": bounds,
                        "pure_budgets": survivors})
    if proofs is not None:
        assert records == proofs
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay", type=Path)
    args = parser.parse_args()
    inputs = list(open_cases())
    assert len(inputs) == 12
    if args.replay:
        saved = [json.loads(s) for s in args.replay.read_text().splitlines()]
        assert [p for p, _ in inputs] == [r["profile"] for r in saved]
        total = Counter()
        for (profile, pending), record in zip(inputs, saved):
            result = process(profile, pending, proofs=record["cases"])
            remaining = [r["edges"] for r in result
                         if r["weights"] is None and r["pure_budgets"] != []]
            total["checked edge counts"] += len(pending) - len(remaining)
            total["open edge counts"] += len(remaining)
            total["open profiles" if remaining else "excluded profiles"] += 1
        print(dict(total))
    else:
        with TemporaryDirectory(prefix="profile-wedges-") as scratch:
            solver = CLP(Path(scratch) / "weights.mps")
            for profile, pending in inputs:
                print(json.dumps({"profile": profile, "cases": process(profile, pending, solver)}),
                      flush=True)


if __name__ == "__main__":
    main()
