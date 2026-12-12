"""Integer certificates using the full overlapping anchor supports."""

import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from profile_projection import rows_and_bounds
from profile_screen import ANCHORS, MASKS, parameters
from profile_support_certificates import CLP, find_tree, replay_tree
from projection_certificates import inequalities
from residual_count import DENSE, arithmetic, support_edge_cap


def live_profiles():
    path = Path(__file__).with_name("profile_support_rows.jsonl")
    return [r["profile"] for line in path.read_text().splitlines()
            if (r := json.loads(line))["status"] == "sat"]


def partial_anchor_groups(profile):
    supports = []
    for size, capacity, extension in ((1, 8, 29), (2, 7, 23)):
        for selected in combinations(ANCHORS, size):
            marked = sum(1 << i for i in selected)
            for omitted in ANCHORS:
                if omitted in selected:
                    continue
                masks = tuple(m for m in MASKS if not m & marked or m & (1 << omitted))
                supports.append((masks, capacity, extension))
    return supports


def full_support_rows(profile, partial=False):
    _, b, z, _, _ = parameters(profile)
    count, resources, old = rows_and_bounds(profile, support_subsets=True)
    assert count == z
    groups = [tuple(m for m in MASKS if m & (1 << i)) for i in ANCHORS]
    patterns = []
    additional = [(m, k, z + sum(profile[t - 1] for t in m) - r)
                  for m, k, r in partial_anchor_groups(profile)] if partial else []
    for row, (d, x) in old.items():
        into = [sum(x[m - 1] for m in masks) for masks in groups]
        if all(max(0, z + b[i] - 18) <= d + into[i] <= 6 for i in ANCHORS) and all(
            max(0, lower) <= d + sum(x[m - 1] for m in masks) <= k
            for masks, k, lower in additional
        ):
            patterns.append(row)
    return z, resources, patterns


def constraints_for(profile, e, z, resources, rows):
    _, b, _, _, _ = parameters(profile)
    constraints = inequalities(profile, e, z, resources, rows, lone_linear=True)
    cols = {r[1][0]: j for j, r in enumerate(resources) if r[0] == "trace"}
    for i in ANCHORS:
        inside = support_edge_cap(profile, i, b[i])
        lower = b[i] * max(0, z + b[i] - 18) - 2 * inside
        order = z + b[i]
        if order in DENSE:
            needed = DENSE[order] - e
            lower = max(lower, needed - inside, 2 * needed - 6 * b[i])
        positive = [(j, 1) for mask, j in cols.items() if mask & (1 << i)]
        constraints.append((positive, 6 * z - 2 * e))
        constraints.append(([(j, -1) for j, _ in positive], -lower))
    return constraints


def search_profile(profile, solver, partial=False):
    _, remaining = arithmetic(profile)
    z, resources, rows = full_support_rows(profile, partial)
    records = []
    for e in remaining:
        if not rows:
            records.append({"edges": e, "proof": "no-row"})
            continue
        c = constraints_for(profile, e, z, resources, rows)
        proof = find_tree(solver, z, rows, resources, c, ())
        records.append({"edges": e, "proof": proof})
    return {"profile": profile, "partial": partial, "cases": records}


def replay_profile(record):
    profile = record["profile"]
    _, remaining = arithmetic(profile)
    assert remaining == [case["edges"] for case in record["cases"]]
    z, resources, rows = full_support_rows(profile, record.get("partial", False))
    tally = Counter()
    for case in record["cases"]:
        proof = case["proof"]
        if proof == "no-row":
            assert not rows
        elif proof is not None:
            c = constraints_for(profile, case["edges"], z, resources, rows)
            replay_tree(z, rows, resources, c, proof, tally)
        tally["open" if proof is None else "excluded"] += 1
    return tally


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay", type=Path)
    parser.add_argument("--partial-anchors", action="store_true")
    args = parser.parse_args()
    profiles = live_profiles()
    if args.replay:
        reports = [json.loads(line) for line in args.replay.read_text().splitlines()]
        assert profiles == [r["profile"] for r in reports]
        counts = Counter()
        for record in reports:
            tally = replay_profile(record)
            counts.update(tally)
            counts["excluded_profiles" if not tally["open"] else "open_profiles"] += 1
        print(dict(counts))
    else:
        with TemporaryDirectory(prefix="shared-residuals-") as scratch:
            solver = CLP(Path(scratch) / "weights.mps")
            for profile in profiles:
                result = search_profile(profile, solver, args.partial_anchors)
                replay_profile(result)
                print(json.dumps(result), flush=True)


if __name__ == "__main__":
    main()
