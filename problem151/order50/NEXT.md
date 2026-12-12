# Extension for H(n) = 12 and n ≥ 55

This additional written argument uses [the reduction](PROOF.md), [aggregate bounds](AGGREGATE.md) and [the six-repeat classification](DENSITY.md). Its conclusion is conditional on the indicated value of $H(n)$. It is independent of the proof through order 52.

## Residual edge prices

At orders 33, 34, 35 the minimum edge counts under $\beta\le8$ are 118, 129, 140. To see this, descend safely to a four-clique-free graph by (1) with $b=8$ (largest right side 30). We claim the subgraph consisting of the edges in triangles has maximum degree at most seven. Otherwise a vertex $v$ of degree eight has a triangle-free link on eight vertices without isolates. An independent four-set in the link would allow deletion of the other four neighbors and $v$, leaving at least 28 vertices that supply eight free vertices accepting $v$. Indeed no maximal link clique, including isolated vertices, lies in that independent set. Thus the link has independence at most three. Every link degree is at least two, since a vertex of degree at most one leaves at least six nonneighbors containing an independent triple. Equality at eight link edges makes it an eight-cycle or two four-cycles, both impossible. So there are at least nine link edges.

But $N(v)$ is saturated. Its at least 24 exterior vertices other than $v$ need at least $48-8=40$ crossings by sole-attachment injectivity. Their budget is at most $8(8-1)-2\cdot9=38$. This proves the claim. Bikov now applies to the triangle-bearing edges. Keep one color and the lone edges to obtain a triangle-free spanning graph with independence at most eight. Use [Goedgebeur–Radziszowski, Table 4](https://www.cs.rit.edu/~spr/PUBL/e3k12.pdf#page=11) in both directions.

## Possible four-cliques

Take a deletion-minimal counterexample with $\beta\le11$. Palomar handles clique number below four. For $q=5,\ldots,12$ the right sides of (1) are $52,48,42,35,25,15,3,-10$, so the maximum is four. Write $W=p+2t=M(Q)$, and $D=\sum_i(8-s_i)$. We have $W\ge6$, $z=n-36+W+D$ and $z+s_i\le35$. Thus $D-\min_i(8-s_i)\le 57-n\le2$, forcing a saturated anchor, $D\le2$ and $25\le z\le27$. For all four anchors put $X=\sum x_i$, $\delta=\sum_{v\in Z}(11-d(v))$. Then
$$
 2e+X+\delta\le C=11z+8W,\qquad
 X\ge\sum s_i(z+s_i-28),\qquad
 \sum_i(2f_8(z+s_i)-8s_i)\le C+6e .
$$
Here the middle inequality uses the slot bound in AGGREGATE.md. We can decrease $C$ for actual shared-slot degrees.

* At $z=27$, for $D=0,1,2$ respectively we have $C\le361,353,345$ and $X\ge224,210,196$. Thus $e\le68,71,74$. Even the smallest left side of the last inequality is 836, while the largest right side is 789.
* At $z=26$, $W+D\le7$. If $W=7$ then $D=0$. Each triple slot has at least two exterior neighbors meeting its trace, since the three anchors must have different adjacencies in its link (adjacent twins allow deletion). Thus its zero degree is at most six, saving four per triple. A pair slot that is the only exterior common neighbor of its two anchors saves one if one opposite face of $Q$ is private. Indeed the affected maximal cliques are $Q$ and the slot triangle. Failure to delete requires both spokes to extend, by distinct exterior vertices since there is no other common neighbor. This gives zero degree at most seven. For $t=0$ all pairs are covered so at least five are unique. For $t=1$, all three pairs through the missed anchor need pair slots and at least one is unique among five pair slots. For $t\ge2$ triples alone save eight. Thus $C\le337$, $X\ge192$, $e\le72$ and $776\le337+432$ is impossible.

Consequently **every** four-clique has $W=6$. By the classification in DENSITY.md each has exactly one doubleton per pair and no triples. Write $H'$ for the sum of the internal support degrees of shared slots over both memberships. Each such degree is positive, so $H'\ge12$. The two supports intersect only at that slot. We may therefore take $C=11z+54-H'$ by subtracting the internal degrees from the nine exterior places per shared vertex.

At $z=26$ and $D=0$ the preceding contradiction applies since $C\le328$. At $D=1$ the three saturated supports need 48 crossings each. The fourth needs at least $7\cdot5+3$ since its three shared slots also belong to saturated supports. Thus $X\ge182$, $e\le73$, and $762\le C+6e\le766$. More precisely the demand on the deficient support is $2\cdot118-56=180$, and on each saturated one it is 194. Hence $e=73$ (at 72 the upper bound is 760), $X=182$, $C=328$, and $H'=12$. Each saturated support then has $2e+x_i=194$, so all its slots have residual degree eight. With exactly six zero neighbors each, they have internal degree two. This contradicts $H'=12$, which forces internal degree one at every shared membership.

## The last case

Now $z=25$, $D=0$ and $n=55$. Let $N\le20$ count nonisolated singleton slots in their supports. Call those slots and all shared slots active. A zero with a sole neighbor in a given support owns that slot. Owners are injective within each support. Let $Y$ count active ownerships. Counting all other users at least twice gives $X\ge 4(50-8)+12+N-Y$.

In fact $Y\le2\delta$. At each zero, group its active ownerships by actual slot. Each group has size at most two. One anchor per group may be inserted into the zero's neighborhood, stopping at three groups. A clique using one inserted anchor can use only its sole slot, and that edge extends by activity. A clique using two or more has no common neighbor there and extends inside $Q$. The number of inserted anchors is therefore at most the local degree deficit and at least half the ownership count.

Every slot sees at least five zeros and has residual degree at most eight. Hence $\sum_i e(B_i)\le(3N+H')/2$. Summing the four residual edge counts yields
$$
 472\le4e+X+\sum_i e(B_i)
 \le2(329-H')-X-2\delta+(3N+H')/2
 \le478+N/2-3H'/2\le470 .
$$
This contradiction finishes the extension. At 54 the all-saturated six-pair case permits $z=24$ and residual order 32, outside the density proof above. At 53 the external partial theorem also has an explicit exception.
