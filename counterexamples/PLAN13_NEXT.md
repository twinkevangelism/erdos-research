# Order 13 continuation after PR 21

The reviewed [PR 21](https://github.com/twinkevangelism/erdos-research/pull/21)
covers connectivity four and five. The remaining bottleneck is connectivity
three. Add an optional necessary canonicality check on internal row edges
under permutations of vertices with equal cross-neighborhood masks.
At each extension, compare the current internal adjacency sequence with
the sequence obtained by swapping two introduced equal-mask rows.
Discard a sequence if the swap makes it lexicographically greater.
A full graph with lexicographically greatest internal sequence in its
row-permutation orbit passes every such prefix test. The restrictions
are safe but do not guarantee a unique graph representative.

Keep existing defaults and archived counts. Before scaling, compare
candidate existence on small orders and repeat the complete order-12
search with the flag. Then benchmark order 13, connectivity three,
one thread, at most five minutes. Store all completion counters or the
last completed profile and explicitly distinguish partial results.
Check that any claimed profile range covers the independent orbit count.

A second optional improvement tests bounded spanning paths from every
vertex, including row endpoints. At order 13 with five independent columns
and eight rows, a spanning path can use only two internal row edges when
both endpoints are rows. A search starting only at columns misses these
witnesses. Compare the first 1,000 incidence profiles with and without
the option before the complete five-minute pilot. Every new pruning
success still requires an explicit path. Path-search timeouts retain
the branch.
