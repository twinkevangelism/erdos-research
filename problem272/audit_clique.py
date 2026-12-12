#!/usr/bin/env python3
"""Check all anchored neighborhoods and independently replay selected DFS trees.

Usage: python3 audit_clique.py N log [log ...]
Supply complete ranks for a fixed N. Interrupted ranks must be restarted.
"""

from pathlib import Path
import re
import sys


def require(condition, error):
    if not condition:
        raise ValueError(error)


def progressions(n):
    # Generate masks by first term and step, independent of any gap test.
    ap = bytearray(1 << n)
    for start in range(n):
        for step in range(1, n + 1):
            m = 0
            for point in range(start, n, step):
                m |= 1 << point
                ap[m] = 1
    return ap


def read_log(path, n, goal, edges):
    lines = Path(path).read_text(encoding="ascii").splitlines()
    header = re.fullmatch(
        rf"n={n} k={goal} ranks=(\d+)\.\.(\d+) cpu_limit=\d+s threads=1 deterministic"
        rf" vertices={(1 << n)-1} edges={edges}", lines[0])
    require(header, f"invalid header in {path}")
    lo, hi = map(int, header.groups())
    require(0 <= lo <= hi < (1 << n)-1, "invalid rank range")
    mirrored = "rank mask canonical_neighbors calls outcome"
    require(lines[1] in (mirrored, "rank mask later_degree calls outcome"), "bad labels")
    reflect = lines[1] == mirrored
    calls = 0
    rows = []
    remaining = iter(lines[2:])
    for rank in range(lo, hi + 1):
        row = next(remaining)
        if row.startswith(("excluded=", "canonical_excluded=", "incomplete=")):
            break  # timed out between roots
        r, m, size, count, status = row.split()
        require(int(r) == rank, f"unexpected rank {r}")
        calls += int(count)
        if status == "incomplete":
            row = next(remaining)
            break
        require(status in ("excluded", "reflected"), f"unexpected status {status}")
        rows.append((rank, int(m), int(size), int(count), status))
    else:
        row = next(remaining)
    if rows:
        tag = "canonical_excluded" if reflect else "excluded"
        require(row == f"{tag}={lo}..{rows[-1][0]}", f"bad completion range in {path}")
        row = next(remaining)
    if lo + len(rows) <= hi:
        require(row == f"incomplete={lo + len(rows)}..{hi}", "bad timeout range")
        row = next(remaining)
    require(row.split()[0] == f"calls={calls}", "bad total calls")
    require(next(remaining, None) is None, "unexpected trailing data")
    return reflect, rows


def replay(members, ap, goal, reflect):
    # Represent a whole candidate set with a single arbitrary-precision int.
    if reflect:
        degree = {m: sum(ap[m & y] for y in members if m != y) for m in members}
        tie = {m: i for i, m in enumerate(members)}
        removed = []
        while degree:
            v = min(degree, key=lambda x: (degree[x], tie[x]))
            removed.append(v)
            del degree[v]
            for w in degree:
                degree[w] -= ap[v & w]
        members = removed[::-1]
    adj = [sum(1 << i for i, y in enumerate(members) if x != y and ap[x & y])
           for x in members]

    def visit(candidates, need):
        require(need > 0, "unexpected clique")
        visits = 1
        if candidates.bit_count() < need:
            return visits
        left = candidates
        for _ in range(need - 1):
            if not left:
                break
            pool = left
            while pool:
                v = pool & -pool
                left ^= v
                pool &= ~(v | adj[v.bit_length()-1])
        while left:
            v = 1 << (left.bit_length() - 1) if reflect else left & -left
            left ^= v
            candidates ^= v
            visits += visit(candidates & adj[v.bit_length()-1], need - 1)
        return visits

    return visit((1 << len(members)) - 1, goal - 1)


def audit(n, paths):
    goal = {9: 40, 10: 49, 11: 59, 12: 70, 13: 83}[n]
    size = (1 << n) - 1
    ap = progressions(n)
    edges = sum((3 ** (n - m.bit_count()) - 1) // 2
                for m, ok in enumerate(ap) if ok)
    logs = [read_log(p, n, goal, edges) for p in paths]
    reflect = logs[0][0]
    require(all(mode == reflect for mode, _ in logs), "mixed modes")
    rows = sorted(row for _, chunk in logs for row in chunk)
    require([r[0] for r in rows] == list(range(size)), "missing or repeated ranks")
    order = [r[1] for r in rows]
    require(sorted(order) == list(range(1, size+1)), "bad vertex permutation")
    rank = {v: i for i, v in enumerate(order)}
    reverse_rank = {m: rank[int(f"{m:0{n}b}"[::-1], 2)] for m in order}

    # Replay every tree at n=9. For larger orders, sample the first
    # searched root in each quarter and the root with the most calls.
    sample = {max(rows, key=lambda row: row[3])[0]}
    quarters = set()
    for i, _, _, _, status in rows:
        if status == "excluded" and 4*i//size not in quarters:
            sample.add(i)
            quarters.add(4*i//size)
    searched = replayed = visits = 0
    for i, x, count, nodes, status in rows:
        if reflect and reverse_rank[x] < i:
            require((status, count, nodes) == ("reflected", 0, 0), f"bad skip {i}")
            continue
        require(status == "excluded" and nodes > 0, f"bad root {i}")
        members = [y for y in order[i+1:]
                   if ap[x & y] and (not reflect or reverse_rank[y] >= i)]
        require(len(members) == count, f"wrong neighborhood size at rank {i}")
        searched += 1
        if n == 9 or i in sample:
            require(replay(members[::-1], ap, goal, reflect) == nodes, f"wrong tree {i}")
            replayed += 1
            visits += nodes
    print(f"n={n} k={goal} edges={edges} searched={searched} reflected={size-searched}"
          f" trees_replayed={replayed} visits_replayed={visits}"
          f" ranks={'all' if n == 9 else sorted(sample)}")


if __name__ == "__main__":
    audit(int(sys.argv[1]), sys.argv[2:])
