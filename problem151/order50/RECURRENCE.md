# A four-vertex recurrence and the thirteenth level

Private written argument for #7. Independent review pending. We use the definitions and safe deletion theorem of [PROOF](PROOF.md). Let $T_j$ be any universal order threshold for a free $j$-set, and $U_j=T_{j+1}-1$. Write $R_k=R(3,k)$.

**Claim.** For $b\ge11$ we may take
$$
 T_{b+1}=\max\left\{R_{b+1},\,T_{b-3}+4b-18,\,
 1+\max_{4\le q\le b+1}\big[U_{b-q+1}+(q-1)(b-q+1)-q+2\big]\right\}.
$$
At a particular order one can substitute the hypothesis $H(n)\ge b+1$ for $n\ge R_{b+1}$. In the inner maximum one can subtract the signature improvement in PROOF or the entropy improvement below.

Suppose $\beta\le b$. The last term gives safe descent to a four-clique-free graph $G$ on the same vertices. Its maximum degree is at most $b$. If its edges admit two colors avoiding monochromatic triangles, keep the red edges and all edges in no triangle. The result is triangle-free and hits every forbidden clique of $G$, a contradiction to the Ramsey hypothesis.

Otherwise take an edge-minimal noncolorable subgraph $F$, retaining isolated vertices. Every active degree is at least eight, each edge lies in at least two triangles and the mean edge codegree is at least three. These are precisely the noncolorable branch of the [Palomar core proof](https://github.com/SanskarX10/palomar-erdos151/blob/71e8ad9a24d8239e4a28acc28155cf387be6a9dd/Proofs/Twelve.lean#L845-L958) using [Bikov and Seymour](https://github.com/SanskarX10/palomar-erdos151/blob/71e8ad9a24d8239e4a28acc28155cf387be6a9dd/Proofs/BikovAndSeymour.lean). In particular the triangle count applies to the minimal core. No bound on the host degree is used for these three facts.

We adapt the star and square method of SanskarX10 and contributors at the above pin. The change is to keep the degree cap variable in both deletion budgets. Choose four vertices $A$. At each $w\in A$ retain an independent set $I_w$ of its neighbors containing all its neighbors in $A$, with every retained spoke in a triangle. Delete $A$ and all $S_w=N_G(w)\setminus I_w$. A free set on the remainder accepts all four vertices. Indeed a forbidden clique using $w$ would have to be a single spoke and that spoke extends. Thus cost at most $4b-18$ suffices.

For a center $v$, take a $G$-independent $J\subset N_F(v)$ and three leaves $L\subseteq J$. For $x\in L$ let $c_x$ be the ambient codegree of $vx$. Set $r(c)=2,1,0$ on $c\le4$, $5\le c\le6$, $c\ge7$ respectively. Retain $J$ at the center. At each leaf retain the center and $r(c_x)$ independent $F$-neighbors outside $N_G[v]$. There are at least $7-c_x$ candidates and any three in a link contain a nonedge. Writing $D_u=b-d_G(u)$, the cost is at most
$$
 1+d_G(v)-|J|+3+\sum_{x\in L}(d_G(x)-1-c_x-r(c_x))
 =4b-11-\left[|J|+D_v+\sum_{x\in L}(D_x+c_x+r(c_x)-4)\right].
$$
If the bracket reaches seven we are done.

Otherwise the bracket is always at most six. Replacing each $D_u$ by $\max(0,11-d_G(u))$ preserves that bound, and $c_x+r(c_x)\ge4$. This is exactly the natural-number weight hypothesis in the pinned proof. Here is the dependency boundary for reusing it.

* In [lines 2350–2408](https://github.com/SanskarX10/palomar-erdos151/blob/71e8ad9a24d8239e4a28acc28155cf387be6a9dd/Proofs/Twelve.lean#L2350-L2408) the common $F$-neighbors of an edge form an independent set. When there are at least four, their count plus the number of them of link degree at least three is at most six, by choosing the three heaviest. The link discharge gives average link degree at most three. The global codegree sum forces equality everywhere, including its local equality conditions.
* Apply the intermediate lemmas [h12_tight_edge_codegrees](https://github.com/SanskarX10/palomar-erdos151/blob/71e8ad9a24d8239e4a28acc28155cf387be6a9dd/Proofs/Twelve.lean#L1543) and [h12_square_in_cubic_link](https://github.com/SanskarX10/palomar-erdos151/blob/71e8ad9a24d8239e4a28acc28155cf387be6a9dd/Proofs/Twelve.lean#L1703). Neither assumes the maximum degree eleven. Every $F$-edge has codegree exactly three in both graphs, and an active vertex $p$ has an $F$-square in its $F$-link. The ambient diagonals are absent by four-clique-freeness.

Use that square as $A$. At each corner retain its two square neighbors and a third $F$-neighbor seeing neither. In its $F$-link the two neighbors exclude at most five other vertices together since their two triples overlap at $p$. The ambient triples are the same, so degree eight suffices. Each $S_w$ has size at most $b-3$. Consecutive sets intersect in at least three vertices, since all common neighbors are excluded from both independent sets. At most two vertices see all four corners. Otherwise at one corner the two square neighbors have identical triples in its link. Removing both and that triple leaves at least three $F$-neighbors, two nonadjacent. Together with the two square neighbors this gives $|J|=4$ and every leaf contributes at least one, a contradiction.

For each vertex occurring in $k>0$ of the sets, the number of consecutive pairs containing it is at most $k-1$ except at $k=4$, when it is four. Hence the union costs at most $4(b-3)-12+2$. Adding the square gives $4b-18$, as required.

## Consequences

At $b=12$, $T_9=36$. The inner bounds start at 65, 64, 58 for $q=4,5,6$ and decrease thereafter. Hence **if $H(n)\ge13$ and $n\ge66$, every graph has a free 13-set**. With $R_{13}\le68$, this gives $U_{12}\le67$ in the sense of an admissible bound. The [published bounds index](https://www.ramseygraphs.org/numbers) gives $R_{14}\ge67$. At 66 either $H=13$ and the argument applies, or $H=12$ and [NEXT](NEXT.md) applies. Thus #151 holds at 66 without deciding which Ramsey value occurs. At 65 both the square budget and the four-clique bound are short by one. Equality in the latter forces a saturated six-repeat profile and the classification in [DENSITY](DENSITY.md) applies to every four-clique.

At $b=13$ the same computation gives $T_{14}\le78$ using $R_{14}\le77$. This is a free-size threshold and does not establish #151 at arbitrary larger orders.

## A signature bound without choosing a removal order

At a deletion-minimal maximal clique, fix an anchor and sample a different anchor uniformly. The exterior common-neighbor signature identifies the sample. Its entropy is $\log_2(q-1)$. Subadditivity over the indicator bits, summed over the first anchor, gives
$$
 q\log_2(q-1)\le \sum_{w:t_w\ge2}t_w h_2((t_w-1)/(q-1))
 \le M\max_{2\le t<q}\frac{t}{t-1}h_2((t-1)/(q-1)),
$$
where $t_w$ is trace size and $h_2$ is binary entropy. For $t-1\ge(q-1)/8$ the coefficient is at most $1+8/(q-1)$. For smaller arguments, $t\ge3$ gives at most $1.5h_2(1/8)<1$, and $t=2$ gives less than one for large $q$. Thus $M\ge q\log_2 q-O(\log q)$. Take the maximum with the earlier bounds. In the reduction each unit above $2q-2$ subtracts one from the corresponding order cap.
