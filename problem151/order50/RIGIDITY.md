# Pair entropy and a barrier to free-set-preserving descent

Private proof draft for #7. Let Q be a maximal q-clique with q ≥ 4. As in [PROOF](PROOF.md), a deletion is safe when every free set afterwards was free before. For an exterior vertex w let t_w be its trace size, and write M = ∑(t_w−1)₊.

## Global separation of pairs

**Lemma.** If no single edge of Q can be safely deleted, all unordered pairs in Q have distinct exterior common-neighbor signatures P_e. More precisely if P_e ⊆ P_f and e,f are disjoint, then |P_f minus P_e| ≥ 2.

Choose a maximal clique C blocking deletion of e = xy, so both faces opposite its endpoints extend outside C. Each endpoint of f sees all of C outside Q, hence belongs to C by maximality. The two extensions of the faces must respectively miss x and y and are distinct. They lie outside Q since they miss an anchor and are not that anchor. Both see f and neither sees e. For pairs sharing one endpoint, use just the extension missing the endpoint of e outside f. Thus equality is impossible in both cases. This proof works for any clique of size at least three, even when the ambient clique is larger.

The resulting binary matrix has distinct pairwise intersections of its columns. Complementing bits relates it to two-separable group testing. The separation here follows directly from the private-face condition. For any probability distribution π on pairs, subadditivity gives

    H₂(π) ≤ ∑_w h₂(π({e : e ⊆ T_w})).

Taking π uniform and putting A = max over 0 < u ≤ 1 of h₂(u)/√u gives

    log₂ binom(q,2) ≤ ∑_{t≥2} h₂(t(t−1)/(q(q−1))).

To convert to a price per unit of M, split at t = √q. For t ≥ √q the ratio q h₂(t(t−1)/(q(q−1)))/(t−1) is at most A √(q/(q−1)) √(t/(t−1)) = A + O(q^(−1/2)). For smaller t the bound h₂(u) ≤ u log₂(e/u) makes the ratio O(log q/√q). Consequently

    M ≥ (2/A − o(1)) q log₂ q.

The maximizing u solves (1+u) ln(1−u) = u ln u. The derivative of the difference of the two sides is ln((1−u)/u)−2/(1−u), strictly decreasing, so there is just one interior root. Numerically u ≈ 0.24149 and 2/A ≈ 1.2323776089382164. The [verification report](HARDENING.md) gives a rational enclosure and a uniform error bound. The strict improvement needs no numerical optimization since A ≤ 2/(√e ln 2) < 2 by maximizing √u log₂(e/u).

The available budget is M ≤ ∑ s_i ≤ q(b−q+1). Thus b ≥ q−1+(2/A−o(1)) log₂ q. A slightly better statement follows by counting nonempty slots as well. This only excludes cliques close to b. For q proportional to b strictly below b the upper bound is quadratic, and for fixed q the entropy requirement is constant. Neither compares directly with an order tending to infinity.

## Protecting edges against arbitrary simultaneous deletion

Use a fixed edge-minimal four-clique-free graph L arrowing a triangle under two edge colors, with isolates discarded. Existence follows from Folkman's theorem, with explicit constructions recorded by [Kaufmann, Wickus and Radziszowski, Table 1](https://msp.org/involve/2019/12-5/involve-v12-n5-s.pdf#page=102). Each edge lies in a triangle by minimality.

Glue a fresh L along an edge uv of a host, identifying one edge with uv and adding no other edges between new vertices and the host. Every triangle of the copy is still globally maximal. In **any** spanning safe deletion every edge of this copy must remain. Otherwise the remaining portion of L has a two-coloring with no monochromatic triangle. Keep its red edges and all edges lone in that portion. This is triangle-free. It hits each original triangle of L, because the triangle must contain a new globally maximal clique, necessarily a surviving triangle or a lone edge. Coloring the kept edges red and all other original edges blue contradicts arrowing. This works for arbitrarily many fresh copies meeting only along original host vertices or edges.

Here are two applications.

* At q = 4 take six mutually independent slots, one on each pair. Protect the twelve spokes by this construction. No anchor edge xy can disappear, since its triangle with the corresponding slot would have no surviving maximal subclique. Both spokes remain in gadget triangles. The protected graph has clique number four and M = 6. New vertices see at most one anchor.
* For large q take m = ceil(40 ln q) slots forming a clique. Choose traces so each ordered pair of different anchors is separated in the prescribed direction, each pair is jointly seen, and each trace has size at most 3q/4. Independent fair bits work with positive probability since the union bound on failure is at most 2q²(3/4)^m + m exp(−q/8). A mixed clique has size at most 3q/4+m < q for large q. Protect all slot-slot edges and all spokes. For any xy the clique consisting of x,y and their common slots is maximal because each other anchor must miss a common slot. To ensure this last property, impose also that for every distinct x,y,z a slot sees x,y but misses z. The extra failure probability is at most q³(7/8)^m = o(1). No new gadget vertex sees the entire clique. If xy disappears, every remaining subclique therein lies in one of its two faces. Each face still extends by a separating slot since the required edges are protected. This contradicts safety. Again the gadget vertices contribute zero to M. Thus M = Θ(q log q) even with unrestricted simultaneous safe deletions.

The second construction proves sharp growth order, not the optimal leading constant.

## Saturation without changing M

In fact **all anchors can simultaneously have degree β** in either construction. The following general padding lemma shows why their separate saturation constraints, even imposed jointly with the exact shared-zero formula, cannot by themselves imply a contradiction.

Let K be any fixed core constructed above, c its order and d_i its anchor degrees. For every sufficiently large integer B, take q independent classes P_i of sizes B−d_i, and join anchor i to all of P_i and no other new vertex. For each nonanchor u of K missing i, reserve c distinct vertices in P_i adjacent to u. Use disjoint reservations within each class. No other old-new edges are added. Call all reserved vertices marked. Their total number is bounded independently of B. Between distinct classes forbid all marked-marked edges. We need a triangle-free graph on the classes in which every independent set of size at least B−c lies within one class.

Here is a proof of existence. Take each allowed interclass edge independently with probability p = B^(−9/10). The expected number of pairs of triangles meeting in a vertex or edge is O(B⁵p⁶+B⁴p⁵) = o(1). Thus with high probability deleting one edge of each triangle loses at most one edge at each vertex. To check expansion, consider a mixed set of size exactly B−c with largest class contribution l ≥ (B−c)/q and k = B−c−l ≥ 1 outside. At least lk−O(1) candidate edges join the two sides. Their expected count is Ω(k B^(1/10)), so the probability of at most k edges is exp(−Ω(k B^(1/10))) by the binomial lower tail. There are at most q (qB)^(2k+c) choices at fixed k, by choosing the k outside vertices and at most k+c omissions inside the class. Summing gives o(1). Hence such a set retains an edge even after triangle removal. Larger mixed sets contain one of this size.

All edges meeting the padding are lone. Indeed the old neighbors of each new vertex are independent, and two new vertices with a common old neighbor are either in the same class or both marked. Thus all old forbidden cliques persist and any safe deletion leaves all new edges, then all old ones. No new vertex meets two anchors.

A free set larger than B would use more than B−c new vertices, all in a single P_i. It cannot contain i. If it contains a nonanchor missing i, it loses at least c positions in P_i, impossible. Otherwise all old vertices used belong to the old neighborhood of i, giving size at most d_i + |P_i| = B. The open neighborhood of each anchor gives equality. The zero fibre is unchanged in this padding step.

## A separate Ramsey-scale barrier

At arbitrarily large Ramsey jumps one can instead achieve **additive** proximity to the benchmark with the protected core intact. Keep a fixed connected K of order c. Choose k with R(3,k)−R(3,k−1) > c. Such k are unbounded since R(3,k)/k is unbounded by the [classical superlinear lower bounds](https://arxiv.org/abs/2505.13371). At order n = R(3,k) take a triangle-free graph on n−c vertices of independence k−1 by restricting a lower witness. Connect each component by a single bridge to a fixed nonanchor of K. The new edges are lone, M is unchanged, and the whole graph still resists every safe deletion. Its free number is at least k (use an independent (k−1)-set plus one anchor) and at most k−1+β(K). Here H(n) = k by strict increase of these Ramsey numbers. Thus even at the jump, fixed-core rigidity is consistent with β/H tending to one from above or at equality. A diagonal choice with growing q and k much larger than the core order gives the same limit and M = Θ(q log q).

The saturation and Ramsey-scale constructions are separate. Neither produces a counterexample to #151. In the saturation construction even deleting **all** old edges leaves β ≤ B by the very same count, which uses only the old neighborhood sizes and the lone attachments. This is precisely where preservation of the numerical bound differs from preservation of every free set. See [the core reduction](COUPLING.md) for conditions that survive numerical minimization.
