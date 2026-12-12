"""Run from the root with python3 problem151/order50/test_swap_cap.py."""

from itertools import combinations_with_replacement
import unittest

from swaps import old_zero_cap


class SwapCap(unittest.TestCase):
    def test_invisible_singleton(self):
        # x sees the three retained anchors plus a zero and a neighbor
        # attached only to the omitted anchor. Both yield new trace {x}.
        self.assertEqual(old_zero_cap(6, [], (0, 0, 0)), 2)

    def test_neighborhoods(self):
        # Retain low three bits. A neighbor meeting all three would form K5.
        # Enumerate multisets of up to five old traces, including repetitions.
        traces = [m for m in range(16) if m & 7 != 7]
        for size in range(6):
            for neighbors in combinations_with_replacement(traces, size):
                assigned = [m for m in neighbors if (m & 7).bit_count() >= 2]
                pairs = [sum(m & 7 == bit for m in neighbors) for bit in (1, 2, 4)]
                cap = old_zero_cap(8-size, assigned, pairs)
                self.assertEqual(cap, neighbors.count(0) + neighbors.count(8))
                for bit in (1, 2, 4):
                    degree = sum(bool(m & bit) for m in neighbors)
                    self.assertLessEqual(cap + degree, size)


if __name__ == '__main__':
    unittest.main()
