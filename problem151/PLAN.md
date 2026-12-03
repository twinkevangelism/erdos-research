# Erdős #151 search design

Issue [#3](https://github.com/twinkevangelism/erdos-research/issues/3) assigns
the search formulation to `research/151-search-design` and the independent
definition-based oracle to `research/151-oracle`.

## Target

The pinned declaration `Erdos151.erdos_151` asserts that
`cliqueTransversalNumber G ≤ n - H n` for every `G : SimpleGraph (Fin n)`.
The Lean auxiliary definition counts only inclusion-maximal cliques of size at
least two. The original article distinguishes the triangle-free case and the
still-open unrestricted and K₄-free cases. [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/f606af160664c5a10952e9a957b100a1cd45bbeb/FormalConjectures/ErdosProblems/151.lean) · [Lean definitions](https://github.com/google-deepmind/formal-conjectures/blob/f606af160664c5a10952e9a957b100a1cd45bbeb/FormalConjecturesForMathlib/Combinatorics/SimpleGraph/Clique.lean) · [Erdős 1988, §3](https://combinatorica.hu/~p_erdos/1988-27.pdf#page=2)

Call a vertex set free if it contains no entire ambient maximal clique of size at
least two, and let β(G) be the largest free size. Complementation is a bijection
between free sets and clique transversals, so β(G) = n − τ(G). Freeness is
hereditary. At order 41, the absence of a free 10-set gives τ(G) ≥ 32, whereas
the published R(3,10) ≤ 41 gives H(41) ≥ 10 and 41 − H(41) ≤ 31. Every open
neighborhood is free because its center extends each clique it contains, so a
candidate must have maximum degree at most nine. [Angeltveit 2025](https://doi.org/10.37236/12936)

## Fixed-graph baseline

Use one unsigned 64-bit mask per adjacency row and per vertex subset. Vertices
are numbered from zero. Enumerate ambient maximal cliques using Bron–Kerbosch
with a pivot chosen from the prospective and previously visited extensions.
Choose the pivot with the most prospective neighbors, breaking ties by vertex
number, and visit its prospective nonneighbors in increasing order. The current
clique can be extended exactly by the union of the two extension sets. A
maximal extension either uses the pivot or contains one of its nonneighbors,
otherwise the pivot itself extends it. Output the clique only when both extension
sets are empty, and discard cliques of size below two. [Tomita et al.](https://doi.org/10.1016/j.tcs.2006.06.015)

For the decision problem at size k, keep an allowed mask U and a forced mask F.
The node represents every k-set S such that F ⊆ S ⊆ U. Fail if |U| < k or if a
whole forbidden clique is forced. If U is free, complete F with the lowest
available vertices. Otherwise take an ambient maximal clique C ⊆ U with
the fewest unforced vertices, breaking ties by ascending clique mask. Every
free set must omit some vertex of C outside F. Branch by the first omitted
vertex in increasing order, forcing each preceding optional vertex. These
branches partition the possible free sets. If |F| = k, testing F suffices,
and branches that would force more than k vertices can be skipped.

The same fixed-graph decision has a SAT encoding. Use one variable per vertex,
one negative clause per forbidden clique, and a prefix counter requiring at
least k selected vertices. A satisfying assignment can be trimmed to k by
heredity. Encode each prefix bit p(i,j) as the equivalence
p(i,j) ↔ p(i−1,j) ∨ (x(i) ∧ p(i−1,j−1)), with the empty-prefix and zero-target
base cases fixed. A graph plus checked UNSAT certificate for k = 10 would
establish the finite nonexistence claim needed for a proposed order-41 witness.
Archive the raw edge list, clique masks, CNF and proof. Independently check
every listed clique for global maximality and replay the proof against the
reconstructed clauses. For UNSAT it suffices that all listed cliques are
genuine, since any free set satisfies their clauses even if some true maximal
cliques are absent. A SAT refutation of a candidate must check the returned
set against all of the graph's maximal cliques.

## Calibration

The execution pass will test every labeled graph for 1 ≤ n ≤ 5 and every
threshold 1 ≤ k ≤ n, with n, edge mask and k in increasing order. In an edge
mask, bit positions follow lexicographic pairs (u,v) with u < v. Use one
thread, no seed, and a 60-second wall clock cap. Emit one row per graph with
its maximum free size, so the two implementations can compare values directly.
The expected totals are 1,099 graphs and 5,405 threshold decisions.

Use the edgeless graph on four vertices (β = 4), a triangle with an isolated
vertex (β = 3), and the diamond of two triangles sharing one edge (β = 3).
The triangle's edge passing the test inside a triangle-plus-isolate graph
exercises ambient maximality. The final replay will also query a small set of
fixed-graph threshold cases around β using the SAT encoding when an independent
solver is available. A prospective witness still needs an independent
definition-based check.

## Scope of later exploration

An external run has already covered degree-eight order-41 circulants. A
separate order-41 clique-number-four SAT campaign stopped after bounded model
counts on two orderings. Its authors report a finite K₄-free result and an
order-41 clique-number-five proof conditional on a Ramsey catalogue. The
search excludes these runs from its initial calibration and retains the witness
criterion above.
A new candidate-generation round needs a distinct family or a deliberate
independent audit. [Circulant run](https://erdosproblemaday.com/day/151-k10-the-shape-of-a-counterexample) · [SAT and finite-case report](https://github.com/edisonymy/erdos-lean-research/blob/main/research/erdos151/ALLOCATION_CHECKPOINT.md)
