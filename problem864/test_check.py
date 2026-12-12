"""Definition controls and certificate rejection tests. Run with python3 -O."""

import io
import unittest
from contextlib import redirect_stdout

if __package__:
    from .check import audit, classify, compare_bound
else:
    from check import audit, classify, compare_bound


# Every mask at N <= 3 is eligible. The last row uses 1+3 = 2+2.
SMALL = (
    b"1 0 0 0\n1 1 0 0\n"
    b"2 0 0 0\n2 1 0 0\n2 2 0 0\n2 3 0 0\n"
    b"3 0 0 0\n3 1 0 0\n3 2 0 0\n3 3 0 0\n"
    b"3 4 0 0\n3 5 0 0\n3 6 0 0\n3 7 4 7\n"
)


class DefinitionTests(unittest.TestCase):
    def test_examples(self):
        for elements, expected in (
            ([], (0, set())),
            ([1], (0, set())),
            ([1, 2, 4], (0, set())),
            ([1, 2, 3], (4, {1, 2, 3})),
            ([1, 2, 3, 4], None),
            ([1, 2, 4, 5], (6, {1, 2, 4, 5})),
            ([1, 2, 3, 6], (4, {1, 2, 3})),
            ([1, 2, 4, 6, 7], (8, {1, 2, 4, 6, 7})),
        ):
            with self.subTest(elements=elements):
                self.assertEqual(classify(elements), expected)

    def test_exact_signs(self):
        self.assertEqual(compare_bound(16, 0, 0, 1), 0)
        self.assertEqual(compare_bound(3, 3, 3, 1), 0)
        self.assertEqual(compare_bound(6, 4, 3, 2), 1)
        # Synthetic parameters exercise both failure branches.
        self.assertEqual(compare_bound(5, 5, 0, 2), -1)
        self.assertEqual(compare_bound(5, 5, 3, 2), -1)


class CertificateTests(unittest.TestCase):
    def replay(self, data):
        with redirect_stdout(io.StringIO()) as output:
            audit(io.BytesIO(data), limit=3)
        return output.getvalue()

    def test_complete(self):
        self.assertIn("tested=14 rows=14 checks=34 ties=6", self.replay(SMALL))

    def test_malformed(self):
        rows = SMALL.splitlines(keepends=True)
        for defect, data in (
            ("empty", b""),
            ("omitted empty set", SMALL[len(rows[0]):]),
            ("omitted interior set", SMALL.replace(rows[5], b"")),
            ("truncated", SMALL[:-len(rows[-1])]),
            ("duplicate", rows[0] + SMALL),
            ("reordered", rows[1] + rows[0] + b"".join(rows[2:])),
            ("wrong N", SMALL.replace(rows[1], b"2 1 0 0\n")),
            ("mask outside interval", SMALL.replace(rows[1], b"1 2 0 0\n")),
            ("false exception", SMALL.replace(rows[1], b"1 1 2 1\n")),
            ("missing exception", SMALL.replace(rows[-1], b"3 7 0 0\n")),
            ("wrong sum", SMALL.replace(rows[-1], b"3 7 5 7\n")),
            ("missing midpoint", SMALL.replace(rows[-1], b"3 7 4 5\n")),
            ("leading zero", b"0" + SMALL),
            ("negative zero", SMALL.replace(rows[0], b"1 -0 0 0\n")),
            ("header", b"N mask s Rmask\n" + SMALL),
            ("extra field", SMALL.replace(rows[0], b"1 0 0 0 0\n")),
            ("double space", SMALL.replace(b" ", b"  ", 1)),
            ("tab", SMALL.replace(b" ", b"\t", 1)),
            ("CRLF", SMALL.replace(b"\n", b"\r\n")),
            ("missing final LF", SMALL[:-1]),
            ("trailing row", SMALL + rows[-1]),
            ("trailing blank", SMALL + b"\n"),
            ("trailing non-ASCII", SMALL + b"\xff"),
        ):
            with self.subTest(defect=defect), self.assertRaises(ValueError):
                self.replay(data)


if __name__ == "__main__":
    unittest.main()
