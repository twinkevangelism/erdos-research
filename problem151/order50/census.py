"""Two marked-K4 censuses and the order-50 aggregate thresholds (CENSUS.md)."""

from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product
from pathlib import Path
import sys

ANCHORS = range(4)
MASKS = range(1, 15)
ORDERS = tuple(permutations(ANCHORS))


def direct(cap, target):
    """Fill trace multiplicities in decreasing order of size, applying hit bounds."""
    columns = sorted(MASKS, key=lambda mask: -mask.bit_count())
    counts = [0] * 14

    def visit(index, remaining, hits):
        if any(hits[i] + sum(remaining) - remaining[i] < target for i in ANCHORS):
            return
        if index == len(columns):
            if min(hits) >= target:
                yield tuple(counts)
            return
        trace = columns[index]
        members = [i for i in ANCHORS if trace & (1 << i)]
        for count in range(1 + min(remaining[i] for i in members)):
            counts[trace - 1] = count
            rest = tuple(room - count * (i in members) for i, room in enumerate(remaining))
            covered = tuple(hits[i] + count * bool(trace & (15 ^ (1 << i))) for i in ANCHORS)
            yield from visit(index + 1, rest, covered)

    return visit(0, (cap,) * 4, (0,) * 4)


def from_deficits(cap, slack):
    """Assign deficits and multisets of pairs and triples, using no bit masks until output."""
    pairs = tuple(combinations(ANCHORS, 2))
    triples = tuple(combinations(ANCHORS, 3))
    for deficits in product(range(slack + 1), repeat=4):
        budget = 4 * slack - 3 * sum(deficits)
        for t in range(budget // 5 + 1):
            for p in range((budget - 5 * t) // 2 + 1):
                for edges in combinations_with_replacement(pairs, p):
                    for triangles in combinations_with_replacement(triples, t):
                        shared = edges + triangles
                        incidences = Counter(i for trace in shared for i in trace)
                        singles = [cap - deficits[i] - incidences[i] for i in ANCHORS]
                        if min(singles) < 0:
                            continue
                        total = sum(singles) + len(shared)
                        if total - max(singles) < 3 * cap - slack:
                            continue
                        counts = Counter(sum(2**i for i in trace) for trace in shared)
                        for i in ANCHORS:
                            counts[2**i] = singles[i]
                        yield tuple(counts[m] for m in MASKS)


def orbit(profile):
    for order in ORDERS:
        yield tuple(profile[sum(1 << order[i] for i in ANCHORS if m & (1 << i)) - 1]
                    for m in MASKS)


def census(cap, slack):
    first = list(direct(cap, 3 * cap - slack))
    second = list(from_deficits(cap, slack))
    labelled = set(first)
    assert len(labelled) == len(first) == len(second) and labelled == set(second)
    classes = Counter(min(orbit(profile)) for profile in first)
    for rep, size in classes.items():
        images = set(orbit(rep))
        assert len(images) == size and images <= labelled

    # Burnside with explicit transport of traces as sets, independent of orbit().
    fixed = []
    for order in ORDERS:
        changed = {}
        for k in (1, 2, 3):
            for trace in combinations(ANCHORS, k):
                old = sum(2**i for i in trace)
                new = sum(2**order[i] for i in trace)
                if old != new:
                    changed[old - 1] = new - 1
        fixed.append(sum(all(v[i] == v[j] for i, j in changed.items()) for v in second))
    assert sum(fixed) == 24 * len(classes)
    return classes, fixed


def subset_bounds(profile, sizes, z):
    for subset in range(1, 16):
        repeated = sum(count * max(0, (trace & subset).bit_count() - 1)
                       * min(7, 10 - trace.bit_count()) for trace, count in zip(MASKS, profile))
        saturated = deficient = 0
        for i, size in enumerate(sizes):
            if subset & (1 << i):
                if size == 7:
                    saturated += 1
                else:
                    deficit = 7 - size
                    missed = (0, 2, 5)[deficit]
                    deficient += max(z - missed, 2 * (z - missed) - (deficit + 1) * size)
        yield 10 * z + repeated, saturated, deficient


def threshold(bounds, z, use_deficient):
    # Use a common lower bound on the order z+7 residuals only.
    costs = [(budget - (other if use_deficient else 0), multiplicity)
             for budget, multiplicity, other in bounds]
    e_max = min((cap - k * (2 * z - 7)) // 2 for cap, k in costs)
    # At any e, the greatest possible common x lower bound is the minimum
    # of floor((cap-2e)/k). Adding 2e makes every such function nondecreasing.
    crossing = min((cap - 2 * e_max) // k for cap, k in costs if k)
    first_exclusion = (2 * e_max + crossing + 49) // 2 + 1

    # Check both sides of the threshold against every possible edge count.
    for density in (first_exclusion - 1, first_exclusion):
        possible = []
        for edges in range(z * (z - 1) // 2 + 1):
            need = max(2 * z - 7, 2 * (density - edges) - 49)
            if all(2 * edges + k * need <= cap for cap, k in costs):
                possible.append(edges)
        if density == first_exclusion:
            assert not possible
        else:
            assert possible and max(possible) == e_max
    return e_max, first_exclusion


def ledger(classes):
    yield "m1..m14\torbit\tD\tp\tt\tz\tsizes\tr_sat\te_sat\tL_sat\te_all\tL_all"
    for profile, count in sorted(classes.items()):
        sizes = tuple(sum(profile[m - 1] for m in MASKS if m & (1 << i)) for i in ANCHORS)
        deficit = 28 - sum(sizes)
        pairs = sum(profile[m - 1] for m in MASKS if m.bit_count() == 2)
        triples = sum(profile[m - 1] for m in MASKS if m.bit_count() == 3)
        z = 46 - sum(profile)
        assert 3 * deficit + 2 * pairs + 5 * triples <= 8
        assert z == 18 + deficit + pairs + 2 * triples
        bounds = list(subset_bounds(profile, sizes, z))
        basic = threshold(bounds, z, False)
        improved = threshold(bounds, z, True)
        entries = [",".join(map(str, profile)), count, deficit, pairs, triples, z,
                   ",".join(map(str, sizes)), z + 7, *basic, *improved]
        yield "\t".join(map(str, entries))


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    pilot = sys.argv[1:] == ["--pilot"]
    if not pilot and sys.argv[1:] not in ([], ["--print"]):
        raise SystemExit("usage: census.py [--pilot|--print]")
    cap, slack = (2, 1) if pilot else (7, 2)
    classes, fixed = census(cap, slack)
    pure = tuple(cap if m.bit_count() == 1 else 0 for m in MASKS)
    matching = tuple(cap - 1 if m.bit_count() == 1 else int(m in (3, 12)) for m in MASKS)
    assert classes[min(orbit(pure))] == 1 and classes[min(orbit(matching))] == 3
    if not pilot:
        result = "\n".join(ledger(classes)) + "\n"
        if sys.argv[1:] == ["--print"]:
            sys.stdout.write(result)
            return
        assert result == Path(__file__).with_name("census.tsv").read_text()
    print(f"cap={cap} slack={slack} labelled={sum(classes.values())} orbits={len(classes)}")
    print(f"fixed counts by permutation in lexicographic order: {fixed}")


if __name__ == "__main__":
    main()
