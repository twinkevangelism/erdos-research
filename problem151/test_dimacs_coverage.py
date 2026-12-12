"""Regression tests for the calibration CSV and threshold replay, without Z3."""

import csv
from io import StringIO
import unittest

if __package__:
    from .check_dimacs import read_calibration, replay
else:
    from check_dimacs import read_calibration, replay


HEADER = "n,edge_mask,beta\n"
# Synthetic beta=n values test the replay loop with an always-SAT decision stub.
ROWS = [f"{n},{mask},{n}\n" for n, count in enumerate((1, 2, 8, 64, 1024), 1)
        for mask in range(count)]


def parse(rows):
    return read_calibration(StringIO(HEADER + "".join(rows)))


class CalibrationTests(unittest.TestCase):
    def test_complete_reordered_input_replays_each_threshold_once(self):
        graphs = parse(reversed(ROWS))
        self.assertEqual(len(graphs), 1099)
        calls = set()

        def decide(n, k, edges):
            self.assertTrue(1 <= k <= n)
            self.assertNotIn((n, k, edges), calls)
            calls.add((n, k, edges))
            return True

        self.assertEqual(replay(graphs, decide), 5405)
        self.assertEqual(len(calls), 5405)

    def test_repeated_edgeless_graphs_preserve_both_totals(self):
        repeated = [f"{row[0]},0,{row[0]}\n" for row in ROWS]
        self.assertEqual(len(repeated), 1099)
        self.assertEqual(sum(int(row[0]) for row in repeated), 5405)
        with self.assertRaisesRegex(ValueError, "duplicate graph"):
            parse(repeated)

    def test_one_duplicate_replaces_another_mask(self):
        with self.assertRaisesRegex(ValueError, r"duplicate graph \(5, 1022\)"):
            parse(ROWS[:-1] + ["5,1022,4\n"])

    def test_missing_graph(self):
        with self.assertRaisesRegex(ValueError, r"missing graph \(5, 1023\)"):
            parse(ROWS[:-1])
        with self.assertRaisesRegex(ValueError, "1099 missing"):
            parse([])

    def test_out_of_range(self):
        for row in ("0,0,0", "6,0,1", "1,1,1", "4,64,1", "5,1024,1", "1,0,0", "1,0,2"):
            with self.subTest(row=row), self.assertRaisesRegex(ValueError, "out of range"):
                parse([row + "\n"] + ROWS[1:])

    def test_bad_header(self):
        for header in ("", "n,edge_mask", "n,beta,edge_mask", "n,edge_mask,beta,beta"):
            with self.subTest(header=header), self.assertRaisesRegex(ValueError, "header"):
                read_calibration(StringIO(header + "\n" + "".join(ROWS)))

    def test_malformed_row(self):
        for row in ("", "1,0", "1,0,1,", "1,,1", "n,0,1", "1,-1,1", "1,0,1.0", "1,0_0,1"):
            with self.subTest(row=row), self.assertRaisesRegex(ValueError, "three unsigned"):
                parse([row + "\n"] + ROWS[1:])
        with self.assertRaises(csv.Error):
            parse(['1,0,"1\n'])

    def test_disagreement_is_fatal(self):
        graphs = parse(ROWS)
        graphs[2, 0] = 1
        with self.assertRaisesRegex(ValueError, "mismatch: n=2 edge_mask=0 k=2 beta=1"):
            replay(graphs, lambda n, k, edges: True)


if __name__ == "__main__":
    unittest.main()
