#!/usr/bin/env python3
"""Replay both curves without a solver, OEIS data, third-party libraries or assert."""
import argparse
from fractions import Fraction
from pathlib import Path
import re
import time

from checker import (check, check_plateaus, check_witness, read_json, require,
                     vertices)

HERE = Path(__file__).resolve().parent


def separate(folder, end):
    """Match the running upper bound from record certificates at EVERY prefix."""
    lower = {m: Fraction(0) for m in range(12, end + 1)}
    records = {}

    def add(a, n):
        # Restricting is safe. Every element of a witness remains in [1,n].
        size = 0
        for m in range(1, n + 1):
            if size < len(a) and a[size] == m:
                size += 1
            if m >= 12:
                lower[m] = max(lower[m], Fraction(size, m))

    for path in sorted(folder.iterdir()):
        if path.name == "extra.json":
            continue
        match = re.fullmatch(r"M([1-9][0-9]*)_N\1\.json(?:\.gz)?", path.name)
        require(match, f"unrecognized record file {path}")
        n = int(match[1])
        require(12 <= n <= end and n not in records, f"duplicate/out-of-range {n}")
        doc = read_json(path)
        records[n] = check(doc, n, n).optimum
        add(doc["witness"], n)
    extra = read_json(folder / "extra.json")
    require(type(extra) is dict, "expected extra omission lists")
    for key, raw in extra.items():
        require(re.fullmatch(r"[1-9][0-9]*", key), "invalid extra endpoint")
        n = int(key)
        require(12 <= n <= end and n not in records, "bad extra endpoint")
        a = sorted(set(range(1, n + 1)) - set(vertices(raw, n)))
        check_witness(a, n, n)
        add(a, n)
    out = {}
    bound = Fraction(1)
    for m in range(12, end + 1):
        if m in records:
            require(records[m] < bound, f"redundant record {m}")
            bound = records[m]
        require(lower[m] >= bound, f"missing lower witness at {m}")
        out[m] = bound
    return out


def table(joint, separate_curve):
    rows = ["M,N,simultaneous,separate_minimum,gap"]
    for n in joint:
        gap = separate_curve[n] - joint[n]
        require(gap >= 0, f"max-min exceeds min-max at {n}")
        rows.append(f"12,{n},{joint[n]},{separate_curve[n]},{gap}")
    return "\n".join(rows) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=HERE)
    parser.add_argument("--last", type=int, default=256, choices=(128, 256, 300))
    parser.add_argument("--write", action="store_true", help="regenerate results.csv")
    parser.add_argument("--envelope-only", action="store_true")
    args = parser.parse_args()
    start = time.monotonic()
    sep = separate(args.root / "envelope", args.last)
    print(f"Separate minimum verified 12..{args.last} with {len(set(sep.values()))} levels")
    if args.envelope_only:
        return
    joint = check_plateaus(args.root / "certificates/plateaus.json", 12, args.last)
    text = table(joint, sep)
    path = args.root / "results.csv"
    if args.write:
        path.write_text(text, encoding="utf-8")
    else:
        require(path.read_text(encoding="utf-8") == text, "CSV disagrees with replay")
    gaps = {n: sep[n] - joint[n] for n in joint if sep[n] > joint[n]}
    print(f"Simultaneous verified 12..{args.last} with {len(set(joint.values()))} levels")
    print(f"strict={len(gaps)}/{len(joint)}")
    if gaps:
        print(f"first={min(gaps)} max_gap={max(gaps.values())} at "
              f"{[n for n, g in gaps.items() if g == max(gaps.values())]}")
    for n in joint:
        if n in (12, 16, 32, 64, 128, 256, 300) or (joint[n], sep[n]) != (joint[n-1], sep[n-1]):
            print(f"N={n}  D={joint[n]}  separate={sep[n]}  gap={sep[n]-joint[n]}")
    print(f"CSV checked, {len(joint)} endpoints, seconds={time.monotonic()-start:.4f}")


if __name__ == "__main__":
    main()
