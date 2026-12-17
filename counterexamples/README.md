# A small graph counterexample shortlist

Prepared 13 December 2026. See [the active queue](../CURRENT.md) and [SAT prototype](SAT.md).
The [189 blow-up search](BLOWUPS189.md) covers a complete order-12
twin-class family with no candidate. [133 is now checked through order 14](C4FREE133.md).
The active queue calls for a shortlist refresh before further computation.
The [author's register](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/)
and the [upstream Lean snapshot](https://github.com/google-deepmind/formal-conjectures/tree/8d74a57aadafa82413b97f04af34c2b363427eef/FormalConjectures/WrittenOnTheWallII)
list the following three main conjectures as open. Recheck both before claiming priority.

**First search** — Look for one finite simple connected graph. A Hamiltonian path visits every
vertex exactly once. Targets 199 and 189 both need a graph **without** such a path.
A [previous computation](https://github.com/google-deepmind/formal-conjectures/issues/8744)
reports neither has a counterexample through 11 vertices. Its follow-up also
covers 199 at 12 vertices when the largest induced tree has at most four vertices.

1. [WOWII 199](https://github.com/google-deepmind/formal-conjectures/blob/8d74a57aadafa82413b97f04af34c2b363427eef/FormalConjectures/WrittenOnTheWallII/GraphConjecture199.lean).
   Require largest induced tree order at most vertex connectivity plus two.
   A larger tree contains one of order exactly connectivity plus three by leaf deletion.
   Test only that size. Try connected graphs of order 14–18 with irregular attachments.
   The order-13 run covered all possible connectivities under the written reduction. At 14, the remaining cases are connectivity three and four. For a control use complete bipartite
   K(5,7), which lacks a Hamiltonian path but has a star just one vertex too large.
2. [WOWII 189](https://github.com/google-deepmind/formal-conjectures/blob/8d74a57aadafa82413b97f04af34c2b363427eef/FormalConjectures/WrittenOnTheWallII/GraphConjecture189.lean).
   At every vertex, require the number of even-distance vertices, including itself,
   to be at most one plus the second-smallest degree with multiplicity.
   Reuse the nontraceable family, concentrating on nonbipartite graphs of diameter
   at least three. Skip the [solved variants](https://github.com/google-deepmind/formal-conjectures/pull/9231)
   and check [the partial results](https://arxiv.org/abs/2609.11719) before scaling.
3. [WOWII 133](https://github.com/google-deepmind/formal-conjectures/blob/8d74a57aadafa82413b97f04af34c2b363427eef/FormalConjectures/WrittenOnTheWallII/GraphConjecture133.lean).
   Try small-radius graphs without any four-cycle, including chorded four-cycles.
   In that case each open neighborhood induces a matching and isolated vertices.
   Its independence number is its size minus its edge count. Summing gives
   2m−3t for m edges and t triangles. A violation is n(L−r) < 2m−3t,
   with L the largest induced path **vertex count** and r the radius.
   Finding one induced path of order r+ceil((2m−3t)/n) rules out the graph.
   The Petersen graph and five-cycle meet equality. [Existing reductions](https://github.com/google-deepmind/formal-conjectures/pull/9230)
   cover trees, graphs with a four-cycle and radius at most one separately.

## A useful constraint on separator constructions for 199

Suppose removal of s vertices leaves c ≥ s+2 components. This immediately prevents
a Hamiltonian path. Write k for vertex connectivity. Each component touches at
least k removed vertices, since its external neighbors disconnect it from the others.
Each removed vertex touches at most k+1 components, or one neighbor per component
gives an induced star of order at least k+3. Thus k(s+2) ≤ kc ≤ s(k+1),
so s ≥ 2k and n ≥ 4k+2. In particular, **a minimum cut can never supply this
certificate**. For k=3 we can go further. Do not apply these cut restrictions to other
mechanisms for nontraceability.

### For connectivity three a cut certificate needs at least 22 vertices

This is a written pruning argument for review. It concerns only a cut leaving at
least two more components than the size of the cut. No novelty claim is made.

For each cut vertex x (a member of the chosen set S), write D(x) for
the components of G−S touching x. If x and y are adjacent or D(x) and
D(y) intersect, their symmetric difference has size at most three.
Indeed, join them by their edge or by a shortest path using a single
shared component internally. From each component meeting only one of
the two vertices choose one neighbor of that vertex. These neighbors
are leaves, with no edges across components or to the opposite endpoint.
The resulting tree is induced and must have at most five vertices.

Suppose 6 ≤ s ≤ 9. Call a member of S full if |D|=4 and short otherwise.
The sum of deficits 4−|D| is at most 4s−3c ≤ s−6 ≤ 3. Thus there are
at least six full vertices and at most three short ones. No D is empty.

1. Partition the full vertices by intersection of their sets D. This is an
   equivalence relation. Intersecting four-sets must overlap in at least
   three positions by the symmetric difference bound. Two such overlaps
   in one four-set necessarily meet. Different classes use disjoint
   component sets.
2. A short vertex of size d touching a full vertex by an edge or a shared
   component must share at least (d+1)/2 entries with it. Thus it can
   touch only one full class. If there are at most two short vertices,
   every component touches a full vertex. Every short vertex then belongs
   to a class and all its entries come from that class. Two short vertices
   in distinct classes cannot be adjacent since their sizes sum to at
   least five and their sets are disjoint.
3. With three short vertices they all have size three. A component not
   touching a full vertex must touch all three of them. There can be at
   most one such component. Otherwise each short vertex has at most one
   entry left for full vertices, so none can touch any full vertex, contrary
   to connectivity. Hence each short vertex touches a full class. Two
   short vertices in different classes share at most one component, too
   little for adjacency or even intersection by the symmetric difference
   bound.
4. The graph on S joining adjacent vertices and those sharing a component
   is connected by projection of paths in G. Thus there is only one full
   class. Fix any full vertex. Its four components have at least 4+5·3=19
   incidences with S since the other five full vertices each contribute
   at least three. But every component has at least three incidences, and
   there are at most 4s−3c ≤ 3 incidences beyond those minima in total.
   Four components can have at most 4·3+3=15. Contradiction.

Consequently s≥10 and n≥22. For k=3 at orders 12–18, a viable search
needs nontraceability beyond this particular cut obstruction. At k=2
the first counting argument still applies, but this stronger one does
not. This is a necessary condition, with no claim of existence at 22.

## Current order-14 checkpoint

Connectivity one, two and five completed with no candidate. The
remaining pilots have confirmed prefixes [0,91529) at connectivity
three and [0,88981) at connectivity four. See [the streamed certificates](SAT_STREAM.md) and [earlier resume commands](DEC17.md). Both full cases remain
open. The [written bounds](BOUNDARY.md) also exclude connectivity one
at all orders and the boundary n=2k+4 for every k≥5.

## Pilot and limits

Use a single process. First check all labelled connected graphs through order five
against direct definitions and the explicit controls. For future searches cap
the first exploration at five minutes per family, logging graph encodings and
seeds. Try nonuniform attachments and edits that remove a cut obstruction
while preserving nontraceability. Avoid repeating the split-graph and twin-clique
families discussed in the earlier computation. No exhaustive claim follows
from a sample or a timeout.

Run `python3 -B test_screen.py`, then `python3 -B screen.py petersen.json`.
The input is JSON with an integer n and a list of undirected edges using labels
0 to n−1. The checker accepts orders 2–18. Its exponential steps are intended
for individual graphs. For a candidate save the edge list, reconstruct it
independently and check the original quantifiers with a second implementation.
A candidate flag alone is not a proof.

## Reproducible near miss for both path questions

Run `python3 -B screen.py k5_7.json`. In K(5,7), a path alternates between
parts, so a spanning path is impossible. The maximum even-distance count
is seven, one above the allowed six. The largest induced tree is an
eight-vertex star, one above the allowed seven. Any induced subgraph
with two vertices in each part has a four-cycle, proving the tree upper
bound. Use this example to catch off-by-one errors rather than as a
promising family, since it belongs to solved subcases.

The test suite passed for all 771 connected labelled graphs of orders
two through five, the two tight induced-path controls, this near miss
and four invalid input cases. It checks the small graphs by independent
path permutations, set enumeration and shortest-path calculations.
No counterexample is claimed.

[Two-vertex extension pilot and replay](PILOT.md)
