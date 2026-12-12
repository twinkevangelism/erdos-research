# Excluding clique number five at order 41

This reconstructs the clique-number-five exclusion reported in
[Edison Yi's dossier](https://github.com/edisonymy/erdos-lean-research/blob/main/research/campaign-dossier.md).
The proof below uses the classical small Ramsey numbers, Turán's
theorem with its equality case, and the order-13 Ramsey catalogue
and attachment check in [our earlier audit](OMEGA4.md). It uses no
claim from Yi's unavailable proof. The argument is a written
proof, with the small attachment check implemented in Python.

Let β(G) be the largest size of a set containing no nontrivial
ambient maximal clique. A free set of an induced graph stays
free in the ambient graph. Disjoint anticomplete free sets
can be joined. An independent set and an open neighborhood are
free. We use these facts freely.

## Two small bounds

Every graph on at least 14 vertices has a free five-set. The
Lean declaration is `Erdos151.free_five_of_fourteen`. A graph
on 18 vertices with β ≤ 5 has maximum degree at most five. If it
contains a triangle, two vertices of the triangle are free
and at most six vertices outside the triangle are adjacent to
them. The at least nine remaining vertices supply a free
four-set, giving six in all. If the graph is triangle-free,
R(3,6) = 18 supplies an independent six-set. So any 18 vertices
contain a free six-set, using the classical Ramsey bound.
[Cariolaro, R(3,6) = 18](https://ajc.maths.uq.edu.au/pdf/37/ajc_v37_p301.pdf)

If a 17-vertex graph has β ≤ 5, it is triangle-free and has
minimum degree at least four. Here is the audit route for this
statement. For an edge in a triangle, its two endpoints are
free. Their closed neighborhood has size at least nine,
since otherwise there is a free four-set anticomplete to the
pair. The maximum degree is at most five and the pair has
a common neighbor, so the neighborhood union has size exactly
nine. Both endpoints have degree five and have exactly one
common neighbor. Thus triangles are edge-disjoint and there is
no K₄. If a triangle exists, keep only one edge per triangle,
together with all lone edges. The spanning graph F obtained
this way is triangle-free, and any independent set of F is
free in the original graph. Choose the retained edge in one
triangle opposite a specified vertex of the triangle. This
gives F maximum independence at most five and a vertex of
degree at most three, contradicting the audited degree bound
for triangle-free order-17 graphs. For that degree bound,
degrees at most two contradict R(3,5) = 14. A degree-three
vertex leaves the unique published triangle-free order-13
graph with independence at most four. The attachment check
on that supplied graph excludes all pairs-compatible triples
of neighborhoods for the three neighbors of the removed
vertex. [Radziszowski–Kreher catalogue](https://repository.rit.edu/article/640/) · [McKay's data](https://users.cecs.anu.edu.au/~bdm/data/ramsey.html)

## Anchor profiles and a counting rule

Suppose G has 41 vertices, β ≤ 9 and a K₅ Q. Every degree in G
is at most nine. For each q_i ∈ Q let A_i be its exterior
singleton fibre and let Z be the set of exterior vertices with
no neighbors in Q. The four anchors other than q_i form a
free set anticomplete to the exterior vertices with trace
contained in {q_i}. Therefore β(G[Z ∪ A_i]) ≤ 5 and
|Z| + |A_i| ≤ 17. Each omission of one anchor must leave at
least 19 of the 36 exterior vertices hit by the other four.

Write d_i = 5 − δ_i for the exterior degree of q_i and c_i
for the number of repeated incidences after omitting q_i.
For each i, Σ_{j≠i} δ_j + c_i ≤ 1. Thus Σδ_i ≤ 1.
With one deficit, every trace is a singleton or empty,
because any doubleton would give a repeated incidence under
at least two of the four zero-slack omissions. With zero
deficits, any tripleton or larger trace violates a budget under
an omission outside three of its anchors. Two doubletons also
violate a budget under an omission outside their union. This
gives exactly the three profiles below.

Call a fibre regular and single if its anchor has degree nine
and its five exterior neighbors are precisely A_i. For every
z ∈ Z and every such i, z has a neighbor in A_i. This follows
from degree-nine saturation of q_i. If z has just one neighbor
a in A_i, the edge za is globally maximal since it is the only
place for the private clique obstructing addition of z to
N(q_i). Two vertices z,z′ with the same unique neighbor a
in A_i would be nonadjacent, by that maximality. They would
join the four vertices of A_i − {a} to give a free six-set
in Z ∪ A_i. Consequently at most five z ∈ Z can have exactly
one neighbor in each regular single fibre.

For a fixed z, write d = d_Z(z) and let u count the regular
single fibres in which z has exactly one neighbor. With j
regular single fibres, their total contribution to the degree
of z is at least 2j − u. Summing the last paragraph over the
j fibres gives Σ_{z∈Z} u(z) ≤ 5j.

## All-singleton, full-degree profile

Here |Z| = 11 and j = 5. The degree cap gives d + 10 − u ≤ 9,
so 2e(Z) + 11 ≤ 25 and e(Z) ≤ 7. Also α(Z) ≤ β(Z) ≤ 5.
By Turán's theorem on the complement, at least seven edges
are required, with equality only for K₃ disjoint union four
copies of K₂. That graph has a free six-set, which contradicts
β(G[Z]) ≤ 5.

## All-singleton, one-deficit profile

Here |Z| = 12 and j = 4. The degree cap gives d + 8 − u ≤ 9,
so 2e(Z) − 12 ≤ 20 and e(Z) ≤ 16. Each regular single residual
Z ∪ A_i has order 17 and minimum degree four. Thus
d + 4(4 − d) ≤ 9 for a zero-trace vertex with d ≤ 2, which
is impossible. Therefore d_Z(z) ≥ 3 throughout Z and e(Z) ≥ 18,
a contradiction.

## One-doubleton, full-degree profile

Here |Z| = 12 and j = 3. Let q_x,q_y be the endpoints of
the doubleton trace and b its vertex. Let B = N(b) ∩ Z.
Every z ∈ Z has a neighbor in each endpoint exterior fibre
A_x ∪ {b}, A_y ∪ {b}, by degree-nine saturation. This costs
at least 2 − 1_B(z) neighbors. The regular single fibres give
d + 6 − u + 2 − 1_B(z) ≤ 9. Summing yields
2e(Z) ≤ 27 + |B| ≤ 34, since b has two anchor neighbors.

In the three order-17 residuals the minimum degree four
requires at least 4 − d neighbors per regular single fibre.
If d ≤ 1, three such contributions plus the endpoint cost
already exceed the degree cap. If d = 2, the three contributions
consume six neighbors. The only way to meet both endpoint
fibres with the remaining slot is to use b. The unique
common-neighbor rule makes zb a maximal edge, so the
degree-two zero-trace vertices form an independent set.
There are at most five of them. Hence e(Z) ≥ 16 and |B| ≥ 5.

In fact b has degree at most seven. If its degree is nine,
among the three regular single anchors at least one has
no neighbor in N(b) outside Q. This is because b already has
two Q neighbors and at least five neighbors in Z, and any
other exterior neighbor touches at most one anchor. Adding
that regular single anchor to N(b) is free. Any new clique
would lie inside at most three vertices of Q and so would
extend inside Q. That gives a free ten-set. If the degree is
eight, the same argument finds two regular single anchors
with no neighbor in N(b) outside Q. Adding both gives a free
ten-set because any new clique lies in at most four vertices
of Q. Thus |B| = 5, d(b) = 7, and b has just its two anchor
neighbors and B as neighbors.

Now 2e(Z) ≤ 27 + 5 and e(Z) ≥ 16, so all inequalities in the
aggregate uniqueness bound are equalities. In particular every
z ∉ B in Z meets each of A_x and A_y in exactly one neighbor.
Since |Z − B| = 7 and |A_x| = 4, choose two of these vertices
with a common unique neighbor a in A_x. Both edges to a are
globally maximal because q_x has no other common neighbor
with either vertex. In particular the two chosen vertices
are nonadjacent. Join them to A_x − {a} and the four vertices
of Q − {q_x}. This is a free nine-set by anticompleteness of
the three free selections. The only neighbor of b in this
nine-set is q_y. The edge b q_y extends to a triangle with
q_x, so adding b gives a free ten-set. This is the final
contradiction.

The argument excludes clique number five on its stated
published and audited inputs. Together with the verified
K₆-free lemma and the triangle-free case, the remaining
order-41 cases in this project have clique number three or
four. The clique-number-three exclusion reported by Yi still
requires an independent reconstruction.
