"""Verify the archived [1,64] control or a supplied [1,72] candidate."""

import argparse
from itertools import combinations
from math import comb

WITNESS = (*range(1, 22), 24, 25, 27)


def dissociated(values):
    sums = [0]
    for value in values:
        sums += [s + value for s in sums]
    return len(set(sums)) == len(sums)


def verify(values, size, limit):
    if not (6 <= size <= limit and len(values) == len(set(values)) == size
            and all(type(x) is int and 1 <= x <= limit for x in values)):
        raise ValueError(f"expected {size} distinct integers in [1,{limit}], size at least 6")
    checked = 0
    for six in combinations(values, 6):
        if dissociated(six):
            raise ValueError(f"dissociated six-set found: {six}")
        checked += 1
    if checked != comb(size, 6):
        raise RuntimeError("incomplete six-set coverage")
    return checked


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--size", type=int, help="required size of a supplied candidate")
    parser.add_argument("values", type=int, nargs="*")
    args = parser.parse_args()
    if not dissociated((1, 2, 4, 8, 16, 32)) or dissociated((1, 2, 3, 8, 16, 32)):
        raise RuntimeError("subset-sum controls failed")
    if args.size is None:
        if args.values:
            parser.error("supply --size for a new candidate")
        values, size, limit = WITNESS, 24, 64
    else:
        values, size, limit = args.values, args.size, 72
    try:
        checked = verify(values, size, limit)
    except ValueError as error:
        parser.error(str(error))
    print(f"Verified size {size} on [1,{limit}] across {checked} six-sets")


if __name__ == "__main__":
    main()
