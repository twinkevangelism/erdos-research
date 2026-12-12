#!/usr/bin/env python3
"""Replay a finite prefix-density certificate using only Python's standard library.

The lower check enumerates all unordered pairs in the supplied set, including
the diagonal. The upper check derives each local obstruction from its stated
vertices alone. It never needs a complete list of obstructions or a solver.
"""
import argparse
import gzip
import json
import re
import zlib
from dataclasses import dataclass
from fractions import Fraction
from functools import cache
from itertools import combinations_with_replacement
from pathlib import Path


def require(condition, message):
    # All checks must run even under python -O.
    if not condition:
        raise ValueError(message)


def unique_object(items):
    result = {}
    for key, value in items:
        require(key not in result, f"duplicate JSON key {key!r}")
        result[key] = value
    return result


def positive(x):
    require(type(x) is int and x > 0, "expected positive integer")
    return x


def pair(data):
    require(type(data) is list and len(data) == 2, "expected two-item list")
    return data


def fraction(data):
    a, b = pair(data)
    require(type(a) is int and 0 <= a <= positive(b), "bad density")
    value = Fraction(a, b)
    require(value.denominator == b, "density must be in lowest terms")
    return value


def vertices(data, n):
    require(type(data) is list, "expected vertex list")
    last = 0
    for v in data:
        require(type(v) is int and last < v <= n, "bad vertex, order or duplicate")
        last = v
    return tuple(data)


@cache
def collision(edge):
    """Check that the entire support is exactly the union of two equal-sum pairs."""
    seen = {}
    for a, b in combinations_with_replacement(edge, 2):
        s = a**3 + b**3
        for c, d in seen.get(s, ()):
            if {a, b, c, d} == set(edge):
                return True
        seen.setdefault(s, []).append((a, b))
    return False


def check_witness(chosen, start, end):
    require(positive(start) <= positive(end), "M exceeds N")
    chosen = vertices(chosen, end)
    seen = set()
    for a, b in combinations_with_replacement(chosen, 2):
        s = a**3 + b**3
        if s in seen:
            raise ValueError(f"repeated pair sum {s}")
        seen.add(s)
    density = Fraction(1)
    count = 0
    for m in range(1, end + 1):
        if count < len(chosen) and chosen[count] == m:
            count += 1
        if m >= start:
            density = min(density, Fraction(count, m))
    return density


def successor(value, start, end):
    """Least k/m above value, considering every allowed denominator."""
    if value == 1:
        return None
    return min(Fraction(m * value.numerator // value.denominator + 1, m)
               for m in range(start, end + 1))


@dataclass
class Report:
    start: int
    end: int
    optimum: Fraction
    size: int
    branches: int = 0
    packings: int = 0
    weighted: int = 0


def check_proof(node, report, threshold, omitted=frozenset(), kept=frozenset()):
    """Refute all completions respecting the two current assignments."""
    def unhit(raw):
        e = vertices(raw, report.end)
        require(len(e) in (3, 4) and collision(e), "false cube obstruction")
        require(omitted.isdisjoint(e), "obstruction already hit")
        return e

    def budget(m):
        require(type(m) is int and report.start <= m <= report.end, "invalid prefix")
        # At density >= threshold, this many additional omissions are possible.
        return int(m * (1 - threshold)) - sum(v <= m for v in omitted)

    require(type(node) is dict, "expected proof node")
    fields = set(node)
    if fields == {"edge", "children"}:
        e = unhit(node["edge"])
        choices = [v for v in e if v not in kept]
        children = node["children"]
        require(type(children) is list and len(children) == len(choices),
                "missing or extra edge branch")
        report.branches += 1
        # Every admissible extension omits some member, possibly several.
        for v, child in zip(choices, children):
            check_proof(child, report, threshold, omitted | {v}, kept)
    elif fields == {"vertex", "omit", "keep"}:
        v = positive(node["vertex"])
        require(v <= report.end and v not in omitted and v not in kept,
                "invalid or repeated assignment")
        report.branches += 1
        check_proof(node["omit"], report, threshold, omitted | {v}, kept)
        check_proof(node["keep"], report, threshold, omitted, kept | {v})
    elif fields == {"prefix", "packing"}:
        m, packing = node["prefix"], node["packing"]
        limit = budget(m)
        require(type(packing) is list and len(packing) > limit, "weak packing")
        used = set()
        for raw in packing:
            e = unhit(raw)
            require(e[-1] <= m and used.isdisjoint(e), "invalid packing")
            used.update(e)
        report.packings += 1
    elif fields == {"weights", "budgets"}:
        weights, budgets = node["weights"], node["budgets"]
        require(type(weights) is list and type(budgets) is list, "invalid dual lists")
        # For unknown omissions x_v in {0,1}, every edge has sum x_v >= 1
        # and each prefix has sum x_v <= budget(m). Weight and subtract.
        lower = 0
        coefficient = [0] * (report.end + 1)
        edges, prefixes = set(), set()
        for item in weights:
            raw, w = pair(item)
            e = unhit(raw)
            require(e not in edges, "duplicate weighted edge")
            edges.add(e)
            lower += positive(w)
            for v in e:
                coefficient[v] += w
        for item in budgets:
            m, b = pair(item)
            lower -= positive(b) * budget(m)
            require(m not in prefixes, "duplicate weighted prefix")
            prefixes.add(m)
            for v in range(1, m + 1):
                coefficient[v] -= b
        upper = sum(max(0, coefficient[v]) for v in range(1, report.end + 1)
                    if v not in omitted and v not in kept)
        require(lower > upper, "weights do not give a contradiction")
        report.weighted += 1
    else:
        raise ValueError("unrecognized proof node")


def check(doc, start=None, end=None):
    """Verify a decoded certificate against optional external bounds."""
    keys = {"M", "N", "optimum", "next", "witness", "proof"}
    require(type(doc) is dict and set(doc) == keys, "wrong certificate fields")
    m, n = positive(doc["M"]), positive(doc["N"])
    require(m <= n, "M exceeds N")
    require(start is None or start == m, "wrong M")
    require(end is None or end == n, "wrong N")
    value = fraction(doc["optimum"])
    chosen = doc["witness"]
    require(check_witness(chosen, m, n) == value, "wrong witness minimum")
    report = Report(m, n, value, len(chosen))
    target = successor(value, m, n)
    if target is None:
        require(doc["next"] is None and doc["proof"] is None, "expected null upper data")
    else:
        require(fraction(doc["next"]) == target, "wrong successor")
        check_proof(doc["proof"], report, target)
    return report


def read_json(path):
    if path.suffix == ".gz":
        with gzip.open(path, "rt", encoding="utf-8") as f:
            return json.load(f, object_pairs_hook=unique_object)
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)


def check_file(path, start=None, end=None):
    doc = read_json(path)
    report = check(doc, start, end)
    match = re.fullmatch(r"M(\d+)_N(\d+)\.json(?:\.gz)?", path.name)
    if match:
        require(tuple(map(int, match.groups())) == (report.start, report.end),
                "parameters disagree with file name")
    return report


def check_plateaus(path, start, end):
    """Prove the full D(start,n) curve for start <= n <= end.

    D is nonincreasing by restriction. Every interval needs a refutation at
    the left and a witness at the right. Independently replay the six main
    checkpoints in range, even when they are interior to an interval.
    """
    require(positive(start) <= positive(end), "M exceeds N")
    rows = read_json(path)
    require(type(rows) is list, "expected plateau list")
    curve = {}
    required = {n for n in (12, 16, 32, 64, 128, 256) if start <= n <= end}
    expected = start
    for row in rows:
        fields = {"M", "first", "last", "optimum", "witness"}
        require(type(row) is dict and set(row) == fields, "wrong plateau fields")
        require(positive(row["M"]) == start, "wrong plateau M")
        left, right = positive(row["first"]), positive(row["last"])
        require(left == expected and left <= right <= end, "gap, overlap or invalid plateau")
        value = fraction(row["optimum"])
        require(left == start or value < curve[left-1], "plateaus must strictly decrease")
        require(check_witness(row["witness"], start, right) == value, "bad right witness")
        required.add(left)
        curve.update(dict.fromkeys(range(left, right+1), value))
        expected = right + 1
    require(expected == end+1, "incomplete coverage")
    consumed = {path}
    for n in sorted(required):
        base = path.parent / f"M{start}_N{n}.json"
        choices = [p for p in (base, base.with_suffix(".json.gz")) if p.is_file()]
        require(len(choices) == 1, f"need one plain or gzip certificate at {base}")
        report = check_file(choices[0], start, n)
        require(report.optimum == curve[n], f"wrong optimum at N={n}")
        consumed.add(choices[0])
    require(set(path.parent.iterdir()) == consumed, "unexpected file in plateau directory")
    return curve


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--M", type=int, help="require this first prefix")
    parser.add_argument("--N", type=int, help="require this last prefix")
    parser.add_argument("--plateaus", action="store_true",
                        help="check the entire --M through --N interval using a manifest")
    parser.add_argument("paths", type=Path, nargs="+")
    args = parser.parse_args()
    if args.plateaus and (args.M is None or args.N is None):
        parser.error("--plateaus requires both --M and --N")
    for path in args.paths:
        try:
            if args.plateaus:
                curve = check_plateaus(path, args.M, args.N)
                print(f"OK {path} M={args.M} N={args.M}..{args.N} "
                      f"endpoints={len(curve)} plateaus={len(set(curve.values()))}")
                continue
            r = check_file(path, args.M, args.N)
        except (ValueError, OSError, EOFError, zlib.error, RecursionError) as error:
            parser.exit(1, f"INVALID {path}: {error}\n")
        print(f"OK {path} D({r.start},{r.end})={r.optimum} |A|={r.size} "
              f"pairs={r.size*(r.size+1)//2} prefixes={r.end-r.start+1} "
              f"branches={r.branches} packings={r.packings} weighted={r.weighted}")


if __name__ == "__main__":
    main()
