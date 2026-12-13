# Order 14 continuation · issue 19

Under the [independent-set reduction](ORDER12.md), an order-14
counterexample has an independent set of k+2 vertices and k≤6.
The [written boundary lemma](BOUNDARY.md) excludes k=6, pending its
mathematical review. Search k=5,4,3,2,1 separately using the existing
C++20 implementation, one worker, no seed. Keep both opt-in pruning
rules and progress reporting. Bound each pilot at five minutes.
Run k=5 first because the independent orbit count is only 873.

The expected initial profile counts from Burnside enumeration are
873, 718573, 929244, 73551 and 2087 for k=5,4,3,2,1 respectively.
Use exact half-open ranges covering these counts. A killed pilot
leaves its started profile unresolved. Record the latest completed
prefix and keep timeout outputs separate from completed exclusions.
A real candidate must be exported and independently checked.

For balanced cross graphs at k=5 use the opt-in exact root path
test. For other cases use only the bounded path shortcut initially.
Investigate a stronger necessary restriction if a pilot times out
before increasing the CPU cap. Replay completed parameters and
compare to their recorded counters before publication.

The connectivity-four pilot is spending most of its time on early
profiles. Add an optional guided bounded path search as a discovery
heuristic inside the constructive shortcut. Prefer neighbors with fewer
remaining choices, reject an unfinished path when an unvisited vertex
has no remaining neighbor or more than one unvisited vertex is forced
to be the final endpoint. A failure still retains the graph branch.
Only an actual path success may prune it. Benchmark the first 2,000
profiles, compare exact small controls, and retain the existing default.

Refine the guided order on a profile with excess row vertices. Such a
path needs internal row edges. Prefer an available internal row edge
while the remaining bipartition counts require one. Reject a path
prefix with too many independent columns left to interleave, or too
few remaining row edges. All of these checks remain within a positive
path-finding shortcut and cannot by themselves exclude a graph.
Repeat the independent path-decision controls after this change.

The part imbalance at k=4 means every spanning path needs at least one
internal row edge. Add an optional exact test when the partial graph
has exactly one such edge. Cache its result per incidence profile by
the two endpoint row masks. Equal-mask row permutations justify this
cache key. A cached positive result can reject any completion containing
an edge of that type. An exact negative result rejects no graph.
Clear the cache before starting each incidence profile. Benchmark the
first 2,000 profiles before a full pilot, and compare on small cases.

The first exact-edge benchmark missed prefixes that introduce several
row edges simultaneously. Revise the optional certificate test to check
each individual row-edge type appearing in the prefix, against the bare
cross graph. Cache positive and negative results by endpoint masks.
This uses the same soundness argument even when the current prefix has
several edges. Apply it only when a single row edge could suffice
(m≤r+2). At larger part imbalance skip this test and keep the bounded
shortcut. Benchmark the same range again.

The last two variants did not change any exclusion counters on the
2,000-profile benchmark and added runtime. They are exploratory
negative results, kept only in runs/. Retain the simpler guided
degree/endpoints heuristic. Its finite path controls cover every
labelled graph through six vertices against an independent subset DP.

The connectivity-two pilot spends most work on graphs rejected at the
final cut test. Add an optional prefix cut test. If t unintroduced rows
remain and t<k, deleting all t of them and another k−1−t vertices must
leave the fixed prefix connected. This follows directly from required
k-connectivity. Test these subsets before choosing the next row's edges.
For k=2 this only checks that the fixed prefix is connected before
assigning the last row. Validate on all small-order controls, then
benchmark the unfinished k=2 tail with a five-minute cap. This is a
new necessary graph restriction and can justify a further bounded run.

The new prefix cut test completed connectivity two in adjacent ranges
[0,69000) and [69000,73551), with exit zero in each range. For connectivity
three, resume the old pilot at 1169 and benchmark [1169,5000) with both
guided paths and prefix cuts, allowing 120 seconds. This is still a
partial range regardless of whether the benchmark finishes.

A hard incidence matrix has rows 30,30,30,30,29,29,27,27,0.
Its last row cannot reach degree three. Every possible neighbor has
four fixed independent neighbors, so an edge to the zero row would
create an induced six-vertex star. The old search discovers this only
when assigning the last row.

For each matrix, test connectivity in the graph of all allowed edges. Build the graph
containing all cross edges and every row pair whose symmetric difference
has size at most k. Larger differences forbid the row edge by an
induced double star. Every valid completion is a spanning subgraph of
this upper graph. Reject if its minimum degree is below k or if a
(k−1)-vertex deletion disconnects it. This restriction is necessary for every actual completion. Test the hard example, small
controls and a 120-second connectivity-three benchmark before scaling.
