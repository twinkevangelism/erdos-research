# Order-41 structural follow-up

Write β for the maximum size of a set containing no entire nontrivial
ambient maximal clique. A candidate has β ≤ 9. The clique-number-four
lane is one part of the order-41 search.

## A short independent order-23 reduction

Every graph on at least 23 vertices has a free seven-set, using the
published R(3,7) = 23. It suffices to work at order 23
because an induced free set is ambient-free. Suppose β ≤ 6, so every
degree is at most six. If an edge xy is in at least three triangles,
{x,y} is free and its closed neighborhood has size at most 6 + 6 − 3 = 9.
The at least 14 vertices outside that closed neighborhood contain a
free five-set by the previously verified threshold. Adding x and y
gives a free seven-set. Thus each edge is in at most two triangles.

For completeness, the usual two-coloring argument for that last
class works as follows. Construct a multigraph with one vertex per
triangle and a dummy vertex. For each G-edge in two triangles, join
the two triangle vertices. For each G-edge in one triangle, join its
triangle vertex to the dummy. Each triangle vertex has degree three.
Add an auxiliary vertex adjacent to all odd-degree vertices, including
the dummy if necessary. Every edge lies in the component of the auxiliary vertex, which meets
each triangle vertex. All degrees are even. Alternate red and blue on an Euler tour started at the
auxiliary vertex. Each triangle vertex has two incident edges of each
color, so after removing its auxiliary edge its three original edges
use both colors. If there are no triangles, take all graph edges red.

Transfer these colors to G and color the edges in no triangle red. The
red spanning graph is triangle-free and meets every nontrivial ambient
maximal clique in an edge. For a two-clique its edge was in no triangle.
A larger clique contains a triangle using red. The red graph has an
independent seven-set by R(3,7) = 23, hence G has a free seven-set.
This independently reconstructs an order-23 reduction with a short
proof. The edge-at-most-two triangle coloring is an established
ingredient. [Edge-two-triangle case and earlier order-23 work](https://erdosproblemaday.com/day/151-reasoning-run-and-the-n39-claim) · [Graver and Yackel, R(3,7)](https://doi.org/10.1016/S0021-9800(68)80038-9) · [Cariolaro, R(3,6)](https://ajc.maths.uq.edu.au/pdf/37/ajc_v37_p301.pdf)

### Incidence consequences

Every free triple T in a candidate satisfies |N[T]| ≥ 19, since a
larger anticomplete residual at order 23 would give a free ten-set.
This applies to every triple inside any open neighborhood, every
independent triple, and every triple inside a K₄.

Fix a K₄ Q. For every omitted anchor i, the other three anchors
must hit at least 15 distinct exterior vertices. Let D be the
sum of the deficits of the four exterior anchor degrees below six.
Let p count exterior vertices adjacent to exactly two anchors and
t count those adjacent to three. Across the four omissions a
doubleton contributes two repeated incidences and a tripleton five.
The sum of the four repeat-and-deficit budgets gives
3D + 2p + 5t ≤ 12. In particular t ≤ 2. If t = 2, its two masks
miss distinct anchors and D = 0. There can be at most one
doubleton. If present, it uses exactly the two missed anchors.
These are static necessary constraints for a marked K₄.

For the shared residual Z of zero-trace vertices, let A_i be the
singleton fibre at anchor i and let R_i = Z ∪ A_i. We have
β(G[R_i]) ≤ 6. If v ∈ R_i, then d_Ri(v) ≥ |R_i| − 18, because
otherwise a free six-set outside its closed neighborhood extends
by v. In particular each z ∈ Z satisfies
3 d_Z(z) ≥ 4|Z| + Σ_i |A_i| − 81, by summing these four inequalities
and using d_Z(z) + Σ_i d_Ai(z) ≤ 9. This couples the four
restrictions through the degrees of the same vertices.

The existing Burnside count will be rerun with incidence thresholds
14 and 15, in addition to 12 and 13. This enumerates only multisets
of the 14 possible nonempty proper traces, with anchor degree cap six
and one multiplicity per permutation orbit. It uses one thread
and a 30-second cap. Entire incidence profiles can be discarded
when they miss the threshold on any omission.

## Further candidate restrictions

The same argument yields β ≥ 8 at order 29 and β ≥ 9 at order 36.
If β ≤ 7 at order 29, the maximum degree is seven. An edge in at
least three triangles leaves at least 29 − 14 + 3 = 18 vertices
outside the closed neighborhood of its free endpoints, supplying
a free six-set. If β ≤ 8 at order 36, the same calculation leaves
at least 36 − 16 + 3 = 23 vertices, supplying a free seven-set.
In each case all edges are in at most two triangles, so the
Euler coloring and the corresponding triangle-free Ramsey bound
finish the proof. [Grinstead and Roberts, R(3,8) ≤ 29 and R(3,9) = 36](https://doi.org/10.1016/0095-8956%2882%2990055-7)

A 41-vertex candidate therefore has minimum degree at least five.
A vertex of degree at most four could otherwise extend a free
nine-set outside its closed neighborhood. If uv lies in t ≥ 1
triangles, then its endpoints are free. Their anticomplete
residual has size at most 28, since 29 vertices would supply a
free eight-set. Thus d(u) + d(v) − t ≥ 13 and in particular t ≤ 5.

For a vertex v, let t(v) be the minimum size of a set D_v meeting
every maximal clique of G[N(v)], including isolated vertices
as singleton cliques. For any independent I, a free set outside
I ∪ ⋃_{v∈I} D_v can be joined with I. A new maximal clique would
have exactly one vertex v in I and its remaining vertices would
form a maximal clique of G[N(v)] avoiding D_v. Hence every t(v)
is at least five, and for nonadjacent u,v the union of any two of
these transversals has size at least eleven. In particular
vertices with t(v) = 5 form a clique, and if nonadjacent vertices
have t(u) = 5 and t(v) = 6 their minimum transversals are disjoint.

### Vertex separators

A candidate is 5-vertex-connected. Moreover a five-vertex cut
can only separate one degree-five vertex from a connected graph
on 35 vertices. The cut is then exactly that vertex's independent
neighborhood.

For this, the upper order bounds at β = 1, 2, …, 8 are
2, 5, 8, 13, 17, 22, 28, and 35. The first follows because
three vertices contain a free pair. For the second, a graph
with β ≤ 2 has maximum degree two. A triangle component would
give two free vertices which extend by any vertex outside the
component, while a triangle-free graph on six vertices has an
independent triple. The remaining bounds were established above
or in the previous Lean reductions and the order-18 argument.

If a residual graph after a deletion splits into two nonempty
anticomplete sides, their free-set capacities sum to at most
nine. Ordering the two capacities, the greatest order is 37,
and an order of at least 36 requires capacities one and eight.
Thus a cut of size at most three is impossible. A four-vertex
cut leaves a side of order two with capacity one, hence an edge.
Minimum degree five makes both endpoints adjacent to all four
cut vertices. That edge violates d(u) + d(v) − t ≥ 13.

A five-vertex cut leaves the small side of order one or two.
In the order-two case the endpoints of its edge have degrees
at most six and each meets at least four of the five cut
vertices. They have at least three common neighbors, again
contradicting the supported-edge inequality. The singleton
case gives a degree-five vertex. Any edge in its open
neighborhood would allow a transversal of size four there,
contradicting t(v) ≥ 5. The other side has capacity at most
eight and order 35. If it split further, the same order
bounds with total capacity eight would give at most 30
vertices. Consequently it is connected.

### Degree-eight neighborhoods allow at most three extensions

Suppose four vertices Q are individually admissible extensions
of a free eight-set S in a K₅-free order-41 candidate. They form
a K₄. The six-support proof gives the stronger fact that each Q
pair needs a doubleton support or an edge between two distinct
triple supports in S. Use p and t for the exterior doubletons
and tripletons of Q in the whole graph. If t = 2 then p ≤ 1
from 3D + 2p + 5t ≤ 12, and the two tripletons can jointly
cover at most one more pair. If t ≤ 1, no pair can be covered
by two tripletons, so p ≥ 6 and the same inequality forces
p = 6, t = 0 and D = 0. There is precisely one doubleton of
each pair type, all six are in S, and each anchor has three
singleton neighbors. Thus the only possible activated trace
profile has 19 zero-trace vertices, three singleton neighbors
per anchor, and those six doubletons.

Now put S = N(v) with d(v) = 8. The center v is outside Q
because the four Q vertices form a clique disjoint from N(v).
It has zero trace, and at most two of its neighbors can be in
any residual R_i = Z ∪ A_i, since its other six neighbors have
doubleton traces. Each R_i has order 22 and must have β ≤ 6.
Deleting the closed neighborhood of v from R_i leaves at
least 19 vertices. By `Erdos151.free_six_of_nineteen`, a free
six-set there joins v, a contradiction. This proves the stronger
guarded SAT cut |X(N(v))| ≤ 3 at degree eight on the stated
Ramsey inputs. The Lean six-support theorem below supplies its
local premise. The global incidence argument here is a written proof.

## Remaining clique-number cases

The three clique-number-five profiles now have an independent
reconstruction in [the clique-five proof](CLIQUE5.md). The proof
uses the audited order-17 degree bound and the published uniqueness
of the order-13 Ramsey base. The K₆-free theorem handles all larger
clique numbers. Since the triangle-free case follows from the
published R(3,10) ≤ 41, clique numbers three and four remain once
these inputs are applied.

For clique number three, a candidate must contain an edge in three
through five triangles. The local transversal prices above couple
its links. A route to an independent exclusion is to characterize
minimal subgraphs with no triangle-avoiding red/blue edge coloring
under those codegree and neighborhood constraints. That exclusion
reported by Yi remains outside this audit. For clique number four,
the 92 remaining marked-clique incidence profiles still permit
joint residuals. The most useful cuts now involve the shared
zero-trace set Z and simultaneous attachments, with the new
three-extension bound as a cheap guard.

## Bounded incremental SAT plan

Use each of the two order-41 graphs archived in the previous probe.
Fix its marked K₄ and degree sequence. Construct up to eight
edge-disjoint degree-preserving switches, so the search space per
base is at most 256 labeled graphs. Choose deterministically from
valid two-edge switches and give priority to moves adding an edge
inside the first free ten-set returned by the existing fixed-graph
solver. The switches agree on no changed edge, so every bit
assignment defines one simple graph of the required degree sequence.

Use one persistent Z3 session for each family. A model determines
the switch bits. If it creates a K₅, assert that its five-set cannot
be a clique. Otherwise ask the fixed-graph solver for a free
ten-set. Add one constraint requiring that a clique of size two
through four inside this ten-set be globally maximal. Each clique
selector is determined by all internal edges and all possible
one-vertex extensions in the 41-vertex graph. This is a constraint
on the entire family, unlike blocking only the current model.
Stop at a solver terminal verdict or 16 models per family under
a 30-second outer cap. The fixed-graph solver gets at most five
seconds per call. There is no randomness.

Record the model masks, separating sets, and how many family
members each clause removes. If Z3 returns UNSAT, replay each
learned cut against every switch assignment using direct
ambient maximal-clique tests on the recorded sets. Only that replay
can certify exclusion of the finite switch family. Use the published
probe graphs as controls, including the previously checked free
ten-sets. A SAT-unknown or timed-out fixed-graph step is inconclusive.

## Checked results

Lean 4.33.1 built `Erdos151.six_supports_of_four_extensions`,
`Erdos151.six_supporting_neighbors`, and the direct SAT specialization
`Erdos151.order41_degree_eight_six_supports`. All three used only `propext`,
`Classical.choice` and `Quot.sound`. Their finite counting core
enumerates 81 multiplicity patterns and 64 pair graphs using
`decide +kernel`. The graph proof translates global maximality
and supports into that finite lemma. The order-23, incidence and
clique-five arguments above are written proofs.

The Burnside run counted, in order of minimum exterior hits
12 through 15, 4,438, 1,351, 372, and 92 orbits, starting from
102,021 without a coverage cut. The corresponding counts with
anchor labels retained are 82,223, 22,443, 5,175, and 979.
The one-thread Python 3.13.5 run used a 30-second cap and
completed in 8.555 seconds.

Both incremental sessions returned UNSAT and their raw replay
excluded all 256 assignments in each family. The first used
three free ten-sets and one K₅. The second used six free ten-sets.
One first-family clause excluded 176 assignments still in play.
The one-thread Z3 4.13.3.0 run and replay together took 0.561
seconds with a 30-second cap. [Replay certificate](incremental_probe.json)
The certificate is specific to the two prescribed switch families.

```bash
lake build
lake env lean Verify.lean
timeout 30s python3 problem151/anchor_profiles.py
g++ -std=c++20 -O3 -Wall -Wextra -Wpedantic problem151/search.cpp -o .scratch/erdos151-search
timeout 30s python3 problem151/incremental_probe.py --solver .scratch/erdos151-search
timeout 30s python3 problem151/incremental_probe.py --replay problem151/incremental_probe.json
```
