# A common deletion cost, and an exact core formulation

Private mathematical draft for #7, starting at 67923ea. No formalization or priority claim. Use ambient maximal cliques of size at least two throughout. A free set contains none of them. The maximum free size is β. See [the original question](https://www.erdosproblems.com/151) and [conventions](PROOF.md).

See [the verification report](HARDENING.md) for the exact mixed-clique hypotheses, Lean theorem names, strengthened regression tests and independence consequences.

## One optimization on all supports

Fix a maximal clique Q, |Q| = q ≥ 3. Write Z for vertices with empty trace on Q and Y for the union of all exterior supports, counting each vertex once. Write T(y) for its trace. Use arbitrary subsets W of Y, including adjacent vertices. Call W admissible when it contains no whole forbidden clique. Define two families of nonempty sets.

* A(W) contains C ∩ Q for each forbidden clique C meeting Q with C minus Q contained in W. This includes Q itself.
* For F ⊆ Z free in the **ambient** graph, B(F,W) contains C ∩ Z for each forbidden clique C meeting Z contained in F ∪ W.

Let τ denote minimum hitting size, with value zero on the empty family. Then

    β(G) = max over F,W [ |F| + |W| + q − τ(A(W)) − τ(B(F,W)) ].

Indeed no forbidden clique can meet both Q and Z. After fixing W the two hitting sets are independent choices on different ground sets. Removing them suffices. Conversely take F,W from an optimum free set. Its omitted anchors hit A and B is empty. Thus the formula loses nothing. The Z variable can be restricted to inclusion-maximal ambient-free subsets of Z, since on enlarging F the new vertices themselves cover every new constraint.

This is a coupled integer optimization. A single binary deletion vector on F must meet every row of B, even when rows originate from different supports. In particular a zero charged by several supports costs just one deletion. Likewise each omitted anchor is paid for once. There is no hypothesis that compatible choices made separately on pairs of supports glue.

For independent W the expression simplifies. Put a = b−q+1. Call y rigid if T(y) ∪ {y} is globally maximal. Then β ≤ b implies for every such W and every ambient-free F

    τ(B(F,W)) ≥ |W| − (a−|F|) − max(0, τ({T(y) : y rigid in W})−1).

Indeed any forbidden clique meeting Q with a single exterior vertex must contain that vertex's entire trace. In B every constraint now uses just one slot. Replacing τ(B) by the number of distinct zeros of F seeing W gives a weaker neighborhood expansion inequality. Taking W inside a single support removes the final penalty, as does using nonrigid slots from arbitrarily many supports. In the tight case |F| = a, every independent collection of nonrigid slots therefore has a matching into F by Hall's theorem, applying the inequality to each subcollection. If each such slot has a single blocking zero, two nonadjacent slots cannot use the same one. No slot-wise choice of different F is allowed.

## An exact threshold independent of marked cliques

Let R(k) = R(3,k). A counterexample somewhere is equivalent to a graph on R(b+1) vertices with β ≤ b for some b. Restrict an offending graph to that many vertices with b = H(n)−1, using induced monotonicity. Conversely H(R(b+1)) ≥ b+1. At the first bad order choose the fewest triangles among counterexamples, then the most edges. The graph has a triangle. Every nonedge has a common neighbor, since adding a lone edge preserves every old forbidden clique and introduces no triangle.

Let C consist of all vertices in triangles, J = G[C], and T the induced triangle-free remainder. Every edge incident with T is lone. Write I_x ⊆ V(T) for the neighbors of x in C's exterior, for x ∈ C. Each I_x is independent and adjacent core vertices have disjoint I sets. Conversely those two conditions and triangle-freeness of T suffice to prevent mixed triangles. Each vertex of J must lie in a triangle. Every nontrivial maximal clique in J stays maximal, including lone edges. Therefore

    β(G) = max over free S in J [ |S| + α(T minus the union of I_x for x in S) ].

This identity also holds for arbitrary J with those boundary conditions. Write k = α(T), s = b−k and ρ(S) = k−α(T minus the union). Form a family D on C of inclusion-minimal sets with |S|−ρ(S) > s, taking s ≥ 0. **All dependence on the exterior is now fixed before choosing the internal graph.** The exact failure criterion at order R(b+1) is that every D-member contain a nontrivial maximal clique of J. The criterion is equivalent in both directions by heredity of freeness, even though |S|−ρ(S) need not be monotone.

The compatible graph P on C joins x,y when their I sets are disjoint. In a first obstruction the following conditions are necessary.

1. No triangle-free subgraph of P hits every D-member with an edge. Such a subgraph would give a triangle-free Ramsey witness of impossible order by the identity.
2. Every J-edge must be in P. No subgraph of P with fewer triangles than J can cover D by its nontrivial maximal cliques. This allows arbitrary rewiring, including introducing edges absent from J.
3. **Every triangle edge xy of J has a private demand.** Deleting xy reduces the triangle count, so some D-member contains no forbidden clique of J−xy. It must contain both x and y, and all original forbidden cliques it contains use xy. For each such clique both faces opposite x and y must extend after deletion. In particular if J is four-clique-free the demand contains a triangle on xy and all its original forbidden cliques are triangles on xy.
4. For every triangle vertex v and every independent set I in G−v there exists a free b-set of G−v disjoint from I. Replace v by a new vertex with neighborhood I. The replacement has fewer triangles. All forbidden cliques of G−v remain, so its free (b+1)-set must use the replacement and avoid I. In the original graph the b-set must contain a maximal clique of the link of v, possibly a singleton. This works even for I outside the old link.
5. For any nonempty proper vertex set U, β(G[U]) ≥ H(|U|) by minimal order. In particular any set of d vertices that can be added to all free sets beyond a deletion of c vertices requires n−c < R(b−d+1) when d ≤ b. A uniform four-vertex cost bound alone would need a corresponding lower bound on a four-step Ramsey gap to close the argument at the jump.

One can apply the same demand reduction to any component of the graph of triangle-bearing edges alone. All crossing edges are lone. Replace α on the exterior by β of the exterior with the selected neighbors **forbidden to be used**, keeping the original exterior maximality test. The exterior need not be triangle-free for this version. In particular each such component must itself resist triangle-free spanning deletion hitting its maximal cliques. Otherwise make this replacement, keep the crossing edges and reduce the triangle count. In the four-clique-free case each component must arrow a triangle under two edge colors, since one color plus lone edges would otherwise suffice.

These give an exact parametrization by a triangle-free boundary, independent neighborhoods and a constrained covering problem. They do not classify the extremizers of that problem. A proof that every feasible maximal-clique cover at the Ramsey order admits a triangle-free edge cover in P would settle the conjecture. It would be enough to rule out the private-demand system under that order constraint. The [rigid examples](RIGIDITY.md) explain why dropping the order constraint or requiring preservation of every free set creates a different problem.

## Demand size, a simultaneous rank obstruction and the Ramsey gap

For every D-member X one has exactly |X|−ρ(X)=s+1 and ρ(X−x)=ρ(X) for every x in X. Indeed removing a vertex costs at most one in the score and must drop it below the strict threshold. In particular, the graph induced on X by J contains a forbidden clique, so |X| ≥ 2. Picking one maximum independent set of the exterior avoiding the union for X realizes all these one-vertex equalities simultaneously. For a private demand on xy this gives two free b-sets differing only by exchanging x for y, with the very same exterior. Each contains the rest of every original blocking clique inside X.

There is also a joint rank test. Take any triangle-free subgraph L of P. Choose any subgraph P' of P minus L such that no triangle of L ∪ P' uses both types of edge. One choice takes L to be the lone edges of J and P' all its triangle-bearing edges. Another uses L empty and P' = P.

Discard demands hit by L. For each remaining X let V_X be the span over the two-element field of the vectors e_i+e_j for edges ij of P'[X], using the core coordinates. Then the orthogonal spaces V_X^⊥ must cover the whole binary cube. Otherwise the cut defined by an uncovered binary vector hits every remaining demand, producing an impossible triangle-free edge cover. In particular

    ∑_X 2^(−dim V_X) ≥ 1.

The exact fraction missed by the union is the sum over all subfamilies A, including the empty one, of

    (−1)^|A| 2^(−dim(∑_{X in A} V_X)).

This follows by inclusion-exclusion, counting assignments constant on every connected component of the participating edges. It must vanish. It retains all dependencies among the demands. The sum bound alone throws them away. For the lone-edge choice each remaining X contains a maximal clique of order at least three, hence has rank at least two.

Finally set g = R(b+1)−R(b). At any vertex v keep any independent subset of its neighbors whose spokes all lie in triangles. Delete v and the remaining neighbors. Every free set in the residue accepts v, so at first failure at most R(b)−1 vertices remain. Consequently

    g + α(G[triangle-bearing neighbors of v]) ≤ d(v) ≤ b.

The left side uses the induced ambient graph on those neighbors. It forces at least g edges at every vertex, and charges the independent link choices against exactly the slack above g. For the four-vertex bound in [RECURRENCE](RECURRENCE.md), at a first bad order with a four-clique-free counterexample and b ≥ 11, the necessary gap inequality is R(b+1)−R(b−3) < 4b−18. Indeed the smaller threshold equals its Ramsey value if that value is smaller than the first bad order. Fixed-width gaps cannot be expected to pay a linear budget at every jump. If R(b+1)−R(b−3) ≥ c b held eventually for any c > 0, summation on a residue class modulo four would give Ω(b²), contradicting the [subquadratic Ramsey upper bound](https://www.sciencedirect.com/science/article/pii/0012365X8390273X). This is a barrier to paying the worst-case cost uniformly. Actual instances could have much cheaper deletions.

More quantitatively, for any fixed ε > 0, among B ≤ b < 2B only O(B/(ε log B)) indices can have a four-step gap at least εb. The sum of their gaps is bounded by the sum of all four-step gaps in the interval, at most 4R(2B), and each counted term is at least εB. Summing dyadic intervals gives density zero. This concerns the **indices** of jumps. No distribution of actual counterexamples is inferred.

## A simultaneous numerical replacement test

For any U meeting a triangle, replace its internal graph by any triangle-free graph L on U. Pick arbitrary independent sets I_x in G−U disjoint for adjacent pairs of L, and replace all boundary edges by those neighborhoods. Every triangle touching U disappears, so numerical minimality forces some independent S of L and a free set F in G−U with

    |F| + |S| = b+1,    F ∩ (union of I_x over S) = ∅.

Indeed the replacement has a free set of that size, and all new edges touching U are lone. Conversely the existence of these witnesses for every replacement is exactly resistance to this class of operations. For two vertices U meeting a triangle and L a single edge, the family of free b-sets in G−U cannot have two disjoint independent transversals. For U = Q this is a universal obstruction over all simultaneous choices of the replacement neighborhoods, with no need to preserve the old supports. This class of tests can reject the saturated construction in RIGIDITY by taking U to be its entire old core, L empty, and retaining its boundary.

## Independent check plan

Use deterministic random graphs, 300 labelled hosts of orders 4 to 10 at varied densities, seed 151. Compare the common cost with direct enumeration of free subsets for each maximal clique of size at least three. Compare the triangle-core identity and demand criterion against the same definition for every cap from α(T) to the order. Check pair separation under the single-deletion hypothesis directly by testing all subsets against the changed graph. These are implementation controls only. Pilot 12 hosts, then a single 60-second process with small bit masks, expected memory under 100 MB.

Run from this directory with Python 3.13.5 using `python3 coupling_controls.py 12` and `python3 coupling_controls.py 300`. The pilot took 0.32 s and the full check 5.37 s. All 300 hosts, 889 marked cliques, 1,810 caps and 1,132 unsafe edge incidences passed without timeouts. The checks exercise the identities and signature implication. They do not verify the probabilistic construction, the external theorems or the unrestricted conjecture.
