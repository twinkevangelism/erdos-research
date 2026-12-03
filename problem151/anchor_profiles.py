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
            return 1, int(min(hit_counts) >= 12), int(min(hit_counts) >= 13)
        degrees, hits = columns[index]
        bound = min(room // d for room, d in zip(capacity, degrees) if d)
        whole = at_least_12 = at_least_13 = 0
        for m in range(bound + 1):
            rest = tuple(room - m * d for room, d in zip(capacity, degrees))
            hit = tuple(old + m * step for old, step in zip(hit_counts, hits))
            a, b, c = count(index + 1, rest, hit)
            whole += a
            at_least_12 += b
            at_least_13 += c
        return whole, at_least_12, at_least_13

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
    totals = [0, 0, 0]
    for kind, representative in sorted(representatives.items()):
        before, at_least_12, at_least_13 = fixed_profile_counts(representative)
        print(f"cycle_type={kind} multiplicity={multiplicities[kind]} "
              f"before={before} hit12={at_least_12} hit13={at_least_13}")
        for index, count in enumerate((before, at_least_12, at_least_13)):
            totals[index] += multiplicities[kind] * count
    assert all(total % 24 == 0 for total in totals)
    print("unlabeled anchor profiles", *(total // 24 for total in totals))


if __name__ == "__main__":
    main()
