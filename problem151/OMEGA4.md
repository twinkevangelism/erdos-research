# Order 41 with clique number four

The [structural follow-up](REDUCTIONS.md) formalizes the six-support
rule, strengthens the incidence cuts and includes the incremental
SAT replay. The [independent clique-five proof](CLIQUE5.md) rules
out that case on the documented small Ramsey inputs.

Let β(G) be the largest size of a vertex set containing no whole ambient
maximal clique of size at least two. The search criterion is β(G) ≤ 9.
Angeltveit's bound gives H(41) ≥ 10. Exoo's triangle-free order-39
example with independence number at most nine, disjoint union an edge,
gives H(41) ≤ 10. Thus H(41) = 10. [Angeltveit, including Exoo's lower bound](https://doi.org/10.37236/12936)

## Comparison with Edison Yi's campaign

The linked repository returned HTTP 404 during this audit. Indexed copies
preserved the author's dossier, allocation notes and review issue.
Bhat–Bhat–Bhat already give the complementary identity and the degree
bound. Yi's campaign gives the recurrence using a whole independent set I.
It follows directly by taking a free set of G − N[I], which is ambient-free,
and adjoining I. An ambient maximal clique contained entirely in an induced
subgraph remains maximal there. A nontrivial clique cannot cross between
the two selections, and an independent set contains none. [Bhat–Bhat–Bhat, Theorem III.2 and Proposition III.3](https://www.engineeringletters.com/issues_v31/issue_4/EL_31_4_55.pdf) · [Yi's review issue and proof outline](https://github.com/edisonymy/erdos-lean-research/issues/4)

The dossier reports an exclusion at order 41 for K₄-free graphs and an
exclusion at clique number five conditional on completeness of the
seven-record Ramsey (3,6;17) catalogue. Radziszowski and Kreher's paper
states that their computation catalogues all (3,k) graphs for k ≤ 6.
McKay distributes seven order-17 records. This supports the stated
catalogue premise at the literature level. The passage from the catalogue
to the order-41 K₅ exclusion requires the argument in Yi's case proof.
Our K₆-free proof discharges the high-clique-number restriction
independently. Taking both lower-clique-number exclusions as reported
leaves exactly clique number four. Our independently checked scope
supports a focused search at clique number four while the other proofs
are audited. [Author dossier](https://github.com/edisonymy/erdos-lean-research/blob/main/research/campaign-dossier.md) · [Published catalogue](https://repository.rit.edu/article/640/) · [McKay's data](https://users.cecs.anu.edu.au/~bdm/data/ramsey.html)

The author reports that two global order-41 searches with clique number
four stopped at 1,502 committed separation batches and 1,500 models,
respectively. The former ordering never reached its global or arrowing
oracle. The latter never reached its residual or global oracle. These
are bounded incomplete searches. Our probe uses simultaneous extension
tests around degree-eight and degree-nine neighborhoods. [Author's allocation checkpoint](https://github.com/edisonymy/erdos-lean-research/blob/main/research/erdos151/ALLOCATION_CHECKPOINT.md)

## Neighborhood constraints

For any free set S, let X(S) be the vertices outside S whose individual
addition stays free. If I ⊆ X(S) is independent, S ∪ I is free. A forbidden
clique inside S ∪ I would have at most one vertex of I, so it would
already occur inside S or within one of its single-vertex extensions.
In a candidate, α(G[X(S)]) ≤ 9 − |S|.

For a vertex v of degree nine, S = N(v) is free and X(S) is empty.
Every x outside S has a private ambient maximal clique C containing x
with C − {x} ⊆ S. For x nonadjacent to v, every vertex of C − {x} is a common
neighbor of x and v. If x and v have just one common neighbor u, the
edge xu must itself be globally maximal. When x also has degree nine,
the same argument makes vu globally maximal.

For a vertex v of degree eight, X = X(N(v)) is a clique, of size at most
four in the target class. Every distinct x,y ∈ X needs a private
ambient maximal clique inside N(v) ∪ {x,y} that uses both x and y.

### Four admissible extensions require six supporting neighbors

Let S be any free eight-set in a K₅-free graph with β ≤ 9 and suppose
|X(S)| = 4. Then at least six vertices of S have two or more neighbors
in X(S).

Write Q = X(S), which is a K₄. For s ∈ S its trace on Q is
B(s) = N(s) ∩ Q, with |B(s)| ≤ 3. Each pair x,y of Q has a private
maximal triangle or K₄ since its edge lies in Q. In the triangle case,
its third vertex s has B(s) = {x,y}, since any further Q neighbor
extends that triangle. In the K₄ case the vertices s,t from S are
adjacent and B(s) ∩ B(t) = {x,y}, again because a further common
Q neighbor would extend the clique. Any pair covered in this way either
has a size-two trace or comes from two distinct size-three traces.

Suppose at most five vertices of S have trace size at least two.
If t ≤ 3 of them have size three, they can account for at most
(5 − t) + binomial(t,2) ≤ 5 of the six pairs. If t is four or five,
all four distinct triple types must occur by the same counting with
the number of distinct types. With t = 4 the four triple vertices
induce a triangle-free graph: any three distinct triple types have
a common vertex x ∈ Q, and a triangle on those vertices would block
the individual addition of x via a K₄. This gives at most four
pairs supported by two triples and at most one by a doubleton.
With t = 5 there is no doubleton. Three triple types have a unique
representative, and all three edges among those representatives
are needed to cover their three Q-pairs. Their triangle again blocks
the common Q vertex. Both cases contradict coverage of all six pairs.

The bound is attainable as a local rule. On four vertices Q use K₄.
Take four support vertices forming a cycle, where cyclic support vertex
i misses just Q-vertex i. Add two support vertices, independent of each
other and of the cycle, whose traces are the two pairs missing from
the intersections along cycle edges. Add two vertices with empty trace
and no support edges. A center joined to the eight support vertices
makes this set its open neighborhood. Each of the four Q vertices is
individually admissible and every pair is blocked, with six supporting
vertices. This is a local control on 13 vertices.

## SAT formulation and feasibility

Use one edge variable for each of the 820 pairs. A named K₄ fixes six
variables by relabeling. Forbid K₅ with one negative clause per five-set
(749,398 clauses before propagation), and impose degree ≤ 9. A
maximal-clique variable m(C), for |C| in 2 through 4, is equivalent to
all edges inside C being present and every vertex outside C missing
at least one edge to C. In a K₅-free graph a K₄ already satisfies the
second condition. Generate selectors lazily and reuse each definition.

For a fixed anchor v and exterior x, the exact blocker is the disjunction
over C of m(C) and the edges from v to all of C − {x}, with x ∈ C.
The degree-nine rule requires the blocker for every exterior x.
At degree eight, two unblocked exterior vertices must be adjacent
and their joint extension must have a private clique. When a candidate
model exposes four unblocked exterior vertices Q, lazily add the
guarded six-support cardinality cut for that v and Q, requiring six
distinct vertices s adjacent to v whose trace on Q has size at least two.
The guard includes degree eight, all Q vertices exterior, and all
four blockers false. A root-level alternative adds a cheaper degree-nine
filter requiring a common-neighbor maximal edge or an adjacent common
pair for every exterior x. Any global free ten-set returned by the
fixed-graph oracle contributes a clause requiring m(C) for some
C inside it, with up to 375 candidate selectors. There are
1,121,099,408 distinct ten-sets, so eagerly enumerating all those
clauses is outside this plan.

A named K₄ has 37 exterior vertices and 148 possible spokes.
The degree cap allows at most six spokes at each anchor, and K₅-freeness
forbids the full four-bit trace. For each choice of three anchor vertices,
vertices anticomplete to that triple must contain no free seven-set.
The elementary thresholds β ≥ 6 at order 19 and β ≥ 7 at order 26 give
a necessary lower bound of 12 on the number of exterior vertices
hit by each anchor triple. The first threshold follows by adjoining a
vertex of local degree at most four to a free five-set outside its closed
neighborhood, with parity ruling out a 5-regular graph on 19 vertices.
The second follows by the same extension at maximum degree six.
These are cheap constraints on the multiset of four-bit traces and
leave the 666 exterior edge variables. A global SAT run still needs
a measured performance advantage over the previously stopped searches.

## Bounded heuristic plan

Compare two exact degree sequences at order 41. The first is 8-regular
and the second has 40 degrees nine and one degree eight. Start from
cyclic jumps 1, 2, 3, 10 with a named K₄ on vertices 0, 1, 2, 3.
For the second seed add the 20 independent edges joining i to i+20
for i from 0 through 19. Check both seeds have clique number four
before running their lane. Propose 500 degree-preserving two-edge
switches per lane in deterministic seeded order, with no deletion
of named K₄ edges and rejection of any new K₅. Use one thread, seeds
15108 and 15109, and a 30-second total cap.

For each evaluated graph compute its ambient maximal cliques and exact
single-extension blockers around every vertex of degree eight or nine.
Score the number of unblocked extensions at degree nine and unblocked
pairs at degree eight whose joint extension stays free. Use deterministic
annealing to trade some local deterioration for exploration. The four-
extension bound is an additional sound cut, and a zero score is a trigger
for a fixed-graph exact ten-set query with its own timeout. A proposed
counterexample would still need the independent definition-based oracle.
The 13-vertex local construction above is a control for the double-
extension evaluator. The heuristic covers only its sampled labeled
graphs in the two degree sequences.

As a separate exact counting task, count the K₄ trace multisets with
column sums at most six, with and without the four union constraints.
Use Burnside's lemma for permutations of the four anchor vertices.
For each permutation, assign one multiplicity per orbit of the 14
nonempty proper masks. Increasing multiplicities up to the remaining
column caps covers each fixed profile once. Empty masks fill the 37
slots automatically because at most 24 masks are nonempty. Compare
the identity and orbit-quotient counts and use a single-threaded
30-second cap. This counts incidence patterns only.

## A smaller check on the clique-number-five premise

There is a short proof of β ≥ 6 at order 18. For a graph with β ≤ 5,
the maximum degree is at most five. If it has a triangle Q, choose
two vertices W of Q. Each has at most three neighbors outside Q, so
at least 18 − 3 − 6 = 9 vertices outside Q are anticomplete to W.
A free four-set there joins W, a contradiction. For triangle-free
graphs the claim is the classical R(3,6) ≤ 18. Consequently β ≥ 7
at order 25, since a graph with β ≤ 6 has maximum degree at most
six and a vertex can be adjoined to a free six-set outside its
closed neighborhood. This raises the required coverage of every
anchor triple in the K₄ incidence count from 12 to 13.
[Cariolaro's proof of R(3,6) = 18](https://ajc.maths.uq.edu.au/pdf/37/ajc_v37_p301.pdf)

The same triangle argument shows that a 17-vertex graph with β ≤ 5
has edge-disjoint triangles, and every vertex in a triangle has
degree five. Indeed, for any two vertices in a triangle, their two
outside neighborhoods must have union of size at least six,
otherwise the residual again contains nine vertices. Their capacity
is exactly six, forcing two disjoint three-element neighborhoods
outside the triangle. This also rules out any common edge of two
triangles. K₄s are impossible because a pair of triangles would then
share an edge.

If there is a triangle, retain only one edge of each triangle and
all original edges in no triangle. The resulting graph F is
triangle-free and any independent set of F is free in G. Choosing
the retained edge of a specified triangle opposite a specified
vertex makes that vertex have degree at most three in F. Thus the
consequence of the 17-vertex catalogue needed here is just
minimum degree at least four for a triangle-free order-17 graph
with independence number at most five.

We can check that degree claim independently using the smaller
published (3,5;13) catalogue. A vertex of degree at most two leaves
at least 14 nonneighbors and contradicts R(3,5) ≤ 14. A degree-three
vertex leaves 13 nonneighbors inducing the unique published
(3,5;13) graph. The supplied 13-vertex record is 4-regular and
the whole graph has maximum degree five. Each residual vertex can
therefore attach to at most one of the three neighbors of the
degree-three vertex. The three attachment sets must be disjoint
independent sets of size at most four. For any pair of the three
sets, their union must hit all independent four-sets of the base,
and the union of all three must hit all its independent triples.
These constraints fully characterize extensions of the fixed base
with those three independent neighbors, for the triangle and
independent-six prohibitions. For the degree implication it
suffices to exclude assignments to these necessary constraints.

The bounded audit reads the two McKay graph6 files, checks each
record by the definition, and enumerates the disjoint attachment
sets for the 13-vertex base in lexicographic order of bitmasks.
The empty mask can occur repeatedly when choosing disjoint sets.
The pair and triple tests use precomputed hitting-set tables.
The completeness argument for this check uses the published
uniqueness of the 13-vertex base. The run uses one thread, no seed,
and a 30-second cap. [McKay's Ramsey files](https://users.cecs.anu.edu.au/~bdm/data/ramsey.html)

This also recovers the three K₅ incidence profiles described by Yi.
Write d_i = 5 − δ_i for the outside degree of anchor i and let c_i
count repeated incidences after omitting anchor i. The remaining four
vertices must hit at least 19 of the 36 exterior vertices. Otherwise
18 exterior vertices are anticomplete to them and supply a free
six-set. Thus Σ_{j≠i} δ_j + c_i ≤ 1. Summing over the five omissions
gives Σδ_i ≤ 1. If there is one deficit, four omissions allow no
repeated incidence, ruling out every doubleton trace. If there is
zero deficit, a trace on three anchors would give at least two
repetitions when an outside anchor is omitted. Two doubleton
traces would also give two repetitions for an omission outside
their union. The only possibilities are all singleton traces
with full degree, all singleton traces with one degree deficit,
or full degree with one doubleton trace. This derives the profiles
and the order-17 triangle-freeness input. The final contradictions
for those profiles and the lower-clique-number exclusion remain
external to this audit.

## Feasibility and observations

Even the trace with six private exterior neighbors per anchor
admits at least 2^144 labeled graphs after the degree cap,
K₅-freeness and triple-coverage tests. On 36 exterior vertices
take a fixed 8-regular bipartite graph and vary any subset of its
144 edges. The other exterior vertex can be isolated externally.
There is at most one anchor in any mixed clique. The named K₄ is
the unique K₄ and an isomorphism must permute its four vertices,
their six-element fibers and the 13 zero-trace vertices. Dividing
by 4! (6!)^4 13! still gives over 2^68 isomorphism classes from
one trace. This lower bound is for the basic cuts, before the
extension filters.

There are 2,164,546 trace multisets with the anchor labels fixed,
or 102,021 up to anchor permutations. The threshold of 12 leaves
82,223 labeled-anchor profiles and 4,438 orbits. The threshold of 13
leaves 22,443 and 1,351 respectively. The one-thread Python 3.13.5
run took 5.901 seconds with a 30-second cap. The attachment audit
took 0.135 seconds and verified all seven order-17 catalogue records
as pairwise nonisomorphic with minimum degree four and α = 5.
In the separate check from the unique published order-13 base,
183 possible attachments yielded 962 passing pairs and no
pair-compatible triples. This gives the order-17 degree conclusion
without using completeness of the seven-record catalogue. The source
data SHA-256 values are
`3286c5366ddc70f349c3f7e798d7acbc79dc026c7abe0c8f406cad41ca990361`
for order 17 and
`eb4d3f787f07ed14c0a82a83bee170ed096c24b6a7e971fded185ca1a760798f`
for order 13.

The one-thread 500-proposal run per seed took 0.964 seconds and
completed both lanes. The 8-regular lane evaluated 293 graphs
and reduced the local score from 4,551 to 1,170. The near-9-regular
lane evaluated 292 graphs and reduced the score from 1,263 to 352.
Both best graphs have explicit free ten-sets, checked directly
against ambient maximality. The local scores measure failed
neighborhood constraints. This sample produced no counterexample
and certifies no exclusion of either degree sequence. The
nonzero score gaps and basic-cut lower bound give no basis for
a large global solve.

```bash
mkdir -p .scratch
g++ -std=c++20 -O3 -Wall -Wextra -Wpedantic problem151/search.cpp -o .scratch/erdos151-search
timeout 30s python3 problem151/omega4_probe.py --solver .scratch/erdos151-search
timeout 30s python3 problem151/anchor_profiles.py
curl -fsSL https://users.cecs.anu.edu.au/~bdm/data/r36_17.g6 -o .scratch/r36_17.g6
curl -fsSL https://users.cecs.anu.edu.au/~bdm/data/r35_13.g6 -o .scratch/r35_13.g6
timeout 30s python3 problem151/audit_r36_catalogue.py .scratch/r36_17.g6 .scratch/r35_13.g6
lake build
lake env lean Verify.lean
```

The formal results in `Structure.lean` include
`Erdos151.order41_cliqueFree_six`,
`Erdos151.free_six_of_eighteen_of_triangle`,
`Erdos151.free_seven_of_twenty_six`,
`Erdos151.free_seven_of_twenty_five`,
`Erdos151.adj_of_no_free_ten_of_two_insertions`, and
`Erdos151.degree_nine_has_private_clique`.
The order-25 threshold has an explicit triangle-free Ramsey
hypothesis. Under Lean 4.33.1, both build commands passed and all
new declarations use only `propext`, `Classical.choice` and
`Quot.sound`. The six-support counting argument above, its local
example, and the catalogue and heuristic computations are separate
from the Lean declarations.

A separate finite audit of the six-support rule enumerates all
sorted sequences of zero through five nontrivial traces (sizes
two or three), then all possible edges between their support
vertices. It permits every doubleton to cover its pair even when
the triangle would fail ambient maximality. It allows an edge
between distinct triple traces to cover their common pair.
It rejects a support triangle with a common Q vertex because its
K₄ would block that individual addition. Supports with zero or one
Q neighbor can be dropped from this relaxation. The audit tests
a superset of possible local witnesses, with one thread, no seed,
and a 30-second cap.

The support audit completed in 0.026 seconds under Python 3.13.5.
It checked 3,003 trace multisets, of which 11 passed the optimistic
coverage screen, then 10,304 support edge patterns with zero
completions. Reproduce it with
`timeout 30s python3 problem151/audit_four_extensions.py`.
The probe log preserves both graph6 records. The C++ fixed-graph
solver independently found a free ten-set in each graph.
