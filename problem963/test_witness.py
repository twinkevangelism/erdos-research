"""Run from the repository root with python3 -BOO -m unittest problem963.test_witness."""

from itertools import combinations, product
import unittest

from problem963.check_witness import dissociated, verify


def span(anchor):
    return {sum(c*x for c, x in zip(signs, anchor))
            for signs in product((-1, 0, 1), repeat=len(anchor))}


class WitnessTests(unittest.TestCase):
    def test_boundary(self):
        self.assertEqual(verify((1, 2, 4, 8, 64, 65, 72), 7, 72), 7)
        # All six-set sums are distinct, even though the total exceeds 384.
        with self.assertRaisesRegex(ValueError, "dissociated six-set"):
            verify((59, 65, 68, 70, 71, 72), 6, 72)

    def test_invalid_input(self):
        for last in (0, 1, 73, True, 65.0):
            with self.subTest(last=last), self.assertRaises(ValueError):
                verify((1, 2, 3, 4, 5, last), 6, 72)
        with self.assertRaises(ValueError):
            verify(range(1, 25), 25, 72)

    def test_signs(self):
        for signs in product((-1, 1), repeat=6):
            for six in ((59, 65, 68, 70, 71, 72), (1, 2, 4, 8, 64, 65)):
                signed = [c*x for c, x in zip(signs, six)]
                self.assertEqual(dissociated(signed), dissociated(six))
        self.assertFalse(dissociated((-72, 72)))

    def test_extension(self):
        for anchor in ((1, 2, 4, 8, 64), (2, 4, 8, 16, 72)):
            self.assertTrue(dissociated(anchor))
            sums = span(anchor)
            for x in range(1, 73):
                if x not in anchor:
                    self.assertEqual(dissociated((*anchor, x)), x not in sums)
                    if x % 2 and all(a % 2 == 0 for a in anchor):
                        self.assertTrue(dissociated((*anchor, x)))

    def test_odd_pairs(self):
        # 69 + 71 = 140 is represented by the second anchor, but 71 - 69 is not.
        for anchor in ((2, 4, 8, 16), (4, 8, 56, 72)):
            self.assertTrue(dissociated(anchor))
            sums = span(anchor)
            for x, y in combinations(range(1, 73, 2), 2):
                self.assertEqual(dissociated((*anchor, x, y)),
                                 x+y not in sums and y-x not in sums)
