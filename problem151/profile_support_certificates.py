"""Generate support-subset certificates with CLP and replay them using integers."""

import argparse
from collections import Counter, defaultdict
import ctypes as c
from ctypes.util import find_library
import json
from math import gcd
from pathlib import Path
from tempfile import TemporaryDirectory

from profile_projection import rows_and_bounds
from profile_screen import ANCHORS, parameters
from projection_certificates import check, inequalities, replay, values
from residual_count import arithmetic


def occupied_slot_bounds(resources, anchor, occupied):
    by_kind = {(kind, param): j for j, (kind, param, _) in enumerate(resources)}
    one = by_kind["once", (anchor,)]
    two = by_kind["twice", (anchor,)]
    pair_limit = 30 - 5 * occupied + occupied**2 // 4
    return [([(one, 1)], occupied), ([(one, -1)], -occupied), ([(two, 1)], pair_limit)]


def replay_tree(z, rows, resources, constraints, proof, tally, used=()):
    if "children" in proof:
        anchor = proof["anchor"]
        assert anchor not in used and ("once", (anchor,), 6) in resources
        assert len(proof["children"]) == 7
        tally["splits"] += 1
        for occupied, child in enumerate(proof["children"]):
            added = occupied_slot_bounds(resources, anchor, occupied)
            replay_tree(z, rows, resources, constraints + added, child, tally, (*used, anchor))
        return
    weights = proof["weights"]
    assert all(type(i) is int and type(w) is int for i, w in weights)
    budgets = [budget for _, budget in constraints]
    result = check(z, len(rows), values(rows, constraints), budgets, weights)
    assert result == (proof["minimum"], proof["budget"])
    tally["leaves"] += 1


def replay_checkpoint(previous, checkpoint):
    replay(previous)
    census = json.loads(Path(__file__).with_name("profile_census.json").read_text())
    profiles = {tuple(p) for p in census["profiles"]}
    screened = {tuple(p) for p in census["anchor_screen_survivors"]}
    assert screened <= profiles
    covered = defaultdict(set, ((tuple(r["profile"]), {p["edges"] for p in r["proved"]})
                                for r in previous))
    tally = Counter()
    for record in checkpoint:
        profile = tuple(record["profile"])
        assert profile in screened
        _, remaining = arithmetic(profile)
        e = record["edges"]
        assert e in remaining and e not in covered[profile]
        z, resources, patterns = rows_and_bounds(profile, support_subsets=True)
        rows = list(patterns)
        constraints = inequalities(profile, e, z, resources, rows, lone_linear=True)
        replay_tree(z, rows, resources, constraints, record["proof"], tally)
        covered[profile].add(e)
        tally["new_edge_counts"] += 1
    assert covered.keys() <= screened
    remaining = {p: set(arithmetic(p)[1]) for p in screened}
    tally["total_profiles_with_row_certificates"] = sum(
        bool(remaining[p]) and remaining[p] <= edges for p, edges in covered.items())
    tally["unresolved_edge_counts_in_certificate_profiles"] = sum(
        len(remaining[p] - edges) for p, edges in covered.items())
    open_profiles = {p for p, counts in remaining.items()
                     if counts - covered.get(p, set())}
    tally["total_excluded_profiles"] = len(profiles) - len(open_profiles)
    tally["open_profiles"] = len(open_profiles)
    return tally


class CLP:
    """Floating-point certificate search. Exact checking is done by the caller."""

    def __init__(self, path):
        library = find_library("Clp")
        if library is None:
            raise RuntimeError("Install the CLP shared library to generate certificates")
        self.path = path
        self.lib = c.CDLL(library)
        for name, result, args in (
            ("newModel", c.c_void_p, []),
            ("deleteModel", None, [c.c_void_p]),
            ("setLogLevel", None, [c.c_void_p, c.c_int]),
            ("readMps", c.c_int, [c.c_void_p, c.c_char_p, c.c_int, c.c_int]),
            ("initialSolve", c.c_int, [c.c_void_p]),
            ("status", c.c_int, [c.c_void_p]),
            ("primalColumnSolution", c.POINTER(c.c_double), [c.c_void_p]),
            ("numberColumns", c.c_int, [c.c_void_p]),
            ("setMaximumSeconds", None, [c.c_void_p, c.c_double]),
        ):
            function = getattr(self.lib, f"Clp_{name}")
            function.restype, function.argtypes = result, args

    def estimate(self, z, costs, budgets):
        # Standard MPS format with nonnegative columns and one row per pattern.
        size = len(costs[0])
        with self.path.open("w") as out:
            print("NAME          WEIGHTS\nROWS\n N  COST", file=out)
            for j in range(size):
                print(f" G  R{j}", file=out)
            print("COLUMNS", file=out)
            for i, (column, budget) in enumerate(zip(costs, budgets)):
                print(f"    W{i:<7}  COST                 1", file=out)
                for j, cost in enumerate(column):
                    coefficient = z * cost - budget
                    if coefficient:
                        print(f"    W{i:<7}  R{j:<7}  {coefficient:>12}", file=out)
            print("RHS", file=out)
            for j in range(size):
                print(f"    RHS1      R{j:<7}  {1:>12}", file=out)
            print("ENDATA", file=out)
        model = self.lib.Clp_newModel()
        try:
            self.lib.Clp_setLogLevel(model, 0)
            assert self.lib.Clp_readMps(model, bytes(self.path), 0, 0) == 0
            assert self.lib.Clp_numberColumns(model) == len(costs)
            self.lib.Clp_setMaximumSeconds(model, 2.0)
            self.lib.Clp_initialSolve(model)
            if self.lib.Clp_status(model) == 0:
                return self.lib.Clp_primalColumnSolution(model)[:len(costs)]
            return None
        finally:
            self.lib.Clp_deleteModel(model)

    def find_weights(self, z, rows, constraints):
        costs = values(rows, constraints)
        budgets = [budget for _, budget in constraints]
        estimate = self.estimate(z, costs, budgets)
        if estimate is None:
            return None
        for scale in (10**4, 10**7, 10**10):
            integers = [(i, round(value * scale)) for i, value in enumerate(estimate)]
            integers = [(i, w) for i, w in integers if w > 0]
            if not integers:
                continue
            divisor = gcd(*(w for _, w in integers))
            weights = [(i, w // divisor) for i, w in integers]
            try:
                minimum, budget = check(z, len(rows), costs, budgets, weights)
            except AssertionError:
                continue
            return {"weights": weights, "minimum": minimum, "budget": budget}
        return None


def find_tree(solver, z, rows, resources, constraints, anchors):
    proof = solver.find_weights(z, rows, constraints)
    if proof is not None or not anchors:
        return proof
    anchor, *remaining = anchors
    children = []
    for occupied in range(7):
        added = occupied_slot_bounds(resources, anchor, occupied)
        child = find_tree(solver, z, rows, resources, constraints + added, remaining)
        if child is None:
            return None
        children.append(child)
    return {"anchor": anchor, "children": children}


def generate(previous, reports):
    covered = {tuple(record["profile"]): {p["edges"] for p in record["proved"]}
               for record in previous}
    checkpoint = []
    with TemporaryDirectory(prefix="k4-support-certs-") as temp:
        solver = CLP(Path(temp) / "weights.mps")
        for record in reports:
            if record["status"] != "unsat":
                continue
            profile = tuple(record["profile"])
            _, remaining = arithmetic(profile)
            z, resources, patterns = rows_and_bounds(profile, support_subsets=True)
            rows = list(patterns)
            _, b, _, _, _ = parameters(profile)
            anchors = [i for i in ANCHORS if b[i] == 6][:2]
            for e in remaining:
                if e in covered.get(profile, ()):
                    continue
                constraints = inequalities(profile, e, z, resources, rows, lone_linear=True)
                proof = find_tree(solver, z, rows, resources, constraints, anchors)
                if proof is not None:
                    checkpoint.append({"profile": profile, "edges": e, "proof": proof})
    return checkpoint


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--generate", action="store_true")
    parser.add_argument("--baseline", type=Path,
                        default=Path(__file__).with_name("profile_weighted_certificate.json"))
    args = parser.parse_args()
    previous = json.loads(args.baseline.read_text())
    if args.generate:
        reports = [json.loads(line) for line in args.input.read_text().splitlines()]
        checkpoint = generate(previous, reports)
        replay_checkpoint(previous, checkpoint)
        for proof in checkpoint:
            print(json.dumps(proof))
    else:
        checkpoint = [json.loads(line) for line in args.input.read_text().splitlines()]
        print(dict(replay_checkpoint(previous, checkpoint)))


if __name__ == "__main__":
    main()
