# Avoiders whose intersections have a common step

**Theorem.** Let $F$ be an admissible nonstarred family on $[n]$ with at least two members, and fix $c$. Let $G$ be the members missing $c$. Suppose $G$ has a common point, and there is a positive integer $q$ such that each intersection of two distinct members of $G$ is a singleton or a progression of step $q$. Then

$$
|F|\le |P(F)|+1\le 1+\binom n2,
$$

where $P(F)$ is the pair shadow. Neither the size of the avoiders nor the lengths of the intersections are bounded. The fixed step is required only inside $G$. In particular two transversal pairs $\{c,a\}$ and $\{c,a+q\}$ suffice if every two avoiders meet in step $q$. For $q>1$ the two pairs alone allow proper divisor steps.

This is a supplement to the [interval proof](INTERVAL.md). We use its rooted counts, plus the endpoint-sum argument from [Bie's sharper near-star proof](https://github.com/notesbyjoshua/Lean-Proofs/blob/ffbfbb4b67d934671d5ccecf81ada2680f1c769f/Erdos%20272/Nonstarred/SharperNearStar.md). The new issue is that an interval in a residue class can straddle $c$ without containing it.

## Basic charges

Translate $c$ to zero. Retain the interval proof's notation for the rooted support $V$ and the cells $(i,j)$ representing rooted AP members $d[-i,j]$ of size at least four. A primitive pair on the line has gcd $d$ before scaling. Write $D_d$ for the number of cells and $P_d$ for the set of covered primitive bad pairs. These pairs forbid their rooted triples. A defective pair of a rooted non-AP of size at least four also forbids its rooted triple and is private among rooted members. The interval proof gives $D_d\le |P_d|+1$. A step with unit deficit must contain the cell $(2,2)$. Indeed both extents are at least two, and adding a missing $(2,2)$ during rectangle completion costs no new primitive mixed pair at that cell, since $\gcd(2,2)>1$. Thus if it were absent the completion bound would leave no deficit.

First suppose $|G|\le2$. Each avoider misses at least two of $\{-2d,-d,d,2d\}$ on each deficit step. The trace on the five-term member must be an AP missing zero, and no three of these four points form an AP. Along each path of consecutive deficit steps $d,2d,\ldots,2^{k-1}d$, let $m_i$ denote the number of signs missed at distance $2^id$, for $0\le i\le k$. Then $m_i+m_{i+1}\ge2$, hence $\sum_i m_i\ge k$. Equality requires both endpoints zero and the values alternating zero and two. Thus $p$ deficit steps use at least $p$ omitted points of $V$ with a unique possible omission set in case of equality. These points free their central pairs. With two avoiders either the union of their omissions on $V$ has size at least $p+1$, or their traces agree. In the latter case some avoider has an exterior point, giving one further shadow pair through it since every member has size at least two. This proves the theorem for these cases.

## Intervals on a lattice

Assume $|G|\ge3$. The pairwise intersections of avoiders all lie in the same lattice $\Lambda=b+q\mathbb Z$ through a common point $b$. The common core is a nonempty interval on $\Lambda$. For each avoider, take its maximal lattice interval about this core. All remaining points are private among avoiders, since any shared point must be joined to the core by a lattice interval in the avoider. Call those avoiders that are entirely lattice intervals *pure*, and write $I$ for them. Choose one private point from each other avoider, giving $X$.

Use the interval proof's fringe $S$ and reserved pairs $Q$ formed from $I$, taking every interval, interior and endpoint in lattice order. Both are empty when $I$ is empty. Recall that $Q$ consists of shadow pairs left and right of the interval core of $I$, within its outer extremes, with an actual pure avoider strictly inside. Each such pair forbids its rooted triple by disjointness. Each point of $S\cup X$ in $V$ frees its central pair. For a point outside $V$ use the pair with a fixed common point, which is outside $Q$ and all rooted resources.

As before let $z$ count the rooted non-APs of size at least four whose defective pairs are all in $Q$. For each, choose a defective pair $u<v$ of minimum gap. An actual pure avoider strictly inside it forces a lattice point of the member in $(u,v)$. If the lattice interval from $u$ to $v$ were itself a member, the trace would be a progression $u,u+t,\ldots,v$ with at least three terms. The first and last adjacent pairs have smaller gap and are nondefective. Their gcds equal $\gcd(|u|,t)$, which divides $\gcd(|u|,|v|)$. Their hulls with zero therefore cover the entire hull of $0,u,v$, a contradiction. The missing lattice interval assigned this way is unique by privacy. Passing to lattice indices in the interval proof's endpoint-sum count gives

$$
|I|+z\le |S|+|Q|+1.
$$

It remains to pay for each step using $P_d\setminus Q$ and other available pairs, preserving the charges for $S,X$ and the nonexceptional non-APs.

## Steps with no reserved primitive bad pair

Here $P_d\cap Q=\varnothing$. A step needs at most one extra pair, and only if $d[-2,2]$ is a member. Its four nonzero points carry three *primitive* good pairs, the edges of the path
$$
 -2d,\quad -d,\quad d,\quad 2d.
$$
These are disjoint as resources across steps by gcd, and none is a defective pair or a primitive bad pair. A good pair covered by a rooted AP can be used if it is outside $Q$ and missed by an avoider, because its rooted triple would be disjoint from that avoider. The fourth good pair $\{-2d,2d\}$ is not primitive. We will use it only in specified cases and check all conflicts.

If zero lies in $\Lambda$, orient the common core positively. Negative points occur in at most one avoider each. Thus the negative pair works, since $|G|\ge3$ and every pure avoider is positive.

Now let $0\notin\Lambda$. At most two of the four points lie on $\Lambda$. Indeed any three of these four offsets include a consecutive pair in units of $d$, which would give $q\mid d$ and then $0\in\Lambda$. Points outside the lattice are called exterior. Each belongs to at most one avoider. A good pair with both endpoints exterior is therefore outside $Q$ and missed by some avoider.

1. Prefer a primitive good pair with both endpoints exterior, choosing a one-sided pair whenever possible.
2. If the exterior points are precisely $-2d,2d$, use the fourth good pair. Here $-d,d\in\Lambda$ implies $q\mid2d$. If there is a pure avoider then step $2d$ is inactive, since its cells would miss the pure avoider. Otherwise every nonzero point on step $2d$ is exterior, so that step uses a one-sided pair if it needs an extra pair. Neither possibility reuses the fourth pair.
3. In the remaining case the exterior points form an opposite pair $\{x,-2x\}$ with $x=d$ or $x=-d$. Each primitive good pair has an exterior endpoint and hence lies outside $Q$. Use any one missed by an avoider, if available.

If none is missed in case 3, each avoider's trace on the four points covers the three edges of the path. Since the trace is an AP or empty and none of the four-point set's triples is an AP, there are at most two trace points. The only possible covers are therefore the two opposite pairs and the middle edge. In particular any avoider containing $-2x$ must contain $x$.

Draw one directed edge $x\to-2x$ for every such step. The resulting graph is a union of paths, since each vertex has indegree and outdegree at most one and magnitudes strictly increase. Every vertex is exterior, belongs to $V$, and occurs in at most one avoider. The sets of avoiders containing successive vertices are nested by the implication just proved. Consequently the points of a path that occur at all belong to a single avoider. At most one path vertex lies in $X$, and none in $S$. For a path of $k$ edges the remaining vertices therefore give at least $k$ unused central pairs, each unavailable as a rooted pair because some avoider omits its nonzero endpoint. These pay for the path.

## Reserved steps when zero is on the lattice

If $0\in\Lambda$ and $P_d\cap Q\ne\varnothing$, then $q\mid d$. Restrict to $\Lambda$ and divide by $q$. The interval proof's restricted rectangle applies at step $d/q$ because every actual rooted cell must reach the largest left endpoint of a pure avoider. Its possible extra charge is the negative good pair already described.

## Reserved steps when zero is outside the lattice

Put $g=\gcd(|b|,q)$ and $h=q/g\ge2$. If $P_d\cap Q\ne\varnothing$, the endpoints $dx,dy$ of such a pair lie on $\Lambda$ and $\gcd(x,y)=1$. Thus $g\mid d$, and $\gcd(d,q)\mid b$ forces $\gcd(d,q)=g$. On this line the lattice positions in scaled coordinates have a single residue $r\bmod h$ coprime to $h$.

Every covered pair of scaled gcd $h$ is an additional resource. Both original points are multiples of $hd$, hence of $q$, so every pure avoider misses them. The pair is not reserved, and it lies in a rooted AP, excluding any defective use. These extra pools are disjoint across steps by gcd. No active step is a multiple of $q$, because then all its rooted cells would miss every pure avoider. Thus no extra pair is used as a primitive charge on any active step.

The only fourth good pair used above on an unreserved step $d'$ occurs when $-d',d'\in\Lambda$. In this case $q\mid2d'$ and $q\mid2b$, hence $h=2$. Equality of its gcd $2d'$ with $hd$ would force $d'=d$, impossible since the latter step has a reservation. The exceptional fourth pair used below for $h=4$ has a separate disjointness check.

Complete the rectangle as usual. The union of the primitive bad and additional pools still acquires at most one new mixed pair per added cell by the injection into missing cells. Write $l,M$ for the attained extents, $t=l+M$, and $D$ for the completed cell count. Write $P$ for the completed primitive bad count and $E$ for the number of pairs of scaled gcd $h$ there. A reserved primitive pair must straddle the common point of the pure avoiders, have both endpoints congruent to $r$, and have scaled gap at least $2h$. Indeed the rooted progression covering it must meet the pure avoider strictly inside. There are at most $t/h+1$ lattice points, so at most $R=(t/h+1)^2/4$ reserved pairs.

For $t\ge64$, use the sieve in [STAR.md](STAR.md). For $u$ nonzero coordinates in an interval about zero, allowing either side to be empty, their number of primitive pairs is at least
$$
 \binom u2-\sum_{p\le u}\binom{\lfloor u/p\rfloor}{2}
 \ \ge\ 0.27u^2-\frac u2+\frac u2\sum_{p\le u}\frac1p,
$$
where $p$ runs over primes. Indeed the number of multiples of $p$ is at most $\lfloor u/p\rfloor$ and $\sum_p1/p^2<0.46$. The right side is at least $0.27u^2-1$ for every $u$, using the primes through five for $u\ge5$, the prime two for $2\le u\le4$, and direct inspection below two. For $u=t\ge64$ the prime reciprocal sum exceeds $3/2$ by the primes through 29. Removing at most three good pairs gives $P\ge0.27t^2+0.25t-3$.

Set $v=t/h$. Reservations require $v\ge2$. The multiples of $h$ in the scaled interval give $u=\lfloor l/h\rfloor+\lfloor M/h\rfloor\ge v-2$ nonzero coordinates after division by $h$. Thus $E\ge0.27(v-2)^2-1$. Consequently
$$
 R-E\le-0.02v^2+1.58v+0.17\le31.375.
$$
At least three cells have $i+j<3$, so $D\le t^2/4+t-2$. Therefore
$$
 P+E-R-D\ge0.02t^2-0.75t-32.375>0,
$$
since the last expression is positive at 64 and increasing thereafter.

For $3\le t<64$, [check_lattice.py](check_lattice.py) enumerates 1,052 rectangles up to reflection. For each of 91,518 nonempty choices of rectangle, modulus and residue it upper-bounds reservations by counting eligible primitive bad pairs straddling a single cut. Each cut between consecutive scaled points is tested, allowing a cut immediately after a common point. Moduli with $2h>t$ are impossible. Only the following rows have $D+R-P-E>0$, using the exact cut maximum for $R$.

| $l,M$ | $h$ | $r$ | $D$ | $P$ | $R$ | $E$ | Excess |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| 3, 3 | 2 | 1 | 10 | 10 | 2 | 1 | 1 |
| 6, 6 | 4 | 1 or 3 | 43 | 42 | 1 | 1 | 1 |

In the first row, attaining two reservations requires both $\{-3,1\}$ and $\{-1,3\}$. The first supplies a pure avoider strictly between $-3d$ and $d$, so the one-sided cell $(0,3)$ is absent. Adding it during completion costs no new mixed pair, saving one. In the second row, adding a missing $(2,2)$ costs no new charge at that cell since its gcd is neither $1$ nor $4$. If present, use the additional good pair $\{-2d,2d\}$, missed by every pure avoider since the lattice residue is odd. Its gcd $2d$ is not divisible by $q$, as $\gcd(d,q)=g=q/4$, so it is outside every auxiliary pool. The step $2d$ is inactive because $\gcd(2d,q)=2g$ does not divide $b$, so no point of that step meets a pure avoider. Thus no primitive charge uses this pair, and different fourth pairs have different gcds.

Thus the rooted count is at most $|P(F)|-|S|-|X|-|Q|+z$. Adding $|X|+|I|$ and applying the chain count proves the theorem.

The finite check requires only `python3 -OB problem272/check_lattice.py` from the repository root.
