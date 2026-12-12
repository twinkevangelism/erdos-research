# Structural and Computational Exclusions for the Order-41 Case of Erdős Problem 151

Private review material. The [LaTeX manuscript](order41.tex) is the main draft. See the [reviewer brief](REVIEW.md) for attribution and review targets, and the [clean-checkout guide](REPRODUCE.md) for a complete replay.

The outline below summarizes the proof. The proof inventory and
reproduction instructions are in the
[clique-four index](../../problem151/CLIQUE4.md) and
[adversarial audit](../../problem151/AUDIT.md).

## 1. Abstract

We give a finite exclusion argument for graphs of order
41 with clique number four and no free ten-set. The
argument reduces the 92 possible marked-clique profiles
to integer contradictions. A shared-slot inequality
counts distinct admissible insertions into free
neighborhoods and is used in the last four profiles.
Combining the clique-four and clique-five exclusions
with the verified K₆-free reduction and an independently
published K₄-free result yields the conjectured bound
at order 41 on the stated mathematical and computational
inputs. A triangle-free Ramsey construction attains the
upper bound 31.

## 2. Original problem and mathematical formulation

Write H(n) for the smallest independence number of a
triangle-free graph of order n. Let τ(G) be the minimum
size of a set meeting each globally inclusion-maximal
clique of at least two vertices. Erdős asks if
τ(G) ≤ n−H(n) for every simple graph on n vertices.
Angeltveit's upper bound on R(3,10) and Exoo's lower
bound on R(3,11) give H(41)=10. Thus the order-41
question is exactly whether every graph of that order
has τ≤31.

## 3. Related literature and contribution boundaries

The question and its K₄-free variant appear in the
work of Erdős, Gallai and Tuza. Triangle Ramsey numbers
give the numerical connection between independence and
clique transversals. Bikov's neighborhood bound for
minimal (3,3)-Ramsey graphs and the Radziszowski–Kreher
minimum catalogues are essential inputs. Earlier
work reported order-41 clique cases in Edison Yi's
dossier. Our clique-four certificate chain does not
depend on that unavailable proof. The independently
available Palomar package of SanskarX10 and contributors
supplies the K₄-free case at this order.

| Result to compare with the literature | Potentially distinct contribution | Known relationship |
| --- | --- | --- |
| Saturation and unique attachments | Exact marked-profile degree and slot budgets | Related local free-set arguments are surveyed by Erdős Problem a Day |
| Occupied-slot wedges | Crossings forced by one common owned slot | Uses ordinary Mantel and incidence counting |
| Deficit with repeated slots | Bounds simultaneously across overlapping supports | Generalizes the free-set insertion lemma already used in this project |
| Clique-four exclusion | Reproducible exact chain for all 92 orbits | Relationship to Yi's unavailable exclusions remains unverified |
| Order-41 composition | Combines the independently developed clique cases | The K₄-free component belongs to the public Palomar authors |

Novelty is not asserted for these statements.

## 4. Free sets and transversals

A free set contains no entire nontrivial ambient maximal
clique. Its complement is a transversal, and conversely.
Thus with β the maximum free size, β=n−τ, and the
order-41 target is β≥10. A free set of an induced
subgraph remains free in the whole graph, since any
ambient maximal clique contained in it is maximal in the
induced subgraph as well. Open neighborhoods are free
because their center extends every clique in them.

## 5. Structural reductions

Any no-free-ten candidate has maximum degree at most nine.
For every six-clique the maximum-degree bound leaves
enough vertices anticomplete to five of its vertices
to extend them to a ten-set. Lean verifies this
reduction, which also removes every larger clique.
At smaller orders the same free-set principle gives
free fours at nine, fives at fourteen and, using R(3,6),
sixes at eighteen. A free seven-set exists at order 23.
The latter uses an Euler coloring when every edge is
in at most two triangles. An edge in more triangles
already lets a free five-set extend by the edge's endpoints.

## 6. Marked-clique incidence classification

Mark a K₄. Each exterior vertex has one of 15 proper
trace masks, including the empty mask. The four
anchor exterior degrees are at most six, and each
three anchors must cover at least 15 exterior vertices
since their anticomplete residual has free number at
most six. The exact enumeration gives 979 labelled
vectors and 92 orbits under permuting the four anchors.
An independent deficit enumeration recovers the same
orbits by comparing the labelled sets.

## 7. Residual density bounds

For the full support B_i of an omitted anchor, the
residual on Z∪B_i has β≤6. If a maximal clique in an
enlarged free set uses an included anchor, it extends
to i since every support slot sees i and no zero
sees an anchor. K₄-free residuals of this order have
maximum degree six and admit a red/blue coloring with
both colors in every triangle. Retain one color, and
always retain lone edges. An independent set of that
triangle-free spanning graph is free in the original.
The published density bounds at orders 19–22 are
37, 44, 51 and 60. Independent counting bounds 38
and 49 handle residuals containing a K₄ at orders
19 and 20. The latter are impossible at orders 21
and 22 under β≤6. If t edges lie in triangles, the
retained graph loses at least ceil(t/2) edges.

## 8. Saturation and attachment inequalities

At a saturated anchor, each zero vertex meets its
support. The only possible private blocker for a
zero vertex with one support neighbor is the edge to
that neighbor. It is globally maximal. If two zeros
share it as their sole slot, they are nonadjacent and
can replace it by a free pair. Hence the sole slots
are injective. Counting the degrees of the zeros gives
both incidence ceilings and the aggregate lower bound
twice the number of zeros minus the number of slots.

## 9. Wedges and ownership

A double user of two occupied slots forces a lone edge
between their owners. Two such chosen edges sharing an
owner form a wedge. If neither double user sees the
opposite owner of its wedge, two free pairs can replace
three slots, giving a free ten-set. Each witnessing
crossing edge pays for at most one wedge because an
owner edge is lone. The wedge count at given owner
degree sum is bounded below by balancing the degrees.
These constraints give lower bounds on crossing demand
and on the total attachments of cheap fibres.

## 10. Shared-slot deficit inequalities

Define b(v)=9−d(v) for an empty-trace vertex. If an owner
slot is nonisolated within an anchor's support, its
anchor can be added to N(v) individually. The only
possible new two-clique has an extender. Choose one such
anchor for each distinct sole slot. Representatives
for a proper subset of the marked clique form a free
set and no vertex of N(v) meets two of them. They can
therefore be added simultaneously, and their number
is at most b(v). For all four anchors the same applies
when b≤2, while at b≥3 there are at most four groups.
Thus the bound on all four is 4b/3 plus the number
of repeated slots. The repetitions are recoverable
from trace counts because sole attachment forces the
count into that trace to be one.

## 11. Certificate methodology

A projection row records a zero vertex's internal
degree and attachment counts by trace. Trace capacities
take each actual graph edge once. Saturated-support
rows and inequalities count shared incidences for each
anchor where present. Per-row restrictions allow every
actual counterexample while forgetting many adjacencies.
For nonnegative integer weights on the upper resource
bounds, if every row has weighted cost strictly
larger than budget divided by |Z|, no aggregate exists.
Every required branch, catalogue cut and weighted
certificate is replayed. Sixteen sparse fixed-zero
CNFs use hashed RUP proofs against exact reconstructions.

## 12. Complete clique-four exclusion

The coverage chain is 92→90→17→13→12→10→8→4→0.
It combines anchor-link screens, arithmetic projections,
full supports, the unique 13-zero case, wedge rows,
pure minimum catalogues and two deficit passes. The
13-zero profile needs separate 14–18 edge arguments,
in addition to the sparse catalogue through 13 edges.
The final shared-slot pass excludes 13 edge counts
across four profiles. Input and output identities at
every stage are checked in the coverage ledger.

## 13. Other clique numbers

Triangle-free graphs satisfy the conjectured order-41
bound directly by R(3,10)≤41. For K₄-free graphs the
Palomar theorem applies with H(41)=10 and 8≤H(28),
the latter supplied by R(3,8)=28. Clique number five
has three trace patterns, removed by a Turan equality,
a zero-degree bound and a single-doubleton contradiction.
Clique numbers six and above are excluded by the
verified K₆-free reduction.

## 14. Lean formalisation

The local library checks the complement equivalence,
K₆-free reduction, support insertions, sole-attachment
and wedge primitives, and the representative step of
the shared-slot deficit argument. The Palomar adapter
has separate hypotheses for the published Ramsey upper
bounds and for the written high-clique exclusions.
The profile arithmetic, catalogue completeness and
sparse computation remain external to Lean.

## 15. Reproducibility

Run [verify_clique4.sh](../../problem151/verify_clique4.sh)
with nauty geng and drat-trim, then check the separate
order-17 catalogue proof inputs. For the public theorem
the [Palomar replay script](replay_palomar.sh) rebuilds
the declared scope against a supplied copy of the
pinned external commit. The audit report describes
the exact trust boundary, tested controls and toolchain.

## 16. Outstanding proof obligations

Independent human review should concentrate on the
necessary row inequalities, the triangle-edge density
reduction, the shared-slot degree bound, and the
catalogue completeness inputs. Machine replay checks
proof certificates and their domains. The inference
from the written reductions to those domains remains
a mathematical review obligation.

## 17. Limitations

The combined argument addresses order 41 only. It uses
published Ramsey results, finite graph catalogues,
written combinatorial proofs, and computer certificates.
It is not a single proof checked end to end by Lean.
Claims about other orders or independent originality
require separate work.

## 18. References

- P. Erdős, [Problems and results in combinatorial analysis and graph theory](https://combinatorica.hu/~p_erdos/1988-27.pdf), Discrete Mathematics 72 (1988), 81–92.
- P. Erdős, T. Gallai and Zs. Tuza, *Covering the cliques of a graph with vertices*, Discrete Mathematics (1992), 279–289.
- V. Angeltveit, [R(3,10) ≤ 41](https://arxiv.org/abs/2401.00392), 2025.
- G. Exoo, [On some small classical Ramsey numbers](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v20i1p68), 2013.
- B. D. McKay and Zhang Ke Min, [The value of the Ramsey number R(3,8)](https://doi.org/10.1002/jgt.3190160111), 1992.
- A. Bikov, [Small minimal (3,3)-Ramsey graphs](https://arxiv.org/abs/1604.03716), Theorem 8.2.
- S. P. Radziszowski and D. L. Kreher, [On (3,k) Ramsey graphs](https://repository.rit.edu/article/640/), Tables VI and VIII.
- SanskarX10 and contributors, [Partial progress on the K₄-free case of Erdős Problem 151](https://github.com/SanskarX10/palomar-erdos151/tree/71e8ad9a24d8239e4a28acc28155cf387be6a9dd), with contribution record and public Comparator run.

## 19. AI assistance

Codex assisted the structural exploration, code, Lean
reductions, and preparation of this draft. The private
issue history records the separate research roles and
review requests. The Palomar package publishes its own
contribution and AI assistance inventory. This draft
makes no authorship or peer-review claims.
