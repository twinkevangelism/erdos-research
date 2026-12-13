# Small first cuts and repeated points

Work under [BRIDGE.md](BRIDGE.md) with $n=100$ or any larger ambient size. All intersections of distinct rows are nonempty arithmetic progressions (APs). Choose a longest AP $P$ in each non-AP row. A defect-one row has the form $P\cup\{x\}$ with one mark $x$. These are written bounds for review. They do not claim a new solved range.

## Screening two-hit buckets

Consider a bucket of non-AP rows of size at most $s$ through a pair $x<y$ with gap $g=y-x$. For a given bucket every site lying in at least two rows belongs to

$$
 Z_s(x,y)=\bigcup_{\substack{d\mid g\\d\le s-2}}
 \{x+i g/d:\ d-s+2\le i\le s-2\}\cap [n].
$$

Indeed the intersection of two rows is an AP of size at most $s-1$. Its step has the form $g/d$. Each of its sites has distance at most $s-2$ step units from both $x$ and $y$. This is a union bound, so no simultaneous placement of all sites is required.

* If any member $W$ misses this grid union, the bucket has size at most $|W|$. Each row must hit $W$ at a different site.
* If two disjoint buckets have disjoint grid unions, their populations $u,v$ satisfy $uv\le s(u+v)$, so at most one exceeds $2s$. Every cross-intersection uses a site private in at least one of the two buckets. Counting sites in a row of the first bucket at which it meets a private point of the second costs at most $s$ meetings, and conversely. This proof also works with the sum of the actual row sizes in place of $s(u+v)$.
* The same argument applies to two subfamilies with disjoint sets of repeated points, even when the displayed grid unions meet. The restriction to disjoint buckets avoids counting a row against itself.

## A sharper count when the mark is a prescribed hit

Fix distinct sites $x,y$. Take defect-one rows $P\cup\{x\}$ with $y\in P$ and $|P|\ge p\ge3$. Then their number is at most

$$
 \left\lfloor\frac{n-1}{p-1}\right\rfloor+
 \left\lfloor\frac{n-1}{2(p-1)}\right\rfloor+1.
$$

For either immediate neighbor $z$ of $y$ in $P$, the triple $x,y,z$ is unfilled unless $x$ is the midpoint of $y,z$. Indeed if its hull has the core step, the mark would extend that core or the hull would be incomplete. A smaller step requires all intervening points between $y,z$, and only $x$ is available there. An unfilled triple is private to the row since any AP containing it contains its hull.

For fixed step $d$, each of $y\pm d$ can therefore be used by at most one row, except possibly at $d=2|x-y|$. At that step a repeated use of the exceptional neighbor by two rows requires their cores to intersect in exactly the pair $y,z$. An intersection containing three consecutive core sites would require at least two marks between them. The two cores sharing this pair must extend in opposite directions, and there cannot be three such cores. Indeed each has at least three sites, so two among three would have the same additional neighbor. Consequently the exceptional neighbor costs at most one extra use. Whenever two rows use opposite neighbors and neither uses both, both cores start at $y$ in opposite directions and $(2p-2)d\le n-1$. To handle a row using both neighbors at the exceptional step, discard one row using the repeated exceptional neighbor before applying this argument. This proves the formula. When all $P$ lie in a fixed interval of length $L$ outside of which $x$ lies, replace $n$ by $L$ and drop the final $+1$.

For instance if $n=100$ and $p=7$, there are at most $16+8+1=25$ such rows through the ordered hits. The arbitrary non-AP pair bound is 98. The distinction between a mark and a core hit is essential.

### A second version with the private-point budget

For **every** $z\in P\setminus\{y\}$, not just immediate neighbors, the triple $x,y,z$ is unfilled with the following exceptions.

1. If $x$ lies off the infinite line of $P$ (the residue class of its step $d$), the hull must insert a non-grid site between some consecutive integer-grid positions *of the hull*. More explicitly, in core units write $x=a/q$ in lowest terms, $q>1$. The hull step is $r/q$ with $\gcd(r,q)=1$, so there are $q-1$ non-grid sites between consecutive integer sites of the hull. The only possible filling is $q=2$ with $x$ the midpoint of $y,z$.
2. On the infinite line, $d\mid |x-y|$. Express positions in step units from $x$, reflecting if necessary. Then $P=[h,h+b-1]$ in those units with $h\ge2$ and $b=|P|$. Write $t$ for the position of $y$ and $j$ for that of $z$. The triple is filled exactly when $\gcd(t,j)\ge h$. This is the test that the first site after $x$ is already in $P$.

Thus in a bucket through $x,y$ a row marked $x$ with an off-line mark generally uses $|P|-1$ private third sites. At most one site is lost to the midpoint exception in that row. There are also bounds from the aligned test for the divisor steps. In [BONUS.md](BONUS.md) one may replace the charge of any row $S$ by the maximum of $\min(K,e(S))$ and the number of unfilled triples in $S$ through the prescribed pair. These triples use private third points, so the positive residual in that proof cannot increase for a bucket with at least two members. For a singleton bucket the stronger charge is at most $w-2$, so use the default size floor two.

## The other case, with both hits in the core

Fix a bucket of defect-one rows $P\cup\{z\}$ with $x<y$ in $P$ and $3\le |P|\le u$. Assume for now that **each** such $P$ misses some family member of size at most $s$. Then the bucket has at most

$$
 s\sum_{\substack{k\mid g\\1\le k<u}}(u-k)+1
$$

rows, where $g=y-x$. This bound also applies to the subfamily selected by the stated assumption, leaving the cores transversal to all small members for separate treatment.

For a fixed step $d=g/k$, the cores are intervals on the same line, containing the $k+1$ sites between $x$ and $y$. Their inclusion-maximal elements number at most $u-k$ because distinct maximal elements must have distinct left endpoints. For each such maximal element choose one member $W$ of size at most $s$ missing it. Assign each core to a maximal element containing it. The mark of every assigned row must be in the corresponding $W$. Two distinct rows of the fixed step with the same mark would intersect in their common core segment and the shared mark. As above, their common core segment must have length two with the mark its midpoint. Thus this can happen only for $k=1$ and the mark $(x+y)/2$, and at most two rows can use it in total at that step. This accounts for the single extra unit.

For $u=3$ and $s=4$ the bound is at most $4(2+1)+1=13$. An exceptional core here is a three-site AP transversal to all members of size at most four. The argument does not assert such cores are impossible.

## Application to an interval member

Suppose a unit interval $I$ in the family has $L$ sites and $r=n-L$. Let $v\ge4$ be the shortest size and suppose every point has an avoiding row of size at most $m$. Every non-AP row meets the exterior, and its intersection with $I$ is an AP. Rows with exactly one exterior site $x$ are of the form $P\cup\{x\}$ with $P$ a longest AP inside $I$ and $|P|\ge v-1$. For a chosen avoiding row $W_x$, such a row hits $W_x$ inside $I$. Consequently their number is at most

$$
 \sum_{x\notin I}|W_x\cap I|
 \left(\left\lfloor\frac{L-1}{v-2}\right\rfloor+
       \left\lfloor\frac{L-1}{2(v-2)}\right\rfloor\right).
$$

For rows with at least two exterior sites, the sum of $\binom{|S\setminus I|}2$ is at most $\binom r2(n-2)$ by the [pair degree](../../pair-degree.md) bound. Both estimates hold with overlaps counted on the expensive side. Other resources such as pair charges or the private triple pool can restrict this second population further.


## Extension to several exterior sites

Fix $p\ge2$ and restrict to non-AP rows $S$ with $P=S\cap I$ having at least $p$ sites. Extend $P$ maximally at its step in $S$ to an AP $Q$ and put $E(S)=S\setminus Q$. Then $|E(S)|\ge e(S)$ and $E(S)$ lies outside $I$. If $x\in E(S)$ and $y\in P$, each immediate neighbor $z$ of $y$ in $P$ gives a private triple with $x,y$. A smaller hull step would insert points inside $I$ between consecutive sites of the trace $P$, and an equal step would force $x$ into $Q$. The immediate-neighbor argument now has no midpoint exception. It works also for $p=2$. With

$$
 b=\min\left(n-2,\left\lfloor\frac{L-1}{p-1}\right\rfloor+
 \left\lfloor\frac{L-1}{2(p-1)}\right\rfloor\right)
$$

we obtain

$$
 \sum_{S:\ |S\cap I|\ge p} e(S)\le
 \sum_{S:\ |S\cap I|\ge p}|E(S)|\le
 \sum_{x\notin I}\big(b|W_x\cap I|+(n-2)|W_x\setminus I|\big).
$$

All sums involving $E$ are over non-APs. For each fixed $x$, a hit on $W_x$ inside $I$ permits the immediate-neighbor estimate. A hit outside permits the non-AP pair-degree bound.

## Counting outside the actual common intersection of unit intervals

This refinement of [INTERVAL_PIN.md](INTERVAL_PIN.md) is independent of the preceding estimates. Let $C=[a,b]$ be the exact common intersection of the unit intervals of the family, assumed nonempty in number. Their form is $[a-x,b+y]$, $0\le x<X,0\le y<Y$, with both extreme values attained on each axis. Let $M=XY-I_1$ be the number of missing cells, where $I_1$ counts these interval members. Write $D=n-(X+Y+b-a-1)$ for the number of sites outside their union.

Then

$$
 \sum_{S:\ S\cap C=\varnothing}e(S)
 \le M\left(D+\left\lfloor M/X\right\rfloor+\left\lfloor M/Y\right\rfloor\right).
$$

Each row avoiding $C$ has two nearest anchors $a-i,b+j$ with $1\le i<X$, $1\le j<Y$ since it meets intervals with zero left and zero right extent. Their southwest rectangle $x<i,y<j$ is missing. In the group with this pair, the shared sites and traces on every covering unit interval lie on a single AP through the consecutive anchors, as in INTERVAL_PIN. Thus each group has total defect at most $D+\ell_j+r_i$ with

$$
 \ell_j=X-1-\max\{x:\text{some present cell }(x,y)\text{ has }y\ge j\},
$$

and $r_i$ the reflected formula. Indeed, if the maximizing extent is at least $i$, that interval covers the two anchors and all the way to its left endpoint. Otherwise the left anchor itself extends farther than that extent and no intervening site of the row exists. There are at most $M$ groups by distinct cells $(i-1,j-1)$.

For the total of the left losses put $h=\lfloor M/Y\rfloor$ and let $\mu_j$ be the maximum $i'$ of any group $(i',j')$ with $j'\ge j$, or zero. The $\mu_j$ are nonincreasing. The first $\mu_j$ columns below height $j$ and the last $\ell_j$ columns at heights at least $j$ are missing, so

$$
 M\ge j\mu_j+(Y-j)\ell_j.
$$

On the initial range where $\mu_j>h$ this gives $\ell_j\le h$. Charge these losses to the groups' distinct southwest corner cells in row $j-1$ with at most $h$ per cell. On the remaining range there are at most $h$ groups for each $j$. Pay their left losses from the last $\ell_j$ missing cells of row $j$ at most $h$ times each. These latter rows are disjoint from the initial range's charged rows. Thus the left losses cost at most $hM$ and reflection gives the other term.

For $n=100,m=4,v=3$, this gives a short check. By [RECT100.md](RECT100.md) there are at most $1601+I_1$ APs. The ordered pair bound in BRIDGE gives at most 959 non-APs, using $R(q)=98q-\binom q2$ and overlap one or two. A violation of 4975 therefore requires $I_1\ge2416$. Write $t=D+b-a$ so $X+Y=101-t$, forcing $t\le2$. Each point lies in at most $R(4)=386$ non-APs.

* For $t=0$, $M\le134$ and $M<3\min(X,Y)$ by $XY-3\min(X,Y)\le98^2/4$. The whole family costs at most $1601+2550+386+3\cdot134=4939$.
* For $t=1$, $M\le84$ and $M<2\min(X,Y)$ similarly. The bound is $1601+2500+(2-D)386+(1+D)84\le4957$.
* For $t=2$, $M\le34$ and $M<\min(X,Y)$. If $D\ge1$ then $1601+2450+2\cdot386+34$ suffices. If $D=0$, every non-AP meets $C$ and none can contain two sites of $C$: the unit intervals containing the pair cover the ground and all traces have the same step. For each of the three sites of $C$, a small non-AP avoiding that site must therefore contain another site of $C$, leaving at most three available partners. This yields $1601+2450+3R(3)=4924$.
