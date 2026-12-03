"""Count allowable K4 incidence multisets and their anchor-permutation orbits."""

from collections import Counter
from itertools import permutations


def mask_orbits(permutation):
    remaining = set(range(1, 15))
    while remaining:
        first = min(remaining)
        orbit = []
        mask = first
        while mask in remaining:
            remaining.remove(mask)
            orbit.append(mask)
            mask = sum(1 << j for i, j in enumerate(permutation) if mask & (1 << i))
        yield orbit


def fixed_profile_counts(permutation):
    columns = []
    for orbit in mask_orbits(permutation):
        degrees = tuple(sum(bool(mask & (1 << i)) for mask in orbit) for i in range(4))
        hits = tuple(sum(bool(mask & (15 ^ (1 << i))) for mask in orbit) for i in range(4))
        columns.append((degrees, hits))
    columns.sort(reverse=True, key=lambda col: sum(col[0]))

    def count(index, capacity, hit_counts):
        if index == len(columns):
            smallest = min(hit_counts)
            return (1, *(int(smallest >= target) for target in range(12, 16)))
        degrees, hits = columns[index]
        bound = min(room // d for room, d in zip(capacity, degrees) if d)
        totals = [0] * 5
        for m in range(bound + 1):
            rest = tuple(room - m * d for room, d in zip(capacity, degrees))
            hit = tuple(old + m * step for old, step in zip(hit_counts, hits))
            for i, value in enumerate(count(index + 1, rest, hit)):
                totals[i] += value
        return totals

    return count(0, (6,) * 4, (0,) * 4)


def cycle_lengths(permutation):
    remaining = set(range(4))
    lengths = []
    while remaining:
        index = min(remaining)
        length = 0
        while index in remaining:
            remaining.remove(index)
            index = permutation[index]
            length += 1
        lengths.append(length)
    return tuple(sorted(lengths))


def main():
    representatives = {}
    multiplicities = Counter()
    for permutation in permutations(range(4)):
        kind = cycle_lengths(permutation)
        representatives.setdefault(kind, permutation)
        multiplicities[kind] += 1
    totals = [0] * 5
    for kind, representative in sorted(representatives.items()):
        counts = fixed_profile_counts(representative)
        print(f"cycle_type={kind} multiplicity={multiplicities[kind]} counts={list(counts)}")
        for index, count in enumerate(counts):
            totals[index] += multiplicities[kind] * count
    assert all(total % 24 == 0 for total in totals)
    print("unlabeled anchor profiles", *(total // 24 for total in totals))


if __name__ == "__main__":
    main()
