"""Raw sum check of the signed supports used in STABILITY (10)."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product


def repeated(marks):
    sums = Counter(x+y for x, y in combinations_with_replacement(sorted(marks), 2))
    return {s for s in sums if sums[s] >= 2}


def signed(marks):
    return Counter(x-y for x, y in product(marks, repeat=2) if x != y)


def check(s, rr, b):
    # Allow points outside [1,N] after reflection. Only sum multiplicity matters.
    completed = set(b) | {s-x for x in b}
    if len(completed) != 2 * len(b):
        raise ValueError(("unpaired", s, b))
    good = len(repeated(completed)) <= 1
    bb = signed(b)
    ordered = Counter(x+y-s for x, y in product(b, repeat=2))
    overlap = Counter(x+y-s for x, y in combinations_with_replacement(b, 2)
                      for z, w in product(b, repeat=2) if x+y+z == s+w)
    targets = set(rr) | set(bb) | set(ordered) | {-j for j in ordered}
    if 0 in targets:
        raise ValueError(("zero", s, b))
    # Coefficients doubled. Checking individual signed slots suffices for
    # every nonnegative triangular weight. The completion uses even weights
    # so the ordered sum contribution can be split over both signs.
    for j in targets:
        base = rr[j] + 2 * bb[j]
        if base + ordered[j] > 2 + 2 * overlap[j]:
            raise ValueError(("sparse moment", s, b, j))
        if good and base + ordered[j] + ordered[-j] > 2:
            raise ValueError(("completion moment", s, b, j))
    return good


def main():
    if check(6, signed((1, 3, 5)), (6, 12)):
        raise ValueError("the triple relation should prevent completion")
    if not check(4, signed((1, 2, 3)), (7,)):
        raise ValueError("single outside element should be completable")
    totals = Counter()
    print("N masks exceptional subsets admissible rejected")
    for n in range(1, 17):
        counts = Counter()
        for mask in range(1 << n):
            counts["masks"] += 1
            marks = {x for x in range(1, n+1) if mask & (1 << (x-1))}
            reps = repeated(marks)
            if len(reps) != 1:
                continue
            counts["exceptional"] += 1
            s, = reps
            core = {x for x in marks if s-x in marks}
            outsiders = sorted(marks-core)
            rr = signed(core)
            examined = 0
            for j in range(len(outsiders)+1):
                for b in combinations(outsiders, j):
                    good = check(s, rr, b)
                    counts["admissible" if good else "rejected"] += 1
                    examined += 1
            if examined != 1 << len(outsiders):
                raise ValueError(("incomplete", n, mask))
            counts["subsets"] += examined
        fields = ("masks", "exceptional", "subsets", "admissible", "rejected")
        if counts["masks"] != 1 << n:
            raise ValueError(("incomplete", n))
        print(n, *(counts[x] for x in fields))
        totals.update(counts)
    print("total", *(totals[x] for x in fields))


if __name__ == "__main__":
    main()
