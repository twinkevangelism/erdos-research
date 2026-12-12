# Several members covering the ground set

Suppose $n\ge15$ is the least order admitting a nonstarred family
$\mathcal F$ of more than $1+\binom n2$ distinct sets whose intersections
between different members are nonempty arithmetic progressions (APs).

**Claim.** For any interval $Q\subseteq[n]$ with $|Q|\ge7n/8$, the
members containing $Q$ must collectively miss a point of $[n]$.

**Consequence.** The members of size at least $15n/16$ must
collectively miss a point, even when no common interval is specified.
Indeed, each intersection of two such members has size at least
$7n/8$, so is an interval. Each omission is therefore within the first
or last $n/8$ positions. Choose a member with the innermost omission
on the left, and one with the innermost omission on the right, using
an arbitrary choice on a side without omissions. If the chosen members
coincide, use that member and any other large member. Their interval
intersection is contained in every large member, giving the claim's
hypothesis. With at most one large member this conclusion is immediate
unless the full ground set belongs to the family, already excluded by
the full-ground calculation of [COVER.md](COVER.md).

This extends the earlier factor-eight restriction from two covering
members to any number. For two members the [factor-six bound](COVER-SIX.md)
is stronger. The proof uses [the sparse trace argument](LAYERS.md),
the interval calculation in COVER-SIX.md and the starred upper bound
$B(m)=1+\binom m2+\lfloor(m-1)/4\rfloor$ in [STAR.md](STAR.md).

## Reducing to sparse traces

Suppose the members containing $Q$ cover $[n]$. Write
$q=|Q|=n-r$, so $q\ge7r$. We may exclude the full ground set as above.
Pick one covering member for each of the $r$ outer points, discarding
duplicates. These at most $r$ anchors cover $[n]$. If $r\le2$, this
already contradicts COVER.md, so assume $r\ge3$.

Any other member $C$ containing at least two points of $Q$ is itself
an AP. Its intersections with all the anchors are APs whose union is
$C$. Two successive points of $C\cap Q$ are successive in every one
of those APs, which therefore have the same step. Their common overlap
makes their union an AP.

It remains to count non-APs other than the anchors. Each has at most
one point of $Q$ and at least two outer points. Write $Q=[a+1,n-b]$.
As in LAYERS.md, call the following three subintervals exceptional,
omitting the middle interval if $ab=0$,
$$
 [a+1,2a-1],\qquad [n-2b+2,n-b],\qquad
 [(n-b+2)/2,(n+a)/2].
$$
The rows missing $Q$ or meeting it at an exceptional point number
at most
$$
 J=B(3r-3-\mathbf 1_{\{q\ {\rm even}\}}).
$$
Indeed the compression in COVER.md uses at most $2r-2+g$ positions
when both outer sides occur, with $g\le\max(a,b)\le r-1$ and
$g\equiv n\bmod 2$ to give the two translations the same parity.
For even $q$ this gives $g\le r-2$. In the one-sided case just
$2r-1\le3r-4$ positions suffice. The maximum in this smaller order
is at most $B$ by minimality and the starred bound.

For the other non-APs let $k$ count the different nonexceptional
positions in $Q$ used, setting $k=1$ if there are no such rows.
Their number is at most
$$
 \binom r2+(k-1)r .
$$
Indeed the outer traces at each one of these positions form a linear
hypergraph by the three-term AP argument in LAYERS.md. The different
layers are cross-intersecting, so at most one has more than $r$ edges
by the lemma there. Every layer has at most $\binom r2$ edges.

## Joint count and arithmetic

Put $D(t)=\lfloor t^2/4\rfloor$. Let $I$ count interval members of
length at least three, and $p$ pair members. Every interval lying in
$Q$ must contain all $k$ active positions when there are any.
Use the interval count from COVER-SIX.md,
$$
 I\le L(k)=\max((r+1)q,D(n-k+2)+r(k-1)),
 \qquad I\le(r+1)q \text{ if } k\ge n-2r .
$$
Consequently
$$
 I+r(k-1)\le M=\max(D(n+1),(r+1)q+(q-1)r).
$$
For $k\le n-2r$ maximize the convex expressions before rounding at
$1,n-2r$, then use the second bound up to $q$. If there are no active
positions just use $I\le D(n+1)-3$.

The APs of step at least two and length at least three number at most
$S=\sum_{2\le d<n/2}(D(\lceil n/d\rceil+1)-3)$, as in COVER.md.
Thus
$$
 |\mathcal F|\le S+M+\binom r2+J+r+p.
$$
For $n\ge2400$, use $S\le n^2/6+n\log n$ from COVER.md,
$M\le(n+1)^2/4$ since $2rq\le7n^2/32$, $J\le9r^2/2$ and $p\le n-1$.
This gives at most
$$
 (95/192)n^2+n(\log n+13/8)-3/4 \le 1+\binom n2.
$$
Indeed $n/192\ge\log n+17/8$ at 2400 by $\log2400<8$ and
the inequality persists by differentiation.

For $15\le n<2400$ run **node check-cover-union.cjs** from this
directory. The script checks the displayed integer bounds.
It uses $p\le n-1$ in 353,958 cases. In the remaining 66 it first
checks $p\le r+1$ and then all 4,664 larger pair counts. For these
larger counts the pairs form a star with hub $z$. A member missing
$z$ must contain all $p$ leaves.

* If $z\in Q$, every non-AP other than the anchors contains $z$ by
  size. Such a row has a private defective triple through $z$ by
  STAR.md, and the other two points are outside $Q$. Thus these rows
  together number at most $\binom r2$. An avoider of $z$ exists,
  is not an anchor and must be an AP. If $p>\lceil n/2\rceil$ it is
  an interval on one side of $z$. Intervals through $z$ then number
  at most $(n-p)(p+1)$ and those avoiding it number at most
  $D(n-p+2)$ by the span of the leaves.
* If $z$ is outside, the through count is at most $r(q+1)$, with the
  same $D(n-p+2)$ bound on avoiding intervals. The script takes the
  smaller of this combined bound, $D(n+1)-3$ and $L(k)$, for every
  $1\le k\le q$.

Every comparison passes. This proves the claim subject to review of
the written arguments. It leaves the case where the members through
the long interval fail to cover the ground set.

The deterministic integer verification used Node.js 24.24.0 on one thread.
