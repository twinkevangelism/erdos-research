"""Check the lower bound on [1,64] by the definition of dissociation."""

from itertools import combinations
from math import comb

WITNESS = (*range(1, 22), 24, 25, 27)


def dissociated(values):
    sums = [0]
    for value in values:
        sums += [s + value for s in sums]
    return len(set(sums)) == len(sums)


def main():
    if not dissociated((1, 2, 4, 8, 16, 32)) or dissociated((1, 2, 3, 8, 16, 32)):
        raise RuntimeError("subset-sum controls failed")
    if len(WITNESS) != 24 or len(set(WITNESS)) != 24 or not all(1 <= x <= 64 for x in WITNESS):
        raise ValueError("expected 24 distinct integers in [1,64]")
    checked = 0
    for six in combinations(WITNESS, 6):
        if dissociated(six):
            raise ValueError(f"dissociated six-set found: {six}")
        checked += 1
    if checked != comb(24, 6):
        raise RuntimeError("incomplete six-set coverage")
    print(f"Verified size 24 on [1,64] across {checked} six-sets")


if __name__ == "__main__":
    main()
