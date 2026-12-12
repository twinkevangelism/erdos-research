#!/usr/bin/env python3
"""Independent, standard-library checks for the pair condition of Erdős #272.

Examples:
    python3 checker.py witness family.json --n 13 --size 82
    python3 checker.py graph --n 13
    python3 checker.py brute --n 5

The witness schema is {"n": N, "size": K, "masks": [m1, ..., mK]}.
Bit i-1 of a positive integer denotes i in [N]. Order is immaterial.
The caller supplies N and K independently of the untrusted file.
"""

import argparse
from itertools import combinations
import json
from pathlib import Path
import sys


def require_positive_int(value, name):
    # bool is an int subclass and must be rejected for JSON number fields.
    if type(value) is not int or value < 1:
        raise ValueError(f"{name} must be a positive integer")


def points(mask):
    """Decode a nonnegative mask as a strictly increasing list."""
    return [i + 1 for i in range(mask.bit_length()) if (mask >> i) & 1]


def is_ap(xs):
    """Test a sorted sequence of distinct integers by its consecutive gaps."""
    if len(xs) < 3:
        return bool(xs)
    step = xs[1] - xs[0]
    return all(xs[i] - xs[i - 1] == step for i in range(2, len(xs)))


def unique_object(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f"duplicate JSON key {key!r}")
        obj[key] = value
    return obj


def read_witness(path):
    return json.loads(Path(path).read_text(encoding="utf-8"),
                      object_pairs_hook=unique_object)


def verify_witness(obj, n, size):
    """Check all distinct pairs directly using set intersection."""
    require_positive_int(n, "expected n")
    require_positive_int(size, "expected size")
    if type(obj) is not dict or set(obj) != {"n", "size", "masks"}:
        raise ValueError("expected an object with exactly n, size and masks")
    for field, expected in (("n", n), ("size", size)):
        require_positive_int(obj[field], field)
        if obj[field] != expected:
            raise ValueError(f"{field} is {obj[field]}, expected {expected}")
    masks = obj["masks"]
    if type(masks) is not list:
        raise ValueError("masks must be a JSON array")
    if len(masks) != size:
        raise ValueError(f"got {len(masks)} masks, expected {size}")

    seen = set()
    members = []
    for i, mask in enumerate(masks):
        require_positive_int(mask, f"masks[{i}]")
        if mask.bit_length() > n:
            raise ValueError(f"masks[{i}]={mask} is outside [1, 2^{n} - 1]")
        if mask in seen:
            raise ValueError(f"masks[{i}] repeats mask {mask}")
        seen.add(mask)
        members.append(set(points(mask)))

    checked = 0
    for i, j in combinations(range(size), 2):
        common = sorted(members[i] & members[j])
        if not is_ap(common):
            raise ValueError(
                f"masks[{i}]={masks[i]} and masks[{j}]={masks[j]} "
                f"intersect in {common}, which is not a nonempty AP"
            )
        checked += 1
    return {"n": n, "size": size, "pairs_checked": checked, "valid": True}


def graph_counts(n):
    """Count every unordered pair exactly once, with no self-loops."""
    require_positive_int(n, "n")
    limit = 1 << n
    good = [is_ap(points(m)) for m in range(limit)]
    by_length = [0] * n
    for m in range(1, limit):
        if good[m]:
            by_length[m.bit_count() - 1] += 1

    edges = disjoint = non_ap = 0
    for a in range(1, limit):
        for b in range(1, a):
            intersection = a & b
            if good[intersection]:
                edges += 1
            elif intersection:
                non_ap += 1
            else:
                disjoint += 1
    return {"n": n, "vertices": limit - 1, "edges": edges,
            "disjoint": disjoint, "nonempty_non_ap": non_ap,
            "ap_counts_by_length": by_length}


def brute_force(n):
    """Count ALL admissible families, including the empty family, for n <= 6.

    Each recursion selects a member m, then restricts future choices to
    members larger than m that meet m in a nonempty AP. By induction the
    candidates meet all earlier requirements. Every valid family has just
    one increasing order, so its prefix appears once and only once.
    """
    require_positive_int(n, "n")
    if n > 6:
        raise ValueError("brute force is limited to 1 <= n <= 6")
    limit = 1 << n
    good = [is_ap(points(m)) for m in range(limit)]
    # Bit j of later[m] represents the candidate member with mask j.
    later = [sum(1 << j for j in range(m + 1, limit) if good[m & j])
             for m in range(limit)]
    counts = [0] * limit
    best = []
    chosen = []

    def visit(candidates):
        counts[len(chosen)] += 1
        if len(chosen) > len(best):
            best[:] = chosen
        while candidates:
            first = candidates & -candidates
            candidates -= first
            m = first.bit_length() - 1
            chosen.append(m)
            visit(candidates & later[m])
            chosen.pop()

    visit((1 << limit) - 2)  # all nonzero masks
    witness = {"n": n, "size": len(best), "masks": best}
    verify_witness(witness, n, len(best))
    return {"maximum": len(best), "counts_by_size": counts[:len(best) + 1],
            "witness": witness}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("witness", "graph", "brute"):
        sub = commands.add_parser(name)
        sub.add_argument("--n", type=int, required=True)
        if name == "witness":
            sub.add_argument("file", type=Path)
            sub.add_argument("--size", type=int, required=True)
    args = parser.parse_args()
    try:
        if args.command == "witness":
            result = verify_witness(read_witness(args.file), args.n, args.size)
        elif args.command == "graph":
            result = graph_counts(args.n)
        else:
            result = brute_force(args.n)
    except (ValueError, OSError, RecursionError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
