"""Enumerate a relaxation of the four-extension support obstruction."""

from itertools import combinations, combinations_with_replacement


def main():
    pairs = {mask: 1 << i for i, mask in
             enumerate(mask for mask in range(16) if mask.bit_count() == 2)}
    all_pairs = (1 << len(pairs)) - 1
    masks = [mask for mask in range(16) if mask.bit_count() in (2, 3)]
    trace_sequences = covering_sequences = edge_patterns = 0
    for size in range(6):
        indices = list(combinations(range(size), 2))
        edge_id = {pair: 1 << i for i, pair in enumerate(indices)}
        for traces in combinations_with_replacement(masks, size):
            trace_sequences += 1
            doubletons = 0
            for trace in traces:
                doubletons |= pairs.get(trace, 0)
            pair_effect = [pairs.get(traces[a] & traces[b], 0) for a, b in indices]
            possible = doubletons
            for effect in pair_effect:
                possible |= effect
            if possible != all_pairs:
                continue
            covering_sequences += 1
            bad_triangles = [edge_id[a, b] | edge_id[a, c] | edge_id[b, c]
                             for a, b, c in combinations(range(size), 3)
                             if traces[a] & traces[b] & traces[c]]
            for edges in range(1 << len(indices)):
                edge_patterns += 1
                if any(edges & triangle == triangle for triangle in bad_triangles):
                    continue
                covered = doubletons
                for i, effect in enumerate(pair_effect):
                    if edges & (1 << i):
                        covered |= effect
                assert covered != all_pairs, (traces, edges)
    print(f"{trace_sequences} trace multisets, {covering_sequences} coverage survivors, "
          f"{edge_patterns} support graphs, zero completions")


if __name__ == "__main__":
    main()
