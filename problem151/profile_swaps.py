"""Check consistency of incidence profiles across pairs of overlapping K4s."""

from collections import defaultdict
import argparse
from itertools import combinations
import json
from pathlib import Path

from profile_screen import ANCHORS, MASK_IMAGES, MASKS, canonical, parameters


def labelings(profile):
    return {tuple(profile[i - 1] for i in image) for image in MASK_IMAGES}


def swap_record(profile, omitted):
    shared = 15 ^ (1 << omitted)
    if profile[shared - 1] == 0:
        return None
    counts = (37 - sum(profile), *profile, 0)
    sizes = tuple(sum(counts[m] for m in range(16) if m & shared == bucket)
                  - int(bucket == shared) for bucket in range(16))
    attached = tuple(sum(counts[m] for m in MASKS
                         if m & shared == bucket and m & (1 << omitted)) for bucket in range(16))
    outside_degree = sum(attached)
    multi = outside_degree != attached[0]
    return sizes, attached, outside_degree + 3, multi


def compatible(left, right):
    buckets, first, d1, m1 = left
    _, second, d2, m2 = right
    overlap = sum(max(0, a + b - n) for a, b, n in zip(first, second, buckets))
    need = 14 if m1 or m2 else 13
    return d1 + d2 - 3 - overlap >= need


def swap_elimination(profiles):
    index = defaultdict(list)
    for profile in profiles:
        for ordered in sorted(labelings(profile)):
            for i in ANCHORS:
                entry = swap_record(ordered, i)
                if entry is not None:
                    index[i, entry[0]].append((profile, entry))
    remaining = set(profiles)
    stages = []
    relations = {}
    for p in profiles:
        for i in ANCHORS:
            record = swap_record(p, i)
            if record is not None:
                relations[p, i] = {q for q, to in index[i, record[0]] if compatible(record, to)}
    while True:
        failed = [(p, i) for (p, i), allowed in sorted(relations.items())
                  if p in remaining and not (allowed & remaining)]
        if not failed:
            return sorted(remaining), stages
        stages.append([{"profile": p, "omitted": i} for p, i in failed])
        remaining.difference_update(p for p, _ in failed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profiles", type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    profiles = [tuple(p) for p in json.loads(args.profiles.read_text())["anchor_screen_survivors"]]
    assert all(canonical(p) == p for p in profiles)
    remaining, stages = swap_elimination(profiles)
    if args.json:
        print(json.dumps({"profiles_after_swaps": remaining, "swap_eliminations": stages}, indent=2))
    else:
        for n, stage in enumerate(stages, 1):
            print("stage", n, "failure checks", len(stage))
            for p in sorted({tuple(f["profile"]) for f in stage}):
                print(parameters(p), p)
        print("surviving profiles", len(remaining))


if __name__ == "__main__":
    main()
