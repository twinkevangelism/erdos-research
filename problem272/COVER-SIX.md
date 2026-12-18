# A smaller support for a covering pair

Suppose $n\ge15$ is the least order admitting a nonstarred family
$\mathcal F$ of more than $H(n)=1+\binom n2$ distinct sets whose
intersections between different members are nonempty arithmetic
progressions (APs). If distinct members $A,B$ cover $[n]$, then

$$
6(n-|A\cap B|)>n.
$$

This strengthens the factor eight in [the covering-pair argument](COVER.md).
It does not cover an arbitrary long intersection whose two members
miss part of the ground set. The result uses the written arguments in
that note, [the pair bound](pair-degree.md) and [the starred bound](STAR.md).
The small numerical checks below use only integer arithmetic.

## Which rows need a middle point?

Assume the contrary, and put $Q=A\cap B$, $U=A\setminus B$,
$V=B\setminus A$, $r=|U|+|V|$, $q=n-r$, so $q\ge5r$.
The case $r=1$ follows from the factor-eight result.
The AP $Q$ is an interval $[\alpha+1,n-\beta]$, with $\alpha+\beta=r$.
As in COVER.md each non-AP $C$ other than the two anchors meets
both $U,V$ and has at most one point in $Q$. Indeed its traces on
$A,B$ are APs whose union is $C$. Two successive points of their common trace on the interval $Q$ would
be successive in each AP, giving the same step and making their union an AP.

Write $D_C=C\setminus Q$. Count these non-APs by

* $T$ for triples $\{u,v,x\}$ with $u\in U,v\in V,x\in Q$,
* $J$ for rows with $|D_C|\ge3$.

If a $J$ row contains $x\in Q$, one anchor trace contains $x$ and
at least two outer points. A three-term subprogression through $x$ in
that trace places it in one of the near intervals
$[\alpha+1,2\alpha-1]$, $[n-2\beta+2,n-\beta]$, or in the middle interval
$[(n-\beta+2)/2,(n+\alpha)/2]$. Only use the middle interval when
both sides are nonempty. The intervals are disjoint. An AP having at
most one point in $Q$ and points on both outer sides has step at least
$(q+1)/2>\max(\alpha,\beta)$, so has at most one point on each side.
Thus a middle row has both outer sides represented, with at most
two points of each of $U,V$ and at most four outer points in total.
An intersection through a middle point of a middle row has at most
three terms. These facts require just the displayed gap estimate and
the separation of the three intervals.

Call two middle rows with the same $x$ and disjoint outer traces a
**conflict**. Let $B(m)=H(m)+\lfloor(m-1)/4\rfloor$. We will use the
following two bounds, writing $T_0=\lfloor r^2/4\rfloor$.

1. In the absence of a conflict, or in the absence of a near row
   among the $J$ rows, we have $J\le B(2r-2)$ for $r\ge3$.
   For $r=2$, $J=0$.
2. With both a conflict and a near row, we have $r\ge6$ and
   $J\le\min(B(3r-4),T_0+16(3r-6))$.

For the first bound, if there is no conflict delete the middle point
of every middle row in the $J$ subfamily. Intersections remain APs
since the only altered intersections had at most three terms. They
are nonempty by absence of a conflict. The rows remain distinct.
A newly duplicated outer trace would occur as an original intersection
of two rows, yet the trace has at least three points on both outer
sides combined and is not an AP by the gap estimate.

Each surviving intersection of at least three terms is now entirely
in one outer side together with its adjacent near interval. Translate
the two such blocks into disjoint consecutive positions. Their combined
size is $2r-2$ if both sides occur. In the one-sided case a single block
has size $2r-1$. Reflect it to start at 1. The farthest near point
$2r-1$ can occur only in a row $\{1,v,r,2r-1\}$ with $1<v<r$.
Indeed a three-term progression through it with both other points
in $[1,r]$ requires those points to be $1,r$, and the other anchor
trace cannot use the same outer pair. Delete $2r-1$ from all such
rows. They still share $1,r$, and deleting an extreme preserves APs.
Any duplicate would mean that $\{1,v,r\}$ itself was another $J$
row, impossible since it would be a non-AP intersection.

For a conflict with no near row, use the translation
in COVER.md with gap $g\in\{\max(\alpha,\beta)-1,\max(\alpha,\beta)\}$
chosen for parity. This puts the middle in the gap between the two
outer blocks, and uses just $r+g\le2r-2$ positions since a conflict
requires at least two points on each side. In each compression the
least-order hypothesis and the starred bound apply to the image.

For the second bound, take conflicting rows $C,D$ through $x$. Their
disjoint traces contain at least three points each, giving $r\ge6$.
Both outer sides have at least two points, so the same translation
with both near intervals restored uses at most
$2r-2+\max(\alpha,\beta)\le3r-4$ positions. It preserves AP intersections
as in COVER.md, since the only three-term progression crossing sides
uses the middle point and the two translations have the same parity.

The $J$ rows through $x$ number at most $T_0$. Each has a private
defective triple through $x$ by STAR.md. Such a triple has to contain
one point of each of $U,V$, because the anchor traces are APs.
Any $J$ row missing $x$ meets $D_C$ and $D_D$. There are at most
16 choices of a pair witnessing these two meetings. All $J$ rows
are non-APs on a support of size at most $3r-4$ in the original
coordinates, by the injective translation above. The pair bound
therefore gives $16(3r-6)$ more rows.


## Intervals and the other steps

Let $I$ count interval members of length at least three, $P$ those
of step at least two and length at least three, and $p$ pair members.
There are no singletons. As in COVER.md,
$$
 |\mathcal F|\le P+I+T+J+p+2,\qquad
 I\le \lfloor(n+1)^2/4\rfloor-3,\qquad p\le n-1.
$$
Write $k$ for the number of different $Q$ positions used by $T$,
setting $k=1$ if $T=0$. The matching argument in COVER.md gives
$T\le\max(T_0,k(r-1))$.

Write $g(s)=\lfloor(n-s+2)^2/4\rfloor+r(s-1)$ and
$L(s)=\max((r+1)q,g(s))$. If every interval member contained in $Q$
has to contain certain positions of span $s$ (inclusive), then
$I\le L(s)$. In fact $I\le(r+1)q$ when $s\ge n-2r$.

To see this, use the common point of the intervals and count by ends
as in COVER.md. A common point outside $Q$ gives $I\le r(q+1)$.
For a common point in $Q$ the maximum is reached at an endpoint or
at the first or last required position, by the piecewise affine
calculation there. An endpoint gives at most $(r+1)q$. At the first
required position, with $a$ positions up to it in $Q$, the count is
at most
$$
 h(n+2-s-h)+\alpha(s-1),\qquad h=\alpha+a .
$$
This is at most $g(s)$. If $h\le r+1$, substitute $\alpha\le h-1$
to get at most $h(n+1-h)-(s-1)\le(r+1)q$. If $h\ge r+1$ and
$s\ge n-2r$, the quadratic product decreases with $h$ there,
so substitution of $h=r+1,\alpha=r$ gives the same bound.
Reflection handles the last required position. For span at least
$k$, we also have $I\le L(k)$ by convexity before rounding down,
since $g(n-2r)=rq+r+1\le(r+1)q$. This applies to the $T$ positions.

As in COVER.md put $t_d=\lceil n/d\rceil$ and
$$
 S=\sum_{2\le d<n/2}(\lfloor(t_d+1)^2/4\rfloor-3).
$$
Then $P\le S$. For $k>K=\lceil q/2\rceil$ there is a stronger bound
$$
 P\le S'=\sum_{2\le d<n/2}
 \min\big(\lfloor(t_d+1)^2/4\rfloor-3,\ u_d(t_d-u_d+1)\big),
\quad
 u_d=\min(\lfloor(t_d+1)/2\rfloor,\lceil(r-1)/d\rceil+1).
$$
Indeed, the APs at one step $d$ all have one residue. Some $T$
position in $Q$ misses this residue, so every such AP must meet
the outer set. In their lattice let $a,b$ count the outer points
on the two sides and $w$ the inner ones. We have
$a+b\le\lceil(r-1)/d\rceil+1$ and $w\ge\max(a,b)$ since $q\ge5r$
and $2d<n$. The intervals on that lattice share a common point.
If this point is in the left exterior, there are at most
$a(w+b+1)$ intervals, by maximizing at the innermost left point.
If it is in the interior, the intervals touching the exterior
number at most $\max(aw+b+ab,bw+a+ab)$, maximizing at either
end of the interior. Each bound, and its reflection, is at most
$(a+b)(w+1)$. Maximizing this with $a+b+w\le t_d$ proves the claim.

## Combining the bounds

For the ordinary case in part 1 above we have
$$
 P+I+T\le\max\left\{
 S+\lfloor(n+1)^2/4\rfloor+T_0,\
 S+L(K)+K(r-1),\
 S'+2qr
 \right\}.
$$
If the bound on $T$ uses $T_0$, take the first expression. Otherwise
maximize $L(k)+k(r-1)$ over $1\le k\le K$ at the endpoints by
convexity before rounding. Here $r-1\le T_0$. For $k>K$ use $S'$
and take the endpoints of $[K,n-2r]$, then use
$I\le(r+1)q$ up to $q$. The resulting endpoint bounds are covered
by the second and third expressions.

For part 2, the conflict at $x$ and a near row have positions in
$Q$ separated by at least $(n-4r+10)/2$. Indeed for the left side
subtract $2\alpha-1$ from $(n-\beta+2)/2$ and use $\beta\ge2$.
Use reflection on the right. Let $s$ be the span of these positions
together with all the $T$ positions. Then
$$
 s\ge s_0=\lceil(n-4r+12)/2\rceil,\quad
 I\le L(s),\quad T\le T_0+2(s-1).
$$
At most $T_0$ triples use $x$. Every other triple must meet both
disjoint traces $D_C,D_D$. Its outer edge thus belongs to the union
of two vertex-disjoint bipartite graphs with parts of size at most
two each, consisting of the two ways to choose opposite colors from
the two traces. Partition those edges into two matchings. A matching
supports at most $s-1$ triples. If two edges are used their positions
must all agree and there are at most four edges, while $s-1\ge4$.
If just one is used there are at most $s-1$ positions apart from $x$.
This proves the bound. Moreover $p\le r+1$. Otherwise the pair members
form a star, and one of the two conflicting rows and the near row
misses its hub. That row has at most $r+1$ points and must contain
all the leaves, a contradiction. It now suffices to check
$S+L(s)+T_0+2(s-1)+J+2+r+1$ at $s=s_0,q$ by convexity before rounding.

## Arithmetic and reproduction

For $n\ge1200$ use $S\le n^2/6+n\log n$ from COVER.md and
$$
 S'\le rn(2/3)+2(n+r)\log n+2n
 \le n^2/9+(7/3)n\log n+2n .
$$
Indeed each term is at most $(r/d+2)(n/d+2)$, and
$\sum_{d\ge2}1/d^2\le2/3$ by telescoping $1/(d^2-1/4)$.
The ordinary $J$ bound is at most $2r^2\le n^2/18$.
The first two ordinary expressions after subtracting $S$ are at
most $37n^2/144+n+1$, using $rq\le5n^2/36$ and
$$
 g(K)+K(r-1)\le((n+r)/2+2)^2/4+rq .
$$
The third after subtracting $S'$ is at most $5n^2/18$.
For part 2 we can use $J\le n^2/144+8n$ and the ordinary bound on
$P+I+T$, which did not depend on $J$. In all cases this gives
$$
 |\mathcal F|\le(23/48)n^2+n(\log n+3)+2
$$
when using either of the first two ordinary expressions and
$J\le n^2/18$. The third gives at most
$4n^2/9+n((7/3)\log n+3)+1$. Both are at most $H(n)$, by direct
comparison at 1200 using $\log1200<8$ and differentiation after
dividing the difference by $n$.

For $15\le n<1200$ run **node check-cover-six.cjs** from this
directory. The script checks the displayed integer bounds.
In 41 ordinary cases it uses $p\le r+1$ first and then, for each
larger $p$, the refinements of COVER.md. For a hub in $Q$ the
non-AP count $T+J$ is at most $T_0$, and for $p>\lceil n/2\rceil$
the interval count is at most $(n-p)(p+1)+\lfloor(n-p+2)^2/4\rfloor$.
For an outer hub the interval count is at most
$r(q+1)+\lfloor(n-p+2)^2/4\rfloor$ in addition to $L(k)$.
The script checks all $1\le k\le q$ in this last case.
There were 118,162 ordinary checks without refinement, 1,110 pair
counts in the 41 refinements, and 113,490 conflict checks.
This completes the reduction. The proof is a draft for review.

The deterministic integer verification used Node.js 24.24.0 on one thread.
