# Joint realizability of the marked-K₄ residuals

## Plan

Resume the order-41 no-free-ten condition in
[the search statement](PLAN.md) and the 75 checked exclusions
at [the preceding checkpoint](PROFILE_CHECKPOINT.md).
The unique 13-zero vector has four disjoint singleton fibres
of size six and all anchor degrees nine. This is the priority
case on issue #3. The other 16 profiles provide controls and
a subsequent application of the general constraints.

Use one edge variable for each pair of 41 vertices. Fix the
four anchors and their traces, so every graph in a profile
has a labelling in the model. The same variables must realize
all four induced residuals. Encode degree bounds, the range
of zero-internal edges, residual degree and density bounds,
and the local restrictions derived below. On each returned
graph check the residuals and the full graph for free sets,
then constrain the indicated vertex sets. The cuts have to
hold in every candidate, including graphs with different
adjacencies on those sets. Record the cut sequence so the
CNF can be regenerated for independent checking.

Start with the unique 13-zero profile and run one SAT thread
with a 120-second total cap, at most 150 returned models and
at most five seconds per individual solve. Use the published
checkpoint input without fixing any one of its row models.
Use a graph with a free set and a small contradictory CNF as
controls for separation and proof replay. Record timeouts as
unfinished. A full-graph SAT model can be called an order-41
counterexample only after an independent definition-level
check. An UNSAT result requires replay of a proof against the
regenerated CNF. No raw graph enumeration is planned.

## Sparse zero-fibre experiment plan

The independent-six obstruction reduces the priority case to a
finite order-13 zero-fibre catalogue. The previous arithmetic
places e(Z) in 8 through 18. First enumerate the degree-at-most-six
graphs with 8 through 14 edges, up to isomorphism, with a 45-second
cap. Screen using free seven-sets and the capacity of globally
maximal edges into the rest of the graph. Check the resulting
fixed-zero graphs in increasing edge count with the shared
residual encoding. A checked graph refutation can be replayed
from its graph6 record and a SAT proof. The first fixed-graph
blocks are the two order-13 records with 12 edges, then up to
14 records with 13 edges. Treat larger blocks separately after
measuring the proof size and solver time in these smaller blocks.

## A lone edge into every independent six-set

An edge is lone if no triangle contains it, equivalently if it is
a globally maximal two-clique. Let S be any independent six-set
in the zero fibre Z, and take any exterior w with nonempty trace.
Choose a neighbor i of w in the marked K₄ Q. The ten-set
S ∪ (Q − {i}) ∪ {w} needs a globally maximal clique. Any clique
using w and some anchors extends by i, as does any clique using
only anchors. The zero vertices are independent and anticomplete
to the anchors. The required clique therefore has exactly two
vertices, w and a vertex of S.

For each exterior w, let L(w) be its lone neighbors in Z.
The set L(w) is independent, since a zero edge between two such
neighbors would create a triangle with w. It hits every
independent six-set in Z. This applies to all 17 surviving
profiles and all nonempty traces. Lean verifies
`Erdos151.lone_attachment_to_independent_of_clique` with variable
marked-clique and independent-set sizes. Both build commands passed,
and the axiom report lists only `propext`, `Classical.choice`,
and `Quot.sound`.

Fix Z, and let L range over the inclusion-minimal independent
sets hitting every independent six-set. A viable L(w) contains
one of these L. Every C ⊆ Z therefore satisfies

    |V(G) − (Z ∪ Q)| · min_L |C ∩ L| ≤ ∑_{z ∈ C} (9 − d_Z(z)).

The left side sums mandatory lone incidences over the exterior.
The right side is the capacity supplied by the zero vertices.
If no L exists, the profile cannot realize this Z. If Z has
independence at most five, the empty L makes the inequality
vacuous. The checker searches every C and computes the minimum
over all L. A violation is a finite obstruction without SAT.

## The smallest zero graphs by hand

For the 13-zero profile, e(Z) ≥ 8 by Turán's theorem applied
to the complement at independence at most six. Equality forces
K₃ + 5K₂, which has a free seven-set. Therefore e(Z) ≥ 9.
At e(Z) ≤ 10, any K₄ in Z leaves at least 15 − e(Z) independent
vertices anticomplete to it. Delete at most one exterior endpoint
per non-clique edge, then take three vertices in the K₄. This
gives a free seven-set, so the small zero graph is K₄-free.

Bikov's minimum-degree bound gives the triangle-free spanning
reduction from the earlier density argument. If Z contains a
triangle, the spanning graph loses at least one edge and still has
independence at most six. A triangle-free graph with that independence
bound on 13 vertices has at least nine edges by the same Turán
equality. At e(Z) = 9 this already shows triangle-freeness. At
e(Z) = 10, the only possible projection with a lost edge is the
nine-edge graph below. Adding an edge to create a triangle requires
a chord of its C₅. That component then has a free three-set.
For the chord 0–2 on cycle 0,1,2,3,4, use {0,1,3}.
Together with the four isolated edges this gives a free seven-set.
Thus the ten-edge graph is also triangle-free.
[Bikov, Theorem 8.2](https://arxiv.org/abs/1604.03716)

A triangle-free Z with independence at most six cannot be
bipartite. Let C be a shortest odd cycle, necessarily induced.
Deleting one exterior endpoint per edge outside or crossing C
leaves at least 13 − e(Z) exterior vertices independent and
anticomplete to C. At nine edges this forces a C₅. At ten edges
it permits C₅ or C₇. In the nine-edge case, a crossing edge is
impossible. Omit its cycle endpoint to save one exterior deletion,
while retaining an independent pair on the cycle. This would
give seven independent vertices. The eight remaining vertices
with four edges must be a matching. Two incident edges would
give a cover of at most three vertices, hence independence
at least five. The result is C₅ + 4K₂.

At ten edges the same saving rules out any crossing at a C₇,
giving C₇ + 3K₂. At a C₅ there is at most one crossing, since
omitting the cycle endpoints of two crossing edges still leaves
an independent pair in the cycle. With one crossing the four
internal exterior edges form a matching. With no crossing, the
exterior graph has eight vertices and five edges. It is bipartite,
since otherwise it is C₅ plus three isolated vertices and has
independence five. Its independence is at most four, so König's
theorem gives a perfect matching. The fifth edge connects two
matching edges. This is C₅ + P₄ + 2K₂ in the whole zero graph.

In C₅, C₇ and K₂, every independent set is disjoint from some
maximum independent set. In the two odd cycles, extend to a
maximum independent set of size k. Its complement has k+1
vertices and just one edge, so it contains an independent k-set.
Thus C₅ + 4K₂ and C₇ + 3K₂ admit no L.

In C₅ + P₄ + 2K₂, an independent transversal of the maximum
independent sets must contain both endpoints of P₄. This follows
by listing its three independent pairs. In the case of a bridge
from C₅ to one matching component, let a and b be the matching
endpoints, with a attached to cycle vertex q. A lone set must
contain b. Indeed, if b is outside L, select b, a maximum pair of C₅
avoiding L, and
avoid L independently in the other matching components.
If b belongs to L, it forces use of a, and now avoidance also
requires a maximum cycle pair missing q. This is impossible
precisely when L contains both cycle neighbors of q. The forced
vertex b alone suffices for the degree obstruction. In both
remaining ten-edge cases, one zero vertex would require 24
lone neighbors, exceeding degree nine. These are written
exclusions of e(Z) = 8, 9 and 10.

## One adjacency model for all four residuals

In the all-singleton 13-zero profile, the link of each anchor is
the disjoint union of the other three anchors and its six-vertex
fibre A_i. Its local transversal price is at least five, including
isolated singleton cliques. Keeping two vertices of the anchor
triangle is locally free. Thus the nonisolated part of A_i has
free number at most two. It has maximum degree two, since open
neighborhoods are free. If it has a triangle, that triangle is
a component and any additional nonisolated vertex would extend
a free pair to three. Otherwise the components are paths and
cycles and the independence number is at most two. The allowed
nonisolated parts are empty, K₂, P₃, K₃, 2K₂, P₄, C₄ and C₅.
A separate check against the raw local maximal-clique condition
on all 32,768 labelled six-vertex graphs finds the same 438
labelled patterns.

At a saturated pure anchor i, for each other singleton fibre
A_j there is at most one vertex with no edge to A_i. Such a
vertex would have q_j as sole attachment to N(i). The attachment
lemma requires that edge to be lone. Also, if z ∈ Z has degree
at least seven, look at adjoining at most three anchors to N(z).
A maximal clique using an anchor i and an exterior vertex in
this enlarged set must use just that one anchor and members of
A_i adjacent to z. Thus at most 9 − d(z) anchors can lack such a
blocking clique. The CNF encodes these constraints together with
the shared adjacency variables, saturated-anchor attachment
constraints, fibre symmetry, and the residual degree and edge
bounds. Within each trace class, sort the vertices by degree
into Z. Within Z, sort by internal degree. These are relabellings
of any graph satisfying the conditions.

For a fixed zero graph, every independent five-set S in Z and
every pair {a,b} in A_i produce a prospective free ten-set
S ∪ {a,b} ∪ (Q − {i}). A maximal clique entirely in {a,b}
extends by i. Any required maximal clique therefore consists of
one vertex of S with a, b, or both. The three timed-out fixed
13-edge cases also use the analogous restriction on an
independent four-set and three singleton slots. These two
restrictions apply to any singleton fibre, even in a profile
with other multitrace vertices. The six-set restriction applies
to every nonempty trace. In each clause the maximality
indicators require all clique edges and forbid every possible
one-vertex extension in the ambient graph. A true graph can
set an indicator whenever the corresponding clique is maximal,
so the clauses retain every candidate.

For variable zero graphs the separator checks a returned graph
for a K₅, a free seven-set in each indicated induced residual,
and an ambient free ten-set. Each returned free set is
checked independently from the raw clique definition. The
lone-edge separator also tests independent six-sets in Z and
adds up to 48 clauses per graph. A clause requires either an
internal edge of the six-set or a lone attachment to the
specified traced vertex. The data record the cuts, and the
replayer regenerates the same clauses from the profile and cut
list.

## Checked exclusions and remaining range

The nauty `geng` pass enumerated every unlabelled order-13
graph of degree at most six with 8–14 edges. This is a complete
superset of possible zero graphs at those edge counts, since
a zero-neighborhood of size seven would itself be free.
The C++ checker tests independence seven, then freeness seven,
then the existence and capacity of lone transversals. The
replay summaries and retained graph6 records are in
[the sparse catalogue](zero13/sparse.csv).
[McKay and Piperno's generator and manual](https://pallini.di.uniroma1.it/)

| e(Z) | Degree-bounded graphs checked | Survive zero-only checks | Joint extension status |
| ---: | ---: | ---: | --- |
| 8 | 488 | 0 | Excluded |
| 9 | 1,430 | 0 | Excluded |
| 10 | 4,370 | 0 | Excluded |
| 11 | 13,880 | 0 | Excluded |
| 12 | 45,378 | 2 | Both excluded by checked RUP proofs |
| 13 | 150,463 | 14 | All 14 excluded by checked RUP proofs |
| 14 | 499,944 | 264 | Zero-only survivors retained |

A separate Python implementation reproduced the full breakdown
at 8–11 edges. At 12 edges the two survivors are C₁₁ + K₂ and
C₉ + P₄. The 13-edge solver batch resolved 11 cases with a
five-second solve cap. The remaining three resolved after
adding the independent-four restrictions, in 3.66, 6.12,
and 17.18 seconds. All 16 UNSAT outputs were checked again
with saved, trimmed RUP proofs and exact CNF hashes.
The list of proof inputs agrees with the retained catalogue
at both edge counts. Dependency and configuration details
are below.

**The unique 13-zero profile now requires 14–18 internal zero
edges.** Its 264 zero graphs at 14 edges still need joint
extension decisions. A count-only pilot for 15–18 found
71,178,276 degree-bounded zero graphs in 24.82 seconds.
An unfiltered joint SAT pass over those graphs would exceed
the experiment budget. A separate 45-second shared-adjacency
run over 14–18 edges rejected 42 candidate graphs with 1,622
cuts before timing out. The original baseline and the first
lone-separation probe stopped after seven and 25 models.
The [cut transcripts](realizability_probes.jsonl) preserve
these bounded runs. The variable-zero solver also ran
on all other 16 profiles with two models and two seconds
per solve. Ten reached the model cap and six reached the
solve cap. It added 960 lone-edge cuts, 80 residual cuts,
and 20 global cuts. These runs furnish reproducible
obstructions to particular graphs and no profile exclusions.
The 75 fully excluded profiles and the separate
clique-number-three question retain their previous scopes.

## Reproduction

The finite screens used one solver thread, no random sampling,
GCC 14.2.0, Python 3.13.5, PySAT `1.9.dev25` with Glucose4,
and nauty `2.8.9`. The checker was `drat-trim` at
`2e3b2dc0ecf938addbd779d42877b6ed69d9a985`, built with
`gcc -D_GNU_SOURCE -std=c99 -O2`. The replay uses `-U` to
require reverse unit propagation. The archived proofs contain
only their trimmed clauses, compressed with gzip. A four-clause
contradiction passed the checker control and a triangle plus an
isolate supplied a checked free three-set for the fixed-graph
oracle. [DRAT-trim implementation](https://github.com/marijnheule/drat-trim/tree/2e3b2dc0ecf938addbd779d42877b6ed69d9a985)

```sh
mkdir -p .scratch
g++ -std=c++20 -O3 -Wall -Wextra -Wpedantic problem151/zero_lone_audit.cpp -o .scratch/zero-lone-audit
g++ -std=c++20 -O3 -Wall -Wextra -Wpedantic problem151/search.cpp -o .scratch/erdos151-search
set -o pipefail
timeout 45s bash -o pipefail -c 'nauty-geng -q -D6 13 8:14 | .scratch/zero-lone-audit --survivors' > .scratch/sparse-survivors.g6 2> .scratch/sparse.csv
cmp .scratch/sparse.csv problem151/zero13/sparse.csv
cmp .scratch/sparse-survivors.g6 problem151/zero13/sparse-survivors.g6
python3 problem151/replay_zero13.py /path/to/drat-trim --catalogue .scratch/sparse-survivors.g6
lake build
lake env lean Verify.lean
```

`geng` is the executable name on some installations. The
committed PySAT proof inputs and certificates are in
[zero13](zero13). The two build commands used the pinned
toolchain and manifest. Lake's warning concerned only a local
`AGENTS.md` edit in the cached Formal Conjectures dependency.
