# A near-star criterion from interval intersections

Fix a point $c$ of $[n]$ in a nonstarred admissible family $F$ of at least two members. Let $G$ be the members missing $c$ and $h=\max_{B\in G}(n-|B|)$. Write $P(F)$ for the pair shadow. Then

$$
\boxed{\ 3h\le n\quad\Longrightarrow\quad |F|\le |P(F)|+1.\ }
$$

This extends [Bie's criterion](https://github.com/notesbyjoshua/Lean-Proofs/blob/ffbfbb4b67d934671d5ccecf81ada2680f1c769f/Erdos%20272/Nonstarred/SharperNearStar.md), which assumes $3n\ge10h-2$. We use his small-avoider argument and parity count, together with the [interval theorem](INTERVAL.md). The additional step is to allow a single avoider outside the main interval class and to pay for it from the class's common core.

## At most three avoiders

Here no size hypothesis is needed. We recall the proof for completeness. Translate $c$ to zero. Use the interval proof's count on the rooted members (those containing zero), with nonzero support $V$. Let $p$ count the steps with unit deficit in the primitive bad pairs. Each such step $d$ contains the member $d[-2,2]$. Indeed its two extents are at least two and, if missing, this cell would strictly improve the deficit on completion since its mixed pair has gcd two in scaled units. Each avoider misses at least two of the four nonzero points of that member because no three form an AP.

Group the deficit steps into maximal doubling paths. On a path of $k$ steps let $m_i$ count the omitted signs at the $k+1$ successive distances for one avoider. Then $m_i+m_{i+1}\ge2$, so $\sum m_i\ge k$. Equality forces both endpoint counts zero and all counts alternating zero and two. Thus each avoider omits at least $p$ points of $V$ and there is at most one possible omission set of size $p$.

Let $s$ count the different avoider traces on $V$. Their omissions on $V$ have union of size at least $p+s-1$ for $s\le3$. Indeed a union of size $p$ allows at most one trace, and a union of size $p+1$ allows at most two, one missing exactly $p$ points and the other missing the entire union. These omissions free that many central pairs. There are also at least $|G|-s$ shadow pairs with an endpoint outside $V\cup\{0\}$. A repeated trace forces an exterior point, hence such a pair since there are no singletons. If $|G|-s=2$ then three traces coincide. With only one exterior pair any avoider touching the exterior must equal this pair, and at most one more avoider equals its trace, impossible. These exterior pairs are unavailable to rooted members. The rooted count now gives $|F\setminus G|\le |P(F)|+p-(p+s-1)-(|G|-s)$ as required.

## The interval classes

Suppose $|G|\ge4$ and $n\ge3h$. Any two avoiders meet in at least $n-2h+1>\lceil n/3\rceil$ points and any three meet in at least $n-3h+2\ge2$ points, since the omitted sets all contain $c$. Thus two avoiders meet in an interval or a step-two AP. Put two distinct avoiders in the same class when they meet in an interval. This is transitive. Two interval intersections along a path would have a common interval of at least two consecutive points in the third intersection, ruling out step two.

If $A,B$ both meet $C$ in step two, these progressions have the same parity by triple overlap. The opposite parity occurs at least $\lfloor n/2\rfloor-h$ times in $C$. All those points and $c$ are absent from both $A$ and $B$. Therefore

$$
|A\cap B|\ge n+\lfloor n/2\rfloor-3h+1\ge\lfloor n/2\rfloor+1. \tag{1}
$$

There cannot be three classes. Otherwise representatives of three classes meet pairwise in step two and all three pairs satisfy (1). The only possible case is odd $n=3h$ with each pair meeting in all odd points. Then $c$ is even. Each representative has at least $(h-1)/2$ even points, pairwise disjoint across the three representatives. Together they exhaust the $3(h-1)/2$ available even points, with equality in each size. A fourth avoider meets at least two representatives in step two, necessarily in odd points since every triple has at least two points in common. Its even points can therefore come only from the third representative. The minimum size forces all of them and every odd point, duplicating that representative.

Within a single class the total intersection is a nonempty interval if there are at least two members. Fix one member and intersect it with each of the others. The resulting intervals overlap pairwise by the triple bound, so they have a common point. If there is only one class the interval theorem finishes the proof.

If there are two classes, every within-class intersection satisfies (1). Two such intervals, one from each class, would overlap in at least two points since their union misses $c$. This is impossible for a cross-class intersection of step two. Thus one class is a single avoider $B$. The remaining class $G_0$ has at least three members. Its common interval $J$ has at least two points, since the intervals realizing its two endpoints each have length at least $\lfloor n/2\rfloor+1$ and their union misses $c$.

## Paying for the last avoider

The rooted counting argument in [the interval proof](INTERVAL.md) applies with $G_0$ alone as the avoiders. That part of the proof for at least three avoiders uses no singleton members, the nonempty common core and interval intersections. It does not need the smaller family to be nonstarred.

Pick $y\in J\setminus B$, possible since $B$ meets each member of $G_0$ in step two. If $y\in V$, the pair $\{c,y\}$ in the shadow is unavailable because $B$ misses it. This central pair has not been used in the interval proof. Both the fringe $S$ and the private choices $X$ are outside the common core. If $y\notin V$, take the pair from $y$ to any other point of $J$. It lies in the shadow, cannot be used by a rooted member and is disjoint from the previous charges as a slot. Neither endpoint belongs to $S\cup X$, and no interval in $G_0$ lies strictly between the two core points. Thus in either case one extra slot can be subtracted from the rooted count. This pays for $B$ and proves the claim.

## Consequences for few avoiders

For $|F|>1+\binom n2$ put $u=h-1>n/3-1$. In the [weighted omission bounds](OMISSIONS.md) substitute $m\ge\binom u2$, $w\ge u$, or $w=n-1$ if no two-point transversal contains $c$. For example, the coefficient $1/8$ gives, for $n\ge15$,

$$
 |G|>\frac{n^2}{144}-\frac{257n}{320}+\frac{2111}{960}.
$$

The resulting sufficient thresholds improve those obtained from the earlier criterion.

| Centre | $\#G>n$ for all | $\#G>2n$ for all |
| --- | ---: | ---: |
| Any | $n\ge259$ | $n\ge403$ |
| No transversal pair through it | $n\ge153$ | $n\ge307$ |
| Ground endpoint | $n\ge36$ | $n\ge73$ |
| Ground endpoint without a transversal pair through it | $n\ge15$ | $n\ge49$ |

For the first row use the $1/8$ bound, for the second use $1/10$ and $1/8$ respectively, and for endpoint rows use $1/2$. Substitution at the listed starting points and the next step suffices because the quadratic differences have positive second difference.
