# A covering pair with a long intersection

Suppose $n\ge15$ is the **least** order admitting a nonstarred family
$\mathcal F$ of more than $1+\binom n2$ distinct sets with nonempty AP
intersections between distinct members. If $A,B\in\mathcal F$ are distinct
and $A\cup B=[n]$, then
$$
8(n-|A\cap B|)>n .
$$

The proof uses the starred estimate in STAR.md at smaller orders and
allows pair members. The least-order assumption enters only in the
compression step. This is a restriction on a hypothetical counterexample.
It leaves the case of uncovered points and the case of shorter intersections.

## Traces on the intersection

Write $Q=A\cap B$, $U=A\setminus B$, $V=B\setminus A$,
$r=|U|+|V|$, $q=n-r$. Assume $n\ge8r$. Then $r\ge1$ and the progression
$Q$ is an interval because $q>\lceil n/2\rceil$. Write
$Q=[\alpha+1,n-\beta]$, where $\alpha+\beta=r$.

For any non-AP $C$ other than the two anchors, both $C\cap A$ and
$C\cap B$ are APs and their union is $C$. Thus $C$ meets both $U$ and $V$.
It contains at most one point of $Q$. Otherwise the first two successive
terms of $C\cap Q$ are successive terms of both APs, since $Q$ is an
interval. The two APs would have equal steps and overlap, making $C$ an AP.

Write $H=C\setminus Q$. Count non-APs other than the anchors in two
classes. Let $T$ count the triples $\{u,v,x\}$ with $u\in U$, $v\in V$,
$x\in Q$. Let $J$ count those with $|H|\ge3$. There are no non-APs left
over since pairs are APs.

## Compressing the $J$ rows

The claim is $J=0$ for $r\le2$, and otherwise
$$
J\le B(3r-3),\qquad B(m)=1+\binom m2+\lfloor(m-1)/4\rfloor.
$$
For $|H|\ge3$ and $x\in C\cap Q$, one anchor trace contains $x$ and at least
two points of $H$. In a three-term subprogression of that trace containing
$x$, the other two points are outside $Q$. Hence $x$ is in one of
$$
[\alpha+1,2\alpha-1],\quad [n-2\beta+2,n-\beta],\quad
[(n-\beta+2)/2,(n+\alpha)/2].
$$
Indeed, two outer points on one side must extend in the direction of $x$.
Outer points on opposite sides have $x$ as midpoint. These three ranges
are disjoint under $n\ge8r$. Call the first two the near layers and the
third the middle layer. If one side has no outer points only its opposite
near layer is needed. In that case everything used lies in an interval
of length $2r-1\le3r-3$.

When both sides are nonempty choose
$g\in\{\max(\alpha,\beta)-1,\max(\alpha,\beta)\}$ so that the following
two integer translations have the same parity. Move the right outer
interval to $[1,\beta]$, and the left one to
$[\beta+g+1,\beta+g+\alpha]$. The translations are $\beta-n$ and
$\beta+g$. Move each near layer with its adjacent outer interval, and
move the middle layer by the arithmetic mean of the translations. Each
near layer extends away from the gap between the two new outer intervals.
The images of the middle layer lie strictly between $\beta$ and
$\beta+g+1$, since their bounds are
$(\beta+g+2)/2$ and $(2\beta+g+\alpha)/2$ and
$g\ge\max(\alpha,\beta)-1$. Thus the map is injective with image in an
integer interval of length $2r+g-2\le3r-3$.

For the $J$ rows every intersection is still an AP after this relabelling.
To check it, consider a progression in such an intersection, with at most
one point in $Q$. A progression with at least three terms and all outer
points on one side is translated as a whole, including the near point
if present. If both sides occur, a common gap of at least $(q+1)/2$ is
necessary to reach the opposite side using at most one point of $Q$.
Two terms on the same side are impossible at that gap. The only remaining
case of length at least three is two opposite outer points and their
midpoint. The choice of the mean translation preserves that triple.
Shorter intersections need only injectivity.

We have obtained an admissible family at order $3r-3<n$. If it is
nonstarred, minimality bounds it by $1+\binom{3r-3}2$. If it is starred,
the known starred estimate gives $B(3r-3)$. This proves the claim.

## Joint accounting of intervals and crossing triples

Let $k$ count the distinct $x$ used by the $T$ triples, setting $k=1$
if $T=0$. The complete bipartite graph on $U,V$ is the union of
$\max(|U|,|V|)$ matchings, by cyclically shifting the larger side against
the smaller. For a fixed matching, if two different edges occur, their
triples must all have the same $x$ to meet one another. If only one edge
occurs there are at most $k$ choices of $x$. Therefore for $r\ge2$,
$$
T\le\max(|U||V|,k\max(|U|,|V|))
   \le\max(\lfloor r^2/4\rfloor,k(r-1)).
$$

Let $I$ be the number of interval members of length at least three.
These share a point $c$ by the interval property. Intervals through any
point give $I\le\lfloor(n+1)^2/4\rfloor-3$ by counting endpoint choices
and excluding lengths below three. At a ground endpoint only two short
intervals need exclusion, but the resulting $n-2$ is smaller.

We also have
$$
I\le \max\{(r+1)n,\ \lfloor (n-k+2)^2/4\rfloor+r(k-1)\}.
$$
This is immediate if $T=0$, if $I=0$, or if $c\notin Q$. Otherwise let
$a$ be the number of points of $Q$ up to and including the first active
$x$, and $b$ the number from the last active $x$ to the right end of $Q$.
Let $s=q+2-a-b$ be the span of the active positions, counted inclusively.
Then $k\le s\le q$. Put $L=c-\alpha$, $R=n-\beta-c+1$.
Intervals touching either outside part have at most
$\alpha R+\beta L+\alpha\beta$ choices. An interval wholly in $Q$ must
hit every crossing triple, so it contains every active position. Thus
$$
I\le\alpha R+\beta L+\alpha\beta+\min(L,a)\min(R,b).
$$
The two minima cannot both be strictly below their second arguments,
since $L+R=q+1\ge a+b$. Hence the bound is piecewise affine in $c$ and
is maximized at an end of $Q$ or at the first or last active point.
An end gives at most $(r+1)n$. At the first active point the expression
is $(\alpha+a)(\beta+b)+\alpha(s-1)$, and at the last it is the same
with $\beta(s-1)$ instead. These are bounded by
$(n-s+2)^2/4+r(s-1)$. By convexity it suffices to check $s=k,q$,
and at $q$ the bound is at most $(r+1)n$.

Adding the bound for $T$ and using convexity again at $k=1,q$ gives
$$
I+T\le M=\max\left\{
\lfloor(n+1)^2/4\rfloor+\lfloor r^2/4\rfloor,\
(r+1)n+q(r-1),\
\lfloor(r+2)^2/4\rfloor+r(q-1)+q(r-1)
\right\}.
$$
Here $\lfloor r^2/4\rfloor\ge r-1$ and $q(r-1)\ge\lfloor r^2/4\rfloor$.

## Remaining progressions and the large-order estimate

For fixed step $d\ge2$, AP members of length at least three share a
residue and, after scaling, a common point as intervals. The same endpoint
count gives the bound
$$
S_2(n)=\sum_{d=2}^{\lfloor(n-1)/2\rfloor}
\left(\left\lfloor\frac{(\lfloor(n-1)/d\rfloor+2)^2}{4}\right\rfloor-3\right)
$$
on their total. This uses the progression count in Bie's ThreeAnchors.md,
itself related to Yang's fixed-step cap. There is no singleton. Pair
members form a star or triangle, so their number $p$ is at most $n-1$.
Allowing two further rows for the anchors,
$$
|\mathcal F|\le S_2(n)+I+T+J+p+2 .
$$
If $r=1$, one anchor is the full ground set, making all members APs,
so we may omit $T,J$ and the allowance of two.

For $n\ge1200$ we have $S_2(n)\le n^2/6+n\log n$ by
$\sum_{d\ge2}1/d^2\le\sum_{d\ge2}1/(d^2-1/4)=2/3$
and the harmonic integral estimate. For $r\ge2$, using $r\le n/8$
gives $M\le65n^2/256+n/2+1/4$. The same bound covers $I$ when $r=1$.
Also $J\le9n^2/128$. Therefore
$$
|\mathcal F|\le (1/2-7/768)n^2+n(\log n+3/2)+5/4
\le 1+\binom n2.
$$
The final inequality follows from
$7n/768\ge\log n+2+1/(4n)$, true at 1200 by $\log1200<8$
and preserved by differentiation.

## Refinement and small arithmetic check

For $15\le n<1200$ the preceding integer bounds suffice except at 44
parameter pairs. In those cases the same bounds suffice if $p\le r+1$.
Otherwise $r\ge2$ and the $p\ge4$ pairs share a centre $z$. Any member
missing $z$ must contain all $p$ leaves.

* If $z\in Q$, all non-AP members except possibly the anchors have
  size at most $r+1$, so they contain $z$. Each has a private defective
  triple through $z$, by the nearest-offset argument of STAR.md. Its
  arithmetic hull is missing a point of the member, so it cannot be in
  either AP trace on the anchors. Thus it must have one other point
  each in $U,V$. Consequently $T+J\le\lfloor r^2/4\rfloor$.
  An avoider of $z$ exists and must be an AP. If $p>\lceil n/2\rceil$
  this avoider is an interval of length at least $p$ on one side of $z$.
  Hence the number of intervals containing $z$ is at most
  $(n-p)(p+1)$. Those missing it contain all $p$ leaves, giving at most
  $\lfloor(n-p+2)^2/4\rfloor$ more by their span.
* If $z\notin Q$, intervals through $z$ number at most $r(n-r+1)$.
  Those avoiding $z$ again number at most $\lfloor(n-p+2)^2/4\rfloor$.
  Use the smaller of this combined estimate and the preceding two bounds
  for $I$, for each $1\le k\le q$.

The companion check_cover.py checks all $15\le n<1200$,
$1\le r\le\lfloor n/8\rfloor$. It evaluates integer bounds only and
uses explicit errors even under Python optimization. Its 89,393 cases
comprise 1,185 full-ground cases, 88,164 coarse estimates and 44 refined
estimates. Each gives $|\mathcal F|\le1+\binom n2$, proving the reduction.

The earlier two-almost-full-anchor bound and private-triple method are
discussed in [Bie's endpoint notes](https://github.com/notesbyjoshua/Lean-Proofs/blob/ffbfbb4b67d934671d5ccecf81ada2680f1c769f/Erdos%20272/Nonstarred/EndpointAnchors/Proof.md).
The result above is a written argument with a small arithmetic check,
pending independent review.
