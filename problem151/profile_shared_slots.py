"""Couple ownership deficits across overlapping saturated supports."""

import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from profile_exclusive import deficit_constraints, minimum_cut_types, support_options
from profile_screen import ANCHORS, MASKS, parameters
from profile_support_certificates import CLP
from profile_wedges import occupied_pairs, wedge_constraints
from projection_certificates import check, values
from residual_count import DENSE, support_edge_cap
from shared_residuals import constraints_for, full_support_rows


ROOT = Path(__file__).resolve().parent


def mixed_options(profile, anchor, z, edges, cut_types):
    minimum = DENSE[z + 6]
    cap = support_edge_cap(profile, anchor, 6)
    options = {(x, u, y) for e, x, u, y, e_inside in cut_types
               if e == edges and e_inside <= cap}
    slot_minima = (0, 2, 3, 3, 4, 4, 5)
    triangle_free = (0, 2, 3, 4, 4, 5, 5)
    for u, limit in enumerate(occupied_pairs(z, edges)):
        if limit < 0:
            continue
        for internal in range(cap + 1):
            lower = max(2 * z - 6, 3 * z - 2 * u - limit, minimum + 1 - edges - internal)
            for x in range(lower, 37 - 2 * internal):
                minima = triangle_free if edges + x + internal == minimum + 1 else slot_minima
                options.add((x, u, max(0, minima[internal] - (6 - u))))
    return options


def repeated_owners(row, fixed, profile, selected):
    """Exact repetitions among sole attachments, before requiring nonisolation."""
    support_degrees = {i: sum(row[fixed["trace", (m,)]] for m in MASKS
                              if m & (1 << i) and profile[m - 1])
                       for i in selected}
    return sum(max(0, sum(support_degrees[i] == 1 for i in selected if m & (1 << i)) - 1)
               for m in MASKS if profile[m - 1] and m.bit_count() > 1 and
               row[fixed["trace", (m,)]] == 1)


def shared_constraints(profile, z, edges, resources, rows, exclusive, cut_types):
    a, b, _, _, _ = parameters(profile)
    saturated = [i for i in ANCHORS if b[i] == 6]
    fixed = {r[:2]: j for j, r in enumerate(resources)}
    total = [j for j, r in enumerate(resources) if r[0] == "trace"]
    options = {i: exclusive if a[i] == 6 else mixed_options(profile, i, z, edges, cut_types)
               for i in saturated}
    ext_rows = [list(row) for row in rows]
    extra = []
    for size in range(1, len(saturated) + 1):
        for selected in combinations(saturated, size):
            if all(a[i] == 6 for i in selected):
                continue
            column = len(ext_rows[0])
            for row, ext in zip(rows, ext_rows):
                ext.append(repeated_owners(row, fixed, profile, selected))
            scale, degree = (1, 1) if size <= 3 else (3, 4)
            for k in range(5):
                for j in range(-3, 4):
                    minimum = sum(min(y + k * x + j * u for x, u, y in options[i])
                                  for i in selected)
                    terms = {r: degree for r in total}
                    terms[column] = -scale
                    for i in selected:
                        for m in MASKS:
                            if m & (1 << i) and profile[m - 1]:
                                terms[fixed["trace", (m,)]] -= scale * k
                        terms[fixed["once", (i,)]] = -scale * j
                    bound = degree * (9 * z - 2 * edges) - scale * minimum
                    extra.append(([(r, w) for r, w in sorted(terms.items()) if w], bound))
    return ext_rows, extra


def open_cases():
    path = ROOT / "profile_exclusive_certificates.jsonl"
    for line in path.read_text().splitlines():
        record = json.loads(line)
        edges = [c["edges"] for c in record["cases"] if c["weights"] is None]
        if edges:
            yield record["profile"], edges


def analyse(profile, pending, types, solver=None, saved=None):
    z, resources, rows = full_support_rows(profile)
    rows = list(rows)
    records = []
    for i, edges in enumerate(pending):
        constraints = constraints_for(profile, edges, z, resources, rows)
        constraints += wedge_constraints(profile, z, edges, resources)
        options = support_options(z, edges, {t[:4] for t in types[z]})
        constraints += deficit_constraints(profile, z, edges, resources, options)
        ext, extra = shared_constraints(profile, z, edges, resources, rows, options, types[z])
        constraints += extra
        if solver:
            proof = solver.find_weights(z, ext, constraints)
            weights = proof["weights"] if proof else None
        else:
            assert saved[i]["edges"] == edges
            weights = saved[i]["weights"]
        bounds = None
        if weights is not None:
            assert all(type(i) is int and type(w) is int for i, w in weights)
            bounds = list(check(z, len(rows), values(ext, constraints),
                                [b for _, b in constraints], weights))
        records.append({"edges": edges, "weights": weights, "bounds": bounds})
    if saved is not None:
        assert records == saved
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay", type=Path)
    args = parser.parse_args()
    inputs = list(open_cases())
    assert len(inputs) == 4
    types = {n - 6: minimum_cut_types(n, count, with_inside=True)
             for n, count in [(20, 15), (21, 4)]}
    if args.replay:
        saved = [json.loads(s) for s in args.replay.read_text().splitlines()]
        assert [p for p, _ in inputs] == [r["profile"] for r in saved]
        tally = Counter()
        for (profile, pending), row in zip(inputs, saved):
            result = analyse(profile, pending, types, saved=row["cases"])
            left = sum(r["weights"] is None for r in result)
            tally["certified edge counts"] += len(pending) - left
            tally["open edge counts"] += left
            tally["open profiles" if left else "excluded profiles"] += 1
        print(dict(tally))
    else:
        with TemporaryDirectory(prefix="profile-shared-slots-") as scratch:
            solver = CLP(Path(scratch) / "weights.mps")
            for profile, pending in inputs:
                records = analyse(profile, pending, types, solver=solver)
                print(json.dumps({"profile": profile, "cases": records}), flush=True)


if __name__ == "__main__":
    main()
