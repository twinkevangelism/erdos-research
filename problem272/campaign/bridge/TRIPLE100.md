# Separating three-element members at order 100

Under [BRIDGE.md](BRIDGE.md) at $N=100$, suppose the shortest member has size three. Here **triple** means any three-element family member, including those that are arithmetic progressions (APs). Assume that every point is avoided by a member of size at most $m$. In the first-cut problem such witnesses can always be chosen among the small non-APs.

The calculations below give the bound 4975 in the following cases.

* $m=5$ with any number of triples.
* $m=6$ with at least two triples.
* $m=7$ if two triples meet in one point, or if all triples together have empty intersection.

The case of exactly one triple when $m=6$ is not covered.

## Costs

Use [STEP100.md](STEP100.md), counting nonunit APs of length at least four. The unit contribution includes all unit intervals. When bounding triples separately, double counting a unit triple is harmless. Divide the following costs by 1000 only after adding the global term. Let $N_i$ be the maximum combined pair cost with $i$ forbidden sites, using the ordinary non-AP bound. Let $B_i$ be the corresponding cost for a bucket in which every counted non-AP has size at least four. The weights and hence both maxima are common to all buckets within a calculation. Write $S_B(i,r)=\sum_{j=0}^{r-1}B_{i+j}$ and use the same definition for $N$.

If the triples have empty total intersection, every point has an avoiding triple. A fixed triple and an avoiding triple meet at one or two points, so the ordered two-witness bound of BRIDGE with sizes three gives at most 675 non-APs. There are at most 4230 APs of length at least three, giving 4905 in total. Henceforth assume all triples share a point.

### One triple

Remove its contribution but keep the triple as a transversal. The two-witness partition of STEP100 with $v=3$ uses $j=1$ or $j=2$ points in common. All counted non-APs have size at least four. Bound the total bucket cost plus the triple by

$$
 1000+S_B(0,m)+\max\{S_B(1,m-1)+S_B(2,m-1),
                          S_B(1,m)+S_B(2,m-2)\}.
$$

In this argument a witness avoiding a point of the triple cannot be that triple. It must meet it. Neither witness needs to remain in the population being bounded.

### Two triples meet in exactly one point

Call that point $x$. Every triple contains $x$. Count the members through $x$ with at most $m$ ordered partners in an avoiding witness. Each remaining member hits both disjoint pairs left by removing $x$ from the two triples. In these remaining buckets all non-APs have size at least four. Each AP triple through $x$ uses one of at most $m$ pairs and each such pair allows at most three AP triples. Thus the bound is

$$
 S_N(0,m)+S_B(1,2)+S_B(2,2)+3000m .
$$

### Every two triples meet in two points

There are at least two triples here. Select two of them with common pair $x,y$ and distinct third sites $u,w$. Every member avoiding both $x,y$ must contain $u,w$.

If there are at most $m$ triples, count them separately. Order first by $x$, then by $y$ with $x$ forbidden, using an avoiding witness of size at most $m$ for each. The last bucket uses $u,w$ with both earlier sites forbidden. The bound is

$$
 S_B(0,m)+S_B(1,m)+B_2+1000m .
$$

If there are more than $m$ triples, they have a common pair. Indeed, delete their shared point. The remaining pairs meet pairwise and hence form a star or lie in a triangle, which has only three edges. Name the common pair $x,y$. The distinct third sites now outnumber $m$, so every member of size at most $m$ meets the common pair. Charge both-anchor members first. For those hitting exactly one anchor, the opposite witness contains the other anchor, leaving at most $m-1$ partners. The same final bucket through $u,w$ still works. Only the both-anchor class may contain non-AP triples. At most three AP triples contain the common pair. This gives

$$
 N_0+2S_B(1,m-1)+B_2+3000.
$$

## Computation

[triple100.py](triple100.py) and [extra100.txt](extra100.txt) use nine inclusive ranges covering $0\le2550-I\le440$, with $I$ the number of unit intervals. For larger deficits set every nonunit AP price to zero and use $N_i=B_i=1000(98-i)$. The program maximizes over all the claimed modes at once. In order, the maxima for the four modes at $m=5$ were 4974, 4729, 4784 and 4711. For the last three modes at $m=6$ they were 4852, 4975 and 4902. For the single-point intersection mode at $m=7$ the maximum was 4974. The empty-intersection bound of 4905 is a separate calculation.

An exploratory linear program suggested the weights. Only the listed integer weights enter either checker. [audit100.py](audit100.py) rebuilds the pair prices, uncovered endpoint bounds and combined costs from the archived integers.
