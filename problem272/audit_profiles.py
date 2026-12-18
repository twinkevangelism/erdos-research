"""Independent construction and profile-count checks on 16 points, Python 3.10+."""
from collections import Counter
from itertools import combinations

POINTS = frozenset(range(1, 17))


def is_ap(s):
    if not s:
        return False
    row = sorted(s)
    return len({y-x for x, y in zip(row, row[1:])}) <= 1


def check(ok, evidence):
    if not ok:
        raise ValueError(evidence)


def lower():
    centre = 8
    family = {frozenset(t) | {centre}
              for size in (0, 1, 2)
              for t in combinations(POINTS - {centre}, size)}
    for d in (1, 2, 3):
        q = frozenset(centre + j*d for j in range(-2, 3))
        bad = {a for a in family if a <= q and not is_ap(a)}
        check(len(bad) == 2, (d, bad))
        family -= bad
        family.update((q, q - {min(q)}, q - {max(q)}))
    check(len(family) == 124 and all(a <= POINTS for a in family), len(family))
    checked = 0
    for a, b in combinations(family, 2):
        check(is_ap(a & b), (a, b))
        checked += 1
    print(len(family), "members,", checked, "valid intersections")


def profiles():
    # Build APs by testing all subsets, index by tuples instead of bit masks.
    aps = {k: [frozenset(a) for a in combinations(POINTS, k) if is_ap(a)]
           for k in (7, 9, 10)}
    seven = aps[7]
    check([len(aps[k]) for k in (7, 9, 10)] == [14, 8, 7], aps)
    flip = [seven.index(frozenset(17-x for x in a)) for a in seven]
    long = [{j for j, a in enumerate(seven) if a <= b}
            for b in aps[9] + aps[10]]
    classes = 0
    counts = {t: Counter() for t in range(125, 133)}
    for k in range(15):
        for subset in combinations(range(14), k):
            if subset > tuple(sorted(flip[j] for j in subset)):
                continue
            classes += 1
            present = set(subset)
            cap = 121 + k + sum(q <= present for q in long)
            for target, hist in counts.items():
                # At targets through 127 the kernel exclusion applies.
                if target <= (121+k if target <= 127 else cap):
                    hist[k] += 1
    check(classes == 8256, classes)
    for target, hist in counts.items():
        print(target, "search", sum(hist.values()), "by size", sorted(hist.items()))


if __name__ == "__main__":
    lower()
    profiles()
