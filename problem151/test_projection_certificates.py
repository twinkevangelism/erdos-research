"""Regression tests for the exact weighted projection checker."""

import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from projection_certificates import check, replay

CORPUS = Path(__file__).with_name("profile_weighted_certificate.json")


class ProjectionCertificateTests(unittest.TestCase):
    def test_roundoff_cannot_prove_equality(self):
        # 13 * (7 * 0.1) rounds above 91 * 0.1, although 13 * 7 = 91.
        with self.assertRaises(AssertionError):
            check(13, 2, [[7, 8]], [91], [[0, 0.1]])

    def test_indices_and_weights_are_exact(self):
        # Both rows would give a strict bound with any positive integer weight.
        for weights in ([], [[0]], [[0, 1], [0, 2]], [[-1, 1]], [[2, 1]],
                        [[False, 1]], [[True, 1]], [[0.0, 1]],
                        [[0, False]], [[0, True]], [[0, 1.0]],
                        [[0, 0]], [[0, -1]]):
            with self.subTest(weights=weights), self.assertRaises(AssertionError):
                check(13, 2, [[7, 8], [8, 7]], [90, 90], weights)

    def test_exact_operands_and_complete_rows(self):
        for args in ((13.0, 2, [[7, 8]], [90]), (13, True, [[7]], [90]),
                     (13, 2, [[7.0, 8]], [90]), (13, 2, [[7, 8]], [90.0]),
                     (13, 1, [[7, 1]], [90]), (13, 2, [[7, 8]], [])):
            with self.subTest(args=args), self.assertRaises(AssertionError):
                check(*args, [[0, 1]])

    def test_strict_minimum_over_all_patterns(self):
        for budget in (91, 92):
            with self.subTest(budget=budget), self.assertRaises(AssertionError):
                check(13, 2, [[8, 7]], [budget], [[0, 1]])
        self.assertEqual(check(13, 2, [[8, 7]], [90], [[0, 1]]), (7, 90))

    def test_exact_large_signed_sum(self):
        # The strict margin is one, even beyond floating-point precision.
        w = 2**80
        self.assertEqual(check(1, 2, [[1, 2], [-3, -5]], [1, -4], [(0, w), (1, 1)]),
                         (w - 3, w - 4))

    def test_original_integer_corpus(self):
        reports = json.loads(CORPUS.read_text())
        checkpoint = CORPUS.with_name("profile_rows.jsonl")
        rows = map(json.loads, checkpoint.read_text().splitlines())
        expected = [tuple(r["profile"]) for r in rows if r["status"] == "unsat"]
        self.assertEqual(len(set(expected)), 14)
        self.assertCountEqual([tuple(r["profile"]) for r in reports], expected)
        self.assertEqual(replay(reports), {
            "verified_edge_counts": 27, "excluded_profiles": 9,
            "unresolved_edge_counts": 9, "unresolved_profiles": 5,
        })

    def test_duplicate_profile_preserving_totals(self):
        reports = json.loads(CORPUS.read_text())
        self.assertEqual(replay(reports[:1])["excluded_profiles"], 1)
        reports[2] = reports[0]  # Both rows prove one edge count with none pending.
        with self.assertRaisesRegex(AssertionError, "duplicate projection profile"):
            replay(reports)

    def test_empty_replay_cli(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "empty.json"
            path.write_text("[]")
            script = CORPUS.with_name("projection_certificates.py")
            result = subprocess.run([sys.executable, "-BOO", script, "--replay", path],
                                    text=True, capture_output=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("nonempty list", result.stderr)

    def test_tampered_replay(self):
        for field in ("weights", "minimum", "budget", "edges", "coverage", "profile"):
            row = json.loads(CORPUS.read_text())[0]
            proof = row["proved"][0]
            if field == "weights":
                proof["weights"][0][1] = 1.0
            elif field == "coverage":
                row["unresolved"].append(proof["edges"])
            elif field == "profile":
                row["profile"][0] = float(row["profile"][0])
            elif field == "budget":
                proof["budget"] -= 1
            else:
                proof[field] = float(proof[field])
            with self.subTest(field=field), self.assertRaises(AssertionError):
                replay([row])


if __name__ == "__main__":
    unittest.main()
