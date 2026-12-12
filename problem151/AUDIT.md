# Adversarial audit of checkpoint 157beaa

The combined proof gives maximum clique transversal
number 31 at order 41. The profile exclusions remain
written proofs with replayable evidence. The public
K₄-free theorem and its exact order-41 specialization
were rebuilt in Lean.

## Scope and plan

Audit the common proof obligations before taking the profile
replay as evidence. Reconstruct the labelled census from
deficits and multisets of shared traces, using the published
free-set thresholds. Independently test order-19 and order-20
density by covering the necessary crossing demands on a
marked clique with six as the degree cap. Compare exact
profiles and costs, including equality cases.

Use a second, definition-level checker on small controls for
ownership and anchor insertion and on an explicit 45-vertex
Ramsey construction. Run the committed certificate chain
and reject mutated evidence copies. Computations use one
thread per checker and short caps, with a separate cap for
the Lean import audit. No full ambient graph search is
needed. The remaining clique-number-three lane is separate.

## Repository and claim boundary

At the start of this pass PR #6 was open, draft, and
reported `MERGEABLE` with merge state `CLEAN`. The
latest main was already an ancestor of the research
branch, and Git's merge simulation reported no conflict.
Issue #3 contained no new findings from raysqrd. The draft
state and branch ownership are unchanged.

The pinned conjecture quantifies over every natural number
n and every simple graph on Fin n. A maximal clique means
inclusion-maximal in the full graph, and singleton cliques
are excluded from the transversal. Section 3 of the original
article confirms that convention by reducing the K₄-free
case to triangles and edges outside triangles. Taking complements
gives β(G)=n−τ(G), where β is the maximum free size. For
the upper bound H(41)≤10, Exoo's circulant on 45 vertices
with steps ±1, ±3, ±5, ±12 and ±19 is triangle-free and
has independence number ten by the independent checker.
Inducing any 41 vertices gives the required upper bound.
Angeltveit gives the other direction, R(3,10)≤41.
Consequently H(41)=10, so the no-free-ten condition is
equivalent to violating the order-41 inequality τ≤31.
An all-graphs result at this order therefore proves only
the n=41 instance of the original conjecture.
It also identifies the exact worst-case transversal size.
The Exoo induced subgraph is triangle-free and has
independence number exactly ten by the upper Ramsey
bound, so its minimum clique transversal has size 31.
[Original formulation](https://combinatorica.hu/~p_erdos/1988-27.pdf#page=2) · [Angeltveit](https://arxiv.org/abs/2401.00392) · [Exoo](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v20i1p68/pdf)

For a candidate, an open neighborhood is free because
its center extends every clique in it. Thus Δ≤9. The
Lean K₆-free theorem starts with any six-clique, so it
also removes larger clique numbers. Independently, in
a triangle-free graph on 41 vertices Angeltveit supplies
an independent free ten-set. The clique-five argument
uses the verified order-18 free-set lemma and the
triangle-free order-17 degree bound to separate three trace
patterns. Its three contradictions use, respectively,
Turan equality, three as minimum zero degree in the
one-deficit case, and the exact degree-seven doubleton
in the shared case. In the last case the attachment to
q_y is the only edge involving the added vertex within
the nine-set, and extends outside it to q_x.

## Census and density audit

Every 3-subset of a candidate K₄ is free. At least 15
of the 37 exterior vertices must meet it by the order-23
free-seven bound. In the latter proof, a triangle edge
with at least three common neighbors permits adjoining
its free endpoints to a free five-set on at least 14
anticomplete vertices. For edges in at most two triangles,
the triangle-incidence multigraph Euler tour alternates
colors. The only unpaired first and last positions meet
the auxiliary vertex, so every triangle vertex receives
both colors among its original incidences. Retaining one
color and the lone edges gives a triangle-free graph whose
independent sets are free in the residual. This uses
R(3,7)=23.

The new census chooses the four exterior deficits, then
multisets of doubletons and tripletons. The four omissions
have total repeat cost 2p+5t, so their total slack is
3D+2p+5t≤12 at order 41. The code fills singleton
multiplicities from the remaining degree at each anchor,
checks each cover condition, and expands each archived
representative into its labelled orbit using sets of
anchor labels. It recovers all 979 labelled profiles in
92 pairwise disjoint orbits. This checks the archive
itself rather than accepting the count 92 as sufficient.

For a residual of order n=19 or 20 with β≤6, a marked
K₄ has exterior degrees at most three and triple cover
at least n−12, by the free-four bound at order nine.
The earlier text did not spell out why its proper trace
census applies to these smaller residuals. A K₅ would
give four free vertices with at most eight exterior
neighbors, leaving at least six anticomplete vertices
outside the clique. A free three-set there is enough.
This supplies the missing maximality step and preserves
all the original density bounds.
The same independent census gives 21 and four profiles.
Each saturated anchor has three support slots. A zero
must attach to each such support and at most three zeros
can have a sole attachment, so each support takes
at least 2|Z|−3 incidences. A different singleton fibre
A_j needs at least |A_j|−1 crossings to that support,
since any two vertices missing it would use q_j as their
same sole neighbor. Enumerate the incidences from Z to
shared traces. Subtract them from the available degree
of those traces before allowing crossings. A crossing
has one cost and can discharge every relevant demand
once. This handles overlaps explicitly.

The dynamic program chooses an unmet directed demand,
tries every pair of trace classes whose edge would meet
it, and deducts the appropriate capacity. Any completion
has an edge for that unmet demand, which can be taken
first. The search permits nonexistent repeated edges and
ignores other degree constraints, so its minimum is a
lower bound. The other costs are the edges through the
anchors, the saturated singleton crossings from Z, and
the Turan bound inside Z at α≤3. The minima are 38 at
order 19 and 49 at order 20, independently strengthening
the earlier required 46. In particular the minimum and
minimum-plus-one order-20 residuals are K₄-free.

At order 21 a K₄ under the same constraints would have
four disjoint three-slots supports and five zeros.
Their 28 required incidences leave at most one edge
on the five zeros, yielding an independent four-set.
At order 22 an anchor triple leaves at least nine
vertices anticomplete to it directly. In the K₄-free
residuals at all these orders, the degree cap six
excludes a minimal triangle Ramsey subgraph by Bikov.
Retaining the color with fewer triangular edges and
all lone edges loses at least ceil(t/2) edges when t
edges lie in triangles. In the resulting triangle-free
graph every independent set is free in the residual.
This checks the density gap and both near-minimum uses.
[Bikov, Theorem 8.2](https://arxiv.org/abs/1604.03716) · [Minimum density and counts](https://www.cs.rit.edu/~spr/PUBL/paper14.pdf)

## Shared-slot audit and controls

For an empty-trace vertex v, an anchor i with just one
neighbor a in N(v) is admissible if the edge ia extends
to a triangle. A new maximal clique would have to use i
and therefore consist of i and a. A neighbor of a in
the support gives the extender. The Lean theorem
`Erdos151.free_insert_of_sole_neighbor_extends` checks this
step without a degree or trace assumption, and
`Erdos151.card_add_le_of_distinct_extended_sole_insertions`
checks the resulting bound for a family of representatives.

For every set of eligible anchors group by actual slot.
Different groups never see the same vertex of N(v).
A proper subset of the marked clique is free, even
though it can have edges. An ambient maximal clique
in the union would either use one inserted anchor,
contradicting individual admissibility, or use at least
two, in which case it has no vertex in N(v). The latter
contradicts freeness of the proper subset. Thus the number
of groups for a proper subset is at most b(v)=9−d(v).
For all four, the same bound holds when b≤2 because a
contradiction would already use at most three groups.
For b≥3 use at most four groups, giving 3g≤4b. Lean
checks this last numerical implication in
`Erdos151.four_group_deficit_bound`.

A row counts a slot repeated across anchors only when it
has exactly one neighbor of the applicable trace and
exactly one in each participating support. Thus the
identities of the shared sole slot agree even when the
trace class contains multiple vertices. Removing the
isolated slots can only decrease repeats. The checked
inequality follows by adding the repeat bound to the
group bound. The definition-level control enumerated
2,192 graphs with three or four fixed anchors and three
outside vertices, including an empty-trace center, and
checked every subset of anchors. A separate eight-vertex
control has two admissible anchors with the same sole
slot and a maximal triangle after joint insertion.
The all-four factor is sharp for the abstract insertion
problem. Take four vertices q_i of a K₄, four slots a_i
with edges q_i a_i, a center joined to the four slots,
and one extender for each of the two disjoint anchor
pairs. An extender meets both anchors of its pair and
their slots. The maximum free size is seven, while the
center has degree four and four distinct admissible
anchors. A transversal of size three would have to
include the center or else all four slots. The other two
vertices would have to be the two extenders to meet all
four slot triangles, leaving the K₄ unhit. The two
extenders, center and one anchor attain size four.

For a saturated support, two vertices with the same
sole slot would be nonadjacent because their attachment
edges are lone. Replacing the slot by these two vertices
in the saturated neighborhood proves injectivity. In
the wedge argument a double user paired with a second
double user sharing a slot is free on account of that
slot. The opposite owners are independent because the
owner edges are lone. If both crossings are missing,
the four vertices replace three slots of a saturated
neighborhood. A charge edge can pay at most one wedge
because otherwise the opposite owner is adjacent to both
ends of a lone edge. This works with shared slots because
the four test vertices belong to the empty trace.

## Evidence binding

The global chain has 92 canonical profiles. Degree-seven
links and the triangle-edge count leave 90. The degree and
density intervals and weighted rows leave 17, then the
full-support constraints leave 13. The 13-zero profile
uses its own complete edge range 8–18, leaving 12. The
wedge rows and pure insertion budgets leave ten, the
pure minimum catalogues leave eight, and the final two
deficit passes leave four and zero. The ledger script
checks exact sets at each transition and each preceding
remaining edge list.

In the arithmetic stage, the degree cost of an exterior
vertex counts neighbors in the zero fibre only once.
Support totals count that edge at each affected anchor.
The missed-subset coefficient counts actual subsets of
matching trace composition by binomial products. The
row of a genuine zero vertex survives each deletion test,
the degree window and the high-degree blocker test. For
the latter, a maximal clique with some added anchors
must use every anchor common to its chosen neighbors.
The row model relaxes the adjacencies among those
neighbors. The interface over support cuts counts
degrees and actual owner multiplicities. Each certificate
uses a nonnegative integer combination of upper-resource
bounds. A strict lower bound on every possible row then
contradicts the sum for exactly |Z| rows. Branches explicitly
include all seven possible numbers of occupied slots.
Generated weights are convenient evidence. Replay loads
neither CLP nor Z3.

At e(Z)=12–13 the complete nauty catalogue and independent
free-set code leave just 16 graphs. These CNFs use the
actual graph adjacency. Fixed zero labels are sorted by
zero degree and slots by zero-side degree, both permitted
relabellings. Clause indicators require the clique edges
and forbid every external common neighbor in the chosen
scope. For the fixed independent 5-set with two slots, or
4-set with three, adding the omitted-anchor triple gives
ten vertices. A maximal clique there must use a zero
vertex and at least one slot. A slot-only clique extends
by its own anchor, and a clique involving an included
anchor cannot use a singleton slot of the omitted anchor.
Thus the corresponding blocker disjunction is necessary.
The hashes bind each reconstructed CNF to its RUP proof.
All 16 replayed. The older 86 order-14 RUP proofs are
historical and the new argument at 14 uses only the
triangle-containing cases' integer certificates. Mutation
controls reject a negative weight, an edge count rebound
to another slice, and a false one-line RUP refutation.

For the minimum catalogues the completeness premise is
the published number of isomorphism classes at each
order. Each record is then checked for the stated edge
count, triangle-freeness, independence bound, and
pairwise nonisomorphism. Every chosen slot subset is
listed in the audit domain. All adjacency-preserving
bijections are included when transporting degree
vectors, including automorphisms of a single zero graph.
An independent order-19 source agrees with all eleven
transcribed records up to isomorphism. McKay's full
order-22 catalogue agrees with the unique minimum
record. The degree-three order-17 extension check was
also replayed on McKay's downloaded data, with 183
neighborhood choices, 962 compatible pairs, and no
compatible triple. These are external checks, and the
Lean declarations use a subset of the three permitted
standard axioms.

## Marked-triangle transfer

For any maximal marked clique Q of size q, the full
support residual at i has β≤10−q in a no-free-ten graph.
A free set in the residual lifts to the whole graph and
can be joined to Q−{i}. Any clique using an included
anchor and a support vertex extends to i. Thus for a
marked triangle β≤7, and an independent zero seven-set
must meet the lone-neighbor set of every traced vertex,
by adjoining it and the opposite two anchors.

At a saturated triangle anchor there are seven exterior
slots. The same positive-support and injective-sole
arguments yield at least 2|Z|−7 incidences. The proper
subset shared-slot bound applies to any pair of anchors.
For all three, at deficit b≤1 a violating selection
would already fit in a pair, while at b≥2 there are at
most three groups. Thus 2g≤3b for all three, and the only
possible excess of groups over deficit is g=3 and b=2.
These statements require empty trace at the center and
proper subsets for unrestricted free insertion. No
independent triangle-lane search was run.

The exception is possible in a small control at threshold
six. On vertices 0 through 8, take a marked triangle
0,1,2, give it slots 3,4,5 respectively, and join center 6
just to the slots. Extender 7 meets anchors 0,1 and
slots 3,4. Extender 8 meets anchor 2 and slots 3,5.
There are no further edges. Direct maximal-clique
enumeration gives β=5 and confirms that any two
anchors can be added to the center's neighborhood.

## Public result for clique number three

The earlier Edison Yi dossier still has no retrievable
proof at the previously cited GitHub repository. It
is separate from the new public Palomar package by
SanskarX10 and contributors. The latter is downloadable
at commit `71e8ad9a24d8239e4a28acc28155cf387be6a9dd`.
Its theorem `Erdos151.cliqueTransversal_partial` applies
to K₄-free graphs when H(n)≤12 and n≠53, with the explicit
premise 8≤H(28). The package definitions of H,
maximal cliques of size at least two and the clique
transversal number agree with the pinned upstream definitions.
McKay and Zhang prove R(3,8)=28, providing the premise.
The public Comparator job for the exact commit accepted
the theorem and reported only propext, Classical.choice
and Quot.sound for the solution declaration. The open
placeholder in its challenge file is outside the solution's
dependency set.
[Palomar package](https://github.com/SanskarX10/palomar-erdos151/tree/71e8ad9a24d8239e4a28acc28155cf387be6a9dd) · [Comparator job](https://github.com/SanskarX10/palomar-erdos151/actions/runs/46200173890/job/141150363579) · [McKay and Zhang](https://doi.org/10.1002/jgt.3190160111)

An independent local rebuild of the exact external source
also accepted `Erdos151.cliqueTransversal_partial` and
reported the same three axioms. This rebuild reused our
Lean 4.33.1 dependency cache. The public Comparator used
the external package's Lean 4.35.0-rc2 pin. The first
local attempt hit a 150-second wall cap on a reduction
module and resumed from the already built modules with
a larger per-module cap.

At n=41, H(41)=10 discharges the upper premise. This
provides a public, checked proof for the remaining case
when combined with the published Ramsey bounds. The
[Lean specialization](../papers/151/PalomarOrder41.lean)
keeps the two Ramsey upper bounds explicit and the written
clique-number-at-least-four exclusions as a separate
hypothesis in its final composition. Keeping the external
source and its attribution explicit avoids duplicating
raysqrd's independent research. The full local replay
script is [here](../papers/151/replay_palomar.sh).

The adapter was checked against the locally built
`Solution.olean`. Its first 120-second import cap expired
and a one-thread retry with a 300-second cap completed.
The three declarations
`Erdos151Order41Audit.H41_eq_ten`,
`Erdos151Order41Audit.order41_cliqueFreeFour` and
`Erdos151Order41Audit.order41_from_high_clique_exclusions`
each report only `propext`, `Classical.choice` and
`Quot.sound`. The last declaration composes the K₄-free
proof with the explicit higher-clique hypothesis. No
written profile exclusion was introduced as a Lean axiom.

## Dependency graph and entry points

```mermaid
flowchart TD
    A["Angeltveit and Exoo"] --> B["H(41) = 10"]
    B --> C["Order 41 is equivalent to a free ten-set"]
    C --> D["Degree cap and K₆-free reduction"]
    D --> E["Clique number four"]
    D --> F["Clique number five"]
    D --> G["Clique number at most three"]
    H["Small Ramsey thresholds and marked traces"] --> E
    I["Catalogue and certificate replay"] --> E
    J["Order-17 degree bound and three attachment cases"] --> F
    K["McKay–Zhang and the public Palomar theorem"] --> G
    E --> Z["Every order-41 graph has a free ten-set"]
    F --> Z
    G --> Z
```

At the root, with Python 3.10 or newer, the archived
PySAT 1.9.dev25 version, GNU timeout, a C++20 compiler,
nauty geng 2.8.9, drat-trim and the pinned Lean setup:

```sh
bash problem151/verify_clique4.sh /path/to/geng /path/to/drat-trim
python3 problem151/audit_r36_catalogue.py problem151/ramsey_36_17.g6 problem151/ramsey_35_13.g6
```

The first entry point regenerates the sparse catalogue,
checks the required RUP and integer evidence, runs both
Lean commands, and verifies that the exact listed #151
declarations have only allowed axiom dependencies. It
does not regenerate the optimizer's candidate weights.
The complete entry-point run exited successfully, with
34 axiom reports and zero open clique-four profiles.
It took ten minutes on this host while an external
Lean build was running concurrently. The local tools
were GCC 14.2.0, Python 3.13.5, PySAT 1.9.dev25,
nauty 2.8.9, and drat-trim at `2e3b2dc`. The new insertion
declarations use `propext`, `Classical.choice` and
`Quot.sound`. The arithmetic factor theorem uses
`propext` and `Quot.sound`.
The hard inputs are the cited published extremal counts,
nauty's graph generation, the clause encodings, the RUP
checker and Lean's kernel. The mathematical argument from
the stated constraints to a genuine graph remains a
written proof.

This audit independently rechecked the order-19
transcription and order-22 equality using a separate
graph6 decoder and isomorphism implementation. The
archived order-13 and order-17 files come from McKay's
[Ramsey data catalogue](https://users.cecs.anu.edu.au/~bdm/data/ramsey.html).
