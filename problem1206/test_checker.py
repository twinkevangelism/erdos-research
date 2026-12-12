#!/usr/bin/env python3
"""Exhaustive oracle and adversarial certificate checks. No solver imports.

Run with --controls DIR to require all 136 solver certificates through N=16.
"""
import argparse
import copy
import csv
import gzip
import itertools
import json
import sys
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path
from unittest.mock import patch

if __package__:
    from . import checker
else:
    import checker


CONTROLS = None
E1, E2 = [1, 9, 10, 12], [2, 9, 15, 16]


def enumerate_subsets(n):
    """Literal powerset enumeration, without collision supports or pruning."""
    best = [Fraction(0)] * (n + 1)
    ratios = [[Fraction(k, m) for k in range(m + 1)] for m in range(1, n + 1)]
    feasible = 0
    for bits in itertools.product((0, 1), repeat=n):
        cubes = [v*v*v for v, bit in enumerate(bits, 1) if bit]
        sums = [x+y for i, x in enumerate(cubes) for y in cubes[:i+1]]
        if len(set(sums)) != len(sums):
            continue
        feasible += 1
        counts = list(itertools.accumulate(bits))
        worst = Fraction(1)
        for i in reversed(range(n)):
            worst = min(worst, ratios[i][counts[i]])
            best[i+1] = max(best[i+1], worst)
    return feasible, best


def extend(family, edges, latest):
    """Update all minimal hitting sets of size at most nine after one new edge.

    A new minimal cover contains an old minimal cover O. If O already
    meets the new edge, equality is forced. Otherwise the new cover is
    O plus exactly one member of that edge. Keep it iff every member is
    uniquely needed on some processed edge. Sets of size >9 cannot be
    subsets of any wanted cover, so the cutoff is preserved inductively.
    """
    for old in family:
        if old & latest:
            yield old
        elif len(old) < 9:
            for v in latest:
                enlarged = old | {v}
                necessary = set()
                for edge in edges:
                    hit = enlarged & edge
                    if len(hit) == 1:
                        necessary.update(hit)
                if necessary == enlarged:
                    yield enlarged


def prefix_score(omitted):
    # Between consecutive omissions the density can only increase.
    count = sum(x <= 12 for x in omitted)
    worst = Fraction(count, 12)
    for v in sorted(omitted):
        if v > 12:
            count += 1
            worst = max(worst, Fraction(count, v))
    return 1 - worst


def simultaneous_audit():
    """Grow the interval and update the family, independently of certificates."""
    pairs, edges = {}, []
    family = {frozenset()}
    separate = Fraction(1)
    for n in range(1, 65):
        for x in range(1, n+1):
            total = x*x*x + n*n*n
            pair = frozenset((x, n))
            for other in pairs.get(total, ()):
                latest = other | pair
                edges.append(latest)
                family = set(extend(family, edges, latest))
            pairs.setdefault(total, []).append(pair)
        if n < 12:
            continue
        endpoint = Fraction(n - min(map(len, family)), n)
        separate = min(endpoint, separate)
        simultaneous = max(map(prefix_score, family))
        yield n, len(edges), len(family), endpoint, separate, simultaneous


def cert():
    # D(1,16) = 8/9. Omitting 9 fails the next threshold at 9. Keeping
    # 9 requires two other omissions where the prefix at 16 allows one.
    return {"M": 1, "N": 16, "optimum": [8, 9], "next": [9, 10],
            "witness": [i for i in range(1, 17) if i != 9],
            "proof": {"vertex": 9, "omit": {"prefix": 9, "packing": []},
                      "keep": {"weights": [[E1.copy(), 1], [E2.copy(), 1]],
                               "budgets": [[16, 1]]}}}


def edge_proof():
    return {"edge": E1.copy(), "children": [
        {"prefix": 9, "packing": []}, {"prefix": 9, "packing": []},
        {"prefix": 16, "packing": [E2.copy()]}, {"prefix": 16, "packing": [E2.copy()]}]}


class Controls(unittest.TestCase):
    def test_short_gap_argument(self):
        # Check the data used in the short proof independently of the search.
        observed = {}
        for b in range(1, 52):
            for a in range(1, b+1):
                observed.setdefault(a**3+b**3, []).append((a, b))
        groups = sorted((s, pairs) for s, pairs in observed.items() if len(pairs) > 1)
        self.assertEqual(len(groups), 13)
        for s, pairs in groups:
            print("collision", s, pairs)
        for start, n, omitted, value in [
                (12, 31, [9, 24], Fraction(11, 12)),
                (12, 33, [9, 24, 32], Fraction(29, 32)),
                (12, 38, [9, 24, 30, 34], Fraction(15, 17)),
                (12, 50, [9, 24, 30, 33, 39, 48], Fraction(34, 39)),
                (12, 51, [9, 24, 30, 33, 39, 48, 51], Fraction(44, 51)),
                (51, 51, [9, 18, 27, 33, 36, 51], Fraction(15, 17))]:
            chosen = [x for x in range(1, n+1) if x not in omitted]
            self.assertEqual(checker.check_witness(chosen, start, n), value)
            print(f"M={start} N={n} omitted={omitted} witness minimum={value}")

    def test_pairs(self):
        self.assertEqual(1**3 + 12**3, 1729)
        self.assertEqual(9**3 + 10**3, 1729)
        self.assertTrue(checker.collision(tuple(E1)))
        self.assertFalse(checker.collision((1, 9, 10, 11)))
        with self.assertRaisesRegex(ValueError, "1729"):
            checker.check_witness(E1, 12, 12)
        # Observe the actual lower check to ensure it includes the diagonal.
        observed = []

        def observe(values, r):
            for pair in itertools.combinations_with_replacement(values, r):
                observed.append(pair)
                yield pair

        with patch.object(checker, "combinations_with_replacement", observe):
            checker.check_witness([1, 2, 3], 1, 3)
        self.assertEqual(observed, [(1, 1), (1, 2), (1, 3), (2, 2), (2, 3), (3, 3)])

    def test_separation(self):
        print("N edges minimal_covers_up_to_9 endpoint min_separate simultaneous")
        gaps = []
        # Compute independently before opening the table to be audited.
        actual = list(simultaneous_audit())
        self.assertEqual([row[0] for row in actual], list(range(12, 65)))
        with Path(__file__).with_name("results.csv").open(encoding="utf-8") as f:
            table = {int(row["N"]): row for row in csv.DictReader(f)}
        for n, edges, size, endpoint, separate, simultaneous in actual:
            self.assertEqual(Fraction(table[n]["simultaneous"]), simultaneous)
            self.assertEqual(Fraction(table[n]["separate_minimum"]), separate)
            print(n, edges, size, endpoint, separate, simultaneous)
            # Even the endpoint alone precludes >=10 omissions for any
            # optimizer of either objective. Thus the cutoff loses nothing.
            self.assertGreater(simultaneous, Fraction(n-10, n))
            self.assertLessEqual(simultaneous, separate)
            if simultaneous < separate:
                gaps.append(n)
            if n == 51:
                self.assertEqual((separate, simultaneous), (Fraction(34, 39), Fraction(44, 51)))
            if n == 64:
                self.assertEqual(simultaneous, Fraction(17, 20))
        self.assertEqual(gaps, list(range(51, 60)))

    def test_every_start(self):
        total = 0
        for n in range(1, 17):
            feasible, best = enumerate_subsets(n)
            expected_count = 2**n if n < 12 else 2**n - 2**(n-4)
            self.assertEqual(feasible, 57856 if n == 16 else expected_count)
            print(f"N={n} subsets={2**n} valid={feasible} M=1..{n} optima="
                  + ",".join(map(str, best[1:])), flush=True)
            for m in range(1, n+1):
                with self.subTest(M=m, N=n):
                    t = max(m, 9 if n == 16 else 12)
                    expected = Fraction(1) if n < 12 else Fraction(t-1, t)
                    self.assertEqual(best[m], expected)
                    if CONTROLS is not None:
                        path = CONTROLS / f"M{m}_N{n}.json"
                        checked = checker.check_file(path, m, n)
                        self.assertEqual(checked.optimum, best[m])
                        total += 1
        if CONTROLS is not None:
            self.assertEqual(total, 136)
            print(f"Matched {total} solver certificates against all 131070 subsets.", flush=True)


class CertificateTests(unittest.TestCase):
    def test_plateaus(self):
        scratch = Path(__file__).parent / ".scratch"
        scratch.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=scratch, prefix="checker-tests-") as directory:
            root = Path(directory)
            path = root / "plateaus.json"
            lo, hi = root / "M12_N12.json", root / "M12_N16.json.gz"
            row = {"M": 12, "first": 12, "last": 16, "optimum": [11, 12],
                   "witness": cert()["witness"]}
            proof = {"prefix": 12, "packing": [E1]}
            first = {"M": 12, "N": 12, "next": [1, 1], "optimum": [11, 12],
                     "proof": proof, "witness": list(range(1, 12))}
            last = dict(first, N=16, witness=row["witness"], next=[12, 13])
            path.write_text(json.dumps([row]))
            lo.write_text(json.dumps(first))
            hi.write_bytes(gzip.compress(json.dumps(last).encode()))
            self.assertEqual(checker.check_plateaus(path, 12, 16),
                             dict.fromkeys(range(12, 17), Fraction(11, 12)))
            extra = root / "M12_N13.json"
            extra.write_text(json.dumps(first))
            with self.assertRaises(ValueError):
                checker.check_plateaus(path, 12, 16)
            extra.unlink()
            for bad in [
                [], [dict(row, first=13)], [dict(row, last=17)], [dict(row, M=13)],
                [dict(row, witness=list(range(1, 17)))], [row, row],
                [dict(row, last=14, witness=list(range(1, 12))+[13, 14]), dict(row, first=15)],
            ]:
                path.write_text(json.dumps(bad))
                with self.subTest(bad=bad), self.assertRaises(ValueError):
                    checker.check_plateaus(path, 12, 16)
            path.write_text(json.dumps([row]))
            with self.assertRaises(ValueError):
                checker.check_plateaus(path, 12, 17)
            hi.write_bytes(gzip.compress(json.dumps(first).encode()))
            with self.assertRaises(ValueError):
                checker.check_plateaus(path, 12, 16)
            hi.unlink()
            with self.assertRaises(ValueError):
                checker.check_plateaus(path, 12, 16)

    def test_positive(self):
        self.assertEqual(checker.check(cert(), 1, 16).weighted, 1)
        self.assertEqual(checker.check(dict(cert(), proof=edge_proof())).packings, 4)
        self.assertEqual(checker.check({"M": 1, "N": 1, "optimum": [1, 1],
                                        "next": None, "witness": [1], "proof": None}).size, 1)

    def test_external_bounds_and_duplicates(self):
        for m, n in [(2, 16), (1, 17)]:
            with self.assertRaises(ValueError):
                checker.check(cert(), m, n)
        with self.assertRaises(ValueError):
            json.loads('{"node":{"x":1,"x":1}}', object_pairs_hook=checker.unique_object)
        with patch.object(Path, "read_text", return_value=json.dumps(cert())):
            with self.assertRaises(ValueError):
                checker.check_file(Path("M1_N15.json"))

    def test_header_and_witness_mutations(self):
        for field, value in [
            ("extra", None), ("M", 0), ("M", True), ("M", 17), ("N", 16.0),
            ("optimum", [16, 18]), ("optimum", [8, 0]), ("optimum", [8.0, 9]),
            ("optimum", [15, 16]), ("next", [10, 11]), ("next", [1, 1]),
            ("next", None), ("witness", list(range(1, 17))), ("witness", [0]),
            ("witness", [17]), ("witness", [1, 1]), ("witness", [2, 1]),
            ("witness", [True] + cert()["witness"][1:]), ("proof", None),
        ]:
            with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                checker.check(dict(cert(), **{field: value}))

    def test_branch_mutations(self):
        tree = edge_proof()
        for bad in [
            dict(tree, edge=[1, 9, 10, 11]), dict(tree, edge=[1, 9, 9, 12]),
            dict(tree, children=tree["children"][:-1]),
            dict(tree, children=tree["children"][::-1]),
            dict(tree, children=tree["children"]*2),
            dict(tree, extra=0), dict(tree, edge=[1, 9, 10, 17]),
            dict(cert()["proof"], keep=cert()["proof"]),
            dict(cert()["proof"], vertex=True), dict(cert()["proof"], vertex=17),
            {"vertex": 9, "omit": tree},
        ]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                checker.check(dict(cert(), proof=bad))

    def test_packing_mutations(self):
        for bad in [
            {"prefix": 8, "packing": []},  # omission at 9 is too late
            {"prefix": 9, "packing": [E1]},  # edge reaches beyond prefix
            {"prefix": 16, "packing": [E1]},  # equality in budget
            {"prefix": 16, "packing": [E1, E2]},  # shared vertex
            {"prefix": 17, "packing": []}, {"prefix": True, "packing": []},
        ]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                checker.check(dict(cert(), proof=bad))
        tree = edge_proof()
        tree["children"][2]["packing"] = [E1]  # 10 was already omitted
        with self.assertRaisesRegex(ValueError, "already hit"):
            checker.check(dict(cert(), proof=tree))

    def test_weight_mutations(self):
        leaf = cert()["proof"]["keep"]
        for bad in [
            dict(leaf, budgets=[[16, 2]]), dict(leaf, budgets=[[16, 0]]),
            dict(leaf, budgets=[[16, -1]]), dict(leaf, budgets=[[16, True]]),
            dict(leaf, budgets=[[16, 1], [16, 1]]), dict(leaf, budgets=[[17, 1]]),
            dict(leaf, weights=[[E1, 1]]), dict(leaf, weights=[[E1, 1], [E2, 0]]),
            dict(leaf, weights=[[E1, 1], [E2, 1.0]]),
            dict(leaf, weights=[[E1, 1], [E2, 1], [E1, 1]]),
            dict(leaf, weights=[[[1, 9, 10, 11], 1], [E2, 1]]),
        ]:
            trial = cert()
            trial["proof"]["keep"] = bad
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                checker.check(trial)
        # Without the keep assignment the common 9 is free, so its
        # coefficient contributes one to the upper bound.
        with self.assertRaisesRegex(ValueError, "contradiction"):
            checker.check(dict(cert(), proof=leaf))
        trial = cert()
        trial["proof"]["omit"] = copy.deepcopy(leaf)
        with self.assertRaisesRegex(ValueError, "already hit"):
            checker.check(trial)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--controls", type=Path)
    options, other = parser.parse_known_args()
    CONTROLS = options.controls
    unittest.main(argv=[sys.argv[0], *other])
