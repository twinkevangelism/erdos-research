"""Enumerate canonical K4 trace profiles and screen necessary conditions."""

from collections import Counter
from itertools import combinations, permutations
import json
import sys

ANCHORS = range(4)
MASKS = range(1, 15)
PAIRS = tuple(combinations(ANCHORS, 2))
ORDERS = tuple(permutations(ANCHORS))


def permute_mask(mask, order):
    return sum(1 << j for i, j in enumerate(order) if mask & (1 << i))


MASK_IMAGES = [tuple(permute_mask(mask, order) for mask in MASKS) for order in ORDERS]


def canonical(profile):
    # Each permutation maps the original labels to relabeled indices.
    return min(tuple(profile[mapped - 1] for mapped in images) for images in MASK_IMAGES)


def profiles():
    # Decide multiply incident vertices first. Finish with singleton counts.
    masks = sorted(MASKS, key=lambda m: (-m.bit_count(), m))
    counts = [0] * 14

    def visit(i, remaining):
        if i == len(masks):
            total = sum(counts)
            if all(total - counts[(1 << a) - 1] >= 15 for a in ANCHORS):
                yield tuple(counts)
            return
        mask = masks[i]
        columns = [a for a in ANCHORS if mask & (1 << a)]
        for count in range(1 + min(remaining[a] for a in columns)):
            counts[mask - 1] = count
            yield from visit(i + 1, tuple(n - count * (a in columns)
                                          for a, n in enumerate(remaining)))
        counts[mask - 1] = 0

    return visit(0, (6,) * 4)


def parameters(profile):
    a = tuple(profile[(1 << i) - 1] for i in ANCHORS)
    b = tuple(sum(profile[m - 1] for m in MASKS if m & (1 << i)) for i in ANCHORS)
    z = 37 - sum(profile)
    p = sum(profile[m - 1] for m in MASKS if m.bit_count() == 2)
    t = sum(profile[m - 1] for m in MASKS if m.bit_count() == 3)
    return a, b, z, p, t


def anchor_screen(profile):
    a, b, z, _, _ = parameters(profile)
    for i, j in PAIRS:
        shared = sum(profile[m - 1] for m in MASKS if (m & (1 << i | 1 << j)).bit_count() == 2)
        # The anchor edge already belongs to two triangles in Q.
        if 2 + shared > (3 + b[i]) + (3 + b[j]) - 13:
            return "anchor edge triangle count"
    for i in ANCHORS:
        if b[i] <= 4 and b[i] != a[i]:
            return "low-degree anchor with a shared exterior neighbor"
    return None


def main():
    labeled = list(profiles())
    reps = sorted({canonical(p) for p in labeled})
    assert len(labeled) == 979 and len(reps) == 92
    families = Counter()
    survivors = []
    for profile in reps:
        _, b, z, p, t = parameters(profile)
        family = (24 - sum(b), p, t)
        verdict = anchor_screen(profile)
        families[family, verdict or "pass"] += 1
        if not verdict:
            survivors.append(profile)
    if "--json" in sys.argv:
        print(json.dumps({"profiles": reps, "anchor_screen_survivors": survivors}))
    else:
        for key, count in sorted(families.items()):
            print(key, count)
        print("anchor screen", len(survivors))


if __name__ == "__main__":
    main()
