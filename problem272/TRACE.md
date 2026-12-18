# A linear threshold for one long progression

Let $\mathcal F$ be a nonstarred family of distinct subsets of $[n]$
in which any two different members intersect in a nonempty arithmetic
progression (AP). Singletons and pairs count as APs. Suppose $Q$ is an
interval of $q$ points and every member has an AP or empty trace on $Q$.
Write $X=[n]\setminus Q$, $r=n-q$.

**Theorem.** If $r\ge1$ and $q\ge256r$, then
$|\mathcal F|\le 1+\binom n2$.

In particular this holds when any member contains a progression of
$q$ terms in this range. Its step must be one, and restricting the
intersection with the covering member to this progression gives the
trace condition. The same applies to a progression of this length
occurring as a pairwise intersection. The full family may have arbitrary
member sizes. No minimality hypothesis is needed.

This strengthens the sufficient condition in [the long interval
argument](LONG.md). Its private-triple and interval counts are combined
with the [fixed-pair bound](pair-degree.md) on non-AP members.
The proof below assumes the written results in that fixed-pair note
and in [the interval theorem](INTERVAL.md).

Assume at least two members, so none have size below two. For a row
$A$ put $P=A\cap Q$, $Y=A\cap X$, $h=|P|$, $k=|Y|$.

## Two counting rules

First, at most $n-2$ non-AP rows contain two specified points, by the
fixed-pair bound. We may sum this bound over pairs and divide by a
lower bound on the number of such pairs per counted row.

Second, consider non-AP rows with $h\ge h_0\ge2$ whose traces
meet a specified $h_0$-point set in $Q$. We claim there are at most
$$
\frac94 qr
\tag{1}
$$
such rows. In this bound $r$ may be replaced by the number of outer
points available to the rows in question.

Every consecutive pair in $P$ is consecutive also in $A$, since $Q$
is an interval. There is an outer point $z\in Y$ for which the pair and
$z$ have a missing point of their AP hull in $A$. Here the hull is the
progression between the extremes with step the gcd of the gaps. Indeed a
filled hull would have step equal to the gap $d$ of the consecutive pair,
since a proper divisor inserts a point inside it. Filled hulls for every
third point would make $A$ an AP, and all third points in $P$ already
have filled hulls. The resulting triple is private because every AP
containing it contains its hull.

Fix one specified point $x$. At any fixed step $d$, all rows with
$x\in P$ have $x-d$ or $x+d$ in $P$. For each of these neighbors at
most $r$ rows can use it with $x$, by privacy. When $h_0=2$ there
are only $q-1$ neighbors in total, so summing at the two specified
points gives at most $2qr$ rows. When $h_0\ge3$ we have
$d\le(q-1)/(h_0-1)$. For $d>(q-1)/(2(h_0-1))$ there is at most
one direction in which an AP of length $h_0$ can start at $x$ and
stay in $Q$. Thus one of the two neighbors is common to every trace
at this step through $x$, since traces with $x$ internal have both
neighbors. This gives at most $r$ rows at that step, instead of $2r$.
Summing gives at most
$3h_0r(q-1)/(2(h_0-1))\le9qr/4$, proving (1).

## Rows with at least two outer points

We claim the non-AP rows with $k\ge2$ number at most
$$
1+rn\min\left(\frac{17}2,\frac{r-1}2\right).
\tag{2}
$$
The second bound follows immediately by summing the fixed-pair count
over pairs in $X$. For the first bound let $M$ be the number of such
rows. Compare every unordered pair of them.

* If the inner traces meet, charge the comparison to the row with
  smaller $h$, breaking ties arbitrarily. For each fixed charged row
  with $h\ge2$, (1) with its own inner trace as the specified set
  bounds these comparisons by $9qr/4$. For $h=1$ the opposite row
  contains the unique inner point and an outer point, giving at most
  $r(n-2)$ possibilities by the fixed-pair count. For $h=0$ there
  are no such comparisons.
* Otherwise the outer traces meet. Charge to the row with smaller $k$,
  breaking ties arbitrarily. For a fixed charged row with outer trace
  $Y$, count ordered pairs $y,z$ with $y\in Y$ and
  $z\in X\setminus\{y\}$. Each opposite row contains at least
  $k-1$ such pairs, giving at most $k(r-1)(n-2)/(k-1)\le2rn$
  comparisons.

Thus $\binom M2\le M(9qr/4+2rn)$, proving (2).

## One outer point and internal AP members

Among non-AP rows with $k=1$ choose one of minimum $h$, if possible,
and let $c$ be its outer point. Keep the class $\mathcal R$ with this
sole outer point. Every other such row meets the chosen trace in $Q$,
so (1) counts at most $9q(r-1)/4$ of them, using the outer points
other than $c$. Here $h\ge2$ since a pair is an
AP. If there are no such rows set $\mathcal R=\varnothing$.

We bound $\mathcal R$ together with the AP members of length at least
three lying entirely in $Q$. Either the interval theorem applies to the
whole family or this combined count is at most

$$
\binom q2-\frac{q^2}{16}+q(2+\log q),
\tag{3}
$$

where unmarked logs are natural.

First let $\mathcal R\ne\varnothing$. Every member avoiding $c$ has
nonempty inner trace, since it must meet the rows in $\mathcal R$.
If any such trace is a noninterval, take a shortest noninterval trace
$J$ among them. Otherwise take a shortest avoiding trace $J$. Write
$j=|J|$ and $u=(j-1)/q$. In the interval-only case, if $2j\ge q+2$
then any two avoiding traces share at least two consecutive points.
They have a common point by the interval property, and the full avoiders
meet pairwise in intervals since their intersections contain consecutive
integers. The interval theorem finishes the proof. In all remaining
cases $u\le1/2$, using $j\le\lceil q/2\rceil$ for a noninterval AP.

Let $\mathcal I$ consist of the interval members of length at least
three lying in $Q$. They have a common point $p$ when present.
Reserve the pairs in $Q$ strictly surrounding some member of
$\mathcal I$. Grouping intervals by endpoint sum gives at most $q$
groups since each contains $p$. In each group every interval except
the smallest has a reserved endpoint pair. Each row in $\mathcal R$
uses a private triple with $c$ and a consecutive pair touching $J$ as
in (1). Its pair cannot be reserved, since the row must hit every
interval member. At most $(q-j)^2/4$ reserved pairs miss $J$ since
they straddle $p$. Hence

$$
|\mathcal R|+|\mathcal I|
\le \binom q2+q-\binom{q-j}2+\frac{(q-j)^2}{4}
\le \binom q2+2q-\frac{(1-u)^2q^2}{4}.
$$

In the interval-only case this proves (3). Otherwise all the remaining
internal AP members have length at least $j$ and step $d\ge2$.
At each step they share a residue class by intersection and then a
point as intervals on that lattice. There are at most
$(q/d+2)^2/4$ possibilities by counting endpoints. Also $d u\le1$,
and counting all intervals of length at least $j$ on at most $q/d+1$
points gives at most $(q/d-uq+1)(q/d-uq+2)/2$ choices.

Put
$$
U(u)=\sum_{d\ge2}\min\left(\frac1{4d^2},
\frac{\max(0,1/d-u)^2}{2}\right).
$$
For $u\ge1/24$ the preceding counts give at most $q^2 U(u)+q\log q$
internal noninterval AP members. Indeed the error is bounded by
$\sum_{d=2}^{24}(3q/(2d)+1)\le q\log q$ for $q\ge256$.
For $u<1/24$ just use the first count and sum over
$2\le d\le (q-1)/2$, giving at most $q^2/6+q\log q$ by telescoping
$d^{-2}\le1/(d-1/2)-1/(d+1/2)$ and the harmonic integral bound.

For each range $a\le u\le b$ in the table, the stated upper
coefficient is $1/6$ in the first row and an upper bound on
$U(a)$ in all later rows. Each entry follows by addition from $d=2$
through $1/a$ when $a>0$. It is at most $(1-b)^2/4-1/16$.

| $a$ | $b$ | Upper coefficient |
| ---: | ---: | ---: |
| 0 | 1/24 | 1/6 |
| 1/24 | 1/12 | 140/1000 |
| 1/12 | 1/8 | 118/1000 |
| 1/8 | 1/6 | 96/1000 |
| 1/6 | 1/4 | 74/1000 |
| 1/4 | 1/3 | 35/1000 |

For $1/3\le u\le1/2$ only $d=2$ can contribute a positive term, so
$(1-u)^2/4-U(u)\ge 1/8-u^2/4\ge1/16$. This proves (3).
If $\mathcal R=\varnothing$, use $(q+1)^2/4$ for the intervals and
the first-row estimate for all other internal APs, which also implies
(3).

## Final comparison

At step $d$ all AP members of length at least three occupy one
residue. Those meeting $X$ have either endpoint outside $Q$, giving
at most $(r/d+2)(n/d+1)$ choices on this residue. Pair members form
a star or are contained in a triangle, so there are at most $n-1$.
Adding both counts gives at most
$$
n+\sum_{d=1}^{\lfloor(n-1)/2\rfloor}(r/d+2)(n/d+1)
\le 2rn+2n\log n+3n.
$$
Indeed use $\sum d^{-2}\le5/3$, the harmonic sum bound
$1+\log(n/2)$ and $1+\log n\le n/3$.


For $r=1$ the unique outer point is a ground endpoint. At most
$\lfloor(n-1)/d\rfloor$ AP members of step $d$ can include it.
Thus in this case we can use $n(2+\log n)$ for these APs and the
pair members together.

Combine the counts with (2) and (3), retaining the additive one of
(2) and using $\binom q2\le\binom n2$. Put $\lambda=q/r\ge256$.
For $r\ge2$ it suffices to check
$$
\frac{\lambda^2}{16(\lambda+1)}
\ge \min\left(\frac{17}2,\frac{r-1}2\right)+
\frac{17}4+\frac{11/4+3\log((\lambda+1)r)}{r}.
$$
On $2\le r\le18$ the right side is convex in $r$ and for $r\ge18$
it decreases. Thus only $r=2,18$ need checking. For $r=1$ it
suffices instead to bound $4+2\log(\lambda+1)$ by the same left
side. At $\lambda=256$ the left side exceeds $15.9$, while the
three right sides are below $15.6$ by
$\log514<6.3$, $\log4626<8.5$ and $\log257<5.6$.
The derivative on the left exceeds $1/17$, whereas the derivatives
on the right are at most $2/(\lambda+1)$. This proves the theorem.

The result is a written argument for review. It does not settle
the bound without the trace and length hypotheses.
