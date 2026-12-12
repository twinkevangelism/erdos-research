"""Small end-to-end tests for replay.cpp, including an independent encoder.

Run python3 -O test_replay.py ./replay after compiling the verifier.
"""

from pathlib import Path
from functools import reduce
from operator import and_
import struct
import subprocess
import sys
import tempfile
import unittest


def progressions(n=13):
    values = set()
    for start in range(1, n+1):
        for step in range(1, n+1):
            mask = 0
            for x in range(start, n+1, step):
                mask |= 1 << (x - 1)
                values.add(mask)
    return values


APS = progressions()
executable = Path(__file__).with_name("replay").resolve()


def record(index, descending=True, nonstar=False, early_common=True):
    # The first three anchors are [13], [13] - {13}, [13] - {12}.
    roots = (8191, 4095, 6143)
    v = [m for m in range(1, 8192) if m.bit_count() >= (2 if nonstar else 3)
         and m not in roots[:index+1] and m & roots[index] in APS]
    header = struct.pack(f"<{len(v)}H", *v)
    return header + encode(v, 79, descending, roots[index] if nonstar else None, early_common)


def encode(pool, need, descending, common, early_common, aps=APS):
    """Literal list operations, with no adjacency matrices or bitset indices."""
    if common:
        if need == 0 or (early_common and reduce(and_, pool, common)):
            return bytes([3])
    if need <= 0:
        raise ValueError("unexpected clique")
    if len(pool) < need:
        return bytes([0])
    left = pool[:]
    for _ in range(need - 1):
        chosen = []
        rest = []
        for m in left:
            if all(m & other not in aps for other in chosen):
                chosen.append(m)
            else:
                rest.append(m)
        left = rest
        if not left:
            return bytes([1])
    trace = bytes([2])
    if descending:
        left.reverse()
    for m in left:
        pool.remove(m)
        common_next = None if common is None else common & m
        trace += encode([v for v in pool if m & v in aps], need - 1, descending,
                        common_next, early_common, aps)
    return trace


def point_record(n, p):
    """Independently encode a point branch at the full-set root."""
    aps = progressions(n)
    pool = sorted(m for m in aps if 2 <= m.bit_count() < n)
    result = struct.pack(f"<{len(pool)}H", *pool) + bytes([4 + p])
    need = 79 if n == 13 else 92
    for m in [m for m in reversed(pool) if not m & (1 << p)]:
        pool.remove(m)
        child = [v for v in pool if m & v in aps]
        result += encode(child, need - 1, True, m, True, aps)
    return result


class ReplayTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.first = record(0)
        cls.second = record(1)
        cls.third = record(2)

    def invoke(self, data, *args):
        with tempfile.TemporaryDirectory(dir=Path(__file__).parent) as tmp:
            path = Path(tmp) / "sample.bin"
            path.write_bytes(data)
            result = subprocess.run([executable, path, *map(str, args)],
                                    capture_output=True, text=True, check=False)
            self.assertIn(result.returncode, (0, 1), result.stderr)
            self.diagnostic = result.stderr
            self.report = result.stdout
            return result.returncode

    def test_partial_and_multiple_roots(self):
        self.assertEqual(self.invoke(self.first, 0, 0), 0)
        self.assertEqual(self.invoke(self.second, 1, 1), 0)
        self.assertEqual(self.invoke(self.first + self.second + self.third, 0, 2), 0)
        self.assertEqual(self.invoke(self.first, 0, 1), 1)
        self.assertEqual(self.invoke(self.first), 1)
        self.assertEqual(self.invoke(self.first, 1, 1), 1)
        self.assertEqual(self.invoke(record(1, descending=False), 1, 1), 1)

    def test_invalid_headers(self):
        for m in (0, 1, 3, 11, 8191, 8192, 65535):
            self.assertEqual(self.invoke(struct.pack("<H", m) + self.first[2:], 0, 0), 1)
        self.assertEqual(self.invoke(self.first[2:4] + self.first[2:], 0, 0), 1)
        self.assertEqual(self.invoke(self.first[:3], 0, 0), 1)

    def test_nonstar(self):
        # The 80 nonsingleton APs through 7 include the root [13]. This
        # forces a common-point leaf even without any early pruning.
        late = record(0, nonstar=True, early_common=False)
        early = record(0, nonstar=True, early_common=True)
        self.assertNotEqual(early, late)
        self.assertEqual(self.invoke(late, "--nonstar", 0, 0), 0)
        self.assertEqual(self.invoke(early, 0, 0, "--nonstar"), 0)
        self.assertEqual(self.invoke(late, 0, 0), 1)
        self.assertEqual(self.invoke(self.first, "--nonstar", 0, 0), 1)
        # Root zero has 190 later nonsingleton candidates and no universal
        # point. A forged common-point leaf at the root must be rejected.
        header, tags = late[:380], late[380:]
        self.assertEqual(self.invoke(header + bytes([3]), 0, 0, "--nonstar"), 1)
        self.assertEqual(tags.count(3), 1)
        for tag in (0, 1, 2, 4, 10):
            altered = header + tags.replace(bytes([3]), bytes([tag]))
            self.assertEqual(self.invoke(altered, 0, 0, "--nonstar"), 1)
        # Replacing the early leaf by a split on the common point 7
        # is forbidden. There are no available candidates avoiding it.
        no_avoider = header + early[380:].replace(bytes([3]), bytes([10]))
        self.assertEqual(self.invoke(no_avoider, 0, 0, "--nonstar"), 1)
        self.assertIn("branch without leftover", self.diagnostic)

    def test_point_branches(self):
        for n, p, flags, offset in ((13, 6, ("--nonstar",), 380),
                                     (14, 13, ("--nonstar", "--order14"), 454)):
            data = point_record(n, p)
            self.assertEqual(self.invoke(data, 0, 0, *flags), 0)
            self.assertEqual(self.invoke(data[:-1], 0, 0, *flags), 1)
            bad = data[:offset] + bytes([4 + n]) + data[offset + 1:]
            self.assertEqual(self.invoke(bad, 0, 0, *flags), 1)
            self.assertIn("unknown node type", self.diagnostic)
            # A second split on the same point fails after the first
            # avoider is chosen, even if other avoiders remain.
            bad = data[:offset + 1] + bytes([4 + p]) + data[offset + 2:]
            self.assertEqual(self.invoke(bad, 0, 0, *flags), 1)
            self.assertIn("branch point not shared", self.diagnostic)

    def test_order14_modes(self):
        flags = ("--nonstar", "--order14")
        aps = progressions(14)
        v = sorted(m for m in aps if 2 <= m.bit_count() < 14)
        header = struct.pack(f"<{len(v)}H", *v)
        trace = encode(v, 92, True, 16383, True, aps)
        self.assertEqual(self.invoke(header + trace, 0, 0, *flags), 0)
        self.assertIn("1 tested, 0 reflected", self.report)
        self.assertEqual(self.invoke(header + trace, 0, 0, "--order14"), 1)
        self.assertEqual(self.invoke(header + trace, 0, 0, "--nonstar"), 1)
        self.assertEqual(self.invoke(header + trace[:-1], 0, 0, *flags), 1)
        self.assertEqual(self.invoke(header + bytes([3]), 0, 0, *flags), 1)
        self.assertEqual(self.invoke(b"", 8, 14, *flags), 0)
        self.assertIn("0 tested, 7 reflected", self.report)
        self.assertEqual(self.invoke(b"", 749, 751, *flags), 0)
        self.assertEqual(self.invoke(b"", 749, 752, *flags), 1)
        self.assertEqual(self.invoke(b"", 748, 751, *flags), 1)
        self.assertEqual(self.invoke(b"x", 8, 14, *flags), 1)
        self.assertEqual(self.invoke(b"", 8, 14, *flags, "--order14"), 1)

    def test_order14_reflection_boundary(self):
        # Root 25=8189. Include its own reflection (equal reflected
        # rank), but omit two candidates whose reflections precede it.
        aps = progressions(14)
        sevens = {m for m in aps if m.bit_count() == 7}
        anchor = 8189
        earlier = {m for m in range(1, 16384) if
                   (-m.bit_count(), m) < (-anchor.bit_count(), anchor)
                   and any(m & s == s for s in sevens)}
        self.assertEqual(len(earlier), 25)
        reflect = lambda m: int(f"{m:014b}"[::-1], 2)
        unfiltered = {m for m in range(1, 16384) if m.bit_count() >= 2
                      and m != anchor and m not in earlier and m & anchor in aps}
        v = sorted(m for m in unfiltered if reflect(m) not in earlier)
        self.assertEqual(unfiltered - set(v), {16378, 16380})
        self.assertIn(reflect(anchor), v)
        flags = (25, 25, "--nonstar", "--order14")
        header = struct.pack(f"<{len(v)}H", *v)
        # A sentinel must be reached only after validating the exact header.
        self.assertEqual(self.invoke(header + bytes([255]), *flags), 1)
        self.assertIn("unknown node type 255", self.diagnostic)
        for omitted in (16378, 16380):
            bad = struct.pack("<H", omitted) + header[2:] + bytes([255])
            self.assertEqual(self.invoke(bad, *flags), 1)
            self.assertIn("invalid candidate permutation", self.diagnostic)

    def test_bad_trace(self):
        for tag in (0, 2, 3, 4, 255):
            self.assertEqual(self.invoke(self.first[:-1] + bytes([tag]), 0, 0), 1)
        self.assertEqual(self.invoke(self.second[:-1], 1, 1), 1)
        self.assertEqual(self.invoke(self.second + bytes([1]), 1, 1), 1)
        self.assertEqual(self.invoke(self.third[:-3] + bytes([1]), 2, 2), 1)
        self.assertEqual(self.invoke(self.third[:-1] + bytes([0]), 2, 2), 1)

    def test_invalid_range(self):
        for args in ((1, 0), (-1, 0), (0, 300), ("0x", 0), (0,), (0, 0, 0)):
            self.assertEqual(self.invoke(self.first, *args), 1)


if __name__ == "__main__":
    if len(sys.argv) > 1 and not sys.argv[1].startswith("-"):
        executable = Path(sys.argv.pop(1)).resolve()
    unittest.main()
