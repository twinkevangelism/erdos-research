# Exact screening of the 92 marked-K₄ profiles

The [next checkpoint](PROFILE_CHECKPOINT.md) raises the number of
replay-checked exclusions to 75 and leaves 17 profiles.

This pass owns the clique-number-four profiles on issue #3.
The independently investigated clique-number-three case is separate.
The graph criterion is no free ten-set on 41 vertices, with ambient
maximality and singletons excluded. We reuse the formal degree bound
and the written order-23 threshold from the preceding pass.

## Plan

Enumerate the 979 labeled multiplicity vectors directly and choose
the least vector under permutations of the four anchors. Compare
the 92 representatives against the earlier Burnside census.
Group by total anchor deficit and the numbers of doubleton and
tripleton traces. The base bounds are six exterior neighbors per
anchor and at least 15 vertices hit by every three anchors.

First derive arithmetic conditions from the triangle-count bound
on anchor edges. For exact constraint solving, use finite
neighborhood projections instead of generating exterior graphs.
A zero-trace neighborhood is a vector of nonnegative integer
counts, one per nonempty trace, and a degree inside the zero
trace. It uses at most nine neighbors, obeys every residual's
degree bounds, and satisfies the requirements of the degree-nine
anchors. Keep enough information to count unique attachments
and the subsets of an anchor's exterior neighborhood missed by
a zero-trace vertex. Aggregate these vectors by multiplicity,
with per-trace capacities, and try to refute whole profiles
using these necessary conditions. A model of this projection
is only a surviving degree pattern.

Run exact arithmetic screens on the finite profiles with one
thread and a 30-second cap per pass. For any integer solver
exclusion require a replayable small certificate or a
solver-free verification of the contradiction. Record all
remaining profiles and the precise relaxation. Continue
with a more detailed exterior model only when a family has
a strong structural bound or a small finite interface.

## Low-degree anchor links

Every clique transversal in a vertex link has size at least five
when isolated vertices are counted as maximal singletons. If D
were such a transversal with |D| ≤ 4, deleting D and the center
v would leave at least 36 vertices and hence a free nine-set.
Adjoining v gives a free ten-set, since a maximal clique
containing v would meet D. [Local transversal argument](REDUCTIONS.md)

For a marked anchor with degree at most six, keep two vertices
of the anchor triangle in its link and remove the rest. These
two are free in the link because their edge extends to the
third vertex. The resulting transversal has size at most four.
Thus every marked anchor has degree at least seven. If its
degree is seven and an exterior link vertex x is nonisolated,
one can keep x and two vertices of the anchor triangle in the
link. When x sees zero or one triangle vertex, choose a pair
it misses. When it sees two, choose one of those and the one
it misses. Every edge in the retained set extends in the link,
and all of its vertices are nonisolated. Again the local
transversal has size four. Consequently a degree-seven anchor
has four singleton exterior neighbors, all isolated in its
link. Its exterior trace can contain no doubleton or tripleton.

## Row constraints for the first projection

For a fixed anchor i with exterior neighborhood B_i, let L be a
subset of B_i and let Z be the zero-trace fibre. The set
(Q − {i}) ∪ L is contained in N(i) and is free. It is anticomplete
to the vertices of Z missed by L. For |L| = 1, …, 6, the number
of missed zeros is therefore at most 17, 13, 8, 5, 2, 0,
respectively. These are the free-set thresholds from the previous
notes and the elementary free-pair and free-triple bounds.
Sum this inequality over L with prescribed trace multiplicities.
For a zero vertex with x_m neighbors in trace m, the number of
missed choices is the product of binomial coefficients
choose(n_m − x_m, l_m). This preserves the joint restrictions on
a multitrace vertex appearing in several anchor neighborhoods.

For a degree-nine anchor, every zero vertex needs a neighbor in
B_i. If it has only one, the edge to that neighbor is maximal
by the private-clique lemma. Two zero vertices cannot use the
same sole neighbor. They would be nonadjacent and could both
be added to N(i) minus that neighbor. Thus each trace has an
exact per-anchor budget on sole attachments.

For a zero vertex z of degree d in 7 through 9, take a subset W
of the four anchors of size 10 − d. The only possible ambient
maximal clique in N(z) ∪ W that uses at least one anchor consists
of a nonempty subset U of its nonzero-trace neighbors and every
anchor common to U. Otherwise another anchor extends it. Its
common anchor set must be a nonempty subset of W and its total
size at most four. Ignoring adjacency within U gives a necessary
condition based just on the traces of z's neighbors. This applies
simultaneously to all choices of W for the row.

A certificate for an infeasible aggregate relaxation will give
nonnegative integer weights on the resource bounds. Every allowed
row must consume weighted cost strictly greater than the total
weighted budget divided by |Z|. A verifier can enumerate the rows
and check the strict inequality using integers. Model witnesses
for the aggregate as well as arithmetic certificates will be
checked independently of solver arithmetic.

## Overlapping marked cliques

Each tripleton gives a second K₄ by swapping the omitted anchor u
for the tripleton vertex v. The two are nonadjacent and share the
triangle T of the three unchanged anchors. For a chosen vertex
w in T, local clique transversals of N(u) and N(v) are obtained
by removing every neighbor except the other two vertices of T.
The independent-pair price forces |N(u) ∪ N(v)| ≥ 13.

If either u or v has an exterior neighbor adjacent to a vertex
of T, the bound improves to 14. Such a neighbor x sees one or
two members of T. There is a two-set P in T such that P ∪ {x}
is free in the link, even with isolated singleton cliques
counted. If x sees one member of T, take the other two. If it
sees two, take one of them and the one it misses. In the
second case the edge from x to the selected member extends to
the other neighbor in T. If x is common to both u and v, the
same free triple works in both links. If x is private to one,
the other link can still omit P. Thus the union of the
transversals omits all three selected vertices.

At equality |N(u) ∪ N(v)| = 13, both exterior neighborhoods
are also independent. Any edge in either exterior neighborhood
has either a private endpoint x, or both endpoints are shared.
In the first case select x with any two members of T in its own
link and omit the same two in the other link. In the shared
case x is nonisolated in both links and can be selected with
that pair in both. There are no edges from x to T in this
equality case, and the pair in T extends to the triangle.
Either construction would omit three vertices from the union.

Check compatibility with a swapped profile by relabeling the
other 92 profiles, projecting both profiles onto the three
shared anchors, and requiring exactly equal bucket sizes. Each
profile has one specified tripleton record accounted for by
the exchanged vertex. For each bucket, pigeonhole gives a
lower bound on exterior common neighbors of u and v. Compare
that sum with the applicable union bound. Iterate this removal
on all profiles, requiring a possible continuation for every
tripleton of any survivor. This checks a necessary finite
relation without constructing exterior graphs.

## Dense residuals and the counting certificate

For orders at least 19 with β ≤ 6, a K₅ is impossible.
Four of its vertices are free and each has at most two
neighbors outside the K₅. At least six vertices outside
it are anticomplete to the four and contain a free
three-set. Thus a K₄ in these residuals is maximal, as
required when using only proper traces in the counts below.

An induced graph F of order 21 or 22 with β ≤ 6 is K₄-free.
At order 22, three vertices of any marked K₄ would leave nine
anticomplete vertices, enough for a free four-set. At order 21
the three anchors must hit exactly nine exterior vertices
under every omission. Hence the K₄ would have four disjoint
singleton fibres of size three and five zero-trace vertices.
All four anchors have saturated degree six relative to β.
The unique-neighbor argument then forces at least
4(2·5 − 3) = 28 edges between the zero trace and the singleton
fibres. The five zero vertices have total degree at most 30,
so their induced graph has at most one edge and an independent
four-set. Joining an anchor triple contradicts β ≤ 6.

A K₄-free graph of maximum degree six has a red/blue edge
coloring avoiding monochromatic triangles, by Bikov's
minimum-degree bound of eight for minimal K₄-free
(3,3)-Ramsey graphs. Its red edges, with all edges in no
triangle, form a triangle-free spanning graph whose independent
sets are free in F. Thus any such F with β ≤ 6 has at least
51 edges at order 21 and at least 60 at order 22.
[Bikov, Theorem 8.2](https://arxiv.org/abs/1604.03716) · [Radziszowski and Kreher, Table VI](https://repository.rit.edu/article/640/)

The analogous lower bound of 44 edges holds at order 20.
For a K₄-free F use the same argument and Table VI.
If a K₄ occurs, each triple of anchors hits at least eight
of the 16 exterior vertices. With caps of three exterior
neighbors per anchor, there is at most one degree deficit.
If there is a deficit, every nonempty trace is a singleton.
With no deficits there are at most two doubletons and no
tripletons, and two doubletons must be disjoint. In the
full-degree all-singleton case, four saturated fibres force
at least 20 zero-to-singleton edges, in addition to the
18 edges through the anchor. Each pair of distinct singleton
fibres has at least two crossing edges. Indeed, for each
target anchor there cannot be two exterior vertices in the
same other singleton fibre whose only common neighbor
with the target anchor is their own anchor. That would
violate the unique-neighbor injection. In the one-deficit
case, the three saturated fibres force at least 21 edges
from Z, and there are 17 edges through the anchor. The
three pairs of saturated singleton fibres have at least
two crossing edges each. Either case exceeds 44 edges.

With one doubleton at order 20, the two unaffected singleton
fibres each need seven incident zero edges. The two endpoint
fibres need seven each, and the shared doubleton vertex can
account for at most four overlaps. There are thus at least 24
zero-to-nonzero edges, at least two edges in the zero fibre
(α ≤ 3 on five vertices), and 18 edges through the anchor.
With two disjoint doubletons there are six zero vertices, so
the weighted incidence requirement is 4(2·6 − 3) = 36.
At most eight incidences are counted twice, from the two
doubleton vertices of exterior degree at most four. The 28
zero-to-nonzero edges and 18 anchor edges suffice.

For each order-41 profile, write e for e(G[Z]) and x_m for
the number of edges from Z to trace m. Check every integer
e from the Turán bound at independence at most six to
3|Z|. Each residual of order r in {20,21,22} with singleton
fibre A_i requires e + x_i + e(A_i) ≥ L(r) with
L = (44, 51, 60). Since x_i + 2e(A_i) ≤ 6|A_i|, enforce
e ≥ L(r) − 6|A_i| and x_i ≥ 2(L(r) − e) − 6|A_i|.
The bound e(A_i) ≤ choose(|A_i|,2) gives a second lower
bound on x_i. Every trace vertex also has at least
max(0,|Z|−17) neighbors in Z by the one-support union bound.

For each nonempty subset J of the saturated anchors, require
Σ_m |m∩J| x_m ≥ |J|(2|Z|−6). Maximize the left-hand side over
the individual lower and upper bounds and the total budget
Σ_m x_m ≤ 9|Z|−2e. Filling available capacity in descending
weight order is exact for this weighted bound. It provides a
small integer certificate when all e are ruled out. A separate
optional linear-integer solver then enforces all anchor
inequalities jointly on the surviving intervals. Its UNSAT
results require arithmetic replay before they can be promoted.

### Order 19 also forces at least 37 edges

For a K₄-free residual use Bikov and Table VI as above. If it
contains a marked K₄, apply the same argument at order 19.
Each triple now hits at least seven vertices, so
3D + 2p + 5t ≤ 8, where D is the sum of exterior deficits below
three. The following bounds use the edges through Q, the
weighted zero-to-support incidences, and, as needed, crossings
among singleton fibres. For a saturated anchor the exterior
neighborhood has size three. For any other singleton fibre
A_j, all but at most one vertex must touch the saturated
anchor's exterior neighborhood. Otherwise two vertices
would have the same sole common neighbor, their anchor q_j.

| D | p | t | Edge lower bound | Counting detail |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 42 | Twelve zero edges and two edges between each pair of singleton fibres |
| 0 | 1 | 0 | 39 | Sixteen zero edges, at least one zero-internal edge, two crossings between the unaffected fibres and at least one crossing from a chosen unaffected fibre to each endpoint singleton fibre |
| 0 | 2–4 | 0 | 38 | At least 20 zero edges after doubleton discounts |
| 0 | 0–1 | 1 | 40 | At least 22 zero edges after tripleton and doubleton discounts |
| 1 | 0 | 0 | 41 | Fifteen zero edges, six crossings between saturated singleton fibres and three to the deficient fibre |
| 1 | 1 | 0 | 38 | Seventeen zero edges and two zero-internal edges. If both doubleton endpoints are saturated, two crossings from their singleton fibres to the unaffected saturated fibre. Otherwise there is no doubleton discount and there are at least 21 zero edges |
| 1 | 2 | 0 | 39 | Nineteen zero edges and three zero-internal edges |
| 1 | 0 | 1 | 38 | Twenty-one zero edges |
| 2 | 0 | 0 | 38 | With two unit deficits, fourteen zero edges, six crossings and two zero-internal edges. A single double deficit gives three saturated singleton fibres and at least twenty-one zero edges |
| 2 | 1 | 0 | 38 | The equality argument below |

For the last row both omissions of saturated anchors must have
no repeated incidence. The two deficits cannot occur at one
anchor because then three omissions would have no repeat.
Hence the doubleton b belongs to the two saturated anchors.
There are six zeros. Write q for the number of its zero
neighbors. The two saturated-anchor requirements force at
least 18−q zero-to-nonzero edges. Each of the two deficient
singleton fibres, of size two, must have an edge to each of
the two saturated exterior neighborhoods. Without their
shared vertex b these are four distinct edges. An edge to b
can save one, and b has at most 4−q nonzero exterior neighbors.
Thus at least q edges are needed for those requirements.
There is also an edge between a saturated singleton fibre
and the other saturated exterior neighborhood. This extra
edge has no endpoint in a deficient singleton fibre. There
are at least three zero-internal edges by α(Z) ≤ 3 and 16
edges through Q, giving at least
16 + (18−q) + (q+1) + 3 = 38 edges.

Two further bounds tighten the intervals. For every exterior
vertex v, its neighbors in Z are free and anticomplete to every
anchor triple, so d_Z(v) ≤ 6 even for a shared trace.

For an anchor of degree eight, among the exterior singleton
vertices nonisolated in its link, every pair must be adjacent
and its edge must be maximal in the link. Otherwise the two
vertices, together with a pair of the three other anchors,
would be a free four-set in that link, even when counting
isolated singleton cliques. This would give a local transversal
of size four. No triangle can consist of three such vertices,
so e(A_i) ≤ 1 at degree eight. At degree seven A_i is
independent by the earlier link argument. At degree nine,
each of the 31 nonneighbors other than the center has a
common neighbor and at most nine have just one. The boundary
of its neighborhood therefore has at least 53 edges.
The maximum degree gives the upper estimate 72 − 2e(N(i)).
Consequently e(N(i)) ≤ 9, of which three are anchor edges and
Σ_{m containing i} (|m|−1)n_m are fixed spokes inside the link.
This also bounds e(A_i).

## Coupling through a free six-set in Z

Every exterior vertex w of nonempty trace must have a neighbor
in each free six-set T of Z. Otherwise choose an anchor i in
w's trace. The four-vertex choice (Q − {i}) ∪ {w} is free,
since any clique that uses w and other anchors extends to i,
and the anchor triple itself extends to Q. It is anticomplete
to T, producing a free ten-set. Consequently β(Z − N(w)) ≤ 5.
This uses ambient freeness, and a free set in the indicated
induced subgraph is ambient-free.

At orders 15, 16 and 17, a graph of free number at most five
cannot contain a K₅. Four of its vertices are free and leave
at least six vertices anticomplete to them outside the K₅,
which supply a free pair. Thus a K₄ there is maximal.
At 16 or 17, a marked K₄'s anchor triple leaves
at least six anticomplete vertices because each anchor has
at most two exterior neighbors. At order 15 the anticomplete
set can have at most five vertices, forcing all four anchors
to have disjoint exterior fibres of size two and degree five.
There would then be three zero-trace vertices whose incidences
to the four saturated anchors total at least
4(2·3−2) = 16, exceeding the degree budget of 15.
The triangle-free spanning argument using Bikov therefore
gives edge thresholds 25, 32 and 40 at orders 15, 16 and 17.
[Ramsey edge counts at order 15](https://repository.rit.edu/article/643/) · [Graver and Yackel, order-16 bound](https://doi.org/10.1016/S0021-9800(68)80038-9) · [Order-17 catalogue and earlier audit](OMEGA4.md)

A minimum zero-internal degree d₀ follows by summing the
four residual degree bounds from the previous note.
If w has k zero neighbors, deleting them removes at least
kd₀ − choose(k,2) internal edges of Z. For any fixed e, rule
out each k for which e − kd₀ + choose(k,2) falls below
the applicable edge threshold for order |Z|−k. Feed the
least possible k back into the exterior capacities.

## Applying both sides of the residual degree bound

For every residual R_i, the degrees on the zero side give
2e + x_i ≤ 6|Z|. The degrees on the singleton side give
x_i + 2e(A_i) ≥ |A_i| max(0, |R_i|−18).
Bound e(A_i) by the same local link bounds used above. Applying
the one-support argument to an entire trace class with h
vertices also yields x_m ≥ |Z| − MISSED_LIMIT[h].
For each anchor use the same inequality on the union of any
collection of its trace classes, as well as the stronger
saturation bound when applicable. These constraints keep
both tails of every density inequality in the integer check.

## Coupling through occupied attachment slots

For a saturated anchor i, call a support slot occupied if
some zero vertex has it as its sole neighbor in B_i. The
unique-neighbor rule gives distinct zero references for
these occupied slots. A different zero vertex using an
occupied slot cannot be adjacent to its reference, since
their two edges to the slot would then put the reference's
lone edge in a triangle.

Consider a two-slot mask H in B_i. All zeros with exactly
that neighbor set are mutually free, since cliques contained
in that class extend to either common neighbor. Joining
them to N(i) minus the two slots allows at most two such
zeros. If a slot in H is occupied, its reference can join
them, so there is at most one. If both are occupied and
a zero uses exactly H, the two references must form a
globally maximal edge. Otherwise those two references and
the zero are a free triple and give a free ten-set.

Let u_i be the number of occupied slots and w_i the number
of two-attachment zeros at anchor i. At least
L_i = max(0,w_i−u_i(6−u_i)−2 choose(6−u_i,2)) distinct
lone edges are required among the u_i references. The lone
edge graph is triangle-free, so L_i ≤ floor(u_i²/4).
An internal zero edge can discharge at most one requirement
for each anchor at which both endpoints are references.
If u(z) counts the anchors assigning a sole slot to z, then
2Σ L_i ≤ Σ_z d_Z(z)u(z). These whole-profile constraints
couple the zero graph to the degree and attachment model.

An independent certificate pass attacks the integer solver's
rejections at each surviving integer e separately. Relax the
multiplicities to nonnegative rationals and retain the degree
sum, incidence intervals, missed-subset capacities, and
anchor saturation inequalities. A nonnegative weighted sum
of these inequalities is a certificate if every allowed local
row has |Z| times its weighted use strictly greater than the
weighted budget. The verifier uses integer arithmetic only.
If a rational relaxation survives, the integer result keeps
its solver-only status for that e.

## Order-22 catalogue projection

A residual of order 22 must contain a triangle-free spanning
Ramsey (3,7;22) graph. For the surviving profiles with such a
residual, the singleton fibre has five or six vertices.
Enumerate every corresponding cut of each of the 191 supplied
catalogue graphs, recording the edge counts on either side
and across the cut. The retained triples are the Pareto
minima. An original residual must dominate at least one of
those triples componentwise, since the catalogue graph is
its spanning subgraph. This tests the two size cases
simultaneously in 191(choose(22,5)+choose(22,6)) partitions,
with a one-thread 30-second cap. Catalogue completeness is
the published input. Verify each supplied record is
triangle-free and has no independent seven-set before using it.
[Published catalogue](https://repository.rit.edu/article/640/) · [McKay's records](https://users.cecs.anu.edu.au/~bdm/data/r37_22.g6)

The same catalogue also constrains the cumulative degree counts.
Write H₄ and H₅ for the numbers of vertices of degree at most
four and at most five in a residual of order 22. Each catalogue
record, and hence any supergraph of that record with maximum
degree six, satisfies (H₄,H₅) ≤ (0,12) or (H₄,H₅) ≤ (2,4),
componentwise. The audit checks both envelopes directly.
If (h₄,h₅) are the corresponding counts in the zero fibre and
(H₄*,H₅*) is the chosen envelope, the singleton fibre can
supply at most min(|A_i|,H₄*−h₄) + min(|A_i|,H₅*−h₅) total
degree deficit below six. Its required deficit is at least
6|A_i|−x_i−2U_i, where U_i is the bound on e(A_i). The shared
rows can enforce this disjunction for every order-22 residual.
It cuts off a saved row model with ten zero vertices of degree
at most five, one of degree four, in the same residual. A new
row model exists for that profile.

The unused-slot term simplifies to 5(6−u_i). Thus the
lone-edge coupling also has a solver-independent linear
relaxation. Since floor(u_i²/4) ≤ 3u_i/2 for 0 ≤ u_i ≤ 6,
we get 2w_i + 7u_i ≤ 60. For every subset J of saturated
anchors, 2Σ_{i∈J}(w_i+5u_i) is at most
60|J| + Σ_z d_Z(z)u(z). These constraints can enter the
weighted arithmetic certificates directly.

As a solver-free follow-up on the remaining integer rejections,
try row elimination at each unresolved edge count. If every
remaining row consumes at least m of a resource with budget B,
any row of cost greater than B−(|Z|−1)m is impossible. Apply
this to each single constraint and to the sum of each pair
of constraints. Any recorded deletion can be replayed
against the row set then still available. This pass has a
30-second cap and uses no new graph search.

## Results by structural family

The first screen excludes two canonical profiles. The residual
edge bounds and common capacity inequality exclude 58 more,
covering every possible integer e for each of those profiles.
The weighted certificates exclude nine more profiles by checking
27 edge counts across 14 solver-rejected profiles. The table
classifies each profile by its first recorded exclusion or the
status of the coupled row projection.

| Total anchor deficit D | Profiles | Anchor link | Residual arithmetic | Replayed row weights | Solver-only rejection | Row model |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 38 | 0 | 22 | 3 | 3 | 10 |
| 1 | 29 | 0 | 19 | 5 | 1 | 4 |
| 2 | 19 | 2 | 13 | 0 | 1 | 3 |
| 3 | 5 | 0 | 3 | 1 | 0 | 1 |
| 4 | 1 | 0 | 1 | 0 | 0 | 0 |
| Total | 92 | 2 | 58 | 9 | 5 | 18 |

Both two-tripleton families are excluded by residual arithmetic.
Only two profiles with any tripleton remain. Both have D = 0
and t = 1, with p equal to zero or one. Among the profiles with
four or more doubletons, two with (D,p,t) = (0,4,0) still need
independent certificates. All other such profiles are excluded.
The 18 feasible projections have zero fibres of sizes
13, 14, 15 and 16 in counts 1, 2, 8 and 7 respectively.

The order-22 catalogue cut counts eliminate no additional edge
count from the 32 profiles surviving the residual screen. The
cumulative degree envelopes retain the same 18 row-feasible
profiles. The overlap test keeps all 90 profiles tested
after the anchor-link screen, and separately keeps all 18
profiles with coupled row models. Trying weighted certificates
with the additional lone-edge inequalities did not complete
within 30 seconds. A separate solver-free pass over the nine
unresolved e values tried deleting rows using every single
inequality and every pairwise sum of the inequalities, including
the extra linear lone-edge inequalities. It deleted no rows.

There are 23 profiles without a replay-checked exclusion. Five
are UNSAT in the coupled integer model, with nine e values
still uncovered by weighted certificates. The other 18 have
arithmetically checked row models. A row model specifies counts
of neighbors by trace. It does not impose a single compatible
adjacency graph on the zero fibre and all the singleton fibres.
In particular, the assignment of occupied slots across anchors
and the adjacency needed to realize lone edges are still open.
The small zero fibres and the two remaining tripleton profiles
give finite interfaces for testing this next level of coupling.
Clique number three is a separate open case.

## Verification and reproduction

Lean verifies `Erdos151.sole_attachment_maximal` and
`Erdos151.sole_attachments_injective` for saturated free sets
of arbitrary size. Both `lake build` and
`lake env lean Verify.lean` completed under the committed
toolchain and manifest. Lake reported a local change limited to
`AGENTS.md` in the cached Formal Conjectures dependency. The two
declarations report only
`propext`, `Classical.choice`, and `Quot.sound` on import.
The residual density proofs and profile inequalities above
are written arguments with the cited published inputs.
The profile counts and arithmetic replay are computational.

From the repository root, using Python 3.13.5 and the Z3
4.13.3.0 shared library for the solver runs:

```sh
mkdir -p .scratch
timeout 30s python3 problem151/profile_screen.py --json > .scratch/k4-census.json
cmp .scratch/k4-census.json problem151/profile_census.json
timeout 30s python3 problem151/residual_count.py --arithmetic-only problem151/profile_census.json
timeout 30s python3 problem151/residual_count.py --json problem151/profile_census.json > .scratch/k4-residual.json
timeout 30s python3 problem151/profile_projection.py --milliseconds 2000 .scratch/k4-residual.json > .scratch/k4-rows.jsonl
timeout 30s python3 problem151/profile_projection.py --replay-models problem151/profile_rows.jsonl .scratch/k4-residual.json
timeout 30s python3 problem151/projection_certificates.py --replay problem151/profile_weighted_certificate.json
timeout 30s python3 problem151/profile_swaps.py problem151/profile_census.json
```

The enumeration visits all multiplicity vectors satisfying the
anchor caps and triple-union floors, then takes the minimum
under all 24 label permutations. The residual screen checks
all e from the independence-based Turán bound through 3|Z|.
The row solver checks all remaining e in each profile in one
disjunction and treats the row variables as nonnegative integer
multiplicities. The recorded run completed all 32 calls in
4.494 seconds. A repeat with a 500 ms per-profile cap returned
one timeout. The 2,000 ms cap above reestablished all 32 verdicts. Every returned model is independently
substituted into the aggregate constraints. The checked models
and solver verdicts are in [the row checkpoint](profile_rows.jsonl).
The weights in [the arithmetic certificate](profile_weighted_certificate.json)
are replayed without loading Z3. Certificate generation from the row
checkpoint took 10.772 seconds. The extended search is available
with `--lone-linear`. All runs were single-threaded and used no
random seeds or graph-level exhaustive search.

For the catalogue audit, save McKay's graph6 file linked above
as `.scratch/r37_22.g6`. Its SHA-256 is
`228d886ee01b3003d90c768af57804954f7adccbca901a3eeb3c69ccc020e8c5`.
The one-thread audit with GCC 14.2.0 examined 5,029,794 size-five
cuts and 14,251,083 size-six cuts in about 1.06 seconds.

```sh
g++ -std=c++20 -O3 -Wall -Wextra -Wpedantic problem151/catalogue_cuts.cpp -o .scratch/k4-catalogue
timeout 30s .scratch/k4-catalogue .scratch/r37_22.g6 > .scratch/k4-cuts.csv
cmp .scratch/k4-cuts.csv problem151/profile_catalogue_cuts.csv
timeout 30s python3 problem151/residual_count.py --catalogue problem151/profile_catalogue_cuts.csv problem151/profile_census.json
timeout 30s python3 problem151/profile_projection.py --catalogue-degrees --milliseconds 2000 .scratch/k4-residual.json > .scratch/k4-degree-rows.jsonl
```
