# When a rooted count must use pairs outside a prescribed set

Let $\mathcal R$ be a family of distinct sets on the integer interval
$[-a,b]$ containing the point $0$, with intersections of distinct sets
always arithmetic progressions (APs). More precisely, every member
contains $0$. Let $B$ be any set of nonzero points meeting every
member. For example $B$ could be one member avoiding $0$ in a larger
family. Put $m=a+b$ and $t=|B|$.

A non-AP member can be assigned a pair of its nonzero points meeting
$B$, all assignments distinct, by the [fixed-pair matching](pair-degree.md).
Alternatively it can be assigned a pair private among **all** rooted
members by the [starred count](STAR.md). These two guarantees cannot
always be imposed together. We give examples and bound the cost of
retaining privacy.

## A five-point obstruction

On $[-2,2]$ let $B=\{-1,2\}$. Take all five triples containing $0$
and meeting $B$, and add $R=\{-2,0,1,2\}$. The only triples in this
list contained in $R$ are $\{-2,0,2\}$ and $\{0,1,2\}$, both APs.
All other distinct intersections have size one or two. One can include
$B$ itself as a further unrooted member, obtaining empty total
intersection and the required nonempty AP intersections.

There are only five nonzero pairs meeting $B$, already forced by the
five triples. The sixth rooted row needs a pair outside this collection
even if pairs need not be assigned within their rows. Inside $R$, the
only private pair is $\{-2,1\}$. No rooted AP has size at least four.

The excess can grow linearly. On $[-2s,2s]$, $s\ge3$, put
$B=\{2d:1\le d\le s,\ d\text{ odd}\}$. Take all rooted triples
meeting $B$ and add
$$
R_d=\{-2d,0,d,2d\}\qquad(1\le d\le s,\ d\text{ odd}).
$$
Different $R_d$ meet only at zero, and each meets $B$ only at $2d$.
The same triple check works at each scale. Again one may adjoin $B$,
and the excess over the number of pairs meeting $B$ is $\lceil s/2\rceil$.

Even one extra allowance per point outside $B$ can be insufficient.
Set $h_i=(-2)^i$ for $0\le i<u$, where $u\ge4$. On the interval
$[-2^{u-1},2^{u-1}]$ let $U=\{h_i:0\le i<u\}$ and let $B$ comprise
all other nonzero points. Keep all rooted triples meeting $B$. Add
$$
R_{i,j}=\{0,h_i,-h_{i+1},h_j\},\qquad
0\le i<j<u,\quad j-i\in\{1,2\}.
$$
Each added row meets $B$ only in $-h_{i+1}=2h_i$. Together with
zero this point forms an AP with either other nonzero point of the
row. Rows with equal $i$ meet in $\{0,h_i,2h_i\}$. Rows with
different $i$ have at most one common nonzero point. These $2u-3$
added rows outnumber the $u$ unused central pairs $\{0,h_i\}$.
None of these examples is a counterexample to the conjecture.

## Joint accounting with a linear error

For nonzero distinct $x,y$ in a rooted member $R$, the hull of
$0,x,y$ is the AP between their extremes in steps of
$\gcd(|x|,|y|)$. Call $\{x,y\}$ defective in $R$ if the hull is
not contained in $R$. Every AP through these three points contains
the hull, so a defective pair is private among all rooted members.
Every non-AP row has one. Indeed choose a nonzero offset of smallest
magnitude $h$. Pair it with a nonmultiple of $h$ if possible, forcing a
smaller nonzero magnitude inside the hull. Otherwise all offsets are
multiples of $h$, and pairing the chosen point with an extreme beyond
a gap forces the missing multiple inside the hull.

Call a non-AP row exceptional if none of its defective pairs meets
$B$, and let $E$ count these rows. We prove that, writing $p_j$ for
the $j$th prime and $Q_j=p_1\cdots p_j$,

$$
\begin{aligned}
E &\le F(a)+F(b),\\
F(M)&=\sum_{j\ge1}
\left(
\left\lfloor\frac{M}{p_jp_{j+1}}\right\rfloor+
\left\lfloor\frac{M}{Q_j}\right\rfloor+
\left\lfloor\frac{M}{Q_j+p_j}\right\rfloor
\right)
\le \frac{10}{7}M .
\end{aligned}
$$

Thus every non-AP row may be charged to a defective pair while
at most $F(a)+F(b)$ charges miss $B$. The bound holds without
size assumptions on rows or intersections. In particular, if $K_0$
is the number of pairs missing $B$ consumed by the ordinary rooted
AP count, these exceptional charges are **additional, disjoint**
uses of the pairs missing $B$. More precisely, let $P_d$ count the
bad pairs covered by rooted APs of step $d$ and size at least four
whose two offsets have gcd $d$. A pair is bad if adjoining zero does
not give a three-term AP. Write $D_d$ for the number of those APs,
$K_0$ for the number of pairs counted by the $P_d$ missing $B$,
and $Z$ for the total number of rooted members of size at least three.
Then
$$
 Z\le \binom m2-\binom{m-t}2+K_0+E+
     \sum_d(D_d-P_d).
$$
Indeed the $P_d$ pairs, the pairs of AP triples and the chosen
defective pairs of all non-AP rows are disjoint. Only $K_0+E$
of them miss $B$. As in [the starred proof](STAR.md), each step
has $D_d-P_d\le1$, with a positive contribution possible only if
$2d\le\min(a,b)$. This isolates the remaining cost of the APs.
In particular the bound on $E$ alone does not control $K_0$.

## Proof of the error bound

For each exceptional row $R$ choose the positive side if there is
a positive point of $R\cap B$, reflecting otherwise. Let $M$ be the
available length on the selected side and $y$ the least positive
point of $R\cap B$ in these coordinates. For every other nonzero
$z\in R$, the hull through $0,y,z$ lies in $R$ by exceptionality.
Consequently whenever the grid
$$
 C_d=\{0,h,2h,\ldots,dh=y\},\qquad h=y/d,
$$
lies in $R$ for an integer $d\ge1$, the spacing $h$ **determines**
$y$ and $d$. Indeed $y$ must be the first positive multiple of
$h$ in $B$. This is specific to the choice of the first hit.

Use the two types of label in [the fixed-pair proof](pair-degree.md).
For completeness let $J=\{d:C_d\subseteq R\}$, a divisor-closed
set of divisors of $y$. For every nonzero $z\in R$ the reduced
denominator of $z/y$ lies in $J$ by the hull property. Put
$j_*=\operatorname{lcm}(J)$.

**Missing central grid.** If $j_*\notin J$, let $f$ be its least
positive divisor missing from $J$. Every proper divisor of $f$
belongs to $J$. The number $f$ has at least two distinct prime
factors since every prime power dividing $j_*$ divides a member of
$J$. Set $p$ equal to its least prime factor, $d=f/p$ and $h=y/d$.
As $f\mid y$, we have $p\mid h$. If $p=p_i$ then $d\ge p_{i+1}$,
so $h\le M/p_{i+1}$.

At most one row of this orientation can have a given $(h,p)$.
Indeed $h$ determines $y,d$ and then $f=dp$. Two rows would have
an AP intersection containing $C_{f/p}$ and $C_{f/q}$ for another
prime factor $q\ne p$ of $f$. Its step divides the gcd of their
spacings, which is $y/f$. Thus it contains $C_f$, a contradiction.
Counting the permitted multiples of $p$ yields the first sum in $F$.

**Missing extension.** Otherwise $C_{j_*}\subseteq R$ and every
point lies on its grid. Some extreme $z$ outside $[0,y]$ lies past
a gap, since $R$ is not an AP. The grid through $0,y,z$ of denominator
$k_0=y/\gcd(y,|z|)$ is full up to $z$. Along a chain from $k_0$ to
$j_*$ multiplying by one prime at a time, take the first failure
of fullness up to $z$. Let the new denominator be $d=kp$, where
$p$ is prime. Put $h=y/d$. We have $C_d\subseteq R$, and the grid
of spacing $ph=y/k$ is full up to $z$. Use the label $(h,p,\sigma)$
where $\sigma$ specifies $z<0$ or $z>y$.

Again the label determines at most one row of this orientation.
Two rows with the same label have the same $y,d$ and $k$. Their
intersection contains $C_d$ and the nearer of their two extremes,
since both extremes are on the same step-$ph$ grid filled from the
central interval. Its being an AP forces the step-$h$ grid to be full
up to the nearer extreme, contradicting the chosen failure there.

For fixed $h$ all labels thus use prime divisors of the same $d$.
If there are at least $j$ left extension labels, then $d\ge Q_j$,
hence $h\le M/Q_j$. If there are at least $j$ right extension
labels, their largest prime is at least $p_j$. The corresponding
extreme satisfies $M\ge z\ge y+ph$, giving $h\le M/(Q_j+p_j)$.
Summing the numbers of $h$ admitting at least $j$ labels over
$j$ gives the other two sums in $F$. Both orientations together
give the asserted bound.

Finally, the first series after removing floors and dividing by $M>0$
is at most
$$
1/6+1/15+1/35+1/77+1/143+1/26<0.321.
$$
The last term telescopes $1/(v(v+2))$ over all odd $v\ge13$.
For the second and third series the tail from $j=5$ is at most
$13/(12Q_5)$ by geometric comparison, with $Q_5=2310$. Adding
the first four terms gives upper bounds $0.706$ and $0.395$.
Their sum with $0.321$ is below $10/7$. The case $M=0$ is immediate.
