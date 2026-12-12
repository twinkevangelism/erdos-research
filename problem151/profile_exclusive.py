"""Weighted degree-deficit certificates at exclusive saturated supports."""

import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from profile_screen import ANCHORS, parameters
from profile_support_certificates import CLP
from profile_wedges import occupied_pairs, wedge_constraints
from projection_certificates import check, values
from pure_catalogues import catalogue
from residual_count import DENSE
from shared_residuals import constraints_for, full_support_rows


ROOT = Path(__file__).resolve().parent


def minimum_cut_types(order, count, with_inside=False):
    result = set()
    for rows in catalogue(order, DENSE[order], count):
        for slots in combinations(range(order), 6):
            mask = sum(1 << a for a in slots)
            inside = sum((rows[a] & mask).bit_count() for a in slots) // 2
            if inside > (6 if with_inside else 5):
                continue
            attachments = [rows[z] & mask for z in range(order) if not mask >> z & 1]
            if not all(attachments):
                continue
            owners = [a for a in attachments if a.bit_count() == 1]
            if len(owners) != len(set(owners)):
                continue
            crossing = sum(a.bit_count() for a in attachments)
            active = sum(bool(rows[slot.bit_length() - 1] & mask) for slot in owners)
            zero_edges = DENSE[order] - crossing - inside
            cut = (zero_edges, crossing, len(owners), active)
            result.add((*cut, inside) if with_inside else cut)
    return result


def support_options(z, edges, cut_types):
    minimum = DENSE[z + 6]
    # Minimum residuals inherit the exact cut catalogue. For a
    # nonminimum residual, only the least demanding local shape matters.
    options = {(x, u, y) for e, x, u, y in cut_types if e == edges}
    slot_minima = (0, 2, 3, 3, 4, 5)
    for owners, double_limit in enumerate(occupied_pairs(z, edges)):
        if double_limit < 0:
            continue
        for internal in range(6):
            low = max(2 * z - 6, 3 * z - 2 * owners - double_limit, minimum + 1 - edges - internal)
            for crossing in range(low, 37 - 2 * internal):
                # At one edge above minimum a slot triangle is impossible.
                count = (4 if internal == 3 and edges + crossing + internal == minimum + 1
                         else slot_minima[internal])
                active = max(0, count - (6 - owners))
                options.add((crossing, owners, active))
    return options


def deficit_constraints(profile, z, edges, resources, options):
    a, b, _, _, _ = parameters(profile)
    exclusive = [i for i in ANCHORS if a[i] == b[i] == 6]
    assert len(exclusive) <= 3
    fixed = {r[:2]: j for j, r in enumerate(resources)}
    total = [(j, 1) for j, r in enumerate(resources) if r[0] == "trace"]
    assert options or not exclusive
    result = []
    for size in range(1, len(exclusive) + 1):
        for selected in combinations(exclusive, size):
            for k in range(5):
                for j in range(-3, 4):
                    demand = min(y + k * x + j * u for x, u, y in options)
                    terms = dict(total)
                    for i in selected:
                        terms[fixed["trace", (1 << i,)]] -= k
                        terms[fixed["once", (i,)]] = -j
                    result.append(([(r, w) for r, w in sorted(terms.items()) if w],
                                   9 * z - 2 * edges - size * demand))
    return result


def open_cases():
    path = ROOT / "profile_wedge_certificates.jsonl"
    for line in path.read_text().splitlines():
        record = json.loads(line)
        profile = record["profile"]
        if any(parameters(profile)[3:]):
            yield profile, [c["edges"] for c in record["cases"] if c["weights"] is None]


def analyse(profile, pending, types, solver=None, saved=None):
    z, resources, rows = full_support_rows(profile)
    records = []
    for i, edges in enumerate(pending):
        constraints = constraints_for(profile, edges, z, resources, rows)
        constraints += wedge_constraints(profile, z, edges, resources)
        options = support_options(z, edges, types[z])
        constraints += deficit_constraints(profile, z, edges, resources, options)
        if solver:
            proof = solver.find_weights(z, rows, constraints)
            weights = proof["weights"] if proof else None
        else:
            assert saved[i]["edges"] == edges
            weights = saved[i]["weights"]
        bounds = None
        if weights is not None:
            assert all(type(i) is int and type(w) is int for i, w in weights)
            bounds = list(check(z, len(rows), values(rows, constraints),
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
    assert len(inputs) == 8
    types = {n - 6: minimum_cut_types(n, count) for n, count in [(20, 15), (21, 4), (22, 1)]}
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
        with TemporaryDirectory(prefix="profile-exclusive-") as scratch:
            solver = CLP(Path(scratch) / "weights.mps")
            for profile, pending in inputs:
                records = analyse(profile, pending, types, solver=solver)
                print(json.dumps({"profile": profile, "cases": records}), flush=True)


if __name__ == "__main__":
    main()
