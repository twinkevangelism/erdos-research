"""Replay the minimum-residual cut census and triangle coverage at 14 edges."""

from collections import Counter
from itertools import combinations
import json
from pathlib import Path

from attachment_masks import graph6_rows, replay
from sixteen import check_catalogue, read_residual


ROOT = Path(__file__).resolve().parent


def json_lines(path):
    return [json.loads(line) for line in path.read_text().splitlines()]


def minimum_cuts(rows):
    counts = Counter()
    for slots in combinations(range(19), 6):
        mask = sum(1 << a for a in slots)
        internal = sum((rows[a] & mask).bit_count() for a in slots) // 2
        if internal > 2:
            continue
        supports = [row & mask for z, row in enumerate(rows) if not mask >> z & 1]
        crossing = sum(support.bit_count() for support in supports)
        if crossing + internal != 23 or not all(supports):
            continue
        owners = [support for support in supports if support.bit_count() == 1]
        if len(owners) != len(set(owners)):
            continue
        active = sum(bool(rows[slot.bit_length() - 1] & mask) for slot in owners)
        counts[crossing, len(owners), active] += 1
    return counts


def check_zero_coverage():
    ledger = json_lines(ROOT / "zero14/cases.jsonl")
    original = (ROOT / "zero13/sparse-survivors.g6").read_text().splitlines()
    originals14 = {graph for graph in original
                   if sum(row.bit_count() for row in graph6_rows(graph)) == 28}
    assert len(ledger) == len(originals14) == 264
    assert {case["graph6"] for case in ledger} == originals14
    assert [case["id"] for case in ledger] == list(range(1, 265))
    weights = {row["graph6"]: row for row in json_lines(ROOT / "zero14/attachment.jsonl")}
    triangle_counts = Counter()
    for case in ledger:
        graph = case["graph6"]
        rows = graph6_rows(graph)
        has_triangle = any(rows[i] & rows[j] for i, j in combinations(range(13), 2)
                           if rows[i] >> j & 1)
        triangle_counts[case["status"], has_triangle] += 1
        if has_triangle:
            assert case["status"] == "certified-attachment"
            assert weights[graph]["status"] in {"weighted", "no-attachment"}
            replay(weights[graph])
    assert sum(count for (_, triangle), count in triangle_counts.items() if triangle) == 31
    assert triangle_counts["unresolved", False] == 144
    print("233 triangle-free zero graphs and 31 replayed triangle cases")


def main():
    catalogue = [read_residual(line.split())
                 for line in (ROOT / "ramsey_37_19_37.hex").read_text().splitlines()]
    check_catalogue(catalogue)
    total = Counter()
    for rows in catalogue:
        total.update(minimum_cuts(rows))
    assert total == {(22, 6, 2): 36, (23, 5, 0): 103, (23, 6, 0): 896}
    print("minimum cuts (attachments, owners, active):", sorted(total.items()))
    check_zero_coverage()


if __name__ == "__main__":
    main()
