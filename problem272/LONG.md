# A long interval in a single member

**Theorem.** Let distinct subsets of $[n]$ form a family $\mathcal F$ with
empty total intersection, with the intersection of each two distinct members
a nonempty arithmetic progression (AP). Suppose for some interval $Q$ of
$q$ points, each trace on $Q$ is empty or an AP. Write $r=n-q$. If
$$
 r\ge1,\qquad q\ge8192\,r^{3/2}\sqrt{1+\log r}, \tag{1}
$$
then $|\mathcal F|\le1+\binom n2$. Logs are natural.

In particular (1) suffices if **any single member contains an AP of
length $q$**. Such an AP must be an interval since $q>\lceil n/2\rceil$.
Intersecting the member with any other and restricting that intersection
to the interval gives the trace condition. The covering member itself
has trace $Q$. No pair of members has to cover the ground set.

This is a conditional reduction for the nonstarred question. It uses
the consecutive-transversal theorem in [the interval argument](INTERVAL.md)
in the case of long avoiders. There is no least-counterexample assumption
or finite search. In particular $Q$ need not be a member.

## Private triples

Write $X=[n]\setminus Q$. A row $C$ has inner trace $P=C\cap Q$ of length
$h$ and outer trace $Y=C\cap X$. The hull of a triple is the AP between
its extremes with step the gcd of its two gaps. Every AP containing
the triple contains that hull. If the hull is not contained in $C$,
the triple is therefore private to $C$.

In any non-AP, every consecutive pair $u,v$ extends to a private triple
of this kind. Otherwise for each third term the hull has step $v-u$,
since a smaller step would force a term strictly between the consecutive
points. All terms would lie on the same lattice, filled out to both
extremes. In particular, if $h\ge2$ then every consecutive pair in $P$
has such a witness in $Y$, since $Q$ is an interval and $P$ is an AP.
This is the private-triple principle used by Yang. Consequently:

* Non-APs confined to $m$ specified points number at most $\binom m3$.
* Among non-APs with $h\ge2$, those whose traces touch a specified
  $s$-point subset of $Q$ number at most $rsq$. Choose a consecutive
  pair touching that subset, with a witness in $X$.
* The number with $h>K$ is at most $rq^2/K^2$ for every positive
  integer $K$. Their steps are at most $q/K$, so at most $rq^2/K$
  triples can arise from consecutive pairs and witnesses. Each such row
  uses at least $K$ distinct triples.

Set $K=\lceil12\sqrt r\rceil\le13\sqrt r$. We have $q>6(K+1)r$.

## Two or more outer points

Count only non-APs with $|Y|\ge2$. The rows with $h>K$ cost at most
$q^2/144$. For $1\le h\le K$, a point of $P$ is deep if it lies outside
the first and last $hr$ points of $Q$.

**Zero or one inner point.** For $h=1$ the exceptional positions are
the first and last $r$ points of $Q$ and the possible midpoints of
two opposite outer points. There are at most $3r$ such positions,
since the possible sums of opposite points range over at most $r$
consecutive integers. Including the empty traces, rows confined to
these and the outer points cost at most $\binom{4r}3$.

At any other fixed inner point $x$, two such rows cannot share two
outer points. Their AP intersection would contain three consecutive
terms including $x$, both other terms outside. This forces an exceptional
position. Hence the outer traces at $x$ use disjoint pairs. Take a
row of smallest outer size $k$ among these remaining rows, if any.
At its inner point there are at most $\binom r2$ rows. At any other
inner point every outer trace must meet its outer trace. A specified
outer point is in at most $(r-1)/(k-1)$ of these sets at that position,
by disjointness of pairs. This costs at most $2qr$ more.

**No deep point, $2\le h\le K$.** At $h=2$ the two inner points lie in
the first or last $2r$ positions, so a private triple gives at most
$8r^3$ rows. For $h\ge3$ an AP confined to the two end layers must lie
in just one, since the separating gap exceeds either layer length.
Thus its step is at most $hr/(h-1)\le2r$. In the range
$2^i<h\le2^{i+1}$, $i\ge1$, the first point of a consecutive pair
has at most $2\cdot 2^{i+1}r$ choices. There are at most $2r$ steps
and $r$ outer witnesses. Each row uses at least $2^i$ private triples,
so at most $8r^3$ rows occur per range. There are at most
$\log_2 K\le4+\log r$ ranges. Total cost is at most
$(40+8\log r)r^3$.

**A deep point, $2\le h\le K$.** Choose a row of minimum outer size
$k\ge2$ in this class, writing its traces as $P_0,Y_0$. An empty class
requires no count. Rows with $P$ meeting $P_0$ cost at most $rKq$.
All others have some $y\in Y\cap Y_0$. Fix one such $y$ for each.

For all but at most one $z\in Y\setminus\{y\}$, there is some $x\in P$
such that the hull of $y,z,x$ is missing a term from the row.
To prove this, if $y,z$ are on the same side of $Q$, take a deep $x$.
A hull with step at most $r$ reaching this point from outside would
have more than $h$ terms in $Q$. If they are opposite, reflect so
$y<\min P\le\max P<z$. A hull contained in the row for any such $x$
has step greater than $r$. Indeed from its last left outer term to its
first right outer term there are at most $h+1$ steps covering at least
$q+1$ units. Thus its only outer terms are $y,z$. If all the hulls
are contained, those for $\min P$ and $\max P$ have steps
$a=\min P-y$ and $b=z-\max P$, respectively. The former contains
$z-a\le\max P$ and the latter contains $y+b\ge\min P$. Hence $a=b$,
which determines $z$ uniquely from $P,y$.

There are at most $krq$ possible private triples of this kind. For
$k\ge3$ each row uses at least $k-2$, giving at most $3rq$ rows.
For $k=2$ this covers all but rows with $Y=\{y,z\}$ and all the hulls
contained. For these, once $y,z$ are chosen there are at most $K^2$
possibilities. Indeed $z-y=\ell a$ for $2\le\ell\le h+1$ by the first
hull, after reflection. Choosing $h,\ell$ determines both endpoints of
$P$ and hence $P$. Here $y$ has only two choices and $z$ at most $r$,
so this last cost is at most $2rK^2\le338r^2$.

Adding these estimates, the number of non-AP rows with at least two
outer points is bounded by
$$
 q^2/144 +rKq+5rq+400(1+\log r)r^3. \tag{2}
$$

## One outer point

Among non-APs with $|Y|=1$, take one of shortest trace length $u\ge2$,
and let $c$ be its outer point. Keep the class $\mathcal R$ with sole
outer point $c$ for the next section. Every other class must meet this
shortest trace inside $Q$. If $u\le\lceil q^{1/3}\rceil$, the private
triple bound for touching a specified set applies. Otherwise the bound
for $h>\lceil q^{1/3}\rceil$ applies. In either case these other classes
cost at most
$$
 r q^{4/3}+rq . \tag{3}
$$
If there is no such row, set $\mathcal R=\varnothing$.

## The main count

We combine $\mathcal R$ with the AP members of length at least three
contained in $Q$. Except in a case settled directly by the
consecutive-transversal theorem, their combined number is at most
$$
 \binom q2-q^2/48+q(3+\log q). \tag{4}
$$
Here are details. Let $\mathcal I$ be the interval members in this
count. They share a point $p$ when present. Reserve the pairs $u<v$
in $Q$ strictly surrounding some member of $\mathcal I$, calling the
reserved set $B$. Grouping intervals by the sum of their endpoints
gives at most $q$ groups since each contains $p$. In each group every
member except the smallest has its endpoint pair in $B$. Thus
$|\mathcal I|\le q+|B|$, using Bie's endpoint-sum argument.

Assume first $\mathcal R\ne\varnothing$. The rows avoiding $c$ exist
because the family is nonstarred. Their traces are nonempty, since they
must meet each member of $\mathcal R$ in $Q$. If any such trace is a
noninterval, take a shortest noninterval trace $J$, of size $k$.
Otherwise take a shortest trace $J$ of any kind. In the latter case,
if $k>2q/3$, all avoiding traces are intervals with a common point,
and any two share at least two consecutive terms. Therefore the
intersections of the corresponding full rows are intervals, since
they are APs containing consecutive integers. The consecutive-transversal
theorem applies to $c$ and proves the desired bound for the whole family.

In the remaining cases, each row in $\mathcal R$ has a private triple
consisting of $c$ and a consecutive pair touching $J$. The pair cannot
strictly surround any interval member of $\mathcal I$, since the row
has to meet it. Of the pairs disjoint from $J$ at most
$(q-k)^2/4$ belong to $B$, as they must straddle $p$. This also
holds when $B$ is empty. Consequently
$$
 |\mathcal R|+|\mathcal I|
 \le\binom q2+q-(q-k)^2/4+(q-k)/2.
$$
When all avoiding traces are intervals there are no other AP members
in the main count and $(q-k)^2/4\ge q^2/36$, proving (4).

Otherwise count the remaining AP members by step $d\ge2$. Each has
length at least $k$ and $d(k-1)\le q-1$. At fixed step these members
share a residue by pairwise intersection, then a point as intervals
in that lattice. Thus there are at most $(q/d+2)^2/4$ choices, by
counting endpoints through a point. Also, counting all intervals of
length at least $k$ on that lattice gives at most $(q/d-k+3)^2/2$
choices for an admissible step.

The table gives an upper coefficient $U$ on their total, with error
at most $q(1+\log q)$, and a lower coefficient $V$ for
$(q-k)^2/4$, both relative to $q^2$.

| Range | $U$ | $V$ |
|---|---:|---:|
| $k\le q/8$ | $1/6$ | $49/256$ |
| $q/8<k\le q/4$ | $1/10$ | $9/64$ |
| $q/4<k\le 3q/8$ | $1/24$ | $25/256$ |
| $3q/8<k\le\lceil q/2\rceil$ | $1/128$ | $1/17$ |

For the first line sum the first step estimate, using
$\sum_{d\ge2}1/d^2\le\sum_{d\ge2}1/(d^2-1/4)=2/3$.
For each later line put $a=1/8,1/4,3/8$ respectively. The step cutoffs
are $8,4,2$ since $q\ge8192$. Sum the smaller of $1/(4d^2)$ and
$(1/d-a)^2/2$ from $d=2$ to the cutoff to get at most the displayed
$U$. The discarded terms total at most
$\sum_{d=2}^8(3q/d+5)\le q(1+\log q)$.
Every gap $V-U$ exceeds $1/48$, proving (4).

If $\mathcal R=\varnothing$, count the intervals by $(q+1)^2/4$
and the remainder by the first line independently of $k$. This gives
(4) as well.

## Completing the estimate

Pair members form a star or triangle and hence number at most $n-1$.
There are no singletons. AP members of size at least three meeting
$X$ again use just one residue per step $d$. Their first or last
endpoint is in the left or right outer segment, respectively.
They number at most
$$
 \sum_{d=1}^n(r/d+2)(n/d+1)
 \le 2nr+(2n+r)(1+\log n)+2n.
$$
Since $n\le(1+1/8192)q$, this and the pair count together cost at
most $q(3r+3\log q+10)$.

Combining (2), (3), (4) and this last estimate, the excess over
$\binom q2$ is at most
$$
 -q^2/48+q^2/144+r q^{4/3}
 +q(13r^{3/2}+9r+4\log q+13)+400(1+\log r)r^3.
$$
After dividing by $q^2$, the positive terms sum to at most
$$
 1/144+8192^{-2/3}+(13+9+40+13)/8192+400/8192^2
 <1/48,
$$
using (1), $\log8192<10$ and monotonicity of $(\log q)/q$.
This proves the theorem.

The estimate leaves the nonstarred conjecture unresolved without the
long-trace hypothesis. This is a written argument pending review.
