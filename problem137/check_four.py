"""Independent finite checks for Erdős #137. No search-code dependencies."""

import argparse
from collections import Counter
import csv
from hashlib import sha256
from pathlib import Path


# Independent prime list for direct divisibility tests on whole products.
CONTROL_END = 500
CONTROL_PRIMES = [p for p in range(2, CONTROL_END + 1)
                  if all(p % d for d in range(2, p))]


def factor(n):
    """Trial division from scratch, including the empty factorization at 1."""
    if n < 1:
        raise ValueError(n)
    factors = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            factors[p] = factors.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        factors[n] = 1
    return factors


def direct_score(n):
    """For products of terms through CONTROL_END, all prime factors are listed."""
    return sum(n % p == 0 and n % (p * p) != 0 for p in CONTROL_PRIMES)


def score_exponents(totals):
    return sum(e == 1 for e in totals.values())


def four_score(start, table):
    """The separate four-term criterion, without accumulating exponents."""
    # Two even terms. If start is divisible by 3, both endpoints are too.
    unique_three = start % 3 != 0 and all(x % 9 for x in (start + 1, start + 2))
    return int(unique_three) + sum(
        p > 3 and exponent == 1
        for x in range(start, start + 4) for p, exponent in table[x].items()
    )


def scores(end, table, four_only):
    totals = Counter()
    product = 1
    left = end - 3 if four_only else 1
    for start in range(end, left - 1, -1):
        totals.update(table[start])
        if end <= CONTROL_END:
            product *= start
        if start > end - 3:
            continue
        score = score_exponents(totals)
        if start == end - 3 and score != four_score(start, table):
            raise ValueError(f"four-term disagreement at {start}, {end}")
        if end <= CONTROL_END and score != direct_score(product):
            raise ValueError(f"direct-product disagreement at {start}, {end}")
        if score == 0:
            print(f"powerful [{start},{end}] factors={sorted(totals.items())}", flush=True)
        yield score, start


def run(table, path, limit, four_only):
    intervals = hits = 0
    histogram = Counter()
    with path.open("w", encoding="ascii", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["end", "minimum", "count", "first_start", "intervals"])
        for end in range(4, limit + 1):
            row = list(scores(end, table, four_only))
            expected = 1 if four_only else end - 3
            if len(row) != expected or any(
                    start != end - 3 - i for i, (_, start) in enumerate(row)):
                raise ValueError(f"coverage failure at {end}")
            minimum, first = min(row)
            count = sum(score == minimum for score, _ in row)
            writer.writerow([end, minimum, count, first, len(row)])
            histogram[minimum] += 1
            intervals += len(row)
            if minimum == 0:
                hits += count
    expected_total = limit - 3 if four_only else (limit - 3) * (limit - 2) // 2
    if intervals != expected_total or histogram.total() != limit - 3:
        raise ValueError("incomplete range")
    print(f"{path.name} ends=4..{limit} intervals={intervals} powerful={hits}")
    print("endpoints by minimum:", sorted(histogram.items()))
    print("sha256", sha256(path.read_bytes()).hexdigest())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True)
    out = parser.parse_args().output_dir
    out.mkdir(parents=True, exist_ok=True)
    table = [None] + [factor(x) for x in range(1, 100001)]
    if (table[1] or table[8] != {2: 3} or table[9] != {3: 2}
            or score_exponents(Counter(table[8]) + Counter(table[9])) != 0
            or direct_score(8 * 9) != 0 or direct_score(1 * 2 * 3 * 4) != 1):
        raise ValueError("control failure")
    run(table, out / "all.csv", 500, False)
    run(table, out / "four.csv", 100000, True)


if __name__ == "__main__":
    main()
