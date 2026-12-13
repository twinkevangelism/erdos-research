# Pair charges inside a union of intervals

Let $\mathcal F$ consist of distinct subsets of $[n]$ whose distinct
members intersect in nonempty arithmetic progressions (APs).
Fix $x<y$ and a nonempty collection of integer intervals in
$\mathcal F$ that all contain $x,y$. Write $I$ for their union and
$g=y-x$. The union is itself an interval but need not be a member.
Let $\mathcal A\subseteq\mathcal F$ be any bucket of rows containing
$x,y$ and contained in $U\subseteq[n]$. Put $w=|U\setminus I|$.
The defect $e(S)$ is $|S|$ minus the size of its largest contained AP.

Every row $S$ in the bucket meets $I$ in an AP. Indeed, it meets
each chosen interval in an AP, also when the row itself equals that
interval. The step of each of these APs is determined by the common
restriction $S\cap[x,y]$, which contains at least two points. They
have the same phase since they contain $x$. Their union is therefore
a single AP.

## Exterior charges

For $z\in U\setminus I$, write $h_z=\gcd(g,|z-x|)$. Let $d(h)$ be
the width of the divisibility poset on the positive divisors of $h$,
that is, the largest number of pairwise incomparable divisors.
Let $\tau(h)$ count its divisors and $\Omega(h)$ count its prime
factors with multiplicity. For positive integral $K$ we have

$$
 \sum_{S\in\mathcal A} e(S) \le \sum_{z\in U\setminus I} d(h_z),
 \qquad
 \sum_{S\in\mathcal A}\min(K,e(S))
 \le w+2K\sum_{h\mid g}\bigl(\tau(h)-1-\Omega(h)\bigr).
$$

For a prime-power gap or $g=1$, the uncapped bound is just $w$.
In general the capped surcharge is at most $2K\tau(g)^2$.
The estimates also apply if $U$ omits earlier partners in an ordered
partition.

**Proof.** Normalize $x,y$ to $0,1$. For any row $S$ write $1/j_S$
for the normalized step of $S\cap I$, so $j_S\mid g$. Extend this AP
in both directions within $S$ at its own step without skipping any
grid point. All other points of $S$ are exterior to $I$. Select
$e(S)$ of them for the first bound, or $\min(K,e(S))$ for the second
bound, charging one unit to each.

If two rows select the same $z$, their indices $j_S$ are incomparable.
Otherwise the intersection on $[0,1]$ is exactly the coarser of the
two grids. Since both endpoints belong to it, this fixes the step of
the whole intersection to that coarser step. The intersection also
contains $z$, so it includes the complete coarser grid up to $z$.
Thus $z$ would have been included in the extension of the coarser
row, a contradiction.

More generally, whenever $z$ is selected by at least two rows, every
one of them contains the complete grid of step $1/q$ from $[0,1]$
to $z$, where $q=g/h_z$ is its reduced denominator in normalized
coordinates. This follows by intersecting with any other selecting
row, since an AP through $0,1,z$ has step $1/b$ with $q\mid b$.
Consequently $q\mid j_S$ for all such rows and $j_S/q$ forms an
antichain of divisors of $h_z$. This proves the uncapped bound.

For the capped estimate fix $h=h_z$, a side of the interval, and
a divisor $d\mid h$. At most one row with $j_S=qd$ can charge
repeatedly selected sites of this type. Indeed, if two different
rows select such sites, the farther site's complete $1/q$ grid
includes the nearer site. Their intersection on $[0,1]$ fixes the
step to $1/(qd)$, so the nearer site cannot be selected. The row
with this index therefore contributes at most $K$ such charges.

Take a divisor chain of $h$ of length $1+\Omega(h)$ by multiplying
in its prime factors one at a time. At each repeatedly selected site
at most one charge lies on this chain. Pay for that charge, or for
a singly selected site, from $w$. The other charges cost at most
$K$ per off-chain divisor and side. Summing proves the claim. In
fact if $N_{h,\sigma}$ counts available exterior sites on side
$\sigma$ of gcd $h$, the surcharge on that class is at most

$$
 \min\bigl\{N_{h,\sigma}(d(h)-1),
        K(\tau(h)-1-\Omega(h))\bigr\}.
$$

## Obtaining the virtual interval from missing cells

Consider a nonempty collection of unit-step intervals from the
family, sharing a point $p$. Their left and right extents are at
most $A,B$ respectively, with both maxima attained. Set
$W=A+B+1$ and let $M$ be the number of missing cells in the full
$(A+1)\times(B+1)$ endpoint rectangle. Include cells for intervals
shorter than the minimum member size among the missing cells.
Now use as $I$ the union of all intervals of this collection
containing the two prescribed anchors.

If $x\le p\le y$, put $a=A-(p-x)+1$, $b=B-(y-p)+1$. Require
$a,b>0$ and $ab>M$. There is at least one covering interval.
If the union omits $\ell,r$ positions on the two ends of the full
span, then

$$
 (a-\ell)(b-r)\ge ab-M,\quad
 b\ell+ar-\ell r\le M,\quad
 w\le n-W+\ell+r.
$$

Indeed the $ab$ candidate cells lose at most $M$, and the retained
ones are in the indicated smaller rectangle. Hence
$\ell+r\le\lfloor a+b-2\sqrt{ab-M}\rfloor$ by the arithmetic-geometric
mean inequality. On the left side alone, $x<y\le p$, use
$a=A-(p-x)+1>0$. The leftmost interval covers both points, so
$\ell=0$ and $r\le\lfloor M/a\rfloor$. On the right side exchange
left and right.

For example, take $n=805$, $A=B=400$, $W=801$, $M\le20,120$.
At minimum size 16 this includes the 120 short cells in the full
rectangle in addition to at most 20,000 other holes. Every member
of $\mathcal F$ must hit the central radius-141 interval, since the
$142^2$ endpoint cells with both extents at most 141 cannot all be
missing. Two distinct anchors in this central region have $w\le88$.
For opposite sides, $a,b\ge260$ and each of $\ell,r$ is at most
$\lfloor20120/260\rfloor=77$. With $t=\ell+r$ we have
$260t-t^2/4\le20120$, forcing $t\le84$ on $[0,154]$.
For anchors on one side the one-sided estimate is stronger.
Thus, for example, central anchors at gap 6 have capped cost at most
$88+2K$.

A uniform estimate for **every** central pair in this example is
181 even without a cap. A chain of length $1+\Omega(h)$ has at
most one element of any antichain. Thus $d(h)-1$ is at most
$\tau(h)-1-\Omega(h)$, exactly the number of divisors of $h$
having at least two distinct prime factors. For each such divisor
$b$ of the gap $g$, at most $\lfloor88/b\rfloor+2$ exterior sites
are congruent to $x$ modulo $b$, since the exterior is contained
in two intervals of total length at most 88.

Here $g\le282$ has at most 13 divisors of this type. Indeed, after
sorting exponents from largest to smallest, the maximal possible
lists with two or more prime factors are $(6,1),(4,2),(3,3)$,
$(4,1,1),(2,2,1)$ and $(1,1,1,1)$. This follows by placing the
largest exponents on the smallest primes and testing the product
against 282. The count $\prod_i(1+e_i)-1-\sum_i e_i$ increases
with the exponents and is at most 13 on these lists. Bounding by
the first 13 positive integers with at least two prime factors gives

$$
 88 + \sum_{b\in\{6,10,12,14,15,18,20,21,22,24,26,28,30\}}
       (\lfloor88/b\rfloor+2)=181.
$$

The same method gives **200** without assuming balanced extents
when the actual interval count is at least $401^2-20120$ and
$A+B=800$. Write $u=|A-400|$. Now
$M\le20120-u^2$, so $u\le141$. Both extents are at least 259.
The same central hit exists. Each side of the covering rectangle
for a central pair has at least $260-u$ choices. Since
$20120-u^2<93(260-u)<(260-u)^2$, a covering interval exists and
the losses $\ell,r$ are each at most 92. Thus $t=\ell+r$ satisfies

$$
 20120 \ge u^2+(260-u)t-t^2/4\ge260t-t^2/2.
$$

On $0\le t\le184$ this implies $t\le94$, since the last expression
at 95 is $20187.5$. The exterior has at most 98 points. Substituting
98 for 88 in the divisor sum above gives 200.

In an ordered first-hit partition one may put a central site of the
first witness first. A second witness avoiding that site also has a
central hit, giving distinct central anchors in that first bucket.
The argument does not force both anchors of every bucket to be
central. A sweep using this estimate must control other buckets
separately, for example by the [general pair bound](BONUS.md).
If two witnesses $V,T$ are partitioned first by hits in $V\cap T$,
choose such a central hit first whenever one is available there, and
order its avoider as above. Otherwise $V\setminus T$ and $T\setminus V$
both have central hits. Order these first in the two differences.
