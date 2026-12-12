from collections import Counter
from math import isqrt, prod
from pathlib import Path
from subprocess import check_output
import sys

DIRECTORY = Path(__file__).resolve().parent
GENERATOR = DIRECTORY / "erdos137_triples"
WHEEL_PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def primes_through(n):
    primes = []
    for x in range(2, n + 1):
        if all(x % p != 0 for p in primes if p * p <= x):
            primes.append(x)
    return primes


def check_small(bound):
    require(bound >= 27, "the trial-division controls require endpoint at least 27")
    primes = primes_through(isqrt(bound))

    def factor(x):
        factors = Counter()
        for p in primes:
            if p * p > x:
                break
            while x % p == 0:
                x //= p
                factors[p] += 1
        if x > 1:
            factors[x] += 1
        return factors

    factors = [Counter()] + [factor(x) for x in range(1, bound + 1)]
    expected = {mode: set() for mode in ("--check", "--check-wheel")}
    products = {}
    for c in range(2, bound):
        parts = factors[c - 1 : c + 2]
        # Add the exponents of every prime, even if more than one member has it.
        product = parts[0] + parts[1] + parts[2]
        products[c] = product
        odd_ok = all(e != 1 for p, e in product.items() if p != 2)
        hit = 1 not in product.values()
        if hit or odd_ok:
            row = "hit" if hit else "fails_at_2"
            for rows in expected.values():
                rows.add(f"{row} {c - 1} {c} {c + 1}")
        require((product[2] >= 2) == (c % 4 != 2), f"2-adic mismatch at center {c}")
        for role, f in enumerate(parts):
            if all(e != 1 for p, e in f.items() if p != 2):
                row = f"role {role} {c}"
                expected["--check"].add(row)
                if all(product[p] != 1 for p in WHEEL_PRIMES):
                    expected["--check-wheel"].add(row)
    for mode, rows in expected.items():
        for step in (17, 401):
            lines = check_output([GENERATOR, str(bound), str(step), "1", mode],
                                 text=True).splitlines()
            require(lines and lines[-1].startswith(f"endpoint={bound} "),
                    f"{mode} step={step}: missing generator summary for endpoint {bound}")
            actual = set(lines[:-1])
            require(len(actual) == len(lines) - 1, f"{mode} step={step}: duplicate rows")
            if actual != rows:
                raise ValueError(f"{mode} step={step}: differing rows {sorted(actual ^ rows)[:12]}")
            print(mode, "step=" + str(step), lines[-1])
    # Identical odd prime data with opposite verdicts at 2.
    require(products[2] == {2: 1, 3: 1}, "failed (1,2,3) control")
    require(products[3] == {2: 3, 3: 1}, "failed (2,3,4) control")
    # The odd endpoints of (25,26,27) are powerful but the 2-test fails.
    require(factors[25] == {5: 2} and factors[27] == {3: 3}
            and products[26][2] == 1 and products[26][13] == 1, "failed (25,26,27) control")
    # The 2 that occurs once in 10 is rescued by 8 in (8,9,10).
    require(factors[10][2] == 1 and products[9][2] == 4 and products[9][5] == 1,
            "failed (8,9,10) control")
    # Odd-even-odd with a multiple of four in the middle.
    require(products[8][2] == 3, "failed (7,8,9) control")
    print(f"Verified every position and both final verdicts for all {bound-2} triples.")


def check_generation_count(bound, step, reported=None):
    require(3 <= bound < 1 << 64, "endpoint must be in [3, 2^64-1]")
    require(1 <= step < 1 << 32, "root step must be in [1, 2^32-1]")
    # Compute the cube-root bound via binary search with exact Python integers.
    lo, hi = 0, 1 << 22
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**3 <= bound:
            lo = mid
        else:
            hi = mid
    limit = lo
    squarefree = bytearray(b"\x01") * (limit + 1)
    for p in primes_through(isqrt(limit)):
        if p == 2:
            continue
        k = p * p
        squarefree[k::k] = bytes(limit // k)
    unique = 0
    for b in range(1, limit + 1, 2):
        if squarefree[b]:
            scaled = bound // (b**3)
            while scaled:
                unique += (isqrt(scaled) + 1) // 2
                scaled >>= 1
    # A boundary needs centers on both sides: 2 <= r² < bound - 1.
    # With step 1 the initial block ending at 1 is empty and skipped.
    roots = range(max(2, step), isqrt(bound - 2) + 1, step)
    # Neighbouring segments both generate x = r² and x = r²+1.
    # The square always passes. Check the other value with GNU factor.
    duplicate_neighbours = 0
    for start in range(0, len(roots), 1024):
        neighbours = [r * r + 1 for r in roots[start:start + 1024]]
        rows = check_output(["factor", *map(str, neighbours)], text=True).splitlines()
        require(len(rows) == len(neighbours), "unexpected number of factor output rows")
        for value, row in zip(neighbours, rows):
            number, terms = row.split(":")
            factors = list(map(int, terms.split()))
            require(int(number) == value and prod(factors) == value and all(p > 1 for p in factors),
                    f"invalid factor output for {value}")
            duplicate_neighbours += all(e != 1 for p, e in Counter(factors).items() if p != 2)
    with_overlap = unique + len(roots) + duplicate_neighbours
    if reported is not None:
        require(with_overlap == reported, f"computed {with_overlap} generations, reported {reported}")
    print(f"unique_values={unique} duplicate_squares={len(roots)} "
          f"duplicate_neighbours={duplicate_neighbours} generated_with_overlap={with_overlap}")


if __name__ == "__main__":
    if len(sys.argv) in (4, 5) and sys.argv[1] == "--count":
        check_generation_count(*map(int, sys.argv[2:]))
    elif len(sys.argv) == 1:
        check_small(200000)
    else:
        raise SystemExit("Usage: check_erdos137_triples.py [--count ENDPOINT ROOT_STEP [REPORTED]]")
