"""Independent coverage audit for completed --traces runs at order 16."""
from argparse import ArgumentParser
from hashlib import sha256
from itertools import combinations
from pathlib import Path


def check(ok, context):
    if not ok:
        raise ValueError(context)


def profiles(m, centre):
    # Generate by differences of sorted combinations in the original [16].
    seven = [tuple(x-1 for x in points)
             for points in combinations(range(1, 17), 7)
             if len({v-u for u, v in zip(points, points[1:])}) == 1]
    check(len(seven) == 14, seven)
    seven.sort(key=lambda seq: sum(2**i for i in seq))
    flip = [seven.index(tuple(15-x for x in q[::-1])) for q in seven]
    check(all(flip[i] != i and flip[flip[i]] == i for i in range(14)), flip)
    root = set(range(3,13))
    required = {i for i, q in enumerate(seven) if set(q) <= root}
    check(len(required) == 4, required)
    out = set()
    for size in range(m-121, 15):
        for subset in combinations(range(14), size):
            if centre and not required.issubset(subset):
                continue
            mask = sum(2**i for i in subset)
            reflected = sum(2**flip[i] for i in subset)
            out.add(min(mask, reflected))
    check(len(out) == (528 if centre else {125: 8017, 126: 7506}[m]), len(out))
    return sorted(out)


def audit(target, paths, mode, reference=False):
    check(mode != "centre" or target == 125, "invalid centre target")
    masks = profiles(target, mode == "centre")
    done, partial = {}, {}
    records = set()
    index = {p: i for i, p in enumerate(masks)}
    for path in paths:
        for line in path.read_text(encoding="utf-8-sig").splitlines():
            if line.startswith("Checked split "):
                check(mode != "centre", line)
                m, p, q, nodes, vertices = map(int, line.split()[2:])
                check(m == target and p in index and q > 0 and q & p == q, line)
                check(q.bit_count() == m-121 and nodes > 0 and 0 <= vertices <= 16384, line)
                records.add(line)
                bucket = partial.setdefault(p, {})
                check(q not in bucket or bucket[q] == (nodes, vertices), ("conflict", line))
                bucket[q] = nodes, vertices
                continue
            if not line.startswith(("Checked profile ", "Checked centre ", "Checked four ")):
                continue
            fields = line.split()
            check(len(fields) == 7 and fields[1] == mode, line)
            m, i, mask, nodes, vertices = map(int, fields[2:])
            check(m == target and 0 <= i < len(masks) and masks[i] == mask, line)
            check(nodes > 0 and 0 <= vertices <= 16384, line)
            check(i not in done or done[i] == (nodes, vertices), ("conflict", line))
            records.add(line)
            done[i] = nodes, vertices
    for p, bucket in partial.items():
        required = {sum(1 << i for i in sub)
                    for sub in combinations([i for i in range(14) if p >> i & 1], target-121)}
        if set(bucket) == required:
            done.setdefault(index[p], (sum(n for n, _ in bucket.values()),
                                      max(v for _, v in bucket.values())))
        else:
            print("Incomplete split", p, "missing", sorted(required-set(bucket)))
    print(f"Recorded {len(done)} of {len(masks)} profiles for {target}.")
    if len(done) != len(masks):
        start = None
        for i in range(len(masks)+1):
            if i == len(masks) or i in done:
                if start is not None:
                    print(f"Missing [{start}, {i})")
                    start = None
            elif start is None:
                start = i
        raise SystemExit(1)
    if reference:
        check((mode, target) == ("four", 125), "reference requires --mode four 125")
        digest = sha256("".join(row+"\n" for row in sorted(records)).encode("ascii")).hexdigest()
        check(digest == "49a7d89cb10f16679af27857bedfb4269efc688a94ecb19d9338357b8775e189",
              ("different case partition or counts", digest))
        print("Reference records match:", digest)
    print("Complete coverage. Nodes", sum(n for n, _ in done.values()),
          "largest list", max(v for _, v in done.values()))


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("target", type=int, choices=[125, 126])
    parser.add_argument("logs", nargs="+", type=Path)
    parser.add_argument("--mode", choices=["profile", "centre", "four"], default="profile")
    parser.add_argument("--reference", action="store_true",
                        help="compare all case records with the published 125 replay")
    args = parser.parse_args()
    audit(args.target, args.logs, args.mode, args.reference)
