"""Run with python3 -O test_checker.py. No external dependencies."""

from itertools import combinations
import json
from math import comb
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import checker


def progressions(n):
    """Build every AP by start and step, independently of the gap test."""
    result = set()
    for start in range(1, n + 1):
        for step in range(1, n + 1):
            mask = 0
            for x in range(start, n + 1, step):
                mask |= 1 << (x - 1)
                result.add(mask)
    return result


class DefinitionTests(unittest.TestCase):
    def test_gap_test(self):
        for n in range(1, 14):
            actual = {m for m in range(1 << n) if checker.is_ap(checker.points(m))}
            self.assertSetEqual(actual, progressions(n))

    def test_literal_powerset(self):
        # Exhaust every family (including inadmissible ones) through n=4.
        for n in range(1, 5):
            aps = progressions(n)
            counts = []
            for k in range(1 << n):
                counts.append(sum(
                    all((a & b) in aps for a, b in combinations(family, 2))
                    for family in combinations(range(1, 1 << n), k)
                ))
            while not counts[-1]:
                counts.pop()
            self.assertEqual(checker.brute_force(n)["counts_by_size"], counts)

    def test_small_optima(self):
        for n, expected in enumerate((1, 2, 4, 7, 12, 17), 1):
            result = checker.brute_force(n)
            self.assertEqual(result["maximum"], expected)
            self.assertEqual(result["counts_by_size"][-1], (1, 2, 4, 14, 1, 2)[n-1])
            checker.verify_witness(result["witness"], n, expected)

    def test_graph_by_intersection_multiplicities(self):
        for n in range(1, 14):
            graph = checker.graph_counts(n)
            aps = progressions(n)
            # Fixed nonempty intersection: each other point is left, right
            # or absent. Remove the diagonal pair and divide by two.
            edges = sum((3 ** (n - s.bit_count()) - 1) // 2 for s in aps)
            # Remove pairs with at least one empty member before halving.
            disjoint = (3 ** n - 2 * 2 ** n + 1) // 2
            total = comb(2 ** n - 1, 2)
            self.assertEqual(graph["vertices"], 2 ** n - 1)
            self.assertEqual(graph["edges"], edges)
            self.assertEqual(graph["disjoint"], disjoint)
            self.assertEqual(graph["nonempty_non_ap"], total - edges - disjoint)
            self.assertEqual(graph["ap_counts_by_length"],
                             [sum(s.bit_count() == k for s in aps)
                              for k in range(1, n + 1)])

    def test_no_self_pair_and_no_common_point_required(self):
        # 11 = {1,2,4} need not itself be an AP.
        checker.verify_witness({"n": 4, "size": 1, "masks": [11]}, 4, 1)
        checker.verify_witness({"n": 4, "size": 2, "masks": [11, 6]}, 4, 2)
        checker.verify_witness({"n": 3, "size": 3, "masks": [5, 6, 3]}, 3, 3)

    def test_large_valid_family(self):
        masks = [m for m in range(1, 1 << 13) if m & 1 and m.bit_count() <= 3]
        result = checker.verify_witness({"n": 13, "size": 79, "masks": masks}, 13, 79)
        self.assertEqual(result["pairs_checked"], comb(79, 2))


class MalformedTests(unittest.TestCase):
    def test_bad_witnesses(self):
        good = {"n": 4, "size": 2, "masks": [1, 3]}
        bad = [
            None, [], {}, 4, {"n": 4, "size": 2},
            dict(good, extra=5), dict(good, n=5), dict(good, size=1),
            dict(good, n=4.0), dict(good, size=2.0),
            dict(good, n="4"), dict(good, size="2"),
        ]
        for masks in (None, {}, "13", [], [1], [1, 3, 5],
                      [0, 3], [-1, 3], [1, 17], [1, 1],
                      [True, 3], [1.0, 3], ["1", 3], [None, 3], [[1], 3],
                      [1, 2], [11, 15]):
            bad.append(dict(good, masks=masks))
        for obj in bad:
            with self.subTest(obj=obj), self.assertRaises(ValueError):
                checker.verify_witness(obj, 4, 2)

    def test_boolean_metadata_and_invalid_expectations(self):
        good = {"n": 1, "size": 1, "masks": [1]}
        for key in ("n", "size"):
            with self.subTest(key=key), self.assertRaises(ValueError):
                checker.verify_witness(dict(good, **{key: True}), 1, 1)
        for n, size in ((True, 1), (1, True), (1.0, 1), (1, 1.0), (0, 1), (1, 0)):
            with self.subTest(n=n, size=size), self.assertRaises(ValueError):
                checker.verify_witness(good, n, size)

    def test_late_bad_pair(self):
        # Both sets meet {1}, but their mutual intersection has unequal gaps.
        bad = {"n": 5, "size": 3, "masks": [1, 15, 27]}
        with self.assertRaisesRegex(ValueError, r"intersect in \[1, 2, 4\]"):
            checker.verify_witness(bad, 5, 3)

    def test_cli_optimized(self):
        script = Path(checker.__file__).resolve()
        with tempfile.TemporaryDirectory(dir=script.parent) as tmp:
            filename = Path(tmp) / "witness.json"

            def invoke(data, flags=("--n", "4", "--size", "2")):
                filename.write_bytes(data)
                return subprocess.run(
                    [sys.executable, "-O", str(script), "witness", str(filename), *flags],
                    capture_output=True, text=True, check=False,
                )

            valid = b'{"n":4,"size":2,"masks":[11,6]}'
            proc = invoke(valid)
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertEqual(json.loads(proc.stdout)["pairs_checked"], 1)
            for data in (
                b'', b'\xff', valid + b'{}', b'{"n":4,"n":4,"size":2,"masks":[11,6]}',
                b'{"n":4,"size":2,"masks":[NaN,6]}',
                b'{"n":4,"size":2,"masks":[11,15]}',
                b'{"n":4,"size":2,"masks":[1,2]}',
                b'{"n":4,"size":2,"masks":[1,1]}',
            ):
                proc = invoke(data)
                self.assertEqual(proc.returncode, 1, data)
                self.assertIn("ERROR:", proc.stderr)
            for flags in (("--n", "4"), ("--size", "2"), ("--n", "5", "--size", "2"),
                          ("--n", "4", "--size", "3")):
                self.assertNotEqual(invoke(valid, flags).returncode, 0, flags)


if __name__ == "__main__":
    unittest.main()
