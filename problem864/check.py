"""Independent finite audit of the proposed bound for Erdős #864.

With no argument, predict the certificate from the sum definition alone.
With a path, also compare every byte of the ordered certificate, including EOF.
"""

import argparse
import hashlib
from collections import defaultdict
from fractions import Fraction
from itertools import combinations_with_replacement

LIMIT = 16


def classify(elements):
    """Return (exceptional sum, endpoints), (0, empty set) for Sidon, or None."""
    sums = defaultdict(list)
    for a, b in combinations_with_replacement(elements, 2):
        sums[a + b].append((a, b))
    repeated = [s for s, pairs in sums.items() if len(pairs) > 1]
    if len(repeated) > 1:
        return None
    if not repeated:
        return 0, set()
    s, = repeated
    return s, {x for pair in sums[s] for x in pair}


def compare_bound(n, k, r, h):
    """Return the sign of RHS - LHS, for 0 <= r <= k and h >= 1."""
    rhs = (n + h - 1) * (1 + Fraction(k - 1, h) - Fraction(r, 2 * h))
    # After the square on the left expands, the gap is d - b sqrt(2).
    d = rhs - (k - r) ** 2 - Fraction(r * r, 2)
    b = (k - r) * r
    if d < 0:  # b >= 0. Squaring first could hide violations.
        return -1
    gap = d * d - 2 * b * b
    return (gap > 0) - (gap < 0)


def audit(certificate=None, limit=LIMIT):
    digest = hashlib.sha256()
    tested = rows = checks = ties = 0
    print("N masks eligible sidon exceptional max_k checks ties")
    for n in range(1, limit + 1):
        eligible = sidon = maximum = equalities = 0
        for mask in range(1 << n):
            tested += 1
            elements = [a for a in range(1, n + 1) if mask & (1 << (a - 1))]
            result = classify(elements)
            if result is None:
                continue
            s, endpoints = result
            k, r = len(elements), len(endpoints)
            eligible += 1
            sidon += s == 0
            maximum = max(maximum, k)
            for h in range(1, n + 1):
                sign = compare_bound(n, k, r, h)
                if sign < 0:
                    raise ValueError(f"bound failed: {n=} {elements=} {s=} {endpoints=} {h=}")
                checks += 1
                equalities += sign == 0

            rmask = sum(1 << (a - 1) for a in endpoints)
            row = f"{n} {mask} {s} {rmask}\n".encode("ascii")
            digest.update(row)
            rows += 1
            if certificate is not None:
                actual = certificate.readline(len(row) + 1)
                if actual != row:
                    raise ValueError(f"line {rows}: expected {row!r}, read {actual!r}")
        ties += equalities
        print(n, 1 << n, eligible, sidon, eligible - sidon, maximum, n * eligible, equalities)
    if certificate is not None and certificate.read(1):
        raise ValueError(f"trailing data after {rows} rows")
    print(f"{tested=} {rows=} {checks=} {ties=}")
    print(f"predicted SHA-256 {digest.hexdigest()}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", nargs="?", help="canonical ASCII rows: N mask s Rmask")
    args = parser.parse_args()
    try:
        if args.certificate is None:
            audit()
        else:
            with open(args.certificate, "rb") as stream:
                audit(stream)
            print("Certificate matches all predicted rows.")
    except (OSError, ValueError) as error:
        parser.exit(1, f"ERROR: {error}\n")


if __name__ == "__main__":
    main()
