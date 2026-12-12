#!/usr/bin/env python3
"""Second independent replay of the archived prefix and endpoint certificates.

From the repository root run python3 -B -O problem1206/replay_differences.py.
Inputs come from certificates/, envelope/ and results.csv next to this file.
Only Python's standard library is needed. This script checks the published
range 12..256, including its negative controls, without writing any files.
"""
import csv
import gzip
import json
import sys
import time
from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path


ROOT = Path(__file__).resolve().parent
START, END = 12, 256


def require(test, error):
    if not test:
        raise ValueError(error)


def decode(items):
    result = dict(items)
    require(len(items) == len(result), "repeated JSON key")
    return result


def read(path):
    raw = path.read_bytes()
    if path.suffix == ".gz":
        raw = gzip.decompress(raw)
    return json.loads(raw, object_pairs_hook=decode)


def integer(x, lo=1, hi=END):
    require(type(x) is int and lo <= x <= hi, "integer outside range")
    return x


def rational(pair):
    require(type(pair) is list and len(pair) == 2, "expected fraction")
    a, b = pair
    value = Fraction(integer(a, 0), integer(b))
    require(value <= 1 and value.denominator == b, "invalid fraction")
    return value


def roots(a, n):
    require(type(a) is list and all(integer(x, 1, n) for x in a), "invalid roots")
    require(a == sorted(set(a)), "unordered or duplicate roots")
    return a


def proportions(a, n):
    # A nontrivial equality of unordered sums rearranges to two equal
    # positive differences, and conversely. This includes a repeated
    # summand in one pair, when two differences share a middle term.
    cubes = [x**3 for x in roots(a, n)]
    diffs = {y - x for x, y in combinations(cubes, 2)}
    require(2 * len(diffs) == len(a) * (len(a) - 1), "repeated positive difference")
    return {m: Fraction(bisect_right(a, m), m) for m in range(START, n + 1)}


def obstruction(e, n, omitted):
    roots(e, n)
    require(len(e) in (3, 4) and omitted.isdisjoint(e), "invalid support")
    # In sorted order, the extreme roots pair together. Three roots
    # mean that the middle root occurs twice in the right-hand sum.
    require(e[0]**3 + e[-1]**3 == e[1]**3 + e[-2]**3, "false identity")


def replay(proof, cap, n, stats):
    # Each state fixes some omissions and some inclusions. Every assignment
    # is covered by the children or refuted by a leaf.
    start = min(cap)
    pending = [(proof, set(), set())]
    while pending:
        node, omitted, kept = pending.pop()
        require(type(node) is dict, "malformed node")
        fields = set(node)
        if fields == {"vertex", "omit", "keep"}:
            stats["branches"] += 1
            v = integer(node["vertex"], 1, n)
            require(v not in omitted | kept, "repeated split")
            pending.append((node["omit"], omitted | {v}, kept))
            pending.append((node["keep"], omitted, kept | {v}))
        elif fields == {"edge", "children"}:
            stats["branches"] += 1
            e = node["edge"]
            obstruction(e, n, omitted)
            choices = [x for x in e if x not in kept]
            children = node["children"]
            require(type(children) is list and len(children) == len(choices),
                    "incomplete edge split")
            for x, child in zip(choices, children):
                pending.append((child, omitted | {x}, kept))
        elif fields == {"prefix", "packing"}:
            stats["packings"] += 1
            m = integer(node["prefix"], start, n)
            parts = node["packing"]
            require(type(parts) is list, "malformed packing")
            seen = set()
            for e in parts:
                obstruction(e, m, omitted)
                require(seen.isdisjoint(e), "overlapping packing")
                seen.update(e)
            require(len(parts) + sum(v <= m for v in omitted) > cap[m],
                    "insufficient packing")
        elif fields == {"weights", "budgets"}:
            stats["weighted"] += 1
            # Add the prefix inequalities and subtract the edge inequalities
            # *before* simplifying by assignments. Minimize the resulting
            # linear function over all indicator vectors satisfying the split.
            coeff = [0] * (n + 1)
            target = 0
            for key, sign in (("budgets", 1), ("weights", -1)):
                require(type(node[key]) is list, "invalid weights")
                seen = set()
                for pair in node[key]:
                    require(type(pair) is list and len(pair) == 2, "invalid term")
                    obj, w = pair
                    require(type(w) is int and w > 0, "nonpositive weight")
                    if sign == 1:
                        m = integer(obj, start, n)
                        target += w * cap[m]
                        indices = range(1, m + 1)
                    else:
                        obstruction(obj, n, omitted)
                        target -= w
                        indices = tuple(obj)
                    require(indices not in seen, "duplicate term")
                    seen.add(indices)
                    for i in indices:
                        coeff[i] += sign * w
            least = sum(coeff[i] if i in omitted else min(0, coeff[i])
                        for i in range(1, n + 1) if i not in kept)
            require(least > target, "insufficient dual")
        else:
            raise ValueError("unrecognized node")


def verify(doc, stats):
    require(type(doc) is dict and set(doc) ==
            {"M", "N", "optimum", "next", "proof", "witness"}, "invalid certificate")
    start = integer(doc["M"], START)
    n = integer(doc["N"], start)
    p = proportions(doc["witness"], n)
    d = rational(doc["optimum"])
    require(min(p[m] for m in range(start, n + 1)) == d, "witness value mismatch")
    # A strict improvement requires fewer than (1-d)m omissions at each m.
    # This proves the upper bound without relying on the successor metadata.
    a, b = d.numerator, d.denominator
    cap = {m: ((b-a)*m - 1) // b for m in range(start, n + 1)}
    if d == 1:
        require(doc["proof"] is None and doc["next"] is None, "invalid unit optimum")
    else:
        replay(doc["proof"], cap, n, stats)
        nxt = min(Fraction(m-loss, m) for m, loss in cap.items())
        require(rational(doc["next"]) == nxt, "incorrect successor")
    return d, p


def files(directory, manifest, joint, stats):
    records, witnesses = {}, []
    for path in sorted((ROOT / directory).iterdir()):
        if path.name == manifest:
            continue
        doc = read(path)
        d, p = verify(doc, stats)
        m, n = doc["M"], doc["N"]
        name = f"M{m}_N{n}.json"
        require(m == (START if joint else n) and n not in records
                and path.name in (name, name + ".gz"), f"unexpected record {path.name}")
        records[n] = d
        witnesses.append(p)
    return records, witnesses


def negative_controls():
    # Keep these active under Python -O, with a specific expected rejection.
    e = [1, 9, 10, 12]
    leaf = {"weights": [[e, 1]], "budgets": [[12, 1]]}
    replay(leaf, {12: 0}, 12, Counter())
    cases = [
        ("repeated positive difference", lambda: proportions(e, 12)),
        ("integer outside range", lambda: proportions([True, 2], 12)),
        ("false identity", lambda: obstruction([1, 8, 10, 12], 12, set())),
        ("repeated JSON key", lambda: decode([("M", 12), ("M", 13)])),
        ("incomplete edge split", lambda: replay(
            {"edge": e, "children": [leaf]*3}, {12: 0}, 12, Counter())),
        ("overlapping packing", lambda: replay(
            {"prefix": 12, "packing": [e, e]}, {12: 0}, 12, Counter())),
        ("insufficient packing", lambda: replay(
            {"prefix": 12, "packing": [e]}, {12: 1}, 12, Counter())),
        ("insufficient dual", lambda: replay(leaf, {12: 1}, 12, Counter())),
        ("nonpositive weight", lambda: replay(
            {"weights": [[e, -1]], "budgets": []}, {12: 0}, 12, Counter())),
    ]
    for expected, run in cases:
        try:
            run()
        except ValueError as exc:
            require(str(exc) == expected, f"unexpected rejection {exc}")
        else:
            raise ValueError(f"accepted invalid control {expected}")
    print(f"Negative controls rejected as expected: {len(cases)}")


def main():
    before = time.monotonic()
    print(f"Python {sys.version.split()[0]} optimize={sys.flags.optimize}")
    negative_controls()
    stats = Counter()
    certified, _ = files("certificates", "plateaus.json", True, stats)
    plateaus = read(ROOT / "certificates/plateaus.json")
    joint = {}
    needed = {12, 16, 32, 64, 128, 256}
    for row in plateaus:
        require(set(row) == {"M", "first", "last", "optimum", "witness"}
                and integer(row["M"]) == START, "invalid plateau")
        left = integer(row["first"], START)
        right = integer(row["last"], left)
        needed.add(left)
        require(left == START + len(joint), "missing or overlapping plateau")
        d = rational(row["optimum"])
        require(certified.get(left) == d and d < joint.get(left - 1, 2),
                "plateau left endpoint")
        p = proportions(row["witness"], right)
        require(min(p.values()) == d, "plateau right endpoint")
        joint.update(dict.fromkeys(range(left, right + 1), d))
    require(set(certified) == needed and len(joint) == END-START+1 and
            all(joint[n] == d for n, d in certified.items()), "joint coverage")

    records, witnesses = files("envelope", "extra.json", False, stats)
    for endpoint, omitted in read(ROOT / "envelope/extra.json").items():
        n = integer(int(endpoint), START)
        require(str(n) == endpoint and n not in records, "invalid extra endpoint")
        chosen = sorted(set(range(1, n+1)) - set(roots(omitted, n)))
        witnesses.append(proportions(chosen, n))
    with (ROOT / "results.csv").open(newline="", encoding="utf-8") as source:
        header, *rows = csv.reader(source)
    require(header == ["M", "N", "simultaneous", "separate_minimum", "gap"]
            and len(rows) == len(joint), "CSV range")
    gaps = {}
    for n, (m, t, a, b, c) in enumerate(rows, START):
        require((m, t) == (str(START), str(n)) and joint[n] == Fraction(a),
                "CSV joint value")
        upper = min(d for k, d in records.items() if k <= n)
        require(upper == Fraction(b) and max(p.get(n, 0) for p in witnesses) >= upper,
                "separate prefix bound")
        gaps[n] = upper - joint[n]
        require(gaps[n] == Fraction(c) >= 0, "CSV gap")
    print(f"Certificates: {len(certified)} joint, {len(records)} separate")
    print(f"Proof nodes: {dict(stats)}")
    print(f"CSV checked: {len(rows)} rows, {len(plateaus)} joint plateaus")
    print(f"Strict gaps: {sum(g > 0 for g in gaps.values())}, "
          f"first={min(n for n, g in gaps.items() if g > 0)}, max={max(gaps.values())}")
    print(f"PASS in {time.monotonic()-before:.3f} seconds")


if __name__ == "__main__":
    main()
